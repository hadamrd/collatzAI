import Mathlib.Algebra.Ring.GeomSum
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.Order.Group.Unbundled.Int
import Mathlib.Algebra.Order.Ring.Abs
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

/-!
# The splitting lemma (paper/tangent_pairs_course.md, Lecture II.6, Lemma II.6.1)

Pure integer arithmetic. Let `p ≥ 2` (primality is not needed), `d : ℕ → ℤ` with
`Σ_{i ≤ t} p^i d_i = 0`, and a cut `r ≤ t`. The carry is `G_r = Σ_{i ≤ r} p^i d_i`.

* `carry_suffix`  : `G_r = − Σ_{r < i ≤ t} p^i d_i`            (suffix form)
* `carry_dvd`     : if `p^m ∣ d_i` for `r < i ≤ t`, then `p^(r+1+m) ∣ G_r`
* `carry_abs_le`  : if `|d_i| ≤ (p−1)p^m` for `i ≤ r`, then `|G_r| ≤ p^m (p^(r+1) − 1)`
* `carry_abs_lt`  : same hypothesis, `|G_r| < p^(r+1+m)`
* `splitting`     : both hypotheses ⇒ `G_r = 0`                 (Lemma II.6.1)

Abstract form of the trimming step of Corollary II.6.2:
* `carry_trim`    : if `d_i = 0` for `r' < i ≤ r` then `G_r = G_{r'}`
* `splitting_trim`: the two hypotheses at cut `r`, plus `d_i = 0` on `(r', r]`, give `G_{r'} = 0`.

The hypothesis `r < t` of the lecture is weakened to `r ≤ t` (for `r = t` the suffix is empty).
-/

namespace TangentSplit

open Finset

/-- The carry at cut `r`: `G_r = Σ_{i ≤ r} p^i d_i`. -/
def G (p : ℕ) (d : ℕ → ℤ) (r : ℕ) : ℤ := ∑ i ∈ range (r + 1), (p : ℤ) ^ i * d i

/-- Suffix form of the carry. -/
theorem carry_suffix (p r t : ℕ) (d : ℕ → ℤ) (hrt : r ≤ t)
    (hsum : ∑ i ∈ range (t + 1), (p : ℤ) ^ i * d i = 0) :
    G p d r = -∑ i ∈ Ico (r + 1) (t + 1), (p : ℤ) ^ i * d i := by
  have h := sum_range_add_sum_Ico (fun i => (p : ℤ) ^ i * d i) (Nat.succ_le_succ hrt)
  rw [hsum] at h
  unfold G
  linarith

/-- Divisibility half: from the suffix form and (p). -/
theorem carry_dvd (p r t m : ℕ) (d : ℕ → ℤ) (hrt : r ≤ t)
    (hsum : ∑ i ∈ range (t + 1), (p : ℤ) ^ i * d i = 0)
    (hpad : ∀ i, r < i → i ≤ t → (p : ℤ) ^ m ∣ d i) :
    (p : ℤ) ^ (r + 1 + m) ∣ G p d r := by
  rw [carry_suffix p r t d hrt hsum, dvd_neg]
  apply dvd_sum
  intro i hi
  rw [mem_Ico] at hi
  obtain ⟨c, hc⟩ := hpad i (by omega) (by omega)
  refine ⟨(p : ℤ) ^ (i - (r + 1)) * c, ?_⟩
  rw [hc]
  have : i = (r + 1) + (i - (r + 1)) := by omega
  conv_lhs => rw [this]
  ring

/-- Sharp bound half: from the prefix form and (∞), `|G_r| ≤ p^m (p^(r+1) − 1)`. -/
theorem carry_abs_le (p r m : ℕ) (d : ℕ → ℤ) (hp : 1 ≤ p)
    (hinf : ∀ i, i ≤ r → |d i| ≤ ((p : ℤ) - 1) * (p : ℤ) ^ m) :
    |G p d r| ≤ (p : ℤ) ^ m * ((p : ℤ) ^ (r + 1) - 1) := by
  have hp0 : (0 : ℤ) ≤ p := by positivity
  calc |G p d r| ≤ ∑ i ∈ range (r + 1), |(p : ℤ) ^ i * d i| := abs_sum_le_sum_abs _ _
    _ ≤ ∑ i ∈ range (r + 1), (p : ℤ) ^ i * (((p : ℤ) - 1) * (p : ℤ) ^ m) := by
        apply sum_le_sum
        intro i hi
        rw [mem_range] at hi
        rw [abs_mul, abs_of_nonneg (pow_nonneg hp0 i)]
        exact mul_le_mul_of_nonneg_left (hinf i (by omega)) (pow_nonneg hp0 i)
    _ = (p : ℤ) ^ m * ((∑ i ∈ range (r + 1), (p : ℤ) ^ i) * ((p : ℤ) - 1)) := by
        rw [sum_mul, mul_sum]; apply sum_congr rfl; intro i _; ring
    _ = (p : ℤ) ^ m * ((p : ℤ) ^ (r + 1) - 1) := by rw [geom_sum_mul]

/-- Strict bound half: `|G_r| < p^(r+1+m)`. -/
theorem carry_abs_lt (p r m : ℕ) (d : ℕ → ℤ) (hp : 2 ≤ p)
    (hinf : ∀ i, i ≤ r → |d i| ≤ ((p : ℤ) - 1) * (p : ℤ) ^ m) :
    |G p d r| < (p : ℤ) ^ (r + 1 + m) := by
  have h := carry_abs_le p r m d (by omega) hinf
  have hpm : (0 : ℤ) < (p : ℤ) ^ m := by positivity
  calc |G p d r| ≤ (p : ℤ) ^ m * ((p : ℤ) ^ (r + 1) - 1) := h
    _ < (p : ℤ) ^ m * (p : ℤ) ^ (r + 1) := by nlinarith
    _ = (p : ℤ) ^ (r + 1 + m) := by rw [pow_add]; ring

/-- **Lemma II.6.1 (splitting lemma).** Real-small below the cut and `p`-adically small above
the cut forces the carry to vanish. -/
theorem splitting (p r t m : ℕ) (d : ℕ → ℤ) (hp : 2 ≤ p) (hrt : r ≤ t)
    (hsum : ∑ i ∈ range (t + 1), (p : ℤ) ^ i * d i = 0)
    (hinf : ∀ i, i ≤ r → |d i| ≤ ((p : ℤ) - 1) * (p : ℤ) ^ m)
    (hpad : ∀ i, r < i → i ≤ t → (p : ℤ) ^ m ∣ d i) :
    ∑ i ∈ range (r + 1), (p : ℤ) ^ i * d i = 0 :=
  Int.eq_zero_of_abs_lt_dvd (carry_dvd p r t m d hrt hsum hpad) (carry_abs_lt p r m d hp hinf)

/-- Trimming: levels with `d_i = 0` contribute nothing to the carry. -/
theorem carry_trim (p r r' : ℕ) (d : ℕ → ℤ) (hr : r' ≤ r)
    (hz : ∀ i, r' < i → i ≤ r → d i = 0) : G p d r = G p d r' := by
  unfold G
  rw [← sum_range_add_sum_Ico _ (Nat.succ_le_succ hr)]
  have : ∑ i ∈ Ico (r' + 1) (r + 1), (p : ℤ) ^ i * d i = 0 := by
    apply sum_eq_zero
    intro i hi
    rw [mem_Ico] at hi
    rw [hz i (by omega) (by omega), mul_zero]
  rw [this, add_zero]

/-- Abstract Corollary II.6.2 step: a split at cut `r`, trimmed to `r'`, gives a vanishing
weighted sum on the trimmed prefix `i ≤ r'`. -/
theorem splitting_trim (p r r' t m : ℕ) (d : ℕ → ℤ) (hp : 2 ≤ p) (hrt : r ≤ t) (hr : r' ≤ r)
    (hsum : ∑ i ∈ range (t + 1), (p : ℤ) ^ i * d i = 0)
    (hinf : ∀ i, i ≤ r → |d i| ≤ ((p : ℤ) - 1) * (p : ℤ) ^ m)
    (hpad : ∀ i, r < i → i ≤ t → (p : ℤ) ^ m ∣ d i)
    (hz : ∀ i, r' < i → i ≤ r → d i = 0) :
    ∑ i ∈ range (r' + 1), (p : ℤ) ^ i * d i = 0 := by
  have h := splitting p r t m d hp hrt hsum hinf hpad
  have ht := carry_trim p r r' d hr hz
  unfold G at ht
  rw [← ht]; exact h

end TangentSplit
