"""Experiment 2: the cycle squeeze, ingredient by ingredient, at small scale.

Map T_{q,d}(n) = n/2 (n even), (q n + d)/2 (n odd); Collatz is q=3, d=1.
A cycle of length L with k odd steps at positions A_0 < ... < A_{k-1} satisfies the
cycle equation (exact):

    n0 * (2^L - q^k) = d * sum_{i<k} q^(k-1-i) * 2^(A_i)                    (CE)

and, multiplying (q n_i + d)/(q n_i) over the odd elements n_i of the cycle,

    2^L / q^k = prod_i (1 + d/(q n_i))   =>   0 < L ln2 - k ln q <= k ln(1 + d/(q m))   (A)

for d > 0, where m = min odd element.  Ingredients reproduced here:

  (i)   exhaustive solution of (CE) for small L: finds exactly the known cycles of
        3x+1 (positive and negative) and of other maps -> (CE) is right and complete;
  (ii)  (A) + a verification bound M (no cycle with minimum < M) + continued fractions
        of log2 3 -> lower bound on the cycle length.  With M = 2^40 this must reproduce
        Eliahou's 17,087,915 (a convergent numerator of log2 3);
  (iii) the "Baker" step: the true minimum Lambda_k = min_L (L ln2 - k ln3 > 0) for all k
        up to K, i.e. how small the linear form actually gets; Baker/Rhin-type theorems
        guarantee Lambda_k >= k^(-C) for an explicit C (not reproduced here);
  (iv)  1-cycles (Steiner): (2^L - 3^k) | (3^k - 2^k) checked exactly for k <= KMAX;
  (v)   why the squeeze never closes: (A) gives m <= k/(3 Lambda_k), which grows with k.
"""
import math, os, sys, json, itertools
from fractions import Fraction
import mpmath

HERE = os.path.dirname(os.path.abspath(__file__))
mpmath.mp.dps = 60
LOG2_3 = mpmath.log(3, 2)


# ---------- (i) exhaustive cycle equation ----------
def cycles_by_equation(q, d, Lmax):
    found = {}
    for L in range(1, Lmax + 1):
        for k in range(1, L + 1):
            D = 2 ** L - q ** k
            if D == 0:
                continue
            for pos in itertools.combinations(range(L), k):
                if pos[0] != 0:          # rotate so the cycle starts at an odd element
                    continue
                c = sum(q ** (k - 1 - i) * 2 ** a for i, a in enumerate(pos))
                num = d * c
                if num % D:
                    continue
                n0 = num // D
                # verify the parity vector really is pos (CE is necessary; check sufficiency)
                x, ok, orbit = n0, True, []
                posset = set(pos)
                for j in range(L):
                    orbit.append(x)
                    if (x % 2 == 1) != (j in posset):
                        ok = False; break
                    x = (q * x + d) // 2 if x % 2 else x // 2
                if ok and x == n0:
                    key = min(orbit)
                    if key not in found or len(found[key]) > len(orbit):
                        # store primitive cycle only
                        found[key] = orbit
    # keep primitive cycles (drop repetitions)
    prim = {}
    for key, orb in found.items():
        P = len(orb)
        for p in range(1, P + 1):
            if P % p == 0 and orb[:p] * (P // p) == orb:
                prim[key] = orb[:p]; break
    return prim


# ---------- (ii) continued fractions ----------
def convergents(x, n):
    a, out = [], []
    y = x
    for _ in range(n):
        ai = int(mpmath.floor(y)); a.append(ai)
        y = 1 / (y - ai)
    p0, q0, p1, q1 = 1, 0, a[0], 1
    out.append((p1, q1))
    for ai in a[1:]:
        p0, q0, p1, q1 = p1, q1, ai * p1 + p0, ai * q1 + q0
        out.append((p1, q1))
    return a, out


def upper_semiconvergents(x, n):
    """All fractions p/q > x that are best upper approximations (semiconvergents)."""
    a, conv = convergents(x, n)
    res = []
    for i in range(1, len(conv)):
        p_prev, q_prev = conv[i - 1]
        p_i, q_i = conv[i]
        if i + 1 < len(a):
            for j in range(1, a[i + 1] + 1):
                p, qq = p_prev + j * p_i, q_prev + j * q_i
                if mpmath.mpf(p) / qq > x:
                    res.append((p, qq))
    res += [c for c in conv if mpmath.mpf(c[0]) / c[1] > x]
    return a, sorted(set(res), key=lambda t: t[1])


def min_cycle_length(M, q=3, d=1, terms=40):
    """Least (k, L) compatible with (A) when every odd element is >= M.
    (A) reads 0 < L - k log2 q <= k log2(1 + d/(q M)).  A pair (k, L) with
    L - k log2 q < 1/(2k) is, by Legendre, a convergent; more generally the minimum of
    L - k*log2 q over k' <= k is attained at upper semiconvergents, so scanning them in order
    of k finds the first admissible k exactly."""
    lq = mpmath.log(q, 2)
    eps = mpmath.log(1 + mpmath.mpf(d) / (q * M), 2)
    a, semis = upper_semiconvergents(lq, terms)
    for L, k in semis:
        gap = L - k * lq
        if 0 < gap <= k * eps:
            return dict(k=k, L=L, gap=float(gap), bound=float(k * eps), cf=a[:20])
    return None


# ---------- (iii) actual minimum of the linear form ----------
def lambda_records(K):
    """Record lows of k * Lambda_k-type quantity: for each k, Lambda_k = ceil(k log2 3) ln2 - k ln3
    (the smallest positive L ln2 - k ln3).  Return (k, Lambda_k, implied max m = k/(3 Lambda_k))
    at record values of k/(3 Lambda_k)."""
    import numpy as np
    lq = float(math.log2(3))
    recs, best = [], 0.0
    CH = 10 ** 6
    for start in range(1, K + 1, CH):
        ks = np.arange(start, min(K + 1, start + CH), dtype=np.float64)
        frac = np.ceil(ks * lq) - ks * lq            # L - k log2 3 in (0,1)
        lam = frac * math.log(2)
        mmax = ks / (3 * lam)
        idx = np.where(mmax > best)[0]
        for i in idx:
            if mmax[i] > best:
                best = mmax[i]
                k = int(ks[i])
                # recompute precisely
                Lk = int(mpmath.ceil(k * LOG2_3))
                lamp = Lk * mpmath.log(2) - k * mpmath.log(3)
                recs.append(dict(k=k, L=Lk, Lambda=float(lamp), log10_m_upper=float(mpmath.log10(k / (3 * lamp)))))
    return recs


# ---------- (iv) 1-cycles ----------
def one_cycles(KMAX):
    sols = []
    for k in range(1, KMAX + 1):
        L = int(mpmath.ceil(k * LOG2_3))       # need 2^L > 3^k, and n0 >= 1 forces L < k log2 3 + 1
        D = 2 ** L - 3 ** k
        num = 3 ** k - 2 ** k
        if D > 0 and num % D == 0:
            sols.append(dict(k=k, L=L, n0=num // D))
    return sols


def main():
    out = {}
    print("(i) exhaustive solutions of the cycle equation, L <= 18")
    for (q, d, label) in [(3, 1, '3x+1'), (3, -1, '3x-1 (= 3x+1 on negatives)'), (3, 5, '3x+5'), (5, 1, '5x+1')]:
        cyc = cycles_by_equation(q, d, 18)
        lst = sorted(cyc.values(), key=lambda o: (len(o), min(o)))
        print(f"  {label:28s}: " + '; '.join(f"min={min(o)} len={len(o)}" for o in lst))
        out[label] = [o for o in lst]

    print("\n(ii) verification bound M + inequality (A) + continued fractions of log2 3")
    a, conv = convergents(LOG2_3, 20)
    print("  partial quotients of log2 3:", a[:20])
    print("  convergent numerators (L):", [p for p, _ in conv[:18]])
    out['min_length'] = {}
    for lgM in (10, 20, 34, 40, 60, 68, 71):
        M = mpmath.power(2, lgM)
        r = min_cycle_length(M)
        out['min_length'][str(lgM)] = r
        print(f"  M = 2^{lgM:<9}: every nontrivial cycle has k >= {r['k']:>14,d} odd steps, length L >= {r['L']:>14,d}")

    print("\n(iii) how small does L ln2 - k ln3 get?  records of the implied cap k/(3 Lambda_k) on min element")
    recs = lambda_records(int(sys.argv[1]) if len(sys.argv) > 1 else 3 * 10 ** 7)
    for r in recs:
        print(f"  k={r['k']:>10d} L={r['L']:>10d} Lambda={r['Lambda']:.3e}  min element <= 10^{r['log10_m_upper']:.2f}")
    out['lambda_records'] = recs

    KMAX = 3000
    sols = one_cycles(KMAX)
    print(f"\n(iv) 1-cycles: (2^L-3^k) | (3^k-2^k) for k <= {KMAX}: {sols}")
    out['one_cycles'] = sols
    json.dump(out, open(os.path.join(HERE, 'data', 'e2_results.json'), 'w'), indent=1, default=str)

    try:
        import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
        ks = [r['k'] for r in recs]; ms = [r['log10_m_upper'] for r in recs]
        fig, ax = plt.subplots(figsize=(7, 4.5))
        ax.step(ks, ms, where='post', label='record of log10( k / (3 Lambda_k) ): cap on min element')
        for lgM, c in ((34, "g"), (40, "orange"), (68, "r")):
            ax.axhline(lgM * math.log10(2), color=c, ls='--', lw=1, label=f'verified bound M = 2^{lgM}')
        ax.set_xscale('log'); ax.set_xlabel('k (odd steps in cycle)'); ax.set_ylabel('log10 of the cap')
        ax.set_title('Cycle squeeze: a cycle needs cap >= M; the cap grows with k')
        ax.legend(fontsize=7); fig.tight_layout(); fig.savefig(os.path.join(HERE, 'plots', 'e2_cycle_squeeze.png'), dpi=130)
        print('wrote plots/e2_cycle_squeeze.png')
    except ImportError:
        pass


if __name__ == '__main__':
    main()
