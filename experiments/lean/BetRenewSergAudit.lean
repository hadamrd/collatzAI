import BetRenewSerg

/-!
# Statement audit for `BetRenewSerg.serg_cat_eq`

* Wrong variant (drop `hA`): `u = (1,2)`, `v = (2,1)` have equal totals, but at `g = 2` the words `u·1`,
  `v·1` do not collide mod 27 (their prefix parts differ), so `hA` cannot be dropped.
* Wrong variant (drop `hT`): Python check `e498` part 3b (pre equal, totals different: conclusion fails
  in about half the random cases).
-/

open BetWords BetRenewSerg

namespace BetRenewSergAudit

def u : ℕ → ℕ := fun j => if j = 0 then 1 else 2
def v : ℕ → ℕ := fun j => if j = 0 then 2 else 1
def t : ℕ → ℕ := fun _ => 1

theorem totals : ∑ j ∈ Finset.range 2, u j = ∑ j ∈ Finset.range 2, v j := by decide

theorem inv2 : ((2 : ℕ) : ZMod (3 ^ (2 + 1)))⁻¹ = 14 :=
  ZMod.inv_eq_of_mul_eq_one _ _ _ (by decide)

theorem drop_hA_fails : serg 2 (2 + 1) (cat 2 u t) ≠ serg 2 (2 + 1) (cat 2 v t) := by
  simp only [serg, inv2, Finset.sum_range_succ, Finset.sum_range_zero, cat, u, v, t]
  decide

end BetRenewSergAudit
