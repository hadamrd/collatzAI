import BetParity

/-!
# Twist lemma: the cross term of two branches is a twisted autocorrelation (l2_geometry §1, §7.1)

For a multiplier g coprime to 3 and letters a, b = a + 2c, the branch pieces at level n+1 overlap exactly along the
twist y ↦ T_c(y) := (g^{2c}·(3y+1) mod 3^{n+1}) / 3 of the level-n law, i.e. (1+3·T_c y) ≡ g^{2c}(1+3y):

  Σ_x gbrg_a(x)·gbrg_{a+2c}(x) = P(a)·P(a+2c)·Σ_{y<3^n} syrg_n(y)·syrg_n(T_c y).

So the angle between branches a and a+2c depends on the letters only through P(a)P(a+2c) and on the lag c through a
single autocorrelation of the level-n law along g². With `BetParity` (odd lags are orthogonal for g ≡ 2 mod 3) this is
the elementary (Fourier-free) core of the Poisson identity Q_{n+1} = A₂ Σ_c r^{|c|} Q_n^{(c)}.

* `twist` : the twist map T_c.
* `sq_mod_three` : 3 ∤ g → g^{2c} ≡ 1 (mod 3).
* `cross_twist` : the identity above.
-/

open Finset

namespace BetTwist

open BetDefs

/-- The twist T_c(y) = (g^{2c}(3y+1) mod 3^{n+1}) / 3. -/
def twist (g n c y : ℕ) : ℕ := g ^ (2 * c) * (3 * y + 1) % 3 ^ (n + 1) / 3

theorem sq_mod_three (g c : ℕ) (hg : Nat.Coprime 3 g) : g ^ (2 * c) % 3 = 1 := by
  have h3 : g % 3 ≠ 0 := by
    intro h
    have hd : 3 ∣ g := Nat.dvd_of_mod_eq_zero h
    exact absurd (Nat.Coprime.eq_one_of_dvd hg hd) (by norm_num)
  have hg2 : g ^ 2 % 3 = 1 := by
    rw [Nat.pow_mod]
    have : g % 3 = 1 ∨ g % 3 = 2 := by omega
    rcases this with h | h <;> rw [h] <;> norm_num
  rw [pow_mul, Nat.pow_mod, hg2]
  simp

/-- If x is valid for letter a, the letter-(a+2c) residue is the g^{2c}-multiple of the letter-a residue. -/
theorem shift_residue (g n a c x : ℕ) (h : g ^ a * x % 3 ^ (n + 1) % 3 = 1) :
    g ^ (a + 2 * c) * x % 3 ^ (n + 1) = g ^ (2 * c) * (3 * (g ^ a * x % 3 ^ (n + 1) / 3) + 1) % 3 ^ (n + 1) := by
  have e : 3 * (g ^ a * x % 3 ^ (n + 1) / 3) + 1 = g ^ a * x % 3 ^ (n + 1) := by omega
  rw [e]
  conv_rhs => rw [Nat.mul_mod, Nat.mod_mod, ← Nat.mul_mod]
  congr 1
  ring

/-- Validity propagates from letter a to letter a+2c. -/
theorem valid_shift (g n c y : ℕ) (hg : Nat.Coprime 3 g) :
    g ^ (2 * c) * (3 * y + 1) % 3 ^ (n + 1) % 3 = 1 := by
  have hd : (3 : ℕ) ∣ 3 ^ (n + 1) := dvd_pow_self 3 (Nat.succ_ne_zero n)
  rw [Nat.mod_mod_of_dvd _ hd, Nat.mul_mod, sq_mod_three g c hg]
  omega

theorem gbrg_shift (g L : ℕ) (P : ℕ → ℝ) (hg : Nat.Coprime 3 g) (n a c x : ℕ)
    (h : g ^ a * x % 3 ^ (n + 1) % 3 = 1) :
    gbrg g L P n (a + 2 * c) x = P (a + 2 * c) * syrg g L P n (twist g n c (g ^ a * x % 3 ^ (n + 1) / 3)) := by
  unfold gbrg twist
  rw [shift_residue g n a c x h, if_pos (valid_shift g n c _ hg)]

/-- **Twist lemma.** The cross term of branches a and a+2c is P(a)P(a+2c) times the lag-c twisted autocorrelation. -/
theorem cross_twist (g L : ℕ) (P : ℕ → ℝ) (hg : Nat.Coprime 3 g) (n a c : ℕ) :
    ∑ x ∈ range (3 ^ (n + 1)), gbrg g L P n a x * gbrg g L P n (a + 2 * c) x
      = P a * P (a + 2 * c) * ∑ y ∈ range (3 ^ n), syrg g L P n y * syrg g L P n (twist g n c y) := by
  have hb := branch_sum_g g n a hg
    (fun y => P a * P (a + 2 * c) * (syrg g L P n y * syrg g L P n (twist g n c y)))
  rw [mul_sum, ← hb, sum_filter]
  refine sum_congr rfl (fun x _ => ?_)
  by_cases h : g ^ a * x % 3 ^ (n + 1) % 3 = 1
  · rw [if_pos h, gbrg_shift g L P hg n a c x h]
    unfold gbrg
    rw [if_pos h]
    ring
  · rw [if_neg h]
    unfold gbrg
    rw [if_neg h]
    ring

end BetTwist
