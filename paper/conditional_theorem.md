# A conditional per-shell Lemma D near θ = ½ (consolidation note, 2026-12-29)

Status: **DRAFT; hostile review 2026-12-29: GAP** (see §7, which supersedes the claim in §1). Every link is a paper proof, an exact computer check, or a named conjecture. Nothing here is LEAN, and nothing here proves the Collatz conjecture. The note is written to be attacked. Section 6 lists the places I think are weakest.

Sources inside the repo: wall.md §6 (Lemma H, Corollary H1, Lemma L), §7.1 (Lemma H′, Theorem R), §7.17–7.19 and §7.25–7.29 (root part, deep part), the e414–e419 and e433–e434 experiments, and e427 (the deep-event statistics).

## 1. What is being claimed, and what is not

**Scope.** Fix θ ∈ (½, 1), the letter law P(a) = (1−θ)θ^{a−1}, and a shell s ≥ 1 (the g with v₃(g+1) = s).

**Per-shell Lemma D at (θ, s)** means sup_n E_shell Q_n(g) < ∞, where E_shell is the normalized Haar average over that shell. Taking the union over s and using monotone convergence, per-shell Lemma D for every s gives Lemma D, Q_n(g) bounded for a.e. g (CLAUDE.md §5).

**Where this can add anything.**
- For θ > θ* = 0.503973, per-shell Lemma D already follows from Theorem A (LEAN instances), since each shell has positive Haar mass.
- At θ = 0.501, a.e. L² density on all g ≡ 2 mod 3 is already PROVED (paper, computer-assisted, given Theorem A_r), by finite-depth coset certificates (e348/e384).
- On (½, 0.50024], finite-depth coset certificates provably fail (e393/e394: φ_r → ∞ near −1).
- So the target window for this note is **θ ∈ (½, 0.50024]**, and more loosely (½, θ*].

**Claim (conditional theorem, DRAFT).** Let θ be one of the values in §4 where the root certificate is checked (for example θ = 0.50001, 0.5001, 0.5002). For every shell s, per-shell Lemma D at (θ, s) holds if the following two statements hold at (θ, s):
- **CONJ Rep** (deep part finite), §3.3;
- **Z** (no exact critical zero), §3.4.

**Not claimed.**
- No unconditional statement. CONJ Rep is, by the analysis of wall.md §7.18/§7.25, the same obstacle as W_D (outline §5d), the obstruction that killed Lemma C. This note relocates the obstacle. It does not remove it.
- No statement at θ ≤ ½ + 3.5e−6. The root certificate fails there (§4).
- No claim about g = −1 or g = 2 individually.

## 2. Objects

- A pair is two independent letter words ω = (a₁, a₂, …), ω′ = (b₁, b₂, …), with partial sums S_i, S′_i. It is **untied** if a₁ ≠ b₁.
- **The difference series.** With h = 1/g, D(h) = Σ_{i≥0} 3^i (h^{S_{i+1}} − h^{S′_{i+1}}). It is a 3-adic analytic function of h on the shell's image.
- **The charge.** X_r(pair) is the normalized count of the cosets of 3^r in the shell where D vanishes to the precision that makes the pair contribute to Q_r. The exact normalization is in wall.md §6. Q_r's shell mean is Σ over pairs of X_r, with a common-prefix decomposition.
- **The D′-tree of the shell.** Start from the 2 residue balls of radius 3^{−(s+1)}. Split a ball into its 3 children while D′ has Weierstrass degree ≥ 2 on it. The leaves b (radius 3^{−ℓ_b}, Gauss valuation φ′_b of D′ on b) are the balls where D′ has degree ≤ 1.
- **The envelope.** E_H := Σ_{leaves b} 3^{φ′_b − ℓ_b + s + 1}. It contains no θ and no g.
- **The root/deep split.** E_H = R + Dp. R is the sum over the root balls where D′ already has degree ≤ 1 (these balls are leaves). Dp is the sum over the leaves lying below a root ball of degree ≥ 2.

## 3. The chain

### 3.1 Lemma H (PROVED (paper), not reviewed)
For every untied pair, sup_r X_r(pair) ≤ C·E_H(pair), with C absolute.

The proof (wall.md §6) has three steps.
1. Flatness of D mod 3^{2r−1} across a coset forces v(D′(h₀)) ≥ r − 1, because D(h₁) − D(h₀) = D′Δ + O(Δ²) with v(Δ) = r − 1.
2. On a degree-0 leaf, |D′| is constant. So charge requires φ′_b ≥ r − 1, and the charged count is ≤ 3^{φ′_b − ℓ_b + s + O(1)}.
3. On a degree-1 leaf, v(D′(x)) = φ′_b − ℓ_b + v(x − ζ). So charged cosets lie within 3^{−(r−1−φ′_b+ℓ_b)} of the root ζ, and there are at most 3^{φ′_b − ℓ_b + O(1)} of them.

Data: the constant is ≤ 0.5 over 300k + 200k MC pairs and on forced near-triple constructions. The wrong variant (residue balls only) fails by factors 4 → 39 (e414).

### 3.2 Theorem R (PROVED (paper), not reviewed)
Pairs with a common prefix of length k followed by an untied pair satisfy sup_r X_r ≤ C·3^k·E_H(untied part) (Lemma H′; e419: max ratio 0.500; the wrong variant without 3^k reaches 13.5). The prefix weight is (Σ_a P(a)²)^k, and 3·Σ P(a)² = A₂. So

  sup_r E_shell[contribution of all pairs] ≤ C·E[E_H]/(1 − A₂),

where E is over untied pairs. If E[E_H] < ∞ and X_r → 0 for a.e. pair, then dominated convergence gives E_shell f_r → 0, which is per-shell Lemma D.

### 3.3 The two halves of E[E_H]

**Root part: E[R] < ∞ (DRAFT, computer-assisted, §4).**
- The event φ′_B ≥ K on a root ball forces a list of digit conditions on the jet coefficients of D′ at the ball's centre. By Lucas's theorem, those conditions depend on the letters only through partial sums mod 18 and the carries.
- An adversary that picks the carry digit at each step gives a max-linear operator M on the states (S mod 18, S′ mod 18). Then 3^K P(φ′_B ≥ K) ≤ C·(M^{K−11}𝟙)_max, where the last ≈ 11 digits are absorbed in a constant ≤ 1.83^{11}.
- A Collatz–Wielandt certificate (exact rationals) gives λ(M) ≤ ρ(θ) < 1, so E[R] ≤ Σ_K 3^K P(φ′_B ≥ K) < ∞.

**Deep part, CONJ Rep: E[Dp] < ∞.** Equivalent forms, at the INFERENCE level (wall.md §7.26):
- the expected leaf sum below degree-≥ 2 nodes is finite;
- the critical value CV = D′(z*), at the Hensel-pinned critical point z* of D′ in a degree-2 ball, satisfies P(v(CV) ≥ m) ≤ C·3^{−m(1/2+ε)}. In words: the law of CV has local dimension > ½ at 0. Each level of a degree-2 node costs two digits of CV against a weight gain of 3.

### 3.4 Statement Z
Almost surely, no root ζ of D′ in the shell is also a root of D. Then every degree-1 leaf stops charging at large r, and X_r → 0 per pair. This follows if law(CV) has no atom at 0. CONJ Rep (the local-dimension form) implies it at the roots that sit in degree-2 balls, but not obviously at the roots of degree-1 root balls. INFERENCE: it is a codimension-2 condition on a nondegenerate random series.

## 4. The root certificate, and a CORRECTION

e434 (exact Fractions; numerical eigenvector rounded to 1e−12; components [1..6], Lucas period 18):

| θ | certified λ ≤ | A₂ | verdict |
|---|---|---|---|
| 3/5 | 0.75018621 | 0.75000000 | < 1 |
| 51/100 | 0.97352290 | 0.97350993 | < 1 |
| 501/1000 | 0.99734475 | 0.99733511 | < 1 |
| 2501/5000 (0.5002) | 0.99947613 | 0.99946674 | < 1 |
| 5001/10000 (0.5001) | 0.99974271 | 0.99973335 | < 1 |
| 10001/20000 (0.50005) | 0.99987601 | 0.99986667 | < 1 |
| 50001/100000 (0.50001) | 0.99998266 | 0.99997333 | < 1 |
| 200001/400000 (0.5000025) | 1.00000266 | 0.99999333 | fails |
| 500001/1000000 (0.500001) | 1.00000666 | 0.99999733 | fails |

Wrong variants fail at every θ, as they must: the guessed vector (1 tied, θ untied), V ≡ 1, and the right-hand side 0.99·A₂.

**CORRECTION (2026-12-29) to wall.md §7.17/§7.19, ideas I69, and the chat summaries.**
- "The root part closes for every θ > ½" is false in this model.
- The certified λ exceeds A₂ by a nearly θ-independent 9.3e−6 to 1.9e−5. This is consistent with the float λ = 1.00001 at θ = ½ in §7.17's own table, which comes from the non-injective Lucas map.
- So the certificate needs 1 − A₂ ≳ 9.4e−6, i.e. θ ≳ ½ + 3.5e−6. Checked: passes at 0.50001, fails at 0.5000025.
- Whether more components (Lucas period 54) shrink the excess is untested.

## 5. Why the deep part is the whole difficulty (honest assessment)

- **The same obstacle.** CONJ Rep is W_D. The deep event is a near-double root of D′ at a point z*(L) that moves with the letters. Bounding it needs control of a sum where the point is chosen by the summand, and per-point (fixed-centre) bounds cannot see it. The c ≡ −1 control of wall.md §7.25 shows that a fixed-centre rate decays even where the true quantity blows up.
- **Adversarial methods cannot reach it.** Any adversarial (sup over carries) method floors at a per-level cost λ[1]·λ[1,2] ≈ 1.46 at θ = ½. That closes only for θ ≳ 0.62 (§7.17), or 0.555 with one carry-window digit (§7.20).
- **The data are comfortable.** The pinned per-level ratio is 0.150, 0.152, then 0.028 at θ = ½, s = 1 (2e6 importance-sampled pairs, ≈ 1.3e8 plain-equivalent). The critical value is 1/3. Shell 2 is about 80× rarer.
- **Who survives.** The depth-2 survivors are offset-6 locks: b₁ = a₁ + 6, then a parallel run with the walk frozen at Z = −6 (§7.29). Their loop weight is not measured.

So the note is a reduction: per-shell Lemma D on (½ + 3.5e−6, 0.50024] at certified θ ⟸ one g-free statement about a single random pair, with a measured margin of about 2. That is the content. It is worth having only if the reduction itself survives review.

## 6. Weak points (for the reviewer)

1. **Lemma H's degree-1 leaf count.** Does it really give a bound uniform in r, and is "charged at depth r" exactly the event used? Constants are not fixed (C ≤ 0.5 in data only).
2. **Theorem R's renewal.** The bound (Σp²)^k·3^k for common prefixes assumes the untied part after the prefix is an independent untied pair with the same law. Ties *inside* the untied part (Z_i = 0 later on) are claimed harmless because those terms drop out of D (§7.2). Is that consistent with Lemma H′'s handling?
3. **The root certificate is a relaxation.** Is every digit condition used by the max-linear model actually necessary for φ′_B ≥ K? The Lucas step, the (−1)^{S−j} sign, the v₃(j) shifts handled by dropping conditions, and "the carry into digit i depends only on letters ≤ i" are the claims to check. Does the 1.83^{11} constant for the last digits hold?
4. **Exhaustiveness of the split.** Is every leaf of the D′-tree either a root ball of degree ≤ 1 (counted in R) or below a degree-≥ 2 root ball (counted in Dp)? Is E[R] really bounded by Σ_K 3^K P(φ′_B ≥ K) with the ℓ_b = s + 1 normalization?
5. **Statement Z.** Is it needed as stated? Is it implied by CONJ Rep, or is it an extra hypothesis?
6. **Scope.** Is the window claim right: Theorem A covers θ > θ* per shell, coset certificates cover [0.50025, 0.9] only conditionally (CONJ M) and θ = 0.501 rigorously? If the conditional theorem is weaker than something already in the repo, it is worthless.

## 7. Hostile review (2026-12-29, fresh agent): GAP. Corrections and the restated claim

The reviewer reproduced e434 and checked the Lucas feature map exactly (0 mismatches in 120,000). It also checked the relaxation against Monte Carlo of the true event: valid, but loose by up to ~100× on untied pairs.

**CORRECTION 1 (main, Q vs f).** §1's conclusion "sup_n E_shell Q_n < ∞" and §2's "Q_r's shell mean is Σ X_r" are wrong. X_r is the case-(iii) charge of Theorem A_r: untied pairs, cosets of radius 3^{−(r−1)}. It is not a pair's contribution to Q. The chain gives E_shell f_r → 0, and then **Theorem A_r** (a missing hypothesis) plus in-shell Markov (outline l.441) gives an a.e. L² density on the shell. Whether sup_n E_shell Q_n < ∞ holds per shell for θ ≤ θ_c is open, and E_H cannot see it.

**CORRECTION 2 (Z).** Z is "D has no multiple root in the shell, a.s." The CV law concerns double roots of D′, so "no atom of CV at 0" neither implies Z nor follows from CONJ Rep. Z is an independent hypothesis (INFERENCE: probability 0, codimension 2). The "one g-free statement" of §5 is two.

**CORRECTION 3 (margin).** "Measured margin of about 2" is withdrawn. The data are 2–3 levels at θ = ½ and s ≤ 2 (s = 2 only as an importance-sampling lower bound), with 215 → 6 events. The one persistent mechanism found, the offset-6 locks (wall §7.29), has an unmeasured loop weight. If it is A₂·κ, the deep part is a renewal-type condition A₂κ < 1 with margin O(1 − A₂), the same structure that fails at −1.

**CORRECTION 4 (Lemma H proof).** The written proof skips charged cosets that strictly contain deeper leaves. The reviewer's fix: descend through children that contain a root of D′, where φ′ − ℓ is nondecreasing. This finds a leaf with φ′_b − ℓ_b ≥ −1 in each charged coset, distinct leaves for distinct cosets, with C ≲ 4.5 instead of the data value 0.5. The lemma also needs the D′-tree to be finite, which holds a.s. when E[E_H] < ∞. The "300k + 200k pairs" data are 116 + 212 charged pairs.

**CORRECTION 5 (Theorem R).** The prefix renewal is not needed: Theorem A_r's f_r already counts only untied pairs. The reading "the whole ½ threshold sits in 1/(1 − A₂)" (wall §7.1) is wrong. The threshold enters through A₂ + f_r(B) < 1 in Theorem A_r and through the root certificate.

**CORRECTION 6 (root certificate).** The "11 last digits" constant is for shell 1. For shell s it is 5s + 6 digits, constant 1.83^{5s+6}/min V. The floor of §4 is the repo's own resolution-ladder threshold θ₁₈ = 0.5000029 (wall §5, e417). It was predictable, and I should have grepped it. The A₂ Perron mode comes from the adversarial carry on residue-tied states. The true untied tail collapses much faster.

**Restated claim (DRAFT).** Let θ ∈ {0.50001, 0.50005, 0.5001, 0.5002}, which are below θ_c = 0.500242, where no a.e. result exists and uniform-depth coset certificates provably fail. For each shell s:

  CONJ Rep(θ, s) + Z(θ, s) + Theorem A_r ⟹ a.e. g in the shell has an L² density (the Y_g law at θ).

The rows θ = 3/5, 0.51, 0.501 of §4 add nothing new. The reviewer found no circularity and no conflict with the −1 barrier: φ_r → ∞ lives on B_r(−1), which leaves every fixed shell, and the growth in s allowed by e366 is consistent. CONJ Rep is the same pinned obstacle as W_D and plausibly stronger than needed: E[E_H] ≈ 5.4 against Σ_r E X_r ≈ 6.5e−3.

**Decisive next test.** Measure the loop weight of the offset-6 lock. If one lock level costs A₂·κ with κ > 1 near ½, CONJ Rep fails close to ½ and the restated claim is vacuous there.

### 7.1 The decisive test: the offset-6 lock weight (e446, θ = ½, s = 1). VERIFIED, survives
- **Shape.** The observed survivor shape is Z = (−6, −5, −6), then frozen at −6 for t letters (b₁ = a₁ + 6, b₂ = a₂ − 1, b₃ = a₃ + 1, then b_i = a_i).
- **Data** (50k pairs per t). The deep weight is W_t = E[3^{d+1}; d ≥ 0].
  - W_t = 0.146, 0.259, 0.431, 0.441, 0.584, 0.620, 0.606, 0.687, 0.658 for t = 0..8.
  - Growth per lock letter: 1.77 and 1.67, then 1.02, 1.33, 1.06, 0.98, 1.13, 0.96.
  - The deepest depth stays ≤ 5, far below the cap of 12 levels, so the saturation is not truncation.
- **Wrong shapes.** The odd offset (−7, −6, −7, frozen) gives 0 deep events in 30k per t. Freezing from letter 2 instead gives 0 in 1e5 per t; none of the 37 real survivors has that shape.
- **Reading.** One lock letter costs Σp² = 1/3 at θ = ½ and multiplies the deep weight by ≈ 1 after two letters. So the lock channel converges at ≈ 1/3 per letter. It is not an A₂κ renewal at the edge, and CORRECTION 3's worry does not materialize for this channel. The margin claim is still not reinstated: this is one channel, at θ = ½, s = 1.
