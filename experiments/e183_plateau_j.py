"""e183 (item 172): plateau dynamics along a near-T1 path, theta from the law.
Greedy path from j0 = 1 + t*3^k (as e178).  At each level c along the path, the 3 siblings j + u*3^(c-1) give
S_c = sym_c + (antisymmetric part) where the antisymmetric part is J^{psi}_{c-1} of the current state psi = T_j (e181 definition).
Checks: (i) |S_c(best) - sym_c| = |J^{T_j}_{c-1}| (identity); (ii) path ratio J_c / J_{c-1} versus the loop prediction -3(1-theta)^2;
(iii) predecessor decomposition of J^{T_j}_{c-1}: share of the single largest term.  usage: law.bin N theta k t cmax BMAX"""
import sys, numpy as np
path, N, th, k0, t0, cmax, BMAX = sys.argv[1], int(sys.argv[2]), float(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5]), int(sys.argv[6]), int(sys.argv[7])
mu = np.fromfile(path, dtype=np.float32).astype(np.float64); mu /= mu.sum()
lv = {N: mu}
for k in range(N-1, 0, -1): lv[k] = lv[k+1].reshape(3, -1).sum(axis=0)
p = lambda b: (1-th)*th**(b-1)
def K(m, a, b):
    Mm = 3**m; x = np.arange(Mm); v = lv[m]
    return Mm*float(v @ v[(a*x + b) % Mm])
def Tj(j, Mm): return pow(4, j, Mm), ((pow(4, j, 3*Mm) - 1)//3) % Mm
def J(k, a, b):
    Mm = 3**(k+1); return (K(k+1, a % Mm, (b + 3**k) % Mm) - K(k+1, a % Mm, (b - 3**k) % Mm))/2
def preds(mT, aT, mod):
    out = []; big = 3*mod
    for b in range(1, BMAX+1):
        for bp in range(1, BMAX+1):
            t = (pow(2, bp, big)*pow(pow(2, b, big), -1, big)) % big
            num = (t*mT + pow(2, bp, big)*aT - 1) % big
            if num % 3: continue
            out.append((b, bp, (t*mT) % mod, (num//3) % mod, p(b)*p(bp)))
    return out
loop = -3*(1-th)**2
j = 1 + t0*3**k0; prevJ = None
for c in range(k0+2, cmax+1):
    Mc = 3**c; vals = [K(c, *Tj(j + u*3**(c-1), Mc)) for u in range(3)]
    parent = K(c-1, *Tj(j, 3**(c-1))); ub = int(np.argmax(vals)); S = vals[ub] - parent
    a, b = Tj(j, 3**c); Jc = J(c-1, a, b)
    terms = [3*w*(1 if bp % 2 == 0 else -1)*J(c-2, aP, bP) for bb, bp, aP, bP, w in preds(a, b, 3**(c-1))]
    rec = sum(terms); top = max(terms, key=abs)
    rr = '' if prevJ is None else f"  path ratio J/J_prev={Jc/prevJ:+.3f} (loop {loop:+.3f})"
    print(f"c={c}: best S_c={S:+.5f}  sibling values-parent: " + ' '.join(f"{x-parent:+.5f}" for x in vals) +
          f"  J^(T_j)_(c-1)={Jc:+.5f}  identity resid={Jc-rec:+.1e}  top-term share={abs(top)/sum(abs(x) for x in terms):.2f}{rr}", flush=True)
    prevJ = Jc; j += ub*3**(c-1)
