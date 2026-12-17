import Mathlib

/-!
# A Landau-type reduction for Collatz (elementary, formalized)

`E x` counts the `n ∈ [1, x]` whose orbit never reaches 1.  One bad orbit through `a` forces
`E (2^j * a) ≥ j + 1` (its dyadic multiples are bad too).  Hence an upper bound on `E` that beats
this signal along the dyadic multiples of every `a` proves the conjecture.  This is the analogue
of "an upper bound for a positive statistic controls every zero"; the published signal
`E x ≥ x^0.84` (Krasikov–Lagarias 2003) is NOT formalized here — only the logarithmic one.

We also record the sign conjugacy `T₁(-n) = -T₋₁(n)`: 3x+1 on all of ℤ is conjugate to 3x−1,
which has nontrivial cycles (5 → 7 → 10 → 5), so any proof must use the sign of `n`.
-/

namespace Collatz

/-- The Terras map on ℕ. -/
def T (n : ℕ) : ℕ := if n % 2 = 0 then n / 2 else (3 * n + 1) / 2

/-- `n` reaches 1 under iteration of `T`. -/
def Reaches1 (n : ℕ) : Prop := ∃ k, T^[k] n = 1

lemma T_two_mul (n : ℕ) : T (2 * n) = n := by
  unfold T; split_ifs with h <;> omega

lemma reaches1_of_two_mul {n : ℕ} (h : Reaches1 (2 * n)) : Reaches1 n := by
  obtain ⟨k, hk⟩ := h
  cases k with
  | zero => simp at hk
  | succ k => exact ⟨k, by rwa [Function.iterate_succ_apply, T_two_mul] at hk⟩

lemma not_reaches1_two_pow_mul {a : ℕ} (h : ¬ Reaches1 a) (j : ℕ) : ¬ Reaches1 (2 ^ j * a) := by
  induction j with
  | zero => simpa using h
  | succ j ih =>
    intro hr
    apply ih
    have e : 2 ^ (j + 1) * a = 2 * (2 ^ j * a) := by ring
    rw [e] at hr
    exact reaches1_of_two_mul hr

open Classical in
/-- The exceptional counting function `E x = #{1 ≤ n ≤ x : n does not reach 1}`. -/
noncomputable def E (x : ℕ) : ℕ := ((Finset.Icc 1 x).filter (fun n => ¬ Reaches1 n)).card

/-- One bad orbit is a visible signal: if `a ≥ 1` does not reach 1 then `E (2^j a) ≥ j + 1`. -/
theorem le_E_of_bad {a : ℕ} (ha : a ≠ 0) (h : ¬ Reaches1 a) (j : ℕ) : j + 1 ≤ E (2 ^ j * a) := by
  classical
  have hinj : Function.Injective (fun i : ℕ => 2 ^ i * a) := by
    intro i i' hii
    have := Nat.eq_of_mul_eq_mul_right (Nat.pos_of_ne_zero ha) hii
    exact Nat.pow_right_injective (le_refl 2) this
  calc j + 1 = ((Finset.range (j + 1)).image (fun i => 2 ^ i * a)).card := by
        rw [Finset.card_image_of_injective _ hinj, Finset.card_range]
    _ ≤ E (2 ^ j * a) := by
        unfold E
        apply Finset.card_le_card
        intro n hn
        simp only [Finset.mem_image, Finset.mem_range] at hn
        obtain ⟨i, hi, rfl⟩ := hn
        simp only [Finset.mem_filter, Finset.mem_Icc]
        refine ⟨⟨?_, ?_⟩, not_reaches1_two_pow_mul h i⟩
        · exact Nat.one_le_iff_ne_zero.mpr (mul_ne_zero (pow_ne_zero _ two_ne_zero) ha)
        · gcongr
          omega

/-- **Reduction.** If along the dyadic multiples of every `a ≥ 1` the exceptional count is
eventually below the logarithmic signal, then every `n ≥ 1` reaches 1 (no cycle, no divergence). -/
theorem collatz_of_E_small (hE : ∀ a, a ≠ 0 → ∃ j, E (2 ^ j * a) ≤ j) :
    ∀ n, n ≠ 0 → Reaches1 n := by
  intro n hn
  by_contra h
  obtain ⟨j, hj⟩ := hE n hn
  have := le_E_of_bad hn h j
  omega

/-- Conversely the conjecture makes `E` vanish: the reduction is an equivalence. -/
theorem E_eq_zero_of_collatz (hC : ∀ n, n ≠ 0 → Reaches1 n) (x : ℕ) : E x = 0 := by
  classical
  unfold E
  rw [Finset.card_eq_zero, Finset.filter_eq_empty_iff]
  intro n hn
  simp only [Finset.mem_Icc] at hn
  exact not_not.mpr (hC n (by omega))

/-- 3x+d on ℤ (Terras form). -/
def Tz (d : ℤ) (n : ℤ) : ℤ := if n % 2 = 0 then n / 2 else (3 * n + d) / 2

/-- **Sign conjugacy.** `n ↦ -n` conjugates 3x+1 to 3x−1 on ℤ. -/
theorem Tz_neg (n : ℤ) : Tz 1 (-n) = -Tz (-1) n := by
  unfold Tz; split_ifs <;> omega

/-- 3x−1 has the nontrivial positive cycle 5 → 7 → 10 → 5, i.e. 3x+1 has the cycle −5 → −7 → −10. -/
example : Tz (-1) 5 = 7 ∧ Tz (-1) 7 = 10 ∧ Tz (-1) 10 = 5 := by decide

/-- **Periodic 1-heavy parity ⇒ negative.**  If `n (2^L - 3^k) = c` with `c > 0` (the cycle
equation, `c` the positive parity-vector sum) and `3^k > 2^L` (odd density above log 2 / log 3),
then `n < 0`.  So a positive integer cycle must be "1-light", and every 1-heavy periodic
pattern is realised, if at all, by a negative rational. -/
theorem neg_of_heavy_cycle_eq {n c : ℤ} {L k : ℕ} (hc : 0 < c) (hheavy : (2 : ℤ) ^ L < 3 ^ k)
    (heq : n * (2 ^ L - 3 ^ k) = c) : n < 0 := by
  by_contra hn
  push Not at hn
  have : n * ((2 : ℤ) ^ L - 3 ^ k) ≤ 0 :=
    mul_nonpos_of_nonneg_of_nonpos hn (by linarith)
  linarith

end Collatz

#print axioms Collatz.collatz_of_E_small
#print axioms Collatz.Tz_neg
#print axioms Collatz.neg_of_heavy_cycle_eq
