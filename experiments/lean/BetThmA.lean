import BetAvg2
import Mathlib.Tactic.FieldSimp

/-!
# Bet 2′ / Theorem A in Lean, steps A8 (assembly) and A9: the finite averaged recursion and its bound

Notation: `S P K n = SH (QH P K n) n`, the sum of the collision energy `QH n` over the minus half
mod `3^n` (3^(n−1) residues), so `S n / 3^(n−1)` is the average `x_n` of `Q_n` over `h ≡ 2 (mod 3)`.

* `Bk a u b v h = Σ_{τ,τ'} wt τ wt τ' col_{n+2}(a u τ, b v τ')(h)`: the pair sum for two 2-blocks.
* `XH_blocks` : `XH (n+1) = 3^(n+2) Σ_{a ≠ b} Σ_{u,v} P_a P_u P_b P_v · Bk`.
* `w3 P K` : the weight of charged (T3) 2-block pairs with distinct first letters.
* `S_rec` (main, A8): for `P ≥ 0`, `Σ_{a<K} P_a ≤ 1`:
    `S (n+2) ≤ 9 (Σ P_a²) S (n+1) + 81 w₃ S n + 3^(n+3)`,
  i.e. `x_{n+2} ≤ 3ΣP² · x_{n+1} + 9 w₃ · x_n + 9`.
* `thmA_finite` (A9): if `ρ = 3ΣP² + 9w₃ < 1`, then `x_n` is bounded for all `n ≥ 1`.
-/

open Finset BetT1

namespace BetThmA

open BetAvg BetCS BetAvg2

/-! ### Linearity and monotonicity of `SH` -/

theorem SH_mono {f g : ℤ → ℝ} (M : ℕ) (hfg : ∀ x : ℕ, (x : ℤ) % 3 = 2 → f x ≤ g x) :
    SH f M ≤ SH g M := by
  unfold SH
  refine Finset.sum_le_sum (fun x _ => ?_)
  split_ifs with hx
  · exact hfg x hx
  · exact le_refl _

theorem SH_congr {f g : ℤ → ℝ} (M : ℕ) (hfg : ∀ x : ℕ, (x : ℤ) % 3 = 2 → f x = g x) :
    SH f M = SH g M :=
  le_antisymm (SH_mono M (fun x hx => (hfg x hx).le)) (SH_mono M (fun x hx => (hfg x hx).ge))

theorem SH_add (f g : ℤ → ℝ) (M : ℕ) : SH (fun h => f h + g h) M = SH f M + SH g M := by
  unfold SH; rw [← Finset.sum_add_distrib]
  refine Finset.sum_congr rfl (fun x _ => ?_); split_ifs <;> simp

theorem SH_mul (c : ℝ) (f : ℤ → ℝ) (M : ℕ) : SH (fun h => c * f h) M = c * SH f M := by
  unfold SH; rw [Finset.mul_sum]
  refine Finset.sum_congr rfl (fun x _ => ?_); split_ifs <;> simp

theorem SH_sum {ι : Type*} (s : Finset ι) (f : ι → ℤ → ℝ) (M : ℕ) :
    SH (fun h => ∑ i ∈ s, f i h) M = ∑ i ∈ s, SH (f i) M := by
  unfold SH; rw [Finset.sum_comm]
  refine Finset.sum_congr rfl (fun x _ => ?_); split_ifs <;> simp

theorem SH_nonneg {f : ℤ → ℝ} (M : ℕ) (hf : ∀ h, 0 ≤ f h) : 0 ≤ SH f M := by
  unfold SH; exact Finset.sum_nonneg (fun x _ => by split_ifs <;> simp [hf])

/-! ### Masses -/

theorem mass (P : ℕ → ℝ) (K : ℕ) : ∀ n : ℕ, ∑ τ : Fin n → Fin K, wt P τ = (∑ a : Fin K, P a) ^ n
  | 0 => by simp [wt]
  | n + 1 => by
    rw [BetAvg.sum_cons, pow_succ, mul_comm, Finset.sum_mul]
    refine Finset.sum_congr rfl (fun a _ => ?_)
    simp only [wt_cons, ← Finset.mul_sum, mass P K n]

theorem wt_nonneg (P : ℕ → ℝ) (hP : ∀ a, 0 ≤ P a) {n K : ℕ} (τ : Fin n → Fin K) : 0 ≤ wt P τ :=
  Finset.prod_nonneg (fun i _ => hP _)

theorem col_nonneg {n K : ℕ} (w w' : Fin n → Fin K) (h : ℤ) : 0 ≤ col w w' h := by
  unfold col; split_ifs <;> norm_num

theorem QH_nonneg (P : ℕ → ℝ) (hP : ∀ a, 0 ≤ P a) (K n : ℕ) (h : ℤ) : 0 ≤ QH P K n h := by
  unfold QH
  exact mul_nonneg (by positivity) (Finset.sum_nonneg (fun w _ => Finset.sum_nonneg (fun w' _ =>
    mul_nonneg (mul_nonneg (wt_nonneg P hP w) (wt_nonneg P hP w')) (col_nonneg w w' h))))

/-! ### Block decomposition of `XH` -/

/-- Pair sum of two 2-blocks over all tails of length `n`. -/
noncomputable def Bk (P : ℕ → ℝ) (K n : ℕ) (a u b v : Fin K) (h : ℤ) : ℝ :=
  ∑ τ : Fin n → Fin K, ∑ τ' : Fin n → Fin K, wt P τ * wt P τ' *
    col (Fin.cons a (Fin.cons u τ) : Fin (n + 1 + 1) → Fin K) (Fin.cons b (Fin.cons v τ')) h

theorem XH_blocks (P : ℕ → ℝ) (K n : ℕ) (h : ℤ) :
    XH P K (n + 1) h = 3 ^ (n + 1 + 1) * ∑ a : Fin K, ∑ b : Fin K, if a = b then 0 else
      ∑ u : Fin K, ∑ v : Fin K, P a * P u * (P b * P v) * Bk P K n a u b v h := by
  unfold XH
  congr 1
  refine Finset.sum_congr rfl (fun a _ => Finset.sum_congr rfl (fun b _ => ?_))
  split_ifs with hab
  · rfl
  rw [BetAvg.sum_cons]
  refine Finset.sum_congr rfl (fun u _ => ?_)
  conv_lhs => arg 2; ext τ; rw [BetAvg.sum_cons]
  rw [Finset.sum_comm]
  refine Finset.sum_congr rfl (fun v _ => ?_)
  unfold Bk
  rw [Finset.mul_sum]
  refine Finset.sum_congr rfl (fun τ _ => ?_)
  rw [Finset.mul_sum]
  refine Finset.sum_congr rfl (fun τ' _ => ?_)
  rw [wt_cons, wt_cons]; ring

theorem XH_blocks' (P : ℕ → ℝ) (K n : ℕ) (h : ℤ) :
    XH P K (n + 1) h = 3 ^ (n + 1 + 1) * ∑ a : Fin K, ∑ b : Fin K, ∑ u : Fin K, ∑ v : Fin K,
      (if a = b then 0 else P a * P u * (P b * P v) * Bk P K n a u b v h) := by
  rw [XH_blocks]
  congr 1
  refine Finset.sum_congr rfl (fun a _ => Finset.sum_congr rfl (fun b _ => ?_))
  split_ifs <;> simp

theorem SH_ite (c : Prop) [Decidable c] (f : ℤ → ℝ) (M : ℕ) :
    SH (fun h => if c then 0 else f h) M = if c then 0 else SH f M := by
  split_ifs
  · unfold SH; simp
  · rfl

/-- Non-charged block pairs: summed over the minus half mod `3^(n+2)`, `Bk ≤ 3 · mass²`. -/
theorem SH_Bk_nonT3 (P : ℕ → ℝ) (hP : ∀ a, 0 ≤ P a) (K n : ℕ) (a u b v : Fin K) (hab : a ≠ b)
    (hT : ¬ T3b a u b v) :
    SH (Bk P K n a u b v) (n + 1 + 1) ≤ 3 * ((∑ a : Fin K, P a) ^ n) ^ 2 := by
  have hBk : SH (Bk P K n a u b v) (n + 1 + 1) = ∑ τ : Fin n → Fin K, ∑ τ' : Fin n → Fin K,
      wt P τ * wt P τ' * SH (fun h => col (Fin.cons a (Fin.cons u τ) : Fin (n + 1 + 1) → Fin K)
        (Fin.cons b (Fin.cons v τ')) h) (n + 1 + 1) := by
    unfold Bk
    rw [SH_sum]
    refine Finset.sum_congr rfl (fun τ _ => ?_)
    rw [SH_sum]
    refine Finset.sum_congr rfl (fun τ' _ => ?_)
    rw [SH_mul]
  have hcount : ∀ τ τ' : Fin n → Fin K, SH (fun h => col (Fin.cons a (Fin.cons u τ) :
      Fin (n + 1 + 1) → Fin K) (Fin.cons b (Fin.cons v τ')) h) (n + 1 + 1) ≤ 3 := by
    intro τ τ'
    unfold SH col
    have he : ∀ x ∈ range (3 ^ (n + 1 + 1)),
        (if (x : ℤ) % 3 = 2 then (if (3 : ℤ) ^ (n + 1 + 1) ∣
          Dh (Ew (Fin.cons a (Fin.cons u τ) : Fin (n + 1 + 1) → Fin K))
            (Ew (Fin.cons b (Fin.cons v τ') : Fin (n + 1 + 1) → Fin K)) (n + 1 + 1) x then (1 : ℝ) else 0)
          else 0)
        = if ((x : ℤ) % 3 = 2 ∧ (3 : ℤ) ^ (n + 1 + 1) ∣
          Dh (Ew (Fin.cons a (Fin.cons u τ) : Fin (n + 1 + 1) → Fin K))
            (Ew (Fin.cons b (Fin.cons v τ') : Fin (n + 1 + 1) → Fin K)) (n + 1 + 1) x) then 1 else 0 := by
      intro x _; rw [ite_and]
    rw [Finset.sum_congr rfl he, Finset.sum_boole]
    have := count_nonT3 a u b v hab hT τ τ'
    exact_mod_cast this
  rw [hBk, ← mass P K n, sq, Finset.sum_mul_sum, Finset.mul_sum]
  refine Finset.sum_le_sum (fun τ _ => ?_)
  rw [Finset.mul_sum]
  refine Finset.sum_le_sum (fun τ' _ => ?_)
  have hw := mul_nonneg (wt_nonneg P hP τ) (wt_nonneg P hP τ')
  nlinarith [hcount τ τ']

/-- Charged block pairs: pointwise `Bk ≤ QH n / 3^n`, hence `SH Bk ≤ 9 · S n / 3^n`. -/
theorem SH_Bk_T3 (P : ℕ → ℝ) (hP : ∀ a, 0 ≤ P a) (K n : ℕ) (hn : 1 ≤ n) (a u b v : Fin K) :
    SH (Bk P K n a u b v) (n + 1 + 1) ≤ 9 * SH (QH P K n) n / 3 ^ n := by
  calc SH (Bk P K n a u b v) (n + 1 + 1) ≤ SH (fun h => (1 / 3 ^ n) * QH P K n h) (n + 1 + 1) :=
        SH_mono _ (fun x hx => by
          have := T3_block_le P hP K n a u b v hx
          unfold Bk; rw [one_div_mul_eq_div]; exact this)
    _ = (1 / 3 ^ n) * SH (QH P K n) (n + 1 + 1) := by rw [SH_mul]
    _ = 9 * SH (QH P K n) n / 3 ^ n := by
        have hf := SH_fibre hn (QH_mod P K n) 2
        rw [show n + 2 = n + 1 + 1 from rfl] at hf
        rw [hf]; ring

/-- Weight of charged 2-block pairs with distinct first letters. -/
noncomputable def w3 (P : ℕ → ℝ) (K : ℕ) : ℝ :=
  ∑ a : Fin K, ∑ b : Fin K, ∑ u : Fin K, ∑ v : Fin K,
    if a ≠ b ∧ T3b a u b v then P a * P u * (P b * P v) else 0

/-- `S n`: the sum of `QH n` over the minus half mod `3^n`. -/
noncomputable def S (P : ℕ → ℝ) (K n : ℕ) : ℝ := SH (QH P K n) n

theorem m4_eq (P : ℕ → ℝ) (K : ℕ) :
    ∑ a : Fin K, ∑ b : Fin K, ∑ u : Fin K, ∑ v : Fin K, P a * P u * (P b * P v)
      = (∑ a : Fin K, P a) ^ 4 := by
  simp only [← Finset.mul_sum, ← Finset.sum_mul]
  ring

/-- **A8: the averaged recursion** (finite level, arbitrary nonnegative sub-probability weights). -/
theorem S_rec (P : ℕ → ℝ) (hP : ∀ a, 0 ≤ P a) (K : ℕ) (hsum : ∑ a : Fin K, P a ≤ 1)
    (n : ℕ) (hn : 1 ≤ n) :
    S P K (n + 2) ≤ 9 * (∑ a : Fin K, P a ^ 2) * S P K (n + 1)
      + 81 * w3 P K * S P K n + 3 ^ (n + 3) := by
  rw [show n + 2 = n + 1 + 1 from rfl]
  set m := ∑ a : Fin K, P a with hm
  have hm0 : 0 ≤ m := Finset.sum_nonneg (fun a _ => hP a)
  have hm4 : m ^ 4 ≤ 1 := pow_le_one₀ hm0 hsum
  have hS0 : 0 ≤ SH (QH P K n) n := SH_nonneg n (QH_nonneg P hP K n)
  set q := 9 * SH (QH P K n) n / 3 ^ n with hq
  have hq0 : 0 ≤ q := by positivity
  -- step 1: the energy recursion, summed over the minus half mod 3^(n+2)
  have h1 : S P K (n + 1 + 1) = 3 * (∑ a : Fin K, P a ^ 2) * SH (QH P K (n + 1)) (n + 1 + 1)
      + SH (XH P K (n + 1)) (n + 1 + 1) := by
    unfold S
    rw [SH_congr (n + 1 + 1) (g := fun h => 3 * (∑ a : Fin K, P a ^ 2) * QH P K (n + 1) h
      + XH P K (n + 1) h) (fun x hx => QH_succ P K (n + 1) hx), SH_add, SH_mul]
  -- step 2: the diagonal part, by the fibre lemma
  have h2 : SH (QH P K (n + 1)) (n + 1 + 1) = 3 * S P K (n + 1) := by
    unfold S; rw [SH_fibre (by omega) (QH_mod P K (n + 1)) 1]; ring
  -- step 3: the off-diagonal part, block by block
  have hblk : ∀ a b u v : Fin K, (if a = b then (0 : ℝ) else
        P a * P u * (P b * P v) * SH (Bk P K n a u b v) (n + 1 + 1))
      ≤ (if a ≠ b ∧ T3b a u b v then P a * P u * (P b * P v) else 0) * q
        + P a * P u * (P b * P v) * 3 := by
    intro a b u v
    have hp : 0 ≤ P a * P u * (P b * P v) :=
      mul_nonneg (mul_nonneg (hP _) (hP _)) (mul_nonneg (hP _) (hP _))
    by_cases hab : a = b
    · rw [if_pos hab]
      have : ¬ (a ≠ b ∧ T3b a u b v) := fun h => h.1 hab
      rw [if_neg this]; nlinarith
    rw [if_neg hab]
    by_cases hT : T3b a u b v
    · rw [if_pos ⟨hab, hT⟩]
      have := SH_Bk_T3 P hP K n hn a u b v
      have hmn : 0 ≤ ((∑ a : Fin K, P a) ^ n) ^ 2 := by positivity
      have := SH_nonneg (n + 1 + 1) (fun h => (show 0 ≤ Bk P K n a u b v h from
        Finset.sum_nonneg (fun τ _ => Finset.sum_nonneg (fun τ' _ => mul_nonneg
          (mul_nonneg (wt_nonneg P hP τ) (wt_nonneg P hP τ')) (col_nonneg _ _ _)))))
      nlinarith
    · rw [if_neg (fun h => hT h.2)]
      have hb := SH_Bk_nonT3 P hP K n a u b v hab hT
      have hmn : ((∑ a : Fin K, P a) ^ n) ^ 2 ≤ 1 := by
        rw [← pow_mul]; exact pow_le_one₀ hm0 hsum
      nlinarith
  have h3 : SH (XH P K (n + 1)) (n + 1 + 1) ≤ 3 ^ (n + 1 + 1) * (w3 P K * q + 3 * m ^ 4) := by
    rw [SH_congr (n + 1 + 1) (g := fun h => 3 ^ (n + 1 + 1) * ∑ a : Fin K, ∑ b : Fin K,
      ∑ u : Fin K, ∑ v : Fin K, (if a = b then 0 else P a * P u * (P b * P v) * Bk P K n a u b v h))
      (fun x _ => XH_blocks' P K n x), SH_mul]
    refine mul_le_mul_of_nonneg_left ?_ (by positivity)
    simp only [SH_sum, SH_ite, SH_mul]
    rw [← m4_eq P K]
    unfold w3
    simp only [Finset.sum_mul, Finset.mul_sum, ← Finset.sum_add_distrib]
    refine Finset.sum_le_sum (fun a _ => Finset.sum_le_sum (fun b _ =>
      Finset.sum_le_sum (fun u _ => Finset.sum_le_sum (fun v _ => ?_))))
    have := hblk a b u v
    linarith
  -- combine
  have e81 : (3 : ℝ) ^ (n + 1 + 1) * (w3 P K * q) = 81 * w3 P K * S P K n := by
    rw [hq]; unfold S
    rw [pow_succ, pow_succ]; field_simp; ring
  have e3 : (3 : ℝ) ^ (n + 1 + 1) * (3 * m ^ 4) ≤ 3 ^ (n + 3) := by
    rw [show (3 : ℝ) ^ (n + 3) = 3 ^ (n + 1 + 1) * 3 by ring]
    have : (0 : ℝ) < 3 ^ (n + 1 + 1) := by positivity
    nlinarith
  rw [h1, h2]
  nlinarith [h3, e81, e3]

/-- Two-term linear recurrences with `A + B < 1` stay bounded. -/
theorem rec_bounded (x : ℕ → ℝ) (A B C : ℝ) (hA : 0 ≤ A) (hB : 0 ≤ B) (hAB : A + B < 1)
    (hrec : ∀ n, 1 ≤ n → x (n + 2) ≤ A * x (n + 1) + B * x n + C) :
    ∀ n, 1 ≤ n → x n ≤ max (max (x 1) (x 2)) (C / (1 - A - B)) := by
  set M := max (max (x 1) (x 2)) (C / (1 - A - B))
  have hM1 : x 1 ≤ M := le_trans (le_max_left _ _) (le_max_left _ _)
  have hM2 : x 2 ≤ M := le_trans (le_max_right _ _) (le_max_left _ _)
  have hMC : C / (1 - A - B) ≤ M := le_max_right _ _
  have hpos : 0 < 1 - A - B := by linarith
  have hC : C ≤ (1 - A - B) * M := by
    have := mul_le_mul_of_nonneg_left hMC hpos.le
    rwa [mul_div_cancel₀ _ hpos.ne'] at this
  have key : ∀ n, 1 ≤ n → x n ≤ M ∧ x (n + 1) ≤ M := by
    intro n hn
    induction n with
    | zero => omega
    | succ k ih =>
      rcases Nat.eq_zero_or_pos k with hk | hk
      · subst hk; exact ⟨hM1, hM2⟩
      · obtain ⟨ih1, ih2⟩ := ih hk
        refine ⟨ih2, ?_⟩
        have := hrec k hk
        nlinarith
  exact fun n hn => (key n hn).1

/-- **A9 / Theorem A (finite averaged form).** With `x_n = S n / 3^(n-1)` the average of `Q_n` over the
  minus half, `ρ = 3 Σ P_a² + 9 w₃ < 1` implies `x_n ≤ max(x_1, x_2, 9/(1-ρ))` for all `n ≥ 1`. -/
theorem thmA_finite (P : ℕ → ℝ) (hP : ∀ a, 0 ≤ P a) (K : ℕ) (hsum : ∑ a : Fin K, P a ≤ 1)
    (hρ : 3 * (∑ a : Fin K, P a ^ 2) + 9 * w3 P K < 1) :
    ∀ n, 1 ≤ n → S P K n / 3 ^ (n - 1) ≤
      max (max (S P K 1 / 3 ^ (1 - 1)) (S P K 2 / 3 ^ (2 - 1)))
        (9 / (1 - 3 * (∑ a : Fin K, P a ^ 2) - 9 * w3 P K)) := by
  have hw : 0 ≤ w3 P K := by
    unfold w3
    exact Finset.sum_nonneg (fun a _ => Finset.sum_nonneg (fun b _ => Finset.sum_nonneg
      (fun u _ => Finset.sum_nonneg (fun v _ => by
        split_ifs
        · exact mul_nonneg (mul_nonneg (hP _) (hP _)) (mul_nonneg (hP _) (hP _))
        · exact le_refl _))))
  have hA : 0 ≤ 3 * (∑ a : Fin K, P a ^ 2) :=
    mul_nonneg (by norm_num) (Finset.sum_nonneg (fun a _ => sq_nonneg _))
  exact rec_bounded (fun n => S P K n / 3 ^ (n - 1)) (3 * (∑ a : Fin K, P a ^ 2)) (9 * w3 P K) 9
    hA (by linarith) hρ (fun n hn => by
      have hr := S_rec P hP K hsum n hn
      show S P K (n + 2) / 3 ^ (n + 2 - 1) ≤ 3 * (∑ a : Fin K, P a ^ 2) * (S P K (n + 1) / 3 ^ (n + 1 - 1))
        + 9 * w3 P K * (S P K n / 3 ^ (n - 1)) + 9
      obtain ⟨k, rfl⟩ : ∃ k, n = k + 1 := ⟨n - 1, by omega⟩
      have e1 : k + 1 + 2 - 1 = k + 2 := by omega
      have e2 : k + 1 + 1 - 1 = k + 1 := by omega
      have e0 : k + 1 - 1 = k := by omega
      rw [e1, e2, e0]
      have hn3 : (3 : ℝ) ^ (k + 1 + 3) = 3 ^ k * 81 := by
        rw [show k + 1 + 3 = k + 4 by omega, pow_add]; norm_num
      rw [hn3] at hr
      have hp : (0 : ℝ) < 3 ^ k := by positivity
      rw [div_le_iff₀ (by positivity)]
      have expand : (3 * (∑ a : Fin K, P a ^ 2) * (S P K (k + 1 + 1) / 3 ^ (k + 1))
            + 9 * w3 P K * (S P K (k + 1) / 3 ^ k) + 9) * 3 ^ (k + 2)
          = 9 * (∑ a : Fin K, P a ^ 2) * S P K (k + 1 + 1) + 81 * w3 P K * S P K (k + 1)
            + 3 ^ k * 81 := by
        field_simp; ring
      rw [show k + 1 + 2 = k + 3 from rfl] at hr
      have : S P K (k + 3) = S P K (k + 1 + 2) := rfl
      linarith [expand])

end BetThmA
