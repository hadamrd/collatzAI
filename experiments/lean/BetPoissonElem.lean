import BetTwist

/-!
# Elementary finite Poisson identity (l2_geometry §1, Fourier-free form)

For g ≡ 2 (mod 3) and any finite letter alphabet [0, L) with weights P:

  Q_{n+1}(g) = 3^{n+1} · Σ_{a<L} Σ_{b<L} [a ≡ b mod 2] · P(a) P(b) · C_n(|a−b|/2),

where C_n(c) = Σ_{y<3^n} syrg_n(y) · syrg_n(T_c y) is the lag-c twisted autocorrelation of the level-n law along g²
(1 + 3·T_c y ≡ g^{2c}(1+3y) mod 3^{n+1}), and 3^n · C_n(0) = Q_n(g).

This is the identity behind Q_{n+1} = Σ_ξ W_θ(e(ξℓ/N))|κ̂(ξ)|²: summing the geometric letter weights over a gives
A₂ r^{|c|}, and Plancherel turns C_n(c) into the Fourier side. Here everything is finite and Fourier-free.

* `C` : the twisted autocorrelation.  `lag a b = |a − b| / 2`.
* `pair_term` : Σ_x gbrg_a·gbrg_b = [a ≡ b] P(a)P(b) C_n(lag a b).
* `Q_twist_expansion` : the identity above.
* `twist_zero`, `C_zero` : T_0 = id on [0, 3^n), so 3^n C_n(0) = Q_n.
-/

open Finset

namespace BetPoissonElem

open BetDefs BetParity BetTwist

/-- Lag-c twisted autocorrelation of the level-n law along g^{2c}. -/
noncomputable def C (g L : ℕ) (P : ℕ → ℝ) (n c : ℕ) : ℝ :=
  ∑ y ∈ range (3 ^ n), syrg g L P n y * syrg g L P n (twist g n c y)

/-- Half the letter distance, |a − b| / 2 (truncated subtraction: one of the two terms is 0). -/
def lag (a b : ℕ) : ℕ := (a - b + (b - a)) / 2

theorem pair_term (g L : ℕ) (P : ℕ → ℝ) (hg : g % 3 = 2) (n a b : ℕ) :
    ∑ x ∈ range (3 ^ (n + 1)), gbrg g L P n a x * gbrg g L P n b x
      = if a % 2 = b % 2 then P a * P b * C g L P n (lag a b) else 0 := by
  have hc : Nat.Coprime 3 g := by
    rw [Nat.coprime_comm, Nat.Coprime, Nat.gcd_comm, Nat.gcd_rec]
    rw [hg]; rfl
  split_ifs with hab
  · rcases le_total a b with h | h
    · obtain ⟨c, rfl⟩ : ∃ c, b = a + 2 * c := ⟨(b - a) / 2, by omega⟩
      have hl : lag a (a + 2 * c) = c := by unfold lag; omega
      rw [cross_twist g L P hc n a c, hl]
      rfl
    · obtain ⟨c, rfl⟩ : ∃ c, a = b + 2 * c := ⟨(a - b) / 2, by omega⟩
      have hl : lag (b + 2 * c) b = c := by unfold lag; omega
      have hs : ∑ x ∈ range (3 ^ (n + 1)), gbrg g L P n (b + 2 * c) x * gbrg g L P n b x
          = ∑ x ∈ range (3 ^ (n + 1)), gbrg g L P n b x * gbrg g L P n (b + 2 * c) x :=
        sum_congr rfl (fun x _ => mul_comm _ _)
      rw [hs, cross_twist g L P hc n b c, hl]
      unfold C
      ring
  · exact sum_eq_zero (fun x _ => gbrg_parity_orth g L P hg n a b x hab)

/-- **Elementary finite Poisson identity** for g ≡ 2 (mod 3). -/
theorem Q_twist_expansion (g L : ℕ) (P : ℕ → ℝ) (hg : g % 3 = 2) (n : ℕ) :
    Qgm g L P (n + 1) = 3 ^ (n + 1) * ∑ a ∈ range L, ∑ b ∈ range L,
      (if a % 2 = b % 2 then P a * P b * C g L P n (lag a b) else 0) := by
  unfold Qgm
  congr 1
  simp_rw [syrg_succ_eq, sq, sum_mul_sum]
  rw [sum_comm]
  refine sum_congr rfl (fun a _ => ?_)
  rw [sum_comm]
  exact sum_congr rfl (fun b _ => pair_term g L P hg n a b)

theorem twist_zero (g n y : ℕ) (hy : y < 3 ^ n) : twist g n 0 y = y := by
  unfold twist
  have h : 3 * y + 1 < 3 ^ (n + 1) := by rw [pow_succ]; omega
  rw [mul_zero, pow_zero, one_mul, Nat.mod_eq_of_lt h]
  omega

/-- The lag-0 autocorrelation is the collision energy: 3^n C_n(0) = Q_n. -/
theorem C_zero (g L : ℕ) (P : ℕ → ℝ) (n : ℕ) : 3 ^ n * C g L P n 0 = Qgm g L P n := by
  unfold C Qgm
  congr 1
  refine sum_congr rfl (fun y hy => ?_)
  rw [twist_zero g n y (mem_range.mp hy), sq]

end BetPoissonElem
