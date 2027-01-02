import TangentPair

/-!
# Statement audit for `TangentPair` (Lecture II.1, Theorem C for integer tangent pairs)

Non-vacuity: the three minimal base-3 pairs of Fact II.1.4 satisfy `IsTangentPair` exactly, and
`span_bound` applies to them.
* `pair1_tangent` : `(1, 6) | (7, 8)`, order 1, span 8; `pair1_T2` : `T_2 = −18` (order exactly 1).
* `pair2_tangent` : `(1, 12, 19) | (7, 20, 21)`, order 2, span 21; `pair2_T3` : `T_3 = 524`.
* `pair3_tangent` : `(1, 16, 18, 31, 52, 61) | (19, 22, 54, 55, 62, 63)`, order 3, span 63;
  `pair3_T4` : `T_4 = 206712`.
* `pair3_bound`   : `1 + 4/(1 − cos(π/6)) < 63` via `span_bound`.

Wrong variants that must fail:
* `parity_fails_q1` : Lemma II.1.2 is false at `q = 1` (`(1, 2) | (2, 3)` has `T_0 = 0`, parities differ).
* `annihilate_fails_deg2` : on the order-1 pair, `P = X²` (degree `k + 1`) is not annihilated (value `−36`).
* `bound_not_doubled` : the constant 4 cannot be doubled: `¬ (1 + 8/(1 − cos(π/2)) < 8)` while pair 1 has span 8.
-/

namespace TangentPairAudit

open TangentPair Finset Polynomial Real

def x1 : ℕ → ℕ := fun i => [1, 6].getD i 0
def y1 : ℕ → ℕ := fun i => [7, 8].getD i 0
def x2 : ℕ → ℕ := fun i => [1, 12, 19].getD i 0
def y2 : ℕ → ℕ := fun i => [7, 20, 21].getD i 0
def x3 : ℕ → ℕ := fun i => [1, 16, 18, 31, 52, 61].getD i 0
def y3 : ℕ → ℕ := fun i => [19, 22, 54, 55, 62, 63].getD i 0

theorem pair1_tangent : IsTangentPair 3 1 1 x1 y1 := by
  constructor <;> decide

theorem pair1_T2 : T 3 1 x1 y1 2 = -18 := by decide

theorem pair2_tangent : IsTangentPair 3 2 2 x2 y2 := by
  constructor <;> decide

theorem pair2_T3 : T 3 2 x2 y2 3 = 524 := by decide

theorem pair3_tangent : IsTangentPair 3 3 5 x3 y3 := by
  constructor <;> decide

theorem pair3_T4 : T 3 5 x3 y3 4 = 206712 := by decide

theorem pair3_span : max (x3 5) (y3 5) = 63 := by decide

theorem pair3_bound : 1 + 4 / (1 - cos (π / (2 * (3 : ℕ)))) < (63 : ℝ) := by
  have h := span_bound 3 5 (by norm_num) x3 y3 pair3_tangent
  rw [pair3_span] at h
  exact_mod_cast h

/-- Wrong variant: parity coupling fails for `q = 1`. -/
theorem parity_fails_q1 :
    ¬ ∀ (t : ℕ) (x y : ℕ → ℕ), T 1 t x y 0 = 0 → ∀ i ≤ t, x i % 2 = y i % 2 := by
  intro h
  have := h 1 (fun i => [1, 2].getD i 0) (fun i => [2, 3].getD i 0) (by decide) 0 (by norm_num)
  simp at this

/-- Wrong variant: on the order-1 pair, the degree-2 polynomial `X²` is not annihilated. -/
theorem annihilate_fails_deg2 :
    ∑ i ∈ range (1 + 1), ((3 : ℕ) : ℝ) ^ i * (-1 : ℝ) ^ (x1 i) *
      ((X ^ 2 : ℝ[X]).eval (x1 i : ℝ) - (X ^ 2 : ℝ[X]).eval (y1 i : ℝ)) = -36 := by
  simp [sum_range_succ, x1, y1]
  norm_num

theorem annihilate_not_deg2 :
    ¬ ∀ P : ℝ[X], P.natDegree ≤ 2 →
      ∑ i ∈ range (1 + 1), ((3 : ℕ) : ℝ) ^ i * (-1 : ℝ) ^ (x1 i) *
        (P.eval (x1 i : ℝ) - P.eval (y1 i : ℝ)) = 0 := by
  intro h
  have := h (X ^ 2) (by simp)
  rw [annihilate_fails_deg2] at this
  norm_num at this

/-- Wrong variant: the doubled constant fails on pair 1 (`k = 1`, span 8). -/
theorem bound_not_doubled : ¬ (1 + 8 / (1 - cos (π / (2 * (1 : ℕ)))) < (8 : ℝ)) := by
  rw [show π / (2 * ((1 : ℕ) : ℝ)) = π / 2 by push_cast; ring, cos_pi_div_two]
  norm_num

/-- And the true bound at `k = 1` is `5 < 8`. -/
theorem pair1_bound : 1 + 4 / (1 - cos (π / (2 * (1 : ℕ)))) < (8 : ℝ) := by
  have h := span_bound 1 1 le_rfl x1 y1 pair1_tangent
  have h8 : max (x1 1) (y1 1) = 8 := by decide
  rw [h8] at h
  exact_mod_cast h

end TangentPairAudit
