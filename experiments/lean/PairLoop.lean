/-
  PairLoop.lean — core Lean 4, no Mathlib.  (paper/lq_3adic.md §11.2–11.4)

  (A) Finite core of the pair-density bound K_m ≤ Q_m:
      if s preserves the sum of x^2 over the index range, then
        2 * Σ_i x_i x_{s i}  ≤  2 * Σ_i x_i^2        (AM-GM termwise + the permutation hypothesis).
      For a cell permutation s (x ↦ α^{-1}(x - β) on Z/3^m), Σ_i x_i x_{s i} is 3^{-m}·K_m(α,β)·(scale)
      and Σ_i x_i^2 is 3^{-m}·Q_m, so K_m ≤ Q_m.
  (B) The two Collatz identities, with powers of 2 cleared (w stands for φ_a(y) = (3y+1)/2^a):
      (B1) commuting relation: if 2w = 3y+1 (w = φ₁ y) then 2(2w+1) = 3(2y+1)+1, i.e. φ₁(2y+1) = 2φ₁(y)+1;
      (B2) Syracuse identity:  if 2^a w = 3y+1 then 2^(a+2) w = 3(4y+1)+1, i.e. φ_{a+2}(4y+1) = φ_a(y).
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

theorem rsum_mul (c : Nat) (f : Nat → Nat) : ∀ n, rsum n (fun i => c * f i) = c * rsum n f := by
  intro n; induction n with
  | zero => simp [rsum]
  | succ n ih => simp only [rsum, ih, Nat.mul_add]

theorem amgm (a b : Nat) : 2 * (a * b) ≤ a * a + b * b := by
  rcases Nat.le_total a b with h | h
  · obtain ⟨d, rfl⟩ := Nat.exists_eq_add_of_le h
    have := Nat.mul_comm a d
    simp only [Nat.mul_add, Nat.add_mul]; omega
  · obtain ⟨d, rfl⟩ := Nat.exists_eq_add_of_le h
    have := Nat.mul_comm b d
    simp only [Nat.mul_add, Nat.add_mul]; omega

/-- (A) the pair-density bound, finite form -/
theorem pair_le_diag (n : Nat) (x s : Nat → Nat)
    (hs : rsum n (fun i => x (s i) * x (s i)) = rsum n (fun i => x i * x i)) :
    2 * rsum n (fun i => x i * x (s i)) ≤ 2 * rsum n (fun i => x i * x i) := by
  rw [← rsum_mul]
  have h1 := rsum_le (fun i => 2 * (x i * x (s i))) (fun i => x i * x i + x (s i) * x (s i))
    (fun i => amgm (x i) (x (s i))) n
  rw [rsum_add, hs] at h1
  omega

/-- (B1) 2x+1 commutes with φ₁ -/
theorem commute_phi1 (y w : Int) (hw : 2 * w = 3 * y + 1) : 2 * (2 * w + 1) = 3 * (2 * y + 1) + 1 := by
  omega

/-- (B2) Syracuse identity φ_{a+2}(4y+1) = φ_a(y) -/
theorem syracuse_4y1 (a : Nat) (y w : Int) (hw : (2 : Int) ^ a * w = 3 * y + 1) :
    (2 : Int) ^ (a + 2) * w = 3 * (4 * y + 1) + 1 := by
  have h4 : (2 : Int) ^ (a + 2) = 4 * (2 : Int) ^ a := by
    rw [Int.pow_succ, Int.pow_succ]
    generalize (2 : Int) ^ a = t
    omega
  rw [h4, Int.mul_assoc, hw]; omega

/-! Non-vacuity -/
-- (A): x = (1,2,3), s = cyclic shift: 2*(1*2+2*3+3*1) = 22 ≤ 2*(1+4+9) = 28
def xa : Nat → Nat := fun i => i + 1
def sh : Nat → Nat := fun i => (i + 1) % 3
example : rsum 3 (fun i => xa (sh i) * xa (sh i)) = rsum 3 (fun i => xa i * xa i) := by decide
example : 2 * rsum 3 (fun i => xa i * xa (sh i)) = 22 := by decide
-- hypothesis is necessary: x = (1,3), s ≡ 1 (not sum-preserving) gives 12 > 10
def xb : Nat → Nat := fun i => if i = 0 then 1 else 3
example : rsum 2 (fun i => xb i * xb 1) = 12 ∧ rsum 2 (fun i => xb i * xb i) = 10 := by decide
-- (B1) y = 3: φ₁(3) = 5 (w = 5); φ₁(7) = 11 = 2*5+1
example : commute_phi1 3 5 (by decide) = commute_phi1 3 5 (by decide) := rfl
example : (2 : Int) * (2 * 5 + 1) = 3 * (2 * 3 + 1) + 1 := by decide
-- (B2) a = 1, y = 3, w = 5: φ₃(13) = 40/8 = 5
example : (2 : Int) ^ 3 * 5 = 3 * (4 * 3 + 1) + 1 := by decide

#print axioms pair_le_diag
#print axioms commute_phi1
#print axioms syracuse_4y1
