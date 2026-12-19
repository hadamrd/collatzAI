/- E5 statement audit (not a library root): exact ℚ kernel checks vs experiments/e217_e5_audit.py. -/
import EPfold
open Finset

def A2Q (L : ℕ) (P : ℕ → ℚ) : ℚ := 3 * ∑ a ∈ range L, P a ^ 2
/-- wrong variant 2(a): folded Geom(2/3) (letter 0 = letter L). -/
def PthQ (L a : ℕ) : ℚ :=
  let z : ℚ := (1 / 3) / (1 - (2 / 3 : ℚ) ^ L)
  if a = 0 then z * (2 / 3) ^ (L - 1) else if a < L then z * (2 / 3) ^ (a - 1) else 0

#eval (A2Q 6 (PfoldQ 6), A2Q 6 (PthQ 6), A2Q 2 (PthQ 2))   -- 65/63, 2379/3325, 39/25

-- exact value instances
example : A2Q 6 (PfoldQ 6) = (2 ^ 6 + 1) / (2 ^ 6 - 1) := by decide +kernel
example : A2Q 18 (PfoldQ 18) = (2 ^ 18 + 1) / (2 ^ 18 - 1) := by decide +kernel
-- wrong variant 2(a): folded Geom(2/3) is a probability vector, and the E5 spec fails at L = 6, 18
example : ∑ a ∈ range 6, PthQ 6 a = 1 := by decide +kernel
example : A2Q 6 (PthQ 6) = 2379 / 3325 := by decide +kernel
example : A2Q 6 (PthQ 6) < 1 - (1 / 4) ^ (6 - 1) := by decide +kernel
example : A2Q 18 (PthQ 18) < 1 - (1 / 4) ^ (18 - 1) := by decide +kernel
-- hypothesis L ≥ 1 is needed for A₂ ≥ 1
example : A2Q 0 (PfoldQ 0) < 1 := by decide +kernel
-- (fresh-audit suggestion) the variant also fails the form the headline actually uses (A₂ ≥ 1)
example : A2Q 6 (PthQ 6) < 1 := by decide +kernel
example : A2Q 18 (PthQ 18) < 1 := by decide +kernel
