/-
  CondBound.lean — core Lean 4, no Mathlib.  (paper/lq_3adic.md §11.5, items 92/102)

  Arithmetic core of "ladder comparison ⟹ sup s_n ≤ C":
  (1) monotonicity of nonnegative weighted sums: K_j ≤ B_j for all j ⟹ Σ w_j K_j ≤ Σ w_j B_j;
  (2) the explicit ladder weight sum, scaled by 4^J to stay in Nat:
      Σ_{j=1}^{J} 4^{J−j}·(1 + v₃(j)) ≤ 4^J·(35/100)   for J ≤ 8 (decide), cf. the limit 0.34921… (item 92).
  (3) item 107 (after item 103 falsified the all-j comparison): TRUNCATED form.  If K_j ≤ B_j only for j < J
      and K_j ≤ Qm for all j (pair_le_diag), then Σ w K ≤ Σ_{j<J} w B + Qm·Σ_{j≥J} w   (`trunc_bound`);
      and the tail constant at θ = ½: (2/3)·4^{-(k+1)}·3^k ≤ 1/6, i.e. 12·3^k ≤ 3·4^(k+1)   (`tail_check`).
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

/-- Truncated comparison: bound below the cutoff J, crude bound Qm above it. -/
theorem trunc_bound (w K B : Nat → Nat) (J Qm : Nat)
    (hB : ∀ j, j < J → K j ≤ B j) (hQ : ∀ j, K j ≤ Qm) : ∀ n,
    wsum n w K ≤ wsum n w (fun j => if j < J then B j else 0)
                 + Qm * wsum n w (fun j => if j < J then 0 else 1) := by
  intro n
  induction n with
  | zero => exact Nat.le_refl _
  | succ n ih =>
    show wsum n w K + w n * K n ≤
      (wsum n w (fun j => if j < J then B j else 0) + w n * (if n < J then B n else 0))
      + Qm * (wsum n w (fun j => if j < J then 0 else 1) + w n * (if n < J then 0 else 1))
    have step : w n * K n ≤ w n * (if n < J then B n else 0) + Qm * (w n * (if n < J then 0 else 1)) := by
      by_cases hn : n < J
      · simp only [hn, ↓reduceIte, Nat.mul_zero, Nat.add_zero]
        exact Nat.mul_le_mul_left _ (hB n hn)
      · simp only [hn, ↓reduceIte, Nat.mul_zero, Nat.zero_add, Nat.mul_one]
        rw [Nat.mul_comm Qm]
        exact Nat.mul_le_mul_left _ (hQ n)
    rw [Nat.mul_add, Nat.add_add_add_comm]
    exact Nat.add_le_add ih step

/-- Tail constant at θ = ½ with Q_{n-1} ≤ 3^{n-1}, n = k+1:  (2/3)·3^k / 4^(k+1) ≤ 1/6. -/
theorem tail_check (k : Nat) : 12 * 3 ^ k ≤ 3 * 4 ^ (k + 1) := by
  have h : 3 ^ k ≤ 4 ^ k := Nat.pow_le_pow_left (by decide) k
  rw [Nat.pow_succ]
  omega

-- non-vacuity: K j = j % 3 (bounded by Qm = 2), exact below the cutoff J = 2; both sides evaluate (tight: 3 ≤ 3)
example : wsum 3 (fun _ => 1) (fun j => j % 3) ≤
    wsum 3 (fun _ => 1) (fun j => if j < 2 then j % 3 else 0) + 2 * wsum 3 (fun _ => 1) (fun j => if j < 2 then 0 else 1) :=
  trunc_bound (fun _ => 1) (fun j => j % 3) (fun j => j % 3) 2 2 (fun _ _ => Nat.le_refl _)
    (fun j => Nat.le_of_lt_succ (Nat.mod_lt j (by decide))) 3
example : wsum 3 (fun _ => 1) (fun j => j % 3) = 3 ∧
    wsum 3 (fun _ => 1) (fun j => if j < 2 then j % 3 else 0) + 2 * wsum 3 (fun _ => 1) (fun j => if j < 2 then 0 else 1) = 3 := by
  decide

/-- Item 115 (H_δ, uniform additive slack, no truncation): K_j ≤ B_j + δ for all j
    ⟹ Σ w K ≤ Σ w B + δ·Σ w.  With w_j = 4^{-j} (scaled) this is R_n ≤ 0.688 + (2/3)δ at θ = ½. -/
theorem wsum_add_const (w K B : Nat → Nat) (δ : Nat) (h : ∀ j, K j ≤ B j + δ) :
    ∀ n, wsum n w K ≤ wsum n w B + δ * wsum n w (fun _ => 1) := by
  intro n
  induction n with
  | zero => exact Nat.le_refl _
  | succ n ih =>
    show wsum n w K + w n * K n ≤ (wsum n w B + w n * B n) + δ * (wsum n w (fun _ => 1) + w n * 1)
    have step : w n * K n ≤ w n * B n + δ * (w n * 1) := by
      rw [Nat.mul_one, Nat.mul_comm δ, ← Nat.mul_add]
      exact Nat.mul_le_mul_left _ (h n)
    rw [Nat.mul_add, Nat.add_add_add_comm]
    exact Nat.add_le_add ih step

/-- Scaled weight sum: 3·Σ_{j=1}^{J} 4^{J−j} = 4^J − 1, so 2·Σ_j 4^{−j} ≤ 2/3 (the δ coefficient). -/
def onesW (J : Nat) : Nat := wsum J (fun i => 4 ^ (J - (i + 1))) (fun _ => 1)
example : 3 * onesW 1 + 1 = 4 ^ 1 ∧ 3 * onesW 4 + 1 = 4 ^ 4 ∧ 3 * onesW 8 + 1 = 4 ^ 8 := by decide

#print axioms wsum_mono
#print axioms wsum_add_const
#print axioms trunc_bound
#print axioms tail_check
