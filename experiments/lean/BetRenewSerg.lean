import BetWords

/-!
# E1 renewal port, step R1: the series of a concatenated word

Words are `ℕ → ℕ` (as in `BetWords.serg`). `cat ℓ u t` is the word whose first `ℓ` letters are those of `u`
and which continues with `t`. With `h = g⁻¹` in `ZMod (3^N)`:

* `serg_split` : `serg g (ℓ + r) a = pre g (ℓ+r) ℓ a + 3^ℓ · h^{a₀+…+a_{ℓ-1}} · tail`, where `tail` is the
  level-`(ℓ+r)` lift of the series of the shifted word; `cast_tail`: `tail` reduces mod `3^r` to `serg g r`.
* `pow_mul_eq_of_cast` : if `x ≡ y (mod 3^r)` then `3^ℓ x = 3^ℓ y` in `ZMod (3^(ℓ+r))`.
* **`serg_cat_eq`** : if two prefixes `u v` of length `ℓ` have the same total and the same prefix part
  `pre` at level `ℓ + r`, then any two tails that collide at level `r` give words that collide at level `ℓ + r`.

This is the one direction the renewal inequality (step R2) needs: a merged prefix pair followed by a
colliding tail pair is a colliding pair.
-/

open Finset BetWords

namespace BetRenewSerg

/-- Concatenation: the first `ℓ` letters of `u`, then `t`. -/
def cat (ℓ : ℕ) (u t : ℕ → ℕ) (j : ℕ) : ℕ := if j < ℓ then u j else t (j - ℓ)

/-- Prefix part of the series at modulus `3^N`: the first `ℓ` terms. -/
def pre (g N ℓ : ℕ) (a : ℕ → ℕ) : ZMod (3 ^ N) :=
  ∑ i ∈ range ℓ, (3 : ZMod (3 ^ N)) ^ i * (((g : ℕ) : ZMod (3 ^ N))⁻¹) ^ (∑ j ∈ range (i + 1), a j)

/-- Tail part at modulus `3^N`: the series of the word shifted by `ℓ`, `r` terms. -/
def tail (g N ℓ r : ℕ) (a : ℕ → ℕ) : ZMod (3 ^ N) :=
  ∑ i ∈ range r, (3 : ZMod (3 ^ N)) ^ i * (((g : ℕ) : ZMod (3 ^ N))⁻¹) ^ (∑ j ∈ range (i + 1), a (ℓ + j))

theorem serg_split (g ℓ r : ℕ) (a : ℕ → ℕ) :
    serg g (ℓ + r) a = pre g (ℓ + r) ℓ a +
      (3 : ZMod (3 ^ (ℓ + r))) ^ ℓ * (((g : ℕ) : ZMod (3 ^ (ℓ + r)))⁻¹) ^ (∑ j ∈ range ℓ, a j) *
        tail g (ℓ + r) ℓ r a := by
  unfold serg pre tail
  rw [sum_range_add, mul_sum]
  congr 1
  refine sum_congr rfl (fun i _ => ?_)
  rw [show ℓ + i + 1 = ℓ + (i + 1) by ring, sum_range_add, pow_add, pow_add]
  ring

theorem cat_sum_le (ℓ : ℕ) (u t : ℕ → ℕ) {i : ℕ} (hi : i ≤ ℓ) :
    ∑ j ∈ range i, cat ℓ u t j = ∑ j ∈ range i, u j :=
  sum_congr rfl (fun j hj => by
    have : j < ℓ := lt_of_lt_of_le (mem_range.mp hj) hi
    simp [cat, this])

theorem pre_cat (g N ℓ : ℕ) (u t : ℕ → ℕ) : pre g N ℓ (cat ℓ u t) = pre g N ℓ u := by
  unfold pre
  refine sum_congr rfl (fun i hi => ?_)
  rw [cat_sum_le ℓ u t (Nat.succ_le_of_lt (mem_range.mp hi))]

theorem tail_cat (g N ℓ r : ℕ) (u t : ℕ → ℕ) :
    tail g N ℓ r (cat ℓ u t) = ∑ i ∈ range r, (3 : ZMod (3 ^ N)) ^ i *
      (((g : ℕ) : ZMod (3 ^ N))⁻¹) ^ (∑ j ∈ range (i + 1), t j) := by
  unfold tail
  refine sum_congr rfl (fun i _ => ?_)
  congr 2
  refine sum_congr rfl (fun j _ => ?_)
  simp [cat]

/-- Reduction `ZMod (3^(ℓ+r)) → ZMod (3^r)`. -/
def cst (ℓ r : ℕ) : ZMod (3 ^ (ℓ + r)) →+* ZMod (3 ^ r) :=
  ZMod.castHom (pow_dvd_pow 3 (Nat.le_add_left r ℓ)) (ZMod (3 ^ r))

theorem cst_inv {g : ℕ} (hg : Nat.Coprime 3 g) (ℓ r : ℕ) :
    cst ℓ r (((g : ℕ) : ZMod (3 ^ (ℓ + r)))⁻¹) = ((g : ℕ) : ZMod (3 ^ r))⁻¹ := by
  symm
  apply ZMod.inv_eq_of_mul_eq_one
  have h := congrArg (cst ℓ r) (g_mul_inv hg (ℓ + r))
  rw [map_mul, map_one, map_natCast] at h
  exact h

theorem cast_tail {g : ℕ} (hg : Nat.Coprime 3 g) (ℓ r : ℕ) (t : ℕ → ℕ) :
    cst ℓ r (∑ i ∈ range r, (3 : ZMod (3 ^ (ℓ + r))) ^ i *
      (((g : ℕ) : ZMod (3 ^ (ℓ + r)))⁻¹) ^ (∑ j ∈ range (i + 1), t j)) = serg g r t := by
  simp only [map_sum, map_mul, map_pow, map_ofNat, cst_inv hg]
  rfl

theorem pow_mul_eq_of_cast (ℓ r : ℕ) (x y : ZMod (3 ^ (ℓ + r))) (h : cst ℓ r x = cst ℓ r y) :
    (3 : ZMod (3 ^ (ℓ + r))) ^ ℓ * x = 3 ^ ℓ * y := by
  have : NeZero (3 ^ (ℓ + r)) := ⟨by positivity⟩
  have hx : cst ℓ r x = ((x.val : ℕ) : ZMod (3 ^ r)) := by
    conv_lhs => rw [← ZMod.natCast_zmod_val x]
    exact map_natCast _ _
  have hy : cst ℓ r y = ((y.val : ℕ) : ZMod (3 ^ r)) := by
    conv_lhs => rw [← ZMod.natCast_zmod_val y]
    exact map_natCast _ _
  rw [hx, hy, ZMod.natCast_eq_natCast_iff] at h
  have hm : 3 ^ ℓ * x.val ≡ 3 ^ ℓ * y.val [MOD 3 ^ ℓ * 3 ^ r] := Nat.ModEq.mul_left' _ h
  rw [← pow_add] at hm
  have hc := (ZMod.natCast_eq_natCast_iff _ _ _).mpr hm
  push_cast at hc
  rwa [ZMod.natCast_zmod_val, ZMod.natCast_zmod_val] at hc

/-- **Merged prefixes propagate collisions (R1).** -/
theorem serg_cat_eq {g : ℕ} (hg : Nat.Coprime 3 g) (ℓ r : ℕ) (u v t t' : ℕ → ℕ)
    (hT : ∑ j ∈ range ℓ, u j = ∑ j ∈ range ℓ, v j)
    (hA : pre g (ℓ + r) ℓ u = pre g (ℓ + r) ℓ v)
    (htt : serg g r t = serg g r t') :
    serg g (ℓ + r) (cat ℓ u t) = serg g (ℓ + r) (cat ℓ v t') := by
  rw [serg_split, serg_split, pre_cat, pre_cat, tail_cat, tail_cat,
    cat_sum_le ℓ u t le_rfl, cat_sum_le ℓ v t' le_rfl, hA, hT]
  have h3 := pow_mul_eq_of_cast ℓ r _ _ (by rw [cast_tail hg, cast_tail hg, htt] :
    cst ℓ r (∑ i ∈ range r, (3 : ZMod (3 ^ (ℓ + r))) ^ i *
      (((g : ℕ) : ZMod (3 ^ (ℓ + r)))⁻¹) ^ (∑ j ∈ range (i + 1), t j)) =
    cst ℓ r (∑ i ∈ range r, (3 : ZMod (3 ^ (ℓ + r))) ^ i *
      (((g : ℕ) : ZMod (3 ^ (ℓ + r)))⁻¹) ^ (∑ j ∈ range (i + 1), t' j)))
  congr 1
  rw [mul_comm ((3 : ZMod (3 ^ (ℓ + r))) ^ ℓ), mul_assoc, mul_assoc, h3]

/-- `lawKg` words of a concatenation are `cat`s of the pieces (found by the R1 review). -/
theorem wext_append {ℓ r : ℕ} (u : Fin ℓ → ℕ) (t : Fin r → ℕ) :
    wext (Fin.append u t) = cat ℓ (wext u) (wext t) := by
  funext j
  simp only [wext, cat]
  by_cases h1 : j < ℓ
  · have h2 : j < ℓ + r := by omega
    simp only [h1, h2, dite_true, ite_true]
    exact Fin.append_left u t ⟨j, h1⟩
  · by_cases h2 : j < ℓ + r
    · have h3 : j - ℓ < r := by omega
      simp only [h1, h2, h3, dite_true, dite_false, ite_false]
      have := Fin.append_right u t ⟨j - ℓ, h3⟩
      rw [← this]
      congr 1
      ext
      simp only [Fin.natAdd]
      omega
    · have h3 : ¬ j - ℓ < r := by omega
      simp only [h1, h2, h3, dite_false, ite_false]

/-- Level-`n` form of `serg_cat_eq` (`ℓ ≤ n`), for blocks of different lengths at one level. -/
theorem serg_cat_eq_n {g : ℕ} (hg : Nat.Coprime 3 g) (ℓ n : ℕ) (hn : ℓ ≤ n) (u v t t' : ℕ → ℕ)
    (hT : ∑ j ∈ range ℓ, u j = ∑ j ∈ range ℓ, v j)
    (hA : pre g n ℓ u = pre g n ℓ v)
    (htt : serg g (n - ℓ) t = serg g (n - ℓ) t') :
    serg g n (cat ℓ u t) = serg g n (cat ℓ v t') := by
  obtain ⟨r, rfl⟩ := Nat.exists_eq_add_of_le hn
  rw [show ℓ + r - ℓ = r by omega] at htt
  exact serg_cat_eq hg ℓ r u v t t' hT hA htt

end BetRenewSerg
