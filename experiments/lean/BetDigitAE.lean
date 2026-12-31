import Mathlib

/-!
# Haar packaging on the digit space (generic part)

Haar measure on ℤ₃ is modelled by the uniform product measure `μ3` on digit sequences ω : ℕ → Fin 3
(ω i is the i-th ternary digit). The standard identification of ℤ₃ with its digit space is not formalized here.

* `cyl_measure` : the cylinder {ω | ω i = v i for i < k} has mass 3^{−k}.
* `prefix_measure` : a set cut out by the first k digits has mass (#prefixes)/3^k.
* `ae_bddAbove_of_markov` : let F N ω be real, depend only on the first k N digits of ω, and be nondecreasing in N.
  Suppose that for every N and every T > 0 at most C·3^{k N}/T prefixes of length k N have T < F N. Then for μ3-a.e. ω
  the sequence N ↦ F N ω is bounded above.
-/

open MeasureTheory Set
open scoped ENNReal

namespace BetDigitAE

/-- Uniform probability on one digit. -/
noncomputable def u3 : Measure (Fin 3) := (3 : ℝ≥0∞)⁻¹ • Measure.count

instance : IsProbabilityMeasure u3 := by
  constructor
  rw [u3, Measure.smul_apply, Measure.count_univ]
  simp
  exact ENNReal.inv_mul_cancel (by norm_num) (by norm_num)

theorem u3_singleton (a : Fin 3) : u3 {a} = (3 : ℝ≥0∞)⁻¹ := by
  simp [u3]

/-- Uniform digit measure (Haar on ℤ₃ in digit coordinates). -/
noncomputable def μ3 : Measure (ℕ → Fin 3) := Measure.infinitePi (fun _ => u3)

instance : IsProbabilityMeasure μ3 := by unfold μ3; infer_instance

/-- Extend a prefix by zeros. -/
def ext {k : ℕ} (v : Fin k → Fin 3) : ℕ → Fin 3 := fun i => if h : i < k then v ⟨i, h⟩ else 0

/-- The prefix of length k. -/
def pre (k : ℕ) (ω : ℕ → Fin 3) : Fin k → Fin 3 := fun i => ω i

/-- Cylinder of a prefix. -/
def cyl {k : ℕ} (v : Fin k → Fin 3) : Set (ℕ → Fin 3) := {ω | pre k ω = v}

theorem cyl_eq_pi {k : ℕ} (v : Fin k → Fin 3) :
    cyl v = (↑(Finset.range k) : Set ℕ).pi (fun i => {ext v i}) := by
  ext ω
  simp only [cyl, mem_setOf_eq, Set.mem_pi, Finset.coe_range, Set.mem_Iio, Set.mem_singleton_iff]
  constructor
  · intro h i hi
    have := congrFun h ⟨i, hi⟩
    simp only [pre] at this
    simp [ext, hi, this]
  · intro h
    funext i
    have := h i i.2
    simp only [pre]
    rw [this]; simp [ext, i.2]

theorem cyl_measurable {k : ℕ} (v : Fin k → Fin 3) : MeasurableSet (cyl v) := by
  rw [cyl_eq_pi]
  exact MeasurableSet.pi (Finset.countable_toSet _) (fun _ _ => measurableSet_singleton _)

theorem cyl_measure {k : ℕ} (v : Fin k → Fin 3) : μ3 (cyl v) = ((3 : ℝ≥0∞)⁻¹) ^ k := by
  rw [cyl_eq_pi, μ3, Measure.infinitePi_pi _ (fun _ _ => measurableSet_singleton _)]
  simp [u3_singleton]

theorem prefix_set_eq (k : ℕ) (S : Finset (Fin k → Fin 3)) :
    {ω : ℕ → Fin 3 | pre k ω ∈ S} = ⋃ v ∈ S, cyl v := by
  ext ω; simp [cyl]

theorem prefix_measure (k : ℕ) (S : Finset (Fin k → Fin 3)) :
    μ3 {ω | pre k ω ∈ S} = S.card * ((3 : ℝ≥0∞)⁻¹) ^ k := by
  rw [prefix_set_eq, measure_biUnion_finset]
  · simp [cyl_measure]
  · intro v _ w _ hvw
    exact Set.disjoint_left.mpr (fun ω h1 h2 => hvw (h1.symm.trans h2))
  · exact fun v _ => cyl_measurable v

theorem pre_ext {k : ℕ} (v : Fin k → Fin 3) : pre k (ext v) = v := by
  funext i; simp [pre, ext, i.2]

/-- The generic a.e. lemma (Markov + monotone union + intersection over T ∈ ℕ). -/
theorem ae_bddAbove_of_markov (F : ℕ → (ℕ → Fin 3) → ℝ) (k : ℕ → ℕ)
    (hdep : ∀ N ω, F N ω = F N (ext (pre (k N) ω)))
    (hmono : ∀ N ω, F N ω ≤ F (N + 1) ω) (C : ℝ) (hC0 : 0 ≤ C)
    (hC : ∀ N (T : ℝ), 0 < T →
      (((Finset.univ : Finset (Fin (k N) → Fin 3)).filter (fun v => T < F N (ext v))).card : ℝ)
        ≤ C * 3 ^ (k N) / T) :
    ∀ᵐ ω ∂μ3, BddAbove (Set.range (fun N => F N ω)) := by
  -- bad set at threshold T, level N
  set B : ℝ → ℕ → Set (ℕ → Fin 3) := fun T N => {ω | T < F N ω}
  have hB_meas : ∀ T N, μ3 (B T N) ≤ ENNReal.ofReal (C / T) ∨ T ≤ 0 := by
    intro T N
    by_cases hT : 0 < T
    · left
      set S := (Finset.univ : Finset (Fin (k N) → Fin 3)).filter (fun v => T < F N (ext v))
      have hBS : B T N = {ω | pre (k N) ω ∈ S} := by
        ext ω
        change T < F N ω ↔ pre (k N) ω ∈ S
        rw [hdep N ω]
        simp [S]
      rw [hBS, prefix_measure]
      have h3 : ((3 : ℝ≥0∞)⁻¹) ^ (k N) = ENNReal.ofReal ((3 : ℝ) ^ (k N))⁻¹ := by
        rw [ENNReal.ofReal_inv_of_pos (by positivity), ENNReal.ofReal_pow (by norm_num)]
        simp [ENNReal.inv_pow]
      have hc : ((S.card : ℕ) : ℝ≥0∞) = ENNReal.ofReal (S.card : ℝ) := (ENNReal.ofReal_natCast _).symm
      have hnn : (0 : ℝ) ≤ (S.card : ℝ) := Nat.cast_nonneg _
      rw [h3, hc, ← ENNReal.ofReal_mul hnn]
      apply ENNReal.ofReal_le_ofReal
      have := hC N T hT
      have h3p : (0 : ℝ) < 3 ^ (k N) := by positivity
      calc (S.card : ℝ) * ((3 : ℝ) ^ (k N))⁻¹ ≤ C * 3 ^ (k N) / T * ((3 : ℝ) ^ (k N))⁻¹ :=
            mul_le_mul_of_nonneg_right this (by positivity)
        _ = C / T := by field_simp
    · right; linarith
  have hmonoB : ∀ T, Monotone (B T) := by
    intro T
    apply monotone_nat_of_le_succ
    intro N ω hω
    exact lt_of_lt_of_le hω (hmono N ω)
  -- the union over N has mass ≤ C/T
  have hU : ∀ T : ℝ, 0 < T → μ3 (⋃ N, B T N) ≤ ENNReal.ofReal (C / T) := by
    intro T hT
    rw [(hmonoB T).measure_iUnion]
    exact iSup_le (fun N => (hB_meas T N).resolve_right (by linarith))
  -- the non-bounded set is inside ⋂_{T ∈ ℕ} ⋃_N B T N
  have hsub : {ω | ¬ BddAbove (Set.range (fun N => F N ω))} ⊆ ⋂ j : ℕ, ⋃ N, B ((j : ℝ) + 1) N := by
    intro ω hω
    simp only [Set.mem_setOf_eq, not_bddAbove_iff, Set.mem_range, exists_exists_eq_and] at hω
    simp only [Set.mem_iInter, Set.mem_iUnion]
    intro j
    obtain ⟨N, hN⟩ := hω ((j : ℝ) + 1)
    exact ⟨N, hN⟩
  have hnull : μ3 (⋂ j : ℕ, ⋃ N, B ((j : ℝ) + 1) N) = 0 := by
    apply le_antisymm _ bot_le
    apply ENNReal.le_of_forall_pos_le_add
    intro ε hε _
    obtain ⟨j, hj⟩ := exists_nat_gt (C / ε)
    calc μ3 (⋂ j : ℕ, ⋃ N, B ((j : ℝ) + 1) N) ≤ μ3 (⋃ N, B ((j : ℝ) + 1) N) := measure_mono (Set.iInter_subset _ j)
      _ ≤ ENNReal.ofReal (C / ((j : ℝ) + 1)) := hU _ (by positivity)
      _ ≤ 0 + ε := by
        rw [zero_add]
        have hε' : (0 : ℝ) < ε := by exact_mod_cast hε
        have : C / ((j : ℝ) + 1) ≤ ε := by
          rw [div_le_iff₀ (by positivity)]
          have := (div_lt_iff₀ hε').mp hj
          nlinarith
        calc ENNReal.ofReal (C / ((j : ℝ) + 1)) ≤ ENNReal.ofReal ε := ENNReal.ofReal_le_ofReal this
          _ = ε := ENNReal.ofReal_coe_nnreal
  rw [ae_iff]
  exact measure_mono_null hsub hnull

end BetDigitAE
