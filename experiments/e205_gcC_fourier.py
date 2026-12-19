"""e205 (attack C, paper/gc_attack_C.md): does mu_theta have POWER (3-adic exponential) Fourier decay?

Shmerkin-Solomyak-type routes need |mu^(xi)| <= C 3^{-sigma j} on level-j frequencies (sigma > 0);
Tao proves only j^{-A}.  e92 saw M_n ~ n^{-2} at theta = 1/2 for n <= 14 (ambiguous).
Here: (1) exact law mod 3^n (n <= NEX) -> exact M_n = max primitive |mu^|, plus KL_n = sum mu log(3^n mu)
(Varju-type entropy criterion: KL bounded => a.c. with L log L density) and Q_n = 3^n sum mu^2;
(2) a single-frequency DP for mu^(b/3^n) at large n, validated against the FFT;
(3) beam search over lifts b' = 2^a b (mod 3^n) + t 3^n (the frequencies feeding the recursion
    mu^(xi) = sum_a p_a e(xi 2^-a) mu^(3 2^-a xi)), giving a LOWER bound on M_n for n up to NMAX.
usage: python e205_gcC_fourier.py theta NEX NMAX BEAM ALIFT     |   python e205_gcC_fourier.py --validate
"""
import sys, math, cmath, time
import numpy as np


def amax_for(theta):
    return int(math.ceil(math.log(1e-15) / math.log(theta))) + 1


def exact_law(theta, n, amax):
    """list of laws mod 3^m, m = 0..n (float64), via mu_m[2^-a (3y+1)] += p_a mu_{m-1}[y]."""
    laws = [np.ones(1)]
    p = [(1 - theta) * theta ** (a - 1) for a in range(1, amax + 1)]
    for m in range(1, n + 1):
        M = 3 ** m
        prev = laws[-1]
        y = np.arange(3 ** (m - 1), dtype=np.int64)
        base = (3 * y + 1) % M
        cur = np.zeros(M)
        inv2 = pow(2, -1, M)
        for a in range(1, amax + 1):
            x = (pow(inv2, a, M) * base) % M
            cur[x] += p[a - 1] * prev
        laws.append(cur / cur.sum())
    return laws


def coef(theta, n, b, amax):
    """mu^(b/3^n) = E e(b Y / 3^n), Y mod 3^n = sum_{i<n} 3^i 2^{-A_{i+1}}; DP over (depth i, A_i)."""
    p = np.array([(1 - theta) * theta ** (a - 1) for a in range(1, amax + 1)])
    av = np.arange(1, amax + 1)
    G_next, full_next, lo_next, P_next = None, None, None, None
    for i in range(n - 1, -1, -1):
        M = 3 ** (n - i)
        P = 2 * 3 ** (n - i - 1)           # period of 2^{-s} mod 3^{n-i}
        lo, hi = i, max(i, i * amax)
        full = (hi - lo + 1) > P
        r = np.arange(P) if full else np.arange(lo, hi + 1)
        s = r[:, None] + av[None, :]
        smax = int(s.max())
        # phase table u_s = b 2^{-s} mod M for s in [0, smax]
        u = b % M
        ph = np.empty(smax + 1, dtype=np.complex128)
        for t in range(smax + 1):
            ph[t] = cmath.exp(2j * math.pi * (u / M))
            u = u // 2 if u % 2 == 0 else (u + M) // 2
        term = ph[s] * p[None, :]
        if G_next is None:
            G = term.sum(axis=1)
        else:
            idx = (s % P_next) if full_next else (s - lo_next)
            G = (term * G_next[idx]).sum(axis=1)
        G_next, full_next, lo_next, P_next = G, full, (0 if full else lo), P
    return G_next[0]


def validate():
    for theta in (0.5, 0.42, 0.7):
        am = amax_for(theta)
        n = 8
        law = exact_law(theta, n, am)[-1]
        F = np.fft.fft(law)
        rng = np.random.default_rng(1)
        worst = 0.0
        for b in list(rng.integers(1, 3 ** n, 25)) + [1, 2, 3 ** n - 1]:
            c = coef(theta, n, int(b), am)
            worst = max(worst, abs(abs(c) - abs(F[int(b)])))
        print(f"validate theta={theta} n={n}: max ||coef|-|fft|| = {worst:.2e}")


def run(theta, NEX, NMAX, BEAM, ALIFT):
    am = amax_for(theta)
    t0 = time.time()
    laws = exact_law(theta, NEX, am)
    print(f"theta={theta} amax={am}  exact law to n={NEX} ({time.time()-t0:.1f}s)")
    Mex = {}
    tops = None
    for n in range(1, NEX + 1):
        mu = laws[n]
        KL = float(np.sum(mu[mu > 0] * np.log(3 ** n * mu[mu > 0])))
        Q = float(3 ** n * np.sum(mu ** 2))
        F = np.abs(np.fft.fft(mu))
        prim = np.arange(3 ** n) % 3 != 0
        Fp = np.where(prim, F, 0.0)
        Mex[n] = float(Fp.max())
        print(f"  n={n:2d} exact M_n={Mex[n]:.4e}  n^2 M_n={n*n*Mex[n]:.3f}  KL_n={KL:.5f}  Q_n={Q:.4f}")
        if n == NEX - 2:
            tops = [int(x) for x in np.argsort(-Fp)[:BEAM]]
    # beam from level NEX-2, validated at NEX-1, NEX against exact max
    beam = [(abs(coef(theta, NEX - 2, b, am)), b) for b in tops]
    for n in range(NEX - 1, NMAX + 1):
        Mprev = 3 ** (n - 1)
        cand = set()
        for _, b in beam:
            for a in range(1, ALIFT + 1):
                base = (pow(2, a, Mprev) * b) % Mprev
                for t in range(3):
                    cand.add(base + t * Mprev)
        vals = sorted(((abs(coef(theta, n, c, am)), c) for c in cand), reverse=True)
        beam = vals[:BEAM]
        Mb = beam[0][0]
        tag = f" exact={Mex[n]:.4e} ratio={Mb/Mex[n]:.3f}" if n in Mex else ""
        print(f"  n={n:2d} beam M_n>={Mb:.4e}  n^2 M_n={n*n*Mb:.3f}  -log(M_n)/n={-math.log(Mb)/n:.4f}{tag}"
              f"  ({len(cand)} cands, {time.time()-t0:.0f}s)", flush=True)


if __name__ == "__main__":
    if sys.argv[1] == "--validate":
        validate()
    else:
        run(float(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5]))
