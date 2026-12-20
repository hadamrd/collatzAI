import BetT1
import Mathlib.Data.Nat.Prime.Int
import Mathlib.Algebra.Prime.Lemmas
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination

/-!
# Bet 2′, lemma A6 (T2 and Z2) in g⁻¹ coordinates (orders (13) item 1)

Plan item A6 of `paper/bet2prime_lean_plan.md`; paper derivation and exact check: e241.

Setting as in `BetT1`: `h` plays g⁻¹ on the minus half `h % 3 = 2`, words are exponent sequences
`E F : ℕ → ℕ`, and `Dh E F n h = Σ_{i<n} 3^i (h^{E i} - h^{F i})`.
Here the first exponents agree mod 2 and `E 0 - F 0 = 3m` (so 6 ∣ d).

* `Z2` : if moreover `E 1 ≢ F 1 (mod 2)`, then `9 ∤ D(h)` for every `h ≡ 2 (mod 3)`.
* `Uq_mod9_T2` : `U ≡ -3σ (mod 9)` with `σ = (-1)^{E 0} m + (-1)^{E 1} (E 1 - F 1)`,
  for all `h, h' ≡ 2 (mod 3)`; `σ` does not depend on `h`.
* `T2_card_le_three` : if `3 ∤ σ`, at most 3 residues `0 ≤ h < 3^(k+1)`, `h ≡ 2 (mod 3)`,
  are roots of `D` mod `3^(k+1)`.
-/

open Finset

namespace BetT2

open BetT1

theorem nine_zmod : (9 : ZMod 9) = 0 := by decide

/-- `(-1 + 3s)^j ≡ (-1)^j (1 - 3 j s) (mod 9)`. -/
theorem pow_mod9 (s : ℤ) (j : ℕ) :
    (((-1 + 3 * s) ^ j : ℤ) : ZMod 9) = (-1) ^ j * (1 - 3 * (j : ZMod 9) * (s : ZMod 9)) := by
  induction j with
  | zero => simp
  | succ j ih =>
    push_cast at ih ⊢
    linear_combination (-1 + 3 * (s : ZMod 9)) * ih
      + (-(-1 : ZMod 9) ^ j * (j : ZMod 9) * (s : ZMod 9) ^ 2) * nine_zmod

theorem Sg_succ (A : ℕ) (h h' : ℤ) : Sg (A + 1) h h' = h * Sg A h h' + h' ^ A := by
  unfold Sg
  rw [Finset.sum_range_succ', Finset.mul_sum]
  congr 1
  · apply Finset.sum_congr rfl
    intro j hj
    have hj' := Finset.mem_range.mp hj
    have e : A + 1 - 1 - (j + 1) = A - 1 - j := by omega
    rw [e, pow_succ]; ring
  · simp

/-- `N_A = Σ_{j<A} j`. -/
def Ng (A : ℕ) : ℤ := ∑ j ∈ range A, (j : ℤ)

theorem Ng_succ (A : ℕ) : Ng (A + 1) = Ng A + A := by
  unfold Ng; rw [Finset.sum_range_succ]

theorem Ng_mul_two (A : ℕ) : Ng A * 2 = (A : ℤ) * ((A : ℤ) - 1) := by
  induction A with
  | zero => simp [Ng]
  | succ A ih => rw [Ng_succ]; push_cast; linear_combination ih

/-- `S_A(h,h') ≡ -(-1)^A (A - 3(s+t) N_A) (mod 9)` for `h = -1+3s`, `h' = -1+3t`. -/
theorem Sg_mod9 (A : ℕ) (s t : ℤ) :
    ((Sg A (-1 + 3 * s) (-1 + 3 * t) : ℤ) : ZMod 9)
      = -(-1) ^ A * ((A : ZMod 9) - 3 * ((s : ZMod 9) + t) * (Ng A : ZMod 9)) := by
  induction A with
  | zero => simp [Sg, Ng]
  | succ A ih =>
    have hp := pow_mod9 t A
    rw [Sg_succ, Ng_succ]
    push_cast at hp ih ⊢
    linear_combination (-1 + 3 * (s : ZMod 9)) * ih + hp
      + ((-1 : ZMod 9) ^ A * (s : ZMod 9) * ((s : ZMod 9) + t) * (Ng A : ZMod 9)) * nine_zmod

/-- Only the `i = 0, 1` terms of a `3`-adic sum survive mod 9. -/
theorem sum3_mod9 (f : ℕ → ℤ) (n : ℕ) :
    (((∑ i ∈ range (n + 2), 3 ^ i * f i : ℤ)) : ZMod 9) = (f 0 : ZMod 9) + 3 * (f 1 : ZMod 9) := by
  rw [Finset.sum_range_succ', Finset.sum_range_succ']
  have h0 : ∀ i ∈ range n, (3 : ℤ) ^ (i + 1 + 1) * f (i + 1 + 1) = 9 * (3 ^ i * f (i + 1 + 1)) :=
    fun i _ => by ring
  rw [Finset.sum_congr rfl h0, ← Finset.mul_sum]
  push_cast
  rw [nine_zmod]
  simp only [zero_mul, zero_add, one_mul]
  ring

theorem minus_half_form {h : ℤ} (hh : h % 3 = 2) : h = -1 + 3 * ((h + 1) / 3) := by omega

theorem sign_eq {a b : ℕ} (hab : a % 2 = b % 2) : ((-1 : ZMod 9)) ^ a = (-1) ^ b := by
  rw [neg_one_pow_eq_pow_mod_two (n := a), hab, ← neg_one_pow_eq_pow_mod_two]

/-- **Z2**: first exponents agree mod 2 with `E 0 - F 0 = 3m`, second exponents differ mod 2
  ⇒ no collision mod 9 anywhere on the minus half. -/
theorem Z2 (E F : ℕ → ℕ) (n : ℕ) (hpar0 : E 0 % 2 = F 0 % 2) (m : ℤ)
    (hm : (E 0 : ℤ) - F 0 = 3 * m) (hpar1 : E 1 % 2 ≠ F 1 % 2) {h : ℤ} (hh : h % 3 = 2) :
    ¬ (9 : ℤ) ∣ Dh E F (n + 2) h := by
  intro hdvd
  have hD : Dh E F (n + 2) h = ∑ i ∈ range (n + 2), 3 ^ i * (h ^ E i - h ^ F i) := by
    simp only [Dh, Yh, ← Finset.sum_sub_distrib, mul_sub]
  have h0 : ((Dh E F (n + 2) h : ℤ) : ZMod 9) = 0 :=
    (ZMod.intCast_zmod_eq_zero_iff_dvd _ 9).mpr (by exact_mod_cast hdvd)
  rw [hD, sum3_mod9] at h0
  obtain ⟨s, rfl⟩ : ∃ s, h = -1 + 3 * s := ⟨_, minus_half_form hh⟩
  push_cast at h0
  have qE0 := pow_mod9 s (E 0)
  have qF0 := pow_mod9 s (F 0)
  have qE1 := pow_mod9 s (E 1)
  have qF1 := pow_mod9 s (F 1)
  push_cast at qE0 qF0 qE1 qF1
  rw [qE0, qF0, qE1, qF1, sign_eq hpar0] at h0
  have hmc : ((E 0 : ℕ) : ZMod 9) = F 0 + 3 * m := by
    have := congrArg (fun z : ℤ => (z : ZMod 9)) hm
    push_cast at this; linear_combination this
  rw [hmc] at h0
  have key : (3 : ZMod 9) * ((-1) ^ E 1 - (-1) ^ F 1) = 0 := by
    linear_combination h0 + ((-1 : ZMod 9) ^ F 0 * (s : ZMod 9) * (m : ZMod 9)
      + (-1 : ZMod 9) ^ E 1 * (E 1 : ZMod 9) * (s : ZMod 9)
      - (-1 : ZMod 9) ^ F 1 * (F 1 : ZMod 9) * (s : ZMod 9)) * nine_zmod
  rw [neg_one_pow_eq_pow_mod_two (n := E 1), neg_one_pow_eq_pow_mod_two (n := F 1)] at key
  rcases Nat.mod_two_eq_zero_or_one (E 1) with h1 | h1
  · have h2 : F 1 % 2 = 1 := by omega
    rw [h1, h2] at key; revert key; decide
  · have h2 : F 1 % 2 = 0 := by omega
    rw [h1, h2] at key; revert key; decide

/-- **U mod 9** in the T2 setting: `U ≡ -3σ` with `σ = (-1)^{E 0} m + (-1)^{E 1} (E 1 - F 1)`. -/
theorem Uq_mod9_T2 (E F : ℕ → ℕ) (n : ℕ) (hpar0 : E 0 % 2 = F 0 % 2) (hpar1 : E 1 % 2 = F 1 % 2)
    (m : ℤ) (hm : (E 0 : ℤ) - F 0 = 3 * m) (s t : ℤ) :
    ((Uq E F (n + 2) (-1 + 3 * s) (-1 + 3 * t) : ℤ) : ZMod 9)
      = -3 * ((((-1) ^ E 0 * m + (-1) ^ E 1 * ((E 1 : ℤ) - F 1)) : ℤ) : ZMod 9) := by
  -- the N-difference of the first exponents is divisible by 3
  have hN : ∃ j : ℤ, Ng (E 0) - Ng (F 0) = 3 * j := by
    have hNE := Ng_mul_two (E 0)
    have hNF := Ng_mul_two (F 0)
    have h2 : (Ng (E 0) - Ng (F 0)) * 2 = 3 * (m * ((E 0 : ℤ) + F 0 - 1)) := by
      linear_combination hNE - hNF + ((E 0 : ℤ) + F 0 - 1) * hm
    exact ⟨(Ng (E 0) - Ng (F 0)) / 3, by omega⟩
  obtain ⟨j, hj⟩ := hN
  have hNc : ((Ng (E 0) : ℤ) : ZMod 9) = (Ng (F 0) : ZMod 9) + 3 * (j : ZMod 9) := by
    have := congrArg (fun z : ℤ => (z : ZMod 9)) hj
    push_cast at this; linear_combination this
  have hEc : ((E 0 : ℕ) : ZMod 9) = F 0 + 3 * (m : ZMod 9) := by
    have := congrArg (fun z : ℤ => (z : ZMod 9)) hm
    push_cast at this; linear_combination this
  unfold Uq
  rw [sum3_mod9]
  push_cast
  rw [Sg_mod9, Sg_mod9, Sg_mod9, Sg_mod9, sign_eq hpar0, sign_eq hpar1]
  linear_combination (-(-1 : ZMod 9) ^ F 0) * hEc
    + (3 * (-1 : ZMod 9) ^ F 0 * ((s : ZMod 9) + t)) * hNc
    + ((-1 : ZMod 9) ^ F 0 * ((s : ZMod 9) + t) * (j : ZMod 9)
      + (-1 : ZMod 9) ^ F 1 * ((s : ZMod 9) + t) * ((Ng (E 1) : ZMod 9) - Ng (F 1))) * nine_zmod

/-- **T2 factor**: `D(h) - D(h') = (h - h')·3V` with `3 ∤ V`, for all `h, h'` on the minus half. -/
theorem T2_factor (E F : ℕ → ℕ) (n : ℕ) (hpar0 : E 0 % 2 = F 0 % 2) (hpar1 : E 1 % 2 = F 1 % 2)
    (m : ℤ) (hm : (E 0 : ℤ) - F 0 = 3 * m)
    (hσ : ¬ (3 : ℤ) ∣ ((-1) ^ E 0 * m + (-1) ^ E 1 * ((E 1 : ℤ) - F 1)))
    {h h' : ℤ} (hh : h % 3 = 2) (hh' : h' % 3 = 2) :
    ∃ V : ℤ, Dh E F (n + 2) h - Dh E F (n + 2) h' = (h - h') * (3 * V) ∧ ¬ (3 : ℤ) ∣ V := by
  have hU := Uq_mod9_T2 E F n hpar0 hpar1 m hm ((h + 1) / 3) ((h' + 1) / 3)
  rw [← minus_half_form hh, ← minus_half_form hh'] at hU
  have hD := D_sub_D E F (n + 2) h h'
  generalize Uq E F (n + 2) h h' = U at hU hD
  generalize ((-1) ^ E 0 * m + (-1) ^ E 1 * ((E 1 : ℤ) - F 1)) = σ at hU hσ
  have h9 : (9 : ℤ) ∣ U + 3 * σ := by
    have : (((U + 3 * σ : ℤ)) : ZMod 9) = 0 := by
      push_cast; rw [hU]; ring
    exact_mod_cast (ZMod.intCast_zmod_eq_zero_iff_dvd _ 9).mp this
  refine ⟨U / 3, ?_, ?_⟩
  · have hU3 : U = 3 * (U / 3) := by omega
    rw [← hU3]; exact hD
  · omega

/-- Roots of a function with a `3·unit` difference quotient agree one level down. -/
theorem root_close_of_factor {x y d V : ℤ} (k : ℕ) (hU : x - y = d * (3 * V))
    (hV : ¬ (3 : ℤ) ∣ V) (hx : (3 : ℤ) ^ (k + 1) ∣ x) (hy : (3 : ℤ) ^ (k + 1) ∣ y) :
    (3 : ℤ) ^ k ∣ d := by
  have h1 : (3 : ℤ) ^ (k + 1) ∣ d * (3 * V) := hU ▸ dvd_sub hx hy
  rw [pow_succ, show d * (3 * V) = (d * V) * 3 by ring] at h1
  have h2 : (3 : ℤ) ^ k ∣ d * V := (mul_dvd_mul_iff_right (by norm_num : (3 : ℤ) ≠ 0)).mp h1
  exact Int.prime_three.pow_dvd_of_dvd_mul_right k hV h2

/-- **T2 count**: at most three residues `0 ≤ h < 3^(k+1)`, `h ≡ 2 (mod 3)`, at which the two
  words collide at level `k + 1`. -/
theorem T2_card_le_three (E F : ℕ → ℕ) (n k : ℕ) (hpar0 : E 0 % 2 = F 0 % 2)
    (hpar1 : E 1 % 2 = F 1 % 2) (m : ℤ) (hm : (E 0 : ℤ) - F 0 = 3 * m)
    (hσ : ¬ (3 : ℤ) ∣ ((-1) ^ E 0 * m + (-1) ^ E 1 * ((E 1 : ℤ) - F 1))) :
    ((range (3 ^ (k + 1))).filter
      (fun x : ℕ => (x : ℤ) % 3 = 2 ∧ (3 : ℤ) ^ (k + 1) ∣ Dh E F (n + 2) x)).card ≤ 3 := by
  refine le_trans (Finset.card_le_card_of_injOn (fun x => x / 3 ^ k) (t := range 3) ?_ ?_)
    (by rw [Finset.card_range])
  · intro x hx
    simp only [Finset.coe_filter, Finset.mem_range, Set.mem_ofPred_eq, Finset.coe_range,
      Set.mem_Iio] at hx ⊢
    rw [Nat.div_lt_iff_lt_mul (by positivity)]
    calc x < 3 ^ (k + 1) := hx.1
      _ = 3 * 3 ^ k := by rw [pow_succ, mul_comm]
  · intro x hx y hy hxy
    simp only [Finset.coe_filter, Finset.mem_range, Set.mem_ofPred_eq] at hx hy
    simp only at hxy
    obtain ⟨V, hV, hV3⟩ := T2_factor E F n hpar0 hpar1 m hm hσ hx.2.1 hy.2.1
    have hd := root_close_of_factor k hV hV3 hx.2.2 hy.2.2
    have ex := Nat.div_add_mod x (3 ^ k)
    have ey := Nat.div_add_mod y (3 ^ k)
    have mx := Nat.mod_lt x (pow_pos (by norm_num : 0 < 3) k)
    have my := Nat.mod_lt y (pow_pos (by norm_num : 0 < 3) k)
    have ex' : ((3 ^ k * (x / 3 ^ k) + x % 3 ^ k : ℕ) : ℤ) = x := by exact_mod_cast ex
    have ey' : ((3 ^ k * (y / 3 ^ k) + y % 3 ^ k : ℕ) : ℤ) = y := by exact_mod_cast ey
    rw [hxy] at ex'
    push_cast at ex' ey'
    have mx' : ((x % 3 ^ k : ℕ) : ℤ) < 3 ^ k := by exact_mod_cast mx
    have my' : ((y % 3 ^ k : ℕ) : ℤ) < 3 ^ k := by exact_mod_cast my
    have hx0 := Int.natCast_nonneg (x % 3 ^ k)
    have hy0 := Int.natCast_nonneg (y % 3 ^ k)
    push_cast at mx' my' hx0 hy0
    have habs : |(x : ℤ) - y| < (3 : ℤ) ^ k := abs_sub_lt_iff.mpr ⟨by linarith, by linarith⟩
    have h0 := Int.eq_zero_of_abs_lt_dvd hd habs
    have : (x : ℤ) = y := by linarith
    exact_mod_cast this

end BetT2
