import BetL2Z3
import BetA10bInf

/-!
# θ = 3/5: Haar-a.e. L² density of Y_x on the whole minus half x ≡ 2 (mod 3)

* `Qt θ n x := QgInf (x mod 3^n).val (Pgeo θ) n` (Q_n at a 3-adic parameter); `Qt_succ` : monotone for x ≡ 2 mod 3.
* `E_law_gen` : E_n(law θ x⁻¹) = Qt θ n x for every unit x and 0 ≤ θ < 1.
* `haar_ae_35` : for haar3-a.e. x ≡ 2 (mod 3), sup_n Q_n(x) < ∞ at θ = 3/5 (input: `BetAE.ae_finite`, i.e.
  Theorem A at θ = 3/5 with constant 310, `BetKinf.thmA_three_fifths_inf`).
* `haar_ae_gen`, `ae_L2_gen` : the same for any θ ∈ [0,1) at which Theorem A holds (coset average of Q_n ≤ B).
* **`ae_L2_35`** : for haar3-a.e. x ≡ 2 (mod 3), the law of Y_x at θ = 3/5 is haar3.withDensity ρ with ρ ∈ L².
* **`ae_L2_101`** : the same at θ = 101/200 (input `BetA10bInf.thmA_101_200_inf`, constant 3500).
-/

open MeasureTheory Filter Topology Set
open scoped ENNReal

namespace BetHaar35

open BetHaarZ3 BetACZ3 BetLawMeas BetL2Z3 BetKinf BetA10

noncomputable local instance : MeasurableSpace ℤ_[3] := borel ℤ_[3]
local instance : BorelSpace ℤ_[3] := ⟨rfl⟩

/-- Q_n at a 3-adic parameter. -/
noncomputable def Qt (θ : ℝ) (n : ℕ) (x : ℤ_[3]) : ℝ := QgInf (PadicInt.toZModPow n x).val (Pgeo θ) n

theorem Qt_succ {θ : ℝ} (h0 : 0 ≤ θ) (h1 : θ < 1) {x : ℤ_[3]} (hx : (PadicInt.toZModPow 1 x).val = 2) (n : ℕ) :
    Qt θ n x ≤ Qt θ (n + 1) x := by
  unfold Qt
  have hc := BetHaarZ3.coprime_of_mod (res_mod3 hx (n + 1) (by omega))
  calc QgInf (PadicInt.toZModPow n x).val (Pgeo θ) n
      = QgInf ((PadicInt.toZModPow (n + 1) x).val % 3 ^ n) (Pgeo θ) n := by
        rw [res_val_mod (Nat.le_succ n)]
    _ = QgInf (PadicInt.toZModPow (n + 1) x).val (Pgeo θ) n := BetAE.QgInf_mod _ _ _
    _ ≤ QgInf (PadicInt.toZModPow (n + 1) x).val (Pgeo θ) (n + 1) :=
        BetAE.QgInf_mono hc h0 h1 (Nat.le_succ n)

theorem E_law_gen (θ : ℝ) [hθ : Fact (0 ≤ θ ∧ θ < 1)] {x : ℤ_[3]} (hx : IsUnit x) (n : ℕ) :
    E (law θ (invZ x)) n = Qt θ n x := by
  unfold E Qt QgInf
  congr 1
  refine Finset.sum_bij' (fun r _ => r.val) (fun y _ => (y : ZMod (3 ^ n))) ?_ ?_ ?_ ?_ ?_
  · intro r _; exact Finset.mem_range.mpr (ZMod.val_lt r)
  · intro y _; exact Finset.mem_univ _
  · intro r _; exact ZMod.natCast_zmod_val r
  · intro y hy; exact ZMod.val_cast_of_lt (Finset.mem_range.mp hy)
  · intro r _
    have h := law_cyl θ (invZ x) n r.val (toZModPow_invZ hx n)
    have hc : cyl n r = {y | PadicInt.toZModPow n y = ((r.val : ℕ) : ZMod (3 ^ n))} := by
      rw [ZMod.natCast_zmod_val]; rfl
    rw [hc, h, ENNReal.toReal_ofReal]
    exact tsum_nonneg (term_nonneg _ _ (Pgeo_nonneg hθ.out.1 hθ.out.2.le) _ _)

/-- **Generic a.e. step**: Theorem A at θ (coset average of Q_n bounded by B) ⇒ for haar3-a.e. x ≡ 2 (mod 3),
  sup_n Q_n(x) < ∞. -/
theorem haar_ae_gen {θ : ℝ} (h0 : 0 ≤ θ) (h1 : θ < 1) {Bd : ℝ} (hB0 : 0 ≤ Bd)
    (hB : ∀ n, 1 ≤ n → avgQinf (Pgeo θ) n ≤ Bd) :
    ∀ᵐ x ∂haar3, (PadicInt.toZModPow 1 x).val = 2 → BddAbove (range (fun n => Qt θ n x)) := by
  classical
  set C : ℝ := Bd
  have hC0 : 0 ≤ C := hB0
  set B : ℝ → ℕ → Set ℤ_[3] := fun T N => {x | (PadicInt.toZModPow 1 x).val = 2 ∧ T < Qt θ (N + 1) x}
  have hmono : ∀ T, Monotone (B T) := by
    intro T
    apply monotone_nat_of_le_succ
    intro N x hx
    exact ⟨hx.1, lt_of_lt_of_le hx.2 (Qt_succ h0 h1 hx.1 (N + 1))⟩
  have hBN : ∀ T : ℝ, 0 < T → ∀ N, haar3 (B T N) ≤ ENNReal.ofReal (C / T) := by
    intro T hT N
    set S : Finset (ZMod (3 ^ (N + 1))) := Finset.univ.filter
      (fun r => r.val % 3 = 2 ∧ T < QgInf r.val (Pgeo θ) (N + 1))
    have hBS : B T N = (fun x : ℤ_[3] => PadicInt.toZModPow (N + 1) x) ⁻¹' (S : Set _) := by
      ext x
      simp only [B, S, Qt, Set.mem_ofPred_eq, mem_preimage, Finset.coe_filter, Finset.mem_univ, true_and]
      rw [← res_val_mod (show 1 ≤ N + 1 by omega) x]; norm_num
    rw [hBS, haar3_preimage]
    have hcard : (S.card : ℝ) ≤ C * 3 ^ N / T := by
      have hsub : S.card ≤ ((((Finset.range (3 ^ (N + 1))).filter (fun g => g % 3 = 2)).filter
          (fun g => ∃ n ∈ Finset.Icc 1 (N + 1), T < QgInf g (Pgeo θ) n))).card := by
        apply Finset.card_le_card_of_injOn (fun r => r.val)
        · intro r hr
          simp only [S, Finset.coe_filter, Finset.mem_univ, true_and, Set.mem_ofPred_eq] at hr
          simp only [Finset.coe_filter, Finset.mem_filter, Finset.mem_range, Set.mem_ofPred_eq]
          refine ⟨⟨ZMod.val_lt r, hr.1⟩, N + 1, Finset.mem_Icc.mpr ⟨by omega, le_rfl⟩, hr.2⟩
        · intro r _ s _ h
          exact ZMod.val_injective _ h
      have hae := BetA10bInf.ae_general h0 h1 Bd hB (N + 1) (by omega) T hT
      simp only [Nat.add_sub_cancel] at hae
      calc (S.card : ℝ) ≤ _ := by exact_mod_cast hsub
        _ ≤ _ := hae
    have h3 : ((3 : ℝ≥0∞) ^ (N + 1))⁻¹ = ENNReal.ofReal (((3 : ℝ) ^ (N + 1))⁻¹) := by
      rw [ENNReal.ofReal_inv_of_pos (by positivity), ENNReal.ofReal_pow (by norm_num)]; simp
    have hc : ((S.card : ℕ) : ℝ≥0∞) = ENNReal.ofReal (S.card : ℝ) := (ENNReal.ofReal_natCast _).symm
    rw [h3, hc, ← ENNReal.ofReal_mul (Nat.cast_nonneg _)]
    apply ENNReal.ofReal_le_ofReal
    have h3p : (0 : ℝ) < 3 ^ N := by positivity
    calc (S.card : ℝ) * ((3 : ℝ) ^ (N + 1))⁻¹ ≤ C * 3 ^ N / T * ((3 : ℝ) ^ (N + 1))⁻¹ :=
          mul_le_mul_of_nonneg_right hcard (by positivity)
      _ = C / T / 3 := by rw [pow_add]; field_simp
      _ ≤ C / T := by have : 0 ≤ C / T := by positivity
                      linarith
  have hU : ∀ T : ℝ, 0 < T → haar3 (⋃ N, B T N) ≤ ENNReal.ofReal (C / T) := by
    intro T hT
    rw [(hmono T).measure_iUnion]
    exact iSup_le (hBN T hT)
  have hsub : {x : ℤ_[3] | ¬ ((PadicInt.toZModPow 1 x).val = 2 → BddAbove (range (fun n => Qt θ n x)))} ⊆
      ⋂ j : ℕ, ⋃ N, B ((j : ℝ) + 1) N := by
    intro x hx
    simp only [Set.mem_ofPred_eq, Classical.not_imp] at hx
    obtain ⟨hx0, hnb⟩ := hx
    simp only [mem_iInter, mem_iUnion]
    intro j
    by_contra hcon
    push_neg at hcon
    apply hnb
    refine ⟨(j : ℝ) + 1, ?_⟩
    rintro _ ⟨n, rfl⟩
    have hm : Monotone (fun n => Qt θ n x) :=
      monotone_nat_of_le_succ (Qt_succ h0 h1 hx0)
    calc Qt θ n x ≤ Qt θ (n + 1) x := hm (by omega)
      _ ≤ (j : ℝ) + 1 := by
        have := hcon n
        simp only [B, Set.mem_ofPred_eq, not_and, not_lt] at this
        exact this hx0
  have hnull : haar3 (⋂ j : ℕ, ⋃ N, B ((j : ℝ) + 1) N) = 0 := by
    apply le_antisymm _ bot_le
    apply ENNReal.le_of_forall_pos_le_add
    intro ε hε _
    obtain ⟨j, hj⟩ := exists_nat_gt (C / ε)
    have hε' : (0 : ℝ) < ε := by exact_mod_cast hε
    calc haar3 (⋂ j : ℕ, ⋃ N, B ((j : ℝ) + 1) N) ≤ haar3 (⋃ N, B ((j : ℝ) + 1) N) :=
          measure_mono (iInter_subset _ j)
      _ ≤ ENNReal.ofReal (C / ((j : ℝ) + 1)) := hU _ (by positivity)
      _ ≤ 0 + ε := by
        rw [zero_add]
        have : C / ((j : ℝ) + 1) ≤ ε := by
          rw [div_le_iff₀ (by positivity)]
          have := (div_lt_iff₀ hε').mp hj
          nlinarith
        calc ENNReal.ofReal (C / ((j : ℝ) + 1)) ≤ ENNReal.ofReal ε := ENNReal.ofReal_le_ofReal this
          _ = ε := ENNReal.ofReal_coe_nnreal
  rw [ae_iff]
  exact measure_mono_null hsub hnull

theorem haar_ae_35 :
    ∀ᵐ x ∂haar3, (PadicInt.toZModPow 1 x).val = 2 → BddAbove (range (fun n => Qt (3 / 5) n x)) :=
  haar_ae_gen (by norm_num) (by norm_num) (by norm_num) BetKinf.thmA_three_fifths_inf

/-- **Generic L² packaging**: Theorem A at θ ⇒ for haar3-a.e. x ≡ 2 (mod 3), the law of Y_x has an L² density. -/
theorem ae_L2_gen (θ : ℝ) [hθ : Fact (0 ≤ θ ∧ θ < 1)] {B : ℝ} (hB0 : 0 ≤ B)
    (hB : ∀ n, 1 ≤ n → avgQinf (Pgeo θ) n ≤ B) :
    ∀ᵐ x ∂haar3, (PadicInt.toZModPow 1 x).val = 2 →
      haar3.withDensity ((law θ (invZ x)).rnDeriv haar3) = law θ (invZ x) ∧
      MemLp (fun y => ((law θ (invZ x)).rnDeriv haar3 y).toReal) 2 haar3 := by
  filter_upwards [haar_ae_gen hθ.out.1 hθ.out.2 hB0 hB] with x hb hx
  obtain ⟨C, hC⟩ := hb hx
  have hu : IsUnit x := by
    apply isUnit_of_res
    intro h0
    rw [h0] at hx
    simp at hx
  have hE : ∀ n, E (law θ (invZ x)) n ≤ C := fun n => by
    rw [E_law_gen _ hu n]; exact hC (Set.mem_range_self n)
  have hμ := ac_of_E_bdd _ hE
  exact ⟨Measure.withDensity_rnDeriv_eq _ _ hμ, memLp_two_of_E_bdd _ hμ hE⟩

instance fact35 : Fact ((0 : ℝ) ≤ 3 / 5 ∧ (3 / 5 : ℝ) < 1) := ⟨by norm_num⟩

/-- **θ = 3/5, whole minus half**: for haar3-a.e. x ≡ 2 (mod 3), the law of Y_x is haar3.withDensity ρ with
  ρ = d law / d haar3 and ρ.toReal ∈ L²(haar3). -/
theorem ae_L2_35 :
    ∀ᵐ x ∂haar3, (PadicInt.toZModPow 1 x).val = 2 →
      haar3.withDensity ((law (3 / 5) (invZ x)).rnDeriv haar3) = law (3 / 5) (invZ x) ∧
      MemLp (fun y => ((law (3 / 5) (invZ x)).rnDeriv haar3 y).toReal) 2 haar3 := by
  filter_upwards [haar_ae_35] with x hb hx
  obtain ⟨C, hC⟩ := hb hx
  have hu : IsUnit x := by
    apply isUnit_of_res
    intro h0
    rw [h0] at hx
    simp at hx
  have hE : ∀ n, E (law (3 / 5) (invZ x)) n ≤ C := fun n => by
    rw [E_law_gen _ hu n]; exact hC (Set.mem_range_self n)
  have hμ := ac_of_E_bdd _ hE
  exact ⟨Measure.withDensity_rnDeriv_eq _ _ hμ, memLp_two_of_E_bdd _ hμ hE⟩


instance fact101 : Fact ((0 : ℝ) ≤ 101 / 200 ∧ (101 / 200 : ℝ) < 1) := ⟨by norm_num⟩

/-- **θ = 101/200 = 0.505, whole minus half**: for haar3-a.e. x ≡ 2 (mod 3), the law of Y_x has an L² density
  (input: `BetA10bInf.thmA_101_200_inf`, Theorem A at 101/200 with constant 3500). -/
theorem ae_L2_101 :
    ∀ᵐ x ∂haar3, (PadicInt.toZModPow 1 x).val = 2 →
      haar3.withDensity ((law (101 / 200) (invZ x)).rnDeriv haar3) = law (101 / 200) (invZ x) ∧
      MemLp (fun y => ((law (101 / 200) (invZ x)).rnDeriv haar3 y).toReal) 2 haar3 :=
  ae_L2_gen (101 / 200) (by norm_num) BetA10bInf.thmA_101_200_inf

end BetHaar35
