import BetACZ3

/-!
# At the parameter x = −1 the law of Y is singular (every θ): the measure-level −1 barrier

Y_{−1} = Φ_{−1}(ω) = Σ_i 3^i (−1)^{S_i(ω)}: every 3-adic digit sum uses only ±1, so mod 3^n the law lives on the
≤ 2^n residues D n = {Σ_{i<n} 3^i (±1)} out of 3^n.
* `res_Phi_mem` : Φ_{−1}(ω) mod 3^n ∈ D n for every ω.
* `card_D` : #D n ≤ 2^n.
* `haar_K` : K = ⋂_n {y : y mod 3^n ∈ D n} is Haar-null (haar ≤ (2/3)^n for all n).
* **`law_m1_singular`** : for every θ ∈ [0,1), law θ (−1) ⟂ₘ haar3 (law θ (−1) is a probability measure carried by K).
* `invZ_neg_one` : invZ (−1) = −1, so this is the law of Y_x at x = −1 in the notation of BetACZ3 / BetL2Z3.
* `no_density` : law θ (invZ (−1)) is not haar3.withDensity f for any f (no density of any kind at x = −1).
So the a.e. qualifier in `BetHaar35.ae_L2_gen`, `ae_L2_35`, `ae_L2_101` (domain x ≡ 2 mod 3) cannot be dropped:
x = −1 is an exception at every θ. (It says nothing about `BetL2Z3.ae_L2_502`, whose domain x ≡ 5 mod 9 excludes −1.)
Related: `BetBarrier.QgInf_barrier` (one-step energy identity at g ≡ −1), `BetJet.parity_law_neg_one`.
-/

open MeasureTheory Filter Topology Set
open scoped ENNReal

namespace BetSingM1

open BetHaarZ3 BetACZ3 BetLawMeas BetLawZ3

noncomputable local instance : MeasurableSpace ℤ_[3] := borel ℤ_[3]
local instance : BorelSpace ℤ_[3] := ⟨rfl⟩

/-- Residues reachable with ±1 digits. -/
noncomputable def D (n : ℕ) : Finset (ZMod (3 ^ n)) :=
  Finset.univ.image (fun f : Fin n → Fin 2 => ∑ i : Fin n, (3 : ZMod (3 ^ n)) ^ (i : ℕ) * (-1) ^ (f i : ℕ))

theorem card_D (n : ℕ) : (D n).card ≤ 2 ^ n := by
  unfold D
  refine le_trans Finset.card_image_le ?_
  simp

theorem res_Phi_mem (ω : ℕ → ℕ) (n : ℕ) : PadicInt.toZModPow n (Phi (-1) ω) ∈ D n := by
  rw [toZModPow_Phi, map_neg, map_one]
  unfold D
  rw [Finset.mem_image]
  refine ⟨fun i => ⟨S ω i % 2, Nat.mod_lt _ (by norm_num)⟩, Finset.mem_univ _, ?_⟩
  rw [← Fin.sum_univ_eq_sum_range (fun i => (3 : ZMod (3 ^ n)) ^ i * (-1) ^ S ω i) n]
  refine Finset.sum_congr rfl (fun i _ => ?_)
  simp only
  rw [neg_one_pow_eq_pow_mod_two (n := S ω i)]

/-- The carrier. -/
def K : Set ℤ_[3] := ⋂ n, PadicInt.toZModPow n ⁻¹' ((D n : Finset _) : Set (ZMod (3 ^ n)))

theorem measurableSet_K : MeasurableSet K := by
  refine MeasurableSet.iInter (fun n => ?_)
  have : PadicInt.toZModPow (p := 3) n ⁻¹' ((D n : Finset _) : Set (ZMod (3 ^ n))) =
      ⋃ r ∈ D n, cyl n r := by ext x; simp [cyl]
  rw [this]
  exact Finset.measurableSet_biUnion _ (fun r _ => measurableSet_cyl n r)

theorem haar_K_le (n : ℕ) : (haar3 K).toReal ≤ (2 / 3 : ℝ) ^ n := by
  have hsub : K ⊆ PadicInt.toZModPow n ⁻¹' ((D n : Finset _) : Set (ZMod (3 ^ n))) := iInter_subset _ n
  have h1 : haar3 (PadicInt.toZModPow n ⁻¹' ((D n : Finset _) : Set (ZMod (3 ^ n)))) =
      (D n).card * ((3 : ℝ≥0∞) ^ n)⁻¹ := by
    rw [cyl_union]; simp [haar3_cyl]
  have h2 := ENNReal.toReal_mono (measure_ne_top haar3 _) (measure_mono hsub)
  rw [h1, ENNReal.toReal_mul, ENNReal.toReal_inv, ENNReal.toReal_pow, ENNReal.toReal_natCast,
    ENNReal.toReal_ofNat] at h2
  refine le_trans h2 ?_
  have hc : ((D n).card : ℝ) ≤ 2 ^ n := by exact_mod_cast card_D n
  rw [div_pow, div_eq_mul_inv]
  exact mul_le_mul_of_nonneg_right hc (by positivity)

theorem haar_K : haar3 K = 0 := by
  have h0 : (haar3 K).toReal = 0 := by
    refine le_antisymm ?_ ENNReal.toReal_nonneg
    exact ge_of_tendsto' (tendsto_pow_atTop_nhds_zero_of_lt_one (by norm_num) (by norm_num)) haar_K_le
  rcases (ENNReal.toReal_eq_zero_iff _).mp h0 with h | h
  · exact h
  · exact absurd h (measure_ne_top _ _)

/-- **The law of Y at x = −1 is singular with respect to Haar measure, for every θ.** -/
theorem law_m1_singular (θ : ℝ) [Fact (0 ≤ θ ∧ θ < 1)] : law θ (-1) ⟂ₘ haar3 := by
  refine ⟨Kᶜ, measurableSet_K.compl, ?_, by rw [compl_compl]; exact haar_K⟩
  rw [law, Measure.map_apply (measurable_Phi _) measurableSet_K.compl]
  have : Phi (-1) ⁻¹' Kᶜ = ∅ := by
    ext ω
    simp only [mem_preimage, mem_compl_iff, mem_empty_iff_false, iff_false, not_not]
    simp only [K, mem_iInter, mem_preimage, Finset.mem_coe]
    exact fun n => res_Phi_mem ω n
  rw [this, measure_empty]

theorem invZ_neg_one : invZ (-1) = -1 := by
  have hu : IsUnit (-1 : ℤ_[3]) := isUnit_one.neg
  have hmul : (-1 : ℤ_[3]) * invZ (-1) = 1 := by rw [invZ, dif_pos hu]; exact hu.mul_val_inv
  calc invZ (-1) = (-1) * ((-1) * invZ (-1)) := by ring
    _ = -1 := by rw [hmul, mul_one]

/-- No density of any kind at x = −1. -/
theorem no_density (θ : ℝ) [Fact (0 ≤ θ ∧ θ < 1)] (f : ℤ_[3] → ℝ≥0∞) :
    haar3.withDensity f ≠ law θ (invZ (-1)) := by
  intro h
  rw [invZ_neg_one] at h
  have hac : law θ (-1) ≪ haar3 := h ▸ withDensity_absolutelyContinuous haar3 f
  have h0 : law θ (-1) = 0 := Measure.eq_zero_of_absolutelyContinuous_of_mutuallySingular hac (law_m1_singular θ)
  have h1 := measure_univ (μ := law θ (-1))
  rw [h0] at h1
  simp at h1

end BetSingM1
