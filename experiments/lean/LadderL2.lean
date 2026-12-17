/-
  LadderL2.lean — algebraic core of the Stage-1c identity (Exp 77).

  At θ = 1/2, Tao's Syrac(Z/3^n) satisfies the exact ladder  p(x) = (1/4)·p(4x) + r(x),
  r(x) = the a ∈ {1,2} branch term (P(a+2) = P(a)/4).  Multiplication by 4 is a bijection σ of the units.
  For ANY bijection σ of a finite set and p = c·(p∘σ) + r:
      (1 - c²)·Σ p²  =  Σ r²  +  2c·Σ (p∘σ)·r                       (`ladder_sq`)
  hence, for p, r, c ≥ 0,  (1 - c²)·Σ p² ≥ Σ r²                       (`ladder_sq_ge`).
  With c = 1/4 and Σ r² = (5/16)·Σ p_{n-1}² (two branches, `branch_sum` in PhaseEdgesQ) this is
  S_n ≥ S_{n-1}, and the cross term Σ (p∘σ)·r is exactly OFF_n (up to normalization).
-/
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Basic.Real.Basic
import Mathlib.Logic.Equiv.Defs
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Linarith

open Finset

theorem ladder_sq {α : Type*} [Fintype α] (σ : α ≃ α) (c : ℝ) (p r : α → ℝ)
    (h : ∀ x, p x = c * p (σ x) + r x) :
    (1 - c ^ 2) * ∑ x, p x ^ 2 = ∑ x, r x ^ 2 + 2 * c * ∑ x, p (σ x) * r x := by
  have hs : ∑ x, p (σ x) ^ 2 = ∑ x, p x ^ 2 := Equiv.sum_comp σ (fun x => p x ^ 2)
  have expand : ∑ x, p x ^ 2 =
      c ^ 2 * ∑ x, p (σ x) ^ 2 + 2 * c * ∑ x, p (σ x) * r x + ∑ x, r x ^ 2 := by
    rw [Finset.mul_sum, Finset.mul_sum, ← Finset.sum_add_distrib, ← Finset.sum_add_distrib]
    refine Finset.sum_congr rfl (fun x _ => ?_)
    rw [h x]; ring
  rw [hs] at expand
  linear_combination expand

theorem ladder_sq_ge {α : Type*} [Fintype α] (σ : α ≃ α) (c : ℝ) (hc : 0 ≤ c) (p r : α → ℝ)
    (hp : ∀ x, 0 ≤ p x) (hr : ∀ x, 0 ≤ r x) (h : ∀ x, p x = c * p (σ x) + r x) :
    ∑ x, r x ^ 2 ≤ (1 - c ^ 2) * ∑ x, p x ^ 2 := by
  rw [ladder_sq σ c p r h]
  have : 0 ≤ ∑ x, p (σ x) * r x := Finset.sum_nonneg (fun x _ => mul_nonneg (hp _) (hr _))
  have : 0 ≤ 2 * c * ∑ x, p (σ x) * r x := by positivity
  linarith

/-- Non-vacuity: the hypothesis is satisfiable for every p, σ, c (take r := p - c·p∘σ). -/
example {α : Type*} [Fintype α] (σ : α ≃ α) (c : ℝ) (p : α → ℝ) :
    ∀ x, p x = c * p (σ x) + (fun y => p y - c * p (σ y)) x := fun x => by ring

/-- Non-vacuity of the sign hypothesis: without r ≥ 0 the inequality can fail
    (α = Unit, σ = id, c = 1/2, p = 1, r = 1/2 - … : here r = 1/2 ≥ 0 works; with c = 2, p = 1, r = -1 it fails). -/
example : ¬ ((fun _ : Unit => (-1 : ℝ)) () ^ 2 ≤ (1 - (2 : ℝ) ^ 2) * (1 : ℝ) ^ 2) := by norm_num
