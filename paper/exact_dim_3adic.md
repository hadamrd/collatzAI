# R3: μ_θ is exact dimensional (research notes)

**Status:** PROVED (paper, short, self-checked, not expert-checked). The argument is Feng–Hu's, which becomes a genuine martingale argument in Z₃.

## Setup

- Σ = N^N with Bernoulli P = p^{⊗N}, where p_a = (1−θ)θ^{a−1}.
- π(ω) = lim φ_{ω₁}∘…∘φ_{ω_n}(0), and μ = π_*P.
- B_n(x) = x + 3^n Z₃, and Q_n is the partition of Z₃ into these balls.

## Theorem

For every θ ∈ (0,1) and P-a.e. ω,

  lim_n −log μ(B_n(πω)) / n = H(θ) − H_P(ξ₁ | π⁻¹𝔅) =: h_π,

where ξ₁ is the first-letter partition and 𝔅 is the Borel σ-algebra of Z₃.

Consequences:
- μ_θ is exact dimensional with dim = h_π/log 3, and h_π/log 3 equals the entropy dimension α.
- Hence Hausdorff dim = packing dim = α.
- With (D): dim μ_θ = min(1, H(θ)/log 3) in every sense.

## Proof

1. **Exact ball identity.** φ_a(y + 3^{n−1}z) = φ_a(y) + 3^n 2^{−a} z, and 2^{−a} is a unit. So
   - φ_a(B_{n−1}(y)) = B_n(φ_a y), and
   - φ_a⁻¹(B_n(x)) is either B_{n−1}(φ_a⁻¹x) (when x ∈ φ_a(Z₃)) or empty.

   Since πω′ = φ_{ω′₁}(πσω′), with σω′ ~ P independent of ω′₁:

   P(ω′₁ = a, πω′ ∈ B_n(x)) = p_a μ(B_{n−1}(φ_a⁻¹x)).

2. **Telescoping.** Put I_n(ω) := −log μ(B_n(πω)) and c_n(ω) := p_{ω₁} μ(B_{n−1}(πσω)) / μ(B_n(πω)) ∈ (0,1].
   - By step 1, c_n(ω) = P(ξ₁ = ω₁ | π⁻¹Q_n)(ω), i.e. −log c_n = I(ξ₁ | π⁻¹Q_n), the conditional information function.
   - I_n(ω) = −log p_{ω₁} + log c_n(ω) + I_{n−1}(σω). Since I_0 = 0,

     I_n(ω) = Σ_{j<n} −log p(ω_{j+1}) + Σ_{j<n} log c_{n−j}(σ^j ω).

3. **Limits.**
   - The first sum, divided by n, tends to H(θ) a.s. (SLLN).
   - π⁻¹Q_n increases to π⁻¹𝔅, because balls generate. So c_m → c_∞ = P(ξ₁ = ω₁ | π⁻¹𝔅) a.s. (martingale convergence).
   - Chung's lemma gives E sup_m (−log c_m) ≤ H(ξ₁) + 1 = H(θ) + 1 < ∞. This holds for countable partitions of finite entropy.
   - Maker's ergodic theorem (σ is ergodic) then gives (1/n) Σ_j log c_{n−j}∘σ^j → E log c_∞ = −H(ξ₁ | π⁻¹𝔅) a.s.

4. **Exact dimension equals entropy dimension.**
   - 0 ≤ I_n ≤ Σ_{j<n} −log p(ω_{j+1}), and the right side divided by n converges in L¹. So I_n/n is uniformly integrable.
   - E I_n = H(μ mod 3^n). Hence α log 3 = h_π.
   - In an ultrametric space, exact dimensionality gives Hausdorff dimension by the mass distribution principle, with no covering lemma needed. ∎

## Why this is easier than Feng–Hu in R

In R, the same identity holds for balls B(x, r). But "πω′ ∈ B(πω, r)" is not a σ-algebra conditioning: centred balls do not form nested partitions. Feng–Hu therefore need a differentiation and maximal-function argument. In Z₃, balls *are* the nested partitions Q_n, so c_n is literally a martingale.

## Corollaries

- **Given (D), for θ < θ₁:** H(ξ₁ | π) = H − α log 3 = 0. So the first letter, and by shift-invariance every letter, is a.s. determined by the point. **The coding map π is P-a.e. injective** (INFERENCE from PROVED-paper results).
- **Given (D), for θ > θ₁:** H(ξ₁ | π) = H − log 3 > 0. The fibres carry exactly H − log 3 nats per letter.
- **CLT prediction (θ < θ₁, given (D)):** log c_∞ = 0 a.s. Assuming the c-terms contribute o(√n) — not proved, INFERENCE — I_n is a sum of iid −log p(a) plus o(√n). So sd(I_n)/√n → σ(θ) = |log θ| √θ / (1−θ).

## Numerics (VERIFIED, e91: `experiments/data/e91_info_*.txt`, the exact law mod 3^17)

| θ | sd(I_n)/n, n = 5 → 17 | sd/√n at n = 17 | σ(θ) predicted (θ < θ₁) |
|---|---|---|---|
| 0.2 | 0.322 → 0.203 | 0.837, rising | 0.90 |
| 0.3 | 0.301 → 0.188 | 0.775, rising | 0.94 |
| 0.42 | 0.240 → 0.125 | 0.516 | — (θ > θ₁) |
| 0.5 | 0.187 → 0.078 | 0.321, falling | — |

- sd/n → 0 in every case, consistent with exact dimensionality.
- For θ < θ₁, sd/√n rises toward σ(θ), consistent with the corollary.
- At θ = ½, sd/√n is falling, consistent with c-terms that are not constant and are correlated with the letter sum.
