import BetBarrier
import BetMassGeo

/-!
# The −1 barrier iterated: exact energies on the cosets g ≡ −1 (mod 3^s)

`BetBarrier.QgInf_barrier` gives one step, Q_{n+1}(g) = 3ρ₀·Q_n(g) when g² ≡ 1 (mod 3^{n+1}), ρ₀ = (1+θ²)/(1+θ)².
Here (the iterate that BetBarrier's docstring left as INFERENCE):
* `Q_zero` : Q_0(g) = 1 (mass 1, `BetMassGeo`).
* `Q_iter` : if g ≡ 2 (mod 3) and g² ≡ 1 (mod 3^s), then Q_n(g) = (3ρ₀)^n for every n ≤ s.
* `three_rho_ge` : 3ρ₀ ≥ 3/2 on [0,1).
* `Q_unbounded_in_g` : for every n there is g ≡ 2 (mod 3) (namely g = 3^n − 1) with Q_n(g) ≥ (3/2)^n, so
  no bound on Q_n uniform in g exists at any θ ∈ [0,1), in particular for θ > ½.
-/

open Finset

namespace BetBarrierIter

open BetDefs BetA10 BetKinf

/-- 3ρ₀ = 3(1+θ²)/(1+θ)². -/
noncomputable def lam (θ : ℝ) : ℝ := 3 * (1 + θ ^ 2) / (1 + θ) ^ 2

theorem Q_zero {g : ℕ} (hg : Nat.Coprime 3 g) {θ : ℝ} (h0 : 0 ≤ θ) (h1 : θ < 1) :
    QgInf g (Pgeo θ) 0 = 1 := by
  have h := BetMassGeo.lawInf_mass_geo hg h0 h1 0
  unfold QgInf
  simp only [pow_zero, one_mul, range_one, sum_singleton] at h ⊢
  rw [h, one_pow]

theorem Q_iter {g : ℕ} (hg : g % 3 = 2) {θ : ℝ} (h0 : 0 ≤ θ) (h1 : θ < 1) {s : ℕ}
    (hsq : g ^ 2 % 3 ^ s = 1) (n : ℕ) (hn : n ≤ s) : QgInf g (Pgeo θ) n = lam θ ^ n := by
  have hcop : Nat.Coprime 3 g := by
    rw [Nat.Prime.coprime_iff_not_dvd Nat.prime_three]; omega
  induction n with
  | zero => rw [pow_zero]; exact Q_zero hcop h0 h1
  | succ m ih =>
    have hsq' : g ^ 2 % 3 ^ (m + 1) = 1 := by
      have hd : 3 ^ (m + 1) ∣ 3 ^ s := pow_dvd_pow 3 hn
      have := Nat.mod_mod_of_dvd (g ^ 2) hd
      rw [hsq] at this
      rw [← this]
      exact Nat.mod_eq_of_lt (Nat.one_lt_pow (by omega) (by norm_num))
    rw [BetBarrier.QgInf_barrier hg h0 h1 m hsq', ih (by omega), pow_succ, lam]
    ring

theorem three_rho_ge {θ : ℝ} (h0 : 0 ≤ θ) (h1 : θ < 1) : 3 / 2 ≤ lam θ := by
  unfold lam
  rw [le_div_iff₀ (by positivity)]
  nlinarith [sq_nonneg (1 - θ)]

/-- g = 3^n − 1 satisfies g ≡ 2 (mod 3) (n ≥ 1) and g² ≡ 1 (mod 3^n). -/
theorem m1_sq (n : ℕ) (hn : 1 ≤ n) : (3 ^ n - 1) ^ 2 % 3 ^ n = 1 % 3 ^ n := by
  have h2 : 2 ≤ 3 ^ n := by
    calc 2 ≤ 3 ^ 1 := by norm_num
      _ ≤ 3 ^ n := Nat.pow_le_pow_right (by norm_num) hn
  have h1 : 1 ≤ 3 ^ n := by omega
  have : (3 ^ n - 1) ^ 2 = 3 ^ n * (3 ^ n - 2) + 1 := by
    zify [h1, h2]
    ring
  rw [this, Nat.mul_add_mod]

theorem Q_unbounded_in_g {θ : ℝ} (h0 : 0 ≤ θ) (h1 : θ < 1) (n : ℕ) (hn : 1 ≤ n) :
    ∃ g, g % 3 = 2 ∧ (3 / 2 : ℝ) ^ n ≤ QgInf g (Pgeo θ) n := by
  refine ⟨3 ^ n - 1, ?_, ?_⟩
  · have h3 : 3 ^ n % 3 = 0 := by
      obtain ⟨k, rfl⟩ : ∃ k, n = k + 1 := ⟨n - 1, by omega⟩
      rw [pow_succ, Nat.mul_mod_left]
    have : 3 ≤ 3 ^ n := by
      calc 3 = 3 ^ 1 := by norm_num
        _ ≤ 3 ^ n := Nat.pow_le_pow_right (by norm_num) hn
    omega
  · have hg : (3 ^ n - 1) % 3 = 2 := by
      have h3 : 3 ^ n % 3 = 0 := by
        obtain ⟨k, rfl⟩ : ∃ k, n = k + 1 := ⟨n - 1, by omega⟩
        rw [pow_succ, Nat.mul_mod_left]
      have : 3 ≤ 3 ^ n := by
        calc 3 = 3 ^ 1 := by norm_num
          _ ≤ 3 ^ n := Nat.pow_le_pow_right (by norm_num) hn
      omega
    have hsq : (3 ^ n - 1) ^ 2 % 3 ^ n = 1 := by
      rw [m1_sq n hn]
      exact Nat.mod_eq_of_lt (Nat.one_lt_pow (by omega) (by norm_num))
    rw [Q_iter hg h0 h1 hsq n le_rfl]
    exact pow_le_pow_left₀ (by norm_num) (three_rho_ge h0 h1) n

end BetBarrierIter
