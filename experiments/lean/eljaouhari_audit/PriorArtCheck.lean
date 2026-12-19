/- Prior-art check (2026-12-19): are El Jaouhari's L²/collision-energy theorems closed, standard-axiom theorems?
   Compiled inside the audited build (commit e4a195f) with `lake env lean`. -/
import DensityRegularity
import OffsetLaws
import AtomFloorBridge
open SyracuseReport MeasureTheory

#print axioms SyracuseReport.collisionEnergy_linear
#print axioms SyracuseReport.collisionEnergy_unbounded
#print axioms SyracuseReport.atom_floor
#print axioms SyracuseReport.model_not_memLp_two
#print axioms SyracuseReport.offsetDensity_not_memLp_two
#check @SyracuseReport.collisionEnergy_linear
#check @SyracuseReport.model_not_memLp_two
#print SyracuseReport.collisionEnergy
#print SyracuseReport.atomMass
#print SyracuseReport.unitDensityMeasure
-- linear growth with an explicit constant, as a closed statement
example : ∃ c : ℝ, 0 < c ∧ ∀ n : ℕ, 1 ≤ n → 10 / 9 + (4 * c / 9) * ((n - 1 : ℕ) : ℝ) ≤ collisionEnergy n := by
  obtain ⟨c, hc, hf⟩ := atom_floor
  exact ⟨c, hc, fun n hn => collisionEnergy_linear hf n hn⟩
