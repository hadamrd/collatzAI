import BetCycles
/-! Audit for BetCycles (exact Python counterpart: experiments/e230_cycles_cheap_audit.py). -/
open BetCycles
#print axioms BetCycles.fixW_neg_iff
#print axioms BetCycles.cheap_half_iff_neg
#print axioms BetCycles.rho_two_never_cheap
#print axioms BetCycles.Pw_closed
-- cycle points (kernel-checked by norm_num): −1, 1, −7, −5 (the 3x+1 cycles through −1, 1, −5/−7)
example : fixW [1] = -1 := by norm_num [fixW, aff]
example : fixW [2] = 1 := by norm_num [fixW, aff]
example : fixW [1, 2] = -7 := by norm_num [fixW, aff]
example : fixW [2, 1] = -5 := by norm_num [fixW, aff]
-- wrong variant: "cheap ⟺ negative" fails at θ = 39/100 for the positive word [1,1,2,2,2] (S = 8, k = 5, 2^8 > 3^5)
example : 0 < fixW [1, 1, 2, 2, 2] ∧ (1 / 3 : ℚ) ^ 5 < Pw (39 / 100) [1, 1, 2, 2, 2] := by
  norm_num [fixW, aff, Pw]
