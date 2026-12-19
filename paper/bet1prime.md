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


## Route K (Korobov): see bet1prime_K.md (agent)
## Route W (OD / W_D for θ > ½): see bet1prime_W.md (agent)
