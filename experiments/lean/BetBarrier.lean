import BetGeomResInf
import BetGrowth

/-!
# The barrier g ≡ −1 is exactly multiplicative (l2_geometry §7.10–7.11, outline §5d barrier)

If g ≡ 2 (mod 3) and g² ≡ 1 (mod 3^{n+1}) (i.e. g ≡ −1 mod 3^{n+1}), every twist is the identity on [0, 3^n), so the
resolvent of `BetGeomResInf` is the scalar (1−θ²)^{−1} and, for the infinite geometric letters with 0 ≤ θ < 1,

  QgInf_{n+1} = 3(1+θ²)/(1+θ)² · QgInf_n          (= 5/3 · QgInf_n at θ = ½).

The identity holds level by level: for a fixed g it applies for n + 1 ≤ v₃(g + 1), so the barrier is the coset
g ≡ −1 (mod 3^s) with s growing. Iterating it (INFERENCE: the iterate is not stated here) gives Q_n = (3ρ₀)^n Q_0 on
that coset for n ≤ s, with ρ₀ = (1+θ²)/(1+θ)² (5/9 at θ = ½) and 3ρ₀ > 3/2 on [0, 1). For each fixed n, Q_n(g)
depends only on g mod 3^{n+1}, so max_g Q_n is finite, but max_g Q_n ≥ (3ρ₀)^n Q_0 → ∞ as n → ∞: no bound uniform in
g and n exists at any θ.

The matching upper bound (`QgInf_succ_le`, the L → ∞ limit of `BetGrowth.Q_succ_le`) holds for every g ≡ 2 (mod 3):
QgInf_{n+1} ≤ 3ρ₀ · QgInf_n. Together with `QgInf_barrier`, 3ρ₀ is the largest possible one-step factor, attained on
g ≡ −1 (mod 3^{n+1}) (stated as a ratio this also needs QgInf_n > 0, which is not proved here).

* `twist_of_sq` : g² ≡ 1 (mod 3^{n+1}) → T_c y = y on [0, 3^n).
* `hasSum_odd_Pgeo` : Σ_{a odd} Pgeo θ a = 1/(1+θ).
* `QgInf_barrier` : the identity above.
* `hasSum_even_Pgeo` : Σ_{a even} Pgeo θ a = θ/(1+θ).
* `QgInf_succ_le` : QgInf_{n+1} ≤ 3(1+θ²)/(1+θ)² · QgInf_n for every g ≡ 2 (mod 3).
-/

open Finset Filter Topology

namespace BetBarrier

open BetDefs BetTwist BetKinf BetA10 BetGeomResInf

theorem twist_of_sq (g n c y : ℕ) (h : g ^ 2 % 3 ^ (n + 1) = 1) (hy : y < 3 ^ n) : twist g n c y = y := by
  unfold twist
  have hp : g ^ (2 * c) % 3 ^ (n + 1) = 1 % 3 ^ (n + 1) := by
    rw [pow_mul, Nat.pow_mod, h, one_pow]
  have hlt : 3 * y + 1 < 3 ^ (n + 1) := by rw [pow_succ]; omega
  rw [Nat.mul_mod, hp, ← Nat.mul_mod, one_mul, Nat.mod_eq_of_lt hlt]
  omega

theorem hasSum_odd_Pgeo {θ : ℝ} (h0 : 0 ≤ θ) (h1 : θ < 1) :
    HasSum (fun a => if a % 2 = 1 then Pgeo θ a else 0) (1 / (1 + θ)) := by
  have hinj : Function.Injective (fun k : ℕ => 2 * k + 1) := fun a b h => by simp only at h; omega
  rw [← hinj.hasSum_iff (fun a ha => by
    rw [if_neg]
    intro h2
    exact ha ⟨a / 2, by simp only; omega⟩)]
  have hr : HasSum (fun k : ℕ => (1 - θ) * (θ ^ 2) ^ k) ((1 - θ) * (1 - θ ^ 2)⁻¹) :=
    (hasSum_geometric_of_lt_one (sq_nonneg θ) (by nlinarith)).mul_left (1 - θ)
  have he : (1 - θ) * (1 - θ ^ 2)⁻¹ = 1 / (1 + θ) := by
    have h2 : (1 : ℝ) - θ ≠ 0 := by linarith
    have h3 : (1 : ℝ) + θ ≠ 0 := by linarith
    rw [show (1 : ℝ) - θ ^ 2 = (1 - θ) * (1 + θ) by ring, mul_inv, ← mul_assoc, mul_inv_cancel₀ h2, one_mul,
      one_div]
  rw [he] at hr
  refine hr.congr_fun (fun k => ?_)
  simp only [Function.comp, show (2 * k + 1) % 2 = 1 by omega, ite_true, Pgeo,
    show 2 * k + 1 ≠ 0 by omega, ite_false, show 2 * k + 1 - 1 = 2 * k by omega, pow_mul]

/-- **Barrier.** g ≡ 2 (mod 3), g² ≡ 1 (mod 3^{n+1}), 0 ≤ θ < 1: QgInf_{n+1} = 3(1+θ²)/(1+θ)² · QgInf_n. -/
theorem QgInf_barrier {g : ℕ} (hg : g % 3 = 2) {θ : ℝ} (h0 : 0 ≤ θ) (h1 : θ < 1) (n : ℕ)
    (hsq : g ^ 2 % 3 ^ (n + 1) = 1) :
    QgInf g (Pgeo θ) (n + 1) = 3 * (1 + θ ^ 2) / (1 + θ) ^ 2 * QgInf g (Pgeo θ) n := by
  have hO : ∀ y ∈ range (3 ^ n), Oinf g (Pgeo θ) n y = lawInf g (Pgeo θ) n y / (1 + θ) := by
    intro y hy
    have hy' := mem_range.mp hy
    unfold Oinf
    have hc : (fun a => if a % 2 = 1 then Pgeo θ a * lawInf g (Pgeo θ) n (twist g n (a / 2) y) else 0)
        = fun a => (if a % 2 = 1 then Pgeo θ a else 0) * lawInf g (Pgeo θ) n y := by
      funext a
      rw [twist_of_sq g n (a / 2) y hsq hy']
      split_ifs <;> ring
    rw [hc, tsum_mul_right, (hasSum_odd_Pgeo h0 h1).tsum_eq]
    ring
  rw [QgInf_geom_resolvent hg h0 h1 n, sum_congr rfl (fun y hy => by rw [hO y hy])]
  unfold QgInf
  have h3 : (1 : ℝ) + θ ≠ 0 := by linarith
  simp_rw [div_pow, div_eq_mul_inv]
  rw [← sum_mul, pow_succ]
  ring

theorem hasSum_even_Pgeo {θ : ℝ} (h0 : 0 ≤ θ) (h1 : θ < 1) :
    HasSum (fun a => if a % 2 = 0 then Pgeo θ a else 0) (θ / (1 + θ)) := by
  have hinj : Function.Injective (fun k : ℕ => 2 * k + 2) := fun a b h => by simp only at h; omega
  rw [← hinj.hasSum_iff (fun a ha => by
    by_cases h : a % 2 = 0
    · have h00 : a = 0 := by
        by_contra hne
        exact ha ⟨(a - 2) / 2, by simp only; omega⟩
      subst h00
      simp [Pgeo]
    · simp [h])]
  have hr : HasSum (fun k : ℕ => θ * (1 - θ) * (θ ^ 2) ^ k) (θ * (1 - θ) * (1 - θ ^ 2)⁻¹) :=
    (hasSum_geometric_of_lt_one (sq_nonneg θ) (by nlinarith)).mul_left (θ * (1 - θ))
  have he : θ * (1 - θ) * (1 - θ ^ 2)⁻¹ = θ / (1 + θ) := by
    have h2 : (1 : ℝ) - θ ≠ 0 := by linarith
    rw [show (1 : ℝ) - θ ^ 2 = (1 - θ) * (1 + θ) by ring, mul_inv, mul_assoc θ, ← mul_assoc (1 - θ),
      mul_inv_cancel₀ h2, one_mul, div_eq_mul_inv]
  rw [he] at hr
  refine hr.congr_fun (fun k => ?_)
  simp only [Function.comp, show (2 * k + 2) % 2 = 0 by omega, ite_true, Pgeo,
    show 2 * k + 2 ≠ 0 by omega, ite_false, show 2 * k + 2 - 1 = 2 * k + 1 by omega]
  rw [pow_succ, pow_mul]
  ring

/-- **Sharp one-step bound, infinite letters.** QgInf_{n+1} ≤ 3(1+θ²)/(1+θ)² · QgInf_n (g ≡ 2 mod 3, 0 ≤ θ < 1). -/
theorem QgInf_succ_le {g : ℕ} (hg : g % 3 = 2) {θ : ℝ} (h0 : 0 ≤ θ) (h1 : θ < 1) (n : ℕ) :
    QgInf g (Pgeo θ) (n + 1) ≤ 3 * (1 + θ ^ 2) / (1 + θ) ^ 2 * QgInf g (Pgeo θ) n := by
  have hc := BetKinf.coprime_of_mod hg
  have hP : ∀ a, 0 ≤ Pgeo θ a := Pgeo_nonneg h0 h1.le
  have hm := BetAE.mass_range_le h0 h1
  have tE : Tendsto (fun L => ∑ a ∈ (range L).filter (fun a => a % 2 = 0), Pgeo θ a) atTop
      (𝓝 (θ / (1 + θ))) :=
    (hasSum_even_Pgeo h0 h1).tendsto_sum_nat.congr (fun L => (sum_filter _ _).symm)
  have hO' : HasSum (fun a => if ¬ a % 2 = 0 then Pgeo θ a else 0) (1 / (1 + θ)) :=
    (hasSum_odd_Pgeo h0 h1).congr_fun (fun a => by
      rcases Nat.mod_two_eq_zero_or_one a with h | h <;> simp [h])
  have tO : Tendsto (fun L => ∑ a ∈ (range L).filter (fun a => ¬ a % 2 = 0), Pgeo θ a) atTop
      (𝓝 (1 / (1 + θ))) :=
    hO'.tendsto_sum_nat.congr (fun L => (sum_filter _ _).symm)
  have hr := ((((tE.pow 2).add (tO.pow 2)).const_mul 3).mul (tendsto_Qgm hc (Pgeo θ) hP hm n))
  have hle := le_of_tendsto_of_tendsto' (tendsto_Qgm hc (Pgeo θ) hP hm (n + 1)) hr
    (fun L => BetGrowth.Q_succ_le g L (Pgeo θ) hg hP n)
  have h3 : (1 : ℝ) + θ ≠ 0 := by linarith
  convert hle using 1
  field_simp
  ring

end BetBarrier
