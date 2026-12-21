"""e337: regrowth of sibling lineages around a persistent branch (l2_geometry 7.8h review follow-up).

Root point m* (default: E1, m mod 3^12 from e336).  For level k and residue r mod 3^{k-1}, the age is
a(r) = (k-1) - j(r), where j(r) = number of low base-3 digits that r shares with m* (a = 0: the branch itself;
a = 1: the -1/8 siblings born at this level; a >= 2: older lineages).  Inside the ball r = m* mod 3^{k-1-A}
we report, by age, the z-mass share (z = Phi_{k-1}(r)^2) and the lineage ratio sum y / sum z, with
y = E_t Phi_k(r + t 3^{k-1})^2 (e335 notation).  This shows which ages carry the class mass and whether old
lineages regrow (ratio > 1) or decay.
Check: the age-0 ratio equals the branch rho of e336 (0.50), and the age-1 ratio is ~0.
Usage: python e337_lineage_age.py file.npz [mstar] [A]
"""
import sys
import numpy as np

d = np.load(sys.argv[1]); K = int(d['K']); base = d['base']; F1 = d['F1']
mstar = int(sys.argv[2]) if len(sys.argv) > 2 else 114860
A = int(sys.argv[3]) if len(sys.argv) > 3 else 7
MK = 3 ** K; dl = -np.ones(MK, np.int64); p = 1
for j in range(3 ** (K - 1)):
    dl[p] = j; p = p * 4 % MK
m = dl[(-base) % MK]
print(f"e337 K={K} m*={mstar} ball depth A={A}")
for k in range(A + 2, K):
    Mk, Mk1 = 3 ** k, 3 ** (k - 1)
    phik = np.zeros(Mk); np.put(phik, m % Mk, F1[:, k])
    phik1 = np.zeros(Mk1); np.put(phik1, m % Mk1, F1[:, k - 1])
    r = np.arange(Mk1)
    L = np.stack([phik[r + t * Mk1] for t in range(3)]); y = (L ** 2).mean(0); z = phik1 ** 2
    ball = (r % 3 ** (k - 1 - A)) == (mstar % 3 ** (k - 1 - A))
    rb = r[ball]; yb = y[ball]; zb = z[ball]
    j = np.zeros(len(rb), int)
    for jj in range(1, k):
        j[(rb % 3 ** jj) == (mstar % 3 ** jj)] = jj
    age = (k - 1) - j
    print(f"\n k={k}: ball of {len(rb)} residues, class ratio sum y/sum z = {yb.sum()/zb.sum():.4f}")
    print("   age  #res   z-share   lineage ratio")
    for a in range(0, A + 1):
        s = age == a
        if s.any():
            print(f"   {a:3d}  {s.sum():5d}   {zb[s].sum()/zb.sum():.4f}    {yb[s].sum()/max(zb[s].sum(),1e-300):.4f}")
