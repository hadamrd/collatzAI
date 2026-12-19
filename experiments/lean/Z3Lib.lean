/-! Z3Lib: shared finite-level 3-adic library (Workstream 0, paper/workstream0.md).

E1 (this file, first lemma): finite sums over residues x < N with exact rational values, and the
lift (fibre) decomposition
    Σ_{x < 3^(n+1)} f x = Σ_{x < 3^n} (f x + f (x + 3^n) + f (x + 2·3^n)),
i.e. every residue mod 3^(n+1) is uniquely x + j·3^n with x < 3^n, j < 3 (the three lifts of the
cell x mod 3^n).  Core Lean only (`Rat` is in core). -/

namespace Z3

/-- Σ_{x < N} f x. -/
def sumR : Nat → (Nat → Rat) → Rat
  | 0, _ => 0
  | N + 1, f => sumR N f + f N

@[simp] theorem sumR_zero (f : Nat → Rat) : sumR 0 f = 0 := rfl
theorem sumR_succ (N : Nat) (f : Nat → Rat) : sumR (N + 1) f = sumR N f + f N := rfl

theorem sumR_add (N : Nat) (f g : Nat → Rat) :
    sumR N (fun x => f x + g x) = sumR N f + sumR N g := by
  induction N with
  | zero => simp only [sumR_zero]; grind
  | succ N ih => simp only [sumR_succ, ih]; grind

theorem sumR_mul (N : Nat) (c : Rat) (f : Nat → Rat) :
    sumR N (fun x => c * f x) = c * sumR N f := by
  induction N with
  | zero => simp only [sumR_zero]; grind
  | succ N ih => simp only [sumR_succ, ih]; grind

theorem sumR_nonneg (N : Nat) (f : Nat → Rat) (h : ∀ x, x < N → 0 ≤ f x) : 0 ≤ sumR N f := by
  induction N with
  | zero => exact Rat.le_refl
  | succ N ih =>
    rw [sumR_succ]
    exact Rat.add_nonneg (ih (fun x hx => h x (by omega))) (h N (by omega))

theorem sumR_congr (N : Nat) (f g : Nat → Rat) (h : ∀ x, x < N → f x = g x) :
    sumR N f = sumR N g := by
  induction N with
  | zero => rfl
  | succ N ih => rw [sumR_succ, sumR_succ, ih (fun x hx => h x (by omega)), h N (by omega)]

/-- splitting a range: Σ_{x < a+b} f = Σ_{x<a} f + Σ_{x<b} f (a + x). -/
theorem sumR_append (a b : Nat) (f : Nat → Rat) :
    sumR (a + b) f = sumR a f + sumR b (fun x => f (a + x)) := by
  induction b with
  | zero => simp only [sumR_zero, Nat.add_zero]; grind
  | succ b ih =>
    rw [show a + (b + 1) = (a + b) + 1 by omega, sumR_succ, ih, sumR_succ]
    grind

/-- **E1. Lift decomposition.** Sums over residues mod 3^(n+1) split over the three lifts of each
residue mod 3^n. -/
theorem sum_lift (n : Nat) (f : Nat → Rat) :
    sumR (3 ^ (n + 1)) f =
      sumR (3 ^ n) (fun x => f x + f (x + 3 ^ n) + f (x + 2 * 3 ^ n)) := by
  have h3 : 3 ^ (n + 1) = 3 ^ n + 3 ^ n + 3 ^ n := by rw [Nat.pow_succ]; omega
  rw [h3, sumR_append, sumR_append, sumR_add, sumR_add]
  have e1 : sumR (3 ^ n) (fun x => f (3 ^ n + x)) = sumR (3 ^ n) (fun x => f (x + 3 ^ n)) :=
    sumR_congr _ _ _ (fun x _ => by rw [Nat.add_comm])
  have e2 : sumR (3 ^ n) (fun x => f (3 ^ n + 3 ^ n + x)) =
      sumR (3 ^ n) (fun x => f (x + 2 * 3 ^ n)) :=
    sumR_congr _ _ _ (fun x _ => by congr 1; omega)
  rw [e1, e2]

/-- existence half of the lift bijection: x < 3^(n+1) is (x % 3^n) + (x / 3^n)·3^n with digit < 3. -/
theorem lift_digit (n x : Nat) (hx : x < 3 ^ (n + 1)) :
    x = x % 3 ^ n + (x / 3 ^ n) * 3 ^ n ∧ x / 3 ^ n < 3 ∧ x % 3 ^ n < 3 ^ n := by
  have hp : 0 < 3 ^ n := Nat.pow_pos (by decide)
  refine ⟨?_, ?_, Nat.mod_lt _ hp⟩
  · have := Nat.mod_add_div x (3 ^ n); rw [Nat.mul_comm] at this; omega
  · apply Nat.div_lt_of_lt_mul; rw [Nat.pow_succ] at hx; exact hx

/-- range half: r < 3^n and d < 3 give r + d·3^n < 3^(n+1). -/
theorem lift_lt (n r d : Nat) (hr : r < 3 ^ n) (hd : d < 3) : r + d * 3 ^ n < 3 ^ (n + 1) := by
  rw [Nat.pow_succ]
  have : d * 3 ^ n ≤ 2 * 3 ^ n := Nat.mul_le_mul_right _ (by omega)
  omega

/-- uniqueness half: the representation r + d·3^n (r < 3^n) determines r = x % 3^n, d = x / 3^n.
Together with `lift_digit` and `lift_lt`: (r, d) ↦ r + d·3^n is a bijection
[0,3^n) × [0,3) → [0,3^(n+1)). -/
theorem lift_unique (n r d : Nat) (hr : r < 3 ^ n) :
    (r + d * 3 ^ n) % 3 ^ n = r ∧ (r + d * 3 ^ n) / 3 ^ n = d := by
  have hp : 0 < 3 ^ n := Nat.pow_pos (by decide)
  constructor
  · rw [Nat.add_mul_mod_self_right, Nat.mod_eq_of_lt hr]
  · rw [Nat.add_mul_div_right _ _ hp, Nat.div_eq_of_lt hr, Nat.zero_add]

end Z3

/-! Statement audit: `Z3LibAudit.lean` (exact #eval cases vs Python Fractions; wrong variants
evaluate false) and a fresh-agent review (2026-12-19; found lift_digit weaker than its old
docstring, fixed by adding lift_lt and lift_unique). -/
