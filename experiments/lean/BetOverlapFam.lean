import BetOverlap

/-!
# Overlap families: the shifted E1 pairs lift the Lean range of `E1_exceptional`

`BetOverlap.Qgm_overlap` keeps one colliding prefix pair `(a₁,a₂) ~ (b₁,b₂)` and a set of tails `c`.
Here the cross terms of a whole family of colliding 3-letter blocks are kept (`Qgm_overlap_fam`):
for any finite index set `C` and block maps `p q` with `blk(p k) = blk(q k)`, all `p k` distinct, all `q k`
distinct and no `p k = q k'`,

  `Q_{n+3} ≥ 27·((Σ_a P(a)²)³ + 2·Σ_{k∈C} w(p k)·w(q k))·Q_n`,   `w(a,b,c) = P(a)P(b)P(c)`.

At the root E1 of `g² + g + 3` the relation `h + 3h³ = h³ + 3h⁴` (`h = g⁻¹`) times `h^j` gives the pairs
`(1+j, 2, c+1) ~ (3+j, 1, c)` for every `j` (`blk_E1`). With `j < 6`, `c < 9` and the diagonal truncated at
14 letters the constant exceeds 1 on `(1/2, 511/1000]` (three exact rational certificates), so
`E1_exceptional_fam`: `Q_n(E1) → ∞` for every `θ ∈ (1/2, 511/1000]` (previously `101/200`).
-/

open Finset BetDefs BetWords BetA10 Filter Topology BetOverlap

namespace BetOverlapFam

/-- Weight of a 3-letter block. -/
noncomputable def wt (P : ℕ → ℝ) (t : ℕ × ℕ × ℕ) : ℝ := P t.1 * P t.2.1 * P t.2.2

/-- **Family overlap lower bound (finite letters).** -/
theorem Qgm_overlap_fam {g : ℕ} (hg : Nat.Coprime 3 g) (L : ℕ) (P : ℕ → ℝ) (hP : ∀ a, 0 ≤ P a) (n : ℕ)
    {κ : Type*} [DecidableEq κ] (C : Finset κ) (p q : κ → ℕ × ℕ × ℕ)
    (hpT : ∀ k ∈ C, p k ∈ range L ×ˢ (range L ×ˢ range L))
    (hqT : ∀ k ∈ C, q k ∈ range L ×ˢ (range L ×ˢ range L))
    (hpq : ∀ k ∈ C, ∀ k' ∈ C, p k ≠ q k') (hpi : Set.InjOn p C) (hqi : Set.InjOn q C)
    (hb : ∀ k ∈ C, ∀ x, blk g L P n (p k).1 (p k).2.1 (p k).2.2 x = blk g L P n (q k).1 (q k).2.1 (q k).2.2 x) :
    27 * ((∑ a ∈ range L, P a ^ 2) ^ 3 + 2 * ∑ k ∈ C, wt P (p k) * wt P (q k)) * Qgm g L P n ≤
      Qgm g L P (n + 1 + 1 + 1) := by
  classical
  set T := range L ×ˢ (range L ×ˢ range L) with hT
  set u : ℕ → ℕ × ℕ × ℕ → ℝ := fun x t => wt P t * blk g L P n t.1 t.2.1 t.2.2 x with hu
  set S := ∑ y ∈ range (3 ^ n), (syrg g L P n y) ^ 2 with hS
  have hsy : ∀ x, syrg g L P (n + 1 + 1 + 1) x = ∑ t ∈ T, u x t := by
    intro x
    rw [syrg_three, hT, sum_product]
    refine sum_congr rfl (fun a _ => ?_)
    rw [sum_product]
    rfl
  have hun : ∀ x t, 0 ≤ u x t := fun x t =>
    mul_nonneg (mul_nonneg (mul_nonneg (hP _) (hP _)) (hP _)) (blk_nonneg g L P hP n _ _ _ x)
  have hpt : ∀ x, ∑ t ∈ T, u x t ^ 2 + 2 * ∑ k ∈ C, u x (p k) * u x (q k) ≤
      (syrg g L P (n + 1 + 1 + 1) x) ^ 2 := fun x => by
    rw [hsy]; exact sq_sum_ge T (u x) (hun x) C p q hpT hqT hpq hpi hqi
  have hdiag : ∑ x ∈ range (3 ^ (n + 1 + 1 + 1)), ∑ t ∈ T, u x t ^ 2 =
      (∑ a ∈ range L, P a ^ 2) ^ 3 * S := by
    rw [sum_comm]
    have : ∀ t ∈ T, ∑ x ∈ range (3 ^ (n + 1 + 1 + 1)), u x t ^ 2 = wt P t ^ 2 * S := by
      intro t _
      simp only [hu, mul_pow]
      rw [← mul_sum, blk_sq_sum g L P hg]
    rw [sum_congr rfl this, ← sum_mul]
    congr 1
    rw [cube_sum, hT, sum_product]
    refine sum_congr rfl (fun a _ => ?_)
    rw [sum_product]
    refine sum_congr rfl (fun b _ => ?_)
    refine sum_congr rfl (fun c _ => ?_)
    simp only [wt]
    ring
  have hoff : ∑ x ∈ range (3 ^ (n + 1 + 1 + 1)), ∑ k ∈ C, u x (p k) * u x (q k) =
      (∑ k ∈ C, wt P (p k) * wt P (q k)) * S := by
    rw [sum_comm, sum_mul]
    refine sum_congr rfl (fun k hk => ?_)
    have e : ∀ x, u x (p k) * u x (q k) = (wt P (p k) * wt P (q k)) *
        (blk g L P n (p k).1 (p k).2.1 (p k).2.2 x) ^ 2 := fun x => by
      simp only [hu]
      rw [← hb k hk x]
      ring
    simp only [e]
    rw [← mul_sum, blk_sq_sum g L P hg]
  have hsum := sum_le_sum (fun x (_ : x ∈ range (3 ^ (n + 1 + 1 + 1))) => hpt x)
  rw [sum_add_distrib, ← mul_sum, hdiag, hoff] at hsum
  unfold Qgm
  rw [← hS]
  have h27 : (3 : ℝ) ^ (n + 1 + 1 + 1) = 27 * 3 ^ n := by ring
  rw [h27]
  have h3n : (0 : ℝ) ≤ 3 ^ n := by positivity
  nlinarith [mul_le_mul_of_nonneg_left hsum (by positivity : (0 : ℝ) ≤ 27 * 3 ^ n)]

/-! ## The E1 family `(1+j, 2, c+1) ~ (3+j, 1, c)` -/

/-- Index set: `j < 6`, `c < 9`. -/
def CE : Finset (ℕ × ℕ) := range 6 ×ˢ range 9

def pE (k : ℕ × ℕ) : ℕ × ℕ × ℕ := (1 + k.1, 2, k.2 + 1)
def qE (k : ℕ × ℕ) : ℕ × ℕ × ℕ := (3 + k.1, 1, k.2)

theorem blk_E1 {g : ℕ} (hg : Nat.Coprime 3 g) (K : ℕ) (P : ℕ → ℝ) (n : ℕ)
    (hrel : (((g : ℕ) : ZMod (3 ^ (n + 1 + 1 + 1)))⁻¹) ^ 1 +
        3 * (((g : ℕ) : ZMod (3 ^ (n + 1 + 1 + 1)))⁻¹) ^ (2 + 1) =
      (((g : ℕ) : ZMod (3 ^ (n + 1 + 1 + 1)))⁻¹) ^ 3 +
        3 * (((g : ℕ) : ZMod (3 ^ (n + 1 + 1 + 1)))⁻¹) ^ (1 + 3))
    (k : ℕ × ℕ) (x : ℕ) :
    blk g K P n (pE k).1 (pE k).2.1 (pE k).2.2 x = blk g K P n (qE k).1 (qE k).2.1 (qE k).2.2 x := by
  simp only [pE, qE]
  refine blk_pair hg K P n (1 + k.1) 2 (3 + k.1) 1 k.2 x (by omega) ?_
  set h := (((g : ℕ) : ZMod (3 ^ (n + 1 + 1 + 1)))⁻¹)
  have e1 : h ^ (1 + k.1) = h ^ 1 * h ^ k.1 := pow_add _ _ _
  have e2 : h ^ (2 + (1 + k.1)) = h ^ (2 + 1) * h ^ k.1 := by rw [← pow_add]; congr 1; omega
  have e3 : h ^ (3 + k.1) = h ^ 3 * h ^ k.1 := pow_add _ _ _
  have e4 : h ^ (1 + (3 + k.1)) = h ^ (1 + 3) * h ^ k.1 := by rw [← pow_add]; congr 1; omega
  rw [e1, e2, e3, e4]
  linear_combination h ^ k.1 * hrel

theorem pE_inj : Set.InjOn pE CE := fun k _ k' _ h => by
  simp only [pE, Prod.mk.injEq] at h
  exact Prod.ext (by omega) (by omega)

theorem qE_inj : Set.InjOn qE CE := fun k _ k' _ h => by
  simp only [qE, Prod.mk.injEq] at h
  exact Prod.ext (by omega) (by omega)

theorem pE_ne_qE : ∀ k ∈ CE, ∀ k' ∈ CE, pE k ≠ qE k' := fun k _ k' _ h => by
  simp only [pE, qE, Prod.mk.injEq] at h
  omega

theorem CE_bound : ∀ k ∈ CE, k.1 < 6 ∧ k.2 < 9 := fun k hk => by
  simp only [CE, mem_product, mem_range] at hk
  exact hk

/-- The E1 family constant, diagonal truncated at 14 letters. -/
noncomputable def KF (P : ℕ → ℝ) : ℝ :=
  27 * ((∑ a ∈ range 14, P a ^ 2) ^ 3 + 2 * ∑ k ∈ CE, wt P (pE k) * wt P (qE k))

/-- **E1 family bound for the infinite geometric law.** -/
theorem QgInf_E1fam {g : ℕ} (hg : g % 3 = 2) {θ : ℝ} (h0 : 0 ≤ θ) (h1 : θ < 1) (n : ℕ)
    (hrel : (((g : ℕ) : ZMod (3 ^ (n + 1 + 1 + 1)))⁻¹) ^ 1 +
        3 * (((g : ℕ) : ZMod (3 ^ (n + 1 + 1 + 1)))⁻¹) ^ (2 + 1) =
      (((g : ℕ) : ZMod (3 ^ (n + 1 + 1 + 1)))⁻¹) ^ 3 +
        3 * (((g : ℕ) : ZMod (3 ^ (n + 1 + 1 + 1)))⁻¹) ^ (1 + 3)) :
    KF (Pgeo θ) * BetKinf.QgInf g (Pgeo θ) n ≤ BetKinf.QgInf g (Pgeo θ) (n + 1 + 1 + 1) := by
  have hcop := BetKinf.coprime_of_mod hg
  have hP := BetA10.Pgeo_nonneg h0 h1.le
  have hm := BetAE.mass_range_le h0 h1
  have hl := (BetKinf.tendsto_Qgm hcop (Pgeo θ) hP hm n).const_mul (KF (Pgeo θ))
  have hr := BetKinf.tendsto_Qgm hcop (Pgeo θ) hP hm (n + 1 + 1 + 1)
  refine le_of_tendsto_of_tendsto hl hr ?_
  rw [Filter.EventuallyLE, Filter.eventually_atTop]
  refine ⟨14, fun L hL => ?_⟩
  have hpT : ∀ k ∈ CE, pE k ∈ range L ×ˢ (range L ×ˢ range L) := fun k hk => by
    have := CE_bound k hk
    simp only [pE, mem_product, mem_range]; omega
  have hqT : ∀ k ∈ CE, qE k ∈ range L ×ˢ (range L ×ˢ range L) := fun k hk => by
    have := CE_bound k hk
    simp only [qE, mem_product, mem_range]; omega
  have hmain := Qgm_overlap_fam hcop L (Pgeo θ) hP n CE pE qE hpT hqT pE_ne_qE pE_inj qE_inj
    (fun k _ x => blk_E1 hcop L (Pgeo θ) n hrel k x)
  have hsub : (∑ a ∈ range 14, Pgeo θ a ^ 2) ≤ ∑ a ∈ range L, Pgeo θ a ^ 2 :=
    sum_le_sum_of_subset_of_nonneg (range_subset_range.mpr hL) (fun a _ _ => sq_nonneg _)
  have hcube : (∑ a ∈ range 14, Pgeo θ a ^ 2) ^ 3 ≤ (∑ a ∈ range L, Pgeo θ a ^ 2) ^ 3 :=
    pow_le_pow_left₀ (sum_nonneg (fun a _ => sq_nonneg _)) hsub 3
  have hQ : 0 ≤ Qgm g L (Pgeo θ) n := by
    unfold Qgm; exact mul_nonneg (by positivity) (sum_nonneg (fun _ _ => sq_nonneg _))
  calc KF (Pgeo θ) * Qgm g L (Pgeo θ) n ≤ 27 * ((∑ a ∈ range L, Pgeo θ a ^ 2) ^ 3 +
        2 * ∑ k ∈ CE, wt (Pgeo θ) (pE k) * wt (Pgeo θ) (qE k)) * Qgm g L (Pgeo θ) n := by
        apply mul_le_mul_of_nonneg_right _ hQ
        unfold KF; linarith
    _ ≤ Qgm g L (Pgeo θ) (n + 1 + 1 + 1) := hmain

/-! ## The certificate `KF (Pgeo θ) > 1` on `(1/2, 511/1000]` -/

/-- Monotonicity of `KF` in nonnegative weights. -/
theorem KF_mono {l P : ℕ → ℝ} (hl : ∀ a, 0 ≤ l a) (hlP : ∀ a, l a ≤ P a) : KF l ≤ KF P := by
  unfold KF
  have hd : ∑ a ∈ range 14, l a ^ 2 ≤ ∑ a ∈ range 14, P a ^ 2 :=
    sum_le_sum (fun a _ => pow_le_pow_left₀ (hl a) (hlP a) 2)
  have hd3 : (∑ a ∈ range 14, l a ^ 2) ^ 3 ≤ (∑ a ∈ range 14, P a ^ 2) ^ 3 :=
    pow_le_pow_left₀ (sum_nonneg (fun a _ => sq_nonneg _)) hd 3
  have hw : ∀ t, wt l t ≤ wt P t := fun t => by
    unfold wt
    exact m2 (m2 (hlP _) (hlP _) (hl _) (hl _)) (hlP _) (mul_nonneg (hl _) (hl _)) (hl _)
  have hw0 : ∀ t, 0 ≤ wt l t := fun t => by unfold wt; exact mul_nonneg (mul_nonneg (hl _) (hl _)) (hl _)
  have hs : ∑ k ∈ CE, wt l (pE k) * wt l (qE k) ≤ ∑ k ∈ CE, wt P (pE k) * wt P (qE k) :=
    sum_le_sum (fun k _ => m2 (hw _) (hw _) (hw0 _) (hw0 _))
  linarith

/-- Interval lower bound for the letter weights: `θ ∈ [t₀, t₁]`, `0 ≤ t₀`, `t₁ ≤ 1`. -/
noncomputable def lbI (t₀ t₁ : ℝ) (a : ℕ) : ℝ := if a = 0 then 0 else (1 - t₁) * t₀ ^ (a - 1)

theorem lbI_nonneg {t₀ t₁ : ℝ} (h0 : 0 ≤ t₀) (h1 : t₁ ≤ 1) (a : ℕ) : 0 ≤ lbI t₀ t₁ a := by
  unfold lbI; split_ifs
  · exact le_rfl
  · exact mul_nonneg (by linarith) (pow_nonneg h0 _)

theorem lbI_le {t₀ t₁ θ : ℝ} (h0 : 0 ≤ t₀) (h1 : t₁ ≤ 1) (ha : t₀ ≤ θ) (hb : θ ≤ t₁) (a : ℕ) :
    lbI t₀ t₁ a ≤ Pgeo θ a := by
  unfold lbI Pgeo
  split_ifs
  · exact le_rfl
  · exact mul_le_mul (by linarith) (pow_le_pow_left₀ h0 ha _) (pow_nonneg h0 _) (by linarith)

theorem KF_lbI_eval (t₀ t₁ : ℝ) : KF (lbI t₀ t₁) =
    27 * ((∑ a ∈ range 14, lbI t₀ t₁ a ^ 2) ^ 3 +
      2 * ∑ j ∈ range 6, ∑ c ∈ range 9, (lbI t₀ t₁ (1 + j) * lbI t₀ t₁ 2 * lbI t₀ t₁ (c + 1)) *
        (lbI t₀ t₁ (3 + j) * lbI t₀ t₁ 1 * lbI t₀ t₁ c)) := by
  unfold KF CE
  rw [sum_product]
  rfl

theorem cert (t₀ t₁ : ℝ) (h0 : 0 ≤ t₀) (h1 : t₁ ≤ 1) (hc : 1 < KF (lbI t₀ t₁)) {θ : ℝ}
    (ha : t₀ ≤ θ) (hb : θ ≤ t₁) : 1 < KF (Pgeo θ) :=
  lt_of_lt_of_le hc (KF_mono (lbI_nonneg h0 h1) (lbI_le h0 h1 ha hb))

theorem cert1 : 1 < KF (lbI (1 / 2) (507 / 1000)) := by
  rw [KF_lbI_eval]
  simp only [Finset.sum_range_succ, Finset.sum_range_zero, lbI]
  norm_num

theorem cert2 : 1 < KF (lbI (507 / 1000) (51 / 100)) := by
  rw [KF_lbI_eval]
  simp only [Finset.sum_range_succ, Finset.sum_range_zero, lbI]
  norm_num

theorem cert3 : 1 < KF (lbI (51 / 100) (511 / 1000)) := by
  rw [KF_lbI_eval]
  simp only [Finset.sum_range_succ, Finset.sum_range_zero, lbI]
  norm_num

theorem KF_gt_one {θ : ℝ} (h0 : 1 / 2 < θ) (h1 : θ ≤ 511 / 1000) : 1 < KF (Pgeo θ) := by
  rcases le_or_gt θ (507 / 1000) with h | h
  · exact cert _ _ (by norm_num) (by norm_num) cert1 h0.le h
  rcases le_or_gt θ (51 / 100) with h' | h'
  · exact cert _ _ (by norm_num) (by norm_num) cert2 h.le h'
  · exact cert _ _ (by norm_num) (by norm_num) cert3 h'.le h1

/-- **E1 is exceptional on `(1/2, 511/1000]`.** The root `z ∈ ℤ₃` of `x² + x + 3` with `z ≡ 2 (mod 3)`
  has `Q_n(z) → ∞` for every `θ ∈ (1/2, 511/1000]`. -/
theorem E1_exceptional_fam : ∃ z : ℤ_[3], z ^ 2 + z + 3 = 0 ∧ ‖z - 2‖ < 1 ∧
    ∀ θ : ℝ, 1 / 2 < θ → θ ≤ 511 / 1000 →
      Tendsto (fun n => BetKinf.QgInf (z.appr n) (Pgeo θ) n) atTop atTop := by
  obtain ⟨z, hz, hz2⟩ := exists_E1
  refine ⟨z, hz, hz2, fun θ h0 h1 => ?_⟩
  have ht0 : (0 : ℝ) ≤ θ := by linarith
  have ht1 : θ < 1 := by linarith
  set Qf : ℕ → ℝ := fun n => BetKinf.QgInf (z.appr n) (Pgeo θ) n with hQf
  have hcompat : ∀ n m, n ≤ m → BetKinf.QgInf (z.appr m) (Pgeo θ) n = Qf n := by
    intro n m h
    rw [hQf, ← BetAE.QgInf_mod, appr_mod z h]
  have hK := KF_gt_one h0 h1
  have hstep : ∀ n, KF (Pgeo θ) * Qf n ≤ Qf (n + 1 + 1 + 1) := by
    intro n
    set g := z.appr (n + 1 + 1 + 1) with hg
    have hcl : g % 3 = 2 := appr_class z hz2 _ (by omega)
    have hcop := BetKinf.coprime_of_mod hcl
    have hrel0 := appr_relE z hz (n + 1 + 1 + 1)
    rw [← hg] at hrel0
    have e := BetWords.g_mul_inv hcop (n + 1 + 1 + 1)
    set G : ZMod (3 ^ (n + 1 + 1 + 1)) := ((g : ℕ) : ZMod (3 ^ (n + 1 + 1 + 1))) with hG
    set h : ZMod (3 ^ (n + 1 + 1 + 1)) := G⁻¹ with hh
    have hrel : h ^ 1 + 3 * h ^ (2 + 1) = h ^ 3 + 3 * h ^ (1 + 3) := by
      linear_combination h ^ 4 * hrel0 - (h * (1 + G * h + (G * h) ^ 2) + 2 * h ^ 3) * e
    have := QgInf_E1fam hcl ht0 ht1 n hrel
    rw [hcompat n _ (by omega)] at this
    exact this
  have hmono : Monotone Qf := by
    refine monotone_nat_of_le_succ (fun n => ?_)
    have := BetAE.QgInf_step (BetKinf.coprime_of_mod (appr_class z hz2 (n + 1) (by omega))) ht0 ht1 n
    rw [hcompat n (n + 1) (by omega)] at this
    exact this
  have hpow : ∀ m, KF (Pgeo θ) ^ m ≤ Qf (3 * m) := by
    intro m
    induction m with
    | zero => simp [hQf, QgInf_zero]
    | succ m ih =>
      calc KF (Pgeo θ) ^ (m + 1) = KF (Pgeo θ) * KF (Pgeo θ) ^ m := by ring
        _ ≤ KF (Pgeo θ) * Qf (3 * m) := mul_le_mul_of_nonneg_left ih (by linarith)
        _ ≤ Qf (3 * m + 1 + 1 + 1) := hstep _
        _ = Qf (3 * (m + 1)) := by congr 1
  rw [tendsto_atTop]
  intro b
  obtain ⟨m, hm⟩ := (tendsto_atTop.mp (tendsto_pow_atTop_atTop_of_one_lt hK)) b |>.exists_forall_of_atTop
  rw [eventually_atTop]
  exact ⟨3 * m, fun n hn => (hm m le_rfl).trans ((hpow m).trans (hmono hn))⟩

end BetOverlapFam
