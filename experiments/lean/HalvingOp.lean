/-
  HalvingOp.lean — core Lean 4, no Mathlib.  (paper/lq_3adic.md §11.5; queue item 69)

  The halving identity K_m(χ) = θ·K_m(χ∘h) holds for the pair OPERATOR itself:
  (Lk)(α,β) = θ·(Lk)(α/2,β) for every input k, whenever α/2 + β ≡ 0 (mod 3).
  Proof shape:
    * the (b,b') term of the state (α/2,β) is the (b,b'+1) term of (α,β), with the
      weight ratio p_{b'+1}/p_{b'} = θ                           (reindexing: `shift_sum`);
    * the b' = 1 terms of (α,β) vanish, because their divisibility indicator fails
                                                                 (`branch_vanish`).
  Weights are abstracted to integers (clear denominators); the reindexing is exact.
-/

def isum : Nat → (Nat → Int) → Int
  | 0, _ => 0
  | n + 1, f => isum n f + f n

theorem isum_shift (f : Nat → Int) : ∀ n, isum (n + 1) f = f 0 + isum n (fun r => f (r + 1)) := by
  intro n
  induction n with
  | zero => simp [isum]
  | succ n ih =>
    show isum (n + 1) f + f (n + 1) = f 0 + (isum n (fun r => f (r + 1)) + f (n + 1))
    rw [ih, Int.add_assoc]

theorem isum_mul (c : Int) (g : Nat → Int) : ∀ n, isum n (fun r => c * g r) = c * isum n g := by
  intro n
  induction n with
  | zero => simp [isum]
  | succ n ih =>
    show isum n (fun r => c * g r) + c * g n = c * (isum n g + g n)
    rw [ih, Int.mul_add]

/-- Abstract operator-level halving: if the first term vanishes and term r+1 of the
    state (α,β) is c times term r of the state (α/2,β), the sums agree up to c. -/
theorem shift_sum (f g : Nat → Int) (c : Int) (n : Nat)
    (h0 : f 0 = 0) (hs : ∀ r, f (r + 1) = c * g r) :
    isum (n + 1) f = c * isum n g := by
  rw [isum_shift, h0, Int.zero_add]
  have : (fun r => f (r + 1)) = (fun r => c * g r) := funext hs
  rw [this, isum_mul]

/-- The vanishing branch, with 2-adic inverses cleared: the b' = 1 indicator for (α,β) is
    3 ∣ β − 2^{−b} + α/2; multiplied by 2^{b+1} it reads 3 ∣ t·(2β + α) − 2 with t = 2^b.
    If 3 ∣ 2β + α (i.e. α/2 + β ≡ 0) it fails. -/
theorem branch_vanish (α β t : Int) (h : 3 ∣ 2 * β + α) : ¬ 3 ∣ t * (2 * β + α) - 2 := by
  intro hd
  obtain ⟨k, hk⟩ := h
  obtain ⟨l, hl⟩ := hd
  rw [hk] at hl
  have : t * (3 * k) = 3 * (t * k) := by
    rw [← Int.mul_assoc, Int.mul_comm t 3, Int.mul_assoc]
  rw [this] at hl
  generalize t * k = s at hl
  omega

/-- Sanity example: a toy sequence of terms; term r+1 of f is 2·(term r of g), f 0 = 0. -/
example : isum 4 (fun r => if r = 0 then 0 else 2 * (r * r - r + 1 : Int)) =
          2 * isum 3 (fun r => ((r + 1) * (r + 1) - (r + 1) + 1 : Int)) := by decide

#print axioms shift_sum
#print axioms branch_vanish
