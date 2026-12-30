import PaperUniformCountMain

/-! Our independent restatement (written by us, not by the author). -/
namespace OurAudit

/-- Our own Collatz map on the integers. -/
def ourCollatz (x : ℤ) : ℤ := if x % 2 = 0 then x / 2 else 3 * x + 1

/-- Our own count: positive integers up to X whose Collatz orbit hits 1. -/
noncomputable def ourCount (X : ℕ) : ℕ := by
  classical
  exact ((Finset.Icc (1 : ℤ) X).filter (fun x => ∃ j : ℕ, ourCollatz^[j] x = 1)).card

theorem ourCollatz_eq : ourCollatz = SyracuseReport.ordinaryCollatz := by
  funext x; rfl

/-- Positive lower density of integers reaching 1, stated in our own words. -/
theorem positive_density_reach_one :
    ∃ c : ℝ, 0 < c ∧ ∀ X : ℕ, 1 ≤ X → c * (X : ℝ) ≤ (ourCount X : ℝ) := by
  obtain ⟨⟨c, hc, h⟩, -⟩ := SyracuseReport.full_paper_uniform_count_main
  refine ⟨c, hc, fun X hX => ?_⟩
  have h1 := (h 1 one_pos (by decide) (X : ℝ) (by exact_mod_cast hX)).2.2
  have : ourCount X = SyracuseReport.ordinaryPositivePredecessorCount 1 (X : ℝ) := by
    unfold ourCount SyracuseReport.ordinaryPositivePredecessorCount
    rw [ourCollatz_eq, Int.floor_natCast]
  rw [this]; simpa using h1

end OurAudit

#print axioms OurAudit.positive_density_reach_one
#print axioms SyracuseReport.full_paper_uniform_count_main
example : SyracuseReport.PaperUniformCountMainStatement := SyracuseReport.full_paper_uniform_count_main
#print SyracuseReport.ordinaryCollatz
#print SyracuseReport.ordinaryPositivePredecessorCount
