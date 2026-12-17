/-
  NoTrap.lean — finite archimedean traps (Exp 68/69).

  Backward branches on rationals x = p/q (3 ∤ q) keep the denominator: the child of p along branch a is the
  numerator c with  m^a p - b q = 3 c.

  * Toys (|m| = 1, |b| bounded): every child of a numerator in [-R, R] is again in [-R, R] once |b q| ≤ 2R
    (`toy_closure_bounded`), so every rational has a FINITE backward closure; the density there evolves by a
    finite matrix (Exp 69: this reproduces the toys' exact exponential rates 0.4940, 0.5845, 0.3524).
  * Collatz (m = 2, b = 1): NO nonempty finite set of unit numerators is closed under the live branches
    (`no_finite_trap`).  Mechanism: valid branches recur with period 2 (4 ≡ 1 mod 3), the sibling ladder
    c ↦ 4c + q never stays ≡ 0 mod 3 twice in a row, and large branches expand (2^a > 3).
-/
import Mathlib.Data.Finset.Max
import Mathlib.Algebra.Order.Group.Unbundled.Int
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/-- Toys: if |s| = 1 (s = m^a with m = ±1), |p| ≤ R and |b q| ≤ 2R, the child c is again in [-R, R]. -/
theorem toy_closure_bounded (s b p q c R : ℤ) (hs : |s| = 1) (hp : |p| ≤ R) (hb : |b * q| ≤ 2 * R)
    (hc : s * p - b * q = 3 * c) : |c| ≤ R := by
  have hsp : |s * p| ≤ R := by rw [abs_mul, hs, one_mul]; exact hp
  rw [abs_le] at hsp hb ⊢
  constructor <;> linarith [hsp.1, hsp.2, hb.1, hb.2]

/-- Validity propagates two branches up: 2^(a+2) p - q = 4 (2^a p - q) + 3 q. -/
theorem valid_step (p q : ℤ) (a : ℕ) (h : (3 : ℤ) ∣ 2 ^ a * p - q) : (3 : ℤ) ∣ 2 ^ (a + 2) * p - q := by
  obtain ⟨c, hc⟩ := h
  exact ⟨4 * c + q, by rw [pow_add]; linear_combination 4 * hc⟩

theorem valid_far (p q : ℤ) (a k : ℕ) (h : (3 : ℤ) ∣ 2 ^ a * p - q) : (3 : ℤ) ∣ 2 ^ (a + 2 * k) * p - q := by
  induction k with
  | zero => simpa using h
  | succ k ih =>
    have := valid_step p q (a + 2 * k) ih
    rwa [show a + 2 * k + 2 = a + 2 * (k + 1) by ring] at this

/-- For units p, q one of the branches a = 1, 2 is valid. -/
theorem valid_start (p q : ℤ) (hp : ¬ (3 : ℤ) ∣ p) (hq : ¬ (3 : ℤ) ∣ q) :
    (3 : ℤ) ∣ 2 ^ 1 * p - q ∨ (3 : ℤ) ∣ 2 ^ 2 * p - q := by
  norm_num
  have h1 : p % 3 = 1 ∨ p % 3 = 2 := by omega
  have h2 : q % 3 = 1 ∨ q % 3 = 2 := by omega
  rcases h1 with h1 | h1 <;> rcases h2 with h2 | h2 <;> omega

/-- Sibling ladder: the next valid rung has child 4c + q, and c, 4c + q are not both ≡ 0 mod 3. -/
theorem ladder_next (p q c : ℤ) (a : ℕ) (hc : 2 ^ a * p - q = 3 * c) :
    2 ^ (a + 2) * p - q = 3 * (4 * c + q) := by
  rw [pow_add]; linear_combination 4 * hc

theorem live_one (q c : ℤ) (hq : ¬ (3 : ℤ) ∣ q) (h : (3 : ℤ) ∣ c) : ¬ (3 : ℤ) ∣ 4 * c + q := by
  omega

/-- Expansion: a large branch produces a child larger than its parent. -/
theorem grow (p q c : ℤ) (a : ℕ) (hc : 2 ^ a * p - q = 3 * c) (hp : 1 ≤ |p|)
    (hbig : 3 * |p| + |q| < 2 ^ a) : |p| < |c| := by
  have h2 : (0 : ℤ) < 2 ^ a := by positivity
  have hq1 := le_abs_self q
  have hq2 := neg_abs_le q
  have hc1 := le_abs_self c
  have hc2 := neg_abs_le c
  rcases le_or_gt 0 p with h0 | h0
  · rw [abs_of_nonneg h0] at hp hbig ⊢
    nlinarith
  · rw [abs_of_neg h0] at hp hbig ⊢
    nlinarith

/-- No finite trap for Collatz: no nonempty finite set of unit numerators (fixed unit denominator q) is closed
under the live backward branches  2^a p - q = 3 c,  3 ∤ c. -/
theorem no_finite_trap (q : ℤ) (hq : ¬ (3 : ℤ) ∣ q) (F : Finset ℤ) (hne : F.Nonempty)
    (hunit : ∀ p ∈ F, ¬ (3 : ℤ) ∣ p)
    (hclosed : ∀ p ∈ F, ∀ (a : ℕ) (c : ℤ), 2 ^ a * p - q = 3 * c → ¬ (3 : ℤ) ∣ c → c ∈ F) : False := by
  obtain ⟨p, hpF, hmax⟩ := F.exists_max_image (fun x => |x|) hne
  have hp := hunit p hpF
  have hp0 : 1 ≤ |p| := Int.one_le_abs (by rintro rfl; exact hp (dvd_zero 3))
  -- a valid branch a = a0 + 2K, with 2^a > 3|p| + |q|
  set K : ℕ := (3 * |p| + |q|).toNat with hKdef
  have hKz : ((K : ℕ) : ℤ) = 3 * |p| + |q| := by
    rw [hKdef, Int.toNat_of_nonneg (by positivity)]
  have hKlt : (3 * |p| + |q|) < (2 : ℤ) ^ K := by
    rw [← hKz]; exact_mod_cast K.lt_two_pow_self
  obtain ⟨a0, ha0, hv0⟩ : ∃ a0 : ℕ, 1 ≤ a0 ∧ (3 : ℤ) ∣ 2 ^ a0 * p - q := by
    rcases valid_start p q hp hq with h | h
    · exact ⟨1, le_rfl, h⟩
    · exact ⟨2, by norm_num, h⟩
  set a := a0 + 2 * K
  have hbig : ∀ j : ℕ, 3 * |p| + |q| < (2 : ℤ) ^ (a + j) := fun j =>
    lt_of_lt_of_le hKlt (pow_le_pow_right₀ (by norm_num) (by omega))
  obtain ⟨c, hc⟩ := valid_far p q a0 K hv0
  by_cases h3 : (3 : ℤ) ∣ c
  · -- rung a is dead: use rung a + 2, child 4c + q, which is live
    have hc' := ladder_next p q c a hc
    have hmem := hclosed p hpF (a + 2) (4 * c + q) hc' (live_one q c hq h3)
    have := grow p q (4 * c + q) (a + 2) hc' hp0 (hbig 2)
    linarith [hmax _ hmem]
  · have hmem := hclosed p hpF a c hc h3
    have := grow p q c a hc hp0 (by simpa using hbig 0)
    linarith [hmax _ hmem]
