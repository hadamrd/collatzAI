import Mathlib

/-!
# Renewal growth lemma (E1 renewal port, step R4)

If a positive sequence satisfies `∑_{b ∈ B} w b · q (n - len b) ≤ q n` for all `n ≥ m`, with weights `w ≥ 0`,
block lengths `1 ≤ len b ≤ m` and total weight `∑ w > 1`, then `q n → ∞`.

Proof by the window minimum `μ n = min_{i < m} q (n + i)`:
* every `q j` with `j ≥ m` is at least `s · μ (j - m)` (`s = ∑ w`);
* hence `μ` is monotone and `μ (n + m) ≥ s · μ n`, so `μ (k m) ≥ s^k μ 0 → ∞`.
No root of the characteristic equation is needed.
-/

open Finset Filter Topology

namespace BetRenew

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

end BetRenew
