/- Headline (EHead.Q_unbounded) statement audit, not a library root. vs experiments/e218_headline_audit.py.
   (1) computable ℚ twin QQ of the headline Q with a PROVED cast lemma; Q 1, Q 2 as Lean theorems about the
       real Q (kernel-evaluated through the twin); (2b) the X-law differs from syr mod 9. -/
import EHead
open Finset

def QQ (n : ℕ) : ℚ := 3 ^ n * ∑ x ∈ range (3 ^ n), (syrQ (Lh n) (PfoldQ (Lh n)) n x) ^ 2

theorem Q_cast (n : ℕ) : Q n = ((QQ n : ℚ) : ℝ) := by
  unfold Q QQ
  push_cast
  simp_rw [syrQ_Pfold_cast]

#eval (QQ 1, QQ 2, QQ 3)     -- (5/3, 15/7, 177005/67963) = e218 (both independent constructions)

theorem Q_one : Q 1 = 5 / 3 := by
  rw [Q_cast, show QQ 1 = 5 / 3 by decide +kernel]; norm_num
theorem Q_two : Q 2 = 15 / 7 := by
  rw [Q_cast, show QQ 2 = 15 / 7 by decide +kernel]; norm_num

-- the headline Q is the syr-law of Tao's table mod 9: [0, 8, 16, 0, 11, 4, 0, 2, 22]/63
example : (List.range 9).map (syrQ (Lh 2) (PfoldQ (Lh 2)) 2) = [0, 8/63, 16/63, 0, 11/63, 4/63, 0, 2/63, 22/63] := by
  decide +kernel

/-- Tao's Y mod 9 = 2^{-a1} + 3·2^{-(a1+a2)} (2^{-1} ≡ 5 mod 9), letters folded mod 6. -/
def taoY9 (x : ℕ) : ℚ := ∑ a1 ∈ range 6, ∑ a2 ∈ range 6,
  if (5 ^ a1 + 3 * 5 ^ (a1 + a2)) % 9 = x then PfoldQ 6 a1 * PfoldQ 6 a2 else 0
/-- wrong variant 2(b), the flipped-index X-law: X_2 = 2^{-(a1+a2)} + 3·2^{-a2}. -/
def xlaw9 (x : ℕ) : ℚ := ∑ a1 ∈ range 6, ∑ a2 ∈ range 6,
  if (5 ^ (a1 + a2) + 3 * 5 ^ a2) % 9 = x then PfoldQ 6 a1 * PfoldQ 6 a2 else 0

example : (List.range 9).map taoY9 = (List.range 9).map (syrQ (Lh 2) (PfoldQ (Lh 2)) 2) := by decide +kernel
example : (List.range 9).map xlaw9 ≠ (List.range 9).map (syrQ (Lh 2) (PfoldQ (Lh 2)) 2) := by decide +kernel
example : xlaw9 1 = 188 / (21 * 63) := by decide +kernel
