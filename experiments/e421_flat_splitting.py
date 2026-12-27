"""e421: multilevel splitting estimate of P(phi'_B(D) >= K) on the root balls of shell s (wall.md 7.3).
phi'_B >= K  <=>  v3 d'_k(c) >= K - k(s+1) for all k  (d'_k = (k+1) d_{k+1}, Taylor at the ball centre c, h = 1/g);
it depends only on the first K letters of each word (D = D_K mod 3^K coefficientwise), so the event is nested in K.
Fixed-effort splitting: population of NPOP prefix pairs flat to depth K (at >= 1 root ball); extend each by one i.i.d. letter
pair, survival fraction p_K, resample survivors to NPOP.  P(flat_K) = prod p.  Prints 3^K P(flat_K): flat in K means the
root part of E[E_H] diverges (CONJ HU fails); geometric decay means it converges.
Control: K <= 5 against direct MC (e416: 2.4e-3, 6.5e-4, 2.5e-4 at K = 3, 4, 5, theta = 0.5002).
Also (e421b): frozen excess phi'(D_K) - K of the truncated series among level-K survivors (tie runs pass exactly
while the excess lasts; CONJ F needs it geometrically small).
Usage: python e421_flat_splitting.py THETA S NPOP KMAX [seed]
"""
import sys, random
from math import comb
th, s, NPOP, KMAX = float(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
random.seed(int(sys.argv[5]) if len(sys.argv) > 5 else 1)
J = 8; P = KMAX + 2 * J + 4; MOD = 3 ** P
def letter():
    a = 1
    while random.random() < th: a += 1
    return a
def v3(x):
    x %= MOD
    if x == 0: return P
    k = 0
    while x % 3 == 0: x //= 3; k += 1
    return k
def vl(m):
    k = 0
    while m % 3 == 0: m //= 3; k += 1
    return k
centres = [c for c in range(3 ** (s + 1)) if c % 3 == 2 and vl(c + 1) >= s and (c + 1) % 3 ** (s + 1) != 0]
def gaussval(S, Sp):
    best = None
    for c in centres:
        g = min(v3((k + 1) * sum(3 ** i * (comb(a, k + 1) * pow(c, a - k - 1, MOD) * (a > k) - comb(b, k + 1) * pow(c, b - k - 1, MOD) * (b > k))
                             for i, (a, b) in enumerate(zip(S, Sp)))) + k * (s + 1) for k in range(J))
        best = g if best is None else max(best, g)
    return best
from collections import Counter
def flat(S, Sp, K):
    for c in centres:
        ok = True
        for k in range(J):
            m = k + 1   # d'_k = m d_m
            need = K - k * (s + 1)
            if need <= 0: break
            t = sum(3 ** i * (comb(a, m) * pow(c, a - m, MOD) * (a >= m) - comb(b, m) * pow(c, b - m, MOD) * (b >= m))
                    for i, (a, b) in enumerate(zip(S, Sp)))
            if v3(m * t) < need: ok = False; break
        if ok: return True
    return False
pop = []
while len(pop) < NPOP:          # K = 1: first letters distinct, flat to depth 1
    a, b = letter(), letter()
    if a != b: pop.append(([a], [b]))
tried = len(pop); surv = [p for p in pop if flat(p[0], p[1], 1)]
prob = len(surv) / tried; out = [(1, prob)]
for K in range(2, KMAX + 1):
    if not surv: break
    pop = [random.choice(surv) for _ in range(NPOP)]
    new = []
    for S, Sp in pop:
        a, b = letter(), letter(); S2, Sp2 = S + [S[-1] + a], Sp + [Sp[-1] + b]
        if flat(S2, Sp2, K): new.append((S2, Sp2))
    prob *= len(new) / NPOP; out.append((K, prob)); surv = new
    if new:
        ex = Counter(min(gaussval(S, Sp) - K, 12) for S, Sp in random.sample(new, min(len(new), 400)))
        print(f"  K={K}: excess phi'(D_K)-K among survivors:", dict(sorted(ex.items())))
        z0 = [(S, Sp) for S, Sp in new if S[-1] == Sp[-1]]
        ex0 = Counter(min(gaussval(S, Sp) - K, 12) for S, Sp in z0[:1500])
        print(f"  K={K}: excess among survivors with Z_K = 0 (tie in progress, n={len(z0)}):", dict(sorted(ex0.items())))
        for pk in ("no-prior-tie", "prior-tie"):
            zz = [(S, Sp) for S, Sp in z0 if (any(a == b for a, b in zip(S[:-1], Sp[:-1])) == (pk == "prior-tie"))]
            e1 = sum(gaussval(S, Sp) - K >= 1 for S, Sp in zz[:1500])
            print(f"  K={K}: tie in progress, {pk}: n={len(zz)}  P(excess>=1) ~ {e1}/{min(len(zz),1500)}")
        zf = [(S, Sp) for S, Sp in new if S[-1] != Sp[-1] and (S[-1] - Sp[-1]) % 6 == 0]
        exf = Counter(min(gaussval(S, Sp) - K, 12) for S, Sp in zf[:400])
        print(f"  K={K}: excess among survivors in a mod-6 fold state (Z_K = 0 mod 6, != 0; n={len(zf)} of {len(new)}):", dict(sorted(exf.items())))
print(f"theta={th} s={s} NPOP={NPOP}  root centres {centres}")
for K, p in out: print(f" K={K:2d}  P(flat_K) = {p:.3e}   3^K P = {3**K*p:.4f}")
