import BetA10bInf

/-!
# Theorem A from a numerical certificate; instance θ = 63/125 = 0.504 (θ* = 0.503973…)

* `thmA_of_num` : if `3σ + 9σ(Hm θ + Hp θ) ≤ 1 − 9/C` (σ = (1−θ)/(1+θ), C ≥ 27), then
  `avgQ (Pgeo θ) K n ≤ C` for every truncation K and n ≥ 1; `thmA_of_num_inf` for the untruncated law;
  `ae_of_num` for the a.e. step (finite cylinder form).
* `rho_num_504` (norm_num): the certificate at θ = 63/125 with C = 150000.
* `thmA_504`, `thmA_504_inf`, `ae_504` : the instances.
-/

open Finset Filter Topology

namespace BetA10c

open BetDefs BetThmA BetA10 BetA10b BetKinf BetAE

theorem thmA_of_num {θ : ℝ} (h0 : 0 ≤ θ) (h1 : θ < 1) (C : ℝ) (hC : 27 ≤ C)
    (hnum : 3 * ((1 - θ) / (1 + θ)) + 9 * ((1 - θ) / (1 + θ)) * (Hm θ + Hp θ) ≤ 1 - 9 / C)
    (K n : ℕ) (hn : 1 ≤ n) : BetThmAg.avgQ (Pgeo θ) K n ≤ C := by
  have hP := Pgeo_nonneg h0 h1.le
  have hsum := mass_le h0 h1 K
  have hS2 := S2_le h0 h1 K
  have hS2r : ∑ a ∈ range K, Pgeo θ a ^ 2 = ∑ a : Fin K, Pgeo θ a ^ 2 :=
    (Fin.sum_univ_eq_sum_range (fun a => Pgeo θ a ^ 2) K).symm
  have hH : 0 ≤ Hm θ + Hp θ := by
    have hC0 := Cinf_nonneg h0 h1
    have hd : (0 : ℝ) < 1 - (θ ^ 6) ^ 3 := by
      have := pow_lt_one₀ (pow_nonneg h0 6) (pow_lt_one₀ h0 h1 (by norm_num : (6 : ℕ) ≠ 0))
        (by norm_num : (3 : ℕ) ≠ 0)
      linarith
    have h6 : 0 ≤ θ ^ 6 := pow_nonneg h0 6
    unfold Hm Hp
    have := hC0 0; have := hC0 1; have := hC0 2
    positivity
  have hw := (w3_le h0 h1 K).trans (pairs_le' h0 h1 K)
  rw [hS2r] at hw
  set σ := (1 - θ) / (1 + θ)
  set H := Hm θ + Hp θ
  have hSH : (∑ a : Fin K, Pgeo θ a ^ 2) * H ≤ σ * H := mul_le_mul_of_nonneg_right hS2 hH
  have hCpos : (0 : ℝ) < C := by linarith
  have h9C : 0 < 9 / C := by positivity
  have hρ : 3 * (∑ a : Fin K, Pgeo θ a ^ 2) + 9 * w3 (Pgeo θ) K ≤ 1 - 9 / C := by linarith
  have hρ1 : 3 * (∑ a : Fin K, Pgeo θ a ^ 2) + 9 * w3 (Pgeo θ) K < 1 := by linarith
  have hmain := BetThmAg.thmA_g (Pgeo θ) hP K hsum hρ1 n hn
  have hx1 := avgQ_one_le (Pgeo θ) hP K hsum
  have hx2 := avgQ_two_le (Pgeo θ) hP K hsum
  have h9 : 9 / (1 - 3 * (∑ a : Fin K, Pgeo θ a ^ 2) - 9 * w3 (Pgeo θ) K) ≤ C := by
    have hpos : 0 < 1 - 3 * (∑ a : Fin K, Pgeo θ a ^ 2) - 9 * w3 (Pgeo θ) K := by linarith
    rw [div_le_iff₀ hpos]
    have hC0 : C ≠ 0 := hCpos.ne'
    have e : C * (9 / C) = 9 := by field_simp
    have : C * (9 / C) ≤ C * (1 - 3 * (∑ a : Fin K, Pgeo θ a ^ 2) - 9 * w3 (Pgeo θ) K) :=
      mul_le_mul_of_nonneg_left (by linarith) hCpos.le
    linarith
  calc BetThmAg.avgQ (Pgeo θ) K n ≤ _ := hmain
    _ ≤ C := max_le (max_le (by linarith) (by linarith)) h9

theorem thmA_of_num_inf {θ : ℝ} (h0 : 0 ≤ θ) (h1 : θ < 1) (C : ℝ) (hC : 27 ≤ C)
    (hnum : 3 * ((1 - θ) / (1 + θ)) + 9 * ((1 - θ) / (1 + θ)) * (Hm θ + Hp θ) ≤ 1 - 9 / C)
    (n : ℕ) (hn : 1 ≤ n) : avgQinf (Pgeo θ) n ≤ C :=
  le_of_tendsto' (tendsto_avgQ (Pgeo θ) (Pgeo_nonneg h0 h1.le) (mass_range_le h0 h1) n)
    (fun K => thmA_of_num h0 h1 C hC hnum K n hn)

open Classical in
theorem ae_of_num {θ : ℝ} (h0 : 0 ≤ θ) (h1 : θ < 1) (C : ℝ) (hC : 27 ≤ C)
    (hnum : 3 * ((1 - θ) / (1 + θ)) + 9 * ((1 - θ) / (1 + θ)) * (Hm θ + Hp θ) ≤ 1 - 9 / C)
    (N : ℕ) (hN : 1 ≤ N) (T : ℝ) (hT : 0 < T) :
    ((((range (3 ^ N)).filter (fun g => g % 3 = 2)).filter
        (fun g => ∃ n ∈ Finset.Icc 1 N, T < QgInf g (Pgeo θ) n)).card : ℝ)
      ≤ C * 3 ^ (N - 1) / T :=
  BetA10bInf.ae_general h0 h1 C (thmA_of_num_inf h0 h1 C hC hnum) N hN T hT

/-- The certificate at θ = 63/125 = 0.504 (exact ρ ≈ 0.9999321). -/
theorem rho_num_504 : 3 * ((1 - (63 / 125 : ℝ)) / (1 + 63 / 125))
    + 9 * ((1 - (63 / 125 : ℝ)) / (1 + 63 / 125)) * (Hm (63 / 125) + Hp (63 / 125))
    ≤ 1 - 9 / 150000 := by
  unfold Hm Hp Cinf G rep Pgeo
  simp only [Finset.sum_range_succ, Finset.sum_range_zero, clsN]
  norm_num

theorem thmA_504 (K n : ℕ) (hn : 1 ≤ n) : BetThmAg.avgQ (Pgeo (63 / 125)) K n ≤ 150000 :=
  thmA_of_num (by norm_num) (by norm_num) 150000 (by norm_num) rho_num_504 K n hn

theorem thmA_504_inf (n : ℕ) (hn : 1 ≤ n) : avgQinf (Pgeo (63 / 125)) n ≤ 150000 :=
  thmA_of_num_inf (by norm_num) (by norm_num) 150000 (by norm_num) rho_num_504 n hn

open Classical in
theorem ae_504 (N : ℕ) (hN : 1 ≤ N) (T : ℝ) (hT : 0 < T) :
    ((((range (3 ^ N)).filter (fun g => g % 3 = 2)).filter
        (fun g => ∃ n ∈ Finset.Icc 1 N, T < QgInf g (Pgeo (63 / 125)) n)).card : ℝ)
      ≤ 150000 * 3 ^ (N - 1) / T :=
  ae_of_num (by norm_num) (by norm_num) 150000 (by norm_num) rho_num_504 N hN T hT

/-! ## Sharper constants for the same numerical criterion

The neighboring negative checks concern only the sufficient inequality in
`thmA_of_num`. They give no lower bound on the actual average energy.
-/

theorem rho_num_504_132635 :
    3 * ((1 - (63 / 125 : ℝ)) / (1 + 63 / 125))
      + 9 * ((1 - (63 / 125 : ℝ)) / (1 + 63 / 125)) * (Hm (63 / 125) + Hp (63 / 125))
      ≤ 1 - 9 / 132635 := by
  unfold Hm Hp Cinf G rep Pgeo
  simp only [Finset.sum_range_succ, Finset.sum_range_zero, clsN]
  norm_num

theorem rho_num_504_gt_132634 :
    1 - 9 / 132634 < 3 * ((1 - (63 / 125 : ℝ)) / (1 + 63 / 125))
      + 9 * ((1 - (63 / 125 : ℝ)) / (1 + 63 / 125)) * (Hm (63 / 125) + Hp (63 / 125)) := by
  unfold Hm Hp Cinf G rep Pgeo
  simp only [Finset.sum_range_succ, Finset.sum_range_zero, clsN]
  norm_num

theorem thmA_504_132635 (K n : ℕ) (hn : 1 ≤ n) : BetThmAg.avgQ (Pgeo (63 / 125)) K n ≤ 132635 :=
  thmA_of_num (by norm_num) (by norm_num) 132635 (by norm_num) rho_num_504_132635 K n hn

theorem thmA_504_inf_132635 (n : ℕ) (hn : 1 ≤ n) : avgQinf (Pgeo (63 / 125)) n ≤ 132635 :=
  thmA_of_num_inf (by norm_num) (by norm_num) 132635 (by norm_num) rho_num_504_132635 n hn

open Classical in
theorem ae_504_132635 (N : ℕ) (hN : 1 ≤ N) (T : ℝ) (hT : 0 < T) :
    ((((range (3 ^ N)).filter (fun g => g % 3 = 2)).filter
        (fun g => ∃ n ∈ Finset.Icc 1 N, T < QgInf g (Pgeo (63 / 125)) n)).card : ℝ)
      ≤ 132635 * 3 ^ (N - 1) / T :=
  ae_of_num (by norm_num) (by norm_num) 132635 (by norm_num) rho_num_504_132635 N hN T hT

theorem rho_num_505_3470 :
    3 * ((1 - (101 / 200 : ℝ)) / (1 + 101 / 200))
      + 9 * ((1 - (101 / 200 : ℝ)) / (1 + 101 / 200)) * (Hm (101 / 200) + Hp (101 / 200))
      ≤ 1 - 9 / 3470 := by
  unfold Hm Hp Cinf G rep Pgeo
  simp only [Finset.sum_range_succ, Finset.sum_range_zero, clsN]
  norm_num

theorem rho_num_505_gt_3469 :
    1 - 9 / 3469 < 3 * ((1 - (101 / 200 : ℝ)) / (1 + 101 / 200))
      + 9 * ((1 - (101 / 200 : ℝ)) / (1 + 101 / 200)) * (Hm (101 / 200) + Hp (101 / 200)) := by
  unfold Hm Hp Cinf G rep Pgeo
  simp only [Finset.sum_range_succ, Finset.sum_range_zero, clsN]
  norm_num

theorem thmA_505_3470 (K n : ℕ) (hn : 1 ≤ n) : BetThmAg.avgQ (Pgeo (101 / 200)) K n ≤ 3470 :=
  thmA_of_num (by norm_num) (by norm_num) 3470 (by norm_num) rho_num_505_3470 K n hn

theorem thmA_505_inf_3470 (n : ℕ) (hn : 1 ≤ n) : avgQinf (Pgeo (101 / 200)) n ≤ 3470 :=
  thmA_of_num_inf (by norm_num) (by norm_num) 3470 (by norm_num) rho_num_505_3470 n hn

open Classical in
theorem ae_505_3470 (N : ℕ) (hN : 1 ≤ N) (T : ℝ) (hT : 0 < T) :
    ((((range (3 ^ N)).filter (fun g => g % 3 = 2)).filter
        (fun g => ∃ n ∈ Finset.Icc 1 N, T < QgInf g (Pgeo (101 / 200)) n)).card : ℝ)
      ≤ 3470 * 3 ^ (N - 1) / T :=
  ae_of_num (by norm_num) (by norm_num) 3470 (by norm_num) rho_num_505_3470 N hN T hT

end BetA10c
