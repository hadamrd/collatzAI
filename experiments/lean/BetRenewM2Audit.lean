import BetRenewM2Inf

/-!
# Statement audit for `BetRenewM2Inf.M2_exceptional_renew` and `BetRenewQuad.pre_eq_of_wQ`

* Non-vacuity of the merge step: the shortest `b = -2` first-return block `(1,3,1,4) ~ (3,2,1,3)` (e1_theory §10.2
  family, `j = 0, c = 3`) passes `wQ (-2)`, and `g = 23` satisfies `g² - 2g + 3 = 0` in `ZMod 27` (the root
  `≡ 534986636 mod 3^20` reduces to `23 mod 27`), so `pre_eq_of_wQ` fires at `N = 3`.
* Wrong variants (the relation matters): the same pair does not merge under the E1 relation (`b = 1`), and the
  `b = -2` table fails the E1 block check `okB 1` (and vice versa, the E1 table fails `okB (-2)`).
* `wQ` is not vacuous: `(1,3,1,4)` and `(1,3,2,3)` have equal totals but different `wQ (-2)`.
* Tightness of the certificate (wrong variant must fail): at `θ = 64/125 = 0.512`, just above the pointwise
  threshold `0.511975` of the window-(10, 8) table, the lower-weight sum is `< 1`.
* The diagonal part alone is `< 1` at `θ = 51/100` (only the merges push the sum above 1).
* The point is pinned down: there is exactly one root of `x² - 2x + 3` in `ℤ₃` with `‖z - 2‖ < 1`.
-/

open BetRenewQuad BetRenewSerg BetRenewE1

namespace BetRenewM2Audit

theorem block_merges : wQ (-2) [1, 3, 1, 4] = wQ (-2) [3, 2, 1, 3] := by decide
theorem block_near_miss : wQ (-2) [1, 3, 1, 4] ≠ wQ (-2) [1, 3, 2, 3] := by decide
theorem wrong_relation_no_merge : wQ 1 [1, 3, 1, 4] ≠ wQ 1 [3, 2, 1, 3] := by decide

theorem rel23 : ((23 : ℕ) : ZMod (3 ^ 3)) ^ 2 + ((-2 : ℤ) : ZMod (3 ^ 3)) * ((23 : ℕ) : ZMod (3 ^ 3)) + 3 = 0 := by
  decide

theorem instance_fires :
    pre 23 3 [1, 3, 1, 4].length (wd [1, 3, 1, 4]) = pre 23 3 [1, 3, 1, 4].length (wd [3, 2, 1, 3]) :=
  pre_eq_of_wQ (-2) (by decide) rel23 _ _ rfl (by decide) block_merges

theorem m2_table_fails_E1_check : BetRenewM2Tab.blocks.all (okB 1 10 41) = false := by decide +kernel

theorem E1_table_fails_m2_check : BetRenewTab.blocks.all (okB (-2) 10 41) = false := by decide +kernel

theorem E1_table_passes_E1_check : BetRenewTab.blocks.all (okB 1 7 41) = true := by decide +kernel

theorem fails_above : (BetRenewM2Tab.blocks.map (BetRenewTab.wq (64 / 125) (64 / 125))).sum < 1 := by
  decide +kernel

theorem diag_alone_fails : (BetRenewM2Tab.diagB.map (BetRenewTab.wq (51 / 100) (51 / 100))).sum < 1 := by
  decide +kernel

theorem root_unique (z w : ℤ_[3]) (hz : z ^ 2 - 2 * z + 3 = 0) (hw : w ^ 2 - 2 * w + 3 = 0)
    (hz2 : ‖z - 2‖ < 1) (hw2 : ‖w - 2‖ < 1) : z = w := by
  have hf : (z - w) * (z + w - 2) = 0 := by linear_combination hz - hw
  rcases mul_eq_zero.mp hf with h | h
  · exact sub_eq_zero.mp h
  · exfalso
    have e : (2 : ℤ_[3]) = -((z - 2) + (w - 2)) := by linear_combination h
    have n2 : ‖(2 : ℤ_[3])‖ = 1 := by
      refine le_antisymm (PadicInt.norm_le_one _) (not_lt.mp (fun h => ?_))
      have := (PadicInt.norm_int_lt_one_iff_dvd (p := 3) 2).mp (by simpa using h)
      norm_num at this
    have hlt : ‖(z - 2) + (w - 2)‖ < 1 :=
      lt_of_le_of_lt (PadicInt.nonarchimedean _ _) (max_lt hz2 hw2)
    rw [e, norm_neg] at n2
    linarith

end BetRenewM2Audit
