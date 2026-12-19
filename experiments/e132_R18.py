"""e132 (queue item 79): R_{N+1} from the law mod 3^N alone, via the overlap formula
   R_{n} = (2 th/(1+th)) * L_n,  L_n = 3 sum_{j>=1} p_{2j} K_{n-1}(4^j Z + (4^j-1)/3)   (even letters: mu_n(1+3y) = sum_{a even} p_a mu_{n-1}(...))
Validation: the same route at n = N (using K_{N-1}) must reproduce R_N from e110c / item 56.
float32 storage, float64 chunked accumulation.  usage: law.bin N theta [JMAX]"""
import sys, numpy as np
path, N, th = sys.argv[1], int(sys.argv[2]), float(sys.argv[3]); JMAX = int(sys.argv[4]) if len(sys.argv) > 4 else 15
mu = np.fromfile(path, dtype=np.float32); mu = mu/np.float32(np.sum(mu, dtype=np.float64))
lv = {N: mu, N-1: mu.reshape(3, -1).sum(axis=0)}
def K(m, A, C):
    M = 3**m; v = lv[m]; tot = 0.0; CH = 1 << 22
    for s0 in range(0, M, CH):
        x = np.arange(s0, min(M, s0 + CH), dtype=np.int64)
        tot += np.dot(v[s0:s0 + len(x)].astype(np.float64), v[(A*x + C) % M].astype(np.float64))
    return M*tot
p = lambda a: (1-th)*th**(a-1); c = 2*th/(1+th)
for m in (N-1, N):
    terms = [3*c*p(2*j)*K(m, 4**j % 3**m, ((4**j - 1)//3) % 3**m) for j in range(1, JMAX+1)]
    print(f"theta={th}: R_{m+1} via K_{m}(T_j), j<={JMAX}: {sum(terms):.7f}   (j=1 term {terms[0]:.7f}; last term {terms[-1]:.1e})", flush=True)
print(f"Q_{N} = {K(N,1,0):.7f}, Q_{N-1} = {K(N-1,1,0):.7f}")
