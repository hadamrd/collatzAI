/-
  EFold.lean — E-chain lemma E3 (paper/workstream0.md): fold invariance.

  If 2^L ≡ 1 mod 3^n, the folded law does not depend on the fold length beyond L:
      syr (m·L) (Pfold (m·L)) n = syr L (Pfold L) n      (m ≥ 1),
  equivalently syr L' (Pfold L') n = syr L (Pfold L) n for L ∣ L', L' > 0.
  (L' > 0 is necessary: L ∣ 0 always, and syr 0 _ (n+1) = 0.)

  Proof: letters a = j·L + b (j < m, b < L) have the same validity and child as b at every level ≤ n,
  because 2^L ≡ 1 mod 3^(n') for n' ≤ n; and Σ_{j<m} Pfold (m·L) (j·L + b) = Pfold L b (geometric sums).
  Imports only the light core EPfold (build-memory rule).
-/
import EPfold
import Mathlib.Tactic.FieldSimp
import Mathlib.Algebra.Field.GeomSum

open Finset

/-- Closed form: 2^(L−r)/(2^L−1) = (1/2)^r · (1 − (1/2)^L)⁻¹ for r ≤ L, L ≥ 1. -/
theorem geom_closed (L r : ℕ) (hr : r ≤ L) (hL : 1 ≤ L) :
    (2 : ℝ) ^ (L - r) / ((2 : ℝ) ^ L - 1) = (1 / 2 : ℝ) ^ r * (1 - (1 / 2 : ℝ) ^ L)⁻¹ := by
  have hD := two_pow_sub_one_pos L hL
  have hsplit : (2 : ℝ) ^ L = 2 ^ (L - r) * 2 ^ r := by rw [← pow_add]; congr 1; omega
  have hv : (0 : ℝ) < 2 ^ r := by positivity
  have hu : (0 : ℝ) < 2 ^ (L - r) := by positivity
  simp only [one_div, inv_pow]
  rw [hsplit] at hD ⊢
  generalize (2 : ℝ) ^ (L - r) = u at hD hu ⊢
  generalize (2 : ℝ) ^ r = v at hD hv ⊢
  have h1 : 1 - (u * v)⁻¹ = (u * v - 1) / (u * v) := by field_simp
  rw [h1, inv_div]
  field_simp

theorem Pfold_geom (L a : ℕ) (ha : 1 ≤ a) (haL : a < L) :
    Pfold L a = (1 / 2 : ℝ) ^ a * (1 - (1 / 2 : ℝ) ^ L)⁻¹ := by
  unfold Pfold
  rw [if_neg (by omega), if_pos haL]
  exact geom_closed L a haL.le (by omega)

theorem Pfold_zero_geom (L : ℕ) (hL : 1 ≤ L) :
    Pfold L 0 = (1 / 2 : ℝ) ^ L * (1 - (1 / 2 : ℝ) ^ L)⁻¹ := by
  unfold Pfold
  rw [if_pos rfl, ← geom_closed L L le_rfl hL, Nat.sub_self, pow_zero]

/-- Σ_{a < m·L} f a = Σ_{j<m} Σ_{b<L} f (j·L + b). -/
theorem sum_range_mul_split (m L : ℕ) (f : ℕ → ℝ) :
    ∑ a ∈ range (m * L), f a = ∑ j ∈ range m, ∑ b ∈ range L, f (j * L + b) := by
  induction m with
  | zero => simp
  | succ m ih => rw [Nat.succ_mul, sum_range_add, ih, sum_range_succ]

/-- (1 − x^m)⁻¹ · Σ_{j<m} x^j = (1 − x)⁻¹ for 0 ≤ x < 1, m ≥ 1. -/
theorem geom_fold (x : ℝ) (hx0 : 0 ≤ x) (hx1 : x < 1) (m : ℕ) (hm : 1 ≤ m) :
    (1 - x ^ m)⁻¹ * ∑ j ∈ range m, x ^ j = (1 - x)⁻¹ := by
  have hxm : x ^ m < 1 := pow_lt_one₀ hx0 hx1 (by omega)
  have hb : (1 - x ^ m) ≠ 0 := by linarith
  rw [geom_sum_eq (ne_of_lt hx1), ← neg_sub 1 (x ^ m), ← neg_sub 1 x, neg_div_neg_eq, mul_div_assoc',
    inv_mul_cancel₀ hb, one_div]

/-- The fold weights add up: Σ_{j<m} Pfold (m·L) (j·L + b) = Pfold L b. -/
theorem Pfold_fold_sum (L m b : ℕ) (hL : 1 ≤ L) (hm : 1 ≤ m) (hb : b < L) :
    ∑ j ∈ range m, Pfold (m * L) (j * L + b) = Pfold L b := by
  have hmL : 1 ≤ m * L := Nat.one_le_iff_ne_zero.mpr (Nat.mul_ne_zero (by omega) (by omega))
  have hx0 : (0 : ℝ) ≤ (1 / 2) ^ L := by positivity
  have hx1 : (1 / 2 : ℝ) ^ L < 1 := pow_lt_one₀ (by norm_num) (by norm_num) (by omega)
  have hqmL : (1 / 2 : ℝ) ^ (m * L) = ((1 / 2) ^ L) ^ m := by rw [mul_comm, pow_mul]
  rcases Nat.eq_zero_or_pos b with hb0 | hbpos
  · subst hb0
    obtain ⟨k, rfl⟩ : ∃ k, m = k + 1 := ⟨m - 1, by omega⟩
    rw [sum_range_succ']
    have hterm : ∀ j ∈ range k, Pfold ((k + 1) * L) ((j + 1) * L + 0) =
        (1 / 2 : ℝ) ^ L * ((1 / 2 : ℝ) ^ L) ^ j * (1 - (1 / 2 : ℝ) ^ ((k + 1) * L))⁻¹ := by
      intro j hj
      rw [mem_range] at hj
      have h1 : 1 ≤ (j + 1) * L := Nat.one_le_iff_ne_zero.mpr (Nat.mul_ne_zero (by omega) (by omega))
      have h2 : (j + 1) * L < (k + 1) * L := Nat.mul_lt_mul_of_pos_right (by omega) (by omega)
      rw [show (j + 1) * L + 0 = (j + 1) * L by omega, Pfold_geom _ _ h1 h2]
      congr 1
      rw [mul_comm (j + 1) L, pow_mul, pow_succ]
      ring
    rw [sum_congr rfl hterm, Nat.zero_mul, Nat.zero_add, Pfold_zero_geom _ hmL, Pfold_zero_geom L hL, hqmL]
    have key := geom_fold _ hx0 hx1 (k + 1) (by omega)
    rw [sum_range_succ] at key
    generalize (1 / 2 : ℝ) ^ L = x at hx0 hx1 key ⊢
    have hsum : ∑ j ∈ range k, x * x ^ j * (1 - x ^ (k + 1))⁻¹ =
        (∑ j ∈ range k, x ^ j) * (x * (1 - x ^ (k + 1))⁻¹) := by
      rw [sum_mul]; refine sum_congr rfl (fun j _ => ?_); ring
    rw [hsum, ← key]
    ring
  · have hterm : ∀ j ∈ range m, Pfold (m * L) (j * L + b) =
        (1 / 2 : ℝ) ^ b * ((1 / 2 : ℝ) ^ L) ^ j * (1 - (1 / 2 : ℝ) ^ (m * L))⁻¹ := by
      intro j hj
      rw [mem_range] at hj
      have h1 : 1 ≤ j * L + b := by omega
      have h2 : j * L + b < m * L := by
        have : (j + 1) * L ≤ m * L := Nat.mul_le_mul_right L (by omega)
        rw [Nat.succ_mul] at this
        omega
      rw [Pfold_geom _ _ h1 h2]
      congr 1
      rw [pow_add, mul_comm j L, pow_mul]
      ring
    rw [sum_congr rfl hterm, Pfold_geom L b hbpos hb, hqmL]
    have key := geom_fold _ hx0 hx1 m hm
    generalize (1 / 2 : ℝ) ^ L = x at hx0 hx1 key ⊢
    have hsum : ∑ j ∈ range m, (1 / 2 : ℝ) ^ b * x ^ j * (1 - x ^ m)⁻¹ =
        (∑ j ∈ range m, x ^ j) * ((1 / 2 : ℝ) ^ b * (1 - x ^ m)⁻¹) := by
      rw [sum_mul]; refine sum_congr rfl (fun j _ => ?_); ring
    rw [hsum, ← key]
    ring

/-- Folded weights: letter b < L collects the weights of the letters j·L + b, j < m. -/
def foldW (L m : ℕ) (P : ℕ → ℝ) (b : ℕ) : ℝ := ∑ j ∈ range m, P (j * L + b)

/-- `syr L` only reads the weights of letters a < L. -/
theorem syr_congr_weights (L : ℕ) (P P' : ℕ → ℝ) (h : ∀ a < L, P a = P' a) :
    ∀ n x, syr L P n x = syr L P' n x
  | 0, x => by simp only [syr]
  | n + 1, x => by
    simp only [syr]
    refine sum_congr rfl (fun a ha => ?_)
    rw [mem_filter, mem_range] at ha
    rw [h a ha.1, syr_congr_weights L P P' h n]

/-- E3g (generic fold invariance): for ANY weights P and any m, if 2^L ≡ 1 mod 3^n then
    syr (m·L) P n = syr L (foldW L m P) n. -/
theorem syr_fold_general (L m : ℕ) (P : ℕ → ℝ) :
    ∀ n, 2 ^ L ≡ 1 [MOD 3 ^ n] → ∀ x, syr (m * L) P n x = syr L (foldW L m P) n x := by
  rcases Nat.eq_zero_or_pos L with hL0 | hLpos
  · subst hL0; intro n _ x; cases n <;> simp [syr]
  intro n
  induction n with
  | zero => intro _ x; simp [syr]
  | succ n ih =>
    intro h x
    have h' : 2 ^ L ≡ 1 [MOD 3 ^ n] := Nat.ModEq.of_dvd (pow_dvd_pow 3 (Nat.le_succ n)) h
    simp only [syr]
    simp_rw [ih h']
    have hK1 : ∀ j b, 2 ^ (j * L + b) * x % 3 ^ (n + 1) = 2 ^ b * x % 3 ^ (n + 1) := by
      intro j b
      have e : (2 : ℕ) ^ (j * L + b) * x = (2 ^ L) ^ j * (2 ^ b * x) := by
        rw [pow_add, mul_comm j L, pow_mul]; ring
      rw [e]
      have h2 : (2 ^ L) ^ j ≡ 1 [MOD 3 ^ (n + 1)] := by simpa using h.pow j
      have h3 := h2.mul_right (2 ^ b * x)
      rw [one_mul] at h3
      exact h3
    rw [sum_filter, sum_filter, sum_range_mul_split]
    simp_rw [hK1]
    rw [sum_comm]
    refine sum_congr rfl (fun b _ => ?_)
    by_cases hv : 2 ^ b * x % 3 ^ (n + 1) % 3 = 1
    · simp only [hv, ↓reduceIte]
      rw [← sum_mul]
      rfl
    · simp only [hv, ↓reduceIte, sum_const_zero]

/-- E3 (fold invariance), multiple form: the Pfold instance of E3g. -/
theorem syr_fold_invariance (L m : ℕ) (hm : 1 ≤ m) :
    ∀ n, 2 ^ L ≡ 1 [MOD 3 ^ n] → ∀ x, syr (m * L) (Pfold (m * L)) n x = syr L (Pfold L) n x := by
  intro n h x
  rw [syr_fold_general L m _ n h x]
  rcases Nat.eq_zero_or_pos L with hL0 | hLpos
  · subst hL0; cases n <;> simp [syr]
  exact syr_congr_weights L _ _ (fun b hb => Pfold_fold_sum L m b hLpos hm hb) n x

/-- E3 (fold invariance), divisibility form as stated in workstream0.md (with the necessary L' > 0). -/
theorem syr_fold_invariance_dvd (L L' n : ℕ) (hdvd : L ∣ L') (hL' : 0 < L') (h : 2 ^ L ≡ 1 [MOD 3 ^ n])
    (x : ℕ) : syr L' (Pfold L') n x = syr L (Pfold L) n x := by
  obtain ⟨m, rfl⟩ := hdvd
  have hm : 1 ≤ m := by
    rcases Nat.eq_zero_or_pos m with h0 | h0
    · simp [h0] at hL'
    · exact h0
  rw [mul_comm]
  exact syr_fold_invariance L m hm n h x

/-! ### The order of 2 mod 3^(n+1) divides 2·3^n (audit fix: makes E3 applicable to L n = 2·3^(n−1)) -/

/-- Lifting: a ≡ 1 mod 3^(k+1) ⟹ a³ ≡ 1 mod 3^(k+2). -/
theorem cube_lift (a k : ℕ) (h : a ≡ 1 [MOD 3 ^ (k + 1)]) : a ^ 3 ≡ 1 [MOD 3 ^ (k + 2)] := by
  rw [Nat.modEq_iff_dvd] at h ⊢
  push_cast at h ⊢
  obtain ⟨t, ht⟩ := h
  have ha : (a : ℤ) = 1 - 3 ^ (k + 1) * t := by linarith
  refine ⟨t - 3 ^ (k + 1) * t ^ 2 + 3 ^ (2 * k + 1) * t ^ 3, ?_⟩
  rw [ha]
  ring

/-- 2^(2·3^n) ≡ 1 mod 3^(n+1). -/
theorem two_pow_order (n : ℕ) : 2 ^ (2 * 3 ^ n) ≡ 1 [MOD 3 ^ (n + 1)] := by
  induction n with
  | zero => decide
  | succ n ih =>
    have e : 2 ^ (2 * 3 ^ (n + 1)) = (2 ^ (2 * 3 ^ n)) ^ 3 := by
      rw [← pow_mul]; congr 1; ring
    rw [e]
    exact cube_lift _ n ih

/-- The instance used by the Q-expansion: at level n+1, the fold 3·(2·3^n) = L (n+2) can be replaced by
    2·3^n = L (n+1). -/
theorem syr_fold_three (n x : ℕ) :
    syr (3 * (2 * 3 ^ n)) (Pfold (3 * (2 * 3 ^ n))) (n + 1) x = syr (2 * 3 ^ n) (Pfold (2 * 3 ^ n)) (n + 1) x :=
  syr_fold_invariance (2 * 3 ^ n) 3 (by norm_num) (n + 1) (two_pow_order n) x

-- non-vacuity: the order is not smaller (2^(3^n) ≢ 1 mod 3^(n+1)), e.g. n = 1: 2^3 = 8 ≢ 1 mod 9
example : ¬ (2 ^ (3 ^ 1) ≡ 1 [MOD 3 ^ 2]) := by decide
example : 2 ^ (2 * 3 ^ 2) ≡ 1 [MOD 3 ^ 3] := by decide

#print axioms Pfold_fold_sum
#print axioms syr_fold_general
#print axioms syr_congr_weights
#print axioms syr_fold_invariance
#print axioms syr_fold_invariance_dvd
#print axioms two_pow_order
#print axioms syr_fold_three
