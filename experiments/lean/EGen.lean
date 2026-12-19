/-
  EGen.lean — E7g, the generic second endpoint (paper/workstream0.md "Generic form"; orders (7) item 4).

  Data: letter counts L n and weights P n (P n ≥ 0, Σ_{a<L n} P n a = 1), compatible:
      syr (L (n+1)) (P (n+1)) n = syr (L n) (P n) n          (the level-n law does not change),
  near-isometric diagonal: A₂(P (n+1)) = 3 Σ_{a<L(n+1)} P(n+1) a² ≥ 1 − δ n, δ ≥ 0, Σ δ ≤ D,
  multiplicity: for every K there are p > 0 and N such that for n ≥ N some K letters of one parity
  in [0, L(n+1)) have weight ≥ p under P (n+1).
  Theorem (E7g): Qg n := 3^n Σ_x syr (L n) (P n) n x² is unbounded.
  The multiplicity hypothesis is needed: uniform weights on {1,3,5} have A₂ = 1 but Qg ≡ 3
  (paper/workstream0.md; experiments/e215_generic_endpoint_probe.py).
  Instance (`headline_from_generic`): L n = 2·3^(n−1), P n = Pfold (L n) recovers EHead.Q_unbounded.
-/
import EHead

open Finset

noncomputable def Qg (L : ℕ → ℕ) (P : ℕ → ℕ → ℝ) (n : ℕ) : ℝ := Qm (L n) (P n) n

theorem generic_unbounded (L : ℕ → ℕ) (P : ℕ → ℕ → ℝ)
    (hP : ∀ n a, 0 ≤ P n a) (hmass : ∀ n, ∑ a ∈ range (L n), P n a = 1)
    (hcompat : ∀ n x, syr (L (n + 1)) (P (n + 1)) n x = syr (L n) (P n) n x)
    (δ : ℕ → ℝ) (D : ℝ) (hδ0 : ∀ n, 0 ≤ δ n) (hδD : ∀ N, ∑ n ∈ range N, δ n ≤ D)
    (hA : ∀ n, 1 - δ n ≤ 3 * ∑ a ∈ range (L (n + 1)), P (n + 1) a ^ 2)
    (hmult : ∀ K : ℕ, ∃ p : ℝ, 0 < p ∧ ∃ N, ∀ n, N ≤ n → ∃ S : Finset ℕ, S ⊆ range (L (n + 1)) ∧
      S.card = K ∧ (∃ r, ∀ a ∈ S, a % 2 = r) ∧ ∀ a ∈ S, p ≤ P (n + 1) a) :
    ∀ C : ℝ, ∃ n, C < Qg L P n := by
  intro C
  by_contra hcon
  push_neg at hcon
  -- the level-n law with the (n+1)-st data
  have hQc : ∀ n, Qm (L (n + 1)) (P (n + 1)) n = Qg L P n := fun n => by
    unfold Qg Qm
    congr 1
    exact sum_congr rfl (fun x _ => by rw [hcompat])
  have hQ0 : ∀ n, 0 ≤ Qg L P n := fun n => by
    unfold Qg Qm; exact mul_nonneg (by positivity) (sum_nonneg (fun x _ => sq_nonneg _))
  set X : ℕ → ℝ := fun n => Xc (L (n + 1)) (P (n + 1)) n with hXdef
  have hX0 : ∀ n, 0 ≤ X n := fun n => Xc_nonneg _ _ (hP (n + 1)) n
  -- one step: Q(n+1) ≥ Q n − C δ n + X n
  have hstep : ∀ n, Qg L P n - C * δ n + X n ≤ Qg L P (n + 1) := by
    intro n
    have hexp := Q_expansion (L (n + 1)) (P (n + 1)) n
    rw [hQc] at hexp
    have h1 : (1 - δ n) * Qg L P n ≤ (3 * ∑ a ∈ range (L (n + 1)), P (n + 1) a ^ 2) * Qg L P n :=
      mul_le_mul_of_nonneg_right (hA n) (hQ0 n)
    have h2 : δ n * Qg L P n ≤ δ n * C := mul_le_mul_of_nonneg_left (hcon n) (hδ0 n)
    show Qg L P n - C * δ n + X n ≤ Qm (L (n + 1)) (P (n + 1)) (n + 1)
    rw [hexp]
    simp only [hXdef]
    nlinarith
  -- telescoping from 0
  have htel : ∀ N, Qg L P 0 - C * ∑ n ∈ range N, δ n + ∑ n ∈ range N, X n ≤ Qg L P N := by
    intro N
    induction N with
    | zero => simp
    | succ N ih =>
      rw [sum_range_succ, sum_range_succ]
      have := hstep N
      nlinarith
  -- C ≥ 0 (since Q ≥ 0)
  have hC0 : 0 ≤ C := le_trans (hQ0 0) (hcon 0)
  -- multiplicity at K > C
  obtain ⟨K0, hK0C⟩ := exists_nat_gt C
  set K : ℕ := K0 + 1 with hK
  have hKC : C < (K : ℝ) := by rw [hK]; push_cast; linarith
  have hKpos : (0 : ℝ) < K := by rw [hK]; positivity
  obtain ⟨p, hp, N0, hS⟩ := hmult K
  set eps : ℝ := 3 * p ^ 2 * ((K : ℝ) ^ 2 - K * C) with heps
  have hgap : 0 < (K : ℝ) ^ 2 - K * C := by nlinarith [mul_pos hKpos (sub_pos.mpr hKC)]
  have heps0 : 0 < eps := by positivity
  have hXlow : ∀ n, N0 ≤ n → eps ≤ X n := by
    intro n hn
    obtain ⟨S, hSsub, hcard, ⟨r, hpar⟩, hpS⟩ := hS n hn
    have hb := ball_cauchy_schwarz (L (n + 1)) (P (n + 1)) (hP (n + 1)) (hmass (n + 1)) n S hSsub r hpar
      p hp hpS
    rw [hcard, hQc] at hb
    have h1 : (K : ℝ) * Qg L P n ≤ K * C := mul_le_mul_of_nonneg_left (hcon n) hKpos.le
    have h2 : (K : ℝ) ^ 2 - K * C ≤ X n / (3 * p ^ 2) := by simp only [hXdef]; linarith
    rw [le_div_iff₀ (by positivity)] at h2
    rw [heps]; linarith
  -- Σ_{n<N0+M} X n ≥ M·eps, but it is ≤ C + C·D
  obtain ⟨M, hM⟩ := exists_nat_gt ((C + C * D) / eps)
  have hsumX : (M : ℝ) * eps ≤ ∑ n ∈ range (N0 + M), X n := by
    rw [sum_range_add]
    have hfirst : 0 ≤ ∑ n ∈ range N0, X n := sum_nonneg (fun n _ => hX0 n)
    have : ∑ i ∈ range M, eps = (M : ℝ) * eps := by rw [sum_const, card_range, nsmul_eq_mul]
    have hsecond : (M : ℝ) * eps ≤ ∑ i ∈ range M, X (N0 + i) := by
      rw [← this]; exact sum_le_sum (fun i _ => hXlow (N0 + i) (by omega))
    linarith
  have hT := htel (N0 + M)
  have hD := hδD (N0 + M)
  have hCD : C * ∑ n ∈ range (N0 + M), δ n ≤ C * D := mul_le_mul_of_nonneg_left hD hC0
  have hQN := hcon (N0 + M)
  have hMe : C + C * D < M * eps := by rwa [div_lt_iff₀ heps0] at hM
  nlinarith [hQ0 0]

/-- Non-vacuity: the headline is the instance L n = 2·3^(n−1), P n = Pfold (L n), δ = 0. -/
theorem headline_from_generic : ∀ C : ℝ, ∃ n, C < Q n := by
  have h := generic_unbounded Lh (fun n => Pfold (Lh n)) (fun n a => Pfold_nonneg _ (Lh_pos n) a)
    (fun n => Pfold_sum _ (Lh_pos n)) compat (fun _ => 0) 0 (fun _ => le_refl 0) (fun N => by simp)
    (fun n => by simpa using Pfold_A2_ge_one (Lh (n + 1)) (Lh_pos _))
    (by
      intro K
      refine ⟨(1 / 2 : ℝ) ^ (2 * K - 1), by positivity, K, fun n hn => ?_⟩
      refine ⟨(range K).image (fun i => 2 * i + 1), ?_, ?_, ⟨1, ?_⟩, ?_⟩
      · intro a ha
        rw [mem_image] at ha
        obtain ⟨i, hi, rfl⟩ := ha
        rw [mem_range] at hi ⊢
        rw [Lh_succ]
        have := lt_three_pow n
        omega
      · rw [card_image_of_injective _ (fun a b h => by beta_reduce at h; omega), card_range]
      · intro a ha
        rw [mem_image] at ha
        obtain ⟨i, _, rfl⟩ := ha
        omega
      · intro a ha
        rw [mem_image] at ha
        obtain ⟨i, hi, rfl⟩ := ha
        rw [mem_range] at hi
        have h3 := lt_three_pow n
        refine le_trans (pow_le_pow_of_le_one (by norm_num) (by norm_num) (by omega))
          (Pfold_ge _ _ (by omega) ?_)
        rw [Lh_succ]; omega)
  intro C
  obtain ⟨n, hn⟩ := h C
  exact ⟨n, hn⟩

#print axioms generic_unbounded
#print axioms headline_from_generic
