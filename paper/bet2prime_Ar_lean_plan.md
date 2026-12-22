# Lean plan for the coarse Theorem A_r (started 2026-12-22)

**Goal.** The first Lean result inside the open window (½, θ* = 0.503973): at θ = 251/500 = 0.502, the average of Q_n over
the coset g ≡ 5 (mod 9) of the minus half is bounded. With the a.e. step this gives an L² density for a.e. g there,
a third of the minus half.
- Same Haar caveat as Theorem A: the finite cylinder form, as in `BetAE.ae_finite`, is what Lean will hold.
- Not a step towards a uniform-in-r Lemma D′; it is one certified closing coset family.

**Why "coarse".** The paper's Theorem A_r (bet2prime_outline §5b) needs the difference quotient mod 3^r in log
coordinates, i.e. 3-adic exp/log. The coarse version compares Y_w(h₀) mod 3^r and the formal derivative Y′_w(h₀)
mod 3^{r−1}, in h = g⁻¹ coordinates. Every step is then a polynomial congruence, as in BetT1/BetT2.
- The charge f′_r ≥ f_r costs about one level of depth (e349).
- Numbers at θ = 0.502, depth 4 (e349): f′₄ = 0.002938 on g₀ ∈ {5, 14, 23} mod 27, against 1 − A₂ = 0.005326.
  - So the margin is 2.4e−3, and a bound overestimating f′ by up to 80 % still closes.
  - The other cosets: 0.005922 (g ≡ 2 mod 9) and 0.012328 (g ≡ 8 mod 9) do not close.
- Case claims VERIFIED by brute force (e350: 2500 random word pairs, r ≤ 4, 0 failures; the wrong variants fail).

## Chain

| # | content | status |
|---|---|---|
| R1 | `BetArPoly`: on B = {h ≡ h₀ mod 3^c}, U ≡ Y′_E(h₀) − Y′_F(h₀) mod 3^c; case (i) ≤ 3^k roots; cases (ii)/(iii) D constant mod 3^{2c} | **LEAN** 2026-12-22 |
| R2 | r-block split Y_{wτ} = Y_w + 3^r h^{S(w)} Y_τ, and the charged Cauchy–Schwarz 3^m⟨ν_w, ν_{w′}⟩ ≤ 3^r Q_{m−r}(h) pointwise (generalize `BetCS.col_T3_le` from 2-blocks) | **LEAN** 2026-12-22 (`BetArBlock`) |
| R3 | coset average: E_B Q_m ≤ A₂·E_B Q_{m−1} + f′_r(B)·E_B Q_{m−r} + c_B (`QH_succ`, `QH_mod`, coset fibre sums like `SH_fibre`, R1, R2) | **LEAN** 2026-12-22 (`BetArAvg.SBQ_rec`) |
| R3′ | glue named by the R1 review: coset size (3^{m−c} residues below 3^m); Dh mod 3^m depends on the first m terms and on h mod 3^m (check BetAvg2 `col_mod`); k depends only on h₀ mod 3^c and the first c letters (`Ydh_trunc` + a mod lemma); the summability of Σ P(E)P(F)·3^k | |
| R4 | lag-r recursion: A₂ + f′ < 1 ⇒ bounded (generalize `rec_bounded`) | **LEAN** 2026-12-22 (`BetArAvg.lag_bounded`, **`thmAr_finite`**) |
| R5 | K → ∞ for the coset average (BetKinf pattern) | **LEAN** 2026-12-22 (`BetArInf.coset_sum_eq`, `coset_inf_le`, **`thmAr_502_inf`**) |
| R6 | certificate: f′₄(B) ≤ F < 1 − A₂ at θ = 251/500 for g₀ = 5, 14, 23 mod 27; folded letters mod 54, exact class weights | **LEAN** 2026-12-22 (`BetArTrunc`, `BetArCertK` kernel tables, `BetArCert.thmAr_502`; δ = 1.72e−3; audit e353) |
| R7 | finite a.e. form on the coset (`BetAE.ae_finite` pattern) | **LEAN** 2026-12-22 (`BetArInf.ae_502`; the Haar-a.e. step is not in Lean) |
