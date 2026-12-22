import BetJet
import Mathlib.Data.Nat.Choose.Sum
import Mathlib.RingTheory.Int.Basic
import Mathlib.Algebra.Prime.Lemmas

/-!
# Collision jets at the barrier, claim 2: the shell valuation law (paper/half_ae_lq.md §7)

`BetT1` conventions (equal-length words, level n, integer h). The Taylor coefficients of the collision
function at the barrier h = −1 are (paper)
`T_k = Σ_{i<n} 3^i ((−1)^{E i} C(E i, k) − (−1)^{F i} C(F i, k))`, and `D(−1 + x) = Σ_k (−1)^k T_k x^k`.

* `Dh_taylor`   : D(−1 + x) = Σ_{k<M} (−1)^k T_k x^k, for M above every exponent.
* `shell_lower` : if 3^s ∣ x and 3^b ∣ 3^{k s} T_k for every k < M, then 3^b ∣ D(−1 + x).
* `shell_exact` : if x = 3^s u with 3 ∤ u, and the minimum of v₃(T_k) + k s is attained only at k₀ with value b
  (3^b ∣ 3^{k₀ s} T_{k₀}, 3^{b+1} ∤ 3^{k₀ s} T_{k₀}, 3^{b+1} ∣ 3^{k s} T_k for k ≠ k₀), then v₃(D(−1 + x)) = b.
-/

open Finset

namespace BetJetShell

open BetT1

theorem prime3 : Prime (3 : ℤ) := Int.prime_iff_natAbs_prime.mpr Nat.prime_three

/-- Paper's Taylor coefficient `T_k` at `h = −1`. -/
def T (E F : ℕ → ℕ) (n k : ℕ) : ℤ :=
  ∑ i ∈ range n, 3 ^ i * ((-1) ^ (E i) * ((E i).choose k : ℤ) - (-1) ^ (F i) * ((F i).choose k : ℤ))

theorem neg_one_sq (k : ℕ) : ((-1 : ℤ) ^ k) * (-1) ^ k = 1 := by
  rw [← pow_add, ← two_mul, pow_mul]; norm_num

theorem sign_shift (S k : ℕ) :
    (-1 : ℤ) ^ (S - k) * (S.choose k : ℤ) = (-1) ^ k * ((-1) ^ S * (S.choose k : ℤ)) := by
  by_cases hk : k ≤ S
  · obtain ⟨j, rfl⟩ : ∃ j, S = k + j := ⟨S - k, by omega⟩
    rw [show k + j - k = j by omega, pow_add]
    linear_combination (-((-1 : ℤ) ^ j * ((k + j).choose k : ℤ))) * neg_one_sq k
  · rw [Nat.choose_eq_zero_of_lt (by omega)]; simp

theorem taylor_pow (S M : ℕ) (hS : S < M) (x : ℤ) :
    (-1 + x) ^ S = ∑ k ∈ range M, (-1) ^ k * ((-1) ^ S * (S.choose k : ℤ)) * x ^ k := by
  rw [add_comm, add_pow, Finset.sum_subset (Finset.range_mono (by omega : S + 1 ≤ M))]
  · exact Finset.sum_congr rfl (fun k _ => by rw [← sign_shift]; ring)
  · intro k _ hk
    rw [Finset.mem_range, not_lt] at hk
    rw [Nat.choose_eq_zero_of_lt (by omega)]; simp

theorem Dh_taylor (E F : ℕ → ℕ) (n M : ℕ) (hM : ∀ i < n, E i < M ∧ F i < M) (x : ℤ) :
    Dh E F n (-1 + x) = ∑ k ∈ range M, (-1) ^ k * T E F n k * x ^ k := by
  calc Dh E F n (-1 + x)
      = ∑ i ∈ range n, ∑ k ∈ range M, (-1) ^ k * (3 ^ i * ((-1) ^ (E i) * ((E i).choose k : ℤ)
          - (-1) ^ (F i) * ((F i).choose k : ℤ))) * x ^ k := by
        unfold Dh Yh
        rw [← Finset.sum_sub_distrib]
        refine Finset.sum_congr rfl (fun i hi => ?_)
        have hi' := hM i (Finset.mem_range.mp hi)
        rw [taylor_pow _ M hi'.1, taylor_pow _ M hi'.2, Finset.mul_sum, Finset.mul_sum,
          ← Finset.sum_sub_distrib]
        exact Finset.sum_congr rfl (fun k _ => by ring)
    _ = ∑ k ∈ range M, ∑ i ∈ range n, (-1) ^ k * (3 ^ i * ((-1) ^ (E i) * ((E i).choose k : ℤ)
          - (-1) ^ (F i) * ((F i).choose k : ℤ))) * x ^ k := Finset.sum_comm
    _ = ∑ k ∈ range M, (-1) ^ k * T E F n k * x ^ k := by
        refine Finset.sum_congr rfl (fun k _ => ?_)
        unfold T
        rw [Finset.mul_sum, Finset.sum_mul]

theorem term_dvd {s b k : ℕ} {t x : ℤ} (hx : (3 : ℤ) ^ s ∣ x) (ht : (3 : ℤ) ^ b ∣ 3 ^ (k * s) * t) :
    (3 : ℤ) ^ b ∣ (-1) ^ k * t * x ^ k := by
  obtain ⟨u, rfl⟩ := hx
  have : (-1 : ℤ) ^ k * t * (3 ^ s * u) ^ k = (3 ^ (k * s) * t) * ((-1) ^ k * u ^ k) := by
    rw [mul_pow, ← pow_mul, mul_comm s k]; ring
  rw [this]; exact dvd_mul_of_dvd_left ht _

theorem shell_lower (E F : ℕ → ℕ) (n M : ℕ) (hM : ∀ i < n, E i < M ∧ F i < M) {x : ℤ} {s b : ℕ}
    (hx : (3 : ℤ) ^ s ∣ x) (hb : ∀ k < M, (3 : ℤ) ^ b ∣ 3 ^ (k * s) * T E F n k) :
    (3 : ℤ) ^ b ∣ Dh E F n (-1 + x) := by
  rw [Dh_taylor E F n M hM]
  exact Finset.dvd_sum (fun k hk => term_dvd hx (hb k (Finset.mem_range.mp hk)))

theorem shell_exact (E F : ℕ → ℕ) (n M : ℕ) (hM : ∀ i < n, E i < M ∧ F i < M) {u : ℤ}
    (hu : ¬ (3 : ℤ) ∣ u) {s b k₀ : ℕ} (hk₀ : k₀ < M)
    (h1 : (3 : ℤ) ^ b ∣ 3 ^ (k₀ * s) * T E F n k₀) (h2 : ¬ (3 : ℤ) ^ (b + 1) ∣ 3 ^ (k₀ * s) * T E F n k₀)
    (hrest : ∀ k < M, k ≠ k₀ → (3 : ℤ) ^ (b + 1) ∣ 3 ^ (k * s) * T E F n k) :
    (3 : ℤ) ^ b ∣ Dh E F n (-1 + 3 ^ s * u) ∧ ¬ (3 : ℤ) ^ (b + 1) ∣ Dh E F n (-1 + 3 ^ s * u) := by
  have hx : (3 : ℤ) ^ s ∣ 3 ^ s * u := dvd_mul_right _ _
  refine ⟨shell_lower E F n M hM hx (fun k hk => ?_), ?_⟩
  · by_cases hk' : k = k₀
    · subst hk'; exact h1
    · exact dvd_trans (pow_dvd_pow 3 (Nat.le_succ b)) (hrest k hk hk')
  · rw [Dh_taylor E F n M hM, ← Finset.add_sum_erase _ _ (Finset.mem_range.mpr hk₀)]
    have hsum : (3 : ℤ) ^ (b + 1) ∣ ∑ k ∈ (range M).erase k₀, (-1) ^ k * T E F n k * (3 ^ s * u) ^ k :=
      Finset.dvd_sum (fun k hk => term_dvd hx (hrest k (Finset.mem_range.mp (Finset.mem_of_mem_erase hk))
        (Finset.ne_of_mem_erase hk)))
    intro hd
    have h3 : (3 : ℤ) ^ (b + 1) ∣ (-1) ^ k₀ * T E F n k₀ * (3 ^ s * u) ^ k₀ := by
      have := dvd_sub hd hsum
      rwa [add_sub_cancel_right] at this
    have h4 : (-1 : ℤ) ^ k₀ * T E F n k₀ * (3 ^ s * u) ^ k₀
        = (3 ^ (k₀ * s) * T E F n k₀) * ((-1) ^ k₀ * u ^ k₀) := by
      rw [mul_pow, ← pow_mul, mul_comm s k₀]; ring
    rw [h4] at h3
    have hnd : ¬ (3 : ℤ) ∣ (-1) ^ k₀ * u ^ k₀ := by
      intro h
      rcases prime3.dvd_or_dvd h with h' | h'
      · exact prime3.not_dvd_one (by
          have := dvd_mul_of_dvd_left h' ((-1 : ℤ) ^ k₀)
          rwa [neg_one_sq] at this)
      · exact hu (prime3.dvd_of_dvd_pow h')
    exact h2 (prime3.pow_dvd_of_dvd_mul_right (b + 1) hnd h3)

end BetJetShell
