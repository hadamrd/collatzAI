import BetDefs
open BetDefs

#print axioms BetDefs.syrg_two
#print axioms BetDefs.branch_sum_g
#print axioms BetDefs.Q_expansion_g
#print axioms BetDefs.Xg_nonneg
#print axioms BetDefs.syrg_mass

-- Coprimality is needed: with g = 3 and the Syracuse alphabet (P 0 = 0), the level-1 law vanishes (mass 0 ≠ 1).
example (L : ℕ) (P : ℕ → ℝ) (hP0 : P 0 = 0) (x : ℕ) : syrg 3 L P 1 x = 0 := by
  simp only [syrg]
  apply Finset.sum_eq_zero
  intro a ha
  simp only [Finset.mem_filter] at ha
  rcases a with _ | a
  · simp [hP0]
  · exfalso
    have : 3 ^ (a + 1) * x % 3 ^ (0 + 1) % 3 = 0 := by
        rw [Nat.mod_mod_of_dvd _ (by norm_num)]; simp [pow_succ, Nat.mul_mod]
    omega
