import BetArAvg
import BetA10

/-!
# Coarse Theorem A_r certificate, part 1 (R6): letter truncation

* `wch_trunc` (any weights `0 ≤ P' ≤ P`) : `w_ch(P) ≤ w_ch(P') + 2(m^{c+1} − m'^{c+1}) m^{c+1}`, with `m = Σ P`,
  `m' = Σ P'` over the letters `< K`.
* `tail_sum` : for the geometric law, `Σ_{a < K, a > A} P_a = θ^A − θ^{K−1}` (or 0), hence `≤ θ^A`.
* `wch_geo_trunc` : with `P' = P·[a ≤ A]` and `c = 3`, `w_ch(P) ≤ w_ch(P') + 8θ^A`.
-/

open Finset BetT1 BetAvg BetArBlock BetArAvg

namespace BetArTrunc

theorem four_sum {K c : ℕ} (F G : Fin K → (Fin c → Fin K) → ℝ) :
    ∑ a : Fin K, ∑ b : Fin K, ∑ v : Fin c → Fin K, ∑ v' : Fin c → Fin K, F a v * G b v'
      = (∑ a : Fin K, ∑ v : Fin c → Fin K, F a v) * (∑ b : Fin K, ∑ v' : Fin c → Fin K, G b v') := by
  rw [Finset.sum_mul]
  refine sum_congr rfl (fun a _ => ?_)
  rw [Finset.sum_mul]
  simp_rw [Finset.mul_sum]
  rw [Finset.sum_comm]

theorem block_mass (P : ℕ → ℝ) (K c : ℕ) :
    ∑ a : Fin K, ∑ v : Fin c → Fin K, P a * wt P v = (∑ a : Fin K, P a) ^ (c + 1) := by
  simp only [← Finset.mul_sum, BetThmA.mass P K c, ← Finset.sum_mul]
  ring

theorem wch_trunc (P P' : ℕ → ℝ) (hP' : ∀ a, 0 ≤ P' a) (hle : ∀ a, P' a ≤ P a) (K c : ℕ) (h₀ : ℤ) :
    wch P K c h₀ ≤ wch P' K c h₀ +
      2 * ((∑ a : Fin K, P a) ^ (c + 1) - (∑ a : Fin K, P' a) ^ (c + 1)) * (∑ a : Fin K, P a) ^ (c + 1) := by
  have hP : ∀ a, 0 ≤ P a := fun a => (hP' a).trans (hle a)
  set X : Fin K → (Fin c → Fin K) → ℝ := fun a v => P a * wt P v
  set X' : Fin K → (Fin c → Fin K) → ℝ := fun a v => P' a * wt P' v
  have hX0 : ∀ a v, 0 ≤ X' a v := fun a v => mul_nonneg (hP' _) (BetThmA.wt_nonneg P' hP' v)
  have hXX : ∀ a v, X' a v ≤ X a v := fun a v => mul_le_mul (hle _)
    (Finset.prod_le_prod₀ (fun i _ => hP' _) (fun i _ => hle _)) (BetThmA.wt_nonneg P' hP' v) (hP _)
  have hpt : ∀ a b v v', (if a ≠ b ∧ charged a b v v' h₀ then X a v * X b v' else 0)
      ≤ (if a ≠ b ∧ charged a b v v' h₀ then X' a v * X' b v' else 0)
        + ((X a v - X' a v) * X b v' + X a v * (X b v' - X' b v')) := by
    intro a b v v'
    have h1 := hXX a v; have h2 := hXX b v'; have h3 := hX0 a v; have h4 := hX0 b v'
    split_ifs <;> nlinarith
  have hsum : ∑ a : Fin K, ∑ b : Fin K, ∑ v : Fin c → Fin K, ∑ v' : Fin c → Fin K,
      ((X a v - X' a v) * X b v' + X a v * (X b v' - X' b v'))
      = 2 * ((∑ a : Fin K, P a) ^ (c + 1) - (∑ a : Fin K, P' a) ^ (c + 1)) * (∑ a : Fin K, P a) ^ (c + 1) := by
    simp only [Finset.sum_add_distrib]
    rw [four_sum (fun a v => X a v - X' a v) X, four_sum X (fun b v' => X b v' - X' b v')]
    simp only [Finset.sum_sub_distrib, X, X', block_mass]
    ring
  unfold wch
  rw [← hsum, ← Finset.sum_add_distrib]
  refine Finset.sum_le_sum (fun a _ => ?_)
  rw [← Finset.sum_add_distrib]
  refine Finset.sum_le_sum (fun b _ => ?_)
  rw [← Finset.sum_add_distrib]
  refine Finset.sum_le_sum (fun v _ => ?_)
  rw [← Finset.sum_add_distrib]
  exact Finset.sum_le_sum (fun v' _ => hpt a b v v')

open BetA10

theorem tail_sum (θ : ℝ) (A : ℕ) : ∀ K : ℕ,
    ∑ a ∈ range K, (if A < a then Pgeo θ a else 0) = θ ^ A - θ ^ (max A (K - 1)) := by
  intro K
  induction K with
  | zero => simp
  | succ K ih =>
    rw [sum_range_succ, ih, Nat.add_sub_cancel]
    by_cases h : A < K
    · rw [if_pos h, max_eq_right h.le, max_eq_right (by omega : A ≤ K - 1)]
      obtain ⟨j, rfl⟩ : ∃ j, K = j + 1 := ⟨K - 1, by omega⟩
      rw [Pgeo_succ, Nat.add_sub_cancel, pow_succ]; ring
    · rw [if_neg h, max_eq_left (by omega : K ≤ A), max_eq_left (by omega : K - 1 ≤ A)]; ring

theorem tail_le {θ : ℝ} (h0 : 0 ≤ θ) (A K : ℕ) :
    ∑ a ∈ range K, (if A < a then Pgeo θ a else 0) ≤ θ ^ A := by
  rw [tail_sum]; linarith [pow_nonneg h0 (max A (K - 1))]

/-- **Truncated geometric weights, c = 3**: `w_ch(P) ≤ w_ch(P·[a ≤ A]) + 8θ^A`. -/
theorem wch_geo_trunc {θ : ℝ} (h0 : 0 ≤ θ) (h1 : θ < 1) (A K : ℕ) (h₀ : ℤ) :
    wch (Pgeo θ) K 3 h₀ ≤ wch (fun a => if a ≤ A then Pgeo θ a else 0) K 3 h₀ + 8 * θ ^ A := by
  have hP := Pgeo_nonneg h0 h1.le
  have hP' : ∀ a, 0 ≤ (fun a => if a ≤ A then Pgeo θ a else 0) a := fun a => by
    simp only; split_ifs <;> simp [hP a]
  have hle : ∀ a, (fun a => if a ≤ A then Pgeo θ a else 0) a ≤ Pgeo θ a := fun a => by
    simp only; split_ifs <;> simp [hP a]
  have ht := wch_trunc (Pgeo θ) _ hP' hle K 3 h₀
  set m := ∑ a : Fin K, Pgeo θ a
  set m' := ∑ a : Fin K, (fun a => if a ≤ A then Pgeo θ a else 0) (a : ℕ)
  have hm1 : m ≤ 1 := mass_le h0 h1 K
  have hm'0 : 0 ≤ m' := Finset.sum_nonneg (fun a _ => hP' _)
  have hdiff : m - m' ≤ θ ^ A := by
    have e : m - m' = ∑ a ∈ range K, (if A < a then Pgeo θ a else 0) := by
      simp only [m, m']
      rw [← Finset.sum_sub_distrib, Fin.sum_univ_eq_sum_range (fun a => Pgeo θ a - (if a ≤ A then Pgeo θ a else 0)) K]
      refine sum_congr rfl (fun a _ => ?_)
      split_ifs <;> first | omega | ring
    rw [e]; exact tail_le h0 A K
  have hm'm : m' ≤ m := Finset.sum_le_sum (fun a _ => hle (a : ℕ))
  have hm0 : 0 ≤ m := hm'0.trans hm'm
  have hm1' : m' ≤ 1 := hm'm.trans hm1
  have hS : m ^ 3 + m ^ 2 * m' + m * m' ^ 2 + m' ^ 3 ≤ 4 := by
    have e1 : m ^ 3 ≤ 1 := pow_le_one₀ hm0 hm1
    have e2 : m ^ 2 * m' ≤ 1 := mul_le_one₀ (pow_le_one₀ hm0 hm1) hm'0 hm1'
    have e3 : m * m' ^ 2 ≤ 1 := mul_le_one₀ hm1 (pow_nonneg hm'0 2) (pow_le_one₀ hm'0 hm1')
    have e4 : m' ^ 3 ≤ 1 := pow_le_one₀ hm'0 hm1'
    linarith
  have hd : 0 ≤ m - m' := sub_nonneg.mpr hm'm
  have h4 : m ^ 4 - m' ^ 4 ≤ 4 * θ ^ A := by
    have e : m ^ 4 - m' ^ 4 = (m - m') * (m ^ 3 + m ^ 2 * m' + m * m' ^ 2 + m' ^ 3) := by ring
    rw [e]
    calc (m - m') * (m ^ 3 + m ^ 2 * m' + m * m' ^ 2 + m' ^ 3) ≤ (m - m') * 4 :=
          mul_le_mul_of_nonneg_left hS hd
      _ ≤ 4 * θ ^ A := by linarith
  have hm4 : m ^ 4 ≤ 1 := pow_le_one₀ hm0 hm1
  have hd4 : 0 ≤ m ^ 4 - m' ^ 4 := by
    have := pow_le_pow_left₀ hm'0 hm'm 4; linarith
  have key : 2 * (m ^ (3 + 1) - m' ^ (3 + 1)) * m ^ (3 + 1) ≤ 8 * θ ^ A := by
    norm_num
    have := mul_le_mul_of_nonneg_left hm4 hd4
    nlinarith
  linarith

end BetArTrunc
