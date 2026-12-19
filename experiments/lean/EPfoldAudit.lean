/- E2 statement audit (not a library root): exact #eval of the ℚ twins vs experiments/e208_e2_audit.py. -/
import EPfold
open Finset

def lawQ (n : ℕ) : List ℚ := (List.range (3 ^ n)).map (syrQ (2 * 3 ^ (n - 1)) (PfoldQ (2 * 3 ^ (n - 1))) n)
def QQ (n : ℕ) : ℚ := 3 ^ n * ((lawQ n).map (fun t => t ^ 2)).sum

#eval (List.range 6).map (PfoldQ 6)          -- [1/63, 32/63, 16/63, 8/63, 4/63, 2/63]
#eval ((List.range 18).map (PfoldQ 18)).sum  -- 1
#eval lawQ 1                                 -- [0, 1/3, 2/3]
#eval lawQ 2                                 -- [0, 8/63, 16/63, 0, 11/63, 4/63, 0, 2/63, 22/63]
#eval (lawQ 3).take 9                        -- [0, 1376/37449, 2752/37449, 0, 5240/262143, 8632/262143, 0, 344/37449, 10480/262143]
#eval (QQ 1, QQ 2, QQ 3)                     -- (5/3, 15/7, 177005/67963)

-- the audited values, machine-checked
example : lawQ 1 = [0, 1/3, 2/3] := by decide +kernel
example : QQ 1 = 5 / 3 := by decide +kernel
example : QQ 2 = 15 / 7 := by decide +kernel

-- wrong variants must fail
-- (a) no "- 1" in the Pfold denominator: mass ≠ 1
example : ((List.range 6).map (fun a => if a = 0 then (1 : ℚ) / 2 ^ 6 else (2 : ℚ) ^ (6 - a) / 2 ^ 6)).sum ≠ 1 := by
  decide +kernel
-- (b) branch_sum with the wrong right-hand range (3^(n+1) instead of 3^n): counts differ (n = 1, a = 1, f = 1)
example : ((range (3 ^ 2)).filter (fun x => 2 ^ 1 * x % 3 ^ 2 % 3 = 1)).card ≠ 3 ^ 2 := by decide
example : ((range (3 ^ 2)).filter (fun x => 2 ^ 1 * x % 3 ^ 2 % 3 = 1)).card = 3 ^ 1 := by decide
-- (c) [E7 audit-spec note] letters ∝ 3^{-a}, normalized (θ = 1/3), give 3·ΣP² = 3/2 > 1, so this variant does
--     NOT make E5 fail; an E5-failing variant needs θ > 1/2 (A₂ < 1), e.g. P ∝ (2/3)^a: 3ΣP² = 3/5.
-- the first letter alone already gives 3·P(1)² = 3·(2/3)² = 4/3 > 1 (all terms are ≥ 0):
example : 3 * ((2 : ℚ) * (1 / 3)) ^ 2 > 1 := by norm_num
