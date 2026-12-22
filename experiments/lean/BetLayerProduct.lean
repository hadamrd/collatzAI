import BetLayerInf
import BetGeomResInf

/-!
# The layer product law in resolvent form (l2_geometry §6, §7.12)

Infinite geometric letters P = Pgeo θ (0 ≤ θ < 1), g ≡ 2 (mod 3). Write f_m = lawInf_m (the law of Y_g mod 3^m) and
define the **new layer** at level n+1

  h(y) = f_{n+1}(y) − f_n(y mod 3^n) / 3          (y < 3^{n+1}),

the component of f_{n+1} orthogonal to the lifts of level-n vectors (`hv_orth`). With O(u)(y) = Σ'_{a odd} P(a) u(T_{a/2} y)
(the operator of `BetGeomResInf`; O = (1−θ)(I − θ²U_g)^{−1} is the Neumann-series reading, INFERENCE, not in Lean), the increments δ_m = Q_m − Q_{m−1} satisfy

  δ_{n+1} = 3^{n+1} ‖h‖²                         (`delta_layer`),
  δ_{n+2} = 3^{n+2} (1+θ²) ‖O h‖²                 (`delta_layer_succ`).

So, when δ_{n+1} > 0 (not proved here), the layer quotient δ_{n+2}/δ_{n+1} = 3(1+θ²)‖O h‖²/‖h‖² is a Rayleigh quotient
of O on the new layer alone: the lifted part of f_{n+1} contributes exactly Q_{n+1} at the next level and nothing to the
increment. That it equals λ_{n+1} of §6 (the Fourier-layer quotient) is VERIFIED (e282, 1.4e−14), not Lean.
UPDATE 2026-12-22: the Fourier form is now LEAN: `BetLayerPoisson.layer_poisson` / `layer_quotient` (with
`BetLayerFourier.layer_parseval`).

* `lift_sum`, `fiber_sum` : finite bookkeeping for lifts and fibres of reduction mod 3^n.
* `Ov`, `summable_Ov`, `Ov_add`, `Ov_lift`, `Ov_orth` : the resolvent operator is linear, commutes with lifting
  (`BetLayer.twist_red`), and preserves the new layer (`BetLayer.orth_twist`).
-/

open Finset Filter Topology

namespace BetLayerProduct

open BetDefs BetTwist BetTwistPerm BetKinf BetA10 BetGeomResInf BetLayer BetLayerInf

theorem lift_sum (M k : ℕ) (F : ℕ → ℝ) :
    ∑ y ∈ range (k * M), F (y % M) = k * ∑ z ∈ range M, F z := by
  induction k with
  | zero => simp
  | succ k ih =>
    rw [show (k + 1) * M = k * M + M by ring, sum_range_add, ih]
    have h : ∑ x ∈ range M, F ((k * M + x) % M) = ∑ z ∈ range M, F z :=
      sum_congr rfl (fun x hx => by
        rw [Nat.add_comm, Nat.add_mul_mod_self_right, Nat.mod_eq_of_lt (mem_range.mp hx)])
    rw [h]
    push_cast
    ring

theorem lift_sum3 (n : ℕ) (F : ℕ → ℝ) :
    ∑ y ∈ range (3 ^ (n + 1)), F (y % 3 ^ n) = 3 * ∑ z ∈ range (3 ^ n), F z := by
  have := lift_sum (3 ^ n) 3 F
  rw [← pow_succ'] at this
  rw [this]
  norm_num

theorem fiber_sum (n : ℕ) (F G : ℕ → ℝ) :
    ∑ y ∈ range (3 ^ (n + 1)), F y * G (y % 3 ^ n)
      = ∑ z ∈ range (3 ^ n), G z * ∑ y ∈ (range (3 ^ (n + 1))).filter (fun y => y % 3 ^ n = z), F y := by
  rw [← sum_fiberwise_of_maps_to (s := range (3 ^ (n + 1))) (t := range (3 ^ n)) (g := fun y => y % 3 ^ n)
    (fun y _ => mem_range.mpr (Nat.mod_lt _ (by positivity)))]
  refine sum_congr rfl (fun z _ => ?_)
  rw [mul_sum]
  refine sum_congr rfl (fun y hy => ?_)
  have hz : y % 3 ^ n = z := (mem_filter.mp hy).2
  rw [hz]
  ring

/-- The new layer h(y) = f_{n+1}(y) − f_n(y mod 3^n)/3. -/
noncomputable def hv (g : ℕ) (θ : ℝ) (n y : ℕ) : ℝ :=
  lawInf g (Pgeo θ) (n + 1) y - lawInf g (Pgeo θ) n (y % 3 ^ n) / 3

theorem hv_orth {g : ℕ} (hg : g % 3 = 2) {θ : ℝ} (h0 : 0 ≤ θ) (h1 : θ < 1) (n : ℕ) (G : ℕ → ℝ) :
    ∑ y ∈ range (3 ^ (n + 1)), hv g θ n y * G (y % 3 ^ n) = 0 := by
  have hc := BetKinf.coprime_of_mod hg
  simp only [hv, sub_mul, sum_sub_distrib]
  rw [fiber_sum n (lawInf g (Pgeo θ) (n + 1)) G,
    lift_sum3 n (fun z => lawInf g (Pgeo θ) n z / 3 * G z), sub_eq_zero, mul_sum]
  refine sum_congr rfl (fun z hz => ?_)
  rw [lawInf_marg hc h0 h1 n z (mem_range.mp hz)]
  ring

/-- **δ_{n+1} = 3^{n+1}‖h‖².** -/
theorem delta_layer {g : ℕ} (hg : g % 3 = 2) {θ : ℝ} (h0 : 0 ≤ θ) (h1 : θ < 1) (n : ℕ) :
    QgInf g (Pgeo θ) (n + 1) - QgInf g (Pgeo θ) n = 3 ^ (n + 1) * ∑ y ∈ range (3 ^ (n + 1)), hv g θ n y ^ 2 := by
  unfold QgInf
  have e : ∀ y, lawInf g (Pgeo θ) (n + 1) y ^ 2 = hv g θ n y ^ 2
      + 2 / 3 * (hv g θ n y * lawInf g (Pgeo θ) n (y % 3 ^ n)) + 1 / 9 * lawInf g (Pgeo θ) n (y % 3 ^ n) ^ 2 := by
    intro y; simp only [hv]; ring
  rw [sum_congr rfl (fun y _ => e y), sum_add_distrib, sum_add_distrib, ← mul_sum, ← mul_sum,
    hv_orth hg h0 h1 n (lawInf g (Pgeo θ) n), lift_sum3 n (fun z => lawInf g (Pgeo θ) n z ^ 2), pow_succ]
  ring

/-- The resolvent operator at level m applied to a vector u. -/
noncomputable def Ov (g : ℕ) (P : ℕ → ℝ) (m : ℕ) (u : ℕ → ℝ) (y : ℕ) : ℝ :=
  ∑' a, if a % 2 = 1 then P a * u (twist g m (a / 2) y) else 0

theorem summable_Ov {θ : ℝ} (h0 : 0 ≤ θ) (h1 : θ < 1) (g m : ℕ) (u : ℕ → ℝ) (y : ℕ) :
    Summable (fun a => if a % 2 = 1 then Pgeo θ a * u (twist g m (a / 2) y) else 0) := by
  set B := ∑ x ∈ range (3 ^ m), |u x|
  have hB : 0 ≤ B := sum_nonneg (fun x _ => abs_nonneg _)
  refine Summable.of_norm_bounded ((summable_Pgeo h0 h1).mul_right B) (fun a => ?_)
  have hP := Pgeo_nonneg h0 h1.le a
  have hu : |u (twist g m (a / 2) y)| ≤ B :=
    single_le_sum (f := fun x => |u x|) (fun x _ => abs_nonneg _) (mem_range.mpr (twist_lt g m _ y))
  split_ifs
  · rw [Real.norm_eq_abs, abs_mul, abs_of_nonneg hP]
    exact mul_le_mul_of_nonneg_left hu hP
  · rw [norm_zero]
    exact mul_nonneg hP hB

theorem Ov_add {θ : ℝ} (h0 : 0 ≤ θ) (h1 : θ < 1) (g m : ℕ) (u v : ℕ → ℝ) (c : ℝ) (y : ℕ) :
    Ov g (Pgeo θ) m (fun x => u x + c * v x) y = Ov g (Pgeo θ) m u y + c * Ov g (Pgeo θ) m v y := by
  unfold Ov
  rw [← tsum_mul_left, ← (summable_Ov h0 h1 g m u y).tsum_add ((summable_Ov h0 h1 g m v y).mul_left c)]
  congr 1
  funext a
  split_ifs <;> ring

theorem Ov_lift (g : ℕ) (P : ℕ → ℝ) (n : ℕ) (u : ℕ → ℝ) (y : ℕ) :
    Ov g P (n + 1) (fun x => u (x % 3 ^ n)) y = Ov g P n u (y % 3 ^ n) := by
  unfold Ov
  congr 1
  funext a
  beta_reduce
  rw [twist_red]

theorem Ov_orth {g : ℕ} (hg : Nat.Coprime 3 g) {θ : ℝ} (h0 : 0 ≤ θ) (h1 : θ < 1) (n : ℕ) (u : ℕ → ℝ)
    (horth : ∀ G : ℕ → ℝ, ∑ y ∈ range (3 ^ (n + 1)), u y * G (y % 3 ^ n) = 0) (G : ℕ → ℝ) :
    ∑ y ∈ range (3 ^ (n + 1)), Ov g (Pgeo θ) (n + 1) u y * G (y % 3 ^ n) = 0 := by
  unfold Ov
  simp_rw [← tsum_mul_right]
  rw [← Summable.tsum_finsetSum (fun y _ => (summable_Ov h0 h1 g (n + 1) u y).mul_right _)]
  have hz : ∀ a, ∑ y ∈ range (3 ^ (n + 1)),
      (if a % 2 = 1 then Pgeo θ a * u (twist g (n + 1) (a / 2) y) else 0) * G (y % 3 ^ n) = 0 := by
    intro a
    split_ifs
    · simp_rw [mul_assoc]
      rw [← mul_sum, orth_twist g n hg u horth (a / 2) G, mul_zero]
    · simp
  simp only [hz, tsum_zero]

/-- **δ_{n+2} = 3^{n+2}(1+θ²)‖O h‖²**: the increment at the next level only sees the new layer. -/
theorem delta_layer_succ {g : ℕ} (hg : g % 3 = 2) {θ : ℝ} (h0 : 0 ≤ θ) (h1 : θ < 1) (n : ℕ) :
    QgInf g (Pgeo θ) (n + 2) - QgInf g (Pgeo θ) (n + 1)
      = 3 ^ (n + 2) * (1 + θ ^ 2) * ∑ y ∈ range (3 ^ (n + 1)), Ov g (Pgeo θ) (n + 1) (hv g θ n) y ^ 2 := by
  have hc := BetKinf.coprime_of_mod hg
  have hsplit : ∀ y, Oinf g (Pgeo θ) (n + 1) y
      = Ov g (Pgeo θ) (n + 1) (hv g θ n) y + (1 / 3) * Oinf g (Pgeo θ) n (y % 3 ^ n) := by
    intro y
    have hf : lawInf g (Pgeo θ) (n + 1) = fun x => hv g θ n x + (1 / 3) * lawInf g (Pgeo θ) n (x % 3 ^ n) :=
      funext (fun x => by simp only [hv]; ring)
    show Ov g (Pgeo θ) (n + 1) (lawInf g (Pgeo θ) (n + 1)) y = _
    rw [hf, Ov_add h0 h1, Ov_lift]
    rfl
  have e : ∀ y, Oinf g (Pgeo θ) (n + 1) y ^ 2 = Ov g (Pgeo θ) (n + 1) (hv g θ n) y ^ 2
      + 2 / 3 * (Ov g (Pgeo θ) (n + 1) (hv g θ n) y * Oinf g (Pgeo θ) n (y % 3 ^ n))
      + 1 / 9 * Oinf g (Pgeo θ) n (y % 3 ^ n) ^ 2 := by
    intro y; rw [hsplit y]; ring
  rw [QgInf_geom_resolvent hg h0 h1 (n + 1), QgInf_geom_resolvent hg h0 h1 n,
    sum_congr rfl (fun y _ => e y), sum_add_distrib, sum_add_distrib, ← mul_sum, ← mul_sum,
    Ov_orth hc h0 h1 n (hv g θ n) (hv_orth hg h0 h1 n) (Oinf g (Pgeo θ) n),
    lift_sum3 n (fun z => Oinf g (Pgeo θ) n z ^ 2), show n + 2 = n + 1 + 1 by ring, pow_succ (3 : ℝ) (n + 1)]
  ring

end BetLayerProduct
