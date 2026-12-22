"""e345: the regrowth law of sibling lineages around persistent branches (l2_geometry 7.8h, e337 follow-up).

For root m* (E1, D2, R1b; m from e338) and level k, residues r mod 3^{k-1} with age a(r) = (k-1) - #(low digits shared
with m*) (a = 0: the branch, a = 1: the siblings born now, ...).  Cohort energy in BRANCH UNITS:
    E_a(k) = sum_{age(r)=a} Phi_{k-1}(r)^2 / Phi_{k-1}(branch)^2 .
Cohorts age by one per level (a residue of age a at level k has its 3 lifts at age a+1 at level k+1), so the growth
factor of a cohort over one level is  G_a(k) = E_{a+1}(k+1) / E_a(k)  (branch-normalized).
Claims tested: (i) the profile E_a(k) is stationary in k (a regrowth LAW, not a transient); (ii) the shape: E_1 = 1/2
(two -1/8 siblings: 2*(1/8)^2/(1/4)^2 = 1/2 if Phi_branch = 1/4), E_2 ~ 0, regrowth over a = 3..5, then G_a -> the bulk
3*gamma_eff (~1.1).  Check: E_1(k) vs 1/2; e337 z-shares reproduced at k = 12 for E1.
Usage: python e345_regrowth_law.py file.npz
"""
import sys
import numpy as np
ROOTS = {'E1': 39441494, 'D2': 13806346, 'R1b': 33180539}
d = np.load(sys.argv[1]); K = int(d['K']); base = d['base']; F1 = d['F1']
MK = 3 ** K; dl = -np.ones(MK, np.int64); p = 1
for j in range(3 ** (K - 1)):
    dl[p] = j; p = p * 4 % MK
m = dl[(-base) % MK]
AMAX = 9
for name, ms in ROOTS.items():
    E = {}
    for k in range(5, K + 1):
        Mk1 = 3 ** (k - 1)
        z = np.zeros(Mk1); np.put(z, m % Mk1, F1[:, k - 1] ** 2)
        r = np.arange(Mk1); j = np.zeros(Mk1, int)
        for jj in range(1, k):
            j[(r % 3 ** jj) == (ms % 3 ** jj)] = jj
        age = (k - 1) - j; zb = z[age == 0][0]
        E[k] = [z[age == a].sum() / zb for a in range(0, min(AMAX, k - 1) + 1)]
        E[k].append(zb)
    print(f"\n e345 root {name} (m* = {ms}), K = {K}: cohort energy E_a(k) in branch units; last col Phi_branch^2")
    print("   k  " + "".join(f"  a={a:<6d}" for a in range(1, AMAX + 1)) + "  Phi_b^2")
    for k in sorted(E):
        row = E[k]
        print(f"  {k:2d}  " + "".join(f"  {row[a]:8.4f}" if a < len(row) - 1 else "          " for a in range(1, AMAX + 1)) + f"  {row[-1]:.5f}")
    print("   growth G_a(k) = E_{a+1}(k+1)/E_a(k):")
    print("   k  " + "".join(f"  a={a:<6d}" for a in range(1, AMAX)))
    for k in sorted(E):
        if k + 1 not in E: continue
        out = []
        for a in range(1, AMAX):
            if a + 1 < len(E[k + 1]) - 1 and a < len(E[k]) - 1 and E[k][a] > 0:
                out.append(f"  {E[k+1][a+1]/E[k][a]:8.3f}")
            else:
                out.append("          ")
        print(f"  {k:2d}  " + "".join(out))
