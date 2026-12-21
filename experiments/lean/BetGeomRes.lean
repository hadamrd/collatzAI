import BetPythagoras

/-!
# Finite resolvent form for geometric-type letters (l2_geometry §7.10, §7.11)

For a vector f on [0, 3^n) and letter weights P, put (U^i f)(y) = f(T_i y) and

  E_m(y) = Σ_{a<m, a even} P(a) f(T_{a/2} y),   O_m(y) = Σ_{a<m, a odd} P(a) f(T_{a/2} y).

If P(0) = 0 and P(2i+2) = θ·P(2i+1) for all i (true for P(a) = (1−θ)θ^{a−1}, a ≥ 1), then (`even_eq_shift_odd`)

  E_{m+1}(y) = θ · O_m(T_1 y),

so the even branch is the odd branch with one fewer letter, shifted by U_g and scaled by θ. With the Pythagoras form
(BetPythagoras) and the twist-invariance of sums (BetTwistPerm) this gives (`Q_geom_resolvent`, g ≡ 2 mod 3, L ≥ 1)

  Q_{n+1} = 3^{n+1} · ( ‖O_L‖² + θ² ‖O_{L−1}‖² ),

whose L → ∞ limit (not proved here; see `BetGeomResInf.QgInf_geom_resolvent`) is Q_{n+1}/Q_n = 3(1−θ)²(1+θ²)‖(I−θ²U_g)^{−1}f_n‖²/‖f_n‖² (O_∞ = (1−θ)(I−θ²U_g)^{−1}f_n).
-/

open Finset

namespace BetGeomRes

open BetDefs BetTwist BetTwistPerm BetPoissonElem BetPythagoras

/-- Parity-p branch vector of a general f with m letters. -/
noncomputable def vec (g n : ℕ) (P : ℕ → ℝ) (f : ℕ → ℝ) (p m y : ℕ) : ℝ :=
  ∑ a ∈ range m, if a % 2 = p then P a * f (twist g n (a / 2) y) else 0

theorem even_eq_shift_odd (g n : ℕ) (P f : ℕ → ℝ) (θ : ℝ) (hg : Nat.Coprime 3 g)
    (h0 : P 0 = 0) (hrec : ∀ i, P (2 * i + 2) = θ * P (2 * i + 1)) (m y : ℕ) :
    vec g n P f 0 (m + 1) y = θ * vec g n P f 1 m (twist g n 1 y) := by
  induction m with
  | zero => simp [vec, h0]
  | succ m ih =>
    unfold vec at ih ⊢
    rw [sum_range_succ, ih, sum_range_succ, mul_add]
    congr 1
    rcases Nat.even_or_odd' m with ⟨i, rfl | rfl⟩
    · have h1 : (2 * i + 1) % 2 = 1 := by omega
      have h2 : (2 * i) % 2 = 0 := by omega
      simp [h1, h2]
    · have h1 : (2 * i + 1 + 1) % 2 = 0 := by omega
      have h2 : (2 * i + 1) % 2 = 1 := by omega
      have h3 : (2 * i + 1 + 1) / 2 = 1 + i := by omega
      have h4 : (2 * i + 1) / 2 = i := by omega
      rw [if_pos h1, if_pos h2, h3, h4, twist_comp g n 1 i y hg,
        show 2 * i + 1 + 1 = 2 * i + 2 by ring, hrec i]
      ring

/-- **Finite resolvent form.** For g ≡ 2 (mod 3), P(0) = 0, P(2i+2) = θP(2i+1), L ≥ 1:
Q_{n+1} = 3^{n+1}(‖O_L‖² + θ²‖O_{L−1}‖²), with O the odd-letter vector of the level-n law. -/
theorem Q_geom_resolvent (g L : ℕ) (P : ℕ → ℝ) (θ : ℝ) (hg : g % 3 = 2)
    (h0 : P 0 = 0) (hrec : ∀ i, P (2 * i + 2) = θ * P (2 * i + 1)) (hL : 1 ≤ L) (n : ℕ) :
    Qgm g L P (n + 1) = 3 ^ (n + 1) *
      (∑ y ∈ range (3 ^ n), vec g n P (syrg g L P n) 1 L y ^ 2
        + θ ^ 2 * ∑ y ∈ range (3 ^ n), vec g n P (syrg g L P n) 1 (L - 1) y ^ 2) := by
  have hc : Nat.Coprime 3 g := by
    rw [Nat.coprime_comm, Nat.Coprime, Nat.gcd_comm, Nat.gcd_rec]
    rw [hg]; rfl
  rw [Q_pythagoras g L P hg n, add_comm (∑ y ∈ range (3 ^ n), psi g L P n 0 y ^ 2)]
  congr 2
  obtain ⟨m, rfl⟩ : ∃ m, L = m + 1 := ⟨L - 1, by omega⟩
  rw [show m + 1 - 1 = m by omega, mul_sum]
  have he : ∀ y, psi g (m + 1) P n 0 y = θ * vec g n P (syrg g (m + 1) P n) 1 m (twist g n 1 y) :=
    fun y => even_eq_shift_odd g n P _ θ hc h0 hrec m y
  simp_rw [he, mul_pow]
  exact sum_twist g n 1 hc (fun z => θ ^ 2 * vec g n P (syrg g (m + 1) P n) 1 m z ^ 2)

end BetGeomRes
