# Workstream 0: formalize what we have (outline; started 2026-12-19)

Rules: QUEUE.md "Standard of truth". Labels: **LEAN** (counts: standard axioms, no sorry, leanchecker replay, statement audit), **DRAFT** (paper), **CONJ**.
Replay tool: `experiments/lean_replay.ps1 lean\File.lean thm1,thm2` (compile → axioms → forbidden-token scan → leanchecker).

## Status of earlier Lean files

The files written before 2026-12-19 have NOT had leanchecker replay or a statement audit: Doubling, ShiftHarnack, ThinParent, Carry, PairRec, etc. Under the new standard they are **pre-LEAN** until audited. They are re-audited only when a bet uses them.

## Bet 1: Endpoint theorem at θ = ½

**Target statement (finite level, uniform in n).** Let ν_n be the law of the Geom(½) Syracuse random variable mod 3^n, and Q_n := 3^n Σ_x ν_n(x)². Then Q_n → ∞ (it is nondecreasing and unbounded).

- The measure-theoretic corollary "μ_{1/2} has no L² density" follows by the easy direction: an L² density f gives Q_n ≤ ‖f‖₂² (Cauchy–Schwarz per cell). That limit step is proved separately (item E9).
- The "in L¹" half is Tao's Prop 1.14. It is SOURCED and is NOT a target. The Lean statement will say "not L²" only.

**Finite proof (DRAFT; it replaces the martingale/Fatou proof of l2_endpoint_note §3 at θ = ½).**
1. Fold the letters at level n+1: r ∈ {1..L}, with L = 2·3^n the order of 2 mod 3^{n+1}. The weights are P(r) = Σ_{a ≡ r (L)} p_a ≥ p_r, and the map is φ_r(y) = 2^{−r}(3y+1) mod 3^{n+1} for y mod 3^n.
2. ν_{n+1} = Σ_r P(r)·g_r, where g_r is the push-forward of ν_n by φ_r. Each g_r has mass 1, lives in the class 2^{−r} mod 3, and satisfies 3^{n+1}Σ g_r² = 3·Q_n (φ_r is injective).
3. Q_{n+1} = 3Q_n Σ_r P(r)² + X_n, where X_n := 3^{n+1} Σ_{r≠r′} P(r)P(r′) Σ_x g_r g_{r′} ≥ 0.
   - Since Σ_r P(r)² ≥ Σ_{a≤L} p_a² = (1 − 4^{−L})/3, we get Q_{n+1} ≥ (1 − 4^{−L})·Q_n + X_n.
4. Suppose Q_n ≤ C for all n. Then Σ_n X_n ≤ C + C·Σ_n 4^{−L_n} < ∞, so X_n → 0.
5. Fix K odd letters r₁ < … < r_K, all with images in B = {x ≡ 2 mod 3}, |B| = 3^n. Let G = Σ_i g_{r_i}.
   - Cauchy–Schwarz on B: K² = (Σ_B G)² ≤ 3^n·Σ_B G², so 3^{n+1}Σ G² ≥ 3K².
   - Expansion: 3^{n+1}Σ G² = Σ_i 3Q_n + cross terms ≤ 3KC + K²·X_n/p_min².
   - Once n is large enough that X_n ≤ p_min², this gives 3K² ≤ 3KC + K², i.e. K ≤ 1.5C. Taking K = ⌊1.5C⌋ + 1 is a contradiction. ∎
- Bonus (DRAFT, not yet checked): choosing K adaptively gives X_n ≥ c·16^{−Q_n}, hence Q_n ≥ c′·log n unconditionally.

**Lemma outline (one lemma per session).**
- E1. Library: sums over residues mod 3^n; lift (fibre) decomposition Σ_{x<3^{n+1}} f = Σ_{x<3^n} Σ_{j<3} f(x + j·3^n); additivity, scaling, positivity. **LEAN (2026-12-19).**
- E2. Library: φ_r at finite level.
  - It is well defined on residues: it depends only on y mod 3^n.
  - It is injective, and its image is exactly the class 2^{−r} mod 3.
  - Includes 2^{−1} mod 3^m = (3^m + 1)/2.
- E3. Library: folded geometric weights P_n(r) (rational), the law ν_n by recursion, ν_n ≥ 0, total mass 1. Statement audit: `#eval` against e41 for n ≤ 4.
- E4. Push-forward g_r: mass, support, and the square-sum identity (injectivity).
- E5. The Q-expansion with X_n ≥ 0, and the diagonal bound Σ P² ≥ (1 − 4^{−L})/3.
- E6. Abstract Cauchy–Schwarz counting lemma on a finite set (K functions in a ball of one third of the size).
- E7. Assembly: ∀ C, ∃ n, Q_n > C. **Main theorem.**
- E8. Bonus: the quantitative log n bound.
- E9. Limit step (L² density ⇒ Q_n bounded). It needs measure theory: Mathlib, or a separately stated finite version. Decide when reached; the memory cap applies.

**Kill criteria.**
- Stop and report if E3's `#eval` disagrees with e41.
- Stop and report if step 3's diagonal bound fails, or if the assembly needs an estimate that is not in the outline.

## Bet 2 (queued behind Bet 1): (D) dimension formula. Claim 2′ finite-group core first (ShiftChain/Carry exist, pre-LEAN), then the multiscale assembly.
## Bet 3: exact dimensionality.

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

