import Mathlib

/-!
# The Syracuse-type random variable as a measurable map into ℤ₃ (step 1a of the L²-density plan)

Letters ω : ℕ → ℕ, partial sums S_i(ω) = ω₀ + … + ω_i, and c ∈ ℤ₃ (c plays x⁻¹ for a unit parameter x).
  Φ_c(ω) = Σ_{i ≥ 0} 3^i c^{S_i(ω)}   (Y_x = Φ_{x⁻¹} in the notation of CLAUDE.md §5).

* `summable_term` : the series converges in ℤ₃ (‖3^i c^S‖ ≤ 3^{−i}, non-archimedean completeness).
* `toZModPow_Phi` : Φ_c(ω) mod 3^n = Σ_{i<n} 3^i (c mod 3^n)^{S_i(ω)}, the finite level-n offset (only ω₀..ω_{n−1}).
* `measurable_Phi` : Φ_c is measurable (product σ-algebra on ℕ^ℕ, Borel on ℤ₃).
Next (step 1b): push the product geometric law forward by Φ_c and identify its cylinder masses with `BetKinf.lawInf`.
-/

open MeasureTheory Filter Topology Finset

namespace BetLawZ3

noncomputable local instance : MeasurableSpace ℤ_[3] := borel ℤ_[3]
local instance : BorelSpace ℤ_[3] := ⟨rfl⟩

/-- Partial sums of the letters. -/
def S (ω : ℕ → ℕ) (i : ℕ) : ℕ := ∑ j ∈ range (i + 1), ω j

/-- The i-th term 3^i c^{S_i}. -/
noncomputable def term (c : ℤ_[3]) (ω : ℕ → ℕ) (i : ℕ) : ℤ_[3] := 3 ^ i * c ^ S ω i

theorem norm_term_le (c : ℤ_[3]) (ω : ℕ → ℕ) (i : ℕ) : ‖term c ω i‖ ≤ (3 : ℝ) ^ (-(i : ℤ)) := by
  unfold term
  rw [norm_mul, norm_pow]
  have h3 : ‖(3 : ℤ_[3])‖ ^ i = (3 : ℝ) ^ (-(i : ℤ)) := by
    have := PadicInt.norm_p_pow (p := 3) i
    rw [← norm_pow]; exact_mod_cast this
  rw [h3]
  have hc : ‖c ^ S ω i‖ ≤ 1 := by rw [norm_pow]; exact pow_le_one₀ (norm_nonneg _) (PadicInt.norm_le_one c)
  calc (3 : ℝ) ^ (-(i : ℤ)) * ‖c ^ S ω i‖ ≤ (3 : ℝ) ^ (-(i : ℤ)) * 1 :=
        mul_le_mul_of_nonneg_left hc (by positivity)
    _ = _ := mul_one _

theorem tendsto_term (c : ℤ_[3]) (ω : ℕ → ℕ) : Tendsto (term c ω) cofinite (𝓝 0) := by
  rw [Nat.cofinite_eq_atTop]
  apply squeeze_zero_norm (norm_term_le c ω)
  have : Tendsto (fun i : ℕ => ((3 : ℝ)⁻¹) ^ i) atTop (𝓝 0) :=
    tendsto_pow_atTop_nhds_zero_of_lt_one (by norm_num) (by norm_num)
  refine this.congr (fun i => ?_)
  rw [zpow_neg, zpow_natCast, inv_pow]

theorem summable_term (c : ℤ_[3]) (ω : ℕ → ℕ) : Summable (term c ω) :=
  NonarchimedeanAddGroup.summable_of_tendsto_cofinite_zero (tendsto_term c ω)

/-- Φ_c(ω) = Σ 3^i c^{S_i(ω)}. -/
noncomputable def Phi (c : ℤ_[3]) (ω : ℕ → ℕ) : ℤ_[3] := ∑' i, term c ω i

theorem toZModPow_three_pow (n : ℕ) : PadicInt.toZModPow n ((3 : ℤ_[3]) ^ n) = 0 := by
  rw [map_pow]
  have : PadicInt.toZModPow (p := 3) n 3 = (3 : ZMod (3 ^ n)) := by
    have := map_natCast (PadicInt.toZModPow (p := 3) n) 3
    simpa using this
  rw [this]
  exact_mod_cast ZMod.natCast_self (3 ^ n)

theorem toZModPow_Phi (c : ℤ_[3]) (ω : ℕ → ℕ) (n : ℕ) :
    PadicInt.toZModPow n (Phi c ω) =
      ∑ i ∈ range n, (3 : ZMod (3 ^ n)) ^ i * (PadicInt.toZModPow n c) ^ S ω i := by
  have hs := summable_term c ω
  have hsplit := hs.sum_add_tsum_nat_add n
  have hfac : ∑' i, term c ω (i + n) = 3 ^ n * ∑' i, (3 ^ i * c ^ S ω (i + n)) := by
    rw [← Summable.tsum_mul_left]
    · congr 1; funext i; simp only [term]; ring
    · have := (summable_nat_add_iff n).mpr hs
      refine NonarchimedeanAddGroup.summable_of_tendsto_cofinite_zero ?_
      rw [Nat.cofinite_eq_atTop]
      apply squeeze_zero_norm (fun i => ?_)
        ((tendsto_pow_atTop_nhds_zero_of_lt_one (by norm_num : (0 : ℝ) ≤ 3⁻¹) (by norm_num)))
      rw [norm_mul]
      have hc : ‖c ^ S ω (i + n)‖ ≤ 1 := by
        rw [norm_pow]; exact pow_le_one₀ (norm_nonneg _) (PadicInt.norm_le_one c)
      have h3' : ‖(3 : ℤ_[3]) ^ i‖ = ((3 : ℝ)⁻¹) ^ i := by
        rw [norm_pow]
        have : ‖(3 : ℤ_[3])‖ = (3 : ℝ)⁻¹ := by
          have := PadicInt.norm_p_pow (p := 3) 1
          simpa using this
        rw [this]
      rw [h3']
      calc ((3 : ℝ)⁻¹) ^ i * ‖c ^ S ω (i + n)‖ ≤ ((3 : ℝ)⁻¹) ^ i * 1 :=
            mul_le_mul_of_nonneg_left hc (by positivity)
        _ = _ := mul_one _
  unfold Phi
  rw [← hsplit, hfac, map_add, map_mul, toZModPow_three_pow, zero_mul, add_zero, map_sum]
  refine sum_congr rfl (fun i _ => ?_)
  simp only [term, map_mul, map_pow]
  congr 1
  have := map_natCast (PadicInt.toZModPow (p := 3) n) 3
  simpa using congrArg (· ^ i) this

theorem measurable_S (i : ℕ) : Measurable (fun ω : ℕ → ℕ => S ω i) := by
  unfold S
  exact Finset.measurable_sum _ (fun j _ => measurable_pi_apply j)

theorem measurable_term (c : ℤ_[3]) (i : ℕ) : Measurable (fun ω : ℕ → ℕ => term c ω i) := by
  have : (fun ω : ℕ → ℕ => term c ω i) = (fun s : ℕ => (3 : ℤ_[3]) ^ i * c ^ s) ∘ (fun ω => S ω i) := rfl
  rw [this]
  exact (measurable_of_countable _).comp (measurable_S i)

theorem measurable_Phi (c : ℤ_[3]) : Measurable (Phi c) := by
  apply measurable_of_tendsto_metrizable (f := fun N ω => ∑ i ∈ range N, term c ω i)
  · intro N
    exact Finset.measurable_sum _ (fun i _ => measurable_term c i)
  · rw [tendsto_pi_nhds]
    intro ω
    exact (summable_term c ω).hasSum.tendsto_sum_nat

end BetLawZ3
