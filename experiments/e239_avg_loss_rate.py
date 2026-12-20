"""e239 (orders 13, item 2b): per-level decay of the coset-average CS loss E_B f_r, against lambda_deg/3 = rho0
and against the two-phase prediction sqrt(rho0/3). Reads e224 dumps (exact truncated fT per coset)."""
import json, sys, math
for path, thetas in ((sys.argv[1], sys.argv[2].split(',')),):
    d = json.load(open(path))
    for ti, t in enumerate(thetas):
        th = float(t); pi = 1 / (1 + th); rho0 = pi**2 + (1 - pi)**2
        means = {}
        for k, v in d.items():
            r = int(k.split(',')[0]); means.setdefault(r, []).append(v[ti])
        rs = sorted(means); m = [sum(means[r]) / len(means[r]) for r in rs]
        print(f"theta={th}: lambda_deg=3rho0={3*rho0:.4f}  lambda_deg/3={rho0:.4f}  sqrt(rho0/3)={math.sqrt(rho0/3):.4f}  A2={3*(1-th)/(1+th):.4f}")
        for i, r in enumerate(rs):
            rat = f"{m[i]/m[i-1]:.4f}" if i else "  -  "
            print(f"   r={r} E_B f_r={m[i]:.6f} ratio={rat}")
