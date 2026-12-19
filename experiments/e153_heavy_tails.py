"""e153 (item 121): heavy tails of the shell increments S_c(j) (tree martingale of item 119).
For c in a range: top-10 residues j mod 3^c by S_c(j) with their 'real size' min(j, 3^c - j) and v3(j);
the fraction of parents (j mod 3^(c-1)) whose max child exceeds 10 s_c;
sibling exponential moments  A_c(lam) = max over parents of log( (1/3) sum_t exp(lam S_c(j + t 3^(c-1))) )  for lam = lam0 * 3^(c/2).
usage: law.bin N theta m cmin"""
import sys, numpy as np
path, N, th, m, cmin = sys.argv[1], int(sys.argv[2]), float(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5])
mu = np.fromfile(path, dtype=np.float32); mu = mu/np.float32(np.sum(mu, dtype=np.float64))
lv = {N: mu}
for k in range(N-1, 0, -1): lv[k] = lv[k+1].reshape(3, -1).sum(axis=0)
M = 3**m; mod = 3*M
p4 = np.empty(M, dtype=np.int64); p4[0] = 1; f = 1
while f < M:
    n = min(f, M-f); p4[f:f+n] = (p4[:n]*pow(4, f, mod)) % mod; f += n
nu = lv[m].astype(np.float64)[(p4 - 1)//3 % M]; del p4
P = np.abs(np.fft.fft(nu))**2; del nu
def v3(n):
    r = 0
    while n % 3 == 0 and n: n //= 3; r += 1
    return r
for c in range(cmin, m+1):
    B = 3**c; kp = np.arange(1, B); kp = kp[kp % 3 != 0]
    wf = np.zeros(B); wf[kp] = P[kp*3**(m-c)]
    S = np.fft.fft(wf).real
    u = np.arange(B) % 3 != 0
    sd = S[u].std()
    order = np.argsort(-S); top = [int(x) for x in order[:10]]
    desc = ' '.join(f"{j}({min(j, B-j)},v{v3(j)}):{S[j]:+.4f}" for j in top)
    ch = S.reshape(3, B//3)                         # ch[t, p] = S_c(p + t 3^(c-1)); children of parent p
    big = np.mean(ch.max(axis=0) > 10*sd)
    am = []
    for lam0 in (0.3, 1.0, 3.0):
        lam = lam0*3**(c/2)
        a = np.log(np.mean(np.exp(lam*(ch - ch.max(axis=0))), axis=0)) + lam*ch.max(axis=0)
        am.append(f"lam0={lam0}: max {a.max():.3f} mean {a.mean():.4f}")
    print(f"c={c:2d} sd {sd:.5f}  frac parents with max child > 10 sd: {big:.2e}\n   top-10 j(size,v3):S = {desc}\n   sibling log-mgf (lam = lam0*3^(c/2)): " + '; '.join(am), flush=True)
