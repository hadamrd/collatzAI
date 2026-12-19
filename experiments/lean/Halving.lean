/-
  Halving.lean — core Lean 4, no Mathlib.  (paper/lq_3adic.md §11.5, items 59–62)

  Algebra behind K_m(4Z+1) = θ·K_m(2Z+1) and the closed form R_m = (2θ/(1+θ)) L_m:
  two-map form μ = (1−θ)·φ₁*μ + θ·h*μ, h(z) = z/2  (because φ_{a+1} = h ∘ φ_a).
-/

/-- φ_{a+1} = h ∘ φ_a, cleared: if 2^a·w = 3y+1 and 2·v = w then 2^(a+1)·v = 3y+1 -/
theorem phi_succ_halving (a : Nat) (y w v : Int) (hw : (2 : Int) ^ a * w = 3 * y + 1) (hv : 2 * v = w) :
    (2 : Int) ^ (a + 1) * v = 3 * y + 1 := by
  rw [Int.pow_succ, Int.mul_assoc, hv]; exact hw

/-- (i) φ₁-branch: z = φ₁(y) ⇒ 4z+1 = 3(2y+1) ∈ 3ℤ -/
theorem phi1_branch (y z : Int) (hz : 2 * z = 3 * y + 1) : 4 * z + 1 = 3 * (2 * y + 1) := by omega

/-- (ii) h-branch: z = h(y) ⇒ 4z+1 = 2y+1 -/
theorem h_branch (y z : Int) (hz : 2 * z = y) : 4 * z + 1 = 2 * y + 1 := by omega

/-- (iii) unit support: φ_a(y) is never divisible by 3 -/
theorem unit_support (a : Nat) (y z : Int) (hz : (2 : Int) ^ a * z = 3 * y + 1) : ¬ (3 : Int) ∣ z := by
  intro ⟨k, hk⟩
  subst hk
  have : (2 : Int) ^ a * (3 * k) = 3 * ((2 : Int) ^ a * k) := by
    rw [← Int.mul_assoc, Int.mul_comm ((2 : Int) ^ a) 3, Int.mul_assoc]
  rw [this] at hz
  generalize (2 : Int) ^ a * k = t at hz
  omega

/-- two-branch mixture identity (cleared): Σ(a+b)² = Σa² + Σb² + 2Σab, pointwise form -/
theorem mixture_sq (a b : Int) : (a + b) * (a + b) = a * a + b * b + 2 * (a * b) := by
  rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.mul_comm b a]; omega

/-! Non-vacuity -/
example : 4 * (5 : Int) + 1 = 3 * (2 * 3 + 1) := by decide      -- y = 3, z = φ₁(3) = 5: 21 = 3·7
example : 4 * (3 : Int) + 1 = 2 * 6 + 1 := by decide            -- y = 6, z = h(6) = 3
example : ¬ (3 : Int) ∣ 5 := by decide                          -- φ₁(3) = 5 is a 3-adic unit

#print axioms phi_succ_halving
#print axioms unit_support
#print axioms mixture_sq
