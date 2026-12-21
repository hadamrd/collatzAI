import BetParity

/-!
# Universal one-step growth bound (top of the Harnack band, l2_geometry §6.2)

For a multiplier g ≡ 2 (mod 3), any finite alphabet [0, L) and nonnegative weights P:

  Q_{n+1}(g) ≤ 3 · ((Σ_{a even} P a)² + (Σ_{a odd} P a)²) · Q_n(g).

Proof: branches of different letter parity are orthogonal (`BetParity`), so Q_{n+1} is a sum of two squared norms,
and each is bounded by pointwise Cauchy–Schwarz plus the branch bijection (`branch_sum_g`). No Fourier analysis.

With geometric letters P(a) = (1−θ)θ^{a−1}, a ≥ 1, the factor tends to 3(1+θ²)/(1+θ)² = 3ρ₀ = W_θ(1), i.e. 5/3 at
θ = ½. It is attained by g ≡ −1 (the barrier: all phases resonant), so the bound is sharp (checked in e271).

* `gw` : the Cauchy–Schwarz companion weight of a branch piece.
* `gw_sum` : Σ_x gw a x = P a · Σ_y syrg_n(y)².
* `sq_split` : (Σ_a gbrg_a x)² = (Σ_even)² + (Σ_odd)².
* `Q_succ_le` : the bound.
-/

open Finset

namespace BetGrowth

open BetDefs BetParity

theorem coprime_of_mod (g : ℕ) (hg : g % 3 = 2) : Nat.Coprime 3 g := by
  rw [Nat.coprime_comm, Nat.Coprime, Nat.gcd_comm, Nat.gcd_rec, hg]; rfl

/-- Cauchy–Schwarz companion: P a · (child mass)² on valid residues, 0 elsewhere. -/
noncomputable def gw (g L : ℕ) (P : ℕ → ℝ) (n a x : ℕ) : ℝ :=
  if g ^ a * x % 3 ^ (n + 1) % 3 = 1 then P a * (syrg g L P n (g ^ a * x % 3 ^ (n + 1) / 3)) ^ 2 else 0

theorem gw_sum (g L : ℕ) (P : ℕ → ℝ) (hg : Nat.Coprime 3 g) (n a : ℕ) :
    ∑ x ∈ range (3 ^ (n + 1)), gw g L P n a x = P a * ∑ y ∈ range (3 ^ n), (syrg g L P n y) ^ 2 := by
  have h := branch_sum_g g n a hg (fun y => P a * (syrg g L P n y) ^ 2)
  rw [mul_sum, ← h, sum_filter]
  rfl

theorem sq_le_mul (g L : ℕ) (P : ℕ → ℝ) (hP : ∀ a, 0 ≤ P a) (n a x : ℕ) :
    (gbrg g L P n a x) ^ 2 ≤ P a * gw g L P n a x := by
  unfold gbrg gw
  split_ifs
  · nlinarith [hP a]
  · simp

theorem sq_split (g L : ℕ) (P : ℕ → ℝ) (hg : g % 3 = 2) (n x : ℕ) :
    (∑ a ∈ range L, gbrg g L P n a x) ^ 2
      = (∑ a ∈ (range L).filter (fun a => a % 2 = 0), gbrg g L P n a x) ^ 2
        + (∑ a ∈ (range L).filter (fun a => ¬ a % 2 = 0), gbrg g L P n a x) ^ 2 := by
  have hcross : (∑ a ∈ (range L).filter (fun a => a % 2 = 0), gbrg g L P n a x) *
      (∑ b ∈ (range L).filter (fun a => ¬ a % 2 = 0), gbrg g L P n b x) = 0 := by
    rw [sum_mul_sum]
    refine sum_eq_zero (fun a ha => sum_eq_zero (fun b hb => ?_))
    simp only [mem_filter] at ha hb
    exact gbrg_parity_orth g L P hg n a b x (by omega)
  rw [← sum_filter_add_sum_filter_not (range L) (fun a => a % 2 = 0)]
  have hsq : ∀ A B : ℝ, (A + B) ^ 2 = A ^ 2 + B ^ 2 + 2 * (A * B) := fun A B => by ring
  rw [hsq, hcross]
  ring

/-- Pointwise Cauchy–Schwarz on one parity class. -/
theorem class_cs (g L : ℕ) (P : ℕ → ℝ) (hP : ∀ a, 0 ≤ P a) (n x : ℕ) (S : Finset ℕ) :
    (∑ a ∈ S, gbrg g L P n a x) ^ 2 ≤ (∑ a ∈ S, P a) * ∑ a ∈ S, gw g L P n a x := by
  refine sum_sq_le_sum_mul_sum_of_sq_le_mul S (fun a _ => hP a) (fun a _ => ?_)
    (fun a _ => sq_le_mul g L P hP n a x)
  unfold gw
  split_ifs
  · exact mul_nonneg (hP a) (sq_nonneg _)
  · exact le_refl 0

/-- **Universal growth bound**: Q_{n+1} ≤ 3((Σ_even P)² + (Σ_odd P)²) Q_n for g ≡ 2 (mod 3), P ≥ 0. -/
theorem Q_succ_le (g L : ℕ) (P : ℕ → ℝ) (hg : g % 3 = 2) (hP : ∀ a, 0 ≤ P a) (n : ℕ) :
    Qgm g L P (n + 1) ≤ 3 * ((∑ a ∈ (range L).filter (fun a => a % 2 = 0), P a) ^ 2
      + (∑ a ∈ (range L).filter (fun a => ¬ a % 2 = 0), P a) ^ 2) * Qgm g L P n := by
  have hc := coprime_of_mod g hg
  set E := (range L).filter (fun a => a % 2 = 0)
  set O := (range L).filter (fun a => ¬ a % 2 = 0)
  set T := ∑ y ∈ range (3 ^ n), (syrg g L P n y) ^ 2
  have hpt : ∀ x, (syrg g L P (n + 1) x) ^ 2 ≤
      (∑ a ∈ E, P a) * (∑ a ∈ E, gw g L P n a x) + (∑ a ∈ O, P a) * (∑ a ∈ O, gw g L P n a x) := by
    intro x
    rw [syrg_succ_eq, sq_split g L P hg n x]
    exact add_le_add (class_cs g L P hP n x E) (class_cs g L P hP n x O)
  have hsum : ∑ x ∈ range (3 ^ (n + 1)), (syrg g L P (n + 1) x) ^ 2 ≤
      ((∑ a ∈ E, P a) ^ 2 + (∑ a ∈ O, P a) ^ 2) * T := by
    calc ∑ x ∈ range (3 ^ (n + 1)), (syrg g L P (n + 1) x) ^ 2
        ≤ ∑ x ∈ range (3 ^ (n + 1)), ((∑ a ∈ E, P a) * (∑ a ∈ E, gw g L P n a x)
            + (∑ a ∈ O, P a) * (∑ a ∈ O, gw g L P n a x)) := sum_le_sum (fun x _ => hpt x)
      _ = (∑ a ∈ E, P a) * (∑ a ∈ E, ∑ x ∈ range (3 ^ (n + 1)), gw g L P n a x)
            + (∑ a ∈ O, P a) * (∑ a ∈ O, ∑ x ∈ range (3 ^ (n + 1)), gw g L P n a x) := by
          rw [sum_add_distrib, ← mul_sum, ← mul_sum, sum_comm (s := range (3 ^ (n + 1))),
            sum_comm (s := range (3 ^ (n + 1)))]
      _ = ((∑ a ∈ E, P a) ^ 2 + (∑ a ∈ O, P a) ^ 2) * T := by
          simp_rw [gw_sum g L P hc n]
          rw [← sum_mul, ← sum_mul]
          ring
  unfold Qgm
  have h3 : (0 : ℝ) ≤ 3 ^ (n + 1) := by positivity
  calc (3 : ℝ) ^ (n + 1) * ∑ x ∈ range (3 ^ (n + 1)), (syrg g L P (n + 1) x) ^ 2
      ≤ 3 ^ (n + 1) * (((∑ a ∈ E, P a) ^ 2 + (∑ a ∈ O, P a) ^ 2) * T) :=
        mul_le_mul_of_nonneg_left hsum h3
    _ = 3 * ((∑ a ∈ E, P a) ^ 2 + (∑ a ∈ O, P a) ^ 2) * (3 ^ n * T) := by rw [pow_succ]; ring

end BetGrowth
