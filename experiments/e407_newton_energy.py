"""e407: Newton energy of primitive closed tied excursions, per shell (I51).
For a primitive closed tied excursion (equal length tau, equal partial-sum parities, S_i != S'_i for i < tau-1, equal
totals, distinct first letters), phi(s) = min_k v3 T_k + k s (Newton polygon of D at h = -1, slope s).
E_tau(s) = sum_{exc of length tau} w(exc) 3^phi(s).  e406 shows the per-excursion charge envelope is <= 3^(phi(s)+1)
(plus bounded plateaus), so finiteness of sum_tau E_tau(s) is the primitive part of Lemma T's tied term (INFERENCE).
Order-1 comparison (the e235 -1 chain): E1_tau = sum w 3^(v3 T_1), the s -> infinity limit after removing 3^s.
Letters capped at LET[tau]; the dropped mass is printed.
Renewal kernel (I51): K_tau(s) = sum over excursions with phi(s) >= tau (fully collided on the shell) of w 3^tau;
the tied part of Lemma T closes on shell s if sum_tau K_tau(s) < 1 - A2 (INFERENCE, with ties costing A2 per letter).
Usage: python e407_newton_energy.py THETA LET2 LET3 LET4 [LET5]
"""
import sys, itertools
sys.path.insert(0, __import__('os').path.dirname(__file__))
from e402_frobenius_cluster import v3
from math import comb
th = float(sys.argv[1]); LET = {t + 2: int(x) for t, x in enumerate(sys.argv[2:])}
p = lambda a: (1 - th) * th ** (a - 1); SH = (1, 2, 3, 4)
print(f"theta={th}")
for tau, L in LET.items():
    pool = {}
    for w in itertools.product(range(1, L + 1), repeat=tau):
        pool.setdefault((tuple(x % 2 for x in itertools.accumulate(w)), sum(w)), []).append(w)
    E = {s: 0.0 for s in SH}; Kr = {s: 0.0 for s in SH + (99,)}; E1 = 0.0; Z1 = 0.0; W = 0.0; n = 0
    for G in pool.values():
        for a in G:
            Sa = list(itertools.accumulate(a))
            for b in G:
                if a[0] == b[0]: continue
                Sb = list(itertools.accumulate(b))
                if any(Sa[i] == Sb[i] for i in range(tau - 1)): continue   # not primitive
                ww = 1.0
                for x, y in zip(a, b): ww *= p(x) * p(y)
                K = 3 * tau + 8
                T = [sum(3 ** i * ((-1) ** Sa[i] * comb(Sa[i], k) - (-1) ** Sb[i] * comb(Sb[i], k)) for i in range(tau)) for k in range(K)]
                vs = [v3(t) if t else 10 ** 6 for t in T]
                for s in SH:
                    ph = min(vs[k] + k * s for k in range(K)); E[s] += ww * 3.0 ** ph
                    if ph >= tau: Kr[s] += ww * 3.0 ** tau
                Kr[99] += ww * 3.0 ** tau
                if T[1]: E1 += ww * 3.0 ** vs[1]
                else: Z1 += ww
                W += ww; n += 1
    drop = 1 - (1 - th ** L) ** tau
    print(f" tau={tau} (letters<={L}, {n} pairs, weight {W:.3e}, dropped letter mass/word {drop:.1e}): " +
          "  ".join(f"E(s={s})={E[s]/3**s:.3e}" for s in SH) + "\n      renewal kernel K_tau(s) = sum_{phi(s)>=tau} w 3^tau: " + "  ".join(f"s={s}: {Kr[s]:.3e}" for s in SH) + f"  s=inf (all): {Kr[99]:.3e}" + f"   order-1 E1={E1:.3e} (+ weight {Z1:.2e} with T_1 = 0: order-1 energy infinite)")
