# Proof map: the compact (~76k-line) Lean proof of RH/GRH

Target: `lsernau/grh-lean`, folder `grh-compact/`, commit `72fead102f663d5c7a407964a13dc0cf9d977207`
(25 Nov 2026), cloned to `sources/grh-lean/repo/`. "The proof is Levent Alpöge's, with Claude";
this edition is "a shorter rewriting … many steps are proved by other arguments" (its README).

Labels: **VERIFIED** = checked by me in code, by compiling, or by computation; **SOURCED** = from a cited
document; **INFERENCE** = my reasoning; **SPECULATION** = a guess. "VERIFIED (read)" means I read the
Lean statement and docstring but did not re-prove anything beyond what Lean checks.

## 0. Identification and checks

| Check | Result | Label |
|---|---|---|
| Repo is the compact rewrite credited "Levent Alpöge, with Claude" | `grh-compact/README.md`: "about 76,000 lines of code", five theorems, Lean v4.35.0, Mathlib `56a00585` | VERIFIED (read) |
| Line count | 76,149 non-blank, non-comment lines; 112,827 lines in all; 794 files (my count, `scripts/loc.py`) | VERIFIED |
| Proves Mathlib's `RiemannHypothesis` | `src/Main.lean`: `theorem riemannHypothesis : RiemannHypothesis := New.zeta_zeros_on_line New.grh`. The type is Mathlib's own constant `RiemannHypothesis`; `src/Statements.lean` imports only `Mathlib` | VERIFIED (read); the kernel check is in §0.1 |
| Axioms | see §0.1 | |
| Independent checks of the original 17M-line proof | Lean FRO and Mathlib Initiative joint statement, 21 Nov 2026: comparator and con-leche agree on the statement; checked by the Lean kernel, con-leche, con-ron and others | SOURCED ([blog](https://leanprover-community.github.io/blog/posts/riemann-hypothesis/)) |
| Checks of the compact edition | README: every file compiles, replayed through the kernel, Comparator v4.35.0 accepted it | SOURCED (README) |

### 0.1 Build on this machine

See [`build_report.md`](build_report.md) for the build record: toolchain install, cache, a Windows commit-memory
failure mode and its workaround, timings, and the `#print axioms` output.

## 1. Size: new argument vs background

| Part | Files | Code lines | Share |
|---|---|---|---|
| `src/New` (set-up and steps of the argument) | 219 | 24,850 | 33% |
| `src/Lib` (background "known in the literature" that Mathlib lacks) | 573 | 51,280 | 67% |
| `Main`, `Statements` | 2 | 19 | — |

VERIFIED (count). The New/Lib split is the authors' classification (README); I did not audit it. The largest
`Lib` folders are Shimura varieties (5.9k), Weil representation (5.9k), general algebra (5.1k), étale/Galois
cohomology (4.7k), class field theory (4.4k), adelic groups (4.3k), discrete series (4.0k) and p-adic Hodge
theory (3.8k). The largest `New` folders are Filling (4.8k), Selmer (3.1k), Exchange (3.0k), RealPlace (2.3k),
Rows (2.3k) and Seesaw (2.1k). Full table: `docs/_modules.json` and §5.

## 2. The spine (read in `src/New/Main.lean`)

VERIFIED (read). The final deduction, with its error terms:

```
New.grh : DirichletLNonvanishingRightOfHalf
  └─ entireL_ne_zero_of_primeError_le      (Endgame/OneSidedCriterion: one-sided bound ⇒ zero-free half-plane)
  └─ eventually_primeError_le_rpow          (Main: R_{N₀}(x) ≤ x^{8ε−1/2} for all large x)
        ├─ exists_data                       (Data/DataExist: admissible data at every large x; Behrend sets)
        ├─ IsPolar.exists_window_sub_mul_le  (Endgame/OneSidedCriterion: choose the 2nd scale x₁ in a window)
        ├─ remainder_eq                      (Endgame/ShortAndEnough: remainder = prime-sum errors at x, x₁)
        └─ star_inequality  (⋆)  m·remainder ≤ (log b)²·budget
              ├─ exists_family_covolumeSq_le      UPPER bound on a covolume
              │    ├─ Data.short_forms   (Thm A) integral forms whose lifts are short;
              │    │      divisibility enters here through a rational q with
              │    │      log q = Σ_l (allowedLoss − gain)·log l     (exists_rat_log_eq_and_padic_norm_eq)
              │    │      └─ Data.heightPerRow_le : height ≤ h_main − m·remainder + budget
              │    │            (Stirling; Chowla–Selberg constant; the level prime N "pays the excess")
              │    └─ Data.enough_forms  (Thm B) few translates span (1 − 4/b²) of the target
              └─ integral_forms_long  (Thm C)     LOWER bound on the same covolume
                   ├─ heightLe_volume_rows, heightLe_volume_ratio_sq
                   ├─ exists_isFitFamily (Selmer/FitTwistsExist): twists with congruence bounds
                   ├─ volume_iota_eq_prod_liftVolume (Rows/RowVolume): chain volume = ∏ m lift volumes
                   ├─ heightLe_liftVolume_ratio (Rows/LiftVolumeHeight): each lift repays one direction
                   └─ HeightLe.nonneg (Heights/Heights): PRODUCT FORMULA, "height of 1 is ≥ 0"
```

The whole proof in one line (from `star_inequality`): with d = dim(rows) and h_main = m·k·𝖴,

  d·(h_main − 3L) ≤ V + 2δ ≤ d·(h_main − m·remainder + L) + small,

so **h_main cancels** and m·remainder ≤ O(L). The left inequality is integrality (the product formula, applied to
an algebraic number assembled from Gram determinants). The right inequality is archimedean size, with the
divisibility gains divided out. This is Chebyshev's "a nonzero integer is ≥ 1" with an integer whose size and
divisibility are both computed to within the linear term. VERIFIED (read: the `calc` block in `star_inequality`).

## 3. Rubinstein's 8 steps → compact-edition declarations

Rubinstein's guide (v2, 22 Nov 2026) cites the **original** 17M-line archive's names (e.g. `Data.SlopeIneq`).
The compact edition has different names and, in places, different arguments. The mapping below is mine, from
reading the compact source. VERIFIED (read) unless marked otherwise.

### Step 1. Zeros to primes (Landau positivity)
*Math.* Weight prime powers ν ≡ 1 (mod M) by λ(ν) = Λ(ν)(1 − (ν/d)) ≥ 0 and take the ramp-smoothed sum
Σ_{ν≤x} λ(ν)(1/ν − 1/x). Its Mellin transform has poles at zeros of L(s, ξ) and L(s, ξ·(·/d)). Because the
coefficients are **nonnegative**, Landau's theorem says the transform's first real singularity controls everything:
a one-sided bound R_M(x) ≤ x^{β−1} for large x makes L(s, χ) zero-free for Re s > β. Positivity turns an upper
bound into control of every zero.
*Lean.*
- `primeError`, `lambdaClass`, `lambdaClass_nonneg_and_abs_le`, `primeError_eq_sum`, `isPolar_primeError` (Endgame/PrimeError).
- `entireL_ne_zero_of_primeError_le`, `IsPolar.eventually_moment_le`, `IsPolar.exists_window_sub_mul_le` (Endgame/OneSidedCriterion).
- Landau's lemma: `Lib.Analytic.Landau.PolarLandau`; `exists_entireL_quadTwist_ne_zero` (Lib.Analytic.QuadraticTwist.ZeroFreeTwist).

*Difference from Rubinstein.* Rubinstein (and Hexagon/Slijepcevic) state the bound on windows [Y, Y^{3/2}]. In the
compact edition, `eventually_primeError_le_rpow` gives the bound **for all large x**. The window lemma is used
instead to choose the second scale x₁ ∈ [e^t, e^{t²}] at which an auxiliary difference R_{N₀}(x₁) − c·R₁(x₁) is
≤ e^{−t}. The criterion asks for the bound for *every* prime d in a residue class. It then picks one d with
L(ρ, ξ·χ_d) ≠ 0, so that the twisted pole cannot cancel the pole at ρ.

### Step 2. Chebyshev's principle for lattices
*Math.* If a nonzero integral object is divisible by Π p^{e_p}, its size is at least Π p^{e_p}. For a family of
lattice vectors this becomes: covolume (an archimedean quantity) times the index (non-archimedean) is bounded below,
by the product formula.
*Lean.* `star_inequality` (Main); `integral_forms_long` (Endgame/LongForms); `HeightLe`, `HeightLe.nonneg`,
`HeightLe.mul/pow/prod`, `log_product_formula` (Heights/Heights); `one_determinant` (Heights/OneDeterminant).
*Bost's slope inequality.* No declaration in the compact edition is named after Bost or the slope inequality. The
only mention is a "Related work: Bost, Algebraic leaves…" line in `OneDeterminant`. Its role is played by
`HeightLe.nonneg` applied to a Gram determinant ("height of one Gram determinant"). INFERENCE: this is the
slope inequality in the special case needed (rank-one, product formula). Rubinstein's §III.11 "Lemma M3" is the
original archive's version.

### Step 3. Divisibility with no floor functions (height-two formal groups at inert primes)
*Math.* At a prime p inert in K = ℚ(√−d), a CM elliptic curve has supersingular reduction, and its formal
group has height 2. An a-th invariant derivative of an integral theta function gains a(1/p + 1/p³ + …): the
odd-power part of Legendre's count for a!. Capping each odd-power term at a weight w gives
Σ_{e odd}(a/p^e − w)⁺ = w·Σ(x/p^e − 1)⁺ with x = a/w, which is the ramp of step 1.
*Lean.* The "ask" `Data.localAsk` = ((1−χ_K(p))/2)·Σ_{e odd}(y/p^e − w(−p^e σ))⁺ and
`Data.gain` = m·(Σ_tops localAsk + k·forcedPart) (Curve/LiveSum). The prime sum is `Data.primeSum`
(Data/AdmissibleData).
- Normal form of theta series at non-split primes: Curve/FormalParameter.
- Jets of theta products along minors: `Curve/JetDivisibility.exists_null_coupling_frames`, `norm_schurJet_le`.
- Katz's divisibility for invariant derivatives on a CM formal group: Curve/KatzDivisibility.
- The chain regains the predicted power of p: Columns/LocalStatement, Columns/JetExponentBound.
- Frobenius-twisted Hecke operators: TwistedHecke/*.

### Step 4. Size through the linear term
*Math.* The squared norm of an a-th jet is ≈ a! (Gaussian integral), with the linear term fixed by periods (the
Chowla–Selberg / Kronecker limit constant `chowlaSelbergConst` = γ − Re L′/L(1, (·/d))), the mass formula and
dimension counts. The same constant appears in the prime sum's main term, and **that is why they cancel**.
*Lean.*
- `Data.heightPerRow_le` (Stirling bound for log a!, `excess`, the level prime N in a window chosen so that
  log N ≈ m(w̄ + G) − …: "the level pays the excesses").
- `Data.mainAsk`, `Data.jetSize`, `Parameters.bigOmega`, `re_logDerivMean_one` (the constant −1 − ℓ in the
  prime sum).
- Rows/RowVolume, Rows/LiftVolumeHeight; Lib/SiegelWeil; Seesaw/*.

The "What cancels" list in `New/Main.lean`: 𝖴 (`dirCost`) as h_main; `chowlaSelbergConst` in the period
`bigOmega`; m(w̄ + G) against the level; log x, log x₁, −1 − ℓ in the prime sums.

### Step 5. Denominators (Galois cohomology)
*Math.* The lifts need not preserve integral lattices. The defect ("congruence modules") is bounded by Selmer
groups of twists, which reduce to Tate–Shafarevich groups of Tate twists over the CM field. These are bounded,
polynomially in the conductor, using Eisenstein congruences (Ribet's method) and Galois representations built by
theta lifts.
*Lean.* `exists_isFitFamily` (Selmer/FitTwistsExist); Selmer/DenominatorBound ("the even classes, where
Vandiver's conjecture lives, cost nothing"); Patching/OnePrimeTie (deformed trace at one auxiliary level); Lift/*
(Kisin modules, crystalline cup products); Rows/HeckeValueHeight; Lib/Cyclotomic/OddSha ("only an upper bound is
proved here, without the main conjecture"); Lib/GaloisRep, Lib/PadicHodge, Lib/PadicComparison.

### Step 6. Rank (images spread evenly)
*Math.* One map only controls the top slope. Many translates of the projected Poincaré-series map are used, and a
second moment shows they almost span the target.
*Lean.* `Data.enough_forms`, `exists_few_translates`, `ramifiedColumns_fill_rows`; Filling/*, Trace/*
(GoodFormTransfer, BadShare, GoodIdempotent), RealPlace/*, DiscreteSeries/*.

### Step 7. Balance → exponent 1/2
*Math.* Errors x/m (paid once, at the two ends of the chain) plus m (accumulated per lift) balance at m ≈ √x. A
per-step cost of m² would give only Re s > 2/3 (Alpöge's note: "one would stop at 2/3 a priori").
*Lean.* `Data.m_mem : m ∈ [exp(logX/2), 2·exp(logX/2)]` (Data/AdmissibleData). In
`eventually_primeError_le_rpow` the main error is "f log⁵ b/(m #thick) ≤ φ(N₀) log⁶ b/√x", and "the saving
x^{−1/2} is 1/m" (Main, "Scales"). The final exponent is x^{8ε−1/2}.

### Step 8. From inert primes to all primes
*Math (Rubinstein).* A table of cells; averaging over translates; auxiliary primes q, d; Estimates B
(mean-square over moduli) and C (zero-free region at a huge scale).
*Lean (compact edition, a different route).*
- `remainder_eq`: the remainder is a·(#thick·(R_{N₀}(x) − R_{N₀}(x₁)) + #tops·R₁(x₁)).
- `IsPolar.exists_window_sub_mul_le` picks x₁ so that the x₁ terms are ≤ e^{−t}.
- `New.grh` passes to modulus N₀ = 18480·q and the class N₀/2 − 1.
- The (1 − (·/d)) twist is removed inside the Landau criterion by choosing d with L(ρ, ξχ_d) ≠ 0.
- Behrend-type sets (`DataExist`, after Shapira 2006) choose the thick places (the `three_term` condition).
There are no Estimates B/C in the form Rubinstein states.

## 4. The reported mechanisms, confirmed or refuted from the code

| Mechanism | Verdict | Evidence |
|---|---|---|
| (a) Landau-type positivity reduction to one-sided bounds G(x) ≤ x^{1/2+ε} on windows [Y, Y^{3/2}] | **Confirmed in substance, modified in form.** Positivity is `lambdaClass ≥ 0` plus Landau's lemma. The bound is proved for **all** large x, and a window [e^t, e^{t²}] (log scale) selects the second scale x₁. The statistic is a ramp-weighted non-split prime sum in a residue class, not ψ itself. | `entireL_ne_zero_of_primeError_le`, `eventually_primeError_le_rpow`, `IsPolar.exists_window_sub_mul_le` |
| (b) Chebyshev's principle | **Confirmed.** It appears as the product formula for heights (`HeightLe.nonneg`). The integer is an algebraic number built from Gram determinants of twisted and untwisted lift volumes (`𝔷`). | `integral_forms_long`, `star_inequality` |
| (c) "Better integer": injective map between large-rank lattices, its index, Bost's slope inequality as size bound | **Confirmed in structure.** Ranks r ≈ x⁵ (rows) and k = r + 1 − m (columns). The index is δ (`IndexLe`), the size is the covolume V. Bost is not named; the product formula on a Gram determinant does that job. | `exists_family_covolumeSq_le`, `IndexLe`, `Data.r_mem` |
| (d) Hermitian lattices from theta lifts over auxiliary abelian CM fields; local gains prime by prime; p-adic divisibility at CM points | **Confirmed.** E = K(ζ_{N₁}), K = ℚ(√−d), with an `IsCMField` instance. The gains are `localAsk`/`gain` at non-split primes. Divisibility comes from jets of CM theta functions. | `Data.E`, Curve/*, `Data.gain` |
| (e) Tower as substitute for finite-field extensions; how its length is managed | **Two different towers, often conflated.** (i) The *field tower*: N₁ = N₀·3^c·2^s, `towerDeg s = 3^(log₃ s+5)·2^s`, with s ≤ 32 log x and #tops ≈ x^{11}. This is Alpöge's "Iwasawa tower via analogy to pigeonhole on F_{qⁿ}/F_q". (ii) The *theta-lift chain* of length m ∈ [√x, 2√x], a power of 2. It plays the role of **multiplicity**. Its length is set by the balance x/m + m. | `towerDeg`, `Data.m_mem`, `Data.m_pow` |
| (f) Where 1/2 comes from | **Confirmed**: m ≈ √x balances the error paid once (x/m) against the error paid per lift (m). | Main docstring "the saving x^(−1/2) is 1/m" |

## 5. The Stepanov analogy

| Stepanov (RH for curves over F_q) | Alpöge–Claude (RH over ℚ) |
|---|---|
| Auxiliary polynomial Φ | the m-fold composite of theta lifts (a matrix of jets of theta functions) |
| Vanishing to order E at each rational point | divisibility by p^{gain(p)} at each inert p; the gain is collected **m times**, so m is the "multiplicity" |
| Points of the curve over F_q | inert (non-split) primes p < x, weighted by the ramp |
| deg Φ (upper bound) | archimedean size: covolume of the lifts, computed through the linear term (Gaussian integrals, periods, mass formula) |
| E·#points ≤ deg Φ | m·Σ_p gain(p)·log p ≤ log(covolume) + index terms (the product formula) |
| Choose E ~ √q: one-sided bound, then RH via zeta's rationality | choose m ~ √x: one-sided bound, then RH via Landau's positivity |

VERIFIED that the code itself states the analogy: `stepanov_count` (TwistedHecke/RootLemma) is the literal lemma
"if Φ ≠ 0 is divisible by (X − x)^E at every x of a residue field with q elements, then E·q ≤ deg Φ". It is
used to bound Hecke-operator elementary divisors, a secondary role. Hexagon/Eto (SOURCED): "The code contains no
vanishing-order argument. What plays the role of multiplicity is the length m of a tower."

## 6. Top-level dependency graph

**Static version (VERIFIED from source text, `scripts/spine.py`):** the 44 spine declarations named in `New/Main.lean`'s comment and the core of each step, with file:line and file length, then the import cones and the endgame import graph. All 794 project modules are transitively imported by `Main`: nothing in `src` is dead code. The **kernel-level** constant graph (`scripts/DepGraph.lean`) needs the finished build; see `build_report.md`.

| step | declaration | file:line | file lines |
|---|---|---|---|
| final | `riemannHypothesis` | `Main.lean:4` | 13 |
| final | `New.zeta_zeros_on_line` | `New/Main.lean:200` | 204 |
| final | `New.zeros_on_line` | `New/Main.lean:194` | 204 |
| final | `New.grh` | `New/Main.lean:174` | 204 |
| 1 | `entireL_ne_zero_of_primeError_le` | `New/Endgame/OneSidedCriterion.lean:28` | 99 |
| 1 | `IsPolar.exists_window_sub_mul_le` | `New/Endgame/OneSidedCriterion.lean:73` | 99 |
| 1 | `IsPolar.eventually_moment_le` | `New/Endgame/OneSidedCriterion.lean:41` | 99 |
| 1 | `primeError` | `New/Endgame/PrimeError.lean:38` | 111 |
| 1 | `lambdaClass` | `New/Endgame/PrimeError.lean:25` | 111 |
| 1 | `primeError_eq_sum` | `New/Endgame/PrimeError.lean:60` | 111 |
| 1 | `isPolar_primeError` | `New/Endgame/PrimeError.lean:69` | 111 |
| 1,8 | `eventually_primeError_le_rpow` | `New/Main.lean:149` | 204 |
| 2 | `star_inequality` | `New/Main.lean:121` | 204 |
| 2 | `Data.integral_forms_long` | `New/Endgame/LongForms.lean:63` | 92 |
| 2 | `Data.exists_family_covolumeSq_le` | `New/Endgame/LongForms.lean:78` | 92 |
| 2 | `Data.heightLe_volume_rows` | `New/Endgame/LongForms.lean:39` | 92 |
| 2 | `Data.heightLe_volume_ratio_sq` | `New/Endgame/LongForms.lean:19` | 92 |
| 2 | `HeightLe` | `New/Heights/Heights.lean:21` | 77 |
| 2 | `HeightLe.nonneg` | `New/Heights/Heights.lean:65` | 77 |
| 2 | `log_product_formula` | `New/Heights/Heights.lean:28` | 77 |
| 3 | `Data.localAsk` | `New/Curve/LiveSum.lean:19` | 102 |
| 3 | `Data.gain` | `New/Curve/LiveSum.lean:28` | 102 |
| 3 | `Data.forcedPart` | `New/Curve/LiveSum.lean:24` | 102 |
| 3 | `Data.primeSum` | `New/Data/AdmissibleData.lean:138` | 151 |
| 3 | `Data.short_forms` | `New/Endgame/ShortAndEnough.lean:138` | 178 |
| 3 | `exists_rat_log_eq_and_padic_norm_eq` | `New/Endgame/ShortAndEnough.lean:21` | 178 |
| 3 | `exists_null_coupling_frames` | `New/Curve/JetDivisibility.lean:24` | 111 |
| 3 | `stepanov_count` | `New/TwistedHecke/RootLemma.lean:27` | 154 |
| 4 | `Data.heightPerRow_le` | `New/Endgame/ShortAndEnough.lean:48` | 178 |
| 4 | `Data.mainAsk` | `New/Endgame/ShortAndEnough.lean:36` | 178 |
| 4 | `Data.jetSize` | `New/Data/AdmissibleData.lean:147` | 151 |
| 4 | `Data.mainHeight` | `New/Endgame/ShortAndEnough.lean:32` | 178 |
| 4 | `re_logDerivMean_one` | `New/Endgame/PrimeError.lean:52` | 111 |
| 5 | `exists_isFitFamily` | `New/Selmer/FitTwistsExist.lean:24` | 65 |
| 5 | `Data.volume_iota_eq_prod_liftVolume` | `New/Rows/RowVolume.lean:37` | 82 |
| 5 | `heightLe_liftVolume_ratio` | `New/Rows/LiftVolumeHeight.lean:103` | 127 |
| 6 | `Data.enough_forms` | `New/Endgame/ShortAndEnough.lean:173` | 178 |
| 6 | `exists_few_translates` | `New/Heights/OneDeterminant.lean:97` | 149 |
| 6 | `Data.ramifiedColumns_fill_rows` | `New/Filling/FillingTheorem.lean:22` | 47 |
| 7 | `Data` | `New/Data/AdmissibleData.lean:22` | 151 |
| 7 | `towerDeg` | `New/Data/Different.lean:41` | 366 |
| 8 | `Data.remainder_eq` | `New/Endgame/ShortAndEnough.lean:86` | 178 |
| 8 | `exists_data` | `New/Data/DataExist.lean:49` | 108 |
| 8 | `Data.abs_mainHeight_add_remainder_le` | `New/Endgame/ShortAndEnough.lean:74` | 178 |

Project modules transitively imported by `Main`: 794 of 794 (New: 219, Lib: 573).

New-module import cones (number of New modules each depends on), largest 15:

- `New.Main`: 218 New modules below it, 204 lines
- `New.Endgame.LongForms`: 215 New modules below it, 92 lines
- `New.Rows.LiftVolumeHeight`: 173 New modules below it, 127 lines
- `New.Endgame.ShortAndEnough`: 172 New modules below it, 178 lines
- `New.Rows.ComparisonForms`: 171 New modules below it, 227 lines
- `New.Selmer.FitTwistsExist`: 170 New modules below it, 65 lines
- `New.Seesaw.SeesawTheorem`: 168 New modules below it, 154 lines
- `New.Filling.FillingTheorem`: 167 New modules below it, 47 lines
- `New.Selmer.RowsExist`: 139 New modules below it, 89 lines
- `New.Seesaw.UnfoldingStages`: 136 New modules below it, 112 lines
- `New.Filling.RowDimension`: 135 New modules below it, 25 lines
- `New.Rows.HeckeValueHeight`: 131 New modules below it, 237 lines
- `New.Rows.Separation`: 129 New modules below it, 236 lines
- `New.Selmer.DenominatorBound`: 122 New modules below it, 166 lines
- `New.Rows.CartanIntegrality`: 118 New modules below it, 69 lines

```mermaid
graph TD
  New_Main["New.Main"] --> New_Data_DataExist["New.Data.DataExist"]
  New_Main["New.Main"] --> New_Endgame_LongForms["New.Endgame.LongForms"]
  New_Data_DataExist["New.Data.DataExist"] --> New_Endgame_OneSidedCriterion["New.Endgame.OneSidedCriterion"]
  New_Endgame_LongForms["New.Endgame.LongForms"] --> New_Exchange_CrudeRows["New.Exchange.CrudeRows"]
  New_Endgame_LongForms["New.Endgame.LongForms"] --> New_Endgame_ShortAndEnough["New.Endgame.ShortAndEnough"]
  New_Endgame_LongForms["New.Endgame.LongForms"] --> New_Selmer_FitTwistsExist["New.Selmer.FitTwistsExist"]
  New_Endgame_LongForms["New.Endgame.LongForms"] --> New_Rows_LiftVolumeHeight["New.Rows.LiftVolumeHeight"]
  New_Endgame_ShortAndEnough["New.Endgame.ShortAndEnough"] --> New_Columns_LocalStatement["New.Columns.LocalStatement"]
  New_Endgame_ShortAndEnough["New.Endgame.ShortAndEnough"] --> New_Rows_RowVolume["New.Rows.RowVolume"]
  New_Endgame_ShortAndEnough["New.Endgame.ShortAndEnough"] --> New_Seesaw_SeesawTheorem["New.Seesaw.SeesawTheorem"]
  New_Endgame_OneSidedCriterion["New.Endgame.OneSidedCriterion"] --> New_Endgame_PrimeError["New.Endgame.PrimeError"]
  New_Endgame_OneSidedCriterion --> Lib_Analytic_QuadraticTwist_ZeroFreeTwist["Lib.Analytic.QuadraticTwist.ZeroFreeTwist"]
  New_Endgame_PrimeError --> Lib_Analytic_Landau_PolarLandau["Lib.Analytic.Landau.PolarLandau"]
  New_Selmer_FitTwistsExist["New.Selmer.FitTwistsExist"] --> New_Rows_RowVolume["New.Rows.RowVolume"]
  New_Heights_OneDeterminant["New.Heights.OneDeterminant"] --> New_Heights_Heights["New.Heights.Heights"]
```

## Sources
- lsernau/grh-lean (compact edition), commit 72fead10 — https://github.com/lsernau/grh-lean
- Alpöge, remark.pdf — https://alpo.ge/remark.pdf
- Rubinstein et al., zeta-paper_v2.pdf — https://math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/zeta-paper_v2.pdf
- Slijepcevic, hexagon:2611.00812v1; Eto, hexagon:2611.01087v1 — https://hexagonmath.org/
- D. Zhang, arXiv:2611.30749
- Lean FRO / Mathlib Initiative statement — https://leanprover-community.github.io/blog/posts/riemann-hypothesis/
