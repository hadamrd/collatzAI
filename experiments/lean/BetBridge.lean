import BetWords
import BetAvg

/-!
# Bet 2′ / Theorem A in Lean: the bridge from the g-law to the h = g⁻¹ pair sum

`BetDefs.Qgm g K P n = 3^n Σ_{x<3^n} syrg(g,n,x)²` is the collision energy of the law of
`Y_g = Σ 3^i g^{−(a_0+…+a_i)} mod 3^n` (the law is `syrg = lawKg`, `BetWords.syrg_eq_lawKg`).
`BetAvg.QH P K n h = 3^n Σ_{w,w'} wt w wt w' [3^n ∣ Y_w(h) − Y_{w'}(h)]` is the pair sum used in
the proof of Theorem A (`BetThmA`).

* `sq_sum_law` : `Σ_x (Σ_i p_i [s_i = x])² = Σ_{i,j} p_i p_j [s_i = s_j]` over `ZMod N`.
* `Qgm_eq_QH` : if `h · g ≡ 1 (mod 3^n)` (and `3 ∤ g`), then `Qgm g K P n = QH P K n h`.
-/

open Finset BetT1 BetAvg BetDefs BetWords

namespace BetBridge

theorem sum_range_ite_cast {N : ℕ} [NeZero N] (s : ZMod N) (c : ℕ → ℝ) :
    ∑ x ∈ range N, (if s = (x : ZMod N) then c x else 0) = c s.val := by
  rw [Finset.sum_eq_single s.val]
  · rw [if_pos (ZMod.natCast_zmod_val s).symm]
  · intro x hx hne
    rw [if_neg]
    intro hs
    apply hne
    rw [hs, ZMod.val_natCast_of_lt (Finset.mem_range.mp hx)]
  · intro hn; exact absurd (Finset.mem_range.mpr (ZMod.val_lt s)) hn

/-- The squared law summed over residues is the pair-collision sum. -/
theorem sq_sum_law (N : ℕ) [NeZero N] {ι : Type*} [Fintype ι] (p : ι → ℝ) (s : ι → ZMod N) :
    ∑ x ∈ range N, (∑ i, p i * (if s i = (x : ZMod N) then 1 else 0)) ^ 2
      = ∑ i, ∑ j, p i * p j * (if s i = s j then 1 else 0) := by
  simp only [sq, Finset.sum_mul, Finset.mul_sum]
  rw [Finset.sum_comm]
  refine Finset.sum_congr rfl (fun i _ => ?_)
  rw [Finset.sum_comm]
  refine Finset.sum_congr rfl (fun j _ => ?_)
  have hx : ∀ x ∈ range N, p j * (if s j = (x : ZMod N) then 1 else 0) *
      (p i * (if s i = (x : ZMod N) then 1 else 0))
      = if s i = (x : ZMod N) then p i * p j * (if s j = s i then 1 else 0) else 0 := by
    intro x _
    by_cases h1 : s i = (x : ZMod N)
    · rw [if_pos h1, if_pos h1, h1]; ring
    · rw [if_neg h1, if_neg h1]; ring
  rw [Finset.sum_congr rfl hx, sum_range_ite_cast (s i)]
  by_cases h : s i = s j
  · rw [if_pos h.symm, if_pos h]
  · rw [if_neg (Ne.symm h), if_neg h]

theorem dvd_iff_cast' (n : ℕ) (x : ℤ) : (3 : ℤ) ^ n ∣ x ↔ (x : ZMod (3 ^ n)) = 0 := by
  rw [ZMod.intCast_zmod_eq_zero_iff_dvd]; push_cast; rfl

/-- **Bridge**: the collision energy of the g-law equals the h-pair sum at `h = g⁻¹ (mod 3^n)`. -/
theorem Qgm_eq_QH {g : ℕ} (hg : Nat.Coprime 3 g) (P : ℕ → ℝ) (K n : ℕ) {h : ℤ}
    (hinv : (h : ZMod (3 ^ n)) * ((g : ℕ) : ZMod (3 ^ n)) = 1) :
    Qgm g K P n = QH P K n h := by
  have hinvEq : ((g : ℕ) : ZMod (3 ^ n))⁻¹ = (h : ZMod (3 ^ n)) := by
    have hgg := g_mul_inv hg n
    calc ((g : ℕ) : ZMod (3 ^ n))⁻¹ = ((h : ZMod (3 ^ n)) * (g : ZMod (3 ^ n))) * (g : ZMod (3 ^ n))⁻¹ := by
          rw [hinv, one_mul]
      _ = (h : ZMod (3 ^ n)) * ((g : ZMod (3 ^ n)) * (g : ZMod (3 ^ n))⁻¹) := by ring
      _ = (h : ZMod (3 ^ n)) := by rw [hgg, mul_one]
  have hser : ∀ w : Fin n → Fin K, serg g n (wext (fun i => (w i : ℕ)))
      = ((Yh (Ew w) n h : ℤ) : ZMod (3 ^ n)) := by
    intro w; unfold serg Yh Ew; push_cast; rw [hinvEq]
  have : NeZero (3 ^ n) := ⟨by positivity⟩
  unfold Qgm QH
  congr 1
  rw [Finset.sum_congr rfl (fun x hx => by rw [syrg_eq_lawKg hg P K n x (Finset.mem_range.mp hx)])]
  unfold lawKg
  rw [sq_sum_law]
  refine Finset.sum_congr rfl (fun w _ => Finset.sum_congr rfl (fun w' _ => ?_))
  unfold col wt
  rw [hser, hser]
  have hiff : ((Yh (Ew w) n h : ℤ) : ZMod (3 ^ n)) = ((Yh (Ew w') n h : ℤ) : ZMod (3 ^ n))
      ↔ (3 : ℤ) ^ n ∣ Dh (Ew w) (Ew w') n h := by
    rw [dvd_iff_cast']; unfold Dh; push_cast; rw [sub_eq_zero]
  by_cases hc : ((Yh (Ew w) n h : ℤ) : ZMod (3 ^ n)) = ((Yh (Ew w') n h : ℤ) : ZMod (3 ^ n))
  · rw [if_pos hc, if_pos (hiff.mp hc)]
  · rw [if_neg hc, if_neg (mt hiff.mpr hc)]

/-- The inverse residue of `g ≡ 2 (mod 3)` mod `3^n` is again `≡ 2 (mod 3)`, and inversion is an
  involution on these residues. -/
theorem inv_props {n g : ℕ} (hn : 1 ≤ n) (hg : g < 3 ^ n) (hg3 : g % 3 = 2) :
    ((g : ZMod (3 ^ n))⁻¹).val < 3 ^ n ∧ ((g : ZMod (3 ^ n))⁻¹).val % 3 = 2 ∧
      ((((g : ZMod (3 ^ n))⁻¹).val : ZMod (3 ^ n)) * (g : ZMod (3 ^ n)) = 1) ∧
      (((((g : ZMod (3 ^ n))⁻¹).val : ℕ) : ZMod (3 ^ n))⁻¹).val = g := by
  have : NeZero (3 ^ n) := ⟨by positivity⟩
  have hcop : Nat.Coprime 3 g := (Nat.Prime.coprime_iff_not_dvd Nat.prime_three).mpr (by omega)
  have hgi : (g : ZMod (3 ^ n)) * (g : ZMod (3 ^ n))⁻¹ = 1 := g_mul_inv hcop n
  set H := (g : ZMod (3 ^ n))⁻¹ with hHdef
  have hH : ((H.val : ℕ) : ZMod (3 ^ n)) = H := ZMod.natCast_zmod_val H
  have hd : 3 ∣ 3 ^ n := dvd_pow_self 3 (by omega)
  refine ⟨ZMod.val_lt H, ?_, ?_, ?_⟩
  · have h1 : ((H.val * g : ℕ) : ZMod (3 ^ n)) = ((1 : ℕ) : ZMod (3 ^ n)) := by
      push_cast; rw [hH, mul_comm, hgi]
    rw [ZMod.natCast_eq_natCast_iff'] at h1
    have h2 : H.val * g % 3 ^ n % 3 = 1 % 3 ^ n % 3 := by rw [h1]
    rw [Nat.mod_mod_of_dvd _ hd, Nat.mod_mod_of_dvd _ hd, Nat.mul_mod, hg3] at h2
    have := Nat.mod_lt H.val (show 0 < 3 by norm_num)
    omega
  · rw [hH, mul_comm, hgi]
  · rw [hH, ZMod.inv_eq_of_mul_eq_one _ H (g : ZMod (3 ^ n)) (by rw [mul_comm, hgi]),
      ZMod.val_natCast_of_lt hg]

/-- **Averaged bridge**: the sum of the g-law energies over the minus half mod `3^n` equals the sum of
  the h-pair sums over the minus half (this is `BetThmA.S`). -/
theorem sum_Qgm_eq (P : ℕ → ℝ) (K n : ℕ) (hn : 1 ≤ n) :
    ∑ g ∈ (range (3 ^ n)).filter (fun g => g % 3 = 2), Qgm g K P n
      = ∑ x ∈ range (3 ^ n), (if (x : ℤ) % 3 = 2 then QH P K n x else 0) := by
  rw [← Finset.sum_filter]
  have hiff : ∀ x : ℕ, ((x : ℤ) % 3 = 2 ↔ x % 3 = 2) := fun x => by omega
  rw [Finset.filter_congr (fun x _ => hiff x)]
  refine Finset.sum_nbij' (fun g => ((g : ZMod (3 ^ n))⁻¹).val) (fun g => ((g : ZMod (3 ^ n))⁻¹).val)
    ?_ ?_ ?_ ?_ ?_
  · intro g hg
    simp only [Finset.mem_filter, Finset.mem_range] at hg ⊢
    exact ⟨(inv_props hn hg.1 hg.2).1, (inv_props hn hg.1 hg.2).2.1⟩
  · intro g hg
    simp only [Finset.mem_filter, Finset.mem_range] at hg ⊢
    exact ⟨(inv_props hn hg.1 hg.2).1, (inv_props hn hg.1 hg.2).2.1⟩
  · intro g hg
    simp only [Finset.mem_filter, Finset.mem_range] at hg
    exact (inv_props hn hg.1 hg.2).2.2.2
  · intro g hg
    simp only [Finset.mem_filter, Finset.mem_range] at hg
    exact (inv_props hn hg.1 hg.2).2.2.2
  · intro g hg
    simp only [Finset.mem_filter, Finset.mem_range] at hg
    have hcop : Nat.Coprime 3 g := (Nat.Prime.coprime_iff_not_dvd Nat.prime_three).mpr (by omega)
    apply Qgm_eq_QH hcop
    have := (inv_props hn hg.1 hg.2).2.2.1
    push_cast
    exact this

end BetBridge
