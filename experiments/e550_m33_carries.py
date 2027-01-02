"""e550 (was check_m33.py) -- exact checks for paper/drafts_m33_carries.md ("no order-3 base-3 tangent pair has span 39 or 40").

Every finite claim of the draft is recomputed here in exact integer/Fraction arithmetic.
Sections:
  [G]  generic lemmas on genuine tangent pairs (span 63 order 3; span 149 order 4): annihilation with the
       test polynomial, the budget identity, orientation lemma d_i = (h_i - l_i)/2, carry recursion and
       carry bound, Theorem F's upper side.  (non-vacuity: the lemmas do NOT kill genuine pairs)
  [39] every table / set / inequality used in the proof of Theorem 1 (N = 39)
  [40] every table / set / inequality used in the proof of Theorem 2 (N = 40)
  [X]  independent cross-check (NOT the proof): a top-down tree that applies only the generic rules of
       Section 1 of the draft, with exact closure at the bottom; must find nothing at N = 39, 40.
  [W]  wrong variants that must fail.
Usage: python3 e550_m33_carries.py [N ...]        (prints PASS lines; any failure raises AssertionError)
"""
from fractions import Fraction as F
from math import comb
import itertools, sys

OK = []
def ok(cond, msg):
    assert cond, "FAIL: " + msg
    OK.append(msg)
    print("PASS", msg)

def Tj(x, y, j):
    return sum(3**i * ((-1)**x[i] * comb(x[i], j) - (-1)**y[i] * comb(y[i], j)) for i in range(len(x)))

def is_pair(x, y, k):
    return (len(x) == len(y) and all(a < b for a, b in zip(x, x[1:])) and all(a < b for a, b in zip(y, y[1:]))
            and x[0] >= 1 and y[0] >= 1 and x[0] != y[0] and x[-1] != y[-1]
            and all(Tj(x, y, j) == 0 for j in range(k + 1)))

def T3(X): return 4 * X**3 - 3 * X

def make(N):
    """test polynomial R_N = sigma * T_3((2x - N)/(N - 2)), sigma = -(-1)^N, normalised so that the
    identity reads sum_{i<t} 3^{i-t} eps_i (R(x_i) - R(y_i)) = J when x_t = N, y_t = N - 2."""
    sig = -((-1) ** N)
    R = lambda x: sig * T3(F(2 * x - N, N - 2))
    J = F(36, N - 2) + F(64, (N - 2) ** 3)       # T3(1+s) - T3(1-s) = 18 s + 8 s^3, s = 2/(N-2)
    return R, J

def carries(x, y):
    """d_i = eps_i (x_i - y_i)/2 and g_L = sum_{i<=L} 3^{i-L-1} d_i (exact), L = 0..t."""
    t = len(x) - 1
    d = [(-1)**x[i] * (x[i] - y[i]) // 2 for i in range(t + 1)]
    g = [F(sum(3**i * d[i] for i in range(L + 1)), 3**(L + 1)) for L in range(t + 1)]
    return d, g

# ---------------------------------------------------------------- [G] generic lemmas on genuine pairs
def part(a):
    return list(itertools.accumulate(a))
genuine = [
    (part((1, 15, 2, 13, 21, 9)), part((19, 3, 32, 1, 7, 1)), 3),           # M_3(3) = 63 minimal pair
] + [((1, 16, c, 26, 29, 39, 64, 82, 105, 145, 147), (19, 22, c, 32, 67, 87, 96, 102, 125, 135, 149), 4)
     for c in (23, 24, 25)]                                                 # M_3(4) = 149 pairs (order >= 3)
for x, y, k in genuine:
    x, y = list(x), list(y)
    ok(is_pair(x, y, k), f"[G] genuine pair of order {k}, span {max(x[-1], y[-1])}")
    if x[-1] < y[-1]: x, y = y, x                                           # normalise x_t = N
    N = x[-1]; t = len(x) - 1
    ok(y[-1] == N - 2, f"[G] span {N}: top gap is 2")
    R, J = make(N)
    # annihilation by a cubic (identity used in Section 1)
    S = sum(3**i * (-1)**x[i] * (R(x[i]) - R(y[i])) for i in range(t + 1))
    ok(S == 0, f"[G] span {N}: sum 3^i eps_i (R(x_i)-R(y_i)) = 0 exactly")
    D = [(-1)**x[i] * (R(x[i]) - R(y[i])) for i in range(t)]
    ok(sum(F(3**i, 3**t) * D[i] for i in range(t)) == J, f"[G] span {N}: budget identity sum 3^(i-t) D_i = J")
    ok(all(abs(R(z)) <= 1 for z in x[:-1] + y[:-1]), f"[G] span {N}: |R| <= 1 at all lower points")
    phi = [2 - Di for Di in D]
    ok(sum(F(3**i, 3**t) * phi[i] for i in range(t)) == (1 - J) - F(1, 3**t), f"[G] span {N}: deficit identity")
    d, g = carries(x, y)
    ok(all(gi.denominator == 1 for gi in g) and g[t] == 0, f"[G] span {N}: carries integral, g_t = 0")
    ok(g[t - 1] == -d[t], f"[G] span {N}: g_(t-1) = -d_t")
    ok(all(g[L - 1] == 3 * g[L] - d[L] for L in range(1, t + 1)), f"[G] span {N}: g_(L-1) = 3 g_L - d_L")
    ok(d[0] == 3 * g[0], f"[G] span {N}: d_0 = 3 g_0 (closure)")
    ok(all(4 * abs(g[L]) < max(x[L], y[L]) - 1 for L in range(t)), f"[G] span {N}: carry bound |g_L| < (M_L-1)/4")
    # orientation lemma: if D_i > 0 then d_i = (h_i - l_i)/2, h_i the R-larger point
    for i in range(t):
        if D[i] > 0:
            h, l = (x[i], y[i]) if R(x[i]) > R(y[i]) else (y[i], x[i])
            assert 2 * d[i] == h - l
        if D[i] < 0:
            h, l = (x[i], y[i]) if R(x[i]) > R(y[i]) else (y[i], x[i])
            assert 2 * d[i] == l - h
    ok(True, f"[G] span {N}: orientation lemma on every level")
    up = [s for s, seq in ((0, x), (1, y)) if min(seq) >= 19]
    ok(len(up) >= 1 and abs(x[0] - y[0]) % 18 == 0, f"[G] span {N}: Theorem F (18 | delta_0) and an upper side >= 19")

# --------------------------------------------------------------------------------- [39] Theorem 1
R, J = make(39)
kap = 1 - J
ok(J == F(49348, 50653) and kap == F(1305, 50653), "[39] J = 49348/50653, kappa = 1305/50653")
ok(F(1, 27) > kap > F(1, 81), "[39] 1/81 < kappa < 1/27, hence t >= 4")
P = {x: R(x) for x in range(1, 39)}
ok(all(P[x] == F(4 * (2*x - 39)**3 - 4107 * (2*x - 39), 50653) for x in P), "[39] P(x) = (4u^3 - 4107u)/50653, u = 2x-39")
ok(all(P[x] == -P[39 - x] for x in range(1, 39)), "[39] P(39-x) = -P(x)")
# Theorem C excludes |delta_t| >= 4 at N = 39: N > 1 + 8/(1 - cos(pi/6)); 1 - cos(pi/6) < 0.134 since 0.866^2 < 3/4
ok(F(866, 1000)**2 < F(3, 4) and 1 + F(8) / F(134, 1000) > 40, "[39] Theorem C: |delta_t| >= 4 forces N > 60")
# Step 1: level t-1
e1 = 3 * kap
hi1 = {x for x in range(2, 39) if P[x] > 1 - e1}; lo1 = {x for x in range(2, 39) if P[x] < -1 + e1}
ok(hi1 == {9, 10, 11, 12, 38} and lo1 == {27, 28, 29, 30}, f"[39] Step 1 sets: high {sorted(hi1)}, low {sorted(lo1)}")
# the brute list of admissible level-(t-1) dipoles (x <= 38, y <= 36, same parity, index >= 3 so points >= 4)
adm1 = [(a, b) for a in range(4, 39) for b in range(4, 37) if (a - b) % 2 == 0
        and 2 - (-1)**a * (P[a] - P[b]) < e1]
ok(sorted(adm1) == [(10, 28), (10, 30), (12, 28), (27, 11), (29, 9), (29, 11), (38, 28), (38, 30)],
   f"[39] Step 1 admissible dipoles {sorted(adm1)}")
for (a, b) in adm1:
    dd = (-1)**a * (a - b) // 2; gg = 3 * 1 - dd
    if (a, b) in ((38, 28), (38, 30)):
        assert gg in (-2, -1)
    else:
        assert dd <= -8 and gg >= 11 and 4 * 9 >= 37 - 1     # |g_{t-2}| < (37-1)/4 = 9 <= 11
ok(True, "[39] Step 1: only (38,28) [g=-2], (38,30) [g=-1]; others have g_(t-2) >= 11 > 9")
phi28 = 2 - (P[38] - P[28]); phi30 = 2 - (P[38] - P[30])
ok(phi28 == F(486, 50653) and phi30 == F(1450, 50653), "[39] phi_(t-1) = 486/50653 or 1450/50653")
# Step 2: level t-2
e2 = 9 * kap - 3 * phi28
ok(e2 == F(10287, 50653) and 9 * kap - 3 * phi30 < e2, "[39] eta_2 = 10287/50653 (worst case)")
hi2 = {x for x in range(2, 38) if P[x] > 1 - e2}; lo2 = {x for x in range(2, 38) if P[x] < -1 + e2}
ok(hi2 == set(range(8, 14)) and lo2 == set(range(26, 32)), f"[39] Step 2 sets: high {sorted(hi2)}, low {sorted(lo2)}")
ok(max((h - l) // 2 for h in hi2 for l in lo2 if (h - l) % 2 == 0) == -7, "[39] Step 2: d_(t-2) = (h-l)/2 <= -7")
ok(min(3 * g2 + 7 for g2 in (-2, -1)) == 1, "[39] Step 2: g_(t-3) >= 1")
# Step 3: level t-3
e3 = 27 * kap
ok(e3 == F(35235, 50653), "[39] eta_3 = 27 kappa = 35235/50653")
ok(max(P[x] for x in range(19, 31)) == P[19] and P[19] < 1 - e3 - 0 and P[19] == F(4103, 50653),
   "[39] Step 3: max P on [19,30] = P(19) = 4103/50653 < 1 - eta_3")
lo3 = {x for x in range(19, 31) if P[x] < -1 + e3}
ok(lo3 == set(range(22, 31)), f"[39] Step 3: low points in [19,30]: {sorted(lo3)}")
ok((12 - 22) // 2 == -5 and 3 * 1 + 5 == 8, "[39] Step 3: d_(t-3) <= -5, g_(t-4) >= 8")
ok(4 * 7 == 29 - 1, "[39] Step 4: |g_(t-4)| < (29-1)/4 = 7 < 8")

# --------------------------------------------------------------------------------- [40] Theorem 2
Q, J = make(40)
kap = 1 - J
ok(J == F(6506, 6859) and kap == F(353, 6859), "[40] J = 6506/6859, kappa = 353/6859")
ok(F(1, 9) > kap > F(1, 27), "[40] 1/27 < kappa < 1/9, hence t >= 3")
Qv = {x: Q(x) for x in range(1, 40)}
ok(all(Qv[x] == F(1083 * (x - 20) - 4 * (x - 20)**3, 6859) for x in Qv), "[40] Q(x) = (1083w - 4w^3)/6859, w = x-20")
ok(all(Qv[x] == -Qv[40 - x] for x in range(1, 40)), "[40] Q(40-x) = -Q(x)")
ok(1 + F(8) / F(134, 1000) > 41, "[40] Theorem C: top gap 2")
num = {x: Qv[x] * 6859 for x in Qv}
ok(min(num[x] for x in range(19, 35)) == num[19] == -1079, "[40] min of Q on [19,34] is Q(19) = -1079/6859")
# level t-1 (index >= 2, points >= 3)
e1 = 3 * kap
hi1 = {x for x in range(3, 40) if Qv[x] > 1 - e1}; lo1 = {x for x in range(3, 40) if Qv[x] < -1 + e1}
ok(hi1 == set(range(27, 33)) and lo1 == set(range(8, 14)) | {39}, f"[40] L(t-1) sets high {sorted(hi1)} low {sorted(lo1)}")
adm1 = [(a, b) for a in range(3, 40) for b in range(3, 38) if (a - b) % 2 == 0 and 2 - (-1)**a * (Qv[a] - Qv[b]) < e1]
for (a, b) in adm1:
    dd = (-1)**a * (a - b) // 2; gg = 3 * (-1) - dd
    if a == 39: assert b in (27, 29, 31)
    else: assert gg <= -10
ok(sorted(b for a, b in adm1 if a == 39) == [27, 29, 31], "[40] L(t-1): (39,27|29|31), other dipoles have g_(t-2) <= -10 < -9")
ph = {b: 2 - (Qv[39] * (-1) + Qv[b]) for b in (27, 29, 31)}    # D = eps(Q(39)-Q(b)) with eps = -1
ph = {b: 2 - (-(Qv[39] - Qv[b])) for b in (27, 29, 31)}
ok(ph == {27: F(650, 6859), 29: F(28, 6859), 31: F(270, 6859)}, "[40] phi_(t-1) = 650, 28, 270 (/6859)")
gt2 = {27: 3, 29: 2, 31: 1}
ok(all(gt2[b] == -3 - (b - 39) // 2 for b in gt2), "[40] g_(t-2) = 3, 2, 1")
# ---- case t = 3
B3 = kap - F(1, 27)
ok(B3 == F(2672, 185193), "[40,t=3] budget kappa - 1/27 = 2672/185193")
ok(ph[27] / 3 > B3 and ph[29] / 3 < B3 and ph[31] / 3 < B3, "[40,t=3] y_2 = 27 over budget")
r29 = B3 - ph[29] / 3; r31 = B3 - ph[31] / 3
ok(r29 == F(2420, 185193) and r31 == F(242, 185193), "[40,t=3] remaining budgets")
# y_2 = 31: level 1 (points >= 2, x <= 38, y <= 30)
adm = [(a, b) for a in range(2, 39) for b in range(2, 31) if (a - b) % 2 == 0 and 2 - (-1)**a * (Qv[a] - Qv[b]) < 9 * r31]
ok(sorted(adm) == [(11, 29), (30, 10)], f"[40,t=3] y_2=31: level 1 in {sorted(adm)}")
for (a, b) in adm:
    g0 = 3 * 1 - (-1)**a * (a - b) // 2
    assert g0 in (-6, -7) and 2 * 3 * abs(g0) > max(a, b) - 2     # |delta_0| = 6|g_0| > max point - 1
ok(True, "[40,t=3] y_2=31: g_0 in {-6,-7}, |delta_0| = 6|g_0| >= 36 too large")
# y_2 = 29: level 1 (x <= 38, y <= 28)
adm = [(a, b) for a in range(2, 39) for b in range(2, 29) if (a - b) % 2 == 0 and 2 - (-1)**a * (Qv[a] - Qv[b]) < 9 * r29]
g0s = {(a, b): 3 * 2 - (-1)**a * (a - b) // 2 for (a, b) in adm}
ok(all(-6 <= v <= -1 for v in g0s.values()), "[40,t=3] y_2=29: g_0 in [-6,-1]")
surv = [ab for ab, v in g0s.items() if v % 3 == 0 and 6 * abs(v) <= max(ab) - 2]
ok(sorted(surv) == [(28, 10), (30, 12)], f"[40,t=3] y_2=29: after Theorem F only {sorted(surv)}")
for (a, b) in surv:
    phi1 = 2 - (-1)**a * (Qv[a] - Qv[b])
    rem = 27 * (r29 - phi1 / 9)
    best = max((-1)**(y0 + 18) * (Qv[y0 + 18] - Qv[y0]) for y0 in range(1, b, 2))
    assert best == 1 - Qv[19] and best < 2 - rem
ok(True, "[40,t=3] level 0 = (y0+18, y0), D_0 <= 1 - Q(19) < 2 - eta_0: over budget")
# ---- case t >= 4
e2 = {b: 9 * kap - 3 * ph[b] for b in ph}
ok(e2 == {27: F(1227, 6859), 29: F(3093, 6859), 31: F(2367, 6859)}, "[40] eta_2 per y_(t-1)")
ok({x for x in range(2, 39) if Qv[x] > 1 - e2[29]} == {2} | set(range(24, 35))
   and {x for x in range(2, 39) if Qv[x] < -1 + e2[29]} == set(range(6, 17)) | {38}, "[40] level t-2 candidate sets (eta_2 max)")
# level t-2 list with the stated exclusions (index >= 2 so points >= 3 ; y <= y_(t-1) - 1 ; x <= 38)
L2 = {}
for b1 in (27, 29, 31):
    for a in range(3, 39):
        for b in range(3, b1):
            if (a - b) % 2: continue
            Dv = (-1)**a * (Qv[a] - Qv[b])
            if 2 - Dv < e2[b1]:
                h, l = (a, b) if Qv[a] > Qv[b] else (b, a)
                assert 24 <= h <= 34 and 6 <= l <= 16, (b1, a, b)
                g3 = 3 * gt2[b1] - (h - l) // 2
                L2[(b1, a, b)] = g3
ok(max(L2.values()) <= 1, "[40] level t-2: h in [24,34], l in [6,16], g_(t-3) <= 1 always")
small = sorted(k for k, v in L2.items() if v >= 0)
ok(small == [(27, 28, 10), (27, 28, 12), (27, 30, 12), (29, 13, 25), (29, 15, 27), (29, 24, 12), (29, 26, 14), (29, 28, 16)],
   f"[40] nodes with g_(t-3) in {{0,1}}: {small}")
ok(L2[(27, 28, 12)] == 1 and all(L2[k] == 0 for k in small if k != (27, 28, 12)), "[40] only (28,12) has g = 1")
# level t-3 lemma: a = 2 excluded when t = 4 (budget 27 kappa - 1/3)
ok(Qv[2] - (2 - (27 * kap - F(1, 3))) < Qv[19] and max(Qv[x] for x in range(3, 16)) < Qv[19] + 2 - 27 * kap,
   "[40] level t-3: the lower point cannot be the Q-high one")
ok(all(not (b < 2 * a - 14) for a in range(2, 16) for b in range(19, 35)), "[40] level t-3: g_(t-3) <= -1 impossible")
# the eight nodes
def eta3(k):
    b1, a, b = k
    phi2 = 2 - (-1)**a * (Qv[a] - Qv[b])
    return 27 * kap - 9 * ph[b1] - 3 * phi2
for k in small:
    b1, xa, ya = k
    h, l = (xa, ya) if Qv[xa] > Qv[ya] else (ya, xa)
    up_is_x = (h == xa)
    g3 = L2[k]; E3 = eta3(k)
    surv = []
    for a in range(2, l):            # lower-side point
        for b in range(19, h):       # upper-side point
            if (a - b) % 2: continue
            x3, y3 = (b, a) if up_is_x else (a, b)
            Dv = (-1)**x3 * (Qv[x3] - Qv[y3])
            if not (2 - Dv < E3): continue
            g4 = 3 * g3 - (-1)**x3 * (x3 - y3) // 2
            if not (4 * abs(g4) < b - 2): continue
            surv.append(((x3, y3), g4))
    if k == (27, 28, 12):
        ok(surv == [((26, 10), -5)], f"[40] node {k}: level t-3 forced to (26,10), g_(t-4) = -5")
    else:
        ok(surv == [], f"[40] node {k}: no admissible level t-3")
# the chain under (26,10): upper side x, lower y; x_(t-4) <= 25, y_(t-4) <= 9, g_(t-4) = -5
ok((3 * -5) % 9 != 0, "[40] chain: t-4 = 0 impossible (d_0 = -15, 9 does not divide)")
lv4 = [(xx, yy) for xx in range(19, 26) for yy in range(2, 10) if (xx - yy) % 2 == 0
       and 4 * abs(-15 - (-1)**xx * (xx - yy) // 2) < xx - 2]
ok(sorted(lv4) == [(23, 3), (25, 3), (25, 5)], f"[40] chain level t-4: {sorted(lv4)}")
for (xx, yy) in lv4:
    g5 = -15 - (-1)**xx * (xx - yy) // 2
    assert (3 * g5) % 9 != 0
    lv5 = [(u, v) for u in range(19, xx) for v in range(2, yy) if (u - v) % 2 == 0
           and 4 * abs(3 * g5 - (-1)**u * (u - v) // 2) < u - 2]
    for (u, v) in lv5:
        g6 = 3 * g5 - (-1)**u * (u - v) // 2
        assert (u, v) == (23, 3) and (xx, yy) == (25, 5) and g6 == -5
        assert (3 * g6) % 9 != 0
        lv6 = [(p, q) for p in range(19, u) for q in range(2, v) if (p - q) % 2 == 0
               and 4 * abs(3 * g6 - (-1)**p * (p - q) // 2) < p - 2]
        assert lv6 == []
ok(True, "[40] chain dies: levels t-5, t-6 leave only (23,3) under (25,5), then nothing; every bottom fails Theorem F")

# --------------------------------------------------------------------------------- [Q] numbers quoted in the draft
q = {x: Qv[x] * 6859 for x in Qv}
ok([13718 - 6859 * e2[b] for b in (27, 29, 31)] == [12491, 10625, 11351], "[Q] level t-2 thresholds 12491, 10625, 11351")
ok(q[27] - q[13] == 12418 and q[26] - q[10] == 12464 and q[30] - q[14] == 12464 and q[24] - q[14] == 9710,
   "[Q] tight pairs 12418, 12464, 12464, 9710")
ok([eta3(k) * 6859 for k in [(27, 28, 10), (29, 13, 25), (29, 24, 12), (29, 26, 14), (27, 28, 12), (29, 28, 16)]]
   == [2865, 1497, 201, 1929, 2223, 201], "[Q] eta_3 numerators 2865, 1497, 201, 1929, 2223, 201")
ok(6859 - 1929 == 4930 and q[25] == 4915 and q[26] - (13718 - 2223) == -5861, "[Q] 4930 vs 4915, -5861")
ok(1 - Qv[19] == F(7938, 6859) and float(2 - 27 * (F(2420, 185193) - F(272, 6859) / 9)) > 1.766, "[Q] t=3: 7938/6859 and 1.766")
ok(1 - make(39)[0](37) > F(45, 100) and F(1, 3) * 0 + 3 * (1 - make(39)[1]) < F(8, 100), "[Q] N=39: phi(37 as high) > 0.45, budget 3 kappa < 0.08")
ok(Qv[19] + 2 - 27 * kap > F(45, 100) and Qv[3] < F(19, 100) and Qv[2] - (2 - 27 * kap + F(1, 3)) < Qv[19],
   "[Q] N=40 Step 3 numbers 0.45, Q(3) < 0.19, a = 2 case")

# --------------------------------------------------------------------------------- [X] cross-check
def step_ok(N, R, kap, used, g, up, depth, xi, yi, last):
    """the generic pruning rules of the draft, Section 1, for adding level (xi, yi) at depth+1 below the current
    level; returns (ok, new_used, new_g, new_up).  last=True means (xi, yi) is claimed to be level 0."""
    if (xi - yi) % 2: return (False,) * 4
    eps = (-1)**xi
    nu = used + F(1, 3**(depth + 1)) * (2 - eps * (R(xi) - R(yi)))
    if nu >= kap: return (False,) * 4                                   # budget (B)
    gn = 3 * g - eps * (xi - yi) // 2                                   # carry recursion
    nup = tuple(s for s in up if (xi if s == 0 else yi) >= 19)          # Theorem F upper side
    if not nup: return (False,) * 4
    if not last:
        if min(xi, yi) == 1: return (False,) * 4                        # a point 1 is at level 0
        if 4 * abs(gn) >= max(xi, yi) - 2: return (False,) * 4          # carry bound for g at the next level
    return True, nu, gn, nup

def passes(x, y):
    """walk a genuine pair top-down through step_ok (non-vacuity control)."""
    if x[-1] < y[-1]: x, y = y, x
    N = x[-1]; t = len(x) - 1
    R, J = make(N); kap = 1 - J
    used, g, up = F(0), -((-1)**N), (0, 1)
    for depth, i in enumerate(range(t - 1, -1, -1)):
        r = step_ok(N, R, kap, used, g, up, depth, x[i], y[i], i == 0)
        if not r[0]: return False
        _, used, g, up = r
    return g == 0 and used == kap - F(1, 3**t)

def tree(N):
    R, J = make(N); kap = 1 - J
    found = []; nodes = [0]
    def rec(xs, ys, used, g, up, depth):
        nodes[0] += 1
        for xi in range(1, xs[0]):
            for yi in range(1, ys[0]):
                for last in (True, False):
                    r = step_ok(N, R, kap, used, g, up, depth, xi, yi, last)
                    if not r[0]: continue
                    _, nu, gn, nup = r
                    X, Y = [xi] + xs, [yi] + ys
                    if last:
                        if gn == 0 and xi != yi and nu == kap - F(1, 3**(depth + 1)) and is_pair(X, Y, 3):
                            found.append((X, Y))
                    else:
                        rec(X, Y, nu, gn, nup, depth + 1)
    rec([N], [N - 2], F(0), -((-1)**N), (0, 1), 0)
    return found, nodes[0]
for x, y, k in genuine:
    ok(passes(list(x), list(y)), f"[X] control: genuine pair of span {max(x[-1], y[-1])} passes every pruning rule")
TREE_N = [int(a) for a in sys.argv[1:]] or [39, 40, 41]
for N in TREE_N:
    f, n = tree(N)
    ok(f == [], f"[X] cross-check tree at N = {N}: no order-3 pair ({n} nodes)")

# --------------------------------------------------------------------------------- [W] wrong variants
x, y = part((1, 15, 2, 13, 21, 9)), part((19, 3, 32, 1, 7, 1))
ok(not all(4 * 2 * abs(gg) < max(x[L], y[L]) - 1 for L, gg in enumerate(carries(x, y)[1][:-1])),
   "[W] wrong carry bound |g_L| < (M_L-1)/8 is violated by the genuine span-63 pair (must fail: it does)")
Rw, Jw = make(63)
ok(sum(F(3**i, 3**5) * (-1)**x[i] * (Rw(x[i]) - Rw(y[i])) for i in range(5)) != Jw - F(1, 3**5),
   "[W] wrong budget identity (J replaced by J - 3^-t) fails on the genuine pair")
# wrong variant of the key step: without parity (free signs) Step 1 at N = 39 admits (38, 29)
R39, J39 = make(39)
free = [(a, b) for a in (38,) for b in range(4, 37) for e in (1, -1) if 2 - e * (R39(a) - R39(b)) < 3 * (1 - J39)]
ok((38, 29) in free, "[W] dropping the parity tie, Step 1 admits (38,29): parity is used")
# orders 1 and 2: the same kind of tree must find the known minimal spans 8 and 21? (sanity of is_pair)
ok(is_pair([1, 6], [7, 8], 1) and not is_pair([1, 6], [7, 8], 2), "[W] is_pair sanity: (1,6)|(7,8) is order 1, not 2")
ok(is_pair([19, 30, 39, 40], [1, 12, 29, 38], 2) and Tj([19, 30, 39, 40], [1, 12, 29, 38], 3) == 174,
   "[W] (19,30,39,40)|(1,12,29,38) is an order-2 pair of span 40 with T_3 = 174 (the t = 3 budget is what kills it)")
print(len(OK), "checks passed")
