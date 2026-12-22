import sys, math, numpy as np
fn = sys.argv[1]
d = np.load(fn); K = int(d['K']); base = d['base']; F1 = d['F1']
MK = 3 ** K; dl = -np.ones(MK, np.int64); p = 1
for j in range(3 ** (K - 1)):
    dl[p] = j; p = p * 4 % MK
m = dl[(-base) % MK]
JMAX = K - 1  # Phi_j well-defined on all residues mod 3^j for j <= K-1
P = {}
for j in range(1, JMAX + 1):
    a = np.zeros(3 ** j); np.put(a, m % 3 ** j, F1[:, j]); P[j] = a
ROOTS = {'E1': 39441494, 'D2': 13806346, 'R1b': 33180539}
print(fn, 'theta', float(d['theta']), 'K', K)
# 1. root accuracy: is ms mod 3^j the max-|Phi_j| lift of ms mod 3^{j-1}? global rank?
for nm, ms in ROOTS.items():
    s = []
    for j in range(3, JMAX + 1):
        par = ms % 3 ** (j - 1); lifts = [par + t * 3 ** (j - 1) for t in range(3)]
        v = P[j][lifts]; best = lifts[int(np.argmax(np.abs(v)))]
        rank = int((np.abs(P[j]) > abs(P[j][ms % 3 ** j])).sum())
        s.append(f"j{j}:{'ok' if best == ms % 3**j else 'XX'}/r{rank}/{P[j][ms % 3**j]:+.4f}")
    print(nm, ' '.join(s))
# global gamma
for k in range(6, JMAX + 1):
    pass
gam = {k: (P[k] ** 2).mean() / (P[k - 1] ** 2).mean() for k in range(2, JMAX + 1)}
print('global Sum y/Sum z (all shells):', {k: round(v, 4) for k, v in gam.items() if k >= 6})

def cohort(ms, k, M0=None):
    """residues mod 3^{k-1}: z, y, age relative to ms"""
    Mk1 = 3 ** (k - 1); r = np.arange(Mk1)
    z = P[k - 1] ** 2; y = (np.stack([P[k][r + t * Mk1] for t in range(3)]) ** 2).mean(0)
    j = np.zeros(Mk1, int)
    for jj in range(1, k):
        j[(r % 3 ** jj) == (ms % 3 ** jj)] = jj
    return z, y, (k - 1) - j

def V(w, k):
    M0 = 3 ** (k - w); key = m % M0; cnt = np.bincount(key, minlength=M0); s1 = (np.arange(M0) % 3 != 0)
    v = np.bincount(key, weights=F1[:, k] ** 2, minlength=M0) / np.maximum(cnt, 1)
    return v, s1

print('\n root-class ratio at half window (w = ceil(k/2)+c) vs global class max (shell-1); decomposition in branch units')
for c in (0, 1, 2):
    print(f' c=+{c}')
    for k in range(7, JMAX + 1):
        w = math.ceil(k / 2) + c
        if w > k - 1: continue
        a, s1 = V(w, k); b, _ = V(w - 1, k - 1); rr = np.where(s1, a / np.where(b > 0, b, 1), -1)
        imax = int(np.argmax(rr)); line = f"  k={k:2d} w={w} max {rr.max():.4f} (cls {imax})"
        for nm, ms in ROOTS.items():
            z, y, age = cohort(ms, k); zb = z[age == 0][0]; cl = age <= w - 1
            R = y[cl].sum() / z[cl].sum()
            rank = int((rr > R + 1e-12).sum())
            line += f" | {nm} {R:.4f} rk{rank}"
        print(line)
print('\n decomposition (c=+2), branch units: z_young(a=2..4), y_young, excess_young = y-gam*z, z_old(a>=5), ratio_old, S')
for nm, ms in ROOTS.items():
    for k in range(8, JMAX + 1):
        w = math.ceil(k / 2) + 2
        if w > k - 1: continue
        z, y, age = cohort(ms, k); zb = z[age == 0][0]; g = y.sum() / z.sum()
        f = lambda sel: (z[sel].sum() / zb, y[sel].sum() / zb)
        zf, yf = f(age <= 1); zy, yy = f((age >= 2) & (age <= 4)); zo, yo = f((age >= 5) & (age <= w - 1))
        R = (yf + yy + yo) / (zf + zy + zo)
        print(f"  {nm} k={k:2d} w={w} fam z {zf:.4f} y {yf:.4f} | young z {zy:.4f} y {yy:.4f} exc {yy-g*zy:+.4f} | old z {zo:.4f} ratio {yo/max(zo,1e-300):.4f} | ratio {R:.4f} gam {g:.4f}"
              f" | without young {(yf+yo)/(zf+zo):.4f}")
import sys as _s
for nm, ms in ROOTS.items():
    for k in range(6, JMAX+1):
        par = ms % 3**(k-1); L = P[k][[par + t*3**(k-1) for t in range(3)]]; b = P[k][ms % 3**k]
        sib = [x for x in L if x != b]
        print("  liftcheck", nm, k, "sum", f"{L.sum():+.1e}", "E1", f"{(sib[0]**2+sib[1]**2)/b**2:.6f}")
_s.exit()
rng = np.random.default_rng(1)
print('\n null: lineage ratio per cohort age a (=G_a/3 up to branch-normalization) around random points vs roots, k =', JMAX)
k = JMAX
pts = rng.integers(0, 3 ** (k - 1), 300); pts = pts[pts % 3 != 0][:200]
Mk1 = 3 ** (k - 1); r = np.arange(Mk1); z = P[k - 1] ** 2; y = (np.stack([P[k][r + t * Mk1] for t in range(3)]) ** 2).mean(0)
for a in range(3, 10):
    vals = []
    for ms in pts:
        # cohort a: shares exactly k-1-a low digits
        j = k - 1 - a; sel = ((r % 3 ** j) == (ms % 3 ** j)) & ((r % 3 ** (j + 1)) != (ms % 3 ** (j + 1)))
        vals.append(y[sel].sum() / z[sel].sum())
    vals = np.array(vals)
    rs = []
    for nm, ms in ROOTS.items():
        j = k - 1 - a; sel = ((r % 3 ** j) == (ms % 3 ** j)) & ((r % 3 ** (j + 1)) != (ms % 3 ** (j + 1)))
        rs.append(f"{nm} {y[sel].sum()/z[sel].sum():.3f}")
    print(f"  a={a}: null median {np.median(vals):.3f} IQR [{np.quantile(vals,.25):.3f},{np.quantile(vals,.75):.3f}] 5-95% [{np.quantile(vals,.05):.3f},{np.quantile(vals,.95):.3f}] | " + ' '.join(rs))
# energy E_a around random points in units of their own top residue? report E_a(k) ratio of cohort-sum z to global mean z * size
