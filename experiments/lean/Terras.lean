import Mathlib

/-!
# Terras' congruence and the spacing lemma

`pv t n` is the parity vector of the first `t` Terras steps of `n`.  Terras' theorem (one direction of his
bijection): two naturals have the same length-`t` parity vector iff they are congruent mod `2^t`.

Corollary (spacing lemma, used by the "spacing squeeze" in `paper/LOG.md`): distinct naturals closer than `2^t`
have different `t`-step parity futures.  In a Collatz cycle, the elements lying in a window of length `< 2^t`
therefore have pairwise distinct length-`t` futures.
-/

namespace Collatz

/-- The Terras map on ℕ. -/
def T (n : ℕ) : ℕ := if n % 2 = 0 then n / 2 else (3 * n + 1) / 2

/-- Parity vector of the first `t` Terras steps. -/
def pv : ℕ → ℕ → List Bool
  | 0, _ => []
  | t + 1, n => decide (n % 2 = 1) :: pv t (T n)

lemma T_even (a : ℕ) : T (2 * a) = a := by unfold T; split_ifs <;> omega

lemma T_odd (a : ℕ) : T (2 * a + 1) = 3 * a + 2 := by unfold T; split_ifs <;> omega

lemma two_pow_succ_dvd_iff (t : ℕ) (x : ℤ) : (2 : ℤ) ^ (t + 1) ∣ 2 * x ↔ (2 : ℤ) ^ t ∣ x := by
  rw [pow_succ, mul_comm ((2 : ℤ) ^ t) 2]
  exact mul_dvd_mul_iff_left two_ne_zero

lemma two_pow_dvd_three_mul_iff (t : ℕ) (x : ℤ) : (2 : ℤ) ^ t ∣ 3 * x ↔ (2 : ℤ) ^ t ∣ x := by
  constructor
  · intro h
    have hc : IsCoprime ((2 : ℤ) ^ t) 3 := by
      apply IsCoprime.pow_left
      exact ⟨-1, 1, by norm_num⟩
    exact hc.dvd_of_dvd_mul_left h
  · intro h; exact Dvd.dvd.mul_left h 3

/-- One Terras step: congruence mod `2^(t+1)` = same parity and congruent images mod `2^t`. -/
lemma key (t m n : ℕ) :
    m % 2 ^ (t + 1) = n % 2 ^ (t + 1) ↔ (m % 2 = n % 2 ∧ T m % 2 ^ t = T n % 2 ^ t) := by
  have hpar : ∀ x : ℕ, x % 2 ^ (t + 1) % 2 = x % 2 := fun x =>
    Nat.mod_mod_of_dvd x (dvd_pow_self 2 (Nat.succ_ne_zero t))
  obtain ⟨a, ha | ha⟩ : ∃ a, m = 2 * a ∨ m = 2 * a + 1 := ⟨m / 2, by omega⟩ <;>
  obtain ⟨b, hb | hb⟩ : ∃ b, n = 2 * b ∨ n = 2 * b + 1 := ⟨n / 2, by omega⟩ <;> subst ha hb
  · -- even, even
    rw [T_even, T_even]
    have h1 : (2 * a) % 2 ^ (t + 1) = (2 * b) % 2 ^ (t + 1) ↔ a % 2 ^ t = b % 2 ^ t := by
      change Nat.ModEq _ _ _ ↔ Nat.ModEq _ _ _
      rw [Nat.modEq_iff_dvd, Nat.modEq_iff_dvd]
      push_cast
      rw [show (2 : ℤ) * b - 2 * a = 2 * (b - a) by ring]
      exact two_pow_succ_dvd_iff t _
    rw [h1]; constructor
    · intro h; exact ⟨by omega, h⟩
    · intro h; exact h.2
  · -- even, odd: both sides false
    constructor
    · intro h; have := congrArg (· % 2) h; simp only [hpar] at this; omega
    · intro h; omega
  · -- odd, even: both sides false
    constructor
    · intro h; have := congrArg (· % 2) h; simp only [hpar] at this; omega
    · intro h; omega
  · -- odd, odd
    rw [T_odd, T_odd]
    have h1 : (2 * a + 1) % 2 ^ (t + 1) = (2 * b + 1) % 2 ^ (t + 1) ↔
        (3 * a + 2) % 2 ^ t = (3 * b + 2) % 2 ^ t := by
      change Nat.ModEq _ _ _ ↔ Nat.ModEq _ _ _
      rw [Nat.modEq_iff_dvd, Nat.modEq_iff_dvd]
      push_cast
      rw [show (2 : ℤ) * b + 1 - (2 * a + 1) = 2 * (b - a) by ring,
          show (3 : ℤ) * b + 2 - (3 * a + 2) = 3 * (b - a) by ring,
          two_pow_succ_dvd_iff, two_pow_dvd_three_mul_iff]
    rw [h1]; constructor
    · intro h; exact ⟨by omega, h⟩
    · intro h; exact h.2

/-- **Terras.** Same length-`t` parity vector ⇔ congruent mod `2^t`. -/
theorem pv_eq_iff (t : ℕ) : ∀ m n : ℕ, pv t m = pv t n ↔ m % 2 ^ t = n % 2 ^ t := by
  induction t with
  | zero => intro m n; simp [pv, Nat.mod_one]
  | succ t ih =>
    intro m n
    simp only [pv, List.cons.injEq, ih, key, decide_eq_decide]
    constructor
    · rintro ⟨h1, h2⟩; exact ⟨by omega, h2⟩
    · rintro ⟨h1, h2⟩; exact ⟨by omega, h2⟩

/-- **Spacing lemma.** Distinct naturals closer than `2^t` have different `t`-step parity futures. -/
theorem pv_ne_of_close {t m n : ℕ} (hmn : m < n) (hclose : n < m + 2 ^ t) : pv t m ≠ pv t n := by
  intro h
  have hmod : m % 2 ^ t = n % 2 ^ t := (pv_eq_iff t m n).1 h
  have hd : 2 ^ t ∣ n - m := (Nat.modEq_iff_dvd' hmn.le).1 hmod
  have hpos : 0 < n - m := by omega
  have := Nat.le_of_dvd hpos hd
  omega

end Collatz

#print axioms Collatz.pv_eq_iff
#print axioms Collatz.pv_ne_of_close
