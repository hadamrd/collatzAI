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
   - **Update, partly answered (2027-01-02; drafts_critical_line, reviewed).** Linear growth, yes numerically, but the slope depends on h: there is no universal constant. Shells are s = v₃(h + 1).
     - The random-phase model's slope in shell 1 is c₁ = ½∏_{j≥0}(1 − 16^{−3^j}) = 0.468636…, and (5/3)^{s−1}c₁ in shell s (PROVED (paper), checked in exact rationals).
     - The exact shell-1 mean of the increment, over all h mod 3¹², is 0.470046 (VERIFIED; an independent exact recomputation agrees). That is 0.3 % above the model, mostly from a first-moment bias of the layer quotients λ_k.
     - Per h, the increments settle, but to different slopes σ(h): in shell 1 the spread is sd 0.082, quantiles 1 %/99 % = 0.366/0.688, and h mod 3⁶ explains 97 % of the variance at n = 12 (VERIFIED, numerically consistent for n ≤ 16). The "≈ 0.47" was the shell-1 mean, or σ at the classical point (≈ 0.475, a typical value).
     - Conditionally: if Σ_k E_s|λ_k − 1| < ∞ (a form of CONJ LE at θ = ½), then for a.e. h, Q_n(h)/n → σ(h) ∈ (0, ∞) (PROVED (paper)). The referee notes this carries little content beyond the hypothesis. Mean convergence per shell is CONJ.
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

---
---

# Chapter IV. The geometry of collisions

*Lecture notes, 2027-01-02 (first written as `drafts_chapter4.md`; a fresh referee read it the same day, verdict READY AFTER FIXES, and all fixes were applied). It collects the results of the same day on the shape of the set of colliding pairs: `e1_theory.md` §9 and §10, `drafts_mirror_renewal.md`, `drafts_collision_locus.md`, `drafts_E1a_B0.md`, `drafts_parity_bound.md` (as corrected in commit f1c43ea), `drafts_m34.md`, `ideas.md` I99 to I102, and, clearly marked, the unreviewed `drafts_merge_graph.md`. A source map at the end lists every boxed claim with its source and label. This chapter does not bear on the Collatz conjecture.*

**Labels used in this chapter.**
- **LEAN**: a Lean 4 theorem, standard axioms only, replayed by leanchecker, with a statement audit. The module name is given.
- **PROVED (paper)**: a paper proof. "Reviewed" means a fresh referee checked it; the verdict is given when it matters.
- **computer-assisted**: a proof in which a finite computation is done by a program, in exact arithmetic or with proven error bounds. Not Lean.
- **VERIFIED**: numerics with controls, not a proof.
- **INFERENCE**, **CONJ**, **SPECULATION**: as in Chapters I to III.
- **DRAFT**: a claim that sits in a note no referee has read yet.

---

> **Before you start (the whole chapter).** Chapters I to III met collisions one at a time: at −1 whole families of pairs of words land in the same box; at E1 a few pairs land in the same box because of an algebraic identity. This chapter steps back and asks what the *set* of all collisions looks like. We will look at it in six different ways: as pairs of staircases on a grid (IV.1), through a mirror that reflects the grid (IV.2), as strings built from indivisible pieces (IV.3), as a cloud of points in the complex plane (IV.4), as walks of a little machine that reads two words side by side (IV.5), and through the two rulers of Chapter II, the ordinary one and the 3-adic one (IV.6). Each view proves something the others cannot, and each view also has a clear limit, which we state. The last lecture (IV.7) is openly speculative: we do not know what single object these six views are views of.
>
> What you need: the lattice paths of Lecture III.2, the renewal idea of Lecture III.3, complex numbers, and the carries of Lecture II.6. The picture to keep in mind throughout: **two staircases on a sheet of squared paper, starting at the same corner and ending at the same corner, each grid point carrying a weight.** The two words collide when the two staircases collect the same total weight.

---

### Lecture IV.1. Words are lattice paths

> **Mental preparation.** A word like (1, 2, 2) is a list of waiting times: wait 1, then 2, then 2. Draw time as a line of cells, mark the cells where a wait ends, and you get a 0/1 string. A 0/1 string is a walk: 1 means "step right", 0 means "step up". So every word is a staircase. Nothing is lost in this translation, and everything we care about (length, total, collisions) becomes a property of the staircase. Once you see words as staircases, comparing two words means laying two staircases on the same sheet.

**Setting (recalled from Chapter III).** With g = 1/h as in Chapter III, a word u = (a₁, …, a_L) has partial sums S_i = a₁ + … + a_i, total T = S_L and excess E = T − L. Put

  W(u) = g^T·Y_L(u) = Σ_{i<L} 3^i g^{T − S_{i+1}}.

Two words u, v of the same length L and the same total T **merge** (or collide exactly) at g if W(u) = W(v): then Y_g(u·ω) and Y_g(v·ω) agree for every continuation ω. Why only equal (L, T)? Because a pair of words of length L and excess E has renewal weight

  3^L P(u)P(v) = X^L Y^E,  X = 3(1 − θ)², Y = θ²,

which depends only on (L, E) (Lecture III.3). So the right bookkeeping is by the grade (L, E).

**Definition IV.1.1 (the path of a word).** Let u have length L and total T = L + E. Its renewal string is s ∈ {0, 1}^T with s_p = 1 iff p is a partial sum (so s_T = 1). Its **path** p(u) is s₁ … s_{T−1} read as steps: 1 = R (right), 0 = U (up). It runs from (0, 0) to (L − 1, E). The pair (#R, #U) = (L − 1, E) is the **content** of the path. Put x = 3/g, y = 1/g, give the grid point (N, Z) the weight x^N y^Z, and let the **vertex sum** Π(u) be the total weight of the T grid points the path visits, both ends included.

This is a bijection between words and strings over {R, U}; the one-letter word (1) is the empty path. (Source: drafts_mirror_renewal §1, e1_theory §9.2.)

> **Try it by hand.** (1, 2, 2) has partial sums 1, 3, 5, so s = 10101 and the path is RURU. (3, 1, 1) has partial sums 3, 4, 5, so s = 00111 and the path is UURR. Both have content (2, 2). On the grid, with a for the first path and b for the second:
>
> ```
> Z=2   b---b---*
>       |       |
> Z=1   b   a---a
>       |   |
> Z=0   *---a   .
>      N=0 N=1 N=2
> ```
>
> The stars are the shared start (0, 0) and the shared end (2, 2). The vertex sums are
> Π(1, 2, 2) = 1 + x + xy + x²y + x²y² and Π(3, 1, 1) = 1 + y + y² + xy² + x²y².
> With x = 3y: 1 + 3y + 3y² + 9y³ + 9y⁴ and 1 + y + y² + 3y³ + 9y⁴. The difference is 2y(1 + y + 3y²) = 2(g² + g + 3)/g³.

**Lemma IV.1.2 (merges are equal footprints).** *Label: PROVED (paper), any g ∉ {0, 1}; reviewed (HOLDS WITH CAVEATS, folded in). This is Lemma III.2.1.* For words with the same (L, E),

  W(u) − W(v) = g^{T−1}(g − 1)/2 · (Π(u) − Π(v)).

So u and v merge at g if and only if their paths have the same vertex sum.

The proof is in Lecture III.2. The one idea: the terms of W sit only at the *vertices from which the path steps right* (and at the end vertex), but adding the weights of the other vertices costs nothing, because consecutive weights differ by a factor x or y. The full vertex sum Π is the quantity that behaves well under reflection (next lecture).

In the example, Π(1, 2, 2) − Π(3, 1, 1) vanishes exactly when g² + g + 3 = 0, i.e. at E1 and at its conjugate 3/E1. That is the first exact merge of Chapter III (Proposition III.1.2).

**Definition IV.1.3 (pairs as words over four letters).** Read two paths of the same length step by step. A pair is then a word over the four letters RR, RU, UR, UU (first path's step, second path's step). The pair is **merged** if the two paths have the same content and the same vertex sum. A merged pair is **irreducible** if no proper nonempty prefix of it (the first j steps of both paths, 1 ≤ j < T − 1) is itself merged.

Warning: a letter RR or UU in the middle of a pair does *not* make the pair reducible. The pair (UURR, RURU) above reads (UR)(UU)(RR)(RU); it has an RR and a UU inside, but no prefix of it is merged (after 1, 2, 3 steps the contents are (0, 1) against (1, 0), (0, 2) against (1, 1), (1, 2) against (2, 1)). It is irreducible.

**Fact IV.1.4 (the smallest irreducible at E1).** *Label: rows a = 0, 1 of B₀ vanish: PROVED (paper) (e1_theory Prop 3.2, G = O(x³)); row a = 2 consists of this pair and its swap only: VERIFIED for E ≤ 14 (drafts_mirror_renewal §3). **Update (2027-01-02): row a = 2 is PROVED (computer-assisted)**, exhaustive up to the proved bound b ≤ 4a² − a − 3 (drafts_merge_slopes, reviewed); rows 3, 4 are 2y³ + 2y⁴ and 2y³ + 2y⁴ + 4y⁵ + 2y⁶.* At E1 the irreducible merged pairs of least R-content are (3, 1, 1) | (1, 2, 2) and its swap, of content (2, 2).

> **In plain words.** A word is a staircase; two words collide when their staircases collect the same weighted sum, with weight 3/g per step right and 1/g per step up. Everything in this chapter is about pairs of staircases with the same endpoints.

**Exercise IV.1.a (easy).** Draw the paths of (2, 2, 2) and (4, 1, 1). Show that they share their first step, and that after that first step the rest is the pair of the example above. (Answer: URURU and UUURR; both start with U, and the rest is RURU against UURR.)

**Exercise IV.1.b (easy).** Check the weight formula on (1, 2, 2) | (3, 1, 1) at θ = ½: 3³·2^{−5}·2^{−5} = 27/1024, and X³Y² = (3/4)³(1/4)² = 27/1024.

---

### Lecture IV.2. The mirror is a reflection

> **Mental preparation.** Take the squared paper with the two staircases, turn it upside down (a half-turn), and then swap the roles of "right" and "up". The combined move is a reflection of the box in its anti-diagonal. A staircase from (0, 0) to (L − 1, E) becomes a staircase from (0, 0) to (E, L − 1): the number of letters and the excess trade places. Chapter III found that this reflection, done to both words, preserves collisions at E1. Here we ask *why*, what exactly it acts on, and where it stops working.

**Definition IV.2.1 (the mirror).** τ = reverse ∘ swap on strings over {R, U}: reverse the string, then exchange R and U. For a word u, u* is the word whose path is τ(p(u)). If u has grade (L, E), u* has grade (E + 1, L − 1) and the same total. On words this is the MacMahon conjugate composition followed by reversal (Known, literature).

Examples: (1, 3) has path RUU; reversed UUR; swapped RRU; so (1, 3)* = (1, 1, 2). The pair (2, 2, 2) | (4, 1, 1), grade (3, 3), goes to (1, 2, 2, 1) | (3, 1, 1, 1), grade (4, 2).

> **Try it by hand.** RURU reversed is URUR, swapped is RURU again; UURR reversed is RRUU, swapped is UURR again. So (1, 2, 2)* = (1, 2, 2) and (3, 1, 1)* = (3, 1, 1): the smallest irreducible at E1 is its own mirror image, in grade (3, 2) = (E + 1, L − 1).

**Theorem IV.2.2 (the mirror identity).** *Label: the identity is LEAN (`TangentMirror.vsum_tau_t`, `merge_iff_tau`, `tau_tau`, `countR_tau`/`countU_tau`; audit `TangentMirrorAudit`, e545; fresh statement audit HOLDS WITH CAVEATS): the path-level identity, pointwise in any field with t ≠ 0 and 3 ≠ 0 (hence as Laurent polynomials), and the pair-level fact that equal-content paths p, q have equal vertex sums at t iff τp, τq have equal vertex sums at 3/t. The count form c_{L,E}(g) = c_{E+1,L−1}(3/g) remains PROVED (paper): the word↔path encoding with its grade bookkeeping, Lemma IV.1.2 and the counting step are not in Lean. Paper proof reviewed (HOLDS WITH CAVEATS).* For every path p of content (a, b), as Laurent polynomials in t,

  Π_{τp}(t) = (3/t)^b t^{−a} Π_p(3/t).

Consequently, with c_{L,E}(g) the number of ordered merged pairs in grade (L, E) (diagonal included),

  c_{L,E}(g) = c_{E+1, L−1}(3/g)  for every g ∉ {0, 1, 3}.

*Proof.* The reflection sends the vertex (N, Z) of a path to (a, b) to the vertex (b − Z, a − N) of the reflected path, which runs to (b, a). So Π_{τp} = Σ x^{b−Z} y^{a−N} over the vertices of p, with x = 3/t, y = 1/t. Pull out x^b y^a = (3/t)^b t^{−a}, and note that x^{−Z} y^{−N} = (t/3)^Z t^N is the weight of (N, Z) at the parameter 3/t (where x becomes t and y becomes t/3). ∎

> **In plain words.** The mirror does not map the point g to itself. It maps collisions at g to collisions at 3/g, and it swaps the number of letters with the excess.

**Theorem IV.2.3 (symmetry at points of norm 3).** *Label: PROVED (paper); reviewed; VERIFIED exhaustively for T ≤ 14 (the reviewer: all T ≤ 15 at E1, and a pair-level check for T ≤ 11 with 1108 off-diagonal merge pairs, 0 failures).* Let g be a root of an irreducible x² + bx + 3, b ∈ ℤ (E1 is b = 1). Then

  c_{L,E}(g) = c_{E+1, L−1}(g).

More generally, the symmetric form holds whenever 3/g is a ℚ-conjugate of g.

*Proof.* The field ℚ(g) has the automorphism σ with σ(g) = 3/g (the other root, since the product of the roots is 3). An equality W(u) = W(v) in ℤ[g] is an identity of integer polynomials evaluated at g, and σ carries it to the same identity at 3/g. So the merged pairs at 3/g are exactly the merged pairs at g, and Theorem IV.2.2 finishes. ∎

At E1, 3/E1 is the complex conjugate Ē1, since |E1|² = 3. It is not an admissible parameter (3/E1 ≡ 0 mod 3); Galois is used only to identify the two collision sets.

**Proposition IV.2.4 (the mirror turns concatenation into gluing).** *Label: PROVED (paper), immediate (drafts_mirror_renewal §1); reviewed.* Write uv for concatenation and u ⊙ v = (a₁, …, a_{L−1}, a_L + b₁, b₂, …) for **gluing** (the last letter of u is added to the first letter of v). Then

  p(uv) = p(u) R p(v),  p(u ⊙ v) = p(u) U p(v),  (uv)* = v* ⊙ u*.

So τ is an anti-automorphism of the free monoid {R, U}* that exchanges the two ways of joining words. This is the key to the next lecture.

**What the mirror does not do.** Each item is a real limit, with its source.
- *It fails at −1* (by counting): c_{2,2}(−1) = 5 but c_{3,1}(−1) = 3. The point −1 is not 3-reciprocal. (Exercise IV.2.b.)
- *It fails at the cubic overlap roots* t³ + t² ± 3: for example c_{3,3} = 12 but c_{4,2} = 10 (e1_theory §9.2 CORRECTION).
- *Plain reversal is not the mirror.* Reversing the word (equivalently, reversing the path without swapping) moves every one of the 342 E1 B₀ pairs with T ≤ 15 out of the irreducible set; so does cyclic rotation, and so does swapping without reversing (VERIFIED, drafts_mirror_renewal §3.1).
- *It does not preserve first returns.* (2, 2, 2) | (4, 1, 1) merges for the first time at its end, but its mirror (1, 2, 2, 1) | (3, 1, 1, 1) merged already after three letters. In counts: f_{3,3} = 4 but f_{4,2} = 0. Lecture IV.3 explains this exactly.
- *It does not preserve thresholds.* The renewal weight X^L Y^E treats L and E differently, and the mirror swaps them. The curve θ ↦ (X(θ), Y(θ)) = (3(1 − θ)², θ²) meets the diagonal X = Y only at θ = (3 − √3)/2 ≈ 0.634 (one line). So the symmetry of the collision counts gives no duality θ ↦ θ′ of thresholds: the renewal threshold of a graded merge table differs in general from that of its transpose. (θ_c itself is defined only at admissible points, and s ↦ 3/s never maps an admissible point to an admissible one.) This is the lesson of Lecture IV.4.

> **In plain words.** The mirror is an honest reflection of the grid. It becomes a symmetry of one point only when algebra identifies that point with its image 3/g, as at E1. It is blind to the way probability weighs letters against excess.

**Exercise IV.2.a (easy).** Compute (1, 1, 1)*. (Answer: the path RR becomes UU, so (1, 1, 1)* = (3); grade (3, 0) goes to (1, 2).)

**Exercise IV.2.b (easy).** At g = −1, two words of the same (L, E) merge exactly when their partial sums have the same parity pattern (drafts_mirror_renewal §3.1, PROVED (paper)). List the words of grade (2, 2) and of grade (3, 1) and check c_{2,2}(−1) = 5, c_{3,1}(−1) = 3. (Hint: (1, 3) and (3, 1) both have partial sums odd, even; the three words of grade (3, 1) have three different patterns.)

**Exercise IV.2.c.** Check Theorem IV.2.2 on u = (1, 2, 2): Π_u(t) = 1 + 3/t + 3/t² + 9/t³ + 9/t⁴, and (3/t)² t^{−2} Π_u(3/t) gives back the same Laurent polynomial.

---

### Lecture IV.3. Atoms of collision

> **Mental preparation.** Every whole number is a product of primes in exactly one way. Merged pairs have the same property. Take a merged pair of staircases and cut it at every moment when the two partial staircases are merged again (same content, same vertex sum so far). The pieces are merged pairs that cannot be cut further: the atoms. The whole pair is the string of its atoms, in exactly one way. Two atoms are trivial: both paths step right together (RR), or both step up together (UU). In word language, a common R step is a concatenation and a common U step is a gluing. Chapter III's renewal cut only at concatenations. That is why its pieces looked lopsided under the mirror.

**Lemma IV.3.1 (the cocycle; unitarity).** *Label: PROVED (paper); reviewed.* Let Γ_g = ℤ² ⋉ ℚ(g) with (k, t)(k′, t′) = (k + k′, t + m_g(k)t′), where m_g(a, b) = (3/g)^a g^{−b}. Then φ_g(p) = (content of p, Π_g(p) − 1) is a monoid homomorphism from {R, U}* into the group Γ_g (g ≠ 0), and two paths merge iff φ_g(p) = φ_g(p′). Hence the set M_g of merged pairs is a submonoid that is left and right unitary: if w and ww′ are merged, so is w′; if w′ and ww′ are merged, so is w.

*Proof.* The prefixes of pq are the prefixes of p together with p followed by the nonempty prefixes of q, so Π(pq) − 1 = (Π(p) − 1) + m_g(content of p)·(Π(q) − 1). Merged pairs are the pairs with equal image in a group, and in a group one can cancel on either side. ∎

**Theorem IV.3.2 (merged pairs are a free monoid on a bifix code).** *Label: PROVED (paper), classical (unitary submonoids of free monoids; Berstel, Perrin and Reutenauer, Codes and Automata, Ch. 2: SOURCED from memory); a self-contained proof is in drafts_mirror_renewal §2; reviewed.* M_g is free. Its basis B_g, the set of irreducible merged pairs, is a **bifix code**: for a merged pair w ≠ ε, the following are equivalent: (i) w is irreducible; (ii) no proper nonempty prefix of w is merged; (iii) no proper nonempty suffix of w is merged.

Write **B = B_g = {RR, UU} ∪ B₀**. Every element of B₀ has different first steps and different last steps; in word terms, exactly one of the two words starts with the letter 1 and exactly one ends with the letter 1.

**Proposition IV.3.3 (three factorizations).** *Label: PROVED (paper); reviewed.* Grade a path pair by the content of its first path, x per R and y per U, and let B₀(x, y) be the generating function of B₀. Then:
1. K := Σ_{merged pairs} x^{#R} y^{#U} = 1/(1 − x − y − B₀), and c_{L,E} = [x^{L−1} y^E] K.
2. A merged word pair is a **word first return** (Chapter III's f) iff its B-factorization has no letter RR. So Σ f_{L,E} x^{L−1} y^E = H := 1/(1 − y − B₀); in word grading F = x/(1 − y − B₀).
3. A **glue first return** (a merged pair that is not a gluing of two merged pairs) is a B-word with no letter UU; their generating function is H* := 1/(1 − x − B₀).
4. K = H/(1 − xH) = H*/(1 − yH*): every merged pair is uniquely a string of word first returns joined by common R steps, and uniquely a string of glue first returns joined by common U steps.

> **Try it by hand (why the first returns looked asymmetric).** B₀ at E1 starts 2x²y² + 2x³y³ + 2x³y⁴ + 2x⁴y³ + 2x⁴y⁴ + …; the first term is (3, 1, 1) | (1, 2, 2) and its swap. Now f_{3,3} = [x²y³] 1/(1 − y − B₀): the only way to make x²y³ is the piece 2x²y² times one y (one UU letter), and the UU letter can go before or after the piece. That is 2·2 = 4 pairs: (2, 2, 2) | (4, 1, 1) (UU first), (1, 2, 3) | (3, 1, 2) (UU last), and their swaps. And f_{4,2} = [x³y²] 1/(1 − y − B₀) = 0, because B₀ has no x³y² term and x³ cannot be made without an RR letter, which H forbids. Under the mirror, UU·piece becomes piece*·RR, which is a concatenation, not a first return. So the count 4 moves to the *glue* first returns of grade (4, 2), and the word first-return count there is 0. More generally f_{3,E} = 2(E − 1) (this uses that rows a = 0, 1 of B₀ vanish, PROVED, and that row a = 2 is 2y² alone, VERIFIED for E ≤ 14).

**Proposition IV.3.4 (first returns equal last returns).** *Label: PROVED (paper); reviewed; VERIFIED for all pairs with T ≤ 15 at E1 and b = −2.* At the word level, a merged pair has no proper merged prefix pair iff it has no proper merged suffix pair. So cutting from the right gives nothing new: the asymmetry is concatenation against gluing, not prefix against suffix.

**Theorem IV.3.5 (the atoms are mirror symmetric).** *Label: PROVED (paper), in all degrees; reviewed (HOLDS WITH CAVEATS). VERIFIED exactly on the tables: 0 asymmetric grades at E1 for windows up to (17, 14) and (20, 12), and at b = −2 up to (16, 13).* For g ∉ {0, 1, 3}, τ(M_g) = M_{3/g} and τ(B_g) = B_{3/g}. At a 3-reciprocal point (E1, or the root of x² − 2x + 3), τ permutes B_g, swaps RR and UU, maps B₀ onto B₀, and maps word first returns bijectively onto glue first returns. Hence

  B₀(x, y) = B₀(y, x),  H*(x, y) = H(y, x),  while F = xH is not symmetric.

*Proof.* Theorem IV.2.2 gives τ(M_g) = M_{3/g}. An anti-automorphism that maps one unitary submonoid onto another maps irreducibles to irreducibles: if τ(b) = w₁w₂ with w_i merged and nonempty, then b = τ(w₂)τ(w₁). At a 3-reciprocal point M_{3/g} = M_g by Galois (Theorem IV.2.3). τ(RR) = UU, and τ reverses a B-word while swapping RR and UU letters, so "no RR letter" goes to "no UU letter". ∎

The first coefficients b_{a,b} at E1 (rows a = #R, columns b = #U from 0 to 9; window (11, 9); VERIFIED, drafts_mirror_renewal §3.1):

```
a=2: 0 0 2 0 0  0 0  0 0 0
a=3: 0 0 0 2 2  0 0  0 0 0
a=4: 0 0 0 2 2  4 2  0 0 0
a=5: 0 0 0 0 4 14 8 16 2 0
```

Check the symmetry by eye: b_{3,4} = 2 = b_{4,3} and b_{4,5} = 4 = b_{5,4}.

**Proposition IV.3.6 (one threshold, one symmetric curve).** *Label: PROVED (paper); reviewed.* For X, Y > 0, F(X, Y) > 1 ⇔ X + Y + B₀(X, Y) > 1 ⇔ Y/(1 − X − B₀(X, Y)) > 1. So the threshold of the full first-return series is

  θ_B := sup{θ : X + Y + B₀(X, Y) > 1},

and at a mirror point the critical curve {X + Y + B₀ = 1} in the (X, Y) quadrant is symmetric under X ↔ Y.

*Proof.* F = X Σ_k (Y + B₀)^k. If Y + B₀ ≥ 1, then F = ∞ and X + Y + B₀ > 1. Otherwise F > 1 ⇔ X > 1 − Y − B₀. The third form is the same computation with X and Y exchanged. ∎

**Corollary IV.3.7 (the symmetric certificate).** *Label: PROVED (paper); reviewed.* Let W be a finite set of contents and B₀^W the part of B₀ in W. If X + Y + B₀^W(X, Y) > 1 at θ, then Q_n(g) → ∞ at θ (for g = E1, the root of x² − 2x + 3, or any g for which e1_theory Props 3.1 to 3.2 and the renewal inequality apply). For the window of Chapter III's certificate this test is at least as strong as that certificate, coefficient by coefficient, and at a mirror point W may be replaced by W ∪ τW for free.

*Why it is stronger.* The first returns built from UU letters and B₀^W pieces (then a final R) are genuine first returns, distinct by freeness, and form a prefix code. Their total weight is X Σ_k (Y + B₀^W)^k. This counts first returns with any number of UU letters (any excess) and any number of B₀ pieces, which a fixed window cuts off.

**Fact IV.3.8 (new exceptional ranges).** *Label: computer-assisted (exact rationals; the paper lemmas reviewed; the referee's independent code reproduces both endpoints). Not LEAN.*
- **Q_n(E1) → ∞ on (½, 0.56294]** (window (17, 14), B₀ mirrored; 73 cells; min margin 4.9·10⁻⁶, the referee's run 2.8·10⁻⁶). Previously: 0.5621 computer-assisted, 0.55 LEAN (`BetRenewE1Inf.E1_exceptional_renew`).
- **Q_n(g_{−2}) → ∞ on (½, 0.51458]** for the root g_{−2} ≡ 2 mod 3 of x² − 2x + 3 (window (16, 13); 22 cells). Previously: 0.51395 computer-assisted, 0.5119 LEAN (`BetRenewM2Inf.M2_exceptional_renew`).

**Update (2027-01-02): box certificates (drafts_merge_graph §4, reviewed HOLDS WITH CAVEATS).** *Label: computer-assisted (directed-rounding floats on an exactly built state graph, Cor 4.2 applied to a sub-family of B₀). Not LEAN.* Truncating the step machine (d, G) in state space rather than in length gives lower bounds that count walks of every length.
- **Q_n(E1) → ∞ on (½, 0.56361]** (symmetric box D = 4, R² = 4096, 1.52M states; 16 cells, min margin 9.7·10⁻⁶). The referee reproduced the (4, 1024) box, giving (½, 0.56352], but could not fit the 4096 box in its memory cap. The 4096 box was then rerun with the same code, with the same result.
- **Q_n(g_{−2}) → ∞ on (½, 0.51621]** (D = 4, R² = 1024; 13 cells, margin 2.7·10⁻⁵). Reproduced exactly by the referee, plus an independent exact fixed-point check at 0.5155.
- At b = −2 this lies above the earlier direct finite-depth estimates of θ_c (0.5145 to 0.5153): those extrapolations were biased low by about 0.9·10⁻³.

Pointwise thresholds at a few windows (VERIFIED, bisection with exact fractions; drafts_mirror_renewal §4):

| point, window (L ≤, E ≤) | Chapter III certificate | X + Y + B₀^W | X + Y + B₀^{W ∪ τW} |
|---|---|---|---|
| E1 (7, 6) (the LEAN window) | 0.552040 | 0.557586 | 0.557586 |
| E1 (17, 14) | 0.562259 | 0.562912 | 0.562955 |
| b = −2 (10, 8) (the LEAN window) | 0.511975 | 0.512599 | 0.512675 |
| b = −2 (16, 13) | 0.514273 | 0.514557 | 0.514599 |

The numerical threshold θ_c(E1) ≈ 0.564 (Chapter III) is still above. A later estimate puts it at 0.563 to 0.565 (INFERENCE, depth-17 extrapolation; drafts_E1a_B0 §5).

**CONJ E1-a (restated with atoms).** θ_c(E1) = θ_B. The direction θ_c(E1) ≥ θ_B is PROVED (paper) and reviewed (HOLDS): Q_n(E1) is at least the closed-part renewal sequence. The reverse inequality is the conjecture. What is known about θ_B: rigorously θ_B ≥ 0.562955 (computer-assisted: a single exact-rational evaluation at the window above, although the table heading says VERIFIED); extrapolations give θ_B ∈ [0.5633, 0.5643] (INFERENCE). **CORRECTION (drafts_E1a_B0, review):** an earlier reading claimed agreement of θ_B with the direct θ_c to about 5·10⁻⁴ and called E1-a "supported". The referee showed the rate comparison used is uninformative and the direct extrapolation is still rising. E1-a stays CONJ; the data are consistent at the 10⁻³ level only (INFERENCE).

> **In plain words.** Collisions factor uniquely into atoms. Two atoms are trivial (step right together, step up together); the others form a set B₀ that the mirror maps onto itself at E1. Chapter III's first returns only cut at "step right together", which is why they looked lopsided. Using the atoms directly gives a better certificate from the same computer enumeration.

**Exercise IV.3.a (easy).** From H = 1/(1 − y − B₀) and B₀ = 2x²y² + 2x³y³ + …, compute f_{3,2}, f_{3,3}, f_{3,4}. (Answer: 2, 4, 6.)

**Exercise IV.3.b (easy).** The pair (2, 2, 2) | (4, 1, 1) factors as UU·(piece). Apply τ and show that you get (piece)·RR, i.e. the concatenation of (1, 2, 2) | (3, 1, 1) with (1) | (1).

**Exercise IV.3.c.** Show from Proposition IV.3.6 that θ_B > ½. (Hint: on the curve, X + Y = 1 exactly at θ = ½, and B₀ > 0.)

---

### Lecture IV.4. Where collisions live in the plane

> **Mental preparation.** So far g was a 3-adic number. Forget that for a moment and ask a cruder question: for which complex numbers s do two words collide exactly? Each pair (u, v) of the same length and total gives a polynomial D = W_u − W_v, and its roots are exactly the points where u and v merge. Now do this for *every* pair with total ≤ 15 and put a dot at every root. You get a cloud of about 62 million dots. The cloud has a shape, and the shape has exact features (a hole, an outer edge, a mirror symmetry) and soft features (a dense ring, lumpy edges). The honest part of this lecture is the end: the shape does not tell us which points are dangerous for the measure.

**Definition IV.4.1 (the collision locus).** For words u ≠ v of equal length and equal total T, let W_u(x) = Σ_{i<L} 3^i x^{T − S_{i+1}} and D = W_u − W_v. Z_T is the set of complex roots, other than 0 and 1, of all such D with total ≤ T, and Z = ∪_T Z_T. (drafts_collision_locus §0. It is enough to take pairs with different first letters and different last letters, one of each equal to 1: adding 1 to both first letters leaves D unchanged, and adding 1 to both last letters multiplies D by x.)

> **Try it by hand.** Take u = (3, 1, 1), v = (1, 1, 3), T = 5. The partial sums are 3, 4, 5 and 1, 2, 5, so W_u = x² + 3x + 9 and W_v = x⁴ + 3x³ + 9, and
> D = x² + 3x − x⁴ − 3x³ = −x(x − 1)(x + 1)(x + 3).
> The roots other than 0 and 1 are −1 and −3. Both words have partial sums odd, even, odd, so they merge at −1, as Chapter I predicts; and −3 = 3/(−1) is the mirror image of −1. Now take u = (1, 2, 2), v = (3, 1, 1): D = x(x − 1)(x² + x + 3), whose roots are E1 and Ē1 = 3/E1, a pair that is its own mirror image.

**Proposition IV.4.2 (the plane picture has the mirror).** *Label: PROVED (paper) at the level of sets and of each pair; reviewed (HOLDS WITH CAVEATS). The version with multiplicities is VERIFIED only (T ≤ 12).* Each Z_T is invariant under s ↦ 3/s, with one exception: s = 3 is paired with the excluded point 1. Together with complex conjugation, Z_T is invariant under inversion in the circle |s| = √3 (s ↦ 3/s̄).

*Proof.* The pair u*, v* (Lecture IV.2) has the same total. Lemma IV.1.2 and Theorem IV.2.2 give D_{u*,v*}(3/s) = c·s^k·(3 − s)/(s − 1)·D_{u,v}(s) for a constant c and an integer k. ∎
VERIFIED at T = 13: all 3,236,442 distinct points s have 3/s within 10⁻⁴ of Z_13; wrong variants at the same tolerance (2/s, 4/s, −s, 1/s) match only 4 % to 16 %.

**Theorem IV.4.3 (no-merge radius 3/4; Theorem 10.7 of e1_theory).** *Label: computer-assisted, rigorous (proven float64 error budget plus exact-rational tests, e535; the §10.5 and §10.6 reviews HOLD WITH CAVEATS). Not LEAN.* If g ≠ 0 is algebraic and has a conjugate s with |s| < 3/4, then no two distinct words with equal length and equal total merge exactly at g. The radius is sharp.

Its pieces, with their own labels:
- **Lemma 10.1** (PROVED (paper), reviewed): |s| < 3/5, or 0 < s < 3/4, excludes merges.
- **Proposition 10.4** (PROVED (paper), reviewed HOLDS): a real conjugate with |s| ≤ 3/4 excludes merges.
- The non-real conjugates with 3/5 ≤ |s| < 3/4 are covered by a computer-assisted separation argument (e503, made rigorous by e535), with the two-part corner Lemma 10.6 (A), (B) next to the real axis (PROVED (paper) plus a finite inequality check), plus an e503 cover of the band 0.7499 ≤ |s| < 3/4.

*The idea of Lemma 10.1, in one paragraph.* Read the word from its end. W(u)(s) = 3^{L−1}[1 + Σ_{k≥1} 3^{−k} s^{n_k}], with exponents n_k strictly increasing. After stripping common last letters, a merge forces the first term where the words differ, of size |s|^a, to be balanced by tails of total size at most |s|^a·4|s|/(3 − |s|). That is smaller than |s|^a when |s| < 3/5. On the positive real axis all the tail terms of one word are positive, and the bound improves to s < 3/4. The rest of the theorem fights for the gap between 3/5 and 3/4 off the real axis.

**Corollary IV.4.4 (the annulus).** *Label: the annulus is computer-assisted (it inherits Theorem IV.4.3's label); "no real root with |s| ≥ 4" is PROVED (paper); reviewed (HOLDS WITH CAVEATS).*

  Z lies in the closed annulus 3/4 ≤ |s| ≤ 4,

and both radii are sharp. *Proof.* Inner radius: Theorem IV.4.3 with g = s. Outer radius: apply s ↦ 3/s (Proposition IV.4.2). "Closed": the strict theorem does not exclude non-real points with |s| = 4 exactly. ∎

**Corollary IV.4.5 (the real norm-3 points are collision-free).** *Label: PROVED (paper); reviewed.* For b ≡ 1 mod 3 with b² > 12 and b ≠ 4, the roots of x² + bx + 3 carry no exact merges. *Proof.* The conjugate of smaller modulus is s = (−b ± √(b² − 12))/2; b = −5 gives s ≈ 0.697 ∈ (0, 3/4), b = 7 gives s ≈ −0.459 with |s| < 3/5, and |s| decreases as |b| grows. ∎ So on the norm-3 family only E1 (b = 1) and b = −2 carry renewal mass (I99).

**Why 3/4 is sharp: two families.** *Label: family equations and rates PROVED (paper) and VERIFIED (sympy, 60-digit mpmath); reviewed HOLDS.*
- **Family A**, u = (N, 1^m, 2), v = (1^m, N + 1, 1): a positive real root 3/4 + δ with δ ≈ ¼[(3/4)^{N+1}(1 − 4^{−m}) + (9/16)4^{−m}], so both N and m must grow.
- **Family B**, u = (3, 2^m, 1, 1), v = (1, 1, 2^m, 3): a negative real root −3/4 − δ_m with δ_m ≈ (117/1024)(3/16)^m. (At m = 0 this is the pair of the "Try it by hand" box, whose roots are −1 and −3; as m grows, a root slides in toward −3/4.) Family B's polynomial is self-dual, so its roots near −3/4 and near −4 come in pairs s, 3/s.
- **CORRECTION (review):** at even T the root of least modulus does not always come from family B (at T = 14 it comes from (1, 2⁵, 3) | (4, 2⁴, 1, 1), root −0.7500353). "The least modulus is always a negative real root" holds in the data; "always family B" does not.

**Where the mass is: the ring |s| = √3.** *Label: the identity is PROVED; concentration is INFERENCE.* For a pruned pair (different last letters, as in Definition IV.4.1), a normalized D (strip the power of x, divide out (x − 1) as often as exact, make it monic), the constant term is ±3^{L−2}, so the product of the root moduli is 3^{L−2}. **CORRECTION (review):** the mean of log|s| being about ½ log 3 is forced by the pairing s ↔ 3/s and says nothing about concentration. What the data show (VERIFIED): the fraction of roots with 1.65 < |s| < 1.82 grows, 15.2 %, 15.8 %, 16.4 % at T = 13, 14, 15, and the fraction with 0.95 < |s| < 1.05 falls, 4.5 %, 4.2 %, 3.9 %. That the root measure concentrates on |s| = √3 as T → ∞ is INFERENCE. **Update (2027-01-02): PROVED (paper, reviewed) for the pair-weighted measure** (drafts_ring, e547, e549). Count each pair's roots with multiplicity and average over pairs: the fraction outside any fixed annulus around |s| = √3 is O(δ^{−1}√(log T/T)). The proof is a routine corollary of a published zero-counting bound (Hughes–Nikeghbali 2008, a two-sided Jensen count) plus one observation: after rescaling by √3 the log-coefficients of D form a random-walk bridge, so their spread is O(√T). The radius √3 is the mean letter 2 of a random composition. Pairs of length αT have their own ring at 3^α. Monte Carlo: 85 % of roots within 10 % of √3 at T = 240. This does not cover the set of distinct points, nor the data above, which count distinct polynomials.

**Soft features (VERIFIED at T ≤ 15 unless said otherwise).**
- *The hole reaches 3/4 only along the real axis.* Within distance 0.18 of ±3/4 every root is real (T = 13, 14, 15). The least modulus of a non-real root is 0.86523, 0.86368, 0.86333 at T = 13, 14, 15, near s ≈ −0.475 + 0.721i. A direction-dependent no-merge radius r(φ) > 3/4 for φ ∉ {0, π} was a CONJ. **Update (2027-01-02):** it is now PROVED (paper, reviewed) on the imaginary axis and on a sector, see Homework IV.6.
- *Atoms.* The heaviest points are −1 and its image −3, then ±i√3, √3e^{±5πi/6}, ±√3 (T = 14). E1 is a modest atom (283 polynomials vanish there at T = 14).
- *Holes at two atoms.* Around √3e^{5πi/6} (a root of x² + 3x + 3) no other root of Z_14 lies within 0.016. The rule "holes sit at 3-adically ramified points" is REFUTED (x² − 3x + 3 has no hole). The second hole is at a root of x² + 3 (nearest other root 0.004 away, ratio 0.60). Both holes are unexplained.
- *Admissible points* (T ≤ 12). Among the 92,935 irreducible factors with total ≤ 12, 30.5 % have a root ≡ 2 mod 3 in ℤ₃. The heavy atoms x² + 3, x² + 3x + 3, x² − 3, x² + x + 1, x + 3 are not admissible; x + 1 and x² + x + 3 are.
- *Connectedness.* Pixel components merge as T grows; that the closure of Z is connected is INFERENCE.

**The pictures (paper/figs, computed by e508; where each would go).**
- `e508_Z15_full.png` (at the start of this lecture). The whole of Z_15 as a log-density cloud, with the circles |s| = 3/4, 1, √3, 4 drawn. In words: a thick ring, brightest along the circle |s| = √3, where E1 and the root of x² − 2x + 3 are marked; a white disc in the middle whose lumpy edge sits near |s| ≈ 0.86 to 1, with the circle 3/4 drawn strictly inside it; a lumpy outer edge near |s| ≈ 3 to 3.5, well inside the circle 4; and one thin bright line along the real axis that reaches in to ±3/4 and out to ±4. Concentric arcs are visible around −1 and around −3.
- `e508_Z15_inner.png` (next to Corollary IV.4.4). The inner part, |Re s| ≤ 1.9.
- `e508_Z15_zoom_p34.png` and `e508_Z15_zoom_m34.png` (next to the two families). The real spikes at +3/4 (with the point 1) and at −3/4: near ±3/4 there is nothing off the line.
- `e508_Z15_zoom_m4.png` (next to Proposition IV.4.2). The outer spike at −4, the image of the −3/4 spike under s ↦ 3/s.
- `e508_Z15_zoom_boundary.png` (soft features). The inner edge at arguments 60° to 75°, made of clusters of sub-clusters ("cauliflower").
- `e508_Z15_zoom_hole.png` (soft features). The empty disc around the root of x² + 3x + 3.
- `e508_Z15_zoom_m1.png` (soft features). The arcs around −1.
- `e508_admissible_T12_adm.png` and `e508_admissible_T12_nonadm.png` (admissible points). Roots of the irreducible factors with total ≤ 12, with and without a root ≡ 2 mod 3 in ℤ₃.

**Relatives (SOURCED from memory, not re-checked).** The picture resembles the Barnsley and Harrington set (roots of power series with coefficients in {−1, 0, 1}; Bousch proved it connected) and Odlyzko and Poonen's roots of 0/1 polynomials. The structural differences (PROVED as reformulations, drafts_collision_locus §4): here the weights decay with the *index* of a term, not with its exponent; the two maps z ↦ 1 + xz, z ↦ 1 + yz have contraction ratios in the fixed proportion 3, which is why the symmetry is s ↦ 3/s and not s ↦ 1/s; and only codings of the same type (same (L − 1, E)) are compared, because the probability weight depends only on the type.

**The honest negative lesson: the picture does not predict thresholds.** Before looking, the geometry worker wrote down a test (drafts_collision_locus §5): *points whose conjugates sit in denser parts of Z have higher θ_c.* Over 12 algebraic points with certified θ_c^(4), the registered Spearman correlation was ρ = +0.613, one-sided p = 0.019: **PASS as registered.** But it does not survive the obvious confound.
- Degree: ρ(degree, θ_c^(4)) = −0.83, and a within-degree permutation test gives p = 0.38 (reviewer).
- Real conjugates sit on the dense real filament, which inflates the density at low-degree points.
- On the 8 points of P2 (best available θ_c values; partly overlapping P1: D4, R5 and x²−2x+3 are in both) the correlation was ρ = −0.05 (p = 0.56): no replication.
- *The structural reason (reviewer; INFERENCE).* Z is exactly 3/s-invariant, and the table at the 3/s-image of a point is the transpose of the table at the point (Theorem IV.2.2). The weight X^L Y^E is not symmetric, so the renewal threshold of a table changes under transposition. A mirror-invariant feature of Z therefore sees identical data for tables with different renewal thresholds, which makes it an **unlikely predictor of θ_c**. A geometric predictor should break the symmetry, for example by weighting each collision by its grade (L, E); the natural predictor is the (L, E)-graded merge table itself.
  - Example, VERIFIED for all grades with T ≤ 17 (Chapter IV review). R5 = x³+4x²+3x+3 and shell-2 = x³+4x²+3x+9 have transposed graded tables, hence equal total merge counts, but numerical θ_c 0.512 against 0.530 (e336, depth 16).
  - They are *not* 3/s-images of each other: s ↦ 3/s sends R5 to x³+3x²+12x+9. The transposition is realized by the path complement, i.e. word reversal followed by the mirror. ~~This is unexplained.~~
  - **Update (2027-01-02; drafts_two_variable, reviewed HOLDS WITH CAVEATS).** Promote 3 to a variable t. The smallest R5 merge lies on the curve F₁ = x³ + (1+t)x² + tx + t (R5 at t = 3; note 4 = 1 + t). The path complement acts on (x, t) by (x, t) ↦ (x/t, 1/t), and t³F₁(x/t, 1/t) = x³ + (1+t)x² + tx + t² is shell-2 at t = 3. Complement, reversal and mirror form a Klein group of monomial maps on (x, t), and only the mirror keeps t = 3, which is why no one-variable argument sees this symmetry. If both points have only the merges forced by their curves ("saturated"), their tables are transposed (PROVED (paper), nearly tautological). Saturation is VERIFIED for T ≤ 20 and CONJ beyond, with no known reason. So the roots do carry the symmetry, but as points of a two-variable collision curve (INFERENCE; one admissible instance).

> **In plain words.** All exact collisions, over all algebraic parameters, sit in a ring between radius 3/4 and radius 4, mirrored in the circle of radius √3. The inner edge 3/4 is a computer-assisted theorem; in the data (T ≤ 15) it is approached only along the real line (the non-real radius ≈ 0.863 is CONJ). The ring is beautiful, but where a point sits in it is unlikely to tell you how dangerous that point is for the measure (INFERENCE): the ring forgets which word is longer, and the measure does not.

**Exercise IV.4.a (easy).** Redo the factorization of D for (3, 1, 1) | (1, 1, 3) and check that the root set {−1, −3} is mapped to itself by s ↦ 3/s.

**Exercise IV.4.b (easy).** Normalize D for (1, 2, 2) | (3, 1, 1): strip x, divide by (x − 1), and check that the constant term is 3^{L−2} = 3 and that both roots have modulus √3.

**Exercise IV.4.c.** Use Lemma 10.1(ii) to show that the roots of x² − 5x + 3 carry no exact merges. (Its small root is (5 − √13)/2 ≈ 0.697.)

---

### Lecture IV.5. The state machine

> **Mental preparation.** To add two long numbers by hand you do not keep the whole sum in your head; you keep one carry digit and move left. Comparing two words is similar. Read both words from the start, one step at a time, and keep only what the future needs to know: how far apart the two staircases are, and a normalized "carry" that records the weighted difference so far. That pair of numbers is a state, and a pair of words is a walk on states. Collisions are walks that come back home to the state (0, 0). This lecture asks how big the map of states is. If the useful part of the map were finite, everything would reduce to a finite matrix.

**The letter machine (δ, F).** *Label: PROVED (paper) (e1_theory Lemma 2.1); reviewed.* For two words read one letter of each at a time, let δ be the gap between their partial sums and F the normalized carry F_l = Δ_l g^{S′_l}/3^l ∈ K (S′_l = b₁+…+b_l; e1_theory §2 writes S′_{l−1} for this sum in its 0-indexed notation, see its §6 indexing CORRECTION), where Δ_l is the weighted difference of the first l terms. The step rule (e1_theory Lemma 2.1, in the form of I102) is

  δ′ = δ + a − b,  F′ = (g^b F + g^{−δ′} − 1)/3,

where a, b are the next letters of the two words. The pair survives to level n (same box mod 3^n) iff F stays 𝔭-integral. At E1 the surviving carries satisfy three bounds, one for each place of K = ℚ(√−11) (e1_theory Lemma 2.3, PROVED): bounded at 𝔭 (survival), bounded at 𝔭̄ in terms of the gap, and at ∞ drifting by b/2 − 1 per letter. Given in addition bounds |δ| ≤ D on the gap and |F|_∞ ≤ R, the set of states is finite (e1_theory Lemma 2.4, PROVED): this is counting points of the lattice O_K in a disc.

A return to (0, 0) after whole letters is a merged prefix followed by a fresh start, i.e. a concatenation cut. So the loops from (0, 0) that do not revisit (0, 0) in this machine are Chapter III's word first returns f, not the atoms of Lecture IV.3.

**The step machine (d, G).** *Label: PROVED (paper), elementary; the one-line derivation is given here. Source: drafts_merge_graph §1 (DRAFT: that note is not yet reviewed).* To see the atoms, read one *path step* of each path at a time. For two paths of the same length j put d = #R(p) − #R(p′) and G = D/m(p), where D = Π(p) − Π(p′) over the prefixes read so far and m(p) = x^{#R}y^{#U} is the weight of the current vertex of p. One more step (e, e′), with e = 1 for R and 0 for U, gives

  d′ = d + e − e′,  G′ = λ_e G + 1 − 3^{−d′},  λ_R = g/3, λ_U = g.

*Derivation.* The new vertex of p has weight m·x or m·y, so dividing the old difference by the new weight multiplies G by 1/x = g/3 or 1/y = g. The two new vertex weights differ by the factor 3^{−d′}, since x/y = 3 and the two paths have the same length. ∎

The prefixes are merged exactly when (d, G) = (0, 0). So merged pairs are walks from (0, 0) to (0, 0), and the irreducible pairs B (RR, UU and B₀) are exactly the walks that do not visit (0, 0) in between. A common step RR or UU from (0, 0) returns at once: d′ = 0 and G′ = 0 + 1 − 1 = 0.

> **Try it by hand.** Run the smallest irreducible at E1, p = RURU (from (1, 2, 2)) against p′ = UURR (from (3, 1, 1)), using g² = −g − 3.
>
> | step | letters | d | G |
> |---|---|---|---|
> | 0 | | 0 | 0 |
> | 1 | R, U | 1 | 0·(g/3) + 1 − 1/3 = 2/3 |
> | 2 | U, U | 1 | g·(2/3) + 2/3 = (2g + 2)/3 |
> | 3 | R, R | 1 | (g/3)(2g + 2)/3 + 2/3 = (2g² + 2g + 6)/9 = 0 |
> | 4 | U, R | 0 | g·0 + 1 − 1 = 0 |
>
> At step 3 the carry G vanishes but the gap is d = 1, so this is not a visit of (0, 0); the only visit is at the end. The algebra at step 3 is exactly g² + g + 3 = 0. (The table was rechecked in exact arithmetic for this draft.)

**Reading off the support.** Which contents (a, b) occur among the atoms? The content of a long walk is dominated by the loops (cycles of states) it goes around. If the map has a cycle whose steps are, say, 6 R against 2 U, a walk can go around it m times and produce atoms with b/a close to 1/3. So the **support of B₀ is governed by the extreme cycle means of the interior graph** (states reachable from (0, 0) and co-reachable to (0, 0), with (0, 0) removed). (I102; the principle is INFERENCE, the examples below are exact.)

**Fact IV.5.1 (the support cone is false).** *Label: explicit counterexample, rechecked exactly by the referee and in the LOG, recomputed once more for this draft. Source: drafts_E1a_B0, CORRECTION block and review.* An earlier draft guessed that every atom at E1 has content with a + 1 ≤ 2b and b + 1 ≤ 2a (a cone). It is false. The pair

  u = (3,1,4,2,1,2,1,2,1,1,1,1,1,2,2,1,1,1,1,1,1),
  v = (1,2,1,1,1,1,2,2,1,1,1,2,2,1,1,1,2,4,1,1,2)

has L = 21, T = 31, content (20, 10), merges at E1 and has no proper merged prefix. Here a + 1 = 21 > 2b = 20. Its mirror has content (10, 20). Moreover there is a **pumpable family** of atoms with slope b/a → 1/3: an entry, then the cycle [(1,1)³(2,1)(1,2)(2,2)]^m of letter pairs, then an exit; VERIFIED by the referee of drafts_E1a_B0 (m = 0..5, and a permuted cycle fails to merge); the entry and exit words are not recorded in the repo and were not recomputed for this draft. The cycle's first word has letters 1, 1, 1, 2, 1, 2: 6 letters of total 8, i.e. 6 R against 2 U, mean letter 4/3.

~~The violations occur only at a + b ≥ 30~~ **CORRECTION (2027-01-02, reviewed exhaustive check):** the first violations are at a + b = 27, 160 atoms of content (18, 9) and their mirrors; every shell a + b ≤ 25 is complete (no atom outside the cone there). So the window computations of Lecture IV.3 are unaffected, and every shell-truncated threshold is still a rigorous lower bound for θ_B.

**The open question, and what its answer would give.** *Label: OPEN as posed in I102.* Is the set of interior states (reachable from (0, 0) and co-reachable to (0, 0)) finite on the region that matters? If it were, B₀ would be the first-return series of a finite graph: a rational function along rays, given by a finite transfer matrix, and θ_B would be exactly computable. CONJ E1-a would become a question about one explicit number. The bounds of e1_theory Lemma 2.3 control the 𝔭 and 𝔭̄ sizes of a state, so the question is whether merges force a bound at ∞.

> **Stop press (DRAFT, not yet reviewed: drafts_merge_graph.md, e540, 2027-01-02).** A note written the same day claims the answer is **no**. Its claims, with the labels it gives them; none of this has been read by a referee yet.
> - On every walk from (0, 0) to (0, 0), H = 3^{d⁺}G lies in 2ℤ[g], and for d ≠ 0 it satisfies a residue condition at 𝔭 and at 𝔭̄; the mirror maps co-reachable states to reachable ones (PROVED (paper) in the note). There is no archimedean constraint.
> - **Its Theorem 3.1** (computer-assisted, exact arithmetic, in the note): at E1 and at b = −2, for d ∈ {−1, 0, 1}, *every* state allowed by these local conditions is reachable and co-reachable. So the interior state set is infinite, and unbounded at the complex place already at d = 0. The control g = −1 is the opposite: there the set at each fixed d is finite (2^{|d|} states), infinite only along d.
> - Pure RR loops and pure UU loops never lie on a merge (PROVED (paper) in the note). This would explain the "no pure (1,1) loops" of I102.
> - On finite boxes of states the cycle R-fractions lie in exactly [1/4, 3/4], i.e. support slopes 1/3 and 3, attained by the pumpable cycle above and its mirror (VERIFIED on boxes; CONJ for the infinite graph).
> - Truncating in state space instead of in length still gives lower bounds for θ_B, summed over all lengths; the largest box gives θ = 0.563631 (VERIFIED, floats; the certificate run was pending when the note was written). If it holds up, it lies above the extrapolated value 0.5634 of drafts_E1a_B0.
>
> If the review confirms Theorem 3.1, finiteness fails, the route "finite matrix, hence exact θ_B" is closed, and E1-a becomes a recurrence question for an infinite graph. Until then, treat everything in this box as DRAFT.

> **In plain words.** Two words read side by side are a walk of a small machine whose state is a gap and a carry. Collisions are walks that come home; atoms are walks that come home only at the end. The shape of the set of atoms is set by the loops the machine can run around, and one such loop already kills the cone that was guessed. Whether the useful part of the machine is finite is the key question; a fresh draft says it is infinite, and that claim is waiting for a referee.

**Exercise IV.5.a (easy).** Run the step machine on (2, 2, 2) | (4, 1, 1) (paths URURU and UUURR) and find the two visits of (0, 0). (Answer: after step 1 and after step 5.)

**Exercise IV.5.b (easy).** For the (20, 10) pair, check L = 21 and T = 31 for both words, hence content (20, 10) and a + 1 > 2b.

**Exercise IV.5.c.** Show that from (0, 0) the letter RU leads to (1, 2/3) and the letter UR to (−1, −2).

---

### Lecture IV.6. Two worlds

> **Mental preparation.** Chapter II had two rulers: the ordinary size of a number, and its 3-adic size (how often 3 divides it). At −1 every collision is a tangent pair, a weighted seesaw that balances all moments up to degree k, and the question was how long such a seesaw must be. This lecture puts the answers side by side. The message is a clean split: everything that has been proved with ordinary inequalities sits just above 4k²; the true minimal spans pull away fast; and the only tool that has tracked the truth so far is the 3-adic one, the carries, used at many levels at once.

**The archimedean world (inequalities).** Recall M_3(k), the least span of a tangent pair of order k in base 3 (Definition II.1.1).

**Theorem IV.6.1 (the archimedean ladder).**
1. **Theorem C.** *Label: LEAN (`TangentPair.span_bound`, `TangentCheb.thmC`).* M_3(k) > 1 + 4/(1 − cos(π/2k)) ~ 3.24k².
2. **Theorem C⁺.** *Label: LEAN (`TangentCPlus.M3_cplus`, `cplus_q`; audit HOLDS).* M_3(k) ≥ 4k² + 3; in base q ≥ 3, N > 2 + 2(q − 1)k². The Chebyshev test polynomial is stretched over [1, N − 1] instead of [1, N]; this is allowed because every point below the top level is at most N − 1, while the top dipole sits at N and N − 2.
3. **C⁺⁺.** *Label: PROVED (paper); reviewed (HOLDS WITH CAVEATS; the referee made the asymptotics rigorous); the table of N*(k) VERIFIED in exact fractions.* With the exact jump J_k(s) = T_k(1 + s) − T_k(1 − s), M_3(k) ≥ N*(k) := min{N : J_k(2/(N − 2)) < 1}. N*(k) = 4k² + 3 for k ≤ 9; for every k ≥ 10, N*(k) ≥ 4k² + 4 (PROVED (paper)); for example N*(10) = 404 and N*(200) = 160445. Since J_k(s) ≤ cosh v − cos v with v = k√(2s) for all k, N*(k) = (4/v*²)k² + O(1), where cosh v* − cos v* = 1 and 4/v*² = 4.01105….

**Proposition IV.6.2 (the one-polynomial ceilings).** Consider every argument that uses one test polynomial, the top dipole, and the lower levels only through a mass budget. Every tangent pair with top gap 2 gives a feasible point of such a relaxation (gap ≥ 4: Theorem C already exceeds these spans), so its least feasible span is both a lower bound for M_3(k) and the ceiling of the method.
1. *Pure budget* (side totals < 1/2; or free signs; or a per-point box of 1/2). *Label: computer-assisted (exact certificates at k = 15, 20); reviewed.* At k = 15 and 20, dropping either the parity signs or the 1/3 box makes the relaxation feasible at N*(k) (exact certificates), and C⁺⁺ excludes N < N*(k). So there the ceiling of this class is exactly N*(k), and the stretched Chebyshev polynomial of C⁺⁺ is sharp for it. Float scans at k = 30, 40, 50 give N*(k) + 1 (VERIFIED only).
2. *Parity-signed masses and a per-point box of 1/3* (each lower point carries at most one level, of weight at most 1/3 of the top). *Label: k = 2..5 computer-assisted (exact rational certificates; reviewed HOLDS WITH CAVEATS); k = 10, 15, 20, 30 computer-assisted (exact: dual certificates for infeasibility, exact vertex reconstruction for feasibility; reviewed).* The ceiling is exactly 4k² + 3 for k = 2..5 and exactly 404, 906, 1608, 3616 at k = 10, 15, 20, 30 (against N* = 404, 905, 1607, 3612). Hence **every base-3 tangent pair of order 15, 20, 30 has span ≥ 906, 1608, 3616** (PROVED, computer-assisted, exact), which beats C⁺⁺. The excess over N* looks like about 0.004k² (float scans, k = 30, 40, 50: +4, +6, +10; VERIFIED float), and the constant of this class is plausibly about 4.015 (INFERENCE).

**CORRECTION (drafts_parity_bound, C⁺⁺ review).** An earlier reading said that 4.01105 is the asymptotic constant of the whole one-polynomial method and that parity is "inert" as an inequality beyond k = 5. Both are retracted: at k = 15 and 20 the parity-signed relaxation is infeasible at N*(k) only because of parity and the 1/3 box *together* (dropping either makes it feasible, exact certificates). What stands (INFERENCE): parity used as an inequality is worth only a little, and cannot reach the relaxation constant 4.4. Two older CORRECTIONs also stand: Proposition II.3.3 (the Markov ceiling) holds only for test polynomials bounded on all of [1, N]; and e536's binomial-basis LP is numerically wrong for k ≥ 15 (it reported feasibility at N = 880, below the Lean bound 903).

**Parity as an inequality is worth little.** *Label: the mechanism PROVED (paper); the numbers VERIFIED (local-optimizer feasible points).* The real optima use two tricks: a point shared by two levels with charge 3^i + 3^j, and "twin" levels shifted by 1 with the same sign. Level-wise parity (Lemma II.1.2) forbids both, but shifting one point by 1 repairs them at O(1) cost. The parity-constrained real relaxation has spans 8.0, 20.04, 40.35, 70.02 for k = 1..4, against 7.5, 19.57, 39.57, 69.2 without it. In the one-polynomial LP, parity plus the box adds about 0.004k² (above). Both gains are tiny next to the 80 units the truth needs at k = 4.

**The table (the two worlds side by side).**

| k | Thm C | C⁺ | parity + box ceiling | real relaxation | integer points, even gaps, free signs | M_3(k) |
|---|---|---|---|---|---|---|
| 1 | 6 | 7 | 8 | 7.5 | 8 | 8 |
| 2 | 15 | 19 | 19 | 19.57 | 20 | 21 |
| 3 | 31 | 39 | 39 | 39.57 | 56 | 63 |
| 4 | 54 | 67 | 67 | 69.2 | > 88 | 149 |
| 5 | 83 | 103 | 103 | 109.8 | | ≥ 201 |

Labels, column by column:
- Theorem C and C⁺: LEAN.
- Parity + box ceiling: computer-assisted for k = 2..5 (exact certificates). At k = 1 the value 8 is Proposition 2.2 of drafts_parity_bound (PROVED (paper), reviewed HOLDS: C⁺ plus a parity count).
- Real relaxation: numerical feasible points, about 4.4k² (Heuristic, from numerics, Lecture II.3).
- Even gaps, free signs: VERIFIED (exhaustive DFS); at k = 2 the value 20 is also PROVED (computer-assisted, exact) with real midpoints (Proposition 4.2 of drafts_parity_bound).
- M_3(k): M_3(1) = 8 is LEAN (`TangentLucas.Mq1`); M_3(2) = 21 and M_3(3) = 63 are VERIFIED (exhaustive); M_3(4) = 149 is VERIFIED (exhaustive, two independent searches, reviewed HOLDS) with the upper bound LEAN (`TangentM34.M34_le`); M_3(5) ≥ 201 is VERIFIED (independent exact-carry search).

> **Read the table across.** Up to the ceiling column every number is a theorem about inequalities, and they all sit at about 4k². The real relaxation (points allowed anywhere, not only at integers) is only about 10 % higher, about 4.4k². The integer truth leaves both behind from k = 3 on: 63 against 39.57, 149 against 69.2. Between them sits a column that keeps integer points and even gaps but frees the signs: it already recovers most of the excess (56 of the 63 at k = 3). Integrality, not inequality, is doing the work (INFERENCE).

**The 3-adic world (carries).** Recall the carry of Lecture II.6: cut the balance equation (★) at a level and add up the levels below the cut.

**Lemma IV.6.3 (carry integrality, level by level).** *Label: PROVED (paper) (drafts_m34, rule (R1)); reviewed (HOLDS).* For every L ≤ t and j ≤ k, 3^{L+1} divides the partial sum T_j^{(≤L)} of (T_j) over the levels 0..L. *Proof.* Since T_j = 0, T_j^{(≤L)} = −Σ_{i>L} 3^i(…), and every term on the right is a multiple of 3^{L+1}. ∎

The two special cases are old friends: j = 0 is parity coupling (Lemma II.1.2, LEAN `TangentPair.parity_coupling`), and L = 0 is Theorem F (the first gap is a multiple of lcm(2, 3^s), LEAN `TangentLucas.thmF`).

> **Try it by hand.** The order-1 pair (1, 5) | (7, 1) has partial sums x = (1, 6), y = (7, 8). With c_j(n) = (−1)^n C(n, j): at level 0, T_1^{(≤0)} = c_1(1) − c_1(7) = −1 + 7 = 6, divisible by 3, which is the lemma with j = 1 = k. T_2^{(≤0)} = c_2(1) − c_2(7) = 0 + 21 = 21 is also divisible by 3, but the lemma does not promise this (j = 2 > k; here it holds only because T_2 = −18 is). Adding level 1 with weight 3: T_1 = 6 + 3(6 − 8) = 0 and T_2 = 21 + 3(15 − 28) = −18. The carry 6/3 = 2 is the integer handed up from level 0 to level 1. This is the table of Lecture II.1, read as column addition.

**Fact IV.6.4 (the carry search found M_3(4)).** *Label: VERIFIED (exhaustive over all lengths; two independent searches with identical node counts at span 150; reviewed HOLDS). Upper bound LEAN (`TangentM34.M34_le`).* A depth-first search that builds a pair level by level from the bottom, prunes by Lemma IV.6.3 at every level, and stops at closure, finds no order-4 pair of span ≤ 148 and exactly three of span 149 (differing only in a free tie level). The bottom-up 3-adic search is much smaller than a top-down archimedean one: at k = 4 and span 100, 1.8·10⁶ nodes against 1.8·10⁷ (drafts_m34 §5).

**Barrier (B3), recalled.** *Label: PROVED (Lecture II.5) for the O_k(3^m) part; the O(m) ladder for k ≤ 3 is VERIFIED.* Congruence arguments at a fixed 3-adic precision are capped. For every k, congruences to 3-adic precision m are satisfied at span O_k(3^m) (Proof, Kummer). For k ≤ 3, truncations of infinite 3-adic pairs, e.g. (1, 4, 2, 2, …) | (7, 2, 2, …) at order 2, satisfy them at span O(m), namely 2m + O(1) (the ladder is VERIFIED, e491). So an argument that looks only at a bounded number of levels cannot force a large span.

**INFERENCE (the reading of the two worlds).** A bound M_3(k) ≥ Ck² with C > 4.4, let alone CONJ E (M_3(k) ≥ c^k), must use the carry congruences at many levels at once. One test polynomial with a budget stops at 4.01105k² + O(1), and with parity and the box plausibly near 4.015k² (Proposition IV.6.2); congruences at a fixed depth stop at (B3). (drafts_parity_bound §0 item 4 and its CORRECTION, §7; Lecture II.5.)

> **In plain words.** The ordinary ruler has been pushed about as far as one test polynomial can go: a little above 4k². The truth is far above it. The 3-adic ruler, used as column addition with carries at every level, is what found the exact values, but nobody yet knows how to turn it into a proof of a lower bound.

**Exercise IV.6.a (easy).** For the order-2 pair with partial sums x = (1, 12, 19), y = (7, 20, 21), check that T_j^{(≤0)} is divisible by 3 and T_j^{(≤1)} by 9 for j = 0, 1, 2. (Answer: (0, 6, 21) and (0, −18, −351).)

**Exercise IV.6.b.** Explain in two sentences why an integer-valued test polynomial that is at most 1 in absolute value at all the points of a pair can only take the values −1, 0, 1 there, and why this means integrality must enter through the carries rather than through the test function (barrier (Bint) of Lecture II.5; the conclusion there is labelled Heuristic).

---

### Lecture IV.7. What the geometry might be

> **Mental preparation.** This lecture is different. Everything in it is SPECULATION or an open question, and it is labelled that way. We have seen one set of objects, colliding pairs of words, from six directions. It is natural to hope that these are shadows of one geometric object. We do not know such an object. The point of the lecture is to list what it would have to do, so that a reader can recognise it, or rule candidates out.

**The views we have** (each is a summary of a labelled result above):
1. *Grid.* Pairs of staircases with equal weighted footprints (IV.1). Equivalently, two codings of the same type for the pair of maps z ↦ 1 + xz, z ↦ 1 + yz, with x/y = 3 (drafts_collision_locus §4, a reformulation).
2. *Group.* A homomorphism φ_g from {R, U}* into Γ_g = ℤ² ⋉ ℚ(g); collisions are pairs with equal image, atoms are the free basis of the set of such pairs (IV.3).
3. *Mirror.* An anti-automorphism τ exchanging concatenation and gluing, and g with 3/g (IV.2).
4. *Plane.* The locus Z inside the annulus 3/4 ≤ |s| ≤ 4, symmetric under inversion in the circle |s| = √3 (IV.4).
5. *Three places.* States in O_K[1/3], seen by 𝔭, 𝔭̄ and ∞ (IV.5). Forward R-steps expand at 𝔭, U-steps contract at 𝔭̄, and at ∞ R contracts while U expands, so no place contracts both letters (drafts_merge_graph §2, DRAFT).
6. *Seesaw.* At −1, tangent pairs as a rank-weighted Prouhet, Tarry and Escott problem, seen by an archimedean and a 3-adic ruler (IV.6).

**SPECULATION.** These may be views of one object that carries both the (L, E) grading and the carries. Any candidate must at least:
- carry the grade (L, E), because the probability weight X^L Y^E depends only on it;
- *break* the mirror exactly the way X^L Y^E breaks it, because mirror-invariant features are unlikely to predict thresholds (IV.4, INFERENCE);
- see the carries at all levels, because the inequality world stops a little above 4k² (IV.6);
- explain why −1 is critical (a square-root singularity of K at −1: drafts_E1a_B0 §4.1, DRAFT paper sketch plus VERIFIED) while E1 may not be (INFERENCE, weakly supported, reviewer caveats in drafts_E1a_B0).

**Precise questions** (all open; labels as in the sources).
1. Does the root-counting measure of Z_T concentrate on |s| = √3 as T → ∞? (INFERENCE from T ≤ 15.)
2. Is there a direction-dependent no-merge radius r(φ) > 3/4 for non-real directions, with r(φ) → 3/4 only at φ = 0, π? (CONJ; data about 0.863.)
3. Is the closure of Z connected? (INFERENCE.)
4. Why are there holes at the roots of x² + 3x + 3 and (weaker) x² + 3, but not at x² − 3x + 3? (VERIFIED, unexplained.)
5. Is there a natural weighting of Z by (L, E) whose local density at a point tracks θ_c there? (Open; suggested by the reviewer of drafts_collision_locus.)
6. What are the exact extreme slopes of the support of B₀? (Boxes say 1/3 and 3: VERIFIED on boxes, CONJ; DRAFT source.)
7. Is the renewal root at E1 strictly inside the domain of convergence of B₀, so that θ_B is a pole and not a branch point? (INFERENCE, weakly supported; the box spectral radii of drafts_merge_graph §7 do not settle it.)

> **What to take away from Chapter IV.** Collisions are pairs of staircases with equal weighted footprints. A reflection of the grid maps collisions at g to collisions at 3/g, and at E1 this is a true symmetry. Collisions factor uniquely into atoms, the atoms are mirror symmetric, and using them improves the certified ranges at E1 and at the second norm-3 point. In the complex plane all exact collisions sit in a ring from 3/4 to 4 (computer-assisted), but the ring is unlikely to predict thresholds (INFERENCE), because it forgets which word is longer. The comparison machine has a state space whose finiteness would make everything computable; a fresh draft says it is infinite. At −1, one-polynomial inequality arguments stop a little above 4k² (exact ceilings for k ≤ 30; INFERENCE beyond), and only the carries have kept up with the truth.

---

## Homework IV (open problems)

1. **The state graph (I102).** Settle, for the step machine (d, G) at E1, whether the interior state set is finite on the region that matters. A draft (drafts_merge_graph, e540, not reviewed) claims it is infinite, with a computer-assisted proof for d ∈ {−1, 0, 1} and a conjecture (CONJ A there) for every d. Review that claim; prove that d is unbounded on merges; and determine the exact extreme slopes of the support of B₀ (conjectured 1/3 and 3). **Update (2027-01-02), reviewed (drafts_merge_slopes):** *d is unbounded on merges* is PROVED (paper): the block UU·RR returns a state (d, 0) to (d′, 0) because g² + g + 3 = 0, giving a ladder of irreducible merges with any maximal gap. *The conjectured slopes 1/3 and 3 are false* (computer-assisted, exact): pumpable cycles at gaps −9, 14, −83, 73 give slopes tending to 1/4, 1/5, 1/6, 1/8, and by the mirror 4 to 8; an explicit atom of content (3672, 873) has slope 0.238. Rigorous bound (PROVED (paper)): every atom has a ≤ 4b² − b − 3 and b ≤ 4a² − a − 3, so every row of B₀ is finite. New CONJ: the extreme slopes are 0 and ∞.
2. **E1-a through the exact series.** Prove θ_c(E1) = θ_B, or find θ where non-merging pairs alone make Q_n(E1) grow. A concrete first step: compute θ_B rigorously to within 10⁻⁴. Candidate routes: finite boxes of states, which give lower bounds over all lengths (drafts_merge_graph §4, DRAFT), and the same-footing test on the open-excursion weights suggested by the referee of drafts_E1a_B0.
3. **Beat the relaxation with carries.** Prove M_3(k) ≥ Ck² for some C > 4.4. An argument with one test polynomial and a mass budget apparently cannot do it (INFERENCE: Proposition IV.6.2 puts that class near 4.01 to 4.02, with exact ceilings only for k ≤ 30); the proof must use the carry congruences of Lemma IV.6.3 at many levels. A test case: prove M_3(3) > 39.57 without exhaustive search. **Update (2027-01-02): test case solved** (drafts_m33_carries, e550; PROVED (paper), reviewed: the proof holds; an independent exhaustive search agrees). No order-3 pair has span 39 or 40, so M_3(3) ≥ 41 without exhaustive search. The tools: an exact form of the C⁺ test polynomial (a *deficit budget* that pins the top levels near the Chebyshev extrema), parity, Theorem F, and the two-sided carry bound of Lemma II.6.1. No carry congruence at a level L ≥ 1 is used, so this does not yet show that many levels are needed. The method breaks at span 41, and the case tree grows about 5 to 10 times per unit of span, so it gives no asymptotic constant. The main problem (C > 4.4) is open.
4. **Lean ports.** (a) The mirror identity (Theorem IV.2.2) and the symmetry at norm-3 points (Theorem IV.2.3): pure algebra. **Update (2027-01-02):** the path-level mirror identity and merge correspondence are LEAN (`TangentMirror`); still open in (a): the word↔path encoding, Lemma IV.1.2, the count form, and Theorem IV.2.3. (b) The free-monoid structure (Theorem IV.3.2) and the generating-function identities of Proposition IV.3.3. (c) Lemma 10.1 and Proposition 10.4 (elementary inequalities). (d) The symmetric certificate at the Lean window (7, 6), where it gives 0.5576 > 0.55. The obstacle: the block family is infinite, so a port needs an explicit finite list or a Lean renewal lemma stated for the rational form X/(1 − Y − B₀^W) (drafts_mirror_renewal §4, INFERENCE). (e) C⁺⁺ and the exact LP ceilings 906, 1608, 3616.
5. **A geometric object carrying (L, E).** Find a weighting of the collision locus by grade (L, E), or another geometric object, whose features break the mirror and predict θ_c at the known points (for example E1 0.564, D2 0.542, R1b 0.532, shell-2 0.530, and x² − 2x + 3 at least 0.514). Pre-register the test, as in Lecture IV.4, and control for degree.
6. **The non-real hole.** Prove a no-merge radius larger than 3/4 for conjugates away from the real axis (data: about 0.863 at T ≤ 15). Even r(φ) > 3/4 on one fixed sector would be new. **Update (2027-01-02), partly solved (drafts_imaginary_radius, e546; PROVED (paper), reviewed: no claim fails).** (i) A purely imaginary conjugate with |s| ≤ √3/2 excludes merges: split the exponents of 1 + G_u = s^d(1 + G_v) by residue mod 4; the binding case d ≡ 0 gives (4R² − 3)(R² + 1) ≤ 0. (ii) √3/2 is sharp for algebraic g, by *letter scaling* W_{mu}(x) = W_u(x^m): doubling every letter of family B turns its roots near −3/4 into roots near ±i√3/2. (iii) |arg s ∓ π/2| ≤ 0.08 and |s| ≤ 0.8 exclude merges (a perturbation of (i) with exact constants). (iv) Letter scaling gives r(πj/m) ≤ (3/4)^{1/m}. Still open: the true r(φ) (data: least non-real root 0.863 near arg 2.15), and sharpness of √3/2 at admissible g (the doubled family B gives no root ≡ 2 mod 3 for m ≤ 7; up to T = 14 only 2 of 203 imaginary-root factors are admissible, the least at 0.947, e553). **Update 2 (2027-01-02), reviewed (drafts_ray_radius, e554):** (v) r(π/3) = (3/4)^{1/3} = 0.9086, sharp (PROVED (paper); by letter scaling m = 3 of family B); (vi) on the rays 2π/3, π/4, 3π/4, π/6, 5π/6, r ≥ 0.905, 0.930, 0.9305, 0.917, 0.9025, all above √3/2 (computer-assisted, exact branch and bound); (vii) near-collisions 1e−8 off the rays π/4, π/6, 5π/6 lie below the letter-scaling bound, so that bound is probably not the robust radius there (INFERENCE). **Update 3 (2027-01-02), reviewed (drafts_imaginary_radius §6, e556):** admissibility is no obstruction. Splicing a pair with a 3-adic root ≡ 1 mod 3, a long common middle and family B, then doubling every letter, gives admissible irreducible even factors with imaginary roots within 8.4·10⁻³⁷ of √3/2 (m = 48; computer-assisted, exact, mod-p irreducibility certificates). So the admissible radius on the imaginary axis is in [√3/2, √3/2 + 8.4·10⁻³⁷], and equals √3/2 if the spliced polynomials stay irreducible for infinitely many m (CONJ).
7. **The ring.** Prove that the root-counting measure of Z_T concentrates on |s| = √3, or prove that the closure of Z is connected. **Update (2027-01-02):** concentration is PROVED (paper) for the pair-weighted measure (Lecture IV.4 update). Open: the measure on distinct roots, and connectedness.

---

## Source map for Chapter IV

Each boxed claim, where it comes from, and its label there. "Reviewed" means a fresh referee's verdict is recorded in the source.

| claim in this chapter | source | label |
|---|---|---|
| Setting; weight X^L Y^E by grade | course III.3; e1_theory §9.1 | PROVED (paper) |
| Def IV.1.1 (path, content, vertex sum) | drafts_mirror_renewal §1; e1_theory §9.2 | definition |
| Lemma IV.1.2 (merge iff equal vertex sums; factor g^{T−1}(g − 1)/2) | e1_theory Lemma 9.1 and §9.2 CORRECTION; course Lemma III.2.1 | PROVED (paper), reviewed HOLDS WITH CAVEATS |
| Def IV.1.3 (pairs over four letters, irreducible) | drafts_mirror_renewal §2 | definition |
| Fact IV.1.4 (smallest irreducible (3,1,1)\|(1,2,2)) | drafts_mirror_renewal §2, §3 | rows a = 0, 1 PROVED (paper); row a = 2 PROVED (computer-assisted, drafts_merge_slopes) |
| Def IV.2.1 (mirror τ, MacMahon conjugate reversed) | e1_theory §9.2 CORRECTION, §9.3; course III.2 | definition; Known (literature) |
| Thm IV.2.2 (mirror identity; c_{L,E}(g) = c_{E+1,L−1}(3/g)) | e1_theory §9.2 CORRECTION; drafts_mirror_renewal Thm 3.2 | PROVED (paper), reviewed; symbolic check on 300 words |
| Thm IV.2.3 (symmetry at x² + bx + 3) | e1_theory Thm 9.2 (§9.3) | PROVED (paper), reviewed; VERIFIED T ≤ 14 (reviewer T ≤ 15) |
| Prop IV.2.4 (concatenation R, gluing U, (uv)* = v* ⊙ u*) | drafts_mirror_renewal §1 | PROVED (paper), reviewed |
| mirror fails at −1 (5 vs 3) and at the cubic roots (12 vs 10) | e1_theory §9.2 CORRECTION; course III.2 | exact counts |
| plain reversal, rotation, swap fail (342 of 342) | drafts_mirror_renewal §3.1 | VERIFIED |
| f_{3,3} = 4, f_{4,2} = 0 | course III.2; drafts_mirror_renewal §3 | exact counts, explained by Prop IV.3.3 |
| X = Y only at θ = (3 − √3)/2; dual points have different θ_c | drafts_mirror_renewal Prop 4.1 remark; drafts_collision_locus review | PROVED (one line); reviewer's structural point |
| merge at −1 iff same parity pattern | drafts_mirror_renewal §3.1 | PROVED (paper), elementary |
| Lemma IV.3.1 (cocycle, unitarity) | drafts_mirror_renewal Lemma 1.1, Lemma 2.1 | PROVED (paper), reviewed |
| Thm IV.3.2 (free monoid on a bifix code) | drafts_mirror_renewal Prop 2.2 | PROVED (paper), classical (SOURCED from memory), reviewed |
| Prop IV.3.3 (K, H, H*, F) | drafts_mirror_renewal Prop 3.1 | PROVED (paper), reviewed |
| f_{3,E} = 2(E − 1) | drafts_mirror_renewal §3 | PROVED given row a = 2, now PROVED (computer-assisted, drafts_merge_slopes) |
| Prop IV.3.4 (first returns = last returns) | drafts_mirror_renewal Prop 2.3 | PROVED (paper), reviewed; VERIFIED T ≤ 15 |
| Thm IV.3.5 (B₀ symmetric) | drafts_mirror_renewal Thm 3.2 and review | PROVED (paper) in all degrees, reviewed HOLDS WITH CAVEATS; VERIFIED on tables |
| B₀ coefficient table (rows 2 to 5) | drafts_mirror_renewal §3.1 | VERIFIED (exact) |
| Prop IV.3.6 (same threshold, symmetric curve) | drafts_mirror_renewal Prop 4.1 | PROVED (paper), reviewed |
| Cor IV.3.7 (symmetric certificate dominates) | drafts_mirror_renewal Cor 4.2 | PROVED (paper), reviewed |
| Fact IV.3.8 (E1 (½, 0.56294], b = −2 (½, 0.51458]) | drafts_mirror_renewal §4 and review; e1_theory §5 table | computer-assisted (exact rationals), reviewed; not LEAN |
| Fact IV.3.8 update (E1 (½, 0.56361], b = −2 (½, 0.51621]) | drafts_merge_graph §4 and review; e540 | computer-assisted, reviewed; not LEAN |
| LEAN ranges 0.55 (E1), 0.5119 (b = −2) | course III.3; e1_theory §9.1, §10.2 | LEAN (`BetRenewE1Inf`, `BetRenewM2Inf`) |
| pointwise threshold table | drafts_mirror_renewal §4 | VERIFIED |
| θ_c(E1) ≈ 0.564; 0.563 to 0.565 | course III.3; drafts_E1a_B0 §5 | VERIFIED (numerics) / INFERENCE (extrapolation) |
| CONJ E1-a; θ_c ≥ θ_B; θ_B ≥ 0.562955; θ_B ∈ [0.5633, 0.5643]; CORRECTION | drafts_E1a_B0 §1, CORRECTION block, review | CONJ; PROVED (paper) reviewed HOLDS; computer-assisted; INFERENCE |
| Def IV.4.1 (collision locus Z) and the pruning remark | drafts_collision_locus §0 | definition; PROVED (one line) |
| worked roots (−1, −3) and (E1, Ē1) | computed for this draft; consistent with drafts_collision_locus §3 (family B at m = 0) and course III.1 | exact algebra |
| Prop IV.4.2 (Z invariant under s ↦ 3/s) | drafts_collision_locus Prop 2.1 and review | PROVED (paper) at set level, reviewed HOLDS WITH CAVEATS; multiplicities VERIFIED (T ≤ 12) |
| Thm IV.4.3 (no-merge radius 3/4) | e1_theory Thm 10.7 and §5 table (e535) | computer-assisted, rigorous, reviews HOLD WITH CAVEATS; not LEAN |
| Lemma 10.1; Prop 10.4; Lemma 10.6 | e1_theory §10.1, §10.4, §10.6 | PROVED (paper), reviewed (10.4 HOLDS) |
| Cor IV.4.4 (annulus 3/4 ≤ \|s\| ≤ 4, sharp) | drafts_collision_locus Cor 2.2 and review | computer-assisted (inner radius); real part PROVED (paper) |
| Cor IV.4.5 (real norm-3 points: no merges) | e1_theory Cor 10.2; ideas I99 | PROVED (paper), reviewed |
| families A and B, rates, self-duality of F_B, even-T CORRECTION | drafts_collision_locus §3 and review; e1_theory §10.3 | PROVED (paper), VERIFIED; reviewed HOLDS |
| product of root moduli 3^{L−2}; ring at √3 | drafts_collision_locus §2.2 and review | identity PROVED; concentration INFERENCE; fractions VERIFIED |
| soft features (real zone 0.18, non-real radius 0.863, atoms, holes, admissible 30.5 %, connectedness) | drafts_collision_locus §2.3 to §2.6 | VERIFIED / CONJ / REFUTED rule / INFERENCE |
| figure list and description | drafts_collision_locus §1; paper/figs (full figure viewed for this draft) | pictures of VERIFIED computations |
| Barnsley and Harrington, Bousch, Odlyzko and Poonen; structural differences | drafts_collision_locus §4 | SOURCED from memory; differences PROVED (reformulation) / INFERENCE |
| pre-registered θ_c test and its failure; R5 vs shell-2 | drafts_collision_locus §5, §5.1, review | PASS as registered; not supported after degree control (INFERENCE) |
| letter machine (δ, F), three-place bounds, finiteness given R | e1_theory Lemmas 2.1, 2.3, 2.4; ideas I102 | PROVED (paper), reviewed |
| step machine (d, G); atoms = first returns to (0, 0) | drafts_merge_graph §1 | PROVED (paper), elementary, in an unreviewed DRAFT; derivation reproduced here |
| worked walk of (1,2,2)\|(3,1,1); Exercises IV.5.a, IV.5.c | computed for this draft (exact arithmetic) | exact |
| Fact IV.5.1 (cone false: (20,10) pair; slope-1/3 pumpable family) | drafts_E1a_B0 CORRECTION block and review; LOG 2027-01-02 (w, later); ideas I102 | explicit counterexample, rechecked exactly |
| open question (finiteness) and its consequence | ideas I102 | OPEN |
| stop press (infinite state graph, its Theorem 3.1, slopes, pure loops, box value 0.563631) | drafts_merge_graph §0 to §5 (untracked, unreviewed) | DRAFT; the labels inside are the note's own |
| Thm IV.6.1 (1) Theorem C | course II.3 and Homework II.6 | LEAN |
| Thm IV.6.1 (2) C⁺ | drafts_parity_bound §1, review, LEAN update | LEAN, audit HOLDS |
| Thm IV.6.1 (3) C⁺⁺, N*(k), +4 for k ≥ 10, 4.01105 | drafts_parity_bound §C⁺⁺ and its review | PROVED (paper), reviewed HOLDS WITH CAVEATS; table VERIFIED (exact fractions) |
| Prop IV.6.2 (1) pure budget ceiling N* + 1 | drafts_parity_bound §C⁺⁺ CORRECTION and §0 item 2 CORRECTION | computer-assisted (exact certificates), reviewed |
| Prop IV.6.2 (2) parity + box ceilings; spans ≥ 906, 1608, 3616; ≈ 0.004k²; ≈ 4.015 | drafts_parity_bound §2, §C⁺⁺ CORRECTION and review | computer-assisted (exact), reviewed; excess VERIFIED (float); constant INFERENCE |
| CORRECTIONs (4.01105 as the method's constant and "parity inert" retracted; II.3.3 mis-scoped; e536 LP at k ≥ 15) | drafts_parity_bound §0 item 2, §C⁺⁺, review; course II.3 | CORRECTION |
| parity as inequality worth little; shadow spans | drafts_parity_bound §3 | mechanism PROVED (paper); numbers VERIFIED |
| two-worlds table | drafts_parity_bound §6 and review; drafts_m34 §0; course II.1, II.3 | per column, as listed under the table |
| Lemma IV.6.3 (carry integrality (R1)) | drafts_m34 §2 (R1); course II.6 | PROVED (paper), reviewed HOLDS |
| worked carries of (1,5)\|(7,1) and Exercise IV.6.a | recomputed from course II.1 (Fact II.1.4 and the hand table) | exact |
| Fact IV.6.4 (M_3(4) = 149 by carry DFS; bottom-up vs top-down) | drafts_m34 §0, §3, §5 (its §7 still says "no fresh review"; see LOG 2027-01-02 "(s, later)" and course Homework II.2 for the HOLDS verdict and the identical node count at span 150) | VERIFIED (exhaustive), reviewed HOLDS; upper bound LEAN |
| barrier (B3) | course II.5 | PROVED |
| "must use carries across many levels" | drafts_parity_bound §0 item 4 and CORRECTION, §7; course II.5 (Bint) | INFERENCE |
| Lecture IV.7 views and questions | summaries of the above; drafts_collision_locus §4; drafts_E1a_B0 §4.1; drafts_merge_graph §2, §7 | SPECULATION / open, as labelled |
