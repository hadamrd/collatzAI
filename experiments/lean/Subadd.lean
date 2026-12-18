/-
  Subadd.lean — core Lean 4, no Mathlib.

  Combinatorial core of the subadditivity (U) in paper/lq_3adic.md §0:
  inside a level-j ball B, mu restricted to B is mu(B) times a MIXTURE of rotated copies of the
  level-m law, and rotations by units PERMUTE the level-m cells.  So the per-ball step is:

     sum_i ( sum_k l_k * x(s_k i) )^(q+1)  <=  (sum_k l_k)^(q+1) * sum_i x(i)^(q+1)

  whenever every s_k preserves the sum of x^(q+1) over the index range (e.g. s_k a permutation).
  Summing over balls gives S_{j+m} <= S_j * S_m (integer-weight form).

  Ingredients: two-term rearrangement -> Chebyshev cross inequality -> weighted power mean
  (sum l y)^(q+1) <= (sum l)^q * sum l y^(q+1)  -> exchange of finite sums.
-/

theorem rearr2 {x1 x2 y1 y2 : Nat} (hx : x1 ≤ x2) (hy : y1 ≤ y2) :
    x1 * y2 + x2 * y1 ≤ x1 * y1 + x2 * y2 := by
  obtain ⟨u, rfl⟩ := Nat.exists_eq_add_of_le hx
  obtain ⟨v, rfl⟩ := Nat.exists_eq_add_of_le hy
  simp only [Nat.mul_add, Nat.add_mul]
  omega

theorem cheb2 (a b q : Nat) : a ^ q * b + b ^ q * a ≤ a ^ q * a + b ^ q * b := by
  rcases Nat.le_total a b with h | h
  · exact rearr2 (Nat.pow_le_pow_left h q) h
  · have := rearr2 (Nat.pow_le_pow_left h q) h
    omega

/-- weighted lists: (weight, value) -/
def wsum : List (Nat × Nat) → Nat
  | [] => 0
  | (l, y) :: t => l * y + wsum t

def wpow (q : Nat) : List (Nat × Nat) → Nat
  | [] => 0
  | (l, y) :: t => l * y ^ q + wpow q t

def lam : List (Nat × Nat) → Nat
  | [] => 0
  | (l, _) :: t => l + lam t

theorem wpow_one : ∀ L, wpow 1 L = wsum L := by
  intro L
  induction L with
  | nil => rfl
  | cons p t ih => obtain ⟨l, y⟩ := p; simp [wpow, wsum, ih]

theorem cross (y q : Nat) : ∀ T : List (Nat × Nat),
    y ^ q * wsum T + y * wpow q T ≤ wpow (q + 1) T + lam T * y ^ (q + 1) := by
  intro T
  induction T with
  | nil => simp [wsum, wpow, lam]
  | cons p t ih =>
      obtain ⟨l, z⟩ := p
      simp only [wsum, wpow, lam]
      have hc := Nat.mul_le_mul_left l (cheb2 y z q)
      rw [Nat.pow_succ, Nat.pow_succ] at *
      simp only [Nat.mul_add, Nat.add_mul, Nat.mul_assoc, Nat.mul_comm, Nat.mul_left_comm] at hc ih ⊢
      omega

theorem cheb (q : Nat) : ∀ L : List (Nat × Nat),
    wpow q L * wsum L ≤ lam L * wpow (q + 1) L := by
  intro L
  induction L with
  | nil => simp [wsum, wpow, lam]
  | cons p t ih =>
      obtain ⟨l, y⟩ := p
      simp only [wsum, wpow, lam]
      have hx := Nat.mul_le_mul_left l (cross y q t)
      rw [Nat.pow_succ] at *
      simp only [Nat.mul_add, Nat.add_mul, Nat.mul_assoc, Nat.mul_comm, Nat.mul_left_comm] at hx ih ⊢
      omega

/-- weighted power mean, integer form -/
theorem pmean (L : List (Nat × Nat)) : ∀ q, (wsum L) ^ (q + 1) ≤ (lam L) ^ q * wpow (q + 1) L := by
  intro q
  induction q with
  | zero => simp [wpow_one]
  | succ q ih =>
      rw [Nat.pow_succ]
      calc wsum L ^ (q + 1) * wsum L
          ≤ (lam L ^ q * wpow (q + 1) L) * wsum L := Nat.mul_le_mul_right _ ih
        _ = lam L ^ q * (wpow (q + 1) L * wsum L) := Nat.mul_assoc _ _ _
        _ ≤ lam L ^ q * (lam L * wpow (q + 1 + 1) L) := Nat.mul_le_mul_left _ (cheb (q + 1) L)
        _ = lam L ^ (q + 1) * wpow (q + 1 + 1) L := by rw [Nat.pow_succ, Nat.mul_assoc]

/-! Finite sums over an index range and the mixture of permuted copies. -/

def rsum : Nat → (Nat → Nat) → Nat
  | 0, _ => 0
  | n + 1, f => rsum n f + f n

theorem rsum_le (f g : Nat → Nat) (h : ∀ i, f i ≤ g i) : ∀ n, rsum n f ≤ rsum n g := by
  intro n
  induction n with
  | zero => simp [rsum]
  | succ n ih => simp only [rsum]; exact Nat.add_le_add ih (h n)

theorem rsum_add (f g : Nat → Nat) : ∀ n, rsum n (fun i => f i + g i) = rsum n f + rsum n g := by
  intro n
  induction n with
  | zero => simp [rsum]
  | succ n ih => simp only [rsum, ih]; omega

theorem rsum_mul (c : Nat) (f : Nat → Nat) : ∀ n, rsum n (fun i => c * f i) = c * rsum n f := by
  intro n
  induction n with
  | zero => simp [rsum]
  | succ n ih => simp only [rsum, ih, Nat.mul_add]

theorem rsum_zero : ∀ n, rsum n (fun _ => 0) = 0 := by
  intro n
  induction n with
  | zero => rfl
  | succ n ih => simp [rsum, ih]

/-- the column at index i: weights l_k with values x (s_k i) -/
def col (ks : List (Nat × (Nat → Nat))) (x : Nat → Nat) (i : Nat) : List (Nat × Nat) :=
  ks.map (fun p => (p.1, x (p.2 i)))

def lamk : List (Nat × (Nat → Nat)) → Nat
  | [] => 0
  | p :: t => p.1 + lamk t

theorem lam_col (x : Nat → Nat) (i : Nat) : ∀ ks, lam (col ks x i) = lamk ks := by
  intro ks
  induction ks with
  | nil => rfl
  | cons p t ih => simp only [col, List.map, lam, lamk] at *; rw [ih]

/-- exchange of sums: sum_i wpow over the column = sum_k l_k * sum_i x(s_k i)^q -/
theorem exchange (q n : Nat) (x : Nat → Nat) : ∀ ks : List (Nat × (Nat → Nat)),
    rsum n (fun i => wpow q (col ks x i)) =
      (ks.map (fun p => p.1 * rsum n (fun i => x (p.2 i) ^ q))).foldr (· + ·) 0 := by
  intro ks
  induction ks with
  | nil => simp [col, wpow, rsum_zero]
  | cons p t ih =>
      simp only [col, List.map, wpow, List.foldr] at *
      rw [rsum_add, rsum_mul, ih]

theorem foldr_const (q n : Nat) (x : Nat → Nat) (P : Nat) : ∀ ks : List (Nat × (Nat → Nat)),
    (∀ p ∈ ks, rsum n (fun i => x (p.2 i) ^ q) = P) →
    (ks.map (fun p => p.1 * rsum n (fun i => x (p.2 i) ^ q))).foldr (· + ·) 0 = lamk ks * P := by
  intro ks
  induction ks with
  | nil => simp [lamk]
  | cons p t ih =>
      intro h
      simp only [List.map, List.foldr, lamk]
      rw [h p (List.mem_cons_self ..), ih (fun r hr => h r (List.mem_cons_of_mem _ hr)), Nat.add_mul]

/-- MAIN (per-ball step of (U)): a mixture of index-maps that each preserve the sum of x^(q+1)
    has (q+1)-power sum at most (total weight)^(q+1) times that of x. -/
theorem mixture_pow_le (q n : Nat) (x : Nat → Nat) (ks : List (Nat × (Nat → Nat)))
    (hperm : ∀ p ∈ ks, rsum n (fun i => x (p.2 i) ^ (q + 1)) = rsum n (fun i => x i ^ (q + 1))) :
    rsum n (fun i => (wsum (col ks x i)) ^ (q + 1)) ≤
      (lamk ks) ^ (q + 1) * rsum n (fun i => x i ^ (q + 1)) := by
  have h1 : rsum n (fun i => (wsum (col ks x i)) ^ (q + 1)) ≤
      rsum n (fun i => (lamk ks) ^ q * wpow (q + 1) (col ks x i)) :=
    rsum_le _ _ (fun i => by have := pmean (col ks x i) q; rwa [lam_col] at this) n
  rw [rsum_mul, exchange, foldr_const (q + 1) n x _ ks hperm] at h1
  rw [Nat.pow_succ, Nat.mul_assoc]
  exact h1

/-- summed over balls: sum_b (mixture in ball b) <= (sum_b Lambda_b^(q+1)) * P -/
theorem balls_sum (q n : Nat) (x : Nat → Nat) (B : Nat) (ks : Nat → List (Nat × (Nat → Nat)))
    (hperm : ∀ b p, p ∈ ks b →
      rsum n (fun i => x (p.2 i) ^ (q + 1)) = rsum n (fun i => x i ^ (q + 1))) :
    rsum B (fun b => rsum n (fun i => (wsum (col (ks b) x i)) ^ (q + 1))) ≤
      rsum B (fun b => (lamk (ks b)) ^ (q + 1)) * rsum n (fun i => x i ^ (q + 1)) := by
  have := rsum_le _ (fun b => (lamk (ks b)) ^ (q + 1) * rsum n (fun i => x i ^ (q + 1)))
    (fun b => mixture_pow_le q n x (ks b) (hperm b)) B
  rw [Nat.mul_comm (rsum B _), ← rsum_mul] at *
  simpa [Nat.mul_comm] using this

/-! Non-vacuity: x = (1, 3) on {0,1}; mixture of identity and swap, weights 1,1 -> (4, 4).
    q+1 = 2:  4^2 + 4^2 = 32  <=  2^2 * (1 + 9) = 40. -/
def xex : Nat → Nat := fun i => if i = 0 then 1 else 3
def swp : Nat → Nat := fun i => if i = 0 then 1 else 0
example : rsum 2 (fun i => (wsum (col [(1, id), (1, swp)] xex i)) ^ 2) = 32 := by decide
example : (lamk [(1, id), (1, swp)]) ^ 2 * rsum 2 (fun i => xex i ^ 2) = 40 := by decide
example : rsum 2 (fun i => xex (swp i) ^ 2) = rsum 2 (fun i => xex i ^ 2) := by decide

#print axioms mixture_pow_le
#print axioms balls_sum
