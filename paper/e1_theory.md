# The E1 gap: arithmetic of the pair chain at g = E1

Theory note (2027-01-01). Target: θ_c(E1). Numerically it is ≈ 0.564 (e336). It is certified ≥ 0.534, with closed-excursion certificates saturating near 0.546, and LEAN ≤ 0.511 (`BetOverlapFam`). See `overlap_locus.md` §1b, §2 and the e336 table.

Prior-art grep: the pair walk with carries is `wall.md` §1–§7 (the "frozen carry" of wall.md l.349–436). The finite-type / neighbor-type method for self-similar measures with overlaps is Feng, Lau–Ngai and Ngai–Wang (SOURCED via QUEUE.md item 52; PDFs not verified). Hare–Vávra (p-adic, finite type) is in lq_3adic.md l.850. Nothing below on the number field of E1 was found in the notes.

## 1. The field of E1

E1 is the root ≡ 2 mod 3 of g² + g + 3 in ℤ₃, i.e. E1 = (−1+√−11)/2 (PROVED, standard).
- K = ℚ(√−11). The polynomial has discriminant −11 ≡ 1 mod 4, squarefree, so O_K = ℤ[E1].
- N(E1) = 3. Since −11 ≡ 1 mod 3 is a square mod 3, the prime 3 splits: 3 = 𝔭 𝔭̄.
- Our embedding K → ℚ₃ is the one at 𝔭, where E1 is a unit (E1 ≡ 2). At 𝔭̄, v(E1) = 1, so (E1) = 𝔭̄. The conjugate Ē1 = 3/E1 is a unit at 𝔭̄ and has v_𝔭 = 1.
- At the complex place, |E1|_∞ = √3.
- 1/E1 = Ē1/3 ∈ O_K[1/3]. So every word value Σ 3^i g^{−S_i} lies in O_K[1/3]. Only three places see anything: 𝔭, 𝔭̄ and ∞.

## 2. The pair chain and its three sizes

For two words with partial sums S_i, S′_i, put δ_i = S_i − S′_i and Δ_l = Σ_{i<l} 3^i (g^{−S_i} − g^{−S′_i}). The normalized carry is F_l = Δ_l g^{S′_{l−1}} / 3^l ∈ K.

**Lemma 2.1 (recursion and survival; PROVED).**
- F_{l+1} = (g^{b} F_l + g^{−δ_l} − 1)/3, where b is the l-th letter of the second word.
- Y_u ≡ Y_v mod 3^n ⇔ F_l ∈ O_𝔭 for every l ≤ n (prefix reductions).
- Q_n(g) = Σ over surviving pair paths of length n of Π 3p(a)p(b).
(These are the same as the −1 formalism of tangent_span_theory.md with g^b in place of g^{−b}; wall.md has it for general g.)

**Lemma 2.2 (one-step weight depends on F mod 3 only; PROVED, elementary; a restatement of the parity/digit structure in wall.md).** Write o = 1/(1+θ) and e = θ/(1+θ) for P(letter odd) and P(letter even). Since g ≡ −1 mod 3, the survival condition for one step depends only on F̄ = F mod 3 and on the parity of δ. The total weight w(F̄, δ mod 2) of the surviving steps is:

| F̄ \ δ | even | odd |
|---|---|---|
| 0 | 3(o²+e²) = 3ρ | 6oe |
| 1 | 3oe | 3o² |
| 2 | 3oe | 3e² |

- Both columns average to exactly 1 over F̄, for every θ.
- At θ = ½ the entries are 5/3, 2/3, 2/3 (δ even) and 4/3, 4/3, 1/3 (δ odd).
- Check: at g = −1, F stays ≡ 0 forever with δ even, which recovers Q_n(−1) = (3ρ)ⁿ (course Thm 4.2).

**Reading.** Q_n is a multiplicative (Feynman–Kac) functional of the carry-residue process F_l mod 3: 3ⁿ times a product of per-step survival probabilities. If the residues F_l mod 3 were equidistributed along the pair process, the rate would be exactly 1: the neutral, "box-equidistributed" case. Growth means the residues sit too often at F̄ = 0 with δ even (weight 3ρ). This is where "equidistribution of boxes" lives: **L² boundedness is an equidistribution statement for the digits of the carry.**

**Lemma 2.3 (three-place bounds at E1; PROVED).** For a surviving carry F_l (normalized with the 𝔭̄-absolute value |3|_{𝔭̄} = 1/3):
- (𝔭) |F_l|_𝔭 ≤ 1 (survival).
- (𝔭̄) |F_l|_{𝔭̄} ≤ 3^{1 + max_{i<l} δ_i^+}. The i-th term has 𝔭̄-size 3^{(l−i) − (S′_{l−1} − S′_i) + δ_i^+}, and S′_{l−1} − S′_i ≥ l − 1 − i.
- (∞) |F_l|_∞ ≤ Σ_{i<l} 3^{Σ_{m>i}(b_m/2 − 1)} (1 + 3^{−δ_i/2}). Each letter b of the second word multiplies the archimedean size by 3^{b/2 − 1}.
- At every other prime, F_l is integral.

So the pair chain at E1 lives on O_K[1/3]. It is expanding at 𝔭 (the factor 1/3, offset by the survival constraint), bounded at 𝔭̄ in terms of the gap, and at ∞ it drifts by b/2 − 1 per letter. Note that b/2 − 1 has mean zero exactly when the mean letter is 2, i.e. θ = ½. At ∞ the chain is neutral exactly at the L² threshold. Whether this is a coincidence or an explanation is open (SPECULATION).

**Lemma 2.4 (finiteness; PROVED).** For D, R ≥ 0, the set V_{D,R} of states (δ, F) with |δ| ≤ D, F ∈ O_K[1/3], |F|_𝔭 ≤ 1, |F|_{𝔭̄} ≤ 3^{1+D} and |F|_∞ ≤ R is finite. It has at most (2D+1)·(1 + π·3^{1+D}R² / (√11/2) + O(3^{(1+D)/2}R)) elements.
*Proof.* E1^{1+D}·F ∈ O_K: it is integral at 𝔭 and 𝔭̄ by the bounds and at every other prime by construction. Its archimedean size is ≤ 3^{(1+D)/2}R. Now count lattice points of O_K (covolume √11/2) in a disc. ∎

## 3. Lower bounds by finite Perron roots

Let M(θ) be the weighted transition matrix of the pair chain on all surviving states. For a finite set V of states containing the diagonal 0 = (δ = 0, F = 0), let M_V be its restriction to V.

**Proposition 3.1 (PROVED).** Q_n(E1) ≥ (M_V^n)_{00}. So λ(E1, θ) ≥ ρ_0(M_V(θ)), the Perron root of the irreducible class of 0. Hence θ_c(E1) ≥ θ_V, where θ_V is defined by ρ_0(M_V(θ_V)) = 1. The map V ↦ θ_V is monotone.
*Proof.* Paths that start and end at 0 and stay in V are surviving paths, and all weights are nonnegative; then apply Perron–Frobenius. ∎

**Proposition 3.2 (PROVED, renewal identity).** Σ_n Q_n x^n = (1 + O(x)) / (1 − A x − G(x)). Here G is the generating function of the closed excursions (first return to 0) and O that of the open ones (leave 0 and survive without returning). Moreover Σ_n (M^n)_{00} x^n = 1/(1 − Ax − G(x)) exactly.

Consequences:
- The closed-excursion certificates of overlap_locus §2 are truncations of G by length. A finite V instead sums every cycle inside V geometrically, including arbitrarily long excursions that wander among the states of V. So θ_V ≥ (any length-truncated certificate using only paths inside V). It is the natural way to push the certified bound past 0.546 (INFERENCE: the 0.546 "saturation" is plausibly a length-truncation artefact of G rather than a property of G).
- λ(E1) = max(growth of (M^n)_{00}, growth of the open part). By Lemma 2.2 the open part has rate exactly 1 per step *if* its carry residues equidistribute. So **CONJ E1-a: λ(E1, θ) = max(1, 1/R(θ)), where R is the convergence radius of 1/(1 − Ax − G(x)).** Under CONJ E1-a, θ_c(E1) is determined by the closed part alone, and θ_c(E1) = lim θ_{V_{D,R}} as D, R → ∞.

## 4. What closing the gap would take

- **From below (exceptional up to θ):** compute θ_V for V = V_{D,R} with exact rational arithmetic in O_K. This is a finite eigenvalue problem, and certified bounds are possible (interval Perron roots). Lemma 2.4 makes the state space explicit. This is a computation, not yet done; numerics are paused by request. Prediction: θ_{V_{D,R}} increases toward ≈ 0.564.
- **From above (bounded beyond θ):** one needs the open part to be at most neutral. That is an equidistribution statement for the carry digits along paths that escape to large |F|_∞ or |δ|. It is the E1 analogue of the LE / CONJ E′ family in wall.md and l2_geometry §7.8. No proof. This half is as hard as the main line: **the E1 gap is a finite problem from below and an equidistribution problem from above.**
- The archimedean drift b/2 − 1 of Lemma 2.3 suggests a mechanism for the upper half. For θ > ½, surviving paths that leave V tend to drift to large |F|_∞, where the carry is "archimedean-generic". A proof would need that large |F|_∞ forces near-uniform F mod 3 (SPECULATION).

## 5. Status

| statement | label |
|---|---|
| §1 arithmetic; Lemmas 2.1–2.4; Props 3.1–3.2 | PROVED (paper), elementary; fresh review pending |
| Lemma 2.2 table | restatement (parity/digit structure, cf. wall.md) |
| "0.546 is a truncation artefact"; CONJ E1-a | INFERENCE / CONJ |
| ∞-neutrality at θ = ½ as an explanation; drift mechanism | SPECULATION |
