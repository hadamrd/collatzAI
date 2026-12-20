import BetAvg
import Mathlib.RingTheory.Coprime.Lemmas

/-!
# Bet 2′ / Theorem A in Lean, step A7: the block Cauchy–Schwarz bound for charged (T3) pairs

* `cs_affine` : for any real weights `p` on a finite type, integer values `Y`, and `α, β` units mod `3^n`,
  `Σ_{i,j} p_i p_j [3^n ∣ c + αY_i − βY_j] ≤ Σ_{i,j} p_i p_j [3^n ∣ Y_i − Y_j]`.
  Proof: both sides are `Σ_z μ(z) μ(φ z)` resp. `Σ_z μ(z)²` for the law `μ` of `Y mod 3^n` and the affine
  permutation `φ z = β⁻¹(c + αz)` of `ZMod (3^n)`; then `2ab ≤ a² + b²`.
* `T3_block_le` : for any two 2-blocks `(a,u)`, `(b,v)` and `h ≡ 2 (mod 3)`, with `P ≥ 0`,
  `Σ_{τ,τ'} wt τ · wt τ' · col_{n+2}(a u τ, b v τ') ≤ QH n h / 3^n`.
  (Paper: `3^m ⟨ν_w, ν_w'⟩ ≤ 9 Q_{m−2}` for 2-blocks; here `3^{n+2} · LHS ≤ 9 · QH n h`.)
-/

open Finset BetT1

namespace BetCS

open BetAvg

theorem isUnit_cast {x : ℤ} (hx : ¬ (3 : ℤ) ∣ x) (n : ℕ) : IsUnit (x : ZMod (3 ^ n)) := by
  have h1 : IsCoprime (3 : ℤ) x := by
    have hc3 : Nat.Coprime 3 x.natAbs :=
      (Nat.Prime.coprime_iff_not_dvd Nat.prime_three).mpr (fun hd => hx (Int.ofNat_dvd_left.mpr hd))
    rw [Int.isCoprime_iff_gcd_eq_one]; exact hc3
  have h2 : IsCoprime x ((3 : ℤ) ^ n) := h1.symm.pow_right
  obtain ⟨u, v, huv⟩ := h2
  have hc := congrArg (fun z : ℤ => (z : ZMod (3 ^ n))) huv
  push_cast at hc
  have h0 : ((3 : ZMod (3 ^ n))) ^ n = 0 := by
    exact_mod_cast ZMod.natCast_self (3 ^ n)
  rw [h0, mul_zero, add_zero] at hc
  exact isUnit_iff_exists_inv.mpr ⟨(u : ZMod (3 ^ n)), by rw [mul_comm]; exact hc⟩

theorem dvd_iff_cast (n : ℕ) (x : ℤ) : (3 : ℤ) ^ n ∣ x ↔ (x : ZMod (3 ^ n)) = 0 := by
  rw [ZMod.intCast_zmod_eq_zero_iff_dvd]; push_cast; rfl

/-- **Affine Cauchy–Schwarz** for collision counts mod `3^n`. -/
theorem cs_affine {ι : Type*} [Fintype ι] (n : ℕ) (p : ι → ℝ) (Y : ι → ℤ) (c α β : ℤ)
    (hα : IsUnit (α : ZMod (3 ^ n))) (hβ : IsUnit (β : ZMod (3 ^ n))) :
    ∑ i, ∑ j, p i * p j * (if (3 : ℤ) ^ n ∣ c + α * Y i - β * Y j then 1 else 0)
      ≤ ∑ i, ∑ j, p i * p j * (if (3 : ℤ) ^ n ∣ Y i - Y j then 1 else 0) := by
  classical
  have : NeZero (3 ^ n) := ⟨by positivity⟩
  let φ : Equiv.Perm (ZMod (3 ^ n)) :=
    (Units.mulLeft hα.unit).trans ((Equiv.addLeft (c : ZMod (3 ^ n))).trans (Units.mulLeft hβ.unit⁻¹))
  have hφapp : ∀ z, φ z = ((hβ.unit⁻¹ : (ZMod (3 ^ n))ˣ) : ZMod (3 ^ n))
      * ((c : ZMod (3 ^ n)) + (α : ZMod (3 ^ n)) * z) := by
    intro z; simp [φ, Units.mulLeft_apply, Equiv.trans_apply, Equiv.coe_addLeft]
  let μ : ZMod (3 ^ n) → ℝ := fun z => ∑ j, p j * (if (Y j : ZMod (3 ^ n)) = z then 1 else 0)
  have key1 : ∀ i j, ((3 : ℤ) ^ n ∣ c + α * Y i - β * Y j) ↔ (Y j : ZMod (3 ^ n)) = φ (Y i) := by
    intro i j
    rw [dvd_iff_cast, hφapp, Units.eq_inv_mul_iff_mul_eq, IsUnit.unit_spec]
    push_cast
    constructor
    · intro h0; linear_combination -h0
    · intro h0; linear_combination -h0
  have key2 : ∀ i j, ((3 : ℤ) ^ n ∣ Y i - Y j) ↔ (Y j : ZMod (3 ^ n)) = Y i := by
    intro i j
    rw [dvd_iff_cast]; push_cast
    constructor
    · intro h0; linear_combination -h0
    · intro h0; linear_combination -h0
  have hfib : ∀ f : ZMod (3 ^ n) → ℝ, ∑ i, p i * f (Y i) = ∑ z, μ z * f z := by
    intro f
    simp only [μ, Finset.sum_mul]
    rw [Finset.sum_comm]
    refine Finset.sum_congr rfl (fun i _ => ?_)
    simp only [mul_assoc, ite_mul, one_mul, zero_mul, mul_ite, mul_zero]
    rw [Finset.sum_ite_eq]
    simp
  have hL : ∑ i, ∑ j, p i * p j * (if (3 : ℤ) ^ n ∣ c + α * Y i - β * Y j then 1 else 0)
      = ∑ i, p i * μ (φ (Y i)) := by
    refine Finset.sum_congr rfl (fun i _ => ?_)
    simp only [μ, Finset.mul_sum]
    refine Finset.sum_congr rfl (fun j _ => ?_)
    by_cases hc : (Y j : ZMod (3 ^ n)) = φ (Y i)
    · rw [if_pos ((key1 i j).mpr hc), if_pos hc]; ring
    · rw [if_neg (mt (key1 i j).mp hc), if_neg hc]; ring
  have hR : ∑ i, ∑ j, p i * p j * (if (3 : ℤ) ^ n ∣ Y i - Y j then 1 else 0)
      = ∑ i, p i * μ (Y i) := by
    refine Finset.sum_congr rfl (fun i _ => ?_)
    simp only [μ, Finset.mul_sum]
    refine Finset.sum_congr rfl (fun j _ => ?_)
    by_cases hc : (Y j : ZMod (3 ^ n)) = Y i
    · rw [if_pos ((key2 i j).mpr hc), if_pos hc]; ring
    · rw [if_neg (mt (key2 i j).mp hc), if_neg hc]; ring
  rw [hL, hR, hfib (fun z => μ (φ z)), hfib μ]
  have hperm : ∑ z, μ (φ z) ^ 2 = ∑ z, μ z ^ 2 := Equiv.sum_comp φ (fun z => μ z ^ 2)
  have h2 : 2 * ∑ z, μ z * μ (φ z) ≤ ∑ z, μ z ^ 2 + ∑ z, μ (φ z) ^ 2 := by
    rw [← Finset.sum_add_distrib, Finset.mul_sum]
    exact Finset.sum_le_sum (fun z _ => by nlinarith [sq_nonneg (μ z - μ (φ z))])
  rw [hperm] at h2
  have hsq : ∑ z, μ z * μ z = ∑ z, μ z ^ 2 := Finset.sum_congr rfl (fun z _ => by ring)
  rw [hsq]; linarith

theorem Yh_cons2 {n K : ℕ} (a u : Fin K) (τ : Fin n → Fin K) (h : ℤ) :
    Yh (Ew (Fin.cons a (Fin.cons u τ) : Fin (n + 1 + 1) → Fin K)) (n + 1 + 1) h
      = h ^ (a : ℕ) + 3 * h ^ ((a : ℕ) + u) + 9 * h ^ ((a : ℕ) + u) * Yh (Ew τ) n h := by
  rw [Yh_cons, Yh_cons, pow_add]; ring

/-- A charged pair of 2-blocks collides at level `n+2` only if an affine relation holds mod `3^n`. -/
theorem col_T3_le {n K : ℕ} (a u b v : Fin K) (τ τ' : Fin n → Fin K) (h : ℤ) :
    col (Fin.cons a (Fin.cons u τ) : Fin (n + 1 + 1) → Fin K) (Fin.cons b (Fin.cons v τ')) h
      ≤ if (3 : ℤ) ^ n ∣ (h ^ (a : ℕ) - h ^ (b : ℕ) + 3 * (h ^ ((a : ℕ) + u) - h ^ ((b : ℕ) + v))) / 9
          + h ^ ((a : ℕ) + u) * Yh (Ew τ) n h - h ^ ((b : ℕ) + v) * Yh (Ew τ') n h then 1 else 0 := by
  unfold col
  set c0 := h ^ (a : ℕ) - h ^ (b : ℕ) + 3 * (h ^ ((a : ℕ) + u) - h ^ ((b : ℕ) + v))
  set X := h ^ ((a : ℕ) + u) * Yh (Ew τ) n h - h ^ ((b : ℕ) + v) * Yh (Ew τ') n h
  have hD : Dh (Ew (Fin.cons a (Fin.cons u τ) : Fin (n + 1 + 1) → Fin K))
      (Ew (Fin.cons b (Fin.cons v τ') : Fin (n + 1 + 1) → Fin K)) (n + 1 + 1) h = c0 + 9 * X := by
    unfold Dh; rw [Yh_cons2, Yh_cons2]; simp only [c0, X]; ring
  rw [hD]
  by_cases hc : (3 : ℤ) ^ (n + 1 + 1) ∣ c0 + 9 * X
  · rw [if_pos hc]
    have h9 : (9 : ℤ) ∣ c0 + 9 * X :=
      dvd_trans ⟨3 ^ n, by ring⟩ hc
    have h9' : (9 : ℤ) ∣ c0 := by
      have := dvd_sub h9 (dvd_mul_right 9 X); simpa using this
    obtain ⟨q, hq⟩ := h9'
    have hq' : c0 / 9 = q := by rw [hq]; omega
    have hn : (3 : ℤ) ^ n ∣ c0 / 9 + X := by
      rw [hq']
      rw [show (3 : ℤ) ^ (n + 1 + 1) = 9 * 3 ^ n by ring, hq,
        show 9 * q + 9 * X = 9 * (q + X) by ring] at hc
      exact (mul_dvd_mul_iff_left (by norm_num : (9 : ℤ) ≠ 0)).mp hc
    have hn' : (3 : ℤ) ^ n ∣ c0 / 9 + h ^ ((a : ℕ) + u) * Yh (Ew τ) n h
        - h ^ ((b : ℕ) + v) * Yh (Ew τ') n h := by
      rw [add_sub_assoc]; exact hn
    rw [if_pos hn']
  · rw [if_neg hc]; split_ifs <;> norm_num

/-- **T3 block bound** (pointwise on the minus half, nonnegative weights). -/
theorem T3_block_le (P : ℕ → ℝ) (hP : ∀ a, 0 ≤ P a) (K n : ℕ) (a u b v : Fin K) {h : ℤ}
    (hh : h % 3 = 2) :
    ∑ τ : Fin n → Fin K, ∑ τ' : Fin n → Fin K, wt P τ * wt P τ' *
        col (Fin.cons a (Fin.cons u τ) : Fin (n + 1 + 1) → Fin K) (Fin.cons b (Fin.cons v τ')) h
      ≤ QH P K n h / 3 ^ n := by
  have hwt : ∀ τ : Fin n → Fin K, 0 ≤ wt P τ := fun τ => Finset.prod_nonneg (fun i _ => hP _)
  have h3 : ¬ (3 : ℤ) ∣ h := by omega
  have hu : ∀ k : ℕ, IsUnit ((h ^ k : ℤ) : ZMod (3 ^ n)) := fun k =>
    isUnit_cast (fun hd => h3 (Int.prime_three.dvd_of_dvd_pow hd)) n
  calc _ ≤ ∑ τ : Fin n → Fin K, ∑ τ' : Fin n → Fin K, wt P τ * wt P τ' *
          (if (3 : ℤ) ^ n ∣ (h ^ (a : ℕ) - h ^ (b : ℕ) + 3 * (h ^ ((a : ℕ) + u) - h ^ ((b : ℕ) + v))) / 9
            + h ^ ((a : ℕ) + u) * Yh (Ew τ) n h - h ^ ((b : ℕ) + v) * Yh (Ew τ') n h then 1 else 0) :=
        Finset.sum_le_sum (fun τ _ => Finset.sum_le_sum (fun τ' _ =>
          mul_le_mul_of_nonneg_left (col_T3_le a u b v τ τ' h) (mul_nonneg (hwt τ) (hwt τ'))))
    _ ≤ ∑ τ : Fin n → Fin K, ∑ τ' : Fin n → Fin K, wt P τ * wt P τ' *
          (if (3 : ℤ) ^ n ∣ Yh (Ew τ) n h - Yh (Ew τ') n h then 1 else 0) :=
        cs_affine n (wt P) (fun τ => Yh (Ew τ) n h) _ _ _ (hu _) (hu _)
    _ = QH P K n h / 3 ^ n := by
        unfold QH col Dh
        rw [mul_div_cancel_left₀ _ (by positivity)]

end BetCS
