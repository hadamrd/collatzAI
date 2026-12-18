import PaperProofs
open SyracuseReport

-- 1. axioms, queried directly on the theorems (not via their run_cmd wrapper)
#print axioms SyracuseReport.main_theorem_A
#print axioms SyracuseReport.main_theorem_B
#print axioms SyracuseReport.main_theorem_C
#print axioms SyracuseReport.main_quantitative_counting

-- 2. the theorems have exactly the audited statement types
example : MainTheoremA := main_theorem_A
example : MainTheoremB := main_theorem_B
example : MainTheoremC := main_theorem_C

-- 3. elaborated definitions (detect shadowed notation / unexpected bodies)
set_option pp.notation false in
#print SyracuseReport.MainTheoremC
#print SyracuseReport.collatz
#print SyracuseReport.Reaches
#print SyracuseReport.predecessorCount
#print SyracuseReport.syracuseLaw
#print SyracuseReport.letterLaw
#print SyracuseReport.affineStep
#print SyracuseReport.FloorAt

-- 4. an independent restatement of the headline counting claim for target 1, in plain terms,
--    proved only from main_theorem_C (so it cannot be weaker than what we read)
theorem audit_reaches_one (eps : ℝ) (heps : 0 < eps) :
    ∃ x0 : ℝ, 2 ≤ x0 ∧ ∀ x : ℝ, x0 ≤ x → x ^ (1 - eps) ≤ (predecessorCount 1 x : ℝ) :=
  (main_theorem_C 1 (by decide)).1 eps heps
#print axioms audit_reaches_one
