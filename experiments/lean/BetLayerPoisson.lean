import BetLayerFourier

/-!
# The layer quotient as a Poisson average (l2_geometry §6)

Infinite geometric letters P = Pgeo θ (0 ≤ θ < 1), g ≡ 2 (mod 3), κ_{n+1} = `kap g P (n+1)` on ZMod 3^{n+1},
ℓ = `ell g (n+1)` (4^ℓ ≡ g² mod 3^{n+2}). With δ_m = Q_m − Q_{m−1}:

* `layer_poisson` : δ_{n+2} = Σ_{k ∈ ZMod 3^{n+1}, 3 ∤ k} W_θ(e(kℓ/3^{n+1})) · |𝓕κ_{n+1}(k)|².

* `layer_quotient` : with `BetLayerFourier.layer_parseval` (δ_{n+1} = Σ_{3 ∤ k} |𝓕κ_{n+1}(k)|²), whenever δ_{n+1} ≠ 0
  (not proved here) the layer quotient λ_{n+1} = δ_{n+2}/δ_{n+1} is the average of W_θ(e(kℓ/3^{n+1})) over the new-layer frequencies
3 ∤ k, weighted by |𝓕κ_{n+1}(k)|²: the Fourier form of the product law of l2_geometry §6.

Route: `BetLayerProduct.delta_layer_succ` (δ_{n+2} = 3^{n+2}(1+θ²)‖O h‖²), the resolvent recursion of O on any
vector (`Ov_rec`), which the DFT diagonalizes in discrete-log coordinates (`BetPoisson.ft_resolvent`), and the
spectral split of `BetLayerFourier` (𝓕h = 𝓕κ_{n+1} on 3 ∤ k, 0 on 3 ∣ k).
Equivalently: the difference of `BetPoisson.QgInf_poisson` at levels n+1 and n, split by frequency layer.
Scope: an identity at fixed level, g a natural number (as in `BetPoisson`); nothing about the size of λ or
boundedness of Q_n. Special cases: θ = 0 gives δ_{n+2} = 3δ_{n+1}; ℓ ≡ 0 gives the constant 3(1+θ²)/(1+θ)²
(the −1 barrier).
-/

open Finset ZMod

namespace BetLayerPoisson

open BetDefs BetTwist BetTwistPerm BetDlog BetKinf BetA10 BetPoisson BetLayerProduct BetLayerFourier

/-- Resolvent recursion of O on any vector: (O u)(y) = (1−θ) u(y) + θ² (O u)(T₁ y). -/
theorem Ov_rec {g : ℕ} (hc : Nat.Coprime 3 g) {θ : ℝ} (h0 : 0 ≤ θ) (h1 : θ < 1) (m : ℕ) (u : ℕ → ℝ) (y : ℕ)
    (hy : y < 3 ^ m) :
    Ov g (Pgeo θ) m u y = (1 - θ) * u y + θ ^ 2 * Ov g (Pgeo θ) m u (twist g m 1 y) := by
  set G : ℕ → ℝ := fun a => if a % 2 = 1 then Pgeo θ a * u (twist g m (a / 2) y) else 0 with hG
  have hs : Summable G := summable_Ov h0 h1 g m u y
  have hsplit := hs.sum_add_tsum_nat_add 2
  have hG0 : G 0 = 0 := by simp [hG]
  have hG1 : G 1 = (1 - θ) * u y := by
    simp [hG, BetPoissonElem.twist_zero g m y hy, Pgeo]
  have hG2 : ∀ a, G (a + 2) = θ ^ 2 *
      (if a % 2 = 1 then Pgeo θ a * u (twist g m (a / 2) (twist g m 1 y)) else 0) := by
    intro a
    simp only [hG]
    by_cases ha : a % 2 = 1
    · obtain ⟨i, rfl⟩ : ∃ i, a = 2 * i + 1 := ⟨a / 2, by omega⟩
      have hp : Pgeo θ (2 * i + 1 + 2) = θ ^ 2 * Pgeo θ (2 * i + 1) := by
        unfold Pgeo
        rw [if_neg (by omega), if_neg (by omega), show 2 * i + 1 + 2 - 1 = 2 * i + 2 by omega,
          show 2 * i + 1 - 1 = 2 * i by omega, pow_add]
        ring
      rw [if_pos (by omega), if_pos ha, hp, show (2 * i + 1 + 2) / 2 = 1 + i by omega,
        show (2 * i + 1) / 2 = i by omega, twist_comp g m 1 i y hc]
      ring
    · rw [if_neg (by omega), if_neg ha, mul_zero]
  have hO : Ov g (Pgeo θ) m u y = ∑' a, G a := rfl
  rw [hO, ← hsplit, sum_range_succ, sum_range_one, hG0, hG1, zero_add]
  congr 1
  simp_rw [hG2]
  rw [tsum_mul_left]
  rfl

/-- **The layer quotient as a Poisson average.** δ_{n+2} = Σ_{3 ∤ k} W_θ(e(kℓ/3^{n+1}))·|𝓕κ_{n+1}(k)|². -/
theorem layer_poisson {g : ℕ} (hg : g % 3 = 2) {θ : ℝ} (h0 : 0 ≤ θ) (h1 : θ < 1) (n : ℕ) :
    QgInf g (Pgeo θ) (n + 2) - QgInf g (Pgeo θ) (n + 1) =
      ∑ k ∈ univ.filter (fun k : ZMod (3 ^ (n + 1)) => ¬ 3 ∣ k.val),
        W θ (stdAddChar (k * ell g (n + 1))) * ‖ft (kap g (Pgeo θ) (n + 1)) k‖ ^ 2 := by
  have hc := BetKinf.coprime_of_mod hg
  set o : ZMod (3 ^ (n + 1)) → ℝ := fun x => Ov g (Pgeo θ) (n + 1) (hv g θ n) (unlog (n + 1) x) with ho
  have hrec : ∀ j, o j = (1 - θ) * hk g θ n j + θ ^ 2 * o (j + ell g (n + 1)) := by
    intro j
    have hu := unlog_shift g (n + 1) 1 hg j
    rw [Nat.cast_one, one_mul] at hu
    simp only [ho, hk, hu]
    exact Ov_rec hc h0 h1 (n + 1) _ _ (unlog_lt (n + 1) j)
  have hsum : ∑ y ∈ range (3 ^ (n + 1)), Ov g (Pgeo θ) (n + 1) (hv g θ n) y ^ 2 = ∑ x, o x ^ 2 :=
    (sum_unlog (n + 1) (fun y => Ov g (Pgeo θ) (n + 1) (hv g θ n) y ^ 2)).symm
  have hpar := parseval o
  have hW : ∀ k : ZMod (3 ^ (n + 1)), 3 * (1 + θ ^ 2) * ‖ft o k‖ ^ 2
      = W θ (stdAddChar (k * ell g (n + 1))) * ‖ft (hk g θ n) k‖ ^ 2 := by
    intro k
    have hk' := congrArg (fun z : ℂ => ‖z‖ ^ 2) (ft_resolvent o _ (1 - θ) (θ ^ 2) (ell g (n + 1)) hrec k)
    simp only [norm_mul, mul_pow, Complex.norm_real, Real.norm_eq_abs, sq_abs] at hk'
    have hne : ‖1 - ((θ ^ 2 : ℝ) : ℂ) * stdAddChar (k * ell g (n + 1))‖ ≠ 0 := by
      rw [norm_ne_zero_iff, sub_ne_zero]
      intro h
      have h' := congrArg norm h
      rw [norm_one, norm_mul, AddChar.norm_apply, mul_one, Complex.norm_real, Real.norm_eq_abs,
        abs_of_nonneg (sq_nonneg θ)] at h'
      nlinarith
    unfold W
    rw [div_mul_eq_mul_div, eq_div_iff (pow_ne_zero 2 hne)]
    linear_combination 3 * (1 + θ ^ 2) * hk'
  have hall : QgInf g (Pgeo θ) (n + 2) - QgInf g (Pgeo θ) (n + 1)
      = ∑ k : ZMod (3 ^ (n + 1)), W θ (stdAddChar (k * ell g (n + 1))) * ‖ft (hk g θ n) k‖ ^ 2 := by
    rw [delta_layer_succ hg h0 h1 n, hsum, ← sum_congr rfl (fun k _ => hW k), ← mul_sum, ← hpar]
    push_cast; ring
  rw [hall, ← sum_filter_add_sum_filter_not univ (fun k : ZMod (3 ^ (n + 1)) => 3 ∣ k.val)]
  have e0 : ∑ k ∈ univ.filter (fun k : ZMod (3 ^ (n + 1)) => 3 ∣ k.val),
      W θ (stdAddChar (k * ell g (n + 1))) * ‖ft (hk g θ n) k‖ ^ 2 = 0 := by
    refine sum_eq_zero (fun k hk3 => ?_)
    rw [ft_hk_zero hg h0 h1 n k (mem_filter.mp hk3).2]; simp
  rw [e0, zero_add]
  refine sum_congr rfl (fun k hk3 => ?_)
  have hs : ft (kap g (Pgeo θ) (n + 1)) k = ft (hk g θ n) k + ft (lk g θ n) k := by
    rw [← ft_add]
    congr 1
    funext x
    exact kap_split g θ n x
  rw [hs, ft_lk_zero g θ n k (mem_filter.mp hk3).2, add_zero]

/-- **The layer quotient is a Poisson average** over the new-layer frequencies, weighted by |𝓕κ_{n+1}|². -/
theorem layer_quotient {g : ℕ} (hg : g % 3 = 2) {θ : ℝ} (h0 : 0 ≤ θ) (h1 : θ < 1) (n : ℕ)
    (hd : QgInf g (Pgeo θ) (n + 1) - QgInf g (Pgeo θ) n ≠ 0) :
    (QgInf g (Pgeo θ) (n + 2) - QgInf g (Pgeo θ) (n + 1)) / (QgInf g (Pgeo θ) (n + 1) - QgInf g (Pgeo θ) n) =
      (∑ k ∈ univ.filter (fun k : ZMod (3 ^ (n + 1)) => ¬ 3 ∣ k.val),
          W θ (stdAddChar (k * ell g (n + 1))) * ‖ft (kap g (Pgeo θ) (n + 1)) k‖ ^ 2) /
        ∑ k ∈ univ.filter (fun k : ZMod (3 ^ (n + 1)) => ¬ 3 ∣ k.val), ‖ft (kap g (Pgeo θ) (n + 1)) k‖ ^ 2 := by
  rw [layer_poisson hg h0 h1 n, layer_parseval hg h0 h1 n]

end BetLayerPoisson
