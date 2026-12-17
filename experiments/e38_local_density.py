"""Exp 38: the 'singular series' of the Syracuse point count.  sigma_kappa = density (w.r.t. uniform on units mod 3^r)
of Phi = 2^-b0 (1 + 3*2^-b1 (1 + ...)), gaps iid P(b) = kappa(1-kappa)^(b-1).  min_x sigma_kappa(x mod 3^r) as r grows.
Local solubility at every 3-adic place <=> inf > 0.  Exponent gamma(kappa) it would feed.  r <= 12, < 1 min."""
import sys, math
import numpy as np
sys.stdout.reconfigure(encoding='utf-8')
LOG3 = math.log2(3)
gam = lambda k: (-(k * math.log2(k) + (1 - k) * math.log2(1 - k)) - k * LOG3) / (1 - k * LOG3)
R = int(sys.argv[1]) if len(sys.argv) > 1 else 12
for kap in (0.25, 1 / 3, 0.4, 0.45, 0.5):
    mu = np.ones(1); mins = []
    for s in range(1, R + 1):
        M = 3 ** s; new = np.zeros(M); base = (1 + 3 * np.arange(M // 3)) % M
        bmax = int(60 / -math.log2(1 - kap)) + 2            # tail below 2^-60
        for b in range(1, bmax):
            np.add.at(new, (base * pow(2, -b, M)) % M, kap * (1 - kap) ** (b - 1) * mu)
        mu = new / new.sum()
        live = np.arange(M) % 3 != 0
        mins.append(mu[live].min() * live.sum())
    print(f"kappa={kap:.3f} (gamma={gam(kap):.3f}, lambda=2^gamma={2 ** gam(kap):.4f}):  min sigma at r=4..{R}: " +
          " ".join(f"{m:.4f}" for m in mins[3:]), flush=True)
