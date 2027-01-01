# The overlap locus (director's orders 18, 2026-12-21)

Setting and notation as in `l2_geometry.md`.
- Q_n(g) = 3^n Σ_x P(Y_g ≡ x mod 3^n)².
- Geometric letters P(a) = (1−θ)θ^{a−1}.
- A₂ = 3(1−θ)/(1+θ).

An **overlap pair** is two distinct letter words u ≠ v with equal length L and equal total A = Σu = Σv. Their centres must agree at g:

  c_u(g) = Σ_{i<L} 3^i g^{−(u₁+…+u_{i+1})} = c_v(g).

Then u and v are the same affine map y ↦ c + 3^L g^{−A} y, at every position of every word. The rewriting is exact: this is the 3-adic Garsia/Pisot phenomenon.

An **overlap point** (overlap root) is a g ≡ 2 mod 3 with at least one overlap pair. Equal multipliers are required: a coincidence of centres alone, with different A, does not merge the maps (reviewer finding, deep dive Part 2).

**Positivity bound** (PROVED paper; Lean form below): Q_{n+L} ≥ F_L·Q_n, with

  F_L = 3^L Σ_{classes of (A, c)} (class weight)².

## 1. D2 in Lean (item 1): LEAN

`BetOverlap.D2_exceptional` (experiments/lean/BetOverlap.lean):

```
∃ z : ℤ_[3], z^3 + z^2 + 3 = 0 ∧ ‖z − 2‖ < 1 ∧
  ∀ θ : ℝ, 1/2 < θ → θ ≤ 501/1000 → Tendsto (fun n => QgInf (z.appr n) (Pgeo θ) n) atTop atTop
```

- **What it says.** For the 3-adic root D2 of x³ + x² + 3 with D2 ≡ 2 mod 3 (2433713 mod 3^19, shell 1), the L² mass at level n of Y_{D2} goes to infinity for every θ in (½, 0.501].
  - QgInf is the infinite-letter Q_n, already linked to Q_n of Y_g by `BetKinf` and `BetAE`.
  - D2 is the first proved member of B = {g : Q_n(g) unbounded} above ½ other than the barrier tower around −1.
- **Proof chain.**
  - `serg_pair`: the length-3 rewrite (1,3,c+1) ~ (3,2,c) holds whenever the prefix relation holds.
  - `blk_pair` / `sq_sum_ge`: keep the diagonal plus disjoint pairs.
  - `Qgm_overlap`: 27·((Σ_{a<L}P²)³ + 2Σ_{c∈C} P₁P₃P_{c+1}·P₃P₂P_c)·Q_n ≤ Q_{n+3}.
  - `QgInf_overlap`: the letter limit.
  - `KD2_gt_one`: the constant exceeds 1 on (½, 0.501].
  - `exists_D2`: Hensel at 2, with F′(2) = 16 a unit.
  - `appr_*`: the relation holds at z.appr N mod 3^N, for every N.
- **Standard of truth.**
  - Replay PASSED: compile; axioms propext, Classical.choice, Quot.sound only; no sorry; leanchecker.
  - Prior-art grep: none. El Jaouhari's collision files are upper bounds at g = 2; Pratiher has no algebraic g.
- **Audit (e292).**
  - The rewrite was checked at D2 with 0/1400 failures. Wrong variants W1 (unequal totals) and W2 (g = 2) differ in 1400/1400.
  - The exact-fraction block bound was checked at θ = ½ and 0.501, n ≤ 2.
  - KD2(0.5) = 1.01712, KD2(0.501) = 1.00916, KD2(0.51) = 0.940. As a wrong variant, Lean accepts `KD2 (6/10) < 1`.
- **Fresh-agent statement attack: faithful, no defect.**
  - QgInf is the true Q_n of Y_z (not a junk tsum).
  - z is unique: the other two roots have valuation ½, so they are not in Z₃.
  - The template cannot give a false claim at g = 2: there the relation fails at every level N ≥ 2, since h + 3h⁴ − h³ − 3h⁵ = 15/32 at h = ½.
  - At any fixed integer g the relation holds at only finitely many levels.
  - Its independent numerics at θ = 0.501 give Q_7(D2) = 5.50 against Q_7(2) = 4.43.
- **Scope.** LEAN covers θ ∈ (½, 0.501]. The range (½, 0.51512) is a computer-assisted certificate, not LEAN: e290 exact classes in Q(α) at L = 7, with an independent reviewer's Sturm count θ_c^(7) = 0.5151216632. Numerically the true θ_c(D2) ≈ 0.53–0.54.
- **Novelty is narrow.** g = −1 already has Q_n → ∞ for every θ. D2 adds a shell-1 point, and it is an exact coincidence, not a resonance.

### 1b. E1 in Lean: LEAN

`BetOverlap.E1_exceptional`: ∃ z ∈ Z₃ with z² + z + 3 = 0, ‖z − 2‖ < 1, and Q_n(z) → ∞ for every θ ∈ (½, 101/200].
**Update 2027-01-01 (LEAN):** `BetRenewE1Inf.E1_exceptional_renew` extends the range to θ ∈ (½, 11/20]. It uses the renewal inequality over 368 first-return pairs (e497) plus the diagonal. Computer-assisted (e496): 0.5621.

**Update 2026-12-22 (LEAN):** `BetOverlapFam.E1_exceptional_fam` extends this to θ ∈ (½, 511/1000]. It uses the shifted pair family (1+j, 2, c+1) ~ (3+j, 1, c) with j < 6, c < 9, plus three interval certificates; audit e339; fresh-agent HOLDS. The method's limit is 0.51197.

- **The point.** E1 = (−1+√−11)/2 ≡ 424491824 mod 3^19.
- **Proof.** It is the same template as D2 (`QgInf_overlap`), with prefixes (1,2) ~ (3,1).
  - The relation h + 3h³ = h³ + 3h⁴ follows from z³ + 2z − 3 = (z − 1)(z² + z + 3).
  - Constant: KE1 = 27[(Σ_{a<8}P²)³ + 2Σ_{c≤3}P₁P₂P_{c+1}·P₃P₁P_c] > 1 on the range, via corner bounds P_a ≥ (99/200)(½)^{a−1}.
- **Standard of truth.**
  - Replay PASSED (standard axioms, no sorry, leanchecker).
  - Prior-art grep: none (as for D2).
- **Audit e300.**
  - E1² + E1 + 3 ≡ 0 mod 3^19.
  - The prefix relation holds at every N ≤ 19.
  - The full-word rewrite at E1 fails 0/500 times. Wrong variants: g = 2, (1,2)~(3,2), and c+1 on both sides; the last differs 500/500.
  - KE1 = 1.0690 at ½ and 1.0287 at 0.505. The corner bound gives 1.0065.
  - **Non-vacuity:** KE1(0.51) = 0.9895 < 1, and the diagonal alone is 27·diag³ < 1.
- **Fresh-agent statement attack: HOLDS on all five items.**
  - The root is unique: the other root is 737769642 mod 3^19, with v₃ = 1.
  - The relation is exactly the rewrite.
  - KE1 crosses 1 at θ ≈ 0.50865. Lean itself proves the wrong variant `KE1 (51/100) < 1`.
  - Exact Q_8 at θ = 0.505: 5.94 at E1, 4.68 at 2, 4.30 at a random g.
- **Scope.** This constant cannot reach 0.51. The certified window values θ_c^(4..7) ≥ 0.5199…0.5344 (§2) are computer-assisted, not LEAN.

## 2. Catalogue (item 2): e291

- **Scope.**
  - All primitive pairs (u₁ ≠ v₁, u_L ≠ v_L, equal length and total) with L ≤ 5 and letters ≤ 6.
  - Roots of c_u − c_v in the class g ≡ 2 mod 3, lifted mod 3^60.
  - Barrier roots (v₃(g+1) ≥ 8) are dropped.
- **Counts.** 31 distinct roots for L ≤ 3, 1309 for L ≤ 4, 48005 for L ≤ 5. No degenerate (multiple) roots.
- **Certified θ_c^(4).** This is the largest θ with F_4(θ) ≥ 1. It is computed with exact keys mod 3^60 (all coincidences of length-4 blocks, not only the generating pair).

| θ_c^(4) ≥ | root (mod 3^19) | shell | defining pair | polynomial |
|---|---|---|---|---|
| **0.51989** | **E1** 424491824 | 1 | (1,2,2)~(3,1,1) | g² + g + 3 (E1 = (−1+√−11)/2, conjugate 3/E1) |
| 0.50656 | 1009181960 | 2 | (1,1,2,2)~(3,1,1,1) | |
| 0.50656 | R1b 495407720 | 1 | (1,2,1,2)~(3,1,1,1) | |
| 0.50634 | **D2** 2433713 | 1 | (1,3,2)~(3,2,1) | x³ + x² + 3 (θ_c^(7) ≥ 0.51512) |
| 0.50506 | D4 243646589 | 1 | (1,4,1)~(3,1,2) | |
| 0.50451 | R5 112142561 | 1 | (1,1,4)~(3,2,1) | |

- **Distribution** (all 48005 roots; CORRECTED after review, the first draft printed the counts above 0.500005 and 0.5002 under the labels 0.5 and 0.5001):

  | θ_c^(4) above | 0.5 | 0.5001 | 0.501 | 0.505 | 0.51 | 0.52 |
  |---|---|---|---|---|---|---|
  | roots | 843 | 171 | 23 | 5 | 1 (E1) | 0 |

- **Certified θ_c^(L) grows with the window L** (fresh-agent reviewer, independent F_L code, keys at 3^60 and 3^120; VERIFIED):

  | L | E1 | D2 | R1b | shell-2 root 1009181960 |
  |---|---|---|---|---|
  | 4 | 0.51989 | 0.50634 | 0.50655 | 0.50655 |
  | 5 | 0.52606 | 0.50957 | **0.5103** | **0.51055** |
  | 6 | 0.53078 | 0.51251 | 0.5133 | 0.51314 |
  | 7 | 0.53442 | 0.51512 | 0.51576 | 0.51537 |

  - The L = 5 root 911060057, pair (1,2,1,1,2)~(3,1,1,1,1), has θ_c^(4) = ½ but θ_c^(7) ≥ 0.50805.
- **Truncation.** 478 roots of L = 4 pairs show θ_c^(4) = ½, although the argument above proves θ_c > ½ for them. This is letter truncation: the diagonal deficit at Amax = 24 is about 2e−10, larger than the gains of their heavy words (about 1e−12). So "θ_c^(4) = ½" in the file means "below resolution".

- **Caveat.** Roots that come only from L = 5 pairs get θ_c^(4) = ½ by construction, since a length-4 window cannot see them. Their true θ_c is > ½ (next point).
- **Which roots have θ_c > ½? All of them (PROVED, paper).**
  - At θ = ½, the diagonal alone gives F_L = 3^L·(Σ_a 4^{−a})^L = 1.
  - A single merged pair adds 2·3^L·p_u·p_v > 0.
  - So F_L(½) > 1, and by continuity Q_n → ∞ on (½, ½ + ε_r).
  - **Every exact overlap point is exceptional just above ½**, with ε_r tiny for long or heavy words.
- **INFERENCE.** The strongest roots are short words with small letters, and E1, a quadratic point, dominates at every L. **CORRECTION** (reviewer): the first draft said "E1 is the only certified root above 0.51". That is an artefact of L_cert = 4. At L = 5, R1b and the shell-2 root 1009181960 certify above 0.51 too, and at L = 7 R1b certifies above D2.
- **sep_L = root_L is a theorem** (PROVED paper, by the reviewer; letters ≤ 6). Mod 3, c_u − c_v ≡ ±x^{e}(x^m − 1) with m = |u₁ − v₁| ∈ {1, …, 5}.
  - The roots of x^m − 1 mod 3 in the class x ≡ 2 are x = −1, and only when m is even.
  - Since 3 ∤ m that root is simple, so Hensel gives one root ρ with v₃(c_u(g) − c_v(g)) = v₃(g − ρ) for g ≡ 2 mod 3.
  - This also explains why the catalogue has no degenerate roots. It fails once letters ≥ 7 allow 3 | m.

## 3. Bad branches point at overlap roots (item 3): e293

Exhaustive over shell-1 g mod 3^K, θ = 0.51. A branch is bad at depth j if S_j(g) = Σ_{k=2}^{j} log λ_k(g) ≥ 0.

**K = 12** (118098 residues):
- Bad-branch counts for j = 3…11: 39366, 37179, 30618, 24543, 19602, 15336, 12105, 9018, 6073.
- The per-level count ratio falls: 0.80, 0.78, 0.79, 0.745, 0.673.
- As a 3-adic growth rate (×3 per level) that is 2.40 at j = 6–9, then 2.24 and 2.02.

**The 40 best branches at depth 11 all sit in 3-adic balls around exactly two points.**
- They are E1 (agreement 9–12 digits) and D2 (9–12 digits).
- Top two: g = 401906 ≡ E1 mod 3^12 (S = 0.885) and g = 307949 ≡ D2 mod 3^12 (S = 0.849).
- Mean agreement with the five θ_c ≥ 0.505 roots: 9.65 for the best 40, against 3.05 for 300 random shell-1 residues.
- With the whole 48005-root catalogue: 10.2 against 10.6. A dense set carries no signal; this is the control.
- Agreement with the barrier −1 is 1 against 1.

**The whole bad set concentrates around E1 and D2, more so with depth.** The table gives the fraction of bad branches agreeing with E1 or D2 to ≥ d digits:

| | d = 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|
| j = 7 (19602 bad) | 0.756 | 0.351 | 0.223 | 0.074 | 0.025 | 0.008 |
| j = 9 (12105) | 0.871 | 0.393 | 0.321 | 0.120 | 0.040 | 0.013 |
| j = 11 (6073) | 0.960 | 0.547 | 0.434 | 0.240 | 0.080 | 0.027 |
| all residues | 0.333 | 0.111 | 0.037 | 0.012 | 0.004 | 0.001 |

- At j = 11 the concentration is 20× the baseline at d = 6. Label: VERIFIED for these numbers, INFERENCE for the reading.
- K = 14: see §3b (pending at time of writing).

**Saturation.** At j = 11 the whole 3^6 ball around E1 is bad (729/729 residues mod 3^12), and so is D2's. Together they hold 24 % of the bad set.
- Control: random points sharing E1's or D2's residue mod 3^3 or 3^4 do not show this. Their mean fraction at d = 6 is 0.007–0.022, against 0.120. Inside E1's 3^4 ball, every bad branch lies in E1's own 3^5 ball.

**But the bad set is not two balls.** The table counts distinct classes mod 3^d that contain a bad branch:

| d | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|
| all shell-1 classes | 18 | 54 | 162 | 486 | 1458 | 4374 | 13122 |
| bad at j = 5 | 7 | 18 | 42 | 126 | 378 | 1134 | 3402 |
| bad at j = 7 | 9 | 18 | 36 | 89 | 242 | 726 | 2178 |
| bad at j = 9 | 8 | 16 | 30 | 67 | 169 | 468 | 1345 |
| bad at j = 11 | 8 | 13 | 26 | 49 | 109 | 269 | 733 |

- At coarse scales the count grows about ×2 per digit (local dimension ≈ log₃2 = 0.63). It reaches ×3 only near the resolution limit d ≈ j + 1.
- At fixed scale the counts are still falling with depth: at d = 7, 126 → 89 → 67 → 49, about ×0.73 per two levels.
- A finite limit set would make the count at fixed d stabilise at ≤ #points. A limit set of dimension D would make it stabilise near 3^{Dd}.

**Reading (INFERENCE, corrected the same day before commit).**
- The bad-count ratio alone cannot separate the two pictures. N balls of radius 3^{−κj} and a tree of dimension D both give a constant ratio, 3^{−κ} or 3^{D−1}. So the §6.6 "dimension ≈ 0.82" was never a dimension measurement. It is the decay rate of the bad count.
- The class count is the discriminator. At K = 12 it has not stabilised, so the dimension of the limit set is undetermined.
- What is established is only this: the strongest overlap roots E1 and D2 carry the most persistent bad branches, with saturated balls, and they are the two deepest attractors of the tree.

**Reviewer's correction (fresh agent, same day): the cumulative-S picture is largely an artefact. VERIFIED reproduction.**
- S_j is fixed by the early levels: corr(S_11, S_4) = 0.974, while corr(S_11 − S_6, S_6) = −0.01.
- The mean of log λ_k is −0.027 for every k ≥ 4. It takes the same value inside the E1 and D2 balls once k is at least the agreement depth d.
- A point agreeing d digits with E1 has log λ_k ≈ +0.1 for k ≤ d − 2, a dip at k = d − 1, and then −0.027.
- So the saturated balls and the "concentration growing with depth" are continuity around two supercritical points plus a uniform drift. The ×0.8 decay of the bad count is the upper tail of S_6 crossing a moving threshold: neither a dimension nor a branching rate. "Deepest attractors" only restates that E1 and D2 have the largest exact λ.
- **Exact late λ at θ = 0.51** (log λ_k, k ≈ 9–11): E1 +0.10, D2 +0.075, R1b +0.053, D4 +0.008, R5 +0.003, B −0.022, g = 2 −0.026.
- **Cleaner statistic: the late sum Σ_{k=7}^{11} log λ_k ≥ 0.** It selects only 78 residues mod 3^12.
  - Reproduced independently: 78 residues; 27 near E1, 28 near D2, 9 near R1b, 1 near D4, 1 near R5 and 12 near 911060057. 73 of the 78 lie within 8+ digits of their root.
  - 65 of them lie within 8+ digits of E1, D2 or R1b.
  - A few lie near D4, R5 and a weaker L = 4 root.
  - An 8-member cluster mod 3^6 sits on 911060057, an L = 5 root invisible to the L = 4 window (log λ ≈ +0.027).
- **Corrected answer to item 3 (VERIFIED at K = 12, INFERENCE beyond).** With the late-sum statistic, the residues still growing at depth 7–11 are, almost without exception, close neighbours of overlap roots, ranked by certified θ_c. The cumulative-S "bad tree" of l2_geometry §6.6 was dominated by early-level noise.

## 4. Separation exponent of g = 2 (item 4): e294

- **Definitions.**
  - sep_L(g) = max over primitive pairs of length L of v₃(c_u(g) − c_v(g)).
  - root_L(g) = max agreement of g with the catalogue roots of length ≤ L.
- **The two agree.** By Hensel, near-agreement of two centres means nearness to their root (one exception: rand5 at L = 4, where the nearer root comes from L = 3).

| L | #pairs | g = 2 | D2 | D2+3⁴ | D2+3⁸ | D2+3¹² | 8 random units |
|---|---|---|---|---|---|---|---|
| 2 | 55 | 1 | 1 | 1 | 1 | 1 | 1 (all) |
| 3 | 1398 | 4 | 40 (exact) | 4 | 8 | 12 | 4, 4, 5, 4, 5, 11, 4, 4 |
| 4 | 44613 | 7 | 40 | 7 | 8 | 12 | 9, 10, 9, 8, 6, 7, 7, 9 |
| 5 | 1459980 | 9 | 40 | 11 | 9 | 12 | 9, 12, 10, 11, 13, 12, 9, 12 |

- **g = 2 is at the well-separated extreme** (VERIFIED, L ≤ 5).
  - It is median-typical at L = 3, 4.
  - At L = 5, among 300 random units (reviewer rerun), root_5(2) = 9 equals the observed minimum: no unit is strictly below and 13 % tie.
  - **CORRECTION:** the draft said "at or below every random unit for L = 4"; rand4 has 6 < 7.
  - The counting heuristic uses the number of distinct roots, not pairs, because many pairs share a root or have none in the class. The max agreement of a random unit with N roots is about log₃ N + O(1), which gives ≈ 3.1, 6.5, 9.8 for L ≤ 3, 4, 5. The random units sit at or above this, and 2 sits at it.
- **D2's neighbours** D2 + 3^k inherit an agreement of exactly k with D2, so near the overlap root sep_L = k for every L ≥ 3. They are "close but not on" the locus.
- **What this does and does not show.** It is a separation statement up to L = 5 only. A Hochman-type exponential separation for g = 2 (sep_L ≤ cL for all L) is open. `offset_inj` (LEAN) gives only that the centres are distinct, with no rate.

## 5. B and the half-spin condition (item 5)

- **Letter fixed points.** z*_a = g^a/(g^a − 3), in z = 1 + 3Y coordinates.
- **Half-spin alignment** is the checkable condition z*₁/z*₂ = −g^{±1}. With z*₁/z*₂ = (g² − 3)/(g(g − 3)):
  - z*₁/z*₂ = −g^{−1} ⟺ g² + g − 6 = (g − 2)(g + 3) = 0;
  - z*₁/z*₂ = −g ⟺ g³ − 2g² − 3 = 0.
- **The solution set in the class g ≡ 2 mod 3 is exactly {2, B}.**
  - g = −3 is not a unit.
  - B is the unique root of g³ − 2g² − 3 in 2 + 3Z₃ (71316464 mod 3^19, shell 1); exact check (B³ − 2B² − 3) ≡ 0 mod 3^19.
  - So the condition **cannot predict a third point.** It is a two-point coincidence, and the pre-registered generalisation H*1 already failed (f432a62, e288).
- **CORRECTION** (deep_dive_2026-12-21.md §6): g = 2 has z*₁/z*₂ = −1/2 = −g^{−1}, not −g. B is the −g branch.
- **B is not an overlap point.** Its max agreement with catalogue roots is 4, 7, 10 for L ≤ 3, 4, 5: random-typical (§4).
- **Third-point test from the overlap condition**, pre-registered in ef44279 (`experiments/data/e295_preregistration.txt`) before any computation:
  - prediction: R1b, D4, R5 (certified θ_c^(4) < 0.51) are supercritical at θ = 0.51, and B is not;
  - **Pre-registration problem** (reviewer, recorded before the e295 run):
    - R1b is not a genuine prediction: F_5 already certifies θ_c(R1b) ≥ 0.5103 > 0.51.
    - Exact λ_k for R1b, D4, R5 and B up to k = 11 were already in the e293 S array, saved at 13:38, before the pre-registration at 13:42, although they had not been looked at.
    - So only k = 14–17 is new information, and the honest targets of P1 are D4 and R5 (log λ ≈ +0.008, +0.003 at k ≈ 10: marginal).
    - The criteria stay as committed; the result will be read with this caveat.
  - result: §5b.

### 5b. Result of the pre-registered third-point test (e295; K = 18, θ = 0.51, run after the addendum)

| point | certified θ_c^(4) | gm λ_{14..17} | excess e_14 … e_17 | z₁₇ |
|---|---|---|---|---|
| E1 | 0.5199 | **1.1088** | +0.139 (flat) | +2570 |
| D2 | 0.5063 | **1.0729** | +0.102 (flat) | +1868 |
| R1b | 0.5066 | **1.0546** | +0.083 (flat) | +1538 |
| **D4** | 0.5051 | **1.0103** | +0.038 (flat) | +701 |
| **R5** | 0.5045 | **1.0037** | +0.031 (flat) | +571 |
| W (weak root) | 0.500006 | 0.9736 | ±1.5e−4 (sign changes) | +1.7 |
| B (half-spin) | — | 0.9746 | +1.8e−3 → +7e−4 | +12.8 |
| g = 2 | — | 0.9744 | +9.5e−4 → +7.6e−4 | +14.0 |
| rand1, rand2 | — | 0.9735, 0.9735 | ~1e−5 | 0.0, −1.1 |

- **P1 PASS.**
  - The honest targets D4 and R5 are supercritical at θ = 0.51, above their certified θ_c^(4) of 0.5051 and 0.5045. So the true θ_c exceeds the L = 4 certificate, as predicted.
  - R1b also passes, but it was not a genuine prediction (addendum).
- **P2 PASS.** B is subcritical, with a decaying excess like g = 2's.
- **P3 FAIL.** The weak root's excess is invisible at depth 17: its sign changes and its size is about 1e−4.
- **P4 PASS.** The Spearman correlation between θ_c and e₁₇ is 0.943.
- The controls are valid.
- **Structure (VERIFIED).** At every strong overlap root the excess is flat in k: λ_k has converged to a supercritical rate λ_∞(r) > M̄. At g = 2 and B it decays instead. Exact overlap roots are a different kind of exception from the "slow outliers" 2 and B.
- **Answer to item 5.** The overlap condition predicts third points, and the prediction works (D4, R5). The half-spin condition predicts none.

## 6. CONJ (item 6): the overlap-locus conjecture

**Overlap roots of a fixed length accumulate** (reviewer). The length-3 family (1, 3+s, b)~(3, s, b+1) (s = 1 gives D4) has, for s = 2·3^k, roots converging to the root ρ of g² + g − 3 (1119426026 mod 3^19), with v₃(r_s − ρ) = 4, 5, 6, 7 for k = 2…5. So indexing by word length alone is wrong: there are infinitely many roots per length. **CORRECTION** of the first draft, which indexed by length and claimed an equivalence.

**CONJ OL (restated).** Index overlap pairs by total A (the multiplier exponent), and let r range over overlap roots. For θ ∈ (½, 1),

  B_θ = {g ∈ 2 + 3Z₃ : sup_n Q_n(g) = ∞} ⊆ {−1} ∪ {g : v₃(g − r_A) ≥ ω(A) for infinitely many A, along roots r_A of pairs of total A},

for some ω with ω(A)/A → ∞. That is: g is exceptional only if it is super-exponentially well approximated by overlap roots, measured against the total of the coinciding words, or is the barrier −1. (The {−1} term is redundant, since −1 is itself an exact overlap root, e.g. (1,3)~(3,1); reviewer.) Exact overlap points belong to the right side trivially (v₃ = ∞).

- **Status.** CONJ. It is a loose 3-adic analogue of the exact-overlaps conjecture for Bernoulli convolutions. Hochman's conjecture is about dimension; OL is an L²-endpoint statement.
- **Consequence.** The number of pairs of total A is at most exponential in A. With ω superlinear, the right side has Hausdorff dimension 0 (standard covering), so OL ⇒ dim B_θ = 0 ⇒ Lemma D. Since it is strictly stronger than Lemma D, it is not a route to Lemma D by itself.
- **Unproved presuppositions.** Monotonicity of B_θ in θ, needed for θ_c(g) to be well defined as a threshold. The earlier "closure" form (closure of {r : θ_c(r) ≥ θ}) is meaningful only if that set has small closure, which is unknown, so it is dropped.
- **Exact overlaps.** They are countable. D2 (LEAN) and E1 (certified) are genuinely in B_θ for θ near ½. The barrier −1 is the degenerate point: every pair with equal total has equal centre mod 3^{v₃(g+1)}.
  - CORRECTION (2026-12-25, book review): false as stated. u = (1,2), v = (2,1) have equal total but centres 5, 7 mod 9 at g ≡ −1 mod 9 (23, 25 mod 27; 77, 79 mod 81). The right condition is equal partial-sum parities on the first s letters (torsion lemma, `BetTorsion.torsion_collide`); e.g. (1,3) ~ (3,1) collide.
- **Consistency.** OL is consistent with the −1 barrier, with Theorem A (B_θ null where ρ(θ) < 1), and with the K = 12 data. At K = 12 it cannot be contradicted: a random residue already agrees 10.5 digits on average with some L ≤ 5 root.
- **Tension with l2_geometry §6.6 ("dim ≈ 0.82"): resolved as a mis-reading** (§3). The 0.82 was a decay rate of cumulative-S counts dominated by early levels, not a dimension.

## 7. Height squeeze at g = 2 (orders 19, item H)

**LEAN `BetHeight.root_sep_eq`** (experiments/lean/BetHeight.lean; imports Separation.lean). Take distinct words u ≠ v with letters ≥ 1, equal length k and equal total A. For every z ∈ Z₃ with Gz(z, rev u) = Gz(z, rev v) (for a unit z this means c_u(z) = c_v(z), i.e. z is an overlap root of the pair) and every e:

  3^e ∣ (z − 2) ⇒ 3^e < 3^k·2^A, i.e. v₃(z − 2) < k + A·log₃2.

The general form `root_sep` covers equal length and arbitrary totals, with cross-multiplied offsets and bound 3^k·2^{S_u}·2^{S_v}.

- **Proof idea: a squeeze via the factor theorem, with no derivative bound.**
  - In Z₃, z − 2 divides Gz(z, r) − Gz(2, r), by induction using z^b − 2^b = (z − 2)(…).
  - Gz(2, r) is the integer G(r) of Separation.lean.
  - At an overlap root z, the difference Gz(z, rev u) − Gz(z, rev v) is 0. So z − 2 divides the integer D = G(rev u) − G(rev v).
  - D ≠ 0 by `offset_inj` (no exact overlaps at 2), and |D| < 3^k 2^A by `G_lt`. Product formula: 3^{v₃(D)} ≤ |D|.
  - The order's kill criterion (sup|P′| uncontrolled) does not arise: the Newton step is replaced by the exact divisibility (z − 2) ∣ P(2) in Z₃[z].
- **Standard of truth.**
  - Replay PASSED: compile; axioms propext, Classical.choice, Quot.sound; no sorry; leanchecker.
  - Prior-art grep: none. El Jaouhari's "separat" hits are prose; our own Separation.lean bounds |F(w) − F(w′)|₃ at g = 2 but says nothing about roots.
  - Audit e296:
    - (1) G(rev w) = 2^A c_w(2) exactly (Fractions, all words L ≤ 4, letters ≤ 5): 0 failures.
    - (2) For all 589,898 primitive pairs with L ≤ 5, letters ≤ 6, that have a root in 2 + 3Z₃: the root identity holds mod 3^60, the bound holds, and moreover v₃(ρ − 2) = v₃(D) in every case. This is the sharp form, as the Hensel argument of §2 predicts.
    - (3) Wrong variants fail. W1 (3^e < 3^k, dropping 2^A) fails 5804 times; W2 (v₃(ρ − 2) ≤ v₃(D) − 1) fails on every pair.
  - **Fresh-agent statement attack: HOLDS on all items.**
    - Gz = z^A c_w(z) checked with Fractions on 3000 words at 5 parameters; the unreversed wrong variant mismatches 2285 times.
    - The theorem is non-vacuous. For example (3,4,2)~(5,3,1) has a root with v₃(z − 2) = 3 and D = 54. The maximum found is (2,3,5,6)~(6,4,5,1): v₃ = 7 against a bound of 14.09.
    - Pairs of different length cannot overlap. Equal length with unequal totals forces z = −1.
    - Over 273 rationals p/q and all short pairs, every exact overlap sits at g = −1.
    - Caveat: Lean covers roots in Z₃ only. Algebraic roots outside Q₃ need the same argument in O_K (paper).
- **How tight is the size part?** The table shows the largest share of the size bound actually used:

  | L | 2 | 3 | 4 | 5 |
  |---|---|---|---|---|
  | max of v₃(ρ − 2)/(L + A log₃2) | 0.22 | 0.50 | 0.55 | 0.62 |

  The exact separation is v₃(ρ − 2) = v₃(D(2)): the 3-adic valuation of a nonzero integer of size < 3^L 2^A. The height bound is its archimedean ceiling.
- **Every rational g (PROVED, paper; under review).** Let g = p/q in lowest terms with 3 ∤ pq, g ≡ 2 mod 3 and g ≠ −1. Let H = max(|p|, |q|) ≥ 2.
  - Freeness: some prime ℓ ≠ 3 has v_ℓ(g) ≠ 0. In c_w(g) = Σ_j 3^{j−1} g^{−S_j} the terms have pairwise distinct ℓ-adic valuations −S_j·v_ℓ(g). Comparing c_u = c_v term by term from the dominant one forces S_j(u) = S_j(v) for all j, so u = v. Same argument as `offset_inj`.
  - Squeeze: q^A·Gz(g, r) is an integer of absolute value < 3^k H^A, and z − g divides Gz(z, r) − Gz(g, r).
  - Hence v₃(z − g) < k + A·log₃H for every overlap root z.
  - g = −1 is excluded because it is an overlap point (the barrier).
- **Reading.** g = 2, and every rational g ≠ −1 in the class, is exponentially but never super-exponentially close to the overlap locus, measured in word total A: v₃ < (1 + log₃H)·A. Label: LEAN for g = 2, paper for rational g.
- **Under CONJ OL (§6) this gives θ_c(2) = ½.**
  - The right side of OL requires v₃(g − r_A) ≥ ω(A) with ω(A)/A → ∞ for infinitely many A. That is excluded for g = 2 by `root_sep_eq`.
  - g = 2 is not −1.
  - So OL ⇒ sup_n Q_n(2) < ∞ for every θ > ½. The diagonal bound Q_n ≥ A₂^n → ∞ for θ < ½ holds for every g, so θ_c(2) = ½, and the same holds for every rational g ≠ −1. At θ = ½ itself, g = 2 also has Q_n → ∞ (LEAN, EHead/ELink).
  - This is conditional on OL (CONJ). It is not a result about Q_n(2).
- **Honest scope.** This is a modest extension of the separation lemma: the same product-formula squeeze, transferred from offsets to root distances. Its value is that it is exactly the arithmetic input that the overlap-locus conjecture asks of a parameter. g = 2 meets it, and Liouville-type 3-adic g need not.

## 8. Multi-history determinant (orders 19, item E): NO

**Question.** Take m histories (words of length n) landing in one class mod 3^n. Can an auxiliary integer built from them give, via the product formula, a multiplicity bound better than pairwise separation? Experiment e297, g = 2.

1. **Pairwise separation is vacuous at length n.**
   - Y mod 3^n depends on exactly n letters.
   - `separation` / `root_sep` give 3^e < 3^k 2^{S+S′}, which at k = n, e = n always holds.
   - The only pairwise content is spacing: the m offsets G_i ≡ x·2^A mod 3^n lie in [0, 3^n 2^A), so m ≤ 2^A + 1 per total A. That is the trivial bound.
2. **Determinants in the binary data (G_i, 2^{A_i}) give nothing new.**
   - The m-fold binary Vandermonde det[G_i^k 2^{A_i(m−1−k)}] equals ∏_{i<j}(G_j 2^{A_i} − G_i 2^{A_j}), the product of the pairwise minors. This is the classical identity, checked exactly in 400 cases for m = 3, 4.
   - The 3×3 determinant D3 = det[1, G_i, 2^{A_i}] is ≡ 0 mod 3^n, but only mod 3^n.
     - It **vanishes identically** for equal totals (402/402 triples).
     - It also vanishes on 612 structured triples with shared prefixes.
     - With unequal totals its excess divisibility v₃(D3) − n is random-like: P(≥ 1) = 0.40, P(≥ 2) = 0.108, against 1/3 and 1/9 for random integers (n = 9, letters ≤ 4, 75098 triples).
   - Both failure modes of the kill criterion occur: the determinant vanishes identically, or it is no better than pairwise.
3. **The gap that any m-fold method would have to close** (exact DP counts; label VERIFIED):

   | n | max_x N_{2n}(x) | mean | max/mean | trivial 2^{2n}/max |
   |---|---|---|---|---|
   | 6 | 4 | 0.63 | 6.3 | 1.0e3 |
   | 9 | 11 | 1.24 | 8.9 | 2.4e4 |
   | 12 | 31 | 2.54 | 12.2 | 5.4e5 |

   - The true maximal multiplicity is exponentially below the trivial bound. Its ratio to the mean grows slowly, roughly like √n to n.
   - Closing that gap is an equidistribution (mixing) statement about the exponent tuples e_j mod 2·3^{n−j−1} (2 is a primitive root mod 3^k).
   - The product formula sees only archimedean size, and the congruence carries no information beyond mod 3^n. So an auxiliary integer cannot see this gap.
4. **Verdict (INFERENCE beyond the tested constructions).** E is killed.
   - Untested: determinants in the n-dimensional digit vectors (2^{e_{ij}})_j. They satisfy a single linear congruence mod 3^n, so the same objection applies. A Heath-Brown-type determinant method in growing dimension n gives exponents that degenerate.
   - A Stepanov or ERH-type gain would need points of an algebraic variety of bounded dimension and degree. The histories are not such points.

## 9. Positive probability to almost every (orders 19, item G): no invariance found

**Question.** Is {g : sup Q_n < ∞} invariant under a Haar-ergodic map of 2 + 3Z₃? If so, positive measure would give full measure. Experiment e298: θ = 0.51, all 118,098 shell-1 residues mod 3^12, with the late statistic T(g) = Σ_{k=7}^{11} log λ_k from §3.

| map | shell-1 kept | corr(T, T∘φ) | late-bad → late-bad |
|---|---|---|---|
| g⁻¹ | 1.000 | +0.003 | 0/78 |
| g⁵ | 1.000 | +0.004 | 0/78 |
| g⁷ | 1.000 | −0.008 | 0/78 |
| 4g | 0.500 | −0.040 | 0/29 |
| g + 3⁶ (control) | 1.000 | −0.028 | 0/78 |
| random permutation (control) | | −0.002 | |

**The decisive probe.** E1, D2 and R1b are certified unbounded at θ = 0.51 (F_L certificates, §2). Their late statistics are +0.50, +0.39 and +0.27. Their images all decay at the typical rate:

| point | g⁻¹ | g⁵ | g⁷ |
|---|---|---|---|
| E1 | −0.12 | −0.13 | −0.11 |
| D2 | −0.15 | −0.14 | −0.12 |
| R1b | −0.14 | −0.13 | −0.13 |

The typical value of T is about −0.135. 4D2 gives −0.13; 4E1 and 4R1b leave shell 1.

**Verdict.** Kill criterion met, VERIFIED at depth 12 for these maps.
- The unbounded set is not invariant under g⁻¹, g⁵, g⁷ or 4g.
- The exceptional set is attached to exact algebraic coincidences of the specific point, and these maps do not carry overlap roots to overlap roots.
- Observation: g ↦ g⁻¹ leaves the Poisson phases ℓ = log₄g² unchanged up to sign, yet it destroys the exceptional behaviour. This agrees with l2_geometry §7.14 (g = 2 against 2⁻¹: the difference is in κ̂, not in the phase map).
- **INFERENCE.** An ergodic-invariance shortcut from "positive measure" to "almost every" would need a map preserving the word combinatorics, i.e. commuting with the IFS. No such map other than the identity is known in the class.

- **CORRECTION (fresh-agent re-review, 2026-12-21).** The verdict "kill criterion met" above is a logical error. The data stand: T(φ(g)) is exact mod 3^12, and every number above was reproduced. The reading does not.
  - g⁻¹, g⁵ and g⁷ are not ergodic. g⁻¹ is an involution, and the powers act as x ↦ 5x or 7x on the log coordinate, which has finite order mod every 3^j and preserves shells. So invariance under them could never give a 0–1 law. Of the maps tested, only 4g (the odometer x ↦ x+1) is ergodic.
  - The 0–1 route needs G = {sup Q < ∞} invariant up to null sets. If Lemma D holds, G has full measure and is invariant under every Haar-preserving map. Moving three points of the conjecturally null set B, or decorrelating a depth-12 statistic, therefore cannot refute the route.
  - 0/78 is the null expectation (78²/118,098 ≈ 0.05), not evidence.
  - "φ(E1) is bounded" is INFERENCE, not VERIFIED: B is dense, and a typical depth-12 T does not exclude a late onset.
  - Corrected verdict: **no invariance mechanism found** (not "killed").
  - Added by the reviewer (PROVED, elementary): D_{u,v} is monic up to sign, so overlap roots are algebraic integers. 1/E1 and 1/D2 have the non-monic minimal polynomials 3x²+x+1 and 3x³+x+1, so they are overlap roots of no pair. Exact images mod 3^60 of the 48,005 catalogue roots under 1/g, g^{±3}, g⁵, g⁷, 4g and g/4: 0 roots. Under −g²: 2 roots.

## 10. Two inequalities for the critical weight (orders 19, item T): both formulations reduce to LE

The lower inequality θ_c(g) ≥ ½ is the diagonal (LEAN). For the upper inequality:

- **Variational form over the top digits: killed (PROVED, paper, from l2_geometry §7.12).**
  - λ_{n+1} = A₂·∫P_{θ²}dν_{n+1}/ν_{n+1}(𝕋), where ν_{n+1} is the spectral measure of the new layer. It lives on the new primitive 3^{n+1−v}-th roots of unity, v = v₃(log₄g²).
  - For fixed shell, this set of roots does not depend on g. The supremum of the Rayleigh quotient over all layer functions is max_ω A₂P_{θ²}(ω), taken at the root nearest 1. As n → ∞ it tends to W_θ(1) = 3(1+θ²)/(1+θ)² = 3ρ₀, which is > 1 for every θ ∈ (0, 1).
  - The infimum is attained near ω = −1.
  - So no variational bound on Π λ_k that ignores where ν puts its mass can be < 1. An upper bound needs ν to give little mass to the near-resonant roots (ω close to 1). That is exactly the coupling between ℓ(g) and the layer spectrum, i.e. LE, which the order wanted to avoid.
  - The barrier g = −1 is the case in which ν sits entirely at ω = 1, and it attains 3ρ₀ (5/3 at ½).
- **Fixed-point form: killed (INFERENCE).**
  - Write the density as a fixed point of f = R_g U f, with U f(z) = θf(z) + 3(1−θ)f((z−1)/3)·1[z ≡ 1 (3)] (independent of g) and R_g f(y) = f(gy) unitary.
  - A g-dependent equivalent norm in which the iteration contracts would have to make the layer map a contraction. In L² its norm on the layer is the supremum above, √(3ρ₀) > 1 at every level.
  - Any equivalent norm differs from L² by a bounded factor, so it cannot remove a growth factor that is uniform in the level. It can only weight frequencies by their phase, which again encodes the coupling.
- **Finding recorded.** Both formulations reduce to LE, i.e. to the per-shell mass of κ̂ near resonant phases. There is no second inequality that avoids the coupling: the obstruction is the supremum W_θ(1) = 3ρ₀ > 1, which is the barrier's growth rate.

- **CORRECTION (fresh-agent re-review, 2026-12-21; reviewer's computation, VERIFIED by independent singular values, not yet reproduced by me).**
  - **The variational supremum is wrong in shell 1.** There κ is supported on log ≢ 0 mod 3, because Y is a unit. Translation by a unit ℓ does not preserve that support, so point masses at the root nearest 1 are not admissible layer functions.
  - The true one-step bounds come from compressing the circulant with symbol P_r (r = θ²) to the two allowed residues mod 3:
    - sup = A₂(1+r)(1+r²)/(1−r³): 1.3492 at ½, 1.3332 at 0.51;
    - inf = A₂(1−r)²(1+r)/(1−r³): 0.7143 at ½, 0.6836 at 0.51.
    - These replace 3ρ₀ = 5/3 at ½.
    - They are identical for g = 2, 5 and E1, so they are g-independent within the shell.
    - Sampled shell-1 λ_k (31,580 values, k ≤ 17) stay in the band; the largest is 1.148.
  - In shells ≥ 2 (ℓ ≡ 0 mod 3) the support is U-invariant, and the max over roots above is attained.
  - What survives: the shell-1 supremum is still > 1 for every θ ∈ (0, 1), but it tends to 1 (not to 3ρ₀) as θ → 1. By-product: a sharper shell-1 λ-band than §6.2's Harnack band (VERIFIED; paper proof only sketched).
  - **The fixed-point "kill" is invalid as argued.** A one-step norm above 1 does not force growth of the iterates. The m-step supremum G_m over layer-k₀ data decays at θ = 0.6, g = 2, k₀ = 3: 0.967, 0.777, 0.612, …, 0.162 at m = 9 (about 0.76 per step), while the product of one-step suprema grows.
    - At θ = 0.51, g = 2, G_m peaks at 1.47 (m = 6) and then falls to 1.415 (m = 10). At E1 it grows about 1.11 per step.
    - So a g-dependent adapted norm is not ruled out for typical g. The open question is whether G_m decays uniformly in k₀ (burn-in ≈ 2 steps at k₀ = 3, ≈ 3 at k₀ = 6): a mixing statement.
  - Corrected finding: "reduces to LE" remains plausible (INFERENCE), but the proof above does not establish it.

## 11. Weighted statistics (orders 19, item S; e299)

**Estimators.** The excess e_k = λ_k(2)/M̄_k − 1 for k = 8…17 (e283 tables) is fed to:
- (A) Aitken Δ² on the ratio sequence;
- (P) two-mode Prony on windows of four terms, which is exact for a r^k + b s^k;
- (T) a tail-corrected log-product.

The control, synthetic 0.003·0.85^k − 0.004·0.6^k, is recovered exactly (0.8500, 0.6000).

| θ | raw ratio (k = 13–16) | Prony leading mode (windows 10–13 … 14–17) | log Π_{k≤17} λ/M̄ | tail-corrected Π |
|---|---|---|---|---|
| 0.5 | 0.896, 0.912, 0.893, 0.881 | 0.916, 0.916, 0.908, (−1.03), 0.856 | +0.00765 | 1.0130 |
| 0.51 | 0.947, 0.960, 0.926, 0.905 | 1.012, 0.994, 0.958, (−2.5), 0.857 | −0.0278 | 0.9771 |
| 0.55 | sign change at k ≈ 14 | unstable | −0.196 | 0.8235 |
| 0.6 | 0.680, 0.681, 0.675, 0.638 | 0.679, 0.681, 0.680, 0.682 (Aitken) | −0.474 | — |

**Reading (VERIFIED numbers, INFERENCE reading).**
- At θ = 0.6 there is a single clean mode at 0.680 ± 0.002.
- At θ ≤ 0.51, cancelling one correction does not stabilise the rate: the leading Prony mode drifts 0.92 → 0.86 over k = 12–17.
- A consistent second mode ≈ −0.61 appears at θ = ½, 0.501 (windows 10–13, 11–14). It is a k-parity oscillation, visible in the raw ratios as 0.948, 0.896, 0.912, 0.893.
- So the slow rate is non-stationary (pre-asymptotic), not contaminated by a fixed lower-order term. Weighted sums cannot sharpen it on k ≤ 17.
- The tail-corrected product at ½ is 1.0130, inside the earlier 1.011–1.014 range (§7.13 of l2_geometry). No sharper σ(2).
- Kill: S gives no improvement on this data. The parity mode is the one new observation.

- **CORRECTION (fresh-agent re-review, 2026-12-21).** The implementation holds, and Prony is not a rounding artefact: under ±5e−9 noise every mode moves ≤ 0.003. Two readings are weaker than stated:
  - **The "consistent −0.61 mode" is not a mode.** Across windows the second root is −0.62, −0.61, −0.30, then +0.90 paired with −1.03, then +0.60. It is a real feature of k = 10–14, not a stationary mode.
    - No stationary sum of ≤ 6 geometric modes fits. Linear-prediction residuals are 1e−5 to 4e−5 against 3e−9 noise.
    - So "non-stationary" holds, but 10 points cannot separate "pre-asymptotic" from "many modes".
  - **The tail-corrected product depends on the assumed tail rate.** Higher-order fits put the slow mode near 0.90 at ½ (0.92–0.93 at 0.51), not 0.856.
    - The product is 1.0129, 1.0157 and 1.0173 for r = 0.856, 0.90 and 0.916.
    - Only the first lies inside the quoted 1.011–1.014 range. The honest range at ½ is 1.013–1.017.

## 12. Is the bad set algebraic? Low-height polynomials (orders 20, item P; e302, pre-registered d359fb4)

**Population.**
- Polynomials: irreducible f ∈ Z[x], deg 1–4, coefficients in [−6, 6], with a simple root ≡ 2 mod 3. That gives 28,557 distinct unit roots; excluded are 18,267 with a multiple root mod 3 and 10,776 reducible ones.
- Shells: s1 21,536, s2 6,998, s3 22.
- C = root of an L ≤ 4 collision polynomial (e291 catalogue, matched mod 3^40).
- BAD iff T = Σ_{k=7}^{11} log λ_k ≥ 0.

**2×2 tables, shell 1** (the main table, as pre-registered):

| θ | C: BAD / GOOD | N: BAD / GOOD | P(BAD \| C) | P(BAD \| N) | Fisher p |
|---|---|---|---|---|---|
| 0.505 | 5 / 7 | 35 / 21489 | 0.417 | 0.0016 | 1.3e−11 |
| 0.51 | 5 / 7 | 9 / 21515 | 0.417 | 0.0004 | 4.1e−14 |

Shell 2: 1/1 against 43/6953 at 0.505 (p = 0.012); 0/2 against 7/6989 at 0.51. Shell 3: no C roots.

**The collision class C in shell 1** is 12 polynomials, all with constant term ±3. They are sorted by T at 0.51; certified θ_c^(4) is in brackets.

| polynomial | θ_c^(4) | T at 0.51 |
|---|---|---|
| **x² + x + 3** (E1) | 0.5199 | +0.501 |
| **x³ + x² + 3** (D2) | 0.5063 | +0.388 |
| **x³ + x² − 3** | 0.5051 | +0.041 |
| **x³ + 4x² + 3x + 3** | 0.5045 | +0.022 |
| **x² − 2x + 3** | 0.5017 | +0.016 |
| x⁴ + x³ + 3 | 0.5013 | −0.066 |
| x⁴ + x³ + 4x² + 4x + 3 | 0.5011 | −0.095 |
| x⁴ + x³ + x² + x + 3 | 0.5011 | −0.096 |
| x⁴ + x³ − 3 | 0.5012 | −0.099 |
| x⁴ + x³ + 3x² + 3x + 3 | 0.5011 | −0.100 |
| x⁴ − 2x³ + 3x² − 3x + 3 | 0.5001 | −0.122 |
| x⁴ + x³ + 3x² + 3 | 0.5000 | −0.144 |

- T is monotone in θ_c^(4), with a single exception (x⁴ + x³ − 3, 0.5012, sits between two 0.5011 entries).
- **Pre-registered expectations.**
  - E-a (C-but-GOOD are the weak roots, θ_c^(4) < θ − 0.002): 7/7 at both θ.
  - E-c (certified roots are BAD): 3/3 and 1/1.
  - E-b (N-but-BAD explained by continuity within 7 digits of a θ_c ≥ 0.505 root, or by an L ≤ 5 exact root): only 11/35 at 0.505 and 5/9 at 0.51.
- **Post hoc** (labelled; not pre-registered). Adding the L = 5 root 911060057, pair (1,2,1,1,2)~(3,1,1,1,1), θ_c^(7) ≥ 0.508:
  - all 9/9 N-but-BAD at 0.51 lie within ≥ 8 digits of the strong roots or of it, with median T = +0.123;
  - at 0.505, 20/35 do, and the other 15 are marginal (T ≤ 0.03, the noise tail of the T ≥ 0 rule).
  - E-b's exact-equality test missed this proximity.
- **Depth-18 check** of four unexplained N-but-BAD roots, among them a 12-digit neighbour of 911060057 and the marginal case: all are **transient bumps**. λ_k/M̄_k is about 1.05 for k ≤ 10, then it detaches and returns to 1.000 by k = 14–17.

**Verdict (VERIFIED; label INFERENCE for the general reading).** Kill not met; the classes differ by a factor of about 260 (at 0.505) and about 1000 (at 0.51). At depth 11 the bad set among low-height algebraic points consists of:
- (i) exact collision roots of sufficient strength (θ_c > θ);
- (ii) 3-adic neighbours of those, out to their detachment depth;
- (iii) marginal noise.

No non-collision polynomial root is persistently bad. The weak collision roots (θ_c just above ½) are good at this depth, as their certificates predict. This is evidence for CONJ-R and OL; it is not a proof.

- **CORRECTION / addendum (fresh-agent review of §12–14, 2026-12-21; reviewer rebuilt everything on CPU, tables reproduced exactly).**
  - **Main result HOLDS.** It is not circular: C is defined from c_u − c_v with no Q input. Dropping the roots already certified by §2 (θ_c^(4) ≥ θ), it stays significant: 2/9 BAD, p = 1.0e−4 at 0.505; 4/11 BAD, p = 2.6e−11 at 0.51.
  - **New control, which strengthens the result.** Non-collision roots of collision shape (monic, constant term ±3): 0/633 BAD at both θ. C against these gives p = 8.7e−10. The shape alone does not make a root bad.
  - **The "constant term ±3" pattern is forced, not found.**
    - h = g^{A−min(u_L,v_L)}(c_u − c_v) has h(0) = ±3^{L−2}: the i = L−1 terms cancel, so i = L−2 gives the lowest power. It also has leading coefficient ±1 and h(1) = 0.
    - So the irreducible factor through a class-2 root has f(0) = ±3^j with 0 ≤ j ≤ L−2.
    - For |u₁−v₁| = 2, j = 0 would force f = g + 1 (the barrier), so j ≥ 1 (reviewer's proof, PROVED paper). For m = 4 this is VERIFIED only: no j = 0 among 4,808 factors (L ≤ 4) and 4,000 sampled L = 5 pairs.
    - The height cap 6 then forces j = 1. Most L = 4 factors have j = 2 (constant ±9) and are cut by the cap.
    - Equivalently, every class-2 overlap root is Galois-conjugate to a non-unit root (E1 against 3/E1).
  - **Downgrade.** "No non-collision root is persistently bad" rests on depth-18 runs of only 4 roots, three of them neighbours of one strong root. At 0.51, 5 of the 9 N-but-BAD roots agree with a strong root to 10 digits, so their T over k = 7–11 is that root's own profile, a window artefact. This verdict is INFERENCE, not VERIFIED.
  - The pre-registration commit precedes the results by about 3.5 minutes. The order is recorded, but nobody else can confirm it.

## 13. Bump law near E1 and D2 (orders 20, item B; e303)

**Setup.** g_m agrees with z ∈ {E1, D2} to exactly m digits (random different digit m, random higher digits), m = 4…14, three perturbations each, θ ∈ {0.505, 0.51}, depth K = 17.

- **Detachment: n*(m) = m exactly** in all 132 cases (c = 1.000, zero spread).
  - Part of this is forced: λ_k depends only on g mod 3^{k+1}, so g_m is identical to z for k ≤ m − 1.
  - The content is that detachment is immediate and permanent. The profile of log(λ_k/M̄_k) shows a dip of −0.05 to −0.07 at k = m, then |x_k| ≤ 0.008 for every k > m (VERIFIED, E1 at θ = 0.51, m = 6, 9, 12).
- **Plateau: linear in m and independent of depth.** The accumulated excess P(m) = Σ_k log(λ_k/M̄_k) changes by ≤ 0.02 between k = m and k = 16.

  | z, θ | P(m) fit | late per-level excess ε(z) of z |
  |---|---|---|
  | E1, 0.505 | −0.380 + 0.1204 m | 0.126 |
  | D2, 0.505 | −0.237 + 0.1078 m | 0.094 |
  | E1, 0.51 | −0.365 + 0.1221 m | 0.130 |
  | D2, 0.51 | −0.199 + 0.1071 m | 0.097 |

- **Bump law (VERIFIED m ≤ 14).** A point at distance 3^{−m} from an exceptional root z gets a bounded, permanent multiplicative bump in Q:

  log(Q_∞(g)/Q_∞^model) ≈ Σ_{k<m} x_k(z) + dip ≈ ε(z)·m − b(z).

  Nothing grows after detachment. Kill criteria (no detachment; n* not linear): not met.

- **CORRECTION (same review): §13 is weaker than stated; most of it is an identity.**
  - λ_k depends only on g mod 3^k, so λ_k(g_m) = λ_k(z) for k ≤ m−1. n* ≥ m is forced, and with the "stays above 0.1·|λ(z) − M̄|" rule, n* = m is nearly automatic. "c = 1.000, zero spread" carried almost no risk.
  - The plateau is P(m) = Σ_{k<m} x_k(z) + dip + tail, so its slope ε is just the mean of the root's own profile x_k(z): 0.12 for E1 at 0.51.
  - The real content: dip + tail does not depend on m. The reviewer measured x_m = −0.058 to −0.069 for E1 and −0.07 to −0.096 for D2 (m = 3–7). This holds (VERIFIED).

## 14. Budget test at g = 2 (orders 20, item B2; e304): obstruction found

**Feasible part (L ≤ 5 catalogue, θ = ½).**
- 180 catalogue roots lie within d ≥ 6 digits of 2. All are weak (θ_c^(4) at the resolution floor), and none lies beyond d = 9.
- The superposition prediction is x_k(2) ≈ B_k = Σ_{ρ: d(ρ) > k} ε(ρ), where ε is measured from λ_{12..16} of each root.
- The noise floor (20 random units) is sd(ε) = 1.1e−4.

| k | x_k(2) | B_k | roots with d > k |
|---|---|---|---|
| 6 | −1.45e−3 | +3.2e−3 | 65 |
| 7 | +9.2e−4 | +1.3e−4 | 17 |
| 8 | +1.58e−3 | +2.1e−3 | 3 |
| 9–16 | +1.6e−3 … +9.9e−4 | 0 | 0 |

- For k ≥ 9 the L ≤ 5 catalogue has nothing to offer. By H, a root agreeing beyond k digits needs a pair of length L ≥ k/(1 + log₃2) ≈ k/1.63, so 2's excess at k = 9–16 can only come from pairs of length ≥ 6–10.
- At k ≤ 8 the orders of magnitude match but the signs do not (k = 6).
- An exhaustive test with L ≤ 12, as ordered, is infeasible: about 6^12 words per length.

**Obstruction: the additive budget diverges for every θ < 1** (INFERENCE; heuristic count).
- A primitive pair of length L and total A has ε ≈ (2/L)·3^L p_u p_v·A₂^{−L}, from merging one class in F_L.
- There are about C(A−1, L−1)² such pairs.
- With p_u p_v = (1−θ)^{2L} θ^{2(A−L)}, the sum Σ_{L,A} N(L,A)·ε(L,A) has the generating form Σ_n (√x + √y)^{2n}, with x = 3(1−θ)²/A₂ = 1 − θ² and y = θ².
- Since (√(1−θ²) + θ)² = 1 + 2θ√(1−θ²) > 1 for every θ ∈ (0, 1), **Σ_ρ ε(ρ)·d(ρ) = ∞ even with d(ρ) ≥ 1.** H's bound on d does not help.

- **Precision.** The measured bump has a negative intercept, b(z) ≈ 3ε(z) for E1 and 2ε(z) for D2: the dip and the early levels. So bump(ρ, d) ≈ ε(ρ)(d − b/ε) is negative for d ≤ 2, which is where almost all roots sit. The additive ledger is therefore an indefinite sum: positive and negative parts both diverge. It is not a convergent bound. This does not rescue additivity; it says the accounting needs exact cancellation.

**Consequence for the plan "H + bump law ⇒ θ_c(2) = ½".**
- An additive superposition of bumps cannot give it.
- **The missing lemma is a non-additive interaction bound.** Bumps of distinct overlap roots must combine sub-additively (quasi-orthogonally): their total effect on log Q is bounded by a convergent functional of the root set, not by Σε·d.
- That is an equidistribution statement about how the near-coincidences of exponentially many pairs at g interfere. It is the standing wall (LE) again, now in root coordinates.
- Note the base: √(1−θ²) + θ plays the role that the layer supremum W_θ(1) plays in §10. Both exceed 1 for every θ, and both say that worst-case accounting is hopeless.

- **CORRECTION (same review): §14's conclusion holds, but its argument is partly wrong.**
  - **Arithmetic right, wrong sum.** The base (√(1−θ²)+θ)² is computed correctly (1.866 at ½), but the sum Σ ε·d ignores **registration**. A pair of length L cannot act before depth L (measured: x₁ = 0, then a ramp to ε by k ≈ 4 for an L = 3 pair). H gives d ≤ 1.63L, so most roots have d < L and contribute about 0.
    - The registered typical-g budget per length is about 0.4·A₂^{−L}/√L, with base 1/A₂.
    - So "diverges for every θ < 1" is WRONG for the registered ledger. Below ½ that base is < 1; at ½ the outcome hangs on polynomial factors.
  - **Stronger refutation (reviewer, INFERENCE).** For θ > ½ that typical-g budget still diverges exponentially (the L = 40 term at θ = 3/5 is about 2.3e3). This contradicts Theorem A (LEAN) and e304's own random-unit control (sd ε = 1.1e−4).
    - So the **uncentred** additive ledger is already false at a typical g. Since M̄_k is the exact shell mean, E_g x_k ≈ 0 forces centring: dips must balance bumps.
    - The conclusion "the missing lemma is a centred, non-additive interaction bound ≈ LE" therefore HOLDS, on a cleaner argument.
  - **The negative-intercept remark (the "Precision" bullet above) is WRONG.**
    - It extrapolates the fit below m = 4.
    - The intercept is a registration delay: b/ε ≈ 3.0 and 2.5, against L = 3 for both pairs.
    - Measured small-d bumps lie inside the generic spread (generic P = −0.007, sd 0.17): E1 d = 2: −0.08 ± 0.13, d = 3: +0.08 ± 0.12; D2 d = 2: −0.05 ± 0.17, d = 3: −0.01 ± 0.14.
    - The "indefinite ledger" reading is withdrawn.

## 15. Orders (21) record (2026-12-21)
- **P, stated precisely.** The data support "bad only via collision", not "bad iff collision".
  - 58 % of the collision roots are fine (C: 5/12 BAD).
  - Every non-collision BAD root seen so far sits within a few digits of a strong collision root (transient bumps). This last part is INFERENCE (§12 correction).
- **Strategic note.** g = 2 is super-separated: a typical g is closer to collision roots than the height bound H allows for 2 (about 1.26·A digits against 1.13·A; e301 Hyp_1 fractions 0.953 → 0.900 as L goes 4 → 5). So 2 lies in a measure-zero class (INFERENCE).
  - No almost-every-g theorem (Lemma D) can reach 2 by itself.
  - The right target is Hochman-type: exponential separation ⇒ θ_c(g) = ½ (CONJ-R, §7.15 of l2_geometry).

## Numerical θ_c of the three strongest roots by single-point depth recursion (e336, depth 16; 2026-12-21)
Greedy persistent-lift continuation from k = 12 to 16 follows each root exactly: final g ≡ E1, D2, R1b mod 3^17 (the first 12 digits are seeded from the e335 residues). λ₁₆ (δ_{k+1}/δ_k at the point; checked against brute force for k ≤ 10 by the §7.8h reviewer):

| θ | 0.50 | 0.51 | 0.52 | 0.53 | 0.54 | 0.55 | 0.56 | 0.57 |
|---|---|---|---|---|---|---|---|---|
| E1 | 1.1298 | 1.1089 | – | 1.0676 | 1.0471 | 1.0266 | 1.0060 | 0.9854 |
| D2 | 1.0958 | 1.0725 | 1.0496 | 1.0269 | 1.0044 | 0.9821 | – | – |
| R1b | 1.0794 | 1.0545 | 1.0297 | 1.0050 | 0.9804 | 0.9559 | – | – |

- **Numerical θ_c (λ_∞ = 1; INFERENCE, depth 16).**
  - E1 ≈ 0.563–0.565 (Aitken on λ₁₇, §7.8h review).
  - **D2 ≈ 0.542**; its λ drifts down by ≈ 0.0006 over 2 levels, so the true value is slightly lower.
  - **R1b ≈ 0.532**; its λ drifts down by ≈ 0.0003.
- These are consistent with the earlier "true θ_c(D2) ≈ 0.53–0.54" (§1).
- **The ordering differs from the certificates.** §1b notes that "at L = 7 R1b certifies above D2", but numerically D2 (0.542) > R1b (0.532). So F_L certificate rankings are not reliable guides to the true θ_c ordering (INFERENCE). As with E1 (certified sequence saturating near 0.546 against a true ≈ 0.564), the certificates seem to stop short.
- Φ along the roots at k = 16, θ = ½: E1 0.2504, D2 0.1914, R1b 0.1588; ρ ≈ 0.50 for all three.
- **Weaker roots (e336 with all 16 digits forced to the root, m from the discrete log of −g mod 3^17; the E1/D2/R1b values reproduce the greedy finals).** λ₁₆ at the root (λ_k is stable to ±0.0003 for k = 12…16 in every case):

  | root (certified θ_c^(4) from the table above) | θ = 0.50 | 0.505 | 0.51 | 0.52 | numerical θ_c |
  |---|---|---|---|---|---|
  | shell-2 root 1009181960 (0.50656) | 1.0729 | 1.0605 | 1.0481 | 1.0234 | ≈ 0.530 |
  | L5 911060057 (θ_c^(7) ≥ 0.50805) | 1.0546 | 1.0415 | 1.0284 | 1.0024 | ≈ 0.521 |
  | D4 243646589 (0.50506) | 1.0335 | 1.0219 | 1.0104 | 0.9880 | ≈ 0.515 |
  | R5 112142561 (0.50451) | 1.0279 | 1.0157 | 1.0037 | 0.9799 | ≈ 0.512 |

  - Φ at the root (k = 16, θ = ½) is 0.146, 0.109, 0.066, 0.056 respectively.
- **Census of numerical θ_c (INFERENCE, depth 16):** E1 0.564 > D2 0.542 > R1b 0.532 > shell-2 root 0.530 > L5 0.521 > D4 0.515 > R5 0.512.
  - Every root is supercritical somewhat above its certified θ_c, by 0.008–0.03.
  - Larger Φ at the root means a larger θ_c, roughly monotone (E1 0.250 → 0.564; R5 0.056 → 0.512).
  - Consistent with §183's late log λ at 0.51: D4 +0.008 against our log 1.0104 = +0.010; R5 +0.003 against +0.0037.
