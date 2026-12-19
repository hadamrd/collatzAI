/-
  EvenLetter.lean — core Lean 4, no Mathlib.  (paper/lq_3adic.md §11.5, items 79/83)

  The overlap route R_n = (2θ/(1+θ))·3Σ_j p_{2j} K_{n−1}(T_j) selects μ_n on the class 1 + 3ℤ:
  2^{−a}(3y+1) ≡ 1 (mod 3) iff 2^a ≡ 1 (mod 3) iff a is even; and for a = 2j the preimage map is
  y ↦ (2^a(1+3y) − 1)/3 = 4^j y + (4^j − 1)/3.
-/

theorem two_pow_mod_three (a : Nat) : 2 ^ a % 3 = if a % 2 = 0 then 1 else 2 := by
  induction a with
  | zero => rfl
  | succ n ih =>
    rw [Nat.pow_succ, Nat.mul_mod, ih]
    by_cases h : n % 2 = 0
    · have h' : (n + 1) % 2 ≠ 0 := by omega
      simp [h, h']
    · have h' : (n + 1) % 2 = 0 := by omega
      simp [h, h']

/-- 2^a ≡ 1 (mod 3) exactly for even a. -/
theorem two_pow_one_iff (a : Nat) : 2 ^ a % 3 = 1 ↔ a % 2 = 0 := by
  rw [two_pow_mod_three]
  by_cases h : a % 2 = 0 <;> simp [h]

/-- 4^j − 1 is divisible by 3. -/
theorem three_dvd_four_pow_sub (j : Nat) : (4 ^ j) % 3 = 1 := by
  induction j with
  | zero => rfl
  | succ n ih => rw [Nat.pow_succ, Nat.mul_mod, ih]

/-- The even-letter preimage map: 2^{2j}(1 + 3y) − 1 = 3·(4^j y + (4^j − 1)/3). -/
theorem even_preimage (j y : Nat) :
    2 ^ (2 * j) * (1 + 3 * y) - 1 = 3 * (4 ^ j * y + (4 ^ j - 1) / 3) := by
  have h4 : 2 ^ (2 * j) = 4 ^ j := by rw [Nat.pow_mul]
  rw [h4]
  have hm := three_dvd_four_pow_sub j
  have hpos : 1 ≤ 4 ^ j := Nat.one_le_pow _ _ (by decide)
  have hd := Nat.div_add_mod (4 ^ j - 1) 3
  have hm' : (4 ^ j - 1) % 3 = 0 := by omega
  generalize 4 ^ j = t at *
  generalize (t - 1) / 3 = q at *
  rw [Nat.mul_add, Nat.mul_add]
  have : t * (3 * y) = 3 * (t * y) := by
    rw [← Nat.mul_assoc, Nat.mul_comm t 3, Nat.mul_assoc]
  rw [this]
  omega

example : 2 ^ 6 % 3 = 1 := by decide
example : 2 ^ 4 * (1 + 3 * 5) - 1 = 3 * (16 * 5 + 5) := by decide

#print axioms two_pow_mod_three
#print axioms even_preimage
