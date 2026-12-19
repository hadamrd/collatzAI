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

(Results go below, after running e92 and the wedge family e204_gcB_family2 for θ ∈ [0.6, 0.95].)

## Route K (Korobov): see bet1prime_K.md (agent)
## Route W (OD / W_D for θ > ½): see bet1prime_W.md (agent)
