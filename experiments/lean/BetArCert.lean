import BetArTrunc
import BetArCertK
import Mathlib.Data.List.GetD
import Mathlib.Algebra.BigOperators.Field
import Mathlib.Tactic.IntervalCases

/-!
# Coarse Theorem A_4 certificate, real side (R6): `θ = 251/500`, cosets `h ≡ 2, 11, 20 (mod 27)`

Connects the kernel-checked integer tables of `BetArCertK` to the real charged weight `wch` of `BetArAvg`.

* `charged3` : for a 4-block `a·(x,y,z)` vs `b·(x',y',z')` at `h₀ ∈ ℕ`, the coarse charge is
  `sigN h₀ a x y z = sigN h₀ b x' y' z'` (Y₄ mod 81 and the formal derivative Y'₃ mod 27).
* `wch_eq` : with weights `Qw a = pt a / 10^15`, `wch Qw K 3 h₀ = (Σ_{8 letters < K} Nsum) / 10^120`.
* `nat_total` : `Σ_{8 letters < 21} Nsum = TOTN h₀`, from K1 (`sig = φ ∘ st`), K2 (`candN` inverts `φ_b`),
  K3 (bucket table), by fibring over the 243 states.
* `wch_bound` : `wch (Pgeo (251/500)) K 3 h₀ ≤ Tbd / 10^120 + 8 (251/500)^20` for every `K`.
* `thmAr_502` : for every `K` and `m ≥ 3`, the coset average of `Q_m` (h-law, letters `< K`) is
  `≤ 3^6 / δ`, `δ = 4/751 − 81 (Tbd/10^120 + 8 (251/500)^20) > 0`. Here `θ = 0.502 < θ* = 0.503973`.
-/

open Finset BetT1 BetAvg BetArPoly BetArBlock BetArAvg BetArTrunc BetArCertK BetA10

namespace BetArCert

/-! ### Kernel facts as propositions -/

theorem lsum_eq (n : ℕ) (f : ℕ → ℕ) : lsum n f = ∑ i ∈ range n, f i := by
  unfold lsum
  induction n with
  | zero => rfl
  | succ n ih => rw [List.range_succ, List.foldl_append, ih, sum_range_succ]; rfl

theorem pt_zero {a : ℕ} (ha : 21 ≤ a) : pt a = 0 := by
  have hl : ptL.length = 21 := rfl
  unfold pt; exact List.getD_eq_default _ _ (by rw [hl]; exact ha)

theorem aux243 (u v : ℕ) : u % 27 + 27 * (v % 9) < 243 := by
  have := Nat.mod_lt u (by norm_num : 27 > 0); have := Nat.mod_lt v (by norm_num : 9 > 0); omega

theorem stN_lt (h₀ x y z : ℕ) : stN h₀ x y z < 243 := by unfold stN; exact aux243 _ _

theorem candN_lt (h₀ b : ℕ) (p : ℕ × ℕ) : candN h₀ b p < 243 := by unfold candN; exact aux243 _ _

variable {h₀ : ℕ}

theorem K1p (hK : ∀ a < 21, K1c h₀ a = true) {a x y z : ℕ} (ha : a < 21) (hx : x < 21) (hy : y < 21)
    (hz : z < 21) : sigN h₀ a x y z = phiN h₀ a (stN h₀ x y z) := by
  have h := hK a ha
  simp only [K1c, List.all_eq_true, List.mem_range, beq_iff_eq] at h
  exact h x hx y hy z hz

theorem K2p (hK : K2b h₀ = true) {b s : ℕ} (hb : b < 21) (hs : s < 243) : candN h₀ b (phiN h₀ b s) = s := by
  simp only [K2b, List.all_eq_true, List.mem_range, beq_iff_eq] at hK
  exact hK b hb s hs

theorem K3p (hK : ∀ j < 27, K3c h₀ j = true) {s : ℕ} (hs : s < 243) :
    (Ltab h₀).getD s 0 = LcompN h₀ s := by
  have h := hK (s / 9) (by omega)
  simp only [K3c, List.all_eq_true, List.mem_range, beq_iff_eq] at h
  have e := h (s % 9) (Nat.mod_lt _ (by norm_num))
  rwa [Nat.div_add_mod] at e

/-! ### The integer identity -/

/-- Bucket mass of a state. -/
def Lc (h₀ s : ℕ) : ℕ :=
  ∑ x ∈ range 21, ∑ y ∈ range 21, ∑ z ∈ range 21, if stN h₀ x y z = s then pt x * pt y * pt z else 0

theorem LcompN_eq (s : ℕ) : LcompN h₀ s = Lc h₀ s := by simp only [LcompN, lsum_eq, Lc]

/-- The integer summand of the charged weight. -/
def Nsum (h₀ a b x y z x' y' z' : ℕ) : ℕ :=
  if a ≠ b ∧ sigN h₀ a x y z = sigN h₀ b x' y' z' then
    pt a * pt x * pt y * pt z * (pt b * pt x' * pt y' * pt z') else 0

theorem inner (hK2 : K2b h₀ = true) {b : ℕ} (hb : b < 21) (p : ℕ × ℕ) :
    (∑ x' ∈ range 21, ∑ y' ∈ range 21, ∑ z' ∈ range 21,
      if phiN h₀ b (stN h₀ x' y' z') = p then pt x' * pt y' * pt z' else 0)
      = if phiN h₀ b (candN h₀ b p) = p then Lc h₀ (candN h₀ b p) else 0 := by
  split_ifs with hc
  · unfold Lc
    refine sum_congr rfl fun x' _ => sum_congr rfl fun y' _ => sum_congr rfl fun z' _ => ?_
    have e : phiN h₀ b (stN h₀ x' y' z') = p ↔ stN h₀ x' y' z' = candN h₀ b p := by
      constructor
      · intro h; rw [← h, K2p hK2 hb (stN_lt _ _ _ _)]
      · intro h; rw [h, hc]
    simp only [e]
  · refine sum_eq_zero fun x' _ => sum_eq_zero fun y' _ => sum_eq_zero fun z' _ => ?_
    rw [if_neg]; intro h; apply hc; rw [← h, K2p hK2 hb (stN_lt _ _ _ _)]

theorem fiber (G : ℕ → ℕ) :
    ∑ x ∈ range 21, ∑ y ∈ range 21, ∑ z ∈ range 21, pt x * pt y * pt z * G (stN h₀ x y z)
      = ∑ s ∈ range 243, Lc h₀ s * G s := by
  have e : ∀ x y z, pt x * pt y * pt z * G (stN h₀ x y z)
      = ∑ s ∈ range 243, (if stN h₀ x y z = s then pt x * pt y * pt z else 0) * G s := by
    intro x y z
    rw [sum_eq_single (stN h₀ x y z)]
    · simp
    · intro s _ hs; rw [if_neg (Ne.symm hs)]; simp
    · intro h; exact absurd (mem_range.mpr (stN_lt _ _ _ _)) h
  simp only [e]
  unfold Lc
  simp only [sum_mul]
  conv_lhs => arg 2; ext x; arg 2; ext y; rw [sum_comm]
  conv_lhs => arg 2; ext x; rw [sum_comm]
  rw [sum_comm]

theorem pair (hK1 : ∀ a < 21, K1c h₀ a = true) (hK2 : K2b h₀ = true) {a b : ℕ} (hab : a ≠ b) (ha : a < 21) (hb : b < 21) :
    (∑ x ∈ range 21, ∑ y ∈ range 21, ∑ z ∈ range 21, ∑ x' ∈ range 21, ∑ y' ∈ range 21, ∑ z' ∈ range 21,
      Nsum h₀ a b x y z x' y' z')
      = pt a * pt b * ∑ s ∈ range 243,
          (if phiN h₀ b (candN h₀ b (phiN h₀ a s)) = phiN h₀ a s then
            Lc h₀ s * Lc h₀ (candN h₀ b (phiN h₀ a s)) else 0) := by
  have step : ∀ x ∈ range 21, ∀ y ∈ range 21, ∀ z ∈ range 21,
      (∑ x' ∈ range 21, ∑ y' ∈ range 21, ∑ z' ∈ range 21, Nsum h₀ a b x y z x' y' z')
      = pt a * pt b * (pt x * pt y * pt z *
          ∑ x' ∈ range 21, ∑ y' ∈ range 21, ∑ z' ∈ range 21,
            if phiN h₀ b (stN h₀ x' y' z') = phiN h₀ a (stN h₀ x y z) then pt x' * pt y' * pt z' else 0) := by
    intro x hx y hy z hz
    simp only [mul_sum]
    refine sum_congr rfl fun x' hx' => sum_congr rfl fun y' hy' => sum_congr rfl fun z' hz' => ?_
    rw [mem_range] at hx hy hz hx' hy' hz'
    unfold Nsum
    rw [K1p hK1 ha hx hy hz, K1p hK1 hb hx' hy' hz']
    by_cases h : phiN h₀ a (stN h₀ x y z) = phiN h₀ b (stN h₀ x' y' z')
    · rw [if_pos ⟨hab, h⟩, if_pos h.symm]; ring
    · rw [if_neg (fun h' => h h'.2), if_neg (Ne.symm h)]; ring
  rw [sum_congr rfl fun x hx => sum_congr rfl fun y hy => sum_congr rfl fun z hz => step x hx y hy z hz]
  simp only [← mul_sum]
  refine congrArg (fun t => pt a * pt b * t) ?_
  simp only [inner hK2 hb]
  have hf := fiber (h₀ := h₀) (fun s => if phiN h₀ b (candN h₀ b (phiN h₀ a s)) = phiN h₀ a s then
    Lc h₀ (candN h₀ b (phiN h₀ a s)) else 0)
  beta_reduce at hf
  rw [hf]
  refine sum_congr rfl fun s _ => ?_
  rw [mul_ite, mul_zero]

theorem TOT_eq (hK3 : ∀ j < 27, K3c h₀ j = true) :
    TOTN h₀ = ∑ a ∈ range 21, ∑ b ∈ range 21, if a = b then 0 else
      pt a * pt b * ∑ s ∈ range 243,
          (if phiN h₀ b (candN h₀ b (phiN h₀ a s)) = phiN h₀ a s then
            Lc h₀ s * Lc h₀ (candN h₀ b (phiN h₀ a s)) else 0) := by
  unfold TOTN
  simp only [lsum_eq]
  refine sum_congr rfl fun a _ => sum_congr rfl fun b _ => ?_
  split_ifs with hab
  · rfl
  · rw [mul_sum]
    refine sum_congr rfl fun s hs => ?_
    rw [mem_range] at hs
    split_ifs with hc
    · rw [K3p hK3 hs, K3p hK3 (candN_lt _ _ _), LcompN_eq, LcompN_eq]; ring
    · rfl

theorem nat_total (hK1 : ∀ a < 21, K1c h₀ a = true) (hK2 : K2b h₀ = true) (hK3 : ∀ j < 27, K3c h₀ j = true) :
    (∑ a ∈ range 21, ∑ b ∈ range 21, ∑ x ∈ range 21, ∑ y ∈ range 21, ∑ z ∈ range 21,
      ∑ x' ∈ range 21, ∑ y' ∈ range 21, ∑ z' ∈ range 21, Nsum h₀ a b x y z x' y' z') = TOTN h₀ := by
  rw [TOT_eq hK3]
  refine sum_congr rfl fun a ha => sum_congr rfl fun b hb => ?_
  rw [mem_range] at ha hb
  split_ifs with hab
  · subst hab; simp [Nsum]
  · exact pair hK1 hK2 hab ha hb

/-! ### Letter truncation on the integer side -/

theorem T21 (K : ℕ) (g g' : ℕ → ℕ) (hz : ∀ a, 21 ≤ a → g' a = 0) (hle : ∀ a, g a ≤ g' a) :
    ∑ a ∈ range K, g a ≤ ∑ a ∈ range 21, g' a := by
  calc ∑ a ∈ range K, g a ≤ ∑ a ∈ range K, g' a := sum_le_sum fun a _ => hle a
    _ ≤ ∑ a ∈ range (K + 21), g' a := sum_le_sum_of_subset (range_subset_range.mpr (by omega))
    _ = ∑ a ∈ range 21, g' a := by
        symm; apply sum_subset (range_subset_range.mpr (by omega))
        intro a _ h2; exact hz a (by simp at h2; omega)

theorem nat_trunc (K : ℕ) :
    (∑ a ∈ range K, ∑ b ∈ range K, ∑ x ∈ range K, ∑ y ∈ range K, ∑ z ∈ range K,
      ∑ x' ∈ range K, ∑ y' ∈ range K, ∑ z' ∈ range K, Nsum h₀ a b x y z x' y' z')
    ≤ ∑ a ∈ range 21, ∑ b ∈ range 21, ∑ x ∈ range 21, ∑ y ∈ range 21, ∑ z ∈ range 21,
      ∑ x' ∈ range 21, ∑ y' ∈ range 21, ∑ z' ∈ range 21, Nsum h₀ a b x y z x' y' z' := by
  refine T21 K _ _ (fun a ha => by simp [Nsum, pt_zero ha]) (fun a => ?_)
  refine T21 K _ _ (fun b hb => by simp [Nsum, pt_zero hb]) (fun b => ?_)
  refine T21 K _ _ (fun x hx => by simp [Nsum, pt_zero hx]) (fun x => ?_)
  refine T21 K _ _ (fun y hy => by simp [Nsum, pt_zero hy]) (fun y => ?_)
  refine T21 K _ _ (fun z hz => by simp [Nsum, pt_zero hz]) (fun z => ?_)
  refine T21 K _ _ (fun x' hx' => by simp [Nsum, pt_zero hx']) (fun x' => ?_)
  refine T21 K _ _ (fun y' hy' => by simp [Nsum, pt_zero hy']) (fun y' => ?_)
  refine T21 K _ _ (fun z' hz' => by simp [Nsum, pt_zero hz']) (fun z' => ?_)
  exact le_rfl

/-! ### From words to letters -/

/-- The 3-letter word `(x, y, z)`. -/
def v3 {K : ℕ} (x y z : Fin K) : Fin 3 → Fin K :=
  Fin.cons x (Fin.cons y (Fin.cons z (fun i => Fin.elim0 i) : Fin 1 → Fin K) : Fin 2 → Fin K)

theorem sum_fin3 {β : Type*} [AddCommMonoid β] {K : ℕ} (f : (Fin 3 → Fin K) → β) :
    ∑ v, f v = ∑ x : Fin K, ∑ y : Fin K, ∑ z : Fin K, f (v3 x y z) := by
  rw [BetAvg.sum_cons]; refine sum_congr rfl fun x _ => ?_
  rw [BetAvg.sum_cons]; refine sum_congr rfl fun y _ => ?_
  rw [BetAvg.sum_cons]; refine sum_congr rfl fun z _ => ?_
  rw [Fintype.sum_unique]
  have : (default : Fin 0 → Fin K) = fun i => Fin.elim0 i := Subsingleton.elim _ _
  rw [this]; rfl

theorem wt3 (P : ℕ → ℝ) {K : ℕ} (x y z : Fin K) : wt P (v3 x y z) = P x * P y * P z := by
  unfold v3; rw [wt_cons, wt_cons, wt_cons]; simp [wt]; ring

theorem Ew4 {K : ℕ} (a x y z : Fin K) :
    Ew (Fin.cons a (v3 x y z) : Fin 4 → Fin K) 0 = a ∧
    Ew (Fin.cons a (v3 x y z) : Fin 4 → Fin K) 1 = (a : ℕ) + x ∧
    Ew (Fin.cons a (v3 x y z) : Fin 4 → Fin K) 2 = (a : ℕ) + x + y ∧
    Ew (Fin.cons a (v3 x y z) : Fin 4 → Fin K) 3 = (a : ℕ) + x + y + z := by
  unfold v3
  refine ⟨Ew_cons_zero _ _, ?_, ?_, ?_⟩
  · show Ew _ (0 + 1) = _
    rw [Ew_cons_succ, Ew_cons_zero]
  · show Ew _ (1 + 1) = _
    rw [Ew_cons_succ]; show _ + Ew _ (0 + 1) = _
    rw [Ew_cons_succ, Ew_cons_zero]; ring
  · show Ew _ (2 + 1) = _
    rw [Ew_cons_succ]; show _ + Ew _ (1 + 1) = _
    rw [Ew_cons_succ]; show _ + (_ + Ew _ (0 + 1)) = _
    rw [Ew_cons_succ, Ew_cons_zero]; ring

theorem Yh4 (h₀ : ℕ) {K : ℕ} (a x y z : Fin K) :
    Yh (Ew (Fin.cons a (v3 x y z) : Fin 4 → Fin K)) 4 (h₀ : ℤ)
      = ((h₀ ^ (a : ℕ) + 3 * h₀ ^ ((a : ℕ) + x) + 9 * h₀ ^ ((a : ℕ) + x + y)
          + 27 * h₀ ^ ((a : ℕ) + x + y + z) : ℕ) : ℤ) := by
  obtain ⟨e0, e1, e2, e3⟩ := Ew4 a x y z
  simp only [Yh, sum_range_succ, sum_range_zero, e0, e1, e2, e3]; push_cast; ring

theorem Ydh3 (h₀ : ℕ) {K : ℕ} (a x y z : Fin K) :
    Ydh (Ew (Fin.cons a (v3 x y z) : Fin 4 → Fin K)) 3 (h₀ : ℤ)
      = (((a : ℕ) * h₀ ^ ((a : ℕ) - 1) + 3 * ((a : ℕ) + x) * h₀ ^ ((a : ℕ) + x - 1)
          + 9 * ((a : ℕ) + x + y) * h₀ ^ ((a : ℕ) + x + y - 1) : ℕ) : ℤ) := by
  obtain ⟨e0, e1, e2, e3⟩ := Ew4 a x y z
  simp only [Ydh, sum_range_succ, sum_range_zero, e0, e1, e2]; push_cast; ring

theorem dvd_cast_sub (n A B : ℕ) : ((n : ℤ) ∣ (A : ℤ) - (B : ℤ)) ↔ A % n = B % n := by
  rw [← Nat.modEq_iff_dvd]; unfold Nat.ModEq; exact eq_comm

theorem charged3 (h₀ : ℕ) {K : ℕ} (a b x y z x' y' z' : Fin K) :
    charged a b (v3 x y z) (v3 x' y' z') (h₀ : ℤ) ↔
      sigN h₀ a x y z = sigN h₀ b x' y' z' := by
  unfold charged Qblk Dblk Dh
  rw [Yh4, Yh4, Ydh3, Ydh3, show (3 : ℤ) ^ 3 = ((27 : ℕ) : ℤ) by norm_num,
    show (3 : ℤ) ^ (3 + 1) = ((81 : ℕ) : ℤ) by norm_num, dvd_cast_sub, dvd_cast_sub]
  simp only [sigN, Prod.mk.injEq]
  exact and_comm

/-- Rounded-up table weights. -/
noncomputable def Qw (a : ℕ) : ℝ := (pt a : ℝ) / 10 ^ 15

theorem Qw_nonneg (a : ℕ) : 0 ≤ Qw a := by unfold Qw; positivity

theorem wch_eq (h₀ K : ℕ) :
    wch Qw K 3 (h₀ : ℤ) =
      ((∑ a ∈ range K, ∑ b ∈ range K, ∑ x ∈ range K, ∑ y ∈ range K, ∑ z ∈ range K,
        ∑ x' ∈ range K, ∑ y' ∈ range K, ∑ z' ∈ range K, Nsum h₀ a b x y z x' y' z' : ℕ) : ℝ) / 10 ^ 120 := by
  unfold wch
  simp only [Nat.cast_sum, Finset.sum_div, Finset.sum_range]
  simp only [sum_fin3]
  refine sum_congr rfl fun a _ => sum_congr rfl fun b _ => sum_congr rfl fun x _ => sum_congr rfl fun y _ =>
    sum_congr rfl fun z _ => sum_congr rfl fun x' _ => sum_congr rfl fun y' _ => sum_congr rfl fun z' _ => ?_
  rw [wt3, wt3]
  unfold Nsum
  by_cases H : (a : ℕ) ≠ b ∧ sigN h₀ a x y z = sigN h₀ b x' y' z'
  · have H' : a ≠ b ∧ charged a b (v3 x y z) (v3 x' y' z') (h₀ : ℤ) :=
      ⟨fun e => H.1 (by rw [e]), (charged3 h₀ a b x y z x' y' z').mpr H.2⟩
    rw [if_pos H', if_pos H]; push_cast; unfold Qw; ring
  · have H' : ¬ (a ≠ b ∧ charged a b (v3 x y z) (v3 x' y' z') (h₀ : ℤ)) := fun hh =>
      H ⟨Fin.val_ne_of_ne hh.1, (charged3 h₀ a b x y z x' y' z').mp hh.2⟩
    rw [if_neg H', if_neg H]; simp

theorem wch_mono (P Q : ℕ → ℝ) (hP : ∀ a, 0 ≤ P a) (hle : ∀ a, P a ≤ Q a) (K c : ℕ) (h : ℤ) :
    wch P K c h ≤ wch Q K c h := by
  have hQ : ∀ a, 0 ≤ Q a := fun a => (hP a).trans (hle a)
  have hw : ∀ (v : Fin c → Fin K), wt P v ≤ wt Q v := fun v =>
    Finset.prod_le_prod₀ (fun i _ => hP _) (fun i _ => hle _)
  unfold wch
  refine sum_le_sum fun a _ => sum_le_sum fun b _ => sum_le_sum fun v _ => sum_le_sum fun v' _ => ?_
  split_ifs
  · exact mul_le_mul (mul_le_mul (hle _) (hw v) (BetThmA.wt_nonneg P hP v) (hQ _))
      (mul_le_mul (hle _) (hw v') (BetThmA.wt_nonneg P hP v') (hQ _))
      (mul_nonneg (hP _) (BetThmA.wt_nonneg P hP v')) (mul_nonneg (hQ _) (BetThmA.wt_nonneg Q hQ v))
  · exact le_rfl

/-! ### Per-letter rounding -/

theorem pt_0 : pt 0 = 0 := by rfl
theorem pt_1 : pt 1 = 498000000000000 := by rfl
theorem pt_2 : pt 2 = 249996000000000 := by rfl
theorem pt_3 : pt 3 = 125497992000000 := by rfl
theorem pt_4 : pt 4 = 62999991984000 := by rfl
theorem pt_5 : pt 5 = 31625995975968 := by rfl
theorem pt_6 : pt 6 = 15876249979936 := by rfl
theorem pt_7 : pt 7 = 7969877489928 := by rfl
theorem pt_8 : pt 8 = 4000878499944 := by rfl
theorem pt_9 : pt 9 = 2008441006972 := by rfl
theorem pt_10 : pt 10 = 1008237385500 := by rfl
theorem pt_11 : pt 11 = 506135167521 := by rfl
theorem pt_12 : pt 12 = 254079854096 := by rfl
theorem pt_13 : pt 13 = 127548086756 := by rfl
theorem pt_14 : pt 14 = 64029139552 := by rfl
theorem pt_15 : pt 15 = 32142628055 := by rfl
theorem pt_16 : pt 16 = 16135599284 := by rfl
theorem pt_17 : pt 17 = 8100070841 := by rfl
theorem pt_18 : pt 18 = 4066235562 := by rfl
theorem pt_19 : pt 19 = 2041250253 := by rfl
theorem pt_20 : pt 20 = 1024707627 := by rfl

theorem Pgeo_le_Qw (a : ℕ) : (if a ≤ 20 then Pgeo (251 / 500) a else 0) ≤ Qw a := by
  split_ifs with ha
  · interval_cases a <;> simp only [Qw, pt_0, pt_1, pt_2, pt_3, pt_4, pt_5, pt_6, pt_7, pt_8, pt_9, pt_10, pt_11, pt_12, pt_13, pt_14, pt_15, pt_16, pt_17, pt_18, pt_19, pt_20] <;> norm_num [Pgeo]
  · exact Qw_nonneg a

/-! ### Assembling the kernel chunks -/

theorem K1_2 : ∀ a < 21, K1c 2 a = true := by
  intro a ha; interval_cases a
  exacts [K1_2_0, K1_2_1, K1_2_2, K1_2_3, K1_2_4, K1_2_5, K1_2_6, K1_2_7, K1_2_8, K1_2_9, K1_2_10, K1_2_11, K1_2_12, K1_2_13, K1_2_14, K1_2_15, K1_2_16, K1_2_17, K1_2_18, K1_2_19, K1_2_20]

theorem K3_2 : ∀ j < 27, K3c 2 j = true := by
  intro j hj; interval_cases j
  exacts [K3_2_0, K3_2_1, K3_2_2, K3_2_3, K3_2_4, K3_2_5, K3_2_6, K3_2_7, K3_2_8, K3_2_9, K3_2_10, K3_2_11, K3_2_12, K3_2_13, K3_2_14, K3_2_15, K3_2_16, K3_2_17, K3_2_18, K3_2_19, K3_2_20, K3_2_21, K3_2_22, K3_2_23, K3_2_24, K3_2_25, K3_2_26]

theorem K1_11 : ∀ a < 21, K1c 11 a = true := by
  intro a ha; interval_cases a
  exacts [K1_11_0, K1_11_1, K1_11_2, K1_11_3, K1_11_4, K1_11_5, K1_11_6, K1_11_7, K1_11_8, K1_11_9, K1_11_10, K1_11_11, K1_11_12, K1_11_13, K1_11_14, K1_11_15, K1_11_16, K1_11_17, K1_11_18, K1_11_19, K1_11_20]

theorem K3_11 : ∀ j < 27, K3c 11 j = true := by
  intro j hj; interval_cases j
  exacts [K3_11_0, K3_11_1, K3_11_2, K3_11_3, K3_11_4, K3_11_5, K3_11_6, K3_11_7, K3_11_8, K3_11_9, K3_11_10, K3_11_11, K3_11_12, K3_11_13, K3_11_14, K3_11_15, K3_11_16, K3_11_17, K3_11_18, K3_11_19, K3_11_20, K3_11_21, K3_11_22, K3_11_23, K3_11_24, K3_11_25, K3_11_26]

theorem K1_20 : ∀ a < 21, K1c 20 a = true := by
  intro a ha; interval_cases a
  exacts [K1_20_0, K1_20_1, K1_20_2, K1_20_3, K1_20_4, K1_20_5, K1_20_6, K1_20_7, K1_20_8, K1_20_9, K1_20_10, K1_20_11, K1_20_12, K1_20_13, K1_20_14, K1_20_15, K1_20_16, K1_20_17, K1_20_18, K1_20_19, K1_20_20]

theorem K3_20 : ∀ j < 27, K3c 20 j = true := by
  intro j hj; interval_cases j
  exacts [K3_20_0, K3_20_1, K3_20_2, K3_20_3, K3_20_4, K3_20_5, K3_20_6, K3_20_7, K3_20_8, K3_20_9, K3_20_10, K3_20_11, K3_20_12, K3_20_13, K3_20_14, K3_20_15, K3_20_16, K3_20_17, K3_20_18, K3_20_19, K3_20_20, K3_20_21, K3_20_22, K3_20_23, K3_20_24, K3_20_25, K3_20_26]

/-! ### The certificate -/

theorem wch_bound_of (hK1 : ∀ a < 21, K1c h₀ a = true) (hK2 : K2b h₀ = true) (hK3 : ∀ j < 27, K3c h₀ j = true) (hK4 : TOTN h₀ ≤ Tbd)
    (K : ℕ) : wch (Pgeo (251 / 500)) K 3 (h₀ : ℤ) ≤ (Tbd : ℝ) / 10 ^ 120 + 8 * (251 / 500 : ℝ) ^ 20 := by
  have h1 := wch_geo_trunc (θ := 251 / 500) (by norm_num) (by norm_num) 20 K (h₀ : ℤ)
  have hP' : ∀ a, 0 ≤ (fun a => if a ≤ 20 then Pgeo (251 / 500 : ℝ) a else 0) a := fun a => by
    simp only; split_ifs
    · exact Pgeo_nonneg (by norm_num) (by norm_num) a
    · exact le_rfl
  have h2 := wch_mono _ Qw hP' Pgeo_le_Qw K 3 (h₀ : ℤ)
  have h3 : wch Qw K 3 (h₀ : ℤ) ≤ (Tbd : ℝ) / 10 ^ 120 := by
    rw [wch_eq]
    have := (nat_trunc (h₀ := h₀) K).trans ((nat_total hK1 hK2 hK3).le.trans hK4)
    gcongr
  linarith

theorem wch_bound (h₀ : ℕ) (hh : h₀ = 2 ∨ h₀ = 11 ∨ h₀ = 20) (K : ℕ) :
    wch (Pgeo (251 / 500)) K 3 (h₀ : ℤ) ≤ (Tbd : ℝ) / 10 ^ 120 + 8 * (251 / 500 : ℝ) ^ 20 := by
  rcases hh with rfl | rfl | rfl
  · exact wch_bound_of K1_2 K2_2 K3_2 K4_2 K
  · exact wch_bound_of K1_11 K2_11 K3_11 K4_11 K
  · exact wch_bound_of K1_20 K2_20 K3_20 K4_20 K

/-- The certified margin. -/
noncomputable def δ : ℝ := 4 / 751 - 81 * ((Tbd : ℝ) / 10 ^ 120 + 8 * (251 / 500 : ℝ) ^ 20)

theorem δ_pos : 0 < δ := by unfold δ Tbd; norm_num

/-- **Coarse Theorem A_4 at θ = 251/500 (finite letters).** On each coset `h ≡ 2, 11, 20 (mod 27)`
(i.e. `g = h⁻¹ ≡ 5 (mod 9)`), for every letter truncation `K` and every level `m ≥ 3`, the coset average of the
h-law collision energy `QH (Pgeo (251/500)) K m` is at most `3^6 / δ`. -/
theorem thmAr_502 (h₀ : ℕ) (hh : h₀ = 2 ∨ h₀ = 11 ∨ h₀ = 20) (K m : ℕ) (hm : 3 ≤ m) :
    SB 3 (h₀ : ℤ) (QH (Pgeo (251 / 500)) K m) m / 3 ^ (m - 3) ≤ 3 ^ 6 / δ := by
  have hw := wch_bound h₀ hh K
  have hS := S2_le (θ := (251 / 500 : ℝ)) (by norm_num) (by norm_num) K
  have hδ := δ_pos
  have hh0 : (h₀ : ℤ) % 3 = 2 := by rcases hh with rfl | rfl | rfl <;> norm_num
  have hkey : 3 * (∑ a : Fin K, Pgeo (251 / 500) a ^ 2) + 3 ^ (3 + 1) * wch (Pgeo (251 / 500)) K 3 (h₀ : ℤ)
      ≤ 1 - δ := by
    unfold δ; norm_num at hS ⊢; linarith
  have ht := thmAr_finite (Pgeo (251 / 500)) (Pgeo_nonneg (by norm_num) (by norm_num)) K
    (mass_le (by norm_num) (by norm_num) K) (by norm_num : 1 ≤ 3) hh0 (by linarith) m hm
  refine ht.trans ?_
  have : δ ≤ 1 - 3 * (∑ a : Fin K, Pgeo (251 / 500) a ^ 2) - 3 ^ (3 + 1) * wch (Pgeo (251 / 500)) K 3 (h₀ : ℤ) := by
    linarith
  exact div_le_div_of_nonneg_left (by norm_num) hδ this

end BetArCert
