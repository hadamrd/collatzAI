import TangentCPlus
import TangentPairAudit

/-!
# Statement audit for `TangentCPlus` (Theorem C⁺)

Non-vacuity / sanity (the minimal pairs of `TangentPairAudit`, and one base-4 pair):
* `pair1_cplus`, `pair2_cplus`, `pair3_cplus` : `M3_cplus` applies to the minimal base-3 pairs of orders 1, 2, 3
  (spans 8, 21, 63 ≥ 7, 19, 39).
* `pair4_tangent`, `pair4_cplus` : `(1, 8) | (9, 10)` is a base-4 tangent pair of order 1 (span 10, the minimum
  among ≤ 4 levels, e539) and `cplus_q` gives `8 < 10`.

Wrong variants that must fail:
* `plus5_fails`        : `4k² + 5 ≤ N` is false for base-3 pairs at `k = 1` (span 8).
* `gap_not_plus_one`   : `cheb_gap` with `(2k² + 1)s` is false at `k = 1`, `s = 1`.
* `abstract_needs_gap` : `cplus_abstract` is false if the lower points may reach `N` (hypothesis `[1, N]` instead of
  `[1, N − 1]`): `q = 3`, `k = 1`, `t = 2`, `N = 11/2`, levels `0, 1` = `(1, 11/2)`, top `(11/2, 7/2)`, `ε = +1`.
-/

namespace TangentCPlusAudit

open TangentPair TangentCPlus TangentPairAudit Finset Polynomial Real

theorem pair1_cplus : 4 * 1 ^ 2 + 3 ≤ max (x1 1) (y1 1) := M3_cplus 1 1 x1 y1 pair1_tangent le_rfl

theorem pair2_cplus : 4 * 2 ^ 2 + 3 ≤ max (x2 2) (y2 2) := M3_cplus 2 2 x2 y2 pair2_tangent (by norm_num)

theorem pair3_cplus : 4 * 3 ^ 2 + 3 ≤ max (x3 5) (y3 5) := M3_cplus 3 5 x3 y3 pair3_tangent (by norm_num)

def x4 : ℕ → ℕ := fun i => [1, 8].getD i 0
def y4 : ℕ → ℕ := fun i => [9, 10].getD i 0

theorem pair4_tangent : IsTangentPair 4 1 1 x4 y4 := by
  constructor <;> decide

theorem pair4_cplus : (8 : ℝ) < 10 := by
  have h := cplus_q 4 1 1 (by norm_num) le_rfl x4 y4 pair4_tangent
  have h10 : max (x4 1) (y4 1) = 10 := by decide
  rw [h10] at h
  norm_num at h ⊢

/-- Wrong variant: `4k² + 5` fails at `k = 1`. -/
theorem plus5_fails :
    ¬ ∀ (t : ℕ) (x y : ℕ → ℕ), IsTangentPair 3 1 t x y → 4 * 1 ^ 2 + 5 ≤ max (x t) (y t) := by
  intro h
  have := h 1 x1 y1 pair1_tangent
  have h8 : max (x1 1) (y1 1) = 8 := by decide
  rw [h8] at this
  norm_num at this

/-- Wrong variant: the Markov gap constant `2k²` cannot be raised to `2k² + 1`. -/
theorem gap_not_plus_one :
    ¬ ∀ s : ℝ, 0 ≤ s → (2 * (1 : ℝ) ^ 2 + 1) * s ≤
      (Polynomial.Chebyshev.T ℝ (1 : ℕ)).eval (1 + s) - (Polynomial.Chebyshev.T ℝ (1 : ℕ)).eval (1 - s) := by
  intro h
  have := h 1 (by norm_num)
  simp at this

/-- Wrong variant: without the letter gap at the top (lower points allowed up to `N`), `cplus_abstract` fails. -/
theorem abstract_needs_gap : ¬ ∀ (q : ℝ) (k t : ℕ) (N : ℝ) (x y ε : ℕ → ℝ),
    1 < q → (∀ i ≤ t, ε i = 1 ∨ ε i = -1) →
    (∀ i < t, 1 ≤ x i ∧ x i ≤ N) → (∀ i < t, 1 ≤ y i ∧ y i ≤ N) →
    2 < N → x t = N → y t = N - 2 →
    (∀ P : ℝ[X], P.natDegree ≤ k →
      ∑ i ∈ range (t + 1), q ^ i * ε i * (P.eval (x i) - P.eval (y i)) = 0) →
    2 + 2 * (q - 1) * (k : ℝ) ^ 2 < N := by
  intro h
  have := h 3 1 2 (11 / 2) (fun i => if i = 2 then 11 / 2 else 1) (fun i => if i = 2 then 7 / 2 else 11 / 2)
    (fun _ => 1) (by norm_num) (by intro i _; left; rfl)
    (by intro i hi; have : i ≠ 2 := by omega
        simp only [this, ite_false]; norm_num)
    (by intro i hi; have : i ≠ 2 := by omega
        simp only [this, ite_false]; norm_num)
    (by norm_num) (by simp) (by norm_num)
    (by
      intro P hP
      rw [eq_X_add_C_of_natDegree_le_one hP]
      simp [sum_range_succ]
      ring)
  norm_num at this

/-- Wrong variant (fresh audit 2027-01-02): `cplus_q` with additive constant 4 instead of 2 fails at q = 4, k = 1. -/
theorem cplusq_plus4_fails : ¬ ∀ (t : ℕ) (x y : ℕ → ℕ), IsTangentPair 4 1 t x y →
    4 + 2 * ((4:ℕ) - 1 : ℝ) * ((1:ℕ):ℝ) ^ 2 < ((max (x t) (y t) : ℕ) : ℝ) := by
  intro h
  have := h 1 x4 y4 pair4_tangent
  have h10 : max (x4 1) (y4 1) = 10 := by decide
  rw [h10] at this
  norm_num at this

/-- Wrong variant (fresh audit 2027-01-02): coefficient 2(q−1) replaced by 2q fails (q = 3, k = 1, N = 8).
  The k = 1 abstract constant 2(q−1) is asymptotically sharp (exact LP check in the audit). -/
theorem abstract_2q_fails : ¬ ∀ (q : ℝ) (k t : ℕ) (N : ℝ) (x y ε : ℕ → ℝ),
    1 < q → (∀ i ≤ t, ε i = 1 ∨ ε i = -1) →
    (∀ i < t, 1 ≤ x i ∧ x i ≤ N - 1) → (∀ i < t, 1 ≤ y i ∧ y i ≤ N - 1) →
    2 < N → x t = N → y t = N - 2 →
    (∀ P : ℝ[X], P.natDegree ≤ k →
      ∑ i ∈ range (t + 1), q ^ i * ε i * (P.eval (x i) - P.eval (y i)) = 0) →
    2 + 2 * q * (k : ℝ) ^ 2 < N := by
  intro h
  have := h 3 1 1 8 (fun i => if i = 1 then 8 else 7) (fun i => if i = 1 then 6 else 1)
    (fun i => if i = 1 then -1 else 1) (by norm_num)
    (by intro i _; by_cases h : i = 1 <;> simp [h])
    (by intro i hi; have : i ≠ 1 := by omega
        simp only [this, ite_false]; norm_num)
    (by intro i hi; have : i ≠ 1 := by omega
        simp only [this, ite_false]; norm_num)
    (by norm_num) (by simp) (by norm_num)
    (by intro P hP; rw [eq_X_add_C_of_natDegree_le_one hP]; simp [sum_range_succ]; ring)
  norm_num at this

/-! Note: `plus5_fails` rules out +5 only; whether +3 or +4 is sharp for `M3_cplus` is not settled here
(+4 is consistent with M_3 = 8, 21, 63, 149). -/

end TangentCPlusAudit
