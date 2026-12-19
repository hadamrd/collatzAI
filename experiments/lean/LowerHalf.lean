/-
  LowerHalf.lean — core Lean 4, no Mathlib.  (paper/lq_3adic.md §9.3; queue item 58)

  Lower half of the exact L² recursion Q_n = A₂ Q_{n−1} + R_n, R_n ≥ 0:
  the level-n mass at cell x is Σ_a f a x (contributions of the letters a), and
      Σ_x (Σ_a f a x)²  ≥  Σ_a Σ_x (f a x)²          (drop the nonnegative cross terms).
  With the diagonal bijection (PairRec.lean `diagonal`: Σ_x (f a x)² = c a · Q_{n−1}) this is
      Q_n ≥ (Σ_a c a) · Q_{n−1} = A₂ Q_{n−1}  — also Pratiher's c_k ≥ c_{k−1} (θ = ½, A₂ = 1).
-/

def rsum : Nat → (Nat → Nat) → Nat
  | 0, _ => 0
  | n + 1, f => rsum n f + f n

theorem rsum_le (f g : Nat → Nat) (h : ∀ i, f i ≤ g i) : ∀ n, rsum n f ≤ rsum n g := by
  intro n; induction n with
  | zero => simp [rsum]
  | succ n ih => simp only [rsum]; exact Nat.add_le_add ih (h n)

theorem rsum_add (f g : Nat → Nat) : ∀ n, rsum n (fun i => f i + g i) = rsum n f + rsum n g := by
  intro n; induction n with
  | zero => simp [rsum]
  | succ n ih => simp only [rsum, ih]; omega

theorem rsum_mul_right (c : Nat) (f : Nat → Nat) : ∀ n, rsum n (fun i => f i * c) = rsum n f * c := by
  intro n; induction n with
  | zero => simp [rsum]
  | succ n ih => simp only [rsum, ih, Nat.add_mul]

/-- square of a sum of nonnegatives dominates the sum of squares -/
theorem sq_sum_ge (g : Nat → Nat) : ∀ n, rsum n (fun a => g a * g a) ≤ rsum n g * rsum n g := by
  intro n; induction n with
  | zero => simp [rsum]
  | succ n ih =>
    simp only [rsum]
    simp only [Nat.add_mul, Nat.mul_add]
    omega

/-- exchange of two finite sums -/
theorem exch (k : Nat) (F : Nat → Nat → Nat) : ∀ n,
    rsum n (fun x => rsum k (fun a => F a x)) = rsum k (fun a => rsum n (fun x => F a x)) := by
  intro n; induction n with
  | zero =>
    simp only [rsum]
    induction k with
    | zero => rfl
    | succ k ih => simp only [rsum, ← ih]
  | succ n ih =>
    simp only [rsum, ih]
    rw [← rsum_add]

theorem lower_half (n k : Nat) (f : Nat → Nat → Nat) :
    rsum k (fun a => rsum n (fun x => f a x * f a x)) ≤
      rsum n (fun x => rsum k (fun a => f a x) * rsum k (fun a => f a x)) := by
  rw [← exch]
  exact rsum_le _ _ (fun x => sq_sum_ge (fun a => f a x) k) n

/-- with the diagonal identity Σ_x (f a x)² = c a · D (D = previous-level collision sum):
    Q_n ≥ (Σ_a c a) · D -/
theorem recursion_lower (n k D : Nat) (f : Nat → Nat → Nat) (c : Nat → Nat)
    (hdiag : ∀ a, rsum n (fun x => f a x * f a x) = c a * D) :
    rsum k c * D ≤ rsum n (fun x => rsum k (fun a => f a x) * rsum k (fun a => f a x)) := by
  have h := lower_half n k f
  have e : rsum k (fun a => rsum n (fun x => f a x * f a x)) = rsum k (fun a => c a * D) := by
    congr 1; funext a; exact hdiag a
  rw [e, rsum_mul_right] at h
  exact h

/-! Non-vacuity: two letters, three cells; f 0 = (1,2,0), f 1 = (0,1,3):
    Σ_a Σ_x f² = 5 + 10 = 15 ≤ Σ_x (Σ_a f)² = 1 + 9 + 9 = 19 (strict: cross term 2·2·1 = 4). -/
def fx : Nat → Nat → Nat
  | 0, 0 => 1 | 0, 1 => 2 | 1, 1 => 1 | 1, 2 => 3 | _, _ => 0
example : rsum 2 (fun a => rsum 3 (fun x => fx a x * fx a x)) = 15 := by decide
example : rsum 3 (fun x => rsum 2 (fun a => fx a x) * rsum 2 (fun a => fx a x)) = 19 := by decide

#print axioms lower_half
#print axioms recursion_lower
