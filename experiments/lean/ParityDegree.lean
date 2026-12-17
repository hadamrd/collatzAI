import Mathlib

/-!
# Full algebraic degree of the Collatz parity bits

Write `n = Σ x_i 2^i`. By Terras, the parity of `T^k n` is `x_k XOR f_k(x_0, …, x_{k-1})`, where
`f_k(r) = T^k r mod 2` for `r < 2^k`. The top coefficient of the GF(2) algebraic normal form of `f_k` (the
coefficient of the monomial `x_0 x_1 ⋯ x_{k-1}`) is the XOR of its truth table, i.e. `w k mod 2` with

  `w k = #{ r < 2^k : T^k r is odd }`.

Main theorem `w_odd`: `w k` is odd for every `k ≥ 2`. Hence `f_k` has full degree `k`, and the `k`-th Collatz
parity bit has GF(2) degree exactly `k` in the bits of `n` (paper/LOG.md, 2026-12-05, Theorem A).

Proof: split `r` by its last bit; the odd half is `T^(k-1)(3s+2)`, and `s ↦ (3s+2) mod 2^(k-1)` is a permutation
whose carries sum to `2^(k-1) + 1`.
-/

namespace ParityDegree

/-- The Terras map. -/
def T (n : ℕ) : ℕ := if n % 2 = 0 then n / 2 else (3 * n + 1) / 2

/-- Number of residues `r < 2^k` with `T^k r` odd. -/
def w (k : ℕ) : ℕ := ∑ r ∈ Finset.range (2 ^ k), T^[k] r % 2

lemma T_even (a : ℕ) : T (2 * a) = a := by unfold T; split_ifs <;> omega

lemma T_odd (a : ℕ) : T (2 * a + 1) = 3 * a + 2 := by unfold T; split_ifs <;> omega

/-- Adding `2^(j+1) a` to `n` adds `3^b 2^j a` to `T n`. -/
lemma T_shift (j n a : ℕ) : ∃ b, T (n + 2 ^ (j + 1) * a) = T n + 3 ^ b * (2 ^ j * a) := by
  obtain ⟨m, rfl | rfl⟩ : ∃ m, n = 2 * m ∨ n = 2 * m + 1 := ⟨n / 2, by omega⟩
  · refine ⟨0, ?_⟩
    rw [show 2 * m + 2 ^ (j + 1) * a = 2 * (m + 2 ^ j * a) by ring, T_even, T_even]; ring
  · refine ⟨1, ?_⟩
    rw [show 2 * m + 1 + 2 ^ (j + 1) * a = 2 * (m + 2 ^ j * a) + 1 by ring, T_odd, T_odd]; ring

/-- The affine "machine" form: `T^j (n + 2^j a) = T^j n + 3^e a`. -/
lemma iter_shift (j : ℕ) : ∀ n a, ∃ e, T^[j] (n + 2 ^ j * a) = T^[j] n + 3 ^ e * a := by
  induction j with
  | zero => intro n a; exact ⟨0, by simp⟩
  | succ j ih =>
    intro n a
    obtain ⟨b, hb⟩ := T_shift j n a
    obtain ⟨e, he⟩ := ih (T n) (3 ^ b * a)
    refine ⟨e + b, ?_⟩
    rw [Function.iterate_succ_apply, Function.iterate_succ_apply, hb,
      show 3 ^ b * (2 ^ j * a) = 2 ^ j * (3 ^ b * a) by ring, he]
    ring

/-- Terras, parity form: bit `j` of the input enters the `j`-th parity linearly. -/
lemma iter_parity (j n a : ℕ) : T^[j] (n + 2 ^ j * a) % 2 = (T^[j] n + a) % 2 := by
  obtain ⟨e, he⟩ := iter_shift j n a
  rw [he]
  have h3 : 3 ^ e % 2 = 1 := by rw [Nat.pow_mod]; norm_num
  rw [Nat.add_mod, Nat.mul_mod, h3]
  simp [Nat.add_mod]

/-- `s ↦ (3s+2) mod 2^j` is injective on `[0, 2^j)`. -/
lemma perm_inj (j : ℕ) {s t : ℕ} (hs : s < 2 ^ j) (ht : t < 2 ^ j)
    (h : (3 * s + 2) % 2 ^ j = (3 * t + 2) % 2 ^ j) : s = t := by
  have h1 : 3 * s ≡ 3 * t [MOD 2 ^ j] := Nat.ModEq.add_right_cancel' 2 h
  have hc : Nat.gcd (2 ^ j) 3 = 1 := Nat.Coprime.pow_left j (by norm_num)
  have h2 : s ≡ t [MOD 2 ^ j] := Nat.ModEq.cancel_left_of_coprime hc h1
  unfold Nat.ModEq at h2
  rwa [Nat.mod_eq_of_lt hs, Nat.mod_eq_of_lt ht] at h2

/-- Reindexing a sum along the permutation `s ↦ (3s+2) mod 2^j`. -/
lemma perm_sum {β : Type*} [AddCommMonoid β] (j : ℕ) (g : ℕ → β) :
    ∑ s ∈ Finset.range (2 ^ j), g ((3 * s + 2) % 2 ^ j) = ∑ u ∈ Finset.range (2 ^ j), g u := by
  have hpos : 0 < 2 ^ j := by positivity
  have hmaps : ∀ s ∈ Finset.range (2 ^ j), (3 * s + 2) % 2 ^ j ∈ Finset.range (2 ^ j) :=
    fun s _ => Finset.mem_range.mpr (Nat.mod_lt _ hpos)
  have hinj : Set.InjOn (fun s => (3 * s + 2) % 2 ^ j) (Finset.range (2 ^ j) : Set ℕ) := by
    intro s hs t ht h
    simp only [Finset.coe_range, Set.mem_Iio] at hs ht
    exact perm_inj j hs ht h
  have hsurj : Set.SurjOn (fun s => (3 * s + 2) % 2 ^ j) (Finset.range (2 ^ j) : Set ℕ)
      (Finset.range (2 ^ j) : Set ℕ) := by
    have hcard : (Finset.range (2 ^ j)).card ≤ (Finset.range (2 ^ j)).card := le_rfl
    intro u hu
    obtain ⟨s, hs, hsu⟩ := Finset.surj_on_of_inj_on_of_card_le (s := Finset.range (2 ^ j))
      (t := Finset.range (2 ^ j)) (fun s _ => (3 * s + 2) % 2 ^ j) hmaps
      (fun a b ha hb hab => hinj (Finset.mem_coe.mpr ha) (Finset.mem_coe.mpr hb) hab) hcard u
      (Finset.mem_coe.mp hu)
    exact ⟨s, Finset.mem_coe.mpr hs, hsu.symm⟩
  exact Finset.sum_nbij (fun s => (3 * s + 2) % 2 ^ j) hmaps hinj hsurj (fun _ _ => rfl)

/-- The carries of `s ↦ 3s+2` over a full period sum to `2^j + 1`. -/
lemma carry_sum (j : ℕ) : ∑ s ∈ Finset.range (2 ^ j), (3 * s + 2) / 2 ^ j = 2 ^ j + 1 := by
  set M := 2 ^ j with hM
  have hpos : 0 < M := by positivity
  set A := ∑ s ∈ Finset.range M, s with hA
  set Q := ∑ s ∈ Finset.range M, (3 * s + 2) / M with hQ
  have hA2 : A * 2 = M * (M - 1) := Finset.sum_range_id_mul_two M
  have hlhs : ∑ s ∈ Finset.range M, (3 * s + 2) = 3 * A + 2 * M := by
    rw [Finset.sum_add_distrib, ← Finset.mul_sum, Finset.sum_const, Finset.card_range, smul_eq_mul]
    ring
  have hsplit : ∑ s ∈ Finset.range M, (3 * s + 2) =
      ∑ s ∈ Finset.range M, (3 * s + 2) % M + M * Q := by
    rw [hQ, Finset.mul_sum, ← Finset.sum_add_distrib]
    exact Finset.sum_congr rfl (fun s _ => (Nat.mod_add_div _ _).symm)
  have hres : ∑ s ∈ Finset.range M, (3 * s + 2) % M = A := perm_sum j id
  have key : M * Q = M * (M + 1) := by
    obtain ⟨m, hm⟩ : ∃ m, M = m + 1 := ⟨M - 1, by omega⟩
    rw [hm] at hA2 ⊢
    simp only [Nat.add_sub_cancel] at hA2
    have : (m + 1) * Q = 2 * A + 2 * (m + 1) := by
      have := hsplit; rw [hlhs, hres, hm] at this; omega
    nlinarith
  exact Nat.eq_of_mul_eq_mul_left hpos key

/-- Splitting a sum over `[0, 2M)` into even and odd indices. -/
lemma sum_range_two_mul {β : Type*} [AddCommMonoid β] (M : ℕ) (h : ℕ → β) :
    ∑ r ∈ Finset.range (2 * M), h r = ∑ s ∈ Finset.range M, (h (2 * s) + h (2 * s + 1)) := by
  induction M with
  | zero => simp
  | succ M ih =>
    rw [show 2 * (M + 1) = 2 * M + 1 + 1 by ring, Finset.sum_range_succ, Finset.sum_range_succ, ih,
      Finset.sum_range_succ, add_assoc]

/-- **Theorem A.** For `k ≥ 2`, an odd number of `r < 2^k` have `T^k r` odd. -/
theorem w_odd (k : ℕ) (hk : 2 ≤ k) : w k % 2 = 1 := by
  obtain ⟨j, rfl⟩ : ∃ j, k = j + 1 := ⟨k - 1, by omega⟩
  have hj : 1 ≤ j := by omega
  set M := 2 ^ j with hM
  have hMeven : M % 2 = 0 := by
    rw [hM, show j = (j - 1) + 1 by omega, pow_succ]; simp
  unfold w
  rw [show 2 ^ (j + 1) = 2 * M by rw [hM, pow_succ]; ring, sum_range_two_mul]
  have hterm : ∀ s, T^[j + 1] (2 * s) % 2 + T^[j + 1] (2 * s + 1) % 2
      = T^[j] s % 2 + (T^[j] ((3 * s + 2) % M) + (3 * s + 2) / M) % 2 := by
    intro s
    rw [Function.iterate_succ_apply, Function.iterate_succ_apply, T_even, T_odd]
    congr 1
    conv_lhs => rw [← Nat.mod_add_div (3 * s + 2) M]
    exact iter_parity j _ _
  simp_rw [hterm]
  have hmod : ∀ s, (T^[j] s % 2 + (T^[j] ((3 * s + 2) % M) + (3 * s + 2) / M) % 2) % 2
      = (T^[j] s % 2 + T^[j] ((3 * s + 2) % M) % 2 + (3 * s + 2) / M) % 2 := by
    intro s; omega
  rw [Finset.sum_nat_mod, Finset.sum_congr rfl (fun s _ => hmod s), ← Finset.sum_nat_mod,
    Finset.sum_add_distrib, Finset.sum_add_distrib, carry_sum,
    perm_sum j (fun u => T^[j] u % 2), ← hM]
  omega

/-- Translation check: the hypothesis `k ≥ 2` is needed (`w 1 = 0`). -/
example : w 1 = 0 := by simp [w, Finset.sum_range_succ, T]


/-! ## The exact bias recursion (behind CONJ C, paper/parity_polynomials.md §4) -/

/-- `(-1)^n` as an integer. -/
def sgn (n : ℕ) : ℤ := if n % 2 = 0 then 1 else -1

/-- The signed bias `β k = Σ_{r < 2^k} (-1)^{T^k r}`. -/
def β (k : ℕ) : ℤ := ∑ r ∈ Finset.range (2 ^ k), sgn (T^[k] r)

lemma sgn_add (a b : ℕ) : sgn (a + b) = sgn a * sgn b := by
  unfold sgn; split_ifs <;> omega

/-- The carry `q = (3s+2)/2^j` is `1` exactly when `u + 2^j ≡ 2 (mod 3)`, `u = (3s+2) mod 2^j`. -/
lemma carry_one_iff (j s : ℕ) :
    (3 * s + 2) / 2 ^ j = 1 ∨ (3 * s + 2) / 2 ^ j = 0 ∨ (3 * s + 2) / 2 ^ j = 2 →
    ((3 * s + 2) / 2 ^ j = 1 ↔ ((3 * s + 2) % 2 ^ j + 2 ^ j) % 3 = 2) := by
  intro hq
  have hdiv := Nat.mod_add_div (3 * s + 2) (2 ^ j)
  have hM : 2 ^ j % 3 = 1 ∨ 2 ^ j % 3 = 2 := by
    have : 2 ^ j % 3 ≠ 0 := by
      intro h
      have h3 : 3 ∣ 2 ^ j := Nat.dvd_of_mod_eq_zero h
      exact absurd (Nat.Prime.dvd_of_dvd_pow Nat.prime_three h3) (by norm_num)
    omega
  rcases hq with h | h | h <;> rw [h] at hdiv ⊢ <;> constructor <;> intro _ <;>
    first | rfl | omega

lemma carry_le_two (j s : ℕ) (hj : 1 ≤ j) (hs : s < 2 ^ j) : (3 * s + 2) / 2 ^ j ≤ 2 := by
  have h2 : 2 ≤ 2 ^ j := by
    calc 2 = 2 ^ 1 := by norm_num
      _ ≤ 2 ^ j := Nat.pow_le_pow_right (by norm_num) hj
  apply Nat.lt_succ_iff.mp
  rw [Nat.div_lt_iff_lt_mul (by positivity)]
  omega

/-- **Exact bias recursion.** `β (j+1) = 2 Σ_{u < 2^j, u + 2^j ≢ 2 (mod 3)} (-1)^{T^j u}`. -/
theorem β_succ (j : ℕ) (hj : 1 ≤ j) :
    β (j + 1) = 2 * ∑ u ∈ (Finset.range (2 ^ j)).filter (fun u => (u + 2 ^ j) % 3 ≠ 2),
      sgn (T^[j] u) := by
  unfold β
  rw [show 2 ^ (j + 1) = 2 * 2 ^ j by rw [pow_succ]; ring, sum_range_two_mul]
  -- the odd branch, rewritten through the permutation u = (3s+2) mod 2^j
  have hodd : ∀ s ∈ Finset.range (2 ^ j), sgn (T^[j + 1] (2 * s + 1)) =
      (fun u => sgn (T^[j] u) * (if (u + 2 ^ j) % 3 = 2 then -1 else 1)) ((3 * s + 2) % 2 ^ j) := by
    intro s hs
    have hs' : s < 2 ^ j := Finset.mem_range.mp hs
    rw [Function.iterate_succ_apply, T_odd]
    conv_lhs => rw [← Nat.mod_add_div (3 * s + 2) (2 ^ j)]
    obtain ⟨e, he⟩ := iter_shift j ((3 * s + 2) % 2 ^ j) ((3 * s + 2) / 2 ^ j)
    rw [he, sgn_add]
    have h3 : sgn (3 ^ e * ((3 * s + 2) / 2 ^ j)) = sgn ((3 * s + 2) / 2 ^ j) := by
      unfold sgn
      have : 3 ^ e % 2 = 1 := by rw [Nat.pow_mod]; norm_num
      rw [Nat.mul_mod, this, one_mul, Nat.mod_mod]
    rw [h3]
    have hq := carry_le_two j s hj hs'
    have hdisj : (3 * s + 2) / 2 ^ j = 1 ∨ (3 * s + 2) / 2 ^ j = 0 ∨ (3 * s + 2) / 2 ^ j = 2 := by
      generalize (3 * s + 2) / 2 ^ j = q at hq ⊢; omega
    have hiff := carry_one_iff j s hdisj
    simp only
    by_cases hq1 : (3 * s + 2) / 2 ^ j = 1
    · rw [if_pos (hiff.mp hq1), hq1]; simp [sgn]
    · rw [if_neg (fun h => hq1 (hiff.mpr h))]
      have : (3 * s + 2) / 2 ^ j = 0 ∨ (3 * s + 2) / 2 ^ j = 2 := by
        generalize (3 * s + 2) / 2 ^ j = q at hq hq1 ⊢; omega
      rcases this with h | h <;> rw [h] <;> simp [sgn]
  rw [Finset.sum_add_distrib, Finset.sum_congr rfl hodd,
    perm_sum j (fun u => sgn (T^[j] u) * (if (u + 2 ^ j) % 3 = 2 then -1 else 1))]
  simp_rw [show ∀ s, T^[j + 1] (2 * s) = T^[j] s from fun s => by
    rw [Function.iterate_succ_apply, T_even]]
  rw [← Finset.sum_add_distrib, Finset.sum_filter, Finset.mul_sum]
  refine Finset.sum_congr rfl (fun u _ => ?_)
  by_cases h1 : (u + 2 ^ j) % 3 = 2
  · simp [h1]
  · simp [h1]; ring

/-- Translation check against the computed values `β 2 = 2`, `β 3 = 6`. -/
example : β 2 = 2 := by simp [β, sgn, T, Finset.sum_range_succ]
example : β 3 = 6 := by simp [β, sgn, T, Finset.sum_range_succ]

end ParityDegree

#print axioms ParityDegree.w_odd
#print axioms ParityDegree.β_succ
