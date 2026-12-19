/-
  LTEStep.lean — core Lean 4, no Mathlib.  (paper/lq_3adic.md §11.5, items 91/93)

  First step of lifting-the-exponent for v₃(4^j − 1) = 1 + v₃(j):
    4^j ≡ 1 (mod 3) always, and 4^j ≡ 1 (mod 9) ⟺ 3 ∣ j   (4^j mod 9 cycles 1, 4, 7).
  So v₃(4^j − 1) = 1 exactly when 3 ∤ j. The full statement (all valuations) is a GAP here.
-/

theorem four_pow_mod_nine (j : Nat) :
    4 ^ j % 9 = if j % 3 = 0 then 1 else if j % 3 = 1 then 4 else 7 := by
  induction j with
  | zero => rfl
  | succ n ih =>
    rw [Nat.pow_succ, Nat.mul_mod, ih]
    have h3 : n % 3 < 3 := Nat.mod_lt _ (by decide)
    rcases (by omega : n % 3 = 0 ∨ n % 3 = 1 ∨ n % 3 = 2) with h | h | h
    · have : (n + 1) % 3 = 1 := by omega
      simp [h, this]
    · have : (n + 1) % 3 = 2 := by omega
      simp [h, this]
    · have : (n + 1) % 3 = 0 := by omega
      simp [h, this]

theorem nine_dvd_four_pow_sub_one_iff (j : Nat) : 4 ^ j % 9 = 1 ↔ j % 3 = 0 := by
  rw [four_pow_mod_nine]
  rcases (by omega : j % 3 = 0 ∨ j % 3 = 1 ∨ j % 3 = 2) with h | h | h <;> simp [h]

/-- Exact valuation one when 3 ∤ j: 3 ∣ 4^j − 1 but 9 ∤ 4^j − 1. -/
theorem v3_exact_one (j : Nat) (hj : j % 3 ≠ 0) : (4 ^ j - 1) % 3 = 0 ∧ (4 ^ j - 1) % 9 ≠ 0 := by
  have h9 := four_pow_mod_nine j
  have hpos : 1 ≤ 4 ^ j := Nat.one_le_pow _ _ (by decide)
  constructor
  · rcases (by omega : j % 3 = 1 ∨ j % 3 = 2) with h | h <;> simp [h] at h9 <;> omega
  · rcases (by omega : j % 3 = 1 ∨ j % 3 = 2) with h | h <;> simp [h] at h9 <;> omega

example : 4 ^ 9 % 27 = 1 := by decide      -- consistent with v₃(4^9 − 1) = 3
example : 4 ^ 3 % 27 ≠ 1 := by decide      -- v₃(4^3 − 1) = v₃(63) = 2

#print axioms four_pow_mod_nine
#print axioms v3_exact_one
