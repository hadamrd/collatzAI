import Mathlib.Analysis.SpecialFunctions.Trigonometric.Chebyshev.RootsExtrema
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Chebyshev.Basic
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Inverse
import Mathlib.Algebra.Field.GeomSum
import Mathlib.Algebra.Polynomial.Degree.Lemmas
import Mathlib.Algebra.Polynomial.Degree.SmallDegree
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/-!
# Theorem C: Chebyshev at the top (paper/tangent_pairs_course.md, Lecture II.3, Theorem II.3.1)

Abstract real form of the span bound for tangent pairs. No integrality and no parity is used:
only the annihilation identity of Reformulation II.1.3 for real polynomials of degree `≤ k`.

* `coin_le`, `coin_abs_le`, `coin_lt` : top-level domination (Lemma II.1.2's "top coin wins",
  Domination lemma II.2.1 at the real place). For real `q > 1`, `|e_i| ≤ 2` (`i < t`) and
  `Σ_{i ≤ t} q^i e_i = 0` give `q^t |e_t| ≤ 2 (q^t − 1)/(q − 1)`, hence `|e_t| < 2/(q − 1)`.
  `coin3_lt` : base 3, `|e_t| < 1`.
* `cheb_one`, `cheb_abs_le_one`, `cheb_cos`, `cheb_cos_pi_div_two` : the Chebyshev facts
  `T_k(1) = 1`, `|T_k| ≤ 1` on `[−1,1]`, `T_k(cos(φ/k)) = cos φ`, `T_k(cos(π/(2k))) = 0`.
* `stretch` : the affinely stretched Chebyshev polynomial `P = T_k ∘ ℓ` with
  `ℓ(x) = −1 + 2(x − A)/(N − A)`; `natDegree P ≤ k`, `|P| ≤ 1` on `[A, N]`, `P(N) = 1`.
* `thmC` : general base `q ≥ 2` (real), `φ_q = arccos(1 − 2/(q − 1))`:
  `N > 1 + 2δ/(1 − cos(φ_q/k))`, when `x_t = N`, `|x_t − y_t| = δ > 0`, all points in `[1, N]`.
* `thmC3` : base 3, `N > 1 + 2δ/(1 − cos(π/(2k)))`.
* `thmC3_max` : base 3 with `max(x_t, y_t) = N` (covers the symmetric case `y_t = N`).
* `thmC3_two` : base 3 with `δ ≥ 2` (Lemma II.1.2 gives this for integer pairs):
  `N > 1 + 4/(1 − cos(π/(2k)))`.
-/

namespace TangentCheb

open Finset Polynomial Real

/-! ## (1) Top-level domination -/

theorem coin_le (q : ℝ) (hq : 1 < q) (t : ℕ) (e : ℕ → ℝ) (he : ∀ i < t, |e i| ≤ 2)
    (hsum : ∑ i ∈ range (t + 1), q ^ i * e i = 0) :
    q ^ t * |e t| ≤ 2 * (q ^ t - 1) / (q - 1) := by
  have hq0 : (0 : ℝ) < q := by linarith
  rw [sum_range_succ] at hsum
  have h1 : q ^ t * e t = -∑ i ∈ range t, q ^ i * e i := by linarith
  have h2 : |∑ i ∈ range t, q ^ i * e i| ≤ ∑ i ∈ range t, q ^ i * 2 := by
    refine (abs_sum_le_sum_abs _ _).trans (sum_le_sum fun i hi => ?_)
    rw [abs_mul, abs_of_pos (pow_pos hq0 _)]
    exact mul_le_mul_of_nonneg_left (he i (mem_range.mp hi)) (pow_pos hq0 _).le
  have h3 : ∑ i ∈ range t, q ^ i * 2 = 2 * (q ^ t - 1) / (q - 1) := by
    rw [← sum_mul, geom_sum_eq hq.ne']; ring
  calc q ^ t * |e t| = |q ^ t * e t| := by rw [abs_mul, abs_of_pos (pow_pos hq0 _)]
    _ = |∑ i ∈ range t, q ^ i * e i| := by rw [h1, abs_neg]
    _ ≤ _ := h2
    _ = _ := h3

theorem coin_abs_le (q : ℝ) (hq : 1 < q) (t : ℕ) (e : ℕ → ℝ) (he : ∀ i < t, |e i| ≤ 2)
    (hsum : ∑ i ∈ range (t + 1), q ^ i * e i = 0) :
    |e t| ≤ 2 * (q ^ t - 1) / ((q - 1) * q ^ t) := by
  have hqt : 0 < q ^ t := pow_pos (by linarith) _
  have h := coin_le q hq t e he hsum
  rw [le_div_iff₀ (mul_pos (by linarith) hqt)]
  rw [le_div_iff₀ (by linarith)] at h
  nlinarith

theorem coin_lt (q : ℝ) (hq : 1 < q) (t : ℕ) (e : ℕ → ℝ) (he : ∀ i < t, |e i| ≤ 2)
    (hsum : ∑ i ∈ range (t + 1), q ^ i * e i = 0) :
    |e t| < 2 / (q - 1) := by
  have hqt : 0 < q ^ t := pow_pos (by linarith) _
  have h := coin_le q hq t e he hsum
  rw [le_div_iff₀ (by linarith)] at h
  rw [lt_div_iff₀ (by linarith)]
  by_contra hc
  push Not at hc
  nlinarith

theorem coin3_lt (t : ℕ) (e : ℕ → ℝ) (he : ∀ i < t, |e i| ≤ 2)
    (hsum : ∑ i ∈ range (t + 1), (3 : ℝ) ^ i * e i = 0) : |e t| < 1 := by
  have h := coin_lt 3 (by norm_num) t e he hsum
  norm_num at h
  exact h

/-! ## (2) Chebyshev facts -/

theorem cheb_one (k : ℕ) : (Polynomial.Chebyshev.T ℝ k).eval 1 = 1 :=
  Polynomial.Chebyshev.T_eval_one (R := ℝ) k

theorem cheb_abs_le_one (k : ℕ) {u : ℝ} (hu : |u| ≤ 1) :
    |(Polynomial.Chebyshev.T ℝ k).eval u| ≤ 1 :=
  Polynomial.Chebyshev.abs_eval_T_real_le_one k hu

theorem cheb_natDegree (k : ℕ) : (Polynomial.Chebyshev.T ℝ k).natDegree = k := by
  rw [Polynomial.Chebyshev.natDegree_T]; simp

theorem cheb_cos (k : ℕ) (hk : 1 ≤ k) (φ : ℝ) :
    (Polynomial.Chebyshev.T ℝ k).eval (cos (φ / k)) = cos φ := by
  rw [Polynomial.Chebyshev.T_real_cos]
  congr 1
  have : (k : ℝ) ≠ 0 := by exact_mod_cast (by omega : k ≠ 0)
  push_cast
  field_simp

theorem cheb_cos_pi_div_two (k : ℕ) (hk : 1 ≤ k) :
    (Polynomial.Chebyshev.T ℝ k).eval (cos (π / (2 * k))) = 0 := by
  have h := cheb_cos k hk (π / 2)
  rw [cos_pi_div_two] at h
  rw [← h]
  congr 2
  ring

/-- `cos(φ/k) < 1` for `0 < φ ≤ π`, `k ≥ 1`. -/
theorem cos_div_lt_one (k : ℕ) (hk : 1 ≤ k) {φ : ℝ} (h0 : 0 < φ) (hπ : φ ≤ π) :
    cos (φ / k) < 1 := by
  have hk' : (1 : ℝ) ≤ k := by exact_mod_cast hk
  have hpos : 0 < φ / k := div_pos h0 (by linarith)
  have hle : φ / k ≤ π := by
    rw [div_le_iff₀ (by linarith)]; nlinarith [pi_pos]
  have := cos_lt_cos_of_nonneg_of_le_pi (le_refl 0) hle hpos
  rwa [cos_zero] at this

/-! ## The stretched Chebyshev polynomial -/

/-- `T_k ∘ ℓ` with `ℓ(x) = −1 + 2(x − A)/L`, `L = N − A`. -/
noncomputable def stretch (k : ℕ) (A L : ℝ) : ℝ[X] :=
  (Polynomial.Chebyshev.T ℝ k).comp (C (2 / L) * X + C (-1 - 2 * A / L))

theorem stretch_natDegree (k : ℕ) (A L : ℝ) : (stretch k A L).natDegree ≤ k := by
  unfold stretch
  calc _ ≤ (Polynomial.Chebyshev.T ℝ k).natDegree * (C (2 / L) * X + C (-1 - 2 * A / L)).natDegree :=
        natDegree_comp_le
    _ ≤ k * 1 := by
        rw [cheb_natDegree]; exact Nat.mul_le_mul_left _ natDegree_linear_le
    _ = k := by ring

theorem stretch_eval (k : ℕ) (A L z : ℝ) (hL : 0 < L) :
    (stretch k A L).eval z = (Polynomial.Chebyshev.T ℝ k).eval (-1 + 2 * (z - A) / L) := by
  unfold stretch
  rw [eval_comp]
  congr 1
  simp only [eval_add, eval_mul, eval_C, eval_X]
  field_simp
  ring

theorem stretch_abs_le (k : ℕ) (A L z : ℝ) (hL : 0 < L) (h1 : A ≤ z) (h2 : z ≤ A + L) :
    |(stretch k A L).eval z| ≤ 1 := by
  rw [stretch_eval k A L z hL]
  apply cheb_abs_le_one
  rw [abs_le]
  have h3 : 0 ≤ 2 * (z - A) / L := div_nonneg (by linarith) hL.le
  have h4 : 2 * (z - A) / L ≤ 2 := by rw [div_le_iff₀ hL]; linarith
  constructor <;> linarith

/-! ## (3) Theorem C -/

/-- **Theorem C, general real base `q ≥ 2`** (abstract real form). Points `x_i, y_i ∈ [1, N]`
(`i ≤ t`), signs `ε_i = ±1`, and the signed measure `Σ_{i ≤ t} q^i ε_i (𝟙_{x_i} − 𝟙_{y_i})`
kills every real polynomial of degree `≤ k`. If `x_t = N` and `|x_t − y_t| = δ > 0`, then
`N > 1 + 2δ/(1 − cos(φ_q/k))` with `φ_q = arccos(1 − 2/(q − 1))`. -/
theorem thmC (q : ℝ) (hq : 2 ≤ q) (k t : ℕ) (hk : 1 ≤ k) (N δ : ℝ) (x y ε : ℕ → ℝ)
    (hε : ∀ i ≤ t, ε i = 1 ∨ ε i = -1)
    (hx : ∀ i ≤ t, 1 ≤ x i ∧ x i ≤ N) (hy : ∀ i ≤ t, 1 ≤ y i ∧ y i ≤ N)
    (hxt : x t = N) (hδ : 0 < δ) (hd : |x t - y t| = δ)
    (hann : ∀ P : ℝ[X], P.natDegree ≤ k →
      ∑ i ∈ range (t + 1), q ^ i * ε i * (P.eval (x i) - P.eval (y i)) = 0) :
    1 + 2 * δ / (1 - cos (arccos (1 - 2 / (q - 1)) / k)) < N := by
  set φ := arccos (1 - 2 / (q - 1)) with hφ
  set c := cos (φ / k) with hc
  have hq1 : (0 : ℝ) < q - 1 := by linarith
  have hlo : -1 ≤ 1 - 2 / (q - 1) := by
    have : 2 / (q - 1) ≤ 2 := by rw [div_le_iff₀ hq1]; linarith
    linarith
  have hhi : 1 - 2 / (q - 1) < 1 := by
    have : 0 < 2 / (q - 1) := div_pos (by norm_num) hq1
    linarith
  have hφ0 : 0 < φ := arccos_pos.mpr hhi
  have hφπ : φ ≤ π := arccos_le_pi _
  have hc1 : c < 1 := cos_div_lt_one k hk hφ0 hφπ
  have hs : 0 < 1 - c := by linarith
  -- y_t = N − δ
  have hyt : y t = N - δ := by
    have hyN := (hy t le_rfl).2
    rw [hxt, abs_of_nonneg (by linarith)] at hd
    linarith
  by_contra hcon
  push Not at hcon
  set L := 2 * δ / (1 - c) with hLdef
  have hL : 0 < L := div_pos (by linarith) hs
  set A := N - L with hA
  have hA1 : A ≤ 1 := by linarith
  set P := stretch k A L with hP
  have hAL : A + L = N := by rw [hA]; ring
  -- every point is in [A, N]
  have hbound : ∀ z, 1 ≤ z → z ≤ N → |P.eval z| ≤ 1 := fun z h1 h2 =>
    stretch_abs_le k A L z hL (by linarith) (by linarith)
  -- top level values
  have hPN : P.eval N = 1 := by
    rw [hP, stretch_eval k A L N hL]
    have : -1 + 2 * (N - A) / L = 1 := by
      rw [show N - A = L by rw [hA]; ring]; field_simp; ring
    rw [this, cheb_one]
  have hPy : P.eval (N - δ) = 1 - 2 / (q - 1) := by
    rw [hP, stretch_eval k A L (N - δ) hL]
    have : -1 + 2 * (N - δ - A) / L = c := by
      rw [show N - δ - A = L - δ by rw [hA]; ring, hLdef]
      field_simp
      ring
    rw [this, hc, cheb_cos k hk φ, hφ, cos_arccos hlo hhi.le]
  -- apply the coin lemma
  set e : ℕ → ℝ := fun i => ε i * (P.eval (x i) - P.eval (y i)) with he
  have hsum : ∑ i ∈ range (t + 1), q ^ i * e i = 0 := by
    rw [← hann P (stretch_natDegree k A L)]
    refine sum_congr rfl fun i _ => ?_
    simp only [he]; ring
  have hle : ∀ i < t, |e i| ≤ 2 := by
    intro i hi
    have hεi : |ε i| = 1 := by
      rcases hε i hi.le with h | h <;> simp [h]
    simp only [he]
    rw [abs_mul, hεi, one_mul]
    have h1 := hbound (x i) (hx i hi.le).1 (hx i hi.le).2
    have h2 := hbound (y i) (hy i hi.le).1 (hy i hi.le).2
    calc |P.eval (x i) - P.eval (y i)| ≤ |P.eval (x i)| + |P.eval (y i)| := abs_sub _ _
      _ ≤ 2 := by linarith
  have htop : |e t| = 2 / (q - 1) := by
    have hεt : |ε t| = 1 := by
      rcases hε t le_rfl with h | h <;> simp [h]
    simp only [he]
    rw [abs_mul, hεt, one_mul, hxt, hyt, hPN, hPy]
    rw [show (1 : ℝ) - (1 - 2 / (q - 1)) = 2 / (q - 1) by ring]
    exact abs_of_pos (div_pos (by norm_num) hq1)
  have := coin_lt q (by linarith) t e hle hsum
  rw [htop] at this
  exact lt_irrefl _ this

/-- **Theorem C, base 3**: `N > 1 + 2δ/(1 − cos(π/(2k)))`. -/
theorem thmC3 (k t : ℕ) (hk : 1 ≤ k) (N δ : ℝ) (x y ε : ℕ → ℝ)
    (hε : ∀ i ≤ t, ε i = 1 ∨ ε i = -1)
    (hx : ∀ i ≤ t, 1 ≤ x i ∧ x i ≤ N) (hy : ∀ i ≤ t, 1 ≤ y i ∧ y i ≤ N)
    (hxt : x t = N) (hδ : 0 < δ) (hd : |x t - y t| = δ)
    (hann : ∀ P : ℝ[X], P.natDegree ≤ k →
      ∑ i ∈ range (t + 1), (3 : ℝ) ^ i * ε i * (P.eval (x i) - P.eval (y i)) = 0) :
    1 + 2 * δ / (1 - cos (π / (2 * k))) < N := by
  have h := thmC 3 (by norm_num) k t hk N δ x y ε hε hx hy hxt hδ hd hann
  have h2 : arccos (1 - 2 / ((3 : ℝ) - 1)) / k = π / (2 * k) := by
    rw [show (1 : ℝ) - 2 / (3 - 1) = 0 by norm_num, arccos_zero]
    ring
  rwa [h2] at h

/-- **Theorem C, base 3, symmetric form**: the top level reaches the span, `max(x_t, y_t) = N`. -/
theorem thmC3_max (k t : ℕ) (hk : 1 ≤ k) (N δ : ℝ) (x y ε : ℕ → ℝ)
    (hε : ∀ i ≤ t, ε i = 1 ∨ ε i = -1)
    (hx : ∀ i ≤ t, 1 ≤ x i ∧ x i ≤ N) (hy : ∀ i ≤ t, 1 ≤ y i ∧ y i ≤ N)
    (hmax : max (x t) (y t) = N) (hδ : 0 < δ) (hd : |x t - y t| = δ)
    (hann : ∀ P : ℝ[X], P.natDegree ≤ k →
      ∑ i ∈ range (t + 1), (3 : ℝ) ^ i * ε i * (P.eval (x i) - P.eval (y i)) = 0) :
    1 + 2 * δ / (1 - cos (π / (2 * k))) < N := by
  rcases le_total (y t) (x t) with h | h
  · rw [max_eq_left h] at hmax
    exact thmC3 k t hk N δ x y ε hε hx hy hmax hδ hd hann
  · rw [max_eq_right h] at hmax
    refine thmC3 k t hk N δ y x (fun i => -ε i) ?_ hy hx hmax hδ (by rw [abs_sub_comm]; exact hd) ?_
    · intro i hi
      rcases hε i hi with h' | h' <;> simp [h']
    · intro P hP
      rw [← hann P hP]
      refine sum_congr rfl fun i _ => ?_
      ring

/-- **Theorem C, base 3, with the last gap `δ ≥ 2`**: `N > 1 + 4/(1 − cos(π/(2k)))`. -/
theorem thmC3_two (k t : ℕ) (hk : 1 ≤ k) (N δ : ℝ) (x y ε : ℕ → ℝ)
    (hε : ∀ i ≤ t, ε i = 1 ∨ ε i = -1)
    (hx : ∀ i ≤ t, 1 ≤ x i ∧ x i ≤ N) (hy : ∀ i ≤ t, 1 ≤ y i ∧ y i ≤ N)
    (hmax : max (x t) (y t) = N) (hδ : 2 ≤ δ) (hd : |x t - y t| = δ)
    (hann : ∀ P : ℝ[X], P.natDegree ≤ k →
      ∑ i ∈ range (t + 1), (3 : ℝ) ^ i * ε i * (P.eval (x i) - P.eval (y i)) = 0) :
    1 + 4 / (1 - cos (π / (2 * k))) < N := by
  have h := thmC3_max k t hk N δ x y ε hε hx hy hmax (by linarith) hd hann
  have hk' : (0 : ℝ) < 2 * k := by have : (1 : ℝ) ≤ k := by exact_mod_cast hk
                                   linarith
  have hc : cos (π / (2 * k)) < 1 := by
    have := cos_div_lt_one k hk (φ := π / 2) (by positivity) (by linarith [pi_pos])
    rwa [show π / 2 / (k : ℝ) = π / (2 * k) by field_simp] at this
  have hs : 0 < 1 - cos (π / (2 * k)) := by linarith
  have : 4 / (1 - cos (π / (2 * k))) ≤ 2 * δ / (1 - cos (π / (2 * k))) :=
    div_le_div_of_nonneg_right (by linarith) hs.le
  linarith

end TangentCheb
