/-
  EDiag.lean — E-chain lemma E5 (paper/workstream0.md): the diagonal factor of the folded Geom(1/2) law.
    A₂(Pfold L) = 3·Σ_{a<L} Pfold L a² = (2^L + 1)/(2^L − 1)   (L ≥ 1),
  hence A₂ ≥ 1 (so the E4g expansion gives Q_{n+1} ≥ Q_n + X_n) and the spec form A₂ ≥ 1 − 4^{1−L}.
-/
import EPfold
import Mathlib.Tactic.FieldSimp

open Finset

/-- Σ_{a<L} (2^{L−a})² = ((2^{L+1})² − 4)/3. -/
theorem sum_sq_two_pow_sub (L : ℕ) :
    ∑ a ∈ range L, ((2 : ℝ) ^ (L - a)) ^ 2 = (((2 : ℝ) ^ (L + 1)) ^ 2 - 4) / 3 := by
  induction L with
  | zero => norm_num
  | succ L ih =>
    rw [sum_range_succ']
    have : ∀ a ∈ range L, ((2 : ℝ) ^ (L + 1 - (a + 1))) ^ 2 = ((2 : ℝ) ^ (L - a)) ^ 2 := by
      intro a _; congr 2; omega
    rw [sum_congr rfl this, ih, Nat.sub_zero]
    ring

/-- E5, exact value: 3·Σ_{a<L} Pfold L a² = (2^L + 1)/(2^L − 1). -/
theorem Pfold_sq_sum (L : ℕ) (hL : 1 ≤ L) :
    3 * ∑ a ∈ range L, Pfold L a ^ 2 = ((2 : ℝ) ^ L + 1) / ((2 : ℝ) ^ L - 1) := by
  obtain ⟨M, rfl⟩ : ∃ M, L = M + 1 := ⟨L - 1, by omega⟩
  have hD := two_pow_sub_one_pos (M + 1) hL
  have hD' : (2 : ℝ) ^ (M + 1) - 1 ≠ 0 := hD.ne'
  rw [sum_range_succ']
  have hterm : ∀ a ∈ range M, Pfold (M + 1) (a + 1) ^ 2 =
      ((2 : ℝ) ^ (M - a)) ^ 2 * (((2 : ℝ) ^ (M + 1) - 1) ^ 2)⁻¹ := by
    intro a ha
    rw [mem_range] at ha
    unfold Pfold
    rw [if_neg (by omega), if_pos (by omega), div_pow, div_eq_mul_inv]
    have e : M + 1 - (a + 1) = M - a := by omega
    rw [e]
  rw [sum_congr rfl hterm, ← sum_mul, sum_sq_two_pow_sub]
  unfold Pfold
  rw [if_pos rfl]
  field_simp
  ring

/-- E5 (used form): A₂(Pfold L) ≥ 1. -/
theorem Pfold_A2_ge_one (L : ℕ) (hL : 1 ≤ L) : 1 ≤ 3 * ∑ a ∈ range L, Pfold L a ^ 2 := by
  rw [Pfold_sq_sum L hL, le_div_iff₀ (two_pow_sub_one_pos L hL)]
  linarith

/-- E5 (spec form, workstream0.md): A₂(Pfold L) ≥ 1 − 4^{1−L}. -/
theorem Pfold_A2_spec (L : ℕ) (hL : 1 ≤ L) :
    1 - (1 / 4 : ℝ) ^ (L - 1) ≤ 3 * ∑ a ∈ range L, Pfold L a ^ 2 := by
  have h0 : (0 : ℝ) ≤ (1 / 4) ^ (L - 1) := by positivity
  linarith [Pfold_A2_ge_one L hL]

#print axioms Pfold_sq_sum
#print axioms Pfold_A2_ge_one
#print axioms Pfold_A2_spec
