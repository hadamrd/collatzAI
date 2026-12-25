# 3. What is in Lean

This chapter lists the machine-checked results of the main line, grouped by theme (side-track modules such as `BetCycles`, LEAN per trackX_cycles.md, are in Appendix B). For each one it gives the informal statement, the main theorem names, the module, the label and the caveats.

**Nothing in this chapter proves the Collatz conjecture.** The Lean results are statements about the laws of Y_g mod 3^n and their collision energies Q_n. The point g = 2, θ = ½ (Tao's variable) is one point of that family (paper/bet2prime_outline.md, preamble).

The Lean project is `experiments/lean/` (Lake project `CollatzLean`, toolchain `leanprover/lean4:v4.35.0`, Mathlib pinned by git revision). Modules are built by default when they appear in `roots` of `experiments/lean/lakefile.toml`; two rows below (`Z3Lib`, `EHeadAudit`) are outside `roots` and replayed separately, as flagged. Appendix B lists every `.lean` file with its leading doc comment.

## 3.1 The standard of truth

A result exists only as a Lean theorem (paper/QUEUE.md, "Standard of truth"). Concretely, each theorem passes four checks. `experiments/lean_replay.sh` runs the first three plus the kernel replay.

| Check | What it means | Where |
|---|---|---|
| Compile | `lake build <Module>` succeeds under the memory caps | experiments/lean_replay.sh, step 1 |
| Axioms | `#print axioms` lists only `propext`, `Classical.choice`, `Quot.sound` (or no axioms) | experiments/lean_replay.sh, step 2 |
| No `sorry` | the source contains no `sorry`, `admit` or `axiom` | experiments/lean_replay.sh, step 3 |
| Kernel replay | `lake env leanchecker <Module>` exits 0 | experiments/lean_replay.sh, step 4 |

Every statement also gets a **statement audit** (paper/QUEUE.md; CLAUDE.md §2):

1. an exact Python `fractions` check of the definitions on small cases;
2. a wrong variant that must fail, to show the statement is not vacuous;
3. a fresh agent that tries to show the statement is weaker than claimed.

The audit results are recorded per lemma in paper/workstream0.md (session log) and paper/bet2prime_lean_plan.md. Verdicts are quoted below as the sources state them (FAITHFUL, HOLDS, HOLDS WITH CAVEATS).

Before each Lean target, the rules require a prior-art grep of El Jaouhari's Lean repository and of Pratiher (arXiv:1608.03600). The results are logged per module (CLAUDE.md §2; paper/workstream0.md).

**Files written before 2026-12-19** did not get leanchecker replay or a statement audit. Under the current standard they are **pre-LEAN** until audited (paper/workstream0.md, "Status of earlier Lean files"). See §3.11.

## 3.2 Conventions used in the Lean statements

- `syr L P n x` (E-chain) and `syrg g K P n x` (Theorem A chain) are the laws of the series mod 3^n, defined by Tao's recursion over a finite letter alphabet (experiments/lean/PhaseEdgesQ.lean; experiments/lean/BetDefs.lean).
- `lawInf g P n x` is the law with untruncated letters, a `tsum` over all words in ℕ^n. `QgInf g P n` is its collision energy (experiments/lean/BetKinf.lean).
- `Pgeo θ a = (1−θ)θ^(a−1)` for a ≥ 1 and `Pgeo θ 0 = 0` (experiments/lean/BetA10.lean).
- Many proofs work in h = g⁻¹ coordinates. `BetBridge` transfers them back to g (experiments/lean/BetBridge.lean, `Qgm_eq_QH`, `sum_Qgm_eq`).
- Almost everything is at **finite level**: residues mod 3^n, finite averages over g mod 3^n. The exceptions are `D2_exceptional` and the two E1 theorems, which quantify over z ∈ ℤ_[3] and use `Tendsto`. Lean has no probability space and no Haar measure here (README.md, "What is not in Lean").

## 3.3 No L² density at g = 2, θ = ½ (the E-chain)

The headline: Q_n, the normalized L² mass of Tao's law mod 3^n, tends to infinity. So the law has no L² density, in resolution-by-resolution form (README.md; paper/workstream0.md, E-chain).

| Step | Informal statement | Main theorems | Module | Label |
|---|---|---|---|---|
| E1 | Bijection [0,3^n)×[0,3) ≅ [0,3^{n+1}) and sum lifting | `sum_lift`, `lift_unique` | Z3Lib.lean (not in `roots`) | LEAN |
| E2 | Folded Geom(½) letters: nonnegative, mass 1, exact fold as a HasSum | `Pfold_sum`, `Pfold_hasSum` | EPfold.lean, EPfoldSeries.lean | LEAN |
| E3 / E3g | Fold invariance of the law when 2^L ≡ 1 mod 3^n, any weights | `syr_fold_invariance`, `syr_fold_general`, `two_pow_order` | EFold.lean | LEAN |
| E4g | Q_{n+1} = A₂(P)·Q_n + X_n with X_n ≥ 0, any P ≥ 0 | `Q_expansion`, `Xc_nonneg` | EQexp.lean | LEAN |
| E5 | 3·ΣPfold² = (2^L+1)/(2^L−1) ≥ 1 | `Pfold_A2_ge_one` | EDiag.lean | LEAN |
| E6g | Ball Cauchy–Schwarz on one-parity letters: K² ≤ K·Q_n + X_n/(3p²) | `ball_cauchy_schwarz` | EQexp.lean | LEAN |
| E7 | Q_n unbounded, nondecreasing, → ∞ | `Q_unbounded`, `Q_mono`, `Q_tendsto_atTop` | EHead.lean, ELink.lean | LEAN |
| E6′ | The folded law is the K → ∞ limit of Tao's truncated recursion | `syr_link`, `Q_link` | ELink.lean | LEAN |
| Tao 1.12 | Tao's recursion equals the word-sum law of the series, any weights | `syr_eq_lawK` | ETao.lean | LEAN |
| Tao limit | Geom(½) word sum has the folded law as sum; the normalized L² mass of the `taoTerm` word sums mod 3^n → ∞ (Syrac itself enters through a modelling step, see below) | `tao_law_hasSum`, `tao_law_mass`, `Q_eq_tao`, `tao_L2_mass_tendsto` | ETaoLimit.lean | LEAN |
| E7g | Generic unboundedness: compatible data, A₂ ≥ 1 − δ_n with Σδ_n bounded, multiplicity | `generic_unbounded`, `headline_from_generic` | EGen.lean | LEAN |
| Audit | Q₁ = 5/3 and Q₂ = 15/7 (Pratiher's c₁, c₂) | `Q_one`, `Q_two` | EHeadAudit.lean (not in `roots`) | LEAN |

Sources: paper/workstream0.md (E-chain lemmas and session log 2026-12-19); README.md, first table.

The proof is elementary and does not use Tao's mixing estimate. It combines the exact expansion with A₂ ≥ 1 and a Cauchy–Schwarz bound on odd letters (README.md).

**Caveats.**
- **Prior art (CORRECTION, 2026-12-19).** El Jaouhari's Lean project already contains `collisionEnergy_linear` with `atom_floor` (linear growth of (2/3)Q_n) and `model_not_memLp_two` (no L² density, measure form). The headline is therefore not new as a result. Its value is a short, mixing-free proof (paper/workstream0.md, session log 2026-12-19, item "PRIOR ART").
- Lean has no Syracuse random variable. That the product-pmf word sum equals P(Syrac ≡ x mod 3^n) is a modelling step, checked exactly for small n and by Monte Carlo (paper/workstream0.md, E7 scope; README.md).
- The measure-theoretic statement "no L² density on ℤ₃" is not proved in this repository (README.md).
- The first-draft generic target "A_q(P) ≥ 1 ⇒ M_q unbounded" is FALSE. Uniform weights on {1, 3, 5} give bounded M₂ ≡ 3 (paper/workstream0.md, generic form; e215).

## 3.4 Theorem A: the averaged bound (chain A0–A11)

Theorem A says: if ρ = 3ΣP² + 9w₃ < 1, the average of Q_n(g) over g ≡ 2 (mod 3) is bounded in n. Chapter 4 explains the mathematics. The Lean plan is paper/bet2prime_lean_plan.md.

| Plan step | Informal statement | Main theorems | Module | Label |
|---|---|---|---|---|
| A0, A1 | Law with multiplier g; Q_{n+1}(g) = 3ΣP²·Q_n(g) + X_n(g), X_n ≥ 0 | `syrg_two`, `branch_sum_g`, `Q_expansion_g`, `Xg_nonneg` | BetDefs.lean | LEAN |
| A0′ | The recursion is the word sum Σ_w P(w)·[serg = x] | `syrg_eq_lawKg` | BetWords.lean | LEAN |
| A2–A5 | T1: 3 ∤ d gives at most one root mod 3^k; parity zero type Z | `T1_factor`, `T1_card_le_one`, `Z_parity` | BetT1.lean | LEAN |
| A4 sharp | Exactly one root (k ≥ 1) | `T1_card_eq_one` | BetT1Count.lean | LEAN |
| torsion | Near −1, collision mod 3^n ⟺ parities agree below n | `torsion_collide`, `signed_inj` | BetTorsion.lean | LEAN |
| A6 | T2: mod-9 bookkeeping, at most 3 roots; Z2 zero type | `Z2`, `T2_factor`, `T2_card_le_three` | BetT2.lean | LEAN |
| A8 part 1 | QH(n+1) = 3ΣP²·QH(n) + XH(n) in h-coordinates | `QH_succ`, `col_diag` | BetAvg.lean | LEAN |
| A7 | Charged (T3) blocks: affine Cauchy–Schwarz | `col_T3_le`, `T3_block_le` | BetCS.lean | LEAN |
| A8 | QH depends on h mod 3^n; finer-modulus fibre sums; root counts | `QH_mod`, `SH_fibre`, `count_nonT3` | BetAvg2.lean | LEAN |
| A8, A9 | S(n+2) ≤ 9ΣP²·S(n+1) + 81w₃·S(n) + 3^{n+3}; ρ < 1 ⇒ bounded | `S_rec`, `rec_bounded`, `thmA_finite` | BetThmA.lean | LEAN |
| bridge | g-law energy = h-pair sum; the two averages agree | `Qgm_eq_QH`, `sum_Qgm_eq` | BetBridge.lean | LEAN |
| Theorem A | avg_g Q_n ≤ max(avg Q₁, avg Q₂, 9/(1−ρ)) when ρ < 1, any P ≥ 0 with ΣP ≤ 1 | `thmA_g` | BetThmAg.lean | LEAN |

Sources: paper/bet2prime_lean_plan.md, status blocks of 2026-12-19 and 2026-12-20; README.md, "Second Lean result".

**Unconditional instances.** Each instance checks ρ < 1 at one rational θ by `norm_num`.

| θ | Bound on avg Q_n | Truncated law | Untruncated law | Finite a.e. form | Source |
|---|---|---|---|---|---|
| 3/5 | 310 | `BetA10.thmA_three_fifths` | `BetKinf.thmA_three_fifths_inf` | `BetAE.ae_finite` | paper/bet2prime_lean_plan.md (A10; gap (b)) |
| 101/200 | 3500 | `BetA10b.thmA_101_200` | `BetA10bInf.thmA_101_200_inf` | `BetA10bInf.ae_101_200` | paper/bet2prime_lean_plan.md (A10′) |
| 63/125 | 150000 | `BetA10c.thmA_504` | `BetA10c.thmA_504_inf` | `BetA10c.ae_504` | paper/bet2prime_lean_plan.md (θ = 0.504) |

All nine are LEAN.
- `BetA10c.thmA_of_num` turns any certificate 3σ + 9σ(H₋ + H₊) ≤ 1 − 9/C into avg Q_n ≤ C, under 27 ≤ C and 0 ≤ θ < 1 (experiments/lean/BetA10c.lean).
- θ = 63/125 = 0.504 is 2.7·10⁻⁵ above θ* = 0.503973. At θ = 0.5039 no certificate exists (paper/bet2prime_lean_plan.md; e251).

**Supporting lemmas for the infinite law and the a.e. step** (LEAN):
- `BetKinf`: `lawInf`, `summable_term`, `tendsto_syrg`, `tendsto_Qgm`, `tendsto_avgQ`, `lawInf_mass` (total mass 1).
- `BetAE`: `marg`, `fib_card`, `Qgm_step`, `QgInf_mono` (Q_n(g) nondecreasing), `QgInf_mod` (depends only on g mod 3^n).
- `BetA10b.T3b_imp`: the charged condition implies a ≡ b (mod 6) plus residue conditions on the second letters. The converse is VERIFIED only (e249).

Sources: paper/bet2prime_lean_plan.md (gap (b), A10′).

**The finite a.e. form.** `ae_finite` says: among the 3^(N−1) residues g ≡ 2 (mod 3) mod 3^N, at most 310·3^(N−1)/T have Q_n(g) > T for some n ≤ N (experiments/lean/BetAE.lean, `ae_finite`).

**Caveats** (README.md; paper/bet2prime_lean_plan.md):
- **Not in Lean:** the Haar-measure packaging (N → ∞, then T → ∞), and "sup_n Q_n < ∞ ⇒ L² density" (paper/workstream0.md, top item).
- No single Lean statement covers every θ > θ*. Each rational θ needs its own certificate (README.md).
- The minus half g ≡ 2 (mod 3) only. The average is over g mod 3^n, not pointwise. The truncated law is not renormalized (README.md).
- The constants are loose: observed averages are about 3 for n ≤ 6 at θ = 3/5 (README.md).
- That ρ(θ) crosses 1 exactly once, at θ*, is checked outside Lean by exact Sturm sequences (e250) (README.md).
- Prior-art grep for the chain: none (paper/bet2prime_lean_plan.md, "Prior-art grep").

## 3.5 Branch geometry: parity, twist, resolvent, barrier

These modules formalize the elementary core of the Poisson identity (chapter 5). All are LEAN, with replay PASSED and fresh-agent audits (paper/workstream0.md, session log 2026-12-21; LOG 2026-12-21).

| Informal statement | Main theorems | Module | Caveat |
|---|---|---|---|
| For g ≡ 2 (mod 3), branches of different letter parity are orthogonal; X_n splits into even and odd parts | `gbrg_parity_orth`, `Xg_parity_split` | BetParity.lean | finite alphabet |
| Cross term of letters a and a+2c is P(a)P(a+2c) times a twisted autocorrelation along g² | `cross_twist` | BetTwist.lean | 3 ∤ g |
| Elementary finite Poisson identity: Q_{n+1} = 3^{n+1}Σ[a ≡ b (2)]P_aP_b·C_n(lag) | `Q_twist_expansion`, `C_zero` | BetPoissonElem.lean | finite letters |
| Q_{n+1} ≤ 3((ΣP_even)² + (ΣP_odd)²)·Q_n; sharp at g ≡ −1 | `Q_succ_le` | BetGrowth.lean | LEAN; sharpness for the infinite law LEAN via `QgInf_barrier` (LOG; earlier VERIFIED, e271) |
| Twists compose and permute [0, 3^n) | `twist_comp`, `twist_iter`, `sum_twist` | BetTwistPerm.lean | 3 ∤ g |
| Pythagoras form Q_{n+1} = 3^{n+1}(‖ψ₀‖² + ‖ψ₁‖²) | `Q_pythagoras`, `psi_U` | BetPythagoras.lean | g ≡ 2 (mod 3) |
| Finite resolvent form for geometric-type letters | `Q_geom_resolvent` | BetGeomRes.lean | finite L |
| Infinite geometric law: QgInf_{n+1} = 3^{n+1}(1+θ²)‖O_∞‖² | `QgInf_geom_resolvent` | BetGeomResInf.lean | the Neumann-series reading is INFERENCE |
| Barrier: if g² ≡ 1 mod 3^{n+1}, QgInf_{n+1} = 3(1+θ²)/(1+θ)²·QgInf_n; this factor bounds every g ≡ 2 (mod 3) | `QgInf_barrier`, `QgInf_succ_le` | BetBarrier.lean | the iterate is INFERENCE, not stated |

Sources: module doc comments in experiments/lean/; paper/workstream0.md, session log 2026-12-21.

## 3.6 Plancherel, discrete log and the Poisson identity

The Poisson identity writes Q_{n+1} as a W_θ-weighted sum of squared Fourier coefficients (chapter 5).

```latex
Q_{n+1}(g) = \sum_{k \in \mathbb{Z}/3^n} W_\theta\big(e(k\ell/3^n)\big)\,|\hat\kappa(k)|^2,
\qquad W_\theta(z) = \frac{3(1-\theta)^2(1+\theta^2)}{|1-\theta^2 z|^2}.
```

| Informal statement | Main theorems | Module | Label |
|---|---|---|---|
| Per-lag Plancherel on ZMod N; transport to C_n(c) under a conjugating bijection | `autocorr_plancherel`, `C_plancherel` | BetPlancherel.lean | LEAN |
| 4 has order 3^n mod 3^{n+1}; the discrete log ι(y) = log₄(1+3y) is a bijection turning T_c into a shift | `order_four`, `exists_iota`, `C_plancherel_dlog` | BetDlog.lean | LEAN |
| Poisson identity, finite letters and infinite geometric letters; W_θ = A₂ × Poisson kernel of radius θ² | `Q_fourier`, `QgInf_poisson`, `W_eq`, `parseval_kap` | BetPoisson.lean | LEAN |

Sources: paper/workstream0.md, session log 2026-12-22 (BetPlancherel, BetDlog, BetPoisson); experiments/lean/BetPoisson.lean, `QgInf_poisson`.

**Caveats.**
- g is a natural number at a fixed level n; there is no 3-adic g (experiments/lean/BetPoisson.lean, doc comment).
- The identity is a formalization of a known paper identity. It says nothing new about Lemma D (paper/workstream0.md, BetPoisson scope).
- Prior art: El Jaouhari's `orderOf_two_ternary` implies `order_four`; our proof is independent. The rest is not in that repository (paper/workstream0.md, BetDlog).
- `C_plancherel` alone is "reindexing plus textbook Plancherel", per its fresh-agent review (paper/workstream0.md, BetPlancherel).

## 3.7 Layers

The level-(n+1) law splits into the lift of level n plus an orthogonal new layer. The increments δ_m = Q_m − Q_{m−1} live on that layer (chapter 5).

| Informal statement | Main theorems | Module | Label |
|---|---|---|---|
| Reduction mod 3^n intertwines twists; for 3 ∤ g the new layer is twist-invariant | `twist_red`, `twist_totient`, `orth_twist` | BetLayer.lean | LEAN |
| Fibre sums of the level-(n+1) law give the level-n law | `syrg_marg`, `lawInf_marg` | BetLayerInf.lean | LEAN |
| δ_{n+1} = 3^{n+1}‖h‖² and δ_{n+2} = 3^{n+2}(1+θ²)‖O h‖² | `delta_layer`, `delta_layer_succ` | BetLayerProduct.lean | LEAN |
| Layer Parseval: Σ_{3∤k}|𝓕κ_{n+1}(k)|² = Q_{n+1} − Q_n; the 3∣k part is Q_n | `layer_parseval`, `low_parseval` | BetLayerFourier.lean | LEAN |
| δ_{n+2} = Σ_{3∤k} W_θ(e(kℓ/3^{n+1}))·|𝓕κ_{n+1}(k)|²; λ_{n+1} is a W_θ-average over 3 ∤ k | `layer_poisson`, `layer_quotient` | BetLayerPoisson.lean | LEAN |

Sources: LOG 2026-12-21 (BetLayer, BetLayerInf, BetLayerProduct); LOG 2026-12-22 (BetLayerFourier, BetLayerPoisson); paper/workstream0.md, session log 2026-12-22.

**Caveats.**
- `layer_quotient` assumes δ_{n+1} ≠ 0, which is not proved (experiments/lean/BetLayerPoisson.lean, doc comment).
- The layer split is coordinate-generic; the discrete log matters only in `layer_poisson` (experiments/lean/BetLayerFourier.lean, doc comment).
- These are identities at a fixed level. They say nothing about the size of λ or about boundedness (paper/workstream0.md, scope line).

## 3.8 Exceptional points: overlap families

These results exhibit explicit 3-adic points g above θ = ½ where Q_n(g) → ∞. Chapter 7 discusses overlap roots.

| Informal statement | Main theorem | Module | θ range in Lean |
|---|---|---|---|
| ∃ z ∈ ℤ₃, z³ + z² + 3 = 0, ‖z − 2‖ < 1, and QgInf(z mod 3^n) → ∞ | `D2_exceptional` | BetOverlap.lean | (½, 501/1000] |
| ∃ z ∈ ℤ₃, z² + z + 3 = 0, ‖z − 2‖ < 1, and Q_n(z) → ∞ | `E1_exceptional` | BetOverlap.lean | (½, 101/200] |
| Same root E1, via a family of colliding blocks and three exact interval certificates | `E1_exceptional_fam`, `Qgm_overlap_fam`, `KF_gt_one` | BetOverlapFam.lean | (½, 511/1000] |
| Overlap roots of length k and total A satisfy v₃(z − 2) < k + A·log₃2 | `root_sep`, `root_sep_eq` | BetHeight.lean | n/a |

All four are LEAN, with replay PASSED. Fresh-agent verdicts: "faithful, no defect" for `D2_exceptional`, HOLDS for `E1_exceptional_fam` and `BetHeight`; `E1_exceptional` has audit e300 and a fresh-agent attack that HOLDS on all five items (overlap_locus §1b) (paper/workstream0.md, session log 2026-12-21 and 2026-12-22).

**Caveats.**
- Each is a single point and a narrow θ range. The numerical θ_c(E1) is ≈ 0.564; the family method's limit is ≈ 0.512 (paper/workstream0.md, BetOverlapFam scope).
- For D2, the range (½, 0.51512) is computer-assisted (e290), not LEAN (paper/workstream0.md, BetOverlap scope).
- They say nothing about Lemma D (paper/workstream0.md, BetOverlapFam scope).
- `BetHeight` imports `Separation.lean` (no exact overlaps for the g = 2 IFS, `offset_inj`, `separation`). Separation dates from 2026-12-18, before the replay standard (LOG 2026-12-18, "Reviewer round 3"); it was added to the roots unchanged (paper/workstream0.md, BetHeight).

## 3.9 Collision jets at the barrier h = −1

| Informal statement | Main theorems | Module | Label |
|---|---|---|---|
| Parity law: for 3^s ∣ h+1 and N ≤ min(n, s), 3^N ∣ D(h) ⟺ the first N partial-sum parities agree | `parity_law_neg_one`, `parity_val_exact`, `parity_law_shell` | BetJet.lean | LEAN |
| Shell valuation law: Taylor expansion at −1; lower bound, and exact valuation when the minimum is unique | `Dh_taylor`, `shell_lower`, `shell_exact` | BetJetShell.lean | LEAN |

Sources: paper/workstream0.md, session log 2026-12-22 (BetJet, BetJetShell); LOG 2026-12-22.

Scope: equal-length words, finite level, integer h. Unequal lengths and 3-adic or infinite words are paper only (LOG 2026-12-22, BetJet entry).

## 3.10 Coarse Theorem A_r: a Lean result below θ*

The paper's Theorem A_r (chapter 4) needs 3-adic exp/log. The coarse version replaces it with polynomial congruences in h = g⁻¹ and a formal derivative. Its charge f′ ≥ f costs about one level of depth (paper/bet2prime_Ar_lean_plan.md, "Why coarse").

| Plan step | Informal statement | Main theorems | Module | Label |
|---|---|---|---|---|
| R1 | On a coset h ≡ h₀ mod 3^c: difference quotient ≡ derivative difference; ≤ 3^k roots; constancy and no collision | `Uq_cast`, `coarse_card`, `coarse_const`, `coarse_no_collision` | BetArPoly.lean | LEAN |
| R2 | r-block split; pointwise block Cauchy–Schwarz | `Yh_full`, `Bk_le`, `XH_blocks` | BetArBlock.lean | LEAN |
| R3, R4 | Coset recursion; if ρ = 3ΣP² + 3^{c+1}w_ch < 1, the coset average of Q_m is ≤ 3^{2c}/(1−ρ) for m ≥ c | `SBQ_rec`, `lag_bounded`, `thmAr_finite` | BetArAvg.lean | LEAN |
| R6 (part) | Letter truncation of w_ch with a geometric tail | `wch_trunc`, `wch_geo_trunc` | BetArTrunc.lean | LEAN |
| R6 (kernel) | 152 `decide +kernel` table checks over ℕ, 243 states, θ = 251/500 | `K1_*`, `K2_*`, `K3_*`, `K4_*` | BetArCertK.lean | LEAN |
| R6 | Coset average of Q_m (h-law, letters < K) ≤ 3^6/δ for h₀ ∈ {2, 11, 20} | `wch_bound`, `δ_pos`, `thmAr_502` | BetArCert.lean | LEAN |
| R5, R7 | Infinite letters: for g₀ ∈ {5, 14, 23} mod 27 and m ≥ 3, the coset average of QgInf ≤ 3^6/δ; finite Markov form | `coset_sum_eq`, `thmAr_502_inf`, `ae_502` | BetArInf.lean | LEAN |

Sources: paper/bet2prime_Ar_lean_plan.md (chain table); paper/workstream0.md, session log 2026-12-22; LOG 2026-12-22.

Here δ = 4/751 − 81(Tbd/10^120 + 8(251/500)^20) = 1.7196e−3, about 32 % of 1 − A₂. The constant 3^6/δ is about 4.2e5 (LOG 2026-12-22, coarse Theorem A_4 entry).

**Caveats.**
- θ = 0.502 lies below θ* = 0.503973. But the result covers only the cosets g ≡ 5 (mod 9), a third of the minus half (LOG 2026-12-22).
- Neither g = 2 nor g = −1 is covered (LOG 2026-12-22).
- The Haar-a.e. step (monotone convergence) is not in Lean; `ae_502` is the finite cylinder form (paper/bet2prime_Ar_lean_plan.md, R7).
- The other six cosets mod 27 fail the margin under this method. That shows the method cannot certify them, not that Q is unbounded there (LOG 2026-12-22, audit e353).
- Prior-art grep: none (LOG 2026-12-22).

## 3.11 Earlier files (before 2026-12-19)

paper/ROADMAP.md labels several older files LEAN under its own legend ("machine-checked; standard axioms only, no sorry"). paper/workstream0.md calls all files written before 2026-12-19 **pre-LEAN** until replayed and audited. This chapter keeps both readings visible; see source.

| Statement (as paper/ROADMAP.md gives it) | Module, main theorem | ROADMAP label |
|---|---|---|
| Terras: same parity vector ⇔ congruent mod 2^t | Terras.lean, `pv_eq_iff` | LEAN |
| λ_k < 2 for every KL level k | KLTwo.lean, `kl_infeasible_at_two` | LEAN |
| −1 singularity d_n(−1) ≥ (3/2)^{n−1} | KLSingularity.lean, `density_singular` | LEAN |
| The isometric move is an odometer (single 3^n-cycle) | Odometer.lean, `single_cycle` | LEAN |
| Kernel-checked covering certificate | CoverCert.lean, `cover` | LEAN |
| Others: MinTree, Fibre, CutSet, Ladder, LadderCycle, NoTrap, DiagL2, ParityDegree, KSym, LadderL2, PhaseEdges* | see paper/ROADMAP.md §2, §2b, §3 | LEAN or "core LEAN" |

`PhaseEdgesQ.lean` is the exception: it was replayed and audited as part of E2 (paper/workstream0.md, E2 entry).

## 3.12 What is not in Lean

| Missing piece | Why it matters | Source |
|---|---|---|
| Haar-measure packaging (N → ∞, T → ∞) | turns the finite cylinder forms into "for Haar-a.e. g" | paper/workstream0.md, top item |
| sup_n Q_n < ∞ ⇒ L² density | the standard martingale step L0 | paper/workstream0.md; paper/bet2prime_outline.md §2 |
| A Syracuse random variable and probability space | identifies the word sum with P(Syrac ≡ x) | README.md |
| Theorem A for all θ > θ* in one statement | each θ needs a certificate | README.md |
| The paper Theorem A_r and DQ_r (exp/log form) | used by the θ = 0.501 a.e. result | LOG 2026-12-24 (e384 review) |
| The θ = 0.501 depth-9 tables | 3^18 states are far beyond `decide +kernel` | LOG 2026-12-24 (e384) |
| Lemma D | the open target | CLAUDE.md §5; chapter 7 |

The next planned Lean lemma is Lemma CE, a finite Fourier-slice identity (l2_geometry §7.8e) (paper/workstream0.md, last entry).
