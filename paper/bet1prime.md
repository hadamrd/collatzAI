# Bet 1′: L² density for θ > ½ (director's orders (5), 2026-12-19)

**Flagship.** μ_θ has an L² density for all θ ≥ θ₀, with θ₀ < 1 explicit. Stretch goal: all θ > ½.

Near θ₁ is parked (bet1_outline §6: as hard as the open real-line problems).

Notation:
- μ_θ is the law on Z₃ of Y = Σ_{i≥0} 3^i 2^{−(a₁+…+a_{i+1})}, with a_i iid Geom(θ).
- ν_n is the law of Y mod 3^n.
- μ̂(ξ) := E e(ξY/3^n) for ξ ∈ Z/3^n.
- ξ is *primitive of level j* if ξ = 3^{n−j}ξ′ with 3 ∤ ξ′. Then μ̂(ξ) = E e(ξ′Y/3^j) depends only on (j, ξ′).

## R0. Parseval reduction (PROVED, elementary)

**Statement.** Suppose there are C < ∞ and r with 3r² < 1, i.e. r < 1/√3, such that |μ̂(ξ′/3^j)| ≤ C r^j for all j ≥ 1 and all ξ′ mod 3^j with 3 ∤ ξ′. Then μ_θ = f·m with f ∈ L²(m), and ‖f‖₂² ≤ 1 + 2C²r²/(1 − 3r²).

**Proof.**
1. *Parseval on Z/3^n.* Q_n := 3^n Σ_x ν_n(x)² = Σ_{ξ mod 3^n} |ν̂_n(ξ)|².
2. *Group the frequencies by level.* ξ = 0 contributes 1. Level j has φ(3^j) = 2·3^{j−1} primitive classes. So
   Q_n = 1 + Σ_{j=1}^{n} Σ_{3∤ξ′ mod 3^j} |μ̂(ξ′/3^j)|² ≤ 1 + Σ_{j≥1} 2·3^{j−1}·C² r^{2j} = 1 + (2C²/3)·Σ_{j≥1} (3r²)^j = 1 + 2C²r²/(1 − 3r²) =: B < ∞.
3. *Bounded Q_n gives an L² density.* Let f_n := 3^n ν_n(x mod 3^n) be the density of ν_n against Haar m on the level-n cells. Then:
   - (f_n) is a martingale for the cell filtration (𝓕_n);
   - ‖f_n‖₂² = Q_n ≤ B;
   - so f_n → f in L²(m), by L²-bounded martingale convergence;
   - for every cell E ∈ 𝓕_j, μ(E) = ∫_E f_n dm for all n ≥ j. Passing to the L¹ limit gives μ(E) = ∫_E f dm. Cells generate the Borel σ-algebra, so μ = f·m with ‖f‖₂² = lim Q_n ≤ B. ∎

**Remarks.**
- *Sharpness of 1/√3.* There are 2·3^{j−1} primitive characters at level j, so a *uniform* bound needs r < 3^{−1/2}. That is a decay rate c := −log r > ½ log 3 ≈ **0.5493 nats per digit**.
- The criterion is a max bound, far from necessary. At θ = 0.7 the max rate is only ≈ 0.36 (e92), yet Q_n appears to converge (e94). The *average* character decays faster than the worst one.
- A weaker sufficient form: Σ_{j} Σ_{ξ′} |μ̂|² < ∞, i.e. a bound on the average of |μ̂|² over level j by C·(3^{−1}·ρ)^j with ρ < 1. This is what route W (OD / W_D) targets.
- **The converse holds too:** μ has an L² density ⟺ sup_n Q_n < ∞. So R0 is the max-norm entry point to the same problem.

## Numerics: where does the max decay rate cross ½ log 3?

**Source.** Wedge family (attack B's `e204_gcB_family2.py`) out to j = 400, data `experiments/data/e210_wedge_rates.txt`. The family's maximum is a **lower bound on M_j** := max over primitive ξ of |χ_j(ξ)|. So its decay rate is an **upper bound on the true max decay rate**. The exhaustive maximum (e92, j ≤ 14) agrees with the family.

| θ | wedge local rate, j = 300 → 400 | average rate, j = 25 → 400 | I(θ) (B's prediction) | rate > 0.5493 possible? |
|---|---|---|---|---|
| 0.6 | 0.158 | 0.167 | 0.171 | no |
| 0.7 | 0.332 | 0.333 | 0.369 | no |
| 0.75 | 0.421 | 0.442 | 0.511 | no |
| 0.78 | 0.489 (falling) | 0.521 | 0.616 | **no** |
| 0.8 | 0.577 (slowly falling from 0.69) | 0.585 | 0.696 | marginal |
| 0.85 | 0.768 (stable) | 0.774 | 0.949 | yes |
| 0.9 | 1.030 | ≈ 1.04 | 1.321 | yes |
| 0.95 | 1.515 | ≈ 1.50 | 1.982 | yes |

**Reading (INFERENCE).**
- The R0 max criterion is **numerically impossible for θ ≤ 0.78**: wedge characters alone decay slower than 3^{−j/2}.
- At θ = 0.8 it is marginal: the local rate is still drifting down toward 0.549.
- It is plausible for θ ≥ 0.85, with margin ≈ 0.22 nats per digit at 0.85.
- So route K, through R0, can at best give **θ₀ ≈ 0.8–0.85**. It cannot reach "all θ > ½". The θ ∈ (½, 0.8) range needs an *average* bound (route W), not a max bound.
- B's I(θ) overestimates the rate by 15–25% for θ ≥ 0.75. The wedge rate is closer to 0.78·I(θ).


## Route K (Korobov), result: NAMED WALL (details in bet1prime_K.md)

Agent-proved, not yet independently audited.
- **Verdict:** Korobov-type bounds give no θ₀ for any fixed θ < 1. The problem is not a too-small rate: they give no exponential decay at all.
- **Input (SOURCED):** Kerr–Mérai–Shparlinski arXiv:2001.03380, Cor. 2.12. The saving is exp(−c(log M)³/(log q^γ)²) for orbit segments of length M mod q^γ. Subgroup bounds (BGK, Bourgain) are empty mod 3^n: every 3-power subgroup sum is exactly 0.
- **Walls:**
  - **W1 (length, PROVED):** each exponent in χ_j ranges over a window of length a_i + a_{i+1} − 1, independent of j. The total provable saving is exp(O(log³ j)). The 3-adic polynomial reduction works, but its degree is as large as the variable's range, giving exp(O(log² j)).
  - **W2 (wedge, PROVED):** for ξ = 2^r, no ξ-uniform bound holds on windows shorter than m·log₂3 − O(1). This kills any per-level gain; at best the decay is stretched-exponential.
  - **W3 (INFERENCE):** the best "decouple pairs and bound short sums" majorant has rate ≈ 0.55 at θ = 0.9 (borderline) and ≲ 0.74 at 0.95. 4-letter blocks reach 0.76 at θ = 0.9, but no exponential-sum theorem covers multi-level blocks.
- **What is missing:** Prop K6 (PROVED). A "few bad windows" hypothesis BB gives an explicit r. BB is attack B's Diophantine black-budget statement, not an exponential-sum statement.

## Route W (OD / W_D for θ > ½), result: NAMED WALL (details in bet1prime_W.md)

Agent-proved, not yet independently audited.
- **Verdict:** sup_n Q_n < ∞ is not proved for any θ₀ < 1.
- **What was proved:**
  - Exact structure: E_{k+1} = A₂∫P_{θ²} dS_k, where S_k is the multiplicative spectrum of 1 + 3Y and P is the Poisson kernel (W2.2). The level maps are exact (W2.3).
  - W3: the contraction λ₁(θ) has λ₁ − 1 ≈ (2/3)(1−θ)² > 0, so it never contracts. It gives dim₂ ≥ 1 − log₃λ₁.
  - W4: R_j ≥ (1−A₂)Q_j, so "expand then Cauchy–Schwarz" never closes.
  - Lyapunov idea (i) fails (INFERENCE): the worst-case growth exceeds 1, with smooth extremal vectors.
- **The wall (W):** limsup_k ∫P_{θ²} dσ_k < 1/A₂ = (1+θ)/(3(1−θ)), where σ_k is the normalized spectrum. Numerically the left side is 0.98–0.995 against thresholds 1.33–6.3. So the true law satisfies it with a huge margin, but no bound valid for all vectors in range(T_k) gives it.
- **CONJ SM (spectral mixing):** from level 3 or 4 on, the growth over the reachable subspace converges to A₂ (θ = 0.55–0.9).
- **Conditional (W6′):** if the digit discrepancy of irreducible pairs is summable, there is an L² density for θ > ½, and Q_n = O(n) at ½.

## Status after orders (5)

Both routes are at named walls; there is no theorem.
- K's wall is Diophantine (BB, the same as attack B's).
- W's wall is the spectral statement (W) / SM, which is true with a large numerical margin.
- Both say the true law is far better than any worst-case vector or worst-case window. The missing ingredient is a way to use that the law itself is "reachable" or typical.
