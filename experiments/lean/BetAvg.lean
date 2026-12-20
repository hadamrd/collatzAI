import BetT1
import ETao
import Mathlib.Data.Nat.Prime.Int
import Mathlib.Algebra.Prime.Lemmas

/-!
# Bet 2′ / Theorem A in Lean, step A8 (part 1): the collision energy in h = g⁻¹ coordinates

Words are `w : Fin n → Fin K` with product weights `wt P w = Π P(w i)`.
Their exponent sequences are `Ew w i = w_0 + … + w_i`, and `Yh (Ew w) n h = Σ_{i<n} 3^i h^{Ew w i}` is the
level-n series at `h` (`h` plays g⁻¹; the minus half is `h % 3 = 2`).

* `QH P K n h = 3^n Σ_{w,w'} wt w · wt w' · [3^n ∣ D_{w,w'}(h)]`: the 3^n-normalised collision energy.
* `Yh_cons` : `Y_{a·w} = h^a + 3 h^a Y_w`.
* `col_diag` : on the minus half, words with the same first letter collide at level n+1 iff their
  tails collide at level n.
* `QH_succ` : `QH (n+1) h = 3 (Σ_a P_a²) QH n h + XH n h` on the minus half, where `XH` is the sum
  over pairs of distinct first letters.
-/

open Finset BetT1

namespace BetAvg

/-- Exponent sequence of a word: `Ew w i = w_0 + … + w_i`. -/
def Ew {n K : ℕ} (w : Fin n → Fin K) (i : ℕ) : ℕ :=
  ∑ j ∈ range (i + 1), wext (fun k => (w k : ℕ)) j

/-- Product weight of a word. -/
def wt (P : ℕ → ℝ) {n K : ℕ} (w : Fin n → Fin K) : ℝ := ∏ i, P (w i)

/-- Collision indicator of two words at level `n`. -/
noncomputable def col {n K : ℕ} (w w' : Fin n → Fin K) (h : ℤ) : ℝ :=
  if (3 : ℤ) ^ n ∣ Dh (Ew w) (Ew w') n h then 1 else 0

/-- The 3^n-normalised collision energy of the h-law at level `n`. -/
noncomputable def QH (P : ℕ → ℝ) (K n : ℕ) (h : ℤ) : ℝ :=
  3 ^ n * ∑ w : Fin n → Fin K, ∑ w' : Fin n → Fin K, wt P w * wt P w' * col w w' h

/-- The off-diagonal part: pairs of words with distinct first letters. -/
noncomputable def XH (P : ℕ → ℝ) (K n : ℕ) (h : ℤ) : ℝ :=
  3 ^ (n + 1) * ∑ a : Fin K, ∑ b : Fin K, if a = b then 0 else
    ∑ w : Fin n → Fin K, ∑ w' : Fin n → Fin K,
      (P a * wt P w) * (P b * wt P w') *
        col (Fin.cons a w : Fin (n + 1) → Fin K) (Fin.cons b w') h

theorem sum_cons {β : Type*} [AddCommMonoid β] {n K : ℕ} (f : (Fin (n + 1) → Fin K) → β) :
    ∑ w, f w = ∑ a : Fin K, ∑ w : Fin n → Fin K, f (Fin.cons a w) := by
  rw [← Fintype.sum_prod_type']
  exact (Fintype.sum_equiv (Fin.consEquiv fun _ => Fin K) _ _ (fun p => rfl)).symm

theorem wt_cons (P : ℕ → ℝ) {n K : ℕ} (a : Fin K) (w : Fin n → Fin K) :
    wt P (Fin.cons a w : Fin (n + 1) → Fin K) = P a * wt P w := by
  unfold wt; rw [Fin.prod_univ_succ]; simp only [Fin.cons_zero, Fin.cons_succ]

theorem Ew_cons_zero {n K : ℕ} (a : Fin K) (w : Fin n → Fin K) :
    Ew (Fin.cons a w : Fin (n + 1) → Fin K) 0 = a := by
  unfold Ew; rw [cons_coe]; simp [ext_cons_zero]

theorem Ew_cons_succ {n K : ℕ} (a : Fin K) (w : Fin n → Fin K) (i : ℕ) :
    Ew (Fin.cons a w : Fin (n + 1) → Fin K) (i + 1) = a + Ew w i := by
  unfold Ew; rw [cons_coe, Finset.sum_range_succ', ext_cons_zero]
  simp only [ext_cons_succ]; ring

theorem Yh_cons {n K : ℕ} (a : Fin K) (w : Fin n → Fin K) (h : ℤ) :
    Yh (Ew (Fin.cons a w : Fin (n + 1) → Fin K)) (n + 1) h
      = h ^ (a : ℕ) + 3 * h ^ (a : ℕ) * Yh (Ew w) n h := by
  unfold Yh
  rw [Finset.sum_range_succ', Ew_cons_zero, Finset.mul_sum]
  have hs : ∀ i ∈ range n, (3 : ℤ) ^ (i + 1) * h ^ (Ew (Fin.cons a w : Fin (n + 1) → Fin K) (i + 1))
      = 3 * h ^ (a : ℕ) * (3 ^ i * h ^ (Ew w i)) := by
    intro i _; rw [Ew_cons_succ, pow_succ, pow_add]; ring
  rw [Finset.sum_congr rfl hs]
  ring

theorem Dh_cons {n K : ℕ} (a b : Fin K) (w w' : Fin n → Fin K) (h : ℤ) :
    Dh (Ew (Fin.cons a w : Fin (n + 1) → Fin K)) (Ew (Fin.cons b w' : Fin (n + 1) → Fin K)) (n + 1) h
      = h ^ (a : ℕ) - h ^ (b : ℕ)
        + 3 * (h ^ (a : ℕ) * Yh (Ew w) n h - h ^ (b : ℕ) * Yh (Ew w') n h) := by
  unfold Dh; rw [Yh_cons, Yh_cons]; ring

/-- Same first letter: collision at level `n+1` iff the tails collide at level `n` (minus half). -/
theorem col_diag {n K : ℕ} (a : Fin K) (w w' : Fin n → Fin K) {h : ℤ} (hh : h % 3 = 2) :
    col (Fin.cons a w : Fin (n + 1) → Fin K) (Fin.cons a w') h = col w w' h := by
  unfold col
  have hD : Dh (Ew (Fin.cons a w : Fin (n + 1) → Fin K)) (Ew (Fin.cons a w' : Fin (n + 1) → Fin K))
      (n + 1) h = 3 * (h ^ (a : ℕ) * Dh (Ew w) (Ew w') n h) := by
    rw [Dh_cons]; unfold Dh; ring
  have h3 : ¬ (3 : ℤ) ∣ h ^ (a : ℕ) := fun hd => by
    have := Int.prime_three.dvd_of_dvd_pow hd; omega
  have hiff : (3 : ℤ) ^ (n + 1) ∣ 3 * (h ^ (a : ℕ) * Dh (Ew w) (Ew w') n h)
      ↔ (3 : ℤ) ^ n ∣ Dh (Ew w) (Ew w') n h := by
    rw [pow_succ, mul_comm ((3 : ℤ) ^ n) 3, mul_dvd_mul_iff_left (by norm_num : (3 : ℤ) ≠ 0)]
    exact ⟨fun hd => Int.prime_three.pow_dvd_of_dvd_mul_left n h3 hd,
      fun hd => dvd_mul_of_dvd_right hd _⟩
  rw [hD]
  by_cases hc : (3 : ℤ) ^ n ∣ Dh (Ew w) (Ew w') n h
  · rw [if_pos (hiff.mpr hc), if_pos hc]
  · rw [if_neg (mt hiff.mp hc), if_neg hc]

/-- **Energy recursion** (pointwise on the minus half): `Q_{n+1} = 3 Σ P_a² · Q_n + X_n`. -/
theorem QH_succ (P : ℕ → ℝ) (K n : ℕ) {h : ℤ} (hh : h % 3 = 2) :
    QH P K (n + 1) h = 3 * (∑ a : Fin K, P a ^ 2) * QH P K n h + XH P K n h := by
  have hsplit : ∑ w : Fin (n + 1) → Fin K, ∑ w' : Fin (n + 1) → Fin K, wt P w * wt P w' * col w w' h
      = ∑ a : Fin K, ∑ b : Fin K, ∑ w : Fin n → Fin K, ∑ w' : Fin n → Fin K,
          (P a * wt P w) * (P b * wt P w') *
            col (Fin.cons a w : Fin (n + 1) → Fin K) (Fin.cons b w') h := by
    rw [sum_cons]
    refine Finset.sum_congr rfl (fun a _ => ?_)
    conv_lhs => arg 2; ext w; rw [sum_cons]
    rw [Finset.sum_comm]
    simp only [wt_cons]
  have hdiag : ∀ a : Fin K, ∑ b : Fin K, ∑ w : Fin n → Fin K, ∑ w' : Fin n → Fin K,
      (P a * wt P w) * (P b * wt P w') * col (Fin.cons a w : Fin (n + 1) → Fin K) (Fin.cons b w') h
      = P a ^ 2 * ∑ w : Fin n → Fin K, ∑ w' : Fin n → Fin K, wt P w * wt P w' * col w w' h
        + ∑ b : Fin K, if a = b then 0 else ∑ w : Fin n → Fin K, ∑ w' : Fin n → Fin K,
          (P a * wt P w) * (P b * wt P w') *
            col (Fin.cons a w : Fin (n + 1) → Fin K) (Fin.cons b w') h := by
    intro a
    have hsep : ∀ b : Fin K, ∑ w : Fin n → Fin K, ∑ w' : Fin n → Fin K,
        (P a * wt P w) * (P b * wt P w') * col (Fin.cons a w : Fin (n + 1) → Fin K) (Fin.cons b w') h
        = (if a = b then ∑ w : Fin n → Fin K, ∑ w' : Fin n → Fin K,
            (P a * wt P w) * (P b * wt P w') *
              col (Fin.cons a w : Fin (n + 1) → Fin K) (Fin.cons b w') h else 0)
          + (if a = b then 0 else ∑ w : Fin n → Fin K, ∑ w' : Fin n → Fin K,
            (P a * wt P w) * (P b * wt P w') *
              col (Fin.cons a w : Fin (n + 1) → Fin K) (Fin.cons b w') h) := by
      intro b; split_ifs <;> simp
    rw [Finset.sum_congr rfl (fun b _ => hsep b), Finset.sum_add_distrib, Finset.sum_ite_eq]
    simp only [Finset.mem_univ, if_true]
    congr 1
    rw [Finset.mul_sum]
    refine Finset.sum_congr rfl (fun w _ => ?_)
    rw [Finset.mul_sum]
    refine Finset.sum_congr rfl (fun w' _ => ?_)
    rw [col_diag a w w' hh]; ring
  unfold QH XH
  rw [hsplit, Finset.sum_congr rfl (fun a _ => hdiag a), Finset.sum_add_distrib, ← Finset.sum_mul]
  ring

end BetAvg
