/-
  EPfold.lean — E-chain lemma E2 (paper/workstream0.md, "E-chain: endpoint headline").

  Pfold L : the exact fold of Geom(1/2) onto the letters [0, L) (letter 0 stands for a = L):
      Pfold L a = Σ_{j ≥ 0} 2^{-(a + jL)} = 2^{L-a} / (2^L - 1)   (1 ≤ a < L),
      Pfold L 0 = Σ_{j ≥ 1} 2^{-jL}       = 1 / (2^L - 1).
  E2 proves: nonnegativity, total mass 1 (L ≥ 1), and the lower bound Pfold L a ≥ 2^{-a} (1 ≤ a < L).

  For the statement audit (and later the headline audit) it also provides computable ℚ twins
  `PfoldQ`, `syrQ` of `Pfold` and of `syr` (PhaseEdgesQ) with proved cast lemmas, so exact values can be
  #eval'd and compared against an independent Python computation.
-/
import PhaseEdgesQ
import Mathlib.Data.Rat.BigOperators
import Mathlib.Data.Rat.Cast.Lemmas
import Mathlib.Data.Rat.Cast.CharZero
import Mathlib.Analysis.SpecificLimits.Basic

open Finset

/-- Exact fold of Geom(1/2) onto letters [0, L); letter 0 stands for a = L; zero outside [0, L). -/
noncomputable def Pfold (L a : ℕ) : ℝ :=
  if a = 0 then 1 / ((2 : ℝ) ^ L - 1) else if a < L then (2 : ℝ) ^ (L - a) / ((2 : ℝ) ^ L - 1) else 0

theorem two_pow_sub_one_pos (L : ℕ) (hL : 1 ≤ L) : (0 : ℝ) < 2 ^ L - 1 := by
  have : (2 : ℝ) ≤ 2 ^ L := by
    calc (2 : ℝ) = 2 ^ 1 := by norm_num
      _ ≤ 2 ^ L := pow_le_pow_right₀ (by norm_num) hL
  linarith

/-- E2 (i): nonnegativity. -/
theorem Pfold_nonneg (L : ℕ) (hL : 1 ≤ L) (a : ℕ) : 0 ≤ Pfold L a := by
  have h := two_pow_sub_one_pos L hL
  unfold Pfold
  split_ifs
  · exact div_nonneg zero_le_one h.le
  · exact div_nonneg (by positivity) h.le
  · exact le_refl 0

/-- Σ_{a<L} 2^{L-a} = 2^{L+1} - 2. -/
theorem sum_two_pow_sub (L : ℕ) : ∑ a ∈ range L, (2 : ℝ) ^ (L - a) = 2 ^ (L + 1) - 2 := by
  induction L with
  | zero => simp
  | succ L ih =>
    rw [sum_range_succ']
    have : ∀ a ∈ range L, (2 : ℝ) ^ (L + 1 - (a + 1)) = 2 ^ (L - a) := by
      intro a _; congr 1; omega
    rw [sum_congr rfl this, ih, Nat.sub_zero, pow_succ (2 : ℝ) (L + 1)]
    ring

/-- E2 (ii): total mass 1. -/
theorem Pfold_sum (L : ℕ) (hL : 1 ≤ L) : ∑ a ∈ range L, Pfold L a = 1 := by
  obtain ⟨M, rfl⟩ : ∃ M, L = M + 1 := ⟨L - 1, by omega⟩
  have hD := two_pow_sub_one_pos (M + 1) hL
  rw [sum_range_succ']
  have hterm : ∀ a ∈ range M, Pfold (M + 1) (a + 1) = 2 ^ (M - a) * (2 ^ (M + 1) - 1)⁻¹ := by
    intro a ha
    rw [mem_range] at ha
    unfold Pfold
    rw [if_neg (by omega), if_pos (by omega), div_eq_mul_inv]
    congr 2; omega
  rw [sum_congr rfl hterm, ← sum_mul, sum_two_pow_sub, ← div_eq_mul_inv]
  unfold Pfold
  rw [if_pos rfl, ← add_div, div_eq_one_iff_eq hD.ne']
  ring

/-- E2 (iii): Pfold L a ≥ 2^{-a} for 1 ≤ a < L. -/
theorem Pfold_ge (L a : ℕ) (ha : 1 ≤ a) (haL : a < L) : (1 / 2 : ℝ) ^ a ≤ Pfold L a := by
  have hD := two_pow_sub_one_pos L (by omega)
  unfold Pfold
  rw [if_neg (by omega), if_pos haL]
  have hsplit : (2 : ℝ) ^ L = 2 ^ (L - a) * 2 ^ a := by
    rw [← pow_add]; congr 1; omega
  have h1 : (1 / 2 : ℝ) ^ a = 2 ^ (L - a) / 2 ^ L := by
    rw [hsplit, one_div, inv_pow, div_mul_eq_div_div, div_self (by positivity), one_div]
  rw [h1]
  exact div_le_div_of_nonneg_left (by positivity) hD (by linarith)

/-! ### Exact fold (audit fix): Pfold is the folded Geom(1/2) series -/

theorem fold_value (L a : ℕ) (haL : a ≤ L) (hL : 1 ≤ L) :
    (1 / 2 : ℝ) ^ a * (1 - (1 / 2 : ℝ) ^ L)⁻¹ = (2 : ℝ) ^ (L - a) / ((2 : ℝ) ^ L - 1) := by
  have hD := two_pow_sub_one_pos L hL
  have hsplit : (2 : ℝ) ^ L = 2 ^ (L - a) * 2 ^ a := by rw [← pow_add]; congr 1; omega
  have hv : (0 : ℝ) < 2 ^ a := by positivity
  have hu : (0 : ℝ) < 2 ^ (L - a) := by positivity
  simp only [one_div, inv_pow]
  rw [hsplit] at hD ⊢
  generalize (2 : ℝ) ^ (L - a) = u at hD hu ⊢
  generalize (2 : ℝ) ^ a = v at hD hv ⊢
  have h1 : 1 - (u * v)⁻¹ = (u * v - 1) / (u * v) := by field_simp
  rw [h1, inv_div]
  field_simp

/-- 1 ≤ a < L: Pfold L a = Σ_{j ≥ 0} 2^{-(a + jL)}. -/
theorem Pfold_hasSum (L a : ℕ) (ha : 1 ≤ a) (haL : a < L) :
    HasSum (fun j : ℕ => (1 / 2 : ℝ) ^ (a + j * L)) (Pfold L a) := by
  have hr0 : (0 : ℝ) ≤ (1 / 2) ^ L := by positivity
  have hr1 : (1 / 2 : ℝ) ^ L < 1 := pow_lt_one₀ (by norm_num) (by norm_num) (by omega)
  have h := (hasSum_geometric_of_lt_one hr0 hr1).mul_left ((1 / 2 : ℝ) ^ a)
  have hfun : (fun j : ℕ => (1 / 2 : ℝ) ^ (a + j * L)) = fun j => (1 / 2 : ℝ) ^ a * ((1 / 2) ^ L) ^ j := by
    funext j; rw [pow_add, mul_comm j L, pow_mul]
  rw [hfun]
  convert h using 1
  unfold Pfold
  rw [if_neg (by omega), if_pos haL, fold_value L a haL.le (by omega)]

/-- Letter 0 stands for a = L: Pfold L 0 = Σ_{j ≥ 1} 2^{-jL}. -/
theorem Pfold_zero_hasSum (L : ℕ) (hL : 1 ≤ L) :
    HasSum (fun j : ℕ => (1 / 2 : ℝ) ^ ((j + 1) * L)) (Pfold L 0) := by
  have hr0 : (0 : ℝ) ≤ (1 / 2) ^ L := by positivity
  have hr1 : (1 / 2 : ℝ) ^ L < 1 := pow_lt_one₀ (by norm_num) (by norm_num) (by omega)
  have h := (hasSum_geometric_of_lt_one hr0 hr1).mul_left ((1 / 2 : ℝ) ^ L)
  have hfun : (fun j : ℕ => (1 / 2 : ℝ) ^ ((j + 1) * L)) = fun j => (1 / 2 : ℝ) ^ L * ((1 / 2) ^ L) ^ j := by
    funext j; rw [add_mul, one_mul, pow_add, mul_comm j L, pow_mul, mul_comm]
  rw [hfun]
  convert h using 1
  unfold Pfold
  rw [if_pos rfl, fold_value L L le_rfl hL, Nat.sub_self, pow_zero]

/-! ### Computable ℚ twins with cast lemmas (for exact #eval audits) -/

def PfoldQ (L a : ℕ) : ℚ :=
  if a = 0 then 1 / ((2 : ℚ) ^ L - 1) else if a < L then (2 : ℚ) ^ (L - a) / ((2 : ℚ) ^ L - 1) else 0

theorem PfoldQ_cast (L a : ℕ) : ((PfoldQ L a : ℚ) : ℝ) = Pfold L a := by
  unfold PfoldQ Pfold
  split_ifs <;> push_cast <;> rfl

def syrQ (L : ℕ) (P : ℕ → ℚ) : ℕ → ℕ → ℚ
  | 0, x => if x = 0 then 1 else 0
  | n + 1, x => ∑ a ∈ (range L).filter (fun a => 2 ^ a * x % 3 ^ (n + 1) % 3 = 1),
      P a * syrQ L P n (2 ^ a * x % 3 ^ (n + 1) / 3)

theorem syrQ_cast (L : ℕ) (P : ℕ → ℚ) :
    ∀ n x, ((syrQ L P n x : ℚ) : ℝ) = syr L (fun a => (P a : ℝ)) n x
  | 0, x => by
    simp only [syrQ, syr]
    split_ifs <;> simp
  | n + 1, x => by
    simp only [syrQ, syr]
    rw [Rat.cast_sum (α := ℝ)]
    refine Finset.sum_congr rfl (fun a _ => ?_)
    rw [Rat.cast_mul, syrQ_cast L P n]

/-- The Pfold law itself: the ℚ twin computes `syr L (Pfold L)` exactly. -/
theorem syrQ_Pfold_cast (L n x : ℕ) :
    ((syrQ L (PfoldQ L) n x : ℚ) : ℝ) = syr L (Pfold L) n x := by
  rw [syrQ_cast, show (fun a => ((PfoldQ L a : ℚ) : ℝ)) = Pfold L from funext (PfoldQ_cast L)]

/-! ### Non-vacuity (wrong variants fail) -/

/-- Dropping the `- 1` in the denominator breaks total mass 1 (L = 2: masses 1/4 + 2/4 = 3/4). -/
example : (1 / 2 ^ 2 + 2 ^ (2 - 1) / 2 ^ 2 : ℚ) ≠ 1 := by norm_num

/-- The bound Pfold L a ≥ 2^{-a} is sharp in the exponent: Pfold 2 1 = 2/3 < 1 = 2^{-(1-1)}. -/
example : PfoldQ 2 1 < (1 / 2 : ℚ) ^ (1 - 1) := by unfold PfoldQ; norm_num

#print axioms Pfold_nonneg
#print axioms Pfold_sum
#print axioms Pfold_ge
#print axioms Pfold_hasSum
#print axioms Pfold_zero_hasSum
#print axioms PfoldQ_cast
#print axioms syrQ_cast
#print axioms syrQ_Pfold_cast
