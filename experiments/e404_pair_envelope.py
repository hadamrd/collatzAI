"""e404: per-pair decomposition of the shell-mean charge E_shell f_r (dominated-convergence amplifier, I49).
E_shell f_r = E_pairs[X_r],  X_r = 3^r * (#charged depth-r cosets of shell s)/(#cosets of shell s),
pairs = independent geometric words with distinct first letters (same parity; others never charge).
Charged at B = g0 mod 3^(r-1) (e224/e348 criterion): Y_w(g0) = Y_w'(g0) and C_w = C_w' mod 3^r for the r-blocks,
C = sum 3^i ((g1^-S_i - g0^-S_i)/3^(r-1)), g1 = g0(1+3^(r-1)).
Check: E X_r reproduces the exact shell means of data/e224_dump_r7_0.5002.json (Monte Carlo error printed).
Then the envelope: distribution of sup_r X_r and of the depth profile per pair.
Envelope test (e404c): for charged pairs, compare sup_r X_r with 3^(phi(s)+1) and 3^(s+2)*N_s (Newton data of the
length-RMAX pair at h = -1: phi(s) = min_k v3 T_k + k s, N_s = roots with v(h+1) = s).
Usage: python e404_pair_envelope.py THETA S RMAX NPAIRS [seed]
"""
import sys, numpy as np
th = float(sys.argv[1]); s = int(sys.argv[2]); RM = int(sys.argv[3]); NP = int(sys.argv[4])
rng = np.random.default_rng(int(sys.argv[5]) if len(sys.argv) > 5 else 404)
def cosets(r):
    M = 3 ** (r - 1); return [g for g in range(M) if g % 3 == 2 and _sh(g, r) == s]
def _sh(g, r):
    x = (g + 1) % 3 ** (r - 1); k = 0
    while x % 3 == 0 and k < r - 1: x //= 3; k += 1
    return k
XMAX = 40 * RM
tabs = {}
for r in range(max(2, s + 2), RM + 1):
    cs = cosets(r); MB = 3 ** (2 * r); P = 3 ** r
    E = np.zeros((len(cs), XMAX + 1), np.int64); C = np.zeros_like(E)
    for j, g0 in enumerate(cs):
        g1 = g0 * (1 + 3 ** (r - 1)); i0 = pow(g0, -1, MB); i1 = pow(g1, -1, MB); a0 = a1 = 1
        for x in range(XMAX + 1):
            E[j, x] = a0 % P; C[j, x] = ((a1 - a0) % MB // 3 ** (r - 1)) % P; a0 = a0 * i0 % MB; a1 = a1 * i1 % MB
    tabs[r] = (E, C, P, len(cs))
def word(L):
    return rng.geometric(1 - th, size=L)
pq = 1 / (1 + th); pe = th / (1 + th)          # P(letter odd), P(even)
# P(distinct first letters with equal parity) for independent geometric letters
p = lambda a: (1 - th) * th ** (a - 1)
Pev = sum(p(a) * p(b) for a in range(1, 200) for b in range(1, 200) if a != b and (a - b) % 2 == 0)
rs = sorted(tabs); X = np.zeros((NP, len(rs)))
sys.path.insert(0, __import__('os').path.dirname(__file__))
from e402_frobenius_cluster import v3, taylor
env = []
for n in range(NP):
    while True:
        w = word(RM); wp = word(RM)
        if w[0] != wp[0] and (w[0] - wp[0]) % 2 == 0: break
    S = np.cumsum(w); Sp = np.cumsum(wp)
    if S[-1] > XMAX or Sp[-1] > XMAX: continue
    for k, r in enumerate(rs):
        E, C, P, nc = tabs[r]
        y = np.zeros(nc, np.int64); c = np.zeros(nc, np.int64); yp = np.zeros(nc, np.int64); cp = np.zeros(nc, np.int64)
        for i in range(r):
            f = 3 ** i
            y = (y + f * E[:, S[i]]) % P; c = (c + f * C[:, S[i]]) % P
            yp = (yp + f * E[:, Sp[i]]) % P; cp = (cp + f * C[:, Sp[i]]) % P
        X[n, k] = 3 ** r * np.count_nonzero((y == yp) & (c == cp)) / nc
    if X[n].max() > 0:
        T = taylor(list(map(int, S)), list(map(int, Sp)), 3 * RM + 8); vals = [v3(t) + kk * s if t else 10**9 for kk, t in enumerate(T)]
        ph = min(vals); am = [kk for kk in range(len(vals)) if vals[kk] == ph]; Ns = am[-1] - am[0]
        lastr = max(r for kk, r in enumerate(rs) if X[n, kk] > 0)
        env.append((X[n].max(), ph, Ns, lastr, list(w), list(wp), list(X[n])))
X *= Pev
print(f"theta={th} shell={s} pairs={NP} P(distinct, same parity)={Pev:.5f}")
for k, r in enumerate(rs):
    nz = X[:, k] > 0
    print(f" r={r}: E X_r = {X[:,k].mean():.3e} +- {X[:,k].std()/np.sqrt(NP):.1e}   P(X_r>0)={nz.mean():.2e}   max X_r={X[:,k].max():.3g}")
sup = X.max(axis=1)
print(f" E sup_r X_r = {sup.mean():.3e};  sum_r E X_r = {X.sum(axis=1).mean():.3e}")
import collections
print(" charged pairs:", len(env), " (N_s, last charged depth - phi) counts:", dict(sorted(collections.Counter((e[2], e[3] - e[1]) for e in env).items())))
bad = [e for e in env if e[0] > max(3 ** (e[1] + 1), 3 ** (s + 2) * e[2])]
print(" envelope violations sup X > max(3^(phi+1), 3^(s+2) N_s):", len(bad))
for e in bad[:5]: print("   ", e)
print(" pairs charged at >= 2 depths:", int(((X > 0).sum(axis=1) >= 2).sum()), " at >=3:", int(((X > 0).sum(axis=1) >= 3).sum()))
for t in (1, 3, 10, 30): print(f"  P(sup X > {t}*E X_rmin) = {(sup > t*X[:,0].mean()).mean():.2e}")
