# Span of tangent pairs: two places, two dominations, one gap

Theory note (2027-01-01). Companion to `tangent_pairs_course.md` and ideas I91–I94. Labels as in `QUEUE.md`.

## 0. The object, abstracted

Fix an integer base q ≥ 2 (the Collatz case is q = 3). A **tangent pair of order k** is two words of positive letters with
partial sums x_0 < x_1 < … < x_t and y_0 < … < y_t, with x_0 ≠ y_0 and x_t ≠ y_t, such that

  Σ_i q^i ( (−1)^{x_i} C(x_i, j) − (−1)^{y_i} C(y_i, j) ) = 0  for 0 ≤ j ≤ k.   (T)

The **span** is N = max(x_t, y_t), and M_q(k) is the minimal span.

**Lemma 0.1 (parity coupling; PROVED).** The case j = 0 forces x_i ≡ y_i mod 2 at every level.
*Proof.* T_0 = Σ q^i c_i with c_i ∈ {0, ±2}. Let s be the topmost level with c_s ≠ 0. Then |T_0| ≥ 2q^s − 2(q^s − 1)/(q − 1) > 0 for every q ≥ 2, so no level can have c_i ≠ 0. ∎

Write ε_i = (−1)^{x_i} and δ_i = x_i − y_i ∈ 2ℤ. The binomials C(x, j), j ≤ k, span the real polynomials of degree ≤ k. So (T) says exactly that the signed measure

  ν = Σ_i q^i ε_i (𝟙_{x_i} − 𝟙_{y_i})

**annihilates every polynomial of degree ≤ k**: ν(P) = 0 for all P ∈ ℝ[x]_{≤k}. Equivalently, expanding g^n = (−1)^n exp(n log(1+z)) gives the power-sum form Σ_i q^i ε_i (x_i^j − y_i^j) = 0 for j ≤ k. So this is a **Prouhet–Tarry–Escott problem with geometric weights**, where the weight q^i is tied to the rank i of the element on both sides.

What makes it unlike classical PTE is that ν is dominated at two different places, by two different levels:

- **At ∞ the top level dominates.** In the level-regrouped identity q^t d_t = −Σ_{i<t} q^i d_i (d_i = ε_i(P(x_i) − P(y_i))), the top weight q^t exceeds the total lower weight Σ_{i<t} q^i = (q^t − 1)/(q − 1). (As a statement about the measure ν itself this is only an inequality: supports of different levels can coincide, and intermediate δ_i may vanish. All arguments below work over the level index.)
- **At p (for q = p prime) the bottom level dominates.** The level-0 masses ±1 are p-adic units, and every other mass is divisible by p.

Each domination, fed through the right extremal polynomials at that place, gives a theorem (§1, §2). Neither seems to give more than a polynomial bound (§4: PROVED for top-level two-point arguments at ∞, INFERENCE otherwise). An exponential lower bound, if true, presumably has to couple the two places (§5).

## 1. The archimedean place: Chebyshev at the top

**Abstract domination lemma (trivial, but it is the engine).** Stated over the level index: if Σ_i w_i d_i(f) = 0 for all f ∈ V and the levels split into a dominant set I and the rest, then |Σ_{i∈I} w_i d_i(f)|_v ≤ Σ_{i∉I} |w_i|_v |d_i(f)|_v (ultrametric max at a p-adic place v).

**Prior art (SOURCED, 2027-01-02):** the order (q − 1)k² of Theorem C follows from Erdélyi, Acta Arith. 172 (2016), arXiv:1406.2560, Lemmas 3.5, 3.6, 3.10 (the Borwein–Erdélyi–Kós method, Proc. LMS 79 (1999)); Theorem C improves the constant via the top-level dipole. See the course, Lecture II.3.

**Theorem C (PROVED, paper).** Let q ≥ 2 and φ_q = arccos(1 − 2/(q − 1)), so φ_2 = π and φ_3 = π/2. Then every tangent pair of order k ≥ 1 satisfies

  N > 1 + 2|δ_t| / (1 − cos(φ_q / k)),  hence  M_q(k) > 1 + 4 / (1 − cos(φ_q / k)).

- For q = 3: M_3(k) > 1 + 4/(1 − cos(π/(2k))) ~ (32/π²) k² ≈ 3.24 k².
- For large q: the bound is ~ 2(q − 1) k².

*Proof.*
1. Without loss of generality x_t = N and y_t = N − |δ_t|.
2. Set c = cos(φ_q/k) and A = N − 2|δ_t|/(1 − c). Suppose, for contradiction, that A ≤ 1.
3. Put P(x) = T_k(−1 + 2(x − A)/(N − A)), with T_k the Chebyshev polynomial. It has degree k and |P| ≤ 1 on [A, N] ⊇ [1, N], which contains every x_i and y_i.
4. P(N) = T_k(1) = 1. The point N − |δ_t| maps to 1 − 2|δ_t|/(N − A) = 1 − (1 − c) = c, and T_k(cos(φ_q/k)) = cos φ_q = 1 − 2/(q − 1). So |P(x_t) − P(y_t)| = 2/(q − 1).
5. ν(P) = 0 then gives q^t · 2/(q − 1) = |Σ_{i<t} q^i ε_i (P(x_i) − P(y_i))| ≤ 2(q^t − 1)/(q − 1) < 2q^t/(q − 1). Contradiction.
6. Hence A > 1, which is the first claim. The second follows from |δ_t| ≥ 2 (Lemma 0.1). ∎

**Corollary C′ (the last gap is tiny; PROVED; a restatement of C).** |δ_t| < (N − 1)(1 − cos(φ_q/k))/2. For q = 3 this gives |δ_t| < π²(N − 1)/(16k²), because 1 − cos θ ≤ θ²/2.

Values of Theorem C for q = 3, k = 1..5: M_3(k) ≥ 6, 15, 31, 54, 83. The first-gap lemma gives span ≥ 7, 7, 19, 19, 19. Known exact values: 8, 21, 63; at k = 4, ≥ 141 (conditional on the L ≤ 40 search cap).

**Markov ceiling (PROVED; fresh review).** If |P| ≤ 1 on [1, N] and deg P ≤ k, Markov's inequality gives |P(x_t) − P(y_t)| ≤ 2k²|δ_t|/(N − 1). The contradiction needs 2/(q − 1), so no top-level two-point archimedean argument can prove more than N ≤ 1 + (q − 1)k²|δ_t| (**CORRECTION 2027-01-02, Lean audit:** read "prove more than N > 1 + (q − 1)k²|δ_t|", as in the course's Proposition II.3.3), which is 1 + 2(q − 1)k² at |δ_t| = 2. Theorem C gives 1 + 3.24k² against the ceiling 1 + 4k² at q = 3 (a factor 1.235), and it matches 2(q − 1)k² asymptotically for large q.

**Remark (wider class; INFERENCE).** The real relaxation (e493: real letters ≥ 1, exact (T), final gap ≥ 2) has feasible points of span 7.5, 19.6, 39.6, 69.2, 109.8 for k = 1..5. That is ≈ 4.4k², against 3.24k² for Theorem C. Any argument that only uses ν ⊥ ℝ[x]_{≤k}, letters ≥ 1 and |δ_t| ≥ 2 (not the level-wise parity or the integrality of the letters) is capped by these values, as far as the data k ≤ 5 shows. Theorem C is therefore within a factor ≈ 1.4 of the best such argument.

**Theorem P2 (PROVED, paper; q-direction at k = 2).** M_q(2) > q(√(8q − 7) − 1)/2 ~ √2·q^{3/2}.
*Proof sketch.* Let c_i = q^i ε_i δ_i and m_i = (x_i + y_i)/2.
1. (T) for j ≤ 2 is equivalent to Σc_i = 0 and Σc_i m_i = 0.
2. Centering at m_{t−1} gives |δ_t|(m_t − m_{t−1}) < N²/(q(q − 1)).
3. T_1 gives |δ_{t−1}| > q|δ_t| − N/(q − 1).
4. Letters ≥ 1 give m_t − m_{t−1} ≥ 1 + |δ_t − δ_{t−1}|/2.
5. Put u = |δ_t| ≥ 2. Steps 3 and 4 give m_t − m_{t−1} > 1 + ((q − 1)u − N/(q − 1))/2, valid whatever its sign. With step 2: g(u) := u + (q − 1)u²/2 − uN/(2(q − 1)) < N²/(q(q − 1)).
   - Case N ≤ 2(q − 1)²: g′(u) = 1 + (q − 1)u − N/(2(q − 1)) ≥ 1 + 2(q − 1) − (q − 1) > 0 on [2, ∞). So g(u) ≥ g(2) = 2q − N/(q − 1), and then N² + qN > 2q²(q − 1), i.e. N > q(√(8q − 7) − 1)/2.
   - Case N > 2(q − 1)²: this already exceeds q(√(8q − 7) − 1)/2 for q ≥ 3, with equality of the two values at q = 2 (both equal 2), so N > 2 there too. ∎
   (CORRECTION, fresh review: the first sketch said "minimize the quadratic", which proves nothing as stated, since the quadratic is negative at 0. The case split above is the actual argument.)
(Fresh review 2027-01-01: HOLDS WITH CAVEATS. Nontrivial only for q ≥ 4: T_1 alone gives N ≥ 2q, which is better for q = 2, 3. **CORRECTION (2027-01-01, course Chapter II review):** T_1 gives M_q(2) ≥ M_q(1) = 2q + 2, which is at least as good as P2 for q ≤ 5 (q = 4: 9 vs 10; q = 5: 12 vs 12); P2 first wins at q = 6 (17 vs 14). The content is the growth order. The lower exponent 3/2 is PROVED; the upper exponent is open. Data M_q(2)/q^{3/2} = 4.6 … 2.79 for q = 2..13, local slope ≈ 1.44 at q = 11..13, consistent with 3/2, but no integer family of span O(q^{3/2}) is proved. The q = 13 value 131 is not certified for words longer than 27, because e489 caps q^i at 2^100.)

## 2. The p-adic place: Mahler at the bottom

Let q = p be prime. The p-adic analogue of "|P| ≤ 1 on [1, N]" is "|P|_p ≤ 1 on ℤ_p". The polynomials of degree ≤ k with that property are exactly the ℤ_p-combinations of C(x, j), j ≤ k (Pólya's basis; Mahler's theorem is the continuous version). Throughout, Int_k means the ℤ-combinations, the integer-valued polynomials, because §5 needs archimedean sizes. **The binomials play the role at p that Chebyshev polynomials play at ∞.**

**Theorem F (first-gap lemma, restated; PROVED).** Let s = ⌈log_p(k+1)⌉. Every tangent pair satisfies δ_0 ≡ 0 mod lcm(2, p^s): mod 2p^s for odd p, mod 2^s for p = 2. **CORRECTION (fresh review):** the first version claimed 2p^s for every p, which is false as argued at p = 2.
*Proof.* Take the p-adic domination: ν_dom is level 0 and ‖ν_rest‖_p ≤ 1/p. For every P ∈ Int_k, the domination lemma gives |P(x_0) − P(y_0)|_p ≤ 1/p. So C(x_0, j) ≡ C(y_0, j) mod p for all j ≤ k. Take j = p^i for i ≤ s − 1; these are admissible because p^{s−1} ≤ k. Lucas gives C(a, p^i) ≡ (i-th base-p digit of a) mod p, so x_0 and y_0 agree in their lowest s digits. Parity (Lemma 0.1) adds the factor 2 when p is odd. ∎

**The extremal duality.** Each place gives a two-point extremal problem for polynomials of degree ≤ k:

| place | unit ball of test polynomials | extremals | conclusion at the dominant level |
|---|---|---|---|
| ∞ | sup on [1, N] ≤ 1 | Chebyshev T_k | top gap ≲ N/k² (Theorem C) |
| p | sup on ℤ_p ≤ 1 (Mahler) | binomials C(x, j) | bottom gap ≡ 0 mod p^{⌈log_p(k+1)⌉} (Theorem F) |

The quadratic k² at ∞ comes from T_k′(1) = k² (Markov). The logarithmic exponent at p comes from Lucas: degree k sees only ⌈log_p(k+1)⌉ digits. So at each place the "resolution" of degree-k test functions is polynomial in k: k² at ∞, and p^{log_p k} ≈ k at p.

## 3. Local points and global points

Think of (T) as a variety in the letters, and of the span as a height.
- **Real points** (real letters ≥ 1): the minimal height is Ω(k²) (PROVED, Theorem C) and, from the e493 feasible points, O(k²) for k ≤ 5 (VERIFIED; the asymptotic is CONJ).
- **p-adic points.** Infinite words converge in ℤ_p[[z]], so infinite tangent pairs are p-adic points with bounded letters. They exist for k = 1, 2, 3 (PROVED identities; for example (1,4,2,2,…) | (7,2,2,…) at k = 2). Their truncations satisfy every congruence mod p^m with span 2m + O_k(1).
- **Global points** (finite integer pairs): M_3(k) = 8, 21, 63, and ≥ 141 at k = 4 (conditional on the L ≤ 40 search cap). The pigeonhole upper bound is O(k³ 3^k) (PROVED).

CONJ E (exponential span): M_3(k) ≥ c^k for some c > 1. If true, then **two relaxations each have polynomial minimal span, and the integral problem is exponential**: a height gap, not an obstruction, since global points exist (pigeonhole). It is not literally local–global in the arithmetic-geometry sense: the p-adic side consists of infinite words, the real side of non-integer letters, and the span is not a Weil height on a fixed variety. No proof.

Why the gap is plausible: a p-adic point closes only in the limit (the geometric series 1/(1 − p·g^s) is a p-adic unit but diverges at ∞). A real point closes exactly, but violates the carry integrality at some level. A global point must close exactly *and* keep every carry integral. The top level is archimedean-constrained (C′) and the bottom level p-adically constrained (F), and every intermediate level feels both.

## 4. Single-place arguments are capped (barriers)

- **(B∞)** Top-level two-point arguments at ∞ are capped at 1 + 2(q − 1)k² (PROVED, Markov ceiling). More generally, consequences of {ν ⊥ ℝ[x]_{≤k}, letters ≥ 1, |δ_t| ≥ 2} hold for the real relaxation, which is ≈ 4.4k² at q = 3 for k ≤ 5 (INFERENCE).
- **(Bp)** Congruences mod (p^m, z^{k+1}) are satisfied by truncations of p-adic points, with span 2m + O_k(1), until they saturate at M_p(k) (VERIFIED, e491, fresh review). Any fixed-precision p-adic argument is capped at O_k(p^m); the trivial pair (1) | (1 + 2p^{m + ⌊log_p k⌋}) already shows this (PROVED, Kummer).
- **(Bint)** Test polynomials that are integer-valued *and* real-small on the support take values in {−1, 0, 1} there. They give nothing beyond (B∞). Integrality must enter through the **carries**, not through the test functions.

## 5. An adelic tool: the splitting lemma

For P ∈ Int_k put d_i(P) = ε_i(P(x_i) − P(y_i)) ∈ ℤ, so Σ_i p^i d_i = 0. For a cut r < t, the **carry** of P at r is

  G_r(P) = Σ_{i≤r} p^i d_i = −Σ_{i>r} p^i d_i ∈ ℤ.

**Splitting Lemma (PROVED, paper).** Suppose that for some m ≥ 0:
- (∞) max_{i≤r} |d_i(P)| ≤ (p − 1)p^m (P is archimedean-small on the prefix), and
- (p) p^m divides d_i(P) for every i > r (P is p-adically small on the suffix).

Then G_r(P) = 0. The prefix and the suffix are *separately* P-balanced: Σ_{i≤r} p^i d_i = 0 = Σ_{i>r} p^i d_i.

*Proof.* By (p) and the suffix expression, p^{r+1+m} divides G_r. By (∞) and the prefix expression, |G_r| ≤ (p^{r+1} − 1)/(p − 1) · (p − 1)p^m = p^{r+1+m} − p^m < p^{r+1+m}. So G_r = 0: an integer that is divisible by M and smaller than M in absolute value is 0, with the two bounds coming from the two ends. The constant (p − 1)p^m is essentially best possible. ∎

Relations (CORRECTION, fresh review: these were first called special cases):
- Theorem C is an archimedean analogue, not a special case. There the real Chebyshev P makes the prefix too small to carry the top, with the value 2/(q − 1) playing the role integrality plays here.
- r = 0, with the (∞) bound dropped, gives d_0 ≡ 0 mod p: the first step of Theorem F (Lucas is still needed).

The lemma is the first statement here that uses both places at one cut. It says: **a test function that is small at ∞ below the cut and small at p above it cannot see the cut.** If the splitting held for every P ∈ Int_k at the same cut r, the prefix would satisfy (T) to order k. Trim it to r′ = max{i ≤ r : δ_i ≠ 0}, which exists since δ_0 ≠ 0, and levels with δ_i = 0 contribute nothing. The result is a tangent pair of span < N, so a minimal pair cannot split for all of Int_k at any cut. (CORRECTION: the first version omitted the trimming; without it δ_r = 0 would be allowed and the prefix would not be a tangent pair.)

**Program (SPECULATION).**
1. Use the Lucas digit polynomials P_s = C(x, p^s) (degree p^s ≤ k). Their values mod p^m on the suffix are controlled by base-p digits of x_i and y_i.
2. Aim for a recursion: either the pair splits for enough digit polynomials, contradicting minimality, or some digit of the suffix gaps δ_i is forced to be nonzero. Each forced digit multiplies the span by about p.
3. The target is a recursion M(k) ≥ p · M(k − O(1)), which would give CONJ E.

The obstacle is visible already. Hypothesis (∞) needs the digit polynomials to be real-small on the prefix, but C(x, p^s) is large there as soon as x ≫ p^s. This tension is the local–global gap itself.

## 6. Status

| statement | label |
|---|---|
| Lemma 0.1, Theorem C, Corollary C′, Markov ceiling, Theorem F (lcm form), Splitting Lemma | PROVED (paper; fresh review 2027-01-01), Lean candidates |
| Theorem P2 | PROVED (paper) with the case split written below; the first sketch had a gap |
| Theorem C is within ≈ 1.4 of the best archimedean-only bound | INFERENCE (numerical real relaxation) |
| CONJ E, and the local–global-gap reading | CONJ / framing |
| Program of §5 | SPECULATION |

Theorem C is the cleanest Lean target: Mathlib has `Polynomial.Chebyshev.T_real_cos`. The Splitting Lemma is pure integer arithmetic.
