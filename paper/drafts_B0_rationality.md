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
- Over-determination (#equations − #unknowns) is ≥ 150 in every test reported.

**Controls.**
- g = −1 (K has a square-root branch point, PROVED in drafts_E1a_B0): no rational relation up to d = 8, and an
  algebraic degree-2 relation appears at d = 3 (nullity 1, top coefficient nonzero), as it must.
- Synthetic rational R = x²y²/(1 − xy − x²y − xy²) on the E1 window: found at d = 3, d′ = 5, as it must.
- The synthetic control has the same min degree (4) and the same reach of its powers into the window as E1
  (nonzero window entries of R^r: 109, 81, 57, 37, 21, 9 against E1's 113, 83, 57, 37, 21, 9), so the two are comparable.

**Results.**
- **E1:** no rational relation with deg P ≤ 8, deg Q ≤ 12; no algebraic relation of degree 2 with coefficient degree
  ≤ 5, of degree 3 or 4 with coefficient degree ≤ 5, or of degree 6 with coefficient degree ≤ 3 (all nullity 0 mod p).
  Label: computer-assisted exact exclusion for these sizes.
- **b = −2:** no rational relation with deg P ≤ 8; no algebraic relation of degree 2 or 3 (coefficient degree ≤ 5).
  The degree-4 and 6 "relations" (nullity 9, 20) are **window artifacts**: B₀ starts at total degree 6 there, and B₀⁴,
  B₀⁵, B₀⁶ have 2, 0, 0 nonzero entries in the window, so their columns are nearly free. Not evidence of anything.

**Reading (INFERENCE).** B₀ at E1 is not a small rational or small algebraic function, unlike the −1 case, where the
merge structure is a parity class and the series is algebraic of degree 2 with small coefficients. So if a finite
"Frobenius" exists at E1, it is not of small size. This does not exclude a large rational function, or D-finiteness
(not tested: the bivariate D-finite test needs more coefficients than the window has). The natural next test is the
univariate diagonal or the slice B₀(X(θ), Y(θ)) in one variable with more terms, which needs larger tables.
