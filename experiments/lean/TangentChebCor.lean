import TangentCheb
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Bounds
open Finset Polynomial Real TangentCheb

/-! Corollary II.3.2 of the tangent pairs course (the last gap is tiny), derived from TangentCheb.thmC3_max.
Proof written by a fresh referee during the TangentCheb statement audit (2027-01-02). -/

namespace TangentChebCor

theorem corC (k t : ℕ) (hk : 1 ≤ k) (N δ : ℝ) (x y ε : ℕ → ℝ)
    (hε : ∀ i ≤ t, ε i = 1 ∨ ε i = -1)
    (hx : ∀ i ≤ t, 1 ≤ x i ∧ x i ≤ N) (hy : ∀ i ≤ t, 1 ≤ y i ∧ y i ≤ N)
    (hmax : max (x t) (y t) = N) (hδ : 0 < δ) (hd : |x t - y t| = δ)
    (hann : ∀ P : ℝ[X], P.natDegree ≤ k →
      ∑ i ∈ range (t + 1), (3 : ℝ) ^ i * ε i * (P.eval (x i) - P.eval (y i)) = 0) :
    δ < (N - 1) * (1 - cos (π / (2 * k))) / 2 ∧
    (N - 1) * (1 - cos (π / (2 * k))) / 2 ≤ π ^ 2 * (N - 1) / (16 * k ^ 2) := by
  have h := thmC3_max k t hk N δ x y ε hε hx hy hmax hδ hd hann
  have hk' : (1 : ℝ) ≤ k := by exact_mod_cast hk
  have hc : cos (π / (2 * k)) < 1 := by
    have := cos_div_lt_one k hk (φ := π / 2) (by positivity) (by linarith [pi_pos])
    rwa [show π / 2 / (k : ℝ) = π / (2 * k) by field_simp] at this
  have hs : 0 < 1 - cos (π / (2 * k)) := by linarith
  have hN : 0 ≤ N - 1 := by
    have := div_pos (by linarith : (0:ℝ) < 2 * δ) hs; linarith
  constructor
  · have h2 : 2 * δ / (1 - cos (π / (2 * k))) < N - 1 := by linarith
    rw [div_lt_iff₀ hs] at h2
    linarith
  · have hcos := Real.one_sub_sq_div_two_le_cos (x := π / (2 * k))
    have : 1 - cos (π / (2 * k)) ≤ (π / (2 * k)) ^ 2 / 2 := by linarith
    have e : (π / (2 * k)) ^ 2 / 2 = π ^ 2 / (8 * k ^ 2) := by field_simp; ring
    rw [e] at this
    have e2 : π ^ 2 * (N - 1) / (16 * k ^ 2) = (N - 1) * (π ^ 2 / (8 * k ^ 2)) / 2 := by
      field_simp; ring
    rw [e2]
    have := mul_le_mul_of_nonneg_left this hN
    linarith

end TangentChebCor

