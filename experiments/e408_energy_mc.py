"""e408: Monte Carlo (no letter cap) of the shell Newton energy of closed tied excursions (I51).
E_tau(s) = sum over closed tied pairs of length tau (a_1 != a'_1, a_tau != a'_tau) of w * 3^phi(s),
phi(s) = min over the shell v(g+1) = s of v3 D(g)  (= Gauss norm on the shell circle off root discs), estimated as the
min of v3 D at NPT random shell points (an upper bound on the true min; equal unless every point hits a root disc).
Sampling: letters i.i.d. geometric conditioned on equal parity per step (prob q = (1+th^2)/(1+th)^2 each), so
E_tau(s) = q^tau * E[1{closed, distinct first/last} 3^phi(s)].  Also reports q^tau*P(closed...) (bare weight) and the
order-1 proxy 3^(v3 T_1 + s).  Check: at tau = 3 compare with e407b's capped exhaustive values (letters <= 16).
Usage: python e408_energy_mc.py THETA TAUMAX NSAMP [seed]
"""
import sys, random
from math import comb
th = float(sys.argv[1]); TM = int(sys.argv[2]); NS = int(sys.argv[3]); random.seed(int(sys.argv[4]) if len(sys.argv) > 4 else 408)
P = 40; MOD = 3 ** P; NPT = 6; SH = (1, 2, 3)
q = (1 + th * th) / (1 + th) ** 2
def geo():
    a = 1
    while random.random() < th: a += 1
    return a
def v3(x, cap=P):
    if x % MOD == 0: return cap
    k = 0
    while x % 3 == 0: x //= 3; k += 1
    return k
pts = {s: [(-1 + 3 ** s * random.choice([u for u in range(1, 3 ** 6) if u % 3])) % MOD for _ in range(NPT)] for s in SH}
inv = {s: [pow(g, -1, MOD) for g in pts[s]] for s in SH}
print(f"theta={th} q={q:.5f}")
for tau in range(2, TM + 1):
    acc = {s: 0.0 for s in SH}; acc2 = {s: 0.0 for s in SH}; base = 0.0; capped = 0
    for _ in range(NS):
        w = []; wp = []
        for i in range(tau):
            while True:
                a, b = geo(), geo()
                if (a - b) % 2 == 0: break
            w.append(a); wp.append(b)
        if w[0] == wp[0] or w[-1] == wp[-1] or sum(w) != sum(wp): continue
        S = [sum(w[:i + 1]) for i in range(tau)]; Sp = [sum(wp[:i + 1]) for i in range(tau)]
        base += 1
        for s in SH:
            v = min(v3(sum(3 ** i * (pow(h, S[i], MOD) - pow(h, Sp[i], MOD)) for i in range(tau))) for h in inv[s])
            capped += v >= P; acc[s] += 3.0 ** v; acc2[s] += 9.0 ** v
    f = q ** tau / NS
    line = "  ".join(f"E(s={s})/3^s={acc[s]*f/3**s:.3e}(+-{(acc2[s]/NS-(acc[s]/NS)**2)**.5*q**tau/NS**.5/3**s:.0e})" for s in SH)
    print(f" tau={tau:2d} weight {base*f:.3e}  {line}  capped:{capped}", flush=True)
