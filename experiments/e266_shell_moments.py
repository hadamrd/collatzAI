"""e266: per-shell exact moments, top-digit decoupling, normalized feedback, shell-s random-phase model.
All g = 2 mod 3 mod 3^n (exhaustive), split by shell s = v3(g+1).
Per g: Q_0..Q_n (laws), layer quotients lambda_k (k = 1..n-1), delta_k = Q_k - Q_{k-1}.
 (1) monotonicity: min delta_k >= 0.
 (2) normalized coupling coup_n = sum_{k<n} delta_k (lambda_k - Mbar^(s)_k) / Q_{n-1};  corr with Q_{n-1}.
 (3) top-digit decoupling: X_k = E[lambda_k | g mod 3^k] - Mbar^(s)_k ;  c_k = E_shell[delta_k X_k];
     exact identity  E delta_{k+1} = Mbar_k E delta_k + c_k  (plus the martingale part, which has mean 0
     only after conditioning -- we check the identity numerically), and the ratio c_k / E delta_k.
 (5) shell-s random-phase model D^(s): layers k < s fully resonant (lambda = W(1)), k >= s random primitive
     3^(k-s+1)-th roots.  Compare with exact E_shell Q_k.
Usage: e266 theta n
"""
import sys, numpy as np
from importlib.machinery import SourceFileLoader
m = SourceFileLoader('e260', 'e260_poisson_identity.py').load_module()

def v3(x):
    v = 0
    while x % 3 == 0:
        x //= 3; v += 1
    return v

th, n = float(sys.argv[1]), int(sys.argv[2])
A2 = 3*(1-th)/(1+th); r = th*th
W1 = A2*(1+r)/(1-r)
ma = lambda k: A2*(1+r**(3**k))/(1-r**(3**k))
mp = lambda k: ma(0) if k == 0 else (3*ma(k)-ma(k-1))/2
def Mbar(k, s):
    return W1 if k < s else mp(k-s+1)

tabs = {}
for k in range(1, n):
    Mk, Nk = 3**(k+1), 3**k
    dl = np.empty(Mk, dtype=np.int64); p = 1
    for j in range(Nk): dl[p] = j; p = (p*4) % Mk
    u = np.array([x for x in range(Nk) if x % 3])
    tabs[k] = (Mk, Nk, dl, u)
def lam_k(law_k, g, k):
    Mk, Nk, dl, u = tabs[k]
    kap = np.zeros(Nk); np.add.at(kap, dl[(1+3*np.arange(Nk)) % Mk], law_k)
    s = (np.abs(np.fft.fft(kap))**2)[u]
    z = np.exp(2j*np.pi*u*dl[(g*g) % Mk]/Nk)
    return ((A2*(1-r*r)/np.abs(1-r*z)**2)*s).sum()/s.sum()

M = 3**n
G, Qs, Ls = [], [], []
for g in range(M):
    if g % 3 != 2: continue
    laws = m.level_laws(g, th, n)
    Qs.append([3**j*np.sum(laws[j]**2) for j in range(n+1)])
    Ls.append([np.nan] + [lam_k(laws[k], g, k) for k in range(1, n)])
    G.append(g)
G = np.array(G); Qs = np.array(Qs); Ls = np.array(Ls)
D = np.diff(Qs, axis=1)            # D[:, k-1] = delta_k = Q_k - Q_{k-1}, k = 1..n
shell = np.array([min(v3(g+1), n) for g in G])
print(f"theta={th} n={n} #g={len(G)} A2={A2:.6f}  (1) min delta_k = {D.min():.3e}  (monotone: {D.min() >= -1e-12})")
for s in (1, 2, 3):
    mask = shell == s
    if mask.sum() < 3: continue
    gs, Q, L, Dl = G[mask], Qs[mask], Ls[mask], D[mask]
    print(f"\n--- shell {s}: #g = {mask.sum()} (g mod 3^{n})")
    # (2) normalized coupling at n' = 4..n, against Q_{n'-1}
    for nn in range(4, n+1):
        coup = sum(Dl[:, k-1]*(L[:, k]-Mbar(k, s)) for k in range(1, nn)) / Q[:, nn-1]
        if coup.std() > 0:
            c1 = np.corrcoef(coup, Q[:, nn-1])[0, 1]
        else:
            c1 = 0.0
        print(f" (2) n={nn}: mean coup {coup.mean():+.5f} sd {coup.std():.5f}  corr(coup, Q_n-1) {c1:+.3f}")
    # (3) decoupling recursion
    print("  k   E delta_k   E delta_{k+1}  Mbar_k   c_k=E[d X]    c_k/E d_k   identity err")
    for k in range(1, n):
        key = gs % 3**k
        cm = {}
        for kk, v in zip(key, L[:, k]): cm.setdefault(kk, []).append(v)
        X = np.array([np.mean(cm[kk]) for kk in key]) - Mbar(k, s)
        dk, dk1 = Dl[:, k-1], Dl[:, k]
        ck = np.mean(dk*X)
        err = dk1.mean() - (Mbar(k, s)*dk.mean() + ck)
        print(f" {k:2d}  {dk.mean():.6f}   {dk1.mean():.6f}    {Mbar(k, s):.5f}  {ck:+.3e}  {ck/dk.mean():+.3e}  {err:+.1e}")
    # (5) shell-s random-phase model
    Dm = [1.0, W1]; d = W1 - 1
    for k in range(1, n):
        d *= Mbar(k, s); Dm.append(Dm[-1] + d)
    print("  (5) exact E_shell Q_k :", " ".join(f"{x:.4f}" for x in Q.mean(0)))
    print("      model D^(s)_k     :", " ".join(f"{x:.4f}" for x in Dm))
