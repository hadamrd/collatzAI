/-! Item 204: the abstract core of "doubling ⇒ polynomial floor" for (MIN).
m n plays the role of the least atom min_x D_n(x) (scaled to ℕ): non-increasing in n, and
a·m(k) ≤ b·m(2k) (the doubling inequality R_k ≥ a/b).  Conclusion: m(n) ≥ (a/b)^j·m(1) for n ≤ 2^j,
i.e. m(n) ≥ m(1)·n^{−log₂(b/a)}: a polynomial floor. -/

theorem doubling_pow (m : Nat → Nat) (a b : Nat)
    (hd : ∀ k, 1 ≤ k → a * m k ≤ b * m (2 * k)) :
    ∀ j, a ^ j * m 1 ≤ b ^ j * m (2 ^ j) := by
  intro j
  induction j with
  | zero => simp
  | succ j ih =>
    have hk : 1 ≤ 2 ^ j := Nat.one_le_two_pow
    have h1 : a * (a ^ j * m 1) ≤ a * (b ^ j * m (2 ^ j)) := Nat.mul_le_mul_left a ih
    have h2 : b ^ j * (a * m (2 ^ j)) ≤ b ^ j * (b * m (2 * 2 ^ j)) := Nat.mul_le_mul_left _ (hd _ hk)
    have e1 : a ^ (j+1) * m 1 = a * (a ^ j * m 1) := by rw [Nat.pow_succ]; grind
    have e2 : a * (b ^ j * m (2 ^ j)) = b ^ j * (a * m (2 ^ j)) := by grind
    have e3 : b ^ j * (b * m (2 * 2 ^ j)) = b ^ (j+1) * m (2 ^ (j+1)) := by
      rw [Nat.pow_succ, Nat.pow_succ, Nat.mul_comm (2 ^ j) 2]; grind
    calc a ^ (j+1) * m 1 = a * (a ^ j * m 1) := e1
      _ ≤ a * (b ^ j * m (2 ^ j)) := h1
      _ = b ^ j * (a * m (2 ^ j)) := e2
      _ ≤ b ^ j * (b * m (2 * 2 ^ j)) := h2
      _ = b ^ (j+1) * m (2 ^ (j+1)) := e3

/-- with m non-increasing, the floor holds at every n ≤ 2^j. -/
theorem doubling_floor (m : Nat → Nat) (a b : Nat)
    (hmono : ∀ n n', n ≤ n' → m n' ≤ m n)
    (hd : ∀ k, 1 ≤ k → a * m k ≤ b * m (2 * k)) :
    ∀ j n, n ≤ 2 ^ j → a ^ j * m 1 ≤ b ^ j * m n := by
  intro j n hn
  exact Nat.le_trans (doubling_pow m a b hd j) (Nat.mul_le_mul_left _ (hmono n (2 ^ j) hn))

/-- non-vacuity: m n = 2^(20) / n-ish is not needed; a concrete instance with a = b. -/
example : ∀ j, 1 ^ j * (fun _ => 5) 1 ≤ 1 ^ j * (fun _ : Nat => 5) (2 ^ j) :=
  doubling_pow (fun _ => 5) 1 1 (fun _ _ => Nat.le_refl _)
