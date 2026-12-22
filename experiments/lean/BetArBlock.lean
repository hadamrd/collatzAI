import BetCS
import BetArPoly

/-!
# Coarse Theorem A_r, step R2: r-blocks, block/tail split, pointwise Cauchy–Schwarz

Words of length `c + t + 1` are written `a · v · τ`: a first letter `a`, a block remainder `v` of length `c`, a tail `τ`
of length `t` (so the r-block is `a · v`, r = c + 1).

* `Ew_append_lt`, `Ew_append_add`, `Yh_append` : the exponent sequence and the value of `Fin.append u τ`.
* `Yh_full` : `Y(a·v·τ) = Y(a·v) + 3^{c+1} h^{a + |v|} Y(τ)` (|v| = letter sum).
* `Ew_full_lt` : the first `c + 1` exponents of `a·v·τ` are those of the block `a·v`.
* `col_block_le` : a pair of words collides at level `c+t+1` only if an affine relation between the tails holds mod `3^t`.
* `Bk_le` (pointwise, any pair of blocks, minus half) : `Σ_{τ,τ'} wt τ wt τ' col(a·v·τ, b·v'·τ') ≤ QH_t(h) / 3^t`.
* `XH_blocks` : `XH_{c+t} = 3^{c+t+1} Σ_{a ≠ b} Σ_{v,v'} P_a wt v P_b wt v' · Bk`.
-/

open Finset BetT1 BetAvg

namespace BetArBlock

/-- Letter sum of a block. -/
def Etot {m K : ℕ} (u : Fin m → Fin K) : ℕ := ∑ j ∈ range m, wext (fun k => (u k : ℕ)) j

theorem wext_append {m n K : ℕ} (u : Fin m → Fin K) (τ : Fin n → Fin K) (j : ℕ) :
    wext (fun k => ((Fin.append u τ k : Fin K) : ℕ)) j =
      if j < m then wext (fun k => (u k : ℕ)) j else wext (fun k => (τ k : ℕ)) (j - m) := by
  unfold wext
  by_cases hj : j < m
  · have hj' : j < m + n := by omega
    rw [dif_pos hj', if_pos hj, dif_pos hj]
    have : (⟨j, hj'⟩ : Fin (m + n)) = Fin.castAdd n ⟨j, hj⟩ := rfl
    rw [this]; simp only [Fin.append_left]
  · rw [if_neg hj]
    by_cases hj2 : j < m + n
    · rw [dif_pos hj2, dif_pos (by omega : j - m < n)]
      have : (⟨j, hj2⟩ : Fin (m + n)) = Fin.natAdd m ⟨j - m, by omega⟩ := by
        ext; simp only [Fin.coe_natAdd]; omega
      rw [this]; simp only [Fin.append_right]
    · rw [dif_neg hj2, dif_neg (by omega)]

theorem Ew_append_lt {m n K : ℕ} (u : Fin m → Fin K) (τ : Fin n → Fin K) {i : ℕ} (hi : i < m) :
    Ew (Fin.append u τ) i = Ew u i := by
  unfold Ew
  refine sum_congr rfl (fun j hj => ?_)
  rw [wext_append, if_pos (by simp at hj; omega)]

theorem Ew_append_add {m n K : ℕ} (u : Fin m → Fin K) (τ : Fin n → Fin K) (j : ℕ) :
    Ew (Fin.append u τ) (m + j) = Etot u + Ew τ j := by
  unfold Ew Etot
  rw [show m + j + 1 = m + (j + 1) by ring, sum_range_add]
  congr 1
  · refine sum_congr rfl (fun k hk => ?_)
    rw [wext_append, if_pos (by simpa using hk)]
  · refine sum_congr rfl (fun k _ => ?_)
    rw [wext_append, if_neg (by omega), show m + k - m = k by omega]

theorem Yh_append {m n K : ℕ} (u : Fin m → Fin K) (τ : Fin n → Fin K) (h : ℤ) :
    Yh (Ew (Fin.append u τ)) (m + n) h = Yh (Ew u) m h + 3 ^ m * h ^ (Etot u) * Yh (Ew τ) n h := by
  unfold Yh
  rw [sum_range_add, mul_sum]
  congr 1
  · refine sum_congr rfl (fun i hi => ?_)
    rw [Ew_append_lt u τ (by simpa using hi)]
  · refine sum_congr rfl (fun i _ => ?_)
    rw [Ew_append_add, pow_add, pow_add]; ring

theorem Yh_full {c t K : ℕ} (a : Fin K) (v : Fin c → Fin K) (τ : Fin t → Fin K) (h : ℤ) :
    Yh (Ew (Fin.cons a (Fin.append v τ) : Fin (c + t + 1) → Fin K)) (c + t + 1) h
      = Yh (Ew (Fin.cons a v : Fin (c + 1) → Fin K)) (c + 1) h
        + 3 ^ (c + 1) * h ^ ((a : ℕ) + Etot v) * Yh (Ew τ) t h := by
  rw [Yh_cons, Yh_append, Yh_cons, pow_add, pow_succ]; ring

theorem Ew_full_lt {c t K : ℕ} (a : Fin K) (v : Fin c → Fin K) (τ : Fin t → Fin K) {i : ℕ} (hi : i < c + 1) :
    Ew (Fin.cons a (Fin.append v τ) : Fin (c + t + 1) → Fin K) i = Ew (Fin.cons a v : Fin (c + 1) → Fin K) i := by
  rcases i with _ | j
  · rw [Ew_cons_zero, Ew_cons_zero]
  · rw [Ew_cons_succ, Ew_cons_succ, Ew_append_lt v τ (by omega)]

/-- Block value difference at `h`. -/
def Dblk {c K : ℕ} (a b : Fin K) (v v' : Fin c → Fin K) (h : ℤ) : ℤ :=
  Dh (Ew (Fin.cons a v : Fin (c + 1) → Fin K)) (Ew (Fin.cons b v' : Fin (c + 1) → Fin K)) (c + 1) h

theorem Dh_full {c t K : ℕ} (a b : Fin K) (v v' : Fin c → Fin K) (τ τ' : Fin t → Fin K) (h : ℤ) :
    Dh (Ew (Fin.cons a (Fin.append v τ) : Fin (c + t + 1) → Fin K))
        (Ew (Fin.cons b (Fin.append v' τ') : Fin (c + t + 1) → Fin K)) (c + t + 1) h
      = Dblk a b v v' h + 3 ^ (c + 1) * (h ^ ((a : ℕ) + Etot v) * Yh (Ew τ) t h
          - h ^ ((b : ℕ) + Etot v') * Yh (Ew τ') t h) := by
  unfold Dblk Dh; rw [Yh_full, Yh_full]; ring

/-- A pair of words collides at level `c+t+1` only if an affine relation between the tails holds mod `3^t`. -/
theorem col_block_le {c t K : ℕ} (a b : Fin K) (v v' : Fin c → Fin K) (τ τ' : Fin t → Fin K) (h : ℤ) :
    col (Fin.cons a (Fin.append v τ) : Fin (c + t + 1) → Fin K) (Fin.cons b (Fin.append v' τ')) h
      ≤ if (3 : ℤ) ^ t ∣ Dblk a b v v' h / 3 ^ (c + 1)
          + h ^ ((a : ℕ) + Etot v) * Yh (Ew τ) t h - h ^ ((b : ℕ) + Etot v') * Yh (Ew τ') t h then 1 else 0 := by
  unfold col
  rw [Dh_full]
  set c0 := Dblk a b v v' h
  set X := h ^ ((a : ℕ) + Etot v) * Yh (Ew τ) t h - h ^ ((b : ℕ) + Etot v') * Yh (Ew τ') t h
  by_cases hc : (3 : ℤ) ^ (c + t + 1) ∣ c0 + 3 ^ (c + 1) * X
  · rw [if_pos hc]
    have hsplit : (3 : ℤ) ^ (c + t + 1) = 3 ^ (c + 1) * 3 ^ t := by rw [← pow_add]; congr 1; omega
    have h9 : (3 : ℤ) ^ (c + 1) ∣ c0 + 3 ^ (c + 1) * X := dvd_trans ⟨3 ^ t, hsplit⟩ hc
    have h9' : (3 : ℤ) ^ (c + 1) ∣ c0 := by
      have := dvd_sub h9 (dvd_mul_right ((3 : ℤ) ^ (c + 1)) X); simpa using this
    obtain ⟨q, hq⟩ := h9'
    have hne : (3 : ℤ) ^ (c + 1) ≠ 0 := pow_ne_zero _ (by norm_num)
    have hq' : c0 / 3 ^ (c + 1) = q := by rw [hq, Int.mul_ediv_cancel_left _ hne]
    have hn : (3 : ℤ) ^ t ∣ q + X := by
      rw [hsplit, hq, show 3 ^ (c + 1) * q + 3 ^ (c + 1) * X = 3 ^ (c + 1) * (q + X) by ring] at hc
      exact (mul_dvd_mul_iff_left hne).mp hc
    rw [if_pos (by rw [hq', add_sub_assoc]; exact hn)]
  · rw [if_neg hc]; split_ifs <;> norm_num

/-- Pair sum of two r-blocks over all tails of length `t`. -/
noncomputable def Bk (P : ℕ → ℝ) {c K : ℕ} (t : ℕ) (a b : Fin K) (v v' : Fin c → Fin K) (h : ℤ) : ℝ :=
  ∑ τ : Fin t → Fin K, ∑ τ' : Fin t → Fin K, wt P τ * wt P τ' *
    col (Fin.cons a (Fin.append v τ) : Fin (c + t + 1) → Fin K) (Fin.cons b (Fin.append v' τ')) h

/-- **Pointwise block Cauchy–Schwarz** (minus half, nonnegative weights), for every pair of r-blocks. -/
theorem Bk_le (P : ℕ → ℝ) (hP : ∀ a, 0 ≤ P a) {c K : ℕ} (t : ℕ) (a b : Fin K) (v v' : Fin c → Fin K) {h : ℤ}
    (hh : h % 3 = 2) : Bk P t a b v v' h ≤ QH P K t h / 3 ^ t := by
  have hwt : ∀ τ : Fin t → Fin K, 0 ≤ wt P τ := fun τ => Finset.prod_nonneg (fun i _ => hP _)
  have h3 : ¬ (3 : ℤ) ∣ h := by omega
  have hu : ∀ k : ℕ, IsUnit ((h ^ k : ℤ) : ZMod (3 ^ t)) := fun k =>
    BetCS.isUnit_cast (fun hd => h3 (Int.prime_three.dvd_of_dvd_pow hd)) t
  calc _ ≤ ∑ τ : Fin t → Fin K, ∑ τ' : Fin t → Fin K, wt P τ * wt P τ' *
          (if (3 : ℤ) ^ t ∣ Dblk a b v v' h / 3 ^ (c + 1)
            + h ^ ((a : ℕ) + Etot v) * Yh (Ew τ) t h - h ^ ((b : ℕ) + Etot v') * Yh (Ew τ') t h then 1 else 0) :=
        Finset.sum_le_sum (fun τ _ => Finset.sum_le_sum (fun τ' _ =>
          mul_le_mul_of_nonneg_left (col_block_le a b v v' τ τ' h) (mul_nonneg (hwt τ) (hwt τ'))))
    _ ≤ ∑ τ : Fin t → Fin K, ∑ τ' : Fin t → Fin K, wt P τ * wt P τ' *
          (if (3 : ℤ) ^ t ∣ Yh (Ew τ) t h - Yh (Ew τ') t h then 1 else 0) :=
        BetCS.cs_affine t (wt P) (fun τ => Yh (Ew τ) t h) _ _ _ (hu _) (hu _)
    _ = QH P K t h / 3 ^ t := by
        unfold QH col Dh
        rw [mul_div_cancel_left₀ _ (by positivity)]

theorem sum_append {β : Type*} [AddCommMonoid β] {m n K : ℕ} (f : (Fin (m + n) → Fin K) → β) :
    ∑ w, f w = ∑ u : Fin m → Fin K, ∑ τ : Fin n → Fin K, f (Fin.append u τ) := by
  rw [← Fintype.sum_prod_type']
  exact (Fintype.sum_equiv (Fin.appendEquiv m n) _ _ (fun p => rfl)).symm

theorem wt_append (P : ℕ → ℝ) {m n K : ℕ} (u : Fin m → Fin K) (τ : Fin n → Fin K) :
    wt P (Fin.append u τ) = wt P u * wt P τ := by
  unfold wt; rw [Fin.prod_univ_add]; simp only [Fin.append_left, Fin.append_right]

/-- **Block decomposition of the off-diagonal energy.** -/
theorem XH_blocks (P : ℕ → ℝ) (K c t : ℕ) (h : ℤ) :
    XH P K (c + t) h = 3 ^ (c + t + 1) * ∑ a : Fin K, ∑ b : Fin K, if a = b then 0 else
      ∑ v : Fin c → Fin K, ∑ v' : Fin c → Fin K, (P a * wt P v) * (P b * wt P v') * Bk P t a b v v' h := by
  unfold XH
  congr 1
  refine Finset.sum_congr rfl (fun a _ => Finset.sum_congr rfl (fun b _ => ?_))
  split_ifs with hab
  · rfl
  rw [sum_append]
  refine Finset.sum_congr rfl (fun v _ => ?_)
  conv_lhs => arg 2; ext τ; rw [sum_append]
  rw [Finset.sum_comm]
  refine Finset.sum_congr rfl (fun v' _ => ?_)
  unfold Bk
  rw [Finset.mul_sum]
  refine Finset.sum_congr rfl (fun τ _ => ?_)
  rw [Finset.mul_sum]
  refine Finset.sum_congr rfl (fun τ' _ => ?_)
  rw [wt_append, wt_append]; ring

end BetArBlock
