"""e114 (queue item 44): 2-mode Prony fit of R_m = c1 r1^m + c2 r2^m on sliding windows of 4 levels (no assumed rate).
Top root = estimate of the leading off-diagonal rate; excess vs max(3p1^2, 1).  usage: law.bin N theta"""
import sys, numpy as np
path, N, th = sys.argv[1], int(sys.argv[2]), float(sys.argv[3])
mu = np.fromfile(path, dtype=np.float32).astype(np.float64); mu /= mu.sum()
A2 = 3*(1-th)/(1+th); Q = {}
for m in range(1, N+1):
    nu = mu if m == N else mu.reshape(-1, 3**m).sum(axis=0); Q[m] = 3**m*np.dot(nu, nu)
R = [Q[m] - A2*Q[m-1] for m in range(2, N+1)]          # R[i] = R_{i+2}
r1 = max(3*(1-th)**2, 1.0); out = []
for i in range(len(R)-6, len(R)-3):
    a, b, c, d = R[i:i+4]
    # [a b; b c] [-p, s]^T = [c, d]^T
    M = np.array([[a, b], [b, c]]); rhs = np.array([c, d])
    try: mp, s_ = np.linalg.solve(M, rhs)
    except np.linalg.LinAlgError: continue
    p_ = -mp; disc = s_*s_ - 4*p_
    roots = sorted(np.roots([1, -s_, p_]), key=lambda z: -abs(z))
    out.append(f"m={i+5}: roots {roots[0]:.4f}, {roots[1]:.4f}")
print(f"theta={th} 3p1^2={3*(1-th)**2:.4f} max(.,1)={r1:.4f} A2={A2:.4f} | " + " | ".join(out))
