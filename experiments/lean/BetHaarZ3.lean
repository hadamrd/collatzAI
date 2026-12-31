import Mathlib
import BetArInf

/-!
# Theorem A_r at θ = 251/500, Haar-a.e. on ℤ₃ (cosets g ≡ 5, 14, 23 mod 27)

`haar3` is normalized additive Haar measure on ℤ₃ (`Measure.addHaarMeasure ⊤`, a probability measure), with Borel
σ-algebra. For x ∈ ℤ₃ put Q_n(x) := `QgInf (toZModPow n x).val (Pgeo (251/500)) n` (the level-n collision energy of
the Syracuse-type law with parameter g = x; it only depends on x mod 3^n, `BetAE.QgInf_mod`).

* `cyl_eq_ball`, `measurableSet_cyl`, `haar3_cyl` : the residue class {x ≡ r mod 3^n} is a closed ball of Haar mass 3^{−n}.
* `Qx_mono` : n ↦ Q_n(x) is monotone when x ≡ 2 mod 3.
* `haar_ae_502_Z3` : for haar3-a.e. x ∈ ℤ₃, if x ≡ g₀ mod 27 with g₀ ∈ {5, 14, 23}, then n ↦ Q_n(x) is bounded above.
* `haar_ae_502_mod9` : the same for the whole coset x ≡ 5 mod 9.

Input: `BetArInf.ae_502` (finite Markov bound from Theorem A_r's certificate). Not formalized: sup Q_n < ∞ ⇒ L² density.
The construction of `haar3` and the cylinder-mass argument are the standard ones (El Jaouhari's repo has the same
construction in `HaarReference.lean`; this file is written independently and does not import it).
-/

open MeasureTheory Set
open scoped ENNReal

namespace BetHaarZ3

open BetKinf BetA10

noncomputable local instance : MeasurableSpace ℤ_[3] := borel ℤ_[3]
local instance : BorelSpace ℤ_[3] := ⟨rfl⟩

/-- Normalized additive Haar measure on ℤ₃. -/
noncomputable def haar3 : Measure ℤ_[3] := Measure.addHaarMeasure (⊤ : TopologicalSpace.PositiveCompacts ℤ_[3])

instance : IsProbabilityMeasure haar3 := by
  constructor
  change Measure.addHaarMeasure (⊤ : TopologicalSpace.PositiveCompacts ℤ_[3]) univ = 1
  simpa only [TopologicalSpace.PositiveCompacts.coe_top] using
    (Measure.addHaarMeasure_self (K₀ := (⊤ : TopologicalSpace.PositiveCompacts ℤ_[3])))

instance : haar3.IsAddLeftInvariant := by unfold haar3; infer_instance

/-- Residue class mod 3^n. -/
def cyl (n : ℕ) (r : ZMod (3 ^ n)) : Set ℤ_[3] := {x | PadicInt.toZModPow n x = r}

theorem cyl_eq_ball (n : ℕ) (r : ZMod (3 ^ n)) :
    cyl n r = {x | ‖x - (r.val : ℤ_[3])‖ ≤ (3 : ℝ) ^ (-(n : ℤ))} := by
  ext x
  simp only [cyl, mem_setOf_eq]
  have h := PadicInt.norm_le_pow_iff_mem_span_pow (p := 3) (x - (r.val : ℤ_[3])) n
  push_cast at h
  have hk : RingHom.ker (PadicInt.toZModPow (p := 3) n) = Ideal.span {(3 : ℤ_[3]) ^ n} := by
    rw [PadicInt.ker_toZModPow]; norm_num
  rw [h, ← hk, RingHom.mem_ker, map_sub, map_natCast, ZMod.natCast_zmod_val, sub_eq_zero]

theorem measurableSet_cyl (n : ℕ) (r : ZMod (3 ^ n)) : MeasurableSet (cyl n r) := by
  rw [cyl_eq_ball]
  exact (isClosed_le (continuous_norm.comp (continuous_id.sub continuous_const)) continuous_const).measurableSet

theorem haar3_cyl_eq (n : ℕ) (r : ZMod (3 ^ n)) : haar3 (cyl n r) = haar3 (cyl n 0) := by
  have hpre : (fun x : ℤ_[3] => (r.val : ℤ_[3]) + x) ⁻¹' cyl n r = cyl n 0 := by
    ext x; simp [cyl, map_add, map_natCast]
  have h := measure_preimage_add haar3 (r.val : ℤ_[3]) (cyl n r)
  rw [hpre] at h
  exact h.symm

theorem haar3_cyl (n : ℕ) (r : ZMod (3 ^ n)) : haar3 (cyl n r) = ((3 : ℝ≥0∞) ^ n)⁻¹ := by
  classical
  have hsum : (∑ s : ZMod (3 ^ n), haar3 (cyl n s)) = 1 := by
    have h := sum_measure_preimage_singleton (μ := haar3) (Finset.univ : Finset (ZMod (3 ^ n)))
      (f := fun x : ℤ_[3] => PadicInt.toZModPow n x) (fun s _ => measurableSet_cyl n s)
    simp only [Finset.coe_univ, preimage_univ, measure_univ] at h
    exact h
  rw [Finset.sum_congr rfl (fun s _ => haar3_cyl_eq n s), Finset.sum_const, Finset.card_univ, ZMod.card,
    nsmul_eq_mul] at hsum
  rw [haar3_cyl_eq n r]
  have h3 : ((3 ^ n : ℕ) : ℝ≥0∞) = (3 : ℝ≥0∞) ^ n := by push_cast; rfl
  rw [h3] at hsum
  exact ENNReal.eq_inv_of_mul_eq_one_left (by rw [mul_comm]; exact hsum)

/-- A set cut out by the residue mod 3^n has mass (#residues)/3^n. -/
theorem haar3_preimage (n : ℕ) (S : Finset (ZMod (3 ^ n))) :
    haar3 ((fun x : ℤ_[3] => PadicInt.toZModPow n x) ⁻¹' (S : Set (ZMod (3 ^ n)))) =
      S.card * ((3 : ℝ≥0∞) ^ n)⁻¹ := by
  rw [← sum_measure_preimage_singleton S (fun s _ => measurableSet_cyl n s)]
  have : ∀ s ∈ S, haar3 ((fun x : ℤ_[3] => PadicInt.toZModPow n x) ⁻¹' {s}) = ((3 : ℝ≥0∞) ^ n)⁻¹ :=
    fun s _ => haar3_cyl n s
  rw [Finset.sum_congr rfl this, Finset.sum_const, nsmul_eq_mul]

/-- Q_n(x). -/
noncomputable def Qx (n : ℕ) (x : ℤ_[3]) : ℝ := QgInf (PadicInt.toZModPow n x).val (Pgeo (251 / 500)) n

theorem res_val_mod {m n : ℕ} (hmn : m ≤ n) (x : ℤ_[3]) :
    (PadicInt.toZModPow n x).val % 3 ^ m = (PadicInt.toZModPow m x).val := by
  have h := congrArg (fun f : ℤ_[3] →+* ZMod (3 ^ m) => f x) (PadicInt.zmod_cast_comp_toZModPow m n hmn)
  simp only [RingHom.comp_apply, ZMod.castHom_apply] at h
  rw [← h, ZMod.cast_eq_val, ZMod.val_natCast]

theorem coprime_of_mod {g : ℕ} (h : g % 3 = 2) : Nat.Coprime 3 g := by
  rw [Nat.Prime.coprime_iff_not_dvd Nat.prime_three]; omega

theorem res_mod3 {x : ℤ_[3]} (hx : (PadicInt.toZModPow 1 x).val = 2) (n : ℕ) (hn : 1 ≤ n) :
    (PadicInt.toZModPow n x).val % 3 = 2 := by
  have := res_val_mod hn x
  simpa [hx] using this

theorem Qx_succ {x : ℤ_[3]} (hx : (PadicInt.toZModPow 1 x).val = 2) (n : ℕ) : Qx n x ≤ Qx (n + 1) x := by
  unfold Qx
  have hc := coprime_of_mod (res_mod3 hx (n + 1) (by omega))
  calc QgInf (PadicInt.toZModPow n x).val (Pgeo (251 / 500)) n
      = QgInf ((PadicInt.toZModPow (n + 1) x).val % 3 ^ n) (Pgeo (251 / 500)) n := by
        rw [res_val_mod (Nat.le_succ n)]
    _ = QgInf (PadicInt.toZModPow (n + 1) x).val (Pgeo (251 / 500)) n := BetAE.QgInf_mod _ _ _
    _ ≤ QgInf (PadicInt.toZModPow (n + 1) x).val (Pgeo (251 / 500)) (n + 1) :=
        BetAE.QgInf_mono hc (by norm_num) (by norm_num) (Nat.le_succ n)

theorem haar_ae_502_Z3 (g₀ : ℕ) (hg : g₀ = 5 ∨ g₀ = 14 ∨ g₀ = 23) :
    ∀ᵐ x ∂haar3, (PadicInt.toZModPow 3 x).val = g₀ → BddAbove (range (fun n => Qx n x)) := by
  classical
  have hg27 : g₀ < 27 := by rcases hg with rfl | rfl | rfl <;> norm_num
  have hg3 : g₀ % 3 = 2 := by rcases hg with rfl | rfl | rfl <;> norm_num
  set C : ℝ := 3 ^ 6 / BetArCert.δ
  have hC0 : 0 ≤ C := by have := BetArCert.δ_pos; positivity
  -- bad set at threshold T and level N + 3
  set B : ℝ → ℕ → Set ℤ_[3] := fun T N => {x | (PadicInt.toZModPow 3 x).val = g₀ ∧ T < Qx (N + 3) x}
  have hx1 : ∀ x : ℤ_[3], (PadicInt.toZModPow 3 x).val = g₀ → (PadicInt.toZModPow 1 x).val = 2 := by
    intro x hx
    have := res_val_mod (show 1 ≤ 3 by norm_num) x
    rw [hx] at this; rw [← this]; omega
  have hmono : ∀ T, Monotone (B T) := by
    intro T
    apply monotone_nat_of_le_succ
    intro N x hx
    exact ⟨hx.1, lt_of_lt_of_le hx.2 (Qx_succ (hx1 x hx.1) (N + 3))⟩
  have hBN : ∀ T : ℝ, 0 < T → ∀ N, haar3 (B T N) ≤ ENNReal.ofReal (C / T) := by
    intro T hT N
    set S : Finset (ZMod (3 ^ (N + 3))) := Finset.univ.filter
      (fun r => r.val % 27 = g₀ ∧ T < QgInf r.val (Pgeo (251 / 500)) (N + 3))
    have hBS : B T N = (fun x : ℤ_[3] => PadicInt.toZModPow (N + 3) x) ⁻¹' (S : Set _) := by
      ext x
      simp only [B, S, Qx, mem_setOf_eq, mem_preimage, Finset.coe_filter, Finset.mem_univ, true_and]
      rw [← res_val_mod (show 3 ≤ N + 3 by omega) x]; norm_num
    rw [hBS, haar3_preimage]
    -- count S via the residues r ↦ r.val ∈ C (N+3) g₀
    have hcard : (S.card : ℝ) ≤ C * 3 ^ N / T := by
      have hsub : S.card ≤ ((BetArInf.C (N + 3) g₀).filter
          (fun g => ∃ n ∈ Finset.Icc 3 (N + 3), T < QgInf g (Pgeo (251 / 500)) n)).card := by
        apply Finset.card_le_card_of_injOn (fun r => r.val)
        · intro r hr
          simp only [S, Finset.coe_filter, Finset.mem_univ, true_and, mem_setOf_eq] at hr
          simp only [BetArInf.C, Finset.coe_filter, Finset.mem_filter, Finset.mem_range, mem_setOf_eq]
          refine ⟨⟨ZMod.val_lt r, hr.1⟩, N + 3, Finset.mem_Icc.mpr ⟨by omega, le_rfl⟩, hr.2⟩
        · intro r _ s _ h
          exact ZMod.val_injective _ h
      have hae := BetArInf.ae_502 g₀ hg (N + 3) (by omega) T hT
      simp only [Nat.add_sub_cancel] at hae
      calc (S.card : ℝ) ≤ _ := by exact_mod_cast hsub
        _ ≤ _ := hae
    have h3 : ((3 : ℝ≥0∞) ^ (N + 3))⁻¹ = ENNReal.ofReal (((3 : ℝ) ^ (N + 3))⁻¹) := by
      rw [ENNReal.ofReal_inv_of_pos (by positivity), ENNReal.ofReal_pow (by norm_num)]; simp
    have hc : ((S.card : ℕ) : ℝ≥0∞) = ENNReal.ofReal (S.card : ℝ) := (ENNReal.ofReal_natCast _).symm
    rw [h3, hc, ← ENNReal.ofReal_mul (Nat.cast_nonneg _)]
    apply ENNReal.ofReal_le_ofReal
    have h3p : (0 : ℝ) < 3 ^ N := by positivity
    calc (S.card : ℝ) * ((3 : ℝ) ^ (N + 3))⁻¹ ≤ C * 3 ^ N / T * ((3 : ℝ) ^ (N + 3))⁻¹ :=
          mul_le_mul_of_nonneg_right hcard (by positivity)
      _ = C / T / 27 := by rw [pow_add]; field_simp; norm_num
      _ ≤ C / T := by have : 0 ≤ C / T := by positivity
                      linarith
  have hU : ∀ T : ℝ, 0 < T → haar3 (⋃ N, B T N) ≤ ENNReal.ofReal (C / T) := by
    intro T hT
    rw [(hmono T).measure_iUnion]
    exact iSup_le (hBN T hT)
  -- the exceptional set
  have hsub : {x : ℤ_[3] | ¬ ((PadicInt.toZModPow 3 x).val = g₀ → BddAbove (range (fun n => Qx n x)))} ⊆
      ⋂ j : ℕ, ⋃ N, B ((j : ℝ) + 1) N := by
    intro x hx
    simp only [mem_setOf_eq, Classical.not_imp] at hx
    obtain ⟨hx0, hnb⟩ := hx
    simp only [mem_iInter, mem_iUnion]
    intro j
    by_contra hcon
    push_neg at hcon
    apply hnb
    refine ⟨(j : ℝ) + 1, ?_⟩
    rintro _ ⟨n, rfl⟩
    have hm : Monotone (fun n => Qx n x) := monotone_nat_of_le_succ (Qx_succ (hx1 x hx0))
    calc Qx n x ≤ Qx (n + 3) x := hm (by omega)
      _ ≤ (j : ℝ) + 1 := by
        have := hcon n
        simp only [B, mem_setOf_eq, not_and, not_lt] at this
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

/-- The whole coset g ≡ 5 (mod 9): for Haar-a.e. x ∈ ℤ₃ with x ≡ 5 mod 9, sup_n Q_n(x) < ∞ (θ = 251/500). -/
theorem haar_ae_502_mod9 :
    ∀ᵐ x ∂haar3, (PadicInt.toZModPow 2 x).val = 5 → BddAbove (range (fun n => Qx n x)) := by
  filter_upwards [haar_ae_502_Z3 5 (Or.inl rfl), haar_ae_502_Z3 14 (Or.inr (Or.inl rfl)),
    haar_ae_502_Z3 23 (Or.inr (Or.inr rfl))] with x h5 h14 h23 hx
  have h := res_val_mod (show 2 ≤ 3 by norm_num) x
  rw [hx] at h
  have hlt := ZMod.val_lt (PadicInt.toZModPow 3 x)
  norm_num at hlt
  have : (PadicInt.toZModPow 3 x).val = 5 ∨ (PadicInt.toZModPow 3 x).val = 14 ∨
      (PadicInt.toZModPow 3 x).val = 23 := by norm_num at h; omega
  rcases this with h' | h' | h'
  · exact h5 h'
  · exact h14 h'
  · exact h23 h'

end BetHaarZ3
