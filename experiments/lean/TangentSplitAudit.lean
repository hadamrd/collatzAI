import TangentSplit
import Mathlib.Tactic.IntervalCases
import Mathlib.Tactic.NormNum

/-!
# Statement audit for `TangentSplit.splitting`

1. Non-vacuity: an explicit instance where all hypotheses hold with a nonzero suffix.
2. Wrong variant that must fail: replacing the bound `(p−1)·p^m` in (∞) by `p^(m+1)` makes the
   statement false (counterexample `p = 2, m = 0, r = 0, t = 1, d = (2, −1)`).
3. Wrong variant that must fail: dropping (p) makes the statement false
   (`p = 3, m = 1, r = 0, t = 1, d = (3, −1)`).
-/

namespace TangentSplitAudit

open Finset TangentSplit

/-- The sequence `d = (0, −4, 2, 0, …)` at `p = 2`: total `−8 + 8 = 0`. -/
def dA : ℕ → ℤ := fun i => if i = 1 then -4 else if i = 2 then 2 else 0

/-- Non-vacuity: at `p = 2, m = 1, r = 0, t = 2` the hypotheses hold and the suffix is nonzero. -/
example : ∑ i ∈ range (2 + 1), ((2 : ℕ) : ℤ) ^ i * dA i = 0 ∧
    (∀ i, i ≤ 0 → |dA i| ≤ (((2 : ℕ) : ℤ) - 1) * ((2 : ℕ) : ℤ) ^ 1) ∧
    (∀ i, 0 < i → i ≤ 2 → ((2 : ℕ) : ℤ) ^ 1 ∣ dA i) ∧ dA 1 ≠ 0 := by
  refine ⟨by decide, ?_, ?_, by decide⟩
  · intro i hi; interval_cases i; decide
  · intro i h1 h2; interval_cases i <;> decide

example : ∑ i ∈ range (0 + 1), ((2 : ℕ) : ℤ) ^ i * dA i = 0 :=
  splitting 2 0 2 1 dA (by norm_num) (by norm_num) (by decide)
    (by intro i hi; interval_cases i; decide)
    (by intro i h1 h2; interval_cases i <;> decide)

/-- Counterexample data for the wrong variants. -/
def dB : ℕ → ℤ := fun i => if i = 0 then 2 else if i = 1 then -1 else 0

/-- Wrong variant (∞ with `p^(m+1)`) is FALSE. -/
theorem wrong_variant_pow_fails : ¬ (∀ (p r t m : ℕ) (d : ℕ → ℤ), 2 ≤ p → r ≤ t →
    ∑ i ∈ range (t + 1), (p : ℤ) ^ i * d i = 0 →
    (∀ i, i ≤ r → |d i| ≤ (p : ℤ) ^ (m + 1)) →
    (∀ i, r < i → i ≤ t → (p : ℤ) ^ m ∣ d i) →
    ∑ i ∈ range (r + 1), (p : ℤ) ^ i * d i = 0) := by
  intro h
  have := h 2 0 1 0 dB (by norm_num) (by norm_num) (by decide)
    (by intro i hi; interval_cases i; decide)
    (by intro i _ _; exact one_dvd _)
  exact absurd this (by decide)

def dC : ℕ → ℤ := fun i => if i = 0 then 3 else if i = 1 then -1 else 0

/-- Wrong variant (hypothesis (p) dropped) is FALSE. -/
theorem wrong_variant_no_padic_fails : ¬ (∀ (p r t m : ℕ) (d : ℕ → ℤ), 2 ≤ p → r ≤ t →
    ∑ i ∈ range (t + 1), (p : ℤ) ^ i * d i = 0 →
    (∀ i, i ≤ r → |d i| ≤ ((p : ℤ) - 1) * (p : ℤ) ^ m) →
    ∑ i ∈ range (r + 1), (p : ℤ) ^ i * d i = 0) := by
  intro h
  have := h 3 0 1 1 dC (by norm_num) (by norm_num) (by decide)
    (by intro i hi; interval_cases i; decide)
  exact absurd this (by decide)

end TangentSplitAudit
