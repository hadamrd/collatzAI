# Is the irreducible-merge series B₀ rational or algebraic? (DRAFT, 2027-01-02)

Question (I106, from the "Frobenius" discussion): a rational B₀(x, y) at E1 would mean a finite transfer operator behind
the merge counts, the analogue of rationality of a zeta function. The merge *language* is not regular (drafts_merge_graph,
Myhill–Nerode), but a non-regular language can still have a rational counting series. Script `experiments/e551_B0_rational.py`;
data: exact tables of e537/e538 (E1 window L ≤ 17, E ≤ 14, mirror-extended; b = −2 window 16 × 13). This note does
not bear on the Collatz conjecture.

**Method.** Exact linear algebra mod p = 2⁶¹ − 1 on the known, down-closed window (377 coefficients at E1, 113 nonzero).
- Rational (d, d′): P·B₀ = Q with deg P ≤ d, deg Q ≤ d′ (total degree): equations [P·B₀]_{ij} = 0 on every known
  (i, j) with i + j > d′.
- Algebraic of degree k: Σ_{r ≤ k} P_r B₀^r = 0 with deg P_r ≤ d, on every known (i, j).
- A relation over ℚ reduces to one mod p, so **nullity 0 mod p rules out any relation over ℚ of that size**: the
  negative results below are rigorous for the stated degree bounds (computer-assisted, exact), not just numerical.
  Positive nullities mod p would still need lifting to ℚ.
- ~~Over-determination (#equations − #unknowns) is ≥ 150 in every test reported.~~ **CORRECTION (review):** that count included 92 strip rows and rows that are zero outside the support cone. The effective margin (nonzero equations − unknowns) is 107 for E1 rational (8, 12), 84 for E1 algebraic k = 4, d = 5, 78 for b = −2 rational (8, 12). No nullity-0 claim is affected.

**Controls.**
- g = −1 (K has a square-root branch point, PROVED in drafts_E1a_B0): no rational relation up to d = 8, and an
  algebraic degree-2 relation appears at d = 3 (nullity 1, top coefficient nonzero), as it must.
- Synthetic rational R = x²y²/(1 − xy − x²y − xy²) on the E1 window: found at d = 3, d′ = 5, as it must.
- At the edge (review): a random synthetic rational with deg P = 8, deg Q = 12, vanishing on rows 0, 1, on the E1 window,
  is found exactly at (8, 12) (nullity 1) and not at (7, 12) or (8, 11).
- Caveat (review): positive controls only guard against code bugs (a true relation always lies in the kernel); the −1
  "not rational" result is not a discriminating control. The −1 algebraic and D-finite hits are genuine code checks.
- The synthetic control has the same min degree (4) and the same reach of its powers into the window as E1
  (nonzero window entries of R^r: 109, 81, 57, 37, 21, 9 against E1's 113, 83, 57, 37, 21, 9), so the two are comparable.

**Dependencies (review).** The exclusions are mirror-free and strip-free: without the mirror extension (box only,
255 cells) rational (8, 12) and algebraic (2, 5) still have nullity 0 over ℚ, and the strip rows p ≤ 1 are identically
zero in the rational test. The one computational dependency is the exact e537 DP for grades of total degree 18–30;
the referee re-derived every c_{L,E} and B₀ grade up to total degree 17 by brute force from W (164 / 171 values at E1,
all match). On that brute-force triangle alone the rational exclusion holds up to (8, 10).

**Results.**
- **E1:** no rational relation with deg P ≤ 8, deg Q ≤ 12 (reproduced exactly over ℚ by the referee with independent
  code); extended by the referee (e551b, three primes): none with (deg P, deg Q) = (10, 14), (12, 14), (12, 18),
  (14, 16), or bidegree P ≤ (6, 6) with deg Q ≤ 16. (14, 16) needs the mirror: box-only it is underdetermined
  (104 equations, 120 unknowns) and the nullity 17 there means nothing. No algebraic relation of degree 2 with coefficient degree
  ≤ 5, of degree 3 or 4 with coefficient degree ≤ 5, or of degree 6 with coefficient degree ≤ 3 (all nullity 0 mod p).
  Label: computer-assisted exact exclusion for these sizes.
- **b = −2:** no rational relation with deg P ≤ 8; no algebraic relation of degree 2 or 3 (coefficient degree ≤ 5).
  The degree-4 and 6 "relations" (nullity 9, 20) are **vacuous in the top coefficients**: the nullity equals exactly the
  number of identically zero columns (the 9 columns of P₄ at (4, 5); the 20 columns of P₅, P₆ at (6, 3)); B₀⁴ meets the
  window only at (12, 12) and (13, 13). Deleting the zero columns gives nullity 0. (The E1 k = 6 test is rigorous but
  weak in the same way: P₆ is constrained by only 9 entries.)
- **D-finiteness in x (referee, e551b "dfin", e551c control).** Euler form Σ_{k ≤ r} p_k(x, y)·θ_x^k B₀ = 0 with
  θ_x = x∂_x, which needs only a down-closed window. E1 and b = −2: no annihilator for (order, coefficient degree) in
  {(1, 6), (1, 8), (2, 4), (2, 6), (3, 4), (3, 5), (4, 4)} (nullity 0 mod three primes). Control: g = −1 is found at
  (2, 4) (nullity 1, on the (23, 20) window). Label: computer-assisted exact exclusion.
  **CORRECTION (review):** the first version said the bivariate D-finite test needs more coefficients than the window
  has; at these sizes it does not.

**Reading.** (PROVED, computer-assisted, exact, not LEAN:) B₀ at E1 satisfies no rational relation of total degree
≤ 14/16, no algebraic relation of degree ≤ 4 with coefficient degree ≤ 5, and no x-differential equation of order ≤ 4
with small coefficients. At g = −1 (the parity class) the series is algebraic of degree 2 at coefficient degree 3 and
D-finite at (2, 4), so E1 is excluded well beyond the size where the −1 structure lives. That is the informative
contrast: −1 itself is not rational, so rationality is the wrong yardstick for "structure".
Quantified (review): a rational B₀ would have a linear representation over ℤ (not necessarily nonnegative); the
exclusion rules out those with det(I − M) of total degree ≤ 14, roughly ≤ 5 states with cone-monomial weights.
(SPECULATION:) the Frobenius / zeta-rationality analogy. Nothing here tests Weil-type structure, which would concern
point counts over a tower, not this generating function. **CORRECTION (review):** the first version labelled this
reading INFERENCE and proposed univariate slices as the next test; the rigorous slice B₀(t, t) reaches only t¹⁸, so a
Padé test there (m + n ≤ 17) is weaker than the bivariate test already done. Real D-finite guessing (Bostan–Kauers
style) needs hundreds of terms, far beyond tables at T ≈ 31.
(SOURCED from the referee's memory, not checked:) Frougny (1992), Berend–Frougny (1994): normalization automata for a
base β are finite iff β is Pisot. Here |g| = |3/g| = √3, no contracting conjugate, consistent with the non-regular merge
language. No literature on rationality of coincidence series at non-Pisot bases is known to us.

## Review (fresh referee, 2027-01-02): core HOLDS

Window exactness HOLDS (mirror and strips not needed; DP is the one dependency, brute-force-confirmed to total degree 17);
mod-p ⇒ ℚ logic HOLDS (reproduced over ℚ); the ≥ 150 margin FAILS (fixed); formulation HOLDS; controls HOLD WITH
CAVEATS; b = −2 artifact HOLDS (sharpened); D-finite remark FAILS (fixed, test added); interpretation partly overreach
(relabelled SPECULATION). Reviewer scripts: experiments/e551b_B0_review_rank.py, e551c_B0_review_dfin_ctrl.py.
