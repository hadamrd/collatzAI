import TangentLucas
import TangentPairAudit

/-!
# Statement audit for `TangentLucas` (Lecture II.4: Theorem F, Proposition II.4.2)

Non-vacuity (the minimal base-3 pairs of Fact II.1.4, from `TangentPairAudit`):
* `pair1_F`, `pair2_F`, `pair3_F` : `thmF` applies, and the bound is attained:
  `lcm(2, 3^s) = |δ_0| = 6, 6, 18` for `k = 1, 2, 3` (`s = Nat.clog 3 (k+1) = 1, 1, 2`).
* `pair3_digits` : `digit_eq` at `i = 1` (`3 ≤ 3`) on pair 3: digit 1 of `1` and of `19` is `0`.
* `witness3` : `Mq1` at `q = 3` is witnessed by pair 1 itself (`wx 3 = x1`, `wy 3 = y1` on levels 0, 1).

Wrong variants that must fail:
* `pow_succ_fails1`, `pow_succ_fails3` : `3^(s+1) ∣ δ_0` is false for every base-3 tangent pair of order 1
  (resp. 3); refuted by pairs 1 and 3.
* `lucas_composite_fails` : the one-digit Lucas reading `C(n, q^i) ≡ ⌊n/q^i⌋ (mod q)` is false for `q = 4`
  (`n = 6`, `i = 1`: `C(6, 4) = 15 ≡ 3`, digit `1`); so the primality hypothesis of `choose_pow_modEq_digit`
  is used.
* `gap_4q_fails` : `4q ∣ δ_0` fails for order-1 pairs (witness, any `q ≥ 1`; `q = 3` stated).
* `span_fails` : `max(x_t, y_t) ≥ 2q + 3` fails for order-1 pairs (witness, every `q ≥ 2`).
-/

namespace TangentLucasAudit

open TangentPair TangentLucas TangentPairAudit

instance : Fact (Nat.Prime 3) := ⟨Nat.prime_three⟩

theorem clog3_2 : Nat.clog 3 (1 + 1) = 1 := by decide
theorem clog3_3 : Nat.clog 3 (2 + 1) = 1 := by decide
theorem clog3_4 : Nat.clog 3 (3 + 1) = 2 := by decide

theorem pair1_F : Nat.lcm 2 (3 ^ Nat.clog 3 (1 + 1)) ∣ ((x1 0 : ℤ) - y1 0).natAbs ∧
    Nat.lcm 2 (3 ^ Nat.clog 3 (1 + 1)) = ((x1 0 : ℤ) - y1 0).natAbs ∧
    ((x1 0 : ℤ) - y1 0).natAbs = 6 := by
  refine ⟨(thmF 3 1 1 x1 y1 pair1_tangent).2.2.1, ?_, ?_⟩
  · rw [clog3_2]; decide
  · decide

theorem pair2_F : Nat.lcm 2 (3 ^ Nat.clog 3 (2 + 1)) ∣ ((x2 0 : ℤ) - y2 0).natAbs ∧
    Nat.lcm 2 (3 ^ Nat.clog 3 (2 + 1)) = ((x2 0 : ℤ) - y2 0).natAbs ∧
    ((x2 0 : ℤ) - y2 0).natAbs = 6 := by
  refine ⟨(thmF 3 2 2 x2 y2 pair2_tangent).2.2.1, ?_, ?_⟩
  · rw [clog3_3]; decide
  · decide

theorem pair3_F : Nat.lcm 2 (3 ^ Nat.clog 3 (3 + 1)) ∣ ((x3 0 : ℤ) - y3 0).natAbs ∧
    Nat.lcm 2 (3 ^ Nat.clog 3 (3 + 1)) = ((x3 0 : ℤ) - y3 0).natAbs ∧
    ((x3 0 : ℤ) - y3 0).natAbs = 18 := by
  refine ⟨(thmF 3 3 5 x3 y3 pair3_tangent).2.2.1, ?_, ?_⟩
  · rw [clog3_4]; decide
  · decide

theorem pair3_odd : (2 : ℤ) * 3 ^ Nat.clog 3 (3 + 1) ∣ (x3 0 : ℤ) - y3 0 :=
  thmF_odd 3 3 5 (by norm_num) x3 y3 pair3_tangent

theorem pair3_digits : x3 0 / 3 ^ 1 % 3 = y3 0 / 3 ^ 1 % 3 ∧ x3 0 / 3 ^ 1 % 3 = 0 :=
  ⟨digit_eq 3 3 5 x3 y3 pair3_tangent 1 (by norm_num), by decide⟩

theorem pair3_level0 (j : ℕ) (hj : j ≤ 3) :
    ((x3 0).choose j : ℤ) ≡ ((y3 0).choose j : ℤ) [ZMOD 3] :=
  level0_choose 3 3 5 (by norm_num) x3 y3 pair3_tangent j hj

theorem witness3 : (wx 3 0 = x1 0 ∧ wx 3 1 = x1 1) ∧ (wy 3 0 = y1 0 ∧ wy 3 1 = y1 1) := by decide

/-- Wrong variant: `3^(s+1) ∣ δ_0` fails at order 1 (pair 1, `δ_0 = −6`). -/
theorem pow_succ_fails1 : ¬ ∀ (t : ℕ) (x y : ℕ → ℕ), IsTangentPair 3 1 t x y →
    ((3 : ℤ) ^ (Nat.clog 3 (1 + 1) + 1)) ∣ (x 0 : ℤ) - y 0 := by
  intro h
  have := h 1 x1 y1 pair1_tangent
  rw [clog3_2] at this
  revert this; decide

/-- Wrong variant: `3^(s+1) ∣ δ_0` fails at order 3 (pair 3, `δ_0 = −18`, `3^3 = 27`). -/
theorem pow_succ_fails3 : ¬ ∀ (t : ℕ) (x y : ℕ → ℕ), IsTangentPair 3 3 t x y →
    ((3 : ℤ) ^ (Nat.clog 3 (3 + 1) + 1)) ∣ (x 0 : ℤ) - y 0 := by
  intro h
  have := h 5 x3 y3 pair3_tangent
  rw [clog3_4] at this
  revert this; decide

/-- Wrong variant: the one-digit Lucas reading fails for the composite base `4`. -/
theorem lucas_composite_fails :
    ¬ ∀ n i : ℕ, (n.choose (4 ^ i) : ℤ) ≡ ((n / 4 ^ i % 4 : ℕ) : ℤ) [ZMOD 4] := by
  intro h
  have := h 6 1
  revert this; decide

/-- Wrong variant: `4q ∣ δ_0` fails at order 1 (`q = 3`, witness). -/
theorem gap_4q_fails : ¬ ∀ (t : ℕ) (x y : ℕ → ℕ), IsTangentPair 3 1 t x y →
    (4 * 3 : ℤ) ∣ (x 0 : ℤ) - y 0 := by
  intro h
  have := h 1 (wx 3) (wy 3) (witness_order1 3 (by norm_num))
  revert this; decide

/-- Wrong variant: span `≥ 2q + 3` fails at order 1, every `q ≥ 2` (witness). -/
theorem span_fails (q : ℕ) (hq : 2 ≤ q) : ¬ ∀ (t : ℕ) (x y : ℕ → ℕ), IsTangentPair q 1 t x y →
    2 * q + 3 ≤ max (x t) (y t) := by
  intro h
  have := h 1 (wx q) (wy q) (witness_order1 q (by omega))
  rw [witness_span] at this
  omega

end TangentLucasAudit
