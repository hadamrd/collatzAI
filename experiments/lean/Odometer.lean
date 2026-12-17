import Mathlib

/-!
# The isometric move of the dual chain is an odometer

The isometric move of the dual chain is `x ↦ (x−2)/4` on ℤ₃; its inverse is `x ↦ 4x+2`.
We prove that the inverse, `f x = (4x+2) mod 3^n`, is a single cycle of length `3^n` on `ℤ/3^n`, i.e. an odometer.
Then `(x−2)/4` is a single cycle too.

Precisely, the orbit of 0 returns to 0 after `k` steps iff `3^n ∣ k`, so the period of 0 is `3^n`, the size of
the whole space.

The key input is lifting the exponent: `v₃(4^k − 1) = 1 + v₃(k)`.

Used in `paper/kl_limit_theory.md`:
- Prop 5, density sketch: the orbit of −1 under `y ↦ y/4` is dense.
- Prop 6: κ_n is a spectral average along an odometer.
-/

namespace Odometer

/-- `c k = f^[k] 0` before reduction: `c (k+1) = 4 c k + 2`. -/
def c : ℕ → ℕ
  | 0 => 0
  | k + 1 => 4 * c k + 2

lemma c_closed (k : ℕ) : 3 * c k + 2 = 2 * 4 ^ k := by
  induction k with
  | zero => simp [c]
  | succ k ih => rw [c, pow_succ]; linarith [ih]

def f (n x : ℕ) : ℕ := (4 * x + 2) % 3 ^ n

lemma iter (n k : ℕ) : (f n)^[k] 0 = c k % 3 ^ n := by
  induction k with
  | zero => simp [c]
  | succ k ih =>
    rw [Function.iterate_succ_apply', ih]
    exact Nat.ModEq.add_right 2 (Nat.ModEq.mul_left 4 (Nat.mod_modEq (c k) (3 ^ n)))

/-- **Odometer.** `f^[k] 0 = 0 ↔ 3^n ∣ k`. -/
theorem orbit_zero (n k : ℕ) : (f n)^[k] 0 = 0 ↔ 3 ^ n ∣ k := by
  rw [iter, ← Nat.dvd_iff_mod_eq_zero]
  rcases Nat.eq_zero_or_pos k with rfl | hk
  · simp [c]
  have h4 : 4 ≤ 4 ^ k := by
    calc 4 = 4 ^ 1 := by norm_num
      _ ≤ 4 ^ k := Nat.pow_le_pow_right (by norm_num) hk
  have h3c : 3 * c k = 2 * (4 ^ k - 1) := by
    have := c_closed k; generalize 4 ^ k = P at *; omega
  have hne : 4 ^ k - 1 ≠ 0 := by omega
  have : Fact (Nat.Prime 3) := ⟨Nat.prime_three⟩
  have hlte : padicValNat 3 (4 ^ k - 1) = 1 + padicValNat 3 k := by
    have := padicValNat.pow_sub_pow (p := 3) (x := 4) (y := 1) (by decide) (by norm_num)
      (by norm_num) (by norm_num) hk.ne'
    rw [one_pow] at this
    rw [this]; norm_num
  calc 3 ^ n ∣ c k ↔ 3 ^ (n + 1) ∣ 3 * c k := by
        rw [pow_succ', Nat.mul_dvd_mul_iff_left (by norm_num)]
    _ ↔ 3 ^ (n + 1) ∣ 4 ^ k - 1 := by
        rw [h3c]; exact Nat.Coprime.dvd_mul_left (Nat.Coprime.pow_left _ (by norm_num))
    _ ↔ n + 1 ≤ 1 + padicValNat 3 k := by rw [padicValNat_dvd_iff_le hne, hlte]
    _ ↔ n ≤ padicValNat 3 k := by omega
    _ ↔ 3 ^ n ∣ k := (padicValNat_dvd_iff_le hk.ne').symm

/-- The period of 0 is exactly `3^n`, i.e. `f` is a single `3^n`-cycle on `ℤ/3^n`. -/
theorem single_cycle (n : ℕ) :
    (f n)^[3 ^ n] 0 = 0 ∧ ∀ k, 0 < k → k < 3 ^ n → (f n)^[k] 0 ≠ 0 := by
  refine ⟨(orbit_zero n _).2 dvd_rfl, fun k hk hlt h => ?_⟩
  have := Nat.le_of_dvd hk ((orbit_zero n k).1 h)
  omega

end Odometer

#print axioms Odometer.single_cycle
