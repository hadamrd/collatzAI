import BetRenewQuad
import BetRenewTab
import BetRenewIneq
import BetOverlapFam
import Mathlib.Data.List.GetD

/-!
# Renewal port to the norm-3 family: generic assembly for a root of `x² + b x + 3`

`BetRenewE1Inf` assembles the renewal chain for the fixed E1 table. Here the table `bl` and the relation
parameter `b` are arguments; the table enters only through two Boolean facts that a generated kernel file proves
by `decide +kernel`:
* `bl.all (okB b m K0) = true` (equal lengths in `[1, m]`, equal totals, exact merge `wQ b`, letters `< K0`);
* `BetRenewTab.pwB bl = true` (pairwise: distinct blocks differ below the shorter length; gives prefix-freeness
  and `Nodup`).

* `appr_relQ` : the approximations `z.appr N` of a root of `x² + b x + 3` satisfy it in `ZMod (3^N)`.
* `step_fin`, `step_inf` : the renewal inequality for the table (finite letters, then the geometric law).
* `sum_gt_one` : a rational certificate on a cell `[t₀, t₁]` gives `Σ_b w_b(θ) > 1` there.
* **`tendsto_of_table`** : if `z ≡ 2 (mod 3)` is a root of `x² + b x + 3` in `ℤ₃` and `Σ_b w_b(θ) > 1`, then
  `Q_n(z) → ∞` (local copy of `BetRenew.renewal_tendsto`).
-/

open Finset Filter Topology BetDefs BetWords BetA10 BetRenewSerg BetRenewE1 BetRenewIneq BetRenewQuad BetOverlap
open BetRenewTab (pwB relB wq lbq)

namespace BetRenewQuadInf

/-! ### Local copies (so that this chain does not import `BetRenew`, which imports all of Mathlib)

`renewal_tendsto` is `BetRenew.renewal_tendsto` verbatim; `wb`, `wd_lt`, `wb_nonneg`, `prod_wd`, `lbq_cast`, `wq_cast`
are the generic helpers of `BetRenewE1Inf` verbatim. -/

/-- Window minimum of `q` over `[n, n + m)`. -/
noncomputable def wmin (q : ℕ → ℝ) (m : ℕ) (hm : 0 < m) (n : ℕ) : ℝ :=
  (range m).inf' (nonempty_range_iff.mpr hm.ne') (fun i => q (n + i))

theorem wmin_le (q : ℕ → ℝ) {m : ℕ} (hm : 0 < m) (n : ℕ) {i : ℕ} (hi : i < m) :
    wmin q m hm n ≤ q (n + i) :=
  inf'_le _ (mem_range.mpr hi)

theorem le_wmin (q : ℕ → ℝ) {m : ℕ} (hm : 0 < m) (n : ℕ) {c : ℝ} (h : ∀ i < m, c ≤ q (n + i)) :
    c ≤ wmin q m hm n :=
  (le_inf'_iff _ _).mpr (fun i hi => h i (mem_range.mp hi))

theorem wmin_pos (q : ℕ → ℝ) {m : ℕ} (hm : 0 < m) (hpos : ∀ n, 0 < q n) (n : ℕ) :
    0 < wmin q m hm n := by
  obtain ⟨i, _, hi⟩ := exists_mem_eq_inf' (nonempty_range_iff.mpr hm.ne') (fun i => q (n + i))
  unfold wmin; rw [hi]; exact hpos _

/-- **Renewal growth.** -/
theorem renewal_tendsto {ι : Type*} (B : Finset ι) (w : ι → ℝ) (len : ι → ℕ) (m : ℕ)
    (hw : ∀ b ∈ B, 0 ≤ w b) (hlen : ∀ b ∈ B, 1 ≤ len b ∧ len b ≤ m) (hs : 1 < ∑ b ∈ B, w b)
    (q : ℕ → ℝ) (hpos : ∀ n, 0 < q n)
    (hrec : ∀ n, m ≤ n → ∑ b ∈ B, w b * q (n - len b) ≤ q n) :
    Tendsto q atTop atTop := by
  have hBne : B.Nonempty := by
    by_contra h
    rw [not_nonempty_iff_eq_empty] at h
    rw [h, sum_empty] at hs; linarith
  obtain ⟨b₀, hb₀⟩ := hBne
  have hm : 0 < m := lt_of_lt_of_le (hlen b₀ hb₀).1 (hlen b₀ hb₀).2
  set s := ∑ b ∈ B, w b with hsdef
  set μ := wmin q m hm with hμ
  -- every late term dominates `s` times the window minimum `m` steps back
  have hstep : ∀ j, m ≤ j → s * μ (j - m) ≤ q j := by
    intro j hj
    refine le_trans ?_ (hrec j hj)
    rw [hsdef, sum_mul]
    refine sum_le_sum (fun b hb => mul_le_mul_of_nonneg_left ?_ (hw b hb))
    have h1 := (hlen b hb).1
    have h2 := (hlen b hb).2
    have hi : m - len b < m := by omega
    have e : j - m + (m - len b) = j - len b := by omega
    have := wmin_le q hm (j - m) hi
    rw [e] at this
    exact this
  have hμpos : ∀ n, 0 < μ n := wmin_pos q hm hpos
  have hmono : Monotone μ := by
    refine monotone_nat_of_le_succ (fun n => ?_)
    refine le_wmin q hm (n + 1) (fun i hi => ?_)
    by_cases h : i + 1 < m
    · have := wmin_le q hm n h
      rw [show n + (i + 1) = n + 1 + i by ring] at this
      exact this
    · have hi' : i + 1 = m := by omega
      have hj := hstep (n + m) (by omega)
      rw [show n + m - m = n by omega] at hj
      rw [show n + 1 + i = n + m by omega]
      have := hμpos n
      nlinarith
  have hgrow : ∀ n, s * μ n ≤ μ (n + m) := by
    intro n
    refine le_wmin q hm (n + m) (fun i _ => ?_)
    have hj := hstep (n + m + i) (by omega)
    rw [show n + m + i - m = n + i by omega] at hj
    have hmon := hmono (show n ≤ n + i by omega)
    have hs0 : 0 ≤ s := by linarith
    exact le_trans (mul_le_mul_of_nonneg_left hmon hs0) hj
  have hpow : ∀ k, s ^ k * μ 0 ≤ μ (k * m) := by
    intro k
    induction k with
    | zero => simp
    | succ k ih =>
      have hs0 : 0 ≤ s := by linarith
      calc s ^ (k + 1) * μ 0 = s * (s ^ k * μ 0) := by ring
        _ ≤ s * μ (k * m) := mul_le_mul_of_nonneg_left ih hs0
        _ ≤ μ (k * m + m) := hgrow _
        _ = μ ((k + 1) * m) := by congr 1; ring
  have hμt : Tendsto μ atTop atTop := by
    refine tendsto_atTop_atTop_of_monotone hmono (fun b => ?_)
    have ht := (tendsto_pow_atTop_atTop_of_one_lt hs).atTop_mul_const (hμpos 0)
    obtain ⟨k, hk⟩ := (tendsto_atTop.mp ht b).exists
    exact ⟨k * m, le_trans hk (hpow k)⟩
  refine tendsto_atTop_mono (fun n => ?_) hμt
  have := wmin_le q hm n hm
  simpa using this


/-- Block weight `3^ℓ P(U) P(V)`. -/
noncomputable def wb (P : ℕ → ℝ) (b : List ℕ × List ℕ) : ℝ :=
  3 ^ b.1.length * (∏ j ∈ range b.1.length, P (wd b.1 j)) * (∏ j ∈ range b.1.length, P (wd b.2 j))

theorem wd_lt (u : List ℕ) (K : ℕ) (h : ∀ a ∈ u, a < K) {j : ℕ} (hj : j < u.length) : wd u j < K := by
  unfold wd
  rw [List.getD_eq_getElem _ _ hj]
  exact h _ (List.getElem_mem hj)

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


theorem appr_relQ (b : ℤ) (z : ℤ_[3]) (hz : z ^ 2 + (b : ℤ_[3]) * z + 3 = 0) (N : ℕ) :
    (((z.appr N : ℕ) : ZMod (3 ^ N))) ^ 2 + (b : ZMod (3 ^ N)) * ((z.appr N : ℕ) : ZMod (3 ^ N)) + 3 = 0 := by
  set a : ℤ_[3] := ((z.appr N : ℕ) : ℤ_[3]) with ha
  have hq : a ^ 2 + (b : ℤ_[3]) * a + 3 = (a - z) * (a + z + b) := by linear_combination hz
  have hk : ‖(((z.appr N : ℤ) ^ 2 + b * (z.appr N : ℤ) + 3 : ℤ) : ℤ_[3])‖ ≤ (3 : ℝ) ^ (-(N : ℤ)) := by
    push_cast
    rw [← ha, hq, norm_mul]
    calc ‖a - z‖ * ‖a + z + b‖ ≤ (3 : ℝ) ^ (-(N : ℤ)) * 1 :=
          mul_le_mul (appr_close z N) (PadicInt.norm_le_one _) (norm_nonneg _) (zpow_nonneg (by norm_num) _)
      _ = _ := mul_one _
  have hdvd := (PadicInt.norm_int_le_pow_iff_dvd (p := 3)).mp hk
  have hz0 := (ZMod.intCast_zmod_eq_zero_iff_dvd _ (3 ^ N)).mpr (by exact_mod_cast hdvd)
  push_cast at hz0
  exact hz0

theorem nodup_of_pwB {bl : List (List ℕ × List ℕ)} (h : pwB bl = true) : bl.Nodup :=
  (BetRenewTab.pwB_sound _ h).imp (fun {a b} h hab => by
    subst hab; rw [BetRenewTab.relB_irrefl] at h; exact Bool.false_ne_true h)

theorem pf_of_pwB {bl : List (List ℕ × List ℕ)} (h : pwB bl = true) :
    ∀ b ∈ bl, ∀ c ∈ bl, b ≠ c → b.1.length ≤ c.1.length →
      ∃ j, j < b.1.length ∧ (b.1.getD j 0 ≠ c.1.getD j 0 ∨ b.2.getD j 0 ≠ c.2.getD j 0) := by
  intro b hb c hc hbc hle
  have hr : relB b c = true :=
    BetRenewTab.pw_forall (fun x y h => by rw [BetRenewTab.relB_symm]; exact h) (BetRenewTab.pwB_sound _ h)
      b hb c hc hbc
  unfold relB at hr
  rw [Nat.min_eq_left hle, List.any_eq_true] at hr
  obtain ⟨j, hj, hd⟩ := hr
  refine ⟨j, List.mem_range.mp hj, ?_⟩
  simpa [bne_iff_ne] using hd

theorem ok_of {bq : ℤ} {m K0 : ℕ} {bl : List (List ℕ × List ℕ)} (hok : bl.all (okB bq m K0) = true)
    {b : List ℕ × List ℕ} (hb : b ∈ bl.toFinset) :
    b.1.length = b.2.length ∧ b.1.sum = b.2.sum ∧ wQ bq b.1 = wQ bq b.2 ∧ 1 ≤ b.1.length ∧
      b.1.length ≤ m ∧ (∀ a ∈ b.1, a < K0) ∧ (∀ a ∈ b.2, a < K0) :=
  okB_spec (List.all_eq_true.mp hok b (List.mem_toFinset.mp hb))

/-- **Renewal step, finite letters, for a checked table.** -/
theorem step_fin {g : ℕ} (hg : Nat.Coprime 3 g) (bq : ℤ) (bl : List (List ℕ × List ℕ)) (m K0 : ℕ)
    (hok : bl.all (okB bq m K0) = true) (hpw : pwB bl = true) (n : ℕ) (hn : m ≤ n)
    (hrel : ((g : ℕ) : ZMod (3 ^ n)) ^ 2 + (bq : ZMod (3 ^ n)) * ((g : ℕ) : ZMod (3 ^ n)) + 3 = 0)
    (K : ℕ) (hK : K0 ≤ K) (P : ℕ → ℝ) (hP : ∀ a, 0 ≤ P a) :
    ∑ b ∈ bl.toFinset, wb P b * Qgm g K P (n - b.1.length) ≤ Qgm g K P n := by
  have hok' := fun b (hb : b ∈ bl.toFinset) => ok_of hok hb
  have h := renewal_Qgm hg K P hP n bl.toFinset (fun b => b.1.length) (fun b => wd b.1) (fun b => wd b.2)
    (fun b hb => by have := hok' b hb; omega)
    (fun b hb j hj => wd_lt _ K (fun a ha => lt_of_lt_of_le ((hok' b hb).2.2.2.2.2.1 a ha) hK) hj)
    (fun b hb j hj => wd_lt _ K (fun a ha => lt_of_lt_of_le ((hok' b hb).2.2.2.2.2.2 a ha) hK)
      (by rw [← (hok' b hb).1]; exact hj))
    (fun b hb => by
      show ∑ j ∈ range b.1.length, wd b.1 j = ∑ j ∈ range b.1.length, wd b.2 j
      rw [sum_wd, (hok' b hb).1, sum_wd, (hok' b hb).2.1])
    (fun b hb => pre_eq_of_wQ bq hg hrel b.1 b.2 (hok' b hb).1 (hok' b hb).2.1 (hok' b hb).2.2.1)
    (fun b hb c hc hbc hle => by
      obtain ⟨j, hj, hne⟩ := pf_of_pwB hpw b (List.mem_toFinset.mp hb) c (List.mem_toFinset.mp hc) hbc hle
      exact ⟨j, hj, hne⟩)
  refine le_trans (le_of_eq ?_) h
  refine sum_congr rfl (fun b _ => ?_)
  unfold wb
  ring

/-- **Renewal step for the infinite geometric law.** -/
theorem step_inf {g : ℕ} (hg : Nat.Coprime 3 g) (bq : ℤ) (bl : List (List ℕ × List ℕ)) (m K0 : ℕ)
    (hok : bl.all (okB bq m K0) = true) (hpw : pwB bl = true) (n : ℕ) (hn : m ≤ n)
    (hrel : ((g : ℕ) : ZMod (3 ^ n)) ^ 2 + (bq : ZMod (3 ^ n)) * ((g : ℕ) : ZMod (3 ^ n)) + 3 = 0)
    {θ : ℝ} (h0 : 0 ≤ θ) (h1 : θ < 1) :
    ∑ b ∈ bl.toFinset, wb (Pgeo θ) b * BetKinf.QgInf g (Pgeo θ) (n - b.1.length) ≤
      BetKinf.QgInf g (Pgeo θ) n := by
  have hP := BetA10.Pgeo_nonneg h0 h1.le
  have hm := BetAE.mass_range_le h0 h1
  have hl := tendsto_finsetSum bl.toFinset (fun b _ =>
    (BetKinf.tendsto_Qgm hg (Pgeo θ) hP hm (n - b.1.length)).const_mul (wb (Pgeo θ) b))
  have hr := BetKinf.tendsto_Qgm hg (Pgeo θ) hP hm n
  refine le_of_tendsto_of_tendsto hl hr ?_
  rw [Filter.EventuallyLE, Filter.eventually_atTop]
  exact ⟨K0, fun K hK => step_fin hg bq bl m K0 hok hpw n hn hrel K hK (Pgeo θ) hP⟩

/-- A rational certificate on `[t₀, t₁]` bounds the real weight sum from below there. -/
theorem sum_gt_one (bl : List (List ℕ × List ℕ)) (hnd : bl.Nodup) (hl : ∀ b ∈ bl, b.1.length = b.2.length)
    (t₀ t₁ : ℚ) (h0 : 0 ≤ t₀) (h1 : t₁ ≤ 1) (hc : 1 < (bl.map (wq t₀ t₁)).sum)
    {θ : ℝ} (ha : (t₀ : ℝ) ≤ θ) (hb : θ ≤ (t₁ : ℝ)) : 1 < ∑ b ∈ bl.toFinset, wb (Pgeo θ) b := by
  have h0' : (0 : ℝ) ≤ t₀ := by exact_mod_cast h0
  have h1' : (t₁ : ℝ) ≤ 1 := by exact_mod_cast h1
  have hcR : (1 : ℝ) < (((bl.map (wq t₀ t₁)).sum : ℚ) : ℝ) := by exact_mod_cast hc
  rw [Rat.cast_list_sum, List.map_map, ← List.sum_toFinset _ hnd] at hcR
  refine lt_of_lt_of_le hcR (sum_le_sum (fun b hbB => ?_))
  have hl := hl b (List.mem_toFinset.mp hbB)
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

/-- **Generic renewal growth at a root of `x² + b x + 3`.** For a checked table `bl` and a `θ ∈ [0, 1)` at which
  the table's weights sum to more than 1, `Q_n(z) → ∞` at the root `z ≡ 2 (mod 3)`. -/
theorem tendsto_of_table (bq : ℤ) (bl : List (List ℕ × List ℕ)) (m K0 : ℕ) (hm : 1 ≤ m)
    (hok : bl.all (okB bq m K0) = true) (hpw : pwB bl = true)
    (z : ℤ_[3]) (hz : z ^ 2 + (bq : ℤ_[3]) * z + 3 = 0) (hz2 : ‖z - 2‖ < 1)
    {θ : ℝ} (ht0 : 0 ≤ θ) (ht1 : θ < 1) (hs : 1 < ∑ b ∈ bl.toFinset, wb (Pgeo θ) b) :
    Tendsto (fun n => BetKinf.QgInf (z.appr n) (Pgeo θ) n) atTop atTop := by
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
  have hrec : ∀ n, m ≤ n → ∑ b ∈ bl.toFinset, wb (Pgeo θ) b * Qf (n - b.1.length) ≤ Qf n := by
    intro n hn
    have hcop := BetKinf.coprime_of_mod (appr_class z hz2 n (by omega))
    have := step_inf hcop bq bl m K0 hok hpw n hn (appr_relQ bq z hz n) ht0 ht1
    rw [sum_congr rfl (fun b _ => by rw [hcompat (n - b.1.length) n (by omega)])] at this
    exact this
  exact renewal_tendsto bl.toFinset (wb (Pgeo θ)) (fun b => b.1.length) m
    (fun b _ => wb_nonneg (BetA10.Pgeo_nonneg ht0 ht1.le) b)
    (fun b hb => ⟨(ok_of hok hb).2.2.2.1, (ok_of hok hb).2.2.2.2.1⟩)
    hs Qf hpos hrec

end BetRenewQuadInf
