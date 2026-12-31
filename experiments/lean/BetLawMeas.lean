import BetLawZ3
import BetMassGeo

/-!
# The law of Y as a probability measure on ℤ₃ (step 1b of the L²-density plan)

* `nu θ` : the geometric letter law on ℕ, ν{a} = Pgeo θ a (mass 0 at a = 0); a probability measure for 0 ≤ θ < 1.
* `M θ` : the i.i.d. letter law on ℕ^ℕ (`Measure.infinitePi`).
* `law θ c := map (Phi c) (M θ)` : the law of Φ_c = Σ 3^i c^{S_i} on ℤ₃ (a probability measure).
* `law_cyl` : if c ≡ g⁻¹ mod 3^n, then law θ c {y ≡ x mod 3^n} = lawInf g (Pgeo θ) n x
  (the residue law used by `QgInf`, BetKinf).
* `inv3`, `toZModPow_inv3` : for 3 ∤ g, the 3-adic inverse of g exists and reduces to g⁻¹ mod every 3^n.
So `law θ (inv3 g)` is a measure on ℤ₃ whose level-n cylinder masses are exactly the laws whose energies are Q_n(g).
-/

open MeasureTheory Filter Topology Finset Set
open scoped ENNReal

namespace BetLawMeas

open BetDefs BetWords BetKinf BetA10 BetLawZ3

noncomputable local instance : MeasurableSpace ℤ_[3] := borel ℤ_[3]
local instance : BorelSpace ℤ_[3] := ⟨rfl⟩

/-- Geometric letter law on ℕ. -/
noncomputable def nu (θ : ℝ) : Measure ℕ := Measure.sum (fun a => ENNReal.ofReal (Pgeo θ a) • Measure.dirac a)

theorem nu_singleton (θ : ℝ) (a : ℕ) : nu θ {a} = ENNReal.ofReal (Pgeo θ a) := by
  rw [nu, Measure.sum_apply _ (measurableSet_singleton a)]
  simp only [Measure.smul_apply, Measure.dirac_apply' _ (measurableSet_singleton a), smul_eq_mul]
  rw [tsum_eq_single a]
  · simp
  · intro b hb; simp [hb]

theorem hasSum_Pgeo {θ : ℝ} (h0 : 0 ≤ θ) (h1 : θ < 1) : HasSum (Pgeo θ) 1 :=
  (hasSum_iff_tendsto_nat_of_nonneg (Pgeo_nonneg h0 h1.le) 1).mpr (tendsto_mass h0 h1)

theorem nu_univ {θ : ℝ} (h0 : 0 ≤ θ) (h1 : θ < 1) : nu θ univ = 1 := by
  rw [← Measure.tsum_indicator_apply_singleton _ _ MeasurableSet.univ]
  simp only [indicator_univ, nu_singleton]
  rw [← ENNReal.ofReal_tsum_of_nonneg (Pgeo_nonneg h0 h1.le) (hasSum_Pgeo h0 h1).summable,
    (hasSum_Pgeo h0 h1).tsum_eq, ENNReal.ofReal_one]

variable (θ : ℝ) [hθ : Fact (0 ≤ θ ∧ θ < 1)]

instance nu_isProb : IsProbabilityMeasure (nu θ) := ⟨nu_univ hθ.out.1 hθ.out.2⟩

/-- The i.i.d. letter law. -/
noncomputable def M : Measure (ℕ → ℕ) := Measure.infinitePi (fun _ : ℕ => nu θ)

instance M_isProb : IsProbabilityMeasure (M θ) := by unfold M; infer_instance

/-- The law of Φ_c on ℤ₃. -/
noncomputable def law (c : ℤ_[3]) : Measure ℤ_[3] := (M θ).map (Phi c)

instance law_isProb (c : ℤ_[3]) : IsProbabilityMeasure (law θ c) := by
  constructor
  rw [law, Measure.map_apply (measurable_Phi c) MeasurableSet.univ, Set.preimage_univ]
  exact measure_univ

/-- First n letters. -/
def T (n : ℕ) (ω : ℕ → ℕ) : Fin n → ℕ := fun i => ω i

theorem measurable_T (n : ℕ) : Measurable (T n) :=
  measurable_pi_iff.mpr (fun i => measurable_pi_apply (i : ℕ))

theorem T_preimage (n : ℕ) (w : Fin n → ℕ) :
    T n ⁻¹' {w} = (↑(range n) : Set ℕ).pi (fun i => {wext w i}) := by
  ext ω
  simp only [Set.mem_preimage, mem_singleton_iff, Set.mem_pi, Finset.mem_coe, Finset.mem_range]
  constructor
  · rintro rfl i hi; simp [T, wext, hi]
  · intro h; funext i; have := h i i.isLt; simpa [wext, i.isLt, T] using this

theorem M_T_singleton (n : ℕ) (w : Fin n → ℕ) :
    (M θ) (T n ⁻¹' {w}) = ENNReal.ofReal (wtN (Pgeo θ) w) := by
  rw [T_preimage, M, Measure.infinitePi_pi _ (fun i _ => measurableSet_singleton _)]
  simp only [nu_singleton]
  rw [wtN, ENNReal.ofReal_prod_of_nonneg (fun i _ => Pgeo_nonneg hθ.out.1 hθ.out.2.le _)]
  rw [← Fin.prod_univ_eq_prod_range (fun i => ENNReal.ofReal (Pgeo θ (wext w i))) n]
  refine Finset.prod_congr rfl (fun i _ => ?_)
  simp [wext, i.isLt]

/-- The level-n residue of Φ_c depends only on the first n letters. -/
theorem S_wext (n : ℕ) (ω : ℕ → ℕ) (i : ℕ) (hi : i < n) : S (wext (T n ω)) i = S ω i := by
  unfold S
  refine Finset.sum_congr rfl (fun j hj => ?_)
  have hj' : j < n := by have := Finset.mem_range.mp hj; omega
  simp [wext, T, hj']

theorem law_cyl {g : ℕ} (c : ℤ_[3]) (n x : ℕ)
    (hc : PadicInt.toZModPow n c = ((g : ZMod (3 ^ n)))⁻¹) :
    law θ c {y | PadicInt.toZModPow n y = (x : ZMod (3 ^ n))} = ENNReal.ofReal (lawInf g (Pgeo θ) n x) := by
  have hmeas : MeasurableSet {y : ℤ_[3] | PadicInt.toZModPow n y = (x : ZMod (3 ^ n))} := by
    have hball : {y : ℤ_[3] | PadicInt.toZModPow n y = (x : ZMod (3 ^ n))} =
        {y | ‖y - (((x : ZMod (3 ^ n))).val : ℤ_[3])‖ ≤ (3 : ℝ) ^ (-(n : ℤ))} := by
      ext y
      simp only [mem_setOf_eq]
      have h := PadicInt.norm_le_pow_iff_mem_span_pow (p := 3) (y - (((x : ZMod (3 ^ n))).val : ℤ_[3])) n
      push_cast at h
      have hk : RingHom.ker (PadicInt.toZModPow (p := 3) n) = Ideal.span {(3 : ℤ_[3]) ^ n} := by
        rw [PadicInt.ker_toZModPow]; norm_num
      rw [h, ← hk, RingHom.mem_ker, map_sub, map_natCast, ZMod.natCast_zmod_val, sub_eq_zero]
    rw [hball]
    exact (isClosed_le (continuous_norm.comp (continuous_id.sub continuous_const)) continuous_const).measurableSet
  set A : Set (Fin n → ℕ) := {w | serg g n (wext w) = (x : ZMod (3 ^ n))} with hA
  have hpre : Phi c ⁻¹' {y | PadicInt.toZModPow n y = (x : ZMod (3 ^ n))} = T n ⁻¹' A := by
    ext ω
    simp only [Set.mem_preimage, Set.mem_ofPred_eq, hA]
    rw [toZModPow_Phi, hc, serg]
    have : ∀ i ∈ range n, (3 : ZMod (3 ^ n)) ^ i * ((g : ZMod (3 ^ n)))⁻¹ ^ S ω i =
        (3 : ZMod (3 ^ n)) ^ i * ((g : ZMod (3 ^ n)))⁻¹ ^ (∑ j ∈ range (i + 1), wext (T n ω) j) := by
      intro i hi
      rw [← S_wext n ω i (Finset.mem_range.mp hi)]
      rfl
    rw [Finset.sum_congr rfl this]
  rw [law, Measure.map_apply (measurable_Phi c) hmeas, hpre, ← Measure.map_apply (measurable_T n)
    (Set.Countable.measurableSet (Set.to_countable A)),
    ← Measure.tsum_indicator_apply_singleton _ _ (Set.Countable.measurableSet (Set.to_countable A))]
  have hP := Pgeo_nonneg hθ.out.1 hθ.out.2.le
  rw [lawInf, ENNReal.ofReal_tsum_of_nonneg (term_nonneg g _ hP n x)
    (summable_term g _ hP (BetAE.mass_range_le hθ.out.1 hθ.out.2) n x)]
  refine tsum_congr (fun w => ?_)
  simp only [Set.indicator, hA, Set.mem_ofPred_eq, BetKinf.term]
  rw [Measure.map_apply (measurable_T n) (measurableSet_singleton w), M_T_singleton]
  split_ifs <;> simp

open Classical in
/-- The 3-adic inverse of g (junk 0 when 3 ∣ g). -/
noncomputable def inv3 (g : ℕ) : ℤ_[3] :=
  if h : IsUnit (g : ℤ_[3]) then ((h.unit⁻¹ : ℤ_[3]ˣ) : ℤ_[3]) else 0

theorem toZModPow_inv3 {g : ℕ} (hg : Nat.Coprime 3 g) (n : ℕ) :
    PadicInt.toZModPow n (inv3 g) = ((g : ZMod (3 ^ n)))⁻¹ := by
  have hu : IsUnit (g : ℤ_[3]) := PadicInt.isUnit_iff.mpr (PadicInt.norm_natCast_eq_one_iff.mpr hg)
  have hmul : (g : ℤ_[3]) * inv3 g = 1 := by
    rw [inv3, dif_pos hu]
    exact hu.mul_val_inv
  symm
  apply ZMod.inv_eq_of_mul_eq_one
  have := congrArg (PadicInt.toZModPow (p := 3) n) hmul
  rw [map_mul, map_natCast, map_one] at this
  exact this

/-- **The law of Y_g as a measure on ℤ₃**: its level-n cylinder masses are the residue laws `lawInf`. -/
theorem law_inv3_cyl {g : ℕ} (hg : Nat.Coprime 3 g) (n x : ℕ) :
    law θ (inv3 g) {y | PadicInt.toZModPow n y = (x : ZMod (3 ^ n))} = ENNReal.ofReal (lawInf g (Pgeo θ) n x) :=
  law_cyl θ (inv3 g) n x (toZModPow_inv3 hg n)

end BetLawMeas
