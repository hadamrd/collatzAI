/-
  DigitOp.lean — core Lean 4, no Mathlib.  (paper/lq_3adic.md §11.5, item 127)

  Finite facts behind the exact digit-side transfer operator W_v = D W_{v-1} + X_v (e158):
  * `branch_top`  : 2^a (y + 3^v t) - 1 = (2^a y - 1) + 3 * (2^a * 3^(v-1) * t)  for v ≥ 1, i.e. inside one branch
                    the top block of Y = (2^a z - 1)/3 at depth v-1 is the top block of z multiplied by 2^a (plus a carry).
  * `gen27`, `gen81` : 2 generates the units mod 27 (order 18) and mod 81 (order 54), so unit characters are indexed by
                    r mod ord and the marginal of D is diagonal in them.
  * `lift_bij27`  : for every a mod 18, y ↦ 2^a y mod 27 maps {y < 27 : 2^a y ≡ 1 mod 3} bijectively onto
                    {u < 27 : u ≡ 1 mod 3}  (this is why summing over u0 closes the recursion on the marginal).
  * `geom_weight` : (1+θ) Σ_{a<n} (1-θ)^2 θ^(2a) = (1-θ)(1-θ^(2n))  over Int, i.e. Σ p_a^2 = (1-θ)/(1+θ) in the limit.
-/

theorem branch_top (a v y t : Nat) (hv : 1 ≤ v) (hy : 1 ≤ 2^a * y) :
    2^a * (y + 3^v * t) - 1 = (2^a * y - 1) + 3 * (2^a * 3^(v-1) * t) := by
  have h3 : 3^v = 3 * 3^(v-1) := by
    cases v with
    | zero => omega
    | succ n => simp [Nat.pow_succ, Nat.mul_comm]
  rw [h3, Nat.mul_add]
  have : 2^a * (3 * 3^(v-1) * t) = 3 * (2^a * 3^(v-1) * t) := by
    simp only [Nat.mul_assoc, Nat.mul_left_comm]
  omega

/-- every unit mod 27 is a power 2^r, r < 18, and 2^18 ≡ 1 with no smaller positive exponent -/
theorem gen27 : (List.range 27).all (fun u => u % 3 == 0 || (List.range 18).any (fun r => 2^r % 27 == u)) = true ∧
    2^18 % 27 = 1 ∧ (List.range 18).all (fun r => r == 0 || 2^r % 27 != 1) = true := by decide

theorem gen81 : (List.range 81).all (fun u => u % 3 == 0 || (List.range 54).any (fun r => 2^r % 81 == u)) = true ∧
    2^54 % 81 = 1 ∧ (List.range 54).all (fun r => r == 0 || 2^r % 81 != 1) = true := by decide

/-- image list of the lift map, for a given a -/
def liftImg (a : Nat) : List Nat :=
  ((List.range 27).filter (fun y => (2^a * y) % 3 == 1)).map (fun y => (2^a * y) % 27)

theorem lift_bij27 : (List.range 18).all (fun a =>
    (liftImg a).length == 9 &&
    (List.range 27).all (fun u => u % 3 != 1 || (liftImg a).count u == 1)) = true := by decide

def gsum (θ : Int) : Nat → Int
  | 0 => 0
  | n+1 => gsum θ n + (1-θ)^2 * θ^(2*n)

theorem geom_weight (θ : Int) (n : Nat) : (1+θ) * gsum θ n = (1-θ) * (1 - θ^(2*n)) := by
  induction n with
  | zero => simp [gsum]
  | succ n ih =>
    simp only [gsum]
    have e : θ^(2*(n+1)) = θ^(2*n) * θ * θ := by
      rw [show 2*(n+1) = 2*n + 1 + 1 by omega, Int.pow_succ, Int.pow_succ]
    rw [e, Int.mul_add, ih]
    grind

/-- item 133: a T₁ pair (Y, 4Y+1) has a predecessor pair through branches (b, b′) only if b is even and b′ is odd.
    Integer form of 3W′+1 = 2^(b′−b+2)(3W+1) + 2^b′ read mod 3 after multiplying by 2^b:
    2^b ≡ 2^(b′+2) + 2^(b′+b) (mod 3). Checked for all b, b′ < 20; the pattern has period 2 in each variable. -/
theorem t1_pred_parity : (List.range 20).all (fun b => (List.range 20).all (fun b' =>
    (2^b % 3 == (2^(b'+2) + 2^(b'+b)) % 3) == (b % 2 == 0 && b' % 2 == 1))) = true := by decide

/-! item 137: the chain 2Z+1 →(1,1) self-loop, 2Z+1 →(2,1)→ T₁, T₁ →(1,3)→ identity.
    Stated over Int with denominators cleared (Y = 2^{-b}(3W+1) ⇔ 2^b Y = 3W+1); the 3-adic statements are the same
    linear identities, since 2 is cancellable in Z₃. -/
theorem loop_2z1 (W W' Y Y' : Int) (h1 : 2*Y = 3*W + 1) (h2 : 2*Y' = 3*W' + 1) (h : W' = 2*W + 1) : Y' = 2*Y + 1 := by omega
theorem link_2z1_t1 (W W' Y Y' : Int) (h1 : 4*Y = 3*W + 1) (h2 : 2*Y' = 3*W' + 1) (h : W' = 2*W + 1) : Y' = 4*Y + 1 := by omega
theorem link_t1_id (Y Y' Z Z' : Int) (h1 : 2*Z = 3*Y + 1) (h2 : 8*Z' = 3*Y' + 1) (h : Y' = 4*Y + 1) : Z' = Z := by omega

/-! item 145: refined halving.  If (Y, 2Y+1) is a 2Z+1 pair then (Y/2, 4(Y/2)+1) is a T₁ pair with the same second member;
    on the support of 2Z+1 pairs (Y ≡ 2 mod 3, so 2Y+1 ≢ 0) the extra branch term of μ(z/2) = θμ(z) + p₁μ((z−1)/3)1[z≡1]
    vanishes, giving G^{T₁}_w(Y/2, δ) = θ G^{2Z+1}_w(Y, δ) (VERIFIED to 1e-8, e169 check). Integer cores: -/
theorem halve_t1 (Y Yh : Int) (h : 2*Yh = Y) : 4*Yh + 1 = 2*Y + 1 := by omega
theorem pair_support (Y : Int) : (Y % 3 = 1 → (2*Y + 1) % 3 = 0) ∧ (Y % 3 = 2 → (2*Y + 1) % 3 = 2) := by omega
