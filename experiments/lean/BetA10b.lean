import BetA10

/-!
# A10′: Theorem A at θ = 101/200 (within 0.0011 of the method's threshold θ* = 0.503973)

The charged-pair condition `T3b a u b v` is equivalent to a residue condition:
`a ≡ b (mod 6)` and, with `a − b = 6t`, `u ≡ v (mod 2)` and `u − v ≡ (−1)^u t (mod 3)`
(`T3b_imp` proves the direction needed). Hence the u,v-sum depends only on `u mod 6, v mod 6` and
`t mod 3`, and is bounded by exact geometric class sums (`Cinf`). The a,b-sum runs over pairs at
distance `6(k+1)` with a period-3 weight (`row_lt`, `row_gt`). This gives an upper bound for ρ that
equals the true infinite-letter ρ(θ); at θ = 101/200 it is ≈ 0.99741 < 1 (`rho_bound`).

* `thmA_101_200` : for every truncation K and n ≥ 1, `avgQ (Pgeo (101/200)) K n ≤ 3500`.
-/

open Finset

namespace BetA10b

open BetThmA BetAvg2 BetA10

/-- Residue condition for the second letters. `r = t mod 3`, where `a − b = 6t`. -/
def clsN (r α β : ℕ) : Prop :=
  α % 2 = β % 2 ∧ (α + 2 * β + (if α % 2 = 0 then 2 * r else r)) % 3 = 0

instance (r α β : ℕ) : Decidable (clsN r α β) := by unfold clsN; infer_instance

/-- `t mod 3` for `a ≡ b (mod 6)`, `a − b = 6t`. -/
def tres (a b : ℕ) : ℕ := (a / 6 + 2 * (b / 6)) % 3

theorem T3b_imp {a u b v : ℕ} (h : T3b a u b v) :
    a % 6 = b % 6 ∧ clsN (tres a b) (u % 6) (v % 6) := by
  unfold T3b at h
  obtain ⟨h2, h3, hp, hσ⟩ := h
  have hab : a % 6 = b % 6 := by omega
  refine ⟨hab, ?_⟩
  unfold clsN tres
  rw [pow_add] at hσ
  push_cast at hσ
  rcases Nat.even_or_odd a with ha | ha <;> rcases Nat.even_or_odd u with hu | hu <;>
    simp only [ha.neg_one_pow, hu.neg_one_pow, one_mul, mul_one, neg_mul, mul_neg, neg_neg] at hσ
  all_goals first
    | (have ha' := Nat.even_iff.mp ha; have hu' := Nat.even_iff.mp hu
       refine ⟨by omega, ?_⟩; rw [if_pos (by omega)]; omega)
    | (have ha' := Nat.even_iff.mp ha; have hu' := Nat.odd_iff.mp hu
       refine ⟨by omega, ?_⟩; rw [if_neg (by omega)]; omega)
    | (have ha' := Nat.odd_iff.mp ha; have hu' := Nat.even_iff.mp hu
       refine ⟨by omega, ?_⟩; rw [if_pos (by omega)]; omega)
    | (have ha' := Nat.odd_iff.mp ha; have hu' := Nat.odd_iff.mp hu
       refine ⟨by omega, ?_⟩; rw [if_neg (by omega)]; omega)

/-- Representative `≥ 1` of a class mod 6. -/
def rep (α : ℕ) : ℕ := if α = 0 then 6 else α

/-- Exact class mass of the infinite geometric law on `{u ≥ 1 : u ≡ α (6)}`. -/
noncomputable def G (θ : ℝ) (α : ℕ) : ℝ := Pgeo θ (rep α) / (1 - θ ^ 6)

theorem class_le {θ : ℝ} (h0 : 0 ≤ θ) (h1 : θ < 1) {α : ℕ} (hα : α < 6) (K : ℕ) :
    ∑ u ∈ (range K).filter (fun u => u % 6 = α), Pgeo θ u ≤ G θ α := by
  have hP := Pgeo_nonneg h0 h1.le
  have hr0 : rep α ≠ 0 := by unfold rep; split_ifs <;> omega
  set s := (range K).image (fun k => rep α + 6 * k)
  have hsub : (range K).filter (fun u => u % 6 = α) ⊆ insert 0 s := by
    intro u hu
    simp only [Finset.mem_filter, Finset.mem_range] at hu
    by_cases hu0 : u = 0
    · exact Finset.mem_insert.mpr (Or.inl hu0)
    · refine Finset.mem_insert.mpr (Or.inr (Finset.mem_image.mpr ⟨(u - rep α) / 6, ?_, ?_⟩))
      · rw [Finset.mem_range]; unfold rep; split_ifs <;> omega
      · unfold rep; split_ifs <;> omega
  have hθ6 : 0 ≤ θ ^ 6 := pow_nonneg h0 6
  have hθ61 : θ ^ 6 < 1 := pow_lt_one₀ h0 h1 (by norm_num)
  have hs : ∑ u ∈ s, Pgeo θ u = Pgeo θ (rep α) * ∑ k ∈ range K, (θ ^ 6) ^ k := by
    rw [Finset.sum_image (fun x _ y _ h => by
      have h' : rep α + 6 * x = rep α + 6 * y := h
      omega), Finset.mul_sum]
    refine Finset.sum_congr rfl (fun k _ => ?_)
    rw [Pgeo_shift θ hr0, ← pow_mul]; ring
  have hins : ∑ u ∈ insert 0 s, Pgeo θ u ≤ ∑ u ∈ s, Pgeo θ u := by
    by_cases h0s : (0 : ℕ) ∈ s
    · rw [Finset.insert_eq_of_mem h0s]
    · rw [Finset.sum_insert h0s, Pgeo_zero, zero_add]
  have hg := geom_le hθ6 hθ61 K
  calc ∑ u ∈ (range K).filter (fun u => u % 6 = α), Pgeo θ u
      ≤ ∑ u ∈ insert 0 s, Pgeo θ u := Finset.sum_le_sum_of_subset_of_nonneg hsub (fun u _ _ => hP u)
    _ ≤ Pgeo θ (rep α) * ∑ k ∈ range K, (θ ^ 6) ^ k := hins.trans (le_of_eq hs)
    _ ≤ Pgeo θ (rep α) * (1 / (1 - θ ^ 6)) := mul_le_mul_of_nonneg_left hg (hP _)
    _ = G θ α := by unfold G; ring

/-- Exact (infinite-letter) value of the second-letter sum for residue `r`. -/
noncomputable def Cinf (θ : ℝ) (r : ℕ) : ℝ :=
  ∑ α ∈ range 6, ∑ β ∈ range 6, if clsN r α β then G θ α * G θ β else 0

theorem Cinf_nonneg {θ : ℝ} (h0 : 0 ≤ θ) (h1 : θ < 1) (r : ℕ) : 0 ≤ Cinf θ r := by
  have hG : ∀ α, 0 ≤ G θ α := fun α => div_nonneg (Pgeo_nonneg h0 h1.le _)
    (by have := pow_lt_one₀ h0 h1 (show (6 : ℕ) ≠ 0 by norm_num); linarith)
  unfold Cinf
  exact Finset.sum_nonneg (fun α _ => Finset.sum_nonneg (fun β _ => by
    split_ifs
    · exact mul_nonneg (hG α) (hG β)
    · exact le_refl _))

theorem C_le {θ : ℝ} (h0 : 0 ≤ θ) (h1 : θ < 1) (r K : ℕ) :
    ∑ u ∈ range K, ∑ v ∈ range K,
      (if clsN r (u % 6) (v % 6) then Pgeo θ u * Pgeo θ v else 0) ≤ Cinf θ r := by
  have hP := Pgeo_nonneg h0 h1.le
  have hmaps : ∀ x ∈ range K, x % 6 ∈ range 6 := fun x _ => Finset.mem_range.mpr (Nat.mod_lt x (by norm_num))
  rw [← Finset.sum_fiberwise_of_maps_to hmaps]
  unfold Cinf
  refine Finset.sum_le_sum (fun α hα => ?_)
  have hα6 := Finset.mem_range.mp hα
  have e1 : ∑ u ∈ (range K).filter (fun u => u % 6 = α), ∑ v ∈ range K,
      (if clsN r (u % 6) (v % 6) then Pgeo θ u * Pgeo θ v else 0)
      = ∑ β ∈ range 6, ∑ u ∈ (range K).filter (fun u => u % 6 = α),
          ∑ v ∈ (range K).filter (fun v => v % 6 = β),
            (if clsN r α β then Pgeo θ u * Pgeo θ v else 0) := by
    have step : ∀ u ∈ (range K).filter (fun u => u % 6 = α), ∑ v ∈ range K,
        (if clsN r (u % 6) (v % 6) then Pgeo θ u * Pgeo θ v else 0)
        = ∑ β ∈ range 6, ∑ v ∈ (range K).filter (fun v => v % 6 = β),
            (if clsN r α β then Pgeo θ u * Pgeo θ v else 0) := by
      intro u hu
      rw [← Finset.sum_fiberwise_of_maps_to hmaps]
      refine Finset.sum_congr rfl (fun β _ => Finset.sum_congr rfl (fun v hv => ?_))
      rw [(Finset.mem_filter.mp hu).2, (Finset.mem_filter.mp hv).2]
    rw [Finset.sum_congr rfl step, Finset.sum_comm]
  rw [e1]
  refine Finset.sum_le_sum (fun β hβ => ?_)
  have hβ6 := Finset.mem_range.mp hβ
  by_cases hc : clsN r α β
  · simp only [if_pos hc]
    rw [← Finset.sum_mul_sum]
    have hA := class_le h0 h1 hα6 K
    have hB := class_le h0 h1 hβ6 K
    have hA0 : 0 ≤ ∑ u ∈ (range K).filter (fun u => u % 6 = α), Pgeo θ u :=
      Finset.sum_nonneg (fun u _ => hP u)
    have hB0 : 0 ≤ ∑ v ∈ (range K).filter (fun v => v % 6 = β), Pgeo θ v :=
      Finset.sum_nonneg (fun v _ => hP v)
    exact mul_le_mul hA hB hB0 (hA0.trans hA)
  · simp only [if_neg hc, Finset.sum_const_zero, le_refl]

/-- Period-3 geometric bound. -/
theorem per3_le {x : ℝ} (h0 : 0 ≤ x) (h1 : x < 1) (f : ℕ → ℝ) (hf : ∀ k, 0 ≤ f k)
    (hper : ∀ k, f (k + 3) = f k) (K : ℕ) :
    ∑ k ∈ range K, x ^ (k + 1) * f k ≤ (x * f 0 + x ^ 2 * f 1 + x ^ 3 * f 2) / (1 - x ^ 3) := by
  have hfj : ∀ j i, f (3 * j + i) = f i := by
    intro j; induction j with
    | zero => intro i; simp
    | succ j ih => intro i; rw [show 3 * (j + 1) + i = (3 * j + i) + 3 by ring, hper, ih]
  have hblock : ∀ J, ∑ k ∈ range (3 * J), x ^ (k + 1) * f k
      = (x * f 0 + x ^ 2 * f 1 + x ^ 3 * f 2) * ∑ j ∈ range J, (x ^ 3) ^ j := by
    intro J; induction J with
    | zero => simp
    | succ J ih =>
      rw [show 3 * (J + 1) = 3 * J + 1 + 1 + 1 by ring, Finset.sum_range_succ, Finset.sum_range_succ,
        Finset.sum_range_succ, ih, Finset.sum_range_succ]
      have e0 := hfj J 0; have e1 := hfj J 1; have e2 := hfj J 2
      simp only [add_zero] at e0
      rw [show 3 * J + 1 = 3 * J + 1 from rfl] at e1
      rw [e0, e1, e2]
      ring
  have hx3 : 0 ≤ x ^ 3 := pow_nonneg h0 3
  have hx31 : x ^ 3 < 1 := pow_lt_one₀ h0 h1 (by norm_num)
  have hA : 0 ≤ x * f 0 + x ^ 2 * f 1 + x ^ 3 * f 2 := by
    have := hf 0; have := hf 1; have := hf 2; positivity
  calc ∑ k ∈ range K, x ^ (k + 1) * f k ≤ ∑ k ∈ range (3 * K), x ^ (k + 1) * f k :=
        Finset.sum_le_sum_of_subset_of_nonneg (Finset.range_mono (by omega))
          (fun k _ _ => mul_nonneg (pow_nonneg h0 _) (hf k))
    _ = (x * f 0 + x ^ 2 * f 1 + x ^ 3 * f 2) * ∑ j ∈ range K, (x ^ 3) ^ j := hblock K
    _ ≤ (x * f 0 + x ^ 2 * f 1 + x ^ 3 * f 2) * (1 / (1 - x ^ 3)) :=
        mul_le_mul_of_nonneg_left (geom_le hx3 hx31 K) hA
    _ = _ := by ring

/-- Row sum, partners above `a` (b = a + 6(k+1), t = −(k+1)). -/
theorem row_gt {θ : ℝ} (h0 : 0 ≤ θ) (h1 : θ < 1) (K a : ℕ) :
    Pgeo θ a * ∑ b ∈ range K, (if a < b ∧ b % 6 = a % 6 then Pgeo θ b * Cinf θ (tres a b) else 0)
      ≤ Pgeo θ a ^ 2 * ((θ ^ 6 * Cinf θ 2 + (θ ^ 6) ^ 2 * Cinf θ 1 + (θ ^ 6) ^ 3 * Cinf θ 0)
          / (1 - (θ ^ 6) ^ 3)) := by
  have hP := Pgeo_nonneg h0 h1.le
  have hC := Cinf_nonneg h0 h1
  by_cases ha : a = 0
  · subst ha; rw [Pgeo_zero]; simp
  set f : ℕ → ℝ := fun k => Cinf θ ((2 * (k + 1)) % 3)
  have hsub : (range K).filter (fun b => a < b ∧ b % 6 = a % 6)
      ⊆ (range K).image (fun k => a + 6 * (k + 1)) := by
    intro b hb
    simp only [Finset.mem_filter, Finset.mem_range] at hb
    simp only [Finset.mem_image, Finset.mem_range]
    exact ⟨(b - a) / 6 - 1, by omega, by omega⟩
  have hinner : ∑ b ∈ range K, (if a < b ∧ b % 6 = a % 6 then Pgeo θ b * Cinf θ (tres a b) else 0)
      ≤ Pgeo θ a * ∑ k ∈ range K, (θ ^ 6) ^ (k + 1) * f k := by
    rw [← Finset.sum_filter]
    calc ∑ b ∈ (range K).filter (fun b => a < b ∧ b % 6 = a % 6), Pgeo θ b * Cinf θ (tres a b)
        ≤ ∑ b ∈ (range K).image (fun k => a + 6 * (k + 1)), Pgeo θ b * Cinf θ (tres a b) :=
          Finset.sum_le_sum_of_subset_of_nonneg hsub (fun b _ _ => mul_nonneg (hP b) (hC _))
      _ = ∑ k ∈ range K, Pgeo θ (a + 6 * (k + 1)) * Cinf θ (tres a (a + 6 * (k + 1))) :=
          Finset.sum_image (fun x _ y _ h => by
            have h' : a + 6 * (x + 1) = a + 6 * (y + 1) := h
            omega)
      _ = Pgeo θ a * ∑ k ∈ range K, (θ ^ 6) ^ (k + 1) * f k := by
          rw [Finset.mul_sum]
          refine Finset.sum_congr rfl (fun k _ => ?_)
          have ht : tres a (a + 6 * (k + 1)) = (2 * (k + 1)) % 3 := by unfold tres; omega
          rw [ht, Pgeo_shift θ ha, ← pow_mul]
          simp only [f]; ring
  have hf : ∀ k, 0 ≤ f k := fun k => hC _
  have hper : ∀ k, f (k + 3) = f k := by
    intro k; show Cinf θ ((2 * (k + 3 + 1)) % 3) = Cinf θ ((2 * (k + 1)) % 3); congr 1; omega
  have hθ6 : 0 ≤ θ ^ 6 := pow_nonneg h0 6
  have hθ61 : θ ^ 6 < 1 := pow_lt_one₀ h0 h1 (by norm_num)
  have hpb := per3_le hθ6 hθ61 f hf hper K
  have e0 : f 0 = Cinf θ 2 := rfl
  have e1 : f 1 = Cinf θ 1 := rfl
  have e2 : f 2 = Cinf θ 0 := rfl
  rw [e0, e1, e2] at hpb
  have hPa := hP a
  calc Pgeo θ a * ∑ b ∈ range K, _ ≤ Pgeo θ a * (Pgeo θ a * ∑ k ∈ range K, (θ ^ 6) ^ (k + 1) * f k) :=
        mul_le_mul_of_nonneg_left hinner hPa
    _ ≤ Pgeo θ a * (Pgeo θ a * ((θ ^ 6 * Cinf θ 2 + (θ ^ 6) ^ 2 * Cinf θ 1 + (θ ^ 6) ^ 3 * Cinf θ 0)
          / (1 - (θ ^ 6) ^ 3))) :=
        mul_le_mul_of_nonneg_left (mul_le_mul_of_nonneg_left hpb hPa) hPa
    _ = _ := by ring

/-- Row sum, partners below `b` (a = b + 6(k+1), t = k+1), written with the roles swapped. -/
theorem row_lt {θ : ℝ} (h0 : 0 ≤ θ) (h1 : θ < 1) (K b : ℕ) :
    Pgeo θ b * ∑ a ∈ range K, (if b < a ∧ a % 6 = b % 6 then Pgeo θ a * Cinf θ (tres a b) else 0)
      ≤ Pgeo θ b ^ 2 * ((θ ^ 6 * Cinf θ 1 + (θ ^ 6) ^ 2 * Cinf θ 2 + (θ ^ 6) ^ 3 * Cinf θ 0)
          / (1 - (θ ^ 6) ^ 3)) := by
  have hP := Pgeo_nonneg h0 h1.le
  have hC := Cinf_nonneg h0 h1
  by_cases hb : b = 0
  · subst hb; rw [Pgeo_zero]; simp
  set f : ℕ → ℝ := fun k => Cinf θ ((k + 1) % 3)
  have hsub : (range K).filter (fun a => b < a ∧ a % 6 = b % 6)
      ⊆ (range K).image (fun k => b + 6 * (k + 1)) := by
    intro a ha
    simp only [Finset.mem_filter, Finset.mem_range] at ha
    simp only [Finset.mem_image, Finset.mem_range]
    exact ⟨(a - b) / 6 - 1, by omega, by omega⟩
  have hinner : ∑ a ∈ range K, (if b < a ∧ a % 6 = b % 6 then Pgeo θ a * Cinf θ (tres a b) else 0)
      ≤ Pgeo θ b * ∑ k ∈ range K, (θ ^ 6) ^ (k + 1) * f k := by
    rw [← Finset.sum_filter]
    calc ∑ a ∈ (range K).filter (fun a => b < a ∧ a % 6 = b % 6), Pgeo θ a * Cinf θ (tres a b)
        ≤ ∑ a ∈ (range K).image (fun k => b + 6 * (k + 1)), Pgeo θ a * Cinf θ (tres a b) :=
          Finset.sum_le_sum_of_subset_of_nonneg hsub (fun a _ _ => mul_nonneg (hP a) (hC _))
      _ = ∑ k ∈ range K, Pgeo θ (b + 6 * (k + 1)) * Cinf θ (tres (b + 6 * (k + 1)) b) :=
          Finset.sum_image (fun x _ y _ h => by
            have h' : b + 6 * (x + 1) = b + 6 * (y + 1) := h
            omega)
      _ = Pgeo θ b * ∑ k ∈ range K, (θ ^ 6) ^ (k + 1) * f k := by
          rw [Finset.mul_sum]
          refine Finset.sum_congr rfl (fun k _ => ?_)
          have ht : tres (b + 6 * (k + 1)) b = (k + 1) % 3 := by unfold tres; omega
          rw [ht, Pgeo_shift θ hb, ← pow_mul]
          simp only [f]; ring
  have hf : ∀ k, 0 ≤ f k := fun k => hC _
  have hper : ∀ k, f (k + 3) = f k := by
    intro k; show Cinf θ ((k + 3 + 1) % 3) = Cinf θ ((k + 1) % 3); congr 1; omega
  have hθ6 : 0 ≤ θ ^ 6 := pow_nonneg h0 6
  have hθ61 : θ ^ 6 < 1 := pow_lt_one₀ h0 h1 (by norm_num)
  have hpb := per3_le hθ6 hθ61 f hf hper K
  have e0 : f 0 = Cinf θ 1 := rfl
  have e1 : f 1 = Cinf θ 2 := rfl
  have e2 : f 2 = Cinf θ 0 := rfl
  rw [e0, e1, e2] at hpb
  have hPb := hP b
  calc Pgeo θ b * ∑ a ∈ range K, _ ≤ Pgeo θ b * (Pgeo θ b * ∑ k ∈ range K, (θ ^ 6) ^ (k + 1) * f k) :=
        mul_le_mul_of_nonneg_left hinner hPb
    _ ≤ Pgeo θ b * (Pgeo θ b * ((θ ^ 6 * Cinf θ 1 + (θ ^ 6) ^ 2 * Cinf θ 2 + (θ ^ 6) ^ 3 * Cinf θ 0)
          / (1 - (θ ^ 6) ^ 3))) :=
        mul_le_mul_of_nonneg_left (mul_le_mul_of_nonneg_left hpb hPb) hPb
    _ = _ := by ring

/-- `w₃` is bounded by the pair sum over `a ≡ b (6)` weighted by the exact second-letter sums. -/
theorem w3_le {θ : ℝ} (h0 : 0 ≤ θ) (h1 : θ < 1) (K : ℕ) :
    w3 (Pgeo θ) K ≤ ∑ a ∈ range K, ∑ b ∈ range K,
      (if a ≠ b ∧ a % 6 = b % 6 then Pgeo θ a * Pgeo θ b * Cinf θ (tres a b) else 0) := by
  have hP := Pgeo_nonneg h0 h1.le
  have hfin : w3 (Pgeo θ) K ≤ ∑ a : Fin K, ∑ b : Fin K,
      (if (a : ℕ) ≠ b ∧ (a : ℕ) % 6 = (b : ℕ) % 6 then
        Pgeo θ a * Pgeo θ b * Cinf θ (tres a b) else 0) := by
    unfold w3
    refine Finset.sum_le_sum (fun a _ => Finset.sum_le_sum (fun b _ => ?_))
    by_cases hab : (a : ℕ) ≠ b ∧ (a : ℕ) % 6 = (b : ℕ) % 6
    · rw [if_pos hab]
      calc ∑ u : Fin K, ∑ v : Fin K, (if a ≠ b ∧ T3b a u b v then
              Pgeo θ a * Pgeo θ u * (Pgeo θ b * Pgeo θ v) else 0)
          ≤ ∑ u : Fin K, ∑ v : Fin K, Pgeo θ a * Pgeo θ b *
              (if clsN (tres a b) ((u : ℕ) % 6) ((v : ℕ) % 6) then Pgeo θ u * Pgeo θ v else 0) := by
            refine Finset.sum_le_sum (fun u _ => Finset.sum_le_sum (fun v _ => ?_))
            by_cases hT : a ≠ b ∧ T3b a u b v
            · rw [if_pos hT, if_pos (T3b_imp hT.2).2]; exact le_of_eq (by ring)
            · rw [if_neg hT]
              exact mul_nonneg (mul_nonneg (hP _) (hP _)) (by
                split_ifs
                · exact mul_nonneg (hP _) (hP _)
                · exact le_refl _)
        _ = Pgeo θ a * Pgeo θ b * ∑ u ∈ range K, ∑ v ∈ range K,
              (if clsN (tres a b) (u % 6) (v % 6) then Pgeo θ u * Pgeo θ v else 0) := by
            simp only [← Finset.mul_sum]
            congr 1
            rw [Fin.sum_univ_eq_sum_range (fun u => ∑ v : Fin K,
              (if clsN (tres a b) (u % 6) ((v : ℕ) % 6) then Pgeo θ u * Pgeo θ v else 0)) K]
            exact Finset.sum_congr rfl (fun u _ => Fin.sum_univ_eq_sum_range
              (fun v => if clsN (tres a b) (u % 6) (v % 6) then Pgeo θ u * Pgeo θ v else 0) K)
        _ ≤ Pgeo θ a * Pgeo θ b * Cinf θ (tres a b) :=
            mul_le_mul_of_nonneg_left (C_le h0 h1 _ K) (mul_nonneg (hP _) (hP _))
    · rw [if_neg hab]
      refine le_of_eq (Finset.sum_eq_zero (fun u _ => Finset.sum_eq_zero (fun v _ => ?_)))
      rw [if_neg]
      rintro ⟨hne, hT⟩
      exact hab ⟨Fin.val_ne_of_ne hne, (T3b_imp hT).1⟩
  refine hfin.trans (le_of_eq ?_)
  rw [Fin.sum_univ_eq_sum_range (fun a => ∑ b : Fin K,
    (if a ≠ (b : ℕ) ∧ a % 6 = (b : ℕ) % 6 then Pgeo θ a * Pgeo θ b * Cinf θ (tres a b) else 0)) K]
  exact Finset.sum_congr rfl (fun a _ => Fin.sum_univ_eq_sum_range
    (fun b => if a ≠ b ∧ a % 6 = b % 6 then Pgeo θ a * Pgeo θ b * Cinf θ (tres a b) else 0) K)

/-- The two row weights. -/
noncomputable def Hm (θ : ℝ) : ℝ :=
  (θ ^ 6 * Cinf θ 2 + (θ ^ 6) ^ 2 * Cinf θ 1 + (θ ^ 6) ^ 3 * Cinf θ 0) / (1 - (θ ^ 6) ^ 3)
noncomputable def Hp (θ : ℝ) : ℝ :=
  (θ ^ 6 * Cinf θ 1 + (θ ^ 6) ^ 2 * Cinf θ 2 + (θ ^ 6) ^ 3 * Cinf θ 0) / (1 - (θ ^ 6) ^ 3)

theorem pairs_le' {θ : ℝ} (h0 : 0 ≤ θ) (h1 : θ < 1) (K : ℕ) :
    ∑ a ∈ range K, ∑ b ∈ range K,
      (if a ≠ b ∧ a % 6 = b % 6 then Pgeo θ a * Pgeo θ b * Cinf θ (tres a b) else 0)
      ≤ (∑ a ∈ range K, Pgeo θ a ^ 2) * (Hm θ + Hp θ) := by
  have hsplit : ∀ a b : ℕ, (if a ≠ b ∧ a % 6 = b % 6 then Pgeo θ a * Pgeo θ b * Cinf θ (tres a b) else 0)
      = Pgeo θ a * (if a < b ∧ b % 6 = a % 6 then Pgeo θ b * Cinf θ (tres a b) else 0)
        + Pgeo θ b * (if b < a ∧ a % 6 = b % 6 then Pgeo θ a * Cinf θ (tres a b) else 0) := by
    intro a b
    rcases lt_trichotomy a b with h | h | h
    · by_cases h6 : a % 6 = b % 6
      · rw [if_pos ⟨by omega, h6⟩, if_pos ⟨h, h6.symm⟩, if_neg (by omega)]; ring
      · rw [if_neg (by omega), if_neg (by omega), if_neg (by omega)]; ring
    · subst h; simp
    · by_cases h6 : a % 6 = b % 6
      · rw [if_pos ⟨by omega, h6⟩, if_neg (by omega), if_pos ⟨h, h6⟩]; ring
      · rw [if_neg (by omega), if_neg (by omega), if_neg (by omega)]; ring
  simp only [hsplit, Finset.sum_add_distrib]
  have hA : ∑ a ∈ range K, ∑ b ∈ range K,
      Pgeo θ a * (if a < b ∧ b % 6 = a % 6 then Pgeo θ b * Cinf θ (tres a b) else 0)
      ≤ (∑ a ∈ range K, Pgeo θ a ^ 2) * Hm θ := by
    rw [Finset.sum_mul]
    refine Finset.sum_le_sum (fun a _ => ?_)
    rw [← Finset.mul_sum]; exact row_gt h0 h1 K a
  have hB : ∑ a ∈ range K, ∑ b ∈ range K,
      Pgeo θ b * (if b < a ∧ a % 6 = b % 6 then Pgeo θ a * Cinf θ (tres a b) else 0)
      ≤ (∑ a ∈ range K, Pgeo θ a ^ 2) * Hp θ := by
    rw [Finset.sum_comm, Finset.sum_mul]
    refine Finset.sum_le_sum (fun b _ => ?_)
    rw [← Finset.mul_sum]; exact row_lt h0 h1 K b
  rw [mul_add]; linarith

/-- The numerical heart: the exact infinite-letter ρ at θ = 101/200 is below `1 − 9/3500`. -/
theorem rho_num : 3 * ((1 - (101 / 200 : ℝ)) / (1 + 101 / 200))
    + 9 * ((1 - (101 / 200 : ℝ)) / (1 + 101 / 200)) * (Hm (101 / 200) + Hp (101 / 200))
    ≤ 1 - 9 / 3500 := by
  unfold Hm Hp Cinf G rep Pgeo
  simp only [Finset.sum_range_succ, Finset.sum_range_zero, clsN]
  norm_num

theorem thmA_101_200 (K n : ℕ) (hn : 1 ≤ n) : BetThmAg.avgQ (Pgeo (101 / 200)) K n ≤ 3500 := by
  have h0 : (0 : ℝ) ≤ 101 / 200 := by norm_num
  have h1 : (101 / 200 : ℝ) < 1 := by norm_num
  have hP := Pgeo_nonneg h0 h1.le
  have hsum := mass_le h0 h1 K
  have hS2 := S2_le h0 h1 K
  have hS2r : ∑ a ∈ range K, Pgeo (101 / 200) a ^ 2 = ∑ a : Fin K, Pgeo (101 / 200) a ^ 2 :=
    (Fin.sum_univ_eq_sum_range (fun a => Pgeo (101 / 200) a ^ 2) K).symm
  have hH : 0 ≤ Hm (101 / 200) + Hp (101 / 200) := by
    have hC := Cinf_nonneg h0 h1
    have hd : (0 : ℝ) < 1 - ((101 / 200 : ℝ) ^ 6) ^ 3 := by norm_num
    unfold Hm Hp
    have := hC 0; have := hC 1; have := hC 2
    positivity
  have hw := (w3_le h0 h1 K).trans (pairs_le' h0 h1 K)
  rw [hS2r] at hw
  have hnum := rho_num
  set σ := (1 - (101 / 200 : ℝ)) / (1 + 101 / 200)
  set H := Hm (101 / 200) + Hp (101 / 200)
  have hSH : (∑ a : Fin K, Pgeo (101 / 200) a ^ 2) * H ≤ σ * H := mul_le_mul_of_nonneg_right hS2 hH
  have hρ : 3 * (∑ a : Fin K, Pgeo (101 / 200) a ^ 2) + 9 * w3 (Pgeo (101 / 200)) K ≤ 1 - 9 / 3500 := by
    linarith
  have hρ1 : 3 * (∑ a : Fin K, Pgeo (101 / 200) a ^ 2) + 9 * w3 (Pgeo (101 / 200)) K < 1 := by linarith
  have hmain := BetThmAg.thmA_g (Pgeo (101 / 200)) hP K hsum hρ1 n hn
  have hx1 := avgQ_one_le (Pgeo (101 / 200)) hP K hsum
  have hx2 := avgQ_two_le (Pgeo (101 / 200)) hP K hsum
  have h9 : 9 / (1 - 3 * (∑ a : Fin K, Pgeo (101 / 200) a ^ 2) - 9 * w3 (Pgeo (101 / 200)) K) ≤ 3500 := by
    have hpos : 0 < 1 - 3 * (∑ a : Fin K, Pgeo (101 / 200) a ^ 2) - 9 * w3 (Pgeo (101 / 200)) K := by
      linarith
    rw [div_le_iff₀ hpos]; linarith
  calc BetThmAg.avgQ (Pgeo (101 / 200)) K n ≤ _ := hmain
    _ ≤ 3500 := max_le (max_le (by linarith) (by linarith)) h9

end BetA10b
