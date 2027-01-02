import TangentSplitCor
import TangentLucas

/-!
# Statement audit for `TangentSplitCor` (Corollary II.6.2)

Non-vacuity:
* `pair1_minimal` : the k = 1 pair `(1, 6) | (7, 8)` is `IsMinimal 3 1 1` (minimality from
  `TangentLucas.Mq1`: every base-3 order-1 tangent pair has span `≥ 2·3 + 2 = 8`).
* `pair1_no_split`, `pair1_not_split` : the corollary instantiated on it (cut `r = 0`).

Wrong variant that must fail (minimality is needed):
* `bad_tangent` : the concatenated pair `x = (1, 6, 7, 20)`, `y = (7, 8, 25, 26)` is a base-3 tangent pair
  of order 1 with four levels (span 26).
* `bad_prefix_balanced` : at the cut `r = 1` its prefix IS balanced: `T_0 = T_1 = 0`, i.e. the
  conclusion `∃ j ≤ 1, T 3 1 x y j ≠ 0` of `minimal_no_split` FAILS for this non-minimal pair.
* `bad_prefix_tangent` : the prefix is the order-1 tangent pair `(1, 6) | (7, 8)`.
* `bad_not_minimal` : hence (by the corollary itself) the pair is not minimal.
-/

namespace TangentSplitCorAudit

open TangentPair TangentSplitCor

def x1 : ℕ → ℕ := fun i => [1, 6].getD i 0
def y1 : ℕ → ℕ := fun i => [7, 8].getD i 0
def xb : ℕ → ℕ := fun i => [1, 6, 7, 20].getD i 0
def yb : ℕ → ℕ := fun i => [7, 8, 25, 26].getD i 0

theorem pair1_tangent : IsTangentPair 3 1 1 x1 y1 := by
  constructor <;> decide

theorem pair1_minimal : IsMinimal 3 1 1 x1 y1 := by
  refine ⟨pair1_tangent, fun t' x' y' h => ?_⟩
  have := (TangentLucas.Mq1 3 (by norm_num)).1 t' x' y' h
  have h8 : max (x1 1) (y1 1) = 8 := by decide
  omega

theorem pair1_no_split : ∀ r < 1, ∃ j ≤ 1, T 3 r x1 y1 j ≠ 0 :=
  fun r hr => minimal_no_split 3 1 1 r x1 y1 pair1_minimal hr

theorem pair1_not_split : ∃ j ≤ 1, ¬ ∃ m : ℕ,
      (∀ i, i ≤ 0 → |(-1) ^ (x1 i) * (((x1 i).choose j : ℤ) - ((y1 i).choose j : ℤ))|
          ≤ ((3 : ℤ) - 1) * (3 : ℤ) ^ m) ∧
      (∀ i, 0 < i → i ≤ 1 →
          (3 : ℤ) ^ m ∣ (-1) ^ (x1 i) * (((x1 i).choose j : ℤ) - ((y1 i).choose j : ℤ))) := by
  have := minimal_not_split 3 1 1 0 (by norm_num) x1 y1 pair1_minimal (by norm_num)
  simpa using this

theorem bad_tangent : IsTangentPair 3 1 3 xb yb := by
  constructor <;> decide

/-- Wrong variant: the corollary's conclusion fails on the non-minimal concatenated pair at `r = 1`. -/
theorem bad_prefix_balanced : ¬ ∃ j ≤ 1, T 3 1 xb yb j ≠ 0 := by
  rintro ⟨j, hj, hne⟩
  interval_cases j <;> revert hne <;> decide

theorem bad_prefix_tangent : IsTangentPair 3 1 1 xb yb := by
  constructor <;> decide

theorem bad_not_minimal : ¬ IsMinimal 3 1 3 xb yb :=
  fun hm => bad_prefix_balanced (minimal_no_split 3 1 3 1 xb yb hm (by norm_num))

end TangentSplitCorAudit
