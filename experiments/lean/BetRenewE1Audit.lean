import BetRenewE1

/-!
# Statement audit for `BetRenewE1.pre_eq_of_wE`

* Non-vacuity: the e497/BetOverlapFam block `(1,2,2) ~ (3,1,1)` passes `wE` by `decide`, and `g = 11`
  satisfies `g² + g + 3 = 0` in `ZMod 27`, so the theorem fires at `N = 3`.
* Wrong variant (`wE` is not vacuous): `(1,2,2)` and `(2,1,2)` have equal totals but different `wE`.
* Wrong variant (the relation matters): with `x² + x + 5` in place of `x² + x + 3` the same pair does not
  merge (`wE5` below, the same recursion with `E² = -E - 5`).
-/

open BetRenewE1 BetRenewSerg

namespace BetRenewE1Audit

theorem block_merges : wE [1, 2, 2] = wE [3, 1, 1] := by decide
theorem block_near_miss : wE [1, 2, 2] ≠ wE [2, 1, 2] := by decide

theorem rel11 : ((11 : ℕ) : ZMod (3 ^ 3)) ^ 2 + ((11 : ℕ) : ZMod (3 ^ 3)) + 3 = 0 := by decide

theorem instance_fires :
    pre 11 3 [1, 2, 2].length (wd [1, 2, 2]) = pre 11 3 [1, 2, 2].length (wd [3, 1, 1]) :=
  pre_eq_of_wE (by decide) rel11 _ _ rfl (by decide) block_merges

def powE5 : ℕ → ℤ × ℤ
  | 0 => (1, 0)
  | k + 1 => (-5 * (powE5 k).2, (powE5 k).1 - (powE5 k).2)

def wE5 : List ℕ → ℤ × ℤ
  | [] => (0, 0)
  | _ :: u => ((powE5 u.sum).1 + 3 * (wE5 u).1, (powE5 u.sum).2 + 3 * (wE5 u).2)

theorem wrong_root_no_merge : wE5 [1, 2, 2] ≠ wE5 [3, 1, 1] := by decide

end BetRenewE1Audit
