/- E3 statement audit (not a library root): exact ℚ-twin checks vs experiments/e213_e3_audit.py. -/
import EFold
open Finset

def lawQ' (n L : ℕ) : List ℚ := (List.range (3 ^ n)).map (syrQ L (PfoldQ L) n)

#eval (lawQ' 2 6, lawQ' 2 12)      -- equal (2^6 ≡ 1 mod 9)
#eval (lawQ' 2 2, lawQ' 2 6)       -- differ (2^2 ≢ 1 mod 9)

-- instance of the theorem, computed: fold 12 = fold 6 at n = 2
example : lawQ' 2 12 = lawQ' 2 6 := by decide +kernel
example : lawQ' 1 6 = lawQ' 1 2 := by decide +kernel
-- the hypothesis 2^L ≡ 1 is needed: L = 2, m = 3 at n = 2 (2^2 = 4 ≢ 1 mod 9)
example : lawQ' 2 6 ≠ lawQ' 2 2 := by decide +kernel
-- L = 1, m = 2 at n = 1 (2 ≢ 1 mod 3)
example : lawQ' 1 2 ≠ lawQ' 1 1 := by decide +kernel
-- L' > 0 is needed: L ∣ 0 but the fold of length 0 is the zero law at n = 1
example : lawQ' 1 0 ≠ lawQ' 1 2 := by decide +kernel
-- the theorem's hypothesis really holds in the used instances
example : 2 ^ 6 ≡ 1 [MOD 3 ^ 2] := by decide
example : ¬ (2 ^ 2 ≡ 1 [MOD 3 ^ 2]) := by decide

-- E3g (generic weights): an arbitrary, non-geometric rational weight vector on 12 letters, folded to 6
def Pw : ℕ → ℚ := fun a => [3, 1, 4, 1, 5, 9, 2, 6, 5, 3, 5, 8].getD a 0 / 52
def foldWQ (L m : ℕ) (P : ℕ → ℚ) (b : ℕ) : ℚ := ∑ j ∈ range m, P (j * L + b)
example : (List.range 9).map (syrQ 12 Pw 2) = (List.range 9).map (syrQ 6 (foldWQ 6 2 Pw) 2) := by decide +kernel
-- the hypothesis is needed for generic weights too: 2^2 ≢ 1 mod 9
example : (List.range 9).map (syrQ 6 Pw 2) ≠ (List.range 9).map (syrQ 2 (foldWQ 2 3 Pw) 2) := by decide +kernel
