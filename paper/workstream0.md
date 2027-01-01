# Workstream 0: formalize what we have (outline; started 2026-12-19)

Rules: QUEUE.md "Standard of truth". Labels: **LEAN** (counts: standard axioms, no sorry, leanchecker replay, statement audit), **DRAFT** (paper), **CONJ**.
Replay tool: `experiments/lean_replay.ps1 lean\File.lean thm1,thm2` (compile → axioms → forbidden-token scan → leanchecker).

## TOP ITEM (director's orders (13), 2026-12-20): bank Theorem A in Lean

- First the finite-level averaged form; the a.e. step goes in a separate file. Plan: `paper/bet2prime_lean_plan.md` (A0–A11).
- README to be updated when it lands.
- Progress:
  - A0 + A1 LEAN (`BetDefs.lean`, 2026-12-20);
  - T1 pieces LEAN (`BetT1.lean`, `BetT1Count.lean`);
  - torsion core LEAN (`BetTorsion.lean`).
- **Status 2026-12-20: item delivered; all pieces LEAN** (details in `bet2prime_lean_plan.md`):
  - finite averaged form for any P with ρ < 1 (`BetThmAg.thmA_g`), with the bridge to the g-law;
  - unconditional instances at θ = 3/5 (`BetA10`) and θ = 101/200 (`BetA10b`), the latter within 0.0011 of θ*;
  - the untruncated law (`BetKinf`, `BetA10bInf`);
  - the a.e. step in finite cylinder form, in a separate file (`BetAE.ae_finite`, `BetA10bInf.ae_101_200`).
- Not in Lean: the Haar-measure packaging (N, T → ∞), and sup Q_n < ∞ ⇒ L² density.

## Status of earlier Lean files

The files written before 2026-12-19 have NOT had leanchecker replay or a statement audit: Doubling, ShiftHarnack, ThinParent, Carry, PairRec, etc. Under the new standard they are **pre-LEAN** until audited. They are re-audited only when a bet uses them.

## E-chain: endpoint headline (director's orders, 2026-12-19)

**Headline theorem (target).** Q_n, the normalized L² mass of Tao's law mod 3^n, defined with `syr` from `experiments/lean/PhaseEdgesQ.lean`, is unbounded:

  Q n := 3^n · Σ_{x<3^n} (syr (L n) (Pfold (L n)) n x)²,  with L n = 2·3^(n−1) (the order of 2 mod 3^n),
  Pfold L 0 = 1/(2^L − 1),  Pfold L a = 2^(L−a)/(2^L − 1) for 1 ≤ a < L.

- Letter a = 0 stands for a = L. This is the exact fold of Geom(½): Σ_j 2^{−(a+jL)}.
- This answers Pratiher's open question (his c_k is our Q_k) at finite level. The measure-theoretic form (E9) is optional and comes after the headline.
- Build: Mathlib, through `sources/grh-lean/repo/grh-compact` (`lake env lean`, Lean v4.35.0), memory cap 4 GB. PhaseEdgesQ itself gets replayed and audited first, as part of E2.

**Finite proof (DRAFT).** Same steps as before, now in `syr` terms.
- Branch maps are bijective (`branch_sum`, already in PhaseEdgesQ).
- Q_{n+1} = 3·Σ_a P(a)²·Q_n + X_n with X_n ≥ 0, and 3·Σ P² ≥ 1 − 4^{1−L}.
- If Q ≤ C, then Σ X_n ≤ C. Odd letters all land in x ≡ 2 (mod 3), and Cauchy–Schwarz there gives K² ≤ K·Q_n + X_n/(3p²) (E6g as proved; it implies the older form 3K² ≤ 3KC + K²X_n/p²), so X_n ≥ 3p²(K² − KC) > 0 for K > C: contradiction.

**Lemmas.** Worked by the cron one per firing, in this order; no additions, no branching.
- E2. **LEAN** (`EPfold.lean`). Pfold basics: nonnegative, Σ_{a<L} Pfold = 1, Pfold L a ≥ 2^{−a} for 1 ≤ a < L. Plus a replay and audit of PhaseEdgesQ (`syr`, `branch_sum`).
- E3. **LEAN** (`EFold.lean`). Fold invariance: syr L′ (Pfold L′) n = syr L (Pfold L) n when L ∣ L′, **L′ > 0** (needed: L ∣ 0), and 2^L ≡ 1 mod 3^n.
- E4. **LEAN** (`EQexp.lean`, generic E4g). Q-expansion: Σ_x g_a(x)² = P(a)²Σ_y syr_n(y)² (via branch_sum), and Q_{n+1} = 3Σ_a P(a)²Q_n + X_n with X_n ≥ 0.
- E5. **LEAN** (`EDiag.lean`). Diagonal bound: proved exactly, 3·Σ_{a<L} Pfold L a² = (2^L+1)/(2^L−1) ≥ 1 (the form used); the spec form ≥ 1 − 4^{1−L} is a trivial corollary.
- E6. **LEAN** (`EQexp.lean`, generic E6g `ball_cauchy_schwarz`: K² ≤ K·Q_n + X_n/(3p²), hypotheses P ≥ 0, Σ_{a<L} P = 1, S ⊆ [0,L) of one parity, P ≥ p > 0 on S). Cauchy–Schwarz on the ball: odd-letter branches are supported on x % 3 = 2 (3^n of the 3^{n+1} residues), so 3K² ≤ 3^{n+1}·Σ_x G(x)².
- E6′. **LEAN** (`ELink.lean`: syr_link, syr_link_headline, Q_link). **syr ↔ Tao link** (director's orders (5): required before the headline). Statement: for n ≥ 1, L ≥ 1 with `2 ^ L ≡ 1 [MOD 3 ^ n]` (ModEq, as in E3; e.g. L = 2·3^{n−1}, by `two_pow_order`), and every x,
  `Tendsto (fun K => syr K (fun a => if a = 0 then 0 else (1/2)^a) n x) atTop (𝓝 (syr L (Pfold L) n x))`.
  - That is: the folded law is the limit of Tao's Lemma 1.12 recursion with Geom(½) letters a ≥ 1 truncated at K.
  - Proof idea: letters a and a + L give the same child at every level m ≤ n, since ord(2 mod 3^m) ∣ ord(2 mod 3^n) ∣ L. Group the letters by residue mod L; each group's weights sum, as K → ∞, to Pfold (EPfoldSeries.Pfold_hasSum / Pfold_zero_hasSum).
  - Lives in its own file importing EPfoldSeries. E7 does not import it.
- E7. **LEAN** (`EHead.lean` Q_unbounded: ∀ C, ∃ n, C < Q n; Q_mono; `ELink.lean` Q_tendsto_atTop: Q n → ∞). **Headline:** ∀ C, ∃ n, C < Q n.
  - **Scope (fresh audit).** This is a theorem about the explicitly defined Q n (syr-law). Lean has no Syrac random variable: the identification "Q n = 3^n Σ_x P(Syrac ≡ x mod 3^n)²" is E6′ (the K → ∞ limit of Tao's truncated Lemma 1.12 recursion, in Lean) plus the paper fact that this recursion computes the law (not in Lean; independently checked exactly for n ≤ 4 and in float to n = 9 by `e218_headline_audit.py`). Q = Pratiher's c_n by sourced definition and values (c₁, c₂ in Lean, c₁₆ in Python).
- E9 (optional, after the headline): no L² density, in measure-theoretic form.

**Generic form (director's orders (6), 2026-12-19).** Everything except the instance lemmas (E2, E5) is stated for arbitrary letter weights. Pfold/Geom(½) is the instance.
- Setting: letters a ∈ [0, L), weights P : ℕ → ℝ with P ≥ 0. Laws `syr L P n` (PhaseEdgesQ) and M_q(n; L, P) := 3^{n(q−1)} Σ_x syr L P n x^q, with Q = M₂.
- Lemma status:
  - **E1 (generic already).** Z3Lib sum_lift.
  - **E2 (instance).** Pfold ≥ 0, mass 1, Pfold ≥ 2^{−a}. The generic counterpart is just the hypotheses P ≥ 0, Σ P = 1.
  - **E3g (generic fold invariance).** If 2^L ≡ 1 [MOD 3^n] and m ≥ 1, then syr (m·L) P′ n = syr L (b ↦ Σ_{j<m} P′(j·L+b)) n for *any* P′. E3 (Pfold) is the instance via Pfold_fold_sum.
  - **E4g.** For any P ≥ 0: Q_{n+1}(P) = A₂(P)·Q_n(P) + X_n with X_n ≥ 0, where A_q(P) = 3^{q−1}Σ_a P(a)^q. An integer-q version, M_q(n+1) = A_q M_q(n) + X^{(q)}_n with X^{(q)} ≥ 0, comes later.
  - **E5 (instance).** A₂(Pfold L) ≥ 1 − 4^{1−L}.
  - **E6g (ball Cauchy–Schwarz).** For K distinct letters of one parity with P(a_i) ≥ p > 0, P ≥ 0 and Σ_{a<L} P = 1: K² ≤ K·Q_n + X_n/(3p²).
  - **E7g: LEAN** (`EGen.lean` generic_unbounded; δ_n ≥ 0 required; Lean's multiplicity lets S vary with n, slightly weaker than below; headline re-derived as instance `headline_from_generic`). **E7g, second endpoint (generic).** Let (L_n, P_n) be compatible, i.e. syr L_{n+1} P_{n+1} n = syr L_n P_n n. Assume A₂(P_{n+1}) ≥ 1 − δ_n with Σ_n δ_n ≤ D (only needed when Q is bounded), P_n ≥ 0 and Σ_{a<L_n} P_n = 1, and **multiplicity**: for every K there are p_K > 0 and K letters of one parity with P_n(a_i) ≥ p_K for all large n. Then Q_n is unbounded.
  - **E7 headline.** E7g applied to L_n = 2·3^{n−1}, P_n = Pfold L_n: compatibility by E3 + two_pow_order, δ by E5, multiplicity by E2 (letters 1, 3, …, 2K−1, p_K = 2^{−(2K−1)}).
- **The director's first-draft generic target, "A_q(P) ≥ 1 ⇒ M_q unbounded", is FALSE** (`experiments/e215_generic_endpoint_probe.py`, exact Fractions).
  - Counterexample: P uniform on letters {1, 3, 5}. Then A_q(P) = 1 for every q, but the law mod 3^n is uniform on the ball 2 + 3Z₃ (support 3^{n−1} for every n), so M₂ ≡ 3 and M₃ ≡ 9, bounded.
  - Reason: all letters have the same parity, and 3 equal-weight letters exactly tile one ball.
  - The multiplicity hypothesis in E7g is what excludes this. It can be formalized later as a Lean non-vacuity check: decide at small n.
  - Other finite laws with A₂ = 1 (uniform {1,2,3}, uniform {1,2,4}, (½,⅙,⅙,⅙) on {1..4}) do show growing Q_n numerically, about +0.25 per level at n ≤ 13. A generic theorem for finitely supported P at A₂ = 1 needs a word-level multiplicity argument and is left open (CONJ).

**Headline statement audit (required before "LEAN").**
1. A computable ℚ twin of Q with a proved cast lemma. `#eval` gives Q₁ = 5/3 and Q₂ = 15/7 (Pratiher's c₁, c₂) exactly, and Q₃ (and Q₄ if feasible).
   - An independent Python implementation of the same definition reproduces Pratiher's c₁..c₁₆ (c₁₆ = 8.684948) and agrees with the Lean values where both exist.
2. Wrong variants must NOT be covered by the proof:
   - (a) **Folded Geom(θ) letters with θ > ½** (corrected 2026-12-19). Take θ = 2/3: P_θ L a = (1−θ)θ^{a−1}/(1−θ^L) for 1 ≤ a < L, and P_θ L 0 = (1−θ)θ^{L−1}/(1−θ^L) (letter 0 = letter L). Mass is 1, and 3ΣP² → 3(1−θ)/(1+θ) = 3/5.
     - **Check in Lean (ℚ #eval + `decide`/`norm_num`):** the E5 inequality 3·Σ_{a<L} P_θ(a)² ≥ 1 − 4^{1−L} is FALSE at L = 6 (3ΣP² = 2379/3325 ≈ 0.715) and at L = 18 (≈ 0.601). So the headline proof, which uses E5, does not apply to this variant.
     - Do *not* test at L = 2 (n = 1): the fold there gives 3ΣP² = 39/25 > 1.
     - Do **not** claim that Q_n stays bounded for this variant. Boundedness for θ > ½ is the open L²-density problem (l2_endpoint_note §6 Open 1; Bet 1 wall W_D). The audit point is only that the proof does not cover it.
     - *Why the old variant was wrong:* letters ∝ 3^{−a}, normalized, are Geom(1/3). There 3ΣP² = 3/2 > 1, so E5 holds and the variant fails nothing (EPfoldAudit.lean (c)). Any Geom(θ) with θ < ½ has A₂ = 3(1−θ)/(1+θ) > 1. Only θ > ½ makes E5 fail.
   - (b) The X-law (the flipped-index recursion of Stage 0): show exactly that it differs from `syr` mod 9 (Tao's table), so the headline says nothing about it.
3. Fresh-agent attempt to show the headline is weaker than claimed. Points to probe: the fold, the letter-0 convention, the normalization, and the "unbounded" quantifiers.

**Build memory rule (director's orders (5)).**
- Keep each E-chain module's build peak well under 4 GB.
- The baseline is ≈ 3.4 GB, the cost of PhaseEdgesQ's real-number imports.
- Import `EPfold` (≈ 3.4 GB), never `EPfoldSeries` (≈ 3.9 GB; it pulls in SpecificLimits), unless the lemma needs series.
- Put each lemma in its own file and add only the Mathlib modules it needs.
- If a build exceeds 3.8 GB, split the file before going on.

**Stop rules (cron).** Stop and report when the headline is LEAN, or when one lemma fails twice.

**Superseded.** The core-Lean plan (E2–E8 over `Z3Lib` with ℚ) is replaced by the `syr`-based plan. `Z3Lib.lean` (E1, LEAN) stays as a library file.

**Parked (order 4).** Importing El Jaouhari's Lean mixing to get Q_n ≥ c·n in Lean. Revisit after the headline.

## Bet 1 (separate deliberate sessions, not the cron): μ_θ ≪ Haar ⟺ θ > θ₁. Outline: `paper/bet1_outline.md`.
## Later: (D) dimension formula. Claim 2′ finite-group core first (ShiftChain/Carry exist, pre-LEAN), then the multiscale assembly.
## Later: exact dimensionality.

## Session log
- 2026-12-19: outline written; replay tool built and tested (leanchecker fails on a missing module, passes ShiftHarnack). E1 below.
- 2026-12-19, **E1 LEAN**: `experiments/lean/Z3Lib.lean`.
  - Contents: sumR, sumR_add/mul/nonneg/congr/append, **sum_lift**, and lift_digit + lift_lt + lift_unique, which together give the bijection [0,3^n)×[0,3) ≅ [0,3^{n+1}).
  - Replay passed: standard axioms, no sorry, leanchecker.
  - Statement audit:
    - (a) `Z3LibAudit.lean`: #eval gives exact rationals on both sides for n = 0..2, identical to Python Fractions (41/6, 521209/2520, 498336135525203/80313433200).
    - (b) Two wrong variants (wrong third lift; wrong left range) evaluate false.
    - (c) Fresh agent: sumR and sum_lift are OK. lift_digit was WEAKER than its docstring (existence only). Fixed by adding lift_lt and lift_unique, then replayed again.
  - Next: E2 (φ_r at finite level).
- 2026-12-19, **E2 LEAN**: `experiments/lean/EPfold.lean`, a root of our own Lake project.
  - Theorems: Pfold_nonneg, Pfold_sum, Pfold_ge; Pfold_hasSum and Pfold_zero_hasSum (the exact fold, Σ_j 2^{−(a+jL)}); computable ℚ twins PfoldQ and syrQ with syrQ_cast and syrQ_Pfold_cast.
  - Replay passed:
    - no sorry; standard axioms for all EPfold theorems and for PhaseEdgesQ's branch_sum, syr_mass, syr_nonneg, syr_moment, syr_mono_L;
    - `lake env leanchecker` passes on both EPfold and PhaseEdgesQ. It was confirmed to fail on a missing module, so exit 0 is meaningful.
  - Statement audit:
    - (a) `EPfoldAudit.lean`: #eval of syrQ for n = 1, 2, 3 is identical to the independent Python in `e208_e2_audit.py` (offset formula, not the recursion). Q₁ = 5/3 and Q₂ = 15/7 (Pratiher's c₁, c₂) are kernel-checked; Q₃ = 177005/67963.
    - (b) Wrong variants fail: no "−1" gives mass ≠ 1, and branch_sum with the wrong range gives the wrong count.
    - (c) Fresh agent: all statements OK and non-vacuous. It found the "exact fold" WEAKER than claimed (a definition only), fixed by the two HasSum theorems and replayed again. Its probe `e209_e2probe_fold.py` confirms the folded law equals Tao's unfolded law within the tail bound for n ≤ 3, exactly when ord(2 mod 3^n) ∣ L.
  - **Open, for the E7 headline audit:**
    - No Lean statement yet says that `syr L (Pfold L)` is Tao's unfolded law. That needs 2^L ≡ 1 mod 3^n; it is partly E3.
    - **Audit-spec error:** the planned wrong variant "letters ∝ 3^{−a}" has 3ΣP² = 3/2 > 1 when normalized, so it does NOT make E5 fail. **FIXED 2026-12-19:** item 2(a) now uses folded Geom(2/3), with exact values at L = 6 and 18.
  - Failures: 0. Next: E3.
- 2026-12-19, director's orders (5), Workstream 0 fixes.
  - (a) E5 wrong variant: now θ > ½ (folded Geom(2/3), done in 9b09da0).
  - (b) Link lemma E6′ (syr ↔ Tao) added before the headline.
  - (c) EPfold split into EPfold (core, 3.4 GB peak) and EPfoldSeries (exact-fold HasSum, 3.9 GB). Both rebuilt, standard axioms, leanchecker passed; E2 stays LEAN. Build memory rule added.
- 2026-12-19, **E3 LEAN**: `experiments/lean/EFold.lean`, imports only the light EPfold core plus FieldSimp and Field.GeomSum; peak 3.47 GB.
  - Theorems:
    - syr_fold_invariance (L′ = m·L, m ≥ 1, `2^L ≡ 1 [MOD 3^n]`);
    - syr_fold_invariance_dvd (L ∣ L′, L′ > 0);
    - helpers Pfold_fold_sum, sum_range_mul_split, geom_fold, Pfold_geom;
    - audit fixes two_pow_order (2^(2·3^n) ≡ 1 mod 3^(n+1), via cube_lift) and syr_fold_three (the m = 3 instance used by the Q-expansion).
  - Replay passed twice, before and after the audit fixes: no sorry, standard axioms, leanchecker.
  - **Spec correction:** "L ∣ L′" alone is false at L′ = 0 (L ∣ 0, and syr 0 _ (n+1) = 0), so L′ > 0 was added.
  - Statement audit:
    - (a) `e213_e3_audit.py` (independent Python, offset formula): the laws are equal in 7 cases with 2^L ≡ 1, up to n = 3.
    - (b) Wrong variants differ: 4 cases with 2^L ≢ 1, plus L′ = 0. Kernel-checked in `EFoldAudit.lean`. The order is sharp: 2^(3^n) ≢ 1 (decide; Python n ≤ 12).
    - (c) Fresh agent: all statements OK and non-vacuous. Its probe `e214_e3probe_general.py` confirms that the hypothesis is sharp and that the L(n+1) = 3·L(n) step is covered.
  - The agent's three downstream gaps, and what was done:
    - (1) Missing order lemma: added (two_pow_order).
    - (2) E6′ used `%` (false at n = 0): the spec is switched to ModEq.
    - (3) Suggestion for E6′: the proof works for *any* weights, syr (m·L) P′ n = syr L (b ↦ Σ_{j<m} P′(j·L+b)) n. The probe confirms it with random weights. That general form gives E6′ its grouping directly.
  - Failures: 0. Next: E4.
- 2026-12-19 (orders (6), deliberate session), **E3g LEAN**: in `EFold.lean`, `syr_fold_general` (any weights, any m: syr (m·L) P n = syr L (foldW L m P) n under 2^L ≡ 1 [MOD 3^n]) plus `syr_congr_weights`. The Pfold E3 is now a corollary.
  - Replay passed: standard axioms, leanchecker.
  - Audit: kernel-checked with an arbitrary non-geometric ℚ weight vector on 12 letters folded to 6 (EFoldAudit.lean). The wrong variant (2^2 ≢ 1 mod 9) differs. The fresh agent's random-weight probe (e214) already confirmed the general form.
- 2026-12-19 (orders (6) item 2, one deliberate session), **E4g, E5, E6g, E6′, E7 LEAN. Headline: Q n → ∞.**
  - Files: `EQexp.lean` (gbr, Qm, offd, Xc; Q_expansion, Xc_nonneg, ball_cauchy_schwarz; peak 3.44 GB), `EDiag.lean` (Pfold_sq_sum, Pfold_A2_ge_one, Pfold_A2_spec; 3.40 GB), `EHead.lean` (Lh, Q, X; compat, Qm_compat, Q_step, Q_telescope, ball_instance, **Q_unbounded**, Q_mono; 3.48 GB), `ELink.lean` (G, syr_tendsto_weights, foldW_G_tendsto, **syr_link**, syr_link_headline, Q_link, **Q_tendsto_atTop**; 3.86 GB, imports EPfoldSeries).
  - Replay: every theorem depends only on propext, Classical.choice, Quot.sound; no sorry/admit/native_decide; `lake env leanchecker` exit 0 on EQexp, EDiag, EHead, ELink.
  - Statement audits:
    - E4g/E6g: `e216_e4_audit.py` (exact, 5 weight vectors incl. non-geometric and mass ≠ 1): expansion exact in all 20 cases; E6g never violated, tight (slack 0) at uniform {1,3,5}. Kernel (`EQexpAudit.lean`, ℚ twins): expansion instances; wrong variants fail (drop Xc; Xc/(9p²); mixed parity; no Xc term). Fresh agent: no blocking issue; flagged that X must use L(n+1) throughout (done: `X n := Xc (Lh (n+1)) …`) and that E6g needs mass 1 (spec updated).
    - E5: `e217_e5_audit.py` (exact, L ≤ 40). Kernel (`EDiagAudit.lean`): exact values at L = 6, 18; wrong variant 2(a), folded Geom(2/3), is a probability vector with A₂ = 2379/3325 < 1 at L = 6 and < 1 at L = 18; hL needed. Fresh agent: clean (spec form is trivially weaker; the headline uses A₂ ≥ 1).
    - E7 headline: `e218_headline_audit.py`: two independent constructions (Tao push-forward Y = 2^{−a}(1+3Y′) vs syr pull-back) agree exactly for n ≤ 3 (5/3, 15/7, 177005/67963) and to 0 in float for n ≤ 9 (Q₉ = 5.3984, increments ≈ 0.466, cf. Pratiher's 0.47k). Kernel (`EHeadAudit.lean`): proved cast lemma Q n = ↑(QQ n); **theorems Q 1 = 5/3, Q 2 = 15/7 about the real Q**; Tao's mod-9 table; wrong variant 2(b): the X-law ≠ syr mod 9 (exact, 188/(21·63) at x = 1). Fresh agent: no defect in the statement; required caveats recorded under E7 (Syrac identification is paper + computation; "→ ∞" now proved as Q_tendsto_atTop).
    - E6′: `e219_e6prime_audit.py` (exact, n ≤ 3, K ≤ 54): convergence from below within the tail; wrong variants (2^L ≢ 1: converges to a different law; letter 0 included: mass 4). Fresh agent: statements OK (G = Geom(½) on a ≥ 1; ModEq direction right; orientation Syrac = 2^{−a}(1+3Syrac′) confirmed against the series in both index forms, n ≤ 3, K ≤ 7; hypothesis sharp at n = 2 for L = 1..18). Caveats recorded: (i) syr ↔ probability law is a paper translation (no Syrac in Lean); (ii) syr K G is the defective (dropped-words) truncation, mass (1 − 2^{1−K})^n, not conditioned Geom; (iii) no joint limit: Q n → ∞ is about the K = ∞ object only; (iv) n ≥ 1 in syr_link_headline is cosmetic; (v) Q = (3/2)·(L² mass on the units), matches Pratiher's normalization.
  - Failures: 0.
- 2026-12-19, director's orders (7).
  - **Item 1, Tao's Lemma 1.12: LEAN.**
    - `ETao.lean`: `wext`, `ser` (Tao's series Σ_{i<n} 3^i·(2⁻¹)^(a₀+…+a_i) in ZMod (3^n)), `lawK` (word-sum law), and **`syr_eq_lawK`**: syr K P n x = lawK P K n x for x < 3^n, for ANY letter weights P. The recursion is proved, not assumed. Peak 3.55 GB.
    - `ETaoLimit.lean`:
      - `ser_reduce`: the length-(n+k) series reduces mod 3^n to the length-n series;
      - **`tao_law_hasSum`**: for Geom(½) letters, the word sum over Fin n → ℕ has sum syr (Lh n) (Pfold (Lh n)) n x;
      - `tao_law_mass`: total mass 1;
      - **`Q_eq_tao`**, **`tao_L2_mass_tendsto`**: 3^n Σ_x P(Syrac ≡ x)² → ∞.
      - Peak 3.90 GB, close to the cap. Do not add imports.
    - Replay: standard axioms only; leanchecker exit 0 on both files.
    - Audit:
      - `e221_tao_link_audit.py`: exact, random rational weights, n ≤ 3. Wrong variants differ: flipped index (X-law) and 2 in place of 2⁻¹. ser_reduce is checked 200 times. Geom word sums converge from below.
      - Kernel (`ETaoAudit.lean`): Tao's mod-9 table is computed from the series; the wrong variant differs.
      - Fresh agent: no defect. Caveat: Lean has no probability space. "This product-pmf word sum = P(Syrac ≡ x mod 3^n)" is a modelling step, checked by Monte Carlo of the actual series (n ≤ 4).
  - **PRIOR ART, found this session (CORRECTION).** El Jaouhari's Lean project, at the commit we replayed on 2026-12-18 (e4a195f, dated 2026-11-11), already contains:
    - `collisionEnergy_linear` + `atom_floor`. Here collisionEnergy n = (2/3)·Q_n exactly: atomMass = (syracuseLaw n r).toReal, and syracuseLaw is identified with Tao's syracPMF. The result is (2/3)Q_n ≥ 10/9 + (4c/9)(n−1) for some c > 0, i.e. **linear growth**. This is item (2), proved via Tao's mixing.
    - `model_not_memLp_two`: no density of `unitDensityMeasure` (the Syracuse measure on the 3-adic units, cylinders = syracuseLaw) is in L²(unitHaar). That is the **measure form E9**.

    Our notes (phase_diagram "They leave c_k → ∞ open. Our endpoint theorem … proves it") referred to Pratiher only and missed this. Our headline is therefore NOT new as a result. Its value is a short, mixing-free proof, plus the explicit series formalization.

    Status of the check: kernel replay of those modules passed on 2026-12-18 (`experiments/lean/eljaouhari_audit/leanchecker_390.txt`: DensityEnergy, DensityRegularity, AtomFloorBridge, OffsetLaws OK), and the static scan found no sorry/axiom. The direct `#print axioms` on these four theorems (`PriorArtCheck.lean`) could NOT run: the build artifacts were deleted, and the disk is at 97% (8 GB free), too little to rebuild (Mathlib cache plus 3836 jobs).
  - Items 2 and E9: done by prior art, as above. A mixing-free E9 would mean porting the E-chain (≈1500 lines) to their older toolchain (v4.30.0-rc2, Mathlib 5450b53) and rebuilding there. **Blocked on disk space.** Alternatively, build 3-adic Haar + infinitePi in our project; the memory risk is high, since builds already peak at 3.9 GB.
  - **Item 4, E7g: LEAN** (`EGen.lean`).
    - Theorems: `generic_unbounded` (standard axioms, leanchecker exit 0, peak 3.47 GB) and `headline_from_generic`, the Pfold instance with δ = 0, which re-derives Q_unbounded and shows the hypotheses are satisfiable.
    - Kernel audit (`EGenAudit.lean`): dropping multiplicity is false. With U135 (L = 6, mass 1, A₂ = 1), Q₁ = Q₂ = Q₃ = 3.
    - Fresh agent: statement faithful, and the multiplicity hypothesis is weaker than the paper's. Non-Pfold families satisfy all hypotheses, e.g. ½δ₁ + ½Geom(½) folded, Geom(1/3) folded, and a split Pfold that needs δ_n > 0, summable. Dropping a single hypothesis:
      - A₂/δ: false; a rigorous counterexample with ½ uniform + ½ Pfold gives Q ≤ 20.9;
      - P ≥ 0: false; a signed dipole;
      - mass 1: numerically false;
      - compatibility or summability: the conclusion **survives**.
    - **DRAFT strengthening (agent; not yet in Lean).** Apply E4g and E6g to the single data (L(n+1), P(n+1)) at all levels m ≤ n+1, with c = 3p²K. Then Q_{m+1} ≥ (A₂ − c)Q_m + cK, so Q_{n+1} ≥ F − (F−1)(1−c)^{n+1} with F ≥ cK/(δ_n + c) → K. Unboundedness therefore needs only P ≥ 0, mass 1, multiplicity and δ_n → 0: no compatibility and no summability. Compatibility (E3) is still what makes Q a single monotone sequence (Q_mono). Paper fix: E7g's δ_n ≥ 0 is now stated explicitly.

- 2026-12-19, director's orders (8) (Bet 2′ Theorem A). Details are in `bet2prime_outline.md` §5 audit note and §5b, and in `bet2prime_lean_plan.md`.
  - Rule added: grep El Jaouhari's repo and Pratiher before any Lean target. For the Theorem A chain the grep found **none** (logged in the plan).
  - 1a clean. 1b no prior art. 1c reduced to Lemma D (CONJ).
  - Item 2 plan: A0–A11, BetT1 first.
  - No Lean was written this session.

- 2026-12-21 (Linux compute box). **BetParity: LEAN.**
  - Theorems: `two_pow_mod_three`, `gbrg_parity_orth`, `offd_parity_split`, `Xg_parity_split`. For g ≡ 2 mod 3, branches of different letter parity are orthogonal, so X_n splits into even and odd parts.
  - Replay (`lean_replay.sh`): standard axioms, no sorry, leanchecker exit 0. Prior-art grep (EJ e4a195f, Pratiher): none.
  - Audit: e268 exact mirror, 0 failures; non-vacuous (2112 nonzero same-parity terms); wrong variant g ≡ 1 mod 3 fails. Fresh agent: no defect; hg is necessary (Lean counterexample g = 1). Scope: finite alphabet [0, L).
  - **Next lemma: the twist lemma.** For b = a + 2c, Σ_x gbrg_a·gbrg_b = P_aP_b·Σ_y syrg(y)·syrg(T_{2c} y), T_{2c}(y) = (g^{2c}(1+3y) mod 3^{n+1} − 1)/3 (via `branch_sum_g`). It is the elementary core of the Poisson identity (l2_geometry §1).
- 2026-12-21 (same day, user "go ahead"). **BetTwist: LEAN.**
  - Theorems: `sq_mod_three`, `shift_residue`, `valid_shift`, `gbrg_shift`, `cross_twist`. For 3 ∤ g, the cross term between letter branches a and a+2c equals P(a)P(a+2c)·Σ_y syrg_n(y)·syrg_n(T_c y), with 1+3T_c(y) ≡ g^{2c}(1+3y) mod 3^{n+1}.
  - Replay PASSED. Prior-art grep: EJ's "twist" (`tiltedWordWeight_twist`) is an unrelated word-weight identity, so none.
  - Audit: e269 exact, 2940 checks, 0 failures; 1974 nonzero lag>0 terms; wrong variants (g^c twist, odd lag) mismatch 966 and 2100 times.
  - Fresh-agent statement audit: no defect; c = 0 gives T_0 = id on y < 3^n (proved in scratch Lean).
    - Mirror fixes: docstring (P is nonzero beyond L, as in Lean); the odd-lag wrong variant is TRUE for g ≡ 1 mod 3, so it is now counted for g ≡ 2 mod 3 only. Rerun PASSED.
  - **Next lemma: the elementary finite Poisson identity** (precise form from the audit; checked 60/60 in Python):
    for g ≡ 2 mod 3, Q_{n+1} = 3^{n+1}[w_0·C_n(0) + 2Σ_{1≤c<L/2} w_c·C_n(c)], with w_c = Σ_{a<L, a+2c<L} P_aP_{a+2c} (truncated at L), C_n(c) = Σ_y syrg(y)·syrg(T_c y), 3^n C_n(0) = Q_n.
    - g ≡ 2 mod 3 is needed (for g ≡ 1 mod 3 odd lags contribute).
    - Assembles `Q_expansion_g` + `Xg_parity_split` + `cross_twist`. The infinite-letter limit is a separate step (as in `BetKinf`).
- 2026-12-21 (user "go ahead"). **BetPoissonElem: LEAN.**
  - Theorems: `pair_term`, `Q_twist_expansion`, `twist_zero`, `C_zero`. For g ≡ 2 mod 3 and any finite alphabet [0, L) with any real P: Q_{n+1} = 3^{n+1}Σ_{a,b<L}[a≡b (2)]P_aP_b·C_n(|a−b|/2), and 3^n C_n(0) = Q_n.
  - Replay PASSED. Prior-art grep: none (the affine pair operator in `PairRec`/`lq_3adic` §9 is ours and is the closure family, not this identity).
  - Audit: e270 exact, 144 checks, 0 failures; wrong variants (no parity / g ≡ 1 mod 3 / lag (a+b)/2) fail 72, 4 and 28 times.
  - Fresh agent: no defect. It independently checked that elementary side = e260 Fourier side = direct Q to 4e−15 (g ∈ {2, 5, 8, 26, 80}, θ ∈ {½, 0.6}, n ≤ 4), and per-lag Plancherel C(c) = N^{−1}Σ|κ̂|²e(ξcℓ/N) to 1.4e−15.
  - Scope: the finite-alphabet step only. The infinite geometric letter sum and the Plancherel step stay PROVED (paper) + VERIFIED.
  - **Next lemmas:** (1) the per-lag Plancherel C_n(c) = N^{−1}Σ_ξ|κ̂(ξ)|²e(ξcℓ/N) (finite DFT; reuse EJ `tao_dft_bilinear_parseval` ideas); (2) the infinite-letter limit (BetKinf pattern). Together they give the Poisson identity in Lean.
- 2026-12-21. **BetGrowth: LEAN.**
  - Theorem `Q_succ_le`: Q_{n+1} ≤ 3((ΣP_even)² + (ΣP_odd)²)Q_n for g ≡ 2 mod 3, P ≥ 0, any finite L. Also `gw_sum`, `sq_split`, `class_cs`.
  - Replay PASSED; prior-art grep none (EJ collision bounds are g = 2 word-cost bounds).
  - Audit: e271, 108 exact checks, 0 violations; equality at g ≡ −1 (sharp, VERIFIED); wrong variants fail. Fresh agent: no defect; the bound is on the Q ratio only, not λ_k.
  - **Next lemma (route to the full Poisson identity without ZMod DFT, l2_geometry §7.10):** `twist_comp` T_{c+1} = T ∘ T_c on [0, 3^n), T a permutation; then the finite Pythagoras form Q_{n+1} = 3^{n+1}(‖Σ_i P_{2i}U^i f‖² + ‖Σ_i P_{2i+1}U^i f‖²).
- 2026-12-21: **DONE** `BetTwistPerm` (twist_comp, twist_iter, sum_twist: T_c permutes the level) and `BetPythagoras` (autocorr, Q_pythagoras). Both replay PASSED; audits e274, e275; fresh-agent audits.
  - **Next lemma:** geometric specialization. With P(a) = (1−θ)θ^{a−1} for 1 ≤ a < L and P(0) = 0, show ψ₁ = (1−θ)·φ_{⌊L/2⌋} and ψ₀ = (1−θ)θ·φ_{⌊(L−1)/2⌋}∘T_1, where φ_m = Σ_{i<m} θ^{2i} U^i f. Hence Q_{n+1} = 3^{n+1}(1−θ)²(‖φ_{⌊L/2⌋}‖² + θ²‖φ_{⌊(L−1)/2⌋}‖²) (finite resolvent form); then the L → ∞ limit (BetKinf).
- 2026-12-21: **DONE** `BetGeomRes` (finite resolvent form) and `BetGeomResInf.QgInf_geom_resolvent` (infinite geometric law: QgInf_{n+1} = 3^{n+1}(1+θ²)‖O_∞‖²); `BetBarrier.QgInf_barrier` (g ≡ −1 mod 3^{n+1}: QgInf_{n+1} = 3(1+θ²)/(1+θ)²·QgInf_n; audit in progress).
  - **Next lemma: the layer product law in Lean, via the resolvent** (l2_geometry §7.12):
    - (a) twist reduction: T^{(n+1)}_c(y) mod 3^n = T^{(n)}_c(y mod 3^n);
    - (b) marginal: lawInf_n(z) = Σ_{y<3^{n+1}, y≡z mod 3^n} lawInf_{n+1}(y) (cf. BetAE.marg);
    - (c) split f_{n+1} = ⅓π*f_n + h with h ⊥ lifts. Both pieces are U-invariant, so δ_{n+1} = 3^{n+1}‖h‖² and δ_{n+2} = 3^{n+2}(1+θ²)‖O_∞(h)‖².
- 2026-12-21 (director's orders 18, item 1). **BetOverlap: LEAN.**
  - Main theorem `D2_exceptional`: ∃ z ∈ ℤ₃ with z³ + z² + 3 = 0, ‖z − 2‖ < 1, and QgInf(z.appr n) → ∞ for every θ ∈ (½, 0.501]. It is the first proved point of B = {Q unbounded} above ½ off the barrier tower.
  - Chain: `serg_pair` (exact length-3 rewrite) → `blk_pair` / `sq_sum_ge` → `Qgm_overlap` (Q_{n+3} ≥ KD2·Q_n) → `QgInf_overlap` → `KD2_gt_one` → `exists_D2` (Hensel) → `appr_*`.
  - Replay PASSED: compile; standard axioms for D2_exceptional, QgInf_overlap, Qgm_overlap, serg_pair, KD2_gt_one, exists_D2; no sorry; leanchecker.
  - Prior-art grep: none. EJ collision files are g = 2 upper bounds; Pratiher has no algebraic g.
  - Audit (e292):
    - the rewrite holds at D2, 0/1400 failures; wrong variants (unequal totals, g = 2) fail 1400/1400;
    - the exact-fraction block bound holds;
    - the KD2 values are recorded, and Lean accepts the wrong variant `KD2 (6/10) < 1`.
  - Fresh-agent statement attack: faithful, no defect. Details in overlap_locus.md §1.
  - Scope: LEAN covers θ ≤ 0.501 only. (½, 0.51512) is computer-assisted (e290 plus an independent Sturm count), not LEAN.
  - **Next lemma:** the E1 instance (g² + g + 3 = 0, pair (1,2,c+1) ~ (3,1,c)) through the same `QgInf_overlap` template with the prefixes changed. The certified range would be up to θ ≈ 0.52 with an L = 4 constant, so a larger Lean range.
- 2026-12-21 (orders 19, item H). **BetHeight: LEAN** (`root_sep`, `root_sep_eq`, `Gz_sub_dvd`, `pow_lt_of_dvd`).
  - Statement: overlap roots z of pairs of length k and total A satisfy 3^e ∣ z − 2 ⇒ 3^e < 3^k 2^A.
  - Separation.lean was added to the lakefile roots, unchanged.
  - Replay PASSED. Prior-art grep: none. Audit e296. Fresh-agent attack: HOLDS.
  - Next lemma: the E1 instance of BetOverlap (unchanged plan).
- 2026-12-21. **DONE: E1 instance** `BetOverlap.E1_exceptional` (θ ≤ 101/200). Replay PASSED; audit e300.
  - **Next lemma:** an L = 4 block version of `Qgm_overlap`. It would lift the D2/E1 Lean ranges toward the window certificates (E1 up to 0.5199), and needs the class-merging bound for 4-blocks with several coinciding pairs.
- 2026-12-22. **BetOverlapFam: LEAN.**
  - Main theorem `E1_exceptional_fam`: ∃ z ∈ ℤ₃ with z² + z + 3 = 0, ‖z − 2‖ < 1, and Q_n(z) → ∞ for every θ ∈ (½, **511/1000**]. The previous range was 101/200.
  - Chain:
    - `Qgm_overlap_fam`: the family overlap bound for any finite index set of colliding block pairs, Q_{n+3} ≥ 27((ΣP²)³ + 2Σ_k w(p k)w(q k))Q_n.
    - `blk_E1`: the shifted pairs (1+j, 2, c+1) ~ (3+j, 1, c), from h^j × the E1 relation.
    - `QgInf_E1fam`: the infinite geometric law, with j < 6, c < 9 and the diagonal truncated at 14 letters.
    - `KF_mono`, `lbI_le`, `cert1`–`cert3`: three exact interval certificates on [½, 0.507], [0.507, 0.51] and [0.51, 0.511], giving `KF_gt_one`.
  - Replay PASSED: compile; standard axioms for E1_exceptional_fam, Qgm_overlap_fam, QgInf_E1fam, KF_gt_one and blk_E1; no sorry; leanchecker.
  - Prior-art grep: none. The EJ hits ("stopping", "coherence") are generic Tao-renewal files with no algebraic g.
  - Audit (e339, exact fractions):
    - the block identity holds at E1 (0 mismatches at n = 1, 2) and fails at g = 2 (216 and 648 mismatches);
    - Q_{n+3} ≥ KF·Q_n holds for n ≤ 3 at θ ∈ {0.51, 0.511}; the wrong variant (pair term ×1000) violates it;
    - the wrong certificate on [0.511, 0.5125] gives 0.9889 < 1, and **Lean rejects it** (the goal reduces to False);
    - KF(Pgeo 0.5125) = 0.996 < 1.
  - Fresh-agent statement attack: **HOLDS**.
    - QgInf(z.appr n) is the intended level-n L² mass.
    - hrel ⟺ (g−1)(g²+g+3) ≡ 0, so the proof does not apply to generic g.
    - Pgeo is a probability law; disjointness and injectivity are discharged correctly.
    - The method's limit for this family is ≈ 0.51197.
  - Scope: a single point and a narrow range (numerical θ_c(E1) ≈ 0.564). It says nothing about Lemma D.
  - Infrastructure: `run_capped.sh --nodata` (Lean only) skips RLIMIT_DATA, under which Lean's pthread_create fails; the RSS watchdog stays on. `lean_replay.sh` uses it.
  - **Next lemma:** an L = 4 block version (several coinciding pairs per 4-block), or the per-lag Plancherel step of the Poisson identity.
- 2026-12-22. **BetPlancherel: LEAN.**
  - `autocorr_plancherel`: on ZMod N, Σ_j f(j)f(j+s) = N⁻¹Σ_k 𝓕f(k)𝓕f(−k)e(ks/N) for real f (Mathlib `ZMod.dft`).
  - `C_plancherel`: the twisted autocorrelation C_n(c) of `BetPoissonElem` equals N⁻¹Σ_k 𝓕κ(k)𝓕κ(−k)e(k·c·s/N) for any ι that bijects [0, 3^n) onto ZMod 3^n and conjugates T_c to the shift by c·s, with κ∘ι = syrg_n. `char_sum` is the orthogonality step.
  - Replay PASSED.
  - Prior-art grep: EJ has a generic bilinear Parseval (`tao_dft_bilinear_parseval`) but not the per-lag form; ours is independent, with no import.
  - Audit e344:
    - the discrete log ι(y) = log₄(1+3y), s = log₄g², meets all hypotheses (390 exact checks, 0 failures; the wrong s + 1 fails);
    - the identity holds to 6e−41 (mpmath);
    - the wrong variants (no 1/N, 𝓕², shifted phase) fail.
  - Fresh-agent attack: **HOLDS**.
    - The hypotheses are jointly satisfiable and the normalization matches the paper (assembled with `Q_twist_expansion` it reproduces Q_{n+1} to 1e−15; prefactor 3·(1−θ)/(1+θ) = A₂).
    - Content is modest: reindexing plus textbook Plancherel. The `twist < 3^n` conjunct is redundant.
    - The weight is symmetric in k, so a sign-flip variant would pass; the shifted-phase variant is the meaningful one.
  - **Next lemma:** existence of ι. 4 generates the units ≡ 1 mod 3 in (ℤ/3^{n+1})^× (order 3^n, LTE), giving the discrete-log bijection with ι∘T_c = ι + c·log₄g². Then the Lean Fourier form of the finite-letter Poisson identity.
- 2026-12-22. **BetDlog: LEAN.**
  - `order_four`: ord(4 mod 3^{n+1}) = 3^n, via `four_pow_three_pow`: 4^{3^m} = 1 + 3^{m+1}u with u ≡ 1 mod 3.
  - `exists_dlog` / `dl` / `iota`: the discrete log y ↦ log₄(1+3y) ∈ ZMod 3^n. It is injective on [0, 3^n) (`iota_inj`) and onto (`iota_surj`); the proof counts the images of j ↦ 4^j and t ↦ 1+3t.
  - `twist_spec`, `exists_iota`: ι(T_c y) = ι(y) + c·log₄g² for g ≡ 2 mod 3.
  - **`C_plancherel_dlog`: the per-lag Plancherel for C_n(c), unconditional.** The conclusion includes the twist clause, which pins s = log₄g²; review fix, since without it s was pinned only up to sign.
  - Replay PASSED.
  - Prior-art grep: found EJ `orderOf_two_ternary` (ord 2 = 2·3^q mod 3^{q+1}), which implies `order_four`; our proof is independent, with no import. The discrete-log bijection, the twist conjugation and the Plancherel step are not in EJ.
  - Audit:
    - e346: ord 4 = 3^n for n ≤ 11 (exact); the wrong variant (10 = 1 + 9, order 3^{n−1}) fails;
    - e344: the hypotheses hold for the real discrete log.
  - Fresh agent: **HOLDS**. κ is pinned (ι is concrete and onto); s is forced by the twist clause (c = 1, y = 0); conventions match; n = 0 is trivial. g % 3 = 2 is stronger than needed (3 ∤ g suffices).
  - **Next lemma:** assemble the Lean Fourier form of the finite-letter Poisson identity: `Q_twist_expansion` + `C_plancherel_dlog` gives Q_{n+1} = 3^{n+1}N⁻¹Σ_{a,b}[a≡b(2)]P_aP_b Σ_k|𝓕κ(k)|²e(k·lag·s/N). Then the geometric-letter limit (BetKinf pattern), which gives W_θ.
- 2026-12-22. **BetPoisson: LEAN.** The full Poisson identity (l2_geometry §1).
  - **`QgInf_poisson`**: g ≡ 2 mod 3, 0 ≤ θ < 1, infinite geometric letters: Q_{n+1} = Σ_k W_θ(e(kℓ/3^n))·|𝓕κ(k)|², with W_θ(z) = 3(1−θ)²(1+θ²)/|1−θ²z|².
  - `W_eq` (W_θ = A₂ × Poisson kernel of radius θ²), `parseval_kap` (Σ_k|𝓕κ(k)|² = Q_n), `Q_fourier` (finite-letter form, arbitrary weights).
  - κ and ℓ are explicit: `unlog_spec` (1+3y = 4^x) and `four_pow_ell` (4^ℓ = g²).
  - Route: the planned letter limit was not needed. `QgInf_geom_resolvent` has it already; the odd-letter vector solves o(j) = (1−θ)κ(j) + θ²o(j+ℓ) (`Oinf_rec`), which the DFT diagonalizes.
  - Replay PASSED. Prior-art grep (EJ: poisson, discrete log, resolvent): none; Pratiher: g = 2 recursion only, per our notes (§8.6), not re-read.
  - Audit e347: 0 failures. Identity to 2.4e−15 (θ = 0.3 to 0.8, six g, n ≤ 6); wrong variants fail (radius θ, ℓ+1, no 1−θ⁴, raw coordinates, no parity, no 1/N).
    - Raw coordinates tie exactly when 3ℓ ≡ 0 mod N: the log shift by N/3 is the raw shift by N/3 (checked exactly, n ≤ 7). The first audit run flagged this tie as a failure; it is a vacuous case of the variant.
  - Fresh agent: **HOLDS** (own numerics ≤ 3e−15, θ from 0 to 0.99). Wording nits fixed.
  - Scope: a formalization of a known paper identity. It says nothing new about Lemma D.
  - **Next lemma:** the layer form, Σ_{3∤k}|𝓕κ(k)|² = Q_n − Q_{n−1}, and λ_n as the W_θ-average over 3∤k (grep `BetLayer*` first).
- 2026-12-22. **BetArPoly: LEAN** (coarse Theorem A_r, step R1; plan in `paper/bet2prime_Ar_lean_plan.md`).
  - On a coset B = {h ≡ h₀ mod 3^c}, with Y′ = formal derivative (`Ydh`):
    - `Uq_cast`: the difference quotient of D = Y_E − Y_F is ≡ Y′_E(h₀) − Y′_F(h₀) mod 3^c;
    - `Ydh_trunc`: this depends only on the first c exponents;
    - `coarse_card`: if v₃ of the derivative difference is k < c, there are ≤ 3^k roots mod 3^m in B;
    - `coarse_const` and `coarse_no_collision`: if the derivatives agree mod 3^c, D is constant mod 3^{2c} on B, so there is no collision at levels ≥ c+1 when D(h₀) ≢ 0 mod 3^{c+1}.
  - Polynomial only (no exp/log). It generalizes T1/T2 to any depth, with a coarser charge than the paper's A_r.
  - Replay PASSED. Prior-art grep (EJ: derivative / difference quotient): none.
  - Audit: e350 brute force (2500 pairs, 0 failures; the wrong variants 3^{k−1} and U mod 3^r fail); e349 (f′ ≥ f, recursion = brute force to 4e−16).
  - Fresh agent: **HOLDS** (the bound is attained, wrong variants fail). One docstring overclaim fixed; the glue it named is logged as plan item R3′.
  - **Next lemma:** R2, the r-block split and charged Cauchy–Schwarz (generalize `BetCS.col_T3_le`).
- 2026-12-22. **BetArBlock + BetArAvg: LEAN. Coarse Theorem A_r, finite averaged form** (plan R2–R4).
  - **`thmAr_finite`**: c ≥ 1, h₀ ≡ 2 mod 3, letters < K with P ≥ 0, ΣP ≤ 1. If ρ = 3ΣP² + 3^{c+1}·w_ch < 1, the average of Q_m over the coset h ≡ h₀ mod 3^c is ≤ 3^{2c}/(1−ρ) for all m ≥ c.
  - Chain:
    - `Yh_full`, `Dh_full`: the block/tail split.
    - `Bk_le`: pointwise r-block Cauchy–Schwarz.
    - `XH_blocks`.
    - `SB_fibre`: coset fibres.
    - `SB_col_nonch`: non-charged pairs have ≤ 3^c colliding residues (BetArPoly).
    - `SB_Bk_ch`.
    - `SBQ_rec`: S_{c+t+1} ≤ 9ΣP²S_{c+t} + 3^{c+t+1}(w_ch 3^{c+1}S_t/3^t + 3^c).
    - `lag_bounded`.
  - Replay PASSED (both modules).
  - Audit e351:
    - SBQ_rec holds exactly in 24 cases; the wrong variant without the constant is violated 14/24;
    - 3^{c+1}·w_ch (Lean definition) = e349 f′ to 4e−16;
    - the conclusion holds on an instance.
  - Fresh agent: **HOLDS**.
    - SB covers 3^{m−c} residues; w_ch depends only on h₀ mod 3^c;
    - coarse charge ⊇ paper charge (3000 pairs);
    - at θ = 0.502, c = 3 the Lean definitions give 81·w_ch = 0.002938 on g₀ ∈ {5, 14, 23}, so ρ = 0.99761;
    - at θ = ½ the averages grow, so the hypothesis does real work.
  - Scope: finite letters, one coset, finite averaged form. R5 (K → ∞), R6 (the Lean certificate ρ < 1 at θ = 251/500) and R7 (a.e.) remain.
  - **Next:** R6. Kernel-feasibility test of a table-checked certificate (`decide +kernel`) is under way.
- 2026-12-22. **BetArTrunc + BetArCertK + BetArCert + BetArInf: LEAN. Coarse Theorem A_4 instance at θ = 251/500** (plan R5–R7).
  - `BetArInf.thmAr_502_inf`: for g₀ ∈ {5, 14, 23} and m ≥ 3, (Σ_{g<3^m, g≡g₀ (27)} QgInf g (Pgeo θ) m)/3^(m−3) ≤ 3^6/δ, δ = 1.7196e−3. `BetArInf.ae_502`: the finite Markov form.
  - Structure: the general theorem `thmAr_finite` (proved) reduces boundedness to ρ = 3ΣP² + 81·w_ch < 1. `w_ch` is bounded by a finite integer sum (`wch_geo_trunc` tail, `Pgeo_le_Qw` rounding up, `wch_eq`, `nat_trunc`), and the kernel checks that sum (`nat_total` from K1–K3, then K4).
  - Lessons: `decide +kernel` memory grows within a declaration (a 2.25M-step check went over 14 GB), so split into chunks. Keep the slow kernel file free of Mathlib and put the assembly in a separate module (11 min per rebuild otherwise). `lean_replay.sh` now accepts "does not depend on any axioms".
  - Replay PASSED for all four modules. Audit e353. Fresh agent: HOLDS.
- 2026-12-22. **BetJet: LEAN** (collision jets at −1, parity law; half_ae_lq.md §7 claim 1, equal-length/finite-level/integer-h scope).
  - `Dh_sub_Dh_neg_one`, `parity_val_exact` (v₃(D(−1)) = J), `parity_law_neg_one`, `parity_law_shell` (3^s ∣ h+1, N ≤ min(n,s): 3^N ∣ D(h) ⟺ first N partial-sum parities agree).
  - Replay PASSED. Audit e359. Fresh agent: HOLDS. Prior-art grep: none (El Jaouhari: multiplier 2 hard-coded; Pratiher: g = 2).
  - **Next:** claim 2, the shell valuation law (v₃(D(h)) ≥ min_k v₃(T_k) + ks, with equality when the minimum is unique) for polynomials.
- 2026-12-22. **BetJetShell: LEAN** (shell valuation law: `Dh_taylor`, `shell_lower`, `shell_exact`). Replay PASSED; audit e370; fresh agent HOLDS. **Next:** an elementary root count mod 3^n for claims 3–4, without Weierstrass preparation.
- 2026-12-22. **BetLayerFourier + BetLayerPoisson: LEAN.** The layer form of the Poisson identity (l2_geometry §1, §6).
  - `BetLayerFourier.layer_parseval`: Σ_{k ∈ ZMod 3^{n+1}, 3∤k}|𝓕κ_{n+1}(k)|² = Q_{n+1} − Q_n; `low_parseval`: the 3∣k part is Q_n.
    - Route: κ_{n+1} = hk + lk (new layer read through the discrete log, plus the lift). 𝓕lk vanishes on 3∤k
      (`ft_lk_zero`: invariance under the log-shift by 3^n). 𝓕hk vanishes on 3∣k (`ft_hk_zero`: those characters
      factor through reduction, `iota_red`, then `hv_orth`). Finish with Parseval and `delta_layer`.
    - Coordinate-generic: it holds in any reduction-compatible coordinates (raw y included). The docstring says so.
  - `BetLayerPoisson.layer_poisson`: δ_{n+2} = Σ_{3∤k} W_θ(e(kℓ/3^{n+1}))·|𝓕κ_{n+1}(k)|².
    - `layer_quotient`: when δ_{n+1} ≠ 0 (not proved), λ_{n+1} is the |𝓕κ_{n+1}|²-weighted W_θ-average over 3∤k.
    - Route: `delta_layer_succ`, plus `Ov_rec` (the resolvent recursion of O on any vector), diagonalized by
      `ft_resolvent` in log coordinates. Here the discrete log is genuinely needed.
    - The BetLayerProduct docstring line "VERIFIED (e282), not Lean" has a visible UPDATE line.
  - Replay PASSED (BetLayerFourier, BetLayerPoisson, BetLayerProduct).
  - Prior-art grep (EJ: parseval, dft, 𝓕, discrete log): EJ `ConductorFrequency` factors Tao's frequencies by
    3-powers; no layer split in discrete-log coordinates. Pratiher: not applicable (g = 2 recursion only, §8.6).
  - Audit e375: 0 failures.
    - Exact laws (fractions, 40-digit DFT): error 4e−39.
    - Infinite law (float): 5e−15 for the split; ≤ 2e−15 relative to Q for `layer_poisson`.
    - Wrong variants fail: 9∤k (error 3.09), random coordinates (5.48), Q_{n+1}−Q_{n−1}, ℓ+1 (≥ 7e−4), all k (≥ 1.45),
      raw coordinates for `layer_poisson` (≥ 2.6e−4).
    - Raw coordinates tie exactly when 3ℓ ≡ 0 mod N (W constant on the layer). The audit prints and excludes those cases.
  - Fresh agents, both **HOLDS WITH CAVEATS**: coordinate-genericity of the split; wording (ℓ modulus, the quotient
    as a corollary, special cases θ = 0 and ℓ ≡ 0). All fixed.
  - Scope: a formalization of known paper identities. It says nothing new about Lemma D.
  - **Next lemma:** Lemma CE (finite Fourier-slice identity, l2_geometry §7.8e / line 467). Grep EJ first.

- **2026-12-31: Lemma CE steps 1–2 LEAN.** `BetCEJet` (dual-number offset jet), `BetCESerg` (`inv_shift`, `serg_jet` on `BetWords.serg`), `BetCELog` (`four_pow_lin`, `dlog_lin`).
  - Replays PASSED; audits e468/e469; two fresh audits HOLDS WITH CAVEATS.
  - Prior-art grep (EJ: slice / derivative / DualNumber / ε²): none.
  - **Next lemma:** the CE assembly. Lift serg to 1+3Y in ZMod 3^{m+1}; prove dlog additivity via `BetDlog.pow_eq_iff`; define ζ; then L_t ≡ L₀ − 3^h tζ in `iota` coordinates; then the measure-level push-forward and the slice relabelling (step 3).
  - Reminder: CE restates the unnormalized class energy (review 2026-12-21). It is low priority unless a use for it appears.

### Plan: sup Q_n < ∞ ⇒ L² density in Lean (2026-12-31; after BetHaarZ3)
1. **Law of Y_x as a measure on ℤ₃.**
   - Letters ω ∈ ℕ^ℕ with `Measure.infinitePi` of the geometric law (PMF on ℕ, mass 1 by `BetMassGeo`).
   - Φ_x(ω) = Σ_i 3^i x^{−S_i(ω)} in ℤ₃. It converges because ‖3^i·unit‖ = 3^{−i} (non-archimedean summability).
   - Φ_x is continuous for the product of discrete topologies: the level-n residue depends on ω_0..ω_{n−1}. Hence measurable.
   - μ_x := map Φ_x.
2. **Cylinder law.** μ_x{y ≡ r mod 3^n} = lawInf x (Pgeo θ) n r. Compare with the finite-letter `syrg` and the BetKinf limit, or directly with cylinder sets of letters.
3. **Level densities.** f_n := Σ_r 3^n μ_x(cyl n r)·1_{cyl n r} ∈ L²(haar3), with ‖f_n‖² = Q_n, and ⟨f_m, f_n⟩ = Q_n for m ≥ n (marginal consistency, `lawInf_marg`). Hence ‖f_m − f_n‖² = Q_m − Q_n (Pythagoras).
4. **Limit.** If sup Q_n < ∞, then Q_n converges (monotone and bounded), (f_n) is Cauchy in L², and its limit is f ∈ L².
   - ∫_{cyl n r} f = μ_x(cyl n r).
   - Cylinders form a π-system generating the Borel sets of ℤ₃, so μ_x = f·haar3.
5. **Corollary with BetHaarZ3.** For haar3-a.e. x ≡ 5 mod 9, at θ = 251/500, μ_x has an L² density.
- Estimated size: 300–500 lines over several sessions. Step 1 is next.
- Prior-art grep before starting: EJ `UnitDensityLimit.lean` / `DensityGeometry.lean` (L¹ density limits on unitHaar) may contain a model for steps 3–4. Do not import; read for the approach only.

### 2026-12-31 status: L²-density plan, steps 1–5, all LEAN
- Steps 1–5 are done in BetLawZ3, BetLawMeas, BetACZ3, BetL2Z3 and BetHaar35.
- Instances:
  - θ = 3/5 and θ = 101/200: whole minus half;
  - θ = 251/500: x ≡ 5 mod 9.
- Next Lean candidates, in order:
  1. **θ = 0.501 whole minus half** (e384 certificate, depth 9, 27 cosets). This would put the a.e. L² density below the Theorem A limit θ* = 0.503973 on the whole minus half.
     - Cost: the depth-9 kernel certificate is far larger than BetArCertK (~11 min at depth 6). Scope the table size before starting.
     - Fallback: depth 7 with exact rationals (e384 part 1) for a θ between 0.501 and 0.5039.
  2. The other two thirds of the minus half at 251/500 (cosets 2 and 8 mod 9). These need A_r certificates there. The −1 coset (8 mod 9) is the hard one: grep outline §5b.
  3. Lemma CE assembly (low priority).
- 2026-12-31 (e480): **next candidate, coarse A_5 certificate for g ≡ 2 mod 9 at θ = 251/500** (3 classes mod 27, margins ≥ 1.46e−3).
  - Plan: copy BetArCertK → BetArCertK5 with 5-blocks: sig = (Y₅ mod 243, Y′₄ mod 81), states of 4-blocks = 81·27 = 2187.
  - K1 over [0,20]^5, chunked by the first two letters (441 chunks). Then the BetArCert assembly with c = 4.
  - Estimated kernel time: about 20× the A_4 build, so it may need a smaller letter cut (K = 16) if the tail bound allows.
  - The −1 coset (8 mod 9) is out of reach for the coarse method (e480).
- 2026-12-31: the A_5 certificate for 2 mod 9 is parked (LOG timing). Prerequisite: recursive bucket tables plus a real-side recursion lemma, so that K3 costs 21 × 2187 per coset instead of 21⁴ × 2187.

### 2027-01-01: E1 renewal port (plan `paper/e1_renewal_lean_plan.md`)
- R4 LEAN: `BetRenew.renewal_tendsto` (replay passed; audit `BetRenewAudit`; review HOLDS WITH CAVEATS).
- **Next lemma:** R1 `serg_append`: serg_{ℓ+n}(u ++ t) = A_u + 3^ℓ h^{T_u}·↑serg_n(t), plus tail injectivity.
  - Generalises `BetWords.serg_cons` and `serg_cons_eq_iff`.

### 2027-01-01: E1 renewal port complete
- `BetRenewE1Inf.E1_exceptional_renew`: Q_n(E1) → ∞ on (½, 11/20]. LEAN, review HOLDS.
- Modules: BetRenew, BetRenewSerg, BetRenewE1, BetRenewIneq, BetRenewTab (generated by e500), BetRenewE1Inf.
- Next Lean candidates:
  1. a larger window (12, 10) → 0.5599;
  2. the items in the 2026-12-31 list.
