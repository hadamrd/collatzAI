"""check.py -- exact checks for draft.md (roots-of-unity directions of the no-merge radius).
Merge equation (*): 1 + G_u = s^d (1 + G_v), d >= 1, G = sum_{k>=1} 3^-k s^{r_k}, r strictly increasing (finite).
Parts:
 1. Prop A3 (phi = pi/3, radius rho3 = (3/4)^(1/3), sharp): exact arithmetic in Q(rho3); single-class lemma condition;
    closed forms of all seven suprema; gaps; d = 6 gap exactly 0.  Wrong variants: R = 0.9087 (d = 6 gap < 0) and the
    class-sum (no DP) bound.  Sharpness: scaled family m = 3, exact sign change.  Control: Prop A (pi/2) reproduced.
 2. Linear certificates (Prop C) at rational R0 for 2pi/3, pi/4, 3pi/4, pi/6, 5pi/6 with hard-coded rational functionals,
    exact in Q(sqrt 3) / Q(sqrt 2).  Wrong variant: the same functionals at R0 + 0.0015 fail (exact).
 3. Float sanity: best-functional margin just above each R0 is negative on a fine angle grid (VERIFIED level only);
    at 2pi/3 and R = rho3 the best d = 3 margin is < 0 (Lemma O).
 4. Brute-force finite-set check of the suprema V (all subsets of {1..16}) against the exact values (floats).
 5. Near-merge word pairs on the rays pi/6 and 5pi/6 (mpmath Newton, 60 digits).
 6. Root scan: all D = W_u - W_v, equal L >= 2 and T <= TB, last letters differ (numpy roots).
Usage: python3 check.py [TB]   (TB default 12; TB = 0 skips part 6)"""
import sys, math, cmath, itertools
from fractions import Fraction as Fr
import numpy as np
import mpmath as mp
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from qfield import K
from trig import cos_k, sin_k
from method import Vexact, certify
from explore import h as h_float

TB = int(sys.argv[1]) if len(sys.argv) > 1 else 12
FAILS = []
def ok(cond, msg):
    print(("  ok   " if cond else "  FAIL ") + msg)
    if not cond: FAILS.append(msg)

# ---------------- Part 1: pi/3 ----------------
print("Part 1. phi = pi/3, R = rho3 = (3/4)^(1/3)")
Kf = K(3, Fr(3, 4)); rho = Kf.gen()
ok(Fr(3) ** 5 * 64 ** 3 >= Fr(39) ** 3 * 4 ** 5, "single-class condition 1/2 <= 2 rho^5/(3 - rho^6)  <=>  3^5 64^3 >= 39^3 4^5")
c6 = [Fr(1), Fr(1, 2), Fr(-1, 2), Fr(-1), Fr(-1, 2), Fr(1, 2)]            # cos(r pi/3), r mod 6
z = Kf.c(0)
fneg = [Kf.c(max(0, -x)) for x in c6]
Vm, _ = Vexact(Kf, rho, fneg, 6)
ok(Vm == Kf.c(Fr(4, 13)), f"V[f-] = rho^3/(3 - rho^6) = 4/13 (got {Vm})")
closed = {6: Kf.c(Fr(3, 13)), 1: Kf.scal(Fr(4, 13), Kf.pow(rho, 2)), 2: Kf.scal(Fr(4, 13), rho), 3: Kf.c(Fr(4, 13)),
          4: Kf.scal(Fr(16, 39), Kf.pow(rho, 2)), 5: Kf.scal(Fr(16, 39), rho)}
for d in range(1, 7):
    fp = [Kf.c(max(0, c6[(d + r) % 6])) for r in range(6)]
    Vp, _ = Vexact(Kf, rho, fp, 6)
    ok(Vp == closed[d], f"d = {d}: V[f+_d] = rho^{(-d) % 6 or 6}/(3 - rho^6) closed form")
    B = Kf.add(Kf.c(c6[d % 6]), Vp)
    gap = Kf.sub(Kf.c(Fr(9, 13)), Kf.mul(Kf.pow(rho, d), B if Kf.sign(B) > 0 else z))
    sg = Kf.sign(gap)
    ok(sg >= 0 and (sg == 0) == (d == 6), f"d = {d}: B sign {Kf.sign(B):+d}, gap 9/13 - rho^d max(B,0) = {Kf.fl(gap):.6f}"
       + (" (exactly 0)" if sg == 0 else ""))
# same through the generic certifier
for d in range(1, 7):
    gap, _ = certify(Kf, rho, lambda r: Kf.c(c6[r % 6]), 6, d)
    ok(Kf.sign(gap) >= 0, f"generic certify, pi/3, d = {d}: gap {Kf.fl(gap):.6f}")
# wrong variants
Kq = K(2, 3); Rw = Kq.c(Fr(9087, 10000))
gap, _ = certify(Kq, Rw, lambda r: Kq.c(c6[r % 6]), 6, 6)
ok(Kq.sign(gap) < 0, f"WRONG VARIANT R = 0.9087 > rho3: d = 6 gap {Kq.fl(gap):.2e} < 0 (method must fail)")
cls = lambda f, R: sum(f[c % 6] * R ** c for c in range(1, 7)) / (3 - R ** 6)   # per-class sums (no DP)
R0f = 0.75 ** (1 / 3)
lo_cls = 1 - cls([max(0, -x) for x in map(float, c6)], R0f)
hi_cls = R0f ** 6 * (1 + cls([max(0, float(c6[r % 6])) for r in range(6)], R0f))
ok(lo_cls < hi_cls, f"WRONG VARIANT per-class sums instead of the DP: d = 6 gap {lo_cls - hi_cls:+.4f} < 0 at rho3")
# sharpness: scaled negative family
def W(word, x):
    T = sum(word); S = 0; out = 0
    for i, a in enumerate(word): S += a; out += 3 ** i * x ** (T - S)
    return out
u = (3,) + (2,) * 5 + (1, 1); v = (1, 1) + (2,) * 5 + (3,)
Dm = lambda x: W(u, x) - W(v, x)
ok(Dm(Fr(-7501, 10000)) * Dm(Fr(-3, 4)) < 0, "D_{u,v} changes sign on [-0.7501, -0.75] (exact)")
u3 = tuple(3 * a for a in u); v3 = tuple(3 * a for a in v)
ok(all(W(u3, x) == W(u, x ** 3) and W(v3, x) == W(v, x ** 3) for x in (Fr(2, 3), Fr(-5, 7), Fr(11, 13))),
   "letter scaling W_{3u}(x) = W_u(x^3) (exact, 3 rationals)")
print("     => D_{3u,3v}(y e^{i pi/3}) = D_{u,v}(-y^3) has a root with y in (rho3, 0.7501^(1/3)] = "
      f"({R0f:.6f}, {0.7501 ** (1 / 3):.6f}]")
# control: Prop A on the imaginary axis (pi/2), R = sqrt3/2 in Q(sqrt3)
R2 = Kq.scal(Fr(1, 2), Kq.gen()); c4 = [1, 0, -1, 0]
gaps = [certify(Kq, R2, lambda r: Kq.c(c4[r % 4]), 4, d)[0] for d in range(1, 5)]
ok([Kq.sign(g) for g in gaps] == [1, 1, 1, 0], "control: Prop A (pi/2, R = sqrt3/2) reproduced, d = 4 gap exactly 0")

# ---------------- Part 2: linear certificates ----------------
print("Part 2. linear certificates (Prop C), exact")
CERTS = {
    (2, 3): ('431/500', {1: ('572/625', '-403/1000'), 2: ('4653/5000', '183/500'), 3: ('249/250', '179/2000'), 4: ('9849/10000', '-1733/10000'), 5: ('2471/2500', '19/125'), 6: ('249/250', '179/2000')}),
    (1, 4): ('463/500', {1: ('313/500', '-3899/5000'), 2: ('7013/10000', '-7129/10000'), 3: ('2427/2500', '-2399/10000'), 4: ('1993/2000', '-831/10000'), 5: ('578/625', '761/2000'), 6: ('3899/5000', '313/500'), 7: ('3899/5000', '313/500'), 8: ('9941/10000', '-1087/10000')}),
    (3, 4): ('1851/2000', {1: ('2437/2500', '-2231/10000'), 2: ('7759/10000', '6309/10000'), 3: ('6309/10000', '-7759/10000'), 4: ('2497/2500', '123/2500'), 5: ('7759/10000', '6309/10000'), 6: ('3913/5000', '-3113/5000'), 7: ('9369/10000', '3497/10000'), 8: ('2497/2500', '123/2500')}),
    (1, 6): ('1827/2000', {1: ('2879/5000', '-511/625'), 2: ('1523/2500', '-793/1000'), 3: ('8647/10000', '-2511/5000'), 4: ('363/400', '-4201/10000'), 5: ('1237/1250', '-1441/10000'), 6: ('9959/10000', '899/10000'), 7: ('2459/2500', '361/2000'), 8: ('9233/10000', '3841/10000'), 9: ('4273/5000', '649/1250'), 10: ('2063/2500', '5649/10000'), 11: ('4623/5000', '3809/10000'), 12: ('4993/5000', '21/400')}),
    (5, 6): ('451/500', {1: ('9977/10000', '-679/10000'), 2: ('7487/10000', '6629/10000'), 3: ('8301/10000', '-697/1250'), 4: ('449/500', '4401/10000'), 5: ('8301/10000', '-697/1250'), 6: ('4899/5000', '1997/10000'), 7: ('449/500', '4401/10000'), 8: ('969/1000', '-2471/10000'), 9: ('449/500', '4401/10000'), 10: ('2371/2500', '-3169/10000'), 11: ('9621/10000', '341/1250'), 12: ('4899/5000', '1997/10000')}),
}
def run_cert(p, q, R0, ws):
    Kf = K(*((2, 2) if q == 4 else (2, 3))); R = Kf.c(R0); N = 2 * q; res = {}
    for d in range(1, N + 1):
        wa, wb = Fr(ws[d][0]), Fr(ws[d][1])
        e_of = lambda r: Kf.add(Kf.scal(wa, cos_k(Kf, p * r, q)), Kf.scal(wb, sin_k(Kf, p * r, q)))
        e = [e_of(r) for r in range(N)]
        assert any(Kf.sign(x) != 0 for x in e)          # functional not identically 0 on the ray (strictness)
        gap, _ = certify(Kf, R, e_of, N, d)
        res[d] = (Kf.sign(gap), Kf.fl(gap))
    return res
for (p, q), (R0, ws) in CERTS.items():
    R0 = Fr(R0)
    res = run_cert(p, q, R0, ws)
    worst = min(res.items(), key=lambda kv: kv[1][1])
    ok(all(v[0] > 0 for v in res.values()), f"{p}pi/{q}: all d = 1..{2*q} certified at R0 = {float(R0)}; tightest d = {worst[0]}, gap {worst[1][1]:.2e}")
    res2 = run_cert(p, q, R0 + Fr(15, 10000), ws)
    bad = [d for d, v in res2.items() if v[0] < 0]
    ok(len(bad) > 0, f"   WRONG VARIANT same functionals at R0 + 0.0015: fails at d = {bad}")

# ---------------- Part 3: float sanity for the functional limits ----------------
print("Part 3. best functional just above R0 (floats, VERIFIED level)")
al = np.linspace(0, 2 * math.pi, 2881)[:-1]
def best_margin(p, q, R, d):
    phi = math.pi * p / q; N = 2 * q
    m = -h_float(R, phi, al + math.pi, N, 'dp') - R ** d * h_float(R, phi, al - d * phi, N, 'dp')
    return float(np.max(m))
for (p, q, Rtest, d) in [(2, 3, 0.8635, 3), (1, 4, 0.9265, 8), (3, 4, 0.9265, 8), (1, 6, 0.9145, 1), (5, 6, 0.9026, 5),
                         (2, 3, 0.75 ** (1 / 3), 3)]:
    bm = best_margin(p, q, Rtest, d)
    ok(bm < 0, f"{p}pi/{q}, R = {Rtest:.6f}, d = {d}: best margin over 2880 angles {bm:+.2e} < 0")

# ---------------- Part 4: brute force of the suprema ----------------
print("Part 4. finite-set brute force vs exact suprema (floats)")
def brute_V(R, f, N, rmax=16):
    best = 0.0
    for mask in range(1 << rmax):
        s, k = 0.0, 0
        for r in range(1, rmax + 1):
            if mask >> (r - 1) & 1:
                k += 1; s += R ** r * f[r % N] / 3 ** k
        best = max(best, s)
    return best
fm = [max(0.0, -float(x)) for x in c6]
bv = brute_V(R0f, fm, 6)
ok(bv <= 4 / 13 + 1e-12 and bv > 4 / 13 - 0.01, f"pi/3: max over subsets of {{1..16}} of sum for f- = {bv:.6f} <= 4/13 = {4/13:.6f}")
fp0 = [max(0.0, float(x)) for x in c6]
bv = brute_V(R0f, fp0, 6)
ok(bv <= 3 / 13 + 1e-12 and bv > 3 / 13 - 0.01, f"pi/3: same for f+_6 = {bv:.6f} <= 3/13 = {3/13:.6f}")

# ---------------- Part 5: near-merges ----------------
print("Part 5. near-merge word pairs (mpmath)")
mp.mp.dps = 60
def Dco(u, v):
    T = sum(u); c = [0] * (T + 1); S = 0
    for i, a in enumerate(u): S += a; c[T - S] += 3 ** i
    S = 0
    for i, a in enumerate(v): S += a; c[T - S] -= 3 ** i
    return c
for name, p, q, R, u, v in [("5pi/6", 5, 6, 0.905, (4, 2, 1, 4, 1, 1, 6, 1, 1, 1, 4, 2, 5, 1, 1), (1, 2, 1, 1, 4, 1, 1, 2, 1, 4, 2, 5, 2, 2, 6)),
                            ("pi/6", 1, 6, 0.92, (1, 1, 1, 71, 1, 5, 9, 1, 8, 1, 4, 1), (72, 1, 4, 1, 3, 3, 1, 7, 1, 1, 8, 2)),
                            ("5pi/6", 5, 6, 0.903, (1, 1, 71, 1, 8, 3, 2, 2, 5, 2, 5, 1, 1), (68, 2, 1, 3, 1, 3, 5, 2, 3, 5, 2, 2, 6)),
                            ("pi/6", 1, 6, 0.919, (6, 2, 4, 3, 1, 1, 1, 8, 1, 4, 1), (1, 2, 1, 2, 4, 2, 8, 1, 1, 8, 2)),
                            ("pi/4", 1, 4, 0.9303, (80, 1, 1, 2, 1, 3, 2, 1, 5, 1, 8, 1, 4, 1), (1, 1, 70, 3, 2, 1, 1, 7, 6, 1, 1, 1, 7, 9))]:
    assert len(u) == len(v) and sum(u) == sum(v) and u[-1] != v[-1]
    c = Dco(u, v)
    f = lambda z: sum(ck * z ** k for k, ck in enumerate(c)); fp = lambda z: sum(k * ck * z ** (k - 1) for k, ck in enumerate(c) if k)
    zz = mp.mpf(R) * mp.expjpi(mp.mpf(p) / q)
    for _ in range(80): zz -= f(zz) / fp(zz)
    off = abs(mp.arg(zz) - mp.pi * p / q)
    bound = (mp.mpf(3) / 4) ** (mp.mpf(1) / q)
    ok(abs(f(zz)) < 1e-40 and off < 1e-7 and abs(zz) < bound,
       f"{name}: L = {len(u)}, T = {sum(u)}: root |z| = {mp.nstr(abs(zz), 10)}, |arg z - {name}| = {mp.nstr(off, 2)} < 1e-7, below the scaling bound {mp.nstr(bound, 10)}")

# ---------------- Part 6: root scan ----------------
if TB:
    print(f"Part 6. root scan, T <= {TB}")
    DIRS = {'pi/6': (1, 6), 'pi/4': (1, 4), 'pi/3': (1, 3), 'pi/2': (1, 2), '2pi/3': (2, 3), '3pi/4': (3, 4), '5pi/6': (5, 6)}
    DEL = (1e-6, 0.01, 0.05)
    best = {(k, dl): 9.0 for k in DIRS for dl in DEL}
    def comps(T):
        for m in range(1 << (T - 1)):
            w, c = [], 1
            for i in range(T - 1):
                if m >> i & 1: w.append(c); c = 1
                else: c += 1
            w.append(c); yield tuple(w)
    npairs = 0
    for T in range(2, TB + 1):
        byL = {}
        for w in comps(T): byL.setdefault(len(w), []).append(w)
        for L, ws in byL.items():
            if L < 2: continue
            for x, y in itertools.combinations(ws, 2):
                if x[-1] == y[-1]: continue
                c = np.zeros(T); S = 0
                for k, a in enumerate(x): S += a; c[T - S] += 3 ** k
                S = 0
                for k, a in enumerate(y): S += a; c[T - S] -= 3 ** k
                npairs += 1
                for zr in np.roots(np.trim_zeros(c[::-1], 'f')):
                    az = abs(zr)
                    if az < 1e-9: continue
                    ar = abs(cmath.phase(zr))
                    for kname, (p, q) in DIRS.items():
                        e = abs(ar - math.pi * p / q)
                        for dl in DEL:
                            if e <= dl and az < best[(kname, dl)]: best[(kname, dl)] = az
    print(f"  {npairs} pairs")
    LB = {'pi/6': 0.917, 'pi/4': 0.9302, 'pi/3': 0.75 ** (1 / 3), 'pi/2': 0.75 ** 0.5, '2pi/3': 0.905, '3pi/4': 0.9305, '5pi/6': 0.9025}
    for kname, (p, q) in DIRS.items():
        row = "  ".join(f"|arg-phi|<={dl:g}: {best[(kname, dl)]:.5f}" for dl in DEL)
        ok(best[(kname, 1e-6)] > LB[kname], f"{kname:6s} lower bound {LB[kname]:.5f}, scaling bound {0.75 ** (1 / q):.5f} | {row}")
print("ALL CHECKS PASSED" if not FAILS else f"{len(FAILS)} FAILURES: {FAILS}")
