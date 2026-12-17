"""Exp 12b: k_min(l) = max over units a mod 3^l of the minimal number of doublings in a backward path into a
with l inverse-T1 steps.  e_l(k,a) > 0  <=>  k >= M_l(a)  (extra doublings can always be prepended).
M_0 = 0;  M_l(a) = min_{j : 2^j a = 2 (3)} [ j + M_{l-1}((2^{j+1} a - 1)/3 mod 3^{l-1}) ],  M_{l-1}(t) = inf if
t = 0 (mod 3) and l-1 >= 1.   (*1) needs k_min(l) <= l + beta sqrt(l) for some fixed beta."""
import sys, math
import numpy as np
sys.stdout.reconfigure(encoding='utf-8')
L = int(sys.argv[1]) if len(sys.argv) > 1 else 15
JMAX = 60
INF = 10**6
M = np.zeros(1, dtype=np.int32)
for l in range(1, L + 1):
    N, Np = 3 ** l, 3 ** (l - 1)
    a = np.arange(N, dtype=np.int64)
    best = np.full(N, INF, dtype=np.int64)
    cur = a.copy()
    for j in range(JMAX):
        ok = (cur % 3) == 2
        t = ((2 * cur - 1) // 3)
        val = M[t % Np].astype(np.int64)
        if l - 1 >= 1:
            val = np.where(t % 3 == 0, INF, val)
        cand = np.where(ok, j + val, INF)
        best = np.minimum(best, cand)
        cur = (2 * cur) % (3 * N)
    best[a % 3 == 0] = INF if l >= 1 else 0
    M = np.minimum(best, INF).astype(np.int32)
    u = M[a % 3 != 0]
    kmin = int(u.max()); worst = int(np.nonzero(a % 3 != 0)[0][np.argmax(u)])
    print(f"l={l:>2}  k_min={kmin:>3}  (k_min - l)/sqrt(l) = {(kmin - l) / math.sqrt(l):6.3f}   (k_min)/l = {kmin / l:.3f}"
          f"   mean M = {u.mean():.3f} (mean/l {u.mean() / l:.3f})   worst a = {worst}", flush=True)
