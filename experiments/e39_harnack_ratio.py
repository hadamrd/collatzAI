"""Exp 39: per-scale loss of the minimum of the Syracuse density sigma_kappa (gaps iid P(b) = kappa(1-kappa)^(b-1)).
Test: rho_r = min_r / min_(r-1) ~ 1 - a(kappa)/r  (polynomial decay min ~ r^-a), versus a fixed loss per scale
(Doeblin-type, exponential decay).  Reports r*(1 - rho_r) (constant if 1 - a/r) and running log-log slopes.
r <= 13 (1.6M classes), about a minute in total."""
import sys, math
import numpy as np
sys.stdout.reconfigure(encoding='utf-8')
R = int(sys.argv[1]) if len(sys.argv) > 1 else 13
for kap in (0.25, 0.342, 0.4, 0.456, 0.5):
    mu = np.ones(1); mins = []
    for s in range(1, R + 1):
        M = 3 ** s; new = np.zeros(M); base = (1 + 3 * np.arange(M // 3)) % M
        for b in range(1, int(60 / -math.log2(1 - kap)) + 2):
            np.add.at(new, (base * pow(2, -b, M)) % M, kap * (1 - kap) ** (b - 1) * mu)
        mu = new / new.sum()
        live = np.arange(M) % 3 != 0
        mins.append(mu[live].min() * live.sum())
    m = np.array(mins); r = np.arange(1, R + 1)
    rat = m[1:] / m[:-1]
    print(f"\nkappa={kap}:  min sigma_r, r=1..{R}: " + " ".join(f"{v:.4f}" for v in m))
    print("   rho_r = min_r/min_(r-1):      " + " ".join(f"{v:.3f}" for v in rat[2:]))
    print("   r*(1-rho_r)  (const if a/r):  " + " ".join(f"{v:+.2f}" for v in (r[1:] * (1 - rat))[2:]))
    for lo in (4, 7):
        sl = np.polyfit(np.log(r[lo - 1:]), np.log(m[lo - 1:]), 1)[0]
        ex = np.polyfit(r[lo - 1:], np.log(m[lo - 1:]), 1)[0]
        print(f"   fit r={lo}..{R}: power a = {-sl:.3f}   |  exponential rate {-ex:.4f}/scale")
