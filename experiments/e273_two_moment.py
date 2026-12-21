"""e273 (was e267 on the old PC): two-moment closure for the per-shell recursion (item 4).
Exact:  delta_{k+1} = lambda_k delta_k,  delta_k in F_k (g mod 3^k),  E[lambda_k | F_k] = Mbar_k + X_k.
  first moment :  E d_{k+1}   = Mbar_k E d_k + E[d_k X_k]
  second moment:  E d_{k+1}^2 = E[d_k^2 m2_k],  m2_k = E[lambda_k^2 | F_k]
Closure (fit on k <= K-2, predict k = K-1, i.e. delta_K):
  (C1)  E[d_k X_k]  ~ rho_k * sd(d_k) * sd(X_k)   with rho, sd(X) extrapolated geometrically
  (C2)  E[d_k^2 m2_k] ~ mu2_k * E d_k^2           with mu2_k = E m2_k extrapolated
Reports the predicted (E d_K, Var d_K) vs exact, and the predicted E Q_K.
Usage: e273 theta n shell
"""
import sys, numpy as np
from importlib.machinery import SourceFileLoader
m = SourceFileLoader('e260', 'e260_poisson_identity.py').load_module()

def v3(x):
    v = 0
    while x % 3 == 0:
        x //= 3; v += 1
    return v

th, n, s = float(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
A2 = 3*(1-th)/(1+th); r = th*th; W1 = A2*(1+r)/(1-r)
ma = lambda k: A2*(1+r**(3**k))/(1-r**(3**k))
mp = lambda k: ma(0) if k == 0 else (3*ma(k)-ma(k-1))/2
Mbar = lambda k: W1 if k < s else mp(k-s+1)
tabs = {}
for k in range(1, n):
    Mk, Nk = 3**(k+1), 3**k
    dl = np.empty(Mk, dtype=np.int64); p = 1
    for j in range(Nk): dl[p] = j; p = (p*4) % Mk
    tabs[k] = (Mk, Nk, dl, np.array([x for x in range(Nk) if x % 3]))
def lam_k(law_k, g, k):
    Mk, Nk, dl, u = tabs[k]
    kap = np.zeros(Nk); np.add.at(kap, dl[(1+3*np.arange(Nk)) % Mk], law_k)
    sp = (np.abs(np.fft.fft(kap))**2)[u]
    z = np.exp(2j*np.pi*u*dl[(g*g) % Mk]/Nk)
    return ((A2*(1-r*r)/np.abs(1-r*z)**2)*sp).sum()/sp.sum()
G, Q, L = [], [], []
for g in range(3**n):
    if g % 3 != 2 or min(v3(g+1), n) != s: continue
    laws = m.level_laws(g, th, n)
    Q.append([3**j*np.sum(laws[j]**2) for j in range(n+1)])
    L.append([np.nan] + [lam_k(laws[k], g, k) for k in range(1, n)])
    G.append(g)
G, Q, L = np.array(G), np.array(Q), np.array(L)
D = np.diff(Q, axis=1)          # D[:, k-1] = delta_k
rows = []
for k in range(1, n):
    key = G % 3**k
    grp = {}
    for i, kk in enumerate(key): grp.setdefault(kk, []).append(i)
    cm = np.empty(len(G)); c2 = np.empty(len(G))
    for kk, idx in grp.items():
        cm[idx] = L[idx, k].mean(); c2[idx] = (L[idx, k]**2).mean()
    X = cm - Mbar(k); d = D[:, k-1]
    sdX = X.std(); rho = np.corrcoef(d, X)[0, 1] if sdX > 1e-14 and d.std() > 1e-14 else 0.0
    rows.append(dict(k=k, Ed=d.mean(), Ed2=(d**2).mean(), sdd=d.std(), sdX=sdX, rho=rho,
                     EdX=(d*X).mean(), EX=X.mean(), mu2=c2.mean(), Ed2m2=(d**2*c2).mean()))
print(f"theta={th} n={n} shell={s} #g={len(G)}")
print(" k   E d_k     sd d_k    E X_k      sd X_k    rho(d,X)  E[dX]/(sd sd)  mu2=E m2   E[d^2 m2]/(mu2 E d^2)")
for R in rows:
    k1 = R['EdX']/(R['sdd']*R['sdX']) if R['sdX'] > 1e-14 and R['sdd'] > 1e-14 else 0.0
    print(f"{R['k']:2d}  {R['Ed']:.6f}  {R['sdd']:.6f}  {R['EX']:+.2e}  {R['sdX']:.2e}  {R['rho']:+.3f}   {k1:+.3f}        "
          f"{R['mu2']:.6f}  {R['Ed2m2']/(R['mu2']*R['Ed2']):.6f}")
# predict delta_n moments from the rows k <= n-2 (closure), compare with exact delta_n
a, b = rows[-3], rows[-2]          # k = n-3, n-2 (fit), predict step k = n-1
last = rows[-1]                    # k = n-1: true transition to delta_n
ratio_sdX = b['sdX']/a['sdX'] if a['sdX'] > 1e-14 else 0.0
sdX_pred = b['sdX']*ratio_sdX
rho_pred = b['rho']
mu2_pred = b['mu2']   # mu2 stabilises: carry forward
EX_pred = b['EX']*ratio_sdX        # E[dX] = Cov(d,X) + E d * E X
Ed_next = Mbar(n-1)*last['Ed'] + rho_pred*last['sdd']*sdX_pred + last['Ed']*EX_pred
Ed2_next = mu2_pred*last['Ed2']
exact = D[:, n-1]
print(f"\nclosure prediction for delta_{n}: E = {Ed_next:.6f} (exact {exact.mean():.6f}),"
      f" Var = {Ed2_next-Ed_next**2:.3e} (exact {exact.var():.3e})")
print(f"predicted E Q_{n} = {Q[:, n-1].mean()+Ed_next:.5f}  exact {Q[:, n].mean():.5f}")
