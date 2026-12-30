import PaperUniformCountMain
import CappedCentralAtoms
import MixingBridge
import ConditionedPredecessorSupply

open SyracuseReport

#check @SyracuseReport.full_paper_uniform_count_main
#print SyracuseReport.PaperUniformCountMainStatement
#print SyracuseReport.ordinaryCollatz
#print SyracuseReport.ordinaryPositivePredecessorCount
#print axioms SyracuseReport.full_paper_uniform_count_main
#print axioms SyracuseReport.full_paper_central_atoms
#print axioms SyracuseReport.full_capped_unit_joint_pointwise
#print axioms Erdos1135.Tao.taoProp114FineScaleMixing
#print axioms SyracuseReport.paper_thm_mixing
#print axioms SyracuseReport.central_admissible_word_supply
#print axioms SyracuseReport.full_paper_bounded_parent
#check @SyracuseReport.full_capped_paper_cylinder_pointwise

-- Int semantics
#eval ((-7 : ℤ) / 2, (-7 : ℤ) % 2, (7:ℤ)/2, (7:ℤ)%2, (-8:ℤ)/2)
#eval (ordinaryCollatz 27, ordinaryCollatz 82, ordinaryCollatz (-5), ordinaryCollatz (-3))

-- computable bounded copy
def bc (B : ℕ) (x : ℤ) : Bool := (List.range (B+1)).any (fun j => ordinaryCollatz^[j] x == 1)
#eval ((List.range 100).map (fun i => (i+1 : ℤ))).filter (bc 200) |>.length
#eval (List.range 200).find? (fun j => ordinaryCollatz^[j] (27:ℤ) == 1)

theorem all_reach_100 : ∀ x ∈ Finset.Icc (1:ℤ) 100, ∃ j : ℕ, ordinaryCollatz^[j] x = 1 := by
  intro x hx
  have h : ∀ y : Fin 100, bc 200 ((y:ℕ)+1 : ℤ) = true := by decide +kernel
  have hx' := Finset.mem_Icc.mp hx
  obtain ⟨k, hk⟩ : ∃ k : ℕ, x = (k:ℤ) + 1 ∧ k < 100 := ⟨(x-1).toNat, by omega, by omega⟩
  have := h ⟨k, hk.2⟩
  simp only [bc, List.any_eq_true, beq_iff_eq] at this
  obtain ⟨j, -, hj⟩ := this
  exact ⟨j, by rw [hk.1]; exact hj⟩

theorem count_100 : ordinaryPositivePredecessorCount 1 (100:ℝ) = 100 := by
  classical
  unfold ordinaryPositivePredecessorCount
  have hf : ⌊(100:ℝ)⌋ = 100 := by norm_num
  rw [hf, Finset.filter_true_of_mem all_reach_100]
  simp

attribute [local instance] Classical.propDecidable
-- c from theorem cannot exceed 1: with X=1 count is 1
example : ∀ c : ℝ, (∀ X : ℝ, 1 ≤ X → c*X ≤ (ordinaryPositivePredecessorCount 1 X : ℝ)) → c ≤ 1 := by
  intro c h
  have := h 1 le_rfl
  have h1 : ordinaryPositivePredecessorCount 1 (1:ℝ) ≤ 1 := by
    unfold ordinaryPositivePredecessorCount
    have hf : ⌊(1:ℝ)⌋ = 1 := by norm_num
    rw [hf]
    exact (Finset.card_filter_le _ _).trans (by simp)
  have : (ordinaryPositivePredecessorCount 1 (1:ℝ) : ℝ) ≤ 1 := by exact_mod_cast h1
  linarith

#print axioms count_100
-- Our audit restatement, re-derived here
theorem ours : ∃ c : ℝ, 0 < c ∧ ∀ X : ℕ, 1 ≤ X →
    c * (X : ℝ) ≤ (((Finset.Icc (1 : ℤ) X).filter (fun x => ∃ j : ℕ, ordinaryCollatz^[j] x = 1)).card : ℝ) := by
  obtain ⟨⟨c, hc, h⟩, -⟩ := SyracuseReport.full_paper_uniform_count_main
  refine ⟨c, hc, fun X hX => ?_⟩
  have h1 := (h 1 one_pos (by decide) (X : ℝ) (by exact_mod_cast hX)).2.2
  unfold ordinaryPositivePredecessorCount at h1
  rw [Int.floor_natCast] at h1
  simpa using h1
#print axioms ours
