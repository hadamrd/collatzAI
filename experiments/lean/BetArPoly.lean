import BetT1
import BetT2
import BetCS

/-!
# Coarse Theorem A_r, step 1: the polynomial difference quotient on a coset (bet2prime_outline §5b, e349, e350)

Depth-r version of the T1/T2 transversality lemmas, with no exp/log. In `h = g⁻¹` coordinates (`BetT1.Yh`), a coset is
`B = {h ≡ h₀ mod 3^c}` (c = r − 1). With the formal derivative `Ydh E n h₀ = Σ_{i<n} 3^i·E_i·h₀^{E_i − 1}`:

* `Sg_cast`    : on B, `S_A(h,h') ≡ A·h₀^{A−1} (mod 3^c)`.
* `Uq_cast`    : on B, the difference quotient `U` of `D = Y_E − Y_F` is `≡ Y'_E(h₀) − Y'_F(h₀) (mod 3^c)`.
* `Ydh_trunc`  : `Y'(h₀) mod 3^c` depends only on the first c exponents (the block).
* `coarse_root_close` (case (i)) : if `v₃(Y'_E(h₀) − Y'_F(h₀)) = k < c`, two roots of `D` mod `3^m` in B agree mod `3^{m−k}`.
* `coarse_card` (case (i))       : so at most `3^k` residues `x < 3^m` of B are roots of `D` mod `3^m`.
* `coarse_const` (cases (ii)/(iii)) : if `Y'_E(h₀) ≡ Y'_F(h₀) (mod 3^c)`, then `D(h) ≡ D(h₀) (mod 3^{2c})` on B.
* `coarse_no_collision` (case (ii)) : if moreover `D(h₀) ≢ 0 (mod 3^{c+1})` and `c ≥ 1`, there is no collision on B at
  any level `m ≥ c + 1`. (Case (iii) is not constant on B at level 2c+1; it is charged and goes to Cauchy–Schwarz.)
-/

open Finset

namespace BetArPoly

open BetT1

/-- Formal derivative of `Yh E n` at `h₀`. -/
def Ydh (E : ℕ → ℕ) (n : ℕ) (h₀ : ℤ) : ℤ := ∑ i ∈ range n, 3 ^ i * (E i : ℤ) * h₀ ^ (E i - 1)

theorem cast_eq_of_dvd {c : ℕ} {h h₀ : ℤ} (hh : (3 : ℤ) ^ c ∣ h - h₀) : (h : ZMod (3 ^ c)) = h₀ := by
  have := (BetCS.dvd_iff_cast c (h - h₀)).mp hh
  push_cast at this
  exact sub_eq_zero.mp this

theorem Sg_cast (A c : ℕ) {h h' h₀ : ℤ} (hh : (h : ZMod (3 ^ c)) = h₀) (hh' : (h' : ZMod (3 ^ c)) = h₀) :
    ((Sg A h h' : ℤ) : ZMod (3 ^ c)) = (A : ZMod (3 ^ c)) * (h₀ : ZMod (3 ^ c)) ^ (A - 1) := by
  unfold Sg; push_cast; rw [hh, hh']
  rw [Finset.sum_congr rfl (g := fun _ => ((h₀ : ZMod (3 ^ c))) ^ (A - 1))]
  · simp
  · intro j hj
    have hj' := Finset.mem_range.mp hj
    rw [← pow_add]; congr 1; omega

theorem Uq_cast (E F : ℕ → ℕ) (n c : ℕ) {h h' h₀ : ℤ} (hh : (h : ZMod (3 ^ c)) = h₀)
    (hh' : (h' : ZMod (3 ^ c)) = h₀) :
    ((Uq E F n h h' : ℤ) : ZMod (3 ^ c)) = ((Ydh E n h₀ - Ydh F n h₀ : ℤ) : ZMod (3 ^ c)) := by
  unfold Uq Ydh
  push_cast
  rw [← sum_sub_distrib]
  refine sum_congr rfl (fun i _ => ?_)
  rw [mul_sub, Sg_cast (E i) c hh hh', Sg_cast (F i) c hh hh']
  ring

theorem Ydh_trunc (E : ℕ → ℕ) {c n : ℕ} (hcn : c ≤ n) (h₀ : ℤ) :
    ((Ydh E n h₀ : ℤ) : ZMod (3 ^ c)) = ((Ydh E c h₀ : ℤ) : ZMod (3 ^ c)) := by
  unfold Ydh
  obtain ⟨d, rfl⟩ := Nat.exists_eq_add_of_le hcn
  rw [Finset.sum_range_add]
  push_cast
  have h0 : ∑ x ∈ range d, (3 : ZMod (3 ^ c)) ^ (c + x) * (E (c + x) : ZMod (3 ^ c)) *
      (h₀ : ZMod (3 ^ c)) ^ (E (c + x) - 1) = 0 := by
    refine sum_eq_zero (fun x _ => ?_)
    have : (3 : ZMod (3 ^ c)) ^ c = 0 := by exact_mod_cast ZMod.natCast_self (3 ^ c)
    rw [pow_add, this, zero_mul, zero_mul, zero_mul]
  rw [h0, add_zero]

/-- **Case (i): roots agree.** -/
theorem coarse_root_close (E F : ℕ → ℕ) (n c k m : ℕ) (hkc : k < c) (hkm : k ≤ m) {h h' h₀ V : ℤ}
    (hh : (3 : ℤ) ^ c ∣ h - h₀) (hh' : (3 : ℤ) ^ c ∣ h' - h₀)
    (hQ : Ydh E n h₀ - Ydh F n h₀ = 3 ^ k * V) (hV : ¬ (3 : ℤ) ∣ V)
    (hx : (3 : ℤ) ^ m ∣ Dh E F n h) (hy : (3 : ℤ) ^ m ∣ Dh E F n h') :
    (3 : ℤ) ^ (m - k) ∣ h - h' := by
  have hU := (BetCS.dvd_iff_cast c (Uq E F n h h' - (Ydh E n h₀ - Ydh F n h₀))).mpr (by
    push_cast
    have := Uq_cast E F n c (cast_eq_of_dvd hh) (cast_eq_of_dvd hh')
    push_cast at this
    rw [this, sub_self])
  obtain ⟨t, ht⟩ := hU
  have hc : c = k + 1 + (c - k - 1) := by omega
  set V' := V + 3 * 3 ^ (c - k - 1) * t with hV'
  have hUeq : Uq E F n h h' = 3 ^ k * V' := by
    have : (3 : ℤ) ^ c = 3 ^ k * (3 * 3 ^ (c - k - 1)) := by
      conv_lhs => rw [hc]
      rw [pow_add, pow_succ]; ring
    rw [hV']; linear_combination ht + hQ + t * this
  have hV3 : ¬ (3 : ℤ) ∣ V' := by
    intro hd; apply hV
    have : (3 : ℤ) ∣ 3 * 3 ^ (c - k - 1) * t := ⟨3 ^ (c - k - 1) * t, by ring⟩
    have := dvd_sub hd this
    rwa [hV', add_sub_cancel_right] at this
  have hmul : (3 : ℤ) ^ m ∣ (h - h') * (3 ^ k * V') := by
    rw [← hUeq, ← D_sub_D]; exact dvd_sub hx hy
  have hm : m = (m - k) + k := by omega
  rw [hm, pow_add, show (h - h') * (3 ^ k * V') = ((h - h') * V') * 3 ^ k by ring] at hmul
  have h2 := (mul_dvd_mul_iff_right (pow_ne_zero k (by norm_num : (3 : ℤ) ≠ 0))).mp hmul
  exact Int.prime_three.pow_dvd_of_dvd_mul_right (m - k) hV3 h2

/-- **Case (i): at most `3^k` roots** mod `3^m` in the coset. -/
theorem coarse_card (E F : ℕ → ℕ) (n c k m : ℕ) (hkc : k < c) (hkm : k ≤ m) {h₀ V : ℤ}
    (hQ : Ydh E n h₀ - Ydh F n h₀ = 3 ^ k * V) (hV : ¬ (3 : ℤ) ∣ V) :
    ((range (3 ^ m)).filter
      (fun x : ℕ => (3 : ℤ) ^ c ∣ (x : ℤ) - h₀ ∧ (3 : ℤ) ^ m ∣ Dh E F n x)).card ≤ 3 ^ k := by
  set e := m - k with he
  have hm : 3 ^ m = 3 ^ e * 3 ^ k := by rw [← pow_add]; congr 1; omega
  refine le_trans (Finset.card_le_card_of_injOn (fun x => x / 3 ^ e) (t := range (3 ^ k)) ?_ ?_)
    (by rw [Finset.card_range])
  · intro x hx
    simp only [Finset.coe_filter, Finset.mem_range, Set.mem_ofPred_eq, Finset.coe_range,
      Set.mem_Iio] at hx ⊢
    rw [Nat.div_lt_iff_lt_mul (by positivity), mul_comm, ← hm]
    exact hx.1
  · intro x hx y hy hxy
    simp only [Finset.coe_filter, Finset.mem_range, Set.mem_ofPred_eq] at hx hy
    simp only at hxy
    have hd := coarse_root_close E F n c k m hkc hkm hx.2.1 hy.2.1 hQ hV hx.2.2 hy.2.2
    rw [← he] at hd
    have ex := Nat.div_add_mod x (3 ^ e)
    have ey := Nat.div_add_mod y (3 ^ e)
    have mx := Nat.mod_lt x (pow_pos (by norm_num : 0 < 3) e)
    have my := Nat.mod_lt y (pow_pos (by norm_num : 0 < 3) e)
    have ex' : ((3 ^ e * (x / 3 ^ e) + x % 3 ^ e : ℕ) : ℤ) = x := by exact_mod_cast ex
    have ey' : ((3 ^ e * (y / 3 ^ e) + y % 3 ^ e : ℕ) : ℤ) = y := by exact_mod_cast ey
    rw [hxy] at ex'
    push_cast at ex' ey'
    have mx' : ((x % 3 ^ e : ℕ) : ℤ) < 3 ^ e := by exact_mod_cast mx
    have my' : ((y % 3 ^ e : ℕ) : ℤ) < 3 ^ e := by exact_mod_cast my
    have hx0 := Int.natCast_nonneg (x % 3 ^ e)
    have hy0 := Int.natCast_nonneg (y % 3 ^ e)
    push_cast at mx' my' hx0 hy0
    have habs : |(x : ℤ) - y| < (3 : ℤ) ^ e := abs_sub_lt_iff.mpr ⟨by linarith, by linarith⟩
    have h0 := Int.eq_zero_of_abs_lt_dvd hd habs
    have : (x : ℤ) = y := by linarith
    exact_mod_cast this

/-- **Cases (ii)/(iii): `D` is constant mod `3^{2c}` on the coset** when the derivatives agree mod `3^c`. -/
theorem coarse_const (E F : ℕ → ℕ) (n c : ℕ) {h h₀ : ℤ} (hh : (3 : ℤ) ^ c ∣ h - h₀)
    (hQ : (3 : ℤ) ^ c ∣ Ydh E n h₀ - Ydh F n h₀) :
    (3 : ℤ) ^ (2 * c) ∣ Dh E F n h - Dh E F n h₀ := by
  have hU := (BetCS.dvd_iff_cast c (Uq E F n h h₀)).mpr (by
    rw [Uq_cast E F n c (cast_eq_of_dvd hh) rfl]
    exact (BetCS.dvd_iff_cast c _).mp hQ)
  rw [D_sub_D, two_mul, pow_add]
  exact mul_dvd_mul hh hU

/-- **Case (ii): no collision** at any level `m ≥ c + 1` on the coset if `D(h₀) ≢ 0 (mod 3^{c+1})`, `c ≥ 1`. -/
theorem coarse_no_collision (E F : ℕ → ℕ) (n c m : ℕ) (hc : 1 ≤ c) (hm : c + 1 ≤ m) {h h₀ : ℤ}
    (hh : (3 : ℤ) ^ c ∣ h - h₀) (hQ : (3 : ℤ) ^ c ∣ Ydh E n h₀ - Ydh F n h₀)
    (h0 : ¬ (3 : ℤ) ^ (c + 1) ∣ Dh E F n h₀) : ¬ (3 : ℤ) ^ m ∣ Dh E F n h := by
  intro hd
  apply h0
  have h1 : (3 : ℤ) ^ (c + 1) ∣ Dh E F n h := (pow_dvd_pow 3 hm).trans hd
  have h2 : (3 : ℤ) ^ (c + 1) ∣ Dh E F n h - Dh E F n h₀ :=
    (pow_dvd_pow 3 (by omega)).trans (coarse_const E F n c hh hQ)
  have := dvd_sub h1 h2
  rwa [sub_sub_cancel] at this

end BetArPoly
