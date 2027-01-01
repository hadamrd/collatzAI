import BetRenewTab
import BetRenewIneq
import BetRenew
import BetOverlapFam

/-!
# E1 renewal port, step R6: `Q_n(E1) → ∞` on `(1/2, 11/20]`

Assembly of R1–R5 (plan `paper/e1_renewal_lean_plan.md`):
* `appr_relQ` : the approximations `z.appr N` of the root of `x² + x + 3` satisfy it in `ZMod (3^N)`
  (found and proved by the R3 review; `BetOverlap.appr_relE` is the cubic `g³ + 2g − 3`).
* `step_fin` : the renewal inequality at finite letters for the table `BetRenewTab.blocks` (`renewal_Qgm`).
* `step_inf` : the same for the infinite geometric law (`K → ∞`), then along `Qf n = Q_n(z.appr n)`.
* `sum_gt_one` : the kernel-checked rational certificates give `Σ_b w_b(θ) > 1` on each cell.
* **`E1_exceptional_renew`** : `Q_n(z) → ∞` for every `θ ∈ (1/2, 11/20]` (`BetRenew.renewal_tendsto`).
  This supersedes `BetOverlapFam.E1_exceptional_fam` (range `(1/2, 511/1000]`).
-/

open Finset Filter Topology BetDefs BetWords BetA10 BetRenewSerg BetRenewE1 BetRenewIneq BetRenewTab
  BetOverlap

namespace BetRenewE1Inf

theorem appr_relQ (z : ℤ_[3]) (hz : z ^ 2 + z + 3 = 0) (N : ℕ) :
    (((z.appr N : ℕ) : ZMod (3 ^ N))) ^ 2 + ((z.appr N : ℕ) : ZMod (3 ^ N)) + 3 = 0 := by
  set a : ℤ_[3] := ((z.appr N : ℕ) : ℤ_[3]) with ha
  have hq : a ^ 2 + a + 3 = (a - z) * (a + z + 1) := by linear_combination hz
  have hk : ‖(((z.appr N : ℤ) ^ 2 + (z.appr N : ℤ) + 3 : ℤ) : ℤ_[3])‖ ≤ (3 : ℝ) ^ (-(N : ℤ)) := by
    push_cast
    rw [← ha, hq, norm_mul]
    calc ‖a - z‖ * ‖a + z + 1‖ ≤ (3 : ℝ) ^ (-(N : ℤ)) * 1 :=
          mul_le_mul (appr_close z N) (PadicInt.norm_le_one _) (norm_nonneg _) (zpow_nonneg (by norm_num) _)
      _ = _ := mul_one _
  have hdvd := (PadicInt.norm_int_le_pow_iff_dvd (p := 3)).mp hk
  have hd' : 3 ^ N ∣ z.appr N ^ 2 + z.appr N + 3 := by exact_mod_cast hdvd
  have hz0 := (ZMod.natCast_eq_zero_iff _ (3 ^ N)).mpr hd'
  push_cast at hz0
  exact hz0

/-- The block set. -/
def B : Finset (List ℕ × List ℕ) := blocks.toFinset

/-- Block weight `3^ℓ P(U) P(V)`. -/
noncomputable def wb (P : ℕ → ℝ) (b : List ℕ × List ℕ) : ℝ :=
  3 ^ b.1.length * (∏ j ∈ range b.1.length, P (wd b.1 j)) * (∏ j ∈ range b.1.length, P (wd b.2 j))

theorem mem_B {b : List ℕ × List ℕ} (hb : b ∈ B) : b ∈ blocks := List.mem_toFinset.mp hb

theorem wd_lt (u : List ℕ) (K : ℕ) (h : ∀ a ∈ u, a < K) {j : ℕ} (hj : j < u.length) : wd u j < K := by
  unfold wd
  rw [List.getD_eq_getElem _ _ hj]
  exact h _ (List.getElem_mem hj)

/-- **Renewal step, finite letters.** -/
theorem step_fin {g : ℕ} (hg : Nat.Coprime 3 g) (n : ℕ) (hn : 7 ≤ n)
    (hrel : ((g : ℕ) : ZMod (3 ^ n)) ^ 2 + ((g : ℕ) : ZMod (3 ^ n)) + 3 = 0)
    (K : ℕ) (hK : 41 ≤ K) (P : ℕ → ℝ) (hP : ∀ a, 0 ≤ P a) :
    ∑ b ∈ B, wb P b * Qgm g K P (n - b.1.length) ≤ Qgm g K P n := by
  have hok := fun b (hb : b ∈ B) => blocks_ok b (mem_B hb)
  have h := renewal_Qgm hg K P hP n B (fun b => b.1.length) (fun b => wd b.1) (fun b => wd b.2)
    (fun b hb => by have := hok b hb; omega)
    (fun b hb j hj => wd_lt _ K (fun a ha => lt_of_lt_of_le ((hok b hb).2.2.2.2.2.1 a ha) hK) hj)
    (fun b hb j hj => wd_lt _ K (fun a ha => lt_of_lt_of_le ((hok b hb).2.2.2.2.2.2 a ha) hK)
      (by rw [← (hok b hb).1]; exact hj))
    (fun b hb => by
      show ∑ j ∈ range b.1.length, wd b.1 j = ∑ j ∈ range b.1.length, wd b.2 j
      rw [sum_wd, (hok b hb).1, sum_wd, (hok b hb).2.1])
    (fun b hb => pre_eq_of_wE hg hrel b.1 b.2 (hok b hb).1 (hok b hb).2.1 (hok b hb).2.2.1)
    (fun b hb c hc hbc hle => by
      obtain ⟨j, hj, hne⟩ := blocks_pf b (mem_B hb) c (mem_B hc) hbc hle
      exact ⟨j, hj, hne⟩)
  refine le_trans (le_of_eq ?_) h
  refine sum_congr rfl (fun b _ => ?_)
  unfold wb
  ring

/-- **Renewal step for the infinite geometric law.** -/
theorem step_inf {g : ℕ} (hg : Nat.Coprime 3 g) (n : ℕ) (hn : 7 ≤ n)
    (hrel : ((g : ℕ) : ZMod (3 ^ n)) ^ 2 + ((g : ℕ) : ZMod (3 ^ n)) + 3 = 0)
    {θ : ℝ} (h0 : 0 ≤ θ) (h1 : θ < 1) :
    ∑ b ∈ B, wb (Pgeo θ) b * BetKinf.QgInf g (Pgeo θ) (n - b.1.length) ≤ BetKinf.QgInf g (Pgeo θ) n := by
  have hP := BetA10.Pgeo_nonneg h0 h1.le
  have hm := BetAE.mass_range_le h0 h1
  have hl := tendsto_finsetSum B (fun b _ =>
    (BetKinf.tendsto_Qgm hg (Pgeo θ) hP hm (n - b.1.length)).const_mul (wb (Pgeo θ) b))
  have hr := BetKinf.tendsto_Qgm hg (Pgeo θ) hP hm n
  refine le_of_tendsto_of_tendsto hl hr ?_
  rw [Filter.EventuallyLE, Filter.eventually_atTop]
  exact ⟨41, fun K hK => step_fin hg n hn hrel K hK (Pgeo θ) hP⟩

theorem wb_nonneg {P : ℕ → ℝ} (hP : ∀ a, 0 ≤ P a) (b : List ℕ × List ℕ) : 0 ≤ wb P b := by
  unfold wb
  exact mul_nonneg (mul_nonneg (by positivity) (prod_nonneg (fun _ _ => hP _))) (prod_nonneg (fun _ _ => hP _))

theorem prod_wd (f : ℕ → ℝ) (u : List ℕ) : ∏ j ∈ range u.length, f (wd u j) = (u.map f).prod := by
  induction u with
  | nil => simp
  | cons a u ih =>
    rw [List.length_cons, prod_range_succ', List.map_cons, List.prod_cons]
    simp only [wd, List.getD_cons_succ, List.getD_cons_zero] at ih ⊢
    rw [ih, mul_comm]

theorem lbq_cast (t₀ t₁ : ℚ) (a : ℕ) :
    ((lbq t₀ t₁ a : ℚ) : ℝ) = BetOverlapFam.lbI (t₀ : ℝ) (t₁ : ℝ) a := by
  unfold lbq BetOverlapFam.lbI
  split_ifs <;> push_cast <;> rfl

theorem wq_cast (t₀ t₁ : ℚ) (b : List ℕ × List ℕ) (hl : b.1.length = b.2.length) :
    ((wq t₀ t₁ b : ℚ) : ℝ) = wb (BetOverlapFam.lbI (t₀ : ℝ) (t₁ : ℝ)) b := by
  unfold wq wb
  push_cast
  rw [List.map_map, List.map_map]
  have e : ((Rat.cast : ℚ → ℝ) ∘ lbq t₀ t₁) = BetOverlapFam.lbI (t₀ : ℝ) (t₁ : ℝ) :=
    funext (fun a => lbq_cast t₀ t₁ a)
  rw [e, ← prod_wd, ← prod_wd, ← hl]

theorem sum_gt_one (t₀ t₁ : ℚ) (h0 : 0 ≤ t₀) (h1 : t₁ ≤ 1) (hc : 1 < (blocks.map (wq t₀ t₁)).sum)
    {θ : ℝ} (ha : (t₀ : ℝ) ≤ θ) (hb : θ ≤ (t₁ : ℝ)) : 1 < ∑ b ∈ B, wb (Pgeo θ) b := by
  have h0' : (0 : ℝ) ≤ t₀ := by exact_mod_cast h0
  have h1' : (t₁ : ℝ) ≤ 1 := by exact_mod_cast h1
  have hcR : (1 : ℝ) < (((blocks.map (wq t₀ t₁)).sum : ℚ) : ℝ) := by exact_mod_cast hc
  rw [Rat.cast_list_sum, List.map_map, ← List.sum_toFinset _ blocks_nodup] at hcR
  refine lt_of_lt_of_le hcR (sum_le_sum (fun b hbB => ?_))
  have hl := (blocks_ok b (mem_B hbB)).1
  simp only [Function.comp]
  rw [wq_cast t₀ t₁ b hl]
  unfold wb
  have hlb := BetOverlapFam.lbI_nonneg h0' h1'
  have hle := fun a => BetOverlapFam.lbI_le h0' h1' ha hb a
  refine mul_le_mul (mul_le_mul_of_nonneg_left ?_ (by positivity)) ?_ (prod_nonneg (fun _ _ => hlb _))
    (mul_nonneg (by positivity) (prod_nonneg (fun _ _ => (BetA10.Pgeo_nonneg (h0'.trans ha)
      (hb.trans h1')) _)))
  · exact prod_le_prod₀ (fun _ _ => hlb _) (fun _ _ => hle _)
  · exact prod_le_prod₀ (fun _ _ => hlb _) (fun _ _ => hle _)

theorem weights_gt_one {θ : ℝ} (h0 : 1 / 2 < θ) (h1 : θ ≤ 11 / 20) : 1 < ∑ b ∈ B, wb (Pgeo θ) b := by
  have c : ∀ (t₀ t₁ : ℚ), 0 ≤ t₀ → t₁ ≤ 1 → 1 < (blocks.map (wq t₀ t₁)).sum →
      (t₀ : ℝ) ≤ θ → θ ≤ (t₁ : ℝ) → 1 < ∑ b ∈ B, wb (Pgeo θ) b :=
    fun t₀ t₁ a b c d e => sum_gt_one t₀ t₁ a b c d e
  rcases le_or_gt θ (51 / 100) with h | h
  · exact c _ _ (by norm_num) (by norm_num) cert0 (by push_cast; linarith) (by push_cast; linarith)
  rcases le_or_gt θ (13 / 25) with h' | h'
  · exact c _ _ (by norm_num) (by norm_num) cert1 (by push_cast; linarith) (by push_cast; linarith)
  rcases le_or_gt θ (53 / 100) with h'' | h''
  · exact c _ _ (by norm_num) (by norm_num) cert2 (by push_cast; linarith) (by push_cast; linarith)
  rcases le_or_gt θ (27 / 50) with h3 | h3
  · exact c _ _ (by norm_num) (by norm_num) cert3 (by push_cast; linarith) (by push_cast; linarith)
  rcases le_or_gt θ (109 / 200) with h4 | h4
  · exact c _ _ (by norm_num) (by norm_num) cert4 (by push_cast; linarith) (by push_cast; linarith)
  rcases le_or_gt θ (219 / 400) with h5 | h5
  · exact c _ _ (by norm_num) (by norm_num) cert5 (by push_cast; linarith) (by push_cast; linarith)
  rcases le_or_gt θ (439 / 800) with h6 | h6
  · exact c _ _ (by norm_num) (by norm_num) cert6 (by push_cast; linarith) (by push_cast; linarith)
  · exact c _ _ (by norm_num) (by norm_num) cert7 (by push_cast; linarith) (by push_cast; linarith)

/-- **E1 is exceptional on `(1/2, 11/20]`.** The root `z ∈ ℤ₃` of `x² + x + 3` with `z ≡ 2 (mod 3)` has
  `Q_n(z) → ∞` for every `θ ∈ (1/2, 11/20]`. -/
theorem E1_exceptional_renew : ∃ z : ℤ_[3], z ^ 2 + z + 3 = 0 ∧ ‖z - 2‖ < 1 ∧
    ∀ θ : ℝ, 1 / 2 < θ → θ ≤ 11 / 20 →
      Tendsto (fun n => BetKinf.QgInf (z.appr n) (Pgeo θ) n) atTop atTop := by
  obtain ⟨z, hz, hz2⟩ := exists_E1
  refine ⟨z, hz, hz2, fun θ h0 h1 => ?_⟩
  have ht0 : (0 : ℝ) ≤ θ := by linarith
  have ht1 : θ < 1 := by linarith
  set Qf : ℕ → ℝ := fun n => BetKinf.QgInf (z.appr n) (Pgeo θ) n with hQf
  have hcompat : ∀ n m, n ≤ m → BetKinf.QgInf (z.appr m) (Pgeo θ) n = Qf n := by
    intro n m h
    rw [hQf, ← BetAE.QgInf_mod, appr_mod z h]
  have hmono : Monotone Qf := by
    refine monotone_nat_of_le_succ (fun n => ?_)
    have := BetAE.QgInf_step (BetKinf.coprime_of_mod (appr_class z hz2 (n + 1) (by omega))) ht0 ht1 n
    rw [hcompat n (n + 1) (by omega)] at this
    exact this
  have hpos : ∀ n, 0 < Qf n := fun n => by
    have h0' : Qf 0 = 1 := by simp only [hQf]; exact QgInf_zero _ _
    linarith [hmono (Nat.zero_le n)]
  have hrec : ∀ n, 7 ≤ n → ∑ b ∈ B, wb (Pgeo θ) b * Qf (n - b.1.length) ≤ Qf n := by
    intro n hn
    have hcop := BetKinf.coprime_of_mod (appr_class z hz2 n (by omega))
    have := step_inf hcop n hn (appr_relQ z hz n) ht0 ht1
    rw [sum_congr rfl (fun b _ => by rw [hcompat (n - b.1.length) n (by omega)])] at this
    exact this
  exact BetRenew.renewal_tendsto B (wb (Pgeo θ)) (fun b => b.1.length) 7
    (fun b _ => wb_nonneg (BetA10.Pgeo_nonneg ht0 ht1.le) b)
    (fun b hb => ⟨(blocks_ok b (mem_B hb)).2.2.2.1, (blocks_ok b (mem_B hb)).2.2.2.2.1⟩)
    (weights_gt_one h0 h1) Qf hpos hrec

end BetRenewE1Inf
