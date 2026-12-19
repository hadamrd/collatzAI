"""e133 (queue item 80): R_{lvl+2} from the law mod 3^lvl via ONE pair-operator step plus the overlap formula.
  K_{lvl+1}(al z + be) = 3 sum_{b,b'} p_b p_b' 1[3 | c] K_lvl(al 2^{b'-b}, c/3),   c = al 2^{b'-b} + 2^{b'} be - 1  (mod 3^{lvl+1})
  (Z = 2^-b (3Y+1), Z' = 2^-b' (3Y'+1);  Z' = al Z + be  <=>  Y' = al 2^{b'-b} Y + c/3.)
  R_{lvl+2} = (2th/(1+th)) * 3 sum_j p_{2j} K_{lvl+1}(T_j),  T_j = 4^j z + (4^j-1)/3.
Letters truncated per j so the dropped weight times 3*w_j is < tol (K <= Q bounded).  usage: law.bin N theta lvl [tol]"""
import sys, numpy as np, time
path, N, th, lvl = sys.argv[1], int(sys.argv[2]), float(sys.argv[3]), int(sys.argv[4]); tol = float(sys.argv[5]) if len(sys.argv) > 5 else 2e-8
mu = np.fromfile(path, dtype=np.float32); mu = mu/np.float32(np.sum(mu, dtype=np.float64))
v = mu
for m in range(N, lvl, -1): v = v.reshape(3, -1).sum(axis=0)
del mu
M = 3**lvl; M1 = 3*M
def K(A, C):
    tot = 0.0; CH = 1 << 22
    for s0 in range(0, M, CH):
        x = np.arange(s0, min(M, s0 + CH), dtype=np.int64)
        tot += np.dot(v[s0:s0 + len(x)].astype(np.float64), v[(A*x + C) % M].astype(np.float64))
    return M*tot
Qmax = K(1, 0)
p = lambda a: (1-th)*th**(a-1); c2 = 2*th/(1+th)
R = 0.0; nev = 0; t0 = time.time()
for j in range(1, 40):
    wj = 3*c2*p(2*j)
    if wj*Qmax*3 < tol: break
    al, be = 4**j % M1, ((4**j - 1)//3) % M1
    # letters b, b' >= 1; keep pairs with p_b p_b' >= cutoff, dropped mass < tol/(wj*3*Qmax)
    S = 2
    while sum(p(a)*p(s - a) for s in range(S+1, S+200) for a in range(1, s)) * wj*3*Qmax > tol: S += 1
    Kj = 0.0
    for s in range(2, S+1):
        for b in range(1, s):
            bp = s - b
            cc = (al*pow(2, bp - b, M1) + pow(2, bp, M1)*be - 1) % M1
            if cc % 3: continue
            Kj += 3*p(b)*p(bp)*K(al*pow(2, bp - b, M1) % M, (cc//3) % M); nev += 1
    R += wj*Kj
    print(f"j={j}: K_{lvl+1}(T_j) = {Kj:.7f}  (letters b+b' <= {S})  running R_{lvl+2} = {R:.7f}  [{nev} evals, {time.time()-t0:.0f}s]", flush=True)
print(f"RESULT theta={th}: R_{lvl+2} = {R:.7f} via one L-step on the law mod 3^{lvl}")
