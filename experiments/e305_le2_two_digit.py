"""e305: LE2 two-digit averaging probe (l2_geometry 7.8b).  VERIFIED numerics, not a proof.

Claim tested: with g = -4^m and m0 = m mod 3^{k-2}, the two-digit average
    V2_k(m0)     = E_{s in Z/9} Phi_k(l)^2        (m = m0 + s 3^{k-2}, Phi_k at level k, phase l = 2m mod 3^k)
is pointwise contracted by the same-digit average one level down
    V1_{k-1}(m0) = E_{s mod 3} Phi_{k-1}(l)^2     (m mod 3^{k-1} = m0 + s 3^{k-2}),
i.e. V2_k <= gamma V1_{k-1} + small with gamma < 1, in shell 1 (m != 0 mod 3, i.e. v3(g+1) = 1).
Phi_k = sum_{3 not| u} p_u cos(2 pi u l / 3^k), p_u the normalized layer-k spectrum (e267 F1).

Input: an e267 --out npz (needs F1).  Every base g mod 3^K is present once, and Phi_k (k <= K-1) depends on
m mod 3^k only, so a group mean over {g : m = m0 mod 3^{k-2}} is exactly the uniform average over the top two
digits.  Self-check: the group sizes are equal, and the global mean of V2_k equals E Phi_k^2.
Control: pairing V2_k with itself (same level) must give slope exactly 1.
Usage: python e305_le2_two_digit.py data/e305_th0.5_K11.npz
"""
import sys, numpy as np

d = np.load(sys.argv[1]); th = float(d['theta']); K = int(d['K']); base = d['base']; F1 = d['F1']
MK = 3**K
# discrete log: -g = 4^m mod 3^K, m mod 3^{K-1}
dl = -np.ones(MK, dtype=np.int64); p = 1
for j in range(3**(K-1)):
    dl[p] = j; p = (p*4) % MK
m = dl[(-base) % MK]; assert (m >= 0).all()
sh1 = (m % 3 != 0)
assert np.array_equal(sh1, base % 9 != 8)
print(f"e305 theta={th} K={K} #base={len(base)} shell1={sh1.sum()}")
print(" k  E1[Phi_k^2]  E1[Phi_{k-1}^2]  ratio   | pointwise r=V2_k/V1_{k-1}: median   p90    max   "
      "corr(V2,V1)  slope(LS thru 0)  max(V2-0.36V1)/E1V2 | control slope (=1)")
for k in range(3, K):
    M0 = 3**(k-2)
    key = m % M0
    cnt = np.bincount(key, minlength=M0)
    assert cnt.min() == cnt.max()
    V2 = np.bincount(key, weights=F1[:, k]**2, minlength=M0)/cnt
    V1 = np.bincount(key, weights=F1[:, k-1]**2, minlength=M0)/cnt
    V1s = np.bincount(key, weights=F1[:, k]**2, minlength=M0)/cnt   # wrong: same level
    assert abs(V2.mean() - (F1[:, k]**2).mean()) < 1e-12
    s1 = (np.arange(M0) % 3 != 0) if k >= 3 else np.ones(M0, bool)
    v2, v1 = V2[s1], V1[s1]
    r = v2/v1
    slope = (v2*v1).sum()/(v1*v1).sum()
    wslope = (v2*V1s[s1]).sum()/(V1s[s1]**2).sum()
    c = np.corrcoef(v2, v1)[0, 1] if len(v2) > 2 else np.nan
    print(f"{k:2d}  {v2.mean():.4e}   {v1.mean():.4e}     {v2.mean()/v1.mean():.4f}  |  {np.median(r):.4f}  "
          f"{np.quantile(r, .9):.4f}  {r.max():8.3f}   {c:+.3f}        {slope:.4f}           "
          f"{(v2-0.36*v1).max()/v2.mean():+.3f}       | {wslope:.4f}")

# ---- L1 versions and location of the worst m0 ------------------------------------------------------------------
# E-root residues (overlap roots, e295): E1, D2, X5 as g mod 3^19 etc.; compare their m mod 3^{k-2} with the worst m0
ROOTS = {'E1': 424491824, 'D2': 2433713, 'R1b': 495407720, 'X5': 911060057}
print(" k  slope   E|V2-slope V1|/E V2   E(V2-g V1)_+/E V2 for g=0.36,0.5,0.7   share of V2 mass in top 1% m0   worst m0 hits root?")
for k in range(3, K):
    M0 = 3**(k-2); key = m % M0; cnt = np.bincount(key, minlength=M0)
    V2 = np.bincount(key, weights=F1[:, k]**2, minlength=M0)/cnt
    V1 = np.bincount(key, weights=F1[:, k-1]**2, minlength=M0)/cnt
    s1 = (np.arange(M0) % 3 != 0); v2, v1 = V2[s1], V1[s1]; ids = np.arange(M0)[s1]
    slope = (v2*v1).sum()/(v1*v1).sum()
    res = np.abs(v2 - slope*v1).mean()/v2.mean()
    pp = [np.maximum(v2 - gg*v1, 0).mean()/v2.mean() for gg in (0.36, 0.5, 0.7)]
    srt = np.sort(v2)[::-1]; top = srt[:max(1, len(srt)//100)].sum()/srt.sum()
    w = ids[np.argmax(v2 - 0.36*v1)]
    hits = [nm for nm, z in ROOTS.items() if dl[(-z) % MK] % M0 == w]
    print(f"{k:2d}  {slope:.4f}   {res:.4f}                {pp[0]:.4f} {pp[1]:.4f} {pp[2]:.4f}                     {top:.4f}                    m0={w} {hits}")

# ---- tail count N_k(t) and log-scale shape (cascade test, l2_geometry 7.8c "next candidate") --------------------
print(" k   P(V2>tE) for t=2,5,10,30,100            mean log(V2/EV2)  var log(V2/EV2)   E V2^{1/2} / (E V2)^{1/2}")
for k in range(4, K):
    M0 = 3**(k-2); key = m % M0; cnt = np.bincount(key, minlength=M0)
    V2 = np.bincount(key, weights=F1[:, k]**2, minlength=M0)/cnt
    v2 = V2[np.arange(M0) % 3 != 0]; x = v2/v2.mean()
    tails = [(x > t).mean() for t in (2, 5, 10, 30, 100)]
    lx = np.log(x[x > 0])
    print(f"{k:2d}  " + " ".join(f"{q:.2e}" for q in tails) + f"     {lx.mean():+.3f}           {lx.var():.3f}            {np.sqrt(v2).mean()/np.sqrt(v2.mean()):.4f}")

# ---- is the V2 tail the supercritical tree?  S_{k-2}(m0) = sum_{i=2}^{k-2} log lambda_i is a function of m0 ------
lam = d['lam']
print(" k   corr(log V2, S)  E[x | S>=0]  P(S>=0)  share of V2 mass on {S>=0}   share on top-1% of S   E[x | S in bottom half]")
for k in range(6, K):
    M0 = 3**(k-2); key = m % M0; cnt = np.bincount(key, minlength=M0)
    V2 = np.bincount(key, weights=F1[:, k]**2, minlength=M0)/cnt
    Sb = np.log(lam[:, 2:k-1]).sum(1)                          # per base, depends on m mod 3^{k-2} only
    S = np.bincount(key, weights=Sb, minlength=M0)/cnt
    assert np.allclose(S[key], Sb, atol=1e-9)
    s1 = np.arange(M0) % 3 != 0; v2, Ss = V2[s1], S[s1]; x = v2/v2.mean()
    pos = Ss >= 0; top = Ss >= np.quantile(Ss, 0.99); bot = Ss <= np.median(Ss)
    c = np.corrcoef(np.log(v2), Ss)[0, 1]
    print(f"{k:2d}   {c:+.3f}           {x[pos].mean() if pos.any() else float('nan'):7.2f}     {pos.mean():.4f}   "
          f"{v2[pos].sum()/v2.sum():.4f}                       {v2[top].sum()/v2.sum():.4f}                 {x[bot].mean():.3f}")

# ---- regression log V2_k = a_k + b_k S_{k-2} + eps : is V2 an exponential of the cumulative growth? --------------
print(" k   b_k     a_k+k*log(.365)  resid var   R^2    E V2 / E[exp(a+bS)]   (lognormal-resid corrected)")
for k in range(6, K):
    M0 = 3**(k-2); key = m % M0; cnt = np.bincount(key, minlength=M0)
    V2 = np.bincount(key, weights=F1[:, k]**2, minlength=M0)/cnt
    S = np.bincount(key, weights=np.log(lam[:, 2:k-1]).sum(1), minlength=M0)/cnt
    s1 = np.arange(M0) % 3 != 0; y = np.log(V2[s1]); Ss = S[s1]
    b, a = np.polyfit(Ss, y, 1); res = y - a - b*Ss
    pred = np.exp(a + b*Ss).mean()*np.exp(res.var()/2)
    print(f"{k:2d}  {b:.3f}   {a - k*np.log(0.365):+.3f}           {res.var():.3f}     {1-res.var()/y.var():.3f}   {V2[s1].mean()/pred:.3f}")
