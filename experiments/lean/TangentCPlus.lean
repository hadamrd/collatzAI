import TangentPair
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Bounds
import Mathlib.Analysis.Real.Pi.Bounds

/-!
# Theorem C⁺: the Markov constant at the top gap (paper/drafts_parity_bound.md §1)

Every base-`q` tangent pair (`q ≥ 3`) of order `k ≥ 1` has span `N = max(x_t, y_t) > 2 + 2(q − 1)k²`;
in base 3, `N ≥ 4k² + 3`.

* `cheb_rec`      : `T_{k+2}(z) = 2z T_{k+1}(z) − T_k(z)` (evaluated, natural index).
* `cheb_aux`      : joint induction on `k` (for `s ≥ 0`, with `O(f) = f(1+s) − f(1−s)`, `E(f) = f(1+s) + f(1−s)`,
  `D_k = T_{k+1} − T_k`): `O(T_k) ≥ 2k²s`, `E(T_k) ≥ 2`, `O(D_k) ≥ 2(2k+1)s`, `E(D_k) ≥ 0`.
  This is the "all Taylor coefficients of `T_k` at 1 are `≥ 0`" fact, in the only form used.
* `cheb_gap`      : `T_k(1 + s) − T_k(1 − s) ≥ 2k²s` for all real `s ≥ 0`.
* `cplus_abstract`: real base `q > 1`, signs `ε_i = ±1`, the signed measure kills `ℝ[x]_{≤k}`,
  top dipole `x_t = N`, `y_t = N − 2`, `N > 2`, and every lower point (`i < t`) in `[1, N − 1]`
  ⇒ `N > 2 + 2(q − 1)k²`. Test polynomial: `T_k(1 + 2(x − (N − 1))/(N − 2))` (`TangentCheb.stretch k 1 (N−2)`).
* `cplus_oriented`: the integer instance with `y_t + 2 = x_t` (lower points are automatically in `[1, N − 1]`).
* `gap2_bound`    : tangent pairs (integer `q ≥ 2`) with `|x_t − y_t| = 2`: `N > 2 + 2(q − 1)k²`.
* `gap4_bound3`   : base 3, `|x_t − y_t| ≥ 4` (via `TangentCheb.thmC3_max`): `N > 4k² + 2`.
* `M3_cplus`      : **Theorem C⁺, base 3**: `IsTangentPair 3 k t x y → 1 ≤ k → 4k² + 3 ≤ max(x_t, y_t)`.
* `gap4_bound_q`  : base `q ≥ 4`, `|x_t − y_t| ≥ 4` (via `TangentCheb.thmC`, `x ≤ tan x`): `N > 2 + 2(q − 1)k²`.
* `cplus_q`       : **Theorem C⁺, base `q ≥ 3`**: `2 + 2(q − 1)k² < max(x_t, y_t)`.
-/

namespace TangentCPlus

open Finset Polynomial Real TangentPair

/-- `T_k` evaluated at a real point, natural index. -/
noncomputable def v (k : ℕ) (z : ℝ) : ℝ := (Polynomial.Chebyshev.T ℝ k).eval z

theorem v_zero (z : ℝ) : v 0 z = 1 := by simp [v]

theorem v_one (z : ℝ) : v 1 z = z := by simp [v]

theorem cheb_rec (k : ℕ) (z : ℝ) : v (k + 1 + 1) z = 2 * z * v (k + 1) z - v k z := by
  unfold v
  have h := Polynomial.Chebyshev.T_add_two ℝ (k : ℤ)
  rw [show ((k + 1 + 1 : ℕ) : ℤ) = (k : ℤ) + 2 by push_cast; ring,
    show ((k + 1 : ℕ) : ℤ) = (k : ℤ) + 1 by push_cast; ring, h]
  simp only [eval_sub, eval_mul, eval_X]
  norm_num

/-- Joint induction: odd/even parts of `T_k` and of `T_{k+1} − T_k` around `1`. -/
theorem cheb_aux (s : ℝ) (hs : 0 ≤ s) (k : ℕ) :
    2 * (k : ℝ) ^ 2 * s ≤ v k (1 + s) - v k (1 - s) ∧
    2 ≤ v k (1 + s) + v k (1 - s) ∧
    2 * (2 * (k : ℝ) + 1) * s ≤ (v (k + 1) (1 + s) - v k (1 + s)) - (v (k + 1) (1 - s) - v k (1 - s)) ∧
    0 ≤ (v (k + 1) (1 + s) - v k (1 + s)) + (v (k + 1) (1 - s) - v k (1 - s)) := by
  induction k with
  | zero =>
    simp only [zero_add, v_zero, v_one, Nat.cast_zero]
    refine ⟨by nlinarith, by norm_num, by nlinarith, by nlinarith⟩
  | succ k ih =>
    obtain ⟨h1, h2, h3, h4⟩ := ih
    have ra := cheb_rec k (1 + s)
    have rb := cheb_rec k (1 - s)
    set a := v k (1 + s)
    set b := v k (1 - s)
    set c := v (k + 1) (1 + s)
    set d := v (k + 1) (1 - s)
    push_cast
    have g1 : 2 * ((k : ℝ) + 1) ^ 2 * s ≤ c - d := by nlinarith
    have g2 : 2 ≤ c + d := by linarith
    have hk0 : (0 : ℝ) ≤ k := Nat.cast_nonneg k
    have hcd : 0 ≤ c - d := le_trans (by positivity) g1
    have p1 : 2 * s ≤ s * (c + d) := by nlinarith
    have p2 : 0 ≤ s * (c - d) := mul_nonneg hs hcd
    refine ⟨g1, g2, ?_, ?_⟩
    · rw [ra, rb]; nlinarith
    · rw [ra, rb]; nlinarith

/-- **Markov-type gap at 1**: `T_k(1 + s) − T_k(1 − s) ≥ 2k²s` for `s ≥ 0`. -/
theorem cheb_gap (k : ℕ) (s : ℝ) (hs : 0 ≤ s) :
    2 * (k : ℝ) ^ 2 * s ≤ (Polynomial.Chebyshev.T ℝ k).eval (1 + s) - (Polynomial.Chebyshev.T ℝ k).eval (1 - s) :=
  (cheb_aux s hs k).1

/-- **Theorem C⁺, abstract real form** (case `|δ_t| = 2`). -/
theorem cplus_abstract (q : ℝ) (hq : 1 < q) (k t : ℕ) (N : ℝ) (x y ε : ℕ → ℝ)
    (hε : ∀ i ≤ t, ε i = 1 ∨ ε i = -1)
    (hx : ∀ i < t, 1 ≤ x i ∧ x i ≤ N - 1) (hy : ∀ i < t, 1 ≤ y i ∧ y i ≤ N - 1)
    (hN : 2 < N) (hxt : x t = N) (hyt : y t = N - 2)
    (hann : ∀ P : ℝ[X], P.natDegree ≤ k →
      ∑ i ∈ range (t + 1), q ^ i * ε i * (P.eval (x i) - P.eval (y i)) = 0) :
    2 + 2 * (q - 1) * (k : ℝ) ^ 2 < N := by
  set L := N - 2 with hLdef
  have hL : 0 < L := by rw [hLdef]; linarith
  set P := TangentCheb.stretch k 1 L with hP
  have hbound : ∀ z, 1 ≤ z → z ≤ N - 1 → |P.eval z| ≤ 1 := fun z h1 h2 =>
    TangentCheb.stretch_abs_le k 1 L z hL h1 (by rw [hLdef]; linarith)
  have hPN : P.eval N = (Polynomial.Chebyshev.T ℝ k).eval (1 + 2 / L) := by
    rw [hP, TangentCheb.stretch_eval k 1 L N hL]
    congr 1
    rw [hLdef]; field_simp; ring
  have hPy : P.eval (N - 2) = (Polynomial.Chebyshev.T ℝ k).eval (1 - 2 / L) := by
    rw [hP, TangentCheb.stretch_eval k 1 L (N - 2) hL]
    congr 1
    rw [hLdef]; field_simp; ring
  have hgap : 2 * (k : ℝ) ^ 2 * (2 / L) ≤ P.eval N - P.eval (N - 2) := by
    rw [hPN, hPy]; exact cheb_gap k _ (by positivity)
  set e : ℕ → ℝ := fun i => ε i * (P.eval (x i) - P.eval (y i)) with he
  have hsum : ∑ i ∈ range (t + 1), q ^ i * e i = 0 := by
    rw [← hann P (TangentCheb.stretch_natDegree k 1 L)]
    refine sum_congr rfl fun i _ => ?_
    simp only [he]; ring
  have hle : ∀ i < t, |e i| ≤ 2 := by
    intro i hi
    have hεi : |ε i| = 1 := by
      rcases hε i hi.le with h | h <;> simp [h]
    simp only [he]
    rw [abs_mul, hεi, one_mul]
    have h1 := hbound (x i) (hx i hi).1 (hx i hi).2
    have h2 := hbound (y i) (hy i hi).1 (hy i hi).2
    calc |P.eval (x i) - P.eval (y i)| ≤ |P.eval (x i)| + |P.eval (y i)| := abs_sub _ _
      _ ≤ 2 := by linarith
  have htop : P.eval N - P.eval (N - 2) ≤ |e t| := by
    have hεt : |ε t| = 1 := by
      rcases hε t le_rfl with h | h <;> simp [h]
    simp only [he]
    rw [abs_mul, hεt, one_mul, hxt, hyt]
    exact le_abs_self _
  have hc := TangentCheb.coin_lt q hq t e hle hsum
  have h1 : 2 * (k : ℝ) ^ 2 * (2 / L) < 2 / (q - 1) := by linarith
  have hq1 : 0 < q - 1 := by linarith
  rw [lt_div_iff₀ hq1] at h1
  have h2 := mul_lt_mul_of_pos_right h1 hL
  have e1 : 2 * (k : ℝ) ^ 2 * (2 / L) * (q - 1) * L = 4 * (k : ℝ) ^ 2 * (q - 1) := by
    field_simp; ring
  rw [e1] at h2
  nlinarith

/-- Integer instance of `cplus_abstract`, oriented `y_t + 2 = x_t`. -/
theorem cplus_oriented (q : ℝ) (hq : 1 < q) (k t : ℕ) (x y : ℕ → ℕ) (ε : ℕ → ℝ)
    (hε : ∀ i ≤ t, ε i = 1 ∨ ε i = -1)
    (hx0 : 1 ≤ x 0) (hy0 : 1 ≤ y 0) (hxm : ∀ i < t, x i < x (i + 1)) (hym : ∀ i < t, y i < y (i + 1))
    (htop : y t + 2 = x t)
    (hann : ∀ P : ℝ[X], P.natDegree ≤ k →
      ∑ i ∈ range (t + 1), q ^ i * ε i * (P.eval (x i : ℝ) - P.eval (y i : ℝ)) = 0) :
    2 + 2 * (q - 1) * (k : ℝ) ^ 2 < (x t : ℝ) := by
  have bx := mono_bounds t x hxm
  have by' := mono_bounds t y hym
  have hlow : ∀ (z : ℕ → ℕ), 1 ≤ z 0 → (∀ i < t, z i < z (i + 1)) → ∀ i < t, 1 ≤ z i ∧ z i + 1 ≤ z t := by
    intro z hz0 hzm i hi
    have b := mono_bounds t z hzm
    exact ⟨le_trans hz0 (b i hi.le).1, lt_of_lt_of_le (hzm i hi) (b (i + 1) hi).2⟩
  have hyt1 : 1 ≤ y t := le_trans hy0 (by' t le_rfl).1
  refine cplus_abstract q hq k t (x t : ℝ) (fun i => (x i : ℝ)) (fun i => (y i : ℝ)) ε hε ?_ ?_ ?_ rfl ?_ hann
  · intro i hi
    obtain ⟨h1, h2⟩ := hlow x hx0 hxm i hi
    constructor
    · exact_mod_cast h1
    · have : ((x i + 1 : ℕ) : ℝ) ≤ (x t : ℝ) := by exact_mod_cast h2
      push_cast at this; linarith
  · intro i hi
    obtain ⟨h1, h2⟩ := hlow y hy0 hym i hi
    constructor
    · exact_mod_cast h1
    · have : ((y i + 1 + 2 : ℕ) : ℝ) ≤ (x t : ℝ) := by exact_mod_cast (by omega : y i + 1 + 2 ≤ x t)
      push_cast at this; linarith
  · have : ((1 + 2 : ℕ) : ℝ) ≤ (x t : ℝ) := by exact_mod_cast (by omega : 1 + 2 ≤ x t)
    push_cast at this; linarith
  · have : ((y t + 2 : ℕ) : ℝ) = (x t : ℝ) := by exact_mod_cast htop
    push_cast at this; linarith

/-- Tangent pairs with top gap `|x_t − y_t| = 2`, integer base `q ≥ 2`: `N > 2 + 2(q − 1)k²`. -/
theorem gap2_bound (q k t : ℕ) (hq : 2 ≤ q) (x y : ℕ → ℕ) (h : IsTangentPair q k t x y)
    (h2 : x t = y t + 2 ∨ y t = x t + 2) :
    2 + 2 * ((q : ℝ) - 1) * (k : ℝ) ^ 2 < ((max (x t) (y t) : ℕ) : ℝ) := by
  have hpar := parity_coupling q t hq x y (h.tang 0 (Nat.zero_le _))
  have hann := annihilate q k t x y h.tang hpar
  have hq1 : (1 : ℝ) < q := by exact_mod_cast (by omega : 1 < q)
  have hε : ∀ i ≤ t, (-1 : ℝ) ^ (x i) = 1 ∨ (-1 : ℝ) ^ (x i) = -1 := by
    intro i _; rw [neg_one_pow_real]; split_ifs <;> simp
  rcases h2 with h2 | h2
  · rw [max_eq_left (by omega)]
    refine cplus_oriented q hq1 k t x y (fun i => (-1 : ℝ) ^ (x i)) hε h.x0_pos h.y0_pos h.x_mono h.y_mono
      (by omega) ?_
    intro P hP; simpa using hann P hP
  · rw [max_eq_right (by omega)]
    refine cplus_oriented q hq1 k t y x (fun i => -(-1 : ℝ) ^ (x i)) ?_ h.y0_pos h.x0_pos h.y_mono h.x_mono
      (by omega) ?_
    · intro i hi; rcases hε i hi with h' | h' <;> simp [h']
    · intro P hP
      have := hann P hP
      rw [← this]
      refine sum_congr rfl fun i _ => ?_
      ring

/-- Base 3, top gap `|x_t − y_t| ≥ 4` (Theorem C with `δ ≥ 4`): `N > 4k² + 2`. -/
theorem gap4_bound3 (k t : ℕ) (hk : 1 ≤ k) (x y : ℕ → ℕ) (h : IsTangentPair 3 k t x y)
    (h4 : 4 ≤ |(x t : ℝ) - y t|) :
    4 * (k : ℝ) ^ 2 + 2 < ((max (x t) (y t) : ℕ) : ℝ) := by
  have hpar := parity_coupling 3 t (by norm_num) x y (h.tang 0 (Nat.zero_le _))
  have hann := annihilate 3 k t x y h.tang hpar
  obtain ⟨hx, hy⟩ := in_box 3 k t x y h
  have hC := TangentCheb.thmC3_max k t hk _ |(x t : ℝ) - y t| (fun i => (x i : ℝ)) (fun i => (y i : ℝ))
    (fun i => (-1 : ℝ) ^ (x i)) (by intro i _; rw [neg_one_pow_real]; split_ifs <;> simp) hx hy
    (by simp only [Nat.cast_max]) (by linarith) rfl (by intro P hP; simpa using hann P hP)
  set c := cos (π / (2 * k)) with hcdef
  have hk' : (1 : ℝ) ≤ k := by exact_mod_cast hk
  have hc : c < 1 := by
    have := TangentCheb.cos_div_lt_one k hk (φ := π / 2) (by positivity) (by linarith [pi_pos])
    rwa [show π / 2 / (k : ℝ) = π / (2 * k) by field_simp] at this
  have hs : 0 < 1 - c := by linarith
  have hcos := Real.one_sub_sq_div_two_le_cos (x := π / (2 * k))
  have hup : 1 - c ≤ π ^ 2 / (8 * (k : ℝ) ^ 2) := by
    have e : (π / (2 * k)) ^ 2 / 2 = π ^ 2 / (8 * (k : ℝ) ^ 2) := by field_simp; ring
    rw [← e]; linarith
  have h8 : 8 / (π ^ 2 / (8 * (k : ℝ) ^ 2)) ≤ 2 * |(x t : ℝ) - y t| / (1 - c) := by
    calc 8 / (π ^ 2 / (8 * (k : ℝ) ^ 2)) ≤ 8 / (1 - c) := div_le_div_of_nonneg_left (by norm_num) hs hup
      _ ≤ 2 * |(x t : ℝ) - y t| / (1 - c) := div_le_div_of_nonneg_right (by linarith) hs.le
  have hpi : π ^ 2 < 10 := by nlinarith [pi_lt_d2, pi_pos]
  have hpi0 : 0 < π ^ 2 := by positivity
  have e2 : 8 / (π ^ 2 / (8 * (k : ℝ) ^ 2)) = 64 * (k : ℝ) ^ 2 / π ^ 2 := by field_simp; ring
  have h6 : 6 * (k : ℝ) ^ 2 ≤ 64 * (k : ℝ) ^ 2 / π ^ 2 := by
    rw [le_div_iff₀ hpi0]; nlinarith
  nlinarith

/-- Parity and `x_t ≠ y_t`: the top gap is `2` or `≥ 4`. -/
theorem top_gap_cases (a b : ℕ) (hp : a % 2 = b % 2) (hne : a ≠ b) :
    (a = b + 2 ∨ b = a + 2) ∨ (4 : ℝ) ≤ |(a : ℝ) - b| := by
  rcases Nat.lt_or_ge a b with h | h
  · by_cases h2 : b = a + 2
    · exact Or.inl (Or.inr h2)
    · right
      have : a + 4 ≤ b := by omega
      have h' : (a : ℝ) + 4 ≤ b := by exact_mod_cast this
      rw [abs_of_neg (by linarith)]; linarith
  · by_cases h2 : a = b + 2
    · exact Or.inl (Or.inl h2)
    · right
      have : b + 4 ≤ a := by omega
      have h' : (b : ℝ) + 4 ≤ a := by exact_mod_cast this
      rw [abs_of_nonneg (by linarith)]; linarith

/-- **Theorem C⁺, base 3**: every base-3 tangent pair of order `k ≥ 1` has span `N ≥ 4k² + 3`. -/
theorem M3_cplus (k t : ℕ) (x y : ℕ → ℕ) (h : IsTangentPair 3 k t x y) (hk : 1 ≤ k) :
    4 * k ^ 2 + 3 ≤ max (x t) (y t) := by
  have hpar := parity_coupling 3 t (by norm_num) x y (h.tang 0 (Nat.zero_le _))
  have hr : 4 * (k : ℝ) ^ 2 + 2 < ((max (x t) (y t) : ℕ) : ℝ) := by
    rcases top_gap_cases (x t) (y t) (hpar t le_rfl) h.net with h2 | h4
    · have := gap2_bound 3 k t (by norm_num) x y h h2
      have e : (2 : ℝ) + 2 * (((3 : ℕ) : ℝ) - 1) * (k : ℝ) ^ 2 = 4 * (k : ℝ) ^ 2 + 2 := by push_cast; ring
      linarith
    · exact gap4_bound3 k t hk x y h h4
  have e : ((4 * k ^ 2 + 2 : ℕ) : ℝ) = 4 * (k : ℝ) ^ 2 + 2 := by push_cast; ring
  have : ((4 * k ^ 2 + 2 : ℕ) : ℝ) < ((max (x t) (y t) : ℕ) : ℝ) := by rw [e]; exact hr
  have := (Nat.cast_lt (α := ℝ)).mp this
  omega

/-- `M_3`-free form: `4k² + 3 ≤ N` for every base-3 tangent pair of order `k ≥ 1`, of any length. -/
theorem M3_cplus_all (k : ℕ) (hk : 1 ≤ k) :
    ∀ (t : ℕ) (x y : ℕ → ℕ), IsTangentPair 3 k t x y → 4 * k ^ 2 + 3 ≤ max (x t) (y t) :=
  fun t x y h => M3_cplus k t x y h hk

/-! ## General base `q ≥ 3` -/

/-- `φ_q = arccos(1 − 2/(q − 1))` satisfies `φ_q² ≤ 4/(q − 2)` for real `q ≥ 3`. -/
theorem phi_sq_le (q : ℝ) (hq : 3 ≤ q) :
    arccos (1 - 2 / (q - 1)) ^ 2 ≤ 4 / (q - 2) := by
  set c0 := 1 - 2 / (q - 1) with hc0
  set φ := arccos c0 with hφ
  have hq1 : 0 < q - 1 := by linarith
  have hq2 : 0 < q - 2 := by linarith
  have hc0nn : 0 ≤ c0 := by
    rw [hc0]; have : 2 / (q - 1) ≤ 1 := by rw [div_le_iff₀ hq1]; linarith
    linarith
  have hc0le : c0 ≤ 1 := by
    rw [hc0]; have : 0 ≤ 2 / (q - 1) := div_nonneg (by norm_num) hq1.le
    linarith
  have hφ0 : 0 ≤ φ := arccos_nonneg _
  have hφπ : φ ≤ π / 2 := arccos_le_pi_div_two.mpr hc0nn
  have hcosφ : cos φ = c0 := cos_arccos (by linarith) hc0le
  set α := φ / 2 with hα
  have hα0 : 0 ≤ α := by positivity
  have hαπ : α < π / 2 := by rw [hα]; linarith [pi_pos]
  have htan := Real.le_tan hα0 hαπ
  have hcos2 : cos α ^ 2 = (q - 2) / (q - 1) := by
    have := Real.cos_sq α
    rw [show 2 * α = φ by rw [hα]; ring, hcosφ, hc0] at this
    rw [this]; field_simp; ring
  have hsin2 : sin α ^ 2 = 1 / (q - 1) := by
    have := Real.cos_sq' α
    rw [hcos2] at this
    have e : sin α ^ 2 = 1 - (q - 2) / (q - 1) := by linarith
    rw [e]; field_simp; ring
  have hcpos : 0 < cos α ^ 2 := by rw [hcos2]; positivity
  have htan2 : tan α ^ 2 = 1 / (q - 2) := by
    rw [tan_eq_sin_div_cos, div_pow, hsin2, hcos2]
    field_simp
  have hsq : α ^ 2 ≤ tan α ^ 2 := pow_le_pow_left₀ hα0 htan 2
  have : φ ^ 2 = 4 * α ^ 2 := by rw [hα]; ring
  rw [this]
  calc 4 * α ^ 2 ≤ 4 * tan α ^ 2 := by linarith
    _ = 4 / (q - 2) := by rw [htan2]; ring

/-- Base `q ≥ 4`, top gap `|x_t − y_t| ≥ 4` (Theorem C with `δ ≥ 4`): `N > 2 + 2(q − 1)k²`. -/
theorem gap4_bound_q (q k t : ℕ) (hq : 4 ≤ q) (hk : 1 ≤ k) (x y : ℕ → ℕ) (h : IsTangentPair q k t x y)
    (h4 : 4 ≤ |(x t : ℝ) - y t|) :
    2 + 2 * ((q : ℝ) - 1) * (k : ℝ) ^ 2 < ((max (x t) (y t) : ℕ) : ℝ) := by
  have hpar := parity_coupling q t (by omega) x y (h.tang 0 (Nat.zero_le _))
  have hann := annihilate q k t x y h.tang hpar
  obtain ⟨hx, hy⟩ := in_box q k t x y h
  have hq4 : (4 : ℝ) ≤ q := by exact_mod_cast hq
  have hq2 : (2 : ℝ) ≤ q := by linarith
  have hq1 : (0 : ℝ) < q - 1 := by linarith
  have hε : ∀ i ≤ t, (-1 : ℝ) ^ (x i) = 1 ∨ (-1 : ℝ) ^ (x i) = -1 := by
    intro i _; rw [neg_one_pow_real]; split_ifs <;> simp
  set φ := arccos (1 - 2 / ((q : ℝ) - 1)) with hφ
  have hC : 1 + 2 * |(x t : ℝ) - y t| / (1 - cos (φ / k)) < ((max (x t) (y t) : ℕ) : ℝ) := by
    rcases le_total (y t) (x t) with hle | hle
    · refine TangentCheb.thmC q hq2 k t hk _ _ (fun i => (x i : ℝ)) (fun i => (y i : ℝ))
        (fun i => (-1 : ℝ) ^ (x i)) hε hx hy (by simp [max_eq_left hle])
        (by linarith) rfl ?_
      intro P hP; simpa using hann P hP
    · refine TangentCheb.thmC q hq2 k t hk _ _ (fun i => (y i : ℝ)) (fun i => (x i : ℝ))
        (fun i => -(-1 : ℝ) ^ (x i)) ?_ hy hx (by simp [max_eq_right hle])
        (by linarith) (abs_sub_comm _ _) ?_
      · intro i hi; rcases hε i hi with h' | h' <;> simp [h']
      · intro P hP
        have := hann P hP
        rw [← this]
        refine sum_congr rfl fun i _ => ?_
        ring
  have hk' : (1 : ℝ) ≤ k := by exact_mod_cast hk
  have hhi : 1 - 2 / ((q : ℝ) - 1) < 1 := by
    have : 0 < 2 / ((q : ℝ) - 1) := div_pos (by norm_num) hq1
    linarith
  have hs : 0 < 1 - cos (φ / k) := by
    have := TangentCheb.cos_div_lt_one k hk (arccos_pos.mpr hhi) (arccos_le_pi _); linarith
  have hφ2 := phi_sq_le (q : ℝ) (by linarith)
  have hcos := Real.one_sub_sq_div_two_le_cos (x := φ / k)
  have hup : 1 - cos (φ / k) ≤ 2 / (((q : ℝ) - 2) * (k : ℝ) ^ 2) := by
    have e : (φ / k) ^ 2 / 2 = φ ^ 2 / (2 * (k : ℝ) ^ 2) := by field_simp
    have hk2 : (0 : ℝ) < 2 * (k : ℝ) ^ 2 := by positivity
    have : φ ^ 2 / (2 * (k : ℝ) ^ 2) ≤ 4 / ((q : ℝ) - 2) / (2 * (k : ℝ) ^ 2) :=
      div_le_div_of_nonneg_right hφ2 hk2.le
    have e2 : 4 / ((q : ℝ) - 2) / (2 * (k : ℝ) ^ 2) = 2 / (((q : ℝ) - 2) * (k : ℝ) ^ 2) := by
      field_simp; ring
    linarith
  have hd : 0 < ((q : ℝ) - 2) * (k : ℝ) ^ 2 := by
    have : (0 : ℝ) < (q : ℝ) - 2 := by linarith
    positivity
  have h8 : 8 / (2 / (((q : ℝ) - 2) * (k : ℝ) ^ 2)) ≤ 2 * |(x t : ℝ) - y t| / (1 - cos (φ / k)) := by
    calc 8 / (2 / (((q : ℝ) - 2) * (k : ℝ) ^ 2)) ≤ 8 / (1 - cos (φ / k)) :=
          div_le_div_of_nonneg_left (by norm_num) hs hup
      _ ≤ 2 * |(x t : ℝ) - y t| / (1 - cos (φ / k)) := div_le_div_of_nonneg_right (by linarith) hs.le
  have e3 : 8 / (2 / (((q : ℝ) - 2) * (k : ℝ) ^ 2)) = 4 * ((q : ℝ) - 2) * (k : ℝ) ^ 2 := by
    field_simp; ring
  rw [e3] at h8
  have hk2 : (1 : ℝ) ≤ (k : ℝ) ^ 2 := by nlinarith
  nlinarith

/-- **Theorem C⁺, base `q ≥ 3`**: every base-`q` tangent pair of order `k ≥ 1` has span `N > 2 + 2(q − 1)k²`. -/
theorem cplus_q (q k t : ℕ) (hq : 3 ≤ q) (hk : 1 ≤ k) (x y : ℕ → ℕ) (h : IsTangentPair q k t x y) :
    2 + 2 * ((q : ℝ) - 1) * (k : ℝ) ^ 2 < ((max (x t) (y t) : ℕ) : ℝ) := by
  have hpar := parity_coupling q t (by omega) x y (h.tang 0 (Nat.zero_le _))
  rcases top_gap_cases (x t) (y t) (hpar t le_rfl) h.net with h2 | h4
  · exact gap2_bound q k t (by omega) x y h h2
  · rcases Nat.lt_or_ge q 4 with hq3 | hq4
    · obtain rfl : q = 3 := by omega
      have := gap4_bound3 k t hk x y h h4
      have e : (2 : ℝ) + 2 * (((3 : ℕ) : ℝ) - 1) * (k : ℝ) ^ 2 = 4 * (k : ℝ) ^ 2 + 2 := by push_cast; ring
      linarith
    · exact gap4_bound_q q k t hq4 hk x y h h4

end TangentCPlus
