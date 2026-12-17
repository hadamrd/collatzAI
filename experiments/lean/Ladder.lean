import Mathlib

/-!
# The child ladder (syracuse_tilt.md §9, Exp 50)

Backward Syracuse step with letter a: child_a(x) = (2^a x − 1)/3, defined when 3 ∣ 2^a x − 1.
* `ladder`      : raising the letter by 2 applies τ(c) = 4c + 1 to the child.
* `ladder_mod3` : τ adds 1 mod 3, so along a, a+2, a+4, … exactly every third child is ≡ 0 mod 3 (dead).
Hence Lmin_n(x) = a₀ + min_{i, c+i ≢ 0 (3)} (2i + Lmin_{n−1}(τ^i c)).
-/

namespace Ladder

theorem ladder (a : ℕ) (x c : ℤ) (h : 2 ^ a * x - 1 = 3 * c) :
    2 ^ (a + 2) * x - 1 = 3 * (4 * c + 1) := by
  have : (2 : ℤ) ^ (a + 2) * x = 4 * (2 ^ a * x) := by ring
  rw [this]; linarith

theorem ladder_mod3 (c : ℤ) : (4 * c + 1) % 3 = (c + 1) % 3 := by omega

theorem ladder_iter (i : ℕ) (c : ℤ) : ((fun y : ℤ => 4 * y + 1)^[i] c) % 3 = (c + i) % 3 := by
  induction i generalizing c with
  | zero => simp
  | succ i ih =>
    rw [Function.iterate_succ_apply, ih]; push_cast; omega

end Ladder

#print axioms Ladder.ladder
#print axioms Ladder.ladder_iter
