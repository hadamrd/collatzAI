"""e181 (item 170): exact recursion for the top-digit antisymmetric part J of affine pair states.
J^psi_k := (K_{k+1}(a, b + 3^k) - K_{k+1}(a, b - 3^k))/2,  K_m(a,b) = 3^m sum_x mu_m(x) mu_m(a x + b).
Claim (from item 80's exact pair-operator step, offsets carried along):  for psi = (mT, aT),
   J^psi_k = 3 * sum_{valid (b,b')} p_b p_b' * sgn(2^b') * J^{P_bb'}_{k-1},   sgn(2^b') = +1 if b' even else -1,
   P_bb' = (2^{b'-b} mT,  (2^{b'-b} mT + 2^{b'} aT - 1)/3),  valid iff the numerator is divisible by 3 (3-adically).
Checks: (i) the identity for psi = 2Z+1 and T1 = 4Z+1; (ii) J^{T1} = theta * J^{2Z+1}?  (iii) loop term vs remainder R_k.
usage: law.bin N theta kmax BMAX"""
import sys, numpy as np
path, N, th, kmax, BMAX = sys.argv[1], int(sys.argv[2]), float(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5])
mu = np.fromfile(path, dtype=np.float32).astype(np.float64); mu /= mu.sum()
lv = {N: mu}
for k in range(N-1, 0, -1): lv[k] = lv[k+1].reshape(3, -1).sum(axis=0)
p = lambda b: (1-th)*th**(b-1)
def K(m, a, b):
    Mm = 3**m; x = np.arange(Mm); v = lv[m]
    return Mm*float(v @ v[(a*x + b) % Mm])
def J(k, a, b):
    Mm = 3**(k+1); return (K(k+1, a % Mm, (b + 3**k) % Mm) - K(k+1, a % Mm, (b - 3**k) % Mm))/2
def preds(mT, aT, mod):          # residues mod 'mod' (= 3^k suffices for level k); exact 3-adic division by 3
    out = []
    big = 3*mod
    for b in range(1, BMAX+1):
        for bp in range(1, BMAX+1):
            if p(b)*p(bp) < 1e-14: continue
            t = (pow(2, bp, big)*pow(pow(2, b, big), -1, big)) % big          # 2^{b'-b} 3-adically
            num = (t*mT + pow(2, bp, big)*aT - 1) % big
            if num % 3: continue
            out.append((b, bp, (t*mT) % mod, (num//3) % mod, p(b)*p(bp)))
    return out
for name, (mT, aT) in (("2Z+1", (2, 1)), ("T1=4Z+1", (4, 1))):
    print(f"--- {name}")
    for k in range(3, kmax+1):
        lhs = J(k, mT, aT); terms = []
        for b, bp, aP, bP, w in preds(mT, aT, 3**k):
            sg = 1 if bp % 2 == 0 else -1
            terms.append((b, bp, 3*w*sg*J(k-1, aP, bP)))
        rhs = sum(t[2] for t in terms); loop = sum(t[2] for t in terms if (t[0], t[1]) == (1, 1))
        print(f"k={k}: J={lhs:+.6f}  rhs={rhs:+.6f}  resid={lhs-rhs:+.1e}  #preds={len(terms)}  loop term={loop:+.6f}"
              f"  |R|/|J| = {abs(lhs-loop)/abs(lhs):.4f}", flush=True)
for k in range(3, kmax+1):
    print(f"halving check k={k}: J^T1 / J^(2Z+1) = {J(k,4,1)/J(k,2,1):+.6f}  (theta = {th})")
