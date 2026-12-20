import BetA10b
import BetAE

/-!
# θ = 101/200: infinite-letter law and the a.e. step (finite cylinder form)

* `thmA_101_200_inf` : `avgQinf (Pgeo (101/200)) n ≤ 3500` for all `n ≥ 1`.
* `ae_general` : for any `0 ≤ θ < 1` and `B` with `avgQinf (Pgeo θ) n ≤ B` for all `n ≥ 1`,
  `#{g < 3^N, g ≡ 2 (3) : ∃ n ∈ [1,N], Q_n(g) > T} ≤ B · 3^(N−1) / T`.
* `ae_101_200` : the instance at θ = 101/200, B = 3500.
-/

open Finset Filter Topology

namespace BetA10bInf

open BetDefs BetA10 BetKinf BetAE

theorem thmA_101_200_inf (n : ℕ) (hn : 1 ≤ n) : avgQinf (Pgeo (101 / 200)) n ≤ 3500 :=
  le_of_tendsto' (tendsto_avgQ (Pgeo (101 / 200)) (Pgeo_nonneg (by norm_num) (by norm_num))
    (mass_range_le (by norm_num) (by norm_num)) n) (fun K => BetA10b.thmA_101_200 K n hn)

open Classical in
theorem ae_general {θ : ℝ} (h0 : 0 ≤ θ) (h1 : θ < 1) (B : ℝ)
    (hB : ∀ n, 1 ≤ n → avgQinf (Pgeo θ) n ≤ B) (N : ℕ) (hN : 1 ≤ N) (T : ℝ) (hT : 0 < T) :
    ((((range (3 ^ N)).filter (fun g => g % 3 = 2)).filter
        (fun g => ∃ n ∈ Finset.Icc 1 N, T < QgInf g (Pgeo θ) n)).card : ℝ)
      ≤ B * 3 ^ (N - 1) / T := by
  set A := (range (3 ^ N)).filter (fun g => g % 3 = 2)
  set P := Pgeo θ
  have hsub : A.filter (fun g => ∃ n ∈ Finset.Icc 1 N, T < QgInf g P n)
      ⊆ A.filter (fun g => T < QgInf g P N) := by
    intro g hg
    simp only [Finset.mem_filter] at hg
    obtain ⟨hgA, n, hn, hlt⟩ := hg
    have hcop := coprime_of_mod (Finset.mem_filter.mp hgA).2
    have hle := QgInf_mono hcop h0 h1 (Finset.mem_Icc.mp hn).2
    exact Finset.mem_filter.mpr ⟨hgA, lt_of_lt_of_le hlt hle⟩
  have hcard : (((A.filter (fun g => ∃ n ∈ Finset.Icc 1 N, T < QgInf g P n)).card : ℝ))
      ≤ ((A.filter (fun g => T < QgInf g P N)).card : ℝ) := by
    exact_mod_cast Finset.card_le_card hsub
  have hmark : ((A.filter (fun g => T < QgInf g P N)).card : ℝ) * T ≤ ∑ g ∈ A, QgInf g P N := by
    calc ((A.filter (fun g => T < QgInf g P N)).card : ℝ) * T
        = ∑ g ∈ A.filter (fun g => T < QgInf g P N), T := by
          rw [Finset.sum_const, nsmul_eq_mul]
      _ ≤ ∑ g ∈ A.filter (fun g => T < QgInf g P N), QgInf g P N :=
          Finset.sum_le_sum (fun g hg => (Finset.mem_filter.mp hg).2.le)
      _ ≤ ∑ g ∈ A, QgInf g P N :=
          Finset.sum_le_sum_of_subset_of_nonneg (Finset.filter_subset _ _)
            (fun g _ _ => QgInf_nonneg g P N)
  have havg := hB N hN
  have h3 : (0 : ℝ) < 3 ^ (N - 1) := by positivity
  have hsum : ∑ g ∈ A, QgInf g P N ≤ B * 3 ^ (N - 1) := by
    have : avgQinf P N = (∑ g ∈ A, QgInf g P N) / 3 ^ (N - 1) := rfl
    rw [this, div_le_iff₀ h3] at havg
    linarith
  rw [le_div_iff₀ hT]
  calc _ ≤ ((A.filter (fun g => T < QgInf g P N)).card : ℝ) * T :=
        mul_le_mul_of_nonneg_right hcard hT.le
    _ ≤ B * 3 ^ (N - 1) := hmark.trans hsum

open Classical in
/-- **The a.e. step at θ = 101/200 (finite cylinder form).** -/
theorem ae_101_200 (N : ℕ) (hN : 1 ≤ N) (T : ℝ) (hT : 0 < T) :
    ((((range (3 ^ N)).filter (fun g => g % 3 = 2)).filter
        (fun g => ∃ n ∈ Finset.Icc 1 N, T < QgInf g (Pgeo (101 / 200)) n)).card : ℝ)
      ≤ 3500 * 3 ^ (N - 1) / T :=
  ae_general (by norm_num) (by norm_num) 3500 thmA_101_200_inf N hN T hT

end BetA10bInf
