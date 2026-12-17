# The Krasikov–Lagarias system in the limit: a 3-adic Markov chain

Status labels: **PROVED** (full argument below, elementary), **VERIFIED** (computed), **CONJ** (conjecture).

## Setup

- **Notation.** α = log₂3. Let U = {y ∈ ℤ₃ : y ≡ 2 (mod 3)}, with μ the normalised Haar measure on U. Let
  [3^k] = {m mod 3^k : m ≡ 2 (mod 3)}, which has 3^{k−1} classes.
- **The KL system L_k(λ)** (Krasikov–Lagarias 2003, (2.9)–(2.14)) has variables c_m ≥ 1 for m ∈ [3^k] and auxiliaries
  a_{m'} for m' ∈ [3^{k−1}]:

  | class | constraint |
  |---|---|
  | m ≡ 2 (9) | c_m ≤ λ⁻²·c_{4m} + λ^{α−2}·a_{(4m−2)/3} |
  | m ≡ 5 (9) | c_m ≤ λ⁻²·c_{4m} |
  | m ≡ 8 (9) | c_m ≤ λ⁻²·c_{4m} + λ^{α−1}·a_{(2m−1)/3} |
  | auxiliaries | a_{m'} ≤ c_{m'+t·3^{k−1}} for t = 0, 1, 2 (the three lifts) |

- **KL Thm 2.2:** feasibility at λ ∈ (1, 2] implies π_a(x) ≥ x^{log₂λ} for large x. Write λ_k for the supremum of
  feasible λ.

## Lemma 1 (index bijections). PROVED

The following maps are bijections:
- m ↦ 4m on [3^k];
- m ↦ (4m−2)/3 mod 3^{k−1}, from {m ∈ [3^k] : m ≡ 2 (9)} onto [3^{k−1}];
- m ↦ (2m−1)/3 mod 3^{k−1}, from {m ∈ [3^k] : m ≡ 8 (9)} onto [3^{k−1}].

*Proof.*
- 4 is a unit and 4 ≡ 1 (mod 3).
- Write m = 2 + 9t with t mod 3^{k−2}. Then (4m−2)/3 = 2 + 12t, and t ↦ 4t is a bijection mod 3^{k−2}, so 2 + 12t runs
  over 2 + 3ℤ mod 3^{k−1} exactly once.
- Write m = 8 + 9t. Then (2m−1)/3 = 5 + 6t ≡ 2 + 3(1 + 2t), and t ↦ 1 + 2t is a bijection mod 3^{k−2}. ∎

**Haar version** (same proof on ℤ₃): ∫ c(4m) dμ = ∫ c dμ, and
∫ 1_{m≡2(9)}·c((4m−2)/3) dμ = ∫ 1_{m≡8(9)}·c((2m−1)/3) dμ = ⅓·∫ c dμ.

## Proposition 2 (the mass identity). PROVED

Let g(λ) = λ⁻² + (λ^{α−2} + λ^{α−1})/3, and take any feasible (c, a) at level k.

*Proof.* Sum all class inequalities over [3^k] and use Lemma 1:

    Σc ≤ λ⁻²·Σc + (λ^{α−2} + λ^{α−1})·Σ_{m'} a_{m'}.

Since a_{m'} ≤ min(lifts) ≤ ⅓·Σ(lifts), we get Σ_{m'} a_{m'} ≤ ⅓·Σc. ∎

- **Consequence:** feasibility at level k forces g(λ) ≥ 1.
- On (1, 2], g is decreasing near 2 (g′(2) = −0.1556), and g(2) = 1/4 + (3/4 + 3/2)/3 = **1** exactly.

## Theorem 3. λ_k < 2 for every k ≥ 2: λ = 2 is infeasible at every level. PROVED

*Proof.* Suppose L_k(2) is feasible.

1. **Everything is tight.** At λ = 2 the chain in Prop. 2 reads Σc ≤ Σc, so every inequality is an equality.
   - Each class inequality holds with equality (its slack is ≥ 0 and the slacks sum to 0).
   - a_{m'} = ⅓·Σ(lifts) for every m'. Since a_{m'} ≤ min(lifts) ≤ mean, the three lifts of every m' ∈ [3^{k−1}]
     are equal.
   - So c depends only on m mod 3^{k−1}, and a_{m'} = c(m').
2. **Descent.** Take m ≡ 2 (9):

       c(m) − ¼·c(4m) = ¾·c((4m−2)/3 mod 3^{k−1}).

   - The left side depends only on m mod 3^{k−1}.
   - By Lemma 1, as m runs over the 2-class, (4m−2)/3 runs over all of [3^{k−1}], and m mod 3^{k−1} corresponds to
     (4m−2)/3 mod 3^{k−2}.
   - Hence c restricted to [3^{k−1}] depends only on the residue mod 3^{k−2}.
3. **Induction.** Repeating step 2 shows c depends only on m mod 3, so c is constant.
4. **Contradiction.** For m ≡ 5 (9), which exists since k ≥ 2, the tight equation gives c = c/4, so c = 0. This
   contradicts c ≥ 1. ∎

**Lean:** formalized as `KLTwo.kl_infeasible_at_two` (`experiments/lean/KLTwo.lean`), standard axioms only; translation validated numerically.

**Remark.** KL restrict to λ ≤ 2 and conjecture λ_k → 2. Theorem 3 says the limit, if reached, is never attained.

## Proposition 4 (the dual Markov chain and exact projections). PROVED

- **The chain.** Q on U moves y ↦ y/4, (3y+2)/4, (3y+1)/2 with probabilities p₁ = λ⁻²/g, p₂ = λ^{α−2}/(3g),
  p₃ = λ^{α−1}/(3g). At λ = 2 these are (1/4, 1/4, 1/2).
- **Duality.** By Lemma 1 (Haar version), L_λ/g(λ) is the transfer operator of Q with respect to μ, where L_λ is the
  linear operator on the right side of the KL system with a replaced by c. So a density d of a Q-stationary
  measure ν satisfies L_λ d = g·d.
- **Exact projections.** All three maps are well defined mod 3^n. Hence ν projects exactly to the stationary law of
  the finite chain on [3^n].
- **The level relation.** The density d_n(r) = 3^{n−1}·ν(r mod 3^n) satisfies, at λ = 2:

      d_n(r) = ¼·d_n(4r) + ¾·d_{n−1}((4r−2)/3)·[r≡2 (9)] + (3/2)·d_{n−1}((2r−1)/3)·[r≡8 (9)].

  Here d_{n−1} = the **average** of d_n over the three lifts, since projections are consistent.
- **Dictionary.** The KL system L_k(2) is this same system with the average over lifts replaced by the **min** over
  lifts. Theorem 3 says the min version has no positive solution at λ = 2. The gap λ_k < 2 is the price of
  replacing "average" by "min".

## Proposition 5 (the −1 singularity). PROVED

- **Claim:** d_n(−1) ≥ (3/2)^{n−1}. In particular ν has no bounded density.
- *Proof.* −1 ≡ 8 (9) and (2·(−1) − 1)/3 = −1. The level relation gives
  d_n(−1) ≥ (3/2)·d_{n−1}(−1), and d_1 ≡ 1. ∎
- **VERIFIED:** d_10(−1) = 42.09 ≥ 1.5⁹ = 38.4, and the ratio per level → 1.50.
- **Lean:** `KLSing.density_singular` (`experiments/lean/KLSingularity.lean`), standard axioms only. The level step
  is *derived from stationarity* (preimage lemma `KLSing.key`: f3(y) ≡ −1 mod 3^{j+1} ⇔ y ≡ −1 mod 3^j), not
  assumed, and holds for any stationary π of any chain that uses the move (3y+1)/2 with probability ½ (the other two
  moves are arbitrary). Encoding validated by Exp 15, with controls.
- −1 is the fixed point of 3x+1 on the negative integers (T(−1) = −1).
- The same factor appears as KL's C_max ratio of 1.49–1.52 per level (Table 2 and Exp 11), and as the ×1.30 growth
  of the fixed-λ eigenvector at λ = 1.70 (≈ λ^{α−1}/r).
- **Dense singular set (sketch, INFERENCE).**
  - For a word w, points within 3^{−j} of w(−1) inherit a factor φ(w)·(3/2)^j, where φ(w) = Π p_i·3^{[i contracts]}.
  - y ↦ y/4 acts on U as an odometer, so the orbit {w(−1)} is dense.
  - Hence d is unbounded on every open set.
  - ~~though it lies in L^p for p < 1/(1 − log₃2) ≈ 2.7~~ **RETRACTED 2026-11-30.** That estimate only counted the −1
    spike. Exp 17 shows d ∉ L² at λ = 2: the Fourier energy per level is constant (≈ 0.28), so ‖d_n‖₂² grows linearly.

## Proposition 6 (energy identity; λ = 2 is the L²-critical point). PROVED (identity) + VERIFIED (prediction)

- **Coordinates.** Write y = 2 + 3x. The chain on x ∈ ℤ₃ is
  x → (x−2)/4 (p₁), 3x/4 (p₂), (3x+1)/2 (p₃).
- **Recursion.** Let a = ρ̂ restricted to characters of exact order 3^n (n ≥ 2), and E_n = ‖a‖². Then
  a(ξ) = p₁·e(ξ/2)·a(ξ/4) + B(ξ), with B(ξ) = p₂·ρ̂(η) + p₃·e(−ξ/2)·ρ̂(2η), where η = 3ξ/4.
- **Identity.** ‖B‖² = 3(p₂² + p₃²)·E_{n−1} **exactly**.
  - Each order-(n−1) character η has exactly 3 lifts ξ + j/3.
  - On a fiber, e(−ξ/2) picks up the cube roots e(−2j/3), so the p₂–p₃ cross terms cancel.
  - η ↦ 2η is a bijection of characters of order n−1.
- **Bounds.** The map a ↦ e(ξ/2)·a(ξ/4) is unitary, so (1 − p₁)²E_n ≤ 3(p₂² + p₃²)E_{n−1} ≤ (1 + p₁)²E_n.
- **Prediction (INFERENCE: decoupling heuristic, treating the cross term as negligible).**
  E_n/E_{n−1} → r(λ) = 3(p₂² + p₃²)/(1 − p₁²).
  - r < 1 ⇔ Σ p_i²/r_i = p₁² + 3p₂² + 3p₃² < 1. This is the L²-dimension criterion; note Σ p_i²/r_i = g(λ²)/g(λ)².
  - At λ = 2: (1/16 + 3/16 + 12/16) = 1, so r = 1 exactly. λ = 2 is precisely the L²-critical point.
- **VERIFIED (Exp 17/17b, N = 11).**

  | λ | predicted r | measured |
  |---|---|---|
  | 2 | 1.0000 | 1.0017 |
  | 1.95 | 0.9706 | 0.9715 |
  | 1.9 | 0.9407 | 0.9409 |
  | 1.8 | 0.8798 | 0.8786 |
  | 1.7 | 0.8174 | 0.8149 |

  - 1 − r ≈ 0.59·(2 − λ) near 2.
  - At λ = 2 the relative entropy H_n grows with shrinking increments (0.36 → 0.64 over n = 3..11), so ν is probably
    absolutely continuous but not L². For λ < 2, H_n saturates and E_n decays geometrically.
- **Exact form (PROVED, VERIFIED to 1e-9).** E_n/E_{n−1} = 3(p₂²+p₃²)/(1 + p₁² − 2p₁κ_n), with
  κ_n = Re⟨Ta, a⟩/‖a‖² the lag-1 autocorrelation along the isometric move.
  - That move, x ↦ (x−2)/4, is a single 3^n-cycle (an odometer). **Lean:** `Odometer.single_cycle`.
  - The L² threshold is κ* = (1 + p₁² − 3(p₂²+p₃²))/(2p₁), which equals p₁ at λ = 2.
  - Measured κ_n → p₁(λ), far below κ* for λ < 2 (0.29 vs 0.48 at λ = 1.8).
  - **Target theorem:** κ_n ≤ κ* − ε for λ ≤ λ₀ < 2, which would give d_λ ∈ L².
- **SPECULATION (link to the gap law).** KL feasibility at level k may need the lift-oscillation energy to have decayed
  by a fixed factor over about k levels, i.e. k·(1 − r(λ_k)) ≈ const. With 1 − r ≈ 0.59(2 − λ), this gives
  2 − λ_k ≈ C/k, matching the empirical 3.08/(k + 3.97). Not checked beyond this consistency.

## What λ_k → 2 needs (CONJ, the concrete target)

- **Data (VERIFIED, n ≤ 12):**
  - the relative oscillation (mean − min)/mean of d over lifts tends to 0 on average (0.255 → 0.134, ≈ ×0.9 per
    level);
  - it stays at 0.62 only at the −1 class;
  - min d_n decreases slowly: 0.090 → 0.053 for n = 6 … 12.
- **CONJ A.** inf_n min_r d_n(r) > 0 (the stationary density is bounded below).
  **Status (2026-11-30): probably FALSE.** n·min d_n = 0.58, 0.54, 0.60, 0.60, 0.61, 0.60, 0.635 for n = 4, 6, 8, …, 12,
  i.e. min d_n ≈ 0.6/n → 0 (INFERENCE from n ≤ 12). The low points are not single periodic orbits (Exp 16).
  CONJ A is therefore the wrong target; work on CONJ B directly.
- **CONJ B.** For each λ < 2 and all large k there is a vector c^{(k)} with c ≤ F_λ(c). The intended construction is
  d_n with the singular neighbourhoods truncated, using the slack g(λ) − 1 > 0 to pay for the min-versus-average loss.
  - The loss is (i) small on average, by the oscillation data;
  - (ii) of bounded relative size at the singular classes, where the large coefficient λ^{α−1} > 1 absorbs it, since
    there the inequality reads c ≤ λ⁻²c′ + λ^{α−1}·min(...).
- **CONJ B ⇒ π_a(x) ≥ x^{1−ε}** for every ε > 0 (KL Thm 2.2).
- **Evidence for the CONJ B construction (VERIFIED numerically, k ≤ 12).** The KL optimal vector c^{(k)} is close to
  the stationary density d_k at the same λ_k.
  - corr(log c, log d) = 0.991, 0.994, 0.996, 0.996 at k = 6, 8, 10, 12.
  - 98% of the ratios c/d lie in [0.78, 1.20].
  - The difference is concentrated near −1: max d sits at −1, but max c sits at a point ≡ −1 only mod 3^{k−2} to
    3^{k−4}. The worst ratio, min c/d (0.57 → 0.39), occurs there.
- **Empirical gap law (INFERENCE).** 2 − λ_k ≈ 3.08/(k + 3.97) for k = 6..14, with a 1.2% maximum residual. k·(2 − λ_k) is
  still rising slowly (2.29, 2.32, 2.36, 2.37 at k = 11..14), so a log k correction cannot be excluded. The data
  supports λ_k → 2 at rate about 1/k.
- **Relation to known work.**
  - The chain Q is a forward random Collatz map on ℤ₃. Its stationary measure is Tao's 3-adic Syracuse
    distribution up to conjugation (to be checked carefully).
  - Tao 2019 controls its Fourier coefficients. CONJ A is a pointwise lower bound, which is stronger.
  - Wirsching's (⋆1) is a uniform lower bound of the same type on predecessor counts. Likely the same core
    difficulty.

## Theorem 7 (block-collision identity; reduction of L²). PROVED + VERIFIED

- **Blocks.** A block is b = (j, c) with q_b = g₁^j∘c, c ∈ {g₂, g₃}, P(b) = p₁^j·p_c. The stationary sample is
  X = q_{b₁}(q_{b₂}(⋯)), and two independent samples satisfy ‖f_n‖₂² = 3^n·P(X ≡ X′ mod 3^n).
- **Identity.** Split on whether the first blocks agree:

      ‖f_n‖² = r·‖f_{n−1}‖² + O_{n−1},   r = 3Σ_b P(b)² = 3(p₂²+p₃²)/(1−p₁²),
      O_m = 3·Σ_{b≠b′, cls b = cls b′} P(b)P(b′)·F_m(q_b⁻¹q_{b′}),   F_m(ψ) = 3^m·Σ_z μ_m(z)·μ_m(ψz) ≥ 0.

  - The proof is one step: q_b(Z) ≡ q_{b′}(Z′) (mod 3^n) ⇔ the classes match and Z ≡ q_b⁻¹q_{b′}(Z′) (mod 3^{n−1}).
  - The decoupled ratio r(λ) of Prop 6 is exactly 3 × the collision probability of identical first blocks.
  - VERIFIED (Exp 23): residual ≤ 1.3e-14 for n ≤ 10.
- **Corollary (PROVED).** If sup_m O_m ≤ K, then ‖f‖² ≤ 1 + K/(1 − r(λ)) for every λ < 2, i.e. the density is in L². At
  λ = 2, ‖f_n‖² = 1 + Σ_{m<n} O_m.
- **VERIFIED (λ = 2).** O_m = 0.2769 … 0.2809 for m = 1..9, nearly flat. Practically all of it comes from depth-0 relation
  maps. Independence (F ≡ 1) would give O = W − r = 3Σ_k P(cls k)² − 1 = 2/7 = 0.2857. The class law at λ = 2 is
  (24, 6, 33)/63, and E_1 = 2/7 exactly.
- **So L² for λ < 2 ⇔ (essentially) the off-diagonal correlations F_m(q_b⁻¹q_{b′}) stay bounded.** This needs much
  less than L² itself: it allows ‖f_m‖ → ∞ as long as the density is not self-similar under the block-quotient maps.

## Proposition 8 (why every majorant argument fails). PROVED (core fact) + INFERENCE (consequence)

- **Fact (PROVED).** F_n = 𝓛^n·1, where (𝓛F)(ψ) = 3Σ_{b,b′} P(b)P(b′)·[cls b = cls ψq_{b′}]·F(q_b⁻¹ψq_{b′}) is a
  positive operator on functions on the affine isometry group.
  - ∫F_n dHaar = 1 for every n, because the group acts transitively on residues. So 𝓛 conserves Haar mass.
  - The only place with "slack" is ψ = id, where the weight is r < 1. That is a single point, i.e. Haar-null.
- **Consequence (INFERENCE).** A supersolution V (𝓛V ≤ V, V ≥ 1), and in particular any finite lumped or max-over-lifts
  majorant (the analogue of the KL LP), must agree with an exact eigenfunction off a null set. It therefore has no
  robust slack and cannot be certified by finite computation.
  - This explains the failures of Exp 21 (operator norms) and the weight-3 sup bound of the correlation transfer.
  - **A proof of L² must exploit cancellation, i.e. spectral non-concentration of the fluctuations along the
    odometer (Prop 6: κ_n ≈ p₁).**
  - Contrast with KL: there g(λ) − 1 > 0 gives uniform slack, so an LP works.
- **Partial (PROVED, paper).** Spectral bounds along the odometer (|1 − p₁³e^{iθ}|^{−2} ∈ [(1+p₁³)^{−2}, (1−p₁³)^{−2}]) give
  L·y_m + c ≤ y_{m+1} ≤ U·y_m + c′, with y = ‖f‖² − 1.
  - At λ = 2, L = 0.969 and U = 9/7.
  - Near λ = 1, U = 1.04. Its only obstruction is the g₂–g₃ cross-correlation within a class: without it, U′ = 0.58.
  - So even near λ = 1, L² needs a non-invariance input: the stationary fluctuation is not nearly invariant under the
    depth-0 quotient map (≈ y ↦ 2y+1). Measured correlation: 0.01–0.04 (Exp 19).

## Proposition 9 (3-fold symmetry bound on κ_n). PROVED

- **Setting.** At level n, a = Σ_k p₁^k·T^k·B, with B = B₀ + B₂ supported on the classes x ≡ 0, 2. T (a permutation,
  hence unitary) maps class c to class c+1.
  1. c_{B_i}(m) := ⟨T^m B_i, B_i⟩ = 0 unless 3 | m. So the T-spectral measures of B₀ and B₂ are invariant under rotation
     by 2π/3.
  2. The cross coefficients X(m) = ⟨T^m B₀, B₂⟩ vanish unless m ≡ 2 (mod 3).
- **Exact Poisson sums.** ‖a‖²(1−p₁²) = Σ_m p₁^{|m|}c_B(m) and Re⟨Ta, a⟩(1−p₁²) = Σ_m p₁^{|m−1|}c_B(m).
- **Symmetric part.** For a positive 3-fold-invariant measure the ratio is at most the sup over θ of the 3-fold average,
  which evaluates exactly to

      R(θ) = [p − p⁵ + (p² − p⁴)·cos 3θ] / (1 − p⁶)   ⇒   K_sym(p) = max_θ R = p/(1 − p + p²).

  (Derivation: Σ_j p^{|3j∓1|}z^j summed in closed form, z = e^{3iθ}. VERIFIED against a grid max for p ∈ [0.01, 0.99],
  difference ≤ 2e-16.)
- **Bound.** With S₀ = Σ_e p₁^{3|e|}c_{B₀+B₂}(3e), c_D = 2Σ_{m≡2}|X(m)|p₁^{|m|} and c_N = Σ_{m≡2}|X(m)|(p₁^{|m−1|} + p₁^{|m+1|}):

      κ_n ≤ (K_sym·S₀ + c_N) / (S₀ − c_D),   E_n/E_{n−1} ≤ Φ := 3(p₂²+p₃²) / (1 + p₁² − 2p₁κ_max).

- **VERIFIED (Exp 24/24b).** The bound holds at λ ∈ {2, 1.95, 1.9, 1.8, 1.5}, n ∈ {6, …, 11}.
  - Cross ratios c_D/S₀, c_N/S₀ are ≤ 0.012 at n = 11 and decay with n.
  - Resulting Φ at n = 11: 0.980 (λ = 1.9), 0.929 (λ = 1.8), 0.787 (λ = 1.5).

## Theorem 9 (conditional L² below λ_sym = 1.9392). PROVED given (H)

- **Threshold.** Φ(λ, cross = 0) < 1 ⇔ λ < λ_sym = 1.939187 (log₂ λ_sym = 0.9555).
- **(H_η) Weak cross-branch decorrelation.** For all large n, max(c_N, c_D) ≤ η·S₀.
  - Equivalently, up to explicit constants: the level-(n−1) detail D has small correlation with D∘ψ for the
    reflection-type maps ψ_m = σ₂h^mσ₃⁻¹ (m ≡ 2 mod 3). The dominant one is ψ₋₁(y) = 2y + 1, then 32y + 24, …
- **Theorem.** If λ < λ_sym and (H_η) holds with η < η₀(λ), then E_n ≤ C·Φ^n with Φ < 1, so ν_λ has an L² density.
- **Tolerances:**

  | λ | η₀(λ) | measured (n = 11) |
  |---|---|---|
  | 1.2 | 0.108 | — |
  | 1.5 | 0.128 | 0.0115 |
  | 1.7 | 0.102 | — |
  | 1.8 | 0.072 | 0.0029 |
  | 1.85 | 0.051 | — |
  | 1.9 | 0.024 | 0.0004 |
  | 1.93 | 0.006 | — |

  Margins are 10–60×.
- **Toward (H) (PROVED + INFERENCE).** ψ(y) = 2y + 1 satisfies σ₃ψσ₃⁻¹ = ψ exactly (both fix −1; VERIFIED in exact
  arithmetic; σ₂ conjugation gives a different map). So the dominant cross-correlation renews itself with leading weight
  3p₃²·E_{n−1}/E_n ≈ 0.70 at λ = 1.8, plus coupling to other reflection-type maps of weight ≈ 0.1. Measured decay of
  ρ_D(2y+1) is ≈ ×0.65 per level at λ = 1.8. **Proving (H) means closing this reflection-type correlation recursion**,
  which is a much smaller system than the full correlation transfer (Prop 8), and one where sign cancellation is already
  built in.
- **Caveat.** This is the L² rung for the dual chain. It is NOT KL feasibility (CONJ B), which needs pointwise control.

## Lemma 10 (exact recursion for reflection-type correlations). PROVED + VERIFIED

- **Notation.** R-type means an affine isometry with multiplier u ≡ 2 (mod 3); O-type means u ≡ 1. Write h(x) = 4x+2,
  σ₂(x) = 4x/3, σ₃(x) = (2x−1)/3, D = a_{n−1}.
- **Recursion.** For R-type ψ:

      C_n(ψ) = Σ_{k,l≥0} p₁^{k+l}·c_B(χ_{kl}),   χ_{kl} = h^l∘ψ∘h^{−k}.

- **The three cases.** χ acts on classes as x ↦ −x + t (mod 3), and c_B(χ) depends on t:

  | t | c_B(χ) | type of the new map |
  |---|---|---|
  | 0 | 3p₂²·⟨D, D∘σ₂χσ₂⁻¹⟩ | R-type |
  | 1 | 3p₃²·⟨D, D∘σ₃χσ₃⁻¹⟩ | R-type |
  | 2 | 3p₂p₃·(⟨D, D∘σ₃χσ₂⁻¹⟩ + ⟨D, D∘σ₂χσ₃⁻¹⟩) | O-type |

  For ψ = 2y+1, t ≡ 1 − k − l (mod 3).
- **VERIFIED (Exp 25).** The recursion equals the direct correlation to 6 digits for ψ = 2y+1 and ψ = 32y+24 (λ = 1.8,
  n = 10, k, l ≤ 20).

## Lemma 11 (no structural feed). PROVED

- **Structural maps.** An O-type map equals a power h^j iff it fixes −2/3 and its multiplier lies in 4^ℤ. The cross maps
  σ₃χσ₂⁻¹ and σ₂χσ₃⁻¹ have multiplier 4^{l−k}, so they are structural iff χ(−1/2) = −1/2. (σ₂⁻¹(−2/3) = σ₃⁻¹(−2/3) = −1/2.)
- **For ψ = 2y+1.** Using h^{±k}(y) = 4^{±k}(y + 2/3) − 2/3, the condition is 4^l(1 + 4^{−k}) = 1/2, which is impossible for
  k, l ≥ 0 (the left side is ≥ 1). So no T-orbit correlation (the large structural ones, ≈ p₁^{|j|}) ever feeds C(2y+1)
  exactly.
- **At level m.** A structural coincidence mod 3^m needs 3^m to divide the nonzero integer 2·4^l(1+4^k) − 4^k, which is
  ≤ 5·4^{k+l}. Hence k + l ≥ (m − log₃5)/log₃4, and the structural weight at level m is ≤ C·p₁^{0.79m}.
- **VERIFIED.** No structural term occurs for k, l ≤ 20 at n = 10.
- **Meaning.** The reflection family is not fed by the large structural correlations. There is no floor under (H) from
  that source.

## Observation 12 (spike mechanism for 2y+1). PROVED (rate inequality) + VERIFIED (localisation)

- **The self-term.** The (k, l) = (0, 0) term is self-similar: σ₃ψσ₃⁻¹ = ψ. Its coefficient is 3p₃²·E_{n−1}/E_n → 3p₃²/r.
  This is < 1 for every λ, since 3p₃² < 3(p₂²+p₃²)/(1−p₁²) = r.
- **It equals the decay rate of the −1 spike's share of the energy.** −1 is the fixed point of both 2y+1 and σ₃.
- **VERIFIED (λ = 1.8, n ≤ 11).**
  - ρ_n(2y+1) decays per level at 0.71, 0.76, 0.72, 0.64, 0.64, 0.57, against the predicted 0.70.
  - 100–150% of it comes from the ball of radius 3^{−6} around −1 (Haar measure 0.0014); the rest partly cancels.
- At λ = 2 (critical, outside Thm 9) the localisation is weaker and the decay slower (→ 0.92).
- **INFERENCE.** For λ < λ_sym, (H) is driven by the −1 spike, whose correlation decays like (3p₃²/r)^n. The remaining gap
  is to show that the non-local part of the R/O family cancels, rather than merely bounding it in absolute value; the
  absolute weights total 0.99/r ≈ 1.13 at λ = 1.8, again the Prop 8 phenomenon.

## Status of (H) after Exp 26: what is left, precisely

- **REFUTED (Exp 26).** "Every reflection map's correlation is controlled by the local energy at its fixed point."
  - Over 400 random R-type maps at λ = 1.8, n = 10: Spearman(|ρ|, local energy) = −0.09 … −0.01.
  - Generic correlations are small and unstructured: mean |ρ| = 0.0035, max 0.022.
  - 2y+1 is the exception, because its fixed point −1 is the densest point (local energy density 41, against 0.16 at the
    fixed point of 32y+24).
- **Necessity (PROVED, from Prop 6/9).** Without information on cross-branch alignment, the coherent configuration gives a
  per-level gain W(λ) > 1 for every λ ∈ (1, 2]. So no unconditional L² proof can avoid a statement like (H).
- **(H) decomposes into two parts.** The lag weights p₁^{|m|} make only finitely many maps matter, up to an explicit tail.
  - **(H-spike): ψ = 2y+1.** The correlation is driven by the −1 spike; the self-renewal rate 3p₃²/r < 1 is PROVED and the
    localisation is VERIFIED (Obs 12). This is a local problem near one point, where the density obeys the exact
    singularity recursion of Prop 5. It is the most promising part to make rigorous.
  - **(H-generic): ψ_m for m ≠ −1** (32y+24, …). Here the correlations behave like generic maps': small and unstructured
    (≈ 10⁻³). Proving that needs an equidistribution or mixing input for ν (the analogue of Tao-type Fourier decay, but for
    correlations under affine maps rather than single characters). This is the genuinely hard core, and Prop 8 rules out
    majorant arguments for it.

## Theorem 13 (KL without the min: the minimal-tree criterion). PROVED (paper) + VERIFIED; abstract core in Lean

**Step back (2026-11-30).** Props 5–12 study where the stationary density is *large* (the −1 spike, L²). Theorem 13
shows that the KL conjecture depends only on where it is *small*. The min over lifts disappears completely.

**Setup.** U = {m ∈ ℤ₃ : m ≡ 2 mod 3}. For a function c on U put

    (L_λ c)(m) = λ⁻² c(4m) + [m ≡ 2 mod 9] λ^{α−2} c((4m−2)/3) + [m ≡ 8 mod 9] λ^{α−1} c((2m−1)/3).

- L_λ is linear and positive. It maps functions of m mod 3^N to functions of m mod 3^{N+1}.
- Z_n^λ := L_λ^n 1. Z_n^λ(m) is the λ-weighted number of depth-n backward paths from the 3-adic root m, i.e. the
  weighted size of its backward tree. It depends on m mod 3^{n+1}.
- The KL map at level k is F_k(c)(m) = the same formula with c(target) replaced by the min of c over the three lifts
  of the target class mod 3^{k−1}. L_k(λ) is feasible iff some c > 0 on U mod 3^k has c ≤ F_k(c).
- Haar measure is the left eigenvector: ∫ L_λ c = g(λ) ∫ c (Prop 2). So d_{λ,n} := Z_n^λ / g(λ)^n has mean 1; it is
  the level-n stationary density.

**Lemma 13a (linear certificates suffice).** If c > 0 depends only on m mod 3^N and c ≤ L_λ c on U, then L_k(λ) is
feasible for every k ≥ N+1.
- *Proof.* For k ≥ N+1 the three lifts of a class mod 3^{k−1} agree mod 3^N, so c takes one value on them. The min
  is vacuous: F_k(c) = L_λ c ≥ c. ∎

**Lemma 13b (a certificate forces thick trees).** If L_k(λ) is feasible with solution c, then for all n and all m ∈ U:
Z_n^λ(m) ≥ min c / max c.
- *Proof.* The true target is one of the three lifts, so L_λ c ≥ F_k(c) ≥ c. L_λ is positive, so c ≤ L_λ^n c ≤
  (max c)·L_λ^n 1. ∎

**Lemma 13c (a thick tree gives a certificate).** If min_U Z_n^λ ≥ 1 for some n ≥ 1, then c = Σ_{j<n} L_λ^j 1 is
positive, depends on m mod 3^n, and satisfies L_λ c − c = L_λ^n 1 − 1 ≥ 0. So L_k(λ) is feasible for k ≥ n+1.

**Lemma 13d (supermultiplicativity).** min Z_{n+m} ≥ min Z_n · min Z_m, since Z_{n+m} = L^n Z_m ≥ (min Z_m) L^n 1.
So ρ_min(λ) := lim_n (min_U Z_n^λ)^{1/n} = sup_n (min_U Z_n^λ)^{1/n} exists.

**Theorem 13.** Let Φ = ⋃_k {λ : L_k(λ) feasible}. Then

    {λ : ρ_min(λ) > 1}  ⊆  Φ  ⊆  {λ : ρ_min(λ) ≥ 1}.

Moreover ρ_min(λ) = g(λ)·e^{−δ(λ)}, where δ(λ) := −lim (1/n) log min_U d_{λ,n} ≥ 0 is the exponential decay rate of the
minimum of the level-n stationary density.

**Corollary (the new target).** KL-conj (λ_k → 2) follows from

> **(MIN)** δ(λ) < log g(λ) for every λ < 2. In particular it follows if the minimum density decays subexponentially
> (δ = 0).

In words: *no 3-adic integer has an exponentially thin backward Collatz tree.* Since g(λ) − 1 ≈ 0.156·(2−λ), at
λ = 2 − ε a loss of a factor (1 − 0.15ε) per level is affordable.

**Status of the labels.**
- Lemmas 13a–d and Theorem 13: PROVED (above). The abstract statements (telescoping certificate, lower bound,
  supermultiplicativity for a monotone linear operator) are in `experiments/lean/MinTree.lean`.
- The translation "KL system = F_k" is the one validated in Exp 11 (reproduces published λ_k to 6 digits).
- Novelty: UNKNOWN. The unweighted analogue (minimal 3x+1 trees grow like average ones) is the Applegate–Lagarias
  tree conjecture (SOURCED from memory, 1995; not re-checked). I have not seen the weighted equivalence with the KL
  system stated, but KL may well know it.

**VERIFIED (Exp 27–28, all under 1 min).**
- Game form: with the lift-selection policy σ* read off the KL eigenvector, the *linear* policy operator has Perron
  root 1.000000000 at λ_k (k = 4..12). So λ_k = min over policies of a linear threshold.
- Lemma 13b: at λ = λ_k (k = 4, 6, 8, 10), min over n ≤ 12 of min Z_n = 0.374, 0.303, 0.244, 0.205, above
  1/Cmax = 0.182, 0.078, 0.034, 0.015.
- Minimum density at λ = 2: min d_n = 0.0967, 0.0904, 0.0812, 0.0689, 0.0673, 0.0651 for n = 7..12. n·min d_n *rises*
  (0.68 → 0.78): the decay is slower than 1/n. No sign of exponential decay.
- At λ = 1.8: min Z_n = 0.1819, 0.1868, 0.1910 (n = 10, 11, 12): already increasing. (Consistent with λ₁₂ = 1.806.)

**What this changes (INFERENCE).**
1. The spike at −1, L², and hypothesis (H) are about the *upper* tail of d. They are not on the path to KL-conj.
   Theorem 9 remains a valid conditional result about the measure, but it is a side branch.
2. CONJ A (inf d > 0) was too strong and CONJ B too awkward. (MIN) is the exact statement needed, and it is weaker
   than both: it allows min d_n → 0 at any subexponential rate.
3. The gap law: the certificate of Lemma 13c needs g(λ)^n · min d_n ≥ 1. With min d_n ≈ n^{−a} this gives
   2 − λ ≈ (a/0.156)·(ln n)/n. The optimal KL vectors do better by a log (≈ 3.08/k), but the mechanism for the 1/k
   law is the slow decay of the minimum density. (The "k·gap is creeping up" caveat fits a log correction.)

**Anatomy of the thinnest root (Exp 28b, λ = 2, n = 12).**
- All 200 lowest roots are ≡ 5 mod 9 (the class with no 3-branch). None is a small rational.
- Along the minimiser the per-level density ratios are 0.25, 1, 0.625, 0.925, 1, 0.731, 0.946, 0.941, 0.862, 1.055,
  0.835, 0.911: the loss per level shrinks, with no visible periodic pattern.
- The density is very spread out: 45.6% of Haar mass has d₁₂ < 0.5 and 3.6% has d₁₂ < 0.1 (mean 1).

**Built-in protection (PROVED, elementary).** A node m ≡ 2 mod 9 has 3-children A = (4m−2)/3 (weight λ^{α−2}) and,
through 4m, B = (8m−1)/3 = 2A+1 (weight λ⁻²·λ^{α−1}). Mod 9: A ≡ 2 ⇒ B ≡ 5; A ≡ 5 ⇒ B ≡ 2; A ≡ 8 ⇒ B ≡ 8. So A and B
are never both in the dead class 5. The next sibling is 64A+42 ≡ A+6 mod 9, which rotates the class. This is why a
root cannot kill its whole tree; quantifying it at all scales is exactly (MIN).

## First attack on (MIN) (2026-12-01): what is proved, what the data say, what failed

Notation at λ = 2 for readability (general λ: replace ¼, ¾, 3/2 by p = λ⁻², w₂ = λ^{α−2}, w₈ = λ^{α−1}). f is the
stationary density, f_n its level-n version (= d_n).

### Lemma 14 (self-similarity ⇒ reverse Hölder on every ball). PROVED + VERIFIED
For every ball B (a class mod 3^{i+1}) and every n > i:

    avg_B(f_n²) ≤ ‖f_{n−i}‖₂² · (avg_B f_n)².

- *Proof.* ν is the law of φ_{a₁}∘φ_{a₂}∘… applied to an independent copy (the moves are iid). Stop each word when it
  has made i contracting moves. Then ν restricted to B is a convex combination of images of ν under affine maps
  that contract by exactly 3^{−i}. Each image, rescaled to B, has the same L² norm as f. Triangle inequality. ∎
- VERIFIED (Exp 29, n = 11, i = 2, 4, 6, four values of λ): the largest ball ratio is always below the bound, e.g.
  λ = 1.8: 1.877 ≤ 2.121, 1.718 ≤ 1.999, 1.581 ≤ 1.842.
- Meaning: a global L² bound is automatically local. This is the one place where the L² side branch feeds (MIN).

### Lemma 15 (negative-moment form of (MIN)). PROVED (one line)
A level-n cell has Haar measure 3^{−n}, so min f_n ≥ (3^n ∫ f_n^{−s})^{−1/s} for every s > 0. Hence, if
∫ f_n^{−s} dHaar ≤ C e^{μn}, then δ(λ) ≤ (log 3 + μ)/s. So

> (MIN) holds at λ as soon as some negative moment of order s > log 3 / log g(λ) ≈ 7/(2−λ) stays bounded in n.

This converts the worst-case statement into an average over Haar measure. Conversely (MIN) is a statement about the
extreme lower tail: Haar{f_n < g^{−n}} < 3^{−n}.

### Lemma 16 (exact sibling relations). PROVED + brute-force checked mod 3⁶
Let x ≡ 2 mod 9, A = (4x−2)/3 (weight w₂) and B = (8x−1)/3 (weight p·w₈), its two dominant descendants.
1. B = 2A + 1. Classes mod 9 of (A, B) are (2,5), (5,2) or (8,8): never both dead.
2. If A ≡ 5, the dominant children A₁ = (16A−2)/3 of A and B₁ = (4B−2)/3 of B satisfy A₁ = 2B₁ − 2, with classes
   (B₁, A₁) ∈ {(2,2), (5,8), (8,5)}: never both dead.
3. If A ≡ 8 (so B ≡ 8), C_A = (2A−1)/3 and C_B = (2B−1)/3 satisfy C_B = 2C_A + 1: a pair of type 1 again.

Consequence: the pattern "A dead, B alive at every node" (which alone would give decay 9/16 per generation) is
impossible already at the second generation: it needs A ≡ 23 mod 27, which forces B ≡ 20 mod 27, not the required 11.

### A control that fails (MIN): the linear toy model. VERIFIED (Exp 31)
X = Σ 3^i a_i with a_i iid geometric has the same self-similar structure (random translation, then division by 3;
Lemma 14 holds for it) and the same upper-side behaviour (max density ×1.5 per level).
- Its minimum density decays *exactly* geometrically: ratio 0.4940 per level for n = 3..12.
- The thinnest point is the rational −3/2, the fixed point of the worst branch.
- **INFERENCE.** (MIN) is not a consequence of self-similarity, positivity or L² bounds. It needs the arithmetic
  interplay of ×2 with +1. In the toy the descendants of a root stay trapped near it (carries only); in Collatz every
  halving choice changes *all* higher 3-adic digits of the descendant.

### Data on the minimum (Exp 29, 30)
- Exhaustive, n ≤ 13: min f_n ~ n^{−0.75} (λ = 2), n^{−0.60} (1.9), n^{−0.47} (1.8), n^{−0.25} (1.6) on n = 6..13.
  An exponential fit cannot be excluded on this range alone, but Theorem 13 excludes it at λ = 1.8: there
  δ ≤ log g = 0.039 (λ₁₂ = 1.806 is KL-feasible), while the exponential fit would need 0.051.
- Consistency check of the power law: it predicts min Z_n turns upward where (exponent)/n = log g, i.e. n ≈ 12 at
  λ = 1.8. Observed turn: n = 10–11.
- Deep search (exact single-root evaluation by layered DP, validated to 0.0e+00 against the exhaustive level; beam
  of 500 class-2 roots; these are *upper* bounds on the minimum):
  - λ = 2: min f_n ≤ 0.0593, 0.0512, 0.0450, 0.0429, 0.0403 at n = 14, 16, 21, 26, 31. Rate over n = 20..31 is about
    1% per level. No exponentially thin root found.
  - λ = 1.9 (beam 60): the corresponding bound on min Z_n is flat to slightly rising (0.106 → 0.118, n = 14..31).
- Lower tail under Haar (n = 13): G(a) = Haar{f < a} falls from 5% at a = 1.75·min to 1.5·10⁻⁴ at 1.05·min. A pure power
  tail with the mid-range slope (s ≈ 1–2) would put the minimum near 10⁻⁴, not 0.06. So the tail is much lighter than
  a power, as (MIN) needs. The functional form is not resolved at this depth.
- **Status of CONJ A.** Earlier label "probably false" is withdrawn: UNDECIDED. The data fit both a slow power law and
  convergence to a positive infimum. A positive infimum would give a clean 1/k gap law (which is what the KL data show).

### Heuristic picture (INFERENCE; not a proof)
- *Overdetermination.* For a root to be thin by a factor a, all dominant descendants for about log(1/a) generations
  must sit in bad residue classes. That is about 2^g residue conditions at generation g, against g free digits of the
  root. Lemma 16 shows the conditions genuinely conflict. If they behave generically, a root with n digits can meet
  them for only about log₂ n generations: min f_n would be a power of n, never exponential.
- *Control versus noise.* Fix the low g digits x₀ of the root. All generation-g descendants are 2^{e_a}(t − τ_a) for
  ONE free parameter t (the higher digits). The adversary's next digit kills the descendants in one residue class.
  The kill is unfair only if the conditional law of the next digits of Tao's offset F_g(a), given F_g(a) ≡ x₀ mod 3^g,
  is unbalanced. Each step injects one fresh geometric variable which, through 2^{−a}, perturbs every higher digit.

### What failed today (do not repeat)
- Soft two-scale arguments (Lemma 14 + Chebyshev in sub-balls) only reproduce supermultiplicativity (Lemma 13d).
- Hölder/AM–GM recursion for negative moments: the coefficient is (1/3)[(8/9)^s + (32/9)^s + (64/99)^s] > 1, because a
  class-5 node has total child weight 9/32. Independence of f(A) and f(2A+1) would fix it; that is a correlation
  statement under y ↦ 2y+1, the same map as in (H).
- Any argument using relations up to a fixed depth is KL at a finite level, hence bounded away from λ = 2.

### Sharpened target
> **(EQ)** For every nested sequence of residues x₀ mod 3^g: the conditional law of the next two 3-adic digits of
> F_g(a) (with e mod 6), given F_g(a) ≡ x₀ mod 3^g, is η_g-close to uniform, with (1/n)Σ_{g≤n} η_g → 0.

(EQ) ⇒ δ = 0 ⇒ (MIN) ⇒ KL-conj. It is a *quenched* (every fibre) version of the equidistribution that Tao 2019 proves in
*annealed* form (Fourier decay of the Syracuse variables; SOURCED from memory). In Fourier terms it asks for ℓ¹
control over a coset of 3^g frequencies, which is strictly more than his sup bound.
