"""e407b: Newton energy of ALL closed tied excursions per shell, each counted once (last letters distinct), I51.
E_tau(s) = sum_{closed tied pairs of length tau, a_1 != a'_1, a_tau != a'_tau} w 3^phi(s), phi(s) = min_k v3 T_k + k s.
INFERENCE (I51): the tied part of Lemma T on shell s is <= C sum_{tau <= r} A2^(r-tau) 3^(tau-r+1) E_tau(s) (+ bounded
plateaus, e406), so it -> 0 if E_tau(s) <= C lambda^tau with lambda < 1.  The ratio E_{tau+1}/E_tau estimates lambda.
Usage: python e407b_closed_energy.py THETA LET2 LET3 LET4 [LET5]
"""
import sys, itertools
sys.path.insert(0, __import__('os').path.dirname(__file__))
from e402_frobenius_cluster import v3
from math import comb
th = float(sys.argv[1]); LET = {t + 2: int(x) for t, x in enumerate(sys.argv[2:])}
p = lambda a: (1 - th) * th ** (a - 1); SH = (1, 2, 3); prev = None
print(f"theta={th}  A2={3*(1-th)/(1+th):.6f}")
for tau, L in LET.items():
    pool = {}
    for w in itertools.product(range(1, L + 1), repeat=tau):
        pool.setdefault((tuple(x % 2 for x in itertools.accumulate(w)), sum(w)), []).append(w)
    E = {s: 0.0 for s in SH}; W = 0.0
    for G in pool.values():
        for a in G:
            Sa = list(itertools.accumulate(a))
            for b in G:
                if a[0] == b[0] or a[-1] == b[-1]: continue
                Sb = list(itertools.accumulate(b)); ww = 1.0
                for x, y in zip(a, b): ww *= p(x) * p(y)
                K = 3 * tau + 8
                T = [sum(3 ** i * ((-1) ** Sa[i] * comb(Sa[i], k) - (-1) ** Sb[i] * comb(Sb[i], k)) for i in range(tau)) for k in range(K)]
                vs = [v3(t) if t else 10 ** 6 for t in T]
                for s in SH: E[s] += ww * 3.0 ** min(vs[k] + k * s for k in range(K))
                W += ww
    rat = "" if prev is None else "  ratios " + "  ".join(f"{E[s]/prev[s]:.3f}" for s in SH)
    print(f" tau={tau} letters<={L} (dropped mass/word {1-(1-th**L)**tau:.1e}) weight {W:.3e}: " + "  ".join(f"E(s={s})/3^s={E[s]/3**s:.3e}" for s in SH) + rat)
    prev = E
