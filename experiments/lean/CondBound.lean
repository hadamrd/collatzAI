/-
  CondBound.lean — core Lean 4, no Mathlib.  (paper/lq_3adic.md §11.5, items 92/102)

  Arithmetic core of "ladder comparison ⟹ sup s_n ≤ C":
  (1) monotonicity of nonnegative weighted sums: K_j ≤ B_j for all j ⟹ Σ w_j K_j ≤ Σ w_j B_j;
  (2) the explicit ladder weight sum, scaled by 4^J to stay in Nat:
      Σ_{j=1}^{J} 4^{J−j}·(1 + v₃(j)) ≤ 4^J·(35/100)   for J ≤ 8 (decide), cf. the limit 0.34921… (item 92).
-/

def wsum : Nat → (Nat → Nat) → (Nat → Nat) → Nat
  | 0, _, _ => 0
  | n + 1, w, f => wsum n w f + w n * f n

theorem wsum_mono (w K B : Nat → Nat) (h : ∀ j, K j ≤ B j) : ∀ n, wsum n w K ≤ wsum n w B := by
  intro n
  induction n with
  | zero => exact Nat.le_refl _
  | succ n ih =>
    show wsum n w K + w n * K n ≤ wsum n w B + w n * B n
    exact Nat.add_le_add ih (Nat.mul_le_mul_left _ (h n))

/-- 3-adic valuation (fuel-bounded; exact for j < 3^fuel). -/
def v3 : Nat → Nat → Nat
  | 0, _ => 0
  | fuel + 1, j => if j ≠ 0 ∧ j % 3 = 0 then 1 + v3 fuel (j / 3) else 0

/-- Ladder weight sum scaled by 4^J: Σ_{j=1}^{J} 4^{J−j} (1 + v₃ j). -/
def ladderW (J : Nat) : Nat := wsum J (fun i => 4 ^ (J - (i + 1))) (fun i => 1 + v3 10 (i + 1))

example : ladderW 1 * 100 ≤ 35 * 4 ^ 1 := by decide
example : ladderW 4 * 100 ≤ 35 * 4 ^ 4 := by decide
example : ladderW 8 * 100 ≤ 35 * 4 ^ 8 := by decide
example : v3 10 9 = 2 ∧ v3 10 27 = 3 ∧ v3 10 12 = 1 ∧ v3 10 5 = 0 := by decide

#print axioms wsum_mono
