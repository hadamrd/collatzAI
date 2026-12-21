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

## 5. Orders (21): K1 exact J₂, and the trivial-cycle point (2026-12-21; e310, e311)
**K1 set-up (PROVED, elementary).** Start from g₀ = 1_D/m(D), D = [0,R] × Z₃, and apply the transfer operator P of the bit IFS {ψ₀, ψ₁} (coin θ).
- Then g_n = Pⁿg₀ = Σ_{|w|=n} p_w 2ⁿ 1_{ψ_w D}/m(D), and J₂(n) = ‖g_n‖² = m(D)^{−2} Σ_{u,v} p_u p_v 4ⁿ m(ψ_u D ∩ ψ_v D). This is exact: ψ_w D is an interval with rational endpoints times a 3-adic ball.
- (a) J₂ is nondecreasing: ‖Pg‖² = (Σ_b 2p_b²)‖g‖² + 2⟨cross⟩. The diagonal factor is 1 + (2θ−1)², exactly 1 at ½, so at ½ all growth is overlap.
- (b) ψ_W(U) − ψ_W(Y′) → 0 a.s. at both places, so sup J₂ < ∞ ⇒ μ has an L² density.
- The converse (tile ⇒ bounded J₂ for this D) is INFERENCE only. There is no lattice of translates covering D by finitely many copies of K.

**K1 result (exact; VERIFIED against an independent Fractions brute force for n ≤ 6, error 0; the wrong variant without the 3-adic condition differs).**
- θ = ½, R = 4: J₂(n) = 0.25, 0.3125, …, 0.7329 (n = 10), 1.0100 (18), 1.1664 (23).
- Increments: 0.0382 (n = 10), 0.0324 (18), 0.0302 (23). They decay like n^{−0.28}, with a stable local exponent (−0.280 on 10→18, −0.287 on 18→23), so J₂ ≈ C·n^{0.72}. The per-step increment ratio drifts toward 1, which is not geometric.
- R = 2 and 6 give the same increments (0.0320, 0.0322 at n = 18).
- Controls:
  - θ = 0.6 grows exponentially (increments 0.09 → 0.127), as forced.
  - **θ = 0.45, singular by §3, tracks ½ almost exactly** (increment 0.0309 at n = 18).
- **Verdict.**
  - The kill criterion (linear growth like Q_n) is not met: the growth is sublinear.
  - But J₂ shows no plateau to n = 23, and ½ is not separable from a nearby provably singular law at this depth.
  - K1 does not decide the tile. It does not support a bounded density with this D (INFERENCE). No theorem either way.

**Box test (e311).** For a box E, O_n(E) = m(E)^{−1} Σ_{u≠v} m(ψ_uE ∩ ψ_vE) is the off-diagonal overlap. If E ⊂ K for a tile K, then O_n(E) = 0 for all n (subsets of disjoint pieces are disjoint).
- Generic support points (4 random centres, real part in [0.6, 1.6], 3-adic class mod 3⁸): the first n with O_n > 0 moves later as the box shrinks (half-width 2^{−3} → 2^{−7}: first n from 8–10 to 15–17), and the overlaps are tiny (1e−7 to 1e−3 at n = 18).
- **The trivial-cycle point (1, 1)** (ψ₀ψ₁(1) = 1, the cycle 1 → 2 → 1): O_n is **independent of the box** (half-width 2^{−3} … 2^{−7}, 3-adic depth 1–3), is positive from n = 5, and reaches 0.14 at n = 18. (2, 2): the same from n = 6.
  - Cause (exact): **ψ₀₀₁₁₀(1) = ψ₁₀₀₀₀(1) = 19/32**. The first path is 1 → ½ → 5/4 → 19/8 → 19/16 → 19/32; the second is 1 → ½ → ¼ → ⅛ → 1/16 → 19/32. The two linear parts are 9/32 and 3/32.
- **Lemma (PROVED, elementary).** No set K with K = ψ₀K ⊔ ψ₁K (a.e. disjoint, so all ψ_wK of equal length are a.e. disjoint) contains, up to a null set, a box around (1, 1).
  - *Proof.* If E ⊂ K is such a box, ψ_{00110}E and ψ_{10000}E are open sets both containing a neighbourhood of 19/32. Their intersection has positive measure and lies in ψ_{00110}K ∩ ψ_{10000}K. ∎
  - The same holds at every point y*(u, v) = (s_v − s_u)/(r_u − r_v) (diagonal rationals), which exists for every pair with different numbers of 1s. A tile must have density < 1 at all of them: a countable, presumably dense, null set. That is not a contradiction.

**K3 consequence.** The naive Pisot-type chain "Collatz ⟺ property (F) ⟺ trivial-cycle point interior to K" breaks at its last arrow: (1, 1) is provably not interior to any Collatz tile.
- The named broken step is the **lattice**. The ψ_b preserve the dense group Z[1/2] (diagonal in ℝ × Q₃), not a discrete lattice, so exact coincidences ψ_u(y) = ψ_v(y) at rational points are unavoidable.
- In Pisot numeration, discreteness of Z[β] confines such coincidences to tile boundaries. In Akiyama's dictionary, "0 lies in a second tile" is exactly the failure of (F). Here the analogue occurs at the trivial cycle, while Collatz is believed true. So the dictionary entry is invalid in this form (INFERENCE).
- Pending: a literature check of Akiyama's (F) theorem statement (from memory, not verified).

## 6. Orders (21) K2: the pair (contact) graph (2026-12-21; e310 --byj, e312)
- **The lattice exists at the pair level (PROVED, elementary).** For |u| = |v| = n, the relative map is ρ_{u,v} = ψ_u^{−1}ψ_v: y ↦ 3^j y + t, with j = m_v − m_u and t = 2ⁿ(s_v − s_u)/3^{m_u} ∈ **Z[1/3]**.
  - Z[1/3] is a lattice (discrete, covolume 1) in ℝ × Q₃, and ρ has Haar Jacobian 1.
  - Appending a bit pair (b, b′) gives (j, t) ↦ (j + b′ − b, (2t + 3^j b′ − b)/3^b).
  - Overlap: m(ψ_uD ∩ ψ_vD) = 2^{−n}·m(D ∩ ρD).
  - For each j, only finitely many t give ρD ∩ D ≠ ∅: t ∈ Z with |t| ≤ R(1+3^j) for j ≥ 0, and t ∈ 3^jZ bounded for j < 0.
- **Graph verdict.** It does not close finitely. Each level j is finite (lattice), but j = m_v − m_u performs an unbounded symmetric walk, so new levels keep opening. Whether far states return is not analysed (b = 1 steps contract real |t| by 2/3).
- **Per-level data** (θ = ½, R = 4, n ≤ 22; values in J₂ units):
  - Each signed level saturates: j = 0 gives 0.047, 0.139, 0.178, 0.203, 0.221, 0.234, 0.245 for n = 3, 6, …, 21 (limit ≈ 0.28). |j| = 1 (both signs) tends to ≈ 0.56, i.e. ≈ 0.28 per sign.
  - Higher levels open about every 3 steps (|j| = 2 at n ≈ 6, 3 at ≈ 9, 4 at ≈ 12, …) and fill slowly: |j| = 2 is still growing linearly at n = 21 (0.129).
- **Exact reduction (PROVED, elementary).** Pairs with a common outer prefix x have the relative map of their suffixes. Hence ΔJ₂(n) = 2⟨P₀g_{n−1}, P₁g_{n−1}⟩, with P_b g = g∘ψ_b^{−1}: the increment is exactly the overlap of the two first-level pieces at depth n.
  - So sup J₂ < ∞ ⟺ Σ_n ⟨P₀g_{n−1}, P₁g_{n−1}⟩ < ∞. This is the quantitative form of "m(ψ₀K ∩ ψ₁K) = 0".
  - Measured: ΔJ₂(n) ≈ 0.03·n^{−0.28} up to n = 23, which is not summable if it persists. Undecided.
- **Equidistribution heuristic: killed.** If the pair mass were uniform over lattice points, the off-diagonal J₂ would tend to Σ_j P_n(j) = 1 for every R, and K would be a Z[1/3]-fundamental domain with density 1.
  - The per-level saturation contradicts the first point: the j = 0 contribution rises, while P_n(0) ~ n^{−1/2} falls.
  - e312 kills the second: the solenoid characters E[e(ξY_ℝ − {ξY₃}₃)], ξ ∈ Z[1/3], are 7e−3 to 0.12 (10M samples, s.e. 3e−4), for example 0.112 at ξ = 1/3 and 0.038 at ξ = 1. So μ does not project to Haar on (ℝ × Q₃)/Z[1/3].
- **e309 window test (60M samples; VERIFIED numbers, reading INFERENCE).** D_W = μ(W)^{−1}Σ_{cells⊂W} μ(cell)²/vol; the tile picture predicts the same limit c in every window.
  - At θ = ½, D_W is still rising in both n (3-adic) and h (real) at n = 10: 1.005 in [0, ½) and 1.075 in [½, 1). The tail windows lag strongly (0.30 in [16, 32)), consistent with the resolution lag of about one 3-adic digit per ×3/2.
  - If the tile holds, c > 1.07, i.e. m(K) < 0.93.
  - Control θ = 0.7 (singular, entropy deficit 12 %): D_W saturates in n (4.884 → 4.887) but grows under real refinement (4.9 → 7.5). Its singularity sits in the real direction.
  - At ½ the growth is in both directions, with no saturation yet. Undecided.
  - Real tail at ½: t·P(Y_ℝ > t) = 0.72, 1.38, 1.75, 1.87, 1.91 for t = 1, 4, 16, 64, 256 (Kesten κ = 1; the constant may be 2).

## 7. Review of §4–§6 (fresh agent, 2026-12-21; scripts in scratchpad review11/) and corrections
- **§4 "a.c. forces a tile": HOLDS, and the entropy condition is not needed. Upgraded to PROVED (paper).**
  - From f = Σ_b f∘ψ_b^{−1} we get f(ψ_b^{−1}y) ≤ f(y). With Y₀ = ψ_{b₁}(Y₁), both distributed as μ, f(Y₁) ≤ f(Y₀) a.s. with equal laws, so they are equal a.s. The other branch term then vanishes.
  - This gives disjointness of the pieces and f∘S = f μ-a.e. S is a factor of the Bernoulli shift (π∘σ = S∘π), hence ergodic for μ, so f = c on {f > 0} and m(K) = 1/c ∈ (0, ∞).
  - Converse: m|_K/m(K) is stationary, and the stationary law is unique. **So the CONJ is exactly "a Collatz tile exists".**
- **§5 K1 facts (a), (b): HOLD.**
  - **CORRECTION.** The kill criterion "linear growth" could never fire. J₂ is unconditionally at most linear: g_n = N_n/R with N_n(y) = #{w : ψ_w^{−1}y ∈ D}. The inverse branches preserve the lattice Z[1/3], and for each m at most ⌊R⌋+1 lattice points fit, so **J₂(n) ≤ (n+1)(⌊R⌋+1)/R** (PROVED, reviewer; distinctness of equal-length maps checked n ≤ 12, 2-adic argument in general).
  - Tile ⇒ bounded J₂: no valid argument. Lattice counting fails because 2K = K ⊔ (3K+1) gives rescaled copies, not lattice translates. A 1-D two-ratio toy tile (x/3, (2x+1)/3, K = [0,1]) has J₂ converging geometrically for D ⊄ K, so boundedness is plausible but unproved. K1 cannot be a rigorous kill either way.
- **§5 Lemma (no tile contains a box around (1, 1)): HOLDS.**
  - The coincidence is verified exactly. Equal-length pieces are disjoint at every depth.
  - "Up to null sets" suffices: the density of K in such boxes is at most 5/6.
  - (1, 1) ∈ supp μ as the fixed point of ψ₀₁, which contracts at both places.
  - **Corollary (PROVED, reviewer).** Appending a common suffix d moves the coincidence point to ψ_d^{−1}(1). So every point of the backward tree of 1 under y ↦ 2y, (2y−1)/3 is a coincidence point. In particular every positive integer in the backward Collatz tree of 1 is one: 2, 4, 8, 5, 16, …
  - Curiosity (INFERENCE): **if Collatz holds, every positive integer (n, n) is a coincidence point.** These are lattice points of Z[1/3], hence discrete, so this alone gives no density statement. Whether coincidence points (over all pairs) are dense in supp μ, which would make the essential interior of any tile empty, is unchecked.
- **K3 diagnosis: CORRECTION.** The "lattice step" was the wrong culprit.
  - A discrete lattice exists: Z[1/3], the cut-and-project of Z[1/6] with 2-adic window Z₂. It is preserved by the inverse branches.
  - On Z[1/3] exactly one forward branch stays in the lattice (ψ₀ for even numerators, ψ₁ for odd). **That is the parity-selected Collatz map**, so the integer dynamics *is* encoded, as Z[β] is in Pisot theory.
  - The real break is the **non-uniform linear parts** (½ against 3/2). With one common multiplier, ψ_u(y) = ψ_v(y) forces u = v, so the Lemma's mechanism has no Pisot counterpart. And 2K = K ⊔ (3K+1) admits no self-replicating translation tiling, so Akiyama's "0 lies in a second tile" has no analogue.
  - Akiyama (from memory, reviewer, unverified): for Pisot units, (F) ⟺ 0 is an *exclusive* inner point of the central tile. Non-unit and p-adic versions are due to Minervino–Steiner.
  - Verdict: the naive chain is **ill-posed, not refuted**. A correct transcription would need a tiling notion adapted to two multipliers.
- **§6 lattice remark, refined.** The pair-level lattice of §6 is the same Z[1/3]. The cleanest statement: the inverse branches act on Z[1/3] ⊂ ℝ × Q₃, and the forward parity-selected branch is Collatz.

## 8. Rational neighbours of 2 (orders 21 standing; e314; VERIFIED numbers, INFERENCE reading)
- Setting: θ = 0.51, K = 17, shell 1. Twelve rationals with no exact collisions: 2, 1/2, −4, 5, −7, 11, 14, −1/4, 20, −13, 23, −2/5. Late excess = mean_{k≥8} log(λ_k/M̄_k).
- Rationals: +0.0008 (2), +0.0002 (1/2), −0.0015 (−4), +0.0010 (5), +0.0008 (−7), +0.0033 (11), −0.0002 (14), −0.0007 (−1/4), −0.0002 (20), −0.0008 (−13), +0.0006 (23), −0.0003 (−2/5).
- 16 random shell-1 residues: −0.0013 … +0.0024. The cumulative log-ratios have the same spread (rationals −0.19 … +0.35, random −0.21 … +0.33).
- **Reading.** No height effect at this depth. All the rationals look typical (11 is marginally above the random range). This is consistent with "every rational g ≠ −1 is good", but weak evidence: the height bound for height H is only about 1.13·A digits for H = 2 and weaker for larger H.

## 9. Two structural remarks (2026-12-21; INFERENCE unless marked)
- **Natural-extension form (PROVED, elementary, given §7).** Let T be the 2-adic Syracuse map on Z₂ (T(x) = x/2 or (3x+1)/2 by parity) and F(x, y) = (T(x), ψ_{x mod 2}(y)) on Z₂ × ℝ × Q₃, with Jacobian 2·½ = 1.
  - A tile K exists ⟺ F restricted to Z₂ × K is an a.e. bijection preserving Haar₂ × m|_K.
  - Injectivity is exactly ψ₀K ∩ ψ₁K = ∅ a.e. (T(x) = T(x′) with x ≠ x′ forces different parities). Surjectivity is K = ψ₀K ∪ ψ₁K.
  - So the CONJ asks whether the 2-adic Syracuse map has a *geometric natural extension* on a set of finite Haar measure in ℝ × Q₃. This is the Rauzy-fractal / β-transformation picture, with the diagonal integers (n, n) as F-orbits (the reviewer's lattice Z[1/3] remark).
- **Why J₂ converges geometrically for the reviewer's 1-D toy tile but not (so far) here.**
  - In the toy (x/3, (2x+1)/3; one place), the relative pair maps y ↦ 2^j y + t evolve by t ↦ (3t + c)/2^b. That is **uniformly expanding** (factor 3 or 3/2), so off-diagonal pairs escape the overlap zone and never return: geometric convergence.
  - Here the pair map (j, t) ↦ (j + b′ − b, (2t + 3^j b′ − b)/3^b) is **not uniformly expanding at either place**: the real factor is 2 or 2/3, the 3-adic factor 1 or 3. Only the adelic volume doubles. Off-diagonal pairs can return to the overlap zone, which fits the per-level saturation (§6) and the power-law increments ΔJ₂ ≈ 0.03·n^{−0.28}.
  - Open crux: is recurrence of the pair chain compatible with ⟨P₀g_n, P₁g_n⟩ summable? A tile requires that summability for D ⊂ K, where it is identically 0, but not obviously for D ⊄ K.

## 10. Orders (22) record (2026-12-21)
- **Name.** The set K of §4/§7 is the **Collatz Rauzy fractal**. Theorem (paper; §4, §7, §9): at θ = ½, μ ≪ Haar ⟺ a tile K exists ⟺ the 2-adic Syracuse map has a geometric natural extension on Z₂ × K. The open problem is stated in README.
- **CORRECTION to §8 (e314 reading).** "All rationals look typical, g = 2 included" was a misread caused by the statistic. The k ≥ 8 average is dominated by early-layer noise: the random sd of λ_k/M̄_k − 1 is 2.2e−3 at k = 10 and 1.2e−4 at k = 16.
  - Per layer, against the 16 random points: **g = 2 has z = +8.2 (k = 15), +7.5 (k = 16)**. This agrees with the earlier z = +17 at k = 17, which used a larger sample and one more layer.
  - The other rationals are typical at late layers: ½ +0.1/−0.1, −4 −1.5/−0.1, 5 −2.8/−0.1, 11 +4.3/+0.9, −13 −0.8/+3.3, the rest |z| ≤ 2.7.
  - So the slow positive excess is **specific to g = 2, not a height effect**. Its inverse ½ has the same height and no excess (cf. l2_geometry §7.14: the difference is in κ̂, not in the phase map).

## 11. R0 prior art (orders 22; 2026-12-21; SOURCED where quoted, otherwise "not found")
Question: is "density ⟺ tile ⟺ natural extension" for {y/2, (3y+1)/2} on ℝ × Q₃ already known?
Verdict: **not found as such.** The abstract equivalence is standard; the specific object appears unnamed.
- **Abstract equivalence: standard (Lagarias–Wang style).** For an IFS whose Haar Jacobians sum to 1, the following are routine measure theory: positive-measure attractor ⟺ a.e.-disjoint pieces ⟺ the natural measure is normalized Haar on K. Our §7 is this argument transcribed to ℝ × Q₃ with two multipliers. We claim nothing new at this level.
- **Steiner–Thuswaldner, rational self-affine tiles** (arXiv:1203.0758; arXiv:2110.09112): a *single* rational base A, digit set D, tile in ℝ^d × ∏ Q_p. Base 3/2 lives in ℝ × Q₂ (2/3 contracts at ∞ and at 2). Ours has **two multipliers** (½ and 3/2) living in ℝ × Q₃. It is not a digit-system tile, so it is not covered.
- **Akiyama–Frougny–Sakarovitch** (Israel J. Math. 168 (2008) 53–91): rational-base (p/q) numeration, right-to-left digits, unique integer expansions, applied to Mahler's 3/2 problem. A language/numeration paper; the abstract has no ℝ × Q_p tile.
- **Akiyama, "Self affine tiling and Pisot numeration system"** (Pis_tile.pdf, read from the PDF): *Theorem 2:* "Let β be a Pisot unit with property (F). Then for each x ∈ S, Φ(x) ∈ Inn(T). Especially, the origin is an inner point of the central tile T."
  - (F) is Fin(β) = Z[β⁻¹]_{≥0}. Only the implication is stated there.
  - The "(F) ⟺ 0 is an *exclusive* inner point" form (§7 reviewer) is still **unverified**; it is attributed to Akiyama 2002 (JMSJ).
- **Bernstein–Lagarias 1996** (2-adic conjugacy Φ of T to the shift; solenoidal; permutations of Z/2^n). This is the coding map of our natural extension F, but in a 2-adic-only setting, with no ℝ × Q₃ fibre.
- **Rozier** (arXiv:1805.00133) uses a real × 2-adic plane embedding, a different place.
- **Petojević–Tamura** (arXiv:2611.39424, preprint 29 Nov 2026, read in HTML through §10.9):
  - Random Collatz chain on ℝ × Z₃ with the *log* real coordinate: u ↦ u − log 2 or u + log(3/2), and z ↦ z/2 or (3z+1)/2. The "+1" acts only 3-adically.
  - Section 10: 𝒯 on ℝ × Z₃ × Z₂, with μ = e^u du dz dβ. "The map 𝒯 is nonsingular" (Lemma 10.1). "The law of X_n is absolutely continuous … by nonsingularity" (proof of Prop. 10.3) concerns time-n laws. Also Liouville ⟺ ergodicity.
  - **No stationary law, no tile, no natural extension, no Q₃ attractor.** Closest in spirit (a real × 3-adic Collatz chain), but a different object: multiplicative random walk vs our affine IFS.
- **Not found:** Tao's 2019 blog comments (pages 4–5 checked; 1–3 not); any "natural extension of the 3x+1 map" with a geometric fibre.
- **Our contribution (claimed, modest):** the specific object K, the two-multiplier transcription, the coincidence obstruction at (1,1) (§5), and the identification with a geometric natural extension of the 2-adic Syracuse map. All PROVED (paper), elementary; none LEAN.

## 12. JT step 1: Tao's 3-adic decay proof with a real frequency (orders 22; 2026-12-21)
Notation (Tao arXiv:1909.03562v7 §7):
- χ(x) = e(−ξ x/3^n); pairs b_j = a_{2j−1} + a_{2j}; θ(j,l) = signed fractional part of ξ 3^{2j−2} 2^{−l+1}/3^n.
- Tao's "black" means |θ| ≤ ε (no cancellation); "white" means cancellation.

Joint version:
- The character is χ_{s,x}(y) = e_R(s y_R) e_3(x y_3) with |x|_3 = 3^k.
- The phase becomes Θ(j,l) = signed fractional part of [ −s·3^{2j−2}2^{−l+1} + {x 3^{2j−2}2^{−l+1}}_3 ].

Step-by-step verdict (statements read from v7 §7.1–7.2; §7.3–7.4 not read):

| # | Tao step (v7) | with real frequency s | verdict |
|---|---|---|---|
| 1 | (1.29): Syrac ≡ Σ_{k≤n} 3^{k−1}2^{−a_[1,k]} mod 3^n (finite) | Y_R is the *infinite* series; terms with index ≥ k carry only the real phase | **survives** (extra terms only add factors of modulus ≤ 1) |
| 2 | (7.4)–(7.6): condition on the b_j; a_{2j} are independent, uniform given b_j; \|S\| ≤ E Π\|f\| | the phase is additive over terms, so the same factorisation holds over infinitely many pairs; uniformity given the sum holds for every θ | **survives exactly** |
| 3 | Lemma 7.2: \|f(x,3)\| = \|1 + χ(2x)\|/2 = cos πθ | same with Θ | **survives exactly** |
| 4 | (7.12)–(7.15): θ(j+1,l) ≡ 9θ, θ(j,l−1) ≡ 2θ mod Z | the real part multiplies exactly, and the 3-adic fractional part commutes with integer multiplication mod Z | **survives exactly** (only ×9 and ×2 are used, never division) |
| 5 | (7.16): 3 ∤ ξ ⇒ the row-n phase ∈ {1/3, 2/3} ⇒ black points have j ≤ n/2 − c·log(1/ε); this confines the triangles | Θ has no denominator. At the top 3-adic row the real part can cancel 1/3 for l ≲ log₂(\|s\|3^k). Rows j > k/2 are purely real with no top. The "sky" region l ≥ log₂\|s\| + j·log₂9 + log₂(1/ε) is one infinite black region | **breaks (with loss)**. The confinement is lost; the walk (slope 2E a > log₂ 9 ⇔ the real tail converges) enters the sky after ≈ log₂\|s\|/(2E a − log₂ 9) pairs, and white points must come from the strip before that. Separation (Claim (\*)) uses only the identities of #4, so INFERENCE: it survives (cases 2–3 unread) |
| 6 | Prop. 7.3: the renewal walk meets ≫ log n white points, giving n^{−A} | **structural break at global rationals.** For (s,x) = (r,r) with r = 2^m u/3^k ∈ Z[1/3], the product formula gives Θ(j,l) ≡ ±{r 3^{2j−2}2^{−l+1}}_2. This is *exactly 0* for all l ≤ m + 1 + v₂(u) (CORRECTION, review: earlier 'm+1−v' had an undefined v and the wrong sign), i.e. the whole half-plane below height ≈ m is black. With m ≈ k·E a the walk stays black through the entire 3-adic strip | **breaks**. The only cancellation left is the local-CLT window of A_k plus the last letters. Measured \|μ̂(r_k, r_k)\| ≈ 0.025/√k for k ≤ 16 (e315). CORRECTION: see the e316 rows below. At θ = ½ the decay is faster (≈ k^{−1.3…−1.5}) |

**Obstruction (recorded per the kill rule).**
- The joint Fourier route at Tao strength (k^{−A} for every A) fails on the resonant set R_k = {(r, r): r = 2^m u/3^k, m ≈ k·E a}.
- Here the joint character *is* a 2-adic character of the reversed Collatz numerator N_k/3^k. The 2-adic numerator 2^{A_k}q_k carries no randomness below height A_k.
- The structural reason is the **product formula on the lattice Z[1/3]**, not the real 3/2 multiplier. The diagonal rationals see the 2-adic place, where Y has no letter randomness beyond the stopping data.
- This sits inside the box \|s\| ≤ 3^k exactly when E a ≤ 2 log₂ 3, i.e. θ ≤ 0.684.

**Missing estimate (JT step 3 target, CONJ):**
- For (s,x) in the box at adelic distance ≥ δ from every point of Z[1/3] ∩ R_k (all u), \|μ̂(s,x)\| ≤ C_{A,δ} k^{−A}.
- On R_k, \|μ̂\| ≍ k^{−1/2}·(profile in m − kE a). The asymptotic form is open: the leading constant C* vanishes at θ = ½, see LOG.

**e316 (semi-exact DP; only φ_R comes from MC, s.e. 2.2e−4). CORRECTION to the e315 "k^{−1/2}" reading.**

| k | θ = ½: √k\|μ̂\| | θ = 0.6 | θ = 0.45 |
|---|---|---|---|
| 8 | 0.0275 | 0.0249 | 0.0149 |
| 16 | 0.0229 | 0.0210 | 0.0118 |
| 32 | 0.0154 | 0.0162 | 0.0034 |
| 64 | 0.0091 | 0.0126 | 0.0050 |
| 128 | 0.0050 | 0.0105 | 0.0090 |
| 256 | 0.0026 (near the noise floor) | 0.0094 | 0.0126 |

- **θ = ½: no √k law.** √k\|μ̂\| about halves per doubling of k from k = 16 to 64, so \|μ̂(r_k)\| ≈ k^{−1.3…−1.5}.
  - This fits a vanishing leading local-CLT term (C* ≈ 0, exact Haar uniformity of the reversed 2-adic variable). The next order would be k^{−3/2}.
  - The speculative "no tile" argument (Σ_k √k·\|μ̂\|² = ∞) is **not supported**: with ~k^{−3/2} the resonant L² mass is summable.
- **θ ≠ ½: no cancellation.** θ = 0.6 levels at √k\|μ̂\| ≈ 0.009 (≈ k^{−1/2}). θ = 0.45 does not decay at all for k ≤ 256 (stable phase ≈ −0.53π). This fits the PROVED singularity for θ ≠ ½.
- **Reading (INFERENCE).** The diagonal global-rational frequencies are a sharp θ = ½ detector: the resonance cancels to leading order exactly at the critical parameter, where a tile is still possible.
- **JT consequence.** Tao-strength k^{−A} for *every* A probably still fails on R_k at θ = ½, if the k^{−3/2} order is nonzero (a high-precision rerun is pending). The L²-relevant decay, however, is consistent with a.c.

## 13. KT: near-coincidence covering (orders 22, time-boxed; 2026-12-21)
Setup:
- Use the max-metric balls B(y,ρ) = [y_R ± ρ] × (y_3 + 3^{⌈−log₃ρ⌉}Z₃). The space is doubling, so Lebesgue differentiation holds and a.e. point of K is a density point.
- In a tile, K = ⊔_{|w|=n} ψ_w K a.e. for each n. Hence ψ_u K ∩ ψ_v K is null for incomparable u, v (extend both to a common length).

**Lemma KT1 (generalized K3; PROVED paper, elementary).** Let K be a tile and u, v incomparable words. If ψ_u(y*) = ψ_v(y*), then y* is not a density point of K.
- *Proof.* ψ_u and ψ_v are diagonal affine maps. They send B(y*,ρ) onto boxes around the common point z = ψ_u(y*). Their side ratios at the two places are fixed: |r_u| vs |r_v| at ∞, and |r_u|_3 vs |r_v|_3.
- So there is a box C ∋ z, comparable to both image boxes with constants depending only on (u,v), that occupies a fraction ≥ c(u,v) > 0 of each.
- If K has density > 1 − c/2 in B(y*,ρ), then ψ_uK and ψ_vK each fill more than half of C, so ψ_uK ∩ ψ_vK has positive measure. Contradiction. ∎
- **Corollary.** In a tile, (1,1) and every diagonal point n of the backward tree of 1 under y ↦ 2y, (2y−1)/3 (so every positive integer in the backward Collatz tree of 1) is a point of K that is **not** a density point.
  - These points lie in K because (1,1) is the fixed point of ψ₀ψ₁, and K is invariant under the inverse-branch images involved (§5).

**KT2 (KILL): a.e. near-coincidence at bounded |j| is impossible.**
- Pulled back to y, a near-coincidence at scale ρ is a same-length incomparable pair whose relative map g = ψ_u^{−1}ψ_v: y ↦ 3^j y + t satisfies |g(y) − y| ≲ ρ at both places.
  - Different lengths reduce to this by extension.
  - Bounded |j| is needed so that g(B) ∩ B is a fixed fraction of B.
- Here t = (S_v − S_u)/3^{m_u} ∈ **Z[1/3]**. So y lies within O(ρ) of y*_g = −t/(3^j − 1) ∈ (3^j − 1)^{−1}Z[1/3].
- For |j| ≤ J this is a finite union of lattices in ℝ × Q₃ (Z[1/3] is discrete and cocompact). Locally finite, so m(E_ρ ∩ B_R) = O_{J,R}(ρ²) → 0.
- Near-coincident points therefore have vanishing measure at bounded |j|, and **the covering cannot reach a.e. point**.
- Any covering argument needs |j| → ∞. Then the overlap fraction is ≤ 3^{−|j|}, so it needs a *rate* in the density theorem at typical points (density > 1 − 3^{−|j|}/2 at the matching scale). Nothing gives that a priori: a tile with a fat boundary is not excluded.
- **Status.** KT1 is banked (paper). KT2 kills the bounded-|j| covering. The unbounded-|j| version is equivalent to a quantitative boundary-regularity statement for K. It is not pursued (time box).

**CORRECTION / review of §12 (fresh-agent referee, 2026-12-21; its scripts are imported as e320).**
- **A (product-formula reduction): CORRECT.** Exact Fraction check on 2000 (r, q). An end-to-end MC with no product formula matches the e316 pipeline within 1 s.e. for k = 3…6.
- **C (DP G): CORRECT.** Brute force over all compositions matches to 4e−15 (468 cases, k ≤ 6, including t+1 = k and k = 1).
- **B: the formula is right, the reason was wrong.**
  - Haar uniformity of Z gives the formula C* = Σ_{d≥0}φ_R(2^d) − φ_R(½). It does *not* make C* vanish.
  - **C* = 0 is VERIFIED to 3e−15** (exact φ recursion, e320), by a *real-place* telescoping at θ = ½:
    - φ_R(2^d) = E φ_R(3^{Bin(d,½)});
    - φ_R(3^s) = ½φ_R(3^s/2) − ½φ_R(3^{s+1}/2);
    - hence **C* = −lim_s φ_R(3^s/2)**.
  - The same holds for C*(u), every odd u.
  - So C* = 0 ⟸ φ_R(3^s/2) → 0. That would follow from Riemann–Lebesgue if the real marginal of Y is a.c., which is not proved here. Numerically |φ_R(3^s/2)| ≈ 3^{−s}.
- **Resonant decay, exact (e320, θ = ½): |μ̂(r_k, r_k)| ≈ 0.72·k^{−3/2}** (VERIFIED, not proved).
  - k^{1.5}|μ̂| = 0.584, 0.643, 0.679, 0.699, 0.710, 0.716 for k = 64…2048 (local exponents 1.26 → 1.49).
  - CORRECTION: "k^{−1.3…1.5}" was pre-asymptotic, and the e316 k = 256 value was *not* at the noise floor (exact 0.00265).
  - With this, "Tao strength k^{−A} for every A fails on R_k at θ = ½" holds **at the level of numerics** (exponent 3/2).
- **θ ≠ ½ (CORRECTION).** √k|μ̂| → 0.0084 at θ = 0.6. At θ = 0.45 it is still rising at k = 1024 (0.0148, local exponent 0.41), so "no decay for k ≤ 256" was a transient.
- **Readings downgraded to INFERENCE.**
  - "Critical-point detector" is close to circular: the cancellation uses Haar uniformity (iff P(a) = 2^{−a}) plus the telescoping. Neither uses a.c. of the joint law, so this is **no evidence for the tile CONJ**.
  - "k^{−1/2} fits the proved singularity" is a non sequitur: decay along a sparse ray is compatible with both singular and a.c. laws. Withdrawn.
  - "Resonant L² mass summable" is INFERENCE:
    - only u = 1 was counted. The referee finds the k^{−3/2} constant decaying in u: 0.68, 0.14, 0.044, 0.009, 0.001 at k = 256 for u = 1, 5, 101, 1025, 2²⁰+1, i.e. about u^{−0.6…0.7}, while there are about (9/4)^k values of u;
    - and turning points into L² mass needs an s-thickening with E Y_R = ∞.
- **Obstruction paragraph, restated.** On R_k at θ = ½ the joint transform decays like k^{−3/2} (VERIFIED to k = 2048). A Tao-type k^{−A}-for-all-A joint bound is therefore false on R_k (numerics). The named missing estimate for JT step 3 stays the *off-resonance* bound.

**Neighbourhood of the resonances (e317, e321; θ = ½; VERIFIED numerics).**
- **e317 ghost test (k ≤ 14, N = 1e6).** μ̂(r_k + η) ≈ μ̂(η)μ̂(r_k) holds for a 3-adic offset (η = (0, 1/3): ratio 0.91–1.08). It fails for real offsets δ (ratio ≈ 2).
  - That fits the leading term cancelling (C* = 0): the product formula's leading term is φ_R(δ)·C* = 0, so only correlations remain.
- **e321 off-centre decay** (reduced form; δ = 0 control matches exact e320 at k = 32: 0.00282 vs 0.00272). |μ̂(r_k + δ, r_k)|:

| k | δ = 0 | δ = 0.05 | δ = 0.15 | δ = 0.4 |
|---|---|---|---|---|
| 8 | 0.0094 | 0.0097 | 0.0085 | 0.0041 |
| 16 | 0.0058 | 0.0052 | 0.0035 | 0.0017 |
| 32 | 0.0028 | 0.0017 | 0.0009 | 0.0003 (≈ s.e.) |

  - Off-centre resonances decay *faster* than the centre (local exponent ≈ 1.9 at δ = 0.15). So there is no O(1/√k) shoulder in s.
  - The L²-divergence route (thickened resonances with Σ1/k = ∞) is **not revived**. INFERENCE: the resonant L² mass is summable, for u = 1.
- **Bug note.** A first e321 run used the direct 3-adic character. That code overflows int64 for k ≥ 20, since 3^k·3^k > 2^63. e315 (k ≤ 16) is unaffected, and the e315 sampler now asserts k ≤ 19.

## 14. Merge with the director's lattice results (orders 26, M; e322; 2026-12-21)
Notation: μ(ξ) = E χ_ξ(Y) for ξ ∈ ½Z[1/3] (diagonal rationals); θ = ½.
- **(a) PROVED (paper) + VERIFIED.** 2μ(2ξ) = μ(ξ) + μ(3ξ) for ξ ∈ Z[1/3], by stationarity, since χ_ξ(1) = ē₂(ξ) = 1 on Z[1/3].
  - Hence μ(2^a 3^b u) = E c_u(b + Bin(a,½)) with c_u(b) = μ(3^b u).
  - e322: the e316 DP μ(2^a 3^{−k}) equals the binomial average to ≤ 2e−15 (k = 4, 7, 10; a ≤ 2k+4).
- **(b) PROVED + VERIFIED.** c_u(b) = ½[d_u(b) − d_u(b+1)], d_u(b) = μ(3^b u/2), because χ_{3^b u/2}(1) = −1.
  - Checked for b = −34…40 to ≤ 1e−14. Negative b uses the DP at m = 0 and m = −1; the never-crossing branch of G was added for this.
  - **It is the same identity as the referee's C* telescoping.** For b ≥ 0 the 3-adic part is integral, so φ_R(2^d) = μ(2^d) and φ_R(3^s/2) = d₁(s). Two independent derivations agree.
- **(d) The k^{−3/2} is reproduced exactly, with no second cancellation.**
  - With a = 2k + dm, exactly μ(2^a 3^{−k}) = ½Σ_b d(b)[p_a(b+k) − p_a(b+k−1)].
  - The d-sum gives k^{1.5}\|μ\| = 0.5841 (k = 64), 0.6785 (256), 0.7162 (2048), identical to e320; dm = 4 is also identical (0.6160, 0.8994).
  - **Mechanism.** The resonance m = 2k puts b = −k at the *centre* of Bin(2k,½). There Δp(x) ≈ −(4x/a)p_max vanishes to first order: O(a^{−3/2}) at O(1) offsets versus O(a^{−1}) at typical offsets ~√a, which is the director's estimate.
  - Limit: k^{3/2}\|μ\| → π^{−1/2}\|S\|, S = Σ_b(b − ½ − dm/2)d(b). This gives **0.7223** (dm = 0) and 1.0381 (dm = 4), matching the approach 0.716 / 1.019 at k = 2048.
  - Σ_b d(b) = −0.019 + 0.283i ≠ 0, so there is no second cancellation. Σ_b c(b) = ½(d(−∞) − d(∞)) = 0 is the first (C*) cancellation.
- **(c) not re-derived (open; sent to review).** ‖g_S‖² = 1 + Σ_H\|μ\|² with H = ½Z[1/3] ∖ Z[1/3]. Equivalently ‖g_{S₂}‖² = 2‖g_S‖² − 1 for the projection mod 2Z[1/3].
  - Stationarity on S₂ → S (y/2 and (3y+1)/2 are both isomorphisms S₂ ≅ S, and ×3 is a Haar automorphism of S) reduces it to the cross-term identity

    Re Σ_{η∈Z[1/3]∖0} μ(η)μ̄(3η) = Re Σ_{ζ∈H} μ(ζ)μ̄(3ζ).

  - That identity is not proved here. Both sides may be infinite if g_S ∉ L².

**Review of §14 (fresh-agent referee, 2026-12-21; its scripts are in experiments/review/: bfG*.py brute-force G, dec.py decay of d).**
- (a), (b): **CORRECT.** χ_ξ(1) = exp(−2πi(ξ − {ξ}₃)) with ξ − {ξ}₃ ∈ Z[1/3] ∩ Z₃ = Z. At 3^b u/2, twice that difference is odd, so χ = −1 for all odd u and all b ∈ Z.
- The never-crossing branch of G (D > n) is **CORRECT**: brute force over all compositions with n ≤ 11, D ∈ {1…n, n+1, n+2, n+3, n+7}, worst error 2.4e−15. The wrong ranges Phi[:n∓1] fail by 1.0 and 3.7.
- **(d): CORRECT, with two labels corrected.**
  - The asymptotic shift b − ½ − dm/2 is confirmed by the data (b + ½ would give 0.566 and b would give 0.644). The gap to 0.7223 shrinks like 1/k, and Richardson extrapolation gives 0.7216.
  - \|d(b)\| decays exponentially at both ends: ≈ 0.55^{\|b\|} as b → −∞, and 0.3–0.43 per step as b → +∞. Σ\|b\|\|d\| = 2.17.
  - CORRECTION: summability is VERIFIED, not PROVED.
    - The −∞ side is rigorous from Tao's Prop 1.17 (SOURCED) plus an O(n·3^{−n}) real factor.
    - The +∞ side needs decay of φ_R(3^b/2), which is unproved. So **the k^{−3/2} limit and Σc = 0 are conditional on Σ_{b>0} b\|φ_R(3^b/2)\| < ∞.**
  - CORRECTION: the right "no second cancellation" witness is S = 0.325 − 1.238i ≠ 0, not Σd ≠ 0. The latter only shows that S depends on dm.
- **(c): PROVED (paper), with a reviewer proof, and VERIFIED.**
  - **Setup.** Λ∖0 = {2^a 3^b u} and H = {3^b u/2}, with a ≥ 0, b ∈ Z, u coprime to 6 (unique decompositions). By (a), μ(2^a 3^b u) = (B^a c_u)(b) with B = ½(I + S). By (b), c_u = ½(I − S)d_u, where S is the shift. On ℓ²(Z), S acts as multiplication by z = e^{2πit}.
  - **Key identity.** Σ_{a≥0}\|(1+z)/2\|^{2a}\|(1−z)/2\|² = Σ_a cos^{2a}(πt)·sin²(πt) = 1 for t ∉ Z. So by monotone convergence **Σ_{a,b}\|μ(2^a 3^b u)\|² = Σ_b\|μ(3^b u/2)\|²** in [0, ∞], for each u.
  - **Needed hypothesis.** d_u → 0 at one end. Otherwise d_u + const gives the same c_u. The hypothesis holds unconditionally as b → −∞, by Tao's Prop 1.17 at θ = ½ plus dominated convergence for the real factor.
  - **Conclusion.** Summing over u: Σ_{Λ∖0}\|μ\|² = Σ_H\|μ\|². Hence **‖g_S‖² = 1 + Σ_H\|μ\|²** and ‖g_{S₂}‖² = 2‖g_S‖² − 1 (in [0, ∞], Parseval for measures).
  - θ = ½ is essential (equal binomial weights). With 0.6/0.4 weights the u = 1 data fail (0.1090 vs 0.1050).
  - Numerics (u = 1): Z₁ = 0.1049706. X₁ over a < 20000 is 0.1046501, plus an a^{−3/2} tail of ≈ 3.2e−4, giving 0.104971.
  - Corollaries: the cross-term identity of §14 holds whenever ‖g_S‖ < ∞; equivalently ⟨g_{S₂}, g_{S₂}(·+1)⟩ = 1.
  - **The L² question on the solenoid reduces exactly to Σ_u Σ_b \|d_u(b)\|² = Σ_{u,b}\|μ(3^b u/2)\|²**, a one-parameter family of half-lattice coefficients per u. This feeds the tile track T (Lemma Z).

## 15. T: one shot at positivity, then parked (orders 26; e326; 2026-12-21)
Setting: S = (ℝ×Q₃)/Λ and S₂ = (ℝ×Q₃)/2Λ, with Λ = Z[1/3]; g_S and g₂ are the projected densities (assuming μ ≪ Haar).
- **Support relation (PROVED, elementary).** y/2 and (3y+1)/2 induce isomorphisms A₀, A₁: S₂ → S, and stationarity gives μ_S = ½(A₀)_*μ_{S₂} + ½(A₁)_*μ_{S₂}. Applying ×2: S → S yields the director's relation 2E = E ∪ 3E for E = {g_S > 0}.
- **Lemma T1 (PROVED paper).** Let ρ = g₂/(g₂ + g₂∘τ) be the parity weight on the two lifts, where τ is translation by 1 ∈ Λ∖2Λ. If ρ ∈ (0,1) a.e. on π^{−1}{g_S > 0}, then g_S > 0 Haar-a.e. (CONJ P).
  - *Proof.* Let Z = {g_S = 0}. If z ∈ Z, then g₂ vanishes at A₀^{−1}z, a lift of 2z. Under the hypothesis, 2z ∈ Z for a.e. such z, so 2Z ⊂ Z mod 0.
  - ×2 is a Haar-preserving surjective endomorphism of S, so m(2Z) ≥ m(Z). Hence 2Z = Z and Z = 2^{−1}Z mod 0.
  - ×2 is ergodic on S: the dual map ξ ↦ 2ξ on Z[1/3] has no nonzero periodic points. So m(Z) ∈ {0, 1}, and m(Z) = 1 contradicts ∫g_S = 1. ∎
- With the director's Lemma Z (a tile forces m(Z) ≥ 0.13): **a tile forces ρ ∈ {0,1} on a set of positive measure.** So "no tile" ⟸ (R): both parity lifts carry mass a.e.
- **Probe of (R) (e326, 6e7 samples).** The parity bit is ⌊Y_R⌋ mod 2 over z = (frac Y_R, Y₃ − ⌊Y_R⌋). We measure the bias-corrected mass-weighted mixing H = E[ρ(1−ρ)]:
  - H = 0.209, 0.192, 0.178, 0.169, 0.160, 0.152 for J = 2…7 3-adic digits;
  - real refinement changes nothing (R = 4→5, 7→8, 10→11 give identical H);
  - J = 8 is biased low at 2.2 samples per cell.
  - So H falls ≈ 0.95 per 3-adic digit with no saturation down to cell volume 2e−7.
- **Reading (INFERENCE).** Either H → H∞ > 0 slowly, or the parity bit is asymptotically a function of the 3-adic coordinate of z (ρ ∈ {0,1} a.e.). In the second case T1's hypothesis fails everywhere and this route to P is empty. The data cannot separate the two (the same undecidability as J₂, §5–6).
- **Parked (orders 26).** The tile track reduces to (R), which is open and numerically doubtful. Both T1 and the reduction are recorded.
- **Review (fresh agent, 2026-12-21; it re-derived T1 and reran e326 on a 10⁷-sample R×J grid).**
  - **T1 verdict: CORRECT.**
    - CORRECTION: absolute continuity μ ≪ Haar is itself open, so it is a hypothesis of the lemma, not just part of the setting.
    - The proof needs only A₀ (A₁ alone also works, with ×(2/3)).
    - Cleaner invariance form: Z ⊂ T^{−1}Z mod 0 with m(T^{−1}Z) = m(Z).
  - **e326 estimator: CORRECT, but H is biased slightly low.** Dropping cells with n < 2 removes the singleton mass, which is ≤ 0.2 % for J ≤ 7. In any case H = coarse-grained E[Var(b | cell)] is monotone under refinement by construction, so only its rate and limit carry information.
  - **CORRECTION ("real refinement changes nothing").** At coarse R it is false. At J = 6, going from R = 0 to R = 10 lowers H from 0.177 to 0.160, saturating near R ≈ 7. At J = 0, H = 0.243 for every R (the real coordinate alone carries no parity information). The per-digit rate 0.92–0.95, measured with R saturated, stands. The decrements 0.017, 0.014, 0.008, 0.009 are not clearly geometric, and are compatible with H hitting 0 near J ≈ 25.
  - **CORRECTION (reading).**
    - H∞ > 0 shows only ρ ∈ (0,1) on a set of positive measure, while (R) needs it a.e. So the probe can refute (R) but never support it, and the first branch of the "either/or" is not evidence for the route.
    - The second branch should read "b is a function of z", not "of the 3-adic coordinate"; the R-dependence above contradicts the latter.
  - Parking stands.
