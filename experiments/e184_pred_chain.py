"""e184 (item 173): dominant predecessor chain of J for plateau states of a near-T1 path, theta from the law.
Rebuild the greedy path from 1 + t*3^k (e183).  For each plateau level c, start from psi = T_j (mod 3^c), J-level d = c-1, and follow the
single largest predecessor term down to d = 2, recording (b,b'), the state's 3-adic closeness to the 2Z+1 fixed point
(v3(alpha-2), v3(beta-1), capped at the current modulus), the factor 3 p_b p_b' sgn, and J along the chain.
usage: law.bin N theta k t cmin cmax BMAX"""
import sys, numpy as np
path, N, th = sys.argv[1], int(sys.argv[2]), float(sys.argv[3])
k0, t0, cmin, cmax, BMAX = (int(x) for x in sys.argv[4:9])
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
def v3m(x, cap):
    if x == 0: return cap
    n = 0
    while x % 3 == 0 and n < cap: x //= 3; n += 1
    return n
j = 1 + t0*3**k0; path_j = {}; EX = []
for c in range(k0+2, cmax+1):
    vals = [K(c, *Tj(j + u*3**(c-1), 3**c)) for u in range(3)]
    path_j[c] = j; j += int(np.argmax(vals))*3**(c-1)
for c in range(cmin, cmax+1):
    a, b = Tj(path_j[c], 3**c); d = c-1; Jd = J(d, a, b); chain = []; prod = 1.0; EXIT = None
    while d >= 3:
        mod = 3**d; terms = [(3*w*(1 if bp % 2 == 0 else -1)*J(d-1, aP, bP), bb, bp, aP, bP, 3*w*(1 if bp % 2 == 0 else -1))
                             for bb, bp, aP, bP, w in preds(a, b, mod)]
        tot = sum(x[0] for x in terms); top = max(terms, key=lambda x: abs(x[0]))
        _, bb, bp, a, b, f = top; prod *= f; d -= 1
        if EXIT is None and v3m((b-1) % 3**(d+1), d+1) == 0 and len(chain) >= 1:
            EXIT = (d, J(d, a, b))
        chain.append(f"({bb},{bp}) share={abs(top[0])/sum(abs(x[0]) for x in terms):.2f} near2Z+1: v3(a-2)={v3m((a-2) % 3**(d+1), d+1)},v3(b-1)={v3m((b-1) % 3**(d+1), d+1)}")
    print(f"c={c} (path j={path_j[c]}): J^(T_j)_{c-1}={Jd:+.5f}; chain product of factors={prod:+.4e}; loop^(steps) = {(-3*(1-th)**2)**(c-4):+.4e}")
    for i, st in enumerate(chain): print(f"    step {i+1} -> depth {c-2-i}: {st}")
    if EXIT:
        dd, Je = EXIT; sd = 3**(dd+1)*float(lv[dd+1] @ lv[dd+1]) - 3**dd*float(lv[dd] @ lv[dd])
        EX.append((c, dd, Je, sd)); print(f"    EXIT at depth {dd}: J_exit={Je:+.5f}  s_(d+1)={sd:.5f}  J_exit/s={Je/sd:+.4f}")
print("exit summary (c, depth, |J_exit|/s): " + '  '.join(f"({c},{d},{abs(Je)/sd:.4f})" for c, d, Je, sd in EX))
