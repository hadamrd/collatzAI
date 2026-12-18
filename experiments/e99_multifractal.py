"""e99 (queue item 8): coarse multifractal spectrum of mu_theta from the exact law mod 3^N.
Compares f_N(alpha) = log_3 #{cells C: alpha_C in bin} / N  (alpha_C = -log mu(C)/(N log 3))
with the Legendre transform of the conjectured tau_mu(q):
   tau_mu(q) = min(q-1, tau_w(q)) for q >= 1,  max(q-1, tau_w(q)) for q < 1,
   tau_w(q) = -log_3 sum_a p_a^q = -log_3[(1-th)^q/(1-th^q)]   (q > 0).
f(alpha) = inf_q (q alpha - tau_mu(q)).  Also reports the mu-typical alpha (should be the entropy
dimension) vs H/log 3.  usage: e99_multifractal.py law.bin theta N"""
import sys, numpy as np
path, th, N = sys.argv[1], float(sys.argv[2]), int(sys.argv[3])
mu = np.fromfile(path, dtype=np.float32).astype(np.float64)
mu = mu[mu > 0]; mu /= mu.sum()
L3 = np.log(3)
al = -np.log(mu)/(N*L3)
qs = np.linspace(0.02, 12, 6000)
tw = -np.log((1-th)**qs/(1-th**qs))/L3
tmu = np.where(qs >= 1, np.minimum(qs-1, tw), np.maximum(qs-1, tw))
def f_leg(a): return np.min(qs*a - tmu)
H = (-(1-th)*np.log(1-th) - th*np.log(th))/(1-th)
print(f"theta={th} N={N} cells={mu.size}  H/log3={H/L3:.4f}  mu-mean alpha={np.sum(mu*al):.4f}  "
      f"mu-median alpha={np.median(np.repeat(al, 1) if False else al[np.argsort(al)][np.searchsorted(np.cumsum(mu[np.argsort(al)]), 0.5)]):.4f}")
edges = np.arange(np.floor(al.min()*50)/50, al.max()+0.02, 0.05)
cnt, _ = np.histogram(al, edges)
print(" alpha   f_N(count)  f_Legendre   mu-mass in bin")
mass, _ = np.histogram(al, edges, weights=mu)
for k in range(len(cnt)):
    if cnt[k] < 5: continue
    a = 0.5*(edges[k]+edges[k+1])
    print(f" {a:.3f}   {np.log(cnt[k])/(N*L3):.4f}      {f_leg(a):.4f}      {mass[k]:.4f}")
