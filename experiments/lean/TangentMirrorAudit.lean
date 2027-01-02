import TangentMirror

/-! Statement audit for `TangentMirror`: wrong variants that must fail on concrete paths. -/

namespace TangentMirror

/-- Wrong variant 1: without exchanging the two variables (x ↔ 1/y, y ↔ 1/x), the identity
fails, already for the path `[true]` at x = 2, y = 3 (ℚ). -/
theorem wrong_noswap :
    ¬ ∀ (x y : ℚ), x ≠ 0 → y ≠ 0 → ∀ p : List Bool,
      vsum x y (tau p) = x ^ (p.count false) * y ^ (p.count true) * vsum (1 / x) (1 / y) p := by
  intro h
  have := h 2 3 (by norm_num) (by norm_num) [true]
  norm_num [tau, vsum, w] at this

/-- Wrong variant 2: reversal alone (no R/U swap) is not a mirror: `[true, true]` at x = 2, y = 3. -/
theorem wrong_reverse_only :
    ¬ ∀ (x y : ℚ), x ≠ 0 → y ≠ 0 → ∀ p : List Bool,
      vsum x y p.reverse = x ^ (p.count false) * y ^ (p.count true) * vsum (1 / y) (1 / x) p := by
  intro h
  have := h 2 3 (by norm_num) (by norm_num) [true, true]
  norm_num [vsum, w] at this

/-- Non-vacuity: the merge criterion is not trivially true: RURU and UURR have different vertex
sums at t = 2 (x = 3/2, y = 1/2), and equal ones exactly when 1 + y + 3y² = 0. -/
theorem merge_nontrivial :
    vsum (3 / 2 : ℚ) (1 / 2) [true, false, true, false] ≠ vsum (3 / 2) (1 / 2) [false, false, true, true] := by
  norm_num [vsum, w]

/-- Positive instance (audit suggestion): at t = −1, RUU and UUR (words (1,3) and (3,1)) have equal
vertex sums, and their mirrors RRU and URR have equal vertex sums at 3/t = −3. -/
theorem merge_positive :
    vsum (3 / (-1) : ℚ) (1 / (-1)) [true, false, false] = vsum (3 / (-1)) (1 / (-1)) [false, false, true] ∧
    vsum (3 / (3 / (-1)) : ℚ) (1 / (3 / (-1))) (tau [true, false, false])
      = vsum (3 / (3 / (-1))) (1 / (3 / (-1))) (tau [false, false, true]) := by
  norm_num [vsum, w, tau]

end TangentMirror
