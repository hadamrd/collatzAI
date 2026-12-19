# Entropy phase diagram of the Syracuse law: report (mission 2026-12-18)

Labels: LEAN (compiled, standard axioms, no sorry, non-vacuity checked), PROVED (paper), VERIFIED (exact numerics),
SOURCED, INFERENCE, SPECULATION. No claim about Collatz itself.

## Summary: the phase diagram (p = 3, letters P(a) = (1−θ)θ^{a−1}; θ = ½ is Collatz/Tao)

Critical lines: H_q(θ) = log 3, i.e. A_q(θ) = 1. Shannon point θ₁ = 0.3909; L² line θ = ½.

| Region | Statement | Status |
|---|---|---|
| H_q < log 3, integer q ≥ 2 | M_q(n) ≥ A_q^n → ∞ exponentially (no L^q density), on Tao's law itself | **LEAN** (`syr_moment_iter`) |
| H < log 3 (θ < 0.3909) | min/mean density → 0 exponentially; μ singular | **LEAN** core (`renyi_*`) + PROVED (Kakutani SOURCED) |
| q = 2, θ = ½ (on the critical line) | exact OFF_n = 3Σ4^{−d}Γ_{n−1}(d); S_n → ∞ unconditionally; S_n ≥ c·n if μ is a.c. | PROVED (paper) + **LEAN** algebra (`ladder_sq`) + VERIFIED |
| μ at any θ | pure type: a.c. or singular | PROVED (paper, standard) |
| H_q > log 3, q > 1 (p = 3, 5, 7) | L^q bounded (Conjecture R) | VERIFIED numerics, NOT REFUTED (INFERENCE) |
| θ = ½ | μ absolutely continuous (hence S_n ≥ c·n by the dichotomy) | PROVED (paper, short) **given Tao's Prop 1.14** (SOURCED): fine-scale mixing makes the level densities L¹-Cauchy. Was already a corollary of Tao (2019); our Hellinger ≈ 0.815 (`e79`) is only numerical corroboration |
| θ = ½ | least atom ℓ > 0 (El Jaouhari); Tao's β = 1 (min D_n = 3^{o(n)}) | ℓ undecided: min D_n ↓ 0.0286 at n = 16, but slowing (×0.973 per level). β ≤ **1.2577** from Tao's supermultiplicativity (float64) |
| θ = ½ | S_n ≤ C·n (OFF_n bounded); OFF_∞ ≈ 0.318 | open; VERIFIED to n = 15 |

| θ = ½ | Tao's least-atom exponent β ≤ **1.0791** | computer-assisted, PROVED: relaxed adversary game (horizon k = 12) + exact integer certificate (`e83`); the reduction lemma is PROVED (paper); not yet Lean |
| θ = ½ | β = 1, ℓ > 0, μ a.c. with ess inf f = (2/3)ℓ; x^{1−o(1)} predecessor counting | CLAIMED with a Lean proof by El Jaouhari (github neljaouh/uniform-syracuse-atoms-lean, e4a195f; unrefereed). **Our independent build PASSED** (3836 jobs, capped); our own `#print axioms` on Theorems A/B/C = standard three only; statements audited as faithful; mixing input (Tao Prop 1.14) proved inside the closure. **leanchecker kernel replay: 390/390 modules OK** (`experiments/lean/eljaouhari_audit/leanchecker_390.txt`). Independent second kernel (nanoda) not run |

**Update 2026-12-18 (night): μ_θ as a 3-adic self-similar measure with rotations** (notes: hochman_3adic.md, exact_dim_3adic.md, lq_3adic.md, ac_tao_route.md)

| Region | Statement | Status |
|---|---|---|
| all θ | no exact overlaps; \|F(w)−F(w′)\|₃ > 3^{−k}2^{−(S+S′)} | **LEAN** (`Separation.lean`) |
| all θ | unit multiplication preserves every multiscale functional | **LEAN** (`RotationInvariance.lean`) |
| all θ | carries go coarse→fine (window identity), invariance groups = chain 3^iZ/3^m | **LEAN** (`Carry.lean`, `ShiftChain.lean`) |
| all θ | **entropy dimension = min(1, H(θ)/log 3)** (3-adic Hochman with a new carry-free inverse theorem) | PROVED (paper); fresh-agent audit: no fatal issue; **not expert-checked** |
| all θ | μ_θ **exact dimensional** (Feng–Hu argument, becomes a martingale in Z₃), so dim_H = entropy dim | PROVED (paper); audited, no fatal issue |
| θ ≤ θ₁ | coding map a.e. injective (given (D)) | PROVED (paper) |
| all θ, q > 1 | dim_q ≤ min(1, τ(q)/(q−1)); L^q spectrum exists (subadditivity) | PROVED (paper); integer-weight core **LEAN** (`LqLower.lean`) |
| all θ, q > 1 | dim_q = min(1, τ(q)/(q−1)) | reduced to a Z/3^m inverse theorem (bypass sketch, INFERENCE); numerics N ≤ 17 consistent (e90) |
| θ = ½, q = 2 | 3^N‖μ_N‖₂² grows linearly (+0.47 per level, n = 2..17) | VERIFIED |
| a.c. | Tao's proof as written closes **only at θ = ½** (the §6 collision deficit is 3^{n(1−h₂(θ))}); the rest needs θ > θ_dyn | SOURCED ledger + INFERENCE. This corrects the earlier "θ > θ₁" reading |
| a.c., θ ≳ 0.8 | finest-scale Fourier decay looks exponential with rate > the §6 requirement (repair R-a) | VERIFIED n ≤ 14; SPECULATION as a route |
| all θ, q > 1 with 3^{q−1}Σp^q ≥ 1 (q ≥ q*) | **no L^q density** (endpoint included) | **PROVED** (paper, lq_3adic.md §9.5); fresh-agent audit: correct |
| θ = ½ | density of μ_{1/2} is in **L¹ but not L²** (Tao Prop 1.14 + endpoint theorem) | PROVED (paper) given Tao (SOURCED) |
| θ = ½ | prior art: Pratiher arXiv:1608.03600 studies the same c_k = Q_m (c₁₆ = 8.684948, cross-checked), proves monotonicity and submultiplicativity, and **conjectures c_k ≈ 0.47k**, and their c_k = c_{k−1} + s_k is our recursion at θ = ½. They leave c_k → ∞ open (but **CORRECTION 2026-12-19**: El Jaouhari's Lean project already proves linear growth of (2/3)c_k = collisionEnergy and no L² density, via Tao's mixing; see workstream0.md orders (7)). Our endpoint theorem / dichotomy (§1c) proves it, and the dichotomy with Tao's Prop 1.14 gives **c_k ≥ ck − C**, the lower half of their Conj 5.7. Our N = 16 data agree but cannot decide R_m → const vs log growth | SOURCED (agent) + VERIFIED cross-check |
| all θ | exact L² recursion Q_n = A₂Q_{n−1} + R_n; for θ > ½, L² density ⟺ sup R_n < ∞ | PROVED (paper); VERIFIED to 1e−9 (e97) |
| θ = 4/5, 3/5 | **dim₂ μ_{4/5} ≥ 0.999827963, dim₂ μ_{3/5} ≥ 0.981611562** (pair-transfer certificate, j = 3, exact big-integer arithmetic; code validated against Q_m) | **CAP** (computer-assisted proof) |
| θ = 0.9 / 0.8 / 0.7 / 0.6 / 0.5 / 0.4 | dim₂ ≥ 1−5e−8 / 0.9999814 / 0.99939 / 0.99258 / 0.93215 / 0.74483 (j = 4; at θ = 0.4 the upper bound is 0.77124) | float64, positive sums (relative error < 1e−11); directed-rounding CAP at θ = 0.8, 0.9 (§9.4e) and θ = ½ (≥ 0.935518511, so γ ≤ 1.07341; item 55) |
| all g units, θ = 0.3 | Collatz g = 2 slowdown = subdominant pair-operator mode on relations Z′ = 2^kZ + c (Syracuse identity φ_{a+2}(4y+1) = φ_a(y)); predicted excess decay 0.913ⁿ, observed 0.898ⁿ | VERIFIED + INFERENCE |
| all θ | pair densities K_m ≤ Q_m; the q = 2 conjecture for θ < ½ ⟺ off-diagonal relation states are negligible against the diagonal | PROVED (short) |
| θ < ½ | the L² excess R_m grows exactly at the self-loop weight 3p₁² (θ ≤ 0.3, 4 digits); non-diagonal self-loops have weight ≤ 3p₁², and no feed state returns exactly to the diagonal (free semigroup). Conjecture: the off-diagonal radius ρ_off < A₂, which would give **Q_m ~ C·A₂^m** and so dim₂ = 1 − log₃A₂ = log₃((1+θ)/(1−θ)), the trivial upper bound. Near θ ≈ 0.42 the apparent rate is 1.01–1.06 (> 3p₁²; true excess vs near-degenerate transient undecided, §11.5), still ≪ A₂ | lemmas PROVED; rate VERIFIED N = 14; conjecture INFERENCE (spectral GAP) |
| θ = 21/50 | near the crossing, the off-diagonal rate exceeds the self-loop: K_m(2Z+1 state) ≥ c·1.0115^m > (3p₁²)^m = 1.0092^m (size of the full apparent excess, 1.03–1.06, undecided) | **CAP** (e115) |
| θ = 1/5 | the off-diagonal rate strictly exceeds the max self-loop: K_m(2Z+1 state), R_m ≥ c·1.920004^m > (3p₁²)^m (path entropy) | **CAP** (exact Collatz–Wielandt, e115) |
| all g units | universality: same L^q increments for φ_a = g^{−a}(3y+1), g ∈ {2, 4, 5, 7, 8, 10, 28, −2, 1/2}; **the Collatz g = 2 converges slowest** (mechanism: next row) | VERIFIED N = 14 |

**Main open problem.** Absolute continuity for θ > θ₁ is the 3-adic analogue of the Bernoulli-convolution question. At θ = ½ it would give, via our dichotomy, linear L² growth with no least-atom hypothesis.

## Stage 0: one canonical object (VERIFIED)

- **Canonical object = Tao's Syrac(Z/3^n).**
  - It is (1.5)/(1.21) in Tao 2019: F_n(a) = Σ_m 3^{n−m} 2^{−(a_m+…+a_n)}.
  - Equivalently, by (1.26), Σ_m 3^{m−1} 2^{−(a_1+…+a_m)}.
  - Recursion (Lemma 1.12): p_{n+1}(x) = Σ_{a: 2^a x ≡ 1 (3)} P(a) p_n((2^a x − 1)/3).
  - Letters: P(a) = (1−θ)θ^{a−1}. θ = 1/2 is Geom(2).
- **The mission's recursion is a different law.** X_k = 2^{−a_k}(3^{k−1} + X_{k−1}) gives Σ 3^{m−1} 2^{−(a_m+…+a_N)}: the power 3^{m−1} sits on the *suffix* sum. Tao puts 3^{n−m} on the suffix sum (or 3^{m−1} on the prefix sum). One index is flipped.
- **Decisive check.** Tao prints the mod-9 law [0, 8, 16, 0, 11, 4, 0, 2, 22]/63 (example after Lemma 1.12).
  - The Y-law (Tao) reproduces it exactly.
  - The brief's X-law gives [0, 8.95, 9.90, 0, 18.81, 12.48, 0, 7.24, 5.62]/63.
- **Both codes are correct for their own definitions.** Both pass brute force for N ≤ 5.
  - The independent code's reference minima (0.2493, 0.1924, 0.2036 at N = 7, 10, 13) are the **X-law**.
  - Tao's law gives 0.0514, 0.0406, 0.0334.
  - Maxima at N = 13: X 130.3 ≈ (3/2)^12; Y 189.6.
  - So they are not relabelings: the minima differ by ×6 at N = 13.
- **The two laws differ structurally.** In X the lowest 3-adic digit carries 2^{−(sum of all letters)}, which is well mixed. In Tao's law it carries 2^{−a_n}, a single letter. X's minimum looks bounded; Tao's decays polynomially.
- Script: `experiments/e72_stage0_reconcile.py`. Everything below uses Tao's law.

## Stage 1: rigorous edges

Notation:
- D_n = density on the support (units mod 3^n), normalized to mean 1.
- M_q(n) = mean D_n^q.
- A_q = 3^{q−1} Σ_a P(a)^q = exp((q−1)(log 3 − H_q)), where H_q is the Rényi entropy of the letter law.

### 1b. L^q blow-up when H_q < log 3 (LEAN)

- **Statement.** For integer q ≥ 1: M_q(n+1) ≥ A_q · M_q(n).
  - So M_q grows at least like A_q^n, which is exponential whenever A_q > 1, i.e. H_q < log 3.
- **Lean, `PhaseEdgesQ.lean`:**
  - `diag_domination_q`: Σ_x (Σ_b w_b D(f_b x))^q ≥ (Σ w_b^q)·Σ_y D^q, using q-power superadditivity (`sum_pow_le_pow_sum`).
  - `branch_sum`: each branch map x ↦ (2^a x mod 3^{n+1})/3 is a bijection from its valid residues onto Z/3^n. This is the previously missing hypothesis.
- **Lean, `PhaseEdgesSeries.lean`:** `geom_half_sq` (Σ_{a≥1} 4^{−a} = 1/3) and `A2_half` (A₂(1/2) = 1). `PhaseEdgesQ.lean` also has the finite form `geom_half_sq_finite`.
- **Normalization.** The step from the Lean inequality to M_q(n+1) ≥ A_q M_q(n) is two lines of algebra (PROVED). The support grows by ×3 per level.
- **Non-vacuity.**
  - Multiplier 3 instead of 2^a leaves no valid residue.
  - Negative terms break superadditivity.
  - VERIFIED numerically: g_q ≥ log A_q at every N, θ, q in the Stage 2 grids.

### 1a. Thin phase when H < log 3 (LEAN core + PROVED)

- **Rényi bound.** Suppose every residue has mass ≥ m. For 0 < s ≤ 1:
  - K·m^s ≤ Σ_x μ(x)^s ≤ Σ_words P(w)^s = (Σ_a P(a)^s)^N.
  - Lean: `renyi_min_bound`, `renyi_words` in `PhaseEdgesRenyi.lean`, with a self-contained (a+b)^s ≤ a^s + b^s.
  - Hence min/mean = mK ≤ (K^{s−1}(ΣP^s)^N)^{1/s} ≈ A_s^{N/s}.
- **Thin edge (PROVED).** A_s = exp(−(1−s)(log 3 − H_s)), and H_s ↓ H as s ↑ 1. So A_s < 1 for some s < 1 iff H < log 3.
- **Shannon point.** θ₁ ≈ 0.391 for p = 3.
- Finite truncation of the alphabet is a model in its own right. Passing to the full alphabet is a limit: INFERENCE, standard.
- Compared with typical-set counting (AEP), this proof needs no probability theory and gives explicit rates.

### 1c. Borderline q = 2, θ = 1/2

- **Exact.** S_n = S_{n−1} + OFF_n, with OFF_n ≥ 0 the ladder cross terms.
- **Not proved:** OFF_n ≥ c > 0 *unconditionally*. See the numerics below and the dichotomy theorem next.

### 1c, closed form of OFF_n and a dichotomy (PROVED, paper; algebraic core LEAN; identity VERIFIED)

**Ladder identity (PROVED, paper).**
- At θ = 1/2, P(a+2) = P(a)/4 gives p_n(x) = ¼·p_n(4x) + r_n(x).
- Here r_n(x) = P(b)·p_{n−1}(y_x) is the single valid branch b ∈ {1, 2}, with y_x = (2^b x − 1)/3.
- For general θ the same holds with ¼ replaced by θ².

**Closed form of OFF_n (PROVED, paper).**
- Iterate the ladder: p = Σ_k 4^{−k}·r∘4^k.
- Use branch_sum: Σ r² = (5/16)·Σ p_{n−1}².
- Use y_{4^d x} = T_d(y_x), where T_d y = 4^d·y + (4^d − 1)/3. T_d is a Haar-preserving isometry of Z_3; in u = 3y+1 it is multiplication by 4^d.
- Result:
  - **S_n − S_{n−1} = OFF_n = 3·Σ_{d≥1} 4^{−d}·Γ_{n−1}(d)**,
  - with **Γ_m(d) = E_Haar[D_m · D_m∘T_d]** and D_m = 0 off the units.
- For general θ: **S_n = A₂·[S_{n−1} + 3·Σ_{d≥1} θ^{2d}·Γ_{n−1}(d)]**.

**Checks.**
- VERIFIED to 1e−15 at θ = 1/2 for n ≤ 12 (`e77_off_decomposition.py`).
- VERIFIED to 4e−15 at θ = 0.4 and θ = 0.6 for n ≤ 9 (`e77b_theta_identity.py`). This is the break-test of the derivation.
- Sanity check: uniform D gives Γ(d) = 1/3 if 3 ∤ d and 2/3 if 3 | d, so OFF = 1/3 + 1/63 = 22/63 = 66/189. This is the value quoted below.

**LEAN core** (`LadderL2.lean`, standard axioms, non-vacuity examples):
- `ladder_sq`: for any bijection σ of a finite set and p = c·p∘σ + r, we have (1−c²)·Σp² = Σr² + 2c·Σ(p∘σ)·r.
- `ladder_sq_ge`: Σr² ≤ (1−c²)·Σp² when p, r, c ≥ 0.

**Theorem (dichotomy, PROVED, paper).** Let μ = Syrac(Z_3) at θ = 1/2 (the inverse limit of Tao's laws; SOURCED).
1. **S_n → ∞, unconditionally.**
2. **If μ is not singular with respect to Haar measure, then liminf OFF_n > 0, so S_n ≥ c·n − C.**

**Proof.**
- **Case μ ⊥ Haar.**
  - Write S_n = ∫ D_n dμ.
  - The Haar/μ cylinder ratio is a μ-martingale. It converges μ-a.e. to the density of the μ-continuous part of Haar, which is 0 μ-a.e. (SOURCED: martingale form of the Lebesgue decomposition, e.g. Durrett §4.3).
  - So D_n → ∞ μ-a.e., and Fatou gives S_n → ∞.
- **Case μ_ac ≠ 0, with Haar-density f ≥ 0, f ≢ 0.**
  - D_m ≥ (2/3)·E[f | F_m]. T_d maps level-m cylinders to level-m cylinders, so D_m∘T_d ≥ (2/3)·E[f∘T_d | F_m].
  - Martingale convergence plus Fatou: liminf Γ_m(d) ≥ (4/9)·∫ f·f∘T_d.
  - Fatou for the series: liminf OFF_n ≥ (4/3)·Σ_d 4^{−d}·∫ f·f∘T_d.
  - For d = 3^v: |T_d y − y|₃ ≤ 3^{−v}, so T_d → id uniformly.
  - For g = min(f, K) ∈ L², approximation by locally constant functions gives ∫ g·g∘T_{3^v} → ∫ g² > 0.
  - Hence some term is positive, so liminf OFF_n > 0. Since every OFF_n ≥ 0, S_n grows at least linearly. In particular S_n → ∞ here too. ∎

**Consequences (INFERENCE from the theorem).**
- The q = 2 edge of the phase diagram is settled on the critical point θ = 1/2: **no L² density**, with no extra hypothesis.
- El Jaouhari's linear lower bound assumes a least atom ℓ > 0. That assumption implies μ ≥ ℓ·Haar_units, hence non-singularity. **Our part 2 needs only non-singularity**: strictly weaker, and no ℓ.
- What remains open here: whether μ is absolutely continuous. That is exactly the "L^q for q < 2" half.

### 1d, L² at θ = ½: consolidated status (2026-12-19; items 52–83)

Notation: Q_n = S_n = 3^n Σμ_n², equal to Pratiher's c_n; R_n = OFF_n = Q_n − Q_{n−1}, equal to Pratiher's s_n.

| statement | status | where |
|---|---|---|
| Q_n = Q_{n−1} + R_n with R_n ≥ 0 (general θ: Q_n = A₂Q_{n−1} + R_n) | PROVED; LEAN lower half (`LowerHalf.lean`); prior art at θ = ½: Pratiher Thm 5.6(i) | lq §9.3, item 58 |
| R_n = 3Σ_d 4^{−d}Γ_{n−1}(d) (ladder) = (2/3)·L_n, where L_n = 3^nΣ_y μ_n(1+3y)μ_{n−1}(y) is the overlap of the two branches h_*μ and φ₁_*μ | PROVED; exact in rationals for n ≤ 7 | §1c (T38), lq §11.5 items 61, 63, 64 |
| Q_n → ∞, i.e. **no L² density** | PROVED, unconditional (endpoint theorem / dichotomy part 1) | lq §9.5, §1c |
| **Q_n ≥ cn − C** | PROVED given Tao's Prop 1.14 (μ ≪ Haar, SOURCED), via the dichotomy part 2 | §1c |
| γ = lim Q_n^{1/n} ≤ 1.0734097, i.e. dim₂ ≥ 0.935518511 | **CAP** (directed rounding, j = 4); improves Pratiher's 1.1447 | item 55 |
| R_n → σ ≈ 0.475 (Pratiher Conj 5.7: σ ≈ 0.47) | OPEN, with strong numerical support. R₁₈ = 0.4722335 (from law17 via the overlap formula). A pre-registered (a+bm)r^m (r ≈ 0.80) prediction hit to 1.5e−6; the geometric and harmonic (log-growth) predictions missed by 2–3e−5. second pre-registered test passed at R₁₉ = 0.4725926. **σ ≈ 0.475 ± 0.002, c_k ≈ σk + 1.07 ± 0.04** (INFERENCE; an earlier ±0.0002 was falsified by a cutoff backtest, item 88; conservatively σ ∈ [0.4726, 0.477]) | items 43, 56, 70, 74, 76, 79, 80, 82, 84, 88 |
| Our c_k, s_k agree with Pratiher's independent 1e−23 pipeline (Table 4, k ≤ 16) to all printed digits; new values c₁₇ = 9.1567688, s₁₈ = 0.4722335 | VERIFIED | items 77, 79 |
| The slow mode of s_k lives in the dilation pair state 2Z+1 (about 90% of D_n). Its shape (a+bm)r^m, with r ≈ 0.80 at ½, 0.794 at 0.51 and 0.79 at 0.52, is continuous through ½. Candidate mechanism: the 3p₁² self-loop convolved with an inflow rate ≈ 0.84 | VERIFIED numerics; INFERENCE in the reading | items 70, 72–76, 80–82 |
| **A₂-adapted ladder comparison** K_m(T_j) ≤ Q_{v₃(j)}·max(A₂,1)^{m−v₃(j)}. **Item 103 correction: the all-j form is FALSE at θ = ½** (exact counterexample K₆(T₁₂₀) > Q₁; 262/59048 residues violate at m = 10). It also fails at θ = 0.52 from m = 11 (item 110). It survives the exhaustive FFT scan to m = 14 at θ = 0.45, 0.48, 0.55, 0.6. H_trunc is exhaustively VERIFIED to m ≤ 16 (½, 0.52) and m ≤ 14 (four other values of θ). But it is eventually false (INFERENCE, item 112: fixed-j convergence plus the violator j = 366 at m ≥ 365). The proof-relevant hypothesis is H_δ: K ≤ Q_{v₃(j)} + δ for all j, giving sup R ≤ 0.688 + 2δ/3; the data allow δ = 0.12 to m = 16. Exact identities: K_m(T_j) is an autocorrelation on ⟨4⟩, Q_v is its subgroup mean, and 2K_{v+1} = 3Q_v − Q_{v+1}. The truncated form j ≤ m+1 suffices for sup R ≤ 0.86 at ½ and is VERIFIED to m ≤ 17. Original statement: it would give sup R_n < ∞ for θ ≥ ½ and γ = A₂ for θ < ½ (the whole q = 2 column). Exact CAP on the box m ≤ 9, j ≤ 30 at θ = ½ (worst margin 0.02015 at (9, 8)). The raw form fails below θ_c ≈ 0.490 | all-j form FALSE at ½ (exact); truncated form CONJECTURE; implications PROVED; VERIFIED m ≤ 17 (½, j ≤ 40), exhaustive m ≤ 10 (4 values of θ ≠ ½) | items 92, 94, 95, 97, 98, 103 |
| Halving identities are identities of the pair *operator* ((Lk)(α,β) = θ(Lk)(α/2,β) for every k), so they cannot sharpen certificates | PROVED; LEAN `HalvingOp.lean` | item 69 |
| Finite-depth (cell-averaged) operators are stationary after j steps (T_j^m 1 = K_j); their gap closes with j at every θ. Not a route to σ | PROVED; LEAN `Marginal.lean`; VERIFIED (j ≤ 4, ARPACK) | items 75, 78, 81 |
| Same-level halving identities K(χ) = θK(χ∘h) when α/2 + β ≡ 0 (mod 3), e.g. K(4Z+1) = θK(2Z+1) | PROVED (two-map form plus unit support); VERIFIED to 6 digits; refines the inequality `syr_half_ladder` (LOG, μ ≥ θ h_*μ) | items 59, 60; LEAN algebra `Halving.lean` |
| Prior art: Pratiher arXiv:1608.03600 (same c_k; Thm 5.6; Conj 5.7); KPV 2022 (pair-difference certificate) | SOURCED | lq §14 |

- **Retracted:** item 57/63's claim that "a missing lemma blocks Q_n ≥ cn". The dichotomy (T38) already supplies it given Tao (lq §11.5 CORRECTION).

- Break-attempt record:
  - The identity was checked at three values of θ.
  - The Fatou steps use only nonnegativity.
  - The positivity step needs a d ≥ 1 term with d = 3^v, and such terms are in the sum.
  - Remaining risk: a slip in the measure-theory citations. Not Lean-checked.

**Correlation profile (VERIFIED, n ≤ 12).**
- Γ_m(d) converges for each fixed d (m = 12):
  - Γ(1) = 0.3225 (still creeping up about +0.0006 per level);
  - Γ(2) = 0.2103; Γ(3) = 0.5498; Γ(4) = 0.3822; Γ(5) = 0.3401; Γ(6) = 0.6096.
- Γ(3^v) ≈ (2/3)·S_v + const. This is the "L² mass at scale 3^{−v}" term.
- So OFF_n bounded is equivalent to a uniform decorrelation bound Γ_m(d) ≤ C·(1 + v₃(d)). That would give S_n ≤ C·n (El Jaouhari gets 8n²). INFERENCE; not proved.
- **Spectral reading.** T_1 generates a simply transitive Z/3^m action, so Σ_{d mod 3^m} Γ(d) = (4/9)·3^m. In characters, OFF = 3·Σ_χ |D̂_χ|²·(4cos φ_χ − 1)/(17 − 8cos φ_χ).
  - The trivial character contributes 4/9.
  - Mass spread evenly over fine multiplicative frequencies contributes 0 on average.
  - That is why OFF stays bounded while S grows: the growing L² mass sits at fine scales and averages out. INFERENCE.

**Pure type (PROVED, paper; standard argument, Jessen–Wintner style).**
- μ is either purely absolutely continuous or purely singular.
- Proof:
  - Each ψ_a(y) = (3y+1)/2^a is a 3-adic similarity. So (ψ_a)_* preserves both absolute continuity and singularity, and μ_s = Σ_a P(a)·(ψ_a)_*μ_s.
  - The IFS contracts uniformly by 1/3 on compact Z_3, so its stationary probability is unique (Hutchinson). Hence μ_s = |μ_s|·μ.
  - μ_s ⊥ μ_ac then forces |μ_s| ∈ {0, 1}.
- So part 2 of the dichotomy reads: **if μ is absolutely continuous, then S_n ≥ c·n − C.**

### Absolute continuity across θ (Kakutani/Hellinger test, `e79_hellinger.py`, n ≤ 14)

**Test.** H_n = E_units[√D_n] is nonincreasing in n. Its limit is the Hellinger affinity of μ with Haar on units, which is 0 iff μ ⊥ Haar (SOURCED: Kakutani; Shiryaev, Probability, VII §6).

**Singular side (PROVED, paper, from LEAN `renyi_words`).**
- For s < 1: H_n(s) := E_units[D_n^s] ≤ C·A_s^n.
- If H < log 3, some A_s < 1, so H_n(s) → 0 and μ is singular.
- So **μ is singular for θ < θ₁ = 0.3909** (the Shannon point).

**Numerics (VERIFIED values; extrapolations INFERENCE).**

| θ | H₁₄(½) | Last increment | Richardson H_∞ ≈ n·H_n − (n−1)·H_{n−1} | Reading |
|---|---|---|---|---|
| 0.35 | 0.5168 | 0.0143 (ratio 0.93) | 0.345 → 0.330, falling | singular (proved) |
| 0.45 | 0.7559 | 0.0050 (local power ≈ 1.4) | 0.694 → 0.691, slowly falling | undecided; consistent with a.c. |
| **0.50** | **0.8420** | 0.0021 (local power 1.7 → 1.96, rising) | **0.81521 → 0.81512, stable** | **a.c. (INFERENCE)** |
| 0.60 | 0.9415 | 0.0001 (geometric) | 0.9415 | a.c. (L²-bounded S) |

- At θ = ½ the fit H_n ≈ 0.815 + 0.38/n matches all n ≥ 8 to about 1e−3. The 1/n tail is the same order as the linear growth of S_n.
- The Haar median of D_n decreases slowly: 0.51 at n = 14 for θ = ½, versus 0.085 and still falling fast at θ = 0.35.
- **Break-test of the a.c. reading.**
  - Linear growth of S_n cannot discriminate.
    - A Riesz product on Z_3 with ε_k² = 2/k has S_n ~ n and is singular (Zygmund's Σε_k² = ∞ criterion, SOURCED).
    - An a.c. density with a 3^{v/2} spike also has S_n ~ n.
  - For singular laws of this kind, H_n ~ n^{−c} or (log n)^{−c}. The increments then have local power β ≤ 1 + c, and the sum of increments diverges.
  - Observed at θ = ½: local β = 1.71, 1.79, 1.88, 1.96 (n = 10..14), rising toward 2. That is summable, the signature of H_∞ > 0.
  - A pure power law a·n^{−c} fitted at n = 8 and 14 (c = 0.040) misses n = 11 by 9e−4. The H_∞ + C/n model misses by 2e−4.
- **n = 16 update** (`e80_level16.py`, chunked, 1.07 GB peak).
  - Richardson values: 0.815212, 0.815116, 0.815178, **0.815355** (n = 13..16). They have turned upward.
  - Local β of the increments: 2.10 (n = 15 → 16).
  - H₁₆ = 0.838670. So 0.8153 ≲ H_∞ ≤ 0.8387 if the increments keep decaying at least this fast (INFERENCE).
- **Combined reading (INFERENCE):** μ at θ = ½ is absolutely continuous with Hellinger affinity ≈ 0.815. Then the dichotomy theorem upgrades this to S_n ≥ c·n.
- The proved part covers θ < θ₁ (singular) and S_n → ∞ at θ = ½. Absolute continuity for θ > θ₁ is the open half. It is the 3-adic analogue of the Bernoulli-convolution absolute-continuity problem.

### 1c, least atom (VERIFIED numerics, `e78_min_density.py`, n ≤ 15)

- min D_n: 0.0514, 0.0500, 0.0444, 0.0406, 0.0363, 0.0353, 0.0334, 0.0313, 0.0294 (n = 7..15). That is about ×0.94 per level, with no stabilisation.
- The argmin wanders 3-adically: it does not converge to a fixed point.
- The number of units with D_n < 0.05 is 9, 59, 276, 1103, 4070, 14251, 47827 (n = 9..15). Their share of units rises from 0.003 to 0.005: the lower tail is fattening.
- Fixed points x_a = 1/(2^a − 3) of the branch maps:
  - D_n(−1) = (3/2)^n·const exactly (a = 1, weight 1/2 > 1/3), so the maximum blows up.
  - D_n(1) (a = 2, the trivial cycle's 3-adic point) drifts down: 0.76, 0.66, …, 0.33, 0.316, 0.306. Possibly to a positive limit; undecided.
  - D_n(1/13) ≈ 0.10–0.20. This is a low-density point: its heaviest preimage (a = 2) is a non-unit.
- **Reading (INFERENCE):** ℓ = (3/2)·lim min D_n ≤ 0.044 and still decreasing. ℓ > 0 is not supported by the data. It is also not refuted, since a slow decay could still level off.

### 1b, end to end on Tao's law itself (LEAN, appended to `PhaseEdgesQ.lean`)

- **Definition.** `syr L P n x` is Tao's law, defined in Lean by the Lemma 1.12 recursion with a finite alphabet.
- **Theorems.**
  - `syr_mass`: Σ_x syr_n(x) = (ΣP)^n.
  - `syr_moment`: (Σ_a P(a)^q)·Σ_y p_n(y)^q ≤ Σ_x p_{n+1}(x)^q.
  - `syr_moment_iter`: Σ_x p_n(x)^q ≥ (Σ_a P(a)^q)^n.
  - All use standard axioms only.
- **Translation validated** (`e76_syr_def_validate.py`, exact rationals). A literal transcription of `syr` with P(a) = 2^{−a} reproduces Tao's mod-9 table exactly and matches the independent recursion to 1e−17 (n ≤ 7). Mass and moment statements were checked for n ≤ 7, q = 2, 3.

### 1c numerics (VERIFIED, θ = 1/2, n ≤ 15)

- OFF_n = S_n − S_{n−1}: 0.3175, 0.3077, 0.3095, 0.3103, 0.3108, 0.3103, 0.3106, 0.3111, 0.3116, 0.3121, 0.3126, 0.3131, 0.3135, 0.3139 (n = 2..15).
- The increments shrink (ratio ≈ 0.9–0.95).
- Extrapolated OFF_∞ ≈ 0.318 (geometric fits 0.3175–0.322; c − b/n fit 0.318).
- With uniform D the value would be 66/189 = 0.349.
- So S_n ≈ 0.31n + 0.78, matching Pratiher's 0.47k + 1.2 after the factor 3/2.
- The proof of OFF_n ≥ c > 0 remains open here. El Jaouhari claims it, conditional on ℓ > 0; see Stage 3.

## Stage 2: Conjecture R across pairs (VERIFIED numerics; verdict is INFERENCE)

**Setup.**
- Laws: p_n(x) = Σ_a P(a) p_{n−1}((2^a x − 1)/p) for p = 3 (N ≤ 13, plus N ≤ 15 near q < 2 thresholds), p = 5 (N ≤ 9), p = 7 (N ≤ 7).
- Grid: θ step 0.01; q ∈ {1.2, 1.5, 2, 2.5, 3, 4} and q < 0.
- Scripts: `e73_lq_grid.py`, `e73b_lq_analyze.py`, `e73c_alpha_drift.py`.

**LEAN bound check.** g_q = log M_q(N)/M_q(N−1) ≥ log A_q: 0 violations over all grids.

**Two threshold estimators with opposite finite-size biases.**
1. **N·g crossing.** Assumes M_q grows linearly at criticality, i.e. local exponent α = 1. **Biased high.**
   - At the exact critical point (q = 2, θ = 1/2) S_N ≈ 0.313N + 0.78, so α = N/(N + 2.5) ≈ 0.86 at N = 15.
2. **Sign change of dα/dN.** α falls on the thin side (g → log A_q > 0) and rises on the thick or critical side. **Slightly biased low.**

**Results** (predicted θ_q from H_q = log p; then [estimator 2, estimator 1]):

| q | p = 3 | p = 5 | p = 7 |
|---|---|---|---|
| 1.2 | 0.4232: [0.4250 (N ≤ 15), 0.4635] | 0.6041: [0.550, 0.652] | 0.6992: [0.7085, 0.7279] |
| 1.5 | 0.4592: [0.4541, 0.4828] | 0.6339: [0.597, 0.665] | 0.7236: [0.7273, 0.7406] |
| 2 | 0.5000: [0.4886, 0.5098] | 0.6667: [0.643, 0.683] | 0.7500: [0.7500, 0.7567] |
| 2.5 | 0.5274: [0.5130, 0.5315] | 0.6882: [0.672, 0.696] | 0.7672: [0.7653, 0.7683] |
| 3 | 0.5471: [0.5337, 0.5485] | 0.7035: [0.691, 0.707] | 0.7793: [0.7770, 0.7774] |
| 4 | 0.5737: [0.5635, 0.5731] | 0.7240: [0.715, 0.722] | 0.7955: [0.7932, 0.7902] |

**Verdict.**
- **Literal rule.** With estimator 1 alone, q = 1.2 and 1.5 MISS by 0.02–0.05 in all three pairs. Estimator 1 is biased, so this is not a fair test.
- **Both estimators.** The predicted curve lies inside the bracket, or within ≤ 0.01 of it, for every (p, q), with the same pattern for all three pairs.
- **p = 7** is a strong cross-check: 2 is not a primitive root mod 7, yet the thresholds follow H_q = log 7.
- **Conjecture R (q > 1): NOT REFUTED**, consistent at resolution ~0.01 in θ (0.05 for p = 5).
- **The thin side is a theorem for integer q** (LEAN: A_q > 1 ⇒ exponential L^q growth). The thick side (A_q < 1 ⇒ bounded M_q) is the open half.
- **Negative q.** The moment thresholds (≈ 0.33–0.37 for p = 3, still drifting) sit below the Shannon point 0.391. At N ≤ 13 negative moments are dominated by the bulk lower tail, not by the minimum, so they cannot test "min threshold = Shannon point". The Rényi bound already proves the minimum is exponentially thin below 0.391.

## Stage 3: literature (SOURCED unless marked; read by a research agent 2026-12-18 via WebFetch, quotes to be re-checked against originals before citing)

- **El Jaouhari, N.** "Uniform Syracuse atoms and exact density regularity with quantitative Collatz predecessor
  counts", Zenodo v1, 14 Oct 2026, https://zenodo.org/records/23377671.
  - States as proved, at θ = 1/2: f ∈ L^q ⟺ q < 2.
  - Mechanism: E_n = N_n Σμ_n² (= our S_n; E_1 = 10/9 = our S_1). Lower bound E_n ≥ 10/9 + (4ℓ/9)(n−1), using a least-atom limit ℓ = lim 3^n c_n ∈ (0, 3/2].
  - Upper bound E_n ≤ 8n² plus Tao's mixing gives L^q for q < 2.
  - **Our Stage 1c at θ = 1/2 is therefore CLAIMED there**, conditional on ℓ > 0, which the paper also claims.
  - Our numerics only bound ℓ ≤ (3/2)·0.0313 ≈ 0.047 (n = 14), and the sequence is still decreasing. Not checked by us. His Lean repo (github.com/neljaouh/uniform-syracuse-atoms-lean) is UNVERIFIED and not built: it is untrusted, and building it needs the owner's OK.
  - No θ-family, no Rényi entropy, no "critical" reading.
- **Pratiher, S.**, arXiv 1608.03600 v8: c_k = 3^k Σπ_k² ≈ 0.47k + 1.2 (k ≤ 12, numerical). Since c_k = (3/2)S_k, our S_k ≈ 0.313k + 0.78 gives 0.47k + 1.17: an **independent numerical match** (VERIFIED by conversion). The paper asks whether the limiting density is square integrable (§8 Q2).
- **Tao 2019** (full ar5iv read): no L² / second-moment statement for Syrac. Remark 6.1 uses Rényi 2-entropy for a truncated prefix only. Remark 1.15: Geom(2) has Shannon entropy log 4.
- **Self-similar measures** (Shmerkin, Ann. Math. 2019, Thm 1.11):
  - L^q dimension D(μ,q) = min(log Σp_i^q / ((q−1) log λ), 1) under exponential separation.
  - This is the real-line analogue of our A_q criterion: D_q < 1 ⟺ A_q > 1 with λ = 1/3.
  - D_q = 1 does NOT by itself give an L^q density (extra argument needed).
  - Hochman 2014, Varjú 2019, Breuillard–Varjú: abstracts only.
  - Nothing found applying these to 3-adic Syracuse measures.
- **Lagarias annotated bibliographies** (partly read): no L² / second-moment entry found.
- **Not found anywhere:**
  - the θ-family;
  - A_q = 3^{q−1}ΣP(a)^q, i.e. the Rényi-entropy-vs-log 3 criterion, and its Lean proof;
  - the Rényi-bound proof of the thin edge;
  - the explanation "θ = 1/2 is L²-critical because Σ4^{−a} = 1/3".
  - These are LIKELY NEW, with novelty UNVERIFIED.

## Dictionary (director's reframing, orders (10), 2026-12-20; vocabulary only, no new claims)

| our object | reframed name | where |
|---|---|---|
| pair state Z′ = αZ + β (relation between two copies of Y) | a **correspondence** on Z₃ (graph of an affine map) | kl_limit_theory.md; lq_3adic.md §11 |
| K(ψ): collision mass of the pair state ψ | an **intersection number** of the correspondence ψ with the diagonal | kl_limit_theory.md |
| K ≤ Q (Cauchy–Schwarz) | the trivial **Castelnuovo-type** bound | E6g (EQexp `ball_cauchy_schwarz`) |
| ρ_off < A₂ (off-diagonal growth rate below the diagonal one) | the **strict** Castelnuovo-type inequality | kl_limit_theory.md Thm 7 |
| Prop 8: 𝓛 positive and mass-conserving, slack only at ψ = id | positivity alone cannot prove the strict inequality | kl_limit_theory.md Prop 8 |
| Syracuse identity φ_{a+2}(4y+1) = φ_a(y); the slow mode on 2Z+1 | a low-height correspondence with excess intersection, sitting at the fixed point −1 | lq_3adic.md §11; row 170 above |

Speculative frame (director, labelled SPECULATION): the symmetry group is the solvable affine group with multipliers 2^a3^b, so no spectral gap comes for free. This fits the record that Fourier/spectral attacks died and entropy attacks survived. The suggested tools are Furstenberg-type (×2×3, Rudolph, measure rigidity), not Weil-type. Track R tests this (`paper/trackR_rigidity.md`).
