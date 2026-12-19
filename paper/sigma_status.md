# s_k → σ at θ = ½: numerical status (internal note, 2026-12-19; items 56–88)

Internal working note. Not for sending: outward actions need the user's explicit OK.
Claim labels follow the project rules: PROVED, LEAN, VERIFIED, SOURCED, INFERENCE.

## Objects
- μ is the stationary law on Z₃ of Z = 2^{−a}(3Y + 1), with P(a) = 2^{−a} (θ = ½); μ_k is its law mod 3^k.
- c_k = Q_k = 3^k Σ μ_k², and s_k = R_k = c_k − c_{k−1}. These are the same quantities as Pratiher's (arXiv:1608.03600, Thm 5.6(i)).
- K_m(ψ) = 3^m P(Z′ ≡ ψ(Z) mod 3^m) is the pair density at an affine relation ψ.
- T_j = 4^j z + (4^j − 1)/3 are the ladder states.

## What is proved
| statement | status |
|---|---|
| c_k → ∞ (no L² density) | PROVED, unconditional (phase_diagram §1c, §1d) |
| c_k ≥ ck − C | PROVED given Tao's Prop 1.14 (μ ≪ Haar, SOURCED), via the T38 dichotomy |
| γ = lim c_k^{1/k} ≤ 1.0734097 | CAP, directed rounding (item 55) |
| s_n = (2/3)·3Σ_j 4^{−j} K_{n−1}(T_j) (overlap / ladder formula) | PROVED; LEAN arithmetic in `EvenLetter.lean`, `LadderL2.lean`, `TwoBranch.lean` |
| one pair-operator step K_{m+1}(αz+β) = 3Σ p_b p_b′ 1[3∣c] K_m(α2^{b′−b}, c/3) | PROVED (item 80) |
| halving K(χ) = θK(χ∘h) holds at operator level (cannot sharpen certificates) | PROVED; LEAN `HalvingOp.lean` (items 69, 59) |
| inflow chain Z−1 → 2Z−1 → G → E → 2Z+1 | PROVED; VERIFIED to 2e−9; LEAN integer cores `EChain.lean` (items 85, 87) |
| cell-averaged operators are stationary after j steps | PROVED; LEAN `Marginal.lean` (items 75, 81) |
| s_k → σ (Pratiher Conj 5.7) | **OPEN** |

## Data (VERIFIED)
- c_k for k ≤ 16 agrees with Pratiher's Table 4 (an independent pipeline, accurate to 1e−23) to all printed digits (item 77).
- New values:
  - c₁₇ = 9.1567688 (law17);
  - s₁₈ = 0.4722335 (overlap formula on law17, item 79);
  - s₁₉ = 0.4725926 (one exact operator step on law17, item 80; truncation ≤ 3e−7).
- D_k = s_k − s_{k−1} for k = 13..19: 6.735, 6.394, 5.734, 5.238, 4.686, 4.133, 3.591 (×10⁻⁴). The step ratios fall steadily, 0.949 → 0.869.

## Pre-registered tests
| test | committed | outcome |
|---|---|---|
| s₁₈: Jordan (a+bm)r^m vs geometric vs harmonic | 8518e7c | Jordan hit to 1.5e−6; geometric missed by 2.2e−5, harmonic by 3e−5 |
| s₁₉: Jordan / two-rate vs geometric | 4f6d834 | Jordan hit to 2.9e−6, two-rate missed by 3.4e−6 (marginal), geometric missed by 1.6e−5 |
| σ error bar via cutoff backtest | item 88 | **±0.0002 FALSIFIED**; corrected to ±0.002 |

## Mechanism of the slow mode (INFERENCE, data VERIFIED)
- About 98% of D_k comes from one pair state, the dilation 2Z+1 (K(4Z+1) = θK(2Z+1)).
- That state is a self-loop of weight 3p₁² = 3/4, fed by an inflow that decays roughly geometrically at about 0.85 (θ = ½) and about 0.82 (θ = 0.52). The rate looks continuous through ½.
- The inflow has no self-loop of its own (item 85). Its rate is a collective property of the shell dynamics d_m = L d_{m−1}.
  - A multi-state DMD puts the leading decaying shell eigenvalue in about [0.80, 0.86], with several modes and still pre-asymptotic at m ≤ 17 (item 86).
- Finite-depth spectra cannot see this mode (items 75, 78).

## Best current statement
- **σ ≈ 0.475 ± 0.002** and **c_k ≈ σk + 1.07 ± 0.04**. This is INFERENCE from fits; conservatively σ ∈ [0.4726, 0.477].
- Every model that survives out of sample predicts finite σ. The log-growth (harmonic) model is rejected in both pre-registered tests.
- It is consistent with Pratiher's Conj 5.7 (σ ≈ 0.47). Nothing here is a proof that s_k converges.

## What a proof would need (open)
- A uniform bound on the shell increments, sup_k s_k < ∞ (convergence would follow from monotonicity if D_k stays ≥ 0, itself unproved).
- Equivalently, a spectral-gap-type statement for the shell dynamics restricted away from the diagonal and its h-images. Note that the diagonal leak makes K(2^k z) carry θ^k s_k (item 86).

## Addendum (items 90–94)
- D_k positivity at ½ has a small margin and no structural mechanism (item 90).
- **Ladder comparison conjecture** K_m(T_j) ≤ Q_{v₃(j)}:
  - it would imply sup s_n ≤ 0.688 (PROVED implication);
  - it holds at θ = ½ for about 55 values of j and all m ≤ 17 (worst margin 0.020 at j = 9, m = 8);
  - it **fails at θ = 0.48**, so it is quantitative, not structural (items 92, 94).
- No O(1) bound on s_k is known (item 91).
- **Item 103 correction.** The all-j ladder comparison is FALSE at θ = ½: exact counterexample K₆(T₁₂₀) > Q₁, and about 0.4% of residues violate at m = 10.
  - The truncated form (j ≤ m+1) suffices for sup s ≤ 0.86 (PROVED) and is VERIFIED to m ≤ 17.
  - The smallest violator is j ≥ 120 at every m ≤ 10.
- **Item 112 correction.** H_trunc is eventually false (INFERENCE): j = 366 has a stable excess of about +0.013 over Q₁, so it violates once m ≥ 365.
  - The proof-relevant hypothesis is H_δ: K_m(T_j) ≤ Q_{v₃(j)} + δ for all j, m. It gives sup s ≤ 0.688 + 2δ/3.
  - The data allow δ = 0.12 to m = 16 (sup s ≤ 0.77, CONJECTURE).
