/-
  Carry.lean — core Lean 4, no Mathlib.

  The structural fact behind Claim 2' step (I) in paper/hochman_3adic.md:
  in Z_3 (here: naturals mod 3^(k+m)) carries go from coarse digits to fine digits only.
  If x = a + 3^k u and y = b + 3^k v with prefixes a, b < 3^k, then the m-digit window of x + y
  above position k equals (u + v + c) mod 3^m, where the carry c = (a+b)/3^k is in {0,1} and
  depends ONLY on the prefixes.  Hence, conditional on both prefixes, the window of the sum is
  an exact convolution (shifted by a constant) of the two windows in Z/3^m.

  Also: the ball identity used for exact dimensionality (paper/exact_dim_3adic.md):
  for the map phi(y) = c*(3y+1) with c a 3-adic unit, phi(y + 3^(n-1) z) = phi(y) + 3^n (c z);
  in naturals mod 3^n: two inputs agreeing mod 3^(n-1) have images agreeing mod 3^n.
-/

theorem window_mod (k m r w : Nat) (hr : r < 3 ^ k) :
    (r + 3 ^ k * w) % 3 ^ (k + m) = r + 3 ^ k * (w % 3 ^ m) := by
  have hpos : 0 < 3 ^ k := Nat.pow_pos (by decide)
  rw [Nat.pow_add, Nat.mod_mul]
  have h1 : (r + 3 ^ k * w) % 3 ^ k = r := by
    rw [Nat.add_mul_mod_self_left, Nat.mod_eq_of_lt hr]
  have h2 : (r + 3 ^ k * w) / 3 ^ k = w := by
    rw [Nat.add_mul_div_left _ _ hpos, Nat.div_eq_of_lt hr, Nat.zero_add]
  rw [h1, h2]

/-- Window of a sum = (sum of windows + carry) mod 3^m, carry determined by the prefixes. -/
theorem window_add (k m a b u v : Nat) :
    ((a % 3 ^ k + 3 ^ k * u) + (b % 3 ^ k + 3 ^ k * v)) % 3 ^ (k + m)
      = (a % 3 ^ k + b % 3 ^ k) % 3 ^ k
        + 3 ^ k * ((u + v + (a % 3 ^ k + b % 3 ^ k) / 3 ^ k) % 3 ^ m) := by
  have hpos : 0 < 3 ^ k := Nat.pow_pos (by decide)
  have hs : (a % 3 ^ k + 3 ^ k * u) + (b % 3 ^ k + 3 ^ k * v)
      = (a % 3 ^ k + b % 3 ^ k) % 3 ^ k
        + 3 ^ k * (u + v + (a % 3 ^ k + b % 3 ^ k) / 3 ^ k) := by
    have hd := Nat.mod_add_div (a % 3 ^ k + b % 3 ^ k) (3 ^ k)
    rw [Nat.mul_add, Nat.mul_add]
    omega
  rw [hs]
  exact window_mod k m _ _ (Nat.mod_lt _ hpos)

/-- The carry is 0 or 1. -/
theorem carry_le_one (k a b : Nat) : (a % 3 ^ k + b % 3 ^ k) / 3 ^ k ≤ 1 := by
  have hpos : 0 < 3 ^ k := Nat.pow_pos (by decide)
  have ha := Nat.mod_lt a hpos
  have hb := Nat.mod_lt b hpos
  have : a % 3 ^ k + b % 3 ^ k < 2 * 3 ^ k := by omega
  have := (Nat.div_lt_iff_lt_mul hpos).2 this
  omega

/-- Consequence: given both prefixes, the window of the sum depends only on the two windows
    (mod 3^m). Two pairs of fine parts with equal windows give equal sum-windows. -/
theorem window_add_congr (k m a b u v u' v' : Nat)
    (hu : u % 3 ^ m = u' % 3 ^ m) (hv : v % 3 ^ m = v' % 3 ^ m) :
    ((a % 3 ^ k + 3 ^ k * u) + (b % 3 ^ k + 3 ^ k * v)) % 3 ^ (k + m)
      = ((a % 3 ^ k + 3 ^ k * u') + (b % 3 ^ k + 3 ^ k * v')) % 3 ^ (k + m) := by
  rw [window_add, window_add]
  congr 2
  rw [Nat.add_mod (u + v), Nat.add_mod (u' + v'), Nat.add_mod u, Nat.add_mod u', hu, hv]

/-- Ball identity (Nat form): for phi(y) = c*(3y+1), inputs agreeing mod 3^(n-1)
    have images agreeing mod 3^n. -/
theorem ball_image (c n y z : Nat) :
    (c * (3 * (y + 3 ^ n * z) + 1)) % 3 ^ (n + 1) = (c * (3 * y + 1)) % 3 ^ (n + 1) := by
  have : c * (3 * (y + 3 ^ n * z) + 1) = c * (3 * y + 1) + 3 ^ (n + 1) * (c * z) := by
    rw [Nat.pow_succ]
    simp only [Nat.mul_add, Nat.mul_assoc, Nat.mul_comm, Nat.mul_left_comm]
    omega
  rw [this, Nat.add_mul_mod_self_left]

-- Non-vacuity: concrete instances by evaluation.
-- 3^1 prefix: a=2, b=2 -> carry 1; windows u=1, v=2 (m=1): window of sum = (1+2+1) mod 3 = 1.
example : ((2 % 3 + 3 * 1) + (2 % 3 + 3 * 2)) % 3 ^ 2 = 1 + 3 * 1 := by decide
example : (2 % 3 ^ 1 + 2 % 3 ^ 1) / 3 ^ 1 = 1 := by decide
-- carry 0 case
example : (1 % 3 ^ 1 + 1 % 3 ^ 1) / 3 ^ 1 = 0 := by decide

#print axioms window_add
#print axioms carry_le_one
#print axioms window_add_congr
#print axioms ball_image
