/-
  EQexp.lean — E-chain lemmas E4g (Q-expansion) and E6g (ball Cauchy–Schwarz), generic letter weights.
  (paper/workstream0.md, "Generic form", director's orders (6).)

  Branch pieces at level n+1:  g a x := [2^a x mod 3^(n+1) ≡ 1 mod 3] · P a · syr L P n ((2^a x mod 3^(n+1))/3),
  so syr L P (n+1) x = Σ_{a<L} g a x.
  Qm L P n := 3^n Σ_{x<3^n} (syr L P n x)²            (normalized L² mass of the law mod 3^n),
  Xc L P n := 3^(n+1) Σ_{x<3^(n+1)} ((Σ_a g a x)² − Σ_a (g a x)²)   (off-diagonal cross term).
  E4g:  Qm L P (n+1) = 3·(Σ_{a<L} P a²)·Qm L P n + Xc L P n,  and Xc ≥ 0 for P ≥ 0.
  E6g:  if S ⊆ [0,L) are letters of one parity with P a ≥ p > 0 on S and Σ_{a<L} P a = 1, then
        |S|² ≤ |S|·Qm L P n + Xc L P n / (3 p²).
-/
import PhaseEdgesQ
import Mathlib.Tactic.FieldSimp
import Mathlib.Algebra.Order.Field.Basic

open Finset

/-- Branch piece of letter a at level n+1. -/
noncomputable def gbr (L : ℕ) (P : ℕ → ℝ) (n a x : ℕ) : ℝ :=
  if 2 ^ a * x % 3 ^ (n + 1) % 3 = 1 then P a * syr L P n (2 ^ a * x % 3 ^ (n + 1) / 3) else 0

noncomputable def Qm (L : ℕ) (P : ℕ → ℝ) (n : ℕ) : ℝ := 3 ^ n * ∑ x ∈ range (3 ^ n), (syr L P n x) ^ 2

/-- E_S(v) = (Σ_S v)² − Σ_S v²: the off-diagonal part of a square of a sum. -/
noncomputable def offd {ι : Type*} (S : Finset ι) (v : ι → ℝ) : ℝ := (∑ a ∈ S, v a) ^ 2 - ∑ a ∈ S, v a ^ 2

noncomputable def Xc (L : ℕ) (P : ℕ → ℝ) (n : ℕ) : ℝ :=
  3 ^ (n + 1) * ∑ x ∈ range (3 ^ (n + 1)), offd (range L) (fun a => gbr L P n a x)

theorem syr_succ_eq (L : ℕ) (P : ℕ → ℝ) (n x : ℕ) : syr L P (n + 1) x = ∑ a ∈ range L, gbr L P n a x := by
  simp only [syr, gbr]
  rw [sum_filter]

theorem gbr_nonneg (L : ℕ) (P : ℕ → ℝ) (hP : ∀ a, 0 ≤ P a) (n a x : ℕ) : 0 ≤ gbr L P n a x := by
  unfold gbr
  split_ifs
  · exact mul_nonneg (hP a) (syr_nonneg L P hP n _)
  · exact le_refl 0

/-! ### Elementary facts about offd -/

theorem offd_eq {ι : Type*} (S : Finset ι) (v : ι → ℝ) :
    offd S v = ∑ a ∈ S, v a * (∑ b ∈ S, v b - v a) := by
  unfold offd
  simp only [mul_sub, sum_sub_distrib, ← sum_mul, sq]

theorem offd_nonneg {ι : Type*} [DecidableEq ι] (S : Finset ι) (v : ι → ℝ) (hv : ∀ a ∈ S, 0 ≤ v a) :
    0 ≤ offd S v := by
  have := sum_pow_le_pow_sum S v hv 2 (by norm_num)
  unfold offd; linarith

/-- Σ_S v − v a = Σ_{S \ {a}} v. -/
theorem sum_sub_self {ι : Type*} [DecidableEq ι] (S : Finset ι) (v : ι → ℝ) (a : ι) (ha : a ∈ S) :
    ∑ b ∈ S, v b - v a = ∑ b ∈ S.erase a, v b := by
  rw [← add_sum_erase S v ha]; ring

/-- Monotone in the vector (coordinatewise, nonnegative). -/
theorem offd_mono {ι : Type*} [DecidableEq ι] (S : Finset ι) (v w : ι → ℝ)
    (h0 : ∀ a ∈ S, 0 ≤ v a) (h1 : ∀ a ∈ S, v a ≤ w a) : offd S v ≤ offd S w := by
  rw [offd_eq, offd_eq]
  refine sum_le_sum (fun a ha => ?_)
  rw [sum_sub_self S v a ha, sum_sub_self S w a ha]
  have hs : ∑ b ∈ S.erase a, v b ≤ ∑ b ∈ S.erase a, w b :=
    sum_le_sum (fun b hb => h1 b (mem_of_mem_erase hb))
  have hs0 : 0 ≤ ∑ b ∈ S.erase a, v b := sum_nonneg (fun b hb => h0 b (mem_of_mem_erase hb))
  exact mul_le_mul (h1 a ha) hs hs0 (le_trans (h0 a ha) (h1 a ha))

/-- Homogeneous of degree 2. -/
theorem offd_smul {ι : Type*} (S : Finset ι) (v : ι → ℝ) (c : ℝ) :
    offd S (fun a => c * v a) = c ^ 2 * offd S v := by
  unfold offd
  rw [← mul_sum]
  simp_rw [mul_pow]
  rw [← mul_sum]
  ring

/-- Monotone in the index set (nonnegative vector). -/
theorem offd_subset {ι : Type*} [DecidableEq ι] (S T : Finset ι) (hST : S ⊆ T) (v : ι → ℝ)
    (hv : ∀ a ∈ T, 0 ≤ v a) : offd S v ≤ offd T v := by
  rw [offd_eq, offd_eq]
  have hsum : ∑ b ∈ S, v b ≤ ∑ b ∈ T, v b :=
    sum_le_sum_of_subset_of_nonneg hST (fun b hb _ => hv b hb)
  calc ∑ a ∈ S, v a * (∑ b ∈ S, v b - v a)
      ≤ ∑ a ∈ S, v a * (∑ b ∈ T, v b - v a) :=
        sum_le_sum (fun a ha => mul_le_mul_of_nonneg_left (by linarith) (hv a (hST ha)))
    _ ≤ ∑ a ∈ T, v a * (∑ b ∈ T, v b - v a) := by
        refine sum_le_sum_of_subset_of_nonneg hST (fun a ha _ => ?_)
        rw [sum_sub_self T v a ha]
        exact mul_nonneg (hv a ha) (sum_nonneg (fun b hb => hv b (mem_of_mem_erase hb)))

/-! ### E4g: the Q-expansion -/

/-- Σ_x (g a x)² = P a² · Σ_y syr_n(y)²  (branch maps are bijective). -/
theorem gbr_sq_sum (L : ℕ) (P : ℕ → ℝ) (n a : ℕ) :
    ∑ x ∈ range (3 ^ (n + 1)), (gbr L P n a x) ^ 2 = P a ^ 2 * ∑ y ∈ range (3 ^ n), (syr L P n y) ^ 2 := by
  have h := branch_sum n a (fun y => P a ^ 2 * (syr L P n y) ^ 2)
  rw [mul_sum, ← h, sum_filter]
  refine sum_congr rfl (fun x _ => ?_)
  unfold gbr
  split_ifs <;> ring

/-- E4g. -/
theorem Q_expansion (L : ℕ) (P : ℕ → ℝ) (n : ℕ) :
    Qm L P (n + 1) = 3 * (∑ a ∈ range L, P a ^ 2) * Qm L P n + Xc L P n := by
  have hdiag : ∑ x ∈ range (3 ^ (n + 1)), ∑ a ∈ range L, (gbr L P n a x) ^ 2 =
      (∑ a ∈ range L, P a ^ 2) * ∑ y ∈ range (3 ^ n), (syr L P n y) ^ 2 := by
    rw [sum_comm, sum_mul]
    exact sum_congr rfl (fun a _ => gbr_sq_sum L P n a)
  unfold Qm Xc offd
  simp_rw [syr_succ_eq]
  rw [sum_sub_distrib, hdiag, pow_succ]
  ring

theorem Xc_nonneg (L : ℕ) (P : ℕ → ℝ) (hP : ∀ a, 0 ≤ P a) (n : ℕ) : 0 ≤ Xc L P n := by
  unfold Xc
  exact mul_nonneg (by positivity)
    (sum_nonneg (fun x _ => offd_nonneg _ _ (fun a _ => gbr_nonneg L P hP n a x)))

/-! ### E6g: Cauchy–Schwarz on the ball of one parity -/

theorem two_pow_mod_three (a : ℕ) : 2 ^ a % 3 = if a % 2 = 0 then 1 else 2 := by
  induction a with
  | zero => simp
  | succ a ih =>
    rw [pow_succ, Nat.mul_mod, ih]
    split_ifs with h1 h2 h2 <;> omega

/-- Validity at level n+1 depends only on x mod 3 and the parity of a. -/
theorem valid_iff_parity (n a b x : ℕ) (hab : a % 2 = b % 2) :
    (2 ^ a * x % 3 ^ (n + 1) % 3 = 1) ↔ (2 ^ b * x % 3 ^ (n + 1) % 3 = 1) := by
  have h3 : (3 : ℕ) ∣ 3 ^ (n + 1) := dvd_pow_self 3 (by omega)
  rw [Nat.mod_mod_of_dvd _ h3, Nat.mod_mod_of_dvd _ h3, Nat.mul_mod, Nat.mul_mod (2 ^ b),
    two_pow_mod_three a, two_pow_mod_three b, hab]

/-- Each branch piece has mass P a (when the law has mass 1). -/
theorem gbr_mass (L : ℕ) (P : ℕ → ℝ) (hmass : ∑ a ∈ range L, P a = 1) (n a : ℕ) :
    ∑ x ∈ range (3 ^ (n + 1)), gbr L P n a x = P a := by
  have h := branch_sum n a (fun y => P a * syr L P n y)
  rw [← mul_sum (range (3 ^ n)), syr_mass, hmass, one_pow, mul_one] at h
  rw [← h, sum_filter]
  refine sum_congr rfl (fun x _ => ?_)
  unfold gbr
  split_ifs <;> rfl

/-- The valid set of one letter has exactly 3^n elements. -/
theorem valid_card (n a : ℕ) :
    ∑ x ∈ range (3 ^ (n + 1)), (if 2 ^ a * x % 3 ^ (n + 1) % 3 = 1 then (1 : ℝ) else 0) = 3 ^ n := by
  have h := branch_sum n a (fun _ => (1 : ℝ))
  simp only [sum_const, card_range, nsmul_eq_mul, mul_one] at h
  rw [← sum_filter, sum_const, nsmul_eq_mul, mul_one, h]
  push_cast; rfl

/-- E6g. -/
theorem ball_cauchy_schwarz (L : ℕ) (P : ℕ → ℝ) (hP : ∀ a, 0 ≤ P a) (hmass : ∑ a ∈ range L, P a = 1)
    (n : ℕ) (S : Finset ℕ) (hS : S ⊆ range L) (r : ℕ) (hpar : ∀ a ∈ S, a % 2 = r)
    (p : ℝ) (hp : 0 < p) (hpS : ∀ a ∈ S, p ≤ P a) :
    (S.card : ℝ) ^ 2 ≤ S.card * Qm L P n + Xc L P n / (3 * p ^ 2) := by
  rcases S.eq_empty_or_nonempty with hSe | ⟨a0, ha0⟩
  · subst hSe
    simp only [card_empty, Nat.cast_zero, zero_pow two_ne_zero, zero_mul, zero_add]
    exact div_nonneg (Xc_nonneg L P hP n) (by positivity)
  -- normalized pieces h_a = g_a / P a and their sum H
  set H : ℕ → ℝ := fun x => ∑ a ∈ S, (P a)⁻¹ * gbr L P n a x with hH
  set B : ℕ → ℝ := fun x => if 2 ^ a0 * x % 3 ^ (n + 1) % 3 = 1 then (1 : ℝ) else 0 with hB
  have hPpos : ∀ a ∈ S, 0 < P a := fun a ha => lt_of_lt_of_le hp (hpS a ha)
  -- H vanishes off the ball of a0
  have hHB : ∀ x, B x * H x = H x := by
    intro x
    simp only [hB, hH]
    split_ifs with hv
    · ring
    · rw [zero_mul]; symm
      refine sum_eq_zero (fun a ha => ?_)
      have hva : ¬ (2 ^ a * x % 3 ^ (n + 1) % 3 = 1) := by
        rwa [valid_iff_parity n a a0 x (by rw [hpar a ha, hpar a0 ha0])]
      rw [gbr, if_neg hva, mul_zero]
  -- total mass of H is |S|
  have hmassH : ∑ x ∈ range (3 ^ (n + 1)), H x = S.card := by
    simp only [hH]
    rw [sum_comm]
    have : ∀ a ∈ S, ∑ x ∈ range (3 ^ (n + 1)), (P a)⁻¹ * gbr L P n a x = 1 := by
      intro a ha
      rw [← mul_sum, gbr_mass L P hmass n a, inv_mul_cancel₀ (hPpos a ha).ne']
    rw [sum_congr rfl this, sum_const, nsmul_eq_mul, mul_one]
  -- Cauchy–Schwarz with the ball indicator
  have hCS := sum_mul_sq_le_sq_mul_sq (range (3 ^ (n + 1))) B H
  have hBsq : ∑ x ∈ range (3 ^ (n + 1)), B x ^ 2 = 3 ^ n := by
    rw [← valid_card n a0]
    refine sum_congr rfl (fun x _ => ?_)
    simp only [hB]; split_ifs <;> norm_num
  simp_rw [hHB] at hCS
  rw [hmassH, hBsq] at hCS
  -- Σ H² = |S| Σ syr² + Σ offd(S, h)
  have hHsq : ∀ x, H x ^ 2 = ∑ a ∈ S, ((P a)⁻¹ * gbr L P n a x) ^ 2 +
      offd S (fun a => (P a)⁻¹ * gbr L P n a x) := by
    intro x; simp only [hH, offd]; ring
  have hdiagS : ∑ x ∈ range (3 ^ (n + 1)), ∑ a ∈ S, ((P a)⁻¹ * gbr L P n a x) ^ 2 =
      S.card * ∑ y ∈ range (3 ^ n), (syr L P n y) ^ 2 := by
    rw [sum_comm]
    have : ∀ a ∈ S, ∑ x ∈ range (3 ^ (n + 1)), ((P a)⁻¹ * gbr L P n a x) ^ 2 =
        ∑ y ∈ range (3 ^ n), (syr L P n y) ^ 2 := by
      intro a ha
      simp_rw [mul_pow]
      rw [← mul_sum, gbr_sq_sum, ← mul_assoc, ← mul_pow, inv_mul_cancel₀ (hPpos a ha).ne', one_pow, one_mul]
    rw [sum_congr rfl this, sum_const, nsmul_eq_mul]
  -- off-diagonal of the normalized pieces ≤ p⁻² · full off-diagonal
  have hoff : ∀ x, offd S (fun a => (P a)⁻¹ * gbr L P n a x) ≤
      (p⁻¹) ^ 2 * offd (range L) (fun a => gbr L P n a x) := by
    intro x
    calc offd S (fun a => (P a)⁻¹ * gbr L P n a x)
        ≤ offd S (fun a => p⁻¹ * gbr L P n a x) := by
          refine offd_mono S _ _ (fun a ha => mul_nonneg (inv_nonneg.mpr (hPpos a ha).le)
            (gbr_nonneg L P hP n a x)) (fun a ha => ?_)
          exact mul_le_mul_of_nonneg_right (inv_anti₀ hp (hpS a ha))
            (gbr_nonneg L P hP n a x)
      _ = (p⁻¹) ^ 2 * offd S (fun a => gbr L P n a x) := offd_smul S _ _
      _ ≤ (p⁻¹) ^ 2 * offd (range L) (fun a => gbr L P n a x) := by
          refine mul_le_mul_of_nonneg_left ?_ (by positivity)
          exact offd_subset S (range L) hS _ (fun a _ => gbr_nonneg L P hP n a x)
  have hsumH : ∑ x ∈ range (3 ^ (n + 1)), H x ^ 2 ≤
      S.card * ∑ y ∈ range (3 ^ n), (syr L P n y) ^ 2 +
        (p⁻¹) ^ 2 * ∑ x ∈ range (3 ^ (n + 1)), offd (range L) (fun a => gbr L P n a x) := by
    simp_rw [hHsq]
    rw [sum_add_distrib, hdiagS]
    exact add_le_add le_rfl (le_of_le_of_eq (sum_le_sum (fun x _ => hoff x)) (mul_sum _ _ _).symm)
  -- assemble: |S|² ≤ 3^n Σ H² ≤ |S| Qm + Xc/(3p²)
  have h3n : (0 : ℝ) ≤ 3 ^ n := by positivity
  have key := le_trans hCS (mul_le_mul_of_nonneg_left hsumH h3n)
  set A := ∑ y ∈ range (3 ^ n), (syr L P n y) ^ 2 with hA
  set Bs := ∑ x ∈ range (3 ^ (n + 1)), offd (range L) (fun a => gbr L P n a x) with hBs
  have hQ : Qm L P n = 3 ^ n * A := rfl
  have hX : Xc L P n = 3 ^ (n + 1) * Bs := rfl
  rw [hQ, hX]
  have hp0 : p ≠ 0 := hp.ne'
  have e : (S.card : ℝ) * (3 ^ n * A) + 3 ^ (n + 1) * Bs / (3 * p ^ 2) =
      3 ^ n * (S.card * A + p⁻¹ ^ 2 * Bs) := by
    rw [pow_succ]; field_simp
  rw [e]; exact key

#print axioms Q_expansion
#print axioms Xc_nonneg
#print axioms ball_cauchy_schwarz
