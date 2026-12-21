import BetPoissonElem

/-!
# The twist is a permutation, and twists compose (l2_geometry §7.10)

For g coprime to 3, the twist T_c(y) = (g^{2c}(3y+1) mod 3^{n+1}) / 3 of `BetTwist` satisfies:

* `three_twist_add_one` : 3·T_c(y) + 1 = g^{2c}(3y+1) mod 3^{n+1}  (T_c is multiplication by g^{2c} on 1+3ℤ);
* `twist_comp`          : T_{c+d} = T_d ∘ T_c, hence `twist_iter` : T_c = (T_1)^[c] (the operator U_g of §7.10);
* `twist_lt`            : T_c maps [0, 3^n) into itself;
* `twist_injOn`         : T_c is injective on [0, 3^n);
* `sum_twist`           : Σ_{y<3^n} F(T_c y) = Σ_{y<3^n} F(y)  (T_c is a permutation, so U_g is unitary).

These are the combinatorial facts behind the resolvent form Q_{n+1}/Q_n = 3(1−θ)²(1+θ²)‖(I−θ²U_g)^{-1}f_n‖²/‖f_n‖².
-/

open Finset

namespace BetTwistPerm

open BetTwist

theorem three_twist_add_one (g n c y : ℕ) (hg : Nat.Coprime 3 g) :
    3 * twist g n c y + 1 = g ^ (2 * c) * (3 * y + 1) % 3 ^ (n + 1) := by
  have h := valid_shift g n c y hg
  unfold twist
  omega

/-- Twists compose: T_{c+d} = T_d ∘ T_c. -/
theorem twist_comp (g n c d y : ℕ) (hg : Nat.Coprime 3 g) :
    twist g n (c + d) y = twist g n d (twist g n c y) := by
  rw [show twist g n d (twist g n c y) = g ^ (2 * d) * (3 * twist g n c y + 1) % 3 ^ (n + 1) / 3 from rfl,
    three_twist_add_one g n c y hg, Nat.mul_mod_mod]
  unfold twist
  rw [show 2 * (c + d) = 2 * d + 2 * c by ring, pow_add, mul_assoc]

/-- T_c is the c-th iterate of T_1. -/
theorem twist_iter (g n c y : ℕ) (hg : Nat.Coprime 3 g) (hy : y < 3 ^ n) :
    twist g n c y = (twist g n 1)^[c] y := by
  induction c with
  | zero => simpa using BetPoissonElem.twist_zero g n y hy
  | succ c ih => rw [twist_comp g n c 1 y hg, ih, Function.iterate_succ_apply']

theorem twist_lt (g n c y : ℕ) : twist g n c y < 3 ^ n := by
  unfold twist
  have h := Nat.mod_lt (g ^ (2 * c) * (3 * y + 1)) (show 0 < 3 ^ (n + 1) by positivity)
  rw [pow_succ] at h
  omega

theorem twist_injOn (g n c : ℕ) (hg : Nat.Coprime 3 g) :
    Set.InjOn (twist g n c) (range (3 ^ n) : Set ℕ) := by
  intro y hy y' hy' h
  simp only [coe_range, Set.mem_Iio] at hy hy'
  have e : g ^ (2 * c) * (3 * y + 1) % 3 ^ (n + 1) = g ^ (2 * c) * (3 * y' + 1) % 3 ^ (n + 1) := by
    rw [← three_twist_add_one g n c y hg, ← three_twist_add_one g n c y' hg, h]
  have hcop : Nat.Coprime (3 ^ (n + 1)) (g ^ (2 * c)) :=
    Nat.Coprime.pow (n + 1) (2 * c) hg
  have hm : 3 * y + 1 ≡ 3 * y' + 1 [MOD 3 ^ (n + 1)] :=
    Nat.ModEq.cancel_left_of_coprime hcop e
  have h1 : 3 * y + 1 < 3 ^ (n + 1) := by rw [pow_succ]; omega
  have h2 : 3 * y' + 1 < 3 ^ (n + 1) := by rw [pow_succ]; omega
  have := Nat.ModEq.eq_of_lt_of_lt hm h1 h2
  omega

/-- T_c permutes [0, 3^n): sums over the level are twist-invariant. -/
theorem sum_twist {M : Type*} [AddCommMonoid M] (g n c : ℕ) (hg : Nat.Coprime 3 g) (F : ℕ → M) :
    ∑ y ∈ range (3 ^ n), F (twist g n c y) = ∑ y ∈ range (3 ^ n), F y := by
  have himg : (range (3 ^ n)).image (twist g n c) = range (3 ^ n) := by
    apply eq_of_subset_of_card_le
    · intro z hz
      obtain ⟨y, -, rfl⟩ := mem_image.mp hz
      exact mem_range.mpr (twist_lt g n c y)
    · rw [card_image_of_injOn (twist_injOn g n c hg)]
  conv_rhs => rw [← himg]
  rw [sum_image (twist_injOn g n c hg)]

end BetTwistPerm
