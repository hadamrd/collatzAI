# Adelic picture of the Syracuse variable (started 2026-12-21)

The motivation is to leave the "residues mod 3^n" viewpoint. Y and its partial sums live in Z[1/2] ⊂ Q, so the variable has a completion at every place: ℝ, Q₂ and Q₃. The natural ambient space is the {2,3}-adelic space ℝ × Q₂ × Q₃, with Z[1/6] as a lattice, or its quotient solenoid. That space is connected and has a one-parameter real flow, which the totally disconnected Z₃ lacks.

## 1. Fourier identity (PROVED, elementary; VERIFIED exactly, e307)
Let Y_n = Σ_{i<n} 3^i 2^{−A_{i+1}} ∈ Z[1/2]. Then Y ≡ Y_n mod 3^n in Z₃. Put r = xY_n/3^n. Its denominator is 2^{A_n}3^n, so the product formula for additive characters gives e(r) = e₂({r}₂)·e₃({r}₃). Hence

  f̂_n(x) = E[ e_ℝ(xY_n/3^n) · conj e₂(xY_n/3^n) ].

- Tao's 3-adic Fourier transform is therefore a **real oscillatory sum** twisted by a **2-adic phase**. The 2-adic phase depends on the low bits of the numerator, i.e. on the letters.
- e307 at θ = ½ (letters ≤ 6, n ≤ 4, every x) has error ≤ 8e−15. The wrong variant without the 2-adic twist fails by ≥ 1.0.
- Real marginal: Y_ℝ = Σ 3^i 2^{−A_{i+1}} converges a.s. iff E[a]·log 2 > log 3, i.e. θ > 1 − log 2/log 3 = 0.369. At θ = ½ it is a self-similar measure on ℝ with ratios 3·2^{−a}. These are not uniform and are non-arithmetic, the setting of real Fourier-decay results (Li–Sahlsten; Varjú–Yu; SOURCED from memory, to verify before use).
- Joint object: the law of (Y_ℝ, Y₃) is self-affine on ℝ × Q₃ under the maps y ↦ 2^{−a}(1 + 3y), which contract at both places.
- An L² density of the joint law on ℝ × Q₃ would imply Lemma-D-type statements for the 3-adic marginal at g = 2 (INFERENCE).

## 2. Status and next
- Prior art in the repo: LOG.md, about line 96 (cycle sums), gives the same factorization (archimedean size phase × local phase) for a different sum. Nothing for Tao's Fourier coefficients.
- Next (DRAFT plan):
  - (i) Measure how much of |f̂_n(x)|² is explained by the real phase alone: the real Fourier transform of Y_ℝ at frequency x/3^n, against the twist.
  - (ii) Write Q_n as a sum over x of |E[e_ℝ · ē₂]|². The near-collision pairs of overlap_locus are exactly the pairs where both the real and the 2-adic phases align. Check whether the Lean height theorem H is the real-place half of this.

## 3. The joint law on ℝ × Q₃ and the special role of θ = ½ (2026-12-21)
**Setting.** μ_θ is the law of (Y_ℝ, Y₃), defined for θ > 0.369. It is stationary: μ = Σ_a P(a)·(φ_a)_*μ with φ_a(y) = 2^{−a}(1+3y). The Haar Jacobian of φ_a on ℝ × Q₃ is |3·2^{−a}|_ℝ·|3·2^{−a}|₃ = 2^{−a}.

**Proposition (PROVED, paper, elementary).** For every θ ∈ (0.369, 1) other than ½, μ_θ is singular with respect to Lebesgue × Haar.
- *Proof.*
  1. Let H = h(θ)/(1−θ) be the Shannon entropy per letter and λ = E[a]·log 2 = log 2/(1−θ) the log-Jacobian per letter. Then H < λ ⟺ h(θ) < log 2 ⟺ θ ≠ ½.
  2. Fix a bounded window W with μ(W) ≥ 1−ε, and let G_k be the Shannon–McMillan typical words of length k (p_w ≥ e^{−k(H+δ)}, A_w log 2 ≥ k(λ−δ), μ-mass of G_k ≥ 1−ε).
  3. By stationarity, E_k = ∪_{w∈G_k} φ_w(W) has μ(E_k) ≥ (1−ε)².
  4. Its Haar measure is at most e^{k(H+δ)}·e^{−k(λ−δ)}·m(W) → 0.
  5. So μ gives mass close to 1 to sets of arbitrarily small Haar measure, hence μ is singular. ∎
- **At θ = ½ the argument gives nothing:** P(a) = 2^{−a} equals the Jacobian, so entropy equals volume contraction exactly. Tao's parameter is the **unique** θ at which the joint real–3-adic law can be absolutely continuous.
- This is a second criticality at ½, independent of the 3-adic one. The 3-adic threshold A₂ = 1 comes from Rényi-2 entropy = log 3; this one from Shannon entropy = log-Jacobian on ℝ × Q₃. Both sit at ½.

**CONJ (Collatz tile).** μ_{1/2} is absolutely continuous on ℝ × Q₃.
- With P(a) = Jacobian, an a.c. stationary density f satisfies f = Σ_a f∘φ_a^{−1}·1_{φ_a(ℝ×Q₃)} (transfer operator of the inverse branches y ↦ (2^a y − 1)/3, i.e. Syracuse steps).
- It implies Tao's μ₃ ≪ Haar by projection, since a projection of an a.c. measure is a.c.
- INFERENCE: this is the analogue, for the Syracuse map, of the Rauzy-fractal / natural-extension picture of Pisot numeration.
  - x₀ = −Σ_i 2^{A_i}3^{−(i+1)} converges 2-adically (Lagarias's conjugacy), while Y = Σ 3^i 2^{−A_{i+1}}, with reciprocal term ratios, converges in ℝ × Q₃.
  - Together (x₀, Y) realize the natural extension of 2-adic Syracuse on Z₂ × ℝ × Q₃ with measure Haar₂ × μ.
  - Leads to check (from memory, NOT verified): rational-base numeration (Akiyama–Frougny–Sakarovitch, base 3/2) and Rauzy fractals with p-adic components for non-unit Pisot numbers (Siegel and others).

**Numerics (e308, Monte Carlo 10–20M samples, window Y_ℝ < 4): inconclusive.**
- J₂ (joint L² at resolution 3^{−n} × h) grows under 3-adic refinement at θ = ½: 0.65 → 1.44 for n = 2…10, with increments shrinking.
- J₂ also grows at the singular controls: 0.45 gives 0.56 → 1.14; 0.6 gives 1.09 → 2.40, with strong h-dependence.
- H(a₁ | cell), the first letter given the cell, falls 0.85 → 0.25 bits for n = 1…8 at all three θ.
- The singularity deficits at 0.45 and 0.6 are only 0.7 % and 2.9 % of the entropy, so the reachable resolution cannot separate them from ½. A decisive test needs an exact (non-Monte-Carlo) computation of the joint L² at depth, or a proof.

## 4. Review of §1 and §3 (fresh agent, 2026-12-21) and the Collatz-branch form of the conjecture
- **§3 Proposition HOLDS** (every step checked: convergence threshold, stationarity, Jacobians, Shannon–McMillan for an infinite alphabet, full singularity via Borel–Cantelli).
  - It **generalises**: λ − H = D(P ‖ Geom(½)) ≥ 0, so the joint law is singular for **every** i.i.d. letter law with finite entropy except P(a) = 2^{−a}.
  - **Novelty: folklore** (the volume bound "dimension ≤ entropy/Lyapunov"; the non-archimedean factor changes nothing). It is recorded as an observation, not a new result.
- **CORRECTION 1.** §1 says the maps "contract at both places". Wrong: for a = 1 the real factor is 3/2, so they contract only on average (θ > 0.369). The proof uses volume only and is unaffected.
- **CORRECTION 2.** In the §3 CONJ formula the indicator 1_{φ_a(ℝ×Q₃)} is vacuous, since φ_a is a bijection of ℝ × Q₃. The relation is f = Σ_a f∘φ_a^{−1}.
- **CORRECTION 3.** "Second criticality, independent of A₂ = 1" is overstated. Everything that hits at ½ does so because P(a) = Jacobian:
  - every joint Rényi sum equals 1;
  - the real Kesten exponent is κ = 1 (E[3·2^{−a}] = 1 ⟺ θ = ½), so E Y_ℝ = ∞ exactly for θ ≤ ½;
  - A₂ = 1 is a different quantity (a crossing, not a tangency) with the same root cause.
- **§1 identity: HOLDS, trivial** (Tate: the adelic character is trivial on Q). It carries no cancellation by itself.
- **Collatz-branch form (reviewer; PROVED, elementary).** At θ = ½ the geometric letters are runs of fair coin flips, and φ_a = ψ₀^{a−1}∘ψ₁ with ψ₀(y) = y/2 and ψ₁(y) = (3y+1)/2, **the two branches of the Collatz map**. Each has Haar Jacobian ½ on ℝ × Q₃ (|3/2|_ℝ·|3/2|₃ = ½). So μ_{1/2} is the stationary law of the Collatz branches, run with a fair coin, acting on ℝ × Q₃.
- **a.c. forces a tile (reviewer's argument; DRAFT, to be re-checked).** If μ = f·m with ∫f|log f| < ∞:
  - the mutual information between the first k coins and Y is k·log 2, so the coding is a.e. injective and ψ₀μ ⊥ ψ₁μ;
  - then f is invariant under the inverse map, which is isomorphic to a Bernoulli shift, hence ergodic;
  - so f = c·1_K with K = ψ₀(K) ⊔ ψ₁(K) essentially disjoint, i.e. 2K = K ⊔ (3K+1), and 0 < m(K) = 1/c < ∞.
- **CONJ (Collatz tile, restated).** There is a set K ⊂ ℝ × Q₃ of finite positive Haar measure with K = K/2 ⊔ (3K+1)/2 up to null sets, and μ_{1/2} = m|_K/m(K).
  - Predictions: e308's J₂ levels off at c; the real marginal density is bounded; the law of Y₃ given Y_ℝ is flat on each fibre.
  - The decisive question is whether m(ψ₀K ∩ ψ₁K) = 0.
- **No simple obstruction found (reviewer):**
  - No exact overlaps: the bit-words give distinct translations.
  - No atoms or line concentrations. At the fixed point −1 the 3-adic growth (3/2)^n is matched exactly by the real spread (3/2)^n, and likewise at every periodic point, since p_w = Jac_w.
  - Both marginals are compatible: the 3-adic one is a.c. (Tao Prop 1.14, as recorded in phase_diagram); the real one has entropy/Lyapunov ratio ≈ 4.8.
  - Against: critical self-similar sets are generically null (Kenyon 1997, from memory), though rational data is the favourable case.
  - Related work, from memory and unverified: Steiner–Thuswaldner, rational self-affine tiles in ℝ × Q_p, but for a single expanding matrix, not two multipliers ½ and 3/2.
