import BetT1

/-!
# Bet 2′, torsion lemma core (night loop N3; paper/bet2prime_outline.md §5b "torsion lemma")

Over the integers, `h` plays g⁻¹. If `3^n ∣ h + 1` (g is 3-adically within 3^n of −1), then a word's
level-n value is congruent mod 3^n to the signed balanced-ternary number `Σ_{i<n} 3^i (−1)^{E i}`, and
signed sums with digits ±1 are injective mod 3^n. Hence two words collide at level n exactly when
their exponent sequences agree in parity at every position i < n.

* `Yh_torsion`      : 3^n ∣ h + 1 ⇒ 3^n ∣ Yh E n h − Σ_{i<n} 3^i (−1)^{E i}.
* `signed_inj`      : digits c i ∈ {−2, 0, 2} and 3^n ∣ Σ_{i<n} 3^i c i ⇒ c i = 0 for i < n.
* `torsion_collide` : 3^n ∣ h + 1 ⇒ (3^n ∣ Dh E F n h ↔ ∀ i < n, E i % 2 = F i % 2).
-/

open Finset BetT1

namespace BetTorsion

/-- Signed balanced-ternary value of the parity pattern of `E`. -/
def Sgn (E : ℕ → ℕ) (n : ℕ) : ℤ := ∑ i ∈ range n, 3 ^ i * (-1 : ℤ) ^ E i

theorem Yh_torsion (E : ℕ → ℕ) (n : ℕ) {h : ℤ} (hh : (3 : ℤ) ^ n ∣ h + 1) :
    (3 : ℤ) ^ n ∣ Yh E n h - Sgn E n := by
  unfold Yh Sgn
  rw [← Finset.sum_sub_distrib]
  apply Finset.dvd_sum
  intro i _
  rw [← mul_sub]
  apply Dvd.dvd.mul_left
  have h1 : h - (-1) ∣ h ^ E i - (-1) ^ E i := sub_dvd_pow_sub_pow h (-1) (E i)
  rw [sub_neg_eq_add] at h1
  exact hh.trans h1

theorem signed_inj : ∀ (n : ℕ) (c : ℕ → ℤ), (∀ i, c i = -2 ∨ c i = 0 ∨ c i = 2) →
    (3 : ℤ) ^ n ∣ ∑ i ∈ range n, 3 ^ i * c i → ∀ i < n, c i = 0
  | 0, _, _, _, i, hi => absurd hi (Nat.not_lt_zero i)
  | n + 1, c, hc, hd, i, hi => by
    rw [Finset.sum_range_succ'] at hd
    simp only [pow_zero, one_mul] at hd
    have hsplit : ∑ k ∈ range n, (3 : ℤ) ^ (k + 1) * c (k + 1)
        = 3 * ∑ k ∈ range n, 3 ^ k * c (k + 1) := by
      rw [Finset.mul_sum]; apply Finset.sum_congr rfl; intro k _; ring
    rw [hsplit] at hd
    set S := ∑ k ∈ range n, (3 : ℤ) ^ k * c (k + 1) with hS
    have h3 : (3 : ℤ) ∣ 3 * S + c 0 := (dvd_pow_self 3 (Nat.succ_ne_zero n)).trans hd
    have hc0 : c 0 = 0 := by
      have : (3 : ℤ) ∣ c 0 := (Int.dvd_add_right (dvd_mul_right 3 S)).mp h3
      rcases hc 0 with h | h | h <;> rw [h] at this ⊢ <;> omega
    rw [hc0, add_zero, pow_succ, mul_comm ((3 : ℤ) ^ n) 3] at hd
    have hdS : (3 : ℤ) ^ n ∣ S := (mul_dvd_mul_iff_left (by norm_num : (3 : ℤ) ≠ 0)).mp hd
    have ih := signed_inj n (fun k => c (k + 1)) (fun k => hc (k + 1)) hdS
    rcases i with _ | j
    · exact hc0
    · exact ih j (by omega)

theorem neg_one_pow_cases (A : ℕ) : (-1 : ℤ) ^ A = if A % 2 = 0 then 1 else -1 := by
  rw [neg_one_pow_eq_pow_mod_two]
  rcases Nat.mod_two_eq_zero_or_one A with h | h <;> simp [h]

theorem sign_diff_digit (a b : ℕ) :
    (-1 : ℤ) ^ a - (-1) ^ b = -2 ∨ (-1 : ℤ) ^ a - (-1) ^ b = 0 ∨ (-1 : ℤ) ^ a - (-1) ^ b = 2 := by
  rw [neg_one_pow_cases a, neg_one_pow_cases b]
  split_ifs <;> norm_num

theorem sign_diff_zero_iff (a b : ℕ) : (-1 : ℤ) ^ a - (-1) ^ b = 0 ↔ a % 2 = b % 2 := by
  rw [neg_one_pow_cases a, neg_one_pow_cases b]
  rcases Nat.mod_two_eq_zero_or_one a with ha | ha <;>
    rcases Nat.mod_two_eq_zero_or_one b with hb | hb <;> simp [ha, hb]

theorem Sgn_sub (E F : ℕ → ℕ) (n : ℕ) :
    Sgn E n - Sgn F n = ∑ i ∈ range n, 3 ^ i * ((-1 : ℤ) ^ E i - (-1) ^ F i) := by
  unfold Sgn; rw [← Finset.sum_sub_distrib]
  apply Finset.sum_congr rfl; intro i _; ring

/-- **Torsion collision criterion.** Near g = −1 (3^n ∣ h + 1), two words collide at level n iff
their exponent sequences have the same parity at every position below n. -/
theorem torsion_collide (E F : ℕ → ℕ) (n : ℕ) {h : ℤ} (hh : (3 : ℤ) ^ n ∣ h + 1) :
    (3 : ℤ) ^ n ∣ Dh E F n h ↔ ∀ i < n, E i % 2 = F i % 2 := by
  have hE := Yh_torsion E n hh
  have hF := Yh_torsion F n hh
  have key : Dh E F n h = (Yh E n h - Sgn E n) - (Yh F n h - Sgn F n) + (Sgn E n - Sgn F n) := by
    unfold Dh; ring
  constructor
  · intro hD
    have hS : (3 : ℤ) ^ n ∣ Sgn E n - Sgn F n := by
      have : Sgn E n - Sgn F n = Dh E F n h - ((Yh E n h - Sgn E n) - (Yh F n h - Sgn F n)) := by
        rw [key]; ring
      rw [this]; exact dvd_sub hD (dvd_sub hE hF)
    rw [Sgn_sub] at hS
    intro i hi
    exact (sign_diff_zero_iff _ _).mp
      (signed_inj n (fun i => (-1 : ℤ) ^ E i - (-1) ^ F i) (fun i => sign_diff_digit _ _) hS i hi)
  · intro hpar
    have hS : Sgn E n - Sgn F n = 0 := by
      rw [Sgn_sub]; apply Finset.sum_eq_zero; intro i hi
      rw [(sign_diff_zero_iff _ _).mpr (hpar i (Finset.mem_range.mp hi)), mul_zero]
    rw [key, hS, add_zero]; exact dvd_sub hE hF

end BetTorsion
