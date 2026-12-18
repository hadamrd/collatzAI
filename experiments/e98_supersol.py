"""e98: search for a bounded supersolution h >= 1, Lh <= h, of the pair transfer operator
   (L K)(al, be) = 3 * sum_{b,b'} p_b p_b' * 1[3 | be - 2^-b + al 2^-b'] * K(al 2^{b-b'}, 2^b (be - 2^-b + al 2^-b')/3)
on Z_3^x * Z_3, with K_m = L^m 1 and K_m(1,0) = 3^m * sum_x mu_m(x)^2.
h depends on (al mod 3^j, be mod 3^j); constraint checked on all refinements mod 3^{j+1}
(exact: Lh(y) depends only on y mod 3^{j+1}). Letters grouped exactly by b mod 2*3^j (period of 2 mod 3^{j+1}).
Monotone iteration h <- max(1, max_{children} Lh). Converges => certificate (floating point; not yet rigorous rounding).
usage: e98_supersol.py theta j [iters]"""
import sys, numpy as np
theta, j = float(sys.argv[1]), int(sys.argv[2]); iters = int(sys.argv[3]) if len(sys.argv) > 3 else 400
Mj, Mj1 = 3**j, 3**(j+1); L = 2*3**j
units_j = [a for a in range(Mj) if a % 3]; uidx = {a: i for i, a in enumerate(units_j)}
units_j1 = [a for a in range(Mj1) if a % 3]
P = np.array([(1-theta)*theta**(r-1)/(1-theta**L) for r in range(1, L+1)])   # P(b = r mod L), r=1..L
inv2 = pow(2, -1, Mj1)
A = np.repeat(np.array(units_j1), Mj1); B = np.tile(np.arange(Mj1), len(units_j1))  # refinements
parent = np.array([uidx[a % Mj] for a in A])*Mj + (B % Mj)
nS = len(units_j)*Mj
imgs, ws, rows = [], [], []
for r in range(1, L+1):
    t, e = pow(inv2, r, Mj1), pow(2, r, Mj)
    for r2 in range(1, L+1):
        t2 = pow(inv2, r2, Mj1)
        num = (B - t + A*t2) % Mj1
        ok = np.nonzero(num % 3 == 0)[0]
        al2 = (A[ok] * pow(2, r - r2, Mj1)) % Mj   # 2^(r-r2) as unit (negative exponent ok)
        be2 = (e * (num[ok]//3)) % Mj
        imgs.append(np.array([uidx[a] for a in al2])*Mj + be2 if False else np.vectorize(uidx.get)(al2)*Mj + be2)
        rows.append(ok); ws.append(3*P[r-1]*P[r2-1])
h = np.ones(nS)
start = uidx[1]*Mj + 0
hist = []
for it in range(iters):
    g = np.zeros(len(A))
    for ok, im, w in zip(rows, imgs, ws):
        np.add.at(g, ok, w*h[im])
    hn = np.full(nS, 1.0); np.maximum.at(hn, parent, g)
    hist.append(hn.max())
    if np.max(np.abs(hn - h)) < 1e-12*hn.max():
        h = hn; print(f"CONVERGED it={it} max h={h.max():.6f} h(1,0-cell)={h[start]:.6f}"); break
    h = hn
    if it % 25 == 0: print(f"it={it} max h={h.max():.6f} h(1,0)={h[start]:.6f}", flush=True)
else:
    print(f"NOT converged after {iters}: max h={h.max():.6g}, last ratio {hist[-1]/hist[-2]:.6f}")
# certificate check: Lh <= h on all refinements
g = np.zeros(len(A))
for ok, im, w in zip(rows, imgs, ws): np.add.at(g, ok, w*h[im])
print(f"check max(Lh - h[parent]) = {np.max(g - h[parent]):.3e}; min h = {h.min():.4f}")
# growth certificate: rho_hat = max over cells of (max_child Lh)/h  =>  Q_m <= rho_hat^m * h(1,0)/min h
gm = np.zeros(nS); np.maximum.at(gm, parent, g)
rho = np.max(gm/h)
A2 = 3*(1-theta)/(1+theta)
print(f"CERT theta={theta} j={j}: rho_hat={rho:.8f}  => dim_2 >= {1-np.log(max(rho,1))/np.log(3):.6f}"
      f"   (conjecture: {min(1, 1-np.log(A2)/np.log(3)) if A2>1 else 1:.6f}; A2={A2:.4f})")
