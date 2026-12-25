# 8. Dimensions, tilts and other tracks

This chapter collects every research track that is not Theorem A, Lemma D, the −1 coset, the L² geometry or the real place.
Those have their own chapters (4–7 and 9).
Most tracks here came before the 2026-12-19 rule change, which made Lean the standard of truth (`paper/LOG.md`, 2026-12-19 entry).
Their labels are the ones their notes give; this chapter copies them and never upgrades them.

**Nothing in this chapter proves the Collatz conjecture.**
Several tracks concern the counting side (how many integers reach a target).
Others concern cycles or Dirichlet series.
None of them excludes a single divergent orbit or cycle.

Notation follows chapter 1.
μ_θ is the law of Y = Σ 3^i 2^{−(a₁+…+a_{i+1})} on ℤ₃, with i.i.d. letters P(a) = (1−θ)θ^{a−1}.
Two other thresholds recur besides θ = ½.
θ₁ ≈ 0.391 is where H(θ) = log 3, and θ_dyn = 1 − 1/log₂3 ≈ 0.369 (`paper/ac_tao_route.md`, notation; `paper/lq_3adic.md` §8).

**How to read the status column.**
- *active*: named as in flight in the project summary (`CLAUDE.md` §5).
- *parked*: the source or the log says parked, or there has been no work since the 2026-12-19 pivot to θ > ½. The second case is marked with an asterisk (*parked\**). It is this chapter's reading of `paper/LOG.md`, not a label from the source.
- *dead*: the source says FALSE, KILLED or dead, or the route was shown not to close.
- *closed*: a check or an audit that was finished and needs no follow-up.

## Summary table

| # | Track | Question | Best result (label as in source) | Status | Source |
|---|---|---|---|---|---|
| 8.1 | L^q spectrum | Is dim_q μ_θ = min(1, τ(q)/(q−1))? | Brackets g ≤ g∞ ≤ D_n/n: PROVED (paper); numerics VERIFIED, N ≤ 17 | parked | `lq_3adic.md` §0–§8 |
| 8.2 | Entropy dimension | Is dim μ_θ = min(1, H(θ)/log 3)? | (D) in the entropy-dimension sense: PROVED (paper), not expert-checked | parked (result stands) | `hochman_3adic.md` |
| 8.3 | Exact dimensionality | Are local dimensions constant a.e.? | μ_θ exact dimensional: PROVED (paper, not expert-checked) | parked (result stands) | `exact_dim_3adic.md` |
| 8.4 | L^q endpoint, dim₂ | When is there no L^q density? | No L^q density for q ≥ q*(θ): PROVED (paper); dim₂ lower bounds: CAP | parked | `l2_endpoint_note.md`; `lq_3adic.md` §9 |
| 8.5 | s_k → σ at θ = ½ | Do the increments of Q_k converge? | σ ≈ 0.475 ± 0.002: INFERENCE; convergence OPEN | parked (diminishing returns) | `sigma_status.md` |
| 8.6 | Why g = 2 is slow | Why does the Collatz generator converge slowest? | Self-loop of weight 3p₁² fed by the Syracuse identity: PROVED identities + VERIFIED | parked\* | `lq_3adic.md` §11; `trackDelta_discriminant.md` |
| 8.7 | KL system in the limit | Does λ_k → 2? | λ_k < 2 at every level (PROVED; listed LEAN in ROADMAP); Theorem 13 (MIN criterion): PROVED, core LEAN | parked\* | `kl_limit_theory.md`; `ROADMAP.md` |
| 8.8 | Syracuse tilt | Do least atoms of Geom(q) laws decay subexponentially? | Prop 22 tilt identity, Thm 21: PROVED; polynomial decay in data: VERIFIED | parked\* | `syracuse_tilt.md` §0–§7 |
| 8.9 | Doubling route to (MIN) | Can doubling give a polynomial floor? | DI♭ ⇒ polynomial floor: LEAN core; DI♭ itself: CONJ | parked (queue ended) | `doubling_route.md` |
| 8.10 | Backward-tree covering | How short can depth-n backward chains be? | Rate 11/5 at every depth: LEAN, two kernels; 27/13: PROVED (computer-assisted) | parked\* | `covering_note.md`; `syracuse_tilt.md` §8–§20 |
| 8.11 | GC(ρ) attacks | Can one θ-free L² lemma give a.c. for θ > θ₁? | GC(ρ) FALSE on (ρ₁, 2): PROVED; reductions B1, C6: CONFIRMED by audit | dead (as stated) | `gc_attack_A.md`–`gc_attack_D.md`; `audit_B1_C6.md` |
| 8.12 | Tao §6–7 with free constants | For which θ does Tao's a.c. proof close? | Closes only at θ = ½ as written (SOURCED ledger + INFERENCE) | dead | `ac_tao_route.md`; `LOG.md` 2026-12-22 |
| 8.13 | θ = ½, almost every g | Is f_g ∈ L^q for all q < 2, a.e. g? | Reduction PROVED (paper); collision Newton-polygon theorem PROVED (paper), parts LEAN | parked | `half_ae_lq.md` |
| 8.14 | Parity polynomials | Are parity bits structured as Boolean polynomials? | k-th parity bit has GF(2) degree exactly k: LEAN | parked\* | `parity_polynomials.md` |
| 8.15 | Descent primes | Is the "PNT for trajectories" constant real? | B(n) is not a constant: PROVED (structure) + VERIFIED | closed | `descent_primes.md` |
| 8.16 | Stepanov program | Can Stepanov-type tools count predecessors? | Theorem 19 (Weil-shaped count): PROVED + VERIFIED; hard factor is (MIN) | parked\* | `stepanov_program.md` |
| 8.17 | Cycles in ℤ[2^{1/k}] | Does the Stepanov template exclude cycles? | Prop 17 PROVED; Obs 18 (no tower) PROVED; route WOUNDED | parked (WOUNDED) | `cycles_stepanov.md` |
| 8.18 | Collatz zeta (Z-track) | What do Dirichlet series of T^k(n) know? | Z1: PROVED (paper); Z2 edge ≈ 0: INFERENCE; Z3: parked | Z1 active (Lean candidate); Z3 parked | `collatz_zeta.md` |
| 8.19 | Topos view | Can one language organise the programme? | Lemma D ⟺ S(g) for the generic g: PROVED (standard unwinding) | parked\* | `topos_view.md` |
| 8.20 | External documents | What do outside claims and code establish? | El Jaouhari repo: 390/390 leanchecker; ATG: no transfer (INFERENCE) | closed | `eljaouhari_replication_report.md`; `openai_atg_review.md` |

All file paths are under `paper/` unless stated.

---

## 8.1 The L^q spectrum (Shmerkin track)

**Question.** Is dim_q μ_θ = min(1, τ(q,θ)/(q−1)) for q > 1, with τ(q,θ) = −log₃ Σ_a p_a^q? This target is labelled CONJ (`lq_3adic.md`, head).
In |·|₃ every map contracts by exactly 1/3, so the IFS is homogeneous; only unit "rotations" differ (`lq_3adic.md`, head).

**Two exact facts (PROVED, paper, short).**
- (L) Lower bound g∞ ≥ g, hence dim_q ≤ min(1, τ/(q−1)), by superadditivity of x^q (`lq_3adic.md` §0).
- (U) Subadditivity D_{j+m} ≤ D_j + D_m, so g∞ = inf_n D_n/n exists (`lq_3adic.md` §0).
- Together they give rigorous brackets g ≤ g∞ ≤ D_n/n for every computed n (`lq_3adic.md` §0).

**Transfer of Shmerkin's theorem.** Shmerkin (Annals 2019) is SOURCED; the ingredient table maps each step to ℤ₃ (`lq_3adic.md` §1).
- Most steps transfer exactly or routinely; rotation invariance (1b) is LEAN (`lq_3adic.md` §1, row B10′).
- The one gap was Bourgain's multiscale theorem (A4). A bypass is sketched, labelled INFERENCE (`lq_3adic.md` §4).
- A flaw in that bypass was found and a repaired order written, still INFERENCE, sketch (`lq_3adic.md` §5).

**Numerics (VERIFIED, exact law, N ≤ 17).**
- Above q*, d_17 − g is positive and decreasing for every case tested (`lq_3adic.md` §2a).
- At θ = ½, q = 2, the normalized L² mass grows linearly, increments ≈ 0.47 (`lq_3adic.md` §2a).
- The overlap control (digits {0,1,3}) matches an independent transfer-matrix rate to 5 digits (`lq_3adic.md` §3).
- Near θ₁ the numerics are pre-asymptotic: N = 17 is far below the crossover scale n* (`lq_3adic.md` §8, INFERENCE).
- So "θ = 0.42 unresolved" is a limit on falsifiability, not evidence either way (`lq_3adic.md` §8).
- The q < 1 side and the multifractal spectrum show no disagreement (`lq_3adic.md` §7, §10).

**Status.** The track stalls at two gaps: A4, and the spectral radius of the relation-state operator at q = 2, g = 2 (`LOG.md`, 2026-12-22 "R7 follow-up", INFERENCE).
The later items 43–194 of the same file concern the θ = ½ L² increments; see 8.5.

## 8.2 Entropy dimension by a 3-adic Hochman argument

**Question.** Is dim μ_θ = min(1, H(θ)/log 3), in the entropy-dimension sense? (`hochman_3adic.md`, title and notation).

**Results.**
- Step 1a (separation, no exact overlaps) and 1b (rotation invariance of every Σφ(ν_n)) are LEAN (`hochman_3adic.md` Step 1).
- Lindenstrauss–Meiri–Peres provide no quantitative inverse theorem, so one was written (`hochman_3adic.md` Step 2, SOURCED).
- Claim 2′, the 3-adic inverse theorem, is PROVED (paper; written out, not independently checked) (`hochman_3adic.md` Step 2′).
- Truncation of the infinite alphabet is PROVED (paper) (`hochman_3adic.md` Step 3).
- Conclusion: (D) in the entropy-dimension sense is PROVED (paper), not checked by a human expert (`hochman_3adic.md`, checkpoint).

**Caveats stated in the source.**
- It was written by an AI-assisted process; no expert has seen it (`hochman_3adic.md`, status and caveats).
- B2's constant η is non-effective, so there are no rates (`hochman_3adic.md`, checkpoint).
- It says nothing about absolute continuity (`hochman_3adic.md`, status and caveats).

**Status.** Parked with the result standing. The suggested next formalization was B1, the finite-group equality case (`hochman_3adic.md`, checkpoint).

## 8.3 Exact dimensionality

**Question.** Is μ_θ exact dimensional, so that Hausdorff, packing and entropy dimension agree? (`exact_dim_3adic.md`).

**Result.** For every θ, −log μ(B_n(πω))/n converges a.s. to h_π = H(θ) − H_P(ξ₁ | π⁻¹𝔅). Label: PROVED (paper, short, self-checked, not expert-checked) (`exact_dim_3adic.md`, status).
- In ℤ₃ the balls are nested partitions, so Feng–Hu's argument becomes a plain martingale argument (`exact_dim_3adic.md`, "Why this is easier").
- With (D) of 8.2 this gives dim μ_θ = min(1, H(θ)/log 3) in every sense (`exact_dim_3adic.md`, theorem).
- Given (D), the coding map is P-a.e. injective for θ ≤ θ₁: PROVED (paper, given (D)) (`exact_dim_3adic.md`, corollaries).
- A fresh-agent audit found no fatal issue; four fixes were applied (`exact_dim_3adic.md`, audit).
- Numerics on information fluctuations agree with the CLT prediction below θ₁ (VERIFIED, mod 3^17) (`exact_dim_3adic.md`, numerics).

**Status.** Parked with the result standing.

## 8.4 The L^q endpoint theorem and dim₂ certificates

**Question.** For which q can μ_θ have an L^q density? (`l2_endpoint_note.md` §0).

**Endpoint theorem (PROVED; fresh-agent audit: correct).** If q > 1 and A_q := 3^{q−1}Σp_a^q ≥ 1, there is no L^q density (`l2_endpoint_note.md` §3).
- The proof uses that all odd letters map ℤ₃ onto one ball 2 + 3ℤ₃, so their images must be disjoint (`l2_endpoint_note.md` §3).
- At θ = ½, A₂ = 1, so μ_{1/2} has no L² density (`l2_endpoint_note.md` §3; `lq_3adic.md` §9.5).
- With Tao's Prop 1.14 (SOURCED), the density of μ_{1/2} lies in L¹ but not L² (`l2_endpoint_note.md` §3, corollary).
- The Lean form for g = 2, θ = ½ is Q_n → ∞ (`EHead`, `ELink`); see chapter 3 (`CLAUDE.md` §5).
- Pratiher's arXiv:1608.03600 states the θ = ½ recursion and conjectures no L² density; it does not prove it (`lq_3adic.md` §14, item 53, SOURCED).

**Pair-operator certificates.** If a cell-constant h > 0 satisfies 𝓛h ≤ ρh, then dim₂ μ_θ ≥ 1 − log ρ/log 3 (`l2_endpoint_note.md` §4).
- Exact-rational CAP: dim₂ μ_{4/5} ≥ 0.999827963 and dim₂ μ_{3/5} ≥ 0.981611562 at depth j = 3 (`lq_3adic.md` §9.4c).
- Directed-rounding CAP: dim₂ μ_{4/5} ≥ 0.99998141 and dim₂ μ_{9/10} ≥ 0.99999995 (`lq_3adic.md` §9.4e).
- At θ = ½, directed rounding gives dim₂ ≥ 0.935518511 (CAP, item 55) (`lq_3adic.md` §14, item 55).
- These certificates can never prove an L² density, since ρ_j ≥ 1 for every j (`l2_endpoint_note.md` §4, limits).
- The method adapts a Kleptsyn–Pollicott–Vytnova operator from ℝ and should cite it (`lq_3adic.md` §14, SOURCED).
- CONJ (5 values of θ): ρ_j − 1 ≍ A₂^{2j} for θ > ½; a θ = 0.9 factor partly misses it (`lq_3adic.md` §9.4b, §9.4e).

**Open, as listed by the note.** L² density for θ > ½; dim₂ = 1 for θ > ½; any L^q density on (θ₁, ½) (`l2_endpoint_note.md` §6).
The first of these is now the Lemma D programme of chapters 4–7.

## 8.5 The increments s_k at θ = ½ (σ side branch)

**Question.** At θ = ½, do the increments s_k = Q_k − Q_{k−1} converge to a limit σ? This is Pratiher's Conj 5.7 (`sigma_status.md`, objects).

**What is proved** (`sigma_status.md`, "What is proved").
- c_k → ∞: PROVED, unconditional.
- c_k ≥ ck − C: PROVED given Tao's Prop 1.14 (SOURCED), via the T38 dichotomy.
- γ = lim c_k^{1/k} ≤ 1.0734097: CAP, directed rounding.
- The overlap/ladder formula for s_n: PROVED, with LEAN arithmetic (`EvenLetter.lean`, `LadderL2.lean`, `TwoBranch.lean`).
- s_k → σ itself: OPEN.

**Data (VERIFIED).** c_k for k ≤ 16 matches Pratiher's table to all printed digits (`sigma_status.md`, data).
New values reach s₁₉ = 0.4725926 (`sigma_status.md`, data).
Pre-registered tests at s₁₈ and s₁₉ rejected the log-growth model (`sigma_status.md`, pre-registered tests).
An error bar of ±0.0002 was FALSIFIED and corrected to ±0.002 (`sigma_status.md`, item 88).

**Best statement.** σ ≈ 0.475 ± 0.002 and c_k ≈ σk + 1.07 ± 0.04, labelled INFERENCE (`sigma_status.md`, best current statement).

**Mechanism (INFERENCE, data VERIFIED).** About 98% of the slow drift sits in one pair state, the dilation 2Z+1 (`sigma_status.md`, mechanism).
That state is a self-loop of weight 3/4 fed by a slowly decaying inflow (`sigma_status.md`, mechanism).

**Hypotheses tried.** The all-j ladder comparison is FALSE at θ = ½: K₆(T₁₂₀) > Q₁ exactly (`sigma_status.md`, addendum, item 103).
The relaxed form H_δ is a CONJECTURE consistent with δ ≈ 0.12–0.15 (`sigma_status.md`, consolidation item 126).
H_δ ⇒ sup s ≤ 0.688 + 2δ/3 is PROVED, LEAN `wsum_add_const` (`sigma_status.md`, logic map).
The H_Ψ ⇒ bounded induction is LEAN in `PsiBound.lean`; H_Ψ itself is a CONJECTURE (`lq_3adic.md`, item 154).

**Status.** The ROADMAP calls this side branch at "diminishing returns" (`ROADMAP.md` §5, side-branch status).
Even a proof would bound only the upper tail at θ = ½; it would not advance (MIN) (`ROADMAP.md` §5).

## 8.6 Why the Collatz generator g = 2 is slow

**Question.** Varying the unit g in φ_a(y) = g^{−a}(3y+1), why does g = 2 converge slowest? (`lq_3adic.md` §11).

**Results.**
- Universality: every tested generator converges toward the same L^q rate (VERIFIED, N = 14) (`lq_3adic.md` §11).
- g = 2 is uniquely slow; three simple explanations were FALSIFIED (`lq_3adic.md` §11, reading).
- Mechanism (PROVED identities): φ₁(2x+1) = 2φ₁(x)+1 gives a self-loop of the pair operator with weight 3p₁² (`lq_3adic.md` §11.4).
- The Syracuse identity φ_{a+2}(4y+1) = φ_a(y) feeds that loop, so R_m ≥ c(3p₁²)^m for g = 2 (PROVED) (`lq_3adic.md` §11.4).
- The loop exists for g = 5 too; only the short feeding path is Collatz-specific (VERIFIED, e107, e108) (`lq_3adic.md` §11.4).

**Track Δ: roots of collision polynomials (e228).**
- Minus-half roots spread by a 2-adic parity law, plus an atom at −1 (VERIFIED) (`trackDelta_discriminant.md` §2).
- At θ = ½ and 0.6, g = 2 is a typical point for collision mass; at θ = 0.3 it is anomalous and growing (`trackDelta_discriminant.md` §3).
- Exact eventually periodic coincidences explain 78–99% of that excess at k ≤ 7, not all (`trackDelta_discriminant.md` §3, INFERENCE).
- In the plane (g, t), the point (2,3) lies on 15 distinct overlap curves at the cutoff used (VERIFIED) (`trackDelta_discriminant.md` §5–§6).
- Only the line g = t − 1 carries the θ = 0.3 excess (VERIFIED at this cutoff) (`trackDelta_discriminant.md` §6).

**Status.** Parked\*. The overlap-root work it led to is in chapter 7.

## 8.7 The Krasikov–Lagarias system in the limit

**Question.** Does the largest feasible λ_k of the KL system tend to 2? That would give π_a(x) ≥ x^{1−ε} (target G) (`ROADMAP.md` §0).

**Results** (labels from `kl_limit_theory.md`; ROADMAP status in brackets).
- Mass identity: feasibility forces g(λ) ≥ 1, with g(2) = 1: PROVED (`kl_limit_theory.md` Prop 2).
- Theorem 3: λ_k < 2 at every level: PROVED [LEAN, `KLTwo.lean`] (`kl_limit_theory.md` Thm 3; `ROADMAP.md` T3).
- −1 singularity d_n(−1) ≥ (3/2)^{n−1}: PROVED [LEAN, `KLSingularity.lean`] (`kl_limit_theory.md` Prop 5).
- Energy identity; λ = 2 is the L²-critical point: PROVED (identity) + VERIFIED (`kl_limit_theory.md` Prop 6).
- Conditional L² below λ_sym = 1.9392, given hypothesis (H): PROVED given (H) [COND] (`kl_limit_theory.md` Thm 9).
- Theorem 13: KL-conj is governed only by the thinnest backward tree: PROVED (paper) + VERIFIED; abstract core in Lean (`kl_limit_theory.md` Thm 13).

**The reorientation.** Theorem 13 shows that the −1 spike, L² and (H) concern the upper tail, a side branch (`kl_limit_theory.md`, "What this changes").
The needed statement is (MIN): no 3-adic root has an exponentially thin backward tree (CONJ) (`ROADMAP.md` §1, §3).
CONJ A (density bounded below) went from "probably FALSE" back to UNDECIDED (`kl_limit_theory.md`, status of CONJ A).
A sharpened target (EQ) asks for a quenched form of Tao's annealed equidistribution (`kl_limit_theory.md`, sharpened target).

**What failed.** Soft two-scale arguments, Hölder recursions for negative moments, and any fixed-depth argument (`kl_limit_theory.md`, "What failed today").
A linear toy model with the same self-similarity fails (MIN), so a proof must use ×2 against +1 (VERIFIED, Exp 31) (`ROADMAP.md` §5).

**Status.** Parked\*: the (MIN) queue ended at the 2026-12-19 rule change (`doubling_route.md` §13; `LOG.md` 2026-12-19).

## 8.8 The Syracuse tilt: Geom(q) laws and thin atoms

**Question.** The KL weights are Tao's Syracuse law with Geom(½) replaced by Geom(q), q = 1/λ. Do its least atoms decay subexponentially? (`syracuse_tilt.md`, summary).

**Results.**
- Lemma 20: depth-n predecessors of y are the words in one fibre mod 3^n: PROVED; integer form LEAN (`Fibre.lean`) (`syracuse_tilt.md` §1).
- Prop 22 (exact dictionary and tilt form): PROVED, two lines (`syracuse_tilt.md` §2).
- Prop 23: least atoms are supermultiplicative: PROVED; abstract form LEAN (`MinTree.supermul`) (`syracuse_tilt.md` §2).
- Theorem 21 (tree argument): PROVED; cut-set core LEAN (`CutSet.lean`) (`syracuse_tilt.md` §3).
- Cor 21′: if δ_q < log G(1/q) for every q ∈ (½, 1), then π_a(X) ≥ X^{1−ε}: PROVED from Thm 21 (`syracuse_tilt.md` §3).

**Data (VERIFIED, float, n ≤ 15).** Least atoms decay polynomially at every λ tested, never exponentially (`syracuse_tilt.md` §4).
At λ = 2 the local exponent is about n^{−0.70}; at λ = 1.6 about n^{−0.18} (`syracuse_tilt.md` §4).
Thin atoms of Tao's law are made of long words (Obs 24) (`syracuse_tilt.md`, summary).

**Literature (SOURCED, unrefereed).** El Jaouhari claims a uniform floor 3^n min ν_{1/2,n} ↓ ℓ > 0 (`syracuse_tilt.md` §6).
Our data allow this only if ℓ ≤ 0.04411 (`syracuse_tilt.md` §4).
Positive-density claims attributed to Mazur were read at statement level only: UNVERIFIED for us (`syracuse_tilt.md` §15).

**Status.** Parked\*. The open bottleneck is δ_q = 0 for q ∈ (½, 1) (`syracuse_tilt.md` §7).

## 8.9 The doubling route to (MIN)

**Question.** Can a doubling inequality m_{2k} ≥ R_k m_k for least atoms give a polynomial floor? (`doubling_route.md` §1–§2).

**Results.**
- (S1) affine-average representation of f_{2k}: PROVED; VERIFIED to 8.4e−7 (`doubling_route.md` §2).
- (S2) doubling ⇒ polynomial floor: LEAN `Doubling.lean` (`doubling_route.md` §2).
- Shift-Harnack lemma and Corollary U: PROVED; LEAN core `ShiftHarnack.lean` (`doubling_route.md` §8, §11).
- Thin-parent reduction m_{2k} ≥ min(R♭_k(θ), θu(q))·m_k: PROVED; LEAN `ThinParent.lean` with hand-translated hypotheses (GAP noted) (`doubling_route.md` §11).
- So the spike at −1, where R_k is attained, is harmless for (MIN) (`doubling_route.md` §11).

**Open.** DI♭(q), a uniform lower bound on the thin-parent ratio, is the target (`doubling_route.md` §11).
Data favour it at every q tested, k ≤ 8 (INFERENCE) (`doubling_route.md` §12).
The last recorded missing lemma is CONJ HMD (high-moment decorrelation), status DRAFT/CONJ (`doubling_route.md` §13).

**Dead ends recorded.** L² to L^∞ loses 3^k; the heaviest-word bound is only supermultiplicativity; the window-shift inequality never beats the chain rule (`doubling_route.md` §5, §9).

**Status.** Parked: "The item queue ends here (rule change, 2026-12-19)" (`doubling_route.md` §13).

## 8.10 Fixed-depth covering of the backward tree

**Question.** Does every x with 3 ∤ x have, at every depth n, a backward Syracuse chain with few halvings? (`covering_note.md` §0).

**Results** (`covering_note.md` §0 summary table).
- A: rate (11/5)n + 21 at every depth: LEAN, kernel-checked end to end, re-checked by a second kernel (nanoda).
- B: rate 27/13 = 2.0769: PROVED, computer-assisted.
- C: memory monotonicity v_{m+1} ≤ v_m: LEAN.
- D: no rate below η* = 1.64179 (counting): PROVED (standard).
- F: v_m ≈ η* + 1.743/√m at p = 3: INFERENCE; it fails at 5x+1.
- G: the true worst-case rate is η* (CONJ M): SPECULATION.

**Prior work (SOURCED).** Applegate–Lagarias 2003 already give rate 29/14 = 2.0714 (`covering_note.md`, prior work).
So the rate is known and beaten; what is new is the game formulation, exact game values and the formal check (`covering_note.md`, prior work).

**History.** An earlier CONJ T (max Lmin_n = 2n + O(1)) was retracted the same day as UNDECIDED and doubtful (`syracuse_tilt.md` §8).
The reason: integer orbits such as 27 show the n ≤ 14 plateau is a small-n effect (`syracuse_tilt.md` §8).

**Scope.** These are reachability bounds: one small ancestor per depth, not many (`covering_note.md`, scope notes).
They do not address thinness, which is (MIN) (`covering_note.md`, scope notes).
A rate below 2 is needed for Wirsching's (⋆3); brute force would need m ≈ 24 (`covering_note.md` §6).

**Status.** Parked\*. Open problems are listed sharply in `covering_note.md` §7.

## 8.11 The four attacks on GC(ρ) (Bet 1)

**Question.** Bet 1 aimed at μ_θ ≪ Haar ⟺ θ > θ₁, through one θ-free L² lemma GC(ρ) on uniform compositions (`bet1_outline.md` §3; `LOG.md` 2026-12-19).
Four parallel attacks ran on 2026-12-19 (`LOG.md` 2026-12-19).

**Attack A (pair-transfer operator).**
- GC(ρ) as stated is FALSE for every ρ ∈ (ρ₁, 2), i.e. θ ∈ (θ₁, ½): PROVED (`gc_attack_A.md`, verdict 1).
- The obstruction is the identical-prefix sector, colliding at rate A₂ > 1 (`gc_attack_A.md`, verdict 1).
- A prefix-likelihood gate repairs the diagonal: PROVED (`gc_attack_A.md`, verdict 2).
- The off-diagonal wall: for θ > ½ in the iid model, bounded dilation correlations ⟺ L² density: PROVED equivalence (`gc_attack_A.md` §4.2).

**Attack B (entropy / inverse theorem).**
- Shannon-entropy statements cannot control the collision count F at all: PROVED (trivial) (`gc_attack_B.md` §1).
- Theorem B1: exponential Fourier decay (E1) plus a Shannon-deficit rate (H*) ⇒ μ_θ ≪ m: PROVED as a reduction (`gc_attack_B.md` §3).
- E1 is numerically clear but unproved; its rate is CONJ (INFERENCE, j ≤ 400) (`gc_attack_B.md` §2, §6).

**Attack C (real-line transfers).**
- The Shmerkin–Solomyak L^p lemma transfers: PROVED; GC_p is FALSE for p > q*(θ_ρ) (`gc_attack_C.md`, verdict 1).
- μ_θ ≪ Haar ⟺ sup_n KL(μ_θ mod 3^n ‖ Haar) < ∞ (Theorem C6): PROVED (`gc_attack_C.md`, verdict 2).
- The Varjú / Breuillard–Varjú engine and Shmerkin–Solomyak in full both hit a WALL (`gc_attack_C.md`, verdict 3–4).

**Attack D (contour / complex tilt).**
- GC(ρ) FALSE on (ρ₁, 2), with a closed-form lower bound: PROVED (`gc_attack_D.md`, verdict 1).
- Complex phases buy at most a polynomial factor: PROVED (`gc_attack_D.md`, verdict 2).
- The wall for ρ ≥ 2 is W_D, a polynomial bound on the irreducible head collision (`gc_attack_D.md`, verdict 3).

**Audit.** A referee-style fresh audit CONFIRMED B1 and C6 as reductions; no step was WRONG (`audit_B1_C6.md`, verdict table).
It found a GAP (attribution): the Kittle–Kogler theorem is for finitely many similarities of ℝ^d, not our IFS (`audit_B1_C6.md` §2.1).
C's own proof does not need that citation (`audit_B1_C6.md`, verdict table).
It also called "Part II ⟺ Σd_j < ∞" true but a restatement (`audit_B1_C6.md`, verdict table).

**Status.** Dead as stated. The programme then pivoted to θ > ½ (Bet 1′), where W_D became the named gap (`LOG.md` 2026-12-19, "Orders (5)"; chapter 7).

## 8.12 Tao's §6–7 with free constants, and real-line a.c. engines

**Question.** For which θ does Tao's proof of absolute continuity (Prop 1.14) go through after retuning constants? (`ac_tao_route.md`, title).

**Verdict.** As written, it closes only at θ = ½ exactly (`ac_tao_route.md`, verdict).
- The obstruction is the closing collision count at the end of §6: the deficit is 3^{n(1−h₂(θ))}, zero only at ½ (`ac_tao_route.md`, obstruction).
- Every other step needs only θ > θ_dyn after retuning (`ac_tao_route.md`, ledger summary).
- This corrects an earlier claim that §6 needs only θ > θ₁ (`ac_tao_route.md`, verdict).

**Repairs considered.** (R-a) exponential Fourier decay; (R-b) collision bounds beyond injectivity. Neither is proved (`ac_tao_route.md`, net status).
Numerics show no support for exponential decay near ½; decay looks exponential only for θ ≳ 0.8 (`ac_tao_route.md`, e92 numerics, INFERENCE).

**Kittle "detail" method.** Three ingredients are GAPs in ℤ₃, including an infinite splitting rate M (`ac_tao_route.md`, Kittle section).
Verdict: not a route to a.c. as it stands (INFERENCE) (`ac_tao_route.md`, Kittle verdict).

**Track V (Varjú / Kittle–Kogler at g = 2).** KILLED at scoping on 2026-12-22 (`LOG.md`, 2026-12-22 "R7(b)").
- Wrong conclusion class: these methods give a.c. or L^p for some p > 1, which holds where L² fails (`LOG.md`, same entry).
- The threshold condition fails because the splitting rate is infinite (INFERENCE) (`LOG.md`, same entry).

**Status.** Dead as a route to the L² questions of this project.

## 8.13 θ = ½ for almost every g: L^q density below 2

**Question (CONJ).** At θ = ½, for Haar-a.e. g ≡ 2 mod 3, is f_g ∈ L^q for every q < 2? (`half_ae_lq.md`, head).
At g = 2 alone this is El Jaouhari's claim, with Lean (SOURCED) (`half_ae_lq.md`, head).

**Results.**
- Numerics: shell-averaged L² mass grows linearly with slope ≈ 0.47 (VERIFIED, 400 lenses, N = 11) (`half_ae_lq.md` §1).
- The overlap roots E1 and D2 have exponential L² growth at θ = ½, so "a.e." is the right form (VERIFIED) (`half_ae_lq.md` §1).
- Reduction: polynomial averaged L² growth (I) plus averaged L¹ mixing beating 1/n (II) gives the target: PROVED (paper) (`half_ae_lq.md` §2).
- Input (I) reduces to CONJ C½ via `BetArAvg.SBQ_rec` (LEAN) (`half_ae_lq.md` §3).
- Input (II) has no known tool for non-integer 3-adic g; Tao's §6–7 is archimedean (SOURCED + INFERENCE) (`half_ae_lq.md` §4).

**Collision Newton-polygon theorem.** PROVED (paper, modulo SOURCED classical tools); VERIFIED (`half_ae_lq.md` §7).
- Claim 1 (parity law) is LEAN as `BetJet` for equal-length words at finite level (`half_ae_lq.md` §7).
- Claim 2 (shell valuation law) is LEAN as `BetJetShell` (`half_ae_lq.md` §7).
- Mod 3, every collision lens is indistinguishable from the barrier g = −1 (PROVED, one line) (`half_ae_lq.md` §6).
- It does not by itself prove Lemma D or CONJ C½ (`half_ae_lq.md` §7).

**The ⅓ decay of the charge.** A mechanism was found but not proved; two fresh reviews issued CORRECTIONS (`half_ae_lq.md` §8.6, §8.8).
"C½ ⟺ sup J ≤ Cγ^r (γ < 3)" turned out to be C½ restated, not a reduction (`half_ae_lq.md` §8.8).

**Status.** Parked: "time-boxed attempt parked" (`half_ae_lq.md` §8.7).

## 8.14 Parity bits as Boolean polynomials

**Question.** Viewed as GF(2) polynomials in the bits of n, are the parity bits p_k(n) structured? (`parity_polynomials.md` §1).

**Results.**
- The k-th parity bit has GF(2) degree exactly k (w_k odd for k ≥ 2): LEAN, `ParityDegree.w_odd` (`parity_polynomials.md` §2).
- This "Theorem A" of the note is unrelated to the programme's Theorem A of chapter 4.
- An exact frequency recursion (Prop B): PROVED; VERIFIED to 1.7e−14 (`parity_polynomials.md` §3).
- 3-adic frequencies show square-root cancellation (VERIFIED, K ≤ 22) (`parity_polynomials.md` §3).
- CONJ C: the bias β_K = Σ(−1)^{T^K r} is positive and ≍ 2^{K/2}; VERIFIED positive for 2 ≤ K ≤ 27 (`parity_polynomials.md` §4).
- The recursion for β_K is LEAN (`ParityDegree.β_succ`) (`parity_polynomials.md` §4).

**Assessment.** Algebraically f_k looks random: full degree, about 2^{k−1} monomials (INFERENCE) (`parity_polynomials.md` §5).
The non-random structure is archimedean, as in Tao's variable (INFERENCE) (`parity_polynomials.md` §5).
Fourier peaks decay only polynomially; they are end-of-orbit effects (`parity_polynomials.md` §6).

**Status.** Parked\*. The peak decay rate is OPEN (`ROADMAP.md` §2b).

## 8.15 Descent primes: a "prime number theorem" for trajectories

**Question.** An external note claimed S(n) ≈ B·ρ^n/n^{3/2} for the count of long stopping times, with B ≈ 10.4 (`descent_primes.md`, origin).

**Results.**
- All tabulated values reproduce (VERIFIED, exact counts, n ≤ 1200) (`descent_primes.md` §1).
- The rate ρ and the n^{−3/2} factor are classical: Terras–Everett and fluctuation theory (SOURCED from memory) (`descent_primes.md` §2).
- Correction: B is not a constant. The walk is lattice, so B(n) carries a periodic factor Φ({n log₃2}) (PROVED structure + VERIFIED) (`descent_primes.md` §3).
- The relevant saddle points all lie on one vertical line (PROVED, elementary) (`descent_primes.md` §4).
- Lengths carrying descent primes form a Beatty sequence (PROVED, one line) (`descent_primes.md` §5).

**Relevance.** This is the forward almost-all side; it says nothing about (MIN) (`descent_primes.md` §6, INFERENCE).
One lesson: finite-n fluctuations in 2-versus-3 counts may be deterministic functions of {n log₃2} (`descent_primes.md` §6).

**Status.** Closed.

## 8.16 The Stepanov program

**Question.** Can Collatz objects be seen so that Stepanov-type point-count tools apply? (`stepanov_program.md`, request).

**Results.**
- A dictionary of function-field notions and Collatz objects, each row with a status (`stepanov_program.md` §1).
- Lemma 19a (fibre lemma): LEAN, `Fibre.lean` (`stepanov_program.md` §2).
- Theorem 19: N_{L,k}(x), the count of depth-L predecessors with k odd steps, is a Weil-shaped count: PROVED + VERIFIED (`stepanov_program.md` §2).
- Observation 20: no fixed-step min-contraction proves inf σ_κ > 0: PROVED (`stepanov_program.md` §5).

**Main conclusion (INFERENCE).** The count splits into an error term E and a local density σ_κ (`stepanov_program.md` §4).
E looks tame and is where Stepanov-type tools could aim (`stepanov_program.md` §4).
σ_κ is a self-similar 3-adic measure; its positivity at every scale is (MIN) again (`stepanov_program.md` §4).
So pointing Stepanov at Collatz counts attacks the easy half (`stepanov_program.md` §4).

**Exponent frontier.** Under the worst case consistent with data, Theorem 19 with loss gives at most γ = 0.884 (`stepanov_program.md` §6, VERIFIED + INFERENCE).

**Status.** Parked\*. It confirmed (MIN) as the bottleneck from an independent direction (`ROADMAP.md` §1).

## 8.17 Cycles as divisibility in ℤ[2^{1/k}]

**Question.** Can cycles be treated as Stepanov treats curves over finite fields? The prompt was an external dictionary document (`cycles_stepanov.md`, origin).

**Results.**
- A reported coset bias (χ²/dof = 20.5) is explained by rotation orbits; over orbits it is 1.02 (VERIFIED, Exp 33) (`cycles_stepanov.md` §2).
- Prop 17: a cycle is the statement that β − 3 divides P_v(β) in ℤ[2^{1/k}]; the cofactor is the orbit: PROVED + VERIFIED (`cycles_stepanov.md` §3).
- Obs 18: repeating a cycle gives no multiplicity tower: PROVED (`cycles_stepanov.md` §4).
- Lemma 26 (probably folklore): for p | D, the vanishing words form rotation orbits, so k | N_p: PROVED (`cycles_stepanov.md`, addendum).
- Modulo primes of D, parity words carry no detectable structure beyond orbits and repeats (VERIFIED, Exp 44; INFERENCE) (`cycles_stepanov.md`, addendum).

**Assessment.** Applied honestly, the template lands on Baker's method, the tool behind known cycle exclusions (INFERENCE) (`cycles_stepanov.md` §5).
Local obstructions give certificates for single shapes, not an asymptotic theorem (`cycles_stepanov.md`, addendum).

**Status.** WOUNDED as a proof route; no new source of multiplicity is in hand (`cycles_stepanov.md` §5).

## 8.18 The Collatz zeta function (Z-track)

**Question.** What do the Dirichlet series Z_k(s) = Σ_n T^k(n)^{−s} know? (`collatz_zeta.md`, head).

**Z1 (PROVED paper; VERIFIED exact, e318; not LEAN).** Z_k(0) = −½(4/3)^k (`collatz_zeta.md` §1).
- The proof uses the shift law, Hurwitz zeta, and a last-step recursion (`collatz_zeta.md` §1).
- The source calls it an elementary identity, not a deep one (`collatz_zeta.md` §1, reading).
- No prior statement was found in the sources searched (`collatz_zeta.md` §2).
- It is listed as a Lean candidate (`CLAUDE.md` §5).

**Z2 (VERIFIED numerics, INFERENCE reading).** The numerical edge of convergence of D(s) sits at σ₀ ≈ 0, between −0.05 and +0.1 (`collatz_zeta.md` §3, CORRECTION).
- This is inconsistent with the predicted −0.16 and −0.25 (`collatz_zeta.md` §3).
- It is read off about 8 noisy levels, k ≤ 17, and needs a fresh review before use (`collatz_zeta.md` §3, caveats).

**Z3 (two-variable series).** Under the b(s)^k normalization there is no positive-width strip for any s ≠ 0 (`collatz_zeta.md` §4).
- A fresh review issued four CORRECTIONS, including withdrawing the D(s) rate heuristic (`collatz_zeta.md` §4, review).
- An unnormalized strip appears only conditionally on every n reaching the 1–2 cycle, i.e. on the Collatz conjecture itself (`collatz_zeta.md` §4, review).
- That limit is trivial given the assumption, and must not be read as evidence (`collatz_zeta.md` §4, review).
- Recommendation: park Z3 (`collatz_zeta.md` §4, review; `LOG.md` 2026-12-21).

**Status.** Z1 active as a Lean candidate; Z2 awaits review; Z3 parked.

## 8.19 The topos view

**Question.** Can one language say what all the pieces are about? It is a dictionary, not a result (`topos_view.md`, purpose).

**Content.**
- The threshold θ = ½ is an information balance: one digit (log 3) against one letter's collision entropy (`topos_view.md` §2, known).
- In sheaves on the Haar measure algebra, Lemma D ⟺ S(g) holds for the generic g: PROVED, a standard unwinding (`topos_view.md` §3).
- Methods needing uniformity in g live in the spatial topos, where the sentence is false (`topos_view.md` §3, reading).
- The specialization at −1 is a constant object: PROVED paper; VERIFIED; fresh agent HOLDS (`topos_view.md` §6.1).
- CONJ Pole_θ was stated, then put in doubt; it is false at θ = 0.6 (INFERENCE from VERIFIED data to j = 40) (`topos_view.md` §6.3–§6.4).

**What it buys.** A sorting rule for methods, and two isolated open inputs (`topos_view.md` §5).
It does not bound any collision sum; near-tied pairs (W_D) remain the content (`topos_view.md` §5).

**Status.** Parked\*. The −1 material is in chapter 6.

## 8.20 External documents, audits and other AI systems' work

**El Jaouhari's Lean repository (closed).** It claims a uniform least-atom floor, mutual absolute continuity on units, and a predecessor count ≥ x^{1−ε} (`eljaouhari_replication_report.md`, claims).
- The repository was built under a memory cap and scanned before building (`eljaouhari_replication_report.md`, steps 1–2).
- `#print axioms` shows only the three standard axioms for the main theorems (`eljaouhari_replication_report.md`, step 3).
- `syracuseLaw` agrees exactly with Tao's formula for n ≤ 4 (`eljaouhari_replication_report.md`, step 5).
- The mixing input is derived inside the repository from Tao's Prop 1.17, not assumed (`eljaouhari_replication_report.md`, step 6).
- `leanchecker` passed 390/390 modules (`eljaouhari_replication_report.md`, step 7).
- Not done: a second kernel and a referee reading. "A machine-checked proof is not a refereed one" (`eljaouhari_replication_report.md`, head and "Not done").

**OpenAI's December 2026 manuscripts (closed).** These are unrefereed, AI-generated preprints; the claims are SOURCED as claims only (`openai_atg_review.md`, status).
- They claim Schanuel, effective abc, ERH and more; Lean coverage is partial (`openai_atg_review.md` §1).
- The load-bearing step of "arithmetic tensor geometry" is a long induction, not in Lean (`openai_atg_review.md` §2).
- Transfer to Lemma D: none found (INFERENCE) (`openai_atg_review.md` §4).
- Small-height rational approximation of ℓ is invisible to Q_n (INFERENCE, e374) (`openai_atg_review.md`, addendum 1).
- Encoding the cycle equation or ‖(3/2)^n‖ into ATG: no direct encoding, five obstructions (INFERENCE) (`openai_atg_review.md`, addendum 2).
- Even granting effective abc, cycles gain nothing: Baker–Wüstholz is already stronger (`openai_atg_review.md`, addendum 2).

**Other literature met along the way.**
- Pratiher, arXiv:1608.03600: c_k = our Q_k at θ = ½; recursion is prior art at ½ (SOURCED; VERIFIED cross-checks) (`lq_3adic.md` §14).
- Applegate–Lagarias 2003: covering rate 29/14 (SOURCED) (`covering_note.md`, prior work).
- Mazur's positive-density formalizations: statement-level CLEAN, proof UNVERIFIED by us (`syracuse_tilt.md` §15, §18).

---

## What these tracks taught the main programme

- (MIN), not L², governs the KL exponent; the −1 spike is an upper-tail matter (`kl_limit_theory.md`, Thm 13; `ROADMAP.md` §1).
- Three independent framings (KL, Stepanov, Syracuse tilt) reduce to the same lower-tail statement (`ROADMAP.md` §1).
- Entropy methods see dimension and a.c., but not the L² threshold at ½ (`LOG.md` 2026-12-22 "R7(b)"; `gc_attack_B.md` §1).
- θ = ½ is critical for collisions (A₂ = 1), which motivated the pivot to θ > ½ (`l2_endpoint_note.md` §3; `LOG.md` 2026-12-19).
- Finite-n numerics in this area are often pre-asymptotic; several conjectures were retracted for that reason (`lq_3adic.md` §8; `syracuse_tilt.md` §8).

## Source conflicts noticed while writing

- `kl_limit_theory.md` labels Theorem 3 PROVED; `ROADMAP.md` (T3) lists it LEAN (`KLTwo.lean`). The table shows both.
- El Jaouhari's floor ℓ: `syracuse_tilt.md` §4 gives ℓ ≤ 0.04411 (n = 15); `ROADMAP.md` §1 says ℓ ≤ 0.0469 (the n = 14 value).
- `syracuse_tilt.md` §6–§7 says the El Jaouhari repository was not built; the later replication report (2026-12-18) built and checked it.
- `lq_3adic.md` §9.5 quotes a θ = ½ dim₂ certificate of 0.9116; §9.4b gives 0.93215 (float64) and item 55 gives 0.935518511 (CAP).
- `lq_3adic.md` §14 attributes c_k ≤ 2^k to Pratiher's Thm 5.6 in one bullet and to Thm 5.3 in item 53.
- `gc_attack_C.md` cites Kittle–Kogler as transferring "yes, exactly"; `audit_B1_C6.md` §2.1 marks that citation a GAP.
- `parity_polynomials.md` calls its degree theorem "Theorem A"; it is unrelated to the programme's Theorem A.
