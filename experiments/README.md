# Experiments

All code is mine (no downloaded code runs here). Python runs with `-I` from the project venv
(`../.venv/Scripts/python -I <script>`). C is compiled with `gcc -O3 -march=native`. Outputs go to `data/` and
`plots/`.

| File | What it does |
|---|---|
| `c/stopping.c` | Verifies every 2 ≤ n < 2^N drops below itself (so reaches 1). Records stopping-time (σ) and coefficient-stopping-time (χ) record holders. `bin/stopping.exe 34` → `data/stopping_2e34.txt` |
| `c/basins.c` | Basin counting for T(n) = n/2, (qn+d)/2 on 1..2^N, and 3x+1 predecessor-tree counts π_a(x) |
| `e1_divergence_slack.py` | Exp 1: slack of the 2-adic squeeze on 1-heavy parity sequences |
| `e2_cycle_squeeze.py` | Exp 2: the cycle squeeze pipeline (cycle equation, continued fractions, linear forms, 1-cycles) |
| `e3_explicit_formula.py` | Exp 3: basin counts as an "explicit formula"; blindness of average statistics; sign conjugacy |
| `e4_f2x_collatz.py` | Exp 4: the F₂[x] analogue and the properties its proof uses |
| `e33_parity_anf.py` … `e38_bias_sign.py`, `c/parity_bias.c` | Exps 33–38: parity bits as Boolean polynomials (ANF/Walsh/characters, Fourier recursion, bias sign); see `../paper/parity_polynomials.md` |
| `lean/ParityDegree.lean` | Theorem A: w_k odd for k ≥ 2, so the k-th parity has GF(2) degree k |
| `lean/BasinDeficit.lean` | Lean 4 + Mathlib: the reduction "Collatz ⇔ E small", sign conjugacy, heavy periodic ⇒ negative |

## Results

### Verification (VERIFIED)
- Every 2 ≤ n < 2^34 drops below itself, so every n < 2^34 reaches 1 (`data/stopping_2e34.txt`, ~10 min).
- σ(n) = χ(n) for all of them (Terras's coefficient-stopping-time conjecture holds in this range).
- Stopping-time records match the known ones: 27 → 59, 703 → 81, …, 12235060455 → 547 Terras steps.

### Exp 1: does the divergence squeeze leak? (`plots/e1_slack.png`)
- The implied start r_L (the unique n mod 2^L with a given parity prefix) is computed exactly by an
  incremental Terras inverse.
- **Random / critical / periodic 1-heavy sequences:** slack S_L = L − log₂ r_L has mean ≈ 1.44 = 1/ln 2 for
  all 13 sequences up to L = 3000, with no growth. These are random-looking 2-adic integers.
- **Periodic 1-heavy patterns land on negative rationals:**

  | Pattern | 2-adic value |
  |---|---|
  | all ones | −1 |
  | `110` | −5 (the cycle −5 → −7 → −10) |
  | `1110` | −19/11 |

  The 1-light `11010` gives +23/5.
- **Adversarial** (smallest start with a 1-heavy prefix of length L, exhaustive to 2^34): log₂ n_min grows
  linearly. L/log₂ n_min rises 9 → 16.3, toward the entropy-counting prediction 1/(1 − h(θ)) = 19.98.
- **Conclusion:** the squeeze leaks at ≈ (1 − h(θ)) = 0.05 bits/step. The 2-adic constraint is a
  measure statement; excluding a fixed integer needs slope-1 slack. The leak is entropic, not Baker-type.

### Exp 2: cycle squeeze (`plots/e2_cycle_squeeze.png`)
- **Cycle equation:** exhaustive for L ≤ 18. It finds exactly the known cycles:
  - 3x+1: {1,2}, and on negatives −1, −5, −17 (listed by their minima −1, −10, −136);
  - 3x−1: 1, 5, 17;
  - 5x+1: 1, 13, 17;
  - 3x+5: seven cycles.
- **Continued fractions of log₂ 3**, plus inequality (A), plus a verification bound M:

  | M | Result |
  |---|---|
  | 2^34 | L ≥ 301,994 |
  | 2^40 | L ≥ 17,087,915 (**reproduces Eliahou 1993**) |
  | 2^68 | L ≥ 114,208,327,604 (k ≥ 72,057,431,991) |

- **True minimum of L ln 2 − k ln 3** for k ≤ 3·10⁷: the cap k/(3Λ_k) on the minimal element only reaches 10^{14.5}.
  The cap rises with k, so the squeeze bounds k from below and never closes.
- **1-cycles:** none for 2 ≤ k ≤ 3000.

### Exp 3: a Collatz "explicit formula" (`plots/e3_explicit_formula.png`)
- **Planted cycles have loud signals.** All 41 extra cycles of 3x+d (d ∈ {−1, 5, 7, 11, 13, 17, 19, 23, 25})
  have basins growing like x^{1.00±0.02} (positive density) on [2^16, 2^24]. For 5x+1 (expanding), 99.5%
  of n escape past 2^120, and the cycle basins grow like x^{0.65}.
- **3x+1 trees** π_a(x) grow linearly, with a·density between 1.3 and 14.4 for a ∈ {5, …, 10007}. This is far
  above the proven x^{0.84}.
- **Amplitude law.** Over the 3x+d cycles, density ∝ min^{−0.50}; over the 3x+1 trees, density ∝ 1/a roughly.
- **Average statistics are blind.** Terras's bijection (parity vectors uniform mod 2^L) holds for d = 1, −1, 5.
  Syracuse²⁵ mod 27 for 3x−1 equals the mirror of 3x+1's up to noise (TV 0.0085 vs a 0.0076 noise floor).
  Drift is −0.288 for both maps.
- **Sign conjugacy** T_{3,1}(−n) = −T_{3,−1}(n) holds (checked |n| < 10⁵; proved in Lean).

### Exp 4: F₂[x] (`data/e4_results.json`)
- **m = x+1:**
  - all f with deg ≤ 14 reach 1;
  - worst stopping time ≈ 3·deg (deg 14 → 43 steps);
  - exact degree formula, 0 violations;
  - longest odd run = deg;
  - only odd fixed point f = 1.
- **m = x²+x+1, x²+1, x³+x+1:** 77, 93 and 51 cycles among deg ≤ 10 (consistent with Nichols).
- The proof uses (P1) exact non-expanding size, (P2) finiteness, (P3) periodic ⇒ rational ⇒ 1. Over ℤ only
  P1 fails (|3| ≠ |2|).

### Lean (VERIFIED: compiled against Mathlib `56a00585`, Lean v4.35.0, via `lake env lean` in the GRH project)
- `le_E_of_bad`, `collatz_of_E_small`, `E_eq_zero_of_collatz`
- `Tz_neg` (sign conjugacy)
- `neg_of_heavy_cycle_eq` (a 1-heavy cycle equation forces n < 0)
- `#print axioms`: `[propext, Classical.choice, Quot.sound]` (Tz_neg: `[propext, Quot.sound]`). No `sorry`.

Reproduce:
```
cd sources/grh-lean/repo/grh-compact && lake env lean ../../../../experiments/lean/BasinDeficit.lean
```

### Exp 5: cycles as Fourier point counts mod D = 2^L − 3^k (`e5_cycle_fourier.py`, `data/e5_results.json`)
- N₀ = #{v : c_v ≡ 0 mod D} = (1/D)Σ_t S(t). Only trivial repeated cycles appear (L = 2k, n₀ = 1).
- Mean |S(t)|/√C = 0.59–0.82: square-root cancellation at generic t.
- The resonant t (max up to 256·√C) are **all** in the ⟨2,3⟩-orbit of ±1 mod D (height 1, vs ~10³–10⁴ for
  random t).
- The triangle-inequality bound Σ|S|/D ≈ 0.6√C ≫ 1. The square-root barrier is explicit.

### Exp 6: one-sided majorant LP (`e6_majorant_lp.py`, `data/e6_log.txt`)
- Minimise Σ_v F(c_v) subject to F ≥ 0 and F(0) = 1, with spectrum on {±2^a3^i}. The bound grows ≈ 11·C/|Ω|
  (L = 8 → 14: 1.4 → 200).
- Random frequency sets of the same size do as well. **Dead route** (uncertainty floor C/(1+2|Ω|)).

### Exp 7: size window and resonance anatomy (`e7_size_and_resonance.py`, `e7c_major_arc_identity.py`)
- log₂ n₀ ≈ 0.55√k for random orderings, so P(n₀ ≥ 2^68) → 1 (0.26, 0.86, 0.98 at L = 10⁴, 10⁵, 10⁶).
- With the cycle-minimum constraint, n_min stays at 2–14 bits, below the cap k/(3(2^δ−1)).
- Resonances are at t = q⁻¹ with q = 2^a3^i small. The identity S(q⁻¹) = Σ e(c_v/(qD))·e(j_v/q) is verified to
  4·10⁻¹¹: the major arcs encode the real size of n₀.

### Exp 8: major-arc count (`e8_major_arc_count.py`)
- The major arcs alone give 0.1–0.35 at trivial shapes (true count 1) and ≈ C/D elsewhere. They do not see
  exact solutions.

### Lean: `lean/Terras.lean` (VERIFIED: standard axioms only)
- `pv_eq_iff`: same length-t parity vector ⇔ congruent mod 2^t.
- `pv_ne_of_close`: distinct n closer than 2^t have different t-step futures.

### Lean: `lean/KLTwo.lean` (VERIFIED: standard axioms only)
- `kl_infeasible_at_two`: the Krasikov–Lagarias system (relaxed to single lifts, so stronger) has no positive
  solution at λ = 2, at any level. Hence λ_k < 2 for all k.
- The translation from KL is validated on the certified vectors of Exp 11, with a wrong-index control.

## Lean: KLSingularity.lean + Exp 15 (e15_singularity_check.py)
Prop 5 of `paper/kl_limit_theory.md`: the −1 singularity d_n(−1) ≥ (3/2)^{n−1}, derived from stationarity (not
assumed). Compile: `cd sources/grh-lean/repo/grh-compact && lake env lean ../../../../experiments/lean/KLSingularity.lean`
(about 80 s, standard axioms). Validation: `../.venv/Scripts/python -I e15_singularity_check.py` (< 1 s; includes a
wrong-h control and a wrong-rate control).

## Exp 17/18 (Fourier energy, cross term) + Lean Odometer.lean
- `e17_fourier_energy.py [N]`: per-level energy E_n of the stationary measure (< 2 s).
- `e17b_criticality.py`: E_n ratio, entropy and median for λ = 2..1.7.
- `e18_cross_term.py [lam]`: recursion residual (with a wrong-phase control), the exact energy identity, and
  correlations.
- `e18b_kappa.py`: odometer cycle check (with a control) and the exact κ formula.
- `lean/Odometer.lean`: x ↦ 4x+2 is a single 3^n-cycle (LTE). Compile like the other Lean files, about 80 s.

## Exp 23–24 (block collision; 3-fold symmetry bound)
- `e23_block_collision.py [lam]`: the exact identity ‖f_n‖² = r‖f_{n−1}‖² + O_{n−1}; O split by relation-map depth.
- `e24_threefold.py`: K_sym, λ-table, and uniform-γ version of the κ bound, checked against data.
- `e24b_weighted.py`: lag-weighted rigorous κ bound, cross ratios, ρ_D(2y+1). All < 7 min, ≤ 3^11 arrays.

## Exp 27–28: KL as a game; KL without the min (Theorem 13)
- `e27_adversary.py`: optimal lift-selection policy from the saved KL vectors; Perron root of the policy operator = 1 at lambda_k.
- `e28_min_tree.py`, `e28b_min_anatomy.py`: Z_n = L^n 1 (weighted backward-tree size per 3-adic root), its minimum, and the anatomy of the thinnest root. n <= 12, under 1 min.
- `lean/MinTree.lean`: abstract core of Theorem 13 (compiled, standard axioms).

## Exp 29–31: first attack on (MIN)
- `e29_lower_tail.py`: exhaustive minimum and Haar lower tail of the density (n <= 13), check of Lemma 14. 3 s.
- `e30_thin_search.py lam nmax beam`: exact single-root tree evaluator (layered DP) + beam search for thin roots to n = 31. Beam 500: 147 s, one core.
- `e31_linear_toy.py`: linear digit model control; its minimum decays geometrically (ratio 0.4940).
- `e32_imbalance.py`: per-level lift imbalance along thin and random roots (lifts compared at depth 30, 8 random completions). About 1 min. Levels above 12 are not converged at this depth.
- `e33_coset_bias.py`, `e34_ideal_membership.py`, `e35_cofactor.py`: checks of the external Stepanov-dictionary doc and of Prop 17 (`paper/cycles_stepanov.md`). Seconds each.
- `e36_descent_primes.py`: exact descent-prime counts (n <= 1200), wobble profile against {n log_3 2}. Seconds.
- `e37_syracuse_fibers.py`: exact fibre counts N_{L,k}(x) of the Syracuse map mod 3^k (DP, validated by brute force), k <= 10. Under 1 s.
- `e38_local_density.py`: minimum of Tao's Syracuse density at gap parameter kappa, resolution 3^r, r <= 12. 3 s.
- `e39_harnack_ratio.py`: per-scale loss of min sigma_kappa, r <= 13. 10 s.
- `e40_exponent_prediction.py`: exponent predicted from fitted losses via Theorem 19 with loss. 14 s.
- `e41_syracuse_atoms.py`: exact Syracuse law mod 3^n with Geom(q) letters (FFT in discrete-log coordinates); least atoms; validated vs brute force n <= 4. n = 14 in ~2 s.
- `e42_syracuse_certificate.py`: exponent certified by Theorem 21 / Cor 21' from levels <= m (constant test function). ~1 min.
- `lean/Fibre.lean`: Lemma 19a (`key`, `fibre`, `word_unique`). LEAN, standard axioms.
- `lean/CutSet.lean`: cut-set flow lemma, abstract core of Theorem 21 (`flow`, `count`). LEAN, standard axioms.
- `e44_local_obstruction.py`: exact N_p = #{words: c_v ≡ 0 mod p}, p | D, near-critical shapes; Hasse-type cycle obstructions. Minutes.
- `e45_critical_atoms.py`: shortest-word length Lmin_n(x) (min-plus recursion, validated n = 4) vs S_lambda minimizers. Seconds.
- `e46_tropical_game.py`: mean-payoff covering game mod 3^m (tropical KL analogue). m ≤ 7 in a few minutes.
- `e47_tropical_certificate.py`: exact integer potential certificate F^k V <= V + c for the covering game (m <= 7): max Lmin_n <= (44/19) n + C.
- `e48_lmin_distribution.py`: exact distribution of Lmin_n over units mod 3^n (n <= 15, int32): mean/quantiles/max, doubly-exponential upper tail.
- `e49_sparse_game.py`: e47 certificate with letters capped at a <= A (valid upper bound, O(3^m A) memory): 163/76 at m = 12.
- `e50_block_game.py`: block game (adversary commits j digits; state mod 3^m); best 175/82 at (12,2).
- `e51_count_game.py`: counting (sum-min) game = Krasikov-Lagarias LP (lambda*(m) = published lambda_{m+1}, m=2..8).
- `e52_cert_audit.py`: audit checks for Prop 28'/28''' (step inequality vs exact Lmin, sentinel asserts); `python e52_cert_audit.py archive` writes `certs/prop28_certificates.npz`.
- `e53_block_count.py`: block counting game (exact j-letter sums + potential mod 3^m); loses to KL at equal depth.
- `e54_star3.py`: exact Wirsching generators g_l(k,a) (Syracuse-letter DP, validated vs brute force); tests (*3) on the kappa=1/2 window.
- `e55_zech_game.py`: covering game in Zech/dlog form (O(3^m), identical to e49 elementwise); 90/43 at m=15; V saved to certs/.
- `e56_exact_value.py`: exact max-plus eigenvalue of the Zech game via periodicity of integer relative VI; 27/13 at m=16 (~1 GB, ~10 min).
- `e57_zech_game_p.py`: covering game for (px+1)/2^a in Zech form, exact eigenvalues; p=5 test of the closed-form constant (refuted).
- `lean/Ladder.lean`: child ladder 2^(a+2)x-1 = 3(4c+1), tau^i c = c+i mod 3. Compiled, standard axioms.
- `lean/TropicalCert.lean`: abstract certificate lemma (monotone, constant-commuting F; F^k V <= V + c => linear bound for all n). Compiled, standard axioms.
- `e58_lean_cert.py`: residue-form covering game (no discrete logs; independent of e55-57): exact chains for m <= 10 (3, 8/3, 5/2, 5/2, 12/5, 44/19, 9/4, 20/9, 11/5), pure-python re-check of the exact Lean predicate `Good`, and `--emit m...` to generate the certificate part of `lean/CoverCert.lean` (chunked tables, sliced kernel checks). Seconds.
- `lean/CoverCert.lean`: core Lean 4.35 (no Mathlib). Backward-path predicate `Reach`, generic theorem `cover` (finite certificate => bound for ALL depths n; proves the step inequality TropicalCert only assumed), `Good.lift` (memory monotonicity v_{m+1} <= v_m), `Reach.anc` (integer ancestor bound), kernel-checked instances (`decide +kernel`, many small slices). Compile on the server: `bash remote_lean.sh lean/CoverCert.lean 2500M 3600`.
- `remote_lean.sh`: compile a core-Lean file on the retrobot server (ssh kamator-prod) inside a cgroup (systemd scope: memory cap, no swap, 1 core, nice 19); log copied back to FILE.remote.log.
- `run_capped.ps1`: run any local command inside a Windows Job Object (memory cap for the whole tree, CPU-rate cap, below-normal priority, timeout). `pwsh -NoProfile -File run_capped.ps1 --mem=2 --cpu=25 --timeout=600 python ...`; `... --mem=0.5 selftest` prints the kernel read-back of the limits.
- `remote_second_kernel.sh FILE.lean DECL...`: independent re-check on the server, every step in its own cgroup: `lean -o` -> `leanexport` (lean4export 3.1.0) -> `nanoda_bin` (Rust kernel). Only propext / Classical.choice / Quot.sound are permitted, and any other axiom is a hard error. nanoda prints the checked statements back. Env: `TO=` per-step timeout, `KEEP_EXPORT=1`. Log: FILE.nanoda.log. m=6: 2096 declarations, 17 s.
- `nanoda_tamper.py SRC.export W OUT_T1 OUT_T2`: negative controls for the above. T1 gives `ctrl_five_not` the statement of `ctrl_five`; T2 sets one certificate-table entry to 2^W-1 > vmax. Both must be REJECTED by nanoda (they are: def_eq failures), and so must a config without propext (axiom gate).
- Server toolchain note: `~/lean-remote` on kamator-prod is pruned to core Lean (Init only, 622 MB), so files must not `import Std`/`Lean`. The box's disk-trim deletes CI caches at >= HIGH_PCT (raised 75 -> 78 for this toolchain on 2026-12-16, in /etc/retrobot/archive.env); keep the footprint small.
- `e59_cert_compress.py m...`: compressibility of the exact certificates (certs/cover_m*.npz). It reports the R² explained by the low/high digits, top-digit sensitivity, the phase increments (always 2 or 3), and least-squares additive window potentials in s-digits and in Zech coordinates. Result: not additive (w=4: R² 0.71 at m=10, worse in Zech coordinates). About 1 min, under 1 GB.
- `e60_density_bridge.py m...`: tests whether the density-side potential V_b = -(1/b) log(Perron vector of the adversary-averaged tilted operator) certifies covering. It does not: best 3.04/3.11 at m=6/8 vs v_m = 2.40/2.25. The averaged rate peaks at η*≈1.640. Seconds.
- `e61_adaptive_cert.py` — covering game on an adaptive prefix-code partition with a potential (unifies e56/e58 and
  Applegate–Lagarias 2003 certificates). `validate` reproduces v_2..v_8; `compress m LOG` (sub-solution merge, too
  conservative); `grow` (bottom-up, stalls — kept as a negative). `e61_single.py m` / `e61_multi.py m`: greedy
  sibling merging with exact re-solve; m = 6 → 70 leaves at 12/5, m = 7 → 232 at 44/19. Run under run_capped.ps1.
- `e61_batch.py m LOG` — batched (bisection) top-down compression with exact re-solve: m=8 → 540 leaves at 9/4.
- `e62_brw_vs_true.py N` — decoupled 2-type Lagarias–Weiss BRW (exact local rule) min-cost law; predicted max over
  independent roots. `e62b_tail_compare.py N` — exact true (e48) vs BRW upper tails, side by side.
- `e63_mass_brw.py N` — Laplace-transform recursion for the BRW mass; Chernoff estimate of the minimal mass over
  2·3^{n−1} independent roots (compare with Exp 41 true minima).
- `e64_u_control.py q N` — U min-cost test for qx+1 (q = 3, 5). `e65_toy_u.py N` — U mass test on the linear toy
  (thinner than random). `e66_signed_toy.py N` — signed toy (still thin). `e67_multiplier_family.py N m...` —
  child = (m^a y − 1)/3: empty fibres iff v₃(m²−1) ≥ 2.
- `lean/LadderCycle.lean` — sibling ladder generalization + full cycle of c ↦ 4c+1 mod every 3^n (LTE). Compile:
  `cd sources/grh-lean/repo/grh-compact && pwsh -File ../../../../experiments/run_capped.ps1 --mem=4 --cpu=25
  C:/Users/majdoub/.elan/bin/lake.exe env lean ../../../../experiments/lean/LadderCycle.lean` (narrow imports; full
  `import Mathlib` exceeds a 4 GB cap). Standard axioms.
- `e68_ladder_vs_offset.py N [variant...]` — child = (m^a y − b_a)/3: ladder type vs offsets; decay fits; argmin vs
  branch fixed points / e69 traps. `e69_finite_trap.py [variant...]` — finite rational closures and their exact rates;
  `--argmin NAME DIGITS ...` reconstructs argmins as rationals. `e69b_notrap_validate.py` — validates NoTrap.lean.
- `lean/NoTrap.lean` — toy closures bounded; Collatz has no finite trap. Compile as LadderCycle (4 GB cap, peak 3.3 GB).
- `e70_drift.py N theta...` — Collatz branches with tilted weights θ^a: min density vs θ. `e71_l2_critical.py N theta...`
  — second moment S_n, exact diagonal factor A = 3(1−θ)/(1+θ), median/min. `e71b_diag_validate.py` — validates DiagL2.
- `lean/DiagL2.lean` — diagonal domination Σ(Σ w D∘f)² ≥ (Σw²)ΣD²; A(1/2) = 1, A > 1 ↔ θ < 1/2. Compile as LadderCycle.
- `e72_stage0_reconcile.py` — brief's X-law vs Tao's law (one index flipped); Tao's mod-9 table reproduced; brute force N ≤ 5.
- `e73_lq_grid.py p NMAX lo hi step OUT.npz [q...]` — log M_q(N) grid over θ for p-adic laws (p = 3, 5, 7).
  `e73b_lq_analyze.py` — N·g threshold crossings + LEAN-bound check g ≥ log A_q. `e73c_alpha_drift.py` — dα/dN estimator.
- `e74_stage1_validate.py` — validates branch_sum (multiplier-3 control fails), Rényi bound, S_n to n = 15.
  (Its printed Shannon point is buggy; correct θ₁ = 0.3909.)
- `e76_syr_def_validate.py` — exact-rational transcription of Lean `syr`; reproduces Tao's mod-9 table.
- `e77_off_decomposition.py NMAX [JMAX]` — checks S_n − S_{n−1} = 3Σ_d 4^{−d} Γ_{n−1}(d) (θ = 1/2) and prints Γ(d).
  `e77b_theta_identity.py THETA NMAX` — the general-θ identity S_n = A₂[S_{n−1} + 3Σθ^{2d}Γ_{n−1}(d)] (break-test).
- `e78_min_density.py NMAX` — least atom min D_n, argmin, D_n at the branch fixed points 1/(2^a − 3). n = 15: ~1 GB.
- `e79_hellinger.py NMAX θ...` — Kakutani/Hellinger test: H_n(q) = mean D_n^q (q < 1) nonincreasing; → 0 iff singular.
- `lean/PhaseEdgesQ.lean` — diag_domination_q, branch_sum, syr (Tao's law) + syr_mass/syr_moment/syr_moment_iter (3.3 GB).
  `lean/PhaseEdgesSeries.lean` — Σ4^{−a} = 1/3, A₂(1/2) = 1 (3.74 GB). `lean/PhaseEdgesRenyi.lean` — Rényi thin bound
  (4.07 GB, at the cap). `lean/LadderL2.lean` — ladder square identity (3.3 GB). Compile all as LadderCycle.
- `e80_level16.py NMAX` — chunked θ = 1/2 recursion to n = 16 (~1.07 GB): S_n, Hellinger H_n + Richardson, min D_n,
  Tao's c_n and the β bound from c_{n1+n2−1} ≥ c_{n1} c_{n2}.
- `e81_half_ladder_validate.py` — validates Lean `syr_half_ladder` (0 violations, tight); control P = 3^{−a} fails.
- `e82_relaxed_game.py`, `e82b_relaxed_game_big.py` — relaxed adversary game for Tao's least atom (lower bound
  D_n ≥ W_n); `validate K NMAX` mode checks W_n ≤ true cylinder minima. `e83_certify_beta.py KMIN KMAX` — exact
  integer certificate T v ≥ (P/Q) v ⇒ β ≤ 1 + log(Q/P)/log 3 (k = 12: β ≤ 1.0791; ~0.95 GB).
- `e84_relaxed_game_p.py p theta KMAX NTRUE` — the relaxed game for (2, p) and θ-letters; falsification test of the
  ρ_k ≈ 1 − 1/k pattern (thin phases: k(1−ρ_k) grows; thick (5, 0.7): falls toward 1). `e85_fourier_mixing.py NMAX θ…`
  — finest-scale characteristic function across θ (decays for every θ incl. thin, n ≤ 12). `e86_oscillation_theta.py NMAX θ…` — Tao's
  Osc_{m,n} (Prop 1.14, eq. 1.26) across θ (n ≤ 13, ~0.5 GB). `e87_law_crosscheck.py NEXACT NVAR` — exact atom-by-atom
  check: verbatim transcription of El Jaouhari's Lean `syracuseLaw` = Tao's formula = our recursion; convention variants.
- `leanchecker_batches.ps1 LAKE MODLIST LOG [BATCH]` — replays every module of a built Lake project through the
  kernel with the toolchain's `leanchecker`, one batch per call; run inside run_capped (batch 1 for Mathlib-heavy
  projects: 4 parallel imports exceed 4 GB).

- `lean/Separation.lean` — LEAN (core, no Mathlib): no exact overlaps (`offset_inj`) and exponential 3-adic
  separation (`separation`) for the Syracuse IFS φ_a(y) = 2^{-a}(3y+1). Compile: `lean Separation.lean` (~0.5 GB).
- `lean/eljaouhari_audit/` — our audit of El Jaouhari's formalization: `OurAudit.lean` (direct #print axioms + type
  ascriptions + corollary), build endpoint log, leanchecker 390/390 log. Report: `paper/eljaouhari_replication_report.md`.
