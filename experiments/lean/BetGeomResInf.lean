import BetGeomRes
import BetAE
import Mathlib.Analysis.Normed.Group.Tannery

/-!
# Resolvent form for the infinite geometric letter law (l2_geometry §7.10, §7.11)

For g ≡ 2 (mod 3), 0 ≤ θ < 1 and the geometric letters Pgeo θ (P(a) = (1−θ)θ^{a−1}, a ≥ 1), the finite resolvent form
of `BetGeomRes` passes to the limit L → ∞ (Tannery / dominated convergence, with `BetKinf.tendsto_syrg`):

  QgInf_{n+1} = 3^{n+1} (1 + θ²) Σ_{y<3^n} O_∞(y)²,   O_∞(y) = Σ'_{a odd} P(a) · lawInf_n(T_{⌊a/2⌋} y).

Since P(2i+1) = (1−θ)θ^{2i}, O_∞ = (1−θ) Σ_i θ^{2i} U_g^i f_n = (1−θ)(I − θ²U_g)^{−1} f_n with f_n = lawInf_n and U_g the
twist permutation (BetTwistPerm). So Q_{n+1} = 3(1−θ)²(1+θ²)·3^n‖(I−θ²U_g)^{−1}f_n‖², the resolvent form of §7.10.

* `Pgeo_rec`        : Pgeo θ (2i+2) = θ · Pgeo θ (2i+1).
* `syrg_le_one`     : 0 ≤ syrg ≤ 1 on [0, 3^n) when the letter mass is ≤ 1.
* `tendsto_vec`     : the odd-letter vectors converge to O_∞.
* `QgInf_geom_resolvent` : the identity above.
-/

open Finset Filter Topology

namespace BetGeomResInf

open BetDefs BetTwist BetTwistPerm BetGeomRes BetKinf BetA10

theorem Pgeo_rec (θ : ℝ) (i : ℕ) : Pgeo θ (2 * i + 2) = θ * Pgeo θ (2 * i + 1) := by
  unfold Pgeo
  rw [if_neg (by omega), if_neg (by omega), show 2 * i + 2 - 1 = 2 * i + 1 by omega,
    show 2 * i + 1 - 1 = 2 * i by omega, pow_succ]
  ring

theorem syrg_le_one {g : ℕ} (hg : Nat.Coprime 3 g) (P : ℕ → ℝ) (hP : ∀ a, 0 ≤ P a)
    (hm : ∀ K, ∑ a ∈ range K, P a ≤ 1) (K n x : ℕ) (hx : x < 3 ^ n) : syrg g K P n x ≤ 1 := by
  rw [syrg_eq_box hg P K n x hx]
  calc ∑ w ∈ box n K, term g P n x w ≤ ∑ w ∈ box n K, wtN P w :=
        sum_le_sum (fun w _ => term_le g P hP n x w)
    _ = (∑ a ∈ range K, P a) ^ n := box_wt P n K
    _ ≤ 1 := pow_le_one₀ (sum_nonneg (fun a _ => hP a)) (hm K)

/-- Odd-letter term, supported on a < m. -/
noncomputable def oddTerm (g n : ℕ) (P f : ℕ → ℝ) (m y a : ℕ) : ℝ :=
  if a < m ∧ a % 2 = 1 then P a * f (twist g n (a / 2) y) else 0

theorem vec_eq_tsum (g n : ℕ) (P f : ℕ → ℝ) (m y : ℕ) :
    vec g n P f 1 m y = ∑' a, oddTerm g n P f m y a := by
  rw [tsum_eq_sum (s := range m) (fun a ha => by
    simp only [mem_range] at ha
    simp [oddTerm, ha])]
  unfold vec
  refine sum_congr rfl (fun a ha => ?_)
  simp [oddTerm, mem_range.mp ha]

/-- The infinite odd-letter vector O_∞(y) = Σ'_{a odd} P(a) lawInf_n(T_{a/2} y). -/
noncomputable def Oinf (g : ℕ) (P : ℕ → ℝ) (n y : ℕ) : ℝ :=
  ∑' a, if a % 2 = 1 then P a * lawInf g P n (twist g n (a / 2) y) else 0

theorem tendsto_vec {g : ℕ} (hg : Nat.Coprime 3 g) (P : ℕ → ℝ) (hP : ∀ a, 0 ≤ P a)
    (hm : ∀ K, ∑ a ∈ range K, P a ≤ 1) (hs : Summable P) (n y : ℕ) (m : ℕ → ℕ)
    (hmt : Tendsto m atTop atTop) :
    Tendsto (fun L => vec g n P (syrg g L P n) 1 (m L) y) atTop (𝓝 (Oinf g P n y)) := by
  simp_rw [vec_eq_tsum]
  unfold Oinf
  refine tendsto_tsum_of_dominated_convergence (bound := P) hs (fun a => ?_) ?_
  · by_cases ha : a % 2 = 1
    · have hl := (tendsto_syrg hg P hP hm n (twist g n (a / 2) y) (twist_lt g n _ y)).const_mul (P a)
      rw [if_pos ha]
      refine hl.congr' ?_
      filter_upwards [hmt.eventually_gt_atTop a] with L hL
      simp [oddTerm, hL, ha]
    · simp only [oddTerm, ha, and_false, ite_false]
      exact tendsto_const_nhds
  · refine Eventually.of_forall (fun L a => ?_)
    unfold oddTerm
    split_ifs
    · have h0 := syrg_nonneg g L P hP n (twist g n (a / 2) y)
      have h1 := syrg_le_one hg P hP hm L n (twist g n (a / 2) y) (twist_lt g n _ y)
      rw [Real.norm_eq_abs, abs_of_nonneg (mul_nonneg (hP a) h0)]
      nlinarith [hP a]
    · simpa using hP a

theorem summable_Pgeo {θ : ℝ} (h0 : 0 ≤ θ) (h1 : θ < 1) : Summable (Pgeo θ) :=
  summable_of_sum_range_le (fun a => Pgeo_nonneg h0 h1.le a) (BetAE.mass_range_le h0 h1)

/-- **Resolvent form, infinite geometric letters.** QgInf_{n+1} = 3^{n+1}(1+θ²)‖O_∞‖². -/
theorem QgInf_geom_resolvent {g : ℕ} (hg : g % 3 = 2) {θ : ℝ} (h0 : 0 ≤ θ) (h1 : θ < 1) (n : ℕ) :
    QgInf g (Pgeo θ) (n + 1)
      = 3 ^ (n + 1) * ((1 + θ ^ 2) * ∑ y ∈ range (3 ^ n), Oinf g (Pgeo θ) n y ^ 2) := by
  have hc := BetKinf.coprime_of_mod hg
  have hP : ∀ a, 0 ≤ Pgeo θ a := Pgeo_nonneg h0 h1.le
  have hm := BetAE.mass_range_le h0 h1
  have hs := summable_Pgeo h0 h1
  have hA : Tendsto (fun L => vec g n (Pgeo θ) (syrg g L (Pgeo θ) n) 1 L) atTop (𝓝 (Oinf g (Pgeo θ) n)) := by
    rw [tendsto_pi_nhds]
    exact fun y => tendsto_vec hc _ hP hm hs n y id tendsto_id
  have hB : Tendsto (fun L => vec g n (Pgeo θ) (syrg g L (Pgeo θ) n) 1 (L - 1)) atTop
      (𝓝 (Oinf g (Pgeo θ) n)) := by
    rw [tendsto_pi_nhds]
    exact fun y => tendsto_vec hc _ hP hm hs n y (fun L => L - 1) (tendsto_sub_atTop_nat 1)
  have hR : Tendsto (fun L => 3 ^ (n + 1) *
      (∑ y ∈ range (3 ^ n), vec g n (Pgeo θ) (syrg g L (Pgeo θ) n) 1 L y ^ 2
        + θ ^ 2 * ∑ y ∈ range (3 ^ n), vec g n (Pgeo θ) (syrg g L (Pgeo θ) n) 1 (L - 1) y ^ 2)) atTop
      (𝓝 (3 ^ (n + 1) * (∑ y ∈ range (3 ^ n), Oinf g (Pgeo θ) n y ^ 2
        + θ ^ 2 * ∑ y ∈ range (3 ^ n), Oinf g (Pgeo θ) n y ^ 2))) := by
    refine Tendsto.const_mul _ (Tendsto.add ?_ (Tendsto.const_mul _ ?_))
    · exact tendsto_finsetSum _ (fun y _ => ((continuous_apply y).tendsto _ |>.comp hA).pow 2)
    · exact tendsto_finsetSum _ (fun y _ => ((continuous_apply y).tendsto _ |>.comp hB).pow 2)
  have hQ : Tendsto (fun L => Qgm g L (Pgeo θ) (n + 1)) atTop
      (𝓝 (3 ^ (n + 1) * (∑ y ∈ range (3 ^ n), Oinf g (Pgeo θ) n y ^ 2
        + θ ^ 2 * ∑ y ∈ range (3 ^ n), Oinf g (Pgeo θ) n y ^ 2))) := by
    refine hR.congr' ?_
    filter_upwards [eventually_ge_atTop 1] with L hL
    exact (Q_geom_resolvent g L (Pgeo θ) θ hg (by simp [Pgeo]) (Pgeo_rec θ) hL n).symm
  rw [tendsto_nhds_unique (tendsto_Qgm hc (Pgeo θ) hP hm (n + 1)) hQ]
  ring

end BetGeomResInf
