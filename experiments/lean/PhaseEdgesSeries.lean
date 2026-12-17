/-
  PhaseEdgesSeries.lean — θ = 1/2: Σ_{a≥1} (2^-a)^2 = 1/3, hence A_2 = 3 Σ_a P(a)^2 = 1 exactly (mission Stage 1b).
-/
import Mathlib.Analysis.SpecificLimits.Basic

open Finset



theorem geom_half_sq : ∑' a : ℕ, ((1 / 2 : ℝ) ^ (a + 1)) ^ 2 = 1 / 3 := by
  have h : ∀ a : ℕ, ((1 / 2 : ℝ) ^ (a + 1)) ^ 2 = (1 / 4) * (1 / 4 : ℝ) ^ a := by
    intro a
    rw [← pow_mul, show (a + 1) * 2 = 2 * (a + 1) by ring, pow_mul, pow_succ]
    norm_num
    ring
  simp_rw [h]
  rw [tsum_mul_left, tsum_geometric_of_lt_one (by norm_num) (by norm_num)]
  norm_num

/-- A_2 = 3^(2-1) Σ_a P(a)^2 with P(a) = 2^-(a) (a ≥ 1) equals 1. -/
theorem A2_half : (3 : ℝ) ^ (2 - 1) * ∑' a : ℕ, ((1 / 2 : ℝ) ^ (a + 1)) ^ 2 = 1 := by
  rw [geom_half_sq]; norm_num

