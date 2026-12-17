import Mathlib

/-!
# Cut-set flow lemma (abstract core of Theorem 21, `paper/syracuse_tilt.md` §3)

A finitely branching tree is given by `ch : α → Finset α`. Some nodes are *interior* (`inner`). A potential φ ≥ 0 is
superharmonic at interior nodes: φ u ≤ Σ_{c ∈ ch u} φ c. Interior chains are finite, witnessed by a rank that
strictly decreases along interior edges.

* `flow`  : φ(root) ≤ exit mass, where exit mass = Σ of φ over the first exterior nodes reached (with multiplicity).
* `count` : if φ ≤ M on exterior children, then φ(root) ≤ M · (number of exits, with multiplicity).

In the application the nodes are depth-n Syracuse predecessors, φ(y) = y^(−β), "interior" means ≤ X/K, and the rank is
X/K − depth (interior nodes on a chain are distinct integers in [1, X/K]). The bound on the number of exits is then
the bound π_a(X) ≥ (X/(K a))^β.
-/

namespace CutSet

variable {α : Type*}

/-- Exit mass with fuel `N`: interior children recurse, exterior children contribute `f`. -/
def exitSum (ch : α → Finset α) (inner : α → Prop) [DecidablePred inner] (f : α → ℝ) : ℕ → α → ℝ
  | 0, _ => 0
  | N + 1, u => ∑ c ∈ ch u, if inner c then exitSum ch inner f N c else f c

variable (ch : α → Finset α) (inner : α → Prop) [DecidablePred inner]

/-- **Flow lemma.** Superharmonic potential ⇒ the exit mass dominates the root potential. -/
theorem flow (φ : α → ℝ) (hsup : ∀ u, inner u → φ u ≤ ∑ c ∈ ch u, φ c)
    (rank : α → ℕ) (hrank : ∀ u c, inner u → c ∈ ch u → inner c → rank c < rank u) :
    ∀ N u, inner u → rank u < N → φ u ≤ exitSum ch inner φ N u := by
  intro N
  induction N with
  | zero => intro u _ h; exact absurd h (Nat.not_lt_zero _)
  | succ N ih =>
    intro u hu hr
    refine (hsup u hu).trans ?_
    simp only [exitSum]
    apply Finset.sum_le_sum
    intro c hc
    split_ifs with hci
    · exact ih c hci (by have := hrank u c hu hc hci; omega)
    · exact le_rfl

/-- Exit mass is monotone in the weight on exterior nodes, and bounded by M times the exit count. -/
theorem exitSum_le (f : α → ℝ) (M : ℝ) (hM : ∀ u c, c ∈ ch u → ¬ inner c → f c ≤ M) :
    ∀ N u, exitSum ch inner f N u ≤ M * exitSum ch inner (fun _ => 1) N u := by
  intro N
  induction N with
  | zero => intro u; simp [exitSum]
  | succ N ih =>
    intro u
    simp only [exitSum, Finset.mul_sum]
    apply Finset.sum_le_sum
    intro c hc
    split_ifs with hci
    · exact ih c
    · simpa using hM u c hc hci

/-- **Counting form.** φ(root) ≤ M · #exits (with multiplicity). -/
theorem count (φ : α → ℝ) (hsup : ∀ u, inner u → φ u ≤ ∑ c ∈ ch u, φ c)
    (rank : α → ℕ) (hrank : ∀ u c, inner u → c ∈ ch u → inner c → rank c < rank u)
    (M : ℝ) (hM : ∀ u c, c ∈ ch u → ¬ inner c → φ c ≤ M)
    (N : ℕ) (a : α) (ha : inner a) (hN : rank a < N) :
    φ a ≤ M * exitSum ch inner (fun _ => 1) N a :=
  (flow ch inner φ hsup rank hrank N a ha hN).trans (exitSum_le ch inner φ M hM N a)

/-- Sanity check on a 3-node tree: root 0 (interior) with exterior children 1, 2 has exit count 2. -/
example : exitSum (fun n : ℕ => if n = 0 then {1, 2} else ∅) (fun n => n = 0) (fun _ => (1 : ℝ)) 1 0 = 2 := by
  simp [exitSum]; norm_num

end CutSet

#print axioms CutSet.flow
#print axioms CutSet.count
