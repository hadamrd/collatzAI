"""e261: coupling between spectral measure of kappa_g and phase ell(g).
For each g: actual <W> = sum W(z_xi(ell))|kh|^2 / Q_{n-1}, versus decoupled <W>_dec where the
phase ell is replaced by an independent uniform unit (exact average over primitive 3^k-th roots,
k = order of xi).  coupling = actual - decoupled.  Also Q_n.  Usage: e261 theta n samples seed
"""
import sys, numpy as np
sys.path.insert(0, '.')
from importlib.machinery import SourceFileLoader
m = SourceFileLoader('e260', 'e260_poisson_identity.py').load_module()

def v3(x):
    v=0
    while x%3==0: x//=3; v+=1
    return v

th, n, S, seed = float(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
A2 = 3*(1-th)/(1+th); r = th*th
M, N = 3**n, 3**(n-1)
def mean_all(k):  # mean of W over all 3^k-th roots
    q = r**(3**k); return A2*(1+q)/(1-q)
def mean_prim(k):
    return mean_all(0) if k == 0 else (3*mean_all(k)-mean_all(k-1))/2
dlog = np.empty(M, dtype=np.int64); p=1
for k in range(N): dlog[p]=k; p=(p*4)%M
xi = np.arange(N)
order = np.array([0]+[ (n-1)-v3(int(x)) for x in xi[1:]])
Wdec = np.array([mean_prim(k) for k in range(n)])[order]
rng = np.random.default_rng(seed)
rows=[]
glist = [g for g in range(M) if g % 9 in (2,5)] if S == 0 else None
for it in range(len(glist) if S == 0 else S):
    if S == 0:
        g = glist[it]
    else:
      while True:
        g = int(rng.integers(0, M))
        if g % 9 in (2, 5): break       # shell 1
    laws = m.level_laws(g, th, n)
    Q = M*np.sum(laws[n]**2)
    kappa = np.zeros(N); np.add.at(kappa, dlog[(1+3*np.arange(N))%M], laws[n-1])
    spec = np.abs(np.fft.fft(kappa))**2; Qm = spec.sum()
    z = np.exp(2j*np.pi*xi*dlog[(g*g)%M]/N)
    W = A2*(1-r*r)/np.abs(1-r*z)**2
    act = (W*spec).sum()/Qm; dec = (Wdec*spec).sum()/Qm
    rows.append((g, Q, Qm, act, dec, act-dec))
rows.sort(key=lambda t: -t[1])
for t in rows[:5]+rows[-3:]:
    print("g=%7d Q_n=%.4f Q_n-1=%.4f <W>=%.4f dec=%.4f coup=%+.4f" % t)
a = np.array([t[1:] for t in rows])
D=[1.0, A2*(1+r)/(1-r)]; d=D[1]-1
for k in range(1, n):
    d*=mean_prim(k); D.append(D[-1]+d)
print("random-phase model D_k:", " ".join("%.4f"%x for x in D))
print("theta=%.3f n=%d S=%d  meanQ=%.4f medianQ=%.4f  mean coup=%+.5f  frac coup>0=%.2f  corr(Q,coup)=%.2f"
      % (th, n, S, a[:,0].mean(), np.median(a[:,0]), a[:,4].mean(), (a[:,4]>0).mean(), np.corrcoef(a[:,0],a[:,4])[0,1]))
