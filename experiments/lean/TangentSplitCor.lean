import TangentPair
import TangentSplit

/-!
# Corollary II.6.2: a minimal-span tangent pair does not split
(paper/tangent_pairs_course.md, Lecture II.6, Corollary II.6.2; also the converse of Reformulation II.1.3)

Notation as in `TangentPair`: `T q r x y j = Σ_{i ≤ r} q^i ((−1)^{x_i} C(x_i, j) − (−1)^{y_i} C(y_i, j))`;
for a cut `r` this is the prefix (carry) `G_r` of the `j`-th moment.

* `prefix_tangent`   : (1) a tangent pair of order `k`, a cut `r ≤ t` with `T_j(prefix) = 0` for all `j ≤ k`
  and `x_r ≠ y_r` ⇒ the prefix `[0, r]` is a tangent pair of order `k`.
* `T_trim`           : levels with `x_i = y_i` contribute nothing: `x_i = y_i` on `(r', r]` ⇒
  `T q r x y j = T q r' x y j`.
* `last_diff`        : since `x_0 ≠ y_0`, every cut `r` has a last differing level `r' ≤ r`.
* `prefix_tangent_trim` : (1, trimmed) balanced prefix at `r`, `x_i = y_i` on `(r', r]`, `x_{r'} ≠ y_{r'}` ⇒
  the prefix `[0, r']` is a tangent pair of order `k`.
* `span_lt`          : (2) `r' < t` ⇒ `max(x_{r'}, y_{r'}) < max(x_t, y_t)`.
* `IsMinimal`        : minimal span among all base-`q` tangent pairs of order `k` (any length).
* `minimal_no_split` : (3) **Corollary II.6.2**: for a minimal pair and every cut `r < t`, some
  `T_j(prefix)` with `j ≤ k` is nonzero. `minimal_no_balanced_prefix` : the literal form
  `¬ ((∀ j ≤ k, T_j(prefix) = 0) ∧ ∃ i ≤ r, x_i ≠ y_i)`.
* `minimal_not_split_raw` / `minimal_not_split` : (4) with `TangentSplit.splitting`: for a minimal pair
  in base `p ≥ 2` and every cut `r < t` there is `j ≤ k` such that, for the binomial `P = C(·, j)`, NO
  `m` satisfies both (∞) and (p). `_raw`: `d_i = (−1)^{x_i} C(x_i, j) − (−1)^{y_i} C(y_i, j)` (the terms
  of `T`); plain: `d_i = ε_i (C(x_i, j) − C(y_i, j))`, `ε_i = (−1)^{x_i}` (the lecture's convention;
  equal by parity coupling).
* `annihilate_converse` : converse of Reformulation II.1.3 (under parity coupling): if `L(P) = 0` for
  every real `P` of degree `≤ k`, then `T_j = 0` for all `j ≤ k`.
* `minimal_prefix_sees_poly` : for a minimal pair and `r < t`, some real polynomial of degree `≤ k`
  is not annihilated by the prefix functional `L q r x y`.
-/

namespace TangentSplitCor

open Finset Polynomial TangentPair

/-! ## (1) Balanced prefixes are tangent pairs -/

/-- (1) A balanced prefix with a differing last level is a tangent pair of the same order. -/
theorem prefix_tangent (q k t r : ℕ) (x y : ℕ → ℕ) (h : IsTangentPair q k t x y) (hrt : r ≤ t)
    (hT : ∀ j ≤ k, T q r x y j = 0) (hne : x r ≠ y r) : IsTangentPair q k r x y :=
  ⟨h.x0_pos, h.y0_pos, fun i hi => h.x_mono i (by omega), fun i hi => h.y_mono i (by omega),
    h.ne0, hne, hT⟩

/-- Levels with `x_i = y_i` contribute nothing to `T`. -/
theorem T_trim (q r r' : ℕ) (x y : ℕ → ℕ) (hr : r' ≤ r) (hz : ∀ i, r' < i → i ≤ r → x i = y i)
    (j : ℕ) : T q r x y j = T q r' x y j := by
  have := TangentSplit.carry_trim q r r'
    (fun i => (-1) ^ (x i) * ((x i).choose j : ℤ) - (-1) ^ (y i) * ((y i).choose j : ℤ)) hr
    (fun i h1 h2 => by simp [hz i h1 h2])
  simpa [TangentSplit.G, T] using this

/-- Every cut has a last differing level (because `x_0 ≠ y_0`). -/
theorem last_diff (r : ℕ) (x y : ℕ → ℕ) (h0 : x 0 ≠ y 0) :
    ∃ r' ≤ r, x r' ≠ y r' ∧ ∀ i, r' < i → i ≤ r → x i = y i := by
  classical
  refine ⟨Nat.findGreatest (fun i => x i ≠ y i) r, Nat.findGreatest_le r, ?_, ?_⟩
  · exact Nat.findGreatest_spec (P := fun i => x i ≠ y i) (Nat.zero_le r) h0
  · intro i h1 h2
    by_contra hne
    have := Nat.le_findGreatest (P := fun i => x i ≠ y i) h2 hne
    omega

/-- (1, trimmed) The trimmed balanced prefix is a tangent pair of the same order. -/
theorem prefix_tangent_trim (q k t r r' : ℕ) (x y : ℕ → ℕ) (h : IsTangentPair q k t x y)
    (hrt : r ≤ t) (hr : r' ≤ r) (hT : ∀ j ≤ k, T q r x y j = 0)
    (hz : ∀ i, r' < i → i ≤ r → x i = y i) (hne : x r' ≠ y r') : IsTangentPair q k r' x y :=
  prefix_tangent q k t r' x y h (by omega)
    (fun j hj => by rw [← T_trim q r r' x y hr hz j]; exact hT j hj) hne

/-! ## (2) The prefix has strictly smaller span -/

theorem strict_mono_upto (t : ℕ) (x : ℕ → ℕ) (h : ∀ i < t, x i < x (i + 1)) :
    ∀ i j, i < j → j ≤ t → x i < x j := by
  intro i j hij hjt
  induction j with
  | zero => omega
  | succ j ih =>
    rcases Nat.lt_or_ge i j with h' | h'
    · exact (ih h' (by omega)).trans (h j (by omega))
    · rw [show i = j by omega]; exact h j (by omega)

/-- (2) Strict monotonicity: a proper prefix has strictly smaller span. -/
theorem span_lt (q k t r' : ℕ) (x y : ℕ → ℕ) (h : IsTangentPair q k t x y) (hr : r' < t) :
    max (x r') (y r') < max (x t) (y t) := by
  have hx := strict_mono_upto t x h.x_mono r' t hr le_rfl
  have hy := strict_mono_upto t y h.y_mono r' t hr le_rfl
  omega

/-! ## (3) Corollary II.6.2 -/

/-- Minimal span among all base-`q` tangent pairs of order `k` (of any length). -/
def IsMinimal (q k t : ℕ) (x y : ℕ → ℕ) : Prop :=
  IsTangentPair q k t x y ∧
    ∀ (t' : ℕ) (x' y' : ℕ → ℕ), IsTangentPair q k t' x' y' → max (x t) (y t) ≤ max (x' t') (y' t')

/-- **Corollary II.6.2.** For a minimal pair, at every cut `r < t` some prefix moment `T_j`, `j ≤ k`,
is nonzero. -/
theorem minimal_no_split (q k t r : ℕ) (x y : ℕ → ℕ) (hm : IsMinimal q k t x y) (hrt : r < t) :
    ∃ j ≤ k, T q r x y j ≠ 0 := by
  by_contra hcon
  push Not at hcon
  obtain ⟨r', hr', hne, hz⟩ := last_diff r x y hm.1.ne0
  have hp := prefix_tangent_trim q k t r r' x y hm.1 hrt.le hr' hcon hz hne
  have h1 := hm.2 r' x y hp
  have h2 := span_lt q k t r' x y hm.1 (by omega)
  omega

/-- Corollary II.6.2, literal form: no cut `r < t` has a balanced prefix with a differing level. -/
theorem minimal_no_balanced_prefix (q k t r : ℕ) (x y : ℕ → ℕ) (hm : IsMinimal q k t x y)
    (hrt : r < t) : ¬ ((∀ j ≤ k, T q r x y j = 0) ∧ ∃ i ≤ r, x i ≠ y i) := by
  rintro ⟨hT, -⟩
  obtain ⟨j, hj, hne⟩ := minimal_no_split q k t r x y hm hrt
  exact hne (hT j hj)

/-! ## (4) Connection to the splitting lemma -/

/-- (4), raw sign convention (the terms of `T`): for a minimal pair in base `p ≥ 2` and a cut `r < t`,
some binomial `C(·, j)`, `j ≤ k`, admits no `m` satisfying both (∞) below the cut and (p) above it. -/
theorem minimal_not_split_raw (p k t r : ℕ) (hp : 2 ≤ p) (x y : ℕ → ℕ) (hm : IsMinimal p k t x y)
    (hrt : r < t) :
    ∃ j ≤ k, ¬ ∃ m : ℕ,
      (∀ i, i ≤ r → |(-1) ^ (x i) * ((x i).choose j : ℤ) - (-1) ^ (y i) * ((y i).choose j : ℤ)|
          ≤ ((p : ℤ) - 1) * (p : ℤ) ^ m) ∧
      (∀ i, r < i → i ≤ t →
          (p : ℤ) ^ m ∣ (-1) ^ (x i) * ((x i).choose j : ℤ) - (-1) ^ (y i) * ((y i).choose j : ℤ)) := by
  obtain ⟨j, hj, hne⟩ := minimal_no_split p k t r x y hm hrt
  refine ⟨j, hj, ?_⟩
  rintro ⟨m, hinf, hpad⟩
  exact hne (TangentSplit.splitting p r t m _ hp hrt.le (hm.1.tang j hj) hinf hpad)

/-- Under parity coupling the two sign conventions agree: `(−1)^{x}C(x,j) − (−1)^{y}C(y,j) =
(−1)^{x}(C(x,j) − C(y,j))` when `x ≡ y (mod 2)`. -/
theorem d_eq_eps (a b j : ℕ) (hab : a % 2 = b % 2) :
    (-1 : ℤ) ^ a * (a.choose j : ℤ) - (-1) ^ b * (b.choose j : ℤ) =
      (-1) ^ a * ((a.choose j : ℤ) - (b.choose j : ℤ)) := by
  rw [neg_one_pow_eq_pow_mod_two (n := b), ← hab, ← neg_one_pow_eq_pow_mod_two]
  ring

/-- (4), the lecture's convention `d_i = ε_i (C(x_i, j) − C(y_i, j))`, `ε_i = (−1)^{x_i}`. -/
theorem minimal_not_split (p k t r : ℕ) (hp : 2 ≤ p) (x y : ℕ → ℕ) (hm : IsMinimal p k t x y)
    (hrt : r < t) :
    ∃ j ≤ k, ¬ ∃ m : ℕ,
      (∀ i, i ≤ r → |(-1) ^ (x i) * (((x i).choose j : ℤ) - ((y i).choose j : ℤ))|
          ≤ ((p : ℤ) - 1) * (p : ℤ) ^ m) ∧
      (∀ i, r < i → i ≤ t →
          (p : ℤ) ^ m ∣ (-1) ^ (x i) * (((x i).choose j : ℤ) - ((y i).choose j : ℤ))) := by
  have hpar := parity_coupling p t hp x y (hm.1.tang 0 (Nat.zero_le _))
  obtain ⟨j, hj, hno⟩ := minimal_not_split_raw p k t r hp x y hm hrt
  refine ⟨j, hj, ?_⟩
  rintro ⟨m, hinf, hpad⟩
  refine hno ⟨m, fun i hi => ?_, fun i h1 h2 => ?_⟩
  · rw [d_eq_eps _ _ _ (hpar i (by omega))]; exact hinf i hi
  · rw [d_eq_eps _ _ _ (hpar i h2)]; exact hpad i h1 h2

/-! ## Converse of Reformulation II.1.3 -/

/-- **Converse of Reformulation II.1.3** (under parity coupling): if the signed functional `L` kills
every real polynomial of degree `≤ k`, then `T_j = 0` for every `j ≤ k`. -/
theorem annihilate_converse (q k t : ℕ) (x y : ℕ → ℕ) (hpar : ∀ i ≤ t, x i % 2 = y i % 2)
    (hL : ∀ P : ℝ[X], P.natDegree ≤ k → L q t x y P = 0) : ∀ j ≤ k, T q t x y j = 0 := by
  intro j hj
  have h := hL (descPochhammer ℝ j) (by rw [descPochhammer_natDegree]; exact hj)
  rw [L_descPochhammer q t x y hpar j] at h
  have hf : (j.factorial : ℝ) ≠ 0 := by exact_mod_cast (Nat.factorial_pos j).ne'
  exact_mod_cast (mul_eq_zero.mp h).resolve_left hf

/-- For a minimal pair (`q ≥ 2`) and a cut `r < t`, the prefix functional `L q r x y` does not kill
all real polynomials of degree `≤ k`. -/
theorem minimal_prefix_sees_poly (q k t r : ℕ) (hq : 2 ≤ q) (x y : ℕ → ℕ) (hm : IsMinimal q k t x y)
    (hrt : r < t) : ∃ P : ℝ[X], P.natDegree ≤ k ∧ L q r x y P ≠ 0 := by
  have hpar := parity_coupling q t hq x y (hm.1.tang 0 (Nat.zero_le _))
  by_contra hcon
  push Not at hcon
  obtain ⟨j, hj, hne⟩ := minimal_no_split q k t r x y hm hrt
  exact hne (annihilate_converse q k r x y (fun i hi => hpar i (by omega)) hcon j hj)

end TangentSplitCor
