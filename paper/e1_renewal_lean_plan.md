# Lean plan: the E1 renewal certificate (e496) as a LEAN theorem

Goal: `E1_exceptional_renew`: for the 3-adic root z ≡ 2 mod 3 of x² + x + 3, Q_n(z) → ∞ for every θ ∈ (½, θ₀].
- First target: θ₀ = 0.55 (e496 window L ≤ 7, E ≤ 6; certified 0.5519 there).
- Current LEAN: 0.511 (`BetOverlapFam.E1_exceptional_fam`).
- Computer-assisted (exact, audited): 0.5621 (window 17, 14).

Prior-art grep (2027-01-01):
- El Jaouhari's repo: the renewal files are Tao §7 (mixing). Nothing on exact merges, overlap roots or Q_n renewal bounds.
- Pratiher: no Lean.
- So: none.

## Mathematical chain (paper: e1_theory.md §3, §9.1; e496 docstring)

1. A block b = (u_b, v_b) is a pair of words of equal length ℓ_b and equal total, with W(u_b) = W(v_b) in ℤ[E1], where W(u) = Σ_i 3^i E1^{T − T_{i+1}}. The list B = diagonal letters (a, a) plus the e496 first-return pairs.
2. *Prefix-free*: no block pair is the ℓ-prefix pair of another. This follows from first-return, but is checked directly.
3. **Renewal inequality.** S_n := Σ_{w,w′} wt(w)wt(w′)[serg w = serg w′] ≥ Σ_b wt(u_b)wt(v_b)·S_{n−ℓ_b}. The map (b, t, t′) ↦ (u_b t, v_b t′) is injective by prefix-freeness and preserves the collision indicator by the exact merge. Hence Q_n ≥ Σ_b 3^{ℓ_b}wt(u_b)wt(v_b)·Q_{n−ℓ_b}.
4. For geometric letters, 3^ℓ wt(u)wt(v) = (3(1−θ)²)^ℓ θ^{2E}. So Σ_b = A_trunc + Σ_{L,E} f_{L,E} X^L Y^E.
5. Growth: Σ_b > 1 and Q > 0 give Q_n → ∞.

## Steps

| step | content | file | status |
|---|---|---|---|
| R1 | `serg_split` + **`serg_cat_eq`** (merged prefix + colliding tails ⇒ collision; forward direction only, all R2 needs), `serg_cat_eq_n`, `wext_append` | BetRenewSerg | **LEAN** (replay passed; audit BetRenewSergAudit + e498; review HOLDS WITH CAVEATS) |
| R2 | `Cs_eq` (collision-sum form), `block_le`, **`renewal_ineq`**, **`renewal_Qgm`** | BetRenewIneq | **LEAN** (replay passed; audit e499; review HOLDS WITH CAVEATS) |
| R3 | `powE`, `wE` (computable), `preL_eq_of_wE` (any comm ring, G²+G+3=0, Gh=1), **`pre_eq_of_wE`** | BetRenewE1 | **LEAN** (replay passed; audit BetRenewE1Audit; review HOLDS WITH CAVEATS) |
| R4 | renewal growth lemma (window minimum, no characteristic root) | **BetRenew** | **LEAN** (2027-01-01; replay passed; audit BetRenewAudit; review HOLDS WITH CAVEATS) |
| R5 (**LEAN**, BetRenewTab, chunked pairwise check) | block table (e497 window 7, 6: 368 ordered first-return pairs, VERIFIED = 2·f of the graded inversion) as a kernel-checked list: `decide` on wE equalities, equal totals and prefix-freeness; a Mathlib-free kernel file | BetRenewCertK | todo |
| R6 | assembly: Qgm → QgInf limit (as in `QgInf_E1fam`), z.appr compatibility (as in `E1_exceptional_fam`), interval certificate (lbI style, norm_num) on (½, 0.55] | BetRenewE1Inf | **LEAN** `E1_exceptional_renew` (review HOLDS) |

## Notes
- R2 replaces the Cauchy–Schwarz pairing `sq_sum_ge`. It keeps only the pair terms of the collision sum, with no squares of sums.
- R5 size: window (7, 6) gives about 370 ordered pairs of words of length ≤ 7, which is small. A later version can use window (10, 8) or more, with chunked `decide +kernel` as in BetArCertK.
- The diagonal blocks (a, a), a < L, are in B with weight 3P(a)². Their total is A_trunc → A as L → ∞.
- Statement audit for the final theorem:
  - Python `fractions` check of the block weights and the certificate value at 3 rational θ;
  - wrong variant: the same list at the D2 root, or a perturbed pair, must fail the `decide` check;
  - fresh-agent weakness review.

## Status 2027-01-01
- R4 LEAN: `BetRenew.renewal_tendsto`, axioms standard, leanchecker passed.
  - Audit `BetRenewAudit`: the Σw = 1 and no-positivity variants fail; a non-vacuous instance is given.
  - Fresh review: HOLDS WITH CAVEATS. The caveats bind the later steps:
    1. the tail terms must be Q_{n−ℓ} of the *same* g and law. They are: equal totals mean the tail map is the same affine bijection for u and v.
    2. q > 0 for every n, supplied by Q_0 = 1 and monotonicity.
    3. Only q → ∞ is exported, not the rate s^{n/m}.
    4. `BetRenewAudit` is not in the lakefile roots, the same convention as the other *Audit files.
  - Threshold n ≥ m: take m = max(max ℓ_b, N0).
- R5 prep, VERIFIED (e497, exact):
  - 368 ordered blocks at window (7, 6), all with distinct first letters, so the diagonal blocks are prefix-free against the rest.
  - The counts equal the graded-inversion f exactly.
  - lbI-style cover of [½, 0.55]: 8 rational cells, min margin 2.45e−3.
  - Wrong variant x² + x + 5: 0 blocks, cover fails at ½.
- Next session: R1 (`serg_append`), then R3, R2.

## Status 2027-01-01 (later)
- R1, R2 and R3 are LEAN.
- Review caveats carried to R6:
  - `BetOverlap.appr_relE` is the cubic g³+2g−3; R6 needs the quadratic `appr_relQ` (g²+g+3 = 0 mod 3^N). The R3 reviewer proved it in scratch (factor a²+a+3 = (a−z)(a+z+1)).
  - Block letters must be < K; fine as K → ∞.
  - The Lean audit of R3's relation variant changes the recursion (x²+x+5), not a hypothesis.
- Remaining: R5 (block table as lists + `decide` on wE, sums, lengths, prefix-freeness) and R6 (assembly).

## Done 2027-01-01
`BetRenewE1Inf.E1_exceptional_renew`: Q_n(E1) → ∞ on (½, 11/20] is LEAN. All of R1 to R6 are done.
- The final review HOLDS.
- Lesson: large `decide` checks over pairs must be chunked into separate declarations, and `List.Nodup` should come from a Bool pairwise check.
