import Mathlib.NumberTheory.Multiplicity
import Mathlib.RingTheory.Coprime.Lemmas
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum

/-!
# LadderCycle — the sibling ladder is a full cycle at every 3-adic scale (Exp 67; ideas.md I22)

Backward step with multiplier m (m = 2 is Collatz): child_a(x) = (m^a x − 1)/3.
* `ladder_gen`   : raising the letter by 2 maps the child c to τ(c) = m²c + k, where m² − 1 = 3k.
* `step_mod3`    : τ(c) ≡ c + k (mod 3). DICHOTOMY: if 3 ∤ k the siblings cycle through all classes mod 3
                   (exactly one in three dead); if 3 ∣ k they all share one class (all dead or all alive).
* `closed_form`  : for m = 2 (τ c = 4c + 1): 3·τ^i(c) + 1 = 4^i·(3c + 1).
* `cycle_iff`    : 3^n ∣ τ^i(c) − c  ↔  3^n ∣ i   (lifting the exponent: v₃(4^i − 1) = 1 + v₃(i)).
* `distinct`     : the siblings τ^i(c), i < 3^n, are pairwise distinct mod 3^n — the ladder is a FULL cycle
                   mod every 3^n (Hull–Dobell for this affine map).
-/

namespace LadderCycle

theorem ladder_gen (m : ℤ) (a : ℕ) (x c k : ℤ) (h : m ^ a * x - 1 = 3 * c) (hk : m ^ 2 - 1 = 3 * k) :
    m ^ (a + 2) * x - 1 = 3 * (m ^ 2 * c + k) := by
  have e : m ^ (a + 2) * x = m ^ 2 * (m ^ a * x) := by ring
  rw [e]; linear_combination m ^ 2 * h + hk

theorem step_mod3 (m c k : ℤ) (hk : m ^ 2 - 1 = 3 * k) : (m ^ 2 * c + k) % 3 = (c + k) % 3 := by
  have e : m ^ 2 * c + k = c + k + 3 * (k * c) := by
    have : m ^ 2 = 3 * k + 1 := by linarith
    rw [this]; ring
  rw [e, Int.add_mul_emod_self_left]

/-- the Collatz ladder τ(c) = 4c + 1 -/
def τ (c : ℤ) : ℤ := 4 * c + 1

theorem closed_form (i : ℕ) (c : ℤ) : 3 * (τ^[i] c) + 1 = 4 ^ i * (3 * c + 1) := by
  induction i generalizing c with
  | zero => simp
  | succ i ih =>
    rw [Function.iterate_succ_apply, ih]
    simp only [τ]; ring

/-- lifting the exponent for 4^i − 1 at p = 3 -/
theorem pow_dvd_iff (n i : ℕ) : 3 ^ (n + 1) ∣ 4 ^ i - 1 ↔ 3 ^ n ∣ i := by
  have : Fact (Nat.Prime 3) := ⟨Nat.prime_three⟩
  rcases Nat.eq_zero_or_pos i with rfl | hi
  · simp
  have hne : 4 ^ i - 1 ≠ 0 := by
    have : 1 < 4 ^ i := Nat.one_lt_pow hi.ne' (by norm_num)
    omega
  have lte : padicValNat 3 (4 ^ i - 1 ^ i) = padicValNat 3 (4 - 1) + padicValNat 3 i :=
    padicValNat.pow_sub_pow (⟨1, rfl⟩ : Odd 3) (by norm_num) (by norm_num) (by norm_num) hi.ne'
  rw [one_pow] at lte
  have h3 : padicValNat 3 (4 - 1) = 1 := by norm_num
  rw [padicValNat_dvd_iff_le hne, padicValNat_dvd_iff_le hi.ne', lte, h3]
  omega

theorem cycle_iff (n i : ℕ) (c : ℤ) : (3 : ℤ) ^ n ∣ τ^[i] c - c ↔ 3 ^ n ∣ i := by
  have hc : 3 * (τ^[i] c - c) = ((4 : ℤ) ^ i - 1) * (3 * c + 1) := by
    have := closed_form i c; linear_combination this
  have cop : IsCoprime ((3 : ℤ) ^ (n + 1)) (3 * c + 1) := by
    apply IsCoprime.pow_left
    refine ⟨-c, 1, by ring⟩
  have key : (3 : ℤ) ^ n ∣ τ^[i] c - c ↔ (3 : ℤ) ^ (n + 1) ∣ ((4 : ℤ) ^ i - 1) := by
    constructor
    · intro h
      have h1 : (3 : ℤ) ^ (n + 1) ∣ ((4 : ℤ) ^ i - 1) * (3 * c + 1) := by
        rw [← hc, pow_succ, mul_comm ((3 : ℤ) ^ n) 3]; exact mul_dvd_mul_left 3 h
      exact cop.dvd_of_dvd_mul_right h1
    · intro h
      have h1 : (3 : ℤ) ^ (n + 1) ∣ 3 * (τ^[i] c - c) := by
        rw [hc]; exact Dvd.dvd.mul_right h _
      rw [pow_succ, mul_comm ((3 : ℤ) ^ n) 3] at h1
      exact (mul_dvd_mul_iff_left (by norm_num : (3 : ℤ) ≠ 0)).mp h1
  rw [key]
  have hnat : ((4 : ℤ) ^ i - 1) = ((4 ^ i - 1 : ℕ) : ℤ) := by
    have : 1 ≤ 4 ^ i := Nat.one_le_pow _ _ (by norm_num)
    push_cast [Nat.cast_sub this]; ring
  rw [hnat, show ((3 : ℤ) ^ (n + 1)) = ((3 ^ (n + 1) : ℕ) : ℤ) by push_cast; ring, Int.natCast_dvd_natCast]
  exact pow_dvd_iff n i

/-- the siblings τ^i c (i < 3^n) are pairwise distinct modulo 3^n: a full cycle at every scale -/
theorem distinct (n i j : ℕ) (c : ℤ) (hij : j < i) (hi : i < 3 ^ n) :
    ¬ (3 : ℤ) ^ n ∣ τ^[i] c - τ^[j] c := by
  intro h
  have e : τ^[i] c = τ^[i - j] (τ^[j] c) := by
    rw [← Function.iterate_add_apply, Nat.sub_add_cancel hij.le]
  rw [e, cycle_iff] at h
  have : 0 < i - j := by omega
  have := Nat.le_of_dvd this h
  omega

end LadderCycle

#print axioms LadderCycle.ladder_gen
#print axioms LadderCycle.step_mod3
#print axioms LadderCycle.cycle_iff
#print axioms LadderCycle.distinct
