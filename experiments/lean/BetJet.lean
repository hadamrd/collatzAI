import BetT1

/-!
# Collision jets at the barrier h = −1: the parity law (paper/half_ae_lq.md §7, claim 1)

`BetT1` conventions: `h` plays g⁻¹, a word is its exponent (partial-sum) sequence `E : ℕ → ℕ`, and
`Dh E F n h = Σ_{i<n} 3^i (h^{E i} − h^{F i})` is the level-n collision function of two words.
Partial sums have equal parities up to index i iff the letters do, so `E i % 2 = F i % 2` for i < N is
"the first N letters have the same parities".

* `pow_sub_neg_one_pow_dvd` : (h + 1) ∣ h^S − (−1)^S.
* `Dh_sub_Dh_neg_one`       : (h + 1) ∣ D(h) − D(−1)  (every lens is congruent to the barrier mod 3^{v₃(h+1)}).
* `parity_law_neg_one`      : for N ≤ n, 3^N ∣ D(−1) ↔ the first N exponents agree in parity.
* `parity_val_exact`        : if they agree below J and differ at J < n, then 3^J ∣ D(−1) and ¬ 3^{J+1} ∣ D(−1).
* `parity_law_shell`        : for N ≤ n and 3^s ∣ h + 1 with N ≤ s, 3^N ∣ D(h) ↔ the first N parities agree.
-/

open Finset

namespace BetJet

open BetT1

theorem pow_sub_neg_one_pow_dvd (S : ℕ) (h : ℤ) : (h + 1) ∣ h ^ S - (-1) ^ S := by
  have := sub_dvd_pow_sub_pow h (-1) S
  simpa [sub_neg_eq_add] using this

theorem Dh_sub_Dh_neg_one (E F : ℕ → ℕ) (n : ℕ) (h : ℤ) :
    (h + 1) ∣ Dh E F n h - Dh E F n (-1) := by
  have key : Dh E F n h - Dh E F n (-1) =
      ∑ i ∈ range n, (3 ^ i * (h ^ E i - (-1) ^ E i) - 3 ^ i * (h ^ F i - (-1) ^ F i)) := by
    unfold Dh Yh
    simp only [mul_sub, Finset.sum_sub_distrib]
    ring
  rw [key]
  exact Finset.dvd_sum (fun i _ => dvd_sub (dvd_mul_of_dvd_right (pow_sub_neg_one_pow_dvd _ _) _)
    (dvd_mul_of_dvd_right (pow_sub_neg_one_pow_dvd _ _) _))

/-- The barrier term of index i. -/
def tm (E F : ℕ → ℕ) (i : ℕ) : ℤ := (-1) ^ E i - (-1) ^ F i

theorem Dh_neg_one_eq (E F : ℕ → ℕ) (n : ℕ) :
    Dh E F n (-1) = ∑ i ∈ range n, 3 ^ i * tm E F i := by
  unfold Dh Yh tm
  rw [← Finset.sum_sub_distrib]
  exact Finset.sum_congr rfl (fun i _ => by ring)

theorem tm_eq_zero {E F : ℕ → ℕ} {i : ℕ} (hp : E i % 2 = F i % 2) : tm E F i = 0 := by
  unfold tm
  rw [neg_one_pow_eq_pow_mod_two (n := E i), neg_one_pow_eq_pow_mod_two (n := F i), hp, sub_self]

theorem tm_not_dvd {E F : ℕ → ℕ} {i : ℕ} (hp : E i % 2 ≠ F i % 2) : ¬ (3 : ℤ) ∣ tm E F i := by
  unfold tm
  rw [neg_one_pow_eq_pow_mod_two (n := E i), neg_one_pow_eq_pow_mod_two (n := F i)]
  rcases Nat.mod_two_eq_zero_or_one (E i) with ha | ha <;>
    rcases Nat.mod_two_eq_zero_or_one (F i) with hb | hb <;>
    simp only [ha, hb] at hp ⊢ <;> first | exact absurd rfl hp | decide

/-- Generic valuation step: a 3-adic digit sum whose first nonzero digit (index J) is a unit. -/
theorem digit_not_dvd (t : ℕ → ℤ) {n J : ℕ} (hJ : J < n) (h0 : ∀ i < J, t i = 0)
    (hu : ¬ (3 : ℤ) ∣ t J) : ¬ (3 : ℤ) ^ (J + 1) ∣ ∑ i ∈ range n, 3 ^ i * t i := by
  obtain ⟨k, rfl⟩ : ∃ k, n = (J + 1) + k := ⟨n - (J + 1), by omega⟩
  rw [Finset.sum_range_add, Finset.sum_range_succ]
  have hlow : ∑ i ∈ range J, (3 : ℤ) ^ i * t i = 0 :=
    Finset.sum_eq_zero (fun i hi => by rw [h0 i (Finset.mem_range.mp hi), mul_zero])
  have hhigh : (3 : ℤ) ^ (J + 1) ∣ ∑ x ∈ range k, 3 ^ (J + 1 + x) * t (J + 1 + x) :=
    Finset.dvd_sum (fun x _ => Dvd.dvd.mul_right (pow_dvd_pow 3 (by omega)) _)
  rw [hlow, zero_add]
  intro hd
  have h2 : (3 : ℤ) ^ (J + 1) ∣ 3 ^ J * t J := by
    have := dvd_sub hd hhigh
    rwa [add_sub_cancel_right] at this
  rw [pow_succ] at h2
  exact hu ((mul_dvd_mul_iff_left (pow_ne_zero J (by norm_num : (3 : ℤ) ≠ 0))).mp h2)

theorem parity_val_exact (E F : ℕ → ℕ) {n J : ℕ} (hJ : J < n)
    (h0 : ∀ i < J, E i % 2 = F i % 2) (hJp : E J % 2 ≠ F J % 2) :
    (3 : ℤ) ^ J ∣ Dh E F n (-1) ∧ ¬ (3 : ℤ) ^ (J + 1) ∣ Dh E F n (-1) := by
  rw [Dh_neg_one_eq]
  refine ⟨Finset.dvd_sum (fun i _ => ?_), digit_not_dvd _ hJ (fun i hi => tm_eq_zero (h0 i hi))
    (tm_not_dvd hJp)⟩
  by_cases hi : i < J
  · rw [tm_eq_zero (h0 i hi), mul_zero]; exact dvd_zero _
  · exact dvd_mul_of_dvd_left (pow_dvd_pow 3 (by omega)) _

theorem parity_law_neg_one (E F : ℕ → ℕ) {n N : ℕ} (hN : N ≤ n) :
    (3 : ℤ) ^ N ∣ Dh E F n (-1) ↔ ∀ i < N, E i % 2 = F i % 2 := by
  constructor
  · intro hd
    by_contra hneg
    have hex : ∃ i, i < N ∧ E i % 2 ≠ F i % 2 := by
      simp only [not_forall] at hneg
      obtain ⟨i, hi, hne⟩ := hneg
      exact ⟨i, hi, hne⟩
    let J := Nat.find hex
    have hJ : J < N ∧ E J % 2 ≠ F J % 2 := Nat.find_spec hex
    have h0 : ∀ i < J, E i % 2 = F i % 2 := by
      intro i hi
      by_contra hne
      exact Nat.find_min hex hi ⟨by omega, hne⟩
    have hv := (parity_val_exact E F (by omega : J < n) h0 hJ.2).2
    exact hv (dvd_trans (pow_dvd_pow 3 (by omega)) hd)
  · intro hp
    rw [Dh_neg_one_eq]
    refine Finset.dvd_sum (fun i _ => ?_)
    by_cases hi : i < N
    · rw [tm_eq_zero (hp i hi), mul_zero]; exact dvd_zero _
    · exact dvd_mul_of_dvd_left (pow_dvd_pow 3 (by omega)) _

theorem parity_law_shell (E F : ℕ → ℕ) {n N s : ℕ} (hN : N ≤ n) (hs : N ≤ s) {h : ℤ}
    (hh : (3 : ℤ) ^ s ∣ h + 1) :
    (3 : ℤ) ^ N ∣ Dh E F n h ↔ ∀ i < N, E i % 2 = F i % 2 := by
  have hd : (3 : ℤ) ^ N ∣ Dh E F n h - Dh E F n (-1) :=
    dvd_trans (dvd_trans (pow_dvd_pow 3 hs) hh) (Dh_sub_Dh_neg_one E F n h)
  rw [← parity_law_neg_one E F hN]
  constructor
  · intro a
    have := dvd_sub a hd
    rwa [sub_sub_cancel] at this
  · intro b
    have := dvd_add hd b
    rwa [sub_add_cancel] at this

end BetJet
