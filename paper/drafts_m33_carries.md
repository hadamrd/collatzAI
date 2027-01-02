# Homework IV.3, test case: no order-3 tangent pair of span 39 or 40

*DRAFT (lab worker, 2027-01-02), not yet reviewed. Notation of `paper/tangent_pairs_course.md`, Chapter II
(base q = 3, order k = 3). Labels as in CLAUDE.md §2. Check script: `experiments/e550_m33_carries.py` (125 exact checks,
all PASS; every finite claim below is recomputed there). Nothing here bears on the Collatz conjecture.*

## 0. Summary

- **Theorem 1 (PROVED, paper).** No base-3 tangent pair of order 3 has span N = 39.
- **Theorem 2 (PROVED, paper).** No base-3 tangent pair of order 3 has span N = 40.
- **Corollary (PROVED, paper).** With Theorem C⁺ (LEAN, `TangentCPlus.M3_cplus`: N ≥ 4k² + 3 = 39),
  **M_3(3) ≥ 41 > 39.57.** No exhaustive search is used. The true value is 63 (VERIFIED, exhaustive).
- **Ingredients.** All of them are LEAN-checked inputs or elementary:
  - the C⁺ test polynomial, turned into an exact *deficit budget*;
  - the integer grid and the parity tie;
  - the **linear carry** g_L. It is computed exactly from the top and bounded from the bottom, in the two-sided way of
    the splitting lemma II.6.1;
  - **Theorem F** (the level-0 carry congruence 18 | δ_0). It is used as "one whole side lies in [19, N]" and, at
    N = 40, as 9 | d_0.
  - The higher carry congruences (Lemma IV.6.3 at L ≥ 1, j ≥ 2) are **not** used.
- **Mechanism, in one line (heuristic, not a lemma; review).** The budget pins the top three levels near the Chebyshev extrema. Near-extremal levels
  all push the linear carry in the same direction (orientation lemma). So the carry grows like g ↦ 3g + c, and it
  exits the window |g_L| < (M_L − 1)/4 within two levels.
- **Honest comparison with the relaxations (INFERENCE from labelled numbers).**
  - The plain real relaxation has a feasible point of span 39.567 (e493, VERIFIED). So no argument valid for real
    points can prove more than N ≥ 39.567, which rounds to N ≥ 40 for integers. Theorem 1 alone therefore only
    *matches* the rounded relaxation. **Theorem 2 is the part that beats it.**
  - The parity-shadow relaxation (feasible 40.347) and the relaxation with Theorem F forced (40.8, LOG) would both
    round to 41 if their minima were proved. M_3(3) ≥ 41 only matches those; beating them needs M_3(3) ≥ 42.
- **Computer cross-check (VERIFIED, not part of the proof).** A top-down tree that applies only the generic rules of
  §1, with exact closure at the bottom, dies at N = 39, 40, 41 (21, 62 and 180 nodes). Extra runs die at N = 42 (942 nodes) and N = 43 (10 935 nodes). So the same rules give
  M_3(3) ≥ 44 computer-assisted (a pruned search with proven rules, so a CHECK here, not the homework answer). A human write-up of N = 41 is the next step (§5).

## 1. Set-up and the five generic lemmas

**Definitions.** A tangent pair of order 3 is two strictly increasing sequences of positive integers
x_0 < … < x_t and y_0 < … < y_t with x_0 ≠ y_0, x_t ≠ y_t and T_j = Σ_i 3^i((−1)^{x_i}C(x_i, j) − (−1)^{y_i}C(y_i, j)) = 0
for j = 0, 1, 2, 3. Its span is N = max(x_t, y_t). Swapping x and y negates every T_j, so we may assume x_t = N.

**Inputs.**
- (L1) Parity coupling: x_i ≡ y_i mod 2, so ε_i := (−1)^{x_i} = (−1)^{y_i}. *LEAN, `TangentPair.parity_coupling`.*
- (L2) Annihilation: Σ_i 3^i ε_i (R(x_i) − R(y_i)) = 0 for every real polynomial R of degree ≤ 3. *LEAN,
  `TangentPair.annihilate`.*
- (L3) Theorem F: 18 | δ_0 = x_0 − y_0. *LEAN, `TangentLucas.thmF`.*
- (L4) Theorem C: N > 1 + 2|δ_t|/(1 − cos(π/6)). *LEAN, `TangentCheb.thmC` with `annihilate`; paper Theorem II.3.1.*
  - If |δ_t| ≥ 4 this gives N > 60, since 1 − cos(π/6) < 0.134 (because 0.866² < 3/4) [check].
  - So for N ≤ 60 the top gap is 2: x_t = N and y_t = N − 2.
- (L5) Theorem C⁺: N ≥ 39. *LEAN, `TangentCPlus.M3_cplus`.*
- (I) Index bound: x_i, y_i ≥ i + 1 (strictly increasing positive integers). In particular a point equal to 1 can only
  sit at level 0, and a point equal to 2 only at level ≤ 1.

Write d_i := ε_i(x_i − y_i)/2. This is an integer by (L1), and |d_i| = |x_i − y_i|/2.

**Lemma B (deficit budget). PROVED (paper), elementary.** Let N ≤ 60, x_t = N, y_t = N − 2. Put
σ = −(−1)^N and R(x) = σ·T_3((2x − N)/(N − 2)), with T_3(X) = 4X³ − 3X. Put D_i = ε_i(R(x_i) − R(y_i)) and
φ_i = 2 − D_i. Then for every i < t, |D_i| ≤ 2 and φ_i ∈ [0, 4], and

  Σ_{i<t} 3^{i−t} φ_i = κ − 3^{−t},  κ := 1 − J,  J := 36/(N − 2) + 64/(N − 2)³.

In particular 3^t ≥ 1/κ (equality is impossible here, κ ≠ 3^{−t}), and for each i < t, φ_i < 3^{t−i}(κ − Σ_{t>j>i} 3^{j−t}φ_j).

*Proof.*
1. The points of the levels i < t lie in [1, N − 1], because x_i ≤ N − 1 and y_i ≤ N − 3. The affine map
   x ↦ (2x − N)/(N − 2) sends [1, N − 1] onto [−1, 1], so |R| ≤ 1 there and |D_i| ≤ 2.
2. Apply (L2) to R. The top term is 3^t ε_t (R(N) − R(N − 2)) = 3^t·(−1)^N·σ·(T_3(1 + s) − T_3(1 − s)) = −3^t J,
   with s = 2/(N − 2) and T_3(1 + s) − T_3(1 − s) = 18s + 8s³ = J.
3. So Σ_{i<t} 3^{i−t} D_i = J. Subtract this from Σ_{i<t} 3^{i−t}·2 = 1 − 3^{−t}. ∎

(This is the C⁺ argument of drafts_parity_bound §1, kept as an identity instead of an inequality.)

**Lemma O (orientation). PROVED (paper), elementary.** If D_i > 0, let h_i be the point of level i at which R is larger,
and l_i the other point. Then d_i = (h_i − l_i)/2.
*Proof.*
- If ε_i = 1, then R(x_i) > R(y_i), so h_i = x_i and d_i = (x_i − y_i)/2.
- If ε_i = −1, then R(x_i) < R(y_i), so h_i = y_i and d_i = −(x_i − y_i)/2 = (y_i − x_i)/2. ∎

The content: which of the two points is "high" is decided by the *values* of R, not by the side x or y. So a
near-extremal level whose high point lies to the left of its low point always has d_i < 0, whatever its parity.

**Lemma K (linear carry, two-sided). PROVED (paper), elementary.** Put g_L := Σ_{i≤L} 3^{i−L−1} d_i for
−1 ≤ L ≤ t, and M_L := max(x_L, y_L). Then:
1. g_{−1} = 0 and g_t = 0 (this is T_1 = 2Σ_i 3^i d_i = 0), so d_0 = 3g_0 and g_{t−1} = −d_t;
2. g_{L−1} = 3g_L − d_L;
3. |g_L| < (M_L − 1)/4 for 0 ≤ L ≤ t.

*Proof.* Items 1 and 2 are bookkeeping. For item 3: for i ≤ L both points lie in [1, M_L], so |d_i| ≤ (M_L − 1)/2, and
Σ_{i≤L} 3^{i−L−1} < 1/2. ∎

The g_L are the linear carries of Lecture II.6. They are integers (Lemma IV.6.3, j = 1), but integrality of g is never
needed below; integrality of d is. The top-down recursion (item 2) computes g_L exactly from the levels above L. The
bound (item 3) is a prefix bound. So this is the splitting-lemma device (II.6.1) used as an inequality. It is valid
for real points too.

**Lemma U (upper side). PROVED (paper), from (L3).** One of the two sequences has all its points ≥ 19.
*Proof.* |x_0 − y_0| ≥ 18 and both are ≥ 1, so max(x_0, y_0) ≥ 19, and that sequence increases. ∎

Call that sequence the **upper side**. If some level has a point < 19, the other sequence is the upper side.

## 2. Theorem 1: span 39 is impossible

Let N = 39, so x_t = 39 and y_t = 37 (by (L4)), ε_t = −1 and d_t = −1, hence g_{t−1} = 1. Here
R(x) = P(x) = p(x)/50653, with p(x) = 4u³ − 4107u and u = 2x − 39 [check]. P(39 − x) = −P(x). We have J = 49348/50653
and κ = 1305/50653 [check].

The values of p needed (all from the one formula; full table in the script):

| x | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 19 | 21 | 22 | 25 | 26 | 27 | 28 | 29 | 30 | 31 | 32 | 38 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| p(x) | 40175 | 45793 | 49203 | 50597 | 50167 | 48105 | 44603 | 39853 | 4103 | −12213 | −20035 | −39853 | −44603 | −48105 | −50167 | −50597 | −49203 | −45793 | −40175 | 50653 |

**Step 0 (t ≥ 4).** 27·1305 = 35235 < 50653, so κ < 1/27. Lemma B then forces 3^t ≥ 1/κ > 27, so t ≥ 4. By (I),
levels t − 1, t − 2 and t − 3 have index ≥ 3, 2 and 1, so their points are ≥ 4, ≥ 3 and ≥ 2.

**Step 1 (level t − 1 is (38, 28) or (38, 30)).** Lemma B gives φ_{t−1} < 3κ, so P(h) > 1 − 3κ = 46738/50653 and
P(l) < −46738/50653 at level t − 1. On [2, 38] this means h ∈ {9, 10, 11, 12, 38} and l ∈ {27, 28, 29, 30} [check].
- *If h = 38.* Then 38 = x_{t−1}, because y_{t−1} ≤ 36. By parity l = y_{t−1} ∈ {28, 30}. Then d_{t−1} = (38 − l)/2 ∈ {5, 4}
  and g_{t−2} = 3 − d_{t−1} ∈ {−2, −1}.
- *If h ≤ 12.* Then l ≥ 27, so d_{t−1} = (h − l)/2 ≤ −15/2, i.e. d_{t−1} ≤ −8, and g_{t−2} = 3 − d_{t−1} ≥ 11. But
  M_{t−2} ≤ 37, so Lemma K gives |g_{t−2}| < 9. Contradiction.

The two survivors have φ_{t−1} = 1 + P(l) = 486/50653 (l = 28) or 1450/50653 (l = 30).

**Step 2 (level t − 2: high point in [8, 13], low point in [26, 31]).** Lemma B gives
φ_{t−2} < 9κ − 3φ_{t−1} ≤ 10287/50653 =: η_2. So P(h) > 40366/50653 and P(l) < −40366/50653. The level-(t − 2) points
are ≤ 37 and ≥ 3, so h ∈ [8, 13] and l ∈ [26, 31] [check].
- Same parity gives l − h ≥ 14, so by Lemma O d_{t−2} = (h − l)/2 ≤ −7.
- Lemma K gives g_{t−3} = 3g_{t−2} − d_{t−2} ≥ 3·(−2) + 7 = 1.
- Since h_{t−2} ≤ 13 < 19, Lemma U says the upper side is the side of l_{t−2}.

**Step 3 (level t − 3).** Let a be its point on the side of h_{t−2}, so 2 ≤ a ≤ 12, and b its point on the upper side, so
19 ≤ b ≤ l_{t−2} − 1 ≤ 30. Lemma B gives φ_{t−3} < 27κ = 35235/50653. So the high point has P > 15418/50653 and the low
point has P < −15418/50653.
- On [19, 30] the maximum of P is P(19) = 4103/50653 < 15418/50653 [check]. So b is the low point and a the high point.
- P(b) < −15418/50653 with 19 ≤ b ≤ 30 forces b ≥ 22, since p(21) = −12213 [check].
- By Lemma O, d_{t−3} = (a − b)/2 ≤ (12 − 22)/2 = −5. So g_{t−4} = 3g_{t−3} − d_{t−3} ≥ 3 + 5 = 8.

**Step 4 (the carry leaves its window).** Level t − 4 exists (t ≥ 4). Its points are ≤ a − 1 ≤ 11 on one side and
≤ b − 1 ≤ 29 on the other, so M_{t−4} ≤ 29 and Lemma K gives |g_{t−4}| < 7. This contradicts g_{t−4} ≥ 8. ∎

*Remarks.*
- Theorem F is used once, in Step 3, to put b ≥ 19. The cross-check tree without it still dies at N = 39 (VERIFIED),
  but this short proof needs it.
- Integrality enters through the discrete sets of Steps 1–3. The strongest instance is that 38 is pinned exactly:
  putting the high point at 37 instead costs φ ≥ 1 − P(37) = 0.45, against a budget of 3κ = 0.077. Parity enters in
  Steps 1 and 2.
- Step 1's second branch is killed by the carry alone, so the borderline pair (27, 9) never needs its exact value.

## 3. Theorem 2: span 40 is impossible

Let N = 40, so x_t = 40 and y_t = 38, ε_t = +1 and d_t = 1, hence g_{t−1} = −1. Here R(x) = Q(x) = q(x)/6859, with
q(x) = 1083w − 4w³ and w = x − 20 [check]. Q(40 − x) = −Q(x). We have J = 6506/6859 and κ = 353/6859, and
1/27 < κ < 1/9, so t ≥ 3. On [19, 34] the minimum of Q is Q(19) = −1079/6859 [check].

| x | 2 | 3 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 19 | 24 | 25 | 26 | 27 | 28 | 29 | 30 | 31 | 32 | 33 | 34 | 38 | 39 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| q(x) | 3834 | 1241 | −4186 | −5291 | −6084 | −6589 | −6830 | −6831 | −6616 | −6209 | −5634 | −4915 | −4076 | −1079 | 4076 | 4915 | 5634 | 6209 | 6616 | 6831 | 6830 | 6589 | 6084 | 5291 | 4186 | −3834 | −6859 |

**Step 1 (level t − 1 is (39, 27), (39, 29) or (39, 31)).** The level has index ≥ 2, so its points are ≥ 3. φ_{t−1} < 3κ
gives q(h) > 5800 and q(l) < −5800, i.e. h ∈ [27, 32] and l ∈ [8, 13] ∪ {39} [check].
- *If l = 39.* Then 39 = x_{t−1} (as y_{t−1} ≤ 37), and by parity h = y_{t−1} ∈ {27, 29, 31}.
  - φ_{t−1} = 1 − Q(h) = 650, 28, 270 (/6859) respectively.
  - d_{t−1} = (h − 39)/2, so g_{t−2} = −3 − d_{t−1} = 3, 2, 1.
- *Otherwise* d_{t−1} = (h − l)/2 ≥ 7 and g_{t−2} ≤ −10. But M_{t−2} ≤ 38 gives |g_{t−2}| < 37/4. Contradiction.

**Case t = 3.** Lemma B reads φ_2/3 + φ_1/9 + φ_0/27 = κ − 1/27 = 2672/185193.
- *y_2 = 27.* φ_2/3 = 650/20577 already exceeds the budget.
- *y_2 = 31.* The remaining budget is 242/185193, so φ_1 < 0.0118. Level 1 (points ≥ 2, y_1 ≤ 30) must be (11, 29) or
  (30, 10) [check]. Then d_1 ∈ {9, 10} and g_0 = 3·1 − d_1 ∈ {−6, −7}. Lemma K.1 gives d_0 = 3g_0, so
  |δ_0| = 6|g_0| ≥ 36. But the level-0 points lie in [1, 29]. Contradiction.
- *y_2 = 29.* The remaining budget is 2420/185193, so φ_1 < 0.1176.
  - Every admissible level 1 has g_0 = 6 − d_1 ∈ [−6, −1] [check].
  - Theorem F gives 9 | d_0 = 3g_0, so g_0 ∈ {−3, −6}. |δ_0| = 6|g_0| must be ≤ max(x_1, y_1) − 2, which leaves
    g_0 = −3 and level 1 ∈ {(28, 10), (30, 12)} [check].
  - Then |δ_0| = 18, and y_0 ≤ 11 forces x_0 = y_0 + 18. From d_0 = −9 we get ε_0 = −1, so
    D_0 = Q(y_0) − Q(y_0 + 18) ≤ 1 − Q(19) = 7938/6859 ≈ 1.157.
  - The remaining budget requires D_0 > 2 − 27(2420/185193 − φ_1/9) ≈ 1.766 (φ_1 = 272/6859 in both cases)
    [check]. Contradiction.

**Case t ≥ 4.** Levels t − 2 and t − 3 have index ≥ 2 and ≥ 1.

*Step 2 (level t − 2).* η_2 := 9κ − 3φ_{t−1} = 1227, 3093, 2367 (/6859) for y_{t−1} = 27, 29, 31. So
q(h) − q(l) > 13718 − 6859η_2 (in numerators) = 12491, 10625, 11351.
- *Candidate sets* [check]:
  - y_{t−1} = 27: h ∈ [26, 32], l ∈ [8, 14];
  - y_{t−1} = 29: h ∈ [24, 34] ∪ {2}, l ∈ [6, 16] ∪ {38};
  - y_{t−1} = 31: h ∈ [25, 33], l ∈ [7, 15].
- *h = 2* is excluded by the index. *l = 38* would need 38 = x_{t−2} and then q(h) > 10625 − 3834, so h ∈ {29, 30},
  above y_{t−1} − 1 = 28: impossible.
- So h ∈ [24, 34] and l ∈ [6, 16]. By Lemma U the side of l is the lower one and the side of h is the upper side.
- By Lemma O, g_{t−3} = 3g_{t−2} − (h − l)/2. A direct check of the finitely many pairs with small h − l [check] gives:
  - *y_{t−1} = 31.* h − l ≥ 10, so g_{t−3} ≤ −2.
  - *y_{t−1} = 29.* No pair with h − l ≤ 10 meets the budget (the best is q(24) − q(14) = 9710 < 10625). The pairs with
    h − l = 12 give g_{t−3} = 0: (x, y) = (24, 12), (13, 25), (26, 14), (15, 27), (28, 16). All others give
    g_{t−3} ≤ −1.
  - *y_{t−1} = 27 (y ≤ 26).* Every pair with h − l ≤ 14 fails the budget, the closest being (27, 13): 12418 < 12491.
    Among pairs with h − l ∈ {16, 18}, exactly (28, 12) (g = 1), (28, 10) and (30, 12) (g = 0) survive, and
    (26, 10) and (30, 14) fail, at 12464 < 12491. All others give g_{t−3} ≤ −1.
  - So **g_{t−3} ≤ 1 always**, and g_{t−3} ≥ 0 only at the eight nodes listed [check].

*Step 3 (level t − 3: orientation).* Let a be the lower-side point, with 2 ≤ a ≤ l_{t−2} − 1 ≤ 15, and b the upper-side
point, with 19 ≤ b ≤ h_{t−2} − 1 ≤ 33. Lemma B gives φ_{t−3} < 27κ = 9531/6859, so D_{t−3} > 0.61.
- If a were the high point, then Q(a) > Q(19) + 0.61 > 0.45. That excludes every a ∈ [3, 15] (Q(3) = 0.18), so a = 2.
- Then (I) forces index 1, so t = 4. The budget becomes 27κ − 1/3, and then Q(b) < Q(2) − 0.94 < Q(19), which is
  impossible [check].
- So b is the high point and a the low point, and d_{t−3} = (b − a)/2 > 0. Level t − 4 exists, with M_{t−4} ≤ b − 1,
  so Lemma K gives

  |3g_{t−3} − (b − a)/2| < (b − 2)/4.   (★)

- If g_{t−3} ≤ −1, (★) forces b < 2a − 14 ≤ 16, which is impossible. So only the eight nodes with g_{t−3} ∈ {0, 1} remain.
- For g_{t−3} = 0, (★) reads b < 2a − 2.

*Step 4 (the eight nodes).* η_3 := 27κ − 9φ_{t−1} − 3φ_{t−2}, so D_{t−3} = Q(b) − Q(a) > 2 − η_3, and hence
Q(b) > 2 − η_3 + Q(a) ≥ 1 − η_3.
Every bound below is in the script.
- (y_{t−1}; level t − 2) = (27; (28, 10)): g = 0 needs a ≥ 11, but a ≤ 9.
- (27; (30, 12)): g = 0 gives a = 11 and b < 20, so b = 19. But Q(19) < 0 < 1 − η_3 = 0.58.
- (29; (13, 25)): η_3 = 1497/6859, so Q(b) > 0.78, but b ≤ 24 has Q ≤ 0.59.
- (29; (15, 27)): Q(b) > 0.78 forces b = 26, and b < 2a − 2 then needs a ≥ 15 > 14.
- (29; (24, 12)) and (29; (28, 16)): η_3 = 201/6859, so Q(b) > 0.97 forces b ∈ {29, 30}, above h − 1.
- (29; (26, 14)): η_3 = 1929/6859, so Q(b) > 0.7188 forces b ≥ 26, above h − 1 = 25.
- **(27; (28, 12)), g = 1:** η_3 = 2223/6859, so Q(b) > 0.676 with b ≤ 27 on the x side.
  - D > 0 with x the high point needs ε = +1, so b = 26 and a is even with q(a) < 5634 − 11495 = −5861, i.e. a ∈ {8, 10}.
  - (★) kills a = 8 (|3 − 9| = 6 is not < 6).
  - So level t − 3 = (26, 10) and g_{t−4} = −5.

*Step 5 (the chain under (26, 10)).* The upper side is x, with x_{t−4} ≤ 25, and y_{t−4} ≤ 9. Theorem F gives
9 | d_0 = 3g_0, i.e. 3 | g_0.
- *Level t − 4.* If t − 4 = 0, then g_0 = −5, which fails 3 | g_0. Otherwise y_{t−4} ≥ 2, and Lemma K at L = t − 5
  (M ≤ x_{t−4} − 1 ≤ 24) gives |−15 − d_{t−4}| ≤ 5. So d_{t−4} ≤ −10, i.e. x − y ≥ 20 with x odd. The possibilities are
  (23, 3), (25, 3) and (25, 5), with g_{t−5} = −5, −4, −5 [check].
- *Level t − 5.* If it is level 0, then 3 ∤ g_0. Otherwise y_{t−5} ≥ 2. Even levels have d > 0 and push |g| ≥ 12, and
  the only odd option is (23, 3) under (25, 5), with g_{t−6} = −5 [check].
- *Level t − 6.* If it is level 0, then 3 ∤ g_0. Otherwise y_{t−6} = 2, which is even, so d > 0 and |g_{t−7}| ≥ 15.
  Contradiction. ∎

**Corollary. M_3(3) ≥ 41.** This is (L5) together with Theorems 1 and 2.

## 4. Where the proof is weakest (self-review; no fresh-agent review was possible from this worker)

1. **Tight numerical comparisons.** Several exclusions sit within 1 % of the threshold:
   - N = 39 level t − 1: the pair (27, 9) misses by 0.079 against 0.077 (not even needed, the carry kills that branch);
   - N = 40 level t − 2: (27, 13) at 12418 against 12491, and (26, 10), (30, 14) at 12464 against 12491;
   - N = 40 node (29; (26, 14)): b = 25 fails by 4915 against 4930;
   - N = 40 node (27; (28, 12)): a = 8 is killed by equality in (★).

   All are checked in exact rationals (`e550_m33_carries.py`). A reader checking by hand must use the integer numerators.
2. **Case count.** Theorem 1 is four short steps. Theorem 2 has about 15 cases; every one is a finite statement
   recomputed in the script. It is human-checkable, but tedious. Nothing in it is a search over pairs: each case is a
   statement about ≤ 40 × 40 explicit candidates at one level.
3. **Dependence on LEAN inputs.** (L4) (top gap 2) and (L5) (N ≥ 39) are LEAN. The link "|δ_t| ≥ 4 ⇒ N > 60" uses
   Theorem C in its |δ_t| form, which is `TangentCheb.thmC` + `annihilate` (drafts_parity_bound review note), not
   `span_bound_q` alone.
4. **Which "carries" are used.** The homework asked for carry congruences. The proof uses:
   - the level-0 congruence (Theorem F) as a *location* statement (Lemma U), plus 9 | d_0 at N = 40;
   - the linear carry only through its two-sided archimedean bound (Lemma K), which is also valid for real points.

   No carry congruence at a level L ≥ 1 is used. So this is an "integer grid + parity + Theorem F + two-sided linear
   carry" proof. It does not show that the congruences at many levels are needed at k = 3.
5. **Against the relaxation (see §0).** Theorem 1 alone gives 40 = ⌈39.567⌉, which a (hypothetical) rigorous solution
   of the real relaxation would also give. The gain over the relaxation is Theorem 2 (41). It still only matches the
   parity-shadow (≤ 40.347) and F-forced (≤ 40.8) relaxations after rounding.
6. **Orientation lemma scope.** Lemma O needs D_i > 0. It is applied only at levels whose deficit is < 2, where
   D_i > 0 holds, and in the N = 40 chain (Step 5) the sign of d is read off directly from parity, not from Lemma O.
7. **Could the generic lemmas be vacuous?** No.
   - Every lemma is checked on the genuine pairs of span 63 (order 3) and 149 (order 4, three pairs).
   - The top-down walk with exactly the pruning rules accepts those genuine pairs [X-controls].
   - Wrong variants are rejected [W]: a carry bound half as large is violated by the span-63 pair; a shifted budget
     identity fails; without the parity tie Step 1 admits (38, 29); (19, 30, 39, 40) | (1, 12, 29, 38) is a genuine
     order-2 pair of span 40 (T_3 = 174), killed only by the exact t = 3 budget. So order 3 really is used, not just
     the inequalities.

## 5. What fails next (N = 41)

Exact data (script `e550_numbers41.py`, same formulas):
- **Level t − 1 (as before).** κ = 4499/59319 ≈ 0.0758, three times the N = 39 budget. Step 1 goes through
  unchanged: level t − 1 ∈ {(40, 28), (40, 30), (40, 32)}, with g_{t−2} = −3, −2, −1. Every other admissible dipole has
  g_{t−2} ≥ 10 > 9.5.
- **Level t − 2 (the break).** The sets widen to h ∈ [5, 18] ∪ {39} and l ∈ [23, 36]. Across the three branches
  g_{t−3} = 3g_{t−2} − d_{t−2} takes every value in [−3, 10], including −3, −2, −1 in the (40, 28) and (40, 30)
  branches. So the N = 39 step "g_{t−3} ≥ 1" **fails**. One must branch on the sign of g_{t−3} as in Theorem 2 and
  follow chains downwards.
- **Two more problems.** The new candidate 39 = x_{t−2} has to be handled, and the case t = 3 reopens (1/27 < κ).
- **Size.** The cross-check tree has 180 nodes at N = 41 against 62 at N = 40 (VERIFIED). A human write-up would be one
  to two pages of Theorem 2-type cases. It was not attempted.
- **Outlook.** The tree grows quickly with N: the [X] tree has 21, 62, 180, 942 and 10 935 nodes at N = 39..43.
  So the method is a finite-N device, not a route to an asymptotic bound (INFERENCE).

## 6. Checks (`e550_m33_carries.py`; run with the system python through `run_capped.sh`; 125 PASS)

- **[G]** On the four genuine pairs:
  - T_0..T_3 = 0 and top gap 2;
  - (L2) with the test polynomial, exactly;
  - Lemma B (both identities, and |R| ≤ 1);
  - Lemma K (integrality, the recursion, the closure d_0 = 3g_0, the bound);
  - Lemma O on every level;
  - Lemma U.
- **[39]** Every number, set and inequality of §2.
- **[40]** Every number, set and inequality of §3, including the full candidate lists at levels t − 1, t − 2, t − 3, the
  eight-node analysis, the chain, and the t = 3 case.
- **[X]** An independent top-down tree that uses only Lemmas B, K, U, (I), parity, ordering and exact closure. It finds
  nothing at N = 39, 40 and 41, and accepts the genuine pairs. This is a CHECK (computer-assisted, with the extra runs below: M_3(3) ≥ 44),
  not the proof. Extra runs (`check_m33.py 42 43`): nothing at N = 42 (942 nodes) or N = 43 (10 935 nodes). So
  M_3(3) ≥ 44 computer-assisted. The node count grows about ×5–10 per unit of N.
- **[W]** The wrong variants listed in §4.7 all behave as required.

## Level t − 2 table at N = 40 (added after review, so the proof stands without the script)

Level t − 1 survivors: (39, 27), (39, 29), (39, 31) with g_{t−2} = 3, 2, 1. At level t − 2 every candidate has
h ∈ [24, 34], l ∈ [6, 16] and g_{t−3} ≤ 1. The nodes with g_{t−3} ∈ {0, 1}, written (y_{t−1}; level t − 2 pair), are

  (27; 28, 10), (27; 28, 12), (27; 30, 12), (29; 13, 25), (29; 15, 27), (29; 24, 12), (29; 26, 14), (29; 28, 16),

and only (27; 28, 12) has g_{t−3} = 1. Seven of the eight admit no level t − 3 point; (27; 28, 12) forces (26, 10) with
g_{t−4} = −5, level t − 4 ∈ {(23, 3), (25, 3), (25, 5)}, then only (23, 3) under (25, 5), and every bottom fails
Theorem F (3 ∤ g_0). (e550 prints each line as a PASS.)

## Review (fresh referee, 2027-01-02): the proof HOLDS

Lemma B, Lemma K, Lemma U / 9 | d_0 (exactly Theorem F, LEAN `thmF`, no strengthening), Theorem 1, Corollary: HOLD;
Theorem 2 HOLDS WITH CAVEATS (presentation: the table above was added); Lemma O is a sign identity; the §0 "mechanism"
line is heuristic and false as a general claim (relabelled). (L4) "top gap 2 for N ≤ 60" is PROVED (paper) from LEAN
ingredients (`TangentCheb.thmC3_max`, `annihilate`, `in_box`, `top_gap_cases`, plus 0.866² < 3/4), not one Lean theorem.
The t = 3 case closes even without Theorem F. Every admissible set recomputed independently (ties checked with ≤).
Sub-claims weaker than the truth (harmless): for y_{t−1} = 31 the minimum of h − l is 14, not 10; at t = 3 with
y_2 = 29, g_0 ∈ [−5, −2].
**Independent confirmation:** the referee's exhaustive C search (`experiments/e550b_m33_exhaustive.c`, no parity, top-gap,
Theorem F or budget assumptions) finds 0 pairs at every N ≤ 62 and exactly one pair (up to swap) at N = 63,
x = (19,22,54,55,62,63), y = (1,16,18,31,52,61); controls M_3(1) = 8, M_3(2) = 21. Rerun by me at N = 39, 40: 0 pairs
(1,444,589 and 1,964,033 nodes). A lemma-only tree (`e550c_m33_lemtree.py`) dies at N = 39..42 and accepts the genuine
pairs. Label: **PROVED (paper); finite case tables verified in exact integers (e550 and an independent recomputation).**
Context: Homework IV.3 literally asked for M_3(3) > 39.57, which Theorem 1 with C⁺ already gives; Theorem 2 beats the
rounded real relaxation and only matches the parity and Theorem F relaxations (≈ 40.3, 40.8).
