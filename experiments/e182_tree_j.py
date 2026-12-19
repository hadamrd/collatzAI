"""e182 (item 171): can the antisymmetric inflow R_k be bounded by tree weights?
BFS over exact predecessor states of 2Z+1 (b,b' <= BMAX, depth <= DEPTH, path weight >= WMIN relative to the loop path),
states kept mod 3^12 (3-adic affine maps).  For k = kmin..kmax: sup over reached states P != 2Z+1 of |J^P_k| / |J^{2Z+1}_k|,
and the absolute one-step bound  B_k = sum_{P one step, P != loop} 3 p_b p_b' |J^P_{k-1}|  vs |R_k| and |J_k|.
Falsified ('R controllable by a tree-weight bound') if the sup ratio grows > x1.2 from k=kmin to k=kmax.
usage: law.bin N theta kmin kmax BMAX DEPTH WMIN"""
import sys, numpy as np
path, N, th = sys.argv[1], int(sys.argv[2]), float(sys.argv[3])
kmin, kmax, BMAX, DEPTH, WMIN = int(sys.argv[4]), int(sys.argv[5]), int(sys.argv[6]), int(sys.argv[7]), float(sys.argv[8])
mu = np.fromfile(path, dtype=np.float32).astype(np.float64); mu /= mu.sum()
lv = {N: mu}
for k in range(N-1, 0, -1): lv[k] = lv[k+1].reshape(3, -1).sum(axis=0)
p = lambda b: (1-th)*th**(b-1); MOD = 3**12; BIG = 3*MOD
def K(m, a, b):
    Mm = 3**m; x = np.arange(Mm); v = lv[m]
    return Mm*float(v @ v[(a*x + b) % Mm])
def J(k, a, b):
    Mm = 3**(k+1); return (K(k+1, a % Mm, (b + 3**k) % Mm) - K(k+1, a % Mm, (b - 3**k) % Mm))/2
def preds(mT, aT):
    out = []
    for b in range(1, BMAX+1):
        for bp in range(1, BMAX+1):
            t = (pow(2, bp, BIG)*pow(pow(2, b, BIG), -1, BIG)) % BIG
            num = (t*mT + pow(2, bp, BIG)*aT - 1) % BIG
            if num % 3: continue
            out.append((b, bp, (t*mT) % MOD, (num//3) % MOD, p(b)*p(bp)))
    return out
root = (2, 1); w11 = p(1)**2
states = {root: 1.0}; frontier = [(root, 1.0, 0)]
while frontier:
    (st, wt, d) = frontier.pop()
    if d >= DEPTH: continue
    for b, bp, a2, b2, w in preds(*st):
        nw = wt*w/w11                                  # weight relative to staying on the loop
        if nw < WMIN: continue
        key = (a2, b2)
        if nw > states.get(key, 0):
            states[key] = nw; frontier.append((key, nw, d+1))
print(f"BFS: {len(states)} states (before ±inverse dedup) (depth <= {DEPTH}, b,b' <= {BMAX}, rel weight >= {WMIN})")
for k in range(kmin, kmax+1):
    Jr = J(k, *root)
    Mk = 3**(k+1)                                                              # J_k sees states only mod 3^(k+1)
    inv = lambda a, b: (pow(a, -1, Mk), (-b*pow(a, -1, Mk)) % Mk)            # psi^{-1}: K(psi^{-1}) = K(psi)
    red = lambda a, b: (a % Mk, b % Mk)
    canon = lambda a, b: min(red(a, b), inv(a, b))
    rc = canon(*root); uniq = {}
    for (a, b), w in states.items():
        c = canon(a, b)
        if c == rc: continue
        uniq[c] = max(w, uniq.get(c, 0))
    rat = sorted(((abs(J(k, a, b))/abs(Jr), (a, b), w) for (a, b), w in uniq.items()), reverse=True)
    one = [(b, bp, a2, b2, w) for b, bp, a2, b2, w in preds(*root) if (b, bp) != (1, 1)]
    Bk = sum(3*w*abs(J(k-1, a2, b2)) for b, bp, a2, b2, w in one)
    Rk = Jr - (-3*p(1)**2*J(k-1, *root))
    print(f"k={k}: |J^(2Z+1)|={abs(Jr):.6f}  sup_P |J^P|/|J^(2Z+1)| = {rat[0][0]:.3f} (state a={rat[0][1][0] % 81},b={rat[0][1][1] % 81} mod 81, w={rat[0][2]:.3f})"
          f"  median {rat[len(rat)//2][0]:.3f}   |R_k|={abs(Rk):.2e}  abs tree bound B_k={Bk:.2e}  B_k/|J_k|={Bk/abs(Jr):.3f}", flush=True)
