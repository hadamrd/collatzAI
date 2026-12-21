import Mathlib.NumberTheory.Padics.PadicIntegers
import Separation

/-!
# Height squeeze at g = 2: 2 is never super-exponentially close to the overlap locus
(director's orders 19, item H; paper/overlap_locus.md §7)

`Gz z r` is the 3-adic analogue at parameter z of `G r` (Separation.lean): for the reversed word r,
`Gz z r = z^{S} · c_w(z)` with c_w(z) = Σ_j 3^{j-1} z^{-(a₁+…+a_j)} the centre of the word map at parameter z.
So for a unit z, two words of equal length have equal maps-offsets at z iff
`Gz z r · z^{S r'} = Gz z r' · z^{S r}`; with equal totals S r = S r' this is `Gz z r = Gz z r'`
(an overlap pair in the sense of overlap_locus.md, z an overlap root).

Squeeze (factor theorem, no derivative bound needed): (z − 2) divides Gz z r − Gz 2 r in ℤ₃, and
Gz 2 r = G r is an integer; if z is an exact coincidence point then z − 2 divides the nonzero integer
D(2) = G r·2^{S r'} − G r'·2^{S r} (`offset_inj`), so 3^e ∣ z − 2 forces 3^e ≤ |D(2)| < 3^k 2^{S r} 2^{S r'}.

* `root_sep`    : general equal-length pairs: 3^e ∣ (z − 2) ⇒ 3^e < 3^k · 2^{S r} · 2^{S r'}.
* `root_sep_eq` : equal totals (overlap pairs): 3^e ∣ (z − 2) ⇒ 3^e < 3^k · 2^{S r}.
I.e. v₃(z − 2) < k + A·log₃2 for every overlap root z of a pair of length k and total A.
-/

namespace BetHeight

/-- `Gz z r = z^{S r} · c_w(z)` for the reversed word r (same recursion as `G`, with 2 replaced by z). -/
noncomputable def Gz (z : ℤ_[3]) : List ℕ → ℤ_[3]
  | [] => 0
  | b :: r => z ^ b * Gz z r + 3 ^ r.length

theorem Gz_two : ∀ r : List ℕ, Gz 2 r = ((G r : ℕ) : ℤ_[3])
  | [] => by simp [Gz, G]
  | b :: t => by simp [Gz, G, Gz_two t]

theorem Gz_sub_dvd (z : ℤ_[3]) : ∀ r : List ℕ, (z - 2) ∣ Gz z r - Gz 2 r
  | [] => by simp [Gz]
  | b :: t => by
    have e : Gz z (b :: t) - Gz 2 (b :: t) = z ^ b * (Gz z t - Gz 2 t) + (z ^ b - 2 ^ b) * Gz 2 t := by
      simp only [Gz]; ring
    rw [e]
    exact dvd_add (dvd_mul_of_dvd_right (Gz_sub_dvd z t) _)
      (dvd_mul_of_dvd_left (sub_dvd_pow_sub_pow z 2 b) _)

theorem mul_sub_dvd {R : Type*} [CommRing R] {d a a' b b' : R} (ha : d ∣ a - a') (hb : d ∣ b - b') :
    d ∣ a * b - a' * b' := by
  have e : a * b - a' * b' = (a - a') * b + a' * (b - b') := by ring
  rw [e]; exact dvd_add (dvd_mul_of_dvd_left ha _) (dvd_mul_of_dvd_right hb _)

/-- Transfer: a 3-adic divisibility 3^e ∣ (a − b) of naturals a ≠ b below B forces 3^e < B. -/
theorem pow_lt_of_dvd (a b B e : ℕ) (hab : a ≠ b) (ha : a < B) (hb : b < B)
    (h : (3 : ℤ_[3]) ^ e ∣ ((a : ℤ_[3]) - b)) : 3 ^ e < B := by
  have hc : ((((a : ℤ) - b : ℤ)) : ℤ_[3]) = (a : ℤ_[3]) - b := by push_cast; ring
  have hn : ‖((((a : ℤ) - b : ℤ)) : ℤ_[3])‖ ≤ (3 : ℝ) ^ (-(e : ℤ)) := by
    rw [hc]; obtain ⟨c, hc'⟩ := h; rw [hc', norm_mul, norm_pow]
    have h3 : ‖(3 : ℤ_[3])‖ = (3 : ℝ)⁻¹ := by
      have := PadicInt.norm_p (p := 3); exact_mod_cast this
    rw [h3]
    calc ((3 : ℝ)⁻¹) ^ e * ‖c‖ ≤ ((3 : ℝ)⁻¹) ^ e * 1 :=
          mul_le_mul_of_nonneg_left (PadicInt.norm_le_one c) (by positivity)
      _ = (3 : ℝ) ^ (-(e : ℤ)) := by rw [mul_one, zpow_neg, zpow_natCast, inv_pow]
  have hd : ((3 : ℤ) ^ e) ∣ ((a : ℤ) - b) := by
    have := (PadicInt.norm_int_le_pow_iff_dvd (p := 3) (k := (a : ℤ) - b) (n := e)).1
    exact_mod_cast this (by exact_mod_cast hn)
  have hne : ((a : ℤ) - b) ≠ 0 := by omega
  have hle := Int.natAbs_le_of_dvd_ne_zero hd hne
  have h3e : ((3 : ℤ) ^ e).natAbs = 3 ^ e := by simp [Int.natAbs_pow]
  rw [h3e] at hle
  omega

/-- **Height squeeze, general form.** If z ∈ ℤ₃ is an exact coincidence point of two distinct words of equal
length k (cross-multiplied offsets agree) and z ≡ 2 mod 3^e, then 3^e < 3^k · 2^{S r} · 2^{S r'}. -/
theorem root_sep (r r' : List ℕ) (hp : ∀ x ∈ r, 1 ≤ x) (hp' : ∀ x ∈ r', 1 ≤ x) (hne : r ≠ [])
    (hl : r.length = r'.length) (hrr : r ≠ r') (z : ℤ_[3]) (e : ℕ)
    (hz : Gz z r * z ^ S r' = Gz z r' * z ^ S r) (he : (3 : ℤ_[3]) ^ e ∣ z - 2) :
    3 ^ e < 3 ^ r.length * 2 ^ S r * 2 ^ S r' := by
  have hab : G r * 2 ^ S r' ≠ G r' * 2 ^ S r := fun h => hrr (offset_inj r r' hp hp' hne hl h)
  have ha : G r * 2 ^ S r' < 3 ^ r.length * 2 ^ S r * 2 ^ S r' :=
    Nat.mul_lt_mul_of_pos_right (G_lt r) (Nat.pow_pos (by decide))
  have hb : G r' * 2 ^ S r < 3 ^ r.length * 2 ^ S r * 2 ^ S r' := by
    have := Nat.mul_lt_mul_of_pos_right (G_lt r') (Nat.pow_pos (by decide : 0 < 2) (n := S r))
    rw [← hl] at this; calc _ < _ := this
      _ = _ := by ring
  apply pow_lt_of_dvd _ _ _ e hab ha hb
  refine dvd_trans he ?_
  have h1 := mul_sub_dvd (Gz_sub_dvd z r) (sub_dvd_pow_sub_pow z 2 (S r'))
  have h2 := mul_sub_dvd (Gz_sub_dvd z r') (sub_dvd_pow_sub_pow z 2 (S r))
  have h3 := dvd_sub h2 h1
  have e3 : Gz z r' * z ^ S r - Gz 2 r' * 2 ^ S r - (Gz z r * z ^ S r' - Gz 2 r * 2 ^ S r')
      = (Gz 2 r * 2 ^ S r' - Gz 2 r' * 2 ^ S r) := by rw [hz]; ring
  rw [e3, Gz_two, Gz_two] at h3
  push_cast; exact h3

/-- **Height squeeze for overlap pairs** (equal totals): an overlap root z ≡ 2 mod 3^e of a pair of distinct words of
length k and total A satisfies 3^e < 3^k · 2^A, i.e. v₃(z − 2) < k + A·log₃ 2. -/
theorem root_sep_eq (r r' : List ℕ) (hp : ∀ x ∈ r, 1 ≤ x) (hp' : ∀ x ∈ r', 1 ≤ x) (hne : r ≠ [])
    (hl : r.length = r'.length) (hS : S r = S r') (hrr : r ≠ r') (z : ℤ_[3]) (e : ℕ)
    (hz : Gz z r = Gz z r') (he : (3 : ℤ_[3]) ^ e ∣ z - 2) :
    3 ^ e < 3 ^ r.length * 2 ^ S r := by
  have hab : G r ≠ G r' := fun h => hrr (offset_inj r r' hp hp' hne hl (by rw [h, hS]))
  have hb : G r' < 3 ^ r.length * 2 ^ S r := by rw [hl, hS]; exact G_lt r'
  apply pow_lt_of_dvd _ _ _ e hab (G_lt r) hb
  refine dvd_trans he ?_
  have h3 := dvd_sub (Gz_sub_dvd z r') (Gz_sub_dvd z r)
  have e3 : Gz z r' - Gz 2 r' - (Gz z r - Gz 2 r) = Gz 2 r - Gz 2 r' := by rw [hz]; ring
  rw [e3, Gz_two, Gz_two] at h3
  exact h3

/-! Non-vacuity: the hypotheses are met by genuine overlap roots. D2 (root of x³ + x² + 3, ≡ 5 mod 9) is the root of the
pair (1,3,2)~(3,2,1), reversed [2,3,1], [1,2,3]: G = 53 and 23, D(2) = 30 = 2·3·5, so the squeeze gives v₃(D2 − 2) ≤ 1,
and indeed v₃(D2 − 2) = 1 (tight). Decidable check of the integer side: -/
example : S [2, 3, 1] = S [1, 2, 3] ∧ G [2, 3, 1] = 53 ∧ G [1, 2, 3] = 23 := by decide

end BetHeight
