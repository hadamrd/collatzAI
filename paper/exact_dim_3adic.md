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

   P(ω′₁ = a, πω′ ∈ B_n(x)) = p_a · 1[x ∈ φ_a Z₃] · μ(B_{n−1}(φ_a⁻¹x)), for n ≥ 1.

   This works because every map contracts by exactly |3|₃ and φ_a(Z₃) = B_1(2^{−a}). So for n ≥ 1, B_n(x) either lies in φ_a(Z₃) or misses it. *(Audit fix.)*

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
   - **Exact identity (audit; no uniform integrability needed).** Taking expectations of the telescoped sum gives

     H(μ, Q_n) = nH − Σ_{m=1}^n H_m, where H_m := H(ξ₁ | π⁻¹Q_m) ↓ H(ξ₁ | π⁻¹𝔅).

     Cesàro then gives α log 3 = h_π, and also that α exists.
   - **Hausdorff dimension.**
     - The mass distribution principle gives the lower bound dim_H ≥ α.
     - The upper bound uses the trivial ultrametric covering: cover {x : μ(B_n(x)) ≥ 3^{−n(α+ε)} for some n ≥ N} by such balls. Maximal balls are disjoint, so Σ diam^{α+ε} ≤ Σ μ(B) ≤ 1.
     - Every ball is some B_n, so the radii 3^{−n} suffice.
     - These are dimensions of the measure, not of its support. *(Audit fix.)* ∎

## Why this is easier than Feng–Hu in R

In R, the same identity holds for balls B(x, r). But "πω′ ∈ B(πω, r)" is not a σ-algebra conditioning: centred balls do not form nested partitions. Feng–Hu therefore need a differentiation and maximal-function argument. In Z₃, balls *are* the nested partitions Q_n, so c_n is literally a martingale.

## Corollaries

- **Given (D), for θ ≤ θ₁:** H(ξ₁ | π) = H − α log 3 = 0, so ω₁ = g(πω) a.s.
  - Also πσω = φ_{g(πω)}⁻¹(πω), which is a Borel function of πω.
  - By induction, ω = G(πω) a.s. So π is injective on the full-measure set {G∘π = id}. **The coding map π is P-a.e. injective** (PROVED paper, given (D); audit spelled out the chain).
  - For θ > θ₁: H(ξ₁ⁿ | π) = n·H(ξ₁ | π), because ξ_k ⊥ ξ₁^{k−1} given πσ^{k−1}ω.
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

## Audit (fresh agent, 2026-12-18 night): no fatal issues

Fixes applied above:
- the step-1 indicator and n ≥ 1;
- the exact identity replacing the uniform-integrability argument;
- the Hausdorff upper bound via ultrametric covering;
- the injectivity chain spelled out, with range θ ≤ θ₁.

**Better diagnostic (VERIFIED, from e91).**
- By the exact identity, H_m = H − (H(μ,Q_m) − H(μ,Q_{m−1})), which decreases to H(ξ₁|π) = H − α log 3, equal to max(0, H − log 3) given (D).
- Ratios of successive excesses (H_m − lim) at m = 14..17:

| θ | H_17 | limit given (D) | ratios at m = 14..17 |
|---|---|---|---|
| 0.2 | 0.0055 | 0 | 0.826 ×4 (geometric) |
| 0.3 | 0.0196 | 0 | 0.892 → 0.904 (creeping up: weakest case) |
| 0.42 | 0.1303 | 0.0743 | 0.946 → 0.954 |
| 0.5 | 0.2975 | 0.2877 | 0.879 → 0.889 |

- At θ = 0.2, Σ H_m is bounded, which supports the CLT prediction.
- At θ = 0.3, the decay may be sub-geometric (power-law fit β ≈ 1.4–1.7 > ½, still enough for the CLT).
