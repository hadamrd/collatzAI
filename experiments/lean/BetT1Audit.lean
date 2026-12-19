import BetT1
/-! Audit for BetT1: axioms, plus kernel-checked small instances (exact Python counterpart: e225). -/
open BetT1
#print axioms BetT1.T1_factor
#print axioms BetT1.T1_root_unique
#print axioms BetT1.T1_card_le_one
#print axioms BetT1.Z_parity
-- instance: words with first letters 1 and 5 (d = 4, same parity, 3 ∤ 4), second exponents 3 and 6.
def Ea : ℕ → ℕ := fun i => if i = 0 then 1 else 3
def Fa : ℕ → ℕ := fun i => if i = 0 then 5 else 6
-- the number of roots h < 3^4, h ≡ 2 (3), of D at level 4 is exactly 1 (T1 gives ≤ 1)
example : ((Finset.range (3 ^ 4)).filter
    (fun x : ℕ => (x : ℤ) % 3 = 2 ∧ (3 : ℤ) ^ 4 ∣ Dh Ea Fa 2 x)).card = 1 := by decide
-- wrong variant must fail: d = 6 (3 ∣ d) has more than one root at level 3
def Fb : ℕ → ℕ := fun i => if i = 0 then 7 else 9
example : 1 < ((Finset.range (3 ^ 3)).filter
    (fun x : ℕ => (x : ℤ) % 3 = 2 ∧ (3 : ℤ) ^ 3 ∣ Dh Ea Fb 2 x)).card := by decide

#print axioms BetT1.T1_factor_plus
#print axioms BetT1.T1_card_le_one_plus
-- plus half, opposite parity allowed: first letters 1 and 2
def Fc : ℕ → ℕ := fun i => if i = 0 then 2 else 6
example : ((Finset.range (3 ^ 4)).filter
    (fun x : ℕ => (x : ℤ) % 3 = 1 ∧ (3 : ℤ) ^ 4 ∣ Dh Ea Fc 2 x)).card = 1 := by decide

