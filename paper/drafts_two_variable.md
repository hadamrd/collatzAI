# The two-variable collision geometry: why R5 and shell-2 have transposed tables (DRAFT, 2027-01-02)

Script: `experiments/e544_two_variable_symmetry.py` (modes `sym`, `r5`, `orbits`, `scan`, `sat`, `pairs`, `extra`).
Context: I103 (e543), Chapter IV (drafts_chapter4.md, Lectures IV.1, IV.2, IV.4 and the final review), drafts_collision_locus.md §5.
This note does not concern the Collatz conjecture itself and proves nothing about it.

Prior-art check. I grepped ROADMAP, phase_diagram, LOG and ideas. A two-variable (g, t) viewpoint, with "overlap curves" and
"multiple transversal intersection points", already appears in trackDelta_discriminant.md §5–6 (e228, e231). There it is used
for *infinite* eventually periodic overlaps at (g, t) = (2, 3). New here:
- finite-word merge curves in the torus;
- the Klein group acting on them, including the maps that invert the base t;
- the transfer theorem with its saturation hypothesis;
- the explanation and extension of the R5 / shell-2 transposition.

## 0. Summary

- **The identity (PROVED (paper) + VERIFIED).** The two points are slices of two curves that swap into each other:
  - R5 is the slice t = 3 of the curve F₁(x, t) = x³ + (1+t)x² + t·x + t;
  - shell-2 is the slice t = 3 of F₂(x, t) = x³ + (1+t)x² + t·x + t²;
  - F₂(x, t) = t³·F₁(x/t, 1/t). This is the image of F₁ under the path complement (swap R ↔ U), which acts on (x, t) by the monomial map (x, t) ↦ (x/t, 1/t).
  - F₁ is the cell polynomial of the smallest R5 merge, (1,1,4) | (3,2,1). Here 4 = 1 + t, 3 = t and 9 = t².
  - Digit form of the rule: write each coefficient of x^k as a base-3 digit string of length d − k + 1 and reverse it.
    [1,1], [0,1,0], [0,1,0,0] becomes [1,1], [0,1,0], [0,0,1,0], which sends R5 to shell-2.
- **The hypothesis (VERIFIED, T ≤ 20).** The transposition follows from Theorem 4 as soon as both points are *saturated*: every merge at R5 holds identically on the curve F₁ = 0, and every merge at shell-2 holds identically on F₂ = 0. This is VERIFIED for T ≤ 20, exactly:
  - 1,364,124 off-diagonal merges at each point;
  - the point tables equal the t-generic curve tables, computed by an exact Kronecker substitution.
  - For all T the transposition is **CONJ**. It follows if saturation persists at both points; given R5's saturation, it is equivalent to shell-2's (Theorem 4).
- ~~**A new prediction, VERIFIED for T ≤ 20.**~~ **CORRECTION (review, same day):** not new. f₃ = x³f_shell2(3/x)/9 is the 3/s image of shell-2, so "R5 and f₃ have equal tables" follows from e543 plus Theorem IV.2.2; the class-level rev check is equivalent to the swap check via the pair-level mirror. Kept as a consistency check: Word reversal sends F₁ to F₃ = x³ + x² + (1+t)x + t. So R5 and f₃ = x³ + x² + 4x + 3 have **equal** graded tables. Class by class (T ≤ 13, 1475 classes), word reversal maps the R5 classes onto the f₃ classes, and the complement maps them onto the shell-2 classes.
  - **CORRECTION** (Chapter IV referee, final review; I103). **CORRECTION to this CORRECTION (review, same day):** the written record (course Lecture IV.4, drafts_chapter4 §IV.4, I103) already says "path complement", which is consistent with what follows; the mis-statement was only in a relayed summary, not in the repo. Read the rest as a clarification: the referee wrote that the complement sends the R5 classes onto the classes of x³+x²+4x+3. In fact the complement sends them onto the shell-2 classes (0 of 1475 classes land on f₃). f₃ is reached by word reversal, and f₃ is the 3/s image of shell-2.
- **Classification (PROVED criterion + VERIFIED scans).** A point P on the physical line and a point Q on the image curve σC (σ ∈ {swap, rev}) always satisfy c(Q) ≥ σ·c(P) gradewise once P is saturated, with equality iff Q is saturated too (Theorem 4). Without saturation only coincidences could relate the tables, and none was seen.
  - Scans: quadratic lifts with digits {−1, 0, 1}, and cubic lifts with digits {0, 1}, T ≤ 12. Every match had both sides saturated, and every non-match had an unsaturated side.
  - Quadratics give no non-trivial pair.
  - Cubics give three Klein orbits of four points each. Two of them stay saturated to T ≥ 19; one breaks at T = 13, exactly where its tables stop matching.
- **Reading for "roots are indicators of symmetries" (INFERENCE).** The carrier of a table symmetry is the collision *curve* in the (x, t)-torus, with t a coordinate, rather than the root.
  - A point inherits its curve's symmetries exactly as long as it is a *simple point* of the collision-curve arrangement.
  - Several points tested become multiple points: E1 at T = 11, x²+3x+3 at T = 7 (5 of 7 points tested; "most" is not established).

## 1. Setting: words, paths, two variables

A word u = (a₁, …, a_L) has partial sums S_i, total T = S_L and excess E = T − L. Its path p(u) ∈ {R, U}^{T−1} has R at the positions of the partial sums S_1, …, S_{L−1}. This is Chapter IV, Definition IV.1.1. Give the grid point (N, Z) the weight X^N Y^Z, and let Π_u(X, Y) be the sum of the weights of the T vertices of p(u). Put the second variable t in place of the 3:

  W_u(x, t) = Σ_{i<L} t^i x^{T − S_{i+1}},  D_{u,v} = W_u − W_v  (u, v of the same L and T).

**Lemma 1 (two-variable merge lemma).** *PROVED (paper); VERIFIED on 300 random pairs (e544 `sym`, sympy, exact).* For u, v of the same (L, T),

  W_u − W_v = x^{T−1}·(x − 1)/(t − 1)·(Π_u − Π_v)(t/x, 1/x).

*Proof.*
1. At X = t/x, Y = 1/x the vertex after k steps with N right steps has weight w_k = t^N x^{−k}.
2. The letter i+1 ends at position S_{i+1}. The vertex k = S_{i+1} − 1 has N = i, so x^{T−1} w_k = t^i x^{T−S_{i+1}}. Hence W_u = x^{T−1}(R + e), where:
   - R is the sum of w over the vertices from which the path steps right;
   - e = t^{L−1}x^{−(T−1)} is the weight of the end vertex.
3. A step right multiplies the weight by t/x, and a step up by 1/x. So Π − 1 = (tR + U)/x, where U is the sum over the up-starting vertices.
4. Together with Π = R + U + e this gives R = (Π(x − 1) + e − x)/(t − 1).
5. The term e − x is common to u and v. ∎

At t = 3 this is Lemma IV.1.2. So for g ∉ {0, 1}, u and v merge at g iff Π_u = Π_v at P_g := (X, Y) = (3/g, 1/g). The **physical line** is the subtorus ℓ = {X = 3Y} of G_m²; in (x, t) it is t = 3.

**What e543 computes.**
- e543 works in the ring ℤ[g]/(f). There W_u = W_v iff f(x) divides D_{u,v}(x, 3) in ℚ[x] (f is monic), i.e. iff D vanishes at *every* complex root of f at once.
- For irreducible f this is the same as vanishing at any one root. In particular it is the same as vanishing at the unique root of f in ℤ₃ with g ≡ 2 mod 3.
- That root exists for R5 and shell-2: both are ≡ x²(x + 1) mod 3, with the simple root −1 ≡ 2, so Hensel's lemma applies. Both are irreducible, with discriminants −327 and −2511.
- The tables are therefore properties of the Galois orbit of P_g, i.e. of the maximal ideal 𝔪_P ⊂ ℚ[X^±, Y^±]. The 3-adic embedding plays no role in them.

## 2. The Klein group on the torus

Let swap exchange R and U (the path complement, "swap without reversal"), let rev reverse the path (which is word reversal), and let τ = rev∘swap be the mirror. Then V = {id, swap, rev, τ} ≅ (ℤ/2)².

**Proposition 2.** *PROVED (paper); VERIFIED on 300 random paths, with a wrong variant that fails on all 300.* For a path p with a R-steps and b U-steps:

  Π_{swap p}(X, Y) = Π_p(Y, X),  Π_{rev p}(X, Y) = X^aY^b·Π_p(1/X, 1/Y),  Π_{τp}(X, Y) = X^bY^a·Π_p(1/Y, 1/X).

*Proof.* The vertex maps are (N, Z) ↦ (Z, N), (a − N, b − Z) and (b − Z, a − N). ∎

The τ case is Theorem IV.2.2. On the torus, V acts by

  swap (X, Y) ↦ (Y, X),  rev (X, Y) ↦ (1/X, 1/Y),  τ (X, Y) ↦ (1/Y, 1/X).

In (x, t) the same maps are

  swap (x, t) ↦ (x/t, 1/t),  rev (x, t) ↦ (1/x, 1/t),  τ (x, t) ↦ (t/x, t).

On difference polynomials, Lemma 1 and Proposition 2 give the following. *VERIFIED (sym); the wrong exponent t^{L−1} fails.*

  D_{rev u, rev v}(x, t) = t^{L−2} x^T·D_{u,v}(1/x, 1/t),  (x − t)·D_{swap u, swap v}(x, t) = t^{T−1}(1 − x)·D_{u,v}(x/t, 1/t).

The key feature: **only τ preserves the physical line ℓ**, because τ fixes t. Both swap and rev invert the base and send ℓ = {t = 3} onto ℓ′ = {t = 1/3}. So on a single line t = const they are invisible, and this is why the one-variable analysis could not see the R5 / shell-2 symmetry.

Swap and rev preserve the total T. Rev preserves the grade (L, E); swap and τ send (L, E) to (E + 1, L − 1).

## 3. Curves, saturation, transfer

For an irreducible curve C = V(A) ⊂ G_m² over ℚ, let

  M(C) = {(u, v) : same content, A divides Π_u − Π_v},  M(P) = {(u, v) : same content, Π_u(P) = Π_v(P)}.

Here P is a point of the torus, i.e. a Galois orbit of points.

**Theorem 3 (equivariance).** *PROVED (paper).* For σ ∈ V: M(σC) = σ·M(C) and M(σP) = σ·M(P). For P ∈ C, M(P) ⊇ M(C). Moreover M(P) = ∪_{C ∋ P} M(C) over the irreducible curves through P.

*Proof.* Proposition 2, because monomials are units on the torus. For the last claim: if Π_u − Π_v vanishes at P, then some irreducible factor vanishes at P and defines a curve through P. ∎

**Definition.** P ∈ C is **C-saturated at total T** (a *simple point* of C at T) if M_T(P) = M_T(C). Equivalently, every pair of total T that merges at P merges identically on C.

**Theorem 4 (transfer).** *PROVED (paper).* Let σ ∈ {swap, rev}, P ∈ ℓ ∩ C and Q ∈ ℓ ∩ σC. If P is C-saturated at T, then for every grade γ of total T,

  c_γ(Q) ≥ c_{σγ}(P),

with equality for all grades of total T iff Q is σC-saturated at T. Here σγ = γ for rev and σγ = (E + 1, L − 1) for swap.

*Proof.*
1. By Theorem 3, M_T(Q) ⊇ M_T(σC) = σM_T(C) = σM_T(P).
2. Merging at a point is an equivalence relation (equality of Π values), and its classes lie inside one grade. So the classes of σM_T(P) refine those of M_T(Q).
3. The count c = Σ_classes n(n − 1) can only grow under coarsening, and it stays the same iff the two partitions agree.
4. The partitions agree iff M_T(Q) = M_T(σC). ∎

**Corollary 5 (the digit-reversal rule).** *PROVED (paper).*
1. Write the curve as F(x, t) = x^d A(t/x, 1/x), where A ∈ ℤ[X, Y] has total degree d and A(0, 0) = 1.
2. Then F = x^d + Σ_{k<d} c_k(t) x^k with deg c_k ≤ d − k: the support lies in the triangle i + k ≤ d.
3. The swap image is F^swap(x, t) = t^d F(x/t, 1/t) = x^d + Σ_k t^{d−k} c_k(1/t) x^k. It reverses each coefficient c_k as a digit string of length d − k + 1.
4. The rev image x^d t^e F(1/x, 1/t) is monic when c_0 is a monomial. In cell language it is the cell diagram of A turned by 180°, while swap transposes the diagram.
5. Mod 3: f ≡ x^d + Σ c_k(0) x^k, while f^swap ≡ x^d + Σ [t^{d−k}]c_k · x^k. So admissibility (a simple root ≡ 2 mod 3) of f is read off the low digits, and that of its swap partner off the top digits.

**Remark 6 (transport is never Galois).** *PROVED (paper).*
- ℓ and ℓ′ are disjoint subtori defined over ℚ: X = 3Y and Y = 3X together force X = 0.
- So Q ∈ ℓ and σP ∈ ℓ′ are never Galois-conjugate, and they have different maximal ideals.
- Hence curve transport is never an instance of the Galois mechanism of Theorem IV.2.3. An exact relation for *all* T needs saturation for all T.
- Two mechanisms therefore produce equal or transposed tables:
  - (a) *Galois*: τ at 3-reciprocal points, exact in all degrees;
  - (b) *curve transport*: swap or rev, exact exactly as long as both points are simple.

## 4. R5 and shell-2

The smallest R5 merge is (1,1,4) | (3,2,1), of grade (3, 3):
- D = g(g − 1)(g³ + 4g² + 3g + 3);
- the paths are RRUUU and UURUR;
- the cell polynomial is A₁ = 1 + X + Y + XY + XY². The region between the paths has cells (0,0), (0,1) in column 0 and (1,0), (1,1), (1,2) in column 1.

The Klein orbit of A₁ (e544 `r5`):

| σ | A (cell diagram) | F(x, t) | f = F(x, 3) | relation of tables to R5 |
|---|---|---|---|---|
| id | 1+X+Y+XY+XY² | x³+(1+t)x²+tx+t | x³+4x²+3x+3 (R5) | — |
| swap | 1+X+Y+XY+X²Y (transpose) | x³+(1+t)x²+tx+t² | x³+4x²+3x+9 (shell-2) | transposed |
| rev | 1+Y+Y²+XY+XY² (turned 180°) | x³+x²+(1+t)x+t | x³+x²+4x+3 | **equal** (new) |
| τ | 1+X+X²+XY+X²Y | x³+tx²+(t+t²)x+t² | x³+3x²+12x+9 (3/s image) | transposed (Theorem IV.2.2) |

**Numbers (VERIFIED, exact; e544 `r5 20 13`, 30 s).**
- For T ≤ 20 each of the four points has 1,364,124 off-diagonal merges.
- **Saturation:** the point table equals the curve table at all four points, with 0 differing grades.
- **Theorem check:** the curve tables satisfy swap C = transpose C, rev C = C and τC = transpose C, with 0 differing grades.
- **Predictions:**
  - shell-2 = transpose R5: 0 violations; this is consistent with (not an extension of) e543's T ≤ 21 point check;
  - f₃ = R5: 0 violations.
- **Wrong variants fail:**
  - R5 against its own transpose: 128 bad grades;
  - shell-2 against R5 untransposed: 128 bad grades;
  - f₃ against transpose R5: 98 bad grades at T ≤ 18.
- **Class by class (T ≤ 13).** swap(R5 classes) = shell-2 classes (1475/1475), rev(R5 classes) = f₃ classes (1475/1475), and τ(R5 classes) = x³+3x²+12x+9 classes (1475/1475). swap(R5 classes) against the f₃ classes matches 0/1475. So the referee's identification was wrong; see the CORRECTION in §0.
- **Wrong lifts (T ≤ 18).**
  - The literal hint x³ + 4x² + tx + t (4 kept as a constant) predicts the partner x³+12x²+3x+9, which has **0** merges against 272,612.
  - The t-free lift predicts x³+12x²+27x+81 = 27 f(x/3): 0 merges.
  - The nearby polynomials x³+4x²+3x+10 and x³+4x²+3x+6 have 0 merges.
  - So the lift is not arbitrary: it is the cell polynomial of an actual merge, with digits in {0, 1}.

**Status of the e543 fact.**
- For T ≤ 20 it follows from Theorem 4 together with the VERIFIED saturation: a computer-assisted exact finite check, explained.
- For all T it is **CONJ S-R5** (saturation of R5 and shell-2 by C₁ and swap C₁ persists). Given only R5's saturation, c(shell-2) ≥ transpose c(R5) would follow. Unconditionally, c(P) ≥ c^{C₁} for every point on C₁ (Theorem 3).
- No structural reason for the persistence is known. R5's conjugates have moduli 3.374 and 0.943 (twice), so Theorem IV.4.3 does not apply.

## 5. Classification

**Criterion (PROVED, Theorem 4).** A pair (P, Q) of points on ℓ has σ-related tables up to total T0 if both of the following hold:
- P lies on C and Q lies on σC, for some irreducible curve C and σ ∈ {swap, rev};
- both points are saturated up to T0.

The "if" direction is the theorem. The converse direction ("σ-related tables force a common curve") is only VERIFIED in the scans below.

**Scans (VERIFIED, e544 `scan`).** Each monic lift F with support in the triangle i + k ≤ d gives f = F(·, 3) and the partner f^σ. Lifts were skipped when f or the partner was reducible or the partner was not monic. Tables were compared at T ≤ 12, and the saturation of both sides was recorded.

- **d = 2, digits {−1, 0, 1} (243 lifts).**
  - 8 swap matches and 8 rev matches, all *trivial*: the partner is the 3/s image or the same point. Examples: x²+9 ↔ x²+1 and x²+3x+9 ↔ x²+x+1.
  - 6 non-matches, each with an unsaturated side.
  - **No non-trivial quadratic pair exists in this box.** E1's digit partner x² + 3x + 3 (the swap of F = x² + x + t) fails: E1 is not saturated, see below.
- **d = 3, digits {0, 1} (512 lifts).**
  - 12 non-trivial swap matches and 12 non-trivial rev matches, all with both sides saturated.
  - 4 non-matches, each with exactly one side unsaturated.
  - The matches form three Klein orbits:

| orbit (cell polynomial A) | id | swap | rev | τ | saturated up to |
|---|---|---|---|---|---|
| 1+X+Y+XY+XY² | x³+4x²+3x+3 (R5) | x³+4x²+3x+9 | x³+x²+4x+3 | x³+3x²+12x+9 | ≥ 20, all four |
| 1+X²+X²Y | x³+9x+9 | x³+x+3 | x³+x²+9 | x³+3x²+3 | ≥ 19, all four (247,998 merges each) |
| 1+X+X²Y | x³+3x²+9 | x³+x²+3 | x³+3x+9 | x³+3x+3 | id, τ to 12; swap, rev to 13 |

(the first column of the third row is the curve F = x³ + t x² + t²; x³+x²+3 is the "cubic overlap root" of Lecture IV.2)

**Predicted-pair tests (e544 `pairs 18`, exact, T ≤ 18; partner and its prediction).**

| predicted relation | result |
|---|---|
| R5 → shell-2 (T) | 0 violations (272,612 merges each) |
| R5 → x³+x²+4x+3 (E, new) | 0 violations |
| x³+9x+9 → x³+x²+9 (E) | 0 violations (111,322 each) |
| x³+9x+9 → x³+x+3 (T) | 0 violations |
| x⁴+3x³+9x²+27 → x⁴+x³+x²+3 (T; orbit 1+X+X²+X³Y) | holds for T ≤ 17. At T = 18, 1 grade differs: (6, 12), 6820 against 6826. id first becomes unsaturated at T = 18; the partner is saturated to 19 |
| x³+3x²+9 → x³+3x+9 (E), → x³+x²+3 (T) | hold for T ≤ 12. From T = 13: 21 grades differ, all with the partner *below* id, i.e. in the direction Theorem 4 allows |
| x⁴+3x³+9 → x⁴+3x+9 (E), → x⁴+x³+9 (T) | hold for T ≤ 13. 15 grades differ afterwards, same direction |
| D4 = x³+x²−3 → x³−3x−3 (E; D4 saturated to 13, partner to 11) | 27 grades differ (expected: not saturated) |
| E1 → x²+3x+3 (T; E1 saturated to 10, partner to 6) | 78 grades differ (expected) |
| wrong lifts and nearby polynomials (§4), R5 → f₃ transposed, x³+3x²+9 → x³+3x+9 transposed, x³+3x²+9 → x³+3x+6 | all fail (91–100 bad grades) |

**Where saturation breaks (e544 `extra`, `sat 17`): other merge curves pass through the point.**
- **E1** is simple for T ≤ 10. At T = 11 five new irreducible curves through E1 appear, of total degree 8–9. An example: 1 + Y + Y² + Y³ + X + XY + … (full list in the e544 output); its slice is x⁸ + 4x⁷ + 13x⁶ + … + 81, a multiple of x² + x + 3.
- **x² + 3x + 3** is simple only for T ≤ 6. At T = 7 it picks up the torsion coset X²Y² − XY + 1 = Φ₆(XY). Indeed XY = 3/g² = −1/(g + 1) is a primitive 6th root of unity. This gives 16.5M merges against E1's 1.1M at T ≤ 18.
- **x³ + 3x² + 9** gains at T = 13 a degree-10 curve, from the pair (1,1,2,1,1,4,2,1) | (3,1,1,1,3,1,1,2).
- **D4** gains, at T = 14, at least seven curves of total degree 11–12.
- INFERENCE: binomial curves (torsion cosets X^aY^b = ζ) are the merge-rich ones. Examples: g = −1 is Y = −1, the point x² + 3 is XY = −1, and x² + 3x + 3 is Φ₆(XY) = 0.

## 6. What this says about "roots are indicators of symmetries"

*INFERENCE, except where labelled. **Caveat (review):** the evidence for the principle below is one admissible instance (R5 / shell-2) plus two cubic orbits whose points are not admissible, in a scan of curves of total degree ≤ 3 with small digits and tables compared at T ≤ 12; it is a working hypothesis, not an answer. The transposition itself rests on CONJ S-R5 (saturation for all T), for which no reason is known, so "why" in the title is the mechanism given saturation.*
- **The object.** The natural object is the **collision-curve arrangement** 𝒜 in the torus G_m²: the union of the irreducible factors of all Π_u − Π_v. Equivalently, it lives in the (x, t)-plane with t = 3 promoted to a coordinate.
  - 𝒜 is V-invariant (PROVED, Theorem 3).
  - The physical parameter space is one line ℓ ⊂ G_m².
  - The table of P ∈ ℓ is the union of the curve tables of the curves of 𝒜 through P (PROVED).
- **The refined principle.** *Curves carry symmetries; a point inherits its curve's symmetries while it is a simple point of 𝒜.*
  - The one-variable root g sees only the Galois symmetries, of which τ at norm-3 points is the one that matters.
  - The base-inverting symmetries swap and rev live on the curve. They reach the physical line only through a *second* intersection of the image curve with ℓ.
  - So the answer to the question "is the right object the two-variable collision variety with t = 3 a coordinate?" is **yes**, with the caveat that it is a curve arrangement and the relevant notion is simple versus multiple points.
- **Limits.**
  1. Simplicity is VERIFIED only up to a finite T. Most points tested become multiple: E1 at 11, D4 at 14, O₃ at 13, the quartic at 18. R5's orbit and O₂ are still simple at T = 19–20, and whether they stay simple is open (CONJ S).
  2. θ_c. Among the pairs found, the only one with *both* points admissible (a root ≡ 2 mod 3) is R5 / shell-2. It is a transposition, and the two numerical θ_c differ (0.512 and 0.530, e336). In every rev pair found (equal tables) the partner is non-admissible; for example x³+x²+4x+3 ≡ x(x − 1)² mod 3. So this note gives no θ_c prediction.
     - If the threshold were a function of the graded table K alone, an admissible rev pair would have equal thresholds. θ_B is such a function, through B₀ = 1 − 1/K − x − y (drafts_mirror_renewal). Whether θ_c = θ_B is I101's open question.
     - The ADM scan (§7) found none among cubic lifts with digits {−1, 0, 1}.
  3. Lemma D and the measure are untouched. This is a structural statement about exact merges.
- **Link to track Δ.** trackDelta §5–6 found that (g, t) = (2, 3) is a multiple transversal point of overlap curves for infinite words. The present picture says that multiplicity is what breaks curve symmetries: a simple point has the table of its curve, while a multiple point mixes several.

## 7. Next

- **ADM scan, done (VERIFIED, e544 `ADM=1 scan 3 -1,0,1 12`, 407 s).** Of the 19,683 cubic lifts with digits {−1, 0, 1}, restricted to pairs with both points admissible and the tables compared at T ≤ 12:
  - The only pair with nonempty tables is R5 ↔ shell-2 (swap), found in both directions. It matches, and both sides are saturated.
  - Every other admissible swap pair has no merges at all up to T = 12: 763 such cases.
  - All 24 admissible rev pairs (the equal-table relation) are empty.
  - So **no admissible equal-table pair exists in this box**, and R5 / shell-2 is the unique admissible transposed pair. Reading (INFERENCE): the R5 / shell-2 coincidence is as special as it looked, and a θ_c test of "equal tables ⇒ equal threshold" needs larger digit boxes or higher degree.
- **Fresh adversarial review of Theorem 4 and of §4–5: pending** (standing rule; not done in this session).
- **Lean candidates (pure algebra).** Lemma 1, Proposition 2, and Theorem 4 at a fixed finite T. A `decide` certificate of the R5 saturation at small T would turn the T ≤ T0 transposition into a LEAN statement.
- **Simple-point persistence.** Is there any mechanism, for example a height or 3-adic argument, that keeps R5 simple? Or do extra curves through R5 appear at some T > 20?
- **Curve tables as lower bounds.** c(P) ≥ c^C for every P on C, at *any* t (PROVED). Is a curve table a usable certified sub-table for renewal certificates at admissible points?

## Reproduction

```
cd experiments
./run_capped.sh --mem=3 --rss=3 --cores=1 --timeout=3000 python3 e544_two_variable_symmetry.py sym
./run_capped.sh ... python3 e544_two_variable_symmetry.py r5 20 13
./run_capped.sh ... python3 e544_two_variable_symmetry.py orbits 12 7
./run_capped.sh ... python3 e544_two_variable_symmetry.py scan 2 -1,0,1 12      # and: scan 3 0,1 12
./run_capped.sh ... python3 e544_two_variable_symmetry.py sat 19 "t**2*x+t**2+x**3" "t+x**3+x" ...
./run_capped.sh ... python3 e544_two_variable_symmetry.py pairs 18
./run_capped.sh ... python3 e544_two_variable_symmetry.py extra "x**2+x+3" "X*Y+Y+1" 12
```


---

**Review (2027-01-02, fresh referee, independent exact code).** (1) Klein group, D_rev / D_swap identities, Lemma 1: HOLDS (rederived; curve images checked). (2) Transfer theorem: HOLDS WITH CAVEATS: correct (equivariance plus strict convexity of n(n−1) under coarsening) but nearly tautological; "curve merge set" must be read as A | Π_u − Π_v in Q[X^±, Y^±] (⇔ F | D in Q(t)[x] for primitive irreducible F not associate to x, t, x−1, t−1), which is what the code tests; "simple point" and "saturated" differ in general (R5, shell-2 are also geometrically simple for T ≤ 14, 4948 merged pairs); Remark 6 and "exact exactly as long as both are simple" overstate: the theorem only excludes a match with exactly one side saturated, not a coincidental match with both unsaturated. (3) Computations and Kronecker bound: HOLDS (independent lift check T ≤ 16 at R5 and shell-2, 52,996 merges each; E1 first unsaturated at T = 11 via (1,1,1,2,2,4) | (5,2,1,1,1,1)). (4) Class-by-class statement: HOLDS, reproduced with 1475 classes; corrections above. (5) Scans: HOLDS WITH CAVEATS: the 24 matches are 3 independent facts (Klein orbits); pairs with both tables empty were skipped (405 swap, 54 rev in the cubic scan); most of the saturation pattern is forced by the theorem; all range qualifiers apply. (6) Labels: mostly accurate; overreach corrected above.
