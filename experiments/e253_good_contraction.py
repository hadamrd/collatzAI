"""Check Lemma G (DRAFT, ideas I27): for every depth-(r-1) parent coset B' (r >= 4) of the minus half,
   mean over its 3 children B of f_r^good(B)  <=  rho0 * f_{r-1}^good(B'),   rho0 = (1+t^2)/(1+t)^2,
where 'good' = charged pairs with v(Y''_w - Y''_w') = 1 (i.e. Y'' classes differ mod 9).  Also prints the observed
ratio for the bad part (v >= 2), for which no per-parent contraction is claimed.
Wrong variant W1: the same inequality with rho0 replaced by 1/3 must FAIL somewhere (rho0 is attained in the window).
Uses e252.coset_split (letters <= A; diagnostic truncation, not rigorous).
Usage: python e253_good_contraction.py RMAX A theta
"""
import sys
sys.argv_saved = sys.argv
import importlib.util
spec = importlib.util.spec_from_file_location("e252", "e252_shell_split.py")
src = open("e252_shell_split.py").read().replace("\nmain()\n", "\n")
ns = {}
exec(compile(src, "e252_shell_split.py", "exec"), ns)
coset_split = ns["coset_split"]; v3 = ns["v3"]

RMAX = int(sys.argv[1]); A = int(sys.argv[2]); th = float(sys.argv[3])
rho0 = (1 + th * th) / (1 + th) ** 2
F = {}
for r in range(3, RMAX + 1):
    for g0 in range(3 ** (r - 1)):
        if g0 % 3 == 2:
            f, fb = coset_split(r, g0, A, th)
            F[(r, g0)] = (f - fb, fb)
bad = 0; bad_w = 0; worst = 0.0; worstb = 0.0; n = 0
for r in range(4, RMAX + 1):
    for gp in range(3 ** (r - 2)):
        if gp % 3 != 2:
            continue
        pg, pb = F[(r - 1, gp)]
        kids = [gp + d * 3 ** (r - 2) for d in range(3)]
        cg = sum(F[(r, k)][0] for k in kids) / 3; cb = sum(F[(r, k)][1] for k in kids) / 3
        n += 1
        if cg > rho0 * pg * (1 + 1e-9) + 1e-15:
            bad += 1
        if cg > pg / 3 * (1 + 1e-9) + 1e-15:
            bad_w += 1
        if pg > 0: worst = max(worst, cg / pg)
        if pb > 0: worstb = max(worstb, cb / pb)
print(f"theta={th} rho0={rho0:.5f}: parents checked={n}; Lemma G violations={bad}; max good ratio={worst:.4f};"
      f" W1 (1/3) violations={bad_w}; max bad ratio={worstb:.4f}")
