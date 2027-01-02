# Unit-twisted self-similar measures on ℤ₃ and their degenerate points: a short course

*Lecture notes, 2027-01-01. Written as a self-contained course on one family of objects. Labels: "Proof" = proved here (paper level, short); "Known" = proved elsewhere in these notes (by averaging over the parameter, or formally checked); "Fact (numerical)" = computed, not proved; "Heuristic", "Conjecture", "Open" as stated. Nothing here is formally verified unless it says so.*

---

## How to read this course

Three chapters. **Chapter I** builds the setting from scratch: random words, boxes, collisions, the number ½, the bad point −1 and the tangent pairs that live near it. **Chapter II** asks how long a tangent pair has to be. **Chapter III** visits a different kind of bad point, E1, where pairs collide exactly.

Harder lectures open with a **Before you start** box: that is the intuition, the rest is bookkeeping. Proofs can be skipped on a first reading. After a hard result there is often an **In plain words** box. **Try it by hand** items are short computations: do at least one per lecture with a pencil. (The HTML version, `tangent_pairs_course.html`, has the same text with figures; its Chapter I numbering is shorter than the one here.)

---

## Lecture 0. Notation

- ℤ₃ = the 3-adic integers, m = Haar probability measure on ℤ₃, v₃ = 3-adic valuation.
- **Letters.** a ∈ {1, 2, 3, …}, drawn i.i.d. with the geometric law P(a) = (1−θ)θ^{a−1}, θ ∈ (0, 1).
- **Words.** ω = (a₁, a₂, …), running sums S_i = a₁ + … + a_i, shift σω = (a₂, a₃, …).
- Two **independent** words are written ω = (a_i) and ω′ = (a′_i), with running sums S_i and S′_i.

---

## Lecture 1. The objects

> **Before you start.** The 3-adic integers ℤ₃: write numbers in base 3 with digits going on forever to the *left*. "Mod 3ⁿ" means "the last n digits", and two 3-adic numbers are close when they share many last digits, so 3ⁿ is tiny. Fractions with no 3 in the denominator fit in: 1 + 3 + 9 + … = …1111₃ behaves like 1/(1 − 3) = −½, so ½ = …1112₃ (check: 112₃ = 14 and 2·14 = 28 ≡ 1 mod 27). A unit is a number whose last digit is not 0. The picture to keep: a nest of boxes, 3 mod 3, each splitting into 3 mod 9, and so on; each word throws one ball down this tree.

**Definition 1.1.** For a unit h ∈ ℤ₃^× put

  Y_h(ω) = Σ_{i≥0} 3^i · h^{S_{i+1}} ∈ ℤ₃,

and let μ_h = μ_{θ,h} be its law, a probability measure on ℤ₃.

**Proposition 1.2 (self-similarity).** Y_h(ω) = h^{a₁}·(1 + 3·Y_h(σω)). Hence μ_h = Σ_a P(a)·(f_a)_*μ_h, where f_a(x) = h^a(1 + 3x). Every f_a is a similarity of ℤ₃ with ratio 1/3.

*Proof.* Factor h^{a₁} out of every term and shift the index. ∎

**Proposition 1.3 (finite determinacy).** Y_h mod 3ⁿ depends only on a₁, …, a_n and on h mod 3ⁿ.

*Proof.* The terms with i ≥ n are divisible by 3ⁿ. ∎

> **Try it by hand.** At h = ½ ≡ 5 mod 9 only two letters matter: Y ≡ h^{S₁} + 3h^{S₂}. Words starting (1, 2): 5 + 3·125 = 380 ≡ 2. Words starting (3, 1): 125 + 3·625 = 2000 ≡ 2. Same box mod 9; the third letters decide whether they stay together mod 27. That is a collision.

**Exercise 1.4.** Show that μ₁ = δ_{−1/2}.

---

## Lecture 2. Energy, and why everything is about pairs

> **Before you start.** Roll a fair die twice: the rolls agree with probability 6·(1/6)² = 1/6. Load it so six comes up half the time and the chance rises to (1/2)² + 5·(1/10)² = 0.3. Multiply by the number of faces: the fair die scores 1, the loaded one 1.8. "How often do two independent throws agree, times the number of boxes" measures unevenness, and it is the whole lecture.

**Definition 2.1.**

  Q_n(h) = 3ⁿ Σ_{x ∈ ℤ/3ⁿ} μ_h(x + 3ⁿℤ₃)² = 3ⁿ · P(Y_h(ω) ≡ Y_h(ω′) mod 3ⁿ).

The second equality holds because the collision probability of two independent samples equals Σ P(box)².

**Proposition 2.2.** 1 = Q₀ ≤ Q₁ ≤ Q₂ ≤ ….

*Proof.* A class mod 3ⁿ splits into 3 classes mod 3ⁿ⁺¹. By Cauchy–Schwarz, Σ(children)² ≥ (parent)²/3. ∎

**Theorem 2.3 (Known; standard martingale argument).** μ_h has a density in L²(m) if and only if sup_n Q_n(h) < ∞. In that case ‖dμ_h/dm‖₂² = lim Q_n(h).

**Moral.** Boundedness of Q_n is a statement about how often two independent words collide. The rest of the course is the geometry of colliding pairs.

---

> **In plain words.** Haar measure is the fair share, 3^{−n} per box. An L² density means the zoomed-in histogram does not grow taller and taller spikes; bounded Q_n says exactly that, in the squared sense.

> **Try it by hand.** For h ≡ 2 mod 3, Y ≡ (−1)^{a₁} mod 3: odd first letter → box 2, even → box 1, box 0 never used. P(a₁ odd) = 1/(1 + θ), so at θ = ½, Q₁ = 3(4/9 + 1/9) = 5/3.

## Lecture 3. The diagonal and the number ½

> **Before you start.** Two words can collide for two reasons. Either they start with the same letter, and by self-similarity they play the same game one level down, or they start differently and collide anyway. The first kind is completely predictable and this lecture computes its cost exactly. The second kind is where everything hard lives.

**Definition 3.1.** A(θ) = 3·Σ_a P(a)² = 3(1−θ)/(1+θ). Note that A = 1 exactly when θ = ½.

**Proposition 3.2 (tie decomposition).**

  Q_n = A·Q_{n−1} + U_n,

where U_n := 3ⁿ·P(a₁ ≠ a′₁ and Y ≡ Y′ mod 3ⁿ) ≥ 0.

*Proof.* If a₁ = a′₁ = a, then h^a(1+3T) ≡ h^a(1+3T′) mod 3ⁿ ⟺ T ≡ T′ mod 3ⁿ⁻¹, where T, T′ are the tails. Multiply by 3ⁿ and sum over a. ∎

> **In plain words.** Q_n is an account renewed each level. Ties pay back the fraction A of the last balance: more than 100% below ½, so it explodes whatever else happens; a bit less than 100% above ½, and the question is whether untied pairs refill the thin gap 1 − A at every level. Check A by hand: Σ P(a)² = (1 − θ)²/(1 − θ²) = (1 − θ)/(1 + θ), which is ¼ + 1/16 + … = ⅓ at θ = ½.

**Corollary 3.3.**
- Q_n = Σ_{m≤n} A^{n−m} U_m, with U₀ := 1.
- (i) If θ < ½, then Q_n(h) ≥ Aⁿ → ∞ for **every** h: no L² density anywhere.
- (ii) If θ > ½ and sup_m U_m(h) = u < ∞, then sup_n Q_n(h) ≤ u/(1 − A).

**Remark 3.4.** Near ½ the margin is 1 − A ≈ (8/3)(θ − ½). Everything delicate lives in U_n, the pairs whose first letters differ ("untied pairs"), and they must be beaten by a margin that vanishes linearly at ½.

**Remark 3.5.** L² is the collision (Rényi-2) measure of evenness. The Shannon-entropy threshold of the same letter law, H(θ) = log 3, sits at θ ≈ 0.391, well below ½. The number ½ belongs to L², not to the measure.

---

## Lecture 4. Degenerate points: roots of unity

> **Before you start.** Ties are harmless above ½. Can anything else pile the balls up? The extreme case: at h = −1, h^S is ±1 and nothing else, so Y forgets almost everything about the word and many words share few boxes.

**Proposition 4.1.** Y_h ≡ h^{a₁} mod 3. For h ≡ 2 mod 3, a collision mod 3 forces a₁ ≡ a′₁ mod 2.

**Theorem 4.2 (the point h = −1).** Write ε_i = (−1)^{S_{i+1}}, so that Y_{−1} = Σ 3^i ε_i.
- (a) Y_{−1}(ω) ≡ Y_{−1}(ω′) mod 3ⁿ ⟺ ε_i = ε′_i for all i < n.
- (b) Q_n(−1) = (3ρ)ⁿ with ρ = (1+θ²)/(1+θ)².
- (c) 3ρ > 3/2 for every θ ∈ [0, 1). μ_{−1} is singular: it is carried by K = {Σ 3^i ε_i : ε_i = ±1}, which meets only 2ⁿ of the 3ⁿ classes mod 3ⁿ.

*Proof.*
- (a) The digit differences δ_i = ε_i − ε′_i lie in {0, ±2}. At the lowest i with δ_i ≠ 0, the sum Σ 3^i δ_i is ±2·3^i mod 3^{i+1}, which is ≠ 0.
- (b) (ε_i) is a Markov chain that flips exactly when a letter is even, with P(a odd) = 1/(1+θ). Two independent chains agree at each step with probability (1/(1+θ))² + (θ/(1+θ))² = ρ.
- (c) ρ decreases from 1 to ½ on [0, 1], so ρ > ½ and 3ρ > 3/2. ∎

> **Try it by hand.** Mod 9 at h = −1, Y ≡ ε₀ + 3ε₁ ∈ {4, 2, −2, −4}, i.e. boxes 4, 2, 7, 5: four of nine. The words (1, 2) and (3, 4) have running sums 1, 3 and 3, 7, all odd, so both land in box 5 with no letter in common.

**Corollary 4.3 (no uniform bound).** If h ≡ −1 mod 3^s, then Q_n(h) = (3ρ)ⁿ for every n ≤ s. Hence sup_h Q_n(h) ≥ (3/2)ⁿ for every θ. No argument that is uniform in h can prove boundedness, at any θ. *(Known; formally checked.)*

> **In plain words.** A point agreeing with −1 in its last s digits cannot tell it is not −1 until level s, so arbitrarily close to any point there are points that look collapsed as long as you like. No bound holds for all h at once; the main question (open problem 1) is about almost every h.

**Exercise 4.4 (general p).** Let p be an odd prime and ζ ∈ ℤ_p a root of unity of order d, with d | p − 1. Put q_r = P(a ≡ r mod d). Show that Q_n(ζ) = (p·Σ_r q_r²)ⁿ ≥ (p/d)ⁿ, so every root of unity is a degenerate parameter with a singular measure. (Hint: distinct roots of unity stay distinct mod p.) For p = 3 the roots of unity are h = ±1.

---

## Lecture 5. The resolved object near −1

> **Before you start.** This is where the course turns. Stop plugging in a number for h and keep it as a variable. Think of a photograph of a sculpture: two points far apart in space can land on the same pixel. The power series b_ω are the sculpture, the 3-adic numbers are the photo, and every collision we fight is two points of the sculpture landing on one pixel.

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

> **Before you start.** Which pairs does the shadow glue near −1? Each pair has an honest polynomial, the difference D, and the question is how flatly its graph touches zero at x = −1: crossing is order 1, touching like a parabola is order 2, flatter is order 3. The flatter the touch, the longer the two words stay glued as h moves away from −1.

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

> **Before you start.** A bookkeeping lecture, and the bookkeeping is compound interest. Each tie costs a factor A; each excursion that comes back glued earns its weight. If the total per round exceeds 1, collisions pile up forever. Demanding more contact removes excursions from the budget, and each level of demand has its own break-even point: a rung of a ladder.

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

**Fact 7.8 (numerical).** G₂(½) = 2.2033·10⁻¹¹ (two independent enumerations, 18 298 excursions down to weight 10⁻²⁰), so θ^{(2)} = ½ + (1+θ)G₂/4 ≈ ½ + 8.26·10⁻¹². The lightest order-2 tangent pair is (7,13,1,1) vs (1,11,7,3), with D = x(x−1)(x+1)³R(x), R(−1) = 524, weight 81·2⁻⁴⁴. **CORRECTION (2027-01-01, Chapter II review):** R(−1) = 262 (exact factorization); 524 = |2R(−1)| is the first nonzero moment T_3.

**Fact 7.9 (numerical).** Using the core formula (every closed excursion is a core with exact cancellation, followed by a free equalizing step, up to a common shift of the first letters), G₃(½) = 3.75283·10⁻³⁵ and θ^{(3)} ≈ ½ + 1.41·10⁻³⁵. The dominant order-3 tangent pair has core (1,15,2,13,21,9) vs (19,3,32,1,7,1); its D has 12 terms and vanishes to order exactly 4 at −1. So log₁₀(θ^{(k)} − ½) ≈ −3.6, −11.1, −34.9 for k = 1, 2, 3.

**Moral.** ½ is not a threshold of any finite truncation. It is the limit of a descending tower of thresholds, one per order of contact at −1.

---

## Lecture 8. Shells: how a point sees the tower

> **Before you start.** Switch viewpoint: look from one point h near −1. How close it is to −1 decides how many rungs it can see, and when.

**Definition 8.1.** The shell s is {h : v₃(h + 1) = s}, i.e. v₃(z) = s.

**Proposition 8.2.** If v₃(z) = s, then Y_h mod 3ⁿ is determined by the B_j mod 3^{n − js} for j ≤ ⌊(n−1)/s⌋. In particular, at depth n ≤ (k+1)s, μ_h mod 3ⁿ is an image of ν_k.

*Proof.* The term z^j B_j is divisible by 3^{js}. ∎

**Heuristic 8.3.**
- A point of shell s, looked at to depth (k+1)s, sees only contact orders ≤ k.
- An argument that controls a whole ball around −1 to a bounded depth sees finitely many orders. So it cannot work below the corresponding θ^{(k)}.
- Only an "almost every h" argument, in which the depth grows with the shell, can reach every θ > ½.
- This is consistent with a known fact: finite-depth ball certificates around −1 stop working near 0.50024 ≈ θ^{(1)}.

---

> **What to take away from Chapter I.** Q_n counts collisions of two random words, and a density exists exactly when Q_n stays bounded. Ties cost A(θ), and A = 1 exactly at θ = ½, so everything else must fit in the margin 1 − A. At −1 everything collapses; near −1 pairs are glued with a contact order, and demanding contact order k + 1 gives a rung θ^{(k)} of a ladder coming down to ½. Why the rungs come down so fast is Chapter II's question.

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
8. **Other degenerate points.** Some algebraic h carry exact overlaps (e.g. roots of x² + x + 3 and x³ + x² + 3 in ℤ₃; **CORRECTION:** these are the values of g = 1/h, see the top of Chapter II) and have exponentially growing Q_n at θ = ½. Is the set where Q_n(h) grows exponentially of dimension 0? Is it explained by roots of unity and such algebraic points?
9. Redo the whole course over ℤ_p, where the degenerate points are the (p−1)-th roots of unity (Exercise 4.4).

---
---

# Chapter II. How long must a tangent pair be?

*Lecture notes, 2027-01-01 (split into Chapters II and III the same day; Chapter III was first written as "Part B" of Chapter II, with lectures II.7 to II.10). Chapter I asked two questions it could not answer: why are deep tangencies so rare (the rungs θ^{(k)} rush to ½, open problems 3 and 4), and what happens at algebraic points where pairs of words collide exactly (open problem 8)? Chapter II attacks the first through the **span** of a tangent pair. Chapter III studies the simplest exact-collision point, E1. Same labels as Chapter I, plus **Formally checked (Lean)**: a Lean 4 theorem with standard axioms only, replayed by leanchecker. Sources: `tangent_span_theory.md` (Part A), `e1_theory.md` §1, §6, §9 and `e1_renewal_lean_plan.md` (Part B).*

**CORRECTION (Chapter I, open problem 8).** The polynomials x² + x + 3 and x³ + x² + 3 there are satisfied by g = 1/h, not by h. In Chapter I's notation the points are h = 1/E1 (a root of 3x² + x + 1) and h = 1/D2. The point h = −1 is unaffected, since it is its own inverse.

---

> **Before you start.** The rungs come down as 0.5002, ½ + 10^{−11}, ½ + 10^{−35}: the exponents triple. This chapter argues that this is a question about *length*: deep tangent pairs must be long, and long words are rare. We forget probability and ask how short a pair can be and still kiss zero to order k. We will not answer it (nobody can yet), but we prove two honest lower bounds, one with the ordinary ruler and one with the 3-adic ruler, and see exactly why each gets stuck. What you need: binomial coefficients, divisibility by 3, cos. The picture to keep in mind: a seesaw with weights 1, 3, 9, 27, … hanging on it, pushing up or down. A tangent pair is a seesaw that balances in a very strong sense, and every argument below says "it cannot balance unless it is long".

### Lecture II.1. The problem, done by hand

**Why spans.** Take Chapter I's pair (1, 5, 3) | (7, 1, 1): 3 letters each, total 9. At θ = ½ a letter a has probability 2^{−a}, so the pair has probability 4^{−9} and weight 3³·4^{−9} = 27/262144 ≈ 1.0·10^{−4}. In general a closed pair of length L and total T weighs 3^L·4^{−T}: each unit of length costs a factor 4. The three known rungs come from pairs of totals about 9, 22 and 64, and indeed (Chapter I, Facts 7.7 to 7.9 and open problem 3)

  θ^{(k)} − ½ ≈ (3/8)·G_k(½), with G_1 ≈ 6.4·10^{−4} (at θ ≈ 0.500242, conditional on Problem 2), G_2 ≈ 2.2·10^{−11}, G_3 ≈ 3.75·10^{−35}.

The factor 3/8 is 1/A′(½) up to sign: 1 − A(θ) ≈ (8/3)(θ − ½). So the ladder is governed by one integer per rung, the least total of an order-k pair (Heuristic: it ignores how many pairs share the least total and how fast the rest of G_k decays). "Why do the exponents triple?" becomes "why does the least total roughly triple?"

**Definition II.1.1 (tangent pair in base q).** Fix an integer q ≥ 2 (ours is q = 3). A tangent pair of order k is two increasing sequences of positive integers x_0 < … < x_t and y_0 < … < y_t (partial sums of two words of the same length t+1) with x_0 ≠ y_0, x_t ≠ y_t, and

  (T_j)  Σ_{i≤t} q^i ((−1)^{x_i} C(x_i, j) − (−1)^{y_i} C(y_i, j)) = 0  for 0 ≤ j ≤ k.

The **span** is N = max(x_t, y_t). M_q(k) is the least span.

This is Chapter I's closed excursion of order k with its free equalizing last letter removed. By Proposition 6.3 of Chapter I, (T_0) to (T_k) say (x+1)^{k+1} divides D(x), i.e. contact order k+1 at −1. The conditions x_0 ≠ y_0 (the pair is not a tie) and x_t ≠ y_t (the last level is really used) are normalizations.

**Try it by hand.** (1, 5) | (7, 1): sums x = (1, 6), y = (7, 8), base 3, one row per level:

| level i | weight | x, y | j = 0 | j = 1 | j = 2 |
|---|---|---|---|---|---|
| 0 | 1 | 1, 7 | −1 − (−1) = 0 | −1 + 7 = 6 | 0 + 21 = 21 |
| 1 | 3 | 6, 8 | 3(1 − 1) = 0 | 3(6 − 8) = −6 | 3(15 − 28) = −39 |
| total T_j | | | 0 | 0 | −18 |

So it is a tangent pair of order exactly 1, span 8. The j = 0 column vanishes row by row because x_i, y_i have the same parity; the next lemma says this always happens.

**Lemma II.1.2 (parity coupling). Proof.** (T_0) forces x_i ≡ y_i mod 2 at every level.
*Proof.* T_0 = Σ q^i c_i with c_i ∈ {0, ±2}. If some c_i ≠ 0, let s be the top one. Then |T_0| ≥ 2q^s − 2(q^s − 1)/(q − 1) > 0. ∎

> **In plain words.** With coins worth 1, 3, 9, 27 you cannot pay for a 27 using at most one of each smaller coin, even doubled: the top coin always wins. This "top coin wins" trick is one of the two engines of the chapter.

**The seesaw picture.** Put a weight q^i at each x_i, pushing down or up according to (−1)^{x_i}, and the opposite weight at y_i. T_0 = 0 says the total weight is zero, T_1 = 0 says the torque is zero (C(x, 1) = x is the lever arm), T_2 = 0 the next moment, and so on.

Write ε_i = (−1)^{x_i} = (−1)^{y_i} and δ_i = x_i − y_i ∈ 2ℤ. The binomials C(x, j), j ≤ k, are a basis of polynomials of degree ≤ k, so the conditions say exactly:

**Reformulation II.1.3.** The signed measure ν = Σ_i q^i ε_i (𝟙_{x_i} − 𝟙_{y_i}) on ℤ annihilates every polynomial of degree ≤ k.

This is a Prouhet–Tarry–Escott problem with a twist: each point carries the weight q^i of its rank i, on both sides.

**Fact II.1.4 (numerical; exhaustive searches).** M_3(1) = 8, M_3(2) = 21, M_3(3) = 63, and M_3(4) ≥ 141 among words of length ≤ 40 (not certified beyond that length). **Update 2027-01-02: M_3(4) = 149** (exhaustive over all lengths, two independent searches, VERIFIED; upper bound LEAN, `TangentM34.M34_le`). The minimal pair is x = (1,16,c,26,29,39,64,82,105,145,147), y = (19,22,c,32,67,87,96,102,125,135,149), where the tie level c ∈ {23,24,25} is free; δ_0 = −18 (Theorem F sharp), δ_t = −2. M_3(3) = 63 is now exhaustive in span too. Minimal pairs:
- k = 1: (1, 5) | (7, 1), partial sums {1, 6} | {7, 8}; T_2 = −18.
- k = 2: (1, 11, 7) | (7, 13, 1), sums {1, 12, 19} | {7, 20, 21}; T_3 = 524.
- k = 3: (1, 15, 2, 13, 21, 9) | (19, 3, 32, 1, 7, 1), span 63; T_4 = 206712.
(The first nonzero T_{k+1} was recomputed exactly for this chapter.) Ratios 21/8 ≈ 2.6 and 63/21 = 3.

### Lecture II.2. Two rulers

> **Before you start.** You know one way to measure a number: its distance from 0. The second way: count how many times 3 divides it; the more factors of 3, the *smaller* it is. So 81 is tiny, 1 and 2 are as big as it gets. This is the 3-adic size |x|_3 = 3^{−v_3(x)}, the ruler that "mod 3, mod 9, mod 27" has used all along. The two rulers disagree about which level of the seesaw is heavy, and each disagreement gives a theorem.

Fix a polynomial P of degree ≤ k and put d_i(P) = ε_i (P(x_i) − P(y_i)). Reformulation II.1.3 says

  Σ_{i≤t} q^i d_i(P) = 0.   (★)

A sum of weighted terms can vanish only if no term outweighs the rest. There are two ways to measure weight, and each makes a different level dominant.
- **At ∞ the top level dominates:** q^t > Σ_{i<t} q^i = (q^t − 1)/(q − 1).
- **At p (q = p prime) the bottom level dominates:** q^0 = 1 is the only p-adic unit among the weights; every other weight is divisible by p.

**Domination lemma II.2.1. Proof.** If Σ_i w_i d_i = 0 and the levels split into a set I and the rest, then |Σ_{i∈I} w_i d_i|_v ≤ Σ_{i∉I} |w_i|_v |d_i|_v at the real place, and the same with max at a p-adic place. ∎

That is the triangle inequality. The content is in choosing P: at each place we want a polynomial that is small on all the points but jumps at the dominant level. That is a classical extremal problem at each place.

> **The strategy for the rest of the chapter.** Find a test polynomial that is small on every point but jumps at the heavy level. Then the heavy level cannot be balanced, and the pair cannot exist.

### Lecture II.3. Chebyshev at the top

> **Before you start.** T_k is defined by T_k(cos x) = cos(kx): T_1 = u, T_2 = 2u² − 1, T_3 = 4u³ − 3u. On [−1, 1] it wiggles between −1 and 1, and its last wiggle climbs from 0 to 1 over a stretch of length only about 1.2/k². Stretch it over all the points of the pair: it is at most 1 everywhere but jumps by a lot between the last two points, if they are close. That is the whole proof.

**Theorem II.3.1 (Theorem C). Proof.** Let φ_q = arccos(1 − 2/(q − 1)), so φ_3 = π/2. Every tangent pair of order k ≥ 1 in base q has

  N > 1 + 2|δ_t| / (1 − cos(φ_q/k)),  hence  M_q(k) > 1 + 4/(1 − cos(φ_q/k)).

For q = 3 this is M_3(k) > 1 + 4/(1 − cos(π/2k)) ~ (32/π²)k² ≈ 3.24k².

> **Prior art (SOURCED, literature check 2027-01-02).** The *order* of this bound is not new. Theorem C uses the duality-plus-Chebyshev method of Borwein–Erdélyi–Kós and Erdélyi: a signed measure kills all polynomials of degree ≤ k, and a shifted Chebyshev polynomial is the test function. T. Erdélyi, *Coppersmith–Rivlin type inequalities and the order of vanishing of polynomials at 1*, Acta Arith. 172 (2016) 271–284, arXiv:1406.2560, Lemmas 3.5, 3.6, 3.10, applied to D(−z) reversed, give M_q(k) ≥ 1 + (q − 1)k² (INFERENCE: the derivation was checked by hand, not in Lean). What Theorem C adds is the constant (3.24k² instead of 2k² at q = 3, and 2(q − 1)k² for large q, matching the Markov ceiling). It gets that by evaluating T_k at the interior point N − |δ_t|, using the fact that the top level is a dipole. Also cite: P. Borwein, T. Erdélyi, G. Kós, *Littlewood-type problems on [0,1]*, Proc. LMS 79 (1999) 22–46; Coppersmith–Rivlin, SIAM J. Math. Anal. 23 (1992) 970–983; Erdélyi's 2019 survey on multiplicities of zeros of constrained polynomials. For Theorem F's flavour: D. W. Boyd, Math. Comp. 66 (1997) 1697–1703 (2-adic divisibility of the length of ±1 polynomials vanishing to high order at 1; lemma numbers to verify against the original). No prior art was found for M_q(1) = 2q + 2, for M_q(2) ~ 2q^{3/2}, or for the rank-weighted PTE framing (the search was not exhaustive).
*Proof.* Say x_t = N and y_t = N − |δ_t|. Put c = cos(φ_q/k) and A = N − 2|δ_t|/(1 − c), and suppose A ≤ 1. Let P(x) = T_k(−1 + 2(x − A)/(N − A)), where T_k is the Chebyshev polynomial. Then |P| ≤ 1 on [A, N], which contains every point. P(N) = T_k(1) = 1. The point N − |δ_t| maps to c, and T_k(cos(φ_q/k)) = cos φ_q = 1 − 2/(q − 1). So the top level has |d_t| = 2/(q − 1), and (★) gives
  q^t · 2/(q − 1) ≤ Σ_{i<t} q^i · 2 = 2(q^t − 1)/(q − 1),
which is false. So A > 1, which is the claim; then use |δ_t| ≥ 2 (Lemma II.1.2). ∎

> **In plain words.** If the pair were short, the stretched Chebyshev polynomial would fit over all of it, and its steep last wiggle would kick the top level harder than all the other levels can push back. The shortness is measured against k², because that is how steep the last wiggle is.

**Corollary II.3.2 (the last gap is tiny). Proof.** |δ_t| < (N − 1)(1 − cos(φ_q/k))/2 < π²(N − 1)/(16k²) for q = 3. ∎ A deep tangent pair must end with its two last partial sums almost touching, relative to the span.

For q = 3 and k = 1 to 5 the theorem gives M_3(k) ≥ 6, 15, 31, 54, 83, against the true 8, 21, 63, ≥ 141.

**Proposition II.3.3 (Markov ceiling). Proof.** If |P| ≤ 1 on [1, N] and deg P ≤ k, Markov's inequality |P′| ≤ 2k²/(N − 1) gives |P(x_t) − P(y_t)| ≤ 2k²|δ_t|/(N − 1). The contradiction needs 2/(q − 1) at the top. So no argument of this shape (one polynomial, top level against the rest, at ∞) proves more than N > 1 + (q − 1)k²|δ_t| (exactly: times q^t/(q^t − 1), since the contradiction needs |d_t| > 2(1 − q^{−t})/(q − 1)). ∎ At q = 3 Theorem C is within a factor 32/π² ÷ 4 ≈ 0.81 of the ceiling.

> **CORRECTION (2027-01-02, paper/drafts_parity_bound.md §1, fresh review HOLDS WITH CAVEATS).** Proposition II.3.3 holds only for test polynomials bounded on all of [1, N]. Every point below the top level lies in [1, N − 1] (letters ≥ 1), so P only needs to be bounded there, and "no argument of this shape" was too strong. **Theorem C⁺ (LEAN: `TangentCPlus.M3_cplus`, `cplus_q`; statement audit HOLDS).** Every tangent pair in base q ≥ 3 has N > 2 + 2(q − 1)k²; in base 3, **M_3(k) ≥ 4k² + 3** (7, 19, 39, 67, 103 for k = 1..5).
> - Proof, case |δ_t| = 2: test with P(x) = T_k(1 + 2(x − (N − 1))/(N − 2)), which is bounded by 1 on [1, N − 1]. Then T_k(1 + s) − T_k(1 − s) ≥ 2T_k′(1)s = 4k²/(N − 2) (every derivative of T_k at 1 is ≥ 0), against a lower-level budget < 2/(q − 1).
> - Proof, case |δ_t| ≥ 4: Theorem C.
>
> This beats the old ceiling by one. The leading constant 2(q − 1)k² stands; the additive constant is 2 + O(1) (INFERENCE). At q = 3 and k = 2..5 the enlarged one-polynomial class stops exactly at 4k² + 3 (exact LP certificates). The method is the standard Borwein–Erdélyi–Kós device of evaluating a stretched T_k just outside its interval, so novelty is low. (B∞) below is corrected accordingly.

> **In plain words.** Polynomials cannot be steep enough: any top-level argument of this kind tops out at k², and the truth looks exponential.

**Remark (Heuristic, from numerics).** Allow real letters ≥ 1, keep (T_0..T_k) and |δ_t| ≥ 2, but forget integrality and level-wise parity. Numerical feasible points then have spans 7.5, 19.6, 39.6, 69.2, 109.8 for k = 1..5, about 4.4k². Every argument that only uses "ν kills polynomials, letters ≥ 1, last gap ≥ 2" is capped by these numbers. The real truth, 8, 21, 63, ≥ 141, already leaves them behind at k = 3.

### Lecture II.4. Lucas at the bottom

> **Before you start.** Lucas's theorem: C(a, 3^i) mod 3 is the i-th base-3 digit of a. Check: 7 = 21₃ has second digit 2, and C(7, 3) = 35 ≡ 2 mod 3. So a binomial is a little machine that reads one base-3 digit, and the binomials are to the 3-adic ruler what Chebyshev is to the ordinary one.

Now the p-adic place. The analogue of "|P| ≤ 1 on [1, N]" is "|P(x)|_p ≤ 1 for all x ∈ ℤ_p". **Known (literature; Pólya, Mahler):** the polynomials of degree ≤ k with this property are exactly the ℤ_p-combinations of C(x, 0), …, C(x, k). So binomials play at p the part that Chebyshev polynomials play at ∞.

**Theorem II.4.1 (Theorem F, first-gap lemma). Proof.** Let s = ⌈log_p(k+1)⌉. Every tangent pair in base p has δ_0 ≡ 0 mod lcm(2, p^s).

> **Update 2027-01-02 (LEAN, audit HOLDS).** `TangentLucas.thmF` (this theorem), `thmF_sharp` and `Mq1` (Proposition II.4.2, M_q(1) = 2q + 2 for every q ≥ 2). **CORRECTION (sharpness):** for k ≥ 1 the bound improves to lcm(2p, p^s), since order 1 already forces 2q | δ_0. This changes only p = 2, k = 1: the theorem as stated gives 2, the truth is 4 (all 9790 base-2 order-1 pairs with entries ≤ 18 have 4 | δ_0, and the witness (1, 4) | (5, 6) has δ_0 = −4).
*Proof.* Use the bottom domination. For every integer-valued P of degree ≤ k, the levels i ≥ 1 of (★) are divisible by p, so d_0(P) ≡ 0 mod p. Take P = C(x, p^i) for p^i ≤ k, i.e. i ≤ s − 1. By Lucas's theorem (Known, literature), C(a, p^i) mod p is the i-th base-p digit of a. So x_0 and y_0 share their lowest s digits: p^s divides δ_0. For odd p, parity adds the factor 2. ∎

For q = 3 this gives |δ_0| ≥ 6, 6, 18, 18, 18 for k = 1..5. The minimal pairs have |δ_0| = 6, 6, 18: the first gap is sharp at k = 1, 2, 3.

> **In plain words.** The two words of a deep pair must start with first letters that agree in their last few base-3 digits: first gap a multiple of 6, 6, 18, 18, 18 for k = 1..5. The shortest pairs have first gaps 6, 6, 18, so the bound is exact whenever we can check.

**The duality table.**

| place | unit ball of test polynomials | extremal polynomials | what the dominant level feels |
|---|---|---|---|
| ∞ | sup ≤ 1 on [1, N] | Chebyshev T_k | top gap ≲ N/k² |
| p | sup ≤ 1 on ℤ_p | binomials C(x, j) | bottom gap ≡ 0 mod p^{⌈log_p(k+1)⌉} |

At each place degree k buys polynomial resolution: k² from Markov at ∞, about k from Lucas at p.

**Proposition II.4.2 (order 1, exactly). Proof.** M_q(1) = 2q + 2 for every q ≥ 2.
*Proof.* All δ_i are even (Lemma II.1.2), and (T_1) divided by 2 reads Σ_i q^i ε_i δ_i/2 = 0, so q divides δ_0/2 and |δ_0| ≥ 2q. One level is not enough (it would need δ_0 = 0), so t ≥ 1, and the word whose first partial sum is ≥ 2q + 1 has second partial sum ≥ 2q + 2. The pair (1, 2q − 1) | (2q + 1, 1) attains it: T_0 = T_1 = 0 and T_2 = −2q². ∎

**Theorem II.4.3 (growth in the base, k = 2). Proof in the notes.** M_q(2) > q(√(8q − 7) − 1)/2 ~ √2·q^{3/2}. (Nontrivial for q ≥ 6; for q ≤ 5 the bound M_q(2) ≥ M_q(1) = 2q + 2 is at least as good. **CORRECTION (review):** the source note says q ≥ 4. Data for q ≤ 13 fits exponent 3/2; the upper exponent is open.)

### Lecture II.5. Why both rulers get stuck

> **Before you start.** An analogy, only an analogy: x² − 61y² = 1 has real solutions, solutions mod anything, and integer solutions with y ≠ 0, but the smallest has x = 1766319049. Nothing in the real or modular pictures warns you how far away the integers are. Existence is cheap, smallness is expensive. Tangent pairs look like that.

Think of (T_0..T_k) as equations in the letters and of the span as a height.
- **Real points** (real letters ≥ 1): least span Ω(k²) (Proof: Theorem C), and O(k²) for k ≤ 5 (numerical).
- **3-adic points.** Infinite pairs satisfy (T_j) in ℤ_3, the series converging 3-adically. Example: (1, 4, 2, 2, 2, …) | (7, 2, 2, 2, …) is an infinite tangent pair of order 2 (Proof: the tails are geometric series). Cut it after m letters: T_0 = 0 exactly, T_1 and T_2 are divisible by 3^m (recomputed for m = 4, 6, 8, 10), and the span is only 2m + 5.
- **Integer points** (finite pairs): 8, 21, 63, and ≥ 141 (among words of length ≤ 40).

**Proposition II.5.1 (pigeonhole). Proof in the notes.** M_q(k) = O(k³ q^{k+1} log q).
*Idea.* There are C(N, L) words of length L and total ≤ N. The jet J_j(u) = Σ_i q^i ε_i C(S_{i+1}, j), j ≤ k, takes at most 2q^L C(N, j) + 1 values, and J(u) = J(v) is exactly (T_0..T_k) for the pair. Common first letters can be stripped (self-similarity) and equal top levels trimmed, so two distinct words with the same jet give a tangent pair of span ≤ N. The words outnumber the jets once L ≍ k³ log q and N = e·L·q^{k+1}.

**Conjecture E (exponential span).** M_3(k) ≥ c^k for some c > 1.
If true, and if the relaxations stay polynomial (numerically so for real points at k ≤ 5; 3-adic points are known only for k ≤ 3), the integer problem would have exponential height against polynomial height for both relaxations: a **height gap**. It would not be an obstruction, since integer points exist (pigeonhole). Why plausible (Heuristic): a 3-adic point closes only in the limit, the geometric tail that converges in ℤ_3 diverges at ∞. A real point closes exactly but has non-integer letters. An integer point must close exactly and keep every carry integral. The top level is squeezed at ∞ (Corollary II.3.2), the bottom level at 3 (Theorem II.4.1), and every level in between feels both.

**Barriers.**
- (B∞) Top-against-rest at ∞ is capped at 1 + 2(q − 1)k² (Proof, Proposition II.3.3). **CORRECTION (2027-01-02):** only for P bounded on [1, N]; with P bounded on [1, N − 1] the cap is 2 + 2(q − 1)k² + O(1), and it is attained by Theorem C⁺ (exactly 4k² + 3 at q = 3, k = 2..5).
- (B3) Congruence arguments at fixed 3-adic precision m are capped. For every k, at span O_k(3^m): the one-letter pair (1) | (1 + 2·3^{m+⌊log_3 k⌋}) satisfies them (Proof, Kummer). For k ≤ 3, at span O_k(m): truncations of infinite 3-adic pairs (Proof via those pairs; the 2m + O_k(1) ladder is VERIFIED, e491).
- (Bint) A test polynomial that is integer-valued and real-small on the support takes values in {−1, 0, 1} there (Proof), so it sees nothing beyond (B∞) (Heuristic). Integrality has to enter through the **carries**, not through the test functions.

### Lecture II.6. The splitting lemma

> **Before you start.** Column addition with carries. Add up (★) level by level from the bottom and stop at a level r: that running total is the carry. Because the whole sum is zero, the carry is also minus the sum of the upper levels. One integer, computed from two sides, each side giving it a different kind of smallness.

Let q = p be prime and P integer-valued of degree ≤ k. For a cut r < t define the **carry**

  G_r(P) = Σ_{i≤r} p^i d_i(P) = −Σ_{i>r} p^i d_i(P) ∈ ℤ.

**Lemma II.6.1 (splitting lemma). Proof.** Suppose that for some m ≥ 0
- (∞) |d_i(P)| ≤ (p − 1)p^m for every i ≤ r (P is real-small below the cut), and
- (p) p^m divides d_i(P) for every i > r (P is p-adically small above the cut).
Then G_r(P) = 0.
*Proof.* From the suffix form and (p), p^{r+1+m} divides G_r. From the prefix form and (∞), |G_r| ≤ (p − 1)p^m (p^{r+1} − 1)/(p − 1) < p^{r+1+m}. An integer divisible by M and smaller than M in absolute value is 0. ∎

In words: **a test function that is small at ∞ below the cut and small at p above it cannot see the cut.** This is the first statement here that uses both places at once.

> **In plain words.** A test function that is small in the ordinary sense below the cut and small in the 3-adic sense above it cannot see the cut. This is the first tool that uses both rulers at once.

**Corollary II.6.2. Proof.** A pair of minimal span cannot split at a cut r for every integer-valued P of degree ≤ k.
*Proof.* Otherwise the prefix satisfies (T_0..T_k). Trim it to r′ = max{i ≤ r : δ_i ≠ 0}, which exists because δ_0 ≠ 0; levels with δ_i = 0 contribute nothing. The result is a tangent pair of smaller span. ∎

**Program (Speculation).** Use the Lucas digit polynomials C(x, p^s). Either the pair splits for enough of them (contradicting minimality), or a digit of some gap δ_i is forced to be nonzero, which should cost a factor p in span. A recursion M(k) ≥ p·M(k − O(1)) would prove Conjecture E. The obstacle is already visible: (∞) wants C(x, p^s) small on the prefix, but it is huge there as soon as x ≫ p^s. That tension is the height gap itself.

> **What to take away from Chapter II.** The ladder of Chapter I is a question about how short a tangent pair can be. Tangent pairs are weighted seesaws balancing every moment up to degree k. The ordinary ruler makes the top level heavy (Chebyshev: span ≳ 3.24k²); the 3-adic ruler makes the bottom level heavy (Lucas pins the first gap). Each ruler alone is stuck at polynomial bounds, and we know why; the truth looks exponential, so a proof would need both rulers at once, through the carries.

## Homework II (open problems)

1. **Conjecture E.** Prove M_3(k) ≥ c^k for some c > 1. Even M_3(k)/k² → ∞ would be new.
2. Compute M_3(4) exactly. The searches give ≥ 141 among words of length ≤ 40; is it 141?
   - **Update, solved (2027-01-02; paper/drafts_m34.md, e534; fresh review HOLDS):** no, **M_3(4) = 149**. A depth-first search over all lengths, pruned by carry integrality level by level (which contains parity coupling and Theorem F) and stopped at closure, finds nothing of span ≤ 148 and exactly three pairs of span 149, which differ only in a free tie level. A referee's independent search, with no Lucas shortcut and all carries checked exactly, gives the same result and the identical node count at span 150. Up to span 160 there are 9 pairs (spans 149, 154, 156, 160). The sequence 8, 21, 63, 149 still does not separate CONJ E from polynomial growth.
3. Theorem C uses only "ν kills polynomials". Use the level-wise parity (Lemma II.1.2) to beat the real relaxation, about 4.4k².
   - **Update, answered mostly negative (2027-01-02; paper/drafts_parity_bound.md, e536; fresh review HOLDS WITH CAVEATS).**
     - Used as inequalities, parity cannot beat the relaxation for k ≥ 2. With parity-signed masses (top dipole exact, rest masses ≤ 1/3 per point, side totals < 1/2), the one-polynomial LP is feasible at exactly N = 4k² + 3 (exact certificates, k = 2..5). Adding parity as inequality constraints gains only O(1) per k (8.0, 20.0, 40.4, 70.0 against 7.5, 19.6, 39.6, 69.2). **CORRECTION (same day, exact LP certificates):** at larger k, parity plus the 1/3 mass box does add something. The exact one-polynomial ceilings are 906, 1608 and 3616 at k = 15, 20 and 30, against 905, 1607 and 3612 for the exact Chebyshev jump (C⁺⁺, drafts_parity_bound.md), and the excess is ≈ 0.004k² (float). It is still far below 4.4k².
     - Along the way: Theorem C⁺, N ≥ 4k² + 3 (see the CORRECTION under II.3.3), now **LEAN** (`TangentCPlus`).
     - Parity beats the relaxation in a proof only at k = 1 (a second proof of M_3(1) ≥ 8) and at k = 2, where integer carries with even gaps force N ≥ 20 > 19.57 (computer-assisted, exact; witness of span 20 with free signs).
     - New exhaustive bound **M_3(5) ≥ 201** (no pair of span ≤ 200; two independent searches agree at span 135; the referee's exact-carry C search ran to 200). The relaxation gives 109.8.
     - Reading (INFERENCE): a bound Ck² with C > 4.4 has to use the carry congruences at many levels.
4. Make one step of the splitting program (Lecture II.6) work: find a digit polynomial and a cut where both hypotheses hold on a minimal pair.
   - **Update, answered mostly in the negative (2027-01-02; paper/drafts_split_program.md, e505; fresh review: no errors, framing caveats).** As stated, Lemma II.6.1 has *no* nontrivial split on any of the three minimal pairs (PROVED, exact): at the end cuts there is no room, at most other cuts a suffix minor is a 3-adic unit (Proposition U), and the last cut of the order-3 pair fails by an exact distance 144975/9029 > 2. The blocker is cheap and at the top: the last gap is ±2, a unit. A level-wise sharpening (Lemma II.6.1′: if min(R_pre, R_suf) < 3^{max(v_pre, v_suf)} then G_r = 0; PROVED) does fire on the order-3 pair at r = 1 with P = x, splitting it into the order-1 pairs (1,16)|(19,22) and (1,14,35,44)|(37,38,45,46), but it only certifies what direct computation shows and carries no span information. Forced splits are refuted as a recursion for c = 1 (the minimal order-2 pair has none). INFERENCE: the program in the form of this lecture cannot give M(k) ≥ 3M(k − O(1)); the cost sits at the bottom (Theorem F's staircase i + v₃(δ_i)). Side result: the least span of an order-1 pair with a nontrivial split is 26, and M_3(3) = 63 is now exhaustive in span (two independent searches).
5. Is M_q(2) ≍ q^{3/2}? Construct pairs of that span.
   - **Update, solved (2027-01-02; paper/drafts_mq2.md, e506; fresh review HOLDS WITH CAVEATS).** Yes, with the sharp constant: 2(q − 1)√(q + 1) + 2q − 1/q < M_q(2) ≤ 2q^{3/2} + 4q + 4√q + 7 for every q ≥ 2, so M_q(2) ~ 2q^{3/2} (PROVED, paper; the lower bound for q ≥ 8, q ≤ 7 by exhaustive values). Upper bound: the explicit family x = (1, 1 + q(a+b−1) − a, q(a+b) + ab), y = (1 + 2qa, 1 + q(a+b+1) + a, 2 + q(a+b) + ab) with a ≈ √q (partial sums; a = 1 is the old q² + 3q + 3 family). Lower bound: carries G_r = q^{r+1}g_r, a case split on the signs of the top two carries, then AM–GM. Exact values (all lengths, Dijkstra, independently rechecked for q ≤ 40) for q ≤ 300 and up to 2000, e.g. M_6(2) = 46, M_12(2) = 113, M_13(2) = 131, M_100(2) = 2234. Open: the coefficient of q (data say 2, proved ≤ 4); the k = 3 analogue (M_q(k) ≍ q^{(k+1)/2} is SPECULATION). The argument is archimedean and says nothing about CONJ E.
6. **Lean.** Formalize Theorem C (Mathlib knows T_k(cos x) = cos(kx)) and the splitting lemma (pure integer arithmetic).
   - **Update, solved in abstract form (2027-01-02).** LEAN: `TangentSplit.splitting` (Lemma II.6.1 for any p ≥ 2, r ≤ t; the bound (p − 1)p^m is sharp: (p − 1)p^m + 1 fails), `TangentCheb.thmC` (Theorem C in any real base q ≥ 2, for any real points in [1, N] and signs ±1 killing all real polynomials of degree ≤ k), `thmC3_two` (base 3, δ ≥ 2), `TangentChebCor.corC` (Corollary II.3.2). Fresh statement audits: HOLDS WITH CAVEATS. **Later the same day, the bridge too (solved):** `TangentPair.IsTangentPair` (Definition II.1.1), `parity_coupling` (Lemma II.1.2, every q ≥ 2; false at q = 1), `annihilate` (Reformulation II.1.3, the direction used), `span_bound` / `span_bound_q` (Theorem C for integer tangent pairs, base 3 and any base q ≥ 2). Statement audit: HOLDS. Still paper: only Corollary II.6.2's minimal-span step. **Update (same day): that step too** — `TangentSplitCor.minimal_no_split` / `minimal_not_split` (a minimal pair has, at every cut, a binomial C(x, j), j ≤ k, failing the splitting hypotheses for every m, in any base p ≥ 2), `annihilate_converse` (the converse of II.1.3), and `TangentSplitCorExist.exists_minimal` (minimal pairs exist whenever pairs do). Audit HOLDS WITH CAVEATS (existence of order-k pairs for every k, Proposition II.5.1, is still paper). **Homework II.6 is done.** **Update:** the existence part of Proposition II.5.1 is now LEAN too (`TangentExist.exists_pair`: pairs of every order in every base q ≥ 2, by pigeonhole on odd candidates plus trimming; audit HOLDS), with a much weaker span bound than II.5.1's O(k³q^{k+1} log q), which stays PROVED (paper).

---
---

# Chapter III. Exact twins at E1

> **Before you start.** So far every collision came from −1: at −1 itself whole families of pairs collide (same parity pattern), and nearby points feel them as tangencies. Now a different kind: special points where a few particular pairs give *exactly* the same number because of an algebraic identity. The simplest is E1, a root of x² + x + 3. What you need: complex numbers and arithmetic with a + b√−11. The picture to keep in mind: a word is a staircase, a staircase is a path on a grid, and two words collide at E1 exactly when their paths have the same weighted footprint. Plan: III.1 meets E1 and finds the first collision by hand; III.2 turns collisions into lattice paths and finds a mirror; III.3 adds up collisions and gets the Lean theorem; III.4 asks what E1 teaches.

### Lecture III.1. Meet E1

From here on write g = 1/h, the convention of Tao's paper (Tao's case is g = 2) and of the Lean files:

  Y_g = Σ_{i≥0} 3^i g^{−S_{i+1}}.

**Definition III.1.1.** E1 is the root ≡ 2 mod 3 of x² + x + 3 in ℤ₃. (Hensel: x² + x + 3 ≡ x(x + 1) mod 3, a simple root at 2.) Under a complex embedding E1 = (−1 + √−11)/2.

**Try it by hand.** Find E1 digit by digit: x² + x + 3 ≡ x(x + 1) mod 3 gives 2; mod 9, 4 + 2 + 3 = 9, still 2; mod 27, x = 2 + 9t gives 9 + 45t ≡ 0, so t = 1 and E1 ≡ 11 (check: 121 + 11 + 3 = 135 = 5·27); then 65 mod 81, 227 mod 243. Now (1, 2, 2) and (3, 1, 1) (length 3, total 5): W = g⁴ + 3g² + 9 and g² + 3g + 9. At g ≡ 11 mod 27, g² ≡ 13, g⁴ ≡ 7, and both are 55 ≡ 1 mod 27. Mod 81 (g = 65) both are 55; mod 243 both are 217. They agree forever, and here is why.

**Proposition III.1.2 (the first exact merge). Proof.** For every c ≥ 1 the words (1, 2, c+1) and (3, 1, c) have the same prefix of Y_{E1} mod every power of 3, i.e. they merge exactly.
*Proof.* Both have length 3 and total T = c + 4. Put W(u) = g^T·Y_L(u) = Σ_{i<L} 3^i g^{T − S_{i+1}}. Then
  W(1, 2, c+1) − W(3, 1, c) = (g^{c+3} + 3g^{c+1} + 9) − (g^{c+1} + 3g^c + 9) = g^c (g − 1)(g² + g + 3),
which vanishes at E1. ∎

> **In plain words.** At E1 these words collide because a polynomial identity says so. At −1 a deep pair's difference lies flat against zero, so a point at distance 3^{−s} from −1 keeps the pair together for about (order)·s digits. At E1 the difference has a simple root, so a point at distance 3^{−s} keeps it together for only about s digits: E1 is special as a point, not as a neighbourhood.

Compare with −1. At −1 itself all pairs with the same parity pattern merge, and "tangency" measures how long pairs stay merged at the *neighbours* of −1. At E1 the merge is an identity in the field K = ℚ(√−11), valid at E1 to all 3-adic digits, but only at E1: among units g ≡ 2 mod 3 the polynomial g^c(g − 1)(g² + g + 3) has no other root (the others are 0, 1 and the conjugate 3/E1 ≡ 0 mod 3, none admissible). It is an infinite-order coincidence at a single point, not a tangency.

**The three places of K (Proofs, standard).** O_K = ℤ[E1], N(E1) = 3, and 3 splits as 𝔭𝔭̄.
- 𝔭 is our 3-adic embedding, where E1 ≡ 2 is a unit.
- At 𝔭̄, E1 is a uniformizer: (E1) = 𝔭̄, and the conjugate β = 3/E1 is the unit there.
- At ∞, |E1| = √3.
Every finite prefix of Y lies in O_K[1/E1], so only these three places ever see a collision.

### Lecture III.2. Lattice paths and the mirror

> **Before you start.** Write a word as a 0/1 string with a 1 at each partial sum: (1, 2, 2) ↦ 10101, (3, 1, 1) ↦ 00111. Drop the final 1 and read the rest as directions: 1 = step right, 0 = step up. So (1, 2, 2) walks right, up, right, up to (2, 2). A word of length L and excess E = T − L walks from (0, 0) to (L − 1, E). Give each grid point a weight; the footprint of a path is the total weight of the points it visits.

**Encoding.** A word of length L and total T = L + E is the same as its renewal string s ∈ {0, 1}^T, with s_p = 1 iff p is a partial sum (so s_T = 1). Read s_1 … s_{T−1} as a monotone lattice path from (0, 0) to (L − 1, E): a 1 is a step right, a 0 a step up. If the vertex before step p is (N_p, Z_p), put P_p = x^{N_p} y^{Z_p} with x = 3/g, y = 1/g, and Π(u) = Σ_{p=1}^{T} P_p, the weighted vertex sum of the path.

**Lemma III.2.1 (path-sum form). Proof.** For words with the same (L, E),
  W(u) − W(v) = g^{T−1}(g − 1)/2 · (Π(u) − Π(v)).
So u, v merge at g ∉ {0, 1} iff their paths have the same vertex sum.
*Proof.* Term i of W divided by g^{T−1} is 3^i g^{1−p} with p = S_{i+1}. The ones among s_1..s_{p−1} are the earlier partial sums, so N_p = i, Z_p = p − 1 − i, and the term is P_p. So W/g^{T−1} sums P_p over the p with s_p = 1. Since P_{p+1} = x P_p or y P_p according as s_p = 1 or 0, we get (x − y) P_p 𝟙[s_p = 1] = P_{p+1} − y P_p. Sum over p = 1..T, with P_1 = 1 and P_{T+1} = x^L y^E:
  (x − y)·W/g^{T−1} = (1 − y)Π(u) + x^L y^E − 1.
Both sides of the merge have the same x^L y^E, and x − y = 2/g, 1 − y = (g − 1)/g. ∎

Example: (1, 2, 2) has s = 10101, vertex sum 1 + 3y + 3y² + 9y³ + 9y⁴. (3, 1, 1) has s = 00111, vertex sum 1 + y + y² + 3y³ + 9y⁴. The difference is 2y(1 + y + 3y²) = 2(g² + g + 3)/g³. Zero at E1.

> **Try it by hand.** The path of (1, 2, 2) visits (0,0), (1,0), (1,1), (2,1), (2,2): footprint 1 + x + xy + x²y + x²y², i.e. 1 + 3y + 3y² + 9y³ + 9y⁴ with x = 3y. This is the example below.

**Theorem III.2.2 (the mirror). Proof.** Let u* be the word whose path is u's path turned by a half-turn with the axes swapped: reverse s_1 … s_{T−1}, swap 0 and 1, append a final 1. Then u* has length E + 1 and excess L − 1, and, as Laurent polynomials in g,
  Π_{u*}(g) = (3/g)^E g^{1−L} Π_u(3/g).
Hence, with c_{L,E}(g) the number of ordered merging pairs (diagonal included) in grade (L, E),
  c_{L,E}(g) = c_{E+1, L−1}(3/g)  for every g ∉ {0, 1, 3}.
At E1, 3/E1 is the Galois conjugate of E1, and conjugation preserves equalities in K, so **c_{L,E}(E1) = c_{E+1,L−1}(E1).**
*Proof.* The half-turn sends the vertex (N, Z) to (E − Z, L − 1 − N), so Π_{u*} = Σ x^{E−Z} y^{L−1−N}; substitute x = 3/g, y = 1/g. For the last sentence: σ(E1) = 3/E1 = Ē1, and σ maps the merge set at E1 onto the merge set at Ē1. ∎
(Checked for this chapter: the Laurent identity on 300 random words at three rational g, 0 failures. The reviewer of `e1_theory.md` §9.3 checked the symmetric counts at E1 for all T ≤ 15.)

> **In plain words.** The mirror swaps "number of letters" with "excess" and swaps E1 with its algebraic twin 3/E1. The twin satisfies the same equation, so the collision counts come out symmetric.

The word map u ↦ u* is the MacMahon conjugate composition (complement the break set, then reverse; Known, literature), e.g. (1, 3) ↦ (1, 1, 2). For example (2, 2, 2) | (4, 1, 1), grade (3, 3), is sent to (1, 2, 2, 1) | (3, 1, 1, 1), grade (4, 2).

**What the mirror does not do.**
- It fails at −1, which is not 3-reciprocal: c_{2,2}(−1) = 5 but c_{3,1}(−1) = 3.
- It does not preserve first returns. (2, 2, 2) | (4, 1, 1) merges for the first time at its end, but its mirror (1, 2, 2, 1) | (3, 1, 1, 1) already merged after three letters, at (1, 2, 2) | (3, 1, 1). In counts: f_{3,3} = 4 but f_{4,2} = 0. The mirror turns prefix merges into suffix merges, and renewal only sees prefixes.

### Lecture III.3. Renewal at E1, checked by computer

> **Before you start.** Chapter I, Lecture 7 again: chop a pair's history at every exact collision of prefixes. The pieces are first collisions, and the history is a string of them. If the pieces weigh more than 1 in total, Q_n blows up. Compound interest: if every period pays back more than you put in, the account grows without bound.

Cut a merging pair at every time its prefixes merge. The pieces are **first-return pairs**, and the cut is unique. With Z = Σ c_{L,E} X^L Y^E the generating function of merging pairs, the first returns are F = 1 − 1/Z, computed exactly in the (L, E)-graded ring (both gradings add under concatenation). A pair in grade (L, E) has weight 3^L P(u)P(v) = X^L Y^E with X = 3(1 − θ)², Y = θ².

**Lemma III.3.1 (renewal with a window minimum). Formally checked (Lean), `BetRenew.renewal_tendsto`.** Let q_n > 0 and let B be a finite set of blocks with lengths 1 ≤ ℓ_b ≤ m and weights w_b ≥ 0 such that q_n ≥ Σ_b w_b q_{n−ℓ_b} for all n ≥ m. If Σ_b w_b > 1, then q_n → ∞.
*Proof.* Let s = Σ w_b and μ_n = min(q_{n−m}, …, q_{n−1}) for n ≥ m. Then q_n ≥ s·μ_n ≥ μ_n, so μ is nondecreasing, and every entry of the window ending at n + m − 1 is ≥ s·μ_n, so μ_{n+m} ≥ s·μ_n. Since μ_m > 0, μ grows geometrically, and q_n ≥ s·μ_n → ∞. ∎

**Proposition III.3.1′ (the renewal inequality). Formally checked (Lean), `BetRenewIneq.renewal_ineq` / `renewal_Qgm` (finite letter cutoff) and `BetRenewE1Inf.step_inf` (cutoff → ∞).** For a prefix-free set of merging blocks at E1 and n ≥ max ℓ_b, Q_n(E1) ≥ Σ_b 3^{ℓ_b} P(u_b)P(v_b) Q_{n−ℓ_b}(E1). (Merged prefix followed by colliding tails gives a colliding pair; prefix-freeness stops double counting.)

**Theorem III.3.2. Formally checked (Lean), `BetRenewE1Inf.E1_exceptional_renew`.** There is z ∈ ℤ₃ with z² + z + 3 = 0 and z ≡ 2 mod 3 such that for every θ ∈ (½, 11/20], Q_n(z) → ∞. In particular μ_{E1} has no L² density on that range (via Theorem 2.3 of Chapter I, Known; this consequence is not formally checked).
*How.* The block set: 40 diagonal blocks (single letters a ≤ 40) and the 368 first-return pairs with L ≤ 7, E ≤ 6, all generated by a script and checked inside the Lean kernel (merging in ℤ[E1], prefix-freeness by chunked Boolean checks, no native code). The total weight is S(11/20) = 1.00625 > 1, and on eight subintervals of [½, 11/20] a lower bound by monotonicity stays above 1 (smallest margin 2.4·10^{−3}). Statement audit: the kernel also proves that the wrong variants fail (the block sum is < 1 at θ = 0.553, so these blocks cannot go much further; `top_cell_tight` shows the top cell has margin < 0.003). The diagonal alone failing at 0.51 is the trivial control A < 1.

> **What "formally checked" means.** Lean is a language in which a proof is a program, checked step by step by a small trusted kernel. Here the kernel checked the renewal inequality, the list of 40 + 368 pieces (each colliding in ℤ[E1], none a prefix of another), and that their weights exceed 1 on eight subintervals of [½, 11/20], without native code.

**Fact III.3.3 (computer-assisted, exact arithmetic in ℤ[E1]; not Lean).** Larger windows push the certified range:

| window (L ≤, E ≤) | 7, 6 | 12, 10 | 15, 12 | 17, 14 |
|---|---|---|---|---|
| Q_n(E1) → ∞ certified on | [½, 0.5519] | [½, 0.5599] | [½, 0.5613] | [½, 0.5621] |

Numerically θ_c(E1) ≈ 0.564. On the other side nothing is proved: no θ < 1 is known where Q_n(E1) stays bounded.

### Lecture III.4. What E1 teaches

> **Before you start.** Use the complex ruler instead of the 3-adic one. The same series, with E1 a complex number, is Z = Σ 3^i E1^{−S_{i+1}}; each term has size 3^{i − S_{i+1}/2}, growing by 3 from 3^i and shrinking by √3 per unit of letter.

**Theorem III.4.1 (the complex shadow). Proof in `e1_theory.md` §6.3; (i) and (ii) are standard perpetuity results.** Under the complex embedding, Z = Σ 3^i E1^{−S_{i+1}} (terms of size 3^{i − S_{i+1}/2}) (i) converges a.s. iff θ > ½, and (ii) for θ > ½ its law has no atoms. So two independent words almost surely have different shadows, and their carries escape to ∞.

> **In plain words.** The mean letter is 1/(1 − θ), and the terms shrink exactly when it exceeds 2, i.e. θ > ½. The same ½ as in Chapter I, for a different reason; for other letter laws the two conditions come apart (e1_theory §6.3), so do not read much into it.

That does not settle anything, because the survival-weighted pairs are not independent pairs. But it locates the problem: the open (non-merging) part of the pair process at E1 is a random walk on the lattice O_K ⊂ ℂ, and L² boundedness would follow from equidistribution of its next 3-adic digit under the survival weights (**Conjecture E1-b**, stated precisely in `e1_theory.md` §6.4; an implication is not proved).

**Proposition III.4.2 (Garsia's separation is exactly critical at E1). Proof.** A nonzero prefix difference Δ_n that vanishes mod 3^n has |Δ_n|_∞ ≥ 3^{(2n − 1 − S*_n)/2}, where S*_n = max(S_n, S′_n) with S_i = a_1 + … + a_i as in this chapter. (**CORRECTION (review):** the first version wrote S*_{n−1}, the source's 0-indexed symbol; written that way the inequality is false.) This is "nonzero elements of O_K have norm ≥ 1", and the bound is √3 times the size of the last term: separation cannot beat a single term. In Garsia's real theorem the Mahler measure equals the number of maps (2), and that balance is what spreads the separated sums evenly. Here the Mahler measure of x² + x + 3 is 3, equal to the 3-adic contraction, but there are infinitely many letters, so there is no room (Inference).

**The three collapse points side by side.**

| point | what merges | threshold θ_c | status |
|---|---|---|---|
| −1 | every pair with the same parity pattern | none: Q_n = (3ρ)^n grows for every θ | Proof |
| D2, root of g³ + g² + 3 | exact identities in a cubic field | ≈ 0.53 to 0.54 (numerical) | Formally checked: Q_n → ∞ on (½, 0.501] |
| E1, root of g² + g + 3 | exact identities in ℚ(√−11), lattice paths with a mirror | ≈ 0.564 (numerical) | Formally checked: Q_n → ∞ on (½, 0.55] |

**Conjecture E1-a.** θ_c(E1) equals the renewal threshold of the full first-return series, i.e. the closed part alone sets the threshold (Inference from the certified values 0.5519 → 0.5621 climbing toward 0.564).

---

> **What to take away from Chapter III.** At E1 some pairs collide exactly, by polynomial identities, and nearby points do not inherit that. Collisions are lattice paths with equal footprints, and at a point of norm 3 a mirror makes the counts symmetric. Adding up first collisions proves, in Lean, that Q_n(E1) blows up for θ ≤ 0.55; nothing is proved on the other side.

## Homework III (open problems)

1. **The upper side at E1.** Prove sup_n Q_n(E1) < ∞ for some θ < 1. Even θ = 0.9 is open.
2. Prove Conjecture E1-a, or find θ where non-merging pairs alone make Q_n(E1) grow.
3. Find a renewal structure that respects the mirror. The first-return counts are not symmetric (f_{3,3} = 4, f_{4,2} = 0), but the merge counts are.
   - **Update, solved (2027-01-02; paper/drafts_mirror_renewal.md, e537; fresh review HOLDS WITH CAVEATS).**
     - The asymmetry is concatenation versus gluing, not prefix versus suffix. In the path encoding, concatenating two words inserts a common R step, gluing inserts a common U step, and the mirror swaps the two operations. First returns and last returns are the same set, so suffix cutting gives nothing new.
     - The symmetric object: merged path pairs form a free monoid on a bifix code of irreducible pairs B = {RR, UU} ∪ B₀ (no proper merged prefix, equivalently no proper merged suffix). Then K = 1/(1 − x − y − B₀) and F = x/(1 − y − B₀), and B₀(x, y) = B₀(y, x) at E1 and b = −2 in all degrees (proved via the Galois automorphism; the smallest irreducible at E1 is (3,1,1)|(1,2,2)). Plain reversal and rotation break it.
     - Bonus: the symmetric truncation X + Y + B₀^W > 1 dominates the old certificate and uses the mirror for free. **Q_n(E1) → ∞ on (½, 0.56294]** (was 0.5621) and **Q_n(g_{−2}) → ∞ on (½, 0.51458]** (was 0.51395). Both are computer-assisted with exact rationals and reproduced by the referee's independent code; not LEAN.
4. Other norm-3 points: roots ≡ 2 mod 3 of g² + bg + 3 with b ≡ 1 mod 3 and irreducible (b = 1, −2, 7, …). The mirror holds at each of them (the proof only uses 3/g = ḡ). How does θ_c depend on b?
   - **Update, partly solved (2027-01-02; e1_theory §10).** Only b = 1 and b = −2 have exact merges: for every other b the roots are real and one conjugate s is small, and Lemma 10.1 (PROVED, paper) says |s| < 3/5 or 0 < s < 3/4 excludes merges of words with equal length and total (3/4 sharp on the positive side). At b = −2 the first merges are (1+j, 3, 1, c+1) | (3+j, 2, 1, c) and the pointwise renewal threshold is ≥ 0.51396 (VERIFIED, e501); and Q_n → ∞ on (½, 0.51395] by an exact-rational interval certificate (computer-assisted, reviewed). **LEAN** on the smaller range (½, 0.5119]: `BetRenewM2Inf.M2_exceptional_renew` (window (10, 8), statement audit HOLDS). CONJ 10.3 (|s| < 3/4 suffices) is now **Theorem 10.7** (e1_theory §10.6; paper corner lemma + computer-assisted cover, both reviews HOLD WITH CAVEATS; the cover was then made rigorous, with a proven floating-point error budget (e535, reviewed); not LEAN), sharp on both sides of the real axis. Open: boundedness of Q_n at the real points.
