import BetA10
import Mathlib.Topology.Algebra.InfiniteSum.Real
import Mathlib.Order.Filter.AtTopBot.Finset
import Mathlib.Analysis.SpecificLimits.Basic

/-!
# Theorem A at θ = 3/5 for the infinite geometric letter law (gap (b): K → ∞)

The law of `Y_g mod 3^n` with infinitely many letters is the (unconditional) series over all words
`w : Fin n → ℕ`:
  `lawInf g P n x = ∑' w, (∏ i, P (w i)) · [serg g n w = x]`.
The truncated law `syrg g K P n x` (letters `< K`) is the partial sum over the box `[0,K)^n`
(`syrg_eq_box`), and the boxes exhaust all finite word sets, so `syrg → lawInf` as `K → ∞`
(`tendsto_syrg`). Hence `Qgm → QgInf` and `avgQ → avgQinf`, and the K-uniform bound of
`BetA10.thmA_three_fifths` passes to the limit:

* `thmA_three_fifths_inf` : `avgQinf (Pgeo (3/5)) n ≤ 310` for all `n ≥ 1`.
* `lawInf_mass` : at θ = 3/5 the infinite law is a probability law: `∑_{x<3^n} lawInf = 1`.
-/

open Finset Filter Topology

namespace BetKinf

open BetDefs BetWords BetA10

/-- Weight of a word. -/
noncomputable def wtN (P : ℕ → ℝ) {n : ℕ} (w : Fin n → ℕ) : ℝ := ∏ i, P (w i)

/-- One term of the law series. -/
noncomputable def term (g : ℕ) (P : ℕ → ℝ) (n x : ℕ) (w : Fin n → ℕ) : ℝ :=
  wtN P w * (if serg g n (wext w) = (x : ZMod (3 ^ n)) then 1 else 0)

/-- Law of `Y_g mod 3^n` for infinitely many letters (all words in `ℕ^n`). -/
noncomputable def lawInf (g : ℕ) (P : ℕ → ℝ) (n x : ℕ) : ℝ := ∑' w : Fin n → ℕ, term g P n x w

/-- Collision energy of the infinite-letter law. -/
noncomputable def QgInf (g : ℕ) (P : ℕ → ℝ) (n : ℕ) : ℝ :=
  3 ^ n * ∑ x ∈ range (3 ^ n), (lawInf g P n x) ^ 2

/-- Its average over the residues `g ≡ 2 (mod 3)` mod `3^n`. -/
noncomputable def avgQinf (P : ℕ → ℝ) (n : ℕ) : ℝ :=
  (∑ g ∈ (range (3 ^ n)).filter (fun g => g % 3 = 2), QgInf g P n) / 3 ^ (n - 1)

/-- The box `[0,K)^n` of words. -/
def box (n K : ℕ) : Finset (Fin n → ℕ) := Fintype.piFinset (fun _ : Fin n => range K)

theorem lawKg_eq_box (g : ℕ) (P : ℕ → ℝ) (K n x : ℕ) :
    lawKg g P K n x = ∑ w ∈ box n K, term g P n x w := by
  unfold lawKg box
  refine Finset.sum_bij (fun w _ => fun i => (w i : ℕ)) ?_ ?_ ?_ ?_
  · intro w _
    simp only [Fintype.mem_piFinset, Finset.mem_range]
    exact fun i => (w i).isLt
  · intro w1 _ w2 _ h
    funext i
    exact Fin.ext (congrFun h i)
  · intro w hw
    have hw' := Fintype.mem_piFinset.mp hw
    refine ⟨fun i => ⟨w i, Finset.mem_range.mp (hw' i)⟩, Finset.mem_univ _, rfl⟩
  · intro w _
    rfl

theorem syrg_eq_box {g : ℕ} (hg : Nat.Coprime 3 g) (P : ℕ → ℝ) (K n x : ℕ) (hx : x < 3 ^ n) :
    syrg g K P n x = ∑ w ∈ box n K, term g P n x w := by
  rw [syrg_eq_lawKg hg P K n x hx, lawKg_eq_box]

theorem box_wt (P : ℕ → ℝ) (n K : ℕ) : ∑ w ∈ box n K, wtN P w = (∑ a ∈ range K, P a) ^ n := by
  unfold box wtN
  rw [← Finset.prod_univ_sum (fun _ : Fin n => range K) (fun _ a => P a)]
  simp [Finset.prod_const]

theorem term_nonneg (g : ℕ) (P : ℕ → ℝ) (hP : ∀ a, 0 ≤ P a) (n x : ℕ) (w : Fin n → ℕ) :
    0 ≤ term g P n x w := by
  unfold term wtN
  exact mul_nonneg (Finset.prod_nonneg (fun i _ => hP _)) (by split_ifs <;> norm_num)

theorem term_le (g : ℕ) (P : ℕ → ℝ) (hP : ∀ a, 0 ≤ P a) (n x : ℕ) (w : Fin n → ℕ) :
    term g P n x w ≤ wtN P w := by
  unfold term
  have h0 : 0 ≤ wtN P w := Finset.prod_nonneg (fun i _ => hP _)
  split_ifs <;> simp [h0]

theorem box_mono (n : ℕ) : Monotone (box n) := by
  intro K K' h
  exact Fintype.piFinset_subset _ _ (fun _ => Finset.range_mono h)

theorem mem_box (n : ℕ) (w : Fin n → ℕ) : w ∈ box n (Finset.univ.sup w + 1) := by
  unfold box
  simp only [Fintype.mem_piFinset, Finset.mem_range]
  intro i
  have := Finset.le_sup (f := w) (Finset.mem_univ i)
  omega

theorem summable_term (g : ℕ) (P : ℕ → ℝ) (hP : ∀ a, 0 ≤ P a)
    (hm : ∀ K, ∑ a ∈ range K, P a ≤ 1) (n x : ℕ) : Summable (term g P n x) := by
  refine summable_of_sum_le (c := 1) (fun w => term_nonneg g P hP n x w) (fun u => ?_)
  set K := u.sup (fun w => Finset.univ.sup w) + 1
  have hsub : u ⊆ box n K := by
    intro w hw
    have h1 : Finset.univ.sup w ≤ u.sup (fun w => Finset.univ.sup w) :=
      Finset.le_sup (f := fun w => Finset.univ.sup w) hw
    exact box_mono n (by omega) (mem_box n w)
  have hm0 : 0 ≤ ∑ a ∈ range K, P a := Finset.sum_nonneg (fun a _ => hP a)
  calc ∑ w ∈ u, term g P n x w ≤ ∑ w ∈ box n K, term g P n x w :=
        Finset.sum_le_sum_of_subset_of_nonneg hsub (fun w _ _ => term_nonneg g P hP n x w)
    _ ≤ ∑ w ∈ box n K, wtN P w := Finset.sum_le_sum (fun w _ => term_le g P hP n x w)
    _ = (∑ a ∈ range K, P a) ^ n := box_wt P n K
    _ ≤ 1 := pow_le_one₀ hm0 (hm K)

/-- **Truncations converge to the infinite-letter law.** -/
theorem tendsto_syrg {g : ℕ} (hg : Nat.Coprime 3 g) (P : ℕ → ℝ) (hP : ∀ a, 0 ≤ P a)
    (hm : ∀ K, ∑ a ∈ range K, P a ≤ 1) (n x : ℕ) (hx : x < 3 ^ n) :
    Tendsto (fun K => syrg g K P n x) atTop (𝓝 (lawInf g P n x)) := by
  have hb : Tendsto (box n) atTop atTop :=
    tendsto_atTop_finset_of_monotone (box_mono n) (fun w => ⟨_, mem_box n w⟩)
  have hs : Tendsto (fun s : Finset (Fin n → ℕ) => ∑ w ∈ s, term g P n x w) atTop
      (𝓝 (lawInf g P n x)) := (summable_term g P hP hm n x).hasSum
  exact (hs.comp hb).congr (fun K => (syrg_eq_box hg P K n x hx).symm)

theorem coprime_of_mod {g : ℕ} (h : g % 3 = 2) : Nat.Coprime 3 g :=
  (Nat.Prime.coprime_iff_not_dvd Nat.prime_three).mpr (by omega)

theorem tendsto_Qgm {g : ℕ} (hg : Nat.Coprime 3 g) (P : ℕ → ℝ) (hP : ∀ a, 0 ≤ P a)
    (hm : ∀ K, ∑ a ∈ range K, P a ≤ 1) (n : ℕ) :
    Tendsto (fun K => Qgm g K P n) atTop (𝓝 (QgInf g P n)) := by
  unfold Qgm QgInf
  exact (tendsto_finsetSum _ (fun x hx =>
    (tendsto_syrg hg P hP hm n x (Finset.mem_range.mp hx)).pow 2)).const_mul _

theorem tendsto_avgQ (P : ℕ → ℝ) (hP : ∀ a, 0 ≤ P a) (hm : ∀ K, ∑ a ∈ range K, P a ≤ 1) (n : ℕ) :
    Tendsto (fun K => BetThmAg.avgQ P K n) atTop (𝓝 (avgQinf P n)) := by
  unfold BetThmAg.avgQ avgQinf
  refine (tendsto_finsetSum _ (fun g hg => ?_)).div_const _
  exact tendsto_Qgm (coprime_of_mod (Finset.mem_filter.mp hg).2) P hP hm n

theorem mass_range (K : ℕ) : ∑ a ∈ range K, Pgeo (3 / 5) a ≤ 1 := by
  rw [← Fin.sum_univ_eq_sum_range (fun a => Pgeo (3 / 5) a) K]
  exact mass_le (by norm_num) (by norm_num) K

/-- **Theorem A at θ = 3/5 for the infinite geometric law**: the average of `Q_n(g)` over
  `g ≡ 2 (mod 3)` mod `3^n` is at most 310 for every `n ≥ 1`. -/
theorem thmA_three_fifths_inf (n : ℕ) (hn : 1 ≤ n) : avgQinf (Pgeo (3 / 5)) n ≤ 310 :=
  le_of_tendsto' (tendsto_avgQ (Pgeo (3 / 5)) (Pgeo_nonneg (by norm_num) (by norm_num)) mass_range n)
    (fun K => thmA_three_fifths K n hn)

/-- Partial masses of the geometric law tend to 1. -/
theorem tendsto_mass {θ : ℝ} (h0 : 0 ≤ θ) (h1 : θ < 1) :
    Tendsto (fun K => ∑ a ∈ range K, Pgeo θ a) atTop (𝓝 1) := by
  rw [← Filter.tendsto_add_atTop_iff_nat 1]
  have e : ∀ K, ∑ a ∈ range (K + 1), Pgeo θ a = 1 - θ ^ K := by
    intro K
    rw [Finset.sum_range_succ', Pgeo_zero, add_zero]
    simp only [Pgeo_succ]
    rw [← Finset.mul_sum, mul_comm, geom_sum_mul_neg]
  simp only [e]
  have := (tendsto_pow_atTop_nhds_zero_of_lt_one h0 h1).const_sub (1 : ℝ)
  simpa using this

/-- **Non-vacuity**: at θ = 3/5 the infinite-letter law is a probability law mod `3^n`. -/
theorem lawInf_mass {g : ℕ} (hg : Nat.Coprime 3 g) (n : ℕ) :
    ∑ x ∈ range (3 ^ n), lawInf g (Pgeo (3 / 5)) n x = 1 := by
  have hP := Pgeo_nonneg (θ := 3 / 5) (by norm_num) (by norm_num)
  have hlim : Tendsto (fun K => ∑ x ∈ range (3 ^ n), syrg g K (Pgeo (3 / 5)) n x) atTop
      (𝓝 (∑ x ∈ range (3 ^ n), lawInf g (Pgeo (3 / 5)) n x)) :=
    tendsto_finsetSum _ (fun x hx => tendsto_syrg hg _ hP mass_range n x (Finset.mem_range.mp hx))
  have hlim2 : Tendsto (fun K => ∑ x ∈ range (3 ^ n), syrg g K (Pgeo (3 / 5)) n x) atTop (𝓝 1) := by
    simp only [syrg_mass g _ (Pgeo (3 / 5)) hg n]
    have := (tendsto_mass (θ := 3 / 5) (by norm_num) (by norm_num)).pow n
    simpa using this
  exact tendsto_nhds_unique hlim hlim2

end BetKinf
