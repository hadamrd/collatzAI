import BetPlancherel

/-!
# The discrete-log bijection: `C_plancherel` without hypotheses

`4` has multiplicative order `3^n` in `ZMod 3^{n+1}` (`order_four`, from `4^{3^m} = 1 + 3^{m+1}u`, `u ≡ 1 mod 3`).
Hence `j ↦ 4^j` maps `[0, 3^n)` bijectively onto the residues `≡ 1 mod 3`, and the discrete log
`ι(y) := log₄(1+3y) ∈ ZMod 3^n` is a bijection of `[0, 3^n)` onto `ZMod 3^n` that turns the twist
`T_c` of `BetPoissonElem` into the shift by `c·log₄(g²)` for `g ≡ 2 mod 3` (`exists_iota`).
`C_plancherel_dlog`: the per-lag Plancherel identity for `C_n(c)` with `ι` the discrete log, unconditionally.
-/

open Finset ZMod

namespace BetDlog

/-- `4^{3^m} = 1 + 3^{m+1}·u` with `u ≡ 1 mod 3`. -/
theorem four_pow_three_pow (m : ℕ) : ∃ u : ℕ, 4 ^ 3 ^ m = 1 + 3 ^ (m + 1) * u ∧ u % 3 = 1 := by
  induction m with
  | zero => exact ⟨1, by norm_num, by norm_num⟩
  | succ m ih =>
    obtain ⟨u, hu, hu3⟩ := ih
    refine ⟨u + 3 ^ (m + 1) * u ^ 2 + 3 ^ (2 * m + 1) * u ^ 3, ?_, ?_⟩
    · rw [pow_succ 3 m, pow_mul, hu]; ring
    · have h1 : 3 ∣ 3 ^ (m + 1) * u ^ 2 := Dvd.dvd.mul_right (dvd_pow_self 3 (by omega)) _
      have h2 : 3 ∣ 3 ^ (2 * m + 1) * u ^ 3 := Dvd.dvd.mul_right (dvd_pow_self 3 (by omega)) _
      omega

theorem four_pow_eq_one (n : ℕ) : (4 : ZMod (3 ^ (n + 1))) ^ 3 ^ n = 1 := by
  obtain ⟨u, hu, -⟩ := four_pow_three_pow n
  have : ((4 ^ 3 ^ n : ℕ) : ZMod (3 ^ (n + 1))) = ((1 + 3 ^ (n + 1) * u : ℕ) : ZMod (3 ^ (n + 1))) := by rw [hu]
  push_cast at this
  rw [this]
  have h0 : ((3 : ZMod (3 ^ (n + 1)))) ^ (n + 1) = 0 := by exact_mod_cast ZMod.natCast_self (3 ^ (n + 1))
  rw [h0]; ring

theorem four_pow_ne_one (k : ℕ) : ¬ (4 : ZMod (3 ^ (k + 1 + 1))) ^ 3 ^ k = 1 := by
  obtain ⟨u, hu, hu3⟩ := four_pow_three_pow k
  intro h
  have h' : ((4 ^ 3 ^ k : ℕ) : ZMod (3 ^ (k + 1 + 1))) = ((1 : ℕ) : ZMod (3 ^ (k + 1 + 1))) := by
    push_cast; exact h
  rw [ZMod.natCast_eq_natCast_iff', hu] at h'
  have hlt : 1 < 3 ^ (k + 1 + 1) := Nat.one_lt_pow (by omega) (by norm_num)
  rw [Nat.mod_eq_of_lt hlt] at h'
  -- 3^{k+2} ∣ 3^{k+1} u, impossible since u ≡ 1 mod 3
  have hd : 3 ^ (k + 1 + 1) ∣ 3 ^ (k + 1) * u := by
    have := Nat.dvd_sub_mod (n := 3 ^ (k + 1 + 1)) (1 + 3 ^ (k + 1) * u)
    rw [h'] at this; simpa using this
  rw [pow_succ] at hd
  have := Nat.dvd_of_mul_dvd_mul_left (by positivity) hd
  omega

/-- **The order of 4 modulo `3^{n+1}` is `3^n`.** -/
theorem order_four (n : ℕ) : orderOf (4 : ZMod (3 ^ (n + 1))) = 3 ^ n := by
  cases n with
  | zero =>
    have : (4 : ZMod (3 ^ (0 + 1))) = 1 := by decide
    rw [this, orderOf_one]; rfl
  | succ k =>
    haveI : Fact (Nat.Prime 3) := ⟨Nat.prime_three⟩
    exact orderOf_eq_prime_pow (four_pow_ne_one k) (four_pow_eq_one (k + 1))

theorem fin4 (n : ℕ) : IsOfFinOrder (4 : ZMod (3 ^ (n + 1))) :=
  isOfFinOrder_iff_pow_eq_one.mpr ⟨3 ^ n, by positivity, four_pow_eq_one n⟩

/-- Reduction: `1 + 3a ≡ 1 + 3(a mod 3^n)` modulo `3^{n+1}`. -/
theorem three_mul_mod (n a : ℕ) :
    (3 : ZMod (3 ^ (n + 1))) * (a : ZMod (3 ^ (n + 1))) = 3 * ((a % 3 ^ n : ℕ) : ZMod (3 ^ (n + 1))) := by
  have h : ((3 * a : ℕ) : ZMod (3 ^ (n + 1))) = ((3 * (a % 3 ^ n) : ℕ) : ZMod (3 ^ (n + 1))) := by
    rw [ZMod.natCast_eq_natCast_iff', pow_succ, mul_comm (3 ^ n) 3, Nat.mul_mod_mul_left,
      Nat.mul_mod_mul_left, Nat.mod_mod]
  push_cast at h
  exact h

/-- Every natural number `x ≡ 1 mod 3` is `1 + 3t` modulo `3^{n+1}` with `t < 3^n`. -/
theorem one_mod_three_repr (n x : ℕ) (hx : x % 3 = 1) :
    ∃ t : ℕ, t < 3 ^ n ∧ (x : ZMod (3 ^ (n + 1))) = 1 + 3 * (t : ZMod (3 ^ (n + 1))) := by
  refine ⟨x / 3 % 3 ^ n, Nat.mod_lt _ (by positivity), ?_⟩
  rw [← three_mul_mod]
  have e : x = 1 + 3 * (x / 3) := by omega
  conv_lhs => rw [e]
  push_cast; ring

/-- Discrete log of `1 + 3y`. -/
theorem exists_dlog (n y : ℕ) : ∃ j : ℕ, j < 3 ^ n ∧ (4 : ZMod (3 ^ (n + 1))) ^ j = 1 + 3 * (y : ZMod (3 ^ (n + 1))) := by
  classical
  set A := (range (3 ^ n)).image (fun j : ℕ => (4 : ZMod (3 ^ (n + 1))) ^ j) with hA
  set B := (range (3 ^ n)).image (fun t : ℕ => 1 + 3 * (t : ZMod (3 ^ (n + 1)))) with hB
  have hAc : A.card = 3 ^ n := by
    rw [hA, card_image_of_injOn, card_range]
    intro a ha b hb h
    have ha' : a < orderOf (4 : ZMod (3 ^ (n + 1))) := by rw [order_four]; simpa using ha
    have hb' : b < orderOf (4 : ZMod (3 ^ (n + 1))) := by rw [order_four]; simpa using hb
    exact pow_injOn_Iio_orderOf ha' hb' h
  have hBc : B.card ≤ 3 ^ n := by rw [hB]; exact card_image_le.trans (by simp)
  have hAB : A ⊆ B := by
    intro z hz
    obtain ⟨j, -, rfl⟩ := mem_image.mp hz
    obtain ⟨t, ht, he⟩ := one_mod_three_repr n (4 ^ j) (by rw [Nat.pow_mod]; norm_num)
    exact mem_image.mpr ⟨t, mem_range.mpr ht, by push_cast at he; exact he.symm⟩
  have hEq : A = B := eq_of_subset_of_card_le hAB (by omega)
  have hy : (1 + 3 * ((y % 3 ^ n : ℕ) : ZMod (3 ^ (n + 1)))) ∈ A := by
    rw [hEq]; exact mem_image.mpr ⟨y % 3 ^ n, mem_range.mpr (Nat.mod_lt _ (by positivity)), rfl⟩
  obtain ⟨j, hj, he⟩ := mem_image.mp hy
  exact ⟨j, mem_range.mp hj, by rw [he, three_mul_mod n y]⟩

/-- The discrete log `ι(y) = log₄(1+3y)` as a natural number `< 3^n`. -/
noncomputable def dl (n y : ℕ) : ℕ := Classical.choose (exists_dlog n y)

theorem dl_lt (n y : ℕ) : dl n y < 3 ^ n := (Classical.choose_spec (exists_dlog n y)).1

theorem dl_spec (n y : ℕ) : (4 : ZMod (3 ^ (n + 1))) ^ dl n y = 1 + 3 * (y : ZMod (3 ^ (n + 1))) :=
  (Classical.choose_spec (exists_dlog n y)).2

/-- `ι`, valued in `ZMod 3^n`. -/
noncomputable def iota (n y : ℕ) : ZMod (3 ^ n) := (dl n y : ZMod (3 ^ n))

theorem pow_eq_iff (n a b : ℕ) :
    (4 : ZMod (3 ^ (n + 1))) ^ a = 4 ^ b ↔ (a : ZMod (3 ^ n)) = (b : ZMod (3 ^ n)) := by
  rw [(fin4 n).pow_inj_mod, order_four, ZMod.natCast_eq_natCast_iff']

theorem iota_inj (n : ℕ) : Set.InjOn (iota n) (range (3 ^ n) : Set ℕ) := by
  intro y hy y' hy' h
  have hy1 : y < 3 ^ n := by simpa using hy
  have hy2 : y' < 3 ^ n := by simpa using hy'
  have h4 := (pow_eq_iff n (dl n y) (dl n y')).mpr h
  rw [dl_spec, dl_spec] at h4
  have h3 : ((3 * y : ℕ) : ZMod (3 ^ (n + 1))) = ((3 * y' : ℕ) : ZMod (3 ^ (n + 1))) := by
    push_cast; linear_combination h4
  rw [ZMod.natCast_eq_natCast_iff', Nat.mod_eq_of_lt (by rw [pow_succ]; omega),
    Nat.mod_eq_of_lt (by rw [pow_succ]; omega)] at h3
  omega

theorem iota_surj (n : ℕ) (x : ZMod (3 ^ n)) : ∃ y : ℕ, y < 3 ^ n ∧ iota n y = x := by
  obtain ⟨t, ht, he⟩ := one_mod_three_repr n (4 ^ x.val) (by rw [Nat.pow_mod]; norm_num)
  refine ⟨t, ht, ?_⟩
  have : (4 : ZMod (3 ^ (n + 1))) ^ dl n t = 4 ^ x.val := by rw [dl_spec]; push_cast at he; exact he.symm
  rw [pow_eq_iff] at this
  rw [iota, this, ZMod.natCast_zmod_val]

open BetTwist

theorem twist_spec (g n c y : ℕ) (hg : g % 3 = 2) :
    twist g n c y < 3 ^ n ∧
      1 + 3 * ((twist g n c y : ℕ) : ZMod (3 ^ (n + 1))) =
        ((g : ZMod (3 ^ (n + 1))) ^ 2) ^ c * (1 + 3 * (y : ZMod (3 ^ (n + 1)))) := by
  set x := g ^ (2 * c) * (3 * y + 1) with hx
  have hx3 : x % 3 = 1 := by
    rw [hx, Nat.mul_mod, Nat.pow_mod, pow_mul, Nat.pow_mod]
    have : g % 3 % 3 = 2 := by omega
    rw [Nat.pow_mod (g % 3), this]; norm_num
  have hr : x % 3 ^ (n + 1) % 3 = 1 := by
    rw [Nat.mod_mod_of_dvd _ (dvd_pow_self 3 (by omega))]; exact hx3
  have hlt : x % 3 ^ (n + 1) < 3 ^ (n + 1) := Nat.mod_lt _ (by positivity)
  unfold twist
  rw [← hx]
  refine ⟨by rw [pow_succ] at hlt; omega, ?_⟩
  have e : x % 3 ^ (n + 1) = 1 + 3 * (x % 3 ^ (n + 1) / 3) := by omega
  have e2 : ((x % 3 ^ (n + 1) : ℕ) : ZMod (3 ^ (n + 1))) = (x : ZMod (3 ^ (n + 1))) := ZMod.natCast_mod _ _
  rw [e] at e2
  push_cast at e2
  rw [e2, hx]; push_cast; ring

/-- **The discrete log satisfies the hypotheses of `C_plancherel`.** -/
theorem exists_iota (g n : ℕ) (hg : g % 3 = 2) :
    ∃ s : ZMod (3 ^ n), Set.InjOn (iota n) (range (3 ^ n) : Set ℕ) ∧
      (∀ x : ZMod (3 ^ n), ∃ y : ℕ, y < 3 ^ n ∧ iota n y = x) ∧
      ∀ c, ∀ y < 3 ^ n, twist g n c y < 3 ^ n ∧ iota n (twist g n c y) = iota n y + (c : ZMod (3 ^ n)) * s := by
  have hg2 : (g ^ 2) % 3 = 1 := by rw [Nat.pow_mod]; have : g % 3 = 2 := hg; rw [this]
  obtain ⟨t, -, ht⟩ := one_mod_three_repr n (g ^ 2) hg2
  refine ⟨(dl n t : ZMod (3 ^ n)), iota_inj n, iota_surj n, fun c y hy => ?_⟩
  obtain ⟨hlt, he⟩ := twist_spec g n c y hg
  refine ⟨hlt, ?_⟩
  have key : (4 : ZMod (3 ^ (n + 1))) ^ dl n (twist g n c y) = 4 ^ (dl n y + c * dl n t) := by
    rw [dl_spec, he, mul_comm c (dl n t), pow_add (4 : ZMod (3 ^ (n + 1))) (dl n y), pow_mul (4 : ZMod (3 ^ (n + 1))) (dl n t) c,
      dl_spec, dl_spec]
    push_cast at ht
    rw [← ht]; ring
  rw [pow_eq_iff] at key
  unfold iota
  rw [key]; push_cast; ring

open BetDefs

/-- **Per-lag Plancherel for `C_n(c)`, unconditional** (`g ≡ 2 mod 3`): with `κ` the level-`n` law read through the
  discrete log `y ↦ log₄(1+3y)` and `s = log₄ g²` (pinned by the twist clause: `c = 1, y = 0`),
  `C_n(c) = 3^{−n} Σ_k 𝓕κ(k) 𝓕κ(−k) e(k·c·s/3^n)` for every lag `c`. -/
theorem C_plancherel_dlog (g L : ℕ) (P : ℕ → ℝ) (n : ℕ) (hg : g % 3 = 2) :
    ∃ s : ZMod (3 ^ n), ∃ κ : ZMod (3 ^ n) → ℝ, (∀ y < 3 ^ n, syrg g L P n y = κ (iota n y)) ∧
      (∀ c : ℕ, ∀ y < 3 ^ n, iota n (BetTwist.twist g n c y) = iota n y + (c : ZMod (3 ^ n)) * s) ∧
      ∀ c : ℕ, ((BetPoissonElem.C g L P n c : ℝ) : ℂ) =
        ((3 ^ n : ℕ) : ℂ)⁻¹ * ∑ k : ZMod (3 ^ n), 𝓕 (fun j => (κ j : ℂ)) k * 𝓕 (fun j => (κ j : ℂ)) (-k) *
          stdAddChar (k * ((c : ZMod (3 ^ n)) * s)) := by
  classical
  obtain ⟨s, hinj, hsurj, htw⟩ := exists_iota g n hg
  set pre : ZMod (3 ^ n) → ℕ := fun x => Classical.choose (hsurj x) with hpre
  have hpre_spec : ∀ x, pre x < 3 ^ n ∧ iota n (pre x) = x := fun x => Classical.choose_spec (hsurj x)
  set κ : ZMod (3 ^ n) → ℝ := fun x => syrg g L P n (pre x) with hκdef
  have hκ : ∀ y < 3 ^ n, syrg g L P n y = κ (iota n y) := by
    intro y hy
    have h := hpre_spec (iota n y)
    have : pre (iota n y) = y := hinj (by simpa using h.1) (by simpa using hy) h.2
    simp only [hκdef, this]
  exact ⟨s, κ, hκ, fun c y hy => (htw c y hy).2, fun c => BetPlancherel.C_plancherel g L P n c (iota n) s κ hinj hsurj (htw c) hκ⟩

end BetDlog
