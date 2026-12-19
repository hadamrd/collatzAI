/-
  FirstSep.lean — core Lean 4, no Mathlib.  (paper/lq_3adic.md §11.5, item 105)

  First-separation identity for the ladder comparison.  For v₃(j) = v the state
  T_j(z) = 4^j z + (4^j − 1)/3 is, mod 3^(v+1), a shift of the top digit by ±3^v (`shift_top_*`, decided for small v).
  Writing a_d(y) = μ_{v+1}(y + d·3^v), d = 0,1,2:
     K_{v+1}(T_j) = 3^{v+1} Σ_y E(y),   Q_v = 3^v Σ_y (a₀+a₁+a₂)²,   Q_{v+1} = 3^{v+1} Σ_y (a₀²+a₁²+a₂²),
  with E = a₀a₁ + a₁a₂ + a₂a₀ (a cyclic shift on three digits meets every unordered pair once).
  (1) `sq3`/`sum_sq3`: Σ(a₀+a₁+a₂)² = Σ(a₀²+a₁²+a₂²) + 2ΣE   ⟹   2·K_{v+1}(T_j) = 3·Q_v − Q_{v+1}  (any measure);
  (2) `pair_le`/`sumE_le`: ΣE ≤ Σ(a₀²+a₁²+a₂²)   ⟹   K_{v+1}(T_j) ≤ Q_v  (first separation never violates the comparison).
  Values are Nat (scaled masses); the real statement follows by clearing the common denominator.
-/

def ssum : Nat → (Nat → Nat) → Nat
  | 0, _ => 0
  | n + 1, f => ssum n f + f n

theorem ssum_add (f g : Nat → Nat) : ∀ n, ssum n (fun y => f y + g y) = ssum n f + ssum n g := by
  intro n
  induction n with
  | zero => rfl
  | succ n ih =>
    show ssum n (fun y => f y + g y) + (f n + g n) = (ssum n f + f n) + (ssum n g + g n)
    rw [ih]; omega

theorem ssum_mul (c : Nat) (f : Nat → Nat) : ∀ n, ssum n (fun y => c * f y) = c * ssum n f := by
  intro n
  induction n with
  | zero => rfl
  | succ n ih =>
    show ssum n (fun y => c * f y) + c * f n = c * (ssum n f + f n)
    rw [ih, Nat.mul_add]

theorem ssum_le (f g : Nat → Nat) (h : ∀ y, f y ≤ g y) : ∀ n, ssum n f ≤ ssum n g := by
  intro n
  induction n with
  | zero => exact Nat.le_refl _
  | succ n ih => exact Nat.add_le_add ih (h n)

/-- pointwise: (a+b+c)² = a²+b²+c² + 2(ab+bc+ca). -/
theorem sq3 (a b c : Nat) :
    (a + b + c) * (a + b + c) = (a * a + b * b + c * c) + 2 * (a * b + b * c + c * a) := by
  simp only [Nat.add_mul, Nat.mul_add, Nat.mul_comm b a, Nat.mul_comm c a, Nat.mul_comm c b]
  omega

theorem sum_sq3 (a b c : Nat → Nat) (n : Nat) :
    ssum n (fun y => (a y + b y + c y) * (a y + b y + c y))
      = ssum n (fun y => a y * a y + b y * b y + c y * c y)
        + 2 * ssum n (fun y => a y * b y + b y * c y + c y * a y) := by
  rw [← ssum_mul, ← ssum_add]
  exact congrArg (ssum n) (funext fun y => sq3 (a y) (b y) (c y))

/-- 2ab ≤ a² + b². -/
theorem two_mul_le (a b : Nat) : 2 * (a * b) ≤ a * a + b * b := by
  rcases Nat.le_total a b with h | h
  · obtain ⟨d, rfl⟩ := Nat.exists_eq_add_of_le h
    simp only [Nat.add_mul, Nat.mul_add, Nat.mul_comm d a]
    omega
  · obtain ⟨d, rfl⟩ := Nat.exists_eq_add_of_le h
    simp only [Nat.add_mul, Nat.mul_add, Nat.mul_comm d b]
    omega

theorem pair_le (a b c : Nat) : a * b + b * c + c * a ≤ a * a + b * b + c * c := by
  have h1 := two_mul_le a b; have h2 := two_mul_le b c; have h3 := two_mul_le c a
  omega

/-- First separation, scaled: 3·ΣE ≤ Σ(a₀+a₁+a₂)²  ⟺  K_{v+1}(T_j) ≤ Q_v. -/
theorem first_sep_le (a b c : Nat → Nat) (n : Nat) :
    3 * ssum n (fun y => a y * b y + b y * c y + c y * a y)
      ≤ ssum n (fun y => (a y + b y + c y) * (a y + b y + c y)) := by
  rw [sum_sq3]
  have := ssum_le _ _ (fun y => pair_le (a y) (b y) (c y)) n
  omega

/-- Top-digit shift: for v₃(j) = v, T_j(z) − z ≡ ±3^v (mod 3^(v+1)) for every z (decided, v ≤ 3, all j < 3^(v+1)). -/
def Tj (j z M : Nat) : Nat := (4 ^ j % (3 * M) * z + (4 ^ j % (3 * M) - 1) / 3) % M
def shiftOK (v : Nat) : Bool :=
  (List.range (3 ^ (v + 1))).all fun j =>
    !(j % 3 ^ v == 0 && j % 3 ^ (v + 1) != 0) ||
    (List.range (3 ^ (v + 1))).all fun z =>
      let d := (Tj j z (3 ^ (v + 1)) + 3 ^ (v + 1) - z) % 3 ^ (v + 1)
      d == 3 ^ v || d == 2 * 3 ^ v
example : shiftOK 0 = true := by decide
example : shiftOK 1 = true := by decide
set_option maxRecDepth 100000 in
example : shiftOK 2 = true := by decide

-- non-vacuity: a = (1,2), b = (3,0), c = (0,5) at n = 2
example : ssum 2 (fun y => ([1,2].getD y 0 + [3,0].getD y 0 + [0,5].getD y 0) * ([1,2].getD y 0 + [3,0].getD y 0 + [0,5].getD y 0)) = 65 := by decide

#print axioms sum_sq3
#print axioms first_sep_le
