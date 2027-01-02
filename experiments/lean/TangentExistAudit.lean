import TangentExist
import TangentSplitCorExist

/-!
# Statement audit for `TangentExist`

* `exists_minimal_all` : combined with `TangentSplitCorExist.exists_minimal`, minimal base-`q` tangent
  pairs of order `k` exist for every `q ≥ 2` and every `k`, so Corollary II.6.2
  (`TangentSplitCor.minimal_no_split`) is non-vacuous for every `(q, k)`.
* `exists_pair_q1` : the pigeonhole also works in base `q = 1` (equal weights).
* Wrong variant that must fail: base `q = 0` (the hypothesis `1 ≤ q` of `exists_pair_span` / `trim`
  cannot be dropped): there is no base-0 tangent pair of order 1 (`no_pair_q0`), so
  `exists_pair_span 0 1` would be false.
* Wrong variant of `trim`: without "some level differs" the conclusion fails (`trim_needs_ne`: with
  `x = y` no window is a tangent pair, although every other hypothesis holds).
-/

namespace TangentExistAudit

open Finset TangentPair TangentExist

theorem exists_minimal_all (q k : ℕ) (hq : 2 ≤ q) :
    ∃ t x y, TangentSplitCor.IsMinimal q k t x y :=
  TangentSplitCorExist.exists_minimal q k (exists_pair q k hq)

theorem exists_pair_q1 (k : ℕ) : ∃ t x y, IsTangentPair 1 k t x y := by
  obtain ⟨t, x, y, h, -, -⟩ := exists_pair_span 1 k le_rfl
  exact ⟨t, x, y, h⟩

/-- In base 0 only level 0 carries weight. -/
theorem T_q0 (t : ℕ) (x y : ℕ → ℕ) (j : ℕ) :
    T 0 t x y j = (-1) ^ (x 0) * ((x 0).choose j : ℤ) - (-1) ^ (y 0) * ((y 0).choose j : ℤ) := by
  unfold T
  rw [sum_range_succ']
  simp

/-- **Wrong variant (must fail):** no base-0 tangent pair of order 1 exists. -/
theorem no_pair_q0 : ¬ ∃ t x y, IsTangentPair 0 1 t x y := by
  rintro ⟨t, x, y, h⟩
  have h0 := h.tang 0 (by norm_num)
  have h1 := h.tang 1 le_rfl
  rw [T_q0] at h0 h1
  have hne := h.ne0
  rcases Nat.even_or_odd (x 0) with hx | hx <;> rcases Nat.even_or_odd (y 0) with hy | hy <;>
    simp [hx.neg_one_pow, hy.neg_one_pow] at h0 h1 <;> omega

theorem exists_pair_span_false_q0 :
    ¬ (∃ t x y, IsTangentPair 0 1 t x y ∧ t + 1 ≤ Lk 1 ∧ max (x t) (y t) < 2 * Mk 0 1 * Lk 1) :=
  fun ⟨t, x, y, h, _⟩ => no_pair_q0 ⟨t, x, y, h⟩

/-- **Wrong variant of `trim`:** dropping "some level differs" — with `x = y` all other hypotheses
hold, yet no window `[a, b]` is a tangent pair. -/
theorem trim_needs_ne (q k t : ℕ) (x : ℕ → ℕ) :
    (∀ j ≤ k, T q t x x j = 0) ∧
      ¬ ∃ a b, a ≤ b ∧ b ≤ t ∧ IsTangentPair q k (b - a) (fun i => x (a + i)) (fun i => x (a + i)) := by
  refine ⟨fun j _ => by simp [T], ?_⟩
  rintro ⟨a, b, -, -, h⟩
  exact h.ne0 rfl

end TangentExistAudit
