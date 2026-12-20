import BetT1

/-!
# Bet 2′, T1 exact count (night loop N4; audit narrowing (a) of `BetT1`)

`BetT1.T1_card_le_one` gives *at most one* root of the collision function mod 3^k on the minus half.
Here: *exactly one* (k ≥ 1). On the residues 0 ≤ x < 3^k with x ≡ 2 (mod 3), the map
x ↦ D(x) mod 3^k is injective (T1 factorisation with unit quotient) and lands in the residues ≡ 0
(mod 3) (first letters of equal parity cancel mod 3). Both sets have 3^(k−1) elements, so the map is a
bijection and 0 is hit exactly once.
-/

open Finset BetT1

namespace BetT1Count

/-- Equal first-letter parity ⇒ the collision function vanishes mod 3 on the minus half. -/
theorem three_dvd_D (E F : ℕ → ℕ) (n : ℕ) (hpar : E 0 % 2 = F 0 % 2) {h : ℤ} (hh : h % 3 = 2) :
    (3 : ℤ) ∣ Dh E F (n + 1) h := by
  have key : ((Dh E F (n + 1) h : ℤ) : ZMod 3) = 0 := by
    unfold Dh Yh
    rw [Finset.sum_range_succ', Finset.sum_range_succ']
    push_cast
    rw [cast_minus_half hh]
    simp only [pow_succ, three_zmod, mul_zero, zero_mul, Finset.sum_const_zero, zero_add,
      one_mul]
    rw [neg_one_pow_eq_pow_mod_two (n := E 0), neg_one_pow_eq_pow_mod_two (n := F 0), hpar,
      sub_self]
  exact_mod_cast (ZMod.intCast_zmod_eq_zero_iff_dvd _ 3).mp key

/-- Residue map `x ↦ D(x) mod 3^k` as a natural number. -/
def resD (E F : ℕ → ℕ) (n k : ℕ) (x : ℕ) : ℕ := ((Dh E F (n + 1) x) % (3 : ℤ) ^ k).toNat

theorem resD_cast (E F : ℕ → ℕ) (n k x : ℕ) :
    ((resD E F n k x : ℕ) : ℤ) = (Dh E F (n + 1) x) % (3 : ℤ) ^ k := by
  unfold resD
  exact Int.toNat_of_nonneg (Int.emod_nonneg _ (by positivity))

theorem T1_card_eq_one (E F : ℕ → ℕ) (n k : ℕ) (hk : 1 ≤ k) (hpar : E 0 % 2 = F 0 % 2)
    (h3 : ¬ (3 : ℤ) ∣ ((E 0 : ℤ) - F 0)) :
    ((Finset.range (3 ^ k)).filter
      (fun x : ℕ => (x : ℤ) % 3 = 2 ∧ (3 : ℤ) ^ k ∣ Dh E F (n + 1) x)).card = 1 := by
  set S := (Finset.range (3 ^ k)).filter (fun x : ℕ => (x : ℤ) % 3 = 2) with hSdef
  set T := (Finset.range (3 ^ k)).filter (fun y : ℕ => (y : ℤ) % 3 = 0) with hTdef
  have hpos : (0 : ℤ) < 3 ^ k := by positivity
  have h3k : (3 : ℤ) ∣ 3 ^ k := dvd_pow_self 3 (by omega)
  have h3kN : (3 ^ k) % 3 = 0 := Nat.mod_eq_zero_of_dvd (dvd_pow_self 3 (by omega))
  -- the residue map sends S into T
  have hmaps : ∀ x ∈ S, resD E F n k x ∈ T := by
    intro x hx
    simp only [hSdef, Finset.mem_filter, Finset.mem_range] at hx
    simp only [hTdef, Finset.mem_filter, Finset.mem_range]
    have hc := resD_cast E F n k x
    constructor
    · have : ((resD E F n k x : ℕ) : ℤ) < 3 ^ k := hc ▸ Int.emod_lt_of_pos _ hpos
      exact_mod_cast this
    · rw [hc, Int.emod_emod_of_dvd _ h3k]
      exact Int.emod_eq_zero_of_dvd (three_dvd_D E F n hpar hx.2)
  -- injective on S
  have hinj : Set.InjOn (resD E F n k) S := by
    intro x hx y hy hxy
    simp only [hSdef, Finset.coe_filter, Finset.mem_range, Set.mem_ofPred_eq] at hx hy
    have hmod : (Dh E F (n + 1) x) % (3 : ℤ) ^ k = (Dh E F (n + 1) y) % (3 : ℤ) ^ k := by
      rw [← resD_cast, ← resD_cast, hxy]
    have hdv : (3 : ℤ) ^ k ∣ Dh E F (n + 1) x - Dh E F (n + 1) y :=
      Int.ModEq.dvd (show _ ≡ _ [ZMOD _] from hmod.symm)
    obtain ⟨hU, hU3⟩ := T1_factor E F n hpar h3 hx.2 hy.2
    have hd := root_unique_of_factor (D := fun t => Dh E F (n + 1) t - Dh E F (n + 1) y)
      (h := x) (h' := y) k
      (by show (Dh E F (n + 1) x - Dh E F (n + 1) y) - (Dh E F (n + 1) y - Dh E F (n + 1) y)
            = ((x : ℤ) - y) * Uq E F (n + 1) x y
          rw [← hU]; ring) hU3 hdv
      (by show (3 : ℤ) ^ k ∣ Dh E F (n + 1) y - Dh E F (n + 1) y
          rw [sub_self]; exact dvd_zero _)
    have hx3 : (x : ℤ) < 3 ^ k := by exact_mod_cast hx.1
    have hy3 : (y : ℤ) < 3 ^ k := by exact_mod_cast hy.1
    have hx0 := Int.natCast_nonneg x
    have hy0 := Int.natCast_nonneg y
    have habs : |(x : ℤ) - y| < (3 : ℤ) ^ k := abs_sub_lt_iff.mpr ⟨(by linarith), (by linarith)⟩
    have h0 := Int.eq_zero_of_abs_lt_dvd hd habs
    have hxy' : (x : ℤ) = y := by linarith
    exact_mod_cast hxy'
  -- |T| ≤ |S| via y ↦ y + 2
  have hTS : T.card ≤ S.card := by
    apply Finset.card_le_card_of_injOn (fun y => y + 2)
    · intro y hy
      simp only [hTdef, Finset.coe_filter, Finset.mem_range, Set.mem_ofPred_eq] at hy
      simp only [hSdef, Finset.coe_filter, Finset.mem_range, Set.mem_ofPred_eq]
      obtain ⟨hy1, hy2⟩ := hy
      have hy2' : y % 3 = 0 := by omega
      constructor
      · omega
      · push_cast; omega
    · intro a _ b _ hab; simpa using hab
  -- so the image of S is all of T, and 0 ∈ T is hit
  have himg : S.image (resD E F n k) = T := by
    apply Finset.eq_of_subset_of_card_le
    · intro z hz
      obtain ⟨x, hx, rfl⟩ := Finset.mem_image.mp hz
      exact hmaps x hx
    · rw [Finset.card_image_of_injOn hinj]; exact hTS
  have h0T : (0 : ℕ) ∈ T := by
    simp only [hTdef, Finset.mem_filter, Finset.mem_range]
    exact ⟨by positivity, by norm_num⟩
  rw [← himg] at h0T
  obtain ⟨x, hx, hx0⟩ := Finset.mem_image.mp h0T
  have hxS := hx
  simp only [hSdef, Finset.mem_filter, Finset.mem_range] at hxS
  have hroot : (3 : ℤ) ^ k ∣ Dh E F (n + 1) x := by
    have := resD_cast E F n k x
    rw [hx0] at this
    exact Int.dvd_of_emod_eq_zero this.symm
  have hmem : x ∈ (Finset.range (3 ^ k)).filter
      (fun x : ℕ => (x : ℤ) % 3 = 2 ∧ (3 : ℤ) ^ k ∣ Dh E F (n + 1) x) := by
    simp only [Finset.mem_filter, Finset.mem_range]
    exact ⟨hxS.1, hxS.2, hroot⟩
  have hle := T1_card_le_one E F n k hpar h3
  have hpos' := Finset.card_pos.mpr ⟨x, hmem⟩
  omega

end BetT1Count
