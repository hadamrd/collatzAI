# A mirror-symmetric renewal structure for exact merges (draft, e537; 2027-01-02)

Answers Homework III.3 of `tangent_pairs_course.md` ("find a renewal structure that respects the mirror").
Context: e1_theory §3 (renewal identity, certificate), §9.2–9.3 (path sums, mirror c_{L,E} = c_{E+1,L−1}),
§10 (norm-3 family), drafts_collision_locus §2.1 + review (the mirror is the path reflection u ↦ u*).
Prior-art grep (paper/*.md: "bifix", "unitary", "glue", "gluing", "suffix", "last return", "irreducible merge"):
none in this sense. The combinatorics used (unitary submonoids of free monoids are free on prefix/suffix/bifix codes)
is classical (Berstel–Perrin–Reutenauer, *Codes and Automata*, Ch. 2; SOURCED-from-memory, not re-checked); a
self-contained proof is given below. Not reviewed yet. **Nothing here bears on the Collatz conjecture.**

## 0. Summary

- **The asymmetry is not prefix versus suffix.** At the word level, first returns and last returns are the *same*
  set of pairs (Prop 2.3, PROVED (paper); VERIFIED T ≤ 15). So candidate (a) of the homework, as literally stated,
  gives nothing new.
- **It is concatenation versus gluing.** In path language, concatenating words inserts a common R step, gluing
  (adding the last letter of u to the first letter of v) inserts a common U step, and the mirror τ = reverse ∘ swap
  exchanges the two (it is an anti-automorphism taking concatenation to reversed gluing). Word first returns cut
  only at common R steps, so the mirror sends them to *glue* first returns (cut only at common U steps). That is
  the whole asymmetry (Thm 3.2, PROVED (paper); VERIFIED pair by pair, T ≤ 15).
- **The symmetric object** is the bifix code B of irreducible merged path pairs (no proper merged prefix pair ⇔ no
  proper merged suffix pair, cut at *every* intermediate merge). B = {RR, UU} ∪ B₀ and, in path grading,

    K = Σ c_{a+1,b} x^a y^b = 1/(1 − x − y − B₀),  F = x/(1 − y − B₀) (word first returns, e496's f),
    H* = 1/(1 − x − B₀) (glue first returns), whose renewal sum is F* = yH* = y/(1 − x − B₀).

  At every 3-reciprocal point (E1, b = −2), B₀(x, y) = B₀(y, x) (PROVED (paper); VERIFIED exactly on the tables).
- **Thresholds.** The full renewal condition F(X, Y) > 1 is equivalent to the symmetric condition
  X + Y + B₀(X, Y) > 1 and to the dual F*(X, Y) > 1 (PROVED (paper)). At a fixed window, the truncated dual F* is
  *worse* than e496's certificate, but the symmetric form X + Y + B₀^W > 1 is *better* (it dominates e496's sum
  coefficientwise, PROVED (paper)) and the mirror extends B₀ to W ∪ τW for free.
- **New numbers (computer-assisted, exact rationals, VERIFIED; review pending, not LEAN):** Q_n(E1) → ∞ on
  (½, 0.56294] (window (17, 14); was 0.5621 from the same enumeration), and Q_n(g_{−2}) → ∞ on (½, 0.51458]
  (window (16, 13); was 0.51395 at (15, 12)).

## 1. Paths and the affine cocycle

A word u = (a₁, …, a_L) of total T and excess E = T − L is encoded by its path p(u) ∈ {R, U}^{T−1}: step j is R iff j
is a partial sum (j < T). This is a bijection between words and {R, U}*, with content κ(p) = (#R, #U) = (L − 1, E)
(the one-letter word (1) is the empty path). With ξ = 3/g, η = 1/g and ξ^κ := ξ^{#R} η^{#U}, the vertex sum is
Π(p) = Σ_{q prefix of p, ε and p included} ξ^{κ(q)} (x, y are kept for the grading variables below), and for equal content, W(u) = W(v) ⇔ Π(p(u)) = Π(p(v))
(e1_theory Lemma 9.1, g ∉ {0, 1}).

Word operations in path language (PROVED, immediate from the renewal strings s(uv) = s(u)s(v)):
- concatenation: p(uv) = p(u) R p(v);
- gluing u ⊙ v = (a₁, …, a_{L−1}, a_L + b₁, b₂, …): p(u ⊙ v) = p(u) U p(v);
- mirror (conjugate composition, reversed; drafts_collision_locus review): p(u*) = τ(p(u)) with τ = reverse ∘ swap(R ↔ U).
  τ is an involutive **anti-automorphism** of the free monoid {R, U}*, and κ(τp) = swap κ(p). Hence
  (uv)* = v* ⊙ u*: the mirror turns concatenation into reversed gluing.

**Lemma 1.1 (affine cocycle; PROVED (paper)).** Let Γ_g = ℤ² ⋉ ℚ(g) with (k, t)(k′, t′) = (k + k′, t + m_g(k) t′),
m_g(a, b) = (3/g)^a g^{−b}. Then φ_g(p) = (κ(p), Π_g(p) − 1) is a monoid homomorphism {R, U}* → Γ_g, Γ_g is a group
(g ≠ 0), and p, p′ merge iff φ_g(p) = φ_g(p′).
*Proof.* The prefixes of pq are the prefixes of p and the words p q′ with q′ a nonempty prefix of q, so
Π(pq) − 1 = (Π(p) − 1) + ξ^{κ(p)}(Π(q) − 1), and ξ^{κ(p)} = m_g(κ(p)). Inverses: (k, t)^{−1} = (−k, −m_g(−k) t). ∎

## 2. The merge monoid is free on a bifix code

View an equal-length pair (p, p′) as a word over the 4-letter alphabet {R, U}². Let M_g be the set of merged pairs.

**Lemma 2.1 (PROVED (paper)).** M_g is a submonoid, left unitary (w, ww′ ∈ M ⇒ w′ ∈ M) and right unitary
(w′, ww′ ∈ M ⇒ w ∈ M).
*Proof.* M_g = {(p, p′) : φ_g(p) = φ_g(p′)} and φ_g is a homomorphism into a group: cancel on the left or right. ∎

**Proposition 2.2 (PROVED (paper); classical).** M_g is free, and its basis B_g (the irreducible merged pairs) is a
bifix code. For w ∈ M_g ∖ {ε} the following are equivalent: (i) w is irreducible; (ii) no proper nonempty prefix of
w is in M_g; (iii) no proper nonempty suffix of w is in M_g.
*Proof.* Let P be the set of w ∈ M∖ε with property (ii). Cut w ∈ M∖ε at every j such that the length-j prefix lies
in M. By left unitarity every piece lies in M, and a piece with a proper prefix in M would produce an extra cut
point, so every piece is in P. Any factorization w = b₁⋯b_s with b_i ∈ P has these cut points and no others: a cut
point strictly inside b_i would give, by left unitarity, a proper prefix of b_i in M. So M = P* freely. The mirror
argument with right unitarity gives M = S* freely with S the set of elements with property (iii). The basis of a
free monoid is unique (it is (M∖ε) ∖ (M∖ε)²), so P = S = B_g = set (i). ∎

Both diagonal letters (R, R), (U, U) lie in B_g. Write B₀ = B_g ∖ {RR, UU}; every element of B₀ has different first
letters and different last letters. In word terms: (u, v) ∈ B₀ iff u ≠ v, u, v merge, and no truncation time
2 ≤ j ≤ T − 1 has u|_j ~ v|_j (u|_j = the composition of j obtained by cutting u at time j); then exactly one of u, v
starts with the letter 1 and exactly one ends with the letter 1. Example at E1: ((3, 1, 1), (1, 2, 2)), content (2, 2).

**Proposition 2.3 (first returns = last returns at the word level; PROVED (paper)).** Merged *word* pairs (words over
ℕ₊², under concatenation) are also left and right unitary, so a merged word pair has no proper merged prefix pair iff
it has no proper merged suffix pair (suffixes as standalone words). So "last returns" count exactly f.
*Proof.* Right unitarity: if (uu′, vv′) and (u′, v′) merge, then (R p(u′), R p(v′)) ∈ M, so (p(u)R, p(v)R) ∈ M by
Lemma 2.1, so (p(u), p(v)) ∈ M. Left unitarity is the same (it is also e1_theory's renewal cut). ∎
VERIFIED (e537 brute, all pairs with T ≤ 15 at E1 and b = −2, T ≤ 11 at g = −1 and x³ + x² + 3): 0 first returns
with a merged proper suffix, 0 non-first-returns without one.

## 3. Three factorizations and the mirror

Grade a path pair by its content, x per R and y per U; a word pair of grade (L, E) has content (L − 1, E).

**Proposition 3.1 (PROVED (paper)).**
1. K := Σ_{(p,p′)∈M} x^{κ(p)} = 1/(1 − x − y − B₀), and c_{L,E} = [x^{L−1} y^E] K.
2. A merged word pair is a word first return (e496's f) iff its B-factorization contains no letter RR; so
   Σ_{L,E} f_{L,E} x^{L−1} y^E = H := 1/(1 − y − B₀), i.e. F = x/(1 − y − B₀) in word grading.
3. Call a merged word pair a *glue first return* if it is not (u₁ ⊙ u₂, v₁ ⊙ v₂) with both (u_i, v_i) merged; these are
   the B-words with no letter UU, with generating function H* := 1/(1 − x − B₀) (content grading).
4. K = H/(1 − xH) = H*/(1 − yH*): every merged pair is uniquely a string of word first returns joined by common R
   steps (e496: C = 1/(1 − F)), and uniquely a string of glue first returns joined by common U steps.
*Proof.* (1) is Prop 2.2. (2): a cut of the word renewal is a time j with s_j = s′_j = 1 and merged prefixes, i.e. a
prefix in M followed by the letter RR; since every prefix in M is a cut point of the B-factorization, these are
exactly the occurrences of the factor RR. (3) is the same with U. (4) is algebra. ∎

**Theorem 3.2 (the mirror acts on B; PROVED (paper)).** For g ∉ {0, 1, 3}, τ(M_g) = M_{3/g} and τ(B_g) = B_{3/g}.
At a 3-reciprocal point (ℚ(g) has an automorphism σ with σ(g) = 3/g, e.g. E1 and the root of x² − 2x + 3):
τ(M_g) = M_g, τ permutes B_g, swaps RR ↔ UU, maps B₀ onto B₀, and maps word first returns bijectively onto glue
first returns. Hence
  B₀(x, y) = B₀(y, x),  H*(x, y) = H(y, x),  while F = xH is not symmetric.
*Proof.* The formal identity Π_{τp}(t) = (3/t)^{b} t^{−a} Π_p(3/t) for κ(p) = (a, b) (e1_theory §9.2 CORRECTION,
there written with (L − 1, E)) shows that φ_{3/g}(τp) determines and is determined by φ_g(p) for fixed content, so
τ(M_g) = M_{3/g} (pairwise). An anti-automorphism that maps one unitary submonoid onto another maps irreducibles onto
irreducibles (if τ(b) = w₁w₂ with w_i ∈ M∖ε then b = τ(w₂)τ(w₁)). At a 3-reciprocal point M_{3/g} = M_g
(Theorem 9.2 of e1_theory: merges at 3/g are the σ-images of merges at g, and σ fixes integer polynomials). τ(RR) = UU.
τ reverses a B-word and swaps RR ↔ UU letters, so "no RR factor" ↦ "no UU factor". ∎

**The asymmetry explained exactly (E1).** B₀ starts 2x²y² + 2x³y³ + 2x³y⁴ + 2x⁴y³ + 2x⁴y⁴ + … (the first term is the
pair (3, 1, 1) | (1, 2, 2) and its swap). Then f_{3,E} = [x²y^E] 1/(1 − y − B₀) = 2(E − 1) (the B₀ piece of
content (2, 2), with E − 2 UU letters placed around it in E − 1 ways: this is e1_theory's family f_{3,E} = 2, 4, 6, …;
it uses that rows a = 0, 1 of B₀ vanish, PROVED (G = O(x³), e1_theory Prop 3.2), and that row a = 2 is 2y² alone,
VERIFIED for E ≤ 14), and f_{4,2} = b_{3,2} = 0
because the only other way to reach content (3, 2) would need an RR letter. In the mirror, the f_{3,3} = 4 pairs
(B₀-piece)·UU and UU·(B₀-piece) become RR·(piece) and (piece)·RR: concatenations, not first returns, but glue first
returns (F*-count 4 at word grade (4, 2), and 0 at (3, 3)).

### 3.1 Verification (e537; VERIFIED)

`brute 15`: all pairs of compositions with T ≤ 15, exact arithmetic in ℤ[g]/(m), B₀ found *directly* (no intermediate
truncation merge), independent of the series code; numpy c table == brute c table (0 mismatches, L + E ≤ 15).

| point | merged pairs (off-diag) | B₀ pairs | series B₀, H, H* = direct counts | τ(M) ⊆ M | τ(B₀) ⊆ B₀ | τ(f) ⊆ f | τ(f) ⊆ glue f | asym grades K / B₀ / f |
|---|---|---|---|---|---|---|---|---|
| E1 (b = 1), T ≤ 15 | 82014 | 342 | yes | yes (0 fail) | yes (0 fail) | no (2650 of 3208 fail) | yes (0 fail) | 0 / 0 / 38 |
| b = −2, T ≤ 15 | 13236 | 168 | yes | yes | yes | no (584 fail) | yes | 0 / 0 / 24 |
| g = −1, T ≤ 11 (wrong point) | 16630 | 770 | yes | no (13934 fail) | no (694 fail) | no | no (2944 fail) | 40 / 26 / 32 |
| x³ + x² + 3, T ≤ 11 (wrong point) | 1124 | 32 | yes | no (1124 fail) | no (32 fail) | no | no | 24 / 5 / 18 |

Wrong maps (must fail at E1): plain word reversal (which is the same map as reversing the path without the swap:
checked on every word), cyclic rotation of the word, and swap without reversal each move **every** E1 B₀ pair out of
B₀ (342/342; at b = −2: 162, 168, 162 of 168). So the symmetric object is not symmetric under plain reversal; only the
reflection τ works. Rotation does not even preserve merges (25046 of the 114781 merged E1 pairs with T ≤ 15 are sent
to non-merged pairs; 4164 of 46003 at b = −2), so a cyclic renewal structure has nothing to act on.
(At g = −1, word reversal and rotation *do* preserve merges and B₀, with 0 failures: there a merge means equal length,
total and parity pattern of the partial sums, since W(−1) is a ±1-digit base-3 expansion of that pattern, and both
maps respect it. PROVED (paper), elementary; it is a different symmetry, not the mirror, and τ fails there.)

Series mode (exact c by e501's recursion; B₀ = 1 − 1/K − x − y on the box a ≤ L − 1, b ≤ E): B₀ ≥ 0 asserted;
B₀ symmetric on the whole overlap of the box with its mirror (0 asymmetric grades) at E1 for windows (7, 6) … (17, 14)
and (20, 12), and at b = −2 up to (16, 13); F = x/(1 − y − B₀) equals e501's f on every grade; the off-diagonal f
table is asymmetric (156 grades at E1 (17, 14): the wrong variant fails as it must). At b = 7, −5, B₀ = 0 (Cor 10.2).

E1, coefficients b_{a,b} (a = L − 1 rows, b = E columns 0..9; window (11, 9)):

```
a=2: 0 0 2 0 0 0 0 0 0 0          a=6: 0 0 0 0 2  8  18  38  30   28
a=3: 0 0 0 2 2 0 0 0 0 0          a=7: 0 0 0 0 0 16  38 100 110  120
a=4: 0 0 0 2 2 4 2 0 0 0          a=8: 0 0 0 0 0  2  30 110 408  400
a=5: 0 0 0 0 4 14 8 16 2 0        a=9: 0 0 0 0 0  0  28 120 400 1280
```
b = −2: b_{3,3} = 2, b_{4,4} = 4, b_{5,5} = 6, b_{5,6} = b_{6,5} = 4, b_{5,7} = b_{7,5} = 2, b_{6,6} = 16, … (rows a ≤ 2 vanish).

## 4. Thresholds: one symmetric curve, and a better truncated certificate

With X = 3(1 − θ)², Y = θ² (pair weight X^L Y^E), e496's sum is S_F = A + Σ_{L≥2} f X^L Y^E = F(X, Y) (A = X/(1 − Y)
is the L = 1 part). Put B(X, Y) = X + Y + B₀(X, Y) and F*(X, Y) = Y·H*(X, Y) = Y/(1 − X − B₀) (the glue series; NOT itself a Q_n renewal, valid as a criterion only via Prop 4.1:
C − 1 = XK = G/(1 − (Y/X)G) with G = XH*, so (Y/X)G = F* is the glue analogue of F).

**Proposition 4.1 (same threshold; PROVED (paper)).** For X, Y > 0 (series in [0, ∞]):
F(X, Y) > 1 ⇔ B(X, Y) > 1 ⇔ F*(X, Y) > 1. So the full renewal threshold is sup{θ : B(X(θ), Y(θ)) > 1}, and at a
mirror point the critical curve {B = 1} in the (X, Y) quadrant is symmetric under X ↔ Y.
*Proof.* F = X Σ_k (Y + B₀)^k. If Y + B₀ ≥ 1, F = ∞ and B > 1. Otherwise F > 1 ⇔ X > 1 − Y − B₀ ⇔ B > 1. Same for F*. ∎
Remark: the θ-curve (3(1 − θ)², θ²) meets the diagonal X = Y only at θ = (3 − √3)/2 ≈ 0.634, so the X ↔ Y symmetry
does not induce a θ ↦ θ′ duality of thresholds (consistent with the collision-locus review: dual points have
different θ_c).

**Corollary 4.2 (symmetric truncated certificate; PROVED (paper)).** Let W be a finite set of contents and B₀^W the
restriction of B₀. If X + Y + B₀^W(X, Y) > 1 at θ, then Q_n(g) → ∞ at θ (g = E1, or the root of x² − 2x + 3, or any g
for which e1_theory Props 3.1–3.2 and the renewal inequality apply). Moreover, for W the e496 window
{a ≤ L_max − 1, b ≤ E_max}, S_F(W) ≤ X/(1 − Y − B₀^W) coefficientwise, so this certificate's threshold is at least
e496's at the same window; at a mirror point one may replace W by W ∪ τW (Theorem 3.2).
*Proof.* The word first returns built from UU letters and B₀^W pieces (then a final R) are genuine first returns
(M is a monoid; no RR factor), distinct by freeness, and form a prefix code. Their weights sum to
X Σ_k (Y + B₀^W)^k, which is > 1 or ∞ under the hypothesis (Prop 4.1's computation). So a finite sub-family has
weight > 1, and the renewal lemma (course Lemma III.3.1, Prop III.3.1′; `BetRenew`, `BetRenewIneq`) gives Q_n → ∞.
For the comparison: f_{L,E} with (L − 1, E) ∈ W only involves B₀-coefficients in W, so it equals the corresponding
coefficient of 1/(1 − y − B₀^W) times x, and all coefficients are ≥ 0. ∎

The gain comes from two sources, both free: first returns with E outside the window (UU letters inserted anywhere,
the analogue of e496 already summing the diagonal A over all E), and products of several B₀ pieces.

**Numbers (e537 series; pointwise bisection points with exact Fractions, VERIFIED).**

| point, window (L ≤, E ≤) | S_F(W) (e496/e501) | S_F*(W) (truncated glue dual) | X + Y + B₀^W | X + Y + B₀^{W ∪ τW} |
|---|---|---|---|---|
| E1 (7, 6) (the LEAN window) | 0.552040 | 0.529059 | 0.557586 | 0.557586 |
| E1 (8, 6) | 0.552693 | 0.536283 | 0.558646 | 0.559056 |
| E1 (12, 10) | 0.560086 | 0.553711 | 0.561822 | 0.561913 |
| E1 (15, 12) | 0.561494 | 0.558550 | 0.562538 | 0.562605 |
| E1 (17, 14) | 0.562259 | 0.560295 | 0.562912 | 0.562955 |
| E1 (20, 12) | 0.561547 | 0.561117 | 0.562618 | 0.562693 |
| b = −2 (8, 6) | 0.510170 | 0.504545 | 0.511265 | 0.511422 |
| b = −2 (10, 8) (the LEAN window) | 0.511975 | 0.506945 | 0.512599 | 0.512675 |
| b = −2 (12, 10) | 0.513074 | 0.509007 | 0.513477 | 0.513533 |
| b = −2 (15, 12) | 0.513962 | 0.511325 | 0.514286 | 0.514332 |
| b = −2 (16, 13) | 0.514273 | 0.511932 | 0.514557 | 0.514599 |

Controls: the S_F column reproduces e501 (0.55269 at (8, 6), 0.562259 at (17, 14) for E1; 0.51017 / 0.51307 / 0.51396
for b = −2). At each B-threshold ± 10⁻⁵ the three full-form tests of Prop 4.1 (X/(1 − Y − B₀^W) > 1, B^W > 1,
Y/(1 − X − B₀^W) > 1) agree. Answer to part (c) of the task: the mirror-dual certificate F* has the same full-series
threshold, but its truncation is **worse** at every window tested; the **symmetric** form is better than both.

**Interval certificates (CERT=1; exact rationals; X, Y lower-bounded by monotonicity on each cell, B₀ ≥ 0;
computer-assisted, VERIFIED, review pending, not LEAN).**
- E1, window (17, 14) with B₀ mirrored: X + Y + B₀ > 1 on [½, 0.56294] (73 cells, min margin 4.9·10⁻⁶).
  So **Q_n(E1) → ∞ on (½, 0.56294]** (previous computer-assisted bound 0.5621, LEAN 0.55). At (15, 12): [½, 0.56259];
  at (12, 10): [½, 0.5619].
- b = −2, window (16, 13): [½, 0.51458] (22 cells, min margin 9.5·10⁻⁶); at (15, 12): [½, 0.51432]; at (12, 10):
  [½, 0.51352]. Previous: 0.51395 computer-assisted, LEAN 0.5119.
- The numerical θ_c(E1) ≈ 0.564 (e336) is still above; the B-thresholds climb 0.5591 → 0.5619 → 0.5626 → 0.56296 with
  the window, consistent with CONJ E1-a (INFERENCE, as before: not independent evidence).
- The mirrored part uses Theorem 3.2 (paper proof) for the coefficients b_{b,a} with (a, b) ∈ W; without it the
  E1 (17, 14) value is 0.562912 (pointwise), still above 0.5621.

**Lean route (INFERENCE, not attempted).** At the LEAN window (7, 6) the symmetric form already gives 0.5576 > 0.55.
A port needs a finite prefix-free family (products of ≤ N pieces from {UU} ∪ B₀^W, then R); the family grows with N
and near the threshold N must be large, so the kernel certificate gets heavier than the current 368 blocks. A cleaner
route would be a Lean renewal lemma stated for the rational form directly (weights X/(1 − Y − B₀^W)); not in the repo.

## 5. What this does and does not do

- Explains the asymmetry completely: word first returns privilege the concatenation letter RR; the mirror maps them
  to glue first returns; the irreducible merged pairs B (cut at every intermediate merge) carry the symmetry. PROVED
  (paper), VERIFIED.
- Candidate (a) (last returns): gives the same set as first returns (Prop 2.3); the right "other side" is gluing, not
  suffixes. Candidate (b) (no proper merged prefix AND suffix): at the path level these coincide and give B (Prop 2.2);
  at the word level they give f again. A cyclic version has nothing to act on: rotation of words does not preserve
  merges at E1 or b = −2 (VERIFIED, §3.1). Bi-infinite versions were not pursued.
- Gives a strictly better truncated certificate from the same enumeration, and new computer-assisted exceptional
  ranges at E1 (0.56294) and b = −2 (0.51458). These need a fresh adversarial review before being relied on, and
  they are not LEAN.
- Does **not** touch the upper side (boundedness of Q_n at E1 for any θ < 1), CONJ E1-a, or Lemma D.


---

## Review (2027-01-02, fresh referee): HOLDS WITH CAVEATS

The referee derived the chain independently:
- weights are X^L Y^E = X·X^{#R}·Y^{#U}, multiplicative over the B-factorization;
- a word pair is a first return iff its B-word has no RR letter, so F = X/(1 − Y − B₀);
- the truncated family (B-words over {UU} ∪ B₀^W) consists of genuine merges, is prefix-free and has distinct members, which is exactly the input `BetRenewQuadInf.tendsto_of_table` needs;
- domination over e496 holds term by term, checked on every grade of every box.

They also found the mirror **proved in all degrees**, not only verified. Reflection gives Π_{τp}(g) = (3/g)^b g^{−a} Π_p(3/g), so τ(M_g) = M_{3/g}. The Galois automorphism of an irreducible x² + bx + 3 gives M_{3/g} = M_g, and an anti-automorphism of a biunitary monoid permutes its irreducibles.

Independent code (Fraction brute force T ≤ 13, own series enumeration, own bisection certificate) reproduces B₀, every threshold in §4 and both endpoints:
- E1 (17,14): (½, 0.56294], min margin 2.8e−6; without the mirror, 0.5629.
- b = −2 (16,13): (½, 0.51458], min margin 1.46e−5; without the mirror, 0.51454.

Caveats:
- (a) The ranges are computer-assisted plus elementary paper lemmas; not LEAN.
- (b) The block family is infinite. A Lean port needs an explicit finite list, which grows near the endpoint.
- (c) F* is not a Q_n renewal; wording fixed in §4.
- (d) **Fixed:** e537 CERT now refuses counts from the hash fallback.
- (e) Endpoint notation unified to (½, …].

**Label:** Q_n(E1) → ∞ on (½, 0.56294] and Q_n(g_{−2}) → ∞ on (½, 0.51458]: PROVED (computer-assisted, exact rationals; paper lemmas reviewed), not LEAN. The symmetric structure B₀ (free monoid on a bifix code of irreducible merged pairs, B₀(x,y) = B₀(y,x) at 3-reciprocal points) answers Homework III.3: PROVED (paper), reviewed.
