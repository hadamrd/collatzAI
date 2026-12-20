import BetThmAg

/-!
# Theorem A, step A10: an unconditional instance at θ = 3/5

Geometric letter weights `Pgeo θ a = (1−θ) θ^(a−1)` (`a ≥ 1`), `Pgeo θ 0 = 0`, truncated to letters `< K`.

* `mass_le`, `S2_le` : `Σ P ≤ 1`, `Σ P² ≤ (1−θ)/(1+θ)` (any `K`).
* `w3_le_pairs` : `w₃ ≤ Σ_{a ≠ b, a ≡ b (6)} P_a P_b` (charged pairs need `6 ∣ a − b`).
* `pairs_le` : that pair sum is `≤ 2 r Σ P²` with `r = θ⁶/(1−θ⁶)` (geometric tail along `a + 6ℕ`).
* `thmA_three_fifths` : at θ = 3/5, for every truncation `K` and every `n ≥ 1`,
  the average of `Q_n(g)` over `g ≡ 2 (mod 3)` mod `3^n` is at most 310.
  (Here `ρ ≤ (1/4)(3 + 18 r) ≈ 0.9702`; the true value is ≈ 0.778.)
-/

open Finset

namespace BetA10

open BetThmA BetAvg2 BetAvg

/-- Geometric letter weights. -/
noncomputable def Pgeo (θ : ℝ) (a : ℕ) : ℝ := if a = 0 then 0 else (1 - θ) * θ ^ (a - 1)

theorem Pgeo_nonneg {θ : ℝ} (h0 : 0 ≤ θ) (h1 : θ ≤ 1) (a : ℕ) : 0 ≤ Pgeo θ a := by
  unfold Pgeo; split_ifs
  · exact le_refl 0
  · exact mul_nonneg (by linarith) (pow_nonneg h0 _)

theorem Pgeo_zero (θ : ℝ) : Pgeo θ 0 = 0 := by simp [Pgeo]

theorem Pgeo_succ (θ : ℝ) (a : ℕ) : Pgeo θ (a + 1) = (1 - θ) * θ ^ a := by simp [Pgeo]

theorem Pgeo_shift (θ : ℝ) {a : ℕ} (ha : a ≠ 0) (m : ℕ) : Pgeo θ (a + m) = θ ^ m * Pgeo θ a := by
  unfold Pgeo
  rw [if_neg (by omega), if_neg ha, show a + m - 1 = (a - 1) + m by omega, pow_add]; ring

theorem geom_le {y : ℝ} (h0 : 0 ≤ y) (h1 : y < 1) (K : ℕ) :
    ∑ k ∈ range K, y ^ k ≤ 1 / (1 - y) := by
  rw [le_div_iff₀ (by linarith), geom_sum_mul_neg]
  linarith [pow_nonneg h0 K]

theorem sum_fin_le_succ {θ : ℝ} (h0 : 0 ≤ θ) (h1 : θ ≤ 1) (f : ℝ → ℝ) (hf : ∀ x, 0 ≤ x → 0 ≤ f x)
    (K : ℕ) : ∑ a : Fin K, f (Pgeo θ a) ≤ ∑ k ∈ range K, f ((1 - θ) * θ ^ k) + f 0 := by
  rw [Fin.sum_univ_eq_sum_range (fun a => f (Pgeo θ a)) K]
  calc ∑ a ∈ range K, f (Pgeo θ a) ≤ ∑ a ∈ range (K + 1), f (Pgeo θ a) :=
        Finset.sum_le_sum_of_subset_of_nonneg (Finset.range_mono (by omega))
          (fun a _ _ => hf _ (Pgeo_nonneg h0 h1 a))
    _ = ∑ k ∈ range K, f ((1 - θ) * θ ^ k) + f 0 := by
        rw [Finset.sum_range_succ', Pgeo_zero]; simp only [Pgeo_succ]

theorem mass_le {θ : ℝ} (h0 : 0 ≤ θ) (h1 : θ < 1) (K : ℕ) : ∑ a : Fin K, Pgeo θ a ≤ 1 := by
  have := sum_fin_le_succ h0 h1.le (fun x => x) (fun x hx => hx) K
  simp only [add_zero] at this
  have hg := geom_le h0 h1 K
  have : ∑ k ∈ range K, (1 - θ) * θ ^ k = (1 - θ) * ∑ k ∈ range K, θ ^ k := by rw [Finset.mul_sum]
  have hpos : 0 < 1 - θ := by linarith
  have h2 : (1 - θ) * ∑ k ∈ range K, θ ^ k ≤ (1 - θ) * (1 / (1 - θ)) :=
    mul_le_mul_of_nonneg_left hg hpos.le
  rw [mul_one_div_cancel hpos.ne'] at h2
  linarith

theorem S2_le {θ : ℝ} (h0 : 0 ≤ θ) (h1 : θ < 1) (K : ℕ) :
    ∑ a : Fin K, Pgeo θ a ^ 2 ≤ (1 - θ) / (1 + θ) := by
  have h := sum_fin_le_succ h0 h1.le (fun x => x ^ 2) (fun x _ => sq_nonneg x) K
  have hθ2 : 0 ≤ θ ^ 2 := sq_nonneg θ
  have hθ21 : θ ^ 2 < 1 := by nlinarith
  have hg := geom_le hθ2 hθ21 K
  have e : ∑ k ∈ range K, ((1 - θ) * θ ^ k) ^ 2 = (1 - θ) ^ 2 * ∑ k ∈ range K, (θ ^ 2) ^ k := by
    rw [Finset.mul_sum]; exact Finset.sum_congr rfl (fun k _ => by ring)
  have hpos : 0 < 1 - θ ^ 2 := by linarith
  have h2 : (1 - θ) ^ 2 * ∑ k ∈ range K, (θ ^ 2) ^ k ≤ (1 - θ) ^ 2 * (1 / (1 - θ ^ 2)) :=
    mul_le_mul_of_nonneg_left hg (sq_nonneg _)
  have e2 : (1 - θ) ^ 2 * (1 / (1 - θ ^ 2)) = (1 - θ) / (1 + θ) := by
    have : 1 - θ ^ 2 = (1 - θ) * (1 + θ) := by ring
    rw [this]; field_simp
  rw [e] at h
  norm_num at h
  linarith

/-- Charged pairs need `a ≡ b (mod 6)`. -/
theorem w3_le_pairs {θ : ℝ} (h0 : 0 ≤ θ) (h1 : θ < 1) (K : ℕ) :
    w3 (Pgeo θ) K ≤ ∑ a : Fin K, ∑ b : Fin K,
      (if (a : ℕ) ≠ b ∧ (a : ℕ) % 6 = (b : ℕ) % 6 then Pgeo θ a * Pgeo θ b else 0) := by
  have hP := Pgeo_nonneg h0 h1.le
  have hm := mass_le h0 h1 K
  have hm0 : 0 ≤ ∑ a : Fin K, Pgeo θ a := Finset.sum_nonneg (fun a _ => hP _)
  unfold w3
  refine Finset.sum_le_sum (fun a _ => Finset.sum_le_sum (fun b _ => ?_))
  set c := if (a : ℕ) ≠ b ∧ (a : ℕ) % 6 = (b : ℕ) % 6 then Pgeo θ a * Pgeo θ b else 0 with hc
  have hc0 : 0 ≤ c := by rw [hc]; split_ifs <;> [exact mul_nonneg (hP _) (hP _); exact le_refl _]
  calc ∑ u : Fin K, ∑ v : Fin K, (if a ≠ b ∧ T3b a u b v then
          Pgeo θ a * Pgeo θ u * (Pgeo θ b * Pgeo θ v) else 0)
        ≤ ∑ u : Fin K, ∑ v : Fin K, c * (Pgeo θ u * Pgeo θ v) := by
          refine Finset.sum_le_sum (fun u _ => Finset.sum_le_sum (fun v _ => ?_))
          by_cases hT : a ≠ b ∧ T3b a u b v
          · have h6 : (a : ℕ) ≠ b ∧ (a : ℕ) % 6 = (b : ℕ) % 6 := by
              refine ⟨Fin.val_ne_of_ne hT.1, ?_⟩
              obtain ⟨h2, h3, _, _⟩ := hT.2
              omega
            rw [if_pos hT, hc, if_pos h6]; exact le_of_eq (by ring)
          · rw [if_neg hT]; exact mul_nonneg hc0 (mul_nonneg (hP _) (hP _))
    _ = c * ((∑ u : Fin K, Pgeo θ u) * (∑ v : Fin K, Pgeo θ v)) := by
          rw [Finset.sum_mul_sum, Finset.mul_sum]
          exact Finset.sum_congr rfl (fun u _ => by rw [Finset.mul_sum])
    _ ≤ c * 1 := by
          refine mul_le_mul_of_nonneg_left ?_ hc0
          nlinarith
    _ = c := mul_one c

/-- One row of the pair sum: the geometric tail along `a + 6ℕ`. -/
theorem row_le {θ : ℝ} (h0 : 0 ≤ θ) (h1 : θ < 1) (K a : ℕ) :
    Pgeo θ a * ∑ b ∈ range K, (if a < b ∧ b % 6 = a % 6 then Pgeo θ b else 0)
      ≤ θ ^ 6 / (1 - θ ^ 6) * Pgeo θ a ^ 2 := by
  have hP := Pgeo_nonneg h0 h1.le
  by_cases ha : a = 0
  · subst ha; rw [Pgeo_zero]; simp
  have hsub : (range K).filter (fun b => a < b ∧ b % 6 = a % 6)
      ⊆ (range K).image (fun k => a + 6 * (k + 1)) := by
    intro b hb
    simp only [Finset.mem_filter, Finset.mem_range] at hb
    simp only [Finset.mem_image, Finset.mem_range]
    exact ⟨(b - a) / 6 - 1, by omega, by omega⟩
  have hinner : ∑ b ∈ range K, (if a < b ∧ b % 6 = a % 6 then Pgeo θ b else 0)
      ≤ Pgeo θ a * (θ ^ 6 * ∑ k ∈ range K, (θ ^ 6) ^ k) := by
    rw [← Finset.sum_filter]
    calc ∑ b ∈ (range K).filter (fun b => a < b ∧ b % 6 = a % 6), Pgeo θ b
          ≤ ∑ b ∈ (range K).image (fun k => a + 6 * (k + 1)), Pgeo θ b :=
            Finset.sum_le_sum_of_subset_of_nonneg hsub (fun b _ _ => hP b)
      _ = ∑ k ∈ range K, Pgeo θ (a + 6 * (k + 1)) :=
            Finset.sum_image (fun x _ y _ h => by
              have h' : a + 6 * (x + 1) = a + 6 * (y + 1) := h
              omega)
      _ = Pgeo θ a * (θ ^ 6 * ∑ k ∈ range K, (θ ^ 6) ^ k) := by
            rw [Finset.mul_sum, Finset.mul_sum]
            refine Finset.sum_congr rfl (fun k _ => ?_)
            rw [Pgeo_shift θ ha]; ring
  have hθ6 : 0 ≤ θ ^ 6 := pow_nonneg h0 6
  have hθ61 : θ ^ 6 < 1 := pow_lt_one₀ h0 h1 (by norm_num)
  have hg := geom_le hθ6 hθ61 K
  have hPa := hP a
  calc Pgeo θ a * ∑ b ∈ range K, (if a < b ∧ b % 6 = a % 6 then Pgeo θ b else 0)
        ≤ Pgeo θ a * (Pgeo θ a * (θ ^ 6 * ∑ k ∈ range K, (θ ^ 6) ^ k)) :=
          mul_le_mul_of_nonneg_left hinner hPa
    _ ≤ Pgeo θ a * (Pgeo θ a * (θ ^ 6 * (1 / (1 - θ ^ 6)))) := by
          refine mul_le_mul_of_nonneg_left (mul_le_mul_of_nonneg_left
            (mul_le_mul_of_nonneg_left hg hθ6) hPa) hPa
    _ = θ ^ 6 / (1 - θ ^ 6) * Pgeo θ a ^ 2 := by ring

theorem pairs_le {θ : ℝ} (h0 : 0 ≤ θ) (h1 : θ < 1) (K : ℕ) :
    ∑ a : Fin K, ∑ b : Fin K,
      (if (a : ℕ) ≠ b ∧ (a : ℕ) % 6 = (b : ℕ) % 6 then Pgeo θ a * Pgeo θ b else 0)
      ≤ 2 * (θ ^ 6 / (1 - θ ^ 6)) * ∑ a : Fin K, Pgeo θ a ^ 2 := by
  set r := θ ^ 6 / (1 - θ ^ 6)
  have hconv : (∑ a : Fin K, ∑ b : Fin K,
      (if (a : ℕ) ≠ b ∧ (a : ℕ) % 6 = (b : ℕ) % 6 then Pgeo θ a * Pgeo θ b else 0))
      = ∑ a ∈ range K, ∑ b ∈ range K, (if a ≠ b ∧ a % 6 = b % 6 then Pgeo θ a * Pgeo θ b else 0) := by
    rw [Fin.sum_univ_eq_sum_range (fun a => ∑ b : Fin K,
      (if a ≠ (b : ℕ) ∧ a % 6 = (b : ℕ) % 6 then Pgeo θ a * Pgeo θ b else 0)) K]
    exact Finset.sum_congr rfl (fun a _ => Fin.sum_univ_eq_sum_range
      (fun b => if a ≠ b ∧ a % 6 = b % 6 then Pgeo θ a * Pgeo θ b else 0) K)
  rw [hconv, Fin.sum_univ_eq_sum_range (fun a => Pgeo θ a ^ 2) K]
  have hsplit : ∀ a b : ℕ, (if a ≠ b ∧ a % 6 = b % 6 then Pgeo θ a * Pgeo θ b else 0)
      = Pgeo θ a * (if a < b ∧ b % 6 = a % 6 then Pgeo θ b else 0)
        + Pgeo θ b * (if b < a ∧ a % 6 = b % 6 then Pgeo θ a else 0) := by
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
  have hA : ∑ a ∈ range K, ∑ b ∈ range K, Pgeo θ a * (if a < b ∧ b % 6 = a % 6 then Pgeo θ b else 0)
      ≤ r * ∑ a ∈ range K, Pgeo θ a ^ 2 := by
    rw [Finset.mul_sum]
    refine Finset.sum_le_sum (fun a _ => ?_)
    rw [← Finset.mul_sum]; exact row_le h0 h1 K a
  have hB : ∑ a ∈ range K, ∑ b ∈ range K, Pgeo θ b * (if b < a ∧ a % 6 = b % 6 then Pgeo θ a else 0)
      ≤ r * ∑ a ∈ range K, Pgeo θ a ^ 2 := by
    rw [Finset.sum_comm, Finset.mul_sum]
    refine Finset.sum_le_sum (fun b _ => ?_)
    rw [← Finset.mul_sum]; exact row_le h0 h1 K b
  linarith

/-- The QH energy is at most `3^n` for sub-probability weights. -/
theorem QH_le (P : ℕ → ℝ) (hP : ∀ a, 0 ≤ P a) (K n : ℕ) (hsum : ∑ a : Fin K, P a ≤ 1) (h : ℤ) :
    QH P K n h ≤ 3 ^ n := by
  have hm0 : 0 ≤ ∑ a : Fin K, P a := Finset.sum_nonneg (fun a _ => hP a)
  have hmass : (∑ τ : Fin n → Fin K, wt P τ) ≤ 1 := by
    rw [mass P K n]; exact pow_le_one₀ hm0 hsum
  have hmass0 : 0 ≤ ∑ τ : Fin n → Fin K, wt P τ := Finset.sum_nonneg (fun τ _ => wt_nonneg P hP τ)
  unfold QH
  have hle : ∑ w : Fin n → Fin K, ∑ w' : Fin n → Fin K, wt P w * wt P w' * col w w' h
      ≤ (∑ τ : Fin n → Fin K, wt P τ) * (∑ τ : Fin n → Fin K, wt P τ) := by
    rw [Finset.sum_mul_sum]
    refine Finset.sum_le_sum (fun w _ => Finset.sum_le_sum (fun w' _ => ?_))
    have hc : col w w' h ≤ 1 := by unfold col; split_ifs <;> norm_num
    have := mul_nonneg (wt_nonneg P hP w) (wt_nonneg P hP w')
    nlinarith
  have h3 : (0 : ℝ) < 3 ^ n := by positivity
  calc (3 : ℝ) ^ n * _ ≤ 3 ^ n * ((∑ τ : Fin n → Fin K, wt P τ) * (∑ τ : Fin n → Fin K, wt P τ)) :=
        mul_le_mul_of_nonneg_left hle h3.le
    _ ≤ 3 ^ n * 1 := by
        refine mul_le_mul_of_nonneg_left ?_ h3.le; nlinarith
    _ = 3 ^ n := mul_one _

theorem S_le (P : ℕ → ℝ) (hP : ∀ a, 0 ≤ P a) (K n : ℕ) (hsum : ∑ a : Fin K, P a ≤ 1) :
    S P K n ≤ 3 ^ n * 3 ^ n := by
  unfold S SH
  calc ∑ x ∈ range (3 ^ n), (if (x : ℤ) % 3 = 2 then QH P K n x else 0)
        ≤ ∑ x ∈ range (3 ^ n), ((3 : ℝ) ^ n) := by
          refine Finset.sum_le_sum (fun x _ => ?_)
          split_ifs
          · exact QH_le P hP K n hsum x
          · positivity
    _ = 3 ^ n * 3 ^ n := by
          rw [Finset.sum_const, Finset.card_range, nsmul_eq_mul]; push_cast; ring

theorem avgQ_one_le (P : ℕ → ℝ) (hP : ∀ a, 0 ≤ P a) (K : ℕ) (hsum : ∑ a : Fin K, P a ≤ 1) :
    BetThmAg.avgQ P K 1 ≤ 9 := by
  rw [BetThmAg.avgQ_eq P K 1 le_rfl]
  have := S_le P hP K 1 hsum
  norm_num at this ⊢; linarith

theorem avgQ_two_le (P : ℕ → ℝ) (hP : ∀ a, 0 ≤ P a) (K : ℕ) (hsum : ∑ a : Fin K, P a ≤ 1) :
    BetThmAg.avgQ P K 2 ≤ 27 := by
  rw [BetThmAg.avgQ_eq P K 2 (by norm_num)]
  have := S_le P hP K 2 hsum
  norm_num at this ⊢; linarith

/-- **Theorem A at θ = 3/5, unconditional finite form**: for every truncation `K` of the geometric
  letter law and every `n ≥ 1`, the average of `Q_n(g)` over `g ≡ 2 (mod 3)` mod `3^n` is `≤ 310`. -/
theorem thmA_three_fifths (K n : ℕ) (hn : 1 ≤ n) : BetThmAg.avgQ (Pgeo (3 / 5)) K n ≤ 310 := by
  have h0 : (0 : ℝ) ≤ 3 / 5 := by norm_num
  have h1 : (3 / 5 : ℝ) < 1 := by norm_num
  have hP := Pgeo_nonneg h0 h1.le
  have hsum := mass_le h0 h1 K
  have hS2 := S2_le h0 h1 K
  have hS20 : 0 ≤ ∑ a : Fin K, Pgeo (3 / 5) a ^ 2 := Finset.sum_nonneg (fun a _ => sq_nonneg _)
  have hw := le_trans (w3_le_pairs h0 h1 K) (pairs_le h0 h1 K)
  have hr : ((3 / 5 : ℝ) ^ 6 / (1 - (3 / 5) ^ 6)) = 729 / 14896 := by norm_num
  rw [hr] at hw
  have hS2' : ∑ a : Fin K, Pgeo (3 / 5) a ^ 2 ≤ 1 / 4 := by
    have : (1 - (3 / 5 : ℝ)) / (1 + 3 / 5) = 1 / 4 := by norm_num
    linarith
  set ρ := 3 * (∑ a : Fin K, Pgeo (3 / 5) a ^ 2) + 9 * w3 (Pgeo (3 / 5)) K with hρdef
  have hρ : ρ ≤ 1 / 4 * (3 + 18 * (729 / 14896)) := by
    rw [hρdef]; nlinarith
  have hρ1 : ρ < 1 := by
    have : (1 / 4 : ℝ) * (3 + 18 * (729 / 14896)) < 1 := by norm_num
    linarith
  have hmain := BetThmAg.thmA_g (Pgeo (3 / 5)) hP K hsum hρ1 n hn
  have hx1 := avgQ_one_le (Pgeo (3 / 5)) hP K hsum
  have hx2 := avgQ_two_le (Pgeo (3 / 5)) hP K hsum
  have h9 : 9 / (1 - 3 * (∑ a : Fin K, Pgeo (3 / 5) a ^ 2) - 9 * w3 (Pgeo (3 / 5)) K) ≤ 310 := by
    have hpos : 0 < 1 - 3 * (∑ a : Fin K, Pgeo (3 / 5) a ^ 2) - 9 * w3 (Pgeo (3 / 5)) K := by
      linarith
    rw [div_le_iff₀ hpos]
    have : (1 / 4 : ℝ) * (3 + 18 * (729 / 14896)) ≤ 1 - 9 / 310 := by norm_num
    linarith
  calc BetThmAg.avgQ (Pgeo (3 / 5)) K n ≤ _ := hmain
    _ ≤ 310 := max_le (max_le (by linarith) (by linarith)) h9

end BetA10
