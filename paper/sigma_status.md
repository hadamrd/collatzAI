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

## Consolidation of items 103–125 (item 126)

### Spot checks run before writing (e157, seed 157, law14, m = 10)
- Seven identities were checked at θ = ½, 0.6 and 0.3. The maximum error was ≤ 2.3e−7 at ½ and 0.6. At 0.3 it was ≤ 1.2e−5 absolute, which is ≤ 1e−7 relative since Q₁₀ ≈ 10²; this is the float32 floor.
- **Negative control.** The ½ law was run with θ = 0.6 assumed. The θ-dependent identities 6 and 7 fail by 1.2 and 0.18. Identities 1–5 still pass, as expected: they are pure Fourier and group bookkeeping, true for any probability measure on Z/3^m.
- **Consequence for the logic.** Collatz/IFS content enters this chain only through the overlap formula (6) and the shell identity (7). Every other identity is structure-free.

### The chain, in order
1. **Reformulation (PROVED, structure-free).**
   - Under u = 3z+1, the residues Z/3^m form the cyclic group ⟨4⟩ ⊂ (Z/3^{m+1})^×, and T_j is the shift by j.
   - K_m(T_j) = 3^m Σ_i ν(i)ν(i+j) is an autocorrelation. Q_v is its mean over the subgroup 3^vZ (item 110).
   - Hence the ladder comparison "K_m(T_j) ≤ Q_{v₃(j)}" reads: "autocorrelation at j ≤ its mean over ⟨j⟩".
2. **The all-j comparison is FALSE at ½ (VERIFIED, exact).**
   - K₆(T₁₂₀) − Q₁ = +0.011148265381 in exact rationals (item 103).
   - The failure window is θ ∈ [½, θ₂) with θ₂ ≈ 0.525 (items 113, 117).
   - Conjecture U ⟺ the all-j comparison, so U is false too.
3. **The truncated form H_trunc (j ≤ m+1) is finite-only.**
   - It holds exactly for m ≤ 10 (item 104/108, integer arithmetic) and is VERIFIED exhaustively for m ≤ 16 (items 106, 111).
   - It is eventually false (INFERENCE, item 112): j = 366 has a stable excess, so it violates at m ≥ 365.
4. **The proof-relevant hypothesis is H_δ (CONJECTURE).** K_m(T_j) ≤ Q_{v₃(j)} + δ for all j and m.
   - It gives sup s ≤ 0.688 + 2δ/3. This is PROVED; LEAN `wsum_add_const`.
   - The data allow δ ≈ 0.12–0.15 (m ≤ 16).
5. **First separation (PROVED, structure-free; LEAN `first_sep_le`).** 2K_{v+1}(T_j) = 3Q_v − Q_{v+1}.
   - This gives ρ_v in closed form (item 105).
6. **Clean regime (PROVED, item 109).** For m ≤ 2v+1, K = (3Q_v − Q_{v+1})/2 + C, where C is a low-digit/top-block correlation.
   - Correction: clean-regime violations do exist for v ≥ 5.
7. **Shell decomposition (PROVED, structure-free, items 118–123).**
   - K_m(T_j) = (3Q_v − Q_{v+1})/2 + Σ_{c ≥ v+2} S_c(j), where S_c(j) = K_c(T_j) − K_{c−1}(T_j) depends only on j mod 3^c.
   - Shells are orthogonal and level-independent.
   - Each shell has zero-sum children, so the partial sums form a tree martingale.
8. **Shell identity (PROVED, uses the IFS via the overlap formula; items 118, 120).**
   - R_{c+1} − R_c = Σ_shell P·h_θ(φ), with ρ₀ = R₁.
   - Shell spectra are angularly equidistributed at every θ (VERIFIED).
   - The ½ transition is a shell-mass effect, with mass ∝ A₂^c (INFERENCE from the identity together with the data).
9. **Fluctuations (VERIFIED, items 119, 121).**
   - The shell spread is s_c ≈ C·3^{−c/2}, sub-Gaussian at fine scale.
   - The heavy tails are the coarse angular profile (j with v₃ ≈ c−4).
   - A uniform Chernoff bound fails: the max sibling log-mgf grows like 3^{c/2}.
10. **Coarse profile (VERIFIED, items 122, 124, 125).**
    - On the shell side, the coarse profile is stationary in a frame rotating by ×(−1/2) per level, at resolution ≤ 3^5 only. It FAILS at fine resolution (item 124).
    - On the digit side (item 125), the conditional spectrum converges at ≈ ×0.82 per level to a v₃(k)-orbit-constant limit, and the deviation is transported by k ↦ 2k.
    - Duality between the two (PROVED, Fourier): the coarse profile at resolution 3^d is equivalent to the S_c(j) with v₃(j) ≥ c−d.

### Logic map
| claim | status | item |
|---|---|---|
| autocorrelation form; Q_v = subgroup mean | PROVED (any measure) | 110 |
| first separation 2K_{v+1} = 3Q_v − Q_{v+1} | PROVED (any measure), LEAN | 105, 107 |
| shell decomposition, level-independence, zero-sum children | PROVED (any measure) | 118–123 |
| overlap formula R_n = Σ w_j K_{n−1}(T_j) | PROVED (IFS), LEAN arithmetic | earlier; 120 form |
| shell identity R_{c+1} − R_c = Σ P h_θ | PROVED (from overlap formula + Fourier) | 118, 120 |
| H_δ ⇒ sup s ≤ 0.688 + 2δ/3 | PROVED, LEAN `wsum_add_const` | 112, 115 |
| all-j ladder comparison at ½ | FALSE (exact counterexample) | 103 |
| H_trunc for m ≤ 10 / m ≤ 16 | VERIFIED exact / VERIFIED float exhaustive | 104, 106, 111 |
| H_trunc for all m | likely FALSE (INFERENCE, j = 366) | 112 |
| H_δ with δ ≈ 0.12–0.15 | CONJECTURE (data m ≤ 16) | 112 |
| shell angular equidistribution | VERIFIED (all θ tested) | 120 |
| coarse rotating profile (×(−1/2), d ≤ 5) | rotation VERIFIED, = transport by 2^{−a} (127); 'stationary' FALSIFIED: decays geometrically, rate set by inflow X (129) | 122, 124, 127, 129 |
| shell coarse profile = u₀-twisted digit spectrum | PROVED (clean regime), VERIFIED ≤6e−15 | 129 |
| digit-side diagonal operator D: marginal eigenvalues \|ĝ(2πr/ord)\|, even r only | PROVED; LEAN finite facts `DigitOp.lean` | 127, 129 |
| digit-side convergence, k ↦ 2k transport | VERIFIED; the '0.82' rate is pre-asymptotic (asymptote 0.910 at ½, L = 3) | 125, 127 |
| uniform Chernoff over siblings | FALSE (log-mgf ~ 3^{c/2}) | 121 |
| **sup s_k < ∞; s_k → σ** | **OPEN** | — |

### Where the gap is (INFERENCE)
- Bounding sup s by H_δ needs control of Σ_{c ≥ v+2} S_c(j) that is uniform in j.
- The fine part is sub-Gaussian, ~3^{−c/2} per shell, and summable.
- The coarse part is a stationary profile of fixed size (~10–15% non-uniformity per shell, ∝ shell mass), so by itself it does not give a uniform δ.
- *Update (items 127–129).* The coarse profile is not stationary. It is a transient, transported by the exact diagonal operator D and sustained by the cross-branch inflow X; it decays geometrically at each resolution, with a rate tending to 1 as the resolution refines. The missing piece is now a closed model of X (item 131).
- None of this is a proof of anything about Collatz, or of Pratiher's Conj 5.7.

### Mechanism update (items 130–141)
The coarse shell profile, i.e. the heavy tails and the obstruction to a uniform δ, now has an identified source.

| claim | status | item |
|---|---|---|
| inflow X = θ²-tower over the cross terms (1, 1+2s); (1,3) = near-T₁ sector carries 93–99% | PROVED (tower identity), VERIFIED | 131 |
| T₁ sector has no self-loop; its predecessors are odd-dilation affine states only | PROVED, LEAN `t1_pred_parity` | 133 |
| chain 2Z+1 →(1,1) loop; 2Z+1 →(2,1)→ T₁ →(1,3)→ identity | PROVED, LEAN `loop_2z1`, `link_2z1_t1`, `link_t1_id` | 137 |
| 2Z+1 self-loop operator: relative eigenvalue modulus exactly 1 − θ² (p₁² × permutation) | PROVED, VERIFIED | 139 |
| X's non-constant part decays at 1 − θ² | follows from the two rows above at ½ (VERIFIED ±0.005); at 0.6 the inflows into 2Z+1 add slower parts | 130, 135–139 |
| 2Z+1 inflow is orbit-constant at the digit level (≤ 0.1% non-constant at ½) | VERIFIED | 138 |
| closed 3-sector model reproduces the d = 2 profile rate to ≤ 0.003 (law17, pre-registered) | VERIFIED | 139 |
| same model at d = 3 / θ = 0.6 | FALSIFIED: needs the 2Z+1 inflow (sigma chain) at both θ. *Corrected by items 144–145:* the 0.6 miss is not T₂ (≤ 0.004); it is the other T₁ predecessors, i.e. the 2Z+1 inflow one level later | 140, 144, 145 |
| "X rate = sigma slow mode" | FALSIFIED | 130 |

**Reading (INFERENCE).** The dilation state 2Z+1 is central to both open problems:
- its pair **mass**, fed by the chain translation → 2Z−1 → G → E → 2Z+1, carries the s_k slow mode (≈ 0.82–0.85);
- its **digit-level non-uniformity**, transported by its single-branch self-loop at exactly 1 − θ², feeds the coarse shell profile through T₁.

At fine resolution the D-transported part decays only at |ĝ| → 1, so a uniform-in-j bound (H_δ) would have to control the 2Z+1 digit non-uniformity together with D's slow phase mixing. Neither is bounded yet (GAP). Nothing here proves anything about Collatz or about Conj 5.7.

## Consolidation of items 142–151 (item 152)

### Structure of the excess K_m(T_j) − Q_{v₃(j)}, by regime (½ unless stated)
| claim | status | item |
|---|---|---|
| refined halving G^{T₁}_w(Y/2, δ) = θ·G^{2Z+1}_w(Y, δ): the 3-sector model is really 2 sectors | PROVED, LEAN `halve_t1`, `pair_support`; VERIFIED ≤ 1.4e−8 | 145 |
| exact predecessor decomposition of any affine-state sector | PROVED; VERIFIED (norm 0.9966, cos 0.9999) | 145 |
| 2Z+1 inflow slaved to the loop image (scalar closure) | FALSIFIED (cos ≈ 0) | 143 |
| finite multi-state closure of the inflow | FALSIFIED: the predecessor graph is an open tree with only two loops, 2Z+1 (b = 1) and (Z+1)/2 (b = 2) | 148 |
| clean regime (m ≤ 2v+1): the excess is a coherent sum over resolutions d = c − v, with per-d maxima peaking at d ≈ 4 (≈ 0.06) and a tail of ≈ ×0.75–0.80 per d | VERIFIED v ≤ 9 (law14, law17 coset method e170) | 142, 147, 149 |
| simultaneous attainment of all per-d maxima by the worst j | VERIFIED v ≤ 7; FALSIFIED at v = 8 (d3), degrading at v = 9 (4 of 8 d miss) | 142, 147, 149 |
| decay front: fixed-d maxima rise, then decay; the front moves to larger d with v | VERIFIED v ≤ 9; the pre-registered sharp-front predictions FALSIFIED by small margins | 147, 149 |
| clean-regime Σ-max bound − base plateaus at ≈ +0.03 (v = 6..9) | VERIFIED where complete, INFERENCE with 1–2 extrapolated shells | 150 |
| tail-inclusive Σ-max ≤ 0.05 | FALSIFIED (≈ +0.09); the tail shells are in the non-clean regime | 150 |
| small v (0, 1): the excess (up to +0.110 at (1,14)) is carried by low conductor shells c = 3..6, not coherent sums | VERIFIED; coherent-sum structure FALSIFIED at v = 0, 1 | 151 |
| H_Ψ: Σ_{c ≥ v+2} S_c(j) ≤ Ψ·max_{c ≤ m} s_c, Ψ < 3/2 ⇒ sup s < ∞ | PROVED (conditional; uses overlap formula and `wsum_add_const`); LEAN `psi_bound` for the induction step (`PsiBound.lean`, 154) | 151 |
| H_Ψ (all j) with Ψ ≈ 0.64 | CONJECTURE; sup Ψ = 0.620 at m ≤ 15. The near-T₁ threat (159) is bounded: plateaus end at 2k+1 with heights ×0.745/k (161) | 151, 153, 159, 161 |
| H_Ψ,trunc (j ≤ n) | live proof target; suffices by item 151 + item-103 tail term. VERIFIED m ≤ 17: Ψ_trunc = 0.2995 (J = m+1), 0.338 (J = 3m), converged; conditional sup s ≲ 0.86 | 151, 159, 162 |

### Logic flow, as it now stands
1. **Proved part.** s_n = Σ_j 2·4^{−j}K_{n−1}(T_j) (overlap). Then the first separation and the shell decomposition write K − Q_v = −s_{v+1}/2 + Σ_c S_c(j). Any uniform bound on the shell sum bounds sup s, either absolutely (H_δ) or relatively (H_Ψ).
2. **Absolute versus relative.**
   - Any finite δ in H_δ already gives sup s < ∞. So H_Ψ is not a stronger conclusion.
   - What H_Ψ adds is that it is the form an *inductive* proof could take: bound the level-m shell sum by the shell masses s_c, c ≤ m, and close the loop through the overlap formula. That needs the shell sum to be controlled by shell masses with constant < 3/2. Data suggest ≈ 0.6, a factor-2.5 margin (INFERENCE).
3. **What would have to be shown (GAP), in two regimes.**
   - (a) **Clean regime.** The coherent sum over d is bounded by a fixed multiple of shell mass. Here the mechanism is understood: D-transport plus the tree inflow into 2Z+1, the same chain that carries the s_k slow mode. But no closed recursion exists (item 148), so a bound would have to be a *tree-sum* estimate, a weighted sum over paths ∏ p_b p_b′ against growth.
   - (b) **Non-clean / small v.** A finite list of low conductor shells (c ≤ 6) that are level-independent (item 123). These are, in principle, finitely checkable objects. A proof would need their contribution bounded uniformly in m, which is plausible because they are fixed, but the m-dependence enters through the fine shells c > 6 aligned with j, and that is unproved.
4. **Next falsification targets.** Item 153 (exhaustive Ψ scan; falsified if sup Ψ > 1.2 or trending past 1.5) and item 154 (LEAN induction).

Nothing in this section proves anything about Collatz, about Pratiher's Conj 5.7, or even sup s_k < ∞ unconditionally.


### Update (items 153–160): the all-j uniform forms versus the truncated forms
1. **Exact certificate (157).** The low-conductor parts are exact rationals: at v = 0, max_j Σ_{c≤8} S_c = 0.358256846122; at v = 1, 0.292471538049. These are finitely certified.
2. **The v = 0 sup follows one 3-adic integer j* for m = 8..15 (155–156).** Its shells decay ×0.76, so along j* the series converges (≈ 0.42 in Σ S).
3. **But not every direction behaves this way (159–160).** Near T₁, i.e. j → ±1 3-adically, the greedy best-descendant gain per level is ≈ κ(θ)·s_c, with κ ≈ 0.025–0.035 at ½.
   - Off ½ this decays at A₂ < 1 and is harmless.
   - At ½, where A₂ = 1, it does not decay for c ≤ 17.
   - So the all-j forms H_δ / H_Ψ looked at risk at ½. *Resolved by items 161/164 (INFERENCE):* each near-T₁ path of depth k plateaus only until c = 2k+1, with heights ∝ 0.745^k. The contribution is bounded and the threat recedes; the 2k+1 rule beyond the data is assumed.
4. **The proof-relevant hypotheses are the truncated ones** (j ≤ n; item 103's tail term handles j > n).
   - H_trunc is VERIFIED to m ≤ 17 (item 94), and H_Ψ,trunc is to be scanned (item 162).
   - The near-T₁ residue paths correspond to integers j ≈ 3^m with weight ≈ 4^{−3^m}, so they are invisible to the overlap sum.
5. **Net.** sup s_k < ∞ ⟸ H_Ψ,trunc (PROVED reduction; LEAN `psi_bound` for the induction). The GAP is a uniform-in-n bound on K_{n−1}(T_j) for the *small* j ≤ n only. This is a much smaller family than all residues, but its proof would still need the fine-shell structure at those j. Nothing here proves anything about Collatz.

## Consolidation of items 151–168 (item 169)

### Table
| claim | status | item |
|---|---|---|
| H_Ψ (relative shell bound, Ψ < 3/2) ⇒ sup s < ∞; truncated version (j ≤ n) suffices with item 103's tail | PROVED (conditional); LEAN `psi_bound` | 151, 154, 159 |
| exact low-conductor maxima: v = 0, Σ_{c≤8} S_c ≤ 0.358256846122; v = 1, ≤ 0.292471538049 | PROVED (exact rationals, e174); float agrees ≤ 5.6e−10 | 157 |
| all-residue sup Ψ = 0.620 (m = 15), along one 3-adic integer j* for m ≥ 8, with shells decaying ×0.76 | VERIFIED | 153, 155, 156 |
| near-T₁ residue paths: plateau of κ·s_c for k+1 ≤ c ≤ 2k+1, then decay; heights ∝ (1 − θ²)^k after s-normalization | VERIFIED (½ to k = 10; 0.52 pre-registered; 0.53, 0.55) | 159–166 |
| clean-regime boundary c = 2k+1: ε(u) is additive mod 3^{k+1} and not beyond | PROVED; LEAN `eps_mul`, `eps_add_mod` | 167 |
| ladder group law T_a∘T_b = T_{a+b}; near-T₁ values are cross-correlations of (T₁*μ, μ) | PROVED; LEAN `ladder_group` | 167 |
| near-T₁ jump = antisymmetric part J_k; J_k/s_{k+1} ∝ (−(1 − θ²))^k | decomposition PROVED; scaling VERIFIED (0.53 pre-registered) | 167, 168 |
| truncated Ψ_trunc: 0.2995 (J = m+1), 0.338 (J = 3m), converged to m = 17 | VERIFIED | 162 |
| comparison off ½ (0.45 adapted; 0.55, 0.6 absolute), m ≤ 14 | VERIFIED (no violation) | 158 |

### Logic flow
1. **Reduction.** sup s_k < ∞ ⟸ H_Ψ,trunc: for j ≤ n, Σ_{c ≥ v₃(j)+2} S_c(j) ≤ Ψ·max_{c<n} s_c with Ψ < 3/2. This is PROVED; the induction step is formalized in LEAN.
2. **Data.** Ψ_trunc ≈ 0.30–0.34, converged (m ≤ 17). That is a factor ≈ 4.5 below the threshold. Under it, sup s ≲ 0.86 (conditional).
3. **What a proof of H_Ψ,trunc must control.** For each fixed small j, the shell series Σ_c S_c(j) is a fixed series whose terms decay geometrically in the data (e.g. j = 9: limit margin +0.031). The difficulty is uniformity in n as J = n grows. New j enter at depth ~log₃ j, so this is the all-residue structure seen at finite depth.
4. **All-residue structure (now mapped).**
   - (a) Around the identity (j = 3^v j′), the clean regime m ≤ 2v+1 gives a coherent sum ≈ base + 0.03.
   - (b) Around T₁ (j = 1 + 3^k u), the clean regime c ≤ 2k+1 gives plateaus of height ∝ (1 − θ²)^k.
   - (c) Both boundaries are the same arithmetic fact, additivity of ε (PROVED).
   - (d) INFERENCE: around any affine ladder state the same picture holds with a state-dependent factor, and the sup is attained at small depth (j* at v = 0).
5. **GAP.**
   - (i) Prove that shells decay beyond the clean regime (the dynamical step after 2k+1).
   - (ii) Prove the (1 − θ²)^k height law; the J_k recursion is item 170.
   - (iii) Combine with the finite exact certificate (157) into a uniform bound.
   - None of (i)–(iii) is done.

Nothing here proves anything about Collatz, about Pratiher's Conj 5.7, or unconditionally that sup s_k < ∞.

## Consolidation of items 170–174 (item 175): the near-T₁ mechanism

| piece | status | item |
|---|---|---|
| exact J-recursion J^ψ_k = 3Σ p_b p_b′·sgn(2^{b′})·J^{P}_{k−1} (item-80 corollary) | PROVED; VERIFIED ≤ 4e−10 | 170 |
| sign flip: 2^{odd} ≡ 2, 2^{even} ≡ 1 (mod 3) | LEAN `pow2_odd_mod3`, `pow2_even_mod3` | 170 |
| J^{T₁} = θ·J^{2Z+1} | PROVED (item 145 summed); VERIFIED to 6 digits | 170 |
| J_k = −3(1−θ)²J_{k−1} + R_k, with 3(1−θ)² = (1−θ²)A₂ | PROVED (form); \|R\|/\|J\| ≤ 1.5% VERIFIED, k ≥ 6 | 170 |
| R_k bounded by a tree-weight bound | NOT closed (worst case 0.75 + 0.29 > 1); data: sup ratio ≈ 0.5 flat | 171 |
| plateau = loop recursion along the path | FALSIFIED (max over children; the path changes state) | 172 |
| plateau chain (2,1)·(1,1)^{k−1}; β unwinds one digit per step | PROVED (LEAN `loop_unwind`); dominance VERIFIED | 173 |
| entry offset v₃(β_P − β*) = k − 1 | PROVED (LEAN `entry_offset` + LTE) | 174 |
| exit-state J ∝ s_d across d | pre-registration FIRED; θ-independence ≤ 7% (post hoc) | 174 |
| 2k+1 boundary (ε additive mod 3^{k+1}) | PROVED (LEAN `eps_mul`, `eps_add_mod`) | 167 |

**Reading.** The near-T₁ heights h_k ∝ (3p₁²)^{k−1} are explained by k − 1 exact loop steps (PROVED count, VERIFIED dominance). That is the content of the "(1 − θ²)^k law".
- What remains unproved is (i) the inflow bound, (ii) the generic exit-state J, and (iii) the plateau as a max over children.
- These are the same open-tree issues as items 143–148.
- This branch is the upper-tail side branch of ROADMAP §1. It does not bear on (MIN) or G. Nothing here proves anything about Collatz.

## Consolidation of items 176–181 (item 182): the identity neighbourhood (j = 3^v j′, clean regime m ≤ 2v+1)

**Object.** A(c,d) = max_{j′ unit mod 3^d} S_c(3^{c−d}j′)/s_c, with v = c − d.
- This is exactly the largest character value of the normalized coarse profile g_c^{(d)} (PROVED; LEAN `phase_reduction`).
- By item 129's twisted duality, g_c^{(d)} is the u₀-twisted digit spectrum W_{c−d} at L = d (PROVED in the clean regime; VERIFIED ≤ 3e−15 for d ≤ 7).

| piece | status | item |
|---|---|---|
| every (b,b) loop unwinds one 3-adic digit; total loop weight Σ3p_b² = A₂ | PROVED (LEAN `loop_unwind_b`) | 176 |
| ⇒ per-d maxima are stationary in v at ½ (A₂ = 1) | VERIFIED | 176 |
| normalized fixed-v d-rate 0.774 / 0.762 / 0.742 / 0.712 / ≈0.70 at θ = ½ / 0.52 / 0.55 / 0.6 / 0.7 | VERIFIED; mechanism GAP | 177–178 |
| candidates θ-flat, \|ĝ\|², 1 − θ², A₂^0.3 | all FALSIFIED | 177–178 |
| S_c(3^{c−d}j′) = Σ_r G_c^{(d)}(r) cos(2πrj′/3^d) | PROVED (LEAN `phase_reduction`); VERIFIED to all digits | 179 |
| fixed-v rate = (fixed-c resolution rate) × (fixed-d level drift) | exact bookkeeping; VERIFIED (0.772 vs 0.774; 0.713 vs 0.712) | 179 |
| fixed-c resolution rate is the fixed-v rate | FALSIFIED (0.815 / 0.780 vs 0.774 / 0.712) | 179 |
| A ≤ 2·TV(g, unif) (Ramanujan sum = 0 for d ≥ 2) | PROVED; useless for d-decay since TV rises with d | 179 |
| envelope E(d) = max_c A(c,d) decays, mean ratio 0.81 (½), ≈0.73 (0.6), d = 3→7 | VERIFIED for c ≤ 14 (E(7) at ½ censored) | 180 |
| sup over c at c ≤ 2d+1 | FALSIFIED marginally (½, d = 4: c = 10, by 0.19%); sup sits at c ≈ 2d+1..2d+2 | 180 |
| decoupled envelope sum Σ_d E(d) ≈ 1.0 (½) / 0.61 (0.6) < 3/2 | INFERENCE (tail extrapolated) | 180 |
| fixed-c monotone decay for d ≥ 4 | NOT falsified at c ≤ 14; not uniform in c (ratios drift up), so the wrong lemma form | 181 |

### Logic flow (identity neighbourhood)

1. **Exact structure (PROVED).**
   - Shell values at j = 3^v j′ are character sums of one coarse profile, and the profile is a twisted digit spectrum.
   - The v-direction is governed by loops of total weight A₂.
2. **Bounding by amplitude fails (PROVED + VERIFIED).** The only general amplitude bound is A ≤ 2TV, and TV grows with d. Decay in d is a *cancellation* property of the profile's characters.
3. **The uniform object is the envelope (VERIFIED, c ≤ 14).**
   - E(d) decays at about 0.8 per digit at ½.
   - The decoupled sum Σ_d E(d)·max s ≈ 1.0·max s fits inside the H_Ψ budget (3/2) even without coherence between resolutions. The coherent truth is ≈ 3× smaller (Ψ_trunc = 0.30).
4. **GAP.**
   - (i) Prove that E(d) decays geometrically, i.e. a uniform-in-c bound on the characters of g_c^{(d)}. This needs cancellation, not amplitude; no mechanism has been identified.
   - (ii) *Done in item 183:* E(7) = 0.0643 is final; E(8) = 0.0484; E(9) ≥ 0.0364. Ratios 0.753 and 0.752; decoupled sum ≈ 0.96 (INFERENCE, tail). Whether the ratio → 1 − θ² is item 184.
   - (iii) The fixed-v d-rate constant itself remains unexplained. It is now known to be a composite (resolution × drift), so a single-mechanism constant was probably the wrong target.
   - (iv) Outside the clean regime (m > 2v+1) and away from the identity and T₁, the near-ladder-state picture is still only INFERENCE (item 169 GAP (d)).

Scope: this is the upper-tail side branch (ROADMAP §1). It does not bear on (MIN) or G, and nothing here proves anything about Collatz.

### Update (items 183–185): one per-digit rate for both neighbourhoods

| piece | status | item |
|---|---|---|
| A(c,d) via twisted duality, no level-c FFT; law17 = law14 to 1e−7 | VERIFIED | 183 |
| E(7) final at c = 14 (½); sup location c − 2d = +2, +1, +1, 0, 0 for d = 4..8 | VERIFIED (item 180's 'censored' claim withdrawn) | 183 |
| E(8)/E(7) = 1 − θ²: ½ 0.753 (post hoc), 0.52 0.732 (censored), 0.6 **0.641**, 0.7 **0.520** (pre-registered, uncensored) | INFERENCE | 183–185 |
| rivals \|ĝ\|², 3p₁², A₂-fits | excluded (½, 0.6) | 184–185 |
| θ = 0.4: sup over c still rising at c = 16 | INCONCLUSIVE (censored) | 185 |

**Reading (INFERENCE).** For θ ≥ ½, the near-T₁ heights (∝ (1 − θ²)^k, items 165–168) and the identity-neighbourhood envelope (E(d+1)/E(d) → 1 − θ²) decay by the same per-digit factor.
- That factor is the a = 1 share of the odd-a branch class, p₁/Σ_{a odd} p_a = 1 − θ².
- The decoupled identity envelope sum is ≈ 0.96 < 3/2 at ½. A proof would need E(d) ≤ C(1 − θ² + ε)^d uniformly in c.
- The mechanism is item 187; it is not derived.
- Scope as before: upper-tail side branch only, and nothing here proves anything about Collatz.

**Update (items 187–189).**
- Non-geometric weights with p₁ dominant (0.5, 0.1, tail 0.5) gave an envelope ratio of 0.781, matching p₁²/Σp² = 0.798 (item 187).
- With p₂ > p₁ (0.3, 0.4, tail 0.6) the ratio is 0.820 and rising, against p₁²/Σp² = 0.33 (item 189). So "(1,1)-loop share" is not the general law.
- The geometric statement E(d+1)/E(d) → 1 − θ² stands (INFERENCE), and its mechanism is open again.
- θ = 0.4: the sup over c is finite at c ≈ 2d+2 (item 188).

## Consolidation of items 183–192 (item 193): the identity envelope

| piece | status | item |
|---|---|---|
| A(c,d) from the twisted duality alone (no level-c FFT); law17 = law14 to 1e−7 | VERIFIED | 183 |
| geometric weights: E(d+1)/E(d) → 1 − θ²; 0.6: 0.641, 0.7: 0.520 (pre-registered, uncensored); ½: 0.753 (post hoc); 0.52: 0.732 (censored) | INFERENCE | 183–185 |
| θ = 0.4: sup over c finite at c ≈ 2d+2; E(8)/E(7) ≥ 0.830 vs 0.84 | INFERENCE (censored) | 188 |
| non-geometric, p₁ dominant: ratio 0.781 vs p₁²/Σp² = 0.798 | VERIFIED match (pre-registered) | 187 |
| non-geometric, p₂ dominant: no settled rate (0.52, 0.44, 0.62, 0.82, 0.56); no clean near-T₁ law | VERIFIED; the "(1,1)-loop share" law FALSIFIED as general | 189, 191 |
| exact loop unwinding: after v (b,b) loops the state is a unit translation; endpoints = all units mod 3^d | PROVED (structure) + VERIFIED | 190 |
| loop-only image carries 0.70–0.75 of the envelope (d = 5..8); X inflow ≈ 25–30% | VERIFIED | 190, 192 |
| walk non-uniformity sets the rate | FALSIFIED (≈ 0.95/digit vs 0.75–0.81) | 192 |
| decoupled envelope sum Σ_d E(d) ≈ 0.96 < 3/2 at ½ | INFERENCE (geometric tail beyond d = 9) | 183 |

### Logic flow

1. **Exact structure (PROVED).**
   - Envelope values are character sums of one coarse profile, which is a twisted digit spectrum (179).
   - Loops unwind the identity state to unit translations at level d (190).
2. **What carries the decay (VERIFIED, ½).**
   - About 72% of the envelope is Σ_u w_d(u)·S_d(z + u), with w_d far from uniform (F ≈ 0.5).
   - The d-decay therefore sits in the unit-translation shells S_d(z + u), not in walk mixing (192).
3. **Rate (INFERENCE, geometric weights only).** 1 − θ² per digit, the same as the near-T₁ heights. It is not a general loop-share law: p₂-dominant weights break it (189, 191).
4. **GAP.**
   - (i) A uniform-in-c bound E(d) ≤ C(1 − θ² + ε)^d.
   - (ii) A bound on the unit-translation shells max_u S_d(z + u)/s_d. Item 194 measures their rate.
   - (iii) Control of the ≈ 28% X-inflow share.
   - (iv) θ < ½ and the extrapolated tail beyond d = 9.

Scope: upper-tail side branch (ROADMAP §1); nothing here proves anything about Collatz.
