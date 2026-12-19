"""e175 (item 159): lineage-switch risk for the v=0 sup of Psi at theta = 1/2.
Lineage = class r of j mod 3^R (mod +-, 3 ∤ r).  Best descendant value B_m(r) = max_{j ≡ ±r (3^R)} sum_{c=2}^{m} S_c(j) = max K_m(T_j) - K_1.
B_m(r) is nondecreasing in m (zero-sum children: the best child has S >= 0).  For the top lineages at m = mmax, fit the
geometric increment ratio over the last 5 levels and extrapolate the limit.  Falsified ('j* stays the sup') if some other
lineage's extrapolated limit exceeds the leader's, or some lineage's ratio >= 0.9.   usage: law.bin N mmax R TOP"""
import sys, numpy as np
path, N, mmax, R, TOP = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5])
mu = np.fromfile(path, dtype=np.float32); mu = mu/np.float32(np.sum(mu, dtype=np.float64))
lv = {N: mu}
for k in range(N-1, 0, -1): lv[k] = lv[k+1].reshape(3, -1).sum(axis=0)
del mu
for k in range(mmax+1, N+1): del lv[k]
def Kc(c):
    M = 3**c; mod = 3*M; p4 = np.empty(M, dtype=np.int64); p4[0] = 1; f = 1
    while f < M:
        n = min(f, M-f); p4[f:f+n] = (p4[:n]*pow(4, f, mod)) % mod; f += n
    nu = lv[c].astype(np.float64)[(p4 - 1)//3 % M]; del p4
    P = np.abs(np.fft.rfft(nu))**2; del nu
    return M*np.fft.irfft(P, n=M)
Q0 = 1.0; l1 = lv[1].astype(np.float64); Q1 = 3*float(l1 @ l1); K1 = (3*Q0 - Q1)/2   # K_1(T_j) for v3(j)=0
MR = 3**R; r = np.arange(MR); ok = (r % 3 != 0)
B = {}; import os; TRACK = [int(x) for x in os.environ.get('E175_TRACK', '').split(',') if x]; TR = {}
for m in range(R, mmax+1):
    K = Kc(m); Bm = K.reshape(-1, MR).max(axis=0)              # max over j ≡ r (mod 3^R)
    for rr in TRACK:                                           # argmax descendant of tracked classes (both signs)
        cand = []
        for sg in (rr, (-rr) % MR):
            q = int(np.argmax(K.reshape(-1, MR)[:, sg])); cand.append((K[q*MR + sg], q*MR + sg))
        val, jb = max(cand); jb = int(jb)
        dig = []; x = jb
        for _ in range(m): dig.append(str(x % 3)); x //= 3
        TR.setdefault(rr, []).append((m, jb, ''.join(dig)))
    del K
    Bm = np.maximum(Bm, Bm[(-r) % MR])                         # merge ±r
    B[m] = Bm - K1
    print(f"m={m}: leader class {int(np.argmax(np.where(ok, B[m], -9)))} value {B[m][ok].max():.5f}", flush=True)
cls = [int(x) for x in np.argsort(-np.where(ok & (r <= MR - r), B[mmax], -9))[:TOP]]
ms = list(range(mmax-5, mmax+1))
lead = None
print(f"\ntop-{TOP} lineages (mod ±3^{R}) at m={mmax}: value, increments m={ms[1]}..{mmax}, mean ratio, extrapolated limit")
for c in cls:
    vals = [B[m][c] for m in ms]; inc = np.diff(vals)
    rat = [inc[i+1]/inc[i] for i in range(len(inc)-1) if inc[i] > 1e-12]
    rho = float(np.exp(np.mean(np.log(np.clip(rat, 1e-9, None))))) if rat else float('nan')
    lim = vals[-1] + (inc[-1]*rho/(1-rho) if rho < 1 else float('inf'))
    if lead is None: lead = lim
    print(f"  r={c:5d}: {vals[-1]:.5f}  inc " + ' '.join(f"{x:.5f}" for x in inc) + f"  rho={rho:.3f}  limit={lim:.5f}"
          + ("  <-- EXCEEDS leader" if lim > lead + 1e-12 else ""), flush=True)
# pessimistic all-class check: every lineage continues at ratio 0.9 from its last increment
sel = ok & (r <= MR - r); inc15 = B[mmax] - B[mmax-1]; pess = B[mmax] + inc15*0.9/0.1
ib = int(np.argmax(np.where(sel, pess, -9))); ii = int(np.argmax(np.where(sel, inc15, -9)))
print(f"\nall {int(sel.sum())} classes: max last increment {inc15[ii]:.5f} (r={ii}); pessimistic (rho=0.9) max limit {pess[ib]:.5f} (r={ib});"
      f" #classes with pessimistic limit > leader's current value {B[mmax][cls[0]]:.5f}: {int((sel & (pess > B[mmax][cls[0]])).sum())}")
for c in sorted(set([1, ii] + [int(x) for x in np.argsort(-np.where(sel, inc15, -9))[:5]])):
    vals = [B[m][c] for m in range(R, mmax+1)]
    print(f"  big-increment class r={c}: B_m m={R}..{mmax}: " + ' '.join(f"{x:.4f}" for x in vals) +
          "  inc: " + ' '.join(f"{x:.4f}" for x in np.diff(vals)))
for rr in TRACK:
    print(f"\ntracked class {rr}: argmax descendant j and its base-3 digits (least significant first)")
    for m, jb, dg in TR[rr]: print(f"  m={m:2d}: j={jb:9d}  digits {dg}")
