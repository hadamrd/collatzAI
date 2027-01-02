import TangentCheb
import Mathlib.Algebra.Polynomial.Eval.Degree

/-!
# Statement audit for `TangentCheb` (Theorem C)

* Non-vacuity: the three known minimal tangent pairs (spans 8, 21, 63; k = 1, 2, 3) satisfy the
  hypotheses of `TangentCheb.thmC3_max`: their signed measures kill every real polynomial of degree
  `≤ k` (`ann_k1`, `ann_k2`, `ann_k3`), so `thmC3_max` applies (`inst_k1`, `inst_k2`, `inst_k3`).
* The degree bound is used: the k = 1 pair does not kill `x²` (`k1_not_deg2`).
* Wrong variant that must fail: with `k + 1` in place of `k` in the conclusion (i.e. using a
  Chebyshev polynomial of degree one more than the annihilated degree), the statement is false on
  the k = 1 minimal pair (`wrong_degree`).
* Wrong coin: with `|e_i| ≤ 3` instead of `≤ 2` the base-3 coin lemma fails (`wrong_coin`).
-/

namespace TangentChebAudit

open Finset Polynomial Real TangentCheb

/-- list-backed sequences -/
noncomputable def sq (l : List ℝ) : ℕ → ℝ := fun i => l.getD i 0

-- k = 1: (1,5) | (7,1), sums (1,6) | (7,8), eps = (-1)^x = (-1, 1)
noncomputable def x1 : ℕ → ℝ := sq [1, 6]
noncomputable def y1 : ℕ → ℝ := sq [7, 8]
noncomputable def e1 : ℕ → ℝ := sq [-1, 1]
-- k = 2: (1,11,7) | (7,13,1), sums (1,12,19) | (7,20,21)
noncomputable def x2 : ℕ → ℝ := sq [1, 12, 19]
noncomputable def y2 : ℕ → ℝ := sq [7, 20, 21]
noncomputable def e2 : ℕ → ℝ := sq [-1, 1, -1]
-- k = 3: (1,15,2,13,21,9) | (19,3,32,1,7,1)
noncomputable def x3 : ℕ → ℝ := sq [1, 16, 18, 31, 52, 61]
noncomputable def y3 : ℕ → ℝ := sq [19, 22, 54, 55, 62, 63]
noncomputable def e3 : ℕ → ℝ := sq [-1, 1, 1, -1, 1, -1]

theorem ann_k1 : ∀ P : ℝ[X], P.natDegree ≤ 1 →
    ∑ i ∈ range (1 + 1), (3 : ℝ) ^ i * e1 i * (P.eval (x1 i) - P.eval (y1 i)) = 0 := by
  intro P hP
  simp only [eval_eq_sum_range' (Nat.lt_succ_of_le hP)]
  simp [sum_range_succ, x1, y1, e1, sq]
  ring

theorem ann_k2 : ∀ P : ℝ[X], P.natDegree ≤ 2 →
    ∑ i ∈ range (2 + 1), (3 : ℝ) ^ i * e2 i * (P.eval (x2 i) - P.eval (y2 i)) = 0 := by
  intro P hP
  simp only [eval_eq_sum_range' (Nat.lt_succ_of_le hP)]
  simp [sum_range_succ, x2, y2, e2, sq]
  ring

theorem ann_k3 : ∀ P : ℝ[X], P.natDegree ≤ 3 →
    ∑ i ∈ range (5 + 1), (3 : ℝ) ^ i * e3 i * (P.eval (x3 i) - P.eval (y3 i)) = 0 := by
  intro P hP
  simp only [eval_eq_sum_range' (Nat.lt_succ_of_le hP)]
  simp [sum_range_succ, x3, y3, e3, sq]
  ring

theorem k1_not_deg2 :
    ∑ i ∈ range (1 + 1), (3 : ℝ) ^ i * e1 i * ((X ^ 2 : ℝ[X]).eval (x1 i) - (X ^ 2 : ℝ[X]).eval (y1 i))
      = -36 := by
  simp [sum_range_succ, x1, y1, e1, sq]
  norm_num

theorem inst_k1 : 1 + 2 * 2 / (1 - cos (π / (2 * (1 : ℕ)))) < (8 : ℝ) :=
  thmC3_max 1 1 le_rfl 8 2 x1 y1 e1
    (by intro i hi; interval_cases i <;> simp [e1, sq])
    (by intro i hi; interval_cases i <;> norm_num [x1, sq])
    (by intro i hi; interval_cases i <;> norm_num [y1, sq])
    (by norm_num [x1, y1, sq]) (by norm_num) (by norm_num [x1, y1, sq]) ann_k1

theorem inst_k2 : 1 + 2 * 2 / (1 - cos (π / (2 * (2 : ℕ)))) < (21 : ℝ) :=
  thmC3_max 2 2 (by norm_num) 21 2 x2 y2 e2
    (by intro i hi; interval_cases i <;> simp [e2, sq])
    (by intro i hi; interval_cases i <;> norm_num [x2, sq])
    (by intro i hi; interval_cases i <;> norm_num [y2, sq])
    (by norm_num [x2, y2, sq]) (by norm_num) (by norm_num [x2, y2, sq]) ann_k2

theorem inst_k3 : 1 + 2 * 2 / (1 - cos (π / (2 * (3 : ℕ)))) < (63 : ℝ) :=
  thmC3_max 3 5 (by norm_num) 63 2 x3 y3 e3
    (by intro i hi; interval_cases i <;> simp [e3, sq])
    (by intro i hi; interval_cases i <;> norm_num [x3, sq])
    (by intro i hi; interval_cases i <;> norm_num [y3, sq])
    (by norm_num [x3, y3, sq]) (by norm_num) (by norm_num [x3, y3, sq]) ann_k3

/-- The wrong variant: Theorem C with the Chebyshev degree `k + 1` instead of `k`. -/
def WrongC : Prop :=
  ∀ (k t : ℕ), 1 ≤ k → ∀ (N δ : ℝ) (x y ε : ℕ → ℝ),
    (∀ i ≤ t, ε i = 1 ∨ ε i = -1) →
    (∀ i ≤ t, 1 ≤ x i ∧ x i ≤ N) → (∀ i ≤ t, 1 ≤ y i ∧ y i ≤ N) →
    max (x t) (y t) = N → 0 < δ → |x t - y t| = δ →
    (∀ P : ℝ[X], P.natDegree ≤ k →
      ∑ i ∈ range (t + 1), (3 : ℝ) ^ i * ε i * (P.eval (x i) - P.eval (y i)) = 0) →
    1 + 2 * δ / (1 - cos (π / (2 * ((k + 1 : ℕ) : ℝ)))) < N

theorem wrong_degree : ¬ WrongC := by
  intro h
  have h1 := h 1 1 le_rfl 8 2 x1 y1 e1
    (by intro i hi; interval_cases i <;> simp [e1, sq])
    (by intro i hi; interval_cases i <;> norm_num [x1, sq])
    (by intro i hi; interval_cases i <;> norm_num [y1, sq])
    (by norm_num [x1, y1, sq]) (by norm_num) (by norm_num [x1, y1, sq]) ann_k1
  have hc : π / (2 * ((1 + 1 : ℕ) : ℝ)) = π / 4 := by norm_num
  rw [hc, cos_pi_div_four] at h1
  -- 1 + 4/(1 - √2/2) ≥ 8  since  √2 ≥ 6/7
  have hs2 : (6 / 7 : ℝ) ≤ √2 := by
    rw [show (6 / 7 : ℝ) = √((6 / 7) ^ 2) by rw [sqrt_sq (by norm_num)]]
    exact sqrt_le_sqrt (by norm_num)
  have hs2' : √2 < 2 := by
    rw [show (2 : ℝ) = √(2 ^ 2) by rw [sqrt_sq (by norm_num)]]
    exact sqrt_lt_sqrt (by norm_num) (by norm_num)
  have hpos : 0 < 1 - √2 / 2 := by linarith
  have : (7 : ℝ) ≤ 2 * 2 / (1 - √2 / 2) := by
    rw [le_div_iff₀ hpos]; linarith
  linarith

/-- The coin lemma with `|e_i| ≤ 3` in place of `≤ 2` is false: `e = (3, -1)`, `3 + 3·(-1) = 0`. -/
theorem wrong_coin : ¬ ∀ (t : ℕ) (e : ℕ → ℝ), (∀ i < t, |e i| ≤ 3) →
    ∑ i ∈ range (t + 1), (3 : ℝ) ^ i * e i = 0 → |e t| < 1 := by
  intro h
  have := h 1 (sq [3, -1]) (by intro i hi; interval_cases i; norm_num [sq])
    (by norm_num [sum_range_succ, sq])
  norm_num [sq] at this

end TangentChebAudit
