/-
  ETao.lean — Workstream 0, director's orders (7) item 1: Tao's Lemma 1.12 (finite form).

  Tao's Syracuse series, reduced mod 3^n, only sees the first n letters:
      Syrac ≡ Σ_{i<n} 3^i · 2^{−(a_0 + … + a_i)}   (mod 3^n),
  computed here literally in ZMod (3^n) with 2^{−1} = (2 : ZMod (3^n))⁻¹ (`ser`).
  For letter weights P (any P : ℕ → ℝ; for Geom(1/2) take P a = [a ≠ 0]·2^{−a}) and letters a < K, the
  (truncated) law of the series mod 3^n is the sum over words
      lawK P K n x = Σ_{w : Fin n → Fin K} (Π_i P (w i)) · [ser n w = x].
  Theorem (`syr_eq_lawK`): syr K P n x = lawK P K n x for x < 3^n.
  So `syr` is exactly the word-sum law of Tao's series (no recursion is assumed: the recursion is proved).
-/
import PhaseEdgesQ
import Mathlib.Data.ZMod.Basic
import Mathlib.Algebra.BigOperators.Fin

open Finset

/-- A finite word, extended by 0 to a sequence. -/
def wext {n : ℕ} (w : Fin n → ℕ) (j : ℕ) : ℕ := if h : j < n then w ⟨j, h⟩ else 0

/-- Tao's Syracuse series mod 3^n: Σ_{i<n} 3^i · 2^{−(a_0+…+a_i)} in ZMod (3^n). -/
def ser (n : ℕ) (a : ℕ → ℕ) : ZMod (3 ^ n) :=
  ∑ i ∈ range n, (3 : ZMod (3 ^ n)) ^ i * ((2 : ZMod (3 ^ n))⁻¹) ^ (∑ j ∈ range (i + 1), a j)

/-- Law of the series mod 3^n with letters a < K weighted by P (product weights over words). -/
noncomputable def lawK (P : ℕ → ℝ) (K n x : ℕ) : ℝ :=
  ∑ w : Fin n → Fin K, (∏ i, P (w i)) *
    (if ser n (wext (fun i => (w i : ℕ))) = (x : ZMod (3 ^ n)) then 1 else 0)

theorem ext_cons_zero {n : ℕ} (a : ℕ) (w : Fin n → ℕ) : wext (Fin.cons a w : Fin (n + 1) → ℕ) 0 = a := by
  unfold wext
  rw [dif_pos (by omega)]
  rfl

theorem ext_cons_succ {n : ℕ} (a : ℕ) (w : Fin n → ℕ) (j : ℕ) :
    wext (Fin.cons a w : Fin (n + 1) → ℕ) (j + 1) = wext w j := by
  unfold wext
  by_cases h : j < n
  · rw [dif_pos (by omega), dif_pos h]
    exact Fin.cons_succ (α := fun _ => ℕ) a w ⟨j, h⟩
  · rw [dif_neg (by omega), dif_neg h]

theorem two_mul_inv (m : ℕ) : (2 : ZMod (3 ^ m)) * (2 : ZMod (3 ^ m))⁻¹ = 1 := by
  have hc : Nat.Coprime 2 (3 ^ m) := Nat.Coprime.pow_right _ (by decide)
  have := ZMod.coe_mul_inv_eq_one 2 hc
  simpa using this

/-- Horner step: Syrac = 2^{−a}(1 + 3·Syrac′), first in ZMod (3^(n+1)). -/
theorem ser_cons (n a : ℕ) (w : Fin n → ℕ) :
    ser (n + 1) (wext (Fin.cons a w : Fin (n + 1) → ℕ)) =
      ((2 : ZMod (3 ^ (n + 1)))⁻¹) ^ a * (1 + 3 * ∑ i ∈ range n, (3 : ZMod (3 ^ (n + 1))) ^ i *
        ((2 : ZMod (3 ^ (n + 1)))⁻¹) ^ (∑ j ∈ range (i + 1), wext w j)) := by
  unfold ser
  rw [sum_range_succ']
  have hS : ∀ i, ∑ j ∈ range (i + 1 + 1), wext (Fin.cons a w : Fin (n + 1) → ℕ) j =
      (∑ j ∈ range (i + 1), wext w j) + a := by
    intro i
    rw [sum_range_succ']
    simp only [ext_cons_succ, ext_cons_zero]
  simp only [hS, zero_add, sum_range_one, ext_cons_zero, pow_zero, one_mul]
  rw [add_comm (∑ i ∈ range n, _), mul_add, mul_one]
  congr 1
  rw [Finset.mul_sum (range n), Finset.mul_sum (range n)]
  refine sum_congr rfl (fun i _ => ?_)
  rw [pow_add, pow_succ]
  ring

/-- The reduction map ZMod (3^(n+1)) → ZMod (3^n). -/
def red (n : ℕ) : ZMod (3 ^ (n + 1)) →+* ZMod (3 ^ n) :=
  ZMod.castHom (pow_dvd_pow 3 (Nat.le_succ n)) (ZMod (3 ^ n))

theorem red_inv_two (n : ℕ) : red n ((2 : ZMod (3 ^ (n + 1)))⁻¹) = (2 : ZMod (3 ^ n))⁻¹ := by
  symm
  apply ZMod.inv_eq_of_mul_eq_one
  have h := congrArg (red n) (two_mul_inv (n + 1))
  rw [map_mul, map_one, map_ofNat] at h
  exact h

theorem red_ser (n : ℕ) (w : Fin n → ℕ) :
    red n (∑ i ∈ range n, (3 : ZMod (3 ^ (n + 1))) ^ i *
        ((2 : ZMod (3 ^ (n + 1)))⁻¹) ^ (∑ j ∈ range (i + 1), wext w j)) = ser n (wext w) := by
  simp only [map_sum, map_mul, map_pow, map_ofNat, red_inv_two]
  rfl

theorem three_mul_mod (n m : ℕ) : 3 * m % 3 ^ (n + 1) = 3 * (m % 3 ^ n) % 3 ^ (n + 1) := by
  have hlt : 3 * (m % 3 ^ n) < 3 * 3 ^ n := by
    have := Nat.mod_lt m (show 0 < 3 ^ n by positivity)
    omega
  rw [pow_succ', Nat.mul_mod_mul_left, Nat.mod_eq_of_lt hlt]

/-- 3·u only depends on u mod 3^n. -/
theorem three_mul_red (n : ℕ) (u : ZMod (3 ^ (n + 1))) :
    3 * u = 3 * (((red n u).val : ℕ) : ZMod (3 ^ (n + 1))) := by
  have : NeZero (3 ^ (n + 1)) := ⟨by positivity⟩
  have : NeZero (3 ^ n) := ⟨by positivity⟩
  conv_lhs => rw [← ZMod.natCast_zmod_val u]
  have hr : red n u = ((u.val : ℕ) : ZMod (3 ^ n)) := by
    conv_lhs => rw [← ZMod.natCast_zmod_val u]
    exact map_natCast _ _
  rw [hr, ZMod.val_natCast]
  have h1 : (3 : ZMod (3 ^ (n + 1))) * (u.val : ZMod (3 ^ (n + 1))) = ((3 * u.val : ℕ) : ZMod (3 ^ (n + 1))) := by
    push_cast; ring
  have h2 : (3 : ZMod (3 ^ (n + 1))) * ((u.val % 3 ^ n : ℕ) : ZMod (3 ^ (n + 1))) =
      ((3 * (u.val % 3 ^ n) : ℕ) : ZMod (3 ^ (n + 1))) := by
    push_cast; ring
  rw [h1, h2, ZMod.natCast_eq_natCast_iff']
  exact three_mul_mod n u.val

/-- The indicator of the event {series ≡ x} after splitting off the first letter. -/
theorem ser_cons_eq_iff (n a x : ℕ) (w : Fin n → ℕ) :
    ser (n + 1) (wext (Fin.cons a w : Fin (n + 1) → ℕ)) = (x : ZMod (3 ^ (n + 1))) ↔
      (2 ^ a * x % 3 ^ (n + 1) % 3 = 1 ∧
        ser n (wext w) = ((2 ^ a * x % 3 ^ (n + 1) / 3 : ℕ) : ZMod (3 ^ n))) := by
  have : NeZero (3 ^ (n + 1)) := ⟨by positivity⟩
  have : NeZero (3 ^ n) := ⟨by positivity⟩
  set v := ser n (wext w) with hv
  set t := 2 ^ a * x % 3 ^ (n + 1) with ht
  have hvlt : v.val < 3 ^ n := ZMod.val_lt v
  have htlt : t < 3 ^ (n + 1) := Nat.mod_lt _ (by positivity)
  have h3 : 3 ^ (n + 1) = 3 * 3 ^ n := pow_succ' 3 n
  rw [ser_cons, three_mul_red, red_ser, ← hv]
  -- inv2^a * z = x  ↔  z = 2^a * x
  have hunit : (2 : ZMod (3 ^ (n + 1))) ^ a * ((2 : ZMod (3 ^ (n + 1)))⁻¹) ^ a = 1 := by
    rw [← mul_pow, two_mul_inv, one_pow]
  have key : ((2 : ZMod (3 ^ (n + 1)))⁻¹) ^ a * (1 + 3 * ((v.val : ℕ) : ZMod (3 ^ (n + 1)))) =
      (x : ZMod (3 ^ (n + 1))) ↔ 1 + 3 * v.val = t := by
    constructor
    · intro h
      have h' : (((1 + 3 * v.val : ℕ)) : ZMod (3 ^ (n + 1))) = ((2 ^ a * x : ℕ) : ZMod (3 ^ (n + 1))) := by
        push_cast
        rw [← h, ← mul_assoc, hunit, one_mul]
      rw [ZMod.natCast_eq_natCast_iff', ← ht] at h'
      rwa [Nat.mod_eq_of_lt (by omega)] at h'
    · intro h
      have h' : (((1 + 3 * v.val : ℕ)) : ZMod (3 ^ (n + 1))) = ((2 ^ a * x : ℕ) : ZMod (3 ^ (n + 1))) := by
        rw [ZMod.natCast_eq_natCast_iff', ← ht, Nat.mod_eq_of_lt (by omega), h]
      push_cast at h'
      rw [h', ← mul_assoc, mul_comm (((2 : ZMod (3 ^ (n + 1)))⁻¹) ^ a), hunit, one_mul]
  rw [key]
  have hval : v = ((t / 3 : ℕ) : ZMod (3 ^ n)) ↔ v.val = t / 3 := by
    constructor
    · intro h; rw [h, ZMod.val_natCast, Nat.mod_eq_of_lt (by omega)]
    · intro h; rw [← h, ZMod.natCast_zmod_val]
  rw [hval]
  omega

theorem cons_coe {n K : ℕ} (a : Fin K) (w : Fin n → Fin K) :
    (fun i => ((Fin.cons a w : Fin (n + 1) → Fin K) i : ℕ)) = (Fin.cons (a : ℕ) (fun i => (w i : ℕ)) : Fin (n + 1) → ℕ) := by
  funext i
  refine Fin.cases ?_ (fun j => ?_) i <;> simp

/-- **Tao's Lemma 1.12 (finite form), for arbitrary letter weights.** The `syr` recursion computes the law of
    the Syracuse series mod 3^n with independent letters a < K of weights P. -/
theorem syr_eq_lawK (P : ℕ → ℝ) (K : ℕ) : ∀ n x, x < 3 ^ n → syr K P n x = lawK P K n x
  | 0, x => by
    intro hx
    have hx0 : x = 0 := by simpa using hx
    subst hx0
    simp [syr, lawK, ser]
  | n + 1, x => by
    intro _
    -- split each word as (first letter, rest)
    have hsplit : lawK P K (n + 1) x = ∑ a : Fin K, ∑ w : Fin n → Fin K,
        (P a * ∏ i, P (w i)) * (if ser (n + 1) (wext (Fin.cons (a : ℕ) (fun i => (w i : ℕ)) : Fin (n + 1) → ℕ))
          = (x : ZMod (3 ^ (n + 1))) then 1 else 0) := by
      unfold lawK
      rw [← Fintype.sum_prod_type']
      refine (Fintype.sum_equiv (Fin.consEquiv fun _ => Fin K) _ _ (fun p => ?_)).symm
      simp only [Fin.consEquiv_apply]
      rw [Fin.prod_univ_succ, cons_coe]
      simp only [Fin.cons_zero, Fin.cons_succ]
    rw [hsplit]
    simp only [ser_cons_eq_iff]
    have hinner : ∀ a : Fin K, ∑ w : Fin n → Fin K, (P a * ∏ i, P (w i)) *
        (if (2 ^ (a : ℕ) * x % 3 ^ (n + 1) % 3 = 1 ∧ ser n (wext (fun i => (w i : ℕ))) =
          ((2 ^ (a : ℕ) * x % 3 ^ (n + 1) / 3 : ℕ) : ZMod (3 ^ n))) then 1 else 0) =
        if 2 ^ (a : ℕ) * x % 3 ^ (n + 1) % 3 = 1 then
          P a * syr K P n (2 ^ (a : ℕ) * x % 3 ^ (n + 1) / 3) else 0 := by
      intro a
      have hlt : 2 ^ (a : ℕ) * x % 3 ^ (n + 1) / 3 < 3 ^ n := by
        have := Nat.mod_lt (2 ^ (a : ℕ) * x) (show 0 < 3 ^ (n + 1) by positivity)
        rw [pow_succ'] at this
        omega
      split_ifs with hA
      · rw [syr_eq_lawK P K n _ hlt]
        unfold lawK
        rw [mul_sum]
        refine sum_congr rfl (fun w _ => ?_)
        simp only [hA, true_and]
        ring
      · refine sum_eq_zero (fun w _ => ?_)
        rw [if_neg (fun h => hA h.1), mul_zero]
    rw [sum_congr rfl (fun a _ => hinner a)]
    simp only [syr]
    rw [sum_filter]
    exact (Fin.sum_univ_eq_sum_range (fun a => if 2 ^ a * x % 3 ^ (n + 1) % 3 = 1 then
      P a * syr K P n (2 ^ a * x % 3 ^ (n + 1) / 3) else 0) K).symm

#print axioms syr_eq_lawK
