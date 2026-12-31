import BetHaarZ3
import BetLawMeas

/-!
# Bounded level energies ⇒ absolute continuity on ℤ₃; Haar-a.e. absolute continuity of Y_x at θ = 251/500

For a finite Borel measure μ on ℤ₃ let E_n(μ) = 3^n Σ_{r mod 3^n} μ(r + 3^n ℤ₃)² (level-n L² energy).
* `sq_le_of_cyl_union` : for a union U of level-n residue classes, μ(U)² ≤ E_n(μ)·haar(U) (Cauchy–Schwarz).
* `sq_le_open` : if E_n(μ) ≤ C for all n, then μ(O)² ≤ C·haar(O) for every open O (O is the increasing union of the
  level-n classes inside it).
* `ac_of_E_bdd` : if sup_n E_n(μ) < ∞, then μ ≪ haar3 (outer regularity of haar3).
* `E_law` : E_n(law θ x⁻¹) = Q_n(x) for a unit x (BetLawMeas.law_cyl), so Q_n is the level-n energy of the law of Y_x.
* **`ae_ac_502`** : for haar3-a.e. x ∈ ℤ₃ with x ≡ 5 (mod 9), the law of Y_x at θ = 251/500 is absolutely continuous
  with respect to Haar measure (input: `BetHaarZ3.haar_ae_502_mod9`, i.e. Theorem A_r's certificate).
Not formalized here: that the density lies in L² (it does, with ‖f‖² = sup Q_n, by the martingale argument).
-/

open MeasureTheory Filter Topology Set
open scoped ENNReal

namespace BetACZ3

open BetHaarZ3 BetKinf BetA10 BetLawMeas

noncomputable local instance : MeasurableSpace ℤ_[3] := borel ℤ_[3]
local instance : BorelSpace ℤ_[3] := ⟨rfl⟩

/-- Level-n L² energy of a measure on ℤ₃. -/
noncomputable def E (μ : Measure ℤ_[3]) (n : ℕ) : ℝ := 3 ^ n * ∑ r : ZMod (3 ^ n), (μ (cyl n r)).toReal ^ 2

theorem E_nonneg (μ : Measure ℤ_[3]) (n : ℕ) : 0 ≤ E μ n :=
  mul_nonneg (by positivity) (Finset.sum_nonneg (fun _ _ => sq_nonneg _))

theorem cyl_union (n : ℕ) (R : Finset (ZMod (3 ^ n))) (μ : Measure ℤ_[3]) :
    μ (PadicInt.toZModPow n ⁻¹' (R : Set (ZMod (3 ^ n)))) = ∑ r ∈ R, μ (cyl n r) := by
  rw [← sum_measure_preimage_singleton R (fun r _ => measurableSet_cyl n r)]
  rfl

theorem sq_le_of_cyl_union (μ : Measure ℤ_[3]) [IsFiniteMeasure μ] (n : ℕ) (R : Finset (ZMod (3 ^ n))) :
    (μ (PadicInt.toZModPow n ⁻¹' (R : Set (ZMod (3 ^ n))))).toReal ^ 2 ≤
      E μ n * (haar3 (PadicInt.toZModPow n ⁻¹' (R : Set (ZMod (3 ^ n))))).toReal := by
  rw [cyl_union, cyl_union, ENNReal.toReal_sum (fun r _ => measure_ne_top μ _),
    ENNReal.toReal_sum (fun r _ => measure_ne_top haar3 _)]
  simp only [haar3_cyl, Finset.sum_const, nsmul_eq_mul, ENNReal.toReal_inv, ENNReal.toReal_pow]
  have hcs := Finset.sum_mul_sq_le_sq_mul_sq R (fun r => (μ (cyl n r)).toReal) (fun _ => (1 : ℝ))
  simp only [mul_one, one_pow, Finset.sum_const, nsmul_eq_mul] at hcs
  have hsub : ∑ r ∈ R, (μ (cyl n r)).toReal ^ 2 ≤ ∑ r : ZMod (3 ^ n), (μ (cyl n r)).toReal ^ 2 :=
    Finset.sum_le_sum_of_subset_of_nonneg (Finset.subset_univ R) (fun _ _ _ => sq_nonneg _)
  have h3 : (0 : ℝ) < 3 ^ n := by positivity
  have hR : (0 : ℝ) ≤ R.card := Nat.cast_nonneg _
  unfold E
  calc (∑ r ∈ R, (μ (cyl n r)).toReal) ^ 2 ≤ (∑ r ∈ R, (μ (cyl n r)).toReal ^ 2) * R.card := hcs
    _ ≤ (∑ r : ZMod (3 ^ n), (μ (cyl n r)).toReal ^ 2) * R.card := mul_le_mul_of_nonneg_right hsub hR
    _ = 3 ^ n * (∑ r : ZMod (3 ^ n), (μ (cyl n r)).toReal ^ 2) * (R.card * ((3 : ℝ≥0∞).toReal ^ n)⁻¹) := by
        simp only [ENNReal.toReal_ofNat]; field_simp
    _ = _ := by simp

theorem toZModPow_eq_iff_norm (n : ℕ) (x y : ℤ_[3]) :
    PadicInt.toZModPow n y = PadicInt.toZModPow n x ↔ ‖y - x‖ ≤ (3 : ℝ) ^ (-(n : ℤ)) := by
  have h := PadicInt.norm_le_pow_iff_mem_span_pow (p := 3) (y - x) n
  push_cast at h
  have hk : RingHom.ker (PadicInt.toZModPow (p := 3) n) = Ideal.span {(3 : ℤ_[3]) ^ n} := by
    rw [PadicInt.ker_toZModPow]; norm_num
  rw [h, ← hk, RingHom.mem_ker, map_sub, sub_eq_zero]

theorem toZModPow_eq_of_le {m n : ℕ} (hmn : m ≤ n) {x y : ℤ_[3]}
    (h : PadicInt.toZModPow n y = PadicInt.toZModPow n x) : PadicInt.toZModPow m y = PadicInt.toZModPow m x := by
  have e := PadicInt.zmod_cast_comp_toZModPow (p := 3) m n hmn
  have hy := congrArg (fun f : ℤ_[3] →+* ZMod (3 ^ m) => f y) e
  have hx := congrArg (fun f : ℤ_[3] →+* ZMod (3 ^ m) => f x) e
  simp only [RingHom.comp_apply] at hy hx
  rw [← hy, ← hx, h]

open Classical in
/-- Union of the level-n classes contained in O. -/
noncomputable def inner (O : Set ℤ_[3]) (n : ℕ) : Set ℤ_[3] :=
  PadicInt.toZModPow n ⁻¹' ((Finset.univ.filter (fun r : ZMod (3 ^ n) => cyl n r ⊆ O) : Finset _) : Set _)

theorem mem_inner (O : Set ℤ_[3]) (n : ℕ) (x : ℤ_[3]) :
    x ∈ inner O n ↔ cyl n (PadicInt.toZModPow n x) ⊆ O := by
  classical
  simp [inner]

theorem inner_mono (O : Set ℤ_[3]) : Monotone (inner O) := by
  intro m n hmn x hx
  rw [mem_inner] at hx ⊢
  intro y hy
  exact hx (toZModPow_eq_of_le hmn hy)

theorem iUnion_inner {O : Set ℤ_[3]} (hO : IsOpen O) : ⋃ n, inner O n = O := by
  ext x
  simp only [mem_iUnion, mem_inner]
  constructor
  · rintro ⟨n, hn⟩
    exact hn (show PadicInt.toZModPow n x = PadicInt.toZModPow n x from rfl)
  · intro hx
    obtain ⟨ε, hε, hball⟩ := Metric.isOpen_iff.mp hO x hx
    obtain ⟨n, hn⟩ := exists_pow_lt_of_lt_one hε (by norm_num : (3 : ℝ)⁻¹ < 1)
    refine ⟨n, fun y hy => hball ?_⟩
    rw [Metric.mem_ball, dist_eq_norm]
    have := (toZModPow_eq_iff_norm n x y).mp hy
    rw [zpow_neg, zpow_natCast, ← inv_pow] at this
    linarith

theorem sq_le_open (μ : Measure ℤ_[3]) [IsFiniteMeasure μ] {C : ℝ} (hC : ∀ n, E μ n ≤ C)
    {O : Set ℤ_[3]} (hO : IsOpen O) : (μ O).toReal ^ 2 ≤ C * (haar3 O).toReal := by
  have hlim : Tendsto (fun n => (μ (inner O n)).toReal ^ 2) atTop (𝓝 ((μ O).toReal ^ 2)) := by
    have h := tendsto_measure_iUnion_atTop (μ := μ) (inner_mono O)
    rw [iUnion_inner hO] at h
    exact ((ENNReal.tendsto_toReal (measure_ne_top μ O)).comp h).pow 2
  refine le_of_tendsto' hlim (fun n => ?_)
  have h1 : (μ (inner O n)).toReal ^ 2 ≤ E μ n * (haar3 (inner O n)).toReal := by
    unfold inner; exact sq_le_of_cyl_union μ n _
  have hsub : inner O n ⊆ O := by
    intro x hx; rw [mem_inner] at hx; exact hx (show PadicInt.toZModPow n x = PadicInt.toZModPow n x from rfl)
  have hh : (haar3 (inner O n)).toReal ≤ (haar3 O).toReal :=
    ENNReal.toReal_mono (measure_ne_top _ _) (measure_mono hsub)
  have hE := hC n
  have hE0 := E_nonneg μ n
  have hhn : 0 ≤ (haar3 (inner O n)).toReal := ENNReal.toReal_nonneg
  calc (μ (inner O n)).toReal ^ 2 ≤ E μ n * (haar3 (inner O n)).toReal := h1
    _ ≤ C * (haar3 O).toReal := mul_le_mul hE hh hhn (le_trans hE0 hE)

/-- **Bounded level energies ⇒ absolutely continuous.** -/
theorem ac_of_E_bdd (μ : Measure ℤ_[3]) [IsFiniteMeasure μ] {C : ℝ} (hC : ∀ n, E μ n ≤ C) : μ ≪ haar3 := by
  intro A hA
  have hC0 : 0 ≤ C := le_trans (E_nonneg μ 0) (hC 0)
  have key : ∀ δ : ℝ, 0 < δ → (μ A).toReal ^ 2 ≤ C * δ := by
    intro δ hδ
    obtain ⟨O, hAO, hO, hOδ⟩ := Set.exists_isOpen_lt_of_lt A (ENNReal.ofReal δ) (by rw [hA]; simpa using hδ)
    have h1 := sq_le_open μ hC hO
    have h2 : (μ A).toReal ≤ (μ O).toReal := ENNReal.toReal_mono (measure_ne_top _ _) (measure_mono hAO)
    have h3 : (haar3 O).toReal ≤ δ := by
      have := ENNReal.toReal_mono ENNReal.ofReal_ne_top hOδ.le
      rwa [ENNReal.toReal_ofReal hδ.le] at this
    have h0 : 0 ≤ (μ A).toReal := ENNReal.toReal_nonneg
    calc (μ A).toReal ^ 2 ≤ (μ O).toReal ^ 2 := pow_le_pow_left₀ h0 h2 2
      _ ≤ C * (haar3 O).toReal := h1
      _ ≤ C * δ := mul_le_mul_of_nonneg_left h3 hC0
  have hz : (μ A).toReal = 0 := by
    by_contra hne
    have hpos : 0 < (μ A).toReal ^ 2 := by positivity
    have := key ((μ A).toReal ^ 2 / (2 * (C + 1))) (by positivity)
    have hlt : C * ((μ A).toReal ^ 2 / (2 * (C + 1))) < (μ A).toReal ^ 2 := by
      rw [mul_div_assoc']
      rw [div_lt_iff₀ (by positivity)]
      nlinarith
    linarith
  rcases (ENNReal.toReal_eq_zero_iff _).mp hz with h | h
  · exact h
  · exact absurd h (measure_ne_top μ A)

open Classical in
/-- 3-adic inverse (junk 0 off the units). -/
noncomputable def invZ (x : ℤ_[3]) : ℤ_[3] := if h : IsUnit x then ((h.unit⁻¹ : ℤ_[3]ˣ) : ℤ_[3]) else 0

theorem isUnit_of_res {x : ℤ_[3]} (hx : PadicInt.toZModPow 1 x ≠ 0) : IsUnit x := by
  rw [PadicInt.isUnit_iff]
  refine le_antisymm (PadicInt.norm_le_one x) (not_lt.mp (fun hlt => hx ?_))
  obtain ⟨y, rfl⟩ := (PadicInt.norm_lt_one_iff_dvd x).mp hlt
  rw [map_mul]
  have : PadicInt.toZModPow (p := 3) 1 (3 : ℤ_[3]) = 0 := by
    have := map_natCast (PadicInt.toZModPow (p := 3) 1) 3
    simp only [Nat.cast_ofNat] at this
    rw [this]; decide
  simp [this]

theorem toZModPow_invZ {x : ℤ_[3]} (hx : IsUnit x) (n : ℕ) :
    PadicInt.toZModPow n (invZ x) = (((PadicInt.toZModPow n x).val : ℕ) : ZMod (3 ^ n))⁻¹ := by
  have hmul : x * invZ x = 1 := by rw [invZ, dif_pos hx]; exact hx.mul_val_inv
  rw [ZMod.natCast_zmod_val]
  symm
  apply ZMod.inv_eq_of_mul_eq_one
  have := congrArg (PadicInt.toZModPow (p := 3) n) hmul
  rwa [map_mul, map_one] at this

instance fact502 : Fact ((0 : ℝ) ≤ 251 / 500 ∧ (251 / 500 : ℝ) < 1) := ⟨by norm_num⟩

/-- Q_n(x) is the level-n energy of the law of Y_x. -/
theorem E_law {x : ℤ_[3]} (hx : IsUnit x) (n : ℕ) : E (law (251 / 500) (invZ x)) n = Qx n x := by
  unfold E Qx QgInf
  congr 1
  refine Finset.sum_bij' (fun r _ => r.val) (fun y _ => (y : ZMod (3 ^ n))) ?_ ?_ ?_ ?_ ?_
  · intro r _; exact Finset.mem_range.mpr (ZMod.val_lt r)
  · intro y _; exact Finset.mem_univ _
  · intro r _; exact ZMod.natCast_zmod_val r
  · intro y hy; exact ZMod.val_cast_of_lt (Finset.mem_range.mp hy)
  · intro r _
    have h := law_cyl (251 / 500) (invZ x) n r.val (toZModPow_invZ hx n)
    have hc : cyl n r = {y | PadicInt.toZModPow n y = ((r.val : ℕ) : ZMod (3 ^ n))} := by
      rw [ZMod.natCast_zmod_val]; rfl
    rw [hc, h, ENNReal.toReal_ofReal]
    exact tsum_nonneg (term_nonneg _ _ (Pgeo_nonneg (by norm_num) (by norm_num)) _ _)

/-- **Haar-a.e. absolute continuity at θ = 251/500 on x ≡ 5 (mod 9)**: for haar3-a.e. such x, the law of
  Y_x = Σ 3^i x^{−(a₁+…+a_{i+1})} (i.i.d. geometric letters) is absolutely continuous w.r.t. Haar measure on ℤ₃. -/
theorem ae_ac_502 :
    ∀ᵐ x ∂haar3, (PadicInt.toZModPow 2 x).val = 5 → law (251 / 500) (invZ x) ≪ haar3 := by
  filter_upwards [haar_ae_502_mod9] with x hb hx
  obtain ⟨C, hC⟩ := hb hx
  have hu : IsUnit x := by
    apply isUnit_of_res
    intro h0
    have h := res_val_mod (show 1 ≤ 2 by norm_num) x
    rw [hx, h0] at h
    norm_num at h
  refine ac_of_E_bdd _ (C := C) (fun n => ?_)
  rw [E_law hu n]
  exact hC (Set.mem_range_self n)

end BetACZ3
