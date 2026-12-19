/- E4g/E6g statement audit (not a library root): exact ℚ-twin kernel checks vs experiments/e216_e4_audit.py.
   QmQ/XcQ/gbrQ copy EQexp.lean's Qm/Xc/gbr with ℝ replaced by ℚ (syrQ = EPfold's ℚ twin of syr). -/
import EPfold
open Finset

def gbrQ (L : ℕ) (P : ℕ → ℚ) (n a x : ℕ) : ℚ :=
  if 2 ^ a * x % 3 ^ (n + 1) % 3 = 1 then P a * syrQ L P n (2 ^ a * x % 3 ^ (n + 1) / 3) else 0
def QmQ (L : ℕ) (P : ℕ → ℚ) (n : ℕ) : ℚ := 3 ^ n * ∑ x ∈ range (3 ^ n), (syrQ L P n x) ^ 2
def offdQ (S : Finset ℕ) (v : ℕ → ℚ) : ℚ := (∑ a ∈ S, v a) ^ 2 - ∑ a ∈ S, v a ^ 2
def XcQ (L : ℕ) (P : ℕ → ℚ) (n : ℕ) : ℚ :=
  3 ^ (n + 1) * ∑ x ∈ range (3 ^ (n + 1)), offdQ (range L) (fun a => gbrQ L P n a x)
def s2 (L : ℕ) (P : ℕ → ℚ) : ℚ := ∑ a ∈ range L, P a ^ 2
def Pw : ℕ → ℚ := fun a => [3, 1, 4, 1, 5, 9, 2, 6, 5, 3, 5, 8].getD a 0 / 52
def U135 : ℕ → ℚ := fun a => if a = 1 ∨ a = 3 ∨ a = 5 then 1 / 3 else 0

#eval (QmQ 6 (PfoldQ 6) 2, XcQ 6 (PfoldQ 6) 1)   -- 15/7, 0.42328.. (matches e216)

-- E4g instances (exact)
example : QmQ 6 (PfoldQ 6) 2 = 3 * s2 6 (PfoldQ 6) * QmQ 6 (PfoldQ 6) 1 + XcQ 6 (PfoldQ 6) 1 := by decide +kernel
example : QmQ 12 Pw 2 = 3 * s2 12 Pw * QmQ 12 Pw 1 + XcQ 12 Pw 1 := by decide +kernel
-- wrong variant: dropping the cross term is false
example : QmQ 6 (PfoldQ 6) 2 ≠ 3 * s2 6 (PfoldQ 6) * QmQ 6 (PfoldQ 6) 1 := by decide +kernel
example : QmQ 12 Pw 2 ≠ 3 * s2 12 Pw * QmQ 12 Pw 1 := by decide +kernel

-- E6g: tight instance (uniform {1,3,5}, S = {1,3,5}, p = 1/3, n = 0): 9 = 3·1 + 2/(3/9)
example : ((3 : ℚ)) ^ 2 = 3 * QmQ 6 U135 0 + XcQ 6 U135 0 / (3 * (1/3) ^ 2) := by decide +kernel
-- wrong variant: Xc/(9p²) instead of Xc/(3p²) fails there
example : ¬ ((3 : ℚ) ^ 2 ≤ 3 * QmQ 6 U135 0 + XcQ 6 U135 0 / (9 * (1/3) ^ 2)) := by decide +kernel
-- wrong variant: the parity hypothesis is needed (Pfold 2, S = {0,1} mixed parity, p = 1/3, n = 0)
example : ¬ ((2 : ℚ) ^ 2 ≤ 2 * QmQ 2 (PfoldQ 2) 0 + XcQ 2 (PfoldQ 2) 0 / (3 * (1/3) ^ 2)) := by decide +kernel
-- wrong variant: without the Xc term (Pfold 6, S = {1,3,5}, n = 1)
example : ¬ ((3 : ℚ) ^ 2 ≤ 3 * QmQ 6 (PfoldQ 6) 1) := by decide +kernel
