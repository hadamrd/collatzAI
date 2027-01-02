import TangentPair
import Mathlib.Data.Nat.Choose.Lucas
import Mathlib.Data.Nat.Log

/-!
# Lucas at the bottom: Theorem F and `M_q(1) = 2q + 2`
(paper/tangent_pairs_course.md, Lecture II.4: Theorem II.4.1 = Theorem F, Proposition II.4.2)

Notation: `δ_0 = x_0 − y_0` (as an integer), `d_i(j) = (−1)^{x_i} C(x_i, j) − (−1)^{y_i} C(y_i, j)`.

* `level0_dvd`       : bottom domination, any base `q`: if `T_j = 0` and `m ∣ d_i(j)` for every level
  `1 ≤ i ≤ t`, then `q·m ∣ d_0(j)`. (`m = 1` is the bare statement: every level `i ≥ 1` carries a `q`.)
* `level0_signed`    : (1) for a tangent pair of order `k` and `j ≤ k`:
  `(−1)^{x_0} C(x_0, j) ≡ (−1)^{y_0} C(y_0, j) [ZMOD q]` (no hypothesis on `q`).
* `level0_choose`    : (1) with parity coupling (`q ≥ 2`): `C(x_0, j) ≡ C(y_0, j) [ZMOD q]`.
* `choose_pow_modEq_digit` : Lucas, one digit: for `p` prime, `C(n, p^i) ≡ (n / p^i) % p [ZMOD p]`
  (from Mathlib's `Choose.choose_modEq_choose_mul_prod_range_choose`).
* `digit_eq`         : (2) for `p` prime and `p^i ≤ k`, the `i`-th base-`p` digits of `x_0`, `y_0` agree.
* `mod_pow_eq_of_digits` : equal digits `0..s−1` ⇒ equal residues mod `p^s`.
* `pow_dvd_delta0`   : `p^s ∣ δ_0` whenever `p^i ≤ k` for all `i < s`.
* `thmF`             : **Theorem F (Theorem II.4.1)**, with `s = Nat.clog p (k+1)` (the least `s` with
  `k + 1 ≤ p^s`, i.e. `⌈log_p(k+1)⌉`): `2 ∣ δ_0`, `p^s ∣ δ_0`, `lcm(2, p^s) ∣ |δ_0|`, and `lcm(2, p^s) ≤ |δ_0|`.
* `thmF_odd`         : for odd prime `p`: `2·p^s ∣ δ_0`.
* `order1_gap`       : order `k ≥ 1`, any base `q ≥ 2`: `2q ∣ δ_0`.
* `thmF_sharp`       : `k ≥ 1`, `p` prime: `lcm(2p, p^s) ∣ |δ_0|` (improves `thmF` only at `p = 2`, `k = 1`).
* `span_order1`      : **Proposition II.4.2, lower bound**: every base-`q` tangent pair of order 1
  (`q ≥ 2`) has `max(x_t, y_t) ≥ 2q + 2`.
* `witness_order1`   : the pair `(1, 2q) | (2q+1, 2q+2)` (words `(1, 2q−1) | (2q+1, 1)`) is a base-`q`
  tangent pair of order 1 for every `q ≥ 1`, with span `2q + 2`; `witness_T2` : its `T_2 = −2q²`.
* `Mq1`              : `M_q(1) = 2q + 2` for every `q ≥ 2` (lower bound + attained).
-/

namespace TangentLucas

open Finset TangentPair

/-- The level-`i` integer term `d_i(j)` of `T_j`. -/
def d (x y : ℕ → ℕ) (j i : ℕ) : ℤ :=
  (-1) ^ (x i) * ((x i).choose j : ℤ) - (-1) ^ (y i) * ((y i).choose j : ℤ)

theorem T_eq (q t : ℕ) (x y : ℕ → ℕ) (j : ℕ) :
    T q t x y j = ∑ i ∈ range (t + 1), (q : ℤ) ^ i * d x y j i := rfl

/-- Bottom domination (any base `q`): `T_j = 0` and `m ∣ d_i(j)` on levels `1..t` give `q·m ∣ d_0(j)`. -/
theorem level0_dvd (q t : ℕ) (x y : ℕ → ℕ) (j : ℕ) (m : ℤ) (hT : T q t x y j = 0)
    (hm : ∀ i, 1 ≤ i → i ≤ t → m ∣ d x y j i) : (q : ℤ) * m ∣ d x y j 0 := by
  rw [T_eq, sum_range_succ'] at hT
  simp only [pow_zero, one_mul] at hT
  have hS : (q : ℤ) * m ∣ ∑ i ∈ range t, (q : ℤ) ^ (i + 1) * d x y j (i + 1) := by
    refine dvd_sum fun i hi => ?_
    have := hm (i + 1) (by omega) (by have := mem_range.mp hi; omega)
    rw [pow_succ]
    exact mul_dvd_mul (dvd_mul_left _ _) this
  have : d x y j 0 = -∑ i ∈ range t, (q : ℤ) ^ (i + 1) * d x y j (i + 1) := by linarith
  rw [this]
  exact (dvd_neg).mpr hS

/-- **(1), signed form.** For a tangent pair of order `k` and `j ≤ k`:
`(−1)^{x_0} C(x_0, j) ≡ (−1)^{y_0} C(y_0, j) (mod q)`. -/
theorem level0_signed (q k t : ℕ) (x y : ℕ → ℕ) (h : IsTangentPair q k t x y) (j : ℕ) (hj : j ≤ k) :
    (-1) ^ (x 0) * ((x 0).choose j : ℤ) ≡ (-1) ^ (y 0) * ((y 0).choose j : ℤ) [ZMOD q] := by
  have := level0_dvd q t x y j 1 (h.tang j hj) (fun i _ _ => one_dvd _)
  rw [mul_one] at this
  exact (Int.modEq_iff_dvd.mpr this).symm

/-- **(1), unsigned form** (parity coupling, `q ≥ 2`): `C(x_0, j) ≡ C(y_0, j) (mod q)` for `j ≤ k`. -/
theorem level0_choose (q k t : ℕ) (hq : 2 ≤ q) (x y : ℕ → ℕ) (h : IsTangentPair q k t x y)
    (j : ℕ) (hj : j ≤ k) : ((x 0).choose j : ℤ) ≡ ((y 0).choose j : ℤ) [ZMOD q] := by
  have hpar := parity_coupling q t hq x y (h.tang 0 (Nat.zero_le _)) 0 (Nat.zero_le _)
  have h1 := level0_signed q k t x y h j hj
  rw [neg_one_pow_eq_pow_mod_two (n := y 0), ← hpar, ← neg_one_pow_eq_pow_mod_two] at h1
  rcases neg_one_pow_eq_or ℤ (x 0) with he | he
  · rw [he, one_mul, one_mul] at h1; exact h1
  · rw [he, neg_one_mul, neg_one_mul] at h1; simpa using h1.neg

/-- Lucas, one digit: `C(n, p^i) ≡ ⌊n / p^i⌋ mod p` (hence `≡` the `i`-th base-`p` digit of `n`). -/
theorem choose_pow_modEq_digit (p : ℕ) [hp : Fact p.Prime] (n i : ℕ) :
    (n.choose (p ^ i) : ℤ) ≡ ((n / p ^ i % p : ℕ) : ℤ) [ZMOD p] := by
  have hp0 : 0 < p := hp.out.pos
  have hL := Choose.choose_modEq_choose_mul_prod_range_choose (n := n) (k := p ^ i) (p := p) i
  have hprod : ∏ j ∈ range i, (n / p ^ j % p).choose (p ^ i / p ^ j % p) = 1 := by
    refine prod_eq_one fun j hj => ?_
    have hji : j < i := mem_range.mp hj
    rw [Nat.pow_div hji.le hp0]
    have : p ^ (i - j) % p = 0 :=
      Nat.mod_eq_zero_of_dvd (dvd_pow_self p (by omega))
    rw [this, Nat.choose_zero_right]
  rw [hprod, Nat.div_self (pow_pos hp0 i), Nat.choose_one_right, Nat.cast_one, mul_one] at hL
  refine hL.trans ?_
  rw [Int.natCast_modEq_iff]
  exact (Nat.mod_modEq _ _).symm

/-- **(2) digits.** For `p` prime and `p^i ≤ k`, the `i`-th base-`p` digits of `x_0` and `y_0` agree. -/
theorem digit_eq (p k t : ℕ) [hp : Fact p.Prime] (x y : ℕ → ℕ) (h : IsTangentPair p k t x y)
    (i : ℕ) (hi : p ^ i ≤ k) : x 0 / p ^ i % p = y 0 / p ^ i % p := by
  have h1 := level0_choose p k t hp.out.two_le x y h (p ^ i) hi
  have h2 := ((choose_pow_modEq_digit p (x 0) i).symm.trans h1).trans (choose_pow_modEq_digit p (y 0) i)
  rw [Int.natCast_modEq_iff] at h2
  simpa only [Nat.ModEq, Nat.mod_mod] using h2

/-- Equal base-`p` digits `0..s−1` ⇒ equal residues mod `p^s`. -/
theorem mod_pow_eq_of_digits (p a b : ℕ) :
    ∀ s, (∀ i < s, a / p ^ i % p = b / p ^ i % p) → a % p ^ s = b % p ^ s := by
  intro s
  induction s with
  | zero => intro _; rw [pow_zero, Nat.mod_one, Nat.mod_one]
  | succ s ih =>
    intro hd
    rw [Nat.mod_pow_succ, Nat.mod_pow_succ, ih (fun i hi => hd i (by omega)), hd s (by omega)]

/-- `p^s ∣ δ_0` whenever every `i < s` has `p^i ≤ k`. -/
theorem pow_dvd_delta0 (p k t : ℕ) [Fact p.Prime] (x y : ℕ → ℕ) (h : IsTangentPair p k t x y)
    (s : ℕ) (hs : ∀ i < s, p ^ i ≤ k) : ((p : ℤ) ^ s) ∣ (x 0 : ℤ) - y 0 := by
  have hm := mod_pow_eq_of_digits p (x 0) (y 0) s (fun i hi => digit_eq p k t x y h i (hs i hi))
  have : y 0 ≡ x 0 [MOD p ^ s] := hm.symm
  have := (Nat.modEq_iff_dvd.mp this)
  exact_mod_cast this

/-- Parity half of Theorem F: `2 ∣ δ_0` (any base `q ≥ 2`). -/
theorem two_dvd_delta0 (q k t : ℕ) (hq : 2 ≤ q) (x y : ℕ → ℕ) (h : IsTangentPair q k t x y) :
    (2 : ℤ) ∣ (x 0 : ℤ) - y 0 := by
  have := parity_coupling q t hq x y (h.tang 0 (Nat.zero_le _)) 0 (Nat.zero_le _)
  omega

/-- **Theorem F (Theorem II.4.1).** For `p` prime and a base-`p` tangent pair of order `k`, with
`s = Nat.clog p (k+1)` (least `s` with `k + 1 ≤ p^s`): `2 ∣ δ_0`, `p^s ∣ δ_0`, `lcm(2, p^s) ∣ |δ_0|`,
and (since `δ_0 ≠ 0`) `lcm(2, p^s) ≤ |δ_0|`. -/
theorem thmF (p k t : ℕ) [hp : Fact p.Prime] (x y : ℕ → ℕ) (h : IsTangentPair p k t x y) :
    (2 : ℤ) ∣ (x 0 : ℤ) - y 0 ∧ ((p : ℤ) ^ Nat.clog p (k + 1)) ∣ (x 0 : ℤ) - y 0 ∧
      Nat.lcm 2 (p ^ Nat.clog p (k + 1)) ∣ ((x 0 : ℤ) - y 0).natAbs ∧
      Nat.lcm 2 (p ^ Nat.clog p (k + 1)) ≤ ((x 0 : ℤ) - y 0).natAbs := by
  have h2 := two_dvd_delta0 p k t hp.out.two_le x y h
  have hps := pow_dvd_delta0 p k t x y h (Nat.clog p (k + 1)) (fun i hi => by
    have := Nat.pow_lt_of_lt_clog hi; omega)
  have hl : Nat.lcm 2 (p ^ Nat.clog p (k + 1)) ∣ ((x 0 : ℤ) - y 0).natAbs := by
    refine Nat.lcm_dvd ?_ ?_
    · exact Int.natCast_dvd.mp (by exact_mod_cast h2)
    · exact Int.natCast_dvd.mp (by exact_mod_cast hps)
  refine ⟨h2, hps, hl, Nat.le_of_dvd ?_ hl⟩
  have := h.ne0
  omega

/-- Theorem F for odd primes: `2·p^s ∣ δ_0`, `s = Nat.clog p (k+1)`. -/
theorem thmF_odd (p k t : ℕ) [hp : Fact p.Prime] (hodd : p ≠ 2) (x y : ℕ → ℕ)
    (h : IsTangentPair p k t x y) : (2 : ℤ) * (p : ℤ) ^ Nat.clog p (k + 1) ∣ (x 0 : ℤ) - y 0 := by
  obtain ⟨h2, hps, -, -⟩ := thmF p k t x y h
  have hco : Nat.Coprime 2 (p ^ Nat.clog p (k + 1)) := by
    apply Nat.Coprime.pow_right
    exact Nat.coprime_two_left.mpr (hp.out.odd_of_ne_two hodd)
  have := hco.mul_dvd_of_dvd_of_dvd (Int.natCast_dvd.mp (by exact_mod_cast h2))
    (Int.natCast_dvd.mp (by exact_mod_cast hps))
  have := Int.natCast_dvd.mpr this
  exact_mod_cast this

/-! ## Order 1: `M_q(1) = 2q + 2` -/

/-- Order 1, any base `q ≥ 2`: `2q ∣ δ_0`. -/
theorem order1_gap (q k t : ℕ) (hq : 2 ≤ q) (hk : 1 ≤ k) (x y : ℕ → ℕ) (h : IsTangentPair q k t x y) :
    (2 * q : ℤ) ∣ (x 0 : ℤ) - y 0 := by
  have hpar := parity_coupling q t hq x y (h.tang 0 (Nat.zero_le _))
  have hd : ∀ i ≤ t, d x y 1 i = (-1) ^ (x i) * ((x i : ℤ) - y i) := by
    intro i hi
    unfold d
    rw [neg_one_pow_eq_pow_mod_two (n := y i), ← hpar i hi, ← neg_one_pow_eq_pow_mod_two]
    simp only [Nat.choose_one_right]
    ring
  have hlev := level0_dvd q t x y 1 2 (h.tang 1 hk) (fun i _ hi => by
    rw [hd i hi]
    have := hpar i hi
    exact Dvd.dvd.mul_left (by omega) _)
  rw [hd 0 (Nat.zero_le _)] at hlev
  rcases neg_one_pow_eq_or ℤ (x 0) with he | he
  · rw [he, one_mul] at hlev; rw [mul_comm]; exact hlev
  · rw [he, neg_one_mul, dvd_neg] at hlev; rw [mul_comm]; exact hlev

/-- **Theorem F, sharpened at `p = 2`**: for `k ≥ 1`, `lcm(2p, p^s) ∣ |δ_0|` and `lcm(2p, p^s) ≤ |δ_0|`,
`s = Nat.clog p (k+1)`. For odd `p` this is `lcm(2, p^s) = 2p^s` again; for `p = 2`, `k = 1` it gives `4`
where `thmF` gives `2` (e510: the bound `4` is attained). -/
theorem thmF_sharp (p k t : ℕ) [hp : Fact p.Prime] (hk : 1 ≤ k) (x y : ℕ → ℕ)
    (h : IsTangentPair p k t x y) :
    Nat.lcm (2 * p) (p ^ Nat.clog p (k + 1)) ∣ ((x 0 : ℤ) - y 0).natAbs ∧
      Nat.lcm (2 * p) (p ^ Nat.clog p (k + 1)) ≤ ((x 0 : ℤ) - y 0).natAbs := by
  obtain ⟨-, hps, -, -⟩ := thmF p k t x y h
  have hg := order1_gap p k t hp.out.two_le hk x y h
  have hl : Nat.lcm (2 * p) (p ^ Nat.clog p (k + 1)) ∣ ((x 0 : ℤ) - y 0).natAbs := by
    refine Nat.lcm_dvd ?_ ?_
    · exact Int.natCast_dvd.mp (by exact_mod_cast hg)
    · exact Int.natCast_dvd.mp (by exact_mod_cast hps)
  refine ⟨hl, Nat.le_of_dvd ?_ hl⟩
  have := h.ne0
  omega

/-- **Proposition II.4.2, lower bound.** Every base-`q` tangent pair of order `k ≥ 1` (`q ≥ 2`) has
span `max(x_t, y_t) ≥ 2q + 2`; in particular `M_q(1) ≥ 2q + 2`. -/
theorem span_order1 (q k t : ℕ) (hq : 2 ≤ q) (hk : 1 ≤ k) (x y : ℕ → ℕ)
    (h : IsTangentPair q k t x y) : 2 * q + 2 ≤ max (x t) (y t) := by
  have hg := order1_gap q k t hq hk x y h
  have hne := h.ne0
  have hx0 := h.x0_pos
  have hy0 := h.y0_pos
  -- `t ≥ 1`: with one level, `T_1 = 0` forces `x_0 = y_0`
  have ht : 1 ≤ t := by
    rcases Nat.eq_zero_or_pos t with h0 | h0
    · exfalso
      have hT1 := h.tang 1 hk
      have hpar := parity_coupling q t hq x y (h.tang 0 (Nat.zero_le _)) 0 (Nat.zero_le _)
      subst h0
      unfold T at hT1
      simp only [zero_add, range_one, sum_singleton, pow_zero, one_mul, Nat.choose_one_right] at hT1
      rw [neg_one_pow_eq_pow_mod_two (n := y 0), ← hpar, ← neg_one_pow_eq_pow_mod_two] at hT1
      rcases neg_one_pow_eq_or ℤ (x 0) with he | he
      · rw [he] at hT1; omega
      · rw [he] at hT1; omega
    · exact h0
  obtain ⟨c, hc⟩ := hg
  have hc0 : c ≠ 0 := by rintro rfl; apply hne; omega
  have bx := (mono_bounds t x h.x_mono 1 ht).2
  have by' := (mono_bounds t y h.y_mono 1 ht).2
  have hx1 : x 0 < x 1 := h.x_mono 0 (by omega)
  have hy1 : y 0 < y 1 := h.y_mono 0 (by omega)
  have hqz : (2 : ℤ) ≤ q := by exact_mod_cast hq
  -- `|δ_0| ≥ 2q`, so the larger first partial sum is ≥ 2q + 1, its successor ≥ 2q + 2
  rcases lt_or_gt_of_ne hc0 with hneg | hpos
  · have : (2 * q : ℤ) * c ≤ -(2 * q) := by nlinarith
    have : (2 * q + 1 : ℤ) ≤ y 0 := by
      have : (1 : ℤ) ≤ x 0 := by exact_mod_cast hx0
      linarith
    have : 2 * q + 1 ≤ y 0 := by exact_mod_cast this
    have := le_max_right (x t) (y t)
    omega
  · have : (2 * q : ℤ) ≤ (2 * q : ℤ) * c := by nlinarith
    have : (2 * q + 1 : ℤ) ≤ x 0 := by
      have : (1 : ℤ) ≤ y 0 := by exact_mod_cast hy0
      linarith
    have : 2 * q + 1 ≤ x 0 := by exact_mod_cast this
    have := le_max_left (x t) (y t)
    omega

/-- The witness partial sums `(1, 2q) | (2q+1, 2q+2)`, i.e. words `(1, 2q−1) | (2q+1, 1)`. -/
def wx (q : ℕ) : ℕ → ℕ := fun i => if i = 0 then 1 else 2 * q
def wy (q : ℕ) : ℕ → ℕ := fun i => if i = 0 then 2 * q + 1 else 2 * q + 2

theorem witness_T (q j : ℕ) :
    T q 1 (wx q) (wy q) j =
      (-1 * (Nat.choose 1 j : ℤ) + (Nat.choose (2 * q + 1) j : ℤ)) +
        (q : ℤ) * ((Nat.choose (2 * q) j : ℤ) - (Nat.choose (2 * q + 2) j : ℤ)) := by
  have e1 : ((-1 : ℤ)) ^ (2 * q) = 1 := by rw [pow_mul]; norm_num
  have e2 : ((-1 : ℤ)) ^ (2 * q + 1) = -1 := by rw [pow_succ, e1]; norm_num
  have e3 : ((-1 : ℤ)) ^ (2 * q + 2) = 1 := by rw [pow_succ, pow_succ, e1]; norm_num
  simp only [T, wx, wy, sum_range_succ, range_zero, sum_empty, zero_add, pow_zero, one_mul, pow_one,
    ↓reduceIte, one_ne_zero, e1, e2, e3]
  ring

theorem witness_order1 (q : ℕ) (hq : 1 ≤ q) : IsTangentPair q 1 1 (wx q) (wy q) := by
  refine ⟨by simp [wx], by simp [wy], ?_, ?_, ?_, ?_, ?_⟩
  · intro i hi
    have : i = 0 := by omega
    subst this; simp [wx]; omega
  · intro i hi
    have : i = 0 := by omega
    subst this; simp [wy]
  · simp [wx, wy]; omega
  · simp [wx, wy]
  · intro j hj
    rw [witness_T]
    interval_cases j
    · simp
    · simp only [Nat.choose_one_right]; push_cast; ring

theorem witness_span (q : ℕ) : max (wx q 1) (wy q 1) = 2 * q + 2 := by
  simp [wx, wy]

/-- The witness has order exactly 1: `T_2 = −2q²`. -/
theorem witness_T2 (q : ℕ) : T q 1 (wx q) (wy q) 2 = -2 * (q : ℤ) ^ 2 := by
  rw [witness_T]
  have h1 : ((2 * q + 1).choose 2 : ℤ) = q * (2 * q + 1) := by
    have := Nat.choose_two_right (2 * q + 1)
    rw [this]
    have : (2 * q + 1) * (2 * q + 1 - 1) / 2 = q * (2 * q + 1) := by
      rw [show 2 * q + 1 - 1 = 2 * q by omega, show (2 * q + 1) * (2 * q) = (q * (2 * q + 1)) * 2 by ring,
        Nat.mul_div_cancel _ (by norm_num)]
    rw [this]; push_cast; ring
  have h2 : ((2 * q).choose 2 : ℤ) = q * (2 * q - 1) := by
    rcases Nat.eq_zero_or_pos q with h0 | h0
    · subst h0; simp
    have := Nat.choose_two_right (2 * q)
    rw [this]
    have : 2 * q * (2 * q - 1) / 2 = q * (2 * q - 1) := by
      rw [show 2 * q * (2 * q - 1) = (q * (2 * q - 1)) * 2 by ring, Nat.mul_div_cancel _ (by norm_num)]
    rw [this]; push_cast [Nat.cast_sub (by omega : 1 ≤ 2 * q)]; ring
  have h3 : ((2 * q + 2).choose 2 : ℤ) = (q + 1) * (2 * q + 1) := by
    have := Nat.choose_two_right (2 * q + 2)
    rw [this]
    have : (2 * q + 2) * (2 * q + 2 - 1) / 2 = (q + 1) * (2 * q + 1) := by
      rw [show 2 * q + 2 - 1 = 2 * q + 1 by omega,
        show (2 * q + 2) * (2 * q + 1) = ((q + 1) * (2 * q + 1)) * 2 by ring,
        Nat.mul_div_cancel _ (by norm_num)]
    rw [this]; push_cast; ring
  rw [h1, h2, h3]
  simp
  ring

/-- **Proposition II.4.2.** `M_q(1) = 2q + 2` for every `q ≥ 2`: every order-1 tangent pair has span
`≥ 2q + 2`, and the witness attains it. -/
theorem Mq1 (q : ℕ) (hq : 2 ≤ q) :
    (∀ (t : ℕ) (x y : ℕ → ℕ), IsTangentPair q 1 t x y → 2 * q + 2 ≤ max (x t) (y t)) ∧
      ∃ (t : ℕ) (x y : ℕ → ℕ), IsTangentPair q 1 t x y ∧ max (x t) (y t) = 2 * q + 2 :=
  ⟨fun t x y h => span_order1 q 1 t hq le_rfl x y h,
    ⟨1, wx q, wy q, witness_order1 q (by omega), witness_span q⟩⟩

end TangentLucas
