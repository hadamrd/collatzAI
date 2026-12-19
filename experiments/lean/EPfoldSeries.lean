/-
  EPfoldSeries.lean — E2, exact-fold part (split from EPfold.lean, director's orders (5): keep builds well
  under 4 GB). Pfold L a = Σ_{j≥0} 2^{-(a+jL)} (1 ≤ a < L) and Pfold L 0 = Σ_{j≥1} 2^{-jL} (L ≥ 1).
  Downstream E-chain files import EPfold (light), not this file.
-/
import EPfold
import Mathlib.Analysis.SpecificLimits.Basic

open Finset

/-! ### Exact fold (audit fix): Pfold is the folded Geom(1/2) series -/

theorem fold_value (L a : ℕ) (haL : a ≤ L) (hL : 1 ≤ L) :
    (1 / 2 : ℝ) ^ a * (1 - (1 / 2 : ℝ) ^ L)⁻¹ = (2 : ℝ) ^ (L - a) / ((2 : ℝ) ^ L - 1) := by
  have hD := two_pow_sub_one_pos L hL
  have hsplit : (2 : ℝ) ^ L = 2 ^ (L - a) * 2 ^ a := by rw [← pow_add]; congr 1; omega
  have hv : (0 : ℝ) < 2 ^ a := by positivity
  have hu : (0 : ℝ) < 2 ^ (L - a) := by positivity
  simp only [one_div, inv_pow]
  rw [hsplit] at hD ⊢
  generalize (2 : ℝ) ^ (L - a) = u at hD hu ⊢
  generalize (2 : ℝ) ^ a = v at hD hv ⊢
  have h1 : 1 - (u * v)⁻¹ = (u * v - 1) / (u * v) := by field_simp
  rw [h1, inv_div]
  field_simp

/-- 1 ≤ a < L: Pfold L a = Σ_{j ≥ 0} 2^{-(a + jL)}. -/
theorem Pfold_hasSum (L a : ℕ) (ha : 1 ≤ a) (haL : a < L) :
    HasSum (fun j : ℕ => (1 / 2 : ℝ) ^ (a + j * L)) (Pfold L a) := by
  have hr0 : (0 : ℝ) ≤ (1 / 2) ^ L := by positivity
  have hr1 : (1 / 2 : ℝ) ^ L < 1 := pow_lt_one₀ (by norm_num) (by norm_num) (by omega)
  have h := (hasSum_geometric_of_lt_one hr0 hr1).mul_left ((1 / 2 : ℝ) ^ a)
  have hfun : (fun j : ℕ => (1 / 2 : ℝ) ^ (a + j * L)) = fun j => (1 / 2 : ℝ) ^ a * ((1 / 2) ^ L) ^ j := by
    funext j; rw [pow_add, mul_comm j L, pow_mul]
  rw [hfun]
  convert h using 1
  unfold Pfold
  rw [if_neg (by omega), if_pos haL, fold_value L a haL.le (by omega)]

/-- Letter 0 stands for a = L: Pfold L 0 = Σ_{j ≥ 1} 2^{-jL}. -/
theorem Pfold_zero_hasSum (L : ℕ) (hL : 1 ≤ L) :
    HasSum (fun j : ℕ => (1 / 2 : ℝ) ^ ((j + 1) * L)) (Pfold L 0) := by
  have hr0 : (0 : ℝ) ≤ (1 / 2) ^ L := by positivity
  have hr1 : (1 / 2 : ℝ) ^ L < 1 := pow_lt_one₀ (by norm_num) (by norm_num) (by omega)
  have h := (hasSum_geometric_of_lt_one hr0 hr1).mul_left ((1 / 2 : ℝ) ^ L)
  have hfun : (fun j : ℕ => (1 / 2 : ℝ) ^ ((j + 1) * L)) = fun j => (1 / 2 : ℝ) ^ L * ((1 / 2) ^ L) ^ j := by
    funext j; rw [add_mul, one_mul, pow_add, mul_comm j L, pow_mul, mul_comm]
  rw [hfun]
  convert h using 1
  unfold Pfold
  rw [if_pos rfl, fold_value L L le_rfl hL, Nat.sub_self, pow_zero]

#print axioms fold_value
#print axioms Pfold_hasSum
#print axioms Pfold_zero_hasSum
