/- E7g statement audit (not a library root): without the multiplicity hypothesis the conclusion is FALSE.
   Uniform weights on {1,3,5}, L = 6 constant: compatibility trivial, A₂ = 1 (δ = 0), mass 1, P ≥ 0,
   but Q ≡ 3 (bounded). Exact ℚ twins (syrQ from EPfold). -/
import EPfold
open Finset
def U135 : ℕ → ℚ := fun a => if a = 1 ∨ a = 3 ∨ a = 5 then 1 / 3 else 0
def QmQ (L : ℕ) (P : ℕ → ℚ) (n : ℕ) : ℚ := 3 ^ n * ∑ x ∈ range (3 ^ n), (syrQ L P n x) ^ 2
example : ∑ a ∈ range 6, U135 a = 1 := by decide +kernel
example : 3 * ∑ a ∈ range 6, U135 a ^ 2 = 1 := by decide +kernel
example : (QmQ 6 U135 1, QmQ 6 U135 2, QmQ 6 U135 3) = (3, 3, 3) := by decide +kernel
-- the multiplicity hypothesis fails here: no 4 letters of positive weight exist at all
example : ((range 6).filter (fun a => 0 < U135 a)).card = 3 := by decide +kernel
