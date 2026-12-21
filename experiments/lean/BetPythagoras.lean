import BetTwistPerm

/-!
# Pythagoras form of the elementary Poisson identity (l2_geometry §7.1, §7.10)

Write f = syrg_n (the level-n law) and (U^i f)(y) = f(T_i y) with T_i the twist (BetTwistPerm: T_i = T_1^[i], a
permutation of [0, 3^n)). For a parity p ∈ {0,1} put

  ψ_p(y) = Σ_{a < L, a ≡ p mod 2} P(a) · f(T_{⌊a/2⌋} y).

Then (g ≡ 2 mod 3)

  Q_{n+1} = 3^{n+1} · ( Σ_y ψ_0(y)² + Σ_y ψ_1(y)² ),

i.e. Q_{n+1} = 3^{n+1}(‖Σ_i P_{2i} U^i f‖² + ‖Σ_i P_{2i+1} U^i f‖²): the two parity classes are orthogonal (BetParity)
and, inside a class, the lag-c angle is the twisted autocorrelation C_n(c) (BetTwist), which only depends on |i − j|
because T_i permutes the level (`autocorr`).

* `autocorr` : Σ_y f(T_i y) f(T_j y) = C_n(|i − j|).
* `psi`, `Q_pythagoras` : the identity above.
* `psi_U` : ψ_p = Σ P(a) U^{⌊a/2⌋} f with U = T_1 literally (iterate form, via `twist_iter`).
-/

open Finset

namespace BetPythagoras

open BetDefs BetTwist BetTwistPerm BetPoissonElem

/-- The twisted autocorrelation only depends on the lag: Σ_y f(T_i y) f(T_j y) = C_n(|i−j|). -/
theorem autocorr (g L : ℕ) (P : ℕ → ℝ) (hg : Nat.Coprime 3 g) (n i j : ℕ) :
    ∑ y ∈ range (3 ^ n), syrg g L P n (twist g n i y) * syrg g L P n (twist g n j y)
      = C g L P n (i - j + (j - i)) := by
  rcases le_total i j with h | h
  · obtain ⟨d, rfl⟩ := Nat.exists_eq_add_of_le h
    rw [show i - (i + d) + (i + d - i) = d by omega]
    unfold C
    simp_rw [twist_comp g n i d _ hg]
    exact sum_twist g n i hg (fun z => syrg g L P n z * syrg g L P n (twist g n d z))
  · obtain ⟨d, rfl⟩ := Nat.exists_eq_add_of_le h
    rw [show j + d - j + (j - (j + d)) = d by omega]
    unfold C
    simp_rw [twist_comp g n j d _ hg, mul_comm (syrg g L P n (twist g n d (twist g n j _)))]
    exact sum_twist g n j hg (fun z => syrg g L P n z * syrg g L P n (twist g n d z))

/-- The parity-p branch vector ψ_p(y) = Σ_{a<L, a%2=p} P(a) f(T_{a/2} y). -/
noncomputable def psi (g L : ℕ) (P : ℕ → ℝ) (n p y : ℕ) : ℝ :=
  ∑ a ∈ range L, if a % 2 = p then P a * syrg g L P n (twist g n (a / 2) y) else 0

theorem psi_sq (g L : ℕ) (P : ℕ → ℝ) (hg : Nat.Coprime 3 g) (n p : ℕ) :
    ∑ y ∈ range (3 ^ n), psi g L P n p y ^ 2
      = ∑ a ∈ range L, ∑ b ∈ range L,
          (if a % 2 = p ∧ b % 2 = p then P a * P b * C g L P n (lag a b) else 0) := by
  unfold psi
  simp_rw [sq, sum_mul_sum]
  rw [sum_comm]
  refine sum_congr rfl (fun a _ => ?_)
  rw [sum_comm]
  refine sum_congr rfl (fun b _ => ?_)
  by_cases ha : a % 2 = p <;> by_cases hb : b % 2 = p <;> simp only [ha, hb, if_true, if_false,
    and_true, true_and, and_false, false_and, zero_mul, mul_zero, sum_const_zero, ite_true, ite_false]
  have hl : a / 2 - b / 2 + (b / 2 - a / 2) = lag a b := by unfold lag; omega
  rw [← hl, ← autocorr g L P hg n (a / 2) (b / 2), mul_sum]
  exact sum_congr rfl (fun y _ => by ring)

/-- **Pythagoras form.** Q_{n+1} = 3^{n+1}(‖ψ_0‖² + ‖ψ_1‖²) for g ≡ 2 (mod 3). -/
theorem Q_pythagoras (g L : ℕ) (P : ℕ → ℝ) (hg : g % 3 = 2) (n : ℕ) :
    Qgm g L P (n + 1) = 3 ^ (n + 1) *
      (∑ y ∈ range (3 ^ n), psi g L P n 0 y ^ 2 + ∑ y ∈ range (3 ^ n), psi g L P n 1 y ^ 2) := by
  have hc : Nat.Coprime 3 g := by
    rw [Nat.coprime_comm, Nat.Coprime, Nat.gcd_comm, Nat.gcd_rec]
    rw [hg]; rfl
  rw [Q_twist_expansion g L P hg n, psi_sq g L P hc n 0, psi_sq g L P hc n 1, ← sum_add_distrib]
  congr 1
  refine sum_congr rfl (fun a _ => ?_)
  rw [← sum_add_distrib]
  refine sum_congr rfl (fun b _ => ?_)
  rcases Nat.mod_two_eq_zero_or_one a with ha | ha <;>
    rcases Nat.mod_two_eq_zero_or_one b with hb | hb <;> simp [ha, hb]

/-- With U = T_1 literally: ψ_p(y) = Σ_{a<L, a%2=p} P(a)·f(T_1^[⌊a/2⌋] y) on [0, 3^n), i.e. ψ_p = Σ P(a) U^{⌊a/2⌋} f. -/
theorem psi_U (g L : ℕ) (P : ℕ → ℝ) (hg : Nat.Coprime 3 g) (n p y : ℕ) (hy : y < 3 ^ n) :
    psi g L P n p y = ∑ a ∈ range L,
      if a % 2 = p then P a * syrg g L P n ((twist g n 1)^[a / 2] y) else 0 := by
  unfold psi
  refine sum_congr rfl (fun a _ => ?_)
  rw [twist_iter g n (a / 2) y hg hy]

end BetPythagoras
