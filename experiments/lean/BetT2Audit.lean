import BetT2

open BetT1 BetT2

#print axioms BetT2.pow_mod9
#print axioms BetT2.Sg_mod9
#print axioms BetT2.Z2
#print axioms BetT2.Uq_mod9_T2
#print axioms BetT2.T2_factor
#print axioms BetT2.T2_card_le_three

def ofL (l : List ℕ) : ℕ → ℕ := fun i => l.getD i 0

-- T2 instance: E = (1,2,3), F = (7,8,9): m = -2, σ = 2 - 6 = -4, 3 ∤ σ. The theorem gives ≤ 3 ...
example : ((Finset.range (3 ^ (2 + 1))).filter
    (fun x : ℕ => (x : ℤ) % 3 = 2 ∧ (3 : ℤ) ^ (2 + 1) ∣ Dh (ofL [1, 2, 3]) (ofL [7, 8, 9]) (1 + 2) x)).card ≤ 3 :=
  T2_card_le_three (ofL [1, 2, 3]) (ofL [7, 8, 9]) 1 2 (by decide) (by decide) (-2) (by decide) (by decide)

-- ... and the bound is attained (sharp): exactly 3 roots mod 27.
example : ((Finset.range (3 ^ 3)).filter
    (fun x : ℕ => (x : ℤ) % 3 = 2 ∧ (3 : ℤ) ^ 3 ∣ Dh (ofL [1, 2, 3]) (ofL [7, 8, 9]) 3 x)).card = 3 := by
  decide

-- Wrong variant (drop hσ): the T3 pair E = (1,2,3), F = (7,10,11) has m = -2, σ = 2 - 8 = -6 ≡ 0 (mod 3)
-- and 9 roots mod 27, so the count bound fails without the σ hypothesis.
example : ¬ (3 : ℤ) ∣ ((-1) ^ (1 : ℕ) * (-2) + (-1) ^ (2 : ℕ) * ((2 : ℤ) - 10)) → False := by decide
example : ((Finset.range (3 ^ 3)).filter
    (fun x : ℕ => (x : ℤ) % 3 = 2 ∧ (3 : ℤ) ^ 3 ∣ Dh (ofL [1, 2, 3]) (ofL [7, 10, 11]) 3 x)).card = 9 := by
  decide

-- Z2 instance: E = (1,2), F = (7,9): second exponents differ mod 2, so 9 ∤ D(h) on the minus half.
example (h : ℤ) (hh : h % 3 = 2) : ¬ (9 : ℤ) ∣ Dh (ofL [1, 2]) (ofL [7, 9]) (0 + 2) h :=
  Z2 (ofL [1, 2]) (ofL [7, 9]) 0 (by decide) (-2) (by decide) (by decide) hh
