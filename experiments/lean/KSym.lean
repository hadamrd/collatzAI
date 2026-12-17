import Mathlib

/-!
# Algebraic core of Prop 9: the 3-fold averaged Poisson ratio and its maximum

For the resolvent weight w(θ) = 1/|1 − p e^{iθ}|², the 3-fold average of cos·w over the 3-fold average of w is
`R(θ) = (p − p⁵ + (p² − p⁴) cos 3θ) / (1 − p⁶)` (derived in `paper/kl_limit_theory.md`, Prop 9).

We prove:
- for every `c ≤ 1` (playing the role of cos 3θ), `R ≤ K_sym := p / (1 − p + p²)`;
- equality holds at `c = 1`.

This is the constant that turns the exact 3-fold spectral symmetry into the bound on κ_n.
-/

namespace KSym

/-- The 3-fold averaged ratio as a function of `c = cos 3θ`. -/
noncomputable def R (p c : ℝ) : ℝ := (p - p ^ 5 + (p ^ 2 - p ^ 4) * c) / (1 - p ^ 6)

noncomputable def Ksym (p : ℝ) : ℝ := p / (1 - p + p ^ 2)

lemma den_pos {p : ℝ} (h0 : 0 ≤ p) (h1 : p < 1) : 0 < 1 - p ^ 6 := by
  have : p ^ 6 < 1 := pow_lt_one₀ h0 h1 (by norm_num)
  linarith

lemma quad_pos (p : ℝ) : 0 < 1 - p + p ^ 2 := by nlinarith [sq_nonneg (p - 1 / 2)]

/-- The value at `c = 1` is exactly `K_sym`. -/
theorem R_one {p : ℝ} (h0 : 0 ≤ p) (h1 : p < 1) : R p 1 = Ksym p := by
  unfold R Ksym
  have hd := den_pos h0 h1
  have hq := quad_pos p
  rw [div_eq_div_iff hd.ne' hq.ne']
  ring

/-- **Maximum.** For `0 ≤ p < 1` and `c ≤ 1`: `R p c ≤ K_sym p`. -/
theorem R_le_Ksym {p c : ℝ} (h0 : 0 ≤ p) (h1 : p < 1) (hc : c ≤ 1) : R p c ≤ Ksym p := by
  rw [← R_one h0 h1]
  unfold R
  have hd := den_pos h0 h1
  apply div_le_div_of_nonneg_right _ hd.le
  have hp2 : p ^ 4 ≤ p ^ 2 := by
    have : p ^ 2 ≤ 1 := by nlinarith
    nlinarith [sq_nonneg p]
  nlinarith [mul_le_mul_of_nonneg_left hc (sub_nonneg.mpr hp2)]

/-- At λ = 2 (p₁ = 1/4) the constant is 4/13 ≈ 0.3077, above the L² threshold κ* = 1/4 (criticality). -/
example : Ksym (1 / 4) = 4 / 13 := by unfold Ksym; norm_num

end KSym

#print axioms KSym.R_le_Ksym
#print axioms KSym.R_one
