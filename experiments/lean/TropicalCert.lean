import Mathlib

/-!
# Tropical certificate lemma (Prop 28 / Exp 47, 49)

Abstract form of the argument turning a finite integer certificate `F^k V ≤ V + c` into a bound for ALL n.
`F` acts on potentials `S → ℤ`; it must be monotone and commute with adding constants (asserted, NOT proved here, for the max-min game operator
with dead letters = ∞; checked numerically in e52). If `U (n+1) ≤ F (U n)` and `U 0 ≤ V + C0` then
`U (q k + r) ≤ F^r V + C0 + q c`, i.e. `U n ≤ (c/k) n + O(1)`.
The finite certificate itself is checked in exact integer arithmetic by e49 (not in Lean).
-/

namespace TropicalCert

variable {S : Type*} (F : (S → ℤ) → (S → ℤ))

/-- the constant potential -/
def cst (t : ℤ) : S → ℤ := fun _ => t

lemma iterate_trans (htrans : ∀ V t, F (V + cst t) = F V + cst t) (n : ℕ) (V : S → ℤ) (t : ℤ) :
    F^[n] (V + cst t) = F^[n] V + cst t := by
  induction n generalizing V with
  | zero => rfl
  | succ n ih => simp only [Function.iterate_succ_apply]; rw [htrans, ih]

lemma cert_pow (hmono : Monotone F) (htrans : ∀ V t, F (V + cst t) = F V + cst t)
    {k : ℕ} {c : ℤ} {V : S → ℤ} (hcert : F^[k] V ≤ V + cst c) (q : ℕ) :
    F^[q * k] V ≤ V + cst (q * c) := by
  induction q with
  | zero => intro s; simp [cst]
  | succ q ih =>
    rw [Nat.succ_mul, Function.iterate_add_apply]
    calc F^[q * k] (F^[k] V) ≤ F^[q * k] (V + cst c) := (hmono.iterate _) hcert
      _ = F^[q * k] V + cst c := iterate_trans F htrans _ _ _
      _ ≤ V + cst (q * c) + cst c := by intro s; have := ih s; simp only [Pi.add_apply] at this ⊢; linarith
      _ = V + cst (((q + 1 : ℕ) : ℤ) * c) := by funext s; simp [cst]; ring

theorem bound (hmono : Monotone F) (htrans : ∀ V t, F (V + cst t) = F V + cst t)
    {k : ℕ} {c C0 : ℤ} {V : S → ℤ} (hcert : F^[k] V ≤ V + cst c)
    (U : ℕ → S → ℤ) (h0 : U 0 ≤ V + cst C0) (hstep : ∀ n, U (n + 1) ≤ F (U n)) (q r : ℕ) :
    U (q * k + r) ≤ F^[r] V + cst (C0 + q * c) := by
  have hU : ∀ n, U n ≤ F^[n] (V + cst C0) := by
    intro n; induction n with
    | zero => simpa using h0
    | succ n ih => rw [Function.iterate_succ_apply']; exact (hstep n).trans (hmono ih)
  calc U (q * k + r) ≤ F^[q * k + r] (V + cst C0) := hU _
    _ = F^[r] (F^[q * k] V) + cst C0 := by
        rw [add_comm, Function.iterate_add_apply, iterate_trans F htrans, iterate_trans F htrans]
    _ ≤ F^[r] (V + cst (q * c)) + cst C0 := by
        intro s; have := (hmono.iterate r) (cert_pow F hmono htrans hcert q) s
        simp only [Pi.add_apply] at this ⊢; linarith
    _ = F^[r] V + cst (C0 + q * c) := by
        rw [iterate_trans F htrans]; funext s; simp [cst]; ring

end TropicalCert

#print axioms TropicalCert.bound
