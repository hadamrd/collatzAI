/-
  DiagL2.lean — diagonal domination for branching densities (Exp 71).

  Density step:  E(x) = Σ_{b valid at x} w_b · D(f_b x).  If each branch map f_b is a bijection from its validity
  set onto the target set (hypothesis `hbij`, in summed form), then
      Σ_x E(x)^2  ≥  (Σ_b w_b^2) · Σ_y D(y)^2,
  because all cross terms are ≥ 0.  For the tilted Collatz family w_a = θ^a this gives, after normalization,
      S_n ≥ A · S_{n-1},   A = 3(1-θ)/(1+θ)    (`A_gt_one_iff`: A > 1 ↔ θ < 1/2, `A_eq_one`: θ = 1/2),
  so for θ < 1/2 the density is exponentially far from uniform in L², and θ = 1/2 (Collatz/Tao) is the boundary.
-/
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Basic.Real.Basic
import Mathlib.Algebra.Order.Field.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity

open Finset

/-- The square of a sum of nonnegative terms dominates the sum of their squares. -/
theorem sum_sq_le_sq_sum {ι : Type*} [DecidableEq ι] (s : Finset ι) (f : ι → ℝ) (hf : ∀ i ∈ s, 0 ≤ f i) :
    ∑ i ∈ s, f i ^ 2 ≤ (∑ i ∈ s, f i) ^ 2 := by
  induction s using Finset.induction_on with
  | empty => simp
  | insert a s ha ih =>
    rw [sum_insert ha, sum_insert ha]
    have h1 := ih (fun i hi => hf i (mem_insert_of_mem hi))
    have h2 : 0 ≤ f a := hf a (mem_insert_self a s)
    have h3 : 0 ≤ ∑ i ∈ s, f i := sum_nonneg (fun i hi => hf i (mem_insert_of_mem hi))
    nlinarith

/-- Diagonal domination. -/
theorem diag_domination {X Y B : Type*} [DecidableEq B] (xs : Finset X) (bs : Finset B) (ys : Finset Y)
    (valid : B → X → Prop) [∀ b x, Decidable (valid b x)] (f : B → X → Y) (w : B → ℝ) (D : Y → ℝ)
    (hD : ∀ y, 0 ≤ D y) (hw : ∀ b, 0 ≤ w b)
    (hbij : ∀ b ∈ bs, ∑ x ∈ xs.filter (valid b), D (f b x) ^ 2 = ∑ y ∈ ys, D y ^ 2) :
    (∑ b ∈ bs, w b ^ 2) * ∑ y ∈ ys, D y ^ 2 ≤
      ∑ x ∈ xs, (∑ b ∈ bs.filter (fun b => valid b x), w b * D (f b x)) ^ 2 := by
  -- step 1: drop the cross terms
  have step1 : ∀ x ∈ xs, ∑ b ∈ bs.filter (fun b => valid b x), (w b * D (f b x)) ^ 2 ≤
      (∑ b ∈ bs.filter (fun b => valid b x), w b * D (f b x)) ^ 2 := fun x _ =>
    sum_sq_le_sq_sum _ _ (fun b _ => mul_nonneg (hw b) (hD _))
  refine le_trans ?_ (sum_le_sum step1)
  -- step 2: swap the sums and reindex each branch through its bijection
  have swap : ∑ x ∈ xs, ∑ b ∈ bs.filter (fun b => valid b x), (w b * D (f b x)) ^ 2 =
      ∑ b ∈ bs, w b ^ 2 * ∑ x ∈ xs.filter (valid b), D (f b x) ^ 2 := by
    simp_rw [sum_filter, mul_sum, mul_pow]
    rw [sum_comm]
    refine sum_congr rfl (fun b _ => sum_congr rfl (fun x _ => ?_))
    split_ifs <;> simp
  rw [swap, sum_mul]
  exact le_of_eq (sum_congr rfl (fun b hb => by rw [hbij b hb]))

/-- The diagonal factor of the tilted family, after normalization. -/
noncomputable def A (θ : ℝ) : ℝ := 3 * (1 - θ) / (1 + θ)

theorem A_eq_one : A (1 / 2) = 1 := by unfold A; norm_num

theorem A_gt_one_iff (θ : ℝ) (h0 : 0 < θ) : 1 < A θ ↔ θ < 1 / 2 := by
  unfold A
  rw [lt_div_iff₀ (by linarith)]
  constructor <;> intro h <;> linarith

/-- Normalization algebra: with c = θ / (3(1-θ)) (mean of the unnormalized step) and diagonal mass
θ²/(1-θ²) spread over a third of the points, the diagonal factor is exactly A θ. -/
theorem diag_factor (θ : ℝ) (h0 : 0 < θ) (h1 : θ < 1) :
    (1 / 3) * (θ ^ 2 / (1 - θ ^ 2)) / (θ / (3 * (1 - θ))) ^ 2 = A θ := by
  unfold A
  have : (1 - θ) ≠ 0 := by linarith
  have : (1 + θ) ≠ 0 := by linarith
  have : (1 - θ ^ 2) = (1 - θ) * (1 + θ) := by ring
  rw [this]
  field_simp
