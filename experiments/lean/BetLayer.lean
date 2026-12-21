import BetTwistPerm
import Mathlib.FieldTheory.Finite.Basic

/-!
# Layer structure of the twist (l2_geometry §7.12, step (a))

Reduction mod 3^n intertwines the twists at consecutive levels:

  T^{(n+1)}_c(y) mod 3^n = T^{(n)}_c(y mod 3^n)      (`twist_red`, any g, c, y).

Hence, for every g, the lifts of level-n vectors (functions of y mod 3^n) form a U_g-invariant subspace at level n+1.
For 3 ∤ g the orthocomplement (the new layer) is invariant too (`orth_twist`, via the Euler period `twist_totient`).
Without 3 ∤ g this fails: for g = 3 the twists with c ≥ 1 are not injective (constant when 2c ≥ n), and the new layer is
not invariant (e281; e.g. level 1, c = 1: h = (1, −1, 0) ↦ (1, 1, 1)).

* `twist_red`     : T^{(n+1)}_c(y) mod 3^n = T^{(n)}_c(y mod 3^n).
* `twist_of_pow`  : g^{2c} ≡ 1 (mod 3^{n+1}) → T_c = id on [0, 3^n).
* `twist_totient` : T_{φ(3^{n+1})k} = id on [0, 3^n) (3 ∤ g).
* `orth_twist`    : h ⊥ lifts → h∘T_i ⊥ lifts (3 ∤ g).
-/

open Finset

namespace BetLayer

open BetTwist

/-- ⌊X/3⌋ mod 3^n only depends on X mod 3^{n+1}, and both twists reduce to it. -/
theorem twist_red (g n c y : ℕ) : twist g (n + 1) c y % 3 ^ n = twist g n c (y % 3 ^ n) := by
  unfold twist
  have e1 : ∀ X : ℕ, X % 3 ^ (n + 1 + 1) / 3 % 3 ^ n = X / 3 % 3 ^ n := by
    intro X
    rw [show 3 ^ (n + 1 + 1) = 3 * 3 ^ (n + 1) by ring, Nat.mod_mul_right_div_self,
      Nat.mod_mod_of_dvd _ (pow_dvd_pow 3 (Nat.le_succ n))]
  have e2 : ∀ X : ℕ, X % 3 ^ (n + 1) / 3 = X / 3 % 3 ^ n := by
    intro X
    rw [show 3 ^ (n + 1) = 3 * 3 ^ n by ring, Nat.mod_mul_right_div_self]
  rw [e1, e2, ← Nat.mod_mul_right_div_self, ← Nat.mod_mul_right_div_self (g ^ (2 * c) * (3 * (y % 3 ^ n) + 1))]
  congr 1
  apply Nat.ModEq.mul_left
  have : 3 * y + 1 = 3 * (y % 3 ^ n) + 1 + 3 * 3 ^ n * (y / 3 ^ n) := by
    have := Nat.mod_add_div y (3 ^ n)
    nlinarith
  rw [this]
  unfold Nat.ModEq
  rw [Nat.add_mul_mod_self_left]

/-- If g^{2c} ≡ 1 (mod 3^{n+1}) then T_c is the identity on [0, 3^n). -/
theorem twist_of_pow (g n c y : ℕ) (h : g ^ (2 * c) % 3 ^ (n + 1) = 1) (hy : y < 3 ^ n) : twist g n c y = y := by
  unfold twist
  have hlt : 3 * y + 1 < 3 ^ (n + 1) := by rw [pow_succ]; omega
  rw [Nat.mul_mod, h, one_mul, Nat.mod_mod, Nat.mod_eq_of_lt hlt]
  omega

/-- Euler: T_N is the identity on [0, 3^n) when φ(3^{n+1}) ∣ N (3 ∤ g). -/
theorem twist_totient (g n k y : ℕ) (hg : Nat.Coprime 3 g) (hy : y < 3 ^ n) :
    twist g n (Nat.totient (3 ^ (n + 1)) * k) y = y := by
  apply twist_of_pow g n _ y _ hy
  have hc : Nat.Coprime g (3 ^ (n + 1)) := Nat.Coprime.pow_right (n + 1) hg.symm
  have he := Nat.ModEq.pow_totient hc
  have h1 : g ^ (2 * (Nat.totient (3 ^ (n + 1)) * k)) = (g ^ Nat.totient (3 ^ (n + 1))) ^ (2 * k) := by
    rw [← pow_mul]; ring_nf
  rw [h1]
  have := he.pow (2 * k)
  rw [one_pow] at this
  rw [this, Nat.one_mod_eq_one]
  exact Nat.one_lt_pow (by omega) (by norm_num) |>.ne'

/-- **The new layer is twist-invariant.** If h (on [0, 3^{n+1})) is orthogonal to every lift G(y mod 3^n), so is h∘T_i
(3 ∤ g). Together with lift invariance (`twist_red`) this splits U_g at level n+1 into lifts ⊕ new layer. -/
theorem orth_twist (g n : ℕ) (hg : Nat.Coprime 3 g) (h : ℕ → ℝ)
    (horth : ∀ G : ℕ → ℝ, ∑ y ∈ range (3 ^ (n + 1)), h y * G (y % 3 ^ n) = 0) (i : ℕ) (G : ℕ → ℝ) :
    ∑ y ∈ range (3 ^ (n + 1)), h (twist g (n + 1) i y) * G (y % 3 ^ n) = 0 := by
  set N := Nat.totient (3 ^ (n + 1)) * (i + 1) with hN
  have hiN : i ≤ N := by
    have : 1 ≤ Nat.totient (3 ^ (n + 1)) := Nat.totient_pos.mpr (by positivity)
    rw [hN]; nlinarith
  set G' : ℕ → ℝ := fun z => G (twist g n (N - i) z)
  have key : ∀ y, G (y % 3 ^ n) = G' (twist g (n + 1) i y % 3 ^ n) := by
    intro y
    have hy : y % 3 ^ n < 3 ^ n := Nat.mod_lt _ (by positivity)
    simp only [G']
    rw [BetLayer.twist_red, ← BetTwistPerm.twist_comp g n i (N - i) _ hg, show i + (N - i) = N by omega,
      hN, twist_totient g n (i + 1) _ hg hy]
  simp_rw [key]
  rw [BetTwistPerm.sum_twist g (n + 1) i hg (fun z => h z * G' (z % 3 ^ n))]
  exact horth G'

end BetLayer
