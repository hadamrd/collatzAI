import TangentPair
import Mathlib.Data.Fintype.Pigeonhole
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Nat.Choose.Bounds
import Mathlib.Data.Nat.Find

/-!
# Tangent pairs of every order exist (paper/tangent_pairs_course.md, Proposition II.5.1, existence part)

For every integer base `q ≥ 1` (in particular every `q ≥ 2`) and every order `k`, a base-`q` tangent pair
of order `k` (Definition II.1.1, `TangentPair.IsTangentPair`) exists. Proof: pigeonhole, as in the paper,
with a candidate family chosen so that the counting needs no asymptotics.

* `seq M L c` : candidate sequence `x_i = 2(M i + c_i) + 1` (`c : Fin L → Fin M`); all entries odd,
  strictly increasing, `< 2ML`. All signs `(−1)^{x_i}` are `−1`.
* `J q M L c j = Σ_{i<L} q^i C(x_i, j)` : the jet; `T q (L−1) (seq c) (seq d) j = J d j − J c j`.
* `count` : with `L = k(k+1)+1`, `A = L q^L (2L)^k`, `M = (2A)^{k+1} + 1`, the candidates (`M^L`)
  outnumber the jet boxes (`(A M^k + 1)^{k+1}`). Pure arithmetic, no limits.
* `trim` : Lemma (stripping, "common first letters can be stripped, equal top levels trimmed"): a raw
  pair of equal-length strictly increasing sequences with entries `≥ 1`, `T_j = 0` for `j ≤ k`, and SOME
  level with `x_i ≠ y_i`, restricts to a tangent pair on levels `[a, b]` (first and last differing level).
  Needs `q ≥ 1` (division by `q^a`).
* `exists_pair_span` : existence with an explicit (very weak) span bound `max(x_t, y_t) < 2 M L`.
* `exists_pair` : **target**: `∀ q ≥ 2, ∀ k, ∃ t x y, IsTangentPair q k t x y`.
-/

namespace TangentExist

open Finset TangentPair

/-! ## Stripping equal bottom levels and equal top levels -/

/-- Levels above `b` with `x_i = y_i` contribute nothing. -/
theorem T_top (q t b : ℕ) (x y : ℕ → ℕ) (hb : b ≤ t) (heq : ∀ i, b < i → i ≤ t → x i = y i) (j : ℕ) :
    T q t x y j = T q b x y j := by
  unfold T
  rw [show t + 1 = (b + 1) + (t - b) by omega, sum_range_add]
  have : ∑ i ∈ range (t - b), (q : ℤ) ^ (b + 1 + i) *
      ((-1) ^ x (b + 1 + i) * ((x (b + 1 + i)).choose j : ℤ) -
        (-1) ^ y (b + 1 + i) * ((y (b + 1 + i)).choose j : ℤ)) = 0 := by
    refine sum_eq_zero fun i hi => ?_
    have hi' := mem_range.mp hi
    rw [heq (b + 1 + i) (by omega) (by omega), sub_self, mul_zero]
  rw [this, add_zero]

/-- Levels below `a` with `x_i = y_i` contribute nothing; the rest is `q^a` times a shifted moment. -/
theorem T_bot (q b a : ℕ) (x y : ℕ → ℕ) (ha : a ≤ b) (heq : ∀ i < a, x i = y i) (j : ℕ) :
    T q b x y j = (q : ℤ) ^ a * T q (b - a) (fun i => x (a + i)) (fun i => y (a + i)) j := by
  unfold T
  rw [show b + 1 = a + (b - a + 1) by omega, sum_range_add, mul_sum]
  have : ∑ i ∈ range a, (q : ℤ) ^ i *
      ((-1) ^ x i * ((x i).choose j : ℤ) - (-1) ^ y i * ((y i).choose j : ℤ)) = 0 := by
    refine sum_eq_zero fun i hi => ?_
    rw [heq i (mem_range.mp hi), sub_self, mul_zero]
  rw [this, zero_add]
  refine sum_congr rfl fun i _ => ?_
  rw [pow_add]; ring

/-- **Stripping lemma.** A raw balanced pair with some differing level restricts to a tangent pair on
the levels `[a, b]` between its first and its last differing level. -/
theorem trim (q k t : ℕ) (hq : 1 ≤ q) (x y : ℕ → ℕ)
    (hx1 : ∀ i ≤ t, 1 ≤ x i) (hy1 : ∀ i ≤ t, 1 ≤ y i)
    (hxm : ∀ i < t, x i < x (i + 1)) (hym : ∀ i < t, y i < y (i + 1))
    (hne : ∃ i ≤ t, x i ≠ y i) (hT : ∀ j ≤ k, T q t x y j = 0) :
    ∃ a b, a ≤ b ∧ b ≤ t ∧
      IsTangentPair q k (b - a) (fun i => x (a + i)) (fun i => y (a + i)) := by
  classical
  have hne' : ∃ i, i ≤ t ∧ x i ≠ y i := by
    obtain ⟨i, hi, h⟩ := hne; exact ⟨i, hi, h⟩
  set a := Nat.find hne' with ha_def
  have ha : a ≤ t ∧ x a ≠ y a := Nat.find_spec hne'
  have hamin : ∀ i < a, x i = y i := by
    intro i hi
    have := Nat.find_min hne' hi
    push Not at this
    exact this (by omega)
  set b := Nat.findGreatest (fun i => x i ≠ y i) t with hb_def
  have hbt : b ≤ t := Nat.findGreatest_le t
  have hab : a ≤ b := Nat.le_findGreatest ha.1 ha.2
  have hb : x b ≠ y b := Nat.findGreatest_spec (P := fun i => x i ≠ y i) ha.1 ha.2
  have hbmax : ∀ i, b < i → i ≤ t → x i = y i := by
    intro i hi hit
    have := Nat.findGreatest_is_greatest (P := fun i => x i ≠ y i) hi hit
    simpa using this
  refine ⟨a, b, hab, hbt, ?_⟩
  refine
    { x0_pos := by simpa using hx1 a ha.1
      y0_pos := by simpa using hy1 a ha.1
      x_mono := fun i hi => hxm (a + i) (by omega)
      y_mono := fun i hi => hym (a + i) (by omega)
      ne0 := by simpa using ha.2
      net := by
        show x (a + (b - a)) ≠ y (a + (b - a))
        rw [Nat.add_sub_cancel' hab]; exact hb
      tang := fun j hj => ?_ }
  have h1 := hT j hj
  rw [T_top q t b x y hbt hbmax j, T_bot q b a x y hab hamin j] at h1
  have hq0 : (q : ℤ) ^ a ≠ 0 := pow_ne_zero _ (by exact_mod_cast (by omega : q ≠ 0))
  exact (mul_eq_zero.mp h1).resolve_left hq0

/-! ## The candidate family -/

/-- Candidate sequence: `x_i = 2(M i + c_i) + 1` on `i < L` (and `2 M i + 1` beyond, irrelevant). -/
def seq (M L : ℕ) (c : Fin L → Fin M) (i : ℕ) : ℕ :=
  if h : i < L then 2 * (M * i + (c ⟨i, h⟩ : ℕ)) + 1 else 2 * (M * i) + 1

theorem seq_odd (M L : ℕ) (c : Fin L → Fin M) (i : ℕ) : Odd (seq M L c i) := by
  unfold seq; split_ifs <;> exact ⟨_, rfl⟩

theorem seq_of_lt (M L : ℕ) (c : Fin L → Fin M) (i : ℕ) (h : i < L) :
    seq M L c i = 2 * (M * i + (c ⟨i, h⟩ : ℕ)) + 1 := by
  simp [seq, h]

theorem seq_mono (M L : ℕ) (c : Fin L → Fin M) (i : ℕ) (h : i + 1 < L) :
    seq M L c i < seq M L c (i + 1) := by
  rw [seq_of_lt M L c i (by omega), seq_of_lt M L c (i + 1) h]
  have h1 := (c ⟨i, by omega⟩).isLt
  have h2 : M * (i + 1) = M * i + M := by ring
  omega

theorem seq_lt (M L : ℕ) (c : Fin L → Fin M) (i : ℕ) (h : i < L) :
    seq M L c i < 2 * M * L := by
  rw [seq_of_lt M L c i h]
  have h1 := (c ⟨i, h⟩).isLt
  have h2 : M * (i + 1) ≤ M * L := Nat.mul_le_mul_left M (by omega)
  have h3 : M * (i + 1) = M * i + M := by ring
  have h4 : 2 * M * L = 2 * (M * L) := by ring
  omega

/-- The jet `J_j(c) = Σ_{i<L} q^i C(x_i, j)`. -/
def J (q M L : ℕ) (c : Fin L → Fin M) (j : ℕ) : ℕ :=
  ∑ i ∈ range L, q ^ i * (seq M L c i).choose j

/-- For two candidates, `T_j = J_j(d) − J_j(c)` (all signs are `−1`). -/
theorem T_seq (q M L : ℕ) (hL : 1 ≤ L) (c d : Fin L → Fin M) (j : ℕ) :
    T q (L - 1) (seq M L c) (seq M L d) j = (J q M L d j : ℤ) - J q M L c j := by
  unfold T J
  rw [show L - 1 + 1 = L by omega]
  push_cast
  rw [← sum_sub_distrib]
  refine sum_congr rfl fun i _ => ?_
  rw [(seq_odd M L c i).neg_one_pow, (seq_odd M L d i).neg_one_pow]
  ring

theorem J_le (q M L k : ℕ) (hq : 1 ≤ q) (c : Fin L → Fin M) (j : ℕ) (hj : j ≤ k) :
    J q M L c j ≤ L * q ^ L * (2 * M * L) ^ k := by
  unfold J
  have hterm : ∀ i ∈ range L, q ^ i * (seq M L c i).choose j ≤ q ^ L * (2 * M * L) ^ k := by
    intro i hi
    have hi' := mem_range.mp hi
    have hs := seq_lt M L c i hi'
    have hpos : 1 ≤ 2 * M * L := by omega
    refine Nat.mul_le_mul (Nat.pow_le_pow_right hq hi'.le) ?_
    calc (seq M L c i).choose j ≤ (seq M L c i) ^ j := Nat.choose_le_pow _ _
      _ ≤ (2 * M * L) ^ j := Nat.pow_le_pow_left hs.le _
      _ ≤ (2 * M * L) ^ k := Nat.pow_le_pow_right hpos hj
  calc ∑ i ∈ range L, q ^ i * (seq M L c i).choose j
      ≤ #(range L) • (q ^ L * (2 * M * L) ^ k) := sum_le_card_nsmul _ _ _ hterm
    _ = L * q ^ L * (2 * M * L) ^ k := by rw [card_range, smul_eq_mul]; ring

/-! ## Counting (no asymptotics) -/

/-- Number of levels. -/
def Lk (k : ℕ) : ℕ := k * (k + 1) + 1

/-- The constant `A = L q^L (2L)^k`. -/
def Ak (q k : ℕ) : ℕ := Lk k * q ^ Lk k * (2 * Lk k) ^ k

/-- Choices per level. -/
def Mk (q k : ℕ) : ℕ := (2 * Ak q k) ^ (k + 1) + 1

/-- Generic counting inequality: `(A M^k + 1)^{k+1} < M^{k(k+1)+1}` for `A ≥ 1`, `M = (2A)^{k+1} + 1`. -/
theorem count_gen (A k : ℕ) (hA : 1 ≤ A) :
    (A * ((2 * A) ^ (k + 1) + 1) ^ k + 1) ^ (k + 1) < ((2 * A) ^ (k + 1) + 1) ^ (k * (k + 1) + 1) := by
  set M := (2 * A) ^ (k + 1) + 1 with hM
  have hM1 : 1 ≤ M := by omega
  have hMk : 1 ≤ M ^ k := Nat.one_le_pow _ _ hM1
  have h1 : A * M ^ k + 1 ≤ 2 * A * M ^ k := by nlinarith
  have hMpos : 0 < M ^ (k * (k + 1)) := pow_pos (by omega) _
  calc (A * M ^ k + 1) ^ (k + 1) ≤ (2 * A * M ^ k) ^ (k + 1) := Nat.pow_le_pow_left h1 _
    _ = (2 * A) ^ (k + 1) * M ^ (k * (k + 1)) := by rw [mul_pow, ← pow_mul]
    _ < M * M ^ (k * (k + 1)) := Nat.mul_lt_mul_of_pos_right (by omega) hMpos
    _ = M ^ (k * (k + 1) + 1) := by ring

theorem count (q k : ℕ) (hq : 1 ≤ q) :
    (Lk k * q ^ Lk k * (2 * Mk q k * Lk k) ^ k + 1) ^ (k + 1) < Mk q k ^ Lk k := by
  have hA : 1 ≤ Ak q k := by
    unfold Ak
    exact Nat.mul_pos (Nat.mul_pos (by simp [Lk]) (pow_pos (by omega) _)) (pow_pos (by simp [Lk]) _)
  have hre : Lk k * q ^ Lk k * (2 * Mk q k * Lk k) ^ k = Ak q k * Mk q k ^ k := by
    unfold Ak; rw [show 2 * Mk q k * Lk k = 2 * Lk k * Mk q k by ring, mul_pow]; ring
  rw [hre]
  exact count_gen (Ak q k) k hA

/-! ## Existence -/

/-- **Proposition II.5.1 (existence, with an explicit but weak span bound).** For every base `q ≥ 1`
and order `k`, there is a base-`q` tangent pair of order `k` with `max(x_t, y_t) < 2 M L` and at most
`L = k(k+1)+1` levels. -/
theorem exists_pair_span (q k : ℕ) (hq : 1 ≤ q) :
    ∃ t x y, IsTangentPair q k t x y ∧ t + 1 ≤ Lk k ∧ max (x t) (y t) < 2 * Mk q k * Lk k := by
  classical
  set L := Lk k
  set M := Mk q k
  set B := L * q ^ L * (2 * M * L) ^ k + 1
  have hL : 1 ≤ L := by simp [L, Lk]
  let f : (Fin L → Fin M) → (Fin (k + 1) → Fin B) := fun c j =>
    ⟨J q M L c j, Nat.lt_succ_of_le (J_le q M L k hq c j (Nat.lt_succ_iff.mp j.isLt))⟩
  have hcard : Fintype.card (Fin (k + 1) → Fin B) < Fintype.card (Fin L → Fin M) := by
    simp only [Fintype.card_fun, Fintype.card_fin]
    exact count q k hq
  obtain ⟨c, d, hcd, hf⟩ := Fintype.exists_ne_map_eq_of_card_lt f hcard
  have hJ : ∀ j ≤ k, J q M L c j = J q M L d j := by
    intro j hj
    have := congrFun hf ⟨j, Nat.lt_succ_of_le hj⟩
    simpa [f] using this
  obtain ⟨i0, hi0⟩ := Function.ne_iff.mp hcd
  have hne : ∃ i ≤ L - 1, seq M L c i ≠ seq M L d i := by
    refine ⟨i0, by omega, ?_⟩
    rw [seq_of_lt M L c i0 i0.isLt, seq_of_lt M L d i0 i0.isLt]
    simp only [Fin.eta]
    have : (c i0 : ℕ) ≠ d i0 := fun h => hi0 (Fin.ext h)
    omega
  obtain ⟨a, b, hab, hbt, hp⟩ := trim q k (L - 1) hq (seq M L c) (seq M L d)
    (fun i _ => (seq_odd M L c i).pos) (fun i _ => (seq_odd M L d i).pos)
    (fun i hi => seq_mono M L c i (by omega)) (fun i hi => seq_mono M L d i (by omega)) hne
    (fun j hj => by rw [T_seq q M L hL c d j, hJ j hj, sub_self])
  refine ⟨b - a, _, _, hp, by omega, ?_⟩
  show max (seq M L c (a + (b - a))) (seq M L d (a + (b - a))) < 2 * M * L
  rw [Nat.add_sub_cancel' hab]
  exact max_lt (seq_lt M L c b (by omega)) (seq_lt M L d b (by omega))

/-- **Target.** Tangent pairs of every order exist in every integer base `q ≥ 2`. -/
theorem exists_pair (q k : ℕ) (hq : 2 ≤ q) : ∃ t x y, IsTangentPair q k t x y := by
  obtain ⟨t, x, y, h, -, -⟩ := exists_pair_span q k (by omega)
  exact ⟨t, x, y, h⟩

end TangentExist
