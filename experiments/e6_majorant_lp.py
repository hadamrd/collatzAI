"""Experiment 6: can a one-sided majorant with spectrum on the resonant frequencies certify "no cycle"?

Setting (see e5): D = 2^L - 3^k, c_v = sum_i 3^(k-1-i) 2^(A_i), A_0 = 0 < A_1 < ... < A_{k-1} < L,
h(x) = #{v : c_v = x mod D},  N0 = h(0) >= #cycles of shape (L,k).

Majorant: F : Z/D -> R,  F >= 0 everywhere,  F(0) = 1,  spectrum(F) in Omega u {0}.
Then  N0 <= sum_v F(c_v) = sum_x h(x) F(x) = a0*C + sum_{t in Omega} (alpha_t Re Sh(t) + beta_t Im Sh(t)).
So the bound only uses S(t) for t in Omega.  We minimise this by LP (cutting planes over x in Z/D) and compare
  Omega = O23 := {+-2^a 3^i : 0<=a<L, 0<=i<k}  (the e5 resonances)
against control sets of the same size (random t).
Self-check built in: the LP optimum must be >= N0 (it is a valid upper bound).
"""
import sys, os, math, itertools, json, time
import numpy as np
from scipy.optimize import linprog

sys.stdout.reconfigure(encoding='utf-8')
HERE = os.path.dirname(os.path.abspath(__file__))


def residues(L, k, D):
    p3 = [pow(3, k - 1 - i, D) for i in range(k)]
    p2 = [pow(2, a, D) for a in range(L)]
    out = np.empty(math.comb(L - 1, k - 1), dtype=np.int64)
    for idx, rest in enumerate(itertools.combinations(range(1, L), k - 1)):
        c = p3[0]
        for i, a in enumerate(rest, 1):
            c += p3[i] * p2[a]
        out[idx] = c % D
    return out


def orbit_set(L, k, D):
    s = set()
    for a in range(L):
        for i in range(k):
            t = pow(2, a, D) * pow(3, i, D) % D
            s.add(min(t, D - t))
    s.discard(0)
    return sorted(s)


def majorant(h, D, T, iters=200, tol=1e-9):
    """min sum_x h(x)F(x) s.t. F>=0 on Z/D, F(0)=1, F = a0 + sum_t a_t cos + b_t sin (2 pi t x / D)."""
    T = np.asarray(T, dtype=np.int64)
    m = len(T)
    Sh = np.conj(np.fft.fft(h))          # Sh[t] = sum_x h(x) e(+t x / D)
    cobj = np.concatenate([[h.sum()], Sh[T].real, Sh[T].imag])

    def rows(xs):
        ph = 2 * np.pi * np.outer(xs, T) % (2 * np.pi * 1.0) if False else 2 * np.pi * ((np.outer(xs, T) % D) / D)
        return np.hstack([np.ones((len(xs), 1)), np.cos(ph), np.sin(ph)])

    def full(z):
        G = np.zeros(D, dtype=np.complex128)
        G[0] = z[0]
        G[T] = z[1:m + 1] - 1j * z[m + 1:]
        return (np.fft.ifft(G) * D).real

    rng = np.random.default_rng(0)
    xs = np.unique(np.concatenate([[0], np.nonzero(h)[0][:2000], rng.integers(0, D, 3000)]))
    A_eq = rows(np.array([0]))
    bound = 50.0
    for it in range(iters):
        A_ub = -rows(xs)
        res = linprog(cobj, A_ub=A_ub, b_ub=np.zeros(len(xs)), A_eq=A_eq, b_eq=[1.0],
                      bounds=[(-bound, bound)] * (2 * m + 1), method='highs')
        if res.status != 0:
            return dict(status=res.message)
        F = full(res.x)
        mn = F.min()
        if mn >= -tol:
            break
        new = np.argsort(F)[:400]
        new = new[F[new] < -tol]
        xs = np.unique(np.concatenate([xs, new]))
    F = full(res.x)
    return dict(status='ok', value=float(cobj @ res.x), a0=float(res.x[0]), minF=float(F.min()),
                at_bound=bool(np.abs(res.x).max() > bound * 0.999), iters=it + 1, ncons=len(xs),
                check=float((h * F).sum()))


def main():
    Lmax = int(sys.argv[1]) if len(sys.argv) > 1 else 19
    out = []
    print(f"{'L':>3} {'k':>3} {'D':>8} {'C':>8} {'N0':>3} {'C/D':>8} {'|O|':>4} {'LP(O23)':>10} {'a0':>8} "
          f"{'C/|O|':>8} {'LP(rand) x3':>26} {'C*a0 bound':>10}")
    for L in range(6, Lmax + 1):
        k = int(math.floor(L / math.log2(3)))
        while 3 ** k >= 2 ** L:
            k -= 1
        for kk in (k, k - 1):
            D = 2 ** L - 3 ** kk
            if kk < 2 or D > 1_200_000:
                continue
            t0 = time.time()
            r = residues(L, kk, D)
            h = np.bincount(r, minlength=D).astype(np.float64)
            C, N0 = len(r), int(h[0])
            O = orbit_set(L, kk, D)
            mo = majorant(h, D, O)
            rng = np.random.default_rng(L * 100 + kk)
            rand = []
            for _ in range(3):
                Tr = sorted(set(int(x) for x in rng.integers(1, (D + 1) // 2, len(O))))
                rand.append(majorant(h, D, Tr).get('value', float('nan')))
            row = dict(L=L, k=kk, D=D, C=C, N0=N0, nO=len(O), O23=mo, rand=rand, secs=time.time() - t0)
            out.append(row)
            print(f"{L:>3} {kk:>3} {D:>8} {C:>8} {N0:>3} {C / D:>8.2e} {len(O):>4} {mo.get('value', float('nan')):>10.4f} "
                  f"{mo.get('a0', float('nan')):>8.4f} {C / len(O):>8.2f} {str([round(x, 3) for x in rand]):>26} "
                  f"{'bnd!' if mo.get('at_bound') else '':>4} minF={mo.get('minF', 0):.1e}", flush=True)
            assert mo['status'] != 'ok' or mo['value'] >= N0 - 1e-6, "majorant below N0: bug"
    json.dump(out, open(os.path.join(HERE, 'data', 'e6_results.json'), 'w'), indent=1)


if __name__ == '__main__':
    main()
