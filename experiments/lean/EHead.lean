/-
  EHead.lean — E-chain E7, the headline (paper/workstream0.md).
    Q n := 3^n · Σ_{x<3^n} (syr (L n) (Pfold (L n)) n x)²,   L n = 2·3^(n−1),
  the normalized L² mass of the law mod 3^n of Tao's Syracuse variable with Geom(1/2) letters folded mod
  the order of 2 (the folded law is the K → ∞ limit of the truncated recursion: E6′, ELink.lean).
  Theorem (Q_unbounded): ∀ C, ∃ n, C < Q n.
  Proof: E3 (fold) makes the level-n law with L(n+1) letters equal to Q n; E4g + E5 give
  Q(n+1) ≥ Q n + X n with X n ≥ 0; if Q ≤ C then Σ X n ≤ C, but E6g (odd letters 1,3,…,2K−1, K > C,
  p = 2^{−(2K−1)}) forces X n ≥ 3p²(K² − KC) > 0 for every n ≥ K.
-/
import EFold
import EQexp
import EDiag
import Mathlib.Algebra.Order.Archimedean.Real.Basic

open Finset

/-- L n = 2·3^(n−1), the order of 2 mod 3^n (n ≥ 1). -/
def Lh (n : ℕ) : ℕ := 2 * 3 ^ (n - 1)

/-- The headline quantity (Pratiher's c_n). -/
noncomputable def Q (n : ℕ) : ℝ := 3 ^ n * ∑ x ∈ range (3 ^ n), (syr (Lh n) (Pfold (Lh n)) n x) ^ 2

/-- The cross term of the step n → n+1 (taken at L(n+1) letters throughout). -/
noncomputable def X (n : ℕ) : ℝ := Xc (Lh (n + 1)) (Pfold (Lh (n + 1))) n

theorem Lh_succ (n : ℕ) : Lh (n + 1) = 2 * 3 ^ n := by simp [Lh]

theorem Lh_pos (n : ℕ) : 1 ≤ Lh n := by
  unfold Lh
  have : 0 < 3 ^ (n - 1) := by positivity
  omega

theorem Q_nonneg (n : ℕ) : 0 ≤ Q n := by
  unfold Q; exact mul_nonneg (by positivity) (sum_nonneg (fun x _ => sq_nonneg _))

theorem Q_eq_Qm (n : ℕ) : Q n = Qm (Lh n) (Pfold (Lh n)) n := rfl

/-- Compatibility (E3 instance): the level-n law with L(n+1) letters is the level-n law. -/
theorem compat (n x : ℕ) :
    syr (Lh (n + 1)) (Pfold (Lh (n + 1))) n x = syr (Lh n) (Pfold (Lh n)) n x := by
  cases n with
  | zero => rfl
  | succ m =>
    rw [Lh_succ, Lh_succ]
    have e : 2 * 3 ^ (m + 1) = 3 * (2 * 3 ^ m) := by ring
    rw [e]
    exact syr_fold_three m x

theorem Qm_compat (n : ℕ) : Qm (Lh (n + 1)) (Pfold (Lh (n + 1))) n = Q n := by
  unfold Qm Q
  congr 1
  exact sum_congr rfl (fun x _ => by rw [compat])

/-- E4g + E5 + E3: Q(n+1) ≥ Q n + X n. -/
theorem Q_step (n : ℕ) : Q n + X n ≤ Q (n + 1) := by
  have hexp := Q_expansion (Lh (n + 1)) (Pfold (Lh (n + 1))) n
  rw [← Q_eq_Qm, Qm_compat] at hexp
  have hA := Pfold_A2_ge_one (Lh (n + 1)) (Lh_pos _)
  have hQ := Q_nonneg n
  unfold X
  rw [hexp]
  nlinarith

theorem X_nonneg (n : ℕ) : 0 ≤ X n :=
  Xc_nonneg _ _ (fun a => Pfold_nonneg _ (Lh_pos _) a) n

theorem Q_telescope (m : ℕ) : ∀ N, Q m + ∑ i ∈ range N, X (m + i) ≤ Q (m + N)
  | 0 => by simp
  | N + 1 => by
    rw [sum_range_succ]
    have h1 := Q_telescope m N
    have h2 := Q_step (m + N)
    rw [show m + (N + 1) = m + N + 1 by omega]
    linarith

theorem lt_three_pow (n : ℕ) : n < 3 ^ n := by
  induction n with
  | zero => norm_num
  | succ n ih => rw [pow_succ]; omega

/-- E6g instance: for n ≥ K, odd letters 1, 3, …, 2K−1 give K² ≤ K·Q n + X n/(3p²). -/
theorem ball_instance (K n : ℕ) (hKn : K ≤ n) :
    (K : ℝ) ^ 2 ≤ K * Q n + X n / (3 * ((1 / 2 : ℝ) ^ (2 * K - 1)) ^ 2) := by
  set S : Finset ℕ := (range K).image (fun i => 2 * i + 1) with hS
  have hinj : Function.Injective (fun i : ℕ => 2 * i + 1) := fun a b h => by simp only at h; omega
  have hcard : S.card = K := by rw [hS, card_image_of_injective _ hinj, card_range]
  have h3 := lt_three_pow n
  have hmem : ∀ a ∈ S, 1 ≤ a ∧ a ≤ 2 * K - 1 ∧ a < Lh (n + 1) ∧ a % 2 = 1 := by
    intro a ha
    rw [hS, mem_image] at ha
    obtain ⟨i, hi, rfl⟩ := ha
    rw [mem_range] at hi
    rw [Lh_succ]
    omega
  have hSsub : S ⊆ range (Lh (n + 1)) := fun a ha => mem_range.mpr (hmem a ha).2.2.1
  have hpS : ∀ a ∈ S, (1 / 2 : ℝ) ^ (2 * K - 1) ≤ Pfold (Lh (n + 1)) a := by
    intro a ha
    obtain ⟨h1, h2, h3, _⟩ := hmem a ha
    exact le_trans (pow_le_pow_of_le_one (by norm_num) (by norm_num) h2) (Pfold_ge _ a h1 h3)
  have hb := ball_cauchy_schwarz (Lh (n + 1)) (Pfold (Lh (n + 1))) (fun a => Pfold_nonneg _ (Lh_pos _) a)
    (Pfold_sum _ (Lh_pos _)) n S hSsub 1 (fun a ha => (hmem a ha).2.2.2) _ (by positivity) hpS
  rw [hcard, Qm_compat] at hb
  exact hb

/-- **E7, headline.** Q n is unbounded. -/
theorem Q_unbounded : ∀ C : ℝ, ∃ n, C < Q n := by
  intro C
  by_contra hcon
  push_neg at hcon
  obtain ⟨K0, hK0C⟩ := exists_nat_gt C
  set K : ℕ := K0 + 1 with hK
  have hKC : C < (K : ℝ) := by rw [hK]; push_cast; linarith
  have hKpos : (0 : ℝ) < K := by rw [hK]; positivity
  have hK0 : (0 : ℝ) ≤ K := Nat.cast_nonneg K
  set p : ℝ := (1 / 2 : ℝ) ^ (2 * K - 1) with hp
  have hp0 : 0 < p := by positivity
  set eps : ℝ := 3 * p ^ 2 * ((K : ℝ) ^ 2 - K * C) with heps
  have hgap : 0 < (K : ℝ) ^ 2 - K * C := by nlinarith [mul_pos hKpos (sub_pos.mpr hKC)]
  have heps0 : 0 < eps := by positivity
  have hX : ∀ n, K ≤ n → eps ≤ X n := by
    intro n hn
    have hb := ball_instance K n hn
    have hQ := hcon n
    have h1 : (K : ℝ) * Q n ≤ K * C := mul_le_mul_of_nonneg_left hQ hK0
    have h2 : (K : ℝ) ^ 2 - K * C ≤ X n / (3 * p ^ 2) := by linarith
    rw [le_div_iff₀ (by positivity)] at h2
    rw [heps]; linarith
  obtain ⟨N, hN⟩ := exists_nat_gt (C / eps)
  have htel := Q_telescope K N
  have hsum : (N : ℝ) * eps ≤ ∑ i ∈ range N, X (K + i) := by
    have : ∑ i ∈ range N, eps = (N : ℝ) * eps := by rw [sum_const, card_range, nsmul_eq_mul]
    rw [← this]
    exact sum_le_sum (fun i _ => hX (K + i) (by omega))
  have hNe : C < N * eps := by rwa [div_lt_iff₀ heps0] at hN
  have hQK := Q_nonneg K
  have hQKN := hcon (K + N)
  linarith

/-- Q is nondecreasing (E4g + E5 + E3). -/
theorem Q_mono : Monotone Q := monotone_nat_of_le_succ (fun n => by linarith [Q_step n, X_nonneg n])

#print axioms compat
#print axioms Q_step
#print axioms ball_instance
#print axioms Q_unbounded
#print axioms Q_mono
