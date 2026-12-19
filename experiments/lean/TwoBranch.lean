/-
  TwoBranch.lean — core Lean 4, no Mathlib.  (paper/lq_3adic.md §11.5, items 61/65)

  Level-m mass of the two-map mixture at cell x: (td−tn)·a x + tn·b x  (scaled by td; a = φ₁-branch,
  b = h-branch, θ = tn/td).  Summed square:
     Σ (c·a + d·b)² = c²Σa² + d²Σb² + 2cd·Σab.
  With Σb² = Q (h bijective), Σa² = 3·Q' (ball identity) and Σab = L-type overlap, "solving for Q"
  gives the closed form R_m = (2θ/(1+θ))·L_m (cleared denominators).
-/

def rsum : Nat → (Nat → Nat) → Nat
  | 0, _ => 0
  | n + 1, f => rsum n f + f n

theorem rsum_add (f g : Nat → Nat) : ∀ n, rsum n (fun i => f i + g i) = rsum n f + rsum n g := by
  intro n; induction n with
  | zero => simp [rsum]
  | succ n ih => simp only [rsum, ih]; omega

theorem rsum_mul (c : Nat) (f : Nat → Nat) : ∀ n, rsum n (fun i => c * f i) = c * rsum n f := by
  intro n; induction n with
  | zero => simp [rsum]
  | succ n ih => simp only [rsum, ih, Nat.mul_add]

theorem sq_two (c d u v : Nat) :
    (c * u + d * v) * (c * u + d * v) = c * c * (u * u) + d * d * (v * v) + 2 * (c * d * (u * v)) := by
  have e1 : (c * u) * (c * u) = c * c * (u * u) := by
    rw [Nat.mul_assoc, Nat.mul_left_comm u c u, ← Nat.mul_assoc]
  have e2 : (d * v) * (d * v) = d * d * (v * v) := by
    rw [Nat.mul_assoc, Nat.mul_left_comm v d v, ← Nat.mul_assoc]
  have e3 : (c * u) * (d * v) = c * d * (u * v) := by
    rw [Nat.mul_assoc, Nat.mul_left_comm u d v, ← Nat.mul_assoc]
  rw [Nat.add_mul, Nat.mul_add, Nat.mul_add, Nat.mul_comm (d * v) (c * u), e1, e2, e3]; omega

/-- summed two-branch identity -/
theorem two_branch (n c d : Nat) (a b : Nat → Nat) :
    rsum n (fun x => (c * a x + d * b x) * (c * a x + d * b x)) =
      c * c * rsum n (fun x => a x * a x) + d * d * rsum n (fun x => b x * b x)
        + 2 * (c * d * rsum n (fun x => a x * b x)) := by
  have : (fun x => (c * a x + d * b x) * (c * a x + d * b x)) =
      (fun x => (c * c * (a x * a x) + d * d * (b x * b x)) + 2 * (c * d * (a x * b x))) := by
    funext x; exact sq_two c d (a x) (b x)
  rw [this, rsum_add, rsum_add, rsum_mul, rsum_mul, rsum_mul, rsum_mul]

/-- solving step (cleared): if td²·Q = tn²·Q + S then (td² − tn²)·Q = S  (Q appears on both sides because
    the h-branch is a same-level bijection) -/
theorem solve_same_level (td tn Q S : Nat) (h : td * td * Q = tn * tn * Q + S) :
    (td * td - tn * tn) * Q = S := by
  rw [Nat.sub_mul]; omega

/-! Non-vacuity: n = 2 cells, c = 1, d = 1, a = (1, 2), b = (3, 0):  (1+3)² + (2+0)² = 20 = 5 + 9 + 2·3 -/
example : rsum 2 (fun x => (1 * (x + 1) + 1 * (if x = 0 then 3 else 0)) *
    (1 * (x + 1) + 1 * (if x = 0 then 3 else 0))) = 20 := by decide
example : (2 * 2 - 1 * 1) * 5 = 15 := solve_same_level 2 1 5 15 (by decide)

#print axioms two_branch
#print axioms solve_same_level
