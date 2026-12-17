import Mathlib

/-!
# The −1 singularity of the limit chain (Prop. 5 of `paper/kl_limit_theory.md`)

State space: residues `0 … 3^N − 1` (encoded in ℕ).  The third move of the dual chain is
`f3 y = (3y+1)/2 mod 3^N`, encoded with `h N = (3^N+1)/2`, the inverse of 2 mod 3^N.

`mass N j π` is the π-mass of the class `y ≡ −1 (mod 3^j)`.

Hypothesis: π ≥ 0 is stationary for a chain that moves by `f3` with probability `p3`, and by two
*arbitrary* maps `f1, f2` with probabilities `p1, p2 ≥ 0`.  This is more general than the KL chain,
where `f1 y = y/4` and `f2 y = (3y+2)/4`.

Conclusion: `mass N (j+1) ≥ p3 · mass N j`.  At `p3 = 1/2` this says the density
`d_n(−1) = 3^(n−1)·mass N n` satisfies `d_n(−1) ≥ (3/2)^(n−1) · d_1`.

The level relation is derived here from stationarity, not assumed.
-/

namespace KLSing

open Finset

/-- Inverse of 2 modulo `3^N`. -/
def h (N : ℕ) : ℕ := (3 ^ N + 1) / 2

/-- The contracting move `y ↦ (3y+1)/2` mod `3^N`. -/
def f3 (N y : ℕ) : ℕ := ((3 * y + 1) * h N) % 3 ^ N

lemma two_h (N : ℕ) : 2 * h N = 3 ^ N + 1 := by
  have hodd : 3 ^ N % 2 = 1 := Nat.odd_iff.mp (Odd.pow (by decide : Odd 3))
  unfold h
  generalize 3 ^ N = M at *
  omega

/-- **Preimage lemma.** For `j+1 ≤ N`: `f3 y ≡ −1 (mod 3^(j+1)) ⇔ y ≡ −1 (mod 3^j)`. -/
lemma key (N j y : ℕ) (hj : j + 1 ≤ N) :
    3 ^ (j + 1) ∣ f3 N y + 1 ↔ 3 ^ j ∣ y + 1 := by
  have hdm : 3 ^ N * ((3 * y + 1) * h N / 3 ^ N) + f3 N y = (3 * y + 1) * h N :=
    Nat.div_add_mod _ _
  set F := f3 N y
  set q := (3 * y + 1) * h N / 3 ^ N
  have h2 := two_h N
  have hZ : (2 : ℤ) * ((F : ℤ) + 1) =
      3 * ((y : ℤ) + 1) + (3 : ℤ) ^ N * ((3 * (y : ℤ) + 1) - 2 * q) := by
    have e1 : ((3 ^ N * q + F : ℕ) : ℤ) = (((3 * y + 1) * h N : ℕ) : ℤ) := by rw [hdm]
    have e2 : ((2 * h N : ℕ) : ℤ) = ((3 ^ N + 1 : ℕ) : ℤ) := by rw [h2]
    push_cast at e1 e2
    linear_combination 2 * e1 + (3 * (y : ℤ) + 1) * e2
  have hdivN : (3 : ℤ) ^ (j + 1) ∣ (3 : ℤ) ^ N := pow_dvd_pow 3 hj
  have hcop : IsCoprime ((3 : ℤ) ^ (j + 1)) 2 := by
    apply IsCoprime.pow_left
    exact ⟨1, -1, by norm_num⟩
  rw [← Int.natCast_dvd_natCast, ← Int.natCast_dvd_natCast]
  push_cast
  constructor
  · intro hF
    have h1 : (3 : ℤ) ^ (j + 1) ∣ 2 * ((F : ℤ) + 1) := Dvd.dvd.mul_left hF 2
    rw [hZ] at h1
    have h3 : (3 : ℤ) ^ (j + 1) ∣ 3 * ((y : ℤ) + 1) :=
      (dvd_add_left (Dvd.dvd.mul_right hdivN _)).1 h1
    rw [pow_succ', mul_dvd_mul_iff_left (by norm_num)] at h3
    exact h3
  · intro hy
    have h3 : (3 : ℤ) ^ (j + 1) ∣ 3 * ((y : ℤ) + 1) := by
      rw [pow_succ']; exact mul_dvd_mul_left 3 hy
    have h1 : (3 : ℤ) ^ (j + 1) ∣ 2 * ((F : ℤ) + 1) := by
      rw [hZ]; exact dvd_add h3 (Dvd.dvd.mul_right hdivN _)
    exact hcop.dvd_of_dvd_mul_left h1

/-- π-mass of the class `y ≡ −1 (mod 3^j)` among residues mod `3^N`. -/
def mass (N j : ℕ) (π : ℕ → ℝ) : ℝ :=
  ∑ y ∈ (range (3 ^ N)).filter (fun y => 3 ^ j ∣ y + 1), π y

/-- **Level step**, derived from stationarity: `mass (j+1) ≥ p3 · mass j`. -/
theorem mass_step (N j : ℕ) (hj : j + 1 ≤ N) (π : ℕ → ℝ) (hπ : ∀ y, 0 ≤ π y)
    (p1 p2 p3 : ℝ) (hp1 : 0 ≤ p1) (hp2 : 0 ≤ p2) (f1 f2 : ℕ → ℕ)
    (hstat : ∀ r < 3 ^ N, π r = ∑ y ∈ range (3 ^ N), π y *
        ((if f1 y = r then p1 else 0) + (if f2 y = r then p2 else 0) +
          (if f3 N y = r then p3 else 0))) :
    p3 * mass N j π ≤ mass N (j + 1) π := by
  unfold mass
  rw [Finset.mul_sum]
  calc ∑ y ∈ (range (3 ^ N)).filter (fun y => 3 ^ j ∣ y + 1), p3 * π y
      = ∑ y ∈ range (3 ^ N), ∑ r ∈ (range (3 ^ N)).filter (fun r => 3 ^ (j + 1) ∣ r + 1),
          π y * (if f3 N y = r then p3 else 0) := by
        rw [Finset.sum_filter]
        apply Finset.sum_congr rfl
        intro y _
        rw [← Finset.mul_sum, Finset.sum_ite_eq]
        have hlt : f3 N y < 3 ^ N := Nat.mod_lt _ (by positivity)
        simp only [Finset.mem_filter, Finset.mem_range, hlt, true_and, key N j y hj]
        split_ifs <;> ring
    _ = ∑ r ∈ (range (3 ^ N)).filter (fun r => 3 ^ (j + 1) ∣ r + 1), ∑ y ∈ range (3 ^ N),
          π y * (if f3 N y = r then p3 else 0) := Finset.sum_comm
    _ ≤ ∑ r ∈ (range (3 ^ N)).filter (fun r => 3 ^ (j + 1) ∣ r + 1), π r := by
        apply Finset.sum_le_sum
        intro r hr
        have hr' : r < 3 ^ N := Finset.mem_range.1 (Finset.mem_filter.1 hr).1
        rw [hstat r hr']
        apply Finset.sum_le_sum
        intro y _
        apply mul_le_mul_of_nonneg_left _ (hπ y)
        have a1 : 0 ≤ (if f1 y = r then p1 else 0) := by split_ifs <;> linarith
        have a2 : 0 ≤ (if f2 y = r then p2 else 0) := by split_ifs <;> linarith
        linarith

/-- **Prop. 5 (mass form).** `mass (1+i) ≥ p3^i · mass 1` for `1+i ≤ N`. -/
theorem mass_geom (N : ℕ) (π : ℕ → ℝ) (hπ : ∀ y, 0 ≤ π y)
    (p1 p2 p3 : ℝ) (hp1 : 0 ≤ p1) (hp2 : 0 ≤ p2) (hp3 : 0 ≤ p3) (f1 f2 : ℕ → ℕ)
    (hstat : ∀ r < 3 ^ N, π r = ∑ y ∈ range (3 ^ N), π y *
        ((if f1 y = r then p1 else 0) + (if f2 y = r then p2 else 0) +
          (if f3 N y = r then p3 else 0))) :
    ∀ i, 1 + i ≤ N → p3 ^ i * mass N 1 π ≤ mass N (1 + i) π := by
  intro i
  induction i with
  | zero => intro _; simp
  | succ i ih =>
    intro hi
    have hstep := mass_step N (1 + i) (by omega) π hπ p1 p2 p3 hp1 hp2 f1 f2 hstat
    calc p3 ^ (i + 1) * mass N 1 π = p3 * (p3 ^ i * mass N 1 π) := by ring
      _ ≤ p3 * mass N (1 + i) π := mul_le_mul_of_nonneg_left (ih (by omega)) hp3
      _ ≤ mass N (1 + i + 1) π := hstep
      _ = mass N (1 + (i + 1)) π := by rw [Nat.add_assoc]

/-- **Prop. 5 (density form, λ = 2 so p3 = 1/2).**
`d_{1+i}(−1) := 3^i · mass (1+i) ≥ (3/2)^i · mass 1`.  For the KL chain `mass 1 = 1`,
since the chain lives on `y ≡ 2 (mod 3)`, so the density at −1 grows like `(3/2)^i`. -/
theorem density_singular (N : ℕ) (π : ℕ → ℝ) (hπ : ∀ y, 0 ≤ π y)
    (p1 p2 : ℝ) (hp1 : 0 ≤ p1) (hp2 : 0 ≤ p2) (f1 f2 : ℕ → ℕ)
    (hstat : ∀ r < 3 ^ N, π r = ∑ y ∈ range (3 ^ N), π y *
        ((if f1 y = r then p1 else 0) + (if f2 y = r then p2 else 0) +
          (if f3 N y = r then 1 / 2 else 0)))
    (i : ℕ) (hi : 1 + i ≤ N) :
    (3 / 2 : ℝ) ^ i * mass N 1 π ≤ 3 ^ i * mass N (1 + i) π := by
  have := mass_geom N π hπ p1 p2 (1 / 2) hp1 hp2 (by norm_num) f1 f2 hstat i hi
  have h3 : (0 : ℝ) ≤ 3 ^ i := by positivity
  calc (3 / 2 : ℝ) ^ i * mass N 1 π = 3 ^ i * ((1 / 2) ^ i * mass N 1 π) := by
        rw [div_eq_mul_one_div 3 2, mul_pow]; ring
    _ ≤ 3 ^ i * mass N (1 + i) π := mul_le_mul_of_nonneg_left this h3

end KLSing

#print axioms KLSing.key
#print axioms KLSing.density_singular
