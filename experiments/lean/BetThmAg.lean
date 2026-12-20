import BetBridge
import BetThmA

/-!
# Theorem A (finite averaged form) for the g-law

`BetDefs.Qgm g K P n = 3^n Σ_{x<3^n} syrg(g,n,x)²` is the collision energy of the law of
`Y_g = Σ 3^i g^{−(a_0+…+a_i)} mod 3^n` (letters `< K`, weights `P`; `syrg = lawKg` by `BetWords`).
Averaging it over the residues `g < 3^n` with `g ≡ 2 (mod 3)` (3^(n−1) of them):

`thmA_g` : if `P ≥ 0`, `Σ_{a<K} P_a ≤ 1` and `ρ = 3 Σ P_a² + 9 w₃ < 1`, then for all `n ≥ 1`
  `avg_g Q_n(g) ≤ max(avg_g Q_1, avg_g Q_2, 9/(1−ρ))`.

This combines the h-coordinate theorem `BetThmA.thmA_finite` with the bridge `BetBridge.sum_Qgm_eq`.
-/

open Finset

namespace BetThmAg

/-- Average of the g-law collision energy over the minus half mod `3^n`. -/
noncomputable def avgQ (P : ℕ → ℝ) (K n : ℕ) : ℝ :=
  (∑ g ∈ (range (3 ^ n)).filter (fun g => g % 3 = 2), BetDefs.Qgm g K P n) / 3 ^ (n - 1)

theorem avgQ_eq (P : ℕ → ℝ) (K n : ℕ) (hn : 1 ≤ n) :
    avgQ P K n = BetThmA.S P K n / 3 ^ (n - 1) := by
  unfold avgQ BetThmA.S BetAvg2.SH
  rw [BetBridge.sum_Qgm_eq P K n hn]

/-- **Theorem A (finite averaged form), g-law version.** -/
theorem thmA_g (P : ℕ → ℝ) (hP : ∀ a, 0 ≤ P a) (K : ℕ) (hsum : ∑ a : Fin K, P a ≤ 1)
    (hρ : 3 * (∑ a : Fin K, P a ^ 2) + 9 * BetThmA.w3 P K < 1) :
    ∀ n, 1 ≤ n → avgQ P K n ≤
      max (max (avgQ P K 1) (avgQ P K 2)) (9 / (1 - 3 * (∑ a : Fin K, P a ^ 2) - 9 * BetThmA.w3 P K)) := by
  intro n hn
  rw [avgQ_eq P K n hn, avgQ_eq P K 1 le_rfl, avgQ_eq P K 2 (by norm_num)]
  exact BetThmA.thmA_finite P hP K hsum hρ n hn

end BetThmAg
