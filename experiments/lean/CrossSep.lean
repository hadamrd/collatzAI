/-
Item 167: integer cores of the near-T1 clean regime.  Core Lean 4, no Mathlib.

(1) Ladder group law, scaled by 3 (T_j(z) = 4^j z + (4^j - 1)/3, so 3*T_j(z) = 3*4^j z + 4^j - 1):
    with X = 4^a, Y = 4^b:  X*(3*Y*z + (Y-1)) + (X-1) = 3*(X*Y)*z + (X*Y - 1),
    i.e. T_a (T_b z) = T_{a+b} z.  Stated over Int (subtraction).
(2) Additivity of the separation parameter: if 4^{3^k u} = 1 + p*eps(u) with p = 3^{k+1}, then
    (1 + p*a)*(1 + p*b) = 1 + p*(a + b + p*(a*b)),
    so eps(u1+u2) = eps(u1) + eps(u2) + p*eps(u1)*eps(u2): additive mod p = 3^{k+1} exactly,
    which is the range c - k <= k + 1, i.e. c <= 2k+1.
-/

theorem ladder_group (X Y z : Int) :
    X * (3 * Y * z + (Y - 1)) + (X - 1) = 3 * (X * Y) * z + (X * Y - 1) := by
  grind

theorem eps_mul (p a b : Nat) :
    (1 + p * a) * (1 + p * b) = 1 + p * (a + b + p * (a * b)) := by
  simp only [Nat.add_mul, Nat.mul_add, Nat.one_mul, Nat.mul_one]
  have h : p * a * (p * b) = p * (p * (a * b)) := by
    rw [Nat.mul_assoc, Nat.mul_left_comm a p b, ← Nat.mul_assoc p p, Nat.mul_assoc]
  rw [h]; omega

/-- consequence: the composed parameter is the sum modulo p -/
theorem eps_add_mod (p a b e : Nat) (hp : 0 < p)
    (h : 1 + p * e = (1 + p * a) * (1 + p * b)) : e % p = (a + b) % p := by
  rw [eps_mul] at h
  have he : e = a + b + p * (a * b) := Nat.eq_of_mul_eq_mul_left hp (by omega)
  subst he
  rw [Nat.add_mul_mod_self_left]

/-- non-vacuity / translation check at k = 1 (p = 9): 4^3 = 64 = 1 + 9*7, 4^6 = 4096 = 1 + 9*455,
    and 455 ≡ 7 + 7 (mod 9) but not (mod 27): additivity holds exactly to 3^{k+1}. -/
example : (4:Nat)^3 = 1 + 9 * 7 ∧ (4:Nat)^6 = 1 + 9 * 455 ∧ 455 % 9 = (7 + 7) % 9 ∧ 455 % 27 ≠ (7 + 7) % 27 := by decide

/-- item 170: the sign flip of the antisymmetric part.  A top-digit offset δ is carried to 2^{b'}·δ by a
    predecessor step; for odd b' this is ≡ -δ (mod 3), for even b' it is ≡ +δ. -/
theorem pow2_odd_mod3 (n : Nat) : 2 ^ (2 * n + 1) % 3 = 2 := by
  induction n with
  | zero => decide
  | succ n ih =>
      have : 2 ^ (2 * (n + 1) + 1) = 4 * 2 ^ (2 * n + 1) := by
        rw [show 2 * (n + 1) + 1 = (2 * n + 1) + 2 by omega, Nat.pow_add]; omega
      rw [this, Nat.mul_mod, ih]

theorem pow2_even_mod3 (n : Nat) : 2 ^ (2 * n) % 3 = 1 := by
  induction n with
  | zero => decide
  | succ n ih =>
      have : 2 ^ (2 * (n + 1)) = 4 * 2 ^ (2 * n) := by
        rw [show 2 * (n + 1) = 2 * n + 2 by omega, Nat.pow_add]; omega
      rw [this, Nat.mul_mod, ih]

/-- item 173: β-unwinding under the (1,1) loop.  The loop predecessor of (α, β) is (α, β_P) with 3·β_P = α + 2β − 1;
    its fixed point is β* = α − 1, and 3·(β_P − β*) = 2·(β − β*): each loop step removes exactly one 3-adic digit
    of the offset from the fixed point (2 is a 3-adic unit). -/
theorem loop_unwind (α β βP : Int) (h : 3 * βP = α + 2 * β - 1) :
    3 * (βP - (α - 1)) = 2 * (β - (α - 1)) := by
  omega

/-- item 174(a): entry offset.  For T_j with 4^j = 4λ (λ = 4^{j-1}): 3β = 4λ − 1.  Its (2,1) predecessor is (2λ, β_P) with
    3β_P = 2λ + 2β − 1, fixed point β* = 2λ − 1, and 9·(β_P − β*) = −4·(λ − 1).  With v₃(λ − 1) = v₃(j − 1) + 1 (LTE),
    v₃(β_P − β*) = v₃(j − 1) − 1 = k − 1 for j = 1 + t·3^k, t a unit. -/
theorem entry_offset (L β βP : Int) (h1 : 3 * β = 4 * L - 1) (h2 : 3 * βP = 2 * L + 2 * β - 1) :
    9 * (βP - (2 * L - 1)) = -4 * (L - 1) := by
  omega

/-- item 176: β-unwinding under any (b,b) self-loop near the identity (c stands for 2^b).
    3β_P = α + c·β − 1 and fixed point (3 − c)·β* = α − 1 give 3·(β_P − β*) = c·(β − β*). -/
theorem loop_unwind_b (α β βP βs c : Int) (h1 : 3 * βP = α + c * β - 1) (h2 : (3 - c) * βs = α - 1) :
    3 * (βP - βs) = c * (β - βs) := by
  grind

/-! Item 179: phase reduction behind the coarse-profile identity
S_c(3^{c-d} j') = Σ_{r mod 3^d} G_c^{(d)}(r) cos(2π r j'/3^d):
for M = B·P (B = 3^d, P = 3^{c-d}), the phase k·(P·j) mod M depends on k only through k mod B. -/
theorem phase_reduction (B P r t j : Nat) :
    ((r + B * t) * (P * j)) % (B * P) = (r * (P * j)) % (B * P) := by
  have h : (r + B * t) * (P * j) = r * (P * j) + (B * P) * (t * j) := by
    rw [Nat.add_mul, Nat.mul_assoc B t (P * j), Nat.mul_left_comm t P j, ← Nat.mul_assoc B P (t * j)]
  rw [h, Nat.add_mul_mod_self_left]

/-- the same with the residue written as k % B. -/
theorem phase_reduction_mod (B P k j : Nat) :
    (k * (P * j)) % (B * P) = ((k % B) * (P * j)) % (B * P) := by
  have := phase_reduction B P (k % B) (k / B) j
  rw [Nat.mod_add_div] at this
  exact this
