import TangentCheb
import Mathlib.RingTheory.Polynomial.Pochhammer
import Mathlib.Data.Nat.Choose.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

/-!
# Tangent pairs: from the integer definition to Theorem C
(paper/tangent_pairs_course.md, Lecture II.1: Definition II.1.1, Lemma II.1.2, Reformulation II.1.3)

* `T q t x y j`      : the integer `T_j = Σ_{i ≤ t} q^i ((−1)^{x_i} C(x_i, j) − (−1)^{y_i} C(y_i, j))`.
* `IsTangentPair q k t x y` : Definition II.1.1 (base `q`, order `k`, `t + 1` levels): `1 ≤ x_0`, `1 ≤ y_0`,
  `x, y` strictly increasing on `[0, t]`, `x_0 ≠ y_0`, `x_t ≠ y_t`, `T_j = 0` for all `j ≤ k`.
* `top_coin_zero`    : real "top coin wins": `q ≥ 2`, `c_i ∈ {0} ∪ {|c| = 2}`, `Σ_{i ≤ t} q^i c_i = 0`
  ⇒ every `c_i = 0`. (The paper's inequality `2q^s > 2(q^s − 1)/(q − 1)` is `q^s (q − 2) > −1`; it holds
  for every real `q ≥ 2` and fails at `q = 1`, see `TangentPairAudit.parity_fails_q1`.)
* `parity_coupling`  : Lemma II.1.2, for integer `q ≥ 2`: `T_0 = 0 ⇒ x_i ≡ y_i (mod 2)` for all `i ≤ t`.
* `annihilate`       : Reformulation II.1.3 (the direction used by Theorem C), in full generality:
  `T_j = 0` (`j ≤ k`) and parity coupling ⇒ `Σ_{i ≤ t} q^i (−1)^{x_i} (P(x_i) − P(y_i)) = 0` for every
  real polynomial with `natDegree P ≤ k`. Proof: strong induction on the degree bound, subtracting
  `c · descPochhammer ℝ d` (monic, degree `d`, value `d! C(n, d)` at `n ∈ ℕ`).
* `span_bound`       : **Theorem C for base-3 tangent pairs**, order `k ≥ 1`:
  `max(x_t, y_t) > 1 + 4/(1 − cos(π/(2k)))`.
* `span_bound_all`   : the same, quantified over all tangent pairs (so `M_3(k)` exceeds the bound).
* `span_bound_q`     : general integer base `q ≥ 2`: `max(x_t, y_t) > 1 + 4/(1 − cos(arccos(1 − 2/(q−1))/k))`.
-/

namespace TangentPair

open Finset Polynomial Real

/-- The integer moment `T_j` of Definition II.1.1. -/
def T (q t : ℕ) (x y : ℕ → ℕ) (j : ℕ) : ℤ :=
  ∑ i ∈ range (t + 1), (q : ℤ) ^ i *
    ((-1) ^ (x i) * ((x i).choose j : ℤ) - (-1) ^ (y i) * ((y i).choose j : ℤ))

/-- **Definition II.1.1**: a base-`q` tangent pair of order `k` with `t + 1` levels. -/
structure IsTangentPair (q k t : ℕ) (x y : ℕ → ℕ) : Prop where
  x0_pos : 1 ≤ x 0
  y0_pos : 1 ≤ y 0
  x_mono : ∀ i < t, x i < x (i + 1)
  y_mono : ∀ i < t, y i < y (i + 1)
  ne0 : x 0 ≠ y 0
  net : x t ≠ y t
  tang : ∀ j ≤ k, T q t x y j = 0

/-! ## Monotone bounds -/

theorem mono_bounds (t : ℕ) (x : ℕ → ℕ) (h : ∀ i < t, x i < x (i + 1)) :
    ∀ i ≤ t, x 0 ≤ x i ∧ x i ≤ x t := by
  have up : ∀ i j, i ≤ j → j ≤ t → x i ≤ x j := by
    intro i j hij hjt
    induction j with
    | zero => rw [Nat.le_zero.mp hij]
    | succ j ih =>
      rcases Nat.lt_or_ge i (j + 1) with h' | h'
      · exact (ih (by omega) (by omega)).trans (h j (by omega)).le
      · rw [show i = j + 1 by omega]
  intro i hi
  exact ⟨up 0 i (Nat.zero_le _) hi, up i t hi le_rfl⟩

/-! ## (2) Parity coupling -/

/-- Top coin wins (real form). -/
theorem top_coin_zero (q : ℝ) (hq : 2 ≤ q) (c : ℕ → ℝ) (hc : ∀ i, c i = 0 ∨ |c i| = 2) :
    ∀ t, ∑ i ∈ range (t + 1), q ^ i * c i = 0 → ∀ i ≤ t, c i = 0 := by
  intro t
  induction t with
  | zero =>
    intro hs i hi
    rw [Nat.le_zero.mp hi]
    simpa using hs
  | succ t ih =>
    intro hs
    have hle : ∀ i < t + 1, |c i| ≤ 2 := by
      intro i _; rcases hc i with h | h <;> simp [h]
    have htop : c (t + 1) = 0 := by
      rcases hc (t + 1) with h | h
      · exact h
      · exfalso
        have h1 := TangentCheb.coin_le q (by linarith) (t + 1) c hle hs
        rw [h, le_div_iff₀ (by linarith)] at h1
        have hp : 0 < q ^ (t + 1) := pow_pos (by linarith) _
        nlinarith
    have hs' : ∑ i ∈ range (t + 1), q ^ i * c i = 0 := by
      rw [sum_range_succ, htop, mul_zero, add_zero] at hs; exact hs
    intro i hi
    rcases Nat.lt_or_ge i (t + 1) with h' | h'
    · exact ih hs' i (by omega)
    · rw [show i = t + 1 by omega]; exact htop

theorem neg_one_pow_real (n : ℕ) : (-1 : ℝ) ^ n = if n % 2 = 0 then 1 else -1 := by
  rw [neg_one_pow_eq_pow_mod_two]
  rcases Nat.mod_two_eq_zero_or_one n with h | h <;> simp [h]

/-- **Lemma II.1.2 (parity coupling)**, integer base `q ≥ 2`. -/
theorem parity_coupling (q t : ℕ) (hq : 2 ≤ q) (x y : ℕ → ℕ) (h0 : T q t x y 0 = 0) :
    ∀ i ≤ t, x i % 2 = y i % 2 := by
  set c : ℕ → ℝ := fun i => (-1 : ℝ) ^ (x i) - (-1) ^ (y i) with hcdef
  have hc : ∀ i, c i = 0 ∨ |c i| = 2 := by
    intro i
    simp only [hcdef, neg_one_pow_real]
    split_ifs <;> norm_num
  have hs : ∑ i ∈ range (t + 1), (q : ℝ) ^ i * c i = 0 := by
    have h0' : ((T q t x y 0 : ℤ) : ℝ) = 0 := by rw [h0]; simp
    unfold T at h0'
    push_cast at h0'
    simpa [hcdef] using h0'
  have hz := top_coin_zero (q : ℝ) (by exact_mod_cast hq) c hc t hs
  intro i hi
  have := hz i hi
  simp only [hcdef, neg_one_pow_real] at this
  split_ifs at this <;> norm_num at this <;> omega

/-! ## (3) Annihilation of polynomials of degree `≤ k` -/

/-- The signed functional `L(P) = Σ_{i ≤ t} q^i (−1)^{x_i} (P(x_i) − P(y_i))`. -/
noncomputable def L (q t : ℕ) (x y : ℕ → ℕ) (P : ℝ[X]) : ℝ :=
  ∑ i ∈ range (t + 1), (q : ℝ) ^ i * (-1 : ℝ) ^ (x i) * (P.eval (x i : ℝ) - P.eval (y i : ℝ))

theorem L_add_smul (q t : ℕ) (x y : ℕ → ℕ) (Q D : ℝ[X]) (a : ℝ) :
    L q t x y (Q + C a * D) = L q t x y Q + a * L q t x y D := by
  unfold L
  rw [mul_sum, ← sum_add_distrib]
  refine sum_congr rfl fun i _ => ?_
  simp only [eval_add, eval_mul, eval_C]
  ring

/-- `L(descPochhammer ℝ j) = j! · T_j` under parity coupling. -/
theorem L_descPochhammer (q t : ℕ) (x y : ℕ → ℕ) (hpar : ∀ i ≤ t, x i % 2 = y i % 2) (j : ℕ) :
    L q t x y (descPochhammer ℝ j) = (j.factorial : ℝ) * ((T q t x y j : ℤ) : ℝ) := by
  unfold L T
  push_cast
  rw [mul_sum]
  refine sum_congr rfl fun i hi => ?_
  have hpi := hpar i (Nat.lt_succ_iff.mp (mem_range.mp hi))
  have hy : (-1 : ℝ) ^ (y i) = (-1) ^ (x i) := by
    rw [neg_one_pow_eq_pow_mod_two (n := y i), neg_one_pow_eq_pow_mod_two (n := x i), hpi]
  rw [descPochhammer_eval_eq_descFactorial, descPochhammer_eval_eq_descFactorial,
    Nat.descFactorial_eq_factorial_mul_choose, Nat.descFactorial_eq_factorial_mul_choose, hy]
  push_cast
  ring

/-- **Reformulation II.1.3** (direction used by Theorem C), all degrees. -/
theorem annihilate (q k t : ℕ) (x y : ℕ → ℕ) (hT : ∀ j ≤ k, T q t x y j = 0)
    (hpar : ∀ i ≤ t, x i % 2 = y i % 2) :
    ∀ P : ℝ[X], P.natDegree ≤ k →
      ∑ i ∈ range (t + 1), (q : ℝ) ^ i * (-1 : ℝ) ^ (x i) * (P.eval (x i : ℝ) - P.eval (y i : ℝ)) = 0 := by
  have hD : ∀ j ≤ k, L q t x y (descPochhammer ℝ j) = 0 := by
    intro j hj
    rw [L_descPochhammer q t x y hpar j, hT j hj]; simp
  have key : ∀ d ≤ k, ∀ P : ℝ[X], P.natDegree ≤ d → L q t x y P = 0 := by
    intro d
    induction d with
    | zero =>
      intro _ P hP
      rw [eq_C_of_natDegree_le_zero hP]
      have h := L_add_smul q t x y 0 (descPochhammer ℝ 0) (P.coeff 0)
      rw [zero_add, descPochhammer_zero] at h
      have h1 := hD 0 (Nat.zero_le _)
      rw [descPochhammer_zero] at h1
      rw [show C (P.coeff 0) = C (P.coeff 0) * (1 : ℝ[X]) by ring, h, h1]
      simp [L]
    | succ d ih =>
      intro hdk P hP
      set a := P.coeff (d + 1)
      set D := descPochhammer ℝ (d + 1)
      set Q := P - C a * D with hQ
      have hDm : D.Monic := monic_descPochhammer ℝ (d + 1)
      have hDd : D.natDegree = d + 1 := descPochhammer_natDegree ℝ (d + 1)
      have hQd : Q.natDegree ≤ d := by
        rw [natDegree_le_iff_coeff_eq_zero]
        intro N hN
        rw [hQ, coeff_sub, coeff_C_mul]
        rcases Nat.lt_or_ge (d + 1) N with h' | h'
        · rw [coeff_eq_zero_of_natDegree_lt (by omega), coeff_eq_zero_of_natDegree_lt (by omega)]
          ring
        · rw [show N = d + 1 by omega]
          have : D.coeff (d + 1) = 1 := by
            have := hDm.coeff_natDegree; rwa [hDd] at this
          rw [this]; ring
      have hP' : P = Q + C a * D := by rw [hQ]; ring
      rw [hP', L_add_smul, ih (by omega) Q hQd, hD (d + 1) hdk]
      ring
  intro P hP
  exact key k le_rfl P hP

/-! ## (4) Theorem C for tangent pairs -/

/-- Parity coupling and `x_t ≠ y_t` give `|x_t − y_t| ≥ 2`. -/
theorem gap_two (a b : ℕ) (hp : a % 2 = b % 2) (hne : a ≠ b) : (2 : ℝ) ≤ |(a : ℝ) - b| := by
  rcases Nat.lt_or_ge a b with h | h
  · have : a + 2 ≤ b := by omega
    have h' : (a : ℝ) + 2 ≤ b := by exact_mod_cast this
    rw [abs_of_neg (by linarith)]; linarith
  · have : b + 2 ≤ a := by omega
    have h' : (b : ℝ) + 2 ≤ a := by exact_mod_cast this
    rw [abs_of_nonneg (by linarith)]; linarith

/-- Shared data for Theorem C: bounds `1 ≤ x_i, y_i ≤ N`. -/
theorem in_box (q k t : ℕ) (x y : ℕ → ℕ) (h : IsTangentPair q k t x y) :
    (∀ i ≤ t, (1 : ℝ) ≤ x i ∧ (x i : ℝ) ≤ ((max (x t) (y t) : ℕ) : ℝ)) ∧
    (∀ i ≤ t, (1 : ℝ) ≤ y i ∧ (y i : ℝ) ≤ ((max (x t) (y t) : ℕ) : ℝ)) := by
  have bx := mono_bounds t x h.x_mono
  have by' := mono_bounds t y h.y_mono
  constructor
  · intro i hi
    have h1 := (bx i hi).1; have h2 := (bx i hi).2
    constructor
    · exact_mod_cast le_trans h.x0_pos h1
    · exact_mod_cast le_trans h2 (le_max_left _ _)
  · intro i hi
    have h1 := (by' i hi).1; have h2 := (by' i hi).2
    constructor
    · exact_mod_cast le_trans h.y0_pos h1
    · exact_mod_cast le_trans h2 (le_max_right _ _)

/-- **Theorem C for base-3 tangent pairs** (Theorem II.3.1 as stated in the lecture, with Lemma II.1.2):
every base-3 tangent pair of order `k ≥ 1` has span `N = max(x_t, y_t) > 1 + 4/(1 − cos(π/(2k)))`. -/
theorem span_bound (k t : ℕ) (hk : 1 ≤ k) (x y : ℕ → ℕ) (h : IsTangentPair 3 k t x y) :
    1 + 4 / (1 - cos (π / (2 * k))) < ((max (x t) (y t) : ℕ) : ℝ) := by
  have hpar := parity_coupling 3 t (by norm_num) x y (h.tang 0 (Nat.zero_le _))
  have hann := annihilate 3 k t x y h.tang hpar
  obtain ⟨hx, hy⟩ := in_box 3 k t x y h
  refine TangentCheb.thmC3_two k t hk _ |(x t : ℝ) - y t| (fun i => (x i : ℝ)) (fun i => (y i : ℝ))
    (fun i => (-1 : ℝ) ^ (x i)) ?_ hx hy ?_ (gap_two _ _ (hpar t le_rfl) h.net) rfl ?_
  · intro i _
    rw [neg_one_pow_real]; split_ifs <;> simp
  · simp only [Nat.cast_max]
  · intro P hP
    have := hann P hP
    simpa using this

/-- `M_3`-free form: the bound holds for every base-3 tangent pair of order `k`, of any length. -/
theorem span_bound_all (k : ℕ) (hk : 1 ≤ k) :
    ∀ (t : ℕ) (x y : ℕ → ℕ), IsTangentPair 3 k t x y →
      1 + 4 / (1 - cos (π / (2 * k))) < ((max (x t) (y t) : ℕ) : ℝ) :=
  fun t x y h => span_bound k t hk x y h

/-- **Theorem C for integer base `q ≥ 2`**: `N > 1 + 4/(1 − cos(arccos(1 − 2/(q − 1))/k))`. -/
theorem span_bound_q (q k t : ℕ) (hq : 2 ≤ q) (hk : 1 ≤ k) (x y : ℕ → ℕ)
    (h : IsTangentPair q k t x y) :
    1 + 4 / (1 - cos (arccos (1 - 2 / ((q : ℝ) - 1)) / k)) < ((max (x t) (y t) : ℕ) : ℝ) := by
  have hpar := parity_coupling q t (by omega) x y (h.tang 0 (Nat.zero_le _))
  have hann := annihilate q k t x y h.tang hpar
  obtain ⟨hx, hy⟩ := in_box q k t x y h
  have hq2 : (2 : ℝ) ≤ q := by exact_mod_cast (by omega : 2 ≤ q)
  have hq1 : (0 : ℝ) < q - 1 := by linarith
  -- the Chebyshev denominator is positive
  have hhi : 1 - 2 / ((q : ℝ) - 1) < 1 := by
    have : 0 < 2 / ((q : ℝ) - 1) := div_pos (by norm_num) hq1
    linarith
  have hs : 0 < 1 - cos (arccos (1 - 2 / ((q : ℝ) - 1)) / k) := by
    have := TangentCheb.cos_div_lt_one k hk (arccos_pos.mpr hhi) (arccos_le_pi _); linarith
  have hδ := gap_two _ _ (hpar t le_rfl) h.net
  have hε : ∀ i ≤ t, (-1 : ℝ) ^ (x i) = 1 ∨ (-1 : ℝ) ^ (x i) = -1 := by
    intro i _; rw [neg_one_pow_real]; split_ifs <;> simp
  have main : 1 + 2 * |(x t : ℝ) - y t| / (1 - cos (arccos (1 - 2 / ((q : ℝ) - 1)) / k))
      < ((max (x t) (y t) : ℕ) : ℝ) := by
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
  have : 4 / (1 - cos (arccos (1 - 2 / ((q : ℝ) - 1)) / k))
      ≤ 2 * |(x t : ℝ) - y t| / (1 - cos (arccos (1 - 2 / ((q : ℝ) - 1)) / k)) :=
    div_le_div_of_nonneg_right (by linarith) hs.le
  linarith

end TangentPair
