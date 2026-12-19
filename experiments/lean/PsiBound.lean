/-
Item 154: the induction step of item 151 (H_Psi => sup s < infinity), integer-scaled.
Core Lean 4, no Mathlib.

Paper statement (theta = 1/2):  s_n <= a + b * S_{n-1}  with  S_n = max_{c <= n} s_c,  0 <= b < 1
  ==>  S_n <= max(S_0, a/(1-b))  for all n.
Integer scaling used here: b = p/(p+r) with r > 0 (so 1 - b = r/(p+r)); all quantities are Nat
(rescale the reals to a common grid; the inequality algebra is homogeneous).  Hypothesis becomes
  (p+r) * s (n+1) <= (p+r) * a + p * S n,     conclusion  r * S n <= max (r * s 0) ((p+r) * a).
In item 151: a = 0.688 (overlap constant), b = 2*Psi/3, and the hypothesis comes from
H_Psi + overlap formula + `wsum_add_const` (CondBound/earlier files); that link is NOT formalized here.
-/

/-- running maximum S n = max_{c <= n} s c -/
def runMax (s : Nat → Nat) : Nat → Nat
  | 0 => s 0
  | n + 1 => max (runMax s n) (s (n + 1))

theorem le_runMax (s : Nat → Nat) : ∀ n c, c ≤ n → s c ≤ runMax s n
  | 0, c, h => by
      have : c = 0 := by omega
      subst this; exact Nat.le_refl _
  | n + 1, c, h => by
      unfold runMax
      by_cases hc : c = n + 1
      · subst hc; exact Nat.le_max_right _ _
      · exact Nat.le_trans (le_runMax s n c (by omega)) (Nat.le_max_left _ _)

/-- one step: if r*X <= M, (p+r)*a <= M and (p+r)*y <= (p+r)*a + p*X then r*y <= M -/
theorem step (p r a X y M : Nat) (hr : 0 < r) (hX : r * X ≤ M) (ha : (p + r) * a ≤ M)
    (hy : (p + r) * y ≤ (p + r) * a + p * X) : r * y ≤ M := by
  have hpos : 0 < p + r := by omega
  apply Nat.le_of_mul_le_mul_left _ hpos
  calc (p + r) * (r * y) = r * ((p + r) * y) := by
          rw [← Nat.mul_assoc, ← Nat.mul_assoc, Nat.mul_comm (p + r) r]
    _ ≤ r * ((p + r) * a + p * X) := Nat.mul_le_mul_left _ hy
    _ = r * ((p + r) * a) + p * (r * X) := by
          rw [Nat.mul_add, Nat.mul_left_comm r p X]
    _ ≤ r * M + p * M := Nat.add_le_add (Nat.mul_le_mul_left _ ha) (Nat.mul_le_mul_left _ hX)
    _ = (p + r) * M := by rw [Nat.add_mul, Nat.add_comm]

/-- the bounded-induction theorem -/
theorem psi_bound (s : Nat → Nat) (a p r : Nat) (hr : 0 < r)
    (h : ∀ n, (p + r) * s (n + 1) ≤ (p + r) * a + p * runMax s n) :
    ∀ n, r * runMax s n ≤ max (r * s 0) ((p + r) * a) := by
  intro n
  induction n with
  | zero => exact Nat.le_max_left _ _
  | succ n ih =>
      have hy := step p r a (runMax s n) (s (n + 1)) _ hr ih (Nat.le_max_right _ _) (h n)
      unfold runMax
      rcases Nat.le_total (runMax s n) (s (n + 1)) with hAB | hAB
      · rw [Nat.max_eq_right hAB]; exact hy
      · rw [Nat.max_eq_left hAB]; exact ih

/-- corollary: every term is bounded -/
theorem psi_bound_each (s : Nat → Nat) (a p r : Nat) (hr : 0 < r)
    (h : ∀ n, (p + r) * s (n + 1) ≤ (p + r) * a + p * runMax s n) (n : Nat) :
    r * s n ≤ max (r * s 0) ((p + r) * a) :=
  Nat.le_trans (Nat.mul_le_mul_left _ (le_runMax s n n (Nat.le_refl _))) (psi_bound s a p r hr h n)

/-- non-vacuity: b = 2/5 (p=2, r=3), a = 3, s constant 5 = a/(1-b): hypothesis tight, conclusion tight -/
example : ∀ n, 3 * runMax (fun _ => 5) n ≤ max (3 * 5) ((2 + 3) * 3) := by
  apply psi_bound (fun _ => 5) 3 2 3 (by decide)
  intro n
  have : ∀ k, runMax (fun _ => 5) k = 5 := by
    intro k; induction k with
    | zero => rfl
    | succ k ih => simp [runMax, ih]
  rw [this]; decide

/-- sanity: the hypothesis actually binds (a violating sequence fails it) -/
example : ¬ ((2 + 3) * 100 ≤ (2 + 3) * 3 + 2 * 5) := by decide
