import Mathlib.Algebra.Ring.GeomSum
import Mathlib.Data.ZMod.Basic
import Mathlib.Data.Nat.Prime.Basic
import Mathlib.Algebra.Order.Group.Unbundled.Int
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-!
# Bet 2′, transversality lemma T1 in g⁻¹ coordinates (orders (8) item 2 / (9) item 5)

Plan item A2–A5 of `paper/bet2prime_lean_plan.md`. Everything is over the integers: no p-adic log.

* `h` plays g⁻¹; the minus half g ≡ 2 (mod 3) is `h % 3 = 2`.
* A word's exponent sequence `E i = a + u₁ + … + u_i` is an arbitrary function ℕ → ℕ (the lemmas
  need no monotonicity), and `Yh E n h = Σ_{i<n} 3^i h^{E i}` is the level-n value of the series.
* `Dh E F n h = Yh E n h - Yh F n h`; two words collide at level k iff `3^k ∣ Dh`.

Main results:
* `T1_factor`  : D(h) − D(h') = (h − h') · U with 3 ∤ U, when E 0 ≡ F 0 (mod 2) and 3 ∤ (E 0 − F 0).
* `T1_root_unique` : two roots mod 3^k on the minus half are congruent mod 3^k (isometry ⇒ injective).
* `T1_card_le_one` : among the residues 0 ≤ h < 3^k with h % 3 = 2, at most one root of D mod 3^k.
* `Z_parity`   : E 0 ≢ F 0 (mod 2) ⇒ 3 ∤ D(h) (no collision at all).
-/

open Finset

namespace BetT1

/-- Level-`n` value of the word with exponent sequence `E` at `h = g⁻¹`. -/
def Yh (E : ℕ → ℕ) (n : ℕ) (h : ℤ) : ℤ := ∑ i ∈ range n, 3 ^ i * h ^ E i

/-- Collision function of two words. -/
def Dh (E F : ℕ → ℕ) (n : ℕ) (h : ℤ) : ℤ := Yh E n h - Yh F n h

/-- `S_A(h,h') = Σ_{j<A} h^j h'^(A-1-j)`, so that `h^A - h'^A = (h - h') S_A`. -/
def Sg (A : ℕ) (h h' : ℤ) : ℤ := ∑ j ∈ range A, h ^ j * h' ^ (A - 1 - j)

theorem pow_sub_pow_eq (A : ℕ) (h h' : ℤ) : h ^ A - h' ^ A = (h - h') * Sg A h h' := by
  unfold Sg; exact ((Commute.all h h').mul_geom_sum₂ A).symm

theorem cast_minus_half {h : ℤ} (hh : h % 3 = 2) : ((h : ℤ) : ZMod 3) = -1 := by
  have h' : h % ((3 : ℕ) : ℤ) = 2 := by exact_mod_cast hh
  rw [← ZMod.intCast_mod, h']; decide

/-- `S_A ≡ A·(-1)^(A-1)`, written as `-S_A ≡ A·(-1)^A` (mod 3) on the minus half. -/
theorem Sg_mod3 (A : ℕ) {h h' : ℤ} (hh : (h : ZMod 3) = -1) (hh' : (h' : ZMod 3) = -1) :
    ((Sg A h h' : ℤ) : ZMod 3) * (-1) = (A : ZMod 3) * (-1) ^ A := by
  unfold Sg; push_cast; rw [hh, hh', Finset.sum_mul]
  rw [Finset.sum_congr rfl (g := fun _ => ((-1 : ZMod 3)) ^ A)]
  · simp
  · intro j hj
    have hj' := Finset.mem_range.mp hj
    rw [mul_assoc, ← pow_succ, ← pow_add]; congr 1; omega

/-- The quotient `U` with `D(h) - D(h') = (h - h') U`. -/
def Uq (E F : ℕ → ℕ) (n : ℕ) (h h' : ℤ) : ℤ :=
  ∑ i ∈ range n, 3 ^ i * (Sg (E i) h h' - Sg (F i) h h')

theorem D_sub_D (E F : ℕ → ℕ) (n : ℕ) (h h' : ℤ) :
    Dh E F n h - Dh E F n h' = (h - h') * Uq E F n h h' := by
  have key : ∀ i, 3 ^ i * h ^ E i - 3 ^ i * h ^ F i - (3 ^ i * h' ^ E i - 3 ^ i * h' ^ F i)
      = (h - h') * (3 ^ i * (Sg (E i) h h' - Sg (F i) h h')) := by
    intro i
    have h1 := pow_sub_pow_eq (E i) h h'
    have h2 := pow_sub_pow_eq (F i) h h'
    linear_combination (3 : ℤ) ^ i * h1 - (3 : ℤ) ^ i * h2
  simp only [Dh, Yh, Uq, Finset.mul_sum, ← Finset.sum_sub_distrib]
  exact Finset.sum_congr rfl (fun i _ => key i)

theorem three_zmod : (3 : ZMod 3) = 0 := by decide

/-- Only the `i = 0` term of `U` survives mod 3. -/
theorem Uq_mod3 (E F : ℕ → ℕ) (n : ℕ) {h h' : ℤ} (hh : (h : ZMod 3) = -1)
    (hh' : (h' : ZMod 3) = -1) :
    ((Uq E F (n + 1) h h' : ℤ) : ZMod 3) * (-1)
      = (E 0 : ZMod 3) * (-1) ^ E 0 - (F 0 : ZMod 3) * (-1) ^ F 0 := by
  unfold Uq
  rw [Finset.sum_range_succ']
  push_cast
  simp only [pow_succ, three_zmod, mul_zero, zero_mul, Finset.sum_const_zero, zero_add,
    one_mul]
  rw [sub_mul, Sg_mod3 _ hh hh', Sg_mod3 _ hh hh']

/-- **T1** (isometry on the minus half). -/
theorem T1_factor (E F : ℕ → ℕ) (n : ℕ) (hpar : E 0 % 2 = F 0 % 2)
    (h3 : ¬ (3 : ℤ) ∣ ((E 0 : ℤ) - F 0)) {h h' : ℤ} (hh : h % 3 = 2) (hh' : h' % 3 = 2) :
    Dh E F (n + 1) h - Dh E F (n + 1) h' = (h - h') * Uq E F (n + 1) h h'
      ∧ ¬ (3 : ℤ) ∣ Uq E F (n + 1) h h' := by
  refine ⟨D_sub_D _ _ _ _ _, ?_⟩
  intro hdvd
  have h0 : ((Uq E F (n + 1) h h' : ℤ) : ZMod 3) = 0 :=
    (ZMod.intCast_zmod_eq_zero_iff_dvd _ 3).mpr (by exact_mod_cast hdvd)
  have hm := Uq_mod3 E F n (cast_minus_half hh) (cast_minus_half hh')
  rw [h0, zero_mul, neg_one_pow_eq_pow_mod_two (n := E 0), hpar,
    ← neg_one_pow_eq_pow_mod_two] at hm
  have : (-1 : ZMod 3) ^ F 0 * ((E 0 : ZMod 3) - F 0) = 0 := by linear_combination -hm
  have hz : (((E 0 : ℤ) - F 0 : ℤ) : ZMod 3) = 0 := by
    push_cast; exact (neg_one_pow_mul_eq_zero_iff).mp this
  exact h3 ((ZMod.intCast_zmod_eq_zero_iff_dvd _ 3).mp hz)

/-- Roots of `D` mod `3^k` on the minus half are unique mod `3^k`. -/
theorem T1_root_unique (E F : ℕ → ℕ) (n k : ℕ) (hpar : E 0 % 2 = F 0 % 2)
    (h3 : ¬ (3 : ℤ) ∣ ((E 0 : ℤ) - F 0)) {h h' : ℤ} (hh : h % 3 = 2) (hh' : h' % 3 = 2)
    (hd : (3 : ℤ) ^ k ∣ Dh E F (n + 1) h) (hd' : (3 : ℤ) ^ k ∣ Dh E F (n + 1) h') :
    (3 : ℤ) ^ k ∣ h - h' := by
  obtain ⟨hU, hU3⟩ := T1_factor E F n hpar h3 hh hh'
  have hmul : (3 : ℤ) ^ k ∣ (h - h') * Uq E F (n + 1) h h' := hU ▸ dvd_sub hd hd'
  have hU3' : ¬ 3 ∣ (Uq E F (n + 1) h h').natAbs := fun hd => hU3 (Int.ofNat_dvd_left.mpr hd)
  have cop : Nat.Coprime (3 ^ k) (Uq E F (n + 1) h h').natAbs :=
    Nat.Coprime.pow_left k ((Nat.Prime.coprime_iff_not_dvd Nat.prime_three).mpr hU3')
  have hmul' : ((3 ^ k : ℕ) : ℤ) ∣ (h - h') * Uq E F (n + 1) h h' := by exact_mod_cast hmul
  have hm' : 3 ^ k ∣ (h - h').natAbs * (Uq E F (n + 1) h h').natAbs := by
    rw [← Int.natAbs_mul]; exact Int.ofNat_dvd_left.mp hmul'
  have := cop.dvd_of_dvd_mul_right hm'
  exact_mod_cast Int.ofNat_dvd_left.mpr this

/-- At most one residue `0 ≤ h < 3^k`, `h ≡ 2 (mod 3)`, at which the two words collide at level `k`. -/
theorem T1_card_le_one (E F : ℕ → ℕ) (n k : ℕ) (hpar : E 0 % 2 = F 0 % 2)
    (h3 : ¬ (3 : ℤ) ∣ ((E 0 : ℤ) - F 0)) :
    ((Finset.range (3 ^ k)).filter
      (fun x : ℕ => (x : ℤ) % 3 = 2 ∧ (3 : ℤ) ^ k ∣ Dh E F (n + 1) x)).card ≤ 1 := by
  rw [Finset.card_le_one]
  intro x hx y hy
  simp only [Finset.mem_filter, Finset.mem_range] at hx hy
  have hd := T1_root_unique E F n k hpar h3 hx.2.1 hy.2.1 hx.2.2 hy.2.2
  have hx3 : (x : ℤ) < 3 ^ k := by exact_mod_cast hx.1
  have hy3 : (y : ℤ) < 3 ^ k := by exact_mod_cast hy.1
  have hx0 := Int.natCast_nonneg x
  have hy0 := Int.natCast_nonneg y
  have habs : |(x : ℤ) - y| < (3 : ℤ) ^ k := abs_sub_lt_iff.mpr ⟨(by linarith), (by linarith)⟩
  have h0 := Int.eq_zero_of_abs_lt_dvd hd habs
  have hxy : (x : ℤ) = y := by linarith
  exact_mod_cast hxy

/-- **Z (parity)**: first letters of different parity never collide, not even mod 3. -/
theorem Z_parity (E F : ℕ → ℕ) (n : ℕ) (hpar : E 0 % 2 ≠ F 0 % 2) {h : ℤ} (hh : h % 3 = 2) :
    ¬ (3 : ℤ) ∣ Dh E F (n + 1) h := by
  intro hdvd
  have h0 : ((Dh E F (n + 1) h : ℤ) : ZMod 3) = 0 :=
    (ZMod.intCast_zmod_eq_zero_iff_dvd _ 3).mpr (by exact_mod_cast hdvd)
  unfold Dh Yh at h0
  rw [Finset.sum_range_succ', Finset.sum_range_succ'] at h0
  push_cast at h0
  rw [cast_minus_half hh] at h0
  simp only [pow_succ, three_zmod, mul_zero, zero_mul, Finset.sum_const_zero, zero_add,
    one_mul] at h0
  rw [neg_one_pow_eq_pow_mod_two (n := E 0), neg_one_pow_eq_pow_mod_two (n := F 0)] at h0
  rcases Nat.mod_two_eq_zero_or_one (E 0) with ha | ha <;>
    rcases Nat.mod_two_eq_zero_or_one (F 0) with hb | hb <;>
    simp only [ha, hb] at h0 hpar <;> first | exact hpar rfl | exact absurd h0 (by decide)

/-! ## Plus half `h ≡ 1 (mod 3)` (audit narrowing (b)): T1 holds with no parity condition. -/

/-- Generic: a factorisation with a 3-adic unit quotient makes roots mod `3^k` unique. -/
theorem root_unique_of_factor {D : ℤ → ℤ} {h h' U : ℤ} (k : ℕ) (hU : D h - D h' = (h - h') * U)
    (hU3 : ¬ (3 : ℤ) ∣ U) (hd : (3 : ℤ) ^ k ∣ D h) (hd' : (3 : ℤ) ^ k ∣ D h') :
    (3 : ℤ) ^ k ∣ h - h' := by
  have hmul : (3 : ℤ) ^ k ∣ (h - h') * U := hU ▸ dvd_sub hd hd'
  have hU3' : ¬ 3 ∣ U.natAbs := fun hd => hU3 (Int.ofNat_dvd_left.mpr hd)
  have cop : Nat.Coprime (3 ^ k) U.natAbs :=
    Nat.Coprime.pow_left k ((Nat.Prime.coprime_iff_not_dvd Nat.prime_three).mpr hU3')
  have hmul' : ((3 ^ k : ℕ) : ℤ) ∣ (h - h') * U := by exact_mod_cast hmul
  have hm' : 3 ^ k ∣ (h - h').natAbs * U.natAbs := by
    rw [← Int.natAbs_mul]; exact Int.ofNat_dvd_left.mp hmul'
  exact_mod_cast Int.ofNat_dvd_left.mpr (cop.dvd_of_dvd_mul_right hm')

theorem cast_plus_half {h : ℤ} (hh : h % 3 = 1) : ((h : ℤ) : ZMod 3) = 1 := by
  have h' : h % ((3 : ℕ) : ℤ) = 1 := by exact_mod_cast hh
  rw [← ZMod.intCast_mod, h']; decide

theorem Sg_mod3_plus (A : ℕ) {h h' : ℤ} (hh : (h : ZMod 3) = 1) (hh' : (h' : ZMod 3) = 1) :
    ((Sg A h h' : ℤ) : ZMod 3) = (A : ZMod 3) := by
  unfold Sg; push_cast; rw [hh, hh']; simp

theorem Uq_mod3_plus (E F : ℕ → ℕ) (n : ℕ) {h h' : ℤ} (hh : (h : ZMod 3) = 1)
    (hh' : (h' : ZMod 3) = 1) :
    ((Uq E F (n + 1) h h' : ℤ) : ZMod 3) = (E 0 : ZMod 3) - (F 0 : ZMod 3) := by
  unfold Uq
  rw [Finset.sum_range_succ']
  push_cast
  simp only [pow_succ, three_zmod, mul_zero, zero_mul, Finset.sum_const_zero, zero_add, one_mul]
  rw [Sg_mod3_plus _ hh hh', Sg_mod3_plus _ hh hh']

/-- **T1, plus half**: `3 ∤ (E 0 − F 0)` alone makes `D` an isometry on `h ≡ 1 (mod 3)`. -/
theorem T1_factor_plus (E F : ℕ → ℕ) (n : ℕ) (h3 : ¬ (3 : ℤ) ∣ ((E 0 : ℤ) - F 0)) {h h' : ℤ}
    (hh : h % 3 = 1) (hh' : h' % 3 = 1) :
    Dh E F (n + 1) h - Dh E F (n + 1) h' = (h - h') * Uq E F (n + 1) h h'
      ∧ ¬ (3 : ℤ) ∣ Uq E F (n + 1) h h' := by
  refine ⟨D_sub_D _ _ _ _ _, ?_⟩
  intro hdvd
  have h0 : ((Uq E F (n + 1) h h' : ℤ) : ZMod 3) = 0 :=
    (ZMod.intCast_zmod_eq_zero_iff_dvd _ 3).mpr (by exact_mod_cast hdvd)
  rw [Uq_mod3_plus E F n (cast_plus_half hh) (cast_plus_half hh')] at h0
  have hz : (((E 0 : ℤ) - F 0 : ℤ) : ZMod 3) = 0 := by push_cast; exact h0
  exact h3 ((ZMod.intCast_zmod_eq_zero_iff_dvd _ 3).mp hz)

theorem T1_card_le_one_plus (E F : ℕ → ℕ) (n k : ℕ) (h3 : ¬ (3 : ℤ) ∣ ((E 0 : ℤ) - F 0)) :
    ((Finset.range (3 ^ k)).filter
      (fun x : ℕ => (x : ℤ) % 3 = 1 ∧ (3 : ℤ) ^ k ∣ Dh E F (n + 1) x)).card ≤ 1 := by
  rw [Finset.card_le_one]
  intro x hx y hy
  simp only [Finset.mem_filter, Finset.mem_range] at hx hy
  obtain ⟨hU, hU3⟩ := T1_factor_plus E F n h3 hx.2.1 hy.2.1
  have hd := root_unique_of_factor k hU hU3 hx.2.2 hy.2.2
  have hx3 : (x : ℤ) < 3 ^ k := by exact_mod_cast hx.1
  have hy3 : (y : ℤ) < 3 ^ k := by exact_mod_cast hy.1
  have hx0 := Int.natCast_nonneg x
  have hy0 := Int.natCast_nonneg y
  have habs : |(x : ℤ) - y| < (3 : ℤ) ^ k := abs_sub_lt_iff.mpr ⟨(by linarith), (by linarith)⟩
  have h0 := Int.eq_zero_of_abs_lt_dvd hd habs
  have hxy : (x : ℤ) = y := by linarith
  exact_mod_cast hxy

end BetT1
