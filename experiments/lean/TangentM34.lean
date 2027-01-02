import TangentPair
import TangentSplitCor

/-! M_3(4) ≤ 149: the span-149 order-4 pair found by the e534 exhaustive search (2027-01-02) is a base-3 tangent
pair of order exactly 4. The lower bound M_3(4) ≥ 149 is computational (e534, VERIFIED), not in Lean. -/

namespace TangentM34
open TangentPair

def x4 : ℕ → ℕ := fun i => [1, 16, 24, 26, 29, 39, 64, 82, 105, 145, 147].getD i 0
def y4 : ℕ → ℕ := fun i => [19, 22, 24, 32, 67, 87, 96, 102, 125, 135, 149].getD i 0

theorem pair4_tangent : IsTangentPair 3 4 10 x4 y4 := by
  constructor <;> decide

theorem pair4_T5 : T 3 10 x4 y4 5 = 7370411238 := by decide

theorem pair4_not_order5 : ¬ IsTangentPair 3 5 10 x4 y4 := fun h => by
  have := h.tang 5 le_rfl; rw [pair4_T5] at this; exact absurd this (by decide)

theorem pair4_span : max (x4 10) (y4 10) = 149 := by decide

/-- M_3(4) ≤ 149. -/
theorem M34_le : ∃ t x y, IsTangentPair 3 4 t x y ∧ max (x t) (y t) ≤ 149 :=
  ⟨10, x4, y4, pair4_tangent, by rw [pair4_span]⟩

end TangentM34
