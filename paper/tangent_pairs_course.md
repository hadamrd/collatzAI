# Unit-twisted self-similar measures on ℤ₃ and their degenerate points: a short course

*Lecture notes, 2027-01-01. Written as a self-contained course on one family of objects. Labels: "Proof" = proved here (paper level, short); "Known" = proved elsewhere in these notes (by averaging over the parameter, or formally checked); "Fact (numerical)" = computed, not proved; "Heuristic", "Conjecture", "Open" as stated. Nothing here is formally verified unless it says so.*

---

## Lecture 0. Notation

- ℤ₃ = the 3-adic integers, m = Haar probability measure on ℤ₃, v₃ = 3-adic valuation.
- **Letters.** a ∈ {1, 2, 3, …}, drawn i.i.d. with the geometric law P(a) = (1−θ)θ^{a−1}, θ ∈ (0, 1).
- **Words.** ω = (a₁, a₂, …), running sums S_i = a₁ + … + a_i, shift σω = (a₂, a₃, …).
- Two **independent** words are written ω = (a_i) and ω′ = (a′_i), with running sums S_i and S′_i.

---

## Lecture 1. The objects

**Definition 1.1.** For a unit h ∈ ℤ₃^× put

  Y_h(ω) = Σ_{i≥0} 3^i · h^{S_{i+1}} ∈ ℤ₃,

and let μ_h = μ_{θ,h} be its law, a probability measure on ℤ₃.

**Proposition 1.2 (self-similarity).** Y_h(ω) = h^{a₁}·(1 + 3·Y_h(σω)). Hence μ_h = Σ_a P(a)·(f_a)_*μ_h, where f_a(x) = h^a(1 + 3x). Every f_a is a similarity of ℤ₃ with ratio 1/3.

*Proof.* Factor h^{a₁} out of every term and shift the index. ∎

**Proposition 1.3 (finite determinacy).** Y_h mod 3ⁿ depends only on a₁, …, a_n and on h mod 3ⁿ.

*Proof.* The terms with i ≥ n are divisible by 3ⁿ. ∎

**Exercise 1.4.** Show that μ₁ = δ_{−1/2}.

---

## Lecture 2. Energy, and why everything is about pairs

**Definition 2.1.**

  Q_n(h) = 3ⁿ Σ_{x ∈ ℤ/3ⁿ} μ_h(x + 3ⁿℤ₃)² = 3ⁿ · P(Y_h(ω) ≡ Y_h(ω′) mod 3ⁿ).

The second equality holds because the collision probability of two independent samples equals Σ P(box)².

**Proposition 2.2.** 1 = Q₀ ≤ Q₁ ≤ Q₂ ≤ ….

*Proof.* A class mod 3ⁿ splits into 3 classes mod 3ⁿ⁺¹. By Cauchy–Schwarz, Σ(children)² ≥ (parent)²/3. ∎

**Theorem 2.3 (Known; standard martingale argument).** μ_h has a density in L²(m) if and only if sup_n Q_n(h) < ∞. In that case ‖dμ_h/dm‖₂² = lim Q_n(h).

**Moral.** Boundedness of Q_n is a statement about how often two independent words collide. The rest of the course is the geometry of colliding pairs.

---

## Lecture 3. The diagonal and the number ½

**Definition 3.1.** A(θ) = 3·Σ_a P(a)² = 3(1−θ)/(1+θ). Note that A = 1 exactly when θ = ½.

**Proposition 3.2 (tie decomposition).**

  Q_n = A·Q_{n−1} + U_n,

where U_n := 3ⁿ·P(a₁ ≠ a′₁ and Y ≡ Y′ mod 3ⁿ) ≥ 0.

*Proof.* If a₁ = a′₁ = a, then h^a(1+3T) ≡ h^a(1+3T′) mod 3ⁿ ⟺ T ≡ T′ mod 3ⁿ⁻¹, where T, T′ are the tails. Multiply by 3ⁿ and sum over a. ∎

**Corollary 3.3.**
- Q_n = Σ_{m≤n} A^{n−m} U_m, with U₀ := 1.
- (i) If θ < ½, then Q_n(h) ≥ Aⁿ → ∞ for **every** h: no L² density anywhere.
- (ii) If θ > ½ and sup_m U_m(h) = u < ∞, then sup_n Q_n(h) ≤ u/(1 − A).

**Remark 3.4.** Near ½ the margin is 1 − A ≈ (8/3)(θ − ½). Everything delicate lives in U_n, the pairs whose first letters differ ("untied pairs"), and they must be beaten by a margin that vanishes linearly at ½.

**Remark 3.5.** L² is the collision (Rényi-2) measure of evenness. The Shannon-entropy threshold of the same letter law, H(θ) = log 3, sits at θ ≈ 0.391, well below ½. The number ½ belongs to L², not to the measure.

---

## Lecture 4. Degenerate points: roots of unity

**Proposition 4.1.** Y_h ≡ h^{a₁} mod 3. For h ≡ 2 mod 3, a collision mod 3 forces a₁ ≡ a′₁ mod 2.

**Theorem 4.2 (the point h = −1).** Write ε_i = (−1)^{S_{i+1}}, so that Y_{−1} = Σ 3^i ε_i.
- (a) Y_{−1}(ω) ≡ Y_{−1}(ω′) mod 3ⁿ ⟺ ε_i = ε′_i for all i < n.
- (b) Q_n(−1) = (3ρ)ⁿ with ρ = (1+θ²)/(1+θ)².
- (c) 3ρ > 3/2 for every θ ∈ [0, 1). μ_{−1} is singular: it is carried by K = {Σ 3^i ε_i : ε_i = ±1}, which meets only 2ⁿ of the 3ⁿ classes mod 3ⁿ.

*Proof.*
- (a) The digit differences δ_i = ε_i − ε′_i lie in {0, ±2}. At the lowest i with δ_i ≠ 0, the sum Σ 3^i δ_i is ±2·3^i mod 3^{i+1}, which is ≠ 0.
- (b) (ε_i) is a Markov chain that flips exactly when a letter is even, with P(a odd) = 1/(1+θ). Two independent chains agree at each step with probability (1/(1+θ))² + (θ/(1+θ))² = ρ.
- (c) ρ decreases from 1 to ½ on [0, 1], so ρ > ½ and 3ρ > 3/2. ∎

**Corollary 4.3 (no uniform bound).** If h ≡ −1 mod 3^s, then Q_n(h) = (3ρ)ⁿ for every n ≤ s. Hence sup_h Q_n(h) ≥ (3/2)ⁿ for every θ. No argument that is uniform in h can prove boundedness, at any θ. *(Known; formally checked.)*

**Exercise 4.4 (general p).** Let p be an odd prime and ζ ∈ ℤ_p a root of unity of order d, with d | p − 1. Put q_r = P(a ≡ r mod d). Show that Q_n(ζ) = (p·Σ_r q_r²)ⁿ ≥ (p/d)ⁿ, so every root of unity is a degenerate parameter with a singular measure. (Hint: distinct roots of unity stay distinct mod p.) For p = 3 the roots of unity are h = ±1.

---

## Lecture 5. The resolved object near −1

Set h = −(1 + z). Then h ≡ 2 mod 3 ⟺ z ∈ 3ℤ₃.

**Definition 5.1.** Define b_ω(z) = Σ_i 3^i (−1)^{S_{i+1}} (1+z)^{S_{i+1}} ∈ ℤ₃[[z]]. Its coefficients are

  B_j(ω) = Σ_i 3^i (−1)^{S_{i+1}} C(S_{i+1}, j),

with C the binomial coefficient.

**Proposition 5.2.** For z ∈ 3ℤ₃, Y_{−(1+z)}(ω) = b_ω(z).

**Proposition 5.3 (self-similarity upstairs).** b_ω = (−1)^{a₁}(1+z)^{a₁}·(1 + 3b_{σω}). So ν := law(b_ω) is a self-similar measure on ℤ₃[[z]] for the maps F_a(β) = (−1)^a(1+z)^a(1 + 3β). Their linear parts are 3 times unipotent units of ℤ₃[[z]].

**Theorem 5.4 (the resolved measure has no overlaps).** b_ω ≡ b_{ω′} mod 3ⁿ (coefficientwise) ⟺ a_i = a′_i for all i ≤ n. Consequently 3ⁿ·P(b_ω ≡ b_{ω′} mod 3ⁿ) = Aⁿ exactly.

*Proof.* Mod 3, b_ω ≡ ±(1+z)^{a₁} in 𝔽₃[z], a polynomial of degree a₁ with leading coefficient ±1, so it determines a₁. Cancel the common factor and induct. ∎

**Corollary 5.5.** μ_{−(1+z)} = (ev_z)_*ν, where ev_z(β) = β(z). Upstairs there are no coincidences: the only collisions are exact ties, and the energy threshold is exactly ½. **Every** overlap of μ_h is created by evaluating at one point z. The objects of the next lectures, which we call *the tangent pairs at z*, are the pairs glued together by ev_z.

---

## Lecture 6. Vanishing order, and a weighted Prouhet–Tarry–Escott problem

**Definition 6.1.** Let w, w′ be finite words of equal length L, with equal total S_L = S′_L and distinct first letters. Their **difference polynomial** is

  D_{w,w′}(x) = Σ_{i<L} 3^i (x^{S_{i+1}} − x^{S′_{i+1}}) ∈ ℤ[x],

and their **order** is m(w, w′) = ord_{x=−1} D.

**Proposition 6.2.** D ≠ 0.

*Proof.* The smallest exponent min(a₁, a′₁) occurs exactly once. ∎

**Proposition 6.3 (dictionary).** The following are equivalent:
- ord_{−1} D ≥ k + 1;
- Σ_i 3^i (−1)^{S_{i+1}} C(S_{i+1}, j) = Σ_i 3^i (−1)^{S′_{i+1}} C(S′_{i+1}, j) for 0 ≤ j ≤ k;
- b_w ≡ b_{w′} mod z^{k+1}, exactly, in ℤ[z].

*Proof.* D(−(1+z)) = b_w(z) − b_{w′}(z). ∎

**Remark 6.4.** Compare with the classical Prouhet–Tarry–Escott problem. Two multisets {x_i}, {y_i} have Σ x_i^j = Σ y_i^j for all j ≤ k if and only if (x − 1)^{k+1} divides Σ x^{x_i} − Σ x^{y_i}. Ours differs in three ways:
- the root is −1 instead of 1;
- the terms carry 3-adic weights 3^i;
- the exponents are the running sums of two random walks, weighted by θ^{S_L + S′_L}.

**Proposition 6.5 (order 0 is parity).** ord ≥ 1 ⟺ the parity patterns (ε_i) and (ε′_i) agree.

**Proposition 6.6 (fewnomial bound).** A nonzero polynomial with m terms vanishes to order at most m − 1 at any point c ≠ 0.

*Proof.* Induct on m: divide by the lowest power of x and differentiate. This removes one term and lowers the order at c by exactly one. ∎

**Corollary 6.7.** For such a pair, ord_{−1} D ≤ 2L − 3, because the last two terms cancel. So order k + 1 needs length L ≥ (k+4)/2.

**Example 6.8.** Take w = (1, 5, 3) and w′ = (7, 1, 1), with running sums 1, 6, 9 and 7, 8, 9. Then D = x + 3x⁶ − x⁷ − 3x⁸. The moment sums for j = 0, 1, 2 are 0, 0, −18, so the order is exactly 2. Its weight at θ = ½ (Definition 7.1 below) is 3³·4⁻⁹ ≈ 1.0·10⁻⁴.

---

## Lecture 7. Closed excursions and a tower of thresholds

**Definition 7.1.** A **closed excursion of order k** is a pair (w, w′) as in Definition 6.1 with ord_{−1} D ≥ k + 1. It must also be irreducible: there is no t < L with S_t = S′_t at which the prefix pair already has order ≥ k + 1.
- Its weight is W = 3^L · Π_i P(a_i)P(a′_i).
- g_L^{(k)} is the total weight of those of length L, and G_k(θ) = Σ_L g_L^{(k)}, possibly +∞.

**Definition 7.2.** ν_k is the law of b mod z^{k+1}, a measure on ℤ₃^{k+1}. Its energy is E_n^{(k)} = 3ⁿ·P(b_ω ≡ b_{ω′} mod (3ⁿ, z^{k+1})). Its growth rate is λ_k = limsup (E_n^{(k)})^{1/n}.
- E^{(0)}_n = Q_n(−1) = (3ρ)ⁿ, by Theorem 4.2.
- E^{(∞)}_n = Aⁿ, by Theorem 5.4.

**Theorem 7.3 (renewal lower bound).** E_n^{(k)} ≥ c_n, where Σ_n c_n xⁿ = 1/(1 − Ax − Σ_L g_L^{(k)} x^L). In particular, if A(θ) + G_k(θ) > 1 then λ_k > 1.

*Proof.* Concatenate exact ties and closed excursions of order k up to total length n. Irreducibility makes the decomposition of a pair prefix unique, so distinct concatenations are disjoint events. Each concatenation gives b ≡ b′ mod (3ⁿ, z^{k+1}): every piece returns S = S′ and vanishes to order k + 1. The weights multiply because the pieces are independent. ∎

**Proposition 7.4.** λ₀ = 3ρ ≥ λ₁ ≥ λ₂ ≥ … ≥ A.

**Theorem 7.5.** If G_{k₀}(θ) < ∞ for some k₀, then G_k(θ) ↓ 0 as k → ∞. So for every such θ > ½ there is a k with A + G_k(θ) < 1.

*Proof.* Every excursion has finite order, by 6.2 and 6.6. Apply dominated convergence. ∎

**Definition 7.6.** θ^{(k)} is the largest θ with A(θ) + G_k(θ) ≥ 1. Picture:

  θ^{(0)} = 1 (order 0 is never subcritical) ≥ θ^{(1)} ≥ θ^{(2)} ≥ … → θ^{(∞)} = ½.

**Fact 7.7 (numerical; a computer-assisted proof exists for a closely related statistic).** The order-1 growth rate λ₁ crosses 1 between θ = 0.50024 and θ = 0.50025. If Problem 2 below holds at k = 1, then θ^{(1)} ≈ 0.500242 and G₁ ≈ 1 − A ≈ 6.5·10⁻⁴ there. A direct enumeration of G₁ at θ = 0.500242 (excursions of weight ≥ 10⁻¹⁰, 45 218 of them) gives 6.32·10⁻⁴, and extrapolating in the weight cut gives 6.42 to 6.46·10⁻⁴, against 1 − A = 6.45·10⁻⁴. That is consistent with Problem 2 at k = 1, but the extrapolation has no proven tail bound.

**Fact 7.8 (numerical).** G₂(½) = 2.2033·10⁻¹¹ (two independent enumerations, 18 298 excursions down to weight 10⁻²⁰), so θ^{(2)} = ½ + (1+θ)G₂/4 ≈ ½ + 8.26·10⁻¹². The lightest order-2 tangent pair is (7,13,1,1) vs (1,11,7,3), with D = x(x−1)(x+1)³R(x), R(−1) = 524, weight 81·2⁻⁴⁴.

**Fact 7.9 (numerical).** Using the core formula (every closed excursion is a core with exact cancellation, followed by a free equalizing step, up to a common shift of the first letters), G₃(½) = 3.75283·10⁻³⁵ and θ^{(3)} ≈ ½ + 1.41·10⁻³⁵. The dominant order-3 tangent pair has core (1,15,2,13,21,9) vs (19,3,32,1,7,1); its D has 12 terms and vanishes to order exactly 4 at −1. So log₁₀(θ^{(k)} − ½) ≈ −3.6, −11.1, −34.9 for k = 1, 2, 3.

**Moral.** ½ is not a threshold of any finite truncation. It is the limit of a descending tower of thresholds, one per order of contact at −1.

---

## Lecture 8. Shells: how a point sees the tower

**Definition 8.1.** The shell s is {h : v₃(h + 1) = s}, i.e. v₃(z) = s.

**Proposition 8.2.** If v₃(z) = s, then Y_h mod 3ⁿ is determined by the B_j mod 3^{n − js} for j ≤ ⌊(n−1)/s⌋. In particular, at depth n ≤ (k+1)s, μ_h mod 3ⁿ is an image of ν_k.

*Proof.* The term z^j B_j is divisible by 3^{js}. ∎

**Heuristic 8.3.**
- A point of shell s, looked at to depth (k+1)s, sees only contact orders ≤ k.
- An argument that controls a whole ball around −1 to a bounded depth sees finitely many orders. So it cannot work below the corresponding θ^{(k)}.
- Only an "almost every h" argument, in which the depth grows with the shell, can reach every θ > ½.
- This is consistent with a known fact: finite-depth ball certificates around −1 stop working near 0.50024 ≈ θ^{(1)}.

---

## Lecture 9. What is known (summary)

- θ < ½: no L² density for any h (Corollary 3.3).
- h = −1: singular for every θ. No bound uniform in h at any θ (Corollary 4.3).
- θ above about 0.504: L² density for m-a.e. h ≡ 2 mod 3, by averaging Q_n over h. Known; the a.e. statement is formally checked at θ = 3/5 and θ = 101/200, and at θ = 251/500 on the class h ≡ 2 mod 9 (the class is g ≡ 5 mod 9 for g = 1/h).
- At θ = 0.501 the same conclusion holds on all of h ≡ 2 mod 3, by a computer-assisted certificate. It is not formally checked.

---

## Open problems

1. **(Main)** For θ > ½, is sup_n Q_n(h) < ∞ for m-a.e. h ≡ 2 mod 3?
2. Is θ^{(k)} the true threshold of λ_k? That is, do the open (unfinished) excursions never dominate?
3. Compute θ^{(2)} and θ^{(3)}. How fast does θ^{(k)} → ½? *(Guess: super-exponentially, since high contact needs many terms and large exponents.)*
4. **Extremal weighted PTE.** What is the least total S_L of a closed excursion of order k? Prove lower bounds of PTE type.
5. **Tower-of-shells conjecture.** If A + G_k(θ) < 1 (with control of the open excursions), then for m-a.e. h in shell s, Q_n(h) stays bounded, and the needed depth is at most (k+1)s + C(θ).
6. **Restricted projections over ℤ₃.** ν is a non-overlapping self-similar measure on ℤ₃[[z]], and μ_h is its evaluation at a point. Prove an "a.e. evaluation is L²" theorem from a finite projected energy. Real analogues exist for projections along nondegenerate curves; their transfer is to be checked.
7. **The critical line θ = ½.** For a.e. h, does Q_n(h) grow linearly in n? (Numerically the increments look constant, ≈ 0.47.)
8. **Other degenerate points.** Some algebraic h carry exact overlaps (e.g. roots of x² + x + 3 and x³ + x² + 3 in ℤ₃) and have exponentially growing Q_n at θ = ½. Is the set where Q_n(h) grows exponentially of dimension 0? Is it explained by roots of unity and such algebraic points?
9. Redo the whole course over ℤ_p, where the degenerate points are the (p−1)-th roots of unity (Exercise 4.4).
