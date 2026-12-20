import BetKinf
import Mathlib.Algebra.Order.Chebyshev

/-!
# Theorem A, the "almost every g" step in finite (cylinder) form, at θ = 3/5

For the infinite geometric letter law (`BetKinf.lawInf`):

* `Qgm_step` : `(Σ_{a<K} P a)² · Q_n ≤ Q_{n+1}` for the K-truncated law (marginal + Cauchy–Schwarz on
  the 3-element fibres of `ZMod 3^(n+1) → ZMod 3^n`).
* `QgInf_mono` : for the infinite geometric law (mass 1), `n ↦ Q_n(g)` is monotone.
* `QgInf_mod` : `Q_n(g)` depends only on `g mod 3^n` (so `{g : Q_n(g) > T}` is a union of cylinders).
* `ae_finite` : for every `N ≥ 1` and `T > 0`, the number of residues `g < 3^N`, `g ≡ 2 (mod 3)`, for which
  `Q_n(g) > T` for SOME `1 ≤ n ≤ N` is at most `310 · 3^(N−1) / T`.
  I.e. in Haar measure on `−1 + 3ℤ₃` the set `{g : max_{n ≤ N} Q_n(g) > T}` has measure `≤ 310/T`,
  uniformly in `N`. (Letting `N → ∞` and `T → ∞` — not formalised — gives `sup_n Q_n(g) < ∞` for a.e. g.)
-/

open Finset Filter Topology

namespace BetAE

open BetDefs BetWords BetA10 BetKinf

/-- The truncated law as a function on `ZMod 3^n`. -/
noncomputable def mu (g : ℕ) (P : ℕ → ℝ) (K n : ℕ) (z : ZMod (3 ^ n)) : ℝ :=
  ∑ w : Fin n → Fin K, (∏ i, P (w i)) *
    (if serg g n (wext (fun i => (w i : ℕ))) = z then 1 else 0)

instance (n : ℕ) : NeZero (3 ^ n) := ⟨by positivity⟩

theorem sum_range_zmod (n : ℕ) (F : ZMod (3 ^ n) → ℝ) :
    ∑ x ∈ range (3 ^ n), F (x : ZMod (3 ^ n)) = ∑ z : ZMod (3 ^ n), F z := by
  refine Finset.sum_nbij' (fun x => (x : ZMod (3 ^ n))) (fun z => z.val) ?_ ?_ ?_ ?_ ?_
  · intro x _; exact Finset.mem_univ _
  · intro z _; exact Finset.mem_range.mpr (ZMod.val_lt z)
  · intro x hx; exact ZMod.val_cast_of_lt (Finset.mem_range.mp hx)
  · intro z _; exact ZMod.natCast_zmod_val z
  · intro x _; rfl

theorem wext_snoc_lt {n : ℕ} (v : Fin n → ℕ) (c j : ℕ) (hj : j < n) :
    wext (Fin.snoc v c : Fin (n + 1) → ℕ) j = wext v j := by
  unfold wext
  rw [dif_pos (by omega), dif_pos hj]
  exact Fin.snoc_castSucc (α := fun _ => ℕ) c v ⟨j, hj⟩

theorem three_pow_zero (n : ℕ) : (3 : ZMod (3 ^ n)) ^ n = 0 := by
  rw [show (3 : ZMod (3 ^ n)) = ((3 : ℕ) : ZMod (3 ^ n)) by norm_num, ← Nat.cast_pow, ZMod.natCast_self]

/-- Dropping the last letter: the series mod `3^n` only sees the first `n` letters. -/
theorem red_serg_snoc {g : ℕ} (hg : Nat.Coprime 3 g) (n : ℕ) (v : Fin n → ℕ) (c : ℕ) :
    red n (serg g (n + 1) (wext (Fin.snoc v c : Fin (n + 1) → ℕ))) = serg g n (wext v) := by
  have hsplit : serg g (n + 1) (wext (Fin.snoc v c : Fin (n + 1) → ℕ)) =
      (∑ i ∈ range n, (3 : ZMod (3 ^ (n + 1))) ^ i *
        (((g : ℕ) : ZMod (3 ^ (n + 1)))⁻¹) ^ (∑ j ∈ range (i + 1), wext v j)) +
      (3 : ZMod (3 ^ (n + 1))) ^ n *
        (((g : ℕ) : ZMod (3 ^ (n + 1)))⁻¹) ^ (∑ j ∈ range (n + 1), wext (Fin.snoc v c : Fin (n + 1) → ℕ) j) := by
    unfold serg
    rw [Finset.sum_range_succ]
    congr 1
    refine Finset.sum_congr rfl (fun i hi => ?_)
    have hi' := Finset.mem_range.mp hi
    congr 2
    exact Finset.sum_congr rfl (fun j hj => wext_snoc_lt v c j (by have := Finset.mem_range.mp hj; omega))
  rw [hsplit, map_add, red_serg hg n v, map_mul, map_pow, map_ofNat, three_pow_zero, zero_mul, add_zero]

theorem fib_card (n : ℕ) (z : ZMod (3 ^ n)) :
    (univ.filter (fun z' : ZMod (3 ^ (n + 1)) => red n z' = z)).card ≤ 3 := by
  calc (univ.filter (fun z' : ZMod (3 ^ (n + 1)) => red n z' = z)).card
      ≤ (univ.image (fun k : Fin 3 => ((z.val + 3 ^ n * (k : ℕ) : ℕ) : ZMod (3 ^ (n + 1))))).card := by
        refine Finset.card_le_card (fun z' hz' => ?_)
        have hr : red n z' = z := (Finset.mem_filter.mp hz').2
        have hc : ((z'.val : ℕ) : ZMod (3 ^ n)) = z := by
          rw [← hr]; unfold red; rw [ZMod.castHom_apply, ZMod.cast_eq_val]
        have hv : z'.val % 3 ^ n = z.val := by rw [← hc, ZMod.val_natCast]
        have hlt : z'.val < 3 ^ (n + 1) := ZMod.val_lt z'
        have hq : z'.val / 3 ^ n < 3 := by
          rw [Nat.div_lt_iff_lt_mul (by positivity)]
          calc z'.val < 3 ^ (n + 1) := hlt
            _ = 3 * 3 ^ n := by ring
        refine Finset.mem_image.mpr ⟨⟨z'.val / 3 ^ n, hq⟩, Finset.mem_univ _, ?_⟩
        simp only
        rw [← hv, Nat.mod_add_div, ZMod.natCast_zmod_val]
    _ ≤ 3 := Finset.card_image_le.trans (by simp)

/-- **Marginal identity**: summing the level-(n+1) law over a fibre of `ZMod 3^(n+1) → ZMod 3^n`
  gives the mass of one letter times the level-n law. -/
theorem marg {g : ℕ} (hg : Nat.Coprime 3 g) (P : ℕ → ℝ) (K n : ℕ) (z : ZMod (3 ^ n)) :
    ∑ z' ∈ univ.filter (fun z' : ZMod (3 ^ (n + 1)) => red n z' = z), mu g P K (n + 1) z'
      = (∑ a ∈ range K, P a) * mu g P K n z := by
  unfold mu
  rw [Finset.sum_comm]
  have hin : ∀ w : Fin (n + 1) → Fin K,
      ∑ z' ∈ univ.filter (fun z' : ZMod (3 ^ (n + 1)) => red n z' = z),
        (∏ i, P (w i)) * (if serg g (n + 1) (wext (fun i => (w i : ℕ))) = z' then 1 else 0)
      = (∏ i, P (w i)) * (if red n (serg g (n + 1) (wext (fun i => (w i : ℕ)))) = z then 1 else 0) := by
    intro w
    rw [← Finset.mul_sum, Finset.sum_ite_eq]
    simp only [Finset.mem_filter, Finset.mem_univ, true_and]
  simp only [hin]
  rw [← Equiv.sum_comp (Fin.snocEquiv (fun _ => Fin K)), Fintype.sum_prod_type]
  simp only [Fin.snocEquiv_apply]
  have hterm : ∀ (c : Fin K) (v : Fin n → Fin K),
      (∏ i, P ((Fin.snoc v c : Fin (n + 1) → Fin K) i)) *
        (if red n (serg g (n + 1) (wext (fun i => ((Fin.snoc v c : Fin (n + 1) → Fin K) i : ℕ)))) = z
          then 1 else 0)
      = P c * ((∏ i, P (v i)) * (if serg g n (wext (fun i => (v i : ℕ))) = z then 1 else 0)) := by
    intro c v
    have hcomp : (fun i => ((Fin.snoc v c : Fin (n + 1) → Fin K) i : ℕ))
        = (Fin.snoc (fun i => (v i : ℕ)) (c : ℕ) : Fin (n + 1) → ℕ) :=
      Fin.comp_snoc (fun x : Fin K => (x : ℕ)) v c
    rw [hcomp, red_serg_snoc hg n, Fin.prod_univ_castSucc]
    simp only [Fin.snoc_castSucc, Fin.snoc_last]
    ring
  simp only [hterm]
  rw [← Fin.sum_univ_eq_sum_range (fun a => P a) K, Finset.sum_mul]
  refine Finset.sum_congr rfl (fun c _ => ?_)
  rw [Finset.mul_sum]

theorem Qgm_eq_mu {g : ℕ} (hg : Nat.Coprime 3 g) (P : ℕ → ℝ) (K n : ℕ) :
    Qgm g K P n = 3 ^ n * ∑ z : ZMod (3 ^ n), mu g P K n z ^ 2 := by
  unfold Qgm
  congr 1
  rw [← sum_range_zmod n (fun z => mu g P K n z ^ 2)]
  refine Finset.sum_congr rfl (fun x hx => ?_)
  rw [syrg_eq_lawKg hg P K n x (Finset.mem_range.mp hx)]
  rfl

/-- **One-step growth** of the collision energy (truncated law). -/
theorem Qgm_step {g : ℕ} (hg : Nat.Coprime 3 g) (P : ℕ → ℝ) (K n : ℕ) :
    (∑ a ∈ range K, P a) ^ 2 * Qgm g K P n ≤ Qgm g K P (n + 1) := by
  rw [Qgm_eq_mu hg, Qgm_eq_mu hg]
  set m := ∑ a ∈ range K, P a
  have h3 : (0 : ℝ) < 3 ^ n := by positivity
  have key : ∑ z : ZMod (3 ^ n), (m * mu g P K n z) ^ 2
      ≤ 3 * ∑ z' : ZMod (3 ^ (n + 1)), mu g P K (n + 1) z' ^ 2 := by
    calc ∑ z : ZMod (3 ^ n), (m * mu g P K n z) ^ 2
        = ∑ z : ZMod (3 ^ n), (∑ z' ∈ univ.filter (fun z' : ZMod (3 ^ (n + 1)) => red n z' = z),
            mu g P K (n + 1) z') ^ 2 := by
          refine Finset.sum_congr rfl (fun z _ => ?_); rw [marg hg]
      _ ≤ ∑ z : ZMod (3 ^ n), 3 * ∑ z' ∈ univ.filter (fun z' : ZMod (3 ^ (n + 1)) => red n z' = z),
            mu g P K (n + 1) z' ^ 2 := by
          refine Finset.sum_le_sum (fun z _ => ?_)
          refine (sq_sum_le_card_mul_sum_sq).trans ?_
          refine mul_le_mul_of_nonneg_right ?_ (Finset.sum_nonneg (fun _ _ => sq_nonneg _))
          exact_mod_cast fib_card n z
      _ = 3 * ∑ z' : ZMod (3 ^ (n + 1)), mu g P K (n + 1) z' ^ 2 := by
          rw [← Finset.mul_sum, Finset.sum_fiberwise]
  have e : m ^ 2 * (3 ^ n * ∑ z : ZMod (3 ^ n), mu g P K n z ^ 2)
      = 3 ^ n * ∑ z : ZMod (3 ^ n), (m * mu g P K n z) ^ 2 := by
    rw [Finset.mul_sum, Finset.mul_sum, Finset.mul_sum]
    exact Finset.sum_congr rfl (fun z _ => by ring)
  rw [e, pow_succ, mul_comm (3 ^ n : ℝ) 3, mul_assoc]
  calc (3 : ℝ) ^ n * ∑ z : ZMod (3 ^ n), (m * mu g P K n z) ^ 2
      ≤ 3 ^ n * (3 * ∑ z' : ZMod (3 ^ (n + 1)), mu g P K (n + 1) z' ^ 2) :=
        mul_le_mul_of_nonneg_left key h3.le
    _ = 3 ^ n * 3 * ∑ z' : ZMod (3 ^ (n + 1)), mu g P K (n + 1) z' ^ 2 := by ring
    _ = 3 * (3 ^ n * ∑ z' : ZMod (3 ^ (n + 1)), mu g P K (n + 1) z' ^ 2) := by ring

theorem mass_range_le {θ : ℝ} (h0 : 0 ≤ θ) (h1 : θ < 1) (K : ℕ) : ∑ a ∈ range K, Pgeo θ a ≤ 1 := by
  rw [← Fin.sum_univ_eq_sum_range (fun a => Pgeo θ a) K]
  exact mass_le h0 h1 K

/-- **Monotonicity** of `n ↦ Q_n(g)` for the infinite geometric law (total letter mass 1). -/
theorem QgInf_step {g : ℕ} (hg : Nat.Coprime 3 g) {θ : ℝ} (h0 : 0 ≤ θ) (h1 : θ < 1) (n : ℕ) :
    QgInf g (Pgeo θ) n ≤ QgInf g (Pgeo θ) (n + 1) := by
  have hP := Pgeo_nonneg h0 h1.le
  have hm := mass_range_le h0 h1
  have hl := ((tendsto_mass h0 h1).pow 2).mul (tendsto_Qgm hg (Pgeo θ) hP hm n)
  have hr := tendsto_Qgm hg (Pgeo θ) hP hm (n + 1)
  have := le_of_tendsto_of_tendsto' hl hr (fun K => Qgm_step hg (Pgeo θ) K n)
  simpa using this

theorem QgInf_mono {g : ℕ} (hg : Nat.Coprime 3 g) {θ : ℝ} (h0 : 0 ≤ θ) (h1 : θ < 1) :
    Monotone (fun n => QgInf g (Pgeo θ) n) :=
  monotone_nat_of_le_succ (QgInf_step hg h0 h1)

/-- `Q_n(g)` depends only on `g mod 3^n`. -/
theorem QgInf_mod (g : ℕ) (P : ℕ → ℝ) (n : ℕ) : QgInf (g % 3 ^ n) P n = QgInf g P n := by
  unfold QgInf lawInf term serg
  simp only [ZMod.natCast_mod]

theorem QgInf_nonneg (g : ℕ) (P : ℕ → ℝ) (n : ℕ) : 0 ≤ QgInf g P n := by
  unfold QgInf
  exact mul_nonneg (by positivity) (Finset.sum_nonneg (fun _ _ => sq_nonneg _))

open Classical in
/-- **The a.e. step, finite (cylinder) form, θ = 3/5.** Among the `3^(N−1)` residues `g ≡ 2 (mod 3)`
  mod `3^N`, at most `310 · 3^(N−1) / T` have `Q_n(g) > T` for some `1 ≤ n ≤ N`. -/
theorem ae_finite (N : ℕ) (hN : 1 ≤ N) (T : ℝ) (hT : 0 < T) :
    ((((range (3 ^ N)).filter (fun g => g % 3 = 2)).filter
        (fun g => ∃ n ∈ Finset.Icc 1 N, T < QgInf g (Pgeo (3 / 5)) n)).card : ℝ)
      ≤ 310 * 3 ^ (N - 1) / T := by
  set A := (range (3 ^ N)).filter (fun g => g % 3 = 2)
  set P := Pgeo (3 / 5)
  have hsub : A.filter (fun g => ∃ n ∈ Finset.Icc 1 N, T < QgInf g P n)
      ⊆ A.filter (fun g => T < QgInf g P N) := by
    intro g hg
    simp only [Finset.mem_filter] at hg
    obtain ⟨hgA, n, hn, hlt⟩ := hg
    have hcop := coprime_of_mod (Finset.mem_filter.mp hgA).2
    have hle := QgInf_mono hcop (θ := 3 / 5) (by norm_num) (by norm_num) (Finset.mem_Icc.mp hn).2
    exact Finset.mem_filter.mpr ⟨hgA, lt_of_lt_of_le hlt hle⟩
  have hcard : (((A.filter (fun g => ∃ n ∈ Finset.Icc 1 N, T < QgInf g P n)).card : ℝ))
      ≤ ((A.filter (fun g => T < QgInf g P N)).card : ℝ) := by
    exact_mod_cast Finset.card_le_card hsub
  have hmark : ((A.filter (fun g => T < QgInf g P N)).card : ℝ) * T ≤ ∑ g ∈ A, QgInf g P N := by
    calc ((A.filter (fun g => T < QgInf g P N)).card : ℝ) * T
        = ∑ g ∈ A.filter (fun g => T < QgInf g P N), T := by
          rw [Finset.sum_const, nsmul_eq_mul]
      _ ≤ ∑ g ∈ A.filter (fun g => T < QgInf g P N), QgInf g P N :=
          Finset.sum_le_sum (fun g hg => (Finset.mem_filter.mp hg).2.le)
      _ ≤ ∑ g ∈ A, QgInf g P N :=
          Finset.sum_le_sum_of_subset_of_nonneg (Finset.filter_subset _ _)
            (fun g _ _ => QgInf_nonneg g P N)
  have havg := thmA_three_fifths_inf N hN
  have h3 : (0 : ℝ) < 3 ^ (N - 1) := by positivity
  have hsum : ∑ g ∈ A, QgInf g P N ≤ 310 * 3 ^ (N - 1) := by
    have : avgQinf P N = (∑ g ∈ A, QgInf g P N) / 3 ^ (N - 1) := rfl
    rw [this, div_le_iff₀ h3] at havg
    linarith
  rw [le_div_iff₀ hT]
  calc _ ≤ ((A.filter (fun g => T < QgInf g P N)).card : ℝ) * T :=
        mul_le_mul_of_nonneg_right hcard hT.le
    _ ≤ 310 * 3 ^ (N - 1) := hmark.trans hsum

end BetAE
