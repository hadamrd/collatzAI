/-
  EChain.lean — core Lean 4, no Mathlib.  (paper/lq_3adic.md §11.5, items 85/87)

  Integer skeleton of the inflow chain into the dilation state (congruences mod 3^m written with an
  explicit multiple; m ≥ 1 so 3^m = 3·t):
  (i)  E's φ₁ branch is empty: (3y+1)/2 ≡ (3z′−1)/2 would need 3y + 1 = 3z′ − 1 + 3t·k, impossible mod 3.
  (ii) G's φ₁ branch: Y = (3w+1)/2 and Y ≡ 3z′ − 1 give 3w + 1 = 6z′ − 2 + 2·(3t)·k, i.e. w = 2z′ − 1 + 2t·k,
       the slope-2 state W ≡ 2Z′ − 1 one level down.
  (iii) G's h branch: Y = w/2 and Y ≡ 3z′ − 1 give w = 6z′ − 2 + 2·(3t)·k (the H state).
-/

theorem e_phi1_empty (y z k : Int) : 3 * y + 1 ≠ 3 * z - 1 + 3 * k := by
  omega

theorem g_phi1_branch (w z K : Int) (h : 3 * w + 1 = 6 * z - 2 + 3 * K) : w = 2 * z - 1 + K := by
  omega

/-- With the modulus explicit: 3w + 1 = 6z − 2 + 2·(3t)k  ⟹  w = 2z − 1 + 2tk (one level down: modulus 3^{m−1} = t). -/
theorem g_phi1_branch_mod (w z t k : Int) (h : 3 * w + 1 = 6 * z - 2 + 2 * (3 * t) * k) :
    w = 2 * z - 1 + 2 * (t * k) := by
  have : 2 * (3 * t) * k = 3 * (2 * (t * k)) := by
    rw [Int.mul_assoc, Int.mul_assoc, ← Int.mul_assoc 2 3, Int.mul_comm 2 3, Int.mul_assoc]
  rw [this] at h
  generalize t * k = s at *
  omega

theorem g_h_branch (w z t k : Int) (h : w = 2 * (3 * z - 1) + 2 * (3 * t) * k) :
    w = 6 * z - 2 + 6 * (t * k) := by
  have : 2 * (3 * t) * k = 6 * (t * k) := by
    rw [Int.mul_assoc, Int.mul_assoc, ← Int.mul_assoc 2 3]; rfl
  rw [this] at h
  omega

#print axioms e_phi1_empty
#print axioms g_phi1_branch_mod
#print axioms g_h_branch
