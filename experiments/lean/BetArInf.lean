import BetArCert
import BetAE
import BetBridge
import Mathlib.Data.Int.CardIntervalMod

/-!
# Coarse Theorem A_4 at θ = 251/500: infinite letters (R5) and the finite a.e. form (R7)

Write `C m g₀ = {g < 3^m : g ≡ g₀ (mod 27)}`; it has `3^(m−3)` elements.

* `coset_sum_eq` : for `g₀ h₀ ≡ 1 (mod 27)`, `Σ_{g ∈ C m g₀} Qgm g K P m = SB 3 h₀ (QH P K m) m`
  (the bijection `g ↦ g⁻¹ mod 3^m` maps the g-coset onto the h-coset; `BetBridge.Qgm_eq_QH` termwise).
* `coset_inf_le` : a bound on the finite-K h-coset averages passes to the infinite-letter g-coset average
  (`BetKinf.tendsto_Qgm`).
* `thmAr_502_inf` : for `g₀ ∈ {5, 14, 23}` (together: `g ≡ 5 (mod 9)`) and every `m ≥ 3`,
  `(Σ_{g ∈ C m g₀} QgInf g (Pgeo (251/500)) m) / 3^(m−3) ≤ 3^6 / δ`.
* `ae_502` : at most `(3^6/δ) · 3^(N−3) / T` of the `3^(N−3)` residues of `C N g₀` have
  `Q_n(g) > T` for some `3 ≤ n ≤ N` (Markov plus monotonicity of `n ↦ Q_n(g)`).
-/

open Finset Filter Topology BetDefs BetWords BetA10 BetKinf BetAE BetBridge BetAvg BetArAvg

namespace BetArInf

/-- The g-coset `g ≡ g₀ (mod 27)` among the residues mod `3^m`. -/
def C (m g₀ : ℕ) : Finset ℕ := (range (3 ^ m)).filter (fun g => g % 27 = g₀)

theorem dvd27 {m : ℕ} (hm : 3 ≤ m) : 27 ∣ 3 ^ m := by
  obtain ⟨k, rfl⟩ : ∃ k, m = 3 + k := ⟨m - 3, by omega⟩
  rw [pow_add]; exact Dvd.dvd.mul_right (by norm_num) _

/-- The coset has `3^(N−3)` elements. -/
theorem C_card {N g₀ : ℕ} (hN : 3 ≤ N) (hg₀ : g₀ < 27) : (C N g₀).card = 3 ^ (N - 3) := by
  have h := Nat.count_modEq_card (3 ^ N) (by norm_num : 0 < 27) g₀
  rw [Nat.count_eq_card_filter_range] at h
  have e : C N g₀ = (range (3 ^ N)).filter (· ≡ g₀ [MOD 27]) := by
    unfold C; refine Finset.filter_congr (fun x _ => ?_); unfold Nat.ModEq; rw [Nat.mod_eq_of_lt hg₀]
  rw [e, h, Nat.mod_eq_zero_of_dvd (dvd27 hN)]
  obtain ⟨k, rfl⟩ : ∃ k, N = 3 + k := ⟨N - 3, by omega⟩
  rw [pow_add, show 3 + k - 3 = k by omega]
  simp

theorem inv_mod27 {m g g₀ h₀ H : ℕ} (hm : 3 ≤ m) (hg : g % 27 = g₀) (hgh : g₀ * h₀ % 27 = 1)
    (hH : (H : ZMod (3 ^ m)) * (g : ZMod (3 ^ m)) = 1) : H % 27 = h₀ % 27 := by
  have h1 := congrArg (ZMod.castHom (dvd27 hm) (ZMod 27)) hH
  simp only [map_mul, map_natCast, map_one] at h1
  have hg' : (g : ZMod 27) = (g₀ : ZMod 27) := by rw [← hg, ZMod.natCast_mod]
  have hgh' : (g₀ : ZMod 27) * (h₀ : ZMod 27) = 1 := by
    have := ZMod.natCast_mod (g₀ * h₀) 27
    rw [hgh] at this; push_cast at this; exact this.symm
  have : (H : ZMod 27) = (h₀ : ZMod 27) := by
    calc (H : ZMod 27) = (H : ZMod 27) * ((g₀ : ZMod 27) * (h₀ : ZMod 27)) := by rw [hgh', mul_one]
      _ = ((H : ZMod 27) * (g : ZMod 27)) * (h₀ : ZMod 27) := by rw [hg']; ring
      _ = (h₀ : ZMod 27) := by rw [h1, one_mul]
  exact (ZMod.natCast_eq_natCast_iff' H h₀ 27).mp this

theorem coset_sum_eq (P : ℕ → ℝ) (K m : ℕ) (hm : 3 ≤ m) {g₀ h₀ : ℕ} (hg₀ : g₀ < 27) (hh₀ : h₀ < 27)
    (hg3 : g₀ % 3 = 2) (hh3 : h₀ % 3 = 2) (hgh : g₀ * h₀ % 27 = 1) :
    ∑ g ∈ C m g₀, Qgm g K P m = SB 3 (h₀ : ℤ) (QH P K m) m := by
  unfold SB C
  rw [← Finset.sum_filter]
  have hiff : ∀ x : ℕ, ((3 : ℤ) ^ 3 ∣ (x : ℤ) - (h₀ : ℤ) ↔ x % 27 = h₀) := fun x => by
    rw [show (3 : ℤ) ^ 3 = ((27 : ℕ) : ℤ) by norm_num, BetArCert.dvd_cast_sub, Nat.mod_eq_of_lt hh₀]
  rw [Finset.filter_congr (fun x _ => hiff x)]
  have hhg : h₀ * g₀ % 27 = 1 := by rw [mul_comm]; exact hgh
  refine Finset.sum_nbij' (fun g => ((g : ZMod (3 ^ m))⁻¹).val) (fun g => ((g : ZMod (3 ^ m))⁻¹).val)
    ?_ ?_ ?_ ?_ ?_
  · intro g hg
    simp only [Finset.mem_filter, Finset.mem_range] at hg ⊢
    have h2 : g % 3 = 2 := by omega
    obtain ⟨p1, -, p3, -⟩ := inv_props (by omega) hg.1 h2
    exact ⟨p1, by rw [inv_mod27 hm hg.2 hgh p3, Nat.mod_eq_of_lt hh₀]⟩
  · intro g hg
    simp only [Finset.mem_filter, Finset.mem_range] at hg ⊢
    have h2 : g % 3 = 2 := by omega
    obtain ⟨p1, -, p3, -⟩ := inv_props (by omega) hg.1 h2
    exact ⟨p1, by rw [inv_mod27 hm hg.2 hhg p3, Nat.mod_eq_of_lt hg₀]⟩
  · intro g hg
    simp only [Finset.mem_filter, Finset.mem_range] at hg
    exact (inv_props (by omega) hg.1 (by omega)).2.2.2
  · intro g hg
    simp only [Finset.mem_filter, Finset.mem_range] at hg
    exact (inv_props (by omega) hg.1 (by omega)).2.2.2
  · intro g hg
    simp only [Finset.mem_filter, Finset.mem_range] at hg
    have hcop : Nat.Coprime 3 g := (Nat.Prime.coprime_iff_not_dvd Nat.prime_three).mpr (by omega)
    apply Qgm_eq_QH hcop
    have := (inv_props (by omega) hg.1 (by omega)).2.2.1
    push_cast
    exact this

theorem coset_inf_le (P : ℕ → ℝ) (hP : ∀ a, 0 ≤ P a) (hmass : ∀ K, ∑ a ∈ range K, P a ≤ 1)
    (m : ℕ) (hm : 3 ≤ m) {g₀ h₀ : ℕ} (hg₀ : g₀ < 27) (hh₀ : h₀ < 27)
    (hg3 : g₀ % 3 = 2) (hh3 : h₀ % 3 = 2) (hgh : g₀ * h₀ % 27 = 1) (B : ℝ)
    (hB : ∀ K, SB 3 (h₀ : ℤ) (QH P K m) m / 3 ^ (m - 3) ≤ B) :
    (∑ g ∈ C m g₀, QgInf g P m) / 3 ^ (m - 3) ≤ B := by
  have ht : Tendsto (fun K => (∑ g ∈ C m g₀, Qgm g K P m) / 3 ^ (m - 3)) atTop
      (𝓝 ((∑ g ∈ C m g₀, QgInf g P m) / 3 ^ (m - 3))) := by
    refine (tendsto_finsetSum _ (fun g hg => ?_)).div_const _
    have : g % 3 = 2 := by unfold C at hg; simp only [Finset.mem_filter] at hg; omega
    exact tendsto_Qgm (coprime_of_mod this) P hP hmass m
  exact le_of_tendsto' ht (fun K => by rw [coset_sum_eq P K m hm hg₀ hh₀ hg3 hh3 hgh]; exact hB K)

/-- **Coarse Theorem A_4 at θ = 251/500, infinite letters.** For `g₀ ∈ {5, 14, 23}` (that is, `g ≡ 5 (mod 9)`)
and every `m ≥ 3`, the average of `Q_m(g)` over the `3^(m−3)` residues `g ≡ g₀ (mod 27)` mod `3^m` is at most
`3^6/δ`. -/
theorem thmAr_502_inf (g₀ : ℕ) (hg : g₀ = 5 ∨ g₀ = 14 ∨ g₀ = 23) (m : ℕ) (hm : 3 ≤ m) :
    (∑ g ∈ C m g₀, QgInf g (Pgeo (251 / 500)) m) / 3 ^ (m - 3) ≤ 3 ^ 6 / BetArCert.δ := by
  have hP := Pgeo_nonneg (θ := (251 / 500 : ℝ)) (by norm_num) (by norm_num)
  have hmass := mass_range_le (θ := (251 / 500 : ℝ)) (by norm_num) (by norm_num)
  rcases hg with rfl | rfl | rfl
  · exact coset_inf_le _ hP hmass m hm (h₀ := 11) (by norm_num) (by norm_num) (by norm_num) (by norm_num)
      (by norm_num) _ (fun K => BetArCert.thmAr_502 11 (by norm_num) K m hm)
  · exact coset_inf_le _ hP hmass m hm (h₀ := 2) (by norm_num) (by norm_num) (by norm_num) (by norm_num)
      (by norm_num) _ (fun K => BetArCert.thmAr_502 2 (by norm_num) K m hm)
  · exact coset_inf_le _ hP hmass m hm (h₀ := 20) (by norm_num) (by norm_num) (by norm_num) (by norm_num)
      (by norm_num) _ (fun K => BetArCert.thmAr_502 20 (by norm_num) K m hm)

open Classical in
/-- **Finite a.e. form on the coset.** Among the `3^(N−3)` residues `g ≡ g₀ (mod 27)` mod `3^N`, at most
`(3^6/δ) · 3^(N−3) / T` have `Q_n(g) > T` for some `3 ≤ n ≤ N`. -/
theorem ae_502 (g₀ : ℕ) (hg : g₀ = 5 ∨ g₀ = 14 ∨ g₀ = 23) (N : ℕ) (hN : 3 ≤ N) (T : ℝ) (hT : 0 < T) :
    (((C N g₀).filter (fun g => ∃ n ∈ Finset.Icc 3 N, T < QgInf g (Pgeo (251 / 500)) n)).card : ℝ)
      ≤ 3 ^ 6 / BetArCert.δ * 3 ^ (N - 3) / T := by
  set A := C N g₀
  set P := Pgeo (251 / 500 : ℝ)
  have hg3 : g₀ % 3 = 2 := by rcases hg with rfl | rfl | rfl <;> norm_num
  have hsub : A.filter (fun g => ∃ n ∈ Finset.Icc 3 N, T < QgInf g P n)
      ⊆ A.filter (fun g => T < QgInf g P N) := by
    intro g hg'
    simp only [Finset.mem_filter] at hg'
    obtain ⟨hgA, n, hn, hlt⟩ := hg'
    have : g % 3 = 2 := by
      have := (Finset.mem_filter.mp hgA).2; omega
    have hle := QgInf_mono (coprime_of_mod this) (θ := 251 / 500) (by norm_num) (by norm_num)
      (Finset.mem_Icc.mp hn).2
    exact Finset.mem_filter.mpr ⟨hgA, lt_of_lt_of_le hlt hle⟩
  have hcard : (((A.filter (fun g => ∃ n ∈ Finset.Icc 3 N, T < QgInf g P n)).card : ℝ))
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
  have havg := thmAr_502_inf g₀ hg N hN
  have h3 : (0 : ℝ) < 3 ^ (N - 3) := by positivity
  have hsum : ∑ g ∈ A, QgInf g P N ≤ 3 ^ 6 / BetArCert.δ * 3 ^ (N - 3) := by
    rw [div_le_iff₀ h3] at havg; exact havg
  rw [le_div_iff₀ hT]
  calc _ ≤ ((A.filter (fun g => T < QgInf g P N)).card : ℝ) * T :=
        mul_le_mul_of_nonneg_right hcard hT.le
    _ ≤ 3 ^ 6 / BetArCert.δ * 3 ^ (N - 3) := hmark.trans hsum

end BetArInf
