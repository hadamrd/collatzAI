# Track X: local dimensions of μ_θ at rational-cycle points (e227, 2026-12-20)

Script: `experiments/e227_cycle_localdim.py θ 14` (exact law ν_n mod 3^n, n ≤ 14, letters ≤ 80, capped runner,
peak 614 MB). Observed slope = log₃(ν_{N−L}/ν_N)/L at N = 14, L = 6 (L = 7 on the −17 cycle), so a full
period is averaged. α_w := −log P(w)/(|w| log 3). Baseline: 50 Haar-random units (μ lives on Z₃^×).

**Conjecture tested (director):** the points with non-typical local dim are exactly the fixed points x_w of words,
with dim(x_w) = α_w. **Verdict: FALSIFIED in both directions** (details below).

## Two elementary facts
- **Lemma 1 (PROVED).** μ(x_w + 3^{km}Z₃) ≥ P(w)^m, k = |w|. Hence ν_n(x_w) ≥ P(w)^{⌈n/k⌉} and the upper local
  dim at x_w is ≤ α_w: α_w is always an UPPER bound. *Proof.* Iterating stationarity km times gives
  μ = Σ_{|u|=km} P(u)(φ_u)_*μ ≥ P(w)^m (φ_{w^m})_*μ. Also φ_{w^m}(y) = x_w + (3^k 2^{−S})^m (y − x_w), so
  φ_{w^m}(Z₃) ⊂ x_w + 3^{km}Z₃. Evaluate at that ball: μ(ball) ≥ P(w)^m μ(Z₃). ∎
  The same argument gives μ(φ_u(B)) ≥ P(u)μ(B), and φ_u(B(x,r)) = B(φ_u(x), 3^{−|u|}r). So every forward
  image φ_u(x_w) also has upper local dim ≤ α_w.
- **Lemma 2, halving identity (PROVED).** Let h(y) = y/2. Then h∘φ_a = φ_{a+1}, so
  h_*μ = θ^{−1}(μ − p₁(φ₁)_*μ). Since (φ₁)_*μ lives on φ₁(Z₃) = 2 + 3Z₃, **μ(B) = θ·μ(2B) for every Borel
  B ⊂ 1 + 3Z₃**. In particular ν_n(−1/2) = θ·ν_n(−1) for every n. VERIFIED: |ratio − θ| ≤ 4e−16, n ≤ 14, all three θ.
- **Fact 3 (PROVED).** x_w = c_w/(2^S − 3^k) with c_w > 0 an integer and 2^S − 3^k odd. So every x_w has odd
  reduced denominator, and **−1/2 is not a fixed point of any φ_w**. Also α_w < 1 iff P(w)^{1/k} > 1/3. At θ = ½,
  P(w) = 2^{−S}, so α_w < 1 iff 2^S < 3^k iff **x_w < 0**: at θ = ½ the informative cycles are exactly the negative ones.
- VERIFIED (exact Fractions): φ_w(x_w) = x_w for every word used; the 5356 primitive words of length ≤ 6 with
  letters ≤ 4 have pairwise distinct fixed points. −17 = fix(φ_{4112111}), and −5/−7 = fix(φ_{21})/fix(φ_{12}).

## Table, θ = ½ (VERIFIED numerics, N = 14; random units: 1.010 ± 0.049, range 0.84–1.07)
| point | word | α_w (pred) | observed |
|---|---|---|---|
| −1 | 1 | 0.6309 | 0.6304 (last increment 0.6308) |
| −29/11, −23/11, −19/11 | 112 | 0.8412 | 0.829, 0.828, 0.824 |
| −5, −7 | 21, 12 | 0.9464 | 0.921, 0.917 (2-period means rising 0.892 → 0.924) |
| −17 cycle (7 points) | 4112111 | 0.9915 | 0.940–0.960 |
| 1 | 2 | 1.2619 | 1.075 (increments falling 1.096 → 1.050) |
| 1/5 | 3 | 1.8928 | 1.013 |
| 1/13 | 4 | 2.5237 | 1.110 |
| −1/2 = φ₂(−1) (not a cycle point) | — | (≤ 0.6309, Lemma 1) | **0.6304 = −1 exactly (Lemma 2)** |
| −1/4 = φ₃(−1), 1/8, −1/8 | — | (≤ 0.6309) | 0.630 |
| 2/7, 1/7, 5, 7 | — | — | 1.04, 1.04, 1.02, 1.02 (typical) |
| 1/2 = φ₃(1), 1/4, 2 | — | — | 1.075 (identical increments to 1) |
| coding 1^∞ with 2 at square positions | — | (≤ 0.6309) | last increment 0.641 |

- All 83 cycle points tested (lengths ≤ 3 with letters ≤ 4, plus the −17 cycle) at θ = ½, 0.6, 0.4 (VERIFIED):
  - **α_w < 1 (13 / 4 / 13 points):** observed − α_w ∈ [−0.052, 0], [−0.065, −0.010], [−0.020, 0.000]. That is
    always just below the bound, approaching it from below where the increments are watched.
  - **α_w > 1 (70 / 79 / 70 points, α_w up to 2.97):** observed mean 1.016 / 1.000 / 1.056, against random
    1.010 / 1.001 / 1.046. **These cycle points are typical, not α_w.**
- θ = 0.6: dim(−1) increments 0.797 → 0.828, slowly rising to α₁ = 0.8340; random 1.001 ± 0.016.
  θ = 0.4: −1 at 0.4650 = α₁ (4 digits); −5/−7 at 0.877/0.876 vs 0.8820; 112-cycle at 0.738–0.741 vs 0.7430.
- **Max mass (VERIFIED):** argmax ν_n = −1 mod 3^n for every n ≤ 14 and all three θ. The largest mass outside
  B(−1, 3^{−6}) sits at −1/4 = φ₃(−1) (θ = ½, 0.4) and at 1/8 = φ₁φ₃(−1) (θ = 0.6). Both are images of −1.

## Falsification answers
1. *Does a cycle point show typical scaling?* **Yes.** Every cycle with P(w)^{1/|w|} < 1/3 does: e.g. 1/13 at
   θ = ½ gives 1.11 against a prediction of 2.52, and 1/5 gives 1.01 against 1.89 (VERIFIED). At θ = ½, El
   Jaouhari's ess inf f > 0 (Lean, our build passed; SOURCED) would force dim ≤ 1 at every point. At x = 1 the
   increments are still > 1 and falling at N = 14 (θ = 0.4: 1.14–1.20); whether the limit is 1 is undecided (INFERENCE: → 1).
2. *Does a non-cycle point show anomalous scaling?* **Yes.** −1/2 has exactly the scaling of −1 (PROVED, Lemma 2).
   The anomalous set contains ∪_u φ_u(−1), which is dense in Z₃^× when p₁ > 1/3, i.e. θ < 2/3 (PROVED given
   full support on units). It also contains non-periodic codings rich in 1s (upper dim ≤ α₁ PROVED by Lemma 1's
   argument; irrationality of that point is INFERENCE).
- **Amended statement (CONJ):** dim(x) = min(d_typ, inf{α_w : x = φ_u(x_w) for some u}) at rational x, where only
  cycles with α_w < d_typ matter. Rationals outside these forward orbits are typical. Consistent with every point above.

## L^q spectrum as a cycle sum (short)
- **Identity (PROVED).** Σ_{|w|=n} P(w)^q = (Σ_a p_a^q)^n = 3^{−nT(q)}, with T(q) = −log₃[(1−θ)^q/(1−θ^q)]. With the
  distinctness above, the left side is a sum over the period-n rational cycle points.
  So the existing conjecture τ(q) = min(q−1, T(q)) (q ≥ 1; lq_3adic.md §10, e99) *is* the "sum over cycles" candidate.
  Nothing new is claimed. A single best cycle gives only τ ≤ qα₁, which is weaker since Σp_a^q > p₁^q.
- **Large-q check (VERIFIED, N = 14).** τ increment/q at q = 40: 0.6308 (θ = ½, α₁ = 0.6309); 0.8267 (θ = 0.6,
  α₁ = 0.8340, slow like −1 itself); 0.4650 (θ = 0.4, α₁ = 0.4650). The increment approaches min(q−1, T(q)) from below
  (θ = ½, q = 4: 2.426 vs 2.465). So **τ(q)/q → α₁ = min local dim, governed by the cycle −1**.

## Pair-operator slow mode (INFERENCE, one paragraph)
- The −1 cusp contributes a convergent geometric series to Q_n = 3^nΣν_n². Cells at depth j around −1 carry density
  ≈ (3p₁)^j, so the terms are ∝ (3p₁²)^j. That is the 3p₁² self-loop of the pair operator (3/4 at θ = ½).
- Lemma 2 is the measure-level form of the Syracuse/dilation identity h∘φ_a = φ_{a+1}. So the cycle points and their
  2-power dilates enter Q_n through the dilation pair state 2Z+1 (phase_diagram.md 1d, "dilation pair state 2Z+1").
- The slow rate r ≈ 0.80 differs from 3/4, so it is not the −1 cusp alone. Not pursued.

## Closing lemma and final record (orders (11), 2026-12-20). Track X is CLOSED; no further numerics.

**Lemma (LEAN, `experiments/lean/BetCycles.lean`).** Standard axioms, leanchecker passed, prior-art grep none. Audited by e230 (exact Fractions, all 19530 words of length ≤ 6 with letters ≤ 5, BAD = 0, both wrong variants fail) and by kernel `norm_num` instances in BetCyclesAudit.lean.

Setup: write φ_w as y ↦ αy + β, with α = 3^k/2^S (S = Σwᵢ, k = |w|) and β > 0. Then fix(φ_w) = β/(1−α).
- `fixW_neg_iff`: fix(φ_w) < 0 ⟺ 2^S < 3^k. The sign is the same at every point of the cycle, because rotations of w keep S and k.
- `Pw_closed`: P(w) = (1−θ)^k θ^{S−k}. Hence P(w)^{1/k} = (1−θ)θ^{ρ−1}, with ρ = S/k.
- `cheap_half_iff_neg`: at θ = ½, P(w) > 3^{−k} (cheap) ⟺ 2^S < 3^k ⟺ the cycle is negative.
- `rho_two_never_cheap`: if ρ = 2 (S = 2k), then P(w) ≤ 4^{−k} < 3^{−k} for every θ ∈ [0,1], since (1−θ)θ ≤ ¼. This covers the trivial cycle 1 = fix(φ₂) and every word with ρ = 2.
- Kernel-checked cycle points: fix[1] = −1, fix[2] = 1, fix[1,2] = −7, fix[2,1] = −5.

**Sharper general-θ fact (PROVED, elementary; numeric root).** max_θ (1−θ)θ^{ρ−1} = (1/ρ)(1−1/ρ)^{ρ−1}, attained at θ = 1−1/ρ. This is strictly decreasing in ρ and equals 1/3 at **ρ\* = 1.64179**.
- So a word can be cheap at some θ iff ρ < ρ\*.
- ρ\* > log₂3 = 1.58496. Hence **some positive cycles (log₂3 < ρ < 1.6418) are cheap at some θ ≠ ½**, near θ ≈ 0.37–0.39.
- Example (kernel-checked wrong variant): w = [1,1,2,2,2] has fix = 653/13 > 0 and is cheap at θ = 0.39.
- "Cheap ⟺ negative" is a θ = ½ statement. It does not extend to all θ.

**Final record at θ = ½.**
- **Singular set = the backward orbit of the negative cycles.** The set of rational points x with local dimension below the typical value is {φ_u(fix φ_w): w a negative-cycle word}. Status: **CONJ**. The upper bound dim(φ_u(fix φ_w)) ≤ α_w < 1 is **PROVED**, by the ball-mass argument above together with the dilation lemma.
- **Positive cycles are invisible: PROVED as a bound, given the lemma.**
  - At θ = ½ every positive-cycle word has P(w) < 3^{−k}, so α_w > 1: the cycle-mass bound puts no constraint below the typical scaling.
  - The observed scaling there is typical (VERIFIED, table above).
  - "Invisible" means that the cycle contributes no anomaly through its own word. It is not a proof that the local dimension equals 1.
