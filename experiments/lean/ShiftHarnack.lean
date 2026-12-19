/-! Item 210: the finite core of the shift-Harnack lemma (doubling_route.md §8).

Folded geometric letter law with q = n/d (n ≤ d), period L, scaled to ℕ:
  P(r) = n^r · d^(L-1-r)   for r < L    (∝ q^r; r = a - 1 is the letter shifted to start at 0).
(1) `fold_shift`: q^e·P(r) ≤ P((r+e) mod L), in the form n^e·P(r) ≤ d^e·P((r+e) % L).
    With no wrap-around it is an equality; with wrap-around the slack is (d/n)^L ≥ 1.
(2) `push_preserves` / `pushIter_preserves`: a pointwise inequality c·μ' ≤ C·μ between nonnegative
    measures survives any number of applications of nonnegative linear kernels.
Together: the first Syracuse step turns a start-class shift e (in log coordinates) into
n^e·Push₁(y) ≤ d^e·Push₁(y'), and every later step preserves it: Push_s(y') ≥ q^e·Push_s(y). -/

theorem fold_shift (n d L r e : Nat) (h : n ≤ d) (hr : r < L) (he : e < L) :
    n ^ e * (n ^ r * d ^ (L - 1 - r)) ≤ d ^ e * (n ^ ((r + e) % L) * d ^ (L - 1 - (r + e) % L)) := by
  by_cases hw : r + e < L
  · -- no wrap-around: equality
    obtain ⟨s, rfl⟩ : ∃ s, L = r + e + s + 1 := ⟨L - (r + e) - 1, by omega⟩
    have h1 : (r + e) % (r + e + s + 1) = r + e := Nat.mod_eq_of_lt (by omega)
    have h2 : r + e + s + 1 - 1 - r = e + s := by omega
    have h3 : r + e + s + 1 - 1 - (r + e) = s := by omega
    rw [h1, h2, h3]
    apply Nat.le_of_eq
    simp only [Nat.pow_add]
    grind
  · -- wrap-around: r + e = L + t with t < r
    obtain ⟨c, rfl⟩ : ∃ c, L = r + c + 1 := ⟨L - r - 1, by omega⟩
    obtain ⟨t, rfl⟩ : ∃ t, e = t + c + 1 := ⟨e - c - 1, by omega⟩
    obtain ⟨w, rfl⟩ : ∃ w, r = t + w + 1 := ⟨r - t - 1, by omega⟩
    have hsum : t + w + 1 + (t + c + 1) = t + (t + w + 1 + c + 1) := by omega
    have hm : (t + w + 1 + (t + c + 1)) % (t + w + 1 + c + 1) = t := by
      rw [hsum, Nat.add_mod_right, Nat.mod_eq_of_lt (by omega)]
    have h2 : t + w + 1 + c + 1 - 1 - (t + w + 1) = c := by omega
    have h3 : t + w + 1 + c + 1 - 1 - t = w + 1 + c := by omega
    rw [hm, h2, h3]
    have hK : n ^ (t + w + c + 2) ≤ d ^ (t + w + c + 2) := Nat.pow_le_pow_left h _
    calc n ^ (t + c + 1) * (n ^ (t + w + 1) * d ^ c)
        = (n ^ t * d ^ c) * n ^ (t + w + c + 2) := by simp only [Nat.pow_add, Nat.pow_succ]; grind
      _ ≤ (n ^ t * d ^ c) * d ^ (t + w + c + 2) := Nat.mul_le_mul_left _ hK
      _ = d ^ (t + c + 1) * (n ^ t * d ^ (w + 1 + c)) := by simp only [Nat.pow_add, Nat.pow_succ]; grind

/-- finite sums over `0..N-1`. -/
def sumTo : Nat → (Nat → Nat) → Nat
  | 0, _ => 0
  | N + 1, f => sumTo N f + f N

theorem sumTo_scaled (c C : Nat) (f g : Nat → Nat) (h : ∀ y, c * f y ≤ C * g y) :
    ∀ N, c * sumTo N f ≤ C * sumTo N g := by
  intro N
  induction N with
  | zero => simp [sumTo]
  | succ N ih =>
    simp only [sumTo, Nat.mul_add]
    exact Nat.add_le_add ih (h N)

/-- one application of a nonnegative kernel K on `0..N-1`. -/
def push (N : Nat) (K : Nat → Nat → Nat) (μ : Nat → Nat) : Nat → Nat :=
  fun x => sumTo N (fun y => K x y * μ y)

theorem push_preserves (c C N : Nat) (K : Nat → Nat → Nat) (μ μ' : Nat → Nat)
    (h : ∀ y, c * μ' y ≤ C * μ y) : ∀ x, c * push N K μ' x ≤ C * push N K μ x := by
  intro x
  apply sumTo_scaled
  intro y
  have := Nat.mul_le_mul_left (K x y) (h y)
  calc c * (K x y * μ' y) = K x y * (c * μ' y) := by grind
    _ ≤ K x y * (C * μ y) := this
    _ = C * (K x y * μ y) := by grind

/-- s steps with level-dependent sizes and kernels. -/
def pushIter (Ns : Nat → Nat) (Ks : Nat → Nat → Nat → Nat) : Nat → (Nat → Nat) → (Nat → Nat)
  | 0, μ => μ
  | s + 1, μ => push (Ns s) (Ks s) (pushIter Ns Ks s μ)

theorem pushIter_preserves (c C : Nat) (Ns : Nat → Nat) (Ks : Nat → Nat → Nat → Nat)
    (μ μ' : Nat → Nat) (h : ∀ y, c * μ' y ≤ C * μ y) :
    ∀ s x, c * pushIter Ns Ks s μ' x ≤ C * pushIter Ns Ks s μ x := by
  intro s
  induction s with
  | zero => exact h
  | succ s ih => exact push_preserves c C (Ns s) (Ks s) _ _ ih

/-- the assembled lemma: start measures that are the folded law and its e-shift
(log coordinates mod L) stay comparable, with constant (n/d)^e, after any number of steps. -/
theorem shift_harnack (n d L e : Nat) (h : n ≤ d) (he : e < L)
    (Ns : Nat → Nat) (Ks : Nat → Nat → Nat → Nat) (s : Nat) (x : Nat) :
    n ^ e * pushIter Ns Ks s (fun r => if r < L then n ^ r * d ^ (L - 1 - r) else 0) x ≤
      d ^ e * pushIter Ns Ks s
        (fun r => if r < L then n ^ ((r + e) % L) * d ^ (L - 1 - (r + e) % L) else 0) x := by
  apply pushIter_preserves
  intro r
  by_cases hr : r < L
  · simp only [hr, ite_true]; exact fold_shift n d L r e h hr he
  · simp [hr]

/-! Non-vacuity checks (q = 1/2, L = 6, the mod-9 case of Corollary U). -/
example : 1 ^ 2 * (1 ^ 5 * 2 ^ 0) ≤ 2 ^ 2 * (1 ^ 1 * 2 ^ 4) := by decide
example : 1 ^ 4 * (1 ^ 0 * 2 ^ 5) ≤ 2 ^ 4 * (1 ^ 4 * 2 ^ 1) := by decide
