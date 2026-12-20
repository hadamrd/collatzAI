import BetTorsion

open BetT1 BetTorsion

#print axioms BetTorsion.Yh_torsion
#print axioms BetTorsion.signed_inj
#print axioms BetTorsion.torsion_collide

/-- Exponent sequences as functions from lists (default 0 beyond the list). -/
def ofL (l : List ℕ) : ℕ → ℕ := fun i => l.getD i 0

-- Positive instance: n = 2, h = 8 (9 ∣ h + 1), E = (1,2), F = (3,4): same parities ⇒ collide mod 9.
example : (9 : ℤ) ∣ Dh (ofL [1, 2]) (ofL [3, 4]) 2 8 := by
  have := (torsion_collide (ofL [1, 2]) (ofL [3, 4]) 2 (h := 8) (by norm_num)).mpr
  exact (by simpa using this (by intro i hi; rcases i with _ | _ | i <;> first | rfl | omega))

-- Direct arithmetic cross-check of the same instance: Dh = 200 - 12800 = -12600 = 9 · (-1400).
example : Dh (ofL [1, 2]) (ofL [3, 4]) 2 8 = -12600 := by
  simp [Dh, Yh, ofL, Finset.sum_range_succ]

-- Parity mismatch at position 1 ⇒ no collision mod 9 (E = (1,2), F = (1,3), h = 8).
example : ¬ (9 : ℤ) ∣ Dh (ofL [1, 2]) (ofL [1, 3]) 2 8 := by
  intro hd
  have := (torsion_collide (ofL [1, 2]) (ofL [1, 3]) 2 (h := 8) (by norm_num)).mp (by simpa using hd)
  have h1 := this 1 (by norm_num)
  simp [ofL] at h1

-- Wrong variant (must fail): only 3^(n-1) ∣ h + 1. n = 2, h = 2, E = (1,0), F = (3,0):
-- parities agree but Dh = 5 - 11 = -6 is not divisible by 9.
example : Dh (ofL [1, 0]) (ofL [3, 0]) 2 2 = -6 := by
  simp [Dh, Yh, ofL, Finset.sum_range_succ]
