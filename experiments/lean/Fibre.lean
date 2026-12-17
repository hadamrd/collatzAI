import Mathlib

/-!
# Lemma 19a: predecessors of x are exactly the points of one fibre mod 3^k

`paper/stepanov_program.md` §2. T is the shortcut Collatz map on ℤ. For a parity word `v` (true = odd step) define
the odd count `k v` and the numerator `c v` recursively:
  `c (odd :: w) = 3^(k w) + 2·c w`,  `c (even :: w) = 2·c w`
(this is c_v = Σ_i 3^(k-1-i) 2^(j_i), written from the front).

* `key`   : `2^L·x = 3^k·y + c v  ↔  (parity word of y of length L is v) ∧ T^L y = x`   (for every integer y, x).
* `fibre` : for x > 0:  (∃ y > 0 with parity word v and T^L y = x)  ↔  3^k ∣ 2^L·x − c v.
            Positivity of y is automatic: T maps non-positive integers to non-positive integers.
* `word_unique` : one predecessor y determines its word, so distinct words in a fibre give distinct predecessors.
-/

namespace Fibre

/-- The shortcut Collatz map on ℤ. -/
def T (y : ℤ) : ℤ := if y % 2 = 1 then (3 * y + 1) / 2 else y / 2

/-- Number of odd letters. -/
def k : List Bool → ℕ
  | [] => 0
  | true :: w => k w + 1
  | false :: w => k w

/-- The numerator c_v, built from the front of the word. -/
def c : List Bool → ℤ
  | [] => 0
  | true :: w => 3 ^ k w + 2 * c w
  | false :: w => 2 * c w

/-- The parity word of `y` of length `n`. -/
def par : ℕ → ℤ → List Bool
  | 0, _ => []
  | n + 1, y => (if y % 2 = 1 then true else false) :: par n (T y)

lemma T_odd {y : ℤ} (h : y % 2 = 1) : 2 * T y = 3 * y + 1 := by
  unfold T; rw [if_pos h]; omega

lemma T_even {y : ℤ} (h : y % 2 = 0) : 2 * T y = y := by
  unfold T; rw [if_neg (by omega)]; omega

lemma three_pow_mod_two (n : ℕ) : (3 : ℤ) ^ n % 2 = 1 :=
  Int.odd_iff.mp (Odd.pow (by decide))

/-- **Key equivalence.** -/
theorem key (v : List Bool) : ∀ y x : ℤ,
    2 ^ v.length * x = 3 ^ k v * y + c v ↔ (par v.length y = v ∧ T^[v.length] y = x) := by
  induction v with
  | nil => intro y x; simp [k, c, par]; constructor <;> intro h <;> linarith
  | cons a w ih =>
    intro y x
    have hP := three_pow_mod_two (k w)
    cases a with
    | true =>
      simp only [List.length_cons, k, c, par, Function.iterate_succ_apply, List.cons.injEq]
      have e1 : (2 : ℤ) ^ (w.length + 1) * x = 2 * (2 ^ w.length * x) := by ring
      have e2 : (3 : ℤ) ^ (k w + 1) * y + (3 ^ k w + 2 * c w) = 3 ^ k w * (3 * y + 1) + 2 * c w := by ring
      rw [e1, e2]
      constructor
      · intro h
        have hmod : (3 ^ k w * (3 * y + 1)) % 2 = (3 * y + 1) % 2 := by
          rw [Int.mul_emod, hP, one_mul, Int.emod_emod_of_dvd _ (by norm_num)]
        generalize hA : (2 : ℤ) ^ w.length * x = A at h
        generalize hQ : (3 : ℤ) ^ k w * (3 * y + 1) = Q at h hmod
        have hy : y % 2 = 1 := by omega
        have hT := T_odd hy
        have h2 : 2 * ((2 : ℤ) ^ w.length * x) = 2 * (3 ^ k w * T y + c w) := by
          linear_combination 2 * hA + h - hQ - (3 : ℤ) ^ k w * hT
        have hih := (ih (T y) x).mp (by linarith)
        exact ⟨⟨by simp [hy], hih.1⟩, hih.2⟩
      · rintro ⟨hpar, hit⟩
        have hy : y % 2 = 1 := by
          by_contra hc; simp [hc] at hpar
        have hT := T_odd hy
        have := (ih (T y) x).mpr ⟨hpar.2, hit⟩
        have e3 : (3 : ℤ) ^ k w * (3 * y + 1) = 3 ^ k w * (2 * T y) := by rw [hT]
        rw [e3]; linarith
    | false =>
      simp only [List.length_cons, k, c, par, Function.iterate_succ_apply, List.cons.injEq]
      have e1 : (2 : ℤ) ^ (w.length + 1) * x = 2 * (2 ^ w.length * x) := by ring
      rw [e1]
      constructor
      · intro h
        have hmod : (3 ^ k w * y) % 2 = y % 2 := by
          rw [Int.mul_emod, hP, one_mul, Int.emod_emod_of_dvd _ (by norm_num)]
        generalize hQ : (3 : ℤ) ^ k w * y = Q at h hmod
        generalize hA : (2 : ℤ) ^ w.length * x = A at h
        have hy : y % 2 = 0 := by omega
        have hT := T_even hy
        have h2 : 2 * ((2 : ℤ) ^ w.length * x) = 2 * (3 ^ k w * T y + c w) := by
          linear_combination 2 * hA + h - hQ - (3 : ℤ) ^ k w * hT
        have hih := (ih (T y) x).mp (by linarith)
        exact ⟨⟨by simp [hy], hih.1⟩, hih.2⟩
      · rintro ⟨hpar, hit⟩
        have hy : y % 2 = 0 := by
          rcases Int.emod_two_eq_zero_or_one y with h | h
          · exact h
          · simp [h] at hpar
        have hT := T_even hy
        have := (ih (T y) x).mpr ⟨hpar.2, hit⟩
        have e3 : (3 : ℤ) ^ k w * y = 3 ^ k w * (2 * T y) := by rw [hT]
        rw [e3]; linarith

lemma T_nonpos {y : ℤ} (h : y ≤ 0) : T y ≤ 0 := by
  unfold T; split_ifs <;> omega

lemma iterate_nonpos (n : ℕ) : ∀ {y : ℤ}, y ≤ 0 → T^[n] y ≤ 0 := by
  induction n with
  | zero => intro y h; simpa using h
  | succ n ih => intro y h; rw [Function.iterate_succ_apply]; exact ih (T_nonpos h)

/-- **Lemma 19a.** For x > 0, the positive predecessors of x with parity word v exist iff x lies in the fibre
`3^k ∣ 2^L·x − c v`; positivity is automatic. -/
theorem fibre (v : List Bool) {x : ℤ} (hx : 0 < x) :
    (∃ y : ℤ, 0 < y ∧ par v.length y = v ∧ T^[v.length] y = x) ↔ (3 : ℤ) ^ k v ∣ 2 ^ v.length * x - c v := by
  constructor
  · rintro ⟨y, -, hpar, hit⟩
    have := (key v y x).mpr ⟨hpar, hit⟩
    exact ⟨y, by linarith⟩
  · rintro ⟨y, hy⟩
    have h := (key v y x).mp (by linarith)
    refine ⟨y, ?_, h.1, h.2⟩
    by_contra hneg
    have := iterate_nonpos v.length (not_lt.mp hneg)
    rw [h.2] at this; linarith

/-- Distinct words give distinct predecessors: the word of a predecessor is its parity word. -/
theorem word_unique {v v' : List Bool} (hl : v.length = v'.length) {y : ℤ}
    (h : par v.length y = v) (h' : par v'.length y = v') : v = v' := by
  rw [← h, ← h', hl]

/-- Sanity checks against hand computation: 7 → 11 → 17 → 26 → 13 (word: odd, odd, odd, even). -/
example : par 4 7 = [true, true, true, false] := by decide
example : T^[4] 7 = 13 := by decide
example : (2 : ℤ) ^ 4 * 13 = 3 ^ k [true, true, true, false] * 7 + c [true, true, true, false] := by decide

end Fibre

#print axioms Fibre.key
#print axioms Fibre.fibre
#print axioms Fibre.word_unique
