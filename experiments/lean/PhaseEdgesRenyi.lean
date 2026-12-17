/-
  PhaseEdgesRenyi.lean — mission Stage 1a (thin phase, Rényi form) (the exact series Σ_{a≥1} 4^-a = 1/3 is in PhaseEdgesSeries.lean).
  See PhaseEdgesQ.lean for the object and the 1b (L^q) half.
-/
import Mathlib.Analysis.SpecialFunctions.Pow.NNReal
import Mathlib.Data.Fintype.Pi

open Finset

/-! ### 1a: thin phase via a Rényi (s < 1) bound -/

/-- (a + b)^p ≤ a^p + b^p for a, b ≥ 0 and 0 < p ≤ 1 (self-contained, to keep imports light). -/
theorem rpow_add_le' {a b p : ℝ} (ha : 0 ≤ a) (hb : 0 ≤ b) (hp0 : 0 < p) (hp1 : p ≤ 1) :
    (a + b) ^ p ≤ a ^ p + b ^ p := by
  rcases eq_or_lt_of_le (add_nonneg ha hb) with h | h
  · have ha0 : a = 0 := by linarith
    have hb0 : b = 0 := by linarith
    subst ha0; subst hb0
    simp [Real.zero_rpow hp0.ne']
  · have hSp : 0 < (a + b) ^ p := Real.rpow_pos_of_pos h p
    have h1 : a / (a + b) ≤ a ^ p / (a + b) ^ p := by
      rw [← Real.div_rpow ha h.le]
      exact Real.self_le_rpow_of_le_one (div_nonneg ha h.le) (by rw [div_le_one h]; linarith) hp1
    have h2 : b / (a + b) ≤ b ^ p / (a + b) ^ p := by
      rw [← Real.div_rpow hb h.le]
      exact Real.self_le_rpow_of_le_one (div_nonneg hb h.le) (by rw [div_le_one h]; linarith) hp1
    have h3 : a / (a + b) + b / (a + b) = 1 := by rw [← add_div]; exact div_self h.ne'
    have h4 : 1 ≤ (a ^ p + b ^ p) / (a + b) ^ p := by rw [add_div]; linarith
    rwa [le_div_iff₀ hSp, one_mul] at h4

theorem rpow_sum_le_sum_rpow' {ι : Type*} [DecidableEq ι] (s : Finset ι) (f : ι → ℝ)
    (hf : ∀ i ∈ s, 0 ≤ f i) (p : ℝ) (hp0 : 0 < p) (hp1 : p ≤ 1) :
    (∑ i ∈ s, f i) ^ p ≤ ∑ i ∈ s, f i ^ p := by
  induction s using Finset.induction_on with
  | empty => simp [Real.zero_rpow hp0.ne']
  | insert a s ha ih =>
    rw [sum_insert ha, sum_insert ha]
    have h1 := ih (fun i hi => hf i (mem_insert_of_mem hi))
    have h2 : 0 ≤ f a := hf a (mem_insert_self a s)
    have h3 : 0 ≤ ∑ i ∈ s, f i := sum_nonneg (fun i hi => hf i (mem_insert_of_mem hi))
    calc (f a + ∑ i ∈ s, f i) ^ p ≤ f a ^ p + (∑ i ∈ s, f i) ^ p :=
          rpow_add_le' h2 h3 hp0 hp1
      _ ≤ f a ^ p + ∑ i ∈ s, f i ^ p := by linarith

/-- If every residue of R carries mass ≥ m under the pushforward of P along π, then |R| m^s ≤ Σ_w P(w)^s. -/
theorem renyi_min_bound {W R : Type*} [DecidableEq W] [DecidableEq R] (Ws : Finset W) (Rs : Finset R)
    (π : W → R) (hπ : ∀ w ∈ Ws, π w ∈ Rs) (P : W → ℝ) (hP : ∀ w, 0 ≤ P w)
    (s m : ℝ) (hs0 : 0 < s) (hs1 : s ≤ 1) (hm0 : 0 ≤ m)
    (hmin : ∀ x ∈ Rs, m ≤ ∑ w ∈ Ws.filter (fun w => π w = x), P w) :
    (Rs.card : ℝ) * m ^ s ≤ ∑ w ∈ Ws, P w ^ s := by
  calc (Rs.card : ℝ) * m ^ s = ∑ x ∈ Rs, m ^ s := by rw [sum_const, nsmul_eq_mul]
    _ ≤ ∑ x ∈ Rs, (∑ w ∈ Ws.filter (fun w => π w = x), P w) ^ s :=
        sum_le_sum (fun x hx => Real.rpow_le_rpow hm0 (hmin x hx) hs0.le)
    _ ≤ ∑ x ∈ Rs, ∑ w ∈ Ws.filter (fun w => π w = x), P w ^ s :=
        sum_le_sum (fun x _ => rpow_sum_le_sum_rpow' _ _ (fun w _ => hP w) s hs0 hs1)
    _ = ∑ w ∈ Ws, P w ^ s := sum_fiberwise_of_maps_to hπ _

/-- Product structure of word weights: Σ_{w ∈ A^N} (Π_i P(w_i))^s = (Σ_{a ∈ A} P(a)^s)^N. -/
theorem renyi_words {α : Type*} (N : ℕ) (A : Finset α) (P : α → ℝ) (hP : ∀ a, 0 ≤ P a) (s : ℝ) :
    ∑ w ∈ Fintype.piFinset (fun _ : Fin N => A), (∏ i, P (w i)) ^ s = (∑ a ∈ A, P a ^ s) ^ N := by
  have : ∀ w : Fin N → α, (∏ i, P (w i)) ^ s = ∏ i, P (w i) ^ s := fun w =>
    (Real.finsetProd_rpow _ _ (fun i _ => hP (w i)) s).symm
  simp_rw [this]
  rw [sum_prod_piFinset A (fun (_ : Fin N) a => P a ^ s), prod_const, card_univ, Fintype.card_fin]

/-! ### Non-vacuity check -/

/-- `rpow_sum_le_sum_rpow'` needs s ≤ 1: it fails at s = 2. -/
example : ¬ (((1 : ℝ) + 1) ^ (2 : ℝ) ≤ (1 : ℝ) ^ (2 : ℝ) + (1 : ℝ) ^ (2 : ℝ)) := by norm_num
