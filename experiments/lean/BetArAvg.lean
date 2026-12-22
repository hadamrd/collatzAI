import BetArBlock
import BetThmA

/-!
# Coarse Theorem A_r, steps R3–R4: the coset recursion and its bound (finite letters)

Coset `B = {h ≡ h₀ (mod 3^c)}` of the minus half (`c ≥ 1`, `h₀ ≡ 2 mod 3`); r = c + 1 is the block length.

* `SB c h₀ f M = Σ_{x < 3^M, x ∈ B} f x`; `SB_fibre`: for `f` a function of `h mod 3^M`, `M ≥ c`, `SB f (M+j) = 3^j SB f M`.
* `Qblk`, `charged` : the coarse charge of a pair of r-blocks `(a·v, b·v')` on B:
  `3^c ∣ Y'_{a·v}(h₀) − Y'_{b·v'}(h₀)` (first c exponents) and `3^{c+1} ∣ Y_{a·v}(h₀) − Y_{b·v'}(h₀)`.
* `SB_col_nonch` : a non-charged pair of words collides at level `c+t+1` on at most `3^c` residues of B (BetArPoly).
* `SB_Bk_ch` : a charged block pair contributes at most `3^{c+1} SB(Q_t)/3^t` (BetArBlock.Bk_le + fibres).
* `SBQ_rec` : `S_{c+t+1} ≤ 9ΣP²·S_{c+t} + 3^{c+t+1}(w_ch·3^{c+1}S_t/3^t + 3^c)` for `t ≥ c`, with `S_m = SB(Q_m)`.
* `lag_bounded` : `x_{c+t+1} ≤ A x_{c+t} + B x_t + C` (t ≥ c), `A + B < 1` ⇒ bounded.
* **`thmAr_finite`** : with `x_m = S_m / 3^{m−c}` the average of `Q_m` over B mod `3^m`, if
  `ρ = 3ΣP² + 3^{c+1} w_ch < 1` then `x_m ≤ 3^{2c}/(1−ρ)` for every `m ≥ c`.
-/

open Finset BetT1 BetAvg BetArPoly BetArBlock

namespace BetArAvg

/-- Sum of `f` over the coset `h ≡ h₀ (mod 3^c)` mod `3^M`. -/
noncomputable def SB (c : ℕ) (h₀ : ℤ) (f : ℤ → ℝ) (M : ℕ) : ℝ :=
  ∑ x ∈ range (3 ^ M), if (3 : ℤ) ^ c ∣ (x : ℤ) - h₀ then f x else 0

variable {c : ℕ} {h₀ : ℤ}

theorem SB_mono {f g : ℤ → ℝ} (M : ℕ) (hfg : ∀ x : ℕ, (3 : ℤ) ^ c ∣ (x : ℤ) - h₀ → f x ≤ g x) :
    SB c h₀ f M ≤ SB c h₀ g M := by
  unfold SB
  refine Finset.sum_le_sum (fun x _ => ?_)
  split_ifs with hx
  · exact hfg x hx
  · exact le_refl _

theorem SB_congr {f g : ℤ → ℝ} (M : ℕ) (hfg : ∀ x : ℕ, (3 : ℤ) ^ c ∣ (x : ℤ) - h₀ → f x = g x) :
    SB c h₀ f M = SB c h₀ g M :=
  le_antisymm (SB_mono M (fun x hx => (hfg x hx).le)) (SB_mono M (fun x hx => (hfg x hx).ge))

theorem SB_add (f g : ℤ → ℝ) (M : ℕ) : SB c h₀ (fun h => f h + g h) M = SB c h₀ f M + SB c h₀ g M := by
  unfold SB; rw [← Finset.sum_add_distrib]
  refine Finset.sum_congr rfl (fun x _ => ?_); split_ifs <;> simp

theorem SB_mul (a : ℝ) (f : ℤ → ℝ) (M : ℕ) : SB c h₀ (fun h => a * f h) M = a * SB c h₀ f M := by
  unfold SB; rw [Finset.mul_sum]
  refine Finset.sum_congr rfl (fun x _ => ?_); split_ifs <;> simp

theorem SB_sum {ι : Type*} (s : Finset ι) (f : ι → ℤ → ℝ) (M : ℕ) :
    SB c h₀ (fun h => ∑ i ∈ s, f i h) M = ∑ i ∈ s, SB c h₀ (f i) M := by
  unfold SB; rw [Finset.sum_comm]
  refine Finset.sum_congr rfl (fun x _ => ?_); split_ifs <;> simp

theorem SB_nonneg {f : ℤ → ℝ} (M : ℕ) (hf : ∀ h, 0 ≤ f h) : 0 ≤ SB c h₀ f M := by
  unfold SB; exact Finset.sum_nonneg (fun x _ => by split_ifs <;> simp [hf])

theorem SB_ite (p : Prop) [Decidable p] (f : ℤ → ℝ) (M : ℕ) :
    SB c h₀ (fun h => if p then 0 else f h) M = if p then 0 else SB c h₀ f M := by
  split_ifs
  · unfold SB; simp
  · rfl

theorem SB_succ {f : ℤ → ℝ} {M : ℕ} (hcM : c ≤ M) (hf : ∀ h, f h = f (h % 3 ^ M)) :
    SB c h₀ f (M + 1) = 3 * SB c h₀ f M := by
  unfold SB
  set N := 3 ^ M
  have hN : 3 ^ (M + 1) = N + N + N := by rw [pow_succ]; ring
  have hNz : ((N : ℕ) : ℤ) = (3 : ℤ) ^ M := by simp [N]
  have hcN : (3 : ℤ) ^ c ∣ ((N : ℕ) : ℤ) := by rw [hNz]; exact pow_dvd_pow 3 hcM
  have hshift : ∀ x : ℕ, (if (3 : ℤ) ^ c ∣ ((N + x : ℕ) : ℤ) - h₀ then f ((N + x : ℕ) : ℤ) else 0)
      = if (3 : ℤ) ^ c ∣ (x : ℤ) - h₀ then f x else 0 := by
    intro x
    have h1 : (3 : ℤ) ^ c ∣ ((N + x : ℕ) : ℤ) - h₀ ↔ (3 : ℤ) ^ c ∣ (x : ℤ) - h₀ := by
      push_cast
      rw [show ((N : ℕ) : ℤ) + (x : ℤ) - h₀ = ((N : ℕ) : ℤ) + ((x : ℤ) - h₀) by ring]
      exact ⟨fun h => by have := dvd_sub h hcN; simpa using this, fun h => dvd_add hcN h⟩
    have h2 : f ((N + x : ℕ) : ℤ) = f x := by
      rw [hf ((N + x : ℕ) : ℤ), hf (x : ℤ)]
      congr 1
      push_cast
      rw [← hNz, show ((N : ℕ) : ℤ) + (x : ℤ) = (x : ℤ) + ((N : ℕ) : ℤ) * 1 by ring,
        Int.add_mul_emod_self_left]
    by_cases hc : (3 : ℤ) ^ c ∣ (x : ℤ) - h₀
    · rw [if_pos (h1.mpr hc), if_pos hc, h2]
    · rw [if_neg (mt h1.mp hc), if_neg hc]
  rw [hN, Finset.sum_range_add, Finset.sum_range_add]
  have e1 := Finset.sum_congr rfl (fun x (_ : x ∈ range N) => hshift x)
  have e2 : ∑ x ∈ range N, (if (3 : ℤ) ^ c ∣ ((N + N + x : ℕ) : ℤ) - h₀ then f ((N + N + x : ℕ) : ℤ) else 0)
      = ∑ x ∈ range N, (if (3 : ℤ) ^ c ∣ (x : ℤ) - h₀ then f x else 0) := by
    refine Finset.sum_congr rfl (fun x _ => ?_)
    rw [show N + N + x = N + (N + x) by ring, hshift (N + x), hshift x]
  rw [e1, e2]; ring

/-- **Coset fibre lemma.** -/
theorem SB_fibre {f : ℤ → ℝ} {M : ℕ} (hcM : c ≤ M) (hf : ∀ h, f h = f (h % 3 ^ M)) :
    ∀ j : ℕ, SB c h₀ f (M + j) = 3 ^ j * SB c h₀ f M := by
  intro j
  induction j with
  | zero => simp
  | succ j ih =>
    rw [← add_assoc, SB_succ (by omega) (BetAvg2.mod_up (by omega) hf), ih]; ring

theorem SB_one_base : SB c h₀ (fun _ => 1) c ≤ 1 := by
  unfold SB
  rw [← Finset.sum_filter, Finset.sum_const, nsmul_eq_mul, mul_one]
  have : ((range (3 ^ c)).filter (fun x : ℕ => (3 : ℤ) ^ c ∣ (x : ℤ) - h₀)).card ≤ 1 := by
    rw [Finset.card_le_one]
    intro x hx y hy
    simp only [Finset.mem_filter, Finset.mem_range] at hx hy
    have hd : (3 : ℤ) ^ c ∣ (x : ℤ) - y := by
      have := dvd_sub hx.2 hy.2; rwa [sub_sub_sub_cancel_right] at this
    have hx' : (x : ℤ) < 3 ^ c := by exact_mod_cast hx.1
    have hy' : (y : ℤ) < 3 ^ c := by exact_mod_cast hy.1
    have habs : |(x : ℤ) - y| < (3 : ℤ) ^ c := abs_sub_lt_iff.mpr ⟨by linarith [Int.natCast_nonneg y],
      by linarith [Int.natCast_nonneg x]⟩
    have := Int.eq_zero_of_abs_lt_dvd hd habs
    exact_mod_cast (show (x : ℤ) = y by linarith)
  exact_mod_cast this

/-- The coset has at most `3^j` residues mod `3^{c+j}`. -/
theorem SB_one (j : ℕ) : SB c h₀ (fun _ => 1) (c + j) ≤ 3 ^ j := by
  rw [SB_fibre le_rfl (fun _ => rfl) j]
  have := SB_one_base (c := c) (h₀ := h₀)
  have h3 : (0 : ℝ) ≤ 3 ^ j := by positivity
  nlinarith

theorem mem_minus (hc : 1 ≤ c) (hh0 : h₀ % 3 = 2) {x : ℤ} (hx : (3 : ℤ) ^ c ∣ x - h₀) : x % 3 = 2 := by
  have : (3 : ℤ) ∣ x - h₀ := dvd_trans (dvd_pow_self 3 (by omega)) hx
  omega

theorem exists_val (Q : ℤ) : ∀ c : ℕ, ¬ (3 : ℤ) ^ c ∣ Q → ∃ k < c, ∃ V : ℤ, Q = 3 ^ k * V ∧ ¬ (3 : ℤ) ∣ V := by
  intro c
  induction c generalizing Q with
  | zero => intro h; exact absurd (by simp) h
  | succ c ih =>
    intro h
    by_cases h3 : (3 : ℤ) ∣ Q
    · obtain ⟨Q', rfl⟩ := h3
      have hQ' : ¬ (3 : ℤ) ^ c ∣ Q' := fun hd => h (by rw [pow_succ, mul_comm]; exact mul_dvd_mul_left 3 hd)
      obtain ⟨k, hk, V, hV, hV3⟩ := ih Q' hQ'
      exact ⟨k + 1, by omega, V, by rw [hV, pow_succ]; ring, hV3⟩
    · exact ⟨0, by omega, Q, by ring, h3⟩

/-! ### The coarse charge -/

/-- Derivative difference of two r-blocks at `h₀` (first `c` exponents). -/
def Qblk {K : ℕ} (a b : Fin K) (v v' : Fin c → Fin K) (h₀ : ℤ) : ℤ :=
  Ydh (Ew (Fin.cons a v : Fin (c + 1) → Fin K)) c h₀ - Ydh (Ew (Fin.cons b v' : Fin (c + 1) → Fin K)) c h₀

/-- The coarse charge. -/
def charged {K : ℕ} (a b : Fin K) (v v' : Fin c → Fin K) (h₀ : ℤ) : Prop :=
  (3 : ℤ) ^ c ∣ Qblk a b v v' h₀ ∧ (3 : ℤ) ^ (c + 1) ∣ Dblk a b v v' h₀

instance {K : ℕ} (a b : Fin K) (v v' : Fin c → Fin K) (h₀ : ℤ) : Decidable (charged a b v v' h₀) := by
  unfold charged; infer_instance

theorem Ydh_full {t K : ℕ} (a : Fin K) (v : Fin c → Fin K) (τ : Fin t → Fin K) (h₀ : ℤ) :
    Ydh (Ew (Fin.cons a (Fin.append v τ) : Fin (c + t + 1) → Fin K)) c h₀ =
      Ydh (Ew (Fin.cons a v : Fin (c + 1) → Fin K)) c h₀ := by
  unfold Ydh
  refine sum_congr rfl (fun i hi => ?_)
  rw [Ew_full_lt a v τ (by simp at hi; omega)]

theorem Qfull_dvd_iff {t K : ℕ} (a b : Fin K) (v v' : Fin c → Fin K) (τ τ' : Fin t → Fin K) (h₀ : ℤ) :
    (3 : ℤ) ^ c ∣ Ydh (Ew (Fin.cons a (Fin.append v τ) : Fin (c + t + 1) → Fin K)) (c + t + 1) h₀
        - Ydh (Ew (Fin.cons b (Fin.append v' τ') : Fin (c + t + 1) → Fin K)) (c + t + 1) h₀
      ↔ (3 : ℤ) ^ c ∣ Qblk a b v v' h₀ := by
  rw [BetCS.dvd_iff_cast, BetCS.dvd_iff_cast]
  push_cast
  rw [Ydh_trunc _ (by omega : c ≤ c + t + 1), Ydh_trunc _ (by omega : c ≤ c + t + 1), Ydh_full, Ydh_full]
  unfold Qblk; push_cast; rfl

theorem sum_col_card {M : ℕ} {E F : ℕ → ℕ} :
    (∑ x ∈ range (3 ^ M), if (3 : ℤ) ^ c ∣ (x : ℤ) - h₀ then
        (if (3 : ℤ) ^ M ∣ Dh E F M x then (1 : ℝ) else 0) else 0)
      = (((range (3 ^ M)).filter (fun x : ℕ => (3 : ℤ) ^ c ∣ (x : ℤ) - h₀ ∧
          (3 : ℤ) ^ M ∣ Dh E F M x)).card : ℝ) := by
  rw [Finset.card_filter]; push_cast
  refine sum_congr rfl (fun x _ => ?_)
  by_cases h1 : (3 : ℤ) ^ c ∣ (x : ℤ) - h₀ <;> by_cases h2 : (3 : ℤ) ^ M ∣ Dh E F M x <;> simp [h1, h2]

/-- **Non-charged pairs: at most `3^c` colliding residues of the coset.** -/
theorem SB_col_nonch {t K : ℕ} (hc : 1 ≤ c) (a b : Fin K) (v v' : Fin c → Fin K)
    (hch : ¬ charged a b v v' h₀) (τ τ' : Fin t → Fin K) :
    SB c h₀ (fun h => col (Fin.cons a (Fin.append v τ) : Fin (c + t + 1) → Fin K)
      (Fin.cons b (Fin.append v' τ')) h) (c + t + 1) ≤ 3 ^ c := by
  set E := Ew (Fin.cons a (Fin.append v τ) : Fin (c + t + 1) → Fin K)
  set F := Ew (Fin.cons b (Fin.append v' τ') : Fin (c + t + 1) → Fin K)
  unfold SB col
  rw [sum_col_card]
  by_cases hQ : (3 : ℤ) ^ c ∣ Qblk a b v v' h₀
  · have hD : ¬ (3 : ℤ) ^ (c + 1) ∣ Dblk a b v v' h₀ := fun hd => hch ⟨hQ, hd⟩
    have hD' : ¬ (3 : ℤ) ^ (c + 1) ∣ Dh E F (c + t + 1) h₀ := by
      intro hd; apply hD
      have e := Dh_full a b v v' τ τ' h₀
      have : (3 : ℤ) ^ (c + 1) ∣ Dh E F (c + t + 1) h₀ - 3 ^ (c + 1) *
          (h₀ ^ ((a : ℕ) + Etot v) * Yh (Ew τ) t h₀ - h₀ ^ ((b : ℕ) + Etot v') * Yh (Ew τ') t h₀) :=
        dvd_sub hd (dvd_mul_right _ _)
      rw [e] at this; simpa using this
    have hQf := (Qfull_dvd_iff a b v v' τ τ' h₀).mpr hQ
    rw [Finset.card_eq_zero.mpr]
    · simp
    · rw [Finset.filter_eq_empty_iff]
      intro x _ hx
      exact coarse_no_collision E F (c + t + 1) c (c + t + 1) hc (by omega) hx.1 hQf hD' hx.2
  · have hQf : ¬ (3 : ℤ) ^ c ∣ Ydh E (c + t + 1) h₀ - Ydh F (c + t + 1) h₀ :=
      fun hd => hQ ((Qfull_dvd_iff a b v v' τ τ' h₀).mp hd)
    obtain ⟨k, hk, V, hV, hV3⟩ := exists_val _ c hQf
    have hcard := coarse_card E F (c + t + 1) c k (c + t + 1) hk (by omega) hV hV3
    have hle : 3 ^ k ≤ 3 ^ c := Nat.pow_le_pow_right (by norm_num) hk.le
    exact_mod_cast hcard.trans hle

/-- **Charged pairs: Cauchy–Schwarz plus fibres.** -/
theorem SB_Bk_ch (P : ℕ → ℝ) (hP : ∀ a, 0 ≤ P a) {t K : ℕ} (hc : 1 ≤ c) (hh0 : h₀ % 3 = 2) (hct : c ≤ t)
    (a b : Fin K) (v v' : Fin c → Fin K) :
    SB c h₀ (Bk P t a b v v') (c + t + 1) ≤ 3 ^ (c + 1) * SB c h₀ (QH P K t) t / 3 ^ t := by
  calc SB c h₀ (Bk P t a b v v') (c + t + 1) ≤ SB c h₀ (fun h => (1 / 3 ^ t) * QH P K t h) (c + t + 1) :=
        SB_mono _ (fun x hx => by
          have := Bk_le P hP t a b v v' (mem_minus hc hh0 hx)
          rw [one_div_mul_eq_div]; exact this)
    _ = (1 / 3 ^ t) * SB c h₀ (QH P K t) (t + (c + 1)) := by rw [SB_mul, show c + t + 1 = t + (c + 1) by ring]
    _ = 3 ^ (c + 1) * SB c h₀ (QH P K t) t / 3 ^ t := by
        rw [SB_fibre hct (BetAvg2.QH_mod P K t) (c + 1)]; ring

/-- Non-charged block pair, summed over tails. -/
theorem SB_Bk_nonch (P : ℕ → ℝ) (hP : ∀ a, 0 ≤ P a) {t K : ℕ} (hc : 1 ≤ c) (a b : Fin K)
    (v v' : Fin c → Fin K) (hch : ¬ charged a b v v' h₀) :
    SB c h₀ (Bk P t a b v v') (c + t + 1) ≤ 3 ^ c * ((∑ a : Fin K, P a) ^ t) ^ 2 := by
  have hBk : SB c h₀ (Bk P t a b v v') (c + t + 1) = ∑ τ : Fin t → Fin K, ∑ τ' : Fin t → Fin K,
      wt P τ * wt P τ' * SB c h₀ (fun h => col (Fin.cons a (Fin.append v τ) : Fin (c + t + 1) → Fin K)
        (Fin.cons b (Fin.append v' τ')) h) (c + t + 1) := by
    unfold Bk
    rw [SB_sum]
    refine Finset.sum_congr rfl (fun τ _ => ?_)
    rw [SB_sum]
    refine Finset.sum_congr rfl (fun τ' _ => ?_)
    rw [SB_mul]
  rw [hBk, ← BetThmA.mass P K t, sq, Finset.sum_mul_sum, Finset.mul_sum]
  refine Finset.sum_le_sum (fun τ _ => ?_)
  rw [Finset.mul_sum]
  refine Finset.sum_le_sum (fun τ' _ => ?_)
  have hw := mul_nonneg (BetThmA.wt_nonneg P hP τ) (BetThmA.wt_nonneg P hP τ')
  have := SB_col_nonch hc a b v v' hch τ τ'
  nlinarith

/-- Weight of charged r-block pairs with distinct first letters. -/
noncomputable def wch (P : ℕ → ℝ) (K c : ℕ) (h₀ : ℤ) : ℝ :=
  ∑ a : Fin K, ∑ b : Fin K, ∑ v : Fin c → Fin K, ∑ v' : Fin c → Fin K,
    if a ≠ b ∧ charged a b v v' h₀ then (P a * wt P v) * (P b * wt P v') else 0

theorem wch_nonneg (P : ℕ → ℝ) (hP : ∀ a, 0 ≤ P a) (K c : ℕ) (h₀ : ℤ) : 0 ≤ wch P K c h₀ := by
  unfold wch
  exact Finset.sum_nonneg (fun a _ => Finset.sum_nonneg (fun b _ => Finset.sum_nonneg (fun v _ =>
    Finset.sum_nonneg (fun v' _ => by
      split_ifs
      · exact mul_nonneg (mul_nonneg (hP _) (BetThmA.wt_nonneg P hP _))
          (mul_nonneg (hP _) (BetThmA.wt_nonneg P hP _))
      · exact le_refl _))))

theorem mass_blocks (P : ℕ → ℝ) (K c : ℕ) :
    ∑ a : Fin K, ∑ b : Fin K, ∑ v : Fin c → Fin K, ∑ v' : Fin c → Fin K, (P a * wt P v) * (P b * wt P v')
      = ((∑ a : Fin K, P a) ^ (c + 1)) ^ 2 := by
  have hv := BetThmA.mass P K c
  have e : ∀ a b : Fin K, ∑ v : Fin c → Fin K, ∑ v' : Fin c → Fin K, (P a * wt P v) * (P b * wt P v')
      = P a * P b * (∑ v : Fin c → Fin K, wt P v) ^ 2 := by
    intro a b
    rw [sq, Finset.sum_mul_sum, Finset.mul_sum]
    refine sum_congr rfl (fun v _ => ?_); rw [Finset.mul_sum]
    refine sum_congr rfl (fun v' _ => ?_); ring
  simp only [e, hv]
  simp only [← Finset.sum_mul, ← Finset.mul_sum]
  ring

/-- **The coset recursion** (finite level, nonnegative sub-probability weights). -/
theorem SBQ_rec (P : ℕ → ℝ) (hP : ∀ a, 0 ≤ P a) (K : ℕ) (hsum : ∑ a : Fin K, P a ≤ 1)
    (hc : 1 ≤ c) (hh0 : h₀ % 3 = 2) (t : ℕ) (hct : c ≤ t) :
    SB c h₀ (QH P K (c + t + 1)) (c + t + 1) ≤ 9 * (∑ a : Fin K, P a ^ 2) * SB c h₀ (QH P K (c + t)) (c + t)
      + 3 ^ (c + t + 1) * (wch P K c h₀ * (3 ^ (c + 1) * SB c h₀ (QH P K t) t / 3 ^ t) + 3 ^ c) := by
  set m := ∑ a : Fin K, P a with hm
  have hm0 : 0 ≤ m := Finset.sum_nonneg (fun a _ => hP a)
  set q := 3 ^ (c + 1) * SB c h₀ (QH P K t) t / 3 ^ t with hq
  have hq0 : 0 ≤ q := by
    have := SB_nonneg (c := c) (h₀ := h₀) t (BetThmA.QH_nonneg P hP K t); positivity
  have h1 : SB c h₀ (QH P K (c + t + 1)) (c + t + 1) = 3 * (∑ a : Fin K, P a ^ 2) *
      SB c h₀ (QH P K (c + t)) (c + t + 1) + SB c h₀ (XH P K (c + t)) (c + t + 1) := by
    rw [SB_congr (c + t + 1) (g := fun h => 3 * (∑ a : Fin K, P a ^ 2) * QH P K (c + t) h
      + XH P K (c + t) h) (fun x hx => QH_succ P K (c + t) (mem_minus hc hh0 hx)), SB_add, SB_mul]
  have h2 : SB c h₀ (QH P K (c + t)) (c + t + 1) = 3 * SB c h₀ (QH P K (c + t)) (c + t) := by
    rw [SB_fibre (by omega) (BetAvg2.QH_mod P K (c + t)) 1]; ring
  have hblk : ∀ (a b : Fin K) (v v' : Fin c → Fin K), (if a = b then (0 : ℝ) else
        (P a * wt P v) * (P b * wt P v') * SB c h₀ (Bk P t a b v v') (c + t + 1))
      ≤ (if a ≠ b ∧ charged a b v v' h₀ then (P a * wt P v) * (P b * wt P v') else 0) * q
        + (P a * wt P v) * (P b * wt P v') * 3 ^ c := by
    intro a b v v'
    have hp : 0 ≤ (P a * wt P v) * (P b * wt P v') :=
      mul_nonneg (mul_nonneg (hP _) (BetThmA.wt_nonneg P hP _)) (mul_nonneg (hP _) (BetThmA.wt_nonneg P hP _))
    have h3c : (0 : ℝ) ≤ 3 ^ c := by positivity
    by_cases hab : a = b
    · rw [if_pos hab, if_neg (fun h => h.1 hab)]; nlinarith
    rw [if_neg hab]
    by_cases hT : charged a b v v' h₀
    · rw [if_pos ⟨hab, hT⟩]
      have := SB_Bk_ch P hP hc hh0 hct a b v v'
      nlinarith
    · rw [if_neg (fun h => hT h.2)]
      have hb := SB_Bk_nonch (t := t) P hP hc a b v v' hT
      have hmn : ((∑ a : Fin K, P a) ^ t) ^ 2 ≤ 1 := by
        rw [← pow_mul]; exact pow_le_one₀ hm0 hsum
      have : SB c h₀ (Bk P t a b v v') (c + t + 1) ≤ 3 ^ c := by nlinarith
      nlinarith
  have h3 : SB c h₀ (XH P K (c + t)) (c + t + 1) ≤ 3 ^ (c + t + 1) * (wch P K c h₀ * q + 3 ^ c) := by
    rw [SB_congr (c + t + 1) (g := fun h => 3 ^ (c + t + 1) * ∑ a : Fin K, ∑ b : Fin K,
      ∑ v : Fin c → Fin K, ∑ v' : Fin c → Fin K,
        (if a = b then 0 else (P a * wt P v) * (P b * wt P v') * Bk P t a b v v' h))
      (fun x _ => by
        rw [XH_blocks]; congr 1
        refine sum_congr rfl (fun a _ => sum_congr rfl (fun b _ => ?_))
        split_ifs <;> simp), SB_mul]
    refine mul_le_mul_of_nonneg_left ?_ (by positivity)
    simp only [SB_sum, SB_ite, SB_mul]
    have hmass : ∑ a : Fin K, ∑ b : Fin K, ∑ v : Fin c → Fin K, ∑ v' : Fin c → Fin K,
        (P a * wt P v) * (P b * wt P v') ≤ 1 := by
      rw [mass_blocks, ← pow_mul]; exact pow_le_one₀ hm0 hsum
    calc _ ≤ ∑ a : Fin K, ∑ b : Fin K, ∑ v : Fin c → Fin K, ∑ v' : Fin c → Fin K,
          ((if a ≠ b ∧ charged a b v v' h₀ then (P a * wt P v) * (P b * wt P v') else 0) * q
            + (P a * wt P v) * (P b * wt P v') * 3 ^ c) :=
          Finset.sum_le_sum (fun a _ => Finset.sum_le_sum (fun b _ =>
            Finset.sum_le_sum (fun v _ => Finset.sum_le_sum (fun v' _ => hblk a b v v'))))
      _ = wch P K c h₀ * q + (∑ a : Fin K, ∑ b : Fin K, ∑ v : Fin c → Fin K, ∑ v' : Fin c → Fin K,
          (P a * wt P v) * (P b * wt P v')) * 3 ^ c := by
          unfold wch
          simp only [Finset.sum_add_distrib, Finset.sum_mul]
      _ ≤ wch P K c h₀ * q + 3 ^ c := by
          have : (0 : ℝ) ≤ 3 ^ c := by positivity
          nlinarith
  rw [h1, h2]
  nlinarith [h3]

/-- Lag recursions with `A + B < 1` stay bounded. -/
theorem lag_bounded (x : ℕ → ℝ) (c : ℕ) (A B C M0 : ℝ) (hA : 0 ≤ A) (hB : 0 ≤ B) (hC : 0 ≤ C)
    (hAB : A + B < 1) (h0 : ∀ j, c ≤ j → j ≤ 2 * c → x j ≤ M0)
    (hrec : ∀ t, c ≤ t → x (c + t + 1) ≤ A * x (c + t) + B * x t + C) :
    ∀ m, c ≤ m → x m ≤ max M0 (C / (1 - A - B)) := by
  set M := max M0 (C / (1 - A - B))
  have hpos : 0 < 1 - A - B := by linarith
  have hCM : C ≤ (1 - A - B) * M := by
    have := mul_le_mul_of_nonneg_left (le_max_right M0 (C / (1 - A - B))) hpos.le
    rwa [mul_div_cancel₀ _ hpos.ne'] at this
  intro m
  induction m using Nat.strong_induction_on with
  | _ m ih =>
    intro hm
    by_cases hm2 : m ≤ 2 * c
    · exact le_trans (h0 m hm hm2) (le_max_left _ _)
    · obtain ⟨t, rfl⟩ : ∃ t, m = c + t + 1 := ⟨m - c - 1, by omega⟩
      have i1 := ih (c + t) (by omega) (by omega)
      have i2 := ih t (by omega) (by omega)
      have := hrec t (by omega)
      nlinarith

theorem QH_le (P : ℕ → ℝ) (hP : ∀ a, 0 ≤ P a) (K : ℕ) (hsum : ∑ a : Fin K, P a ≤ 1) (n : ℕ) (h : ℤ) :
    QH P K n h ≤ 3 ^ n := by
  unfold QH
  have hm0 : 0 ≤ ∑ a : Fin K, P a := Finset.sum_nonneg (fun a _ => hP a)
  have hle : ∑ w : Fin n → Fin K, ∑ w' : Fin n → Fin K, wt P w * wt P w' * col w w' h ≤ 1 := by
    calc _ ≤ ∑ w : Fin n → Fin K, ∑ w' : Fin n → Fin K, wt P w * wt P w' :=
          Finset.sum_le_sum (fun w _ => Finset.sum_le_sum (fun w' _ => by
            have := mul_nonneg (BetThmA.wt_nonneg P hP w) (BetThmA.wt_nonneg P hP w')
            have h1 : col w w' h ≤ 1 := by unfold col; split_ifs <;> norm_num
            nlinarith [BetThmA.col_nonneg w w' h]))
      _ = ((∑ a : Fin K, P a) ^ n) ^ 2 := by rw [← BetThmA.mass P K n, sq, Finset.sum_mul_sum]
      _ ≤ 1 := by rw [← pow_mul]; exact pow_le_one₀ hm0 hsum
  have : (0 : ℝ) < 3 ^ n := by positivity
  nlinarith

/-- **Coarse Theorem A_r (finite averaged form, one coset).** `c ≥ 1`, `h₀ ≡ 2 (mod 3)`, letters `< K` with
  `P ≥ 0`, `Σ P ≤ 1`. If `ρ = 3ΣP² + 3^{c+1}·w_ch < 1`, the average of `Q_m` over the coset `h ≡ h₀ (mod 3^c)`
  mod `3^m` is at most `3^{2c}/(1−ρ)`, for every `m ≥ c`. -/
theorem thmAr_finite (P : ℕ → ℝ) (hP : ∀ a, 0 ≤ P a) (K : ℕ) (hsum : ∑ a : Fin K, P a ≤ 1)
    (hc : 1 ≤ c) (hh0 : h₀ % 3 = 2)
    (hρ : 3 * (∑ a : Fin K, P a ^ 2) + 3 ^ (c + 1) * wch P K c h₀ < 1) :
    ∀ m, c ≤ m → SB c h₀ (QH P K m) m / 3 ^ (m - c) ≤
      3 ^ (2 * c) / (1 - 3 * (∑ a : Fin K, P a ^ 2) - 3 ^ (c + 1) * wch P K c h₀) := by
  set A := 3 * (∑ a : Fin K, P a ^ 2)
  set B := 3 ^ (c + 1) * wch P K c h₀
  have hA : 0 ≤ A := mul_nonneg (by norm_num) (Finset.sum_nonneg (fun a _ => sq_nonneg _))
  have hB : 0 ≤ B := mul_nonneg (by positivity) (wch_nonneg P hP K c h₀)
  have hpos : 0 < 1 - A - B := by linarith
  have hx : ∀ m, c ≤ m → SB c h₀ (QH P K m) m / 3 ^ (m - c) ≤ 3 ^ m := by
    intro m hm
    obtain ⟨j, rfl⟩ : ∃ j, m = c + j := ⟨m - c, by omega⟩
    rw [show c + j - c = j by omega, div_le_iff₀ (by positivity)]
    calc SB c h₀ (QH P K (c + j)) (c + j) ≤ SB c h₀ (fun _ => (3 : ℝ) ^ (c + j)) (c + j) :=
          SB_mono _ (fun x _ => QH_le P hP K hsum _ _)
      _ = 3 ^ (c + j) * SB c h₀ (fun _ => 1) (c + j) := by
          rw [← SB_mul]; simp
      _ ≤ 3 ^ (c + j) * 3 ^ j := mul_le_mul_of_nonneg_left (SB_one j) (by positivity)
  have hC0 : (0 : ℝ) ≤ 3 ^ (2 * c) := by positivity
  have key := lag_bounded (fun m => SB c h₀ (QH P K m) m / 3 ^ (m - c)) c A B (3 ^ (2 * c)) (3 ^ (2 * c))
    hA hB hC0 (by linarith)
    (fun j hj hj2 => le_trans (hx j hj) (pow_le_pow_right₀ (by norm_num) hj2))
    (fun t ht => by
      have hr := SBQ_rec P hP K hsum hc hh0 t ht
      beta_reduce
      rw [show c + t + 1 - c = t + 1 by omega, show c + t - c = t by omega]
      rw [div_le_iff₀ (by positivity)]
      have e1 : (3 : ℝ) ^ (t + 1) = 3 * 3 ^ t := by rw [pow_succ]; ring
      have e2 : (3 : ℝ) ^ t = 3 ^ (t - c) * 3 ^ c := by rw [← pow_add]; congr 1; omega
      have e3 : (3 : ℝ) ^ (c + t + 1) = 3 ^ c * (3 * 3 ^ t) := by rw [pow_succ, pow_add]; ring
      have e4 : (3 : ℝ) ^ (2 * c) = 3 ^ c * 3 ^ c := by rw [two_mul, pow_add]
      have hp : (0 : ℝ) < 3 ^ (t - c) := by positivity
      have hpc : (0 : ℝ) < 3 ^ c := by positivity
      have hpt : (0 : ℝ) < 3 ^ t := by positivity
      rw [e3] at hr
      rw [e1, e4]
      have expand : (A * (SB c h₀ (QH P K (c + t)) (c + t) / 3 ^ t)
          + B * (SB c h₀ (QH P K t) t / 3 ^ (t - c)) + 3 ^ c * 3 ^ c) * (3 * 3 ^ t)
          = 9 * (∑ a : Fin K, P a ^ 2) * SB c h₀ (QH P K (c + t)) (c + t)
            + 3 ^ c * (3 * 3 ^ t) * (wch P K c h₀ * (3 ^ (c + 1) * SB c h₀ (QH P K t) t / 3 ^ t) + 3 ^ c) := by
        simp only [A, B]
        rw [e2]
        field_simp
        ring
      linarith [expand])
  intro m hm
  have := key m hm
  refine le_trans this (max_le ?_ le_rfl)
  rw [le_div_iff₀ hpos]
  nlinarith [hC0]

end BetArAvg
