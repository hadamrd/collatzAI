/- ETao statement audit (not a library root): kernel checks of a ℚ twin vs experiments/e221_tao_link_audit.py. -/
import ETao
import EPfold
open Finset

/-- ℚ twin of lawK (same word sum, same `ser`). -/
def lawKQ (P : ℕ → ℚ) (K n x : ℕ) : ℚ :=
  ∑ w : Fin n → Fin K, (∏ i, P (w i)) * (if ser n (wext (fun i => (w i : ℕ))) = (x : ZMod (3 ^ n)) then 1 else 0)
/-- wrong variant: 2 in place of 2⁻¹. -/
def serBad (n : ℕ) (a : ℕ → ℕ) : ZMod (3 ^ n) :=
  ∑ i ∈ range n, (3 : ZMod (3 ^ n)) ^ i * (2 : ZMod (3 ^ n)) ^ (∑ j ∈ range (i + 1), a j)
def lawBadQ (P : ℕ → ℚ) (K n x : ℕ) : ℚ :=
  ∑ w : Fin n → Fin K, (∏ i, P (w i)) * (if serBad n (wext (fun i => (w i : ℕ))) = (x : ZMod (3 ^ n)) then 1 else 0)
def GQ (a : ℕ) : ℚ := if a = 0 then 0 else (1 / 2) ^ a

#eval (List.range 9).map (lawKQ (PfoldQ 6) 6 2)    -- Tao's table [0, 8, 16, 0, 11, 4, 0, 2, 22]/63
-- instance of syr_eq_lawK with the exact folded weights (L = 6, n = 2): Tao's mod-9 table from the series
example : (List.range 9).map (lawKQ (PfoldQ 6) 6 2) = (List.range 9).map (syrQ 6 (PfoldQ 6) 2) := by decide +kernel
example : (List.range 9).map (lawKQ (PfoldQ 6) 6 2) = [0, 8/63, 16/63, 0, 11/63, 4/63, 0, 2/63, 22/63] := by
  decide +kernel
-- truncated Geom(1/2) letters (K = 5), n = 2
example : (List.range 9).map (lawKQ GQ 5 2) = (List.range 9).map (syrQ 5 GQ 2) := by decide +kernel
-- wrong variant (2 instead of 2⁻¹) is a different law
example : (List.range 9).map (lawBadQ (PfoldQ 6) 6 2) ≠ (List.range 9).map (syrQ 6 (PfoldQ 6) 2) := by decide +kernel
