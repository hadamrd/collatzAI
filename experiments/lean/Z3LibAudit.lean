import Z3Lib
/-! Statement audit for E1 (not a result file). Exact small cases, compared with an independent
Python Fraction computation in the audit log; and a wrong variant that must evaluate false. -/
open Z3
def fA : Nat → Rat := fun x => (x * x : Rat) + 1 / ((x : Rat) + 1)
-- both sides of sum_lift at n = 0, 1, 2
#eval (sumR (3^1) fA, sumR (3^0) (fun x => fA x + fA (x + 3^0) + fA (x + 2 * 3^0)))
#eval (sumR (3^2) fA, sumR (3^1) (fun x => fA x + fA (x + 3^1) + fA (x + 2 * 3^1)))
#eval (sumR (3^3) fA, sumR (3^2) (fun x => fA x + fA (x + 3^2) + fA (x + 2 * 3^2)))
-- sumR is Σ_{x<N}: sumR 4 (fun x => x) = 0+1+2+3 = 6
#eval sumR 4 (fun x => (x : Rat))
-- wrong variant (third lift x + 3^n + 1 instead of x + 2·3^n) must be false
#eval decide (sumR (3^2) fA = sumR (3^1) (fun x => fA x + fA (x + 3^1) + fA (x + 3^1 + 1)))
-- wrong variant (sum to 3^n on the left) must be false
#eval decide (sumR (3^1) fA = sumR (3^1) (fun x => fA x + fA (x + 3^1) + fA (x + 2 * 3^1)))
