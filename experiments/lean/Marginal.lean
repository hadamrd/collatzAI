/-
  Marginal.lean — core Lean 4, no Mathlib.  (paper/lq_3adic.md §11.5, item 75; queue item 81)

  Finite core of "averaging K_m over a depth-j cell gives K_j": summing the indicator of
  x ≡ b + n·t (mod n·k) over the k lifts t < k of a residue b < n gives the indicator of x ≡ b (mod n).
  (With n = 3^j, k = 3^{m−j}: the lifts of β mod 3^j to β′ mod 3^m.)
-/

def cnt : Nat → (Nat → Bool) → Nat
  | 0, _ => 0
  | k + 1, f => cnt k f + (if f k then 1 else 0)

theorem cnt_zero (f : Nat → Bool) : ∀ k, (∀ t, t < k → f t = false) → cnt k f = 0 := by
  intro k
  induction k with
  | zero => intro _; rfl
  | succ k ih =>
    intro h
    show cnt k f + (if f k then 1 else 0) = 0
    rw [ih (fun t ht => h t (Nat.lt_succ_of_lt ht)), h k (Nat.lt_succ_self k)]
    rfl

theorem cnt_one (f : Nat → Bool) (t0 : Nat) (hft : f t0 = true)
    (huniq : ∀ t, f t = true → t = t0) : ∀ k, t0 < k → cnt k f = 1 := by
  intro k
  induction k with
  | zero => intro h; exact absurd h (Nat.not_lt_zero _)
  | succ k ih =>
    intro hk
    show cnt k f + (if f k then 1 else 0) = 1
    by_cases he : t0 = k
    · subst he
      have h0 : cnt t0 f = 0 := cnt_zero f t0 (fun t ht => by
        cases hc : f t with
        | false => rfl
        | true => have := huniq t hc; omega)
      rw [h0, hft]; rfl
    · have hlt : t0 < k := by omega
      have hfk : f k = false := by
        cases hc : f k with
        | false => rfl
        | true => have := huniq k hc; omega
      rw [ih hlt, hfk]; rfl

/-- Marginalization over lifts: for b < n and k > 0,
    #{t < k : x % (n*k) = b + n*t} = [x % n = b]. -/
theorem lift_count (x n k b : Nat) (hn : 0 < n) (hk : 0 < k) (hb : b < n) :
    cnt k (fun t => decide (x % (n * k) = b + n * t)) = if x % n = b then 1 else 0 := by
  have hmod : x % (n * k) % n = x % n := Nat.mod_mul_right_mod x n k
  have hlt : x % (n * k) < n * k := Nat.mod_lt x (Nat.mul_pos hn hk)
  generalize hr : x % (n * k) = r at hmod hlt
  have hdm := Nat.div_add_mod r n          -- n * (r / n) + r % n = r
  by_cases hc : x % n = b
  · simp only [hc, ↓reduceIte]
    have hrq : r / n < k := by
      exact Nat.div_lt_of_lt_mul hlt
    apply cnt_one _ (r / n) _ _ k hrq
    · simp; omega
    · intro t ht
      simp at ht
      -- r = b + n t and r = n (r/n) + b  ⟹  n t = n (r/n)  ⟹  t = r/n
      have h1 : n * t = n * (r / n) := by omega
      exact (Nat.eq_of_mul_eq_mul_left hn h1)
  · simp only [hc, ↓reduceIte]
    apply cnt_zero
    intro t _
    simp
    intro h
    -- r = b + n t  ⟹  r % n = b
    have : r % n = b := by
      rw [h, Nat.add_mul_mod_self_left, Nat.mod_eq_of_lt hb]
    omega

example : cnt 3 (fun t => decide (11 % (3 * 3) = 2 + 3 * t)) = 1 := by decide
example : cnt 3 (fun t => decide (10 % (3 * 3) = 2 + 3 * t)) = 0 := by decide

#print axioms lift_count
