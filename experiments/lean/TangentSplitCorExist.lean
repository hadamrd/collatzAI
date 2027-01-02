import TangentSplitCorAudit
open TangentPair TangentSplitCor TangentSplitCorAudit

/-! Non-vacuity of Corollary II.6.2 (TangentSplitCor): minimal pairs exist whenever any pair exists; minimal base-3 pairs of order 2 and 3 exist.
Written by the fresh statement-audit referee (2027-01-02). -/

namespace TangentSplitCorExist
/-- IsMinimal is satisfiable as soon as any tangent pair of order k exists (well-foundedness). -/
theorem exists_minimal (q k : ℕ) (h : ∃ t x y, IsTangentPair q k t x y) :
    ∃ t x y, IsMinimal q k t x y := by
  classical
  have hS : ∃ n, ∃ t x y, IsTangentPair q k t x y ∧ max (x t) (y t) = n := by
    obtain ⟨t, x, y, hp⟩ := h; exact ⟨_, t, x, y, hp, rfl⟩
  obtain ⟨t, x, y, hp, he⟩ := Nat.find_spec hS
  refine ⟨t, x, y, hp, fun t' x' y' h' => ?_⟩
  rw [he]; exact Nat.find_min' hS ⟨t', x', y', h', rfl⟩

/-- every base q ≥ 2, order 1: minimal pairs exist. -/
theorem minimal_q1 (q : ℕ) (hq : 2 ≤ q) : ∃ t x y, IsMinimal q 1 t x y :=
  exists_minimal q 1 (let ⟨t,x,y,h,_⟩ := (TangentLucas.Mq1 q hq).2; ⟨t,x,y,h⟩)

def x2 : ℕ → ℕ := fun i => [1, 12, 19].getD i 0
def y2 : ℕ → ℕ := fun i => [7, 20, 21].getD i 0
def x3 : ℕ → ℕ := fun i => [1, 16, 18, 31, 52, 61].getD i 0
def y3 : ℕ → ℕ := fun i => [19, 22, 54, 55, 62, 63].getD i 0
theorem t2 : IsTangentPair 3 2 2 x2 y2 := by constructor <;> decide
theorem t3 : IsTangentPair 3 3 5 x3 y3 := by constructor <;> decide
theorem min2 : ∃ t x y, IsMinimal 3 2 t x y := exists_minimal 3 2 ⟨2, x2, y2, t2⟩
theorem min3 : ∃ t x y, IsMinimal 3 3 t x y := exists_minimal 3 3 ⟨5, x3, y3, t3⟩

/-- the minimal order-3 pair has t = 5 ≥ 1; the corollary applies nonvacuously to SOME minimal order-3 pair
    only if its t ≥ 1: order ≥ 1 forces t ≥ 1. -/
theorem t_pos (q k t : ℕ) (x y : ℕ → ℕ) (hk : 1 ≤ k) (h : IsTangentPair q k t x y) : 1 ≤ t := by
  by_contra h0
  have ht : t = 0 := by omega
  subst ht
  have h0' := h.tang 0 (by omega)
  have h1 := h.tang 1 hk
  have hne := h.ne0
  simp [T] at h0' h1
  rcases Nat.even_or_odd (x 0) with hx | hx <;> rcases Nat.even_or_odd (y 0) with hy | hy <;>
    simp [hx.neg_one_pow, hy.neg_one_pow] at h0' h1 <;> omega

/-- wrong variant: "∀ j ≤ k" in place of "∃ j ≤ k" fails (j = 0 prefix moment always 0). -/
example : ¬ (∀ j ≤ 1, T 3 0 x1 y1 j ≠ 0) := by
  intro h; exact h 0 (by norm_num) (by decide)
/-- wrong variant: cut r = t fails. -/
example : ¬ (∃ j ≤ 1, T 3 1 x1 y1 j ≠ 0) := by
  rintro ⟨j, hj, hne⟩; exact hne (pair1_tangent.tang j hj)
/-- j = 0 never witnesses minimal_not_split (d_i ≡ 0): check the witness is a genuine j ≥ 1 on pair1 -/
example : T 3 0 x1 y1 1 ≠ 0 := by decide


end TangentSplitCorExist
