import BetDlog
import BetGeomResInf

/-!
# The Poisson identity (l2_geometry §1), finite and infinite letters

For g ≡ 2 (mod 3), N = 3^n, ι(y) = log₄(1+3y) and ℓ = log₄ g² in ZMod N:

* `Q_fourier` (any finite letter weights):
  Q_{n+1} = 3^{n+1} Σ_{a,b<L} [a ≡ b (2)] P(a)P(b) · N⁻¹ Σ_k |𝓕κ(k)|² e(k·lag(a,b)·ℓ/N).
* `QgInf_poisson` (geometric letters P(a) = (1−θ)θ^{a−1}, a ≥ 1, infinite alphabet, 0 ≤ θ < 1):
  Q_{n+1} = Σ_k W_θ(e(kℓ/N)) · |𝓕κ(k)|²,   W_θ(z) = 3(1−θ)²(1+θ²)/|1−θ²z|².
* `parseval_kap` : Σ_k |𝓕κ(k)|² = Q_n.
* `W_eq` : W_θ(z) = A₂·(1−θ⁴)/|1−θ²z|² with A₂ = 3(1−θ)/(1+θ), i.e. A₂ times the Poisson kernel of radius θ²
  (a kernel on |z| = 1; the lemma itself is an algebraic rewrite for any z).

κ is explicit: κ(x) is the level-n law (finite-letter `syrg` in `Q_fourier`, infinite-letter `lawInf` in `QgInf_poisson`) at the residue y with 1+3y ≡ 4^x mod 3^{n+1} (`unlog`), and ℓ is pinned by
4^ℓ = g² (`four_pow_ell`). The infinite form uses `BetGeomResInf.QgInf_geom_resolvent`: the odd-letter vector, read
through ι, solves o(j) = (1−θ)κ(j) + θ²·o(j+ℓ), so 𝓕o(k)·(1 − θ²e(kℓ/N)) = (1−θ)·𝓕κ(k); then Parseval.
Scope: g is a natural number (enough at a fixed level n); no 3-adic g, and no statement about boundedness of Q_n.
-/

open Finset ZMod

namespace BetPoisson

open BetDefs BetTwist BetTwistPerm BetDlog BetKinf BetA10 BetGeomResInf

/-- The residue y < 3^n with 1 + 3y ≡ 4^x mod 3^{n+1} (inverse discrete log). -/
def unlog (n : ℕ) (x : ZMod (3 ^ n)) : ℕ := 4 ^ x.val % 3 ^ (n + 1) / 3

/-- ℓ = log₄ g² in ZMod 3^n. -/
noncomputable def ell (g n : ℕ) : ZMod (3 ^ n) := iota n (g ^ 2 / 3)

theorem unlog_lt (n : ℕ) (x : ZMod (3 ^ n)) : unlog n x < 3 ^ n := by
  have h : 4 ^ x.val % 3 ^ (n + 1) < 3 ^ (n + 1) := Nat.mod_lt _ (by positivity)
  unfold unlog
  rw [pow_succ] at h ⊢
  omega

theorem unlog_spec (n : ℕ) (x : ZMod (3 ^ n)) :
    1 + 3 * ((unlog n x : ℕ) : ZMod (3 ^ (n + 1))) = 4 ^ x.val := by
  have hr : 4 ^ x.val % 3 ^ (n + 1) % 3 = 1 := by
    rw [Nat.mod_mod_of_dvd _ (dvd_pow_self 3 (by omega)), Nat.pow_mod]; norm_num
  have e : 4 ^ x.val % 3 ^ (n + 1) = 1 + 3 * unlog n x := by unfold unlog; omega
  have e2 : ((4 ^ x.val % 3 ^ (n + 1) : ℕ) : ZMod (3 ^ (n + 1))) = ((4 ^ x.val : ℕ) : ZMod (3 ^ (n + 1))) :=
    ZMod.natCast_mod _ _
  rw [e] at e2
  push_cast at e2
  exact e2

theorem iota_unlog (n : ℕ) (x : ZMod (3 ^ n)) : iota n (unlog n x) = x := by
  have h : (4 : ZMod (3 ^ (n + 1))) ^ dl n (unlog n x) = 4 ^ x.val := by rw [dl_spec, unlog_spec]
  rw [pow_eq_iff] at h
  rw [iota, h, ZMod.natCast_zmod_val]

theorem unlog_iota (n y : ℕ) (hy : y < 3 ^ n) : unlog n (iota n y) = y :=
  iota_inj n (by simpa using unlog_lt n _) (by simpa using hy) (iota_unlog n _)

/-- ℓ is the discrete log of g²: 4^ℓ = g² mod 3^{n+1}. -/
theorem four_pow_ell (g n : ℕ) (hg : g % 3 = 2) :
    (4 : ZMod (3 ^ (n + 1))) ^ (ell g n).val = (g : ZMod (3 ^ (n + 1))) ^ 2 := by
  have h3 : g ^ 2 % 3 = 1 := by rw [Nat.pow_mod, hg]
  have e : g ^ 2 = 1 + 3 * (g ^ 2 / 3) := by omega
  have e' : ((g ^ 2 : ℕ) : ZMod (3 ^ (n + 1))) = ((1 + 3 * (g ^ 2 / 3) : ℕ) : ZMod (3 ^ (n + 1))) := by rw [← e]
  push_cast at e'
  have h : (4 : ZMod (3 ^ (n + 1))) ^ (ell g n).val = 4 ^ dl n (g ^ 2 / 3) := by
    rw [pow_eq_iff, ZMod.natCast_zmod_val]; rfl
  rw [h, dl_spec, e']

/-- The twist T_c is the shift by c·ℓ in discrete-log coordinates. -/
theorem iota_twist (g n c y : ℕ) (hg : g % 3 = 2) :
    iota n (twist g n c y) = iota n y + (c : ZMod (3 ^ n)) * ell g n := by
  have key : (4 : ZMod (3 ^ (n + 1))) ^ dl n (twist g n c y) = 4 ^ (dl n y + (ell g n).val * c) := by
    rw [dl_spec, (twist_spec g n c y hg).2, pow_add (4 : ZMod (3 ^ (n + 1))), pow_mul (4 : ZMod (3 ^ (n + 1))),
      dl_spec, four_pow_ell g n hg]
    ring
  rw [pow_eq_iff] at key
  unfold iota at *
  rw [key]; push_cast; rw [ZMod.natCast_zmod_val]; ring

theorem unlog_shift (g n c : ℕ) (hg : g % 3 = 2) (x : ZMod (3 ^ n)) :
    unlog n (x + (c : ZMod (3 ^ n)) * ell g n) = twist g n c (unlog n x) := by
  have h := iota_twist g n c (unlog n x) hg
  rw [iota_unlog] at h
  rw [← h, unlog_iota n _ (twist_spec g n c _ hg).1]

/-- Sums over [0, 3^n) read in discrete-log coordinates. -/
theorem sum_unlog (n : ℕ) (F : ℕ → ℝ) : ∑ x : ZMod (3 ^ n), F (unlog n x) = ∑ y ∈ range (3 ^ n), F y := by
  refine sum_nbij' (unlog n) (iota n) ?_ ?_ ?_ ?_ ?_
  · intro x _; exact mem_range.mpr (unlog_lt n x)
  · intro y _; exact mem_univ _
  · intro x _; exact iota_unlog n x
  · intro y hy; exact unlog_iota n y (mem_range.mp hy)
  · intro x _; rfl

section Fourier

variable {N : ℕ} [NeZero N]

/-- DFT of a real function. -/
noncomputable def ft (f : ZMod N → ℝ) (k : ZMod N) : ℂ := 𝓕 (fun j => (f j : ℂ)) k

theorem ft_eq (f : ZMod N → ℝ) (k : ZMod N) : ft f k = ∑ j : ZMod N, (stdAddChar (-(j * k)) : ℂ) * f j := by
  unfold ft; rw [dft_apply]; simp only [smul_eq_mul]

theorem ft_neg (f : ZMod N → ℝ) (k : ZMod N) : ft f (-k) = (starRingEnd ℂ) (ft f k) := by
  rw [ft_eq, ft_eq, map_sum]
  refine sum_congr rfl (fun j _ => ?_)
  rw [map_mul, Complex.conj_ofReal, ← AddChar.map_neg_eq_conj, mul_neg]

theorem ft_mul_neg (f : ZMod N → ℝ) (k : ZMod N) : ft f k * ft f (-k) = ((‖ft f k‖ ^ 2 : ℝ) : ℂ) := by
  rw [ft_neg, Complex.mul_conj, Complex.normSq_eq_norm_sq]

theorem parseval (f : ZMod N → ℝ) : (N : ℝ) * ∑ j, f j ^ 2 = ∑ k, ‖ft f k‖ ^ 2 := by
  have h := BetPlancherel.autocorr_plancherel f 0
  have hN : (N : ℂ) ≠ 0 := by exact_mod_cast NeZero.ne N
  have h2 : ∑ k : ZMod N, 𝓕 (fun j => (f j : ℂ)) k * 𝓕 (fun j => (f j : ℂ)) (-k) * stdAddChar (k * 0) =
      ((∑ k, ‖ft f k‖ ^ 2 : ℝ) : ℂ) := by
    rw [Complex.ofReal_sum]
    refine sum_congr rfl (fun k _ => ?_)
    rw [mul_zero, AddChar.map_zero_eq_one, mul_one]
    exact ft_mul_neg f k
  rw [h2] at h
  simp only [add_zero, ← sq] at h
  have h3 : (((N : ℝ) * ∑ j, f j ^ 2 : ℝ) : ℂ) = ((∑ k, ‖ft f k‖ ^ 2 : ℝ) : ℂ) := by
    rw [Complex.ofReal_mul, h, ← mul_assoc, Complex.ofReal_natCast, mul_inv_cancel₀ hN, one_mul]
  exact_mod_cast h3

theorem ft_shift (f : ZMod N → ℝ) (s k : ZMod N) :
    ft (fun j => f (j + s)) k = (stdAddChar (k * s) : ℂ) * ft f k := by
  rw [ft_eq, ft_eq, mul_sum]
  refine Fintype.sum_equiv (Equiv.addRight s) _ _ (fun j => ?_)
  simp only [Equiv.coe_addRight]
  rw [← mul_assoc, ← AddChar.map_add_eq_mul]
  congr 2
  ring_nf

/-- A resolvent equation o = c·κ + r·o(·+s) is diagonal on the Fourier side. -/
theorem ft_resolvent (o κ : ZMod N → ℝ) (c r : ℝ) (s : ZMod N) (h : ∀ j, o j = c * κ j + r * o (j + s))
    (k : ZMod N) : ft o k * (1 - r * stdAddChar (k * s)) = c * ft κ k := by
  have e : ft o k = c * ft κ k + r * ft (fun j => o (j + s)) k := by
    rw [ft_eq, ft_eq, ft_eq, mul_sum, mul_sum, ← sum_add_distrib]
    refine sum_congr rfl (fun j _ => ?_)
    conv_lhs => rw [h j]
    push_cast; ring
  rw [ft_shift] at e
  linear_combination e

end Fourier

/-- The Poisson weight W_θ(z) = 3(1−θ)²(1+θ²)/|1−θ²z|². -/
noncomputable def W (θ : ℝ) (z : ℂ) : ℝ := 3 * (1 - θ) ^ 2 * (1 + θ ^ 2) / ‖1 - ((θ ^ 2 : ℝ) : ℂ) * z‖ ^ 2

/-- W_θ is A₂ = 3(1−θ)/(1+θ) times the Poisson kernel of radius θ². -/
theorem W_eq {θ : ℝ} (h0 : 0 ≤ θ) (z : ℂ) :
    W θ z = 3 * (1 - θ) / (1 + θ) * ((1 - (θ ^ 2) ^ 2) / ‖1 - ((θ ^ 2 : ℝ) : ℂ) * z‖ ^ 2) := by
  have h : 1 + θ ≠ 0 := by positivity
  unfold W
  rw [← mul_div_assoc]
  congr 1
  field_simp
  ring

/-- The level-n infinite-letter law in discrete-log coordinates. -/
noncomputable def kap (g : ℕ) (P : ℕ → ℝ) (n : ℕ) (x : ZMod (3 ^ n)) : ℝ := lawInf g P n (unlog n x)

theorem parseval_kap (g : ℕ) (P : ℕ → ℝ) (n : ℕ) : ∑ k, ‖ft (kap g P n) k‖ ^ 2 = QgInf g P n := by
  rw [← parseval]
  unfold QgInf kap
  rw [sum_unlog n (fun y => lawInf g P n y ^ 2)]
  push_cast; rfl

/-- Resolvent recursion of the odd-letter vector: O(y) = (1−θ) f(y) + θ² O(T₁ y). -/
theorem Oinf_rec {g : ℕ} (hc : Nat.Coprime 3 g) {θ : ℝ} (h0 : 0 ≤ θ) (h1 : θ < 1) (n y : ℕ) (hy : y < 3 ^ n) :
    Oinf g (Pgeo θ) n y = (1 - θ) * lawInf g (Pgeo θ) n y + θ ^ 2 * Oinf g (Pgeo θ) n (twist g n 1 y) := by
  have hP : ∀ a, 0 ≤ Pgeo θ a := Pgeo_nonneg h0 h1.le
  have hm := BetAE.mass_range_le h0 h1
  have hl0 : ∀ z < 3 ^ n, 0 ≤ lawInf g (Pgeo θ) n z := fun z _ => tsum_nonneg (fun w => term_nonneg g _ hP n z w)
  have hl1 : ∀ z < 3 ^ n, lawInf g (Pgeo θ) n z ≤ 1 := fun z hz =>
    le_of_tendsto' (tendsto_syrg hc _ hP hm n z hz) (fun K => syrg_le_one hc _ hP hm K n z hz)
  set G : ℕ → ℝ := fun a => if a % 2 = 1 then Pgeo θ a * lawInf g (Pgeo θ) n (twist g n (a / 2) y) else 0 with hG
  have hs : Summable G := by
    refine Summable.of_nonneg_of_le (fun a => ?_) (fun a => ?_) (summable_Pgeo h0 h1)
    · simp only [hG]; split_ifs
      · exact mul_nonneg (hP a) (hl0 _ (twist_lt g n _ y))
      · exact le_rfl
    · simp only [hG]; split_ifs
      · exact mul_le_of_le_one_right (hP a) (hl1 _ (twist_lt g n _ y))
      · exact hP a
  have hsplit := hs.sum_add_tsum_nat_add 2
  have hG0 : G 0 = 0 := by simp [hG]
  have hG1 : G 1 = (1 - θ) * lawInf g (Pgeo θ) n y := by
    simp [hG, BetPoissonElem.twist_zero g n y hy, Pgeo]
  have hG2 : ∀ a, G (a + 2) = θ ^ 2 *
      (if a % 2 = 1 then Pgeo θ a * lawInf g (Pgeo θ) n (twist g n (a / 2) (twist g n 1 y)) else 0) := by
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
        show (2 * i + 1) / 2 = i by omega, twist_comp g n 1 i y hc]
      ring
    · rw [if_neg (by omega), if_neg ha, mul_zero]
  have hO : Oinf g (Pgeo θ) n y = ∑' a, G a := rfl
  rw [hO, ← hsplit, sum_range_succ, sum_range_one, hG0, hG1, zero_add]
  congr 1
  simp_rw [hG2]
  rw [tsum_mul_left]
  rfl

/-- **The Poisson identity.** g ≡ 2 (mod 3), 0 ≤ θ < 1, infinite geometric letters:
  Q_{n+1}(g) = Σ_k W_θ(e(kℓ/3^n)) · |𝓕κ(k)|². -/
theorem QgInf_poisson {g : ℕ} (hg : g % 3 = 2) {θ : ℝ} (h0 : 0 ≤ θ) (h1 : θ < 1) (n : ℕ) :
    QgInf g (Pgeo θ) (n + 1) =
      ∑ k : ZMod (3 ^ n), W θ (stdAddChar (k * ell g n)) * ‖ft (kap g (Pgeo θ) n) k‖ ^ 2 := by
  have hc := BetKinf.coprime_of_mod hg
  set o : ZMod (3 ^ n) → ℝ := fun x => Oinf g (Pgeo θ) n (unlog n x) with ho
  have hrec : ∀ j, o j = (1 - θ) * kap g (Pgeo θ) n j + θ ^ 2 * o (j + ell g n) := by
    intro j
    have hu := unlog_shift g n 1 hg j
    rw [Nat.cast_one, one_mul] at hu
    simp only [ho, kap, hu]
    exact Oinf_rec hc h0 h1 n _ (unlog_lt n j)
  have hsum : ∑ y ∈ range (3 ^ n), Oinf g (Pgeo θ) n y ^ 2 = ∑ x, o x ^ 2 :=
    (sum_unlog n (fun y => Oinf g (Pgeo θ) n y ^ 2)).symm
  have hpar := parseval o
  rw [QgInf_geom_resolvent hg h0 h1 n, hsum]
  have e : (3 : ℝ) ^ (n + 1) * ((1 + θ ^ 2) * ∑ x, o x ^ 2) =
      3 * (1 + θ ^ 2) * (((3 ^ n : ℕ) : ℝ) * ∑ x, o x ^ 2) := by push_cast; ring
  rw [e, hpar, mul_sum]
  refine sum_congr rfl (fun k _ => ?_)
  have hk := congrArg (fun z : ℂ => ‖z‖ ^ 2) (ft_resolvent o _ (1 - θ) (θ ^ 2) (ell g n) hrec k)
  simp only [norm_mul, mul_pow, Complex.norm_real, Real.norm_eq_abs, sq_abs] at hk
  have hne : ‖1 - ((θ ^ 2 : ℝ) : ℂ) * stdAddChar (k * ell g n)‖ ≠ 0 := by
    rw [norm_ne_zero_iff, sub_ne_zero]
    intro h
    have h' := congrArg norm h
    rw [norm_one, norm_mul, AddChar.norm_apply, mul_one, Complex.norm_real, Real.norm_eq_abs,
      abs_of_nonneg (sq_nonneg θ)] at h'
    nlinarith
  unfold W
  rw [div_mul_eq_mul_div, eq_div_iff (pow_ne_zero 2 hne)]
  linear_combination 3 * (1 + θ ^ 2) * hk

/-- **Finite-letter Fourier form**, arbitrary letter weights on [0, L). -/
theorem Q_fourier (g L : ℕ) (P : ℕ → ℝ) (hg : g % 3 = 2) (n : ℕ) :
    ((Qgm g L P (n + 1) : ℝ) : ℂ) = 3 ^ (n + 1) * ∑ a ∈ range L, ∑ b ∈ range L,
      if a % 2 = b % 2 then ((P a * P b : ℝ) : ℂ) * (((3 ^ n : ℕ) : ℂ)⁻¹ * ∑ k : ZMod (3 ^ n),
        ((‖ft (fun x => syrg g L P n (unlog n x)) k‖ ^ 2 : ℝ) : ℂ) *
          stdAddChar (k * ((BetPoissonElem.lag a b : ZMod (3 ^ n)) * ell g n))) else 0 := by
  have hC : ∀ c : ℕ, ((BetPoissonElem.C g L P n c : ℝ) : ℂ) = ((3 ^ n : ℕ) : ℂ)⁻¹ * ∑ k : ZMod (3 ^ n),
      ((‖ft (fun x => syrg g L P n (unlog n x)) k‖ ^ 2 : ℝ) : ℂ) *
        stdAddChar (k * ((c : ZMod (3 ^ n)) * ell g n)) := by
    intro c
    rw [BetPlancherel.C_plancherel g L P n c (iota n) (ell g n) (fun x => syrg g L P n (unlog n x))
      (iota_inj n) (iota_surj n) (fun y _ => ⟨(twist_spec g n c y hg).1, iota_twist g n c y hg⟩)
      (fun y hy => by rw [unlog_iota n y hy])]
    congr 1
    refine sum_congr rfl (fun k _ => ?_)
    rw [← ft_mul_neg]; rfl
  rw [BetPoissonElem.Q_twist_expansion g L P hg n]
  push_cast
  congr 1
  refine sum_congr rfl (fun a _ => sum_congr rfl (fun b _ => ?_))
  split_ifs
  · rw [Complex.ofReal_mul, hC]; push_cast; ring
  · rfl

end BetPoisson
