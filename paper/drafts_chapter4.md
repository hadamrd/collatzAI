# Chapter IV. The geometry of collisions (DRAFT for `tangent_pairs_course.md`)

*Draft, 2027-01-02. Written to be appended to `paper/tangent_pairs_course.md` after Chapter III; not merged, not reviewed. It collects the results of the same day on the shape of the set of colliding pairs: `e1_theory.md` §9 and §10, `drafts_mirror_renewal.md`, `drafts_collision_locus.md`, `drafts_E1a_B0.md`, `drafts_parity_bound.md` (as corrected in commit f1c43ea), `drafts_m34.md`, `ideas.md` I99 to I102, and, clearly marked, the unreviewed `drafts_merge_graph.md`. A source map at the end lists every boxed claim with its source and label. This chapter does not bear on the Collatz conjecture.*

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

**Fact IV.1.4 (the smallest irreducible at E1).** *Label: rows a = 0, 1 of B₀ vanish: PROVED (paper) (e1_theory Prop 3.2, G = O(x³)); row a = 2 consists of this pair and its swap only: VERIFIED for E ≤ 14 (drafts_mirror_renewal §3).* At E1 the irreducible merged pairs of least R-content are (3, 1, 1) | (1, 2, 2) and its swap, of content (2, 2).

> **In plain words.** A word is a staircase; two words collide when their staircases collect the same weighted sum, with weight 3/g per step right and 1/g per step up. Everything in this chapter is about pairs of staircases with the same endpoints.

**Exercise IV.1.a (easy).** Draw the paths of (2, 2, 2) and (4, 1, 1). Show that they share their first step, and that after that first step the rest is the pair of the example above. (Answer: URURU and UUURR; both start with U, and the rest is RURU against UURR.)

**Exercise IV.1.b (easy).** Check the weight formula on (1, 2, 2) | (3, 1, 1) at θ = ½: 3³·2^{−5}·2^{−5} = 27/1024, and X³Y² = (3/4)³(1/4)² = 27/1024.

---

### Lecture IV.2. The mirror is a reflection

> **Mental preparation.** Take the squared paper with the two staircases, turn it upside down (a half-turn), and then swap the roles of "right" and "up". The combined move is a reflection of the box in its anti-diagonal. A staircase from (0, 0) to (L − 1, E) becomes a staircase from (0, 0) to (E, L − 1): the number of letters and the excess trade places. Chapter III found that this reflection, done to both words, preserves collisions at E1. Here we ask *why*, what exactly it acts on, and where it stops working.

**Definition IV.2.1 (the mirror).** τ = reverse ∘ swap on strings over {R, U}: reverse the string, then exchange R and U. For a word u, u* is the word whose path is τ(p(u)). If u has grade (L, E), u* has grade (E + 1, L − 1) and the same total. On words this is the MacMahon conjugate composition followed by reversal (Known, literature).

Examples: (1, 3) has path RUU; reversed UUR; swapped RRU; so (1, 3)* = (1, 1, 2). The pair (2, 2, 2) | (4, 1, 1), grade (3, 3), goes to (1, 2, 2, 1) | (3, 1, 1, 1), grade (4, 2).

> **Try it by hand.** RURU reversed is URUR, swapped is RURU again; UURR reversed is RRUU, swapped is UURR again. So (1, 2, 2)* = (1, 2, 2) and (3, 1, 1)* = (3, 1, 1): the smallest irreducible at E1 is its own mirror image, in grade (3, 2) = (E + 1, L − 1).

**Theorem IV.2.2 (the mirror identity).** *Label: PROVED (paper); reviewed (HOLDS WITH CAVEATS); the formal identity was also checked symbolically on 300 random words.* For every path p of content (a, b), as Laurent polynomials in t,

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

**Where the mass is: the ring |s| = √3.** *Label: the identity is PROVED; concentration is INFERENCE.* For a pruned pair (different last letters, as in Definition IV.4.1), a normalized D (strip the power of x, divide out (x − 1) as often as exact, make it monic), the constant term is ±3^{L−2}, so the product of the root moduli is 3^{L−2}. **CORRECTION (review):** the mean of log|s| being about ½ log 3 is forced by the pairing s ↔ 3/s and says nothing about concentration. What the data show (VERIFIED): the fraction of roots with 1.65 < |s| < 1.82 grows, 15.2 %, 15.8 %, 16.4 % at T = 13, 14, 15, and the fraction with 0.95 < |s| < 1.05 falls, 4.5 %, 4.2 %, 3.9 %. That the root measure concentrates on |s| = √3 as T → ∞ is INFERENCE.

**Soft features (VERIFIED at T ≤ 15 unless said otherwise).**
- *The hole reaches 3/4 only along the real axis.* Within distance 0.18 of ±3/4 every root is real (T = 13, 14, 15). The least modulus of a non-real root is 0.86523, 0.86368, 0.86333 at T = 13, 14, 15, near s ≈ −0.475 + 0.721i. A direction-dependent no-merge radius r(φ) > 3/4 for φ ∉ {0, π} is a CONJ (no proof attempted).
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
  - They are *not* 3/s-images of each other: s ↦ 3/s sends R5 to x³+3x²+12x+9. The transposition is realized by the path complement, i.e. word reversal followed by the mirror. This is unexplained.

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

The violations occur only at a + b ≥ 30, so the window computations of Lecture IV.3 are unaffected, and every shell-truncated threshold is still a rigorous lower bound for θ_B.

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

1. **The state graph (I102).** Settle, for the step machine (d, G) at E1, whether the interior state set is finite on the region that matters. A draft (drafts_merge_graph, e540, not reviewed) claims it is infinite, with a computer-assisted proof for d ∈ {−1, 0, 1} and a conjecture (CONJ A there) for every d. Review that claim; prove that d is unbounded on merges; and determine the exact extreme slopes of the support of B₀ (conjectured 1/3 and 3).
2. **E1-a through the exact series.** Prove θ_c(E1) = θ_B, or find θ where non-merging pairs alone make Q_n(E1) grow. A concrete first step: compute θ_B rigorously to within 10⁻⁴. Candidate routes: finite boxes of states, which give lower bounds over all lengths (drafts_merge_graph §4, DRAFT), and the same-footing test on the open-excursion weights suggested by the referee of drafts_E1a_B0.
3. **Beat the relaxation with carries.** Prove M_3(k) ≥ Ck² for some C > 4.4. An argument with one test polynomial and a mass budget apparently cannot do it (INFERENCE: Proposition IV.6.2 puts that class near 4.01 to 4.02, with exact ceilings only for k ≤ 30); the proof must use the carry congruences of Lemma IV.6.3 at many levels. A test case: prove M_3(3) > 39.57 without exhaustive search.
4. **Lean ports.** (a) The mirror identity (Theorem IV.2.2) and the symmetry at norm-3 points (Theorem IV.2.3): pure algebra. (b) The free-monoid structure (Theorem IV.3.2) and the generating-function identities of Proposition IV.3.3. (c) Lemma 10.1 and Proposition 10.4 (elementary inequalities). (d) The symmetric certificate at the Lean window (7, 6), where it gives 0.5576 > 0.55. The obstacle: the block family is infinite, so a port needs an explicit finite list or a Lean renewal lemma stated for the rational form X/(1 − Y − B₀^W) (drafts_mirror_renewal §4, INFERENCE). (e) C⁺⁺ and the exact LP ceilings 906, 1608, 3616.
5. **A geometric object carrying (L, E).** Find a weighting of the collision locus by grade (L, E), or another geometric object, whose features break the mirror and predict θ_c at the known points (for example E1 0.564, D2 0.542, R1b 0.532, shell-2 0.530, and x² − 2x + 3 at least 0.514). Pre-register the test, as in Lecture IV.4, and control for degree.
6. **The non-real hole.** Prove a no-merge radius larger than 3/4 for conjugates away from the real axis (data: about 0.863 at T ≤ 15). Even r(φ) > 3/4 on one fixed sector would be new.
7. **The ring.** Prove that the root-counting measure of Z_T concentrates on |s| = √3, or prove that the closure of Z is connected.

---

## Source map

Each boxed claim, where it comes from, and its label there. "Reviewed" means a fresh referee's verdict is recorded in the source.

| claim in this chapter | source | label |
|---|---|---|
| Setting; weight X^L Y^E by grade | course III.3; e1_theory §9.1 | PROVED (paper) |
| Def IV.1.1 (path, content, vertex sum) | drafts_mirror_renewal §1; e1_theory §9.2 | definition |
| Lemma IV.1.2 (merge iff equal vertex sums; factor g^{T−1}(g − 1)/2) | e1_theory Lemma 9.1 and §9.2 CORRECTION; course Lemma III.2.1 | PROVED (paper), reviewed HOLDS WITH CAVEATS |
| Def IV.1.3 (pairs over four letters, irreducible) | drafts_mirror_renewal §2 | definition |
| Fact IV.1.4 (smallest irreducible (3,1,1)\|(1,2,2)) | drafts_mirror_renewal §2, §3 | rows a = 0, 1 PROVED (paper); row a = 2 VERIFIED (E ≤ 14) |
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
| f_{3,E} = 2(E − 1) | drafts_mirror_renewal §3 | PROVED given row a = 2, which is VERIFIED (E ≤ 14) |
| Prop IV.3.4 (first returns = last returns) | drafts_mirror_renewal Prop 2.3 | PROVED (paper), reviewed; VERIFIED T ≤ 15 |
| Thm IV.3.5 (B₀ symmetric) | drafts_mirror_renewal Thm 3.2 and review | PROVED (paper) in all degrees, reviewed HOLDS WITH CAVEATS; VERIFIED on tables |
| B₀ coefficient table (rows 2 to 5) | drafts_mirror_renewal §3.1 | VERIFIED (exact) |
| Prop IV.3.6 (same threshold, symmetric curve) | drafts_mirror_renewal Prop 4.1 | PROVED (paper), reviewed |
| Cor IV.3.7 (symmetric certificate dominates) | drafts_mirror_renewal Cor 4.2 | PROVED (paper), reviewed |
| Fact IV.3.8 (E1 (½, 0.56294], b = −2 (½, 0.51458]) | drafts_mirror_renewal §4 and review; e1_theory §5 table | computer-assisted (exact rationals), reviewed; not LEAN |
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


---

**Review (2027-01-02, fresh referee): READY AFTER FIXES; all 14 fixes applied the same day.** Every worked example was recomputed in exact arithmetic: staircases, D factorizations, the (d, G) walk, the (20,10) pair and its mirror, the carries, mirror examples, c₂,₂(−1) = 5 and c₃,₁(−1) = 3, brute-force counts at E1 (T ≤ 15: 82014 off-diagonal merges, 342 B₀ pairs). The R5 / shell-2 dispute is settled: the two are not 3/s-images of each other, yet their graded tables are transposes (VERIFIED, T ≤ 17) via the path complement; this is unexplained. The pumpable family was not reproducible from repo files.
