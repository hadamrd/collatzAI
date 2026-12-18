/-
  PairRec.lean — core Lean 4, no Mathlib.

  Arithmetic core of the pair transfer operator (paper/lq_3adic.md §9.3–9.4).
  After multiplying by the unit 2^b, a collision of two first steps
     2^{-b}(3z+1) ≡ α 2^{-b'}(3z'+1) + β   (mod 3^{m+1})
  becomes, with u := α 2^{b-b'} and bt := 2^b β,
     (3z+1) - u(3z'+1) - bt ≡ 0            (mod 3^{m+1}),
  and this holds iff
     3 ∣ bt - 1 + u   and   z - u z' ≡ (bt - 1 + u)/3   (mod 3^m).
  This is the admissibility condition and the image point of the branch (b,b') in the operator 𝓛.
  The diagonal case u = 1, bt = 0 is the ball identity:  3z+1 ≡ 3z'+1 (mod 3^{m+1}) iff z ≡ z' (mod 3^m).
-/

theorem div3_step (m : Nat) (x B : Int) :
    (3 : Int) ^ (m + 1) ∣ 3 * x - B ↔ ((3 : Int) ∣ B ∧ (3 : Int) ^ m ∣ x - B / 3) := by
  constructor
  · intro h
    have h3 : (3 : Int) ∣ 3 * x - B :=
      Int.dvd_trans (Int.dvd_of_emod_eq_zero (by rw [Int.pow_succ]; exact Int.mul_emod_left _ _)) h
    have hB : (3 : Int) ∣ B := by
      have := Int.dvd_sub (Int.dvd_mul_right 3 x) h3
      have e : 3 * x - (3 * x - B) = B := by omega
      rwa [e] at this
    refine ⟨hB, ?_⟩
    obtain ⟨c, rfl⟩ := hB
    have hc : (3 : Int) * c / 3 = c := Int.mul_ediv_cancel_left c (by decide)
    rw [hc]
    have e : 3 * x - 3 * c = 3 * (x - c) := by rw [Int.mul_sub]
    rw [e, Int.pow_succ, Int.mul_comm ((3 : Int) ^ m) 3] at h
    exact (Int.dvd_of_mul_dvd_mul_left (by decide) h)
  · rintro ⟨⟨c, rfl⟩, h⟩
    have hc : (3 : Int) * c / 3 = c := Int.mul_ediv_cancel_left c (by decide)
    rw [hc] at h
    have e : 3 * x - 3 * c = 3 * (x - c) := by rw [Int.mul_sub]
    rw [e, Int.pow_succ, Int.mul_comm ((3 : Int) ^ m) 3]
    exact Int.mul_dvd_mul_left 3 h

theorem pair_collision (m : Nat) (z z' u bt : Int) :
    (3 : Int) ^ (m + 1) ∣ (3 * z + 1) - u * (3 * z' + 1) - bt ↔
      ((3 : Int) ∣ bt - 1 + u ∧ (3 : Int) ^ m ∣ z - u * z' - (bt - 1 + u) / 3) := by
  have e : (3 * z + 1) - u * (3 * z' + 1) - bt = 3 * (z - u * z') - (bt - 1 + u) := by
    rw [Int.mul_add, Int.mul_one, Int.mul_sub, Int.mul_left_comm u 3 z']
    omega
  rw [e]
  exact div3_step m (z - u * z') (bt - 1 + u)

/-- diagonal branch (a = a'): the ball identity in this language -/
theorem diagonal (m : Nat) (z z' : Int) :
    (3 : Int) ^ (m + 1) ∣ (3 * z + 1) - (3 * z' + 1) ↔ (3 : Int) ^ m ∣ z - z' := by
  have := pair_collision m z z' 1 0
  simp only [Int.one_mul, Int.sub_zero] at this
  rw [this]
  constructor
  · rintro ⟨_, h⟩; simpa using h
  · intro h; exact ⟨by decide, by simpa using h⟩

/-! Non-vacuity (m = 1, modulus 9 / 3):
   z = 1, z' = 2, u = 4 (≡ 1 mod 3), bt = 3*1+1 - 4*(3*2+1) = -24 ≡ 0 mod 9 → collision.
   Condition: bt - 1 + u = -21, divisible by 3, /3 = -7; z - u z' = 1 - 8 = -7; -7 - (-7) = 0 ✓. -/
example : (3 : Int) ^ 2 ∣ (3 * 1 + 1) - 4 * (3 * 2 + 1) - (-24) := by decide
example : (3 : Int) ∣ (-24) - 1 + 4 ∧ (3 : Int) ^ 1 ∣ 1 - 4 * 2 - ((-24) - 1 + 4) / 3 := by decide
-- a non-collision: u = 2 (≡ 2 mod 3), bt = 0: 3 ∤ -1 + 2
example : ¬ ((3 : Int) ∣ (0 : Int) - 1 + 2) := by decide

#print axioms pair_collision
#print axioms diagonal
