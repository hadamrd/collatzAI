import Mathlib

/-!
# The Krasikov–Lagarias system is infeasible at λ = 2 (every level)

Krasikov–Lagarias (Acta Arith. 109 (2003), LP (2.9)–(2.14)) give, for each level `k`, a linear program
`L_k(λ)` whose feasibility yields `π_a(x) ≥ x^{log₂ λ}`.  Its variables are `c_m ≥ 1` for the classes
`m ≡ 2 (mod 3)` modulo `3^k`; we index them by `i mod 3^K` (`K = k - 1`) via `m = 3i + 2`.
At `λ = 2` the coefficients are `λ⁻² = 1/4`, `λ^{α-2} = 3/4`, `λ^{α-1} = 3/2` (`α = log₂ 3`, `2^α = 3`).

Translation of the KL inequalities (the auxiliary variable `a` is a minimum over three lifts, hence `≤` the
value at the particular lift used below, so KL-feasibility implies the hypotheses here):
* `m ≡ 5 (9)`  ↔ `i = 3s+1`:  `c(3s+1) ≤ ¼ c(12s+6)`                  (`4m` has index `4i+2`)
* `m ≡ 2 (9)`  ↔ `i = 3s`:    `c(3s)   ≤ ¼ c(12s+2) + ¾ c(4s)`       (`(4m-2)/3` has index `4s`)
* `m ≡ 8 (9)`  ↔ `i = 3s+2`:  `c(3s+2) ≤ ¼ c(12s+10) + (3/2) c(2s+1)` (`(2m-1)/3` has index `2s+1`)

**Theorem** (`kl_infeasible_at_two`): no positive `3^K`-periodic `c : ℕ → ℝ` satisfies these, for any `K`.
Hence `λ_k < 2` for every level.  Proof: sum over a period (Haar invariance, via the bijections `s ↦ 4s+b`,
`s ↦ 2s+1` mod `3^K`) gives equality, so the class-2 inequalities are tight; tightness lets one descend from
period `3^{j+1}` to `3^j`; at period 1 the class-5 inequality reads `c ≤ c/4`.
-/

open Finset

namespace KLTwo

lemma per_mod {P : ℕ} (g : ℕ → ℝ) (hg : ∀ n, g (n + P) = g n) (n : ℕ) : g n = g (n % P) := by
  conv_lhs => rw [← Nat.mod_add_div n P]
  generalize n / P = q
  induction q with
  | zero => simp
  | succ q ih => rw [show n % P + P * (q + 1) = (n % P + P * q) + P by ring, hg, ih]

lemma per_cong {P : ℕ} (g : ℕ → ℝ) (hg : ∀ n, g (n + P) = g n) {x y : ℕ} (h : x % P = y % P) :
    g x = g y := by
  rw [per_mod g hg x, per_mod g hg y, h]

lemma per_add_mul {P : ℕ} (g : ℕ → ℝ) (hg : ∀ n, g (n + P) = g n) (n q : ℕ) : g (n + P * q) = g n :=
  per_cong g hg (by simp [Nat.add_mul_mod_self_left])

lemma mul_mod_cong (a s P : ℕ) : (a * s) % P = (a * (s % P)) % P := by
  rw [Nat.mul_mod, Nat.mul_mod a (s % P), Nat.mod_mod]

lemma inv_mod (a P : ℕ) (h : Nat.Coprime a P) : ∃ m, (a * m) % P = 1 % P := by
  rcases Nat.lt_or_ge P 2 with hP | hP
  · interval_cases P
    · refine ⟨1, ?_⟩
      have : a = 1 := by simpa [Nat.coprime_zero_right] using h
      simp [this]
    · exact ⟨0, by simp⟩
  · have hu : IsUnit (a : ZMod P) := (ZMod.isUnit_iff_coprime a P).2 h
    obtain ⟨u, hu'⟩ := hu
    have : NeZero P := ⟨by omega⟩
    refine ⟨(u⁻¹ : (ZMod P)ˣ).val.val, ?_⟩
    rw [← ZMod.natCast_eq_natCast_iff']
    push_cast
    rw [ZMod.natCast_zmod_val, ← hu']
    simp

/-- Sums over a period are invariant under `s ↦ a s + b` when `a` is invertible mod `P`. -/
lemma sum_affine {P : ℕ} (hP : 0 < P) (a b m : ℕ) (hm : (a * m) % P = 1 % P) (g : ℕ → ℝ)
    (hg : ∀ n, g (n + P) = g n) :
    ∑ s ∈ range P, g (a * s + b) = ∑ s ∈ range P, g s := by
  have hm' : (a : ZMod P) * m = 1 := by
    have := (ZMod.natCast_eq_natCast_iff' (a * m) 1 P).2 hm
    push_cast at this
    exact this
  have hP1 : ((P - 1 : ℕ) : ZMod P) = -1 := by
    rw [Nat.cast_sub (by omega)]; simp
  apply Finset.sum_nbij' (fun s => (a * s + b) % P) (fun t => (m * (t + (P - 1) * b)) % P)
  · intro s _; simpa [Finset.mem_range] using Nat.mod_lt _ hP
  · intro t _; simpa [Finset.mem_range] using Nat.mod_lt _ hP
  · intro s hs
    rw [Finset.mem_range] at hs
    have : (m * ((a * s + b) % P + (P - 1) * b)) % P = s % P := by
      rw [← ZMod.natCast_eq_natCast_iff']
      push_cast [ZMod.natCast_mod]
      rw [hP1]
      linear_combination (s : ZMod P) * hm'
    rw [this, Nat.mod_eq_of_lt hs]
  · intro t ht
    rw [Finset.mem_range] at ht
    have : (a * ((m * (t + (P - 1) * b)) % P) + b) % P = t % P := by
      rw [← ZMod.natCast_eq_natCast_iff']
      push_cast [ZMod.natCast_mod]
      rw [hP1]
      linear_combination ((t : ZMod P) - b) * hm'
    rw [this, Nat.mod_eq_of_lt ht]
  · intro s _
    exact per_mod g hg _

lemma block (f : ℕ → ℝ) (N : ℕ) :
    ∑ s ∈ range N, (f (3 * s) + f (3 * s + 1) + f (3 * s + 2)) = ∑ n ∈ range (3 * N), f n := by
  induction N with
  | zero => simp
  | succ N ih =>
    rw [Finset.sum_range_succ, ih, show 3 * (N + 1) = 3 * N + 1 + 1 + 1 by ring,
      Finset.sum_range_succ, Finset.sum_range_succ, Finset.sum_range_succ]
    ring

lemma triple {P : ℕ} (f : ℕ → ℝ) (hf : ∀ n, f (n + P) = f n) :
    ∑ n ∈ range (3 * P), f n = 3 * ∑ n ∈ range P, f n := by
  rw [show 3 * P = P + P + P by ring, Finset.sum_range_add, Finset.sum_range_add]
  have h1 : ∀ x, f (P + x) = f x := fun x => by rw [add_comm]; exact hf x
  have h2 : ∀ x, f (P + P + x) = f x := fun x => by
    rw [show P + P + x = (x + P) + P by ring, hf, hf]
  simp only [h1, h2]
  ring

/-- Descent: tight class-2 equations plus period `3^(j+1)` give period `3^j`. -/
lemma descent (c : ℕ → ℝ) (ht : ∀ s, c (3 * s) = 1 / 4 * c (12 * s + 2) + 3 / 4 * c (4 * s))
    (j : ℕ) (hper : ∀ n, c (n + 3 ^ (j + 1)) = c n) : ∀ n, c (n + 3 ^ j) = c n := by
  have h4 : ∀ s, c (4 * s + 4 * 3 ^ j) = c (4 * s) := by
    intro s
    have e1 := ht s
    have e2 := ht (s + 3 ^ j)
    have a1 : c (3 * (s + 3 ^ j)) = c (3 * s) := by
      rw [show 3 * (s + 3 ^ j) = 3 * s + 3 ^ (j + 1) by ring]; exact hper _
    have a2 : c (12 * (s + 3 ^ j) + 2) = c (12 * s + 2) := by
      rw [show 12 * (s + 3 ^ j) + 2 = (12 * s + 2) + 3 ^ (j + 1) * 4 by ring]
      exact per_add_mul c hper _ 4
    rw [a1, a2] at e2
    have : c (4 * (s + 3 ^ j)) = c (4 * s) := by linarith
    rwa [show 4 * (s + 3 ^ j) = 4 * s + 4 * 3 ^ j by ring] at this
  obtain ⟨m, hm⟩ := inv_mod 4 (3 ^ (j + 1)) (Nat.Coprime.pow_right _ (by norm_num))
  have hm' : (4 : ZMod (3 ^ (j + 1))) * m = 1 := by
    have := (ZMod.natCast_eq_natCast_iff' (4 * m) 1 _).2 hm
    push_cast at this
    exact this
  intro n
  have hc1 : c (4 * (m * n)) = c n := per_cong c hper (by
    rw [← ZMod.natCast_eq_natCast_iff']; push_cast; linear_combination (n : ZMod (3 ^ (j + 1))) * hm')
  have hc2 : c (4 * (m * n) + 4 * 3 ^ j) = c (n + 4 * 3 ^ j) := per_cong c hper (by
    rw [← ZMod.natCast_eq_natCast_iff']; push_cast; linear_combination (n : ZMod (3 ^ (j + 1))) * hm')
  have := h4 (m * n)
  rw [hc1, hc2, show n + 4 * 3 ^ j = (n + 3 ^ j) + 3 ^ (j + 1) by ring, hper] at this
  exact this

lemma const_of (c : ℕ → ℝ) (ht : ∀ s, c (3 * s) = 1 / 4 * c (12 * s + 2) + 3 / 4 * c (4 * s)) :
    ∀ j, (∀ n, c (n + 3 ^ j) = c n) → ∀ n, c n = c 0 := by
  intro j
  induction j with
  | zero =>
    intro h n
    induction n with
    | zero => rfl
    | succ n ih => rw [← ih]; simpa using h n
  | succ j ih => intro h; exact ih (descent c ht j h)

/-- **λ = 2 is infeasible for the Krasikov–Lagarias system at every level** (relaxed form, see header). -/
theorem kl_infeasible_at_two (K : ℕ) (c : ℕ → ℝ) (hpos : ∀ n, 0 < c n)
    (hper : ∀ n, c (n + 3 ^ K) = c n)
    (h5 : ∀ s, c (3 * s + 1) ≤ 1 / 4 * c (12 * s + 6))
    (h2 : ∀ s, c (3 * s) ≤ 1 / 4 * c (12 * s + 2) + 3 / 4 * c (4 * s))
    (h8 : ∀ s, c (3 * s + 2) ≤ 1 / 4 * c (12 * s + 10) + 3 / 2 * c (2 * s + 1)) : False := by
  set P := 3 ^ K with hPdef
  have hP : 0 < P := by positivity
  obtain ⟨m4, hm4⟩ := inv_mod 4 P (Nat.Coprime.pow_right K (by norm_num))
  obtain ⟨m2, hm2⟩ := inv_mod 2 P (Nat.Coprime.pow_right K (by norm_num))
  have hp3 : ∀ r u, c (3 * (u + P) + r) = c (3 * u + r) := fun r u => by
    rw [show 3 * (u + P) + r = (3 * u + r) + P * 3 by ring]; exact per_add_mul c hper _ 3
  have hS4 : ∑ s ∈ range P, c (4 * s) = ∑ s ∈ range P, c s := by
    have := sum_affine hP 4 0 m4 hm4 c hper; simpa using this
  have hS2 : ∑ s ∈ range P, c (2 * s + 1) = ∑ s ∈ range P, c s := sum_affine hP 2 1 m2 hm2 c hper
  have hC : ∑ s ∈ range P, c (12 * s + 2) = ∑ s ∈ range P, c (3 * s + 2) := by
    rw [← sum_affine hP 4 0 m4 hm4 (fun u => c (3 * u + 2)) (hp3 2)]
    apply Finset.sum_congr rfl; intro s _; congr 1; ring
  have hB : ∑ s ∈ range P, c (12 * s + 10) = ∑ s ∈ range P, c (3 * s + 1) := by
    rw [← sum_affine hP 4 3 m4 hm4 (fun u => c (3 * u + 1)) (hp3 1)]
    apply Finset.sum_congr rfl; intro s _; congr 1; ring
  have hA : ∑ s ∈ range P, c (12 * s + 6) = ∑ s ∈ range P, c (3 * s) := by
    have hp0 : ∀ u, c (3 * (u + P)) = c (3 * u) := fun u => by simpa using hp3 0 u
    rw [← sum_affine hP 4 2 m4 hm4 (fun u => c (3 * u)) hp0]
    apply Finset.sum_congr rfl; intro s _; congr 1; ring
  have hABC : ∑ s ∈ range P, c (3 * s) + ∑ s ∈ range P, c (3 * s + 1) + ∑ s ∈ range P, c (3 * s + 2)
      = 3 * ∑ s ∈ range P, c s := by
    rw [← Finset.sum_add_distrib, ← Finset.sum_add_distrib, block, triple c hper]
  have s2 : ∑ s ∈ range P, c (3 * s) ≤
      1 / 4 * ∑ s ∈ range P, c (12 * s + 2) + 3 / 4 * ∑ s ∈ range P, c (4 * s) := by
    rw [Finset.mul_sum, Finset.mul_sum, ← Finset.sum_add_distrib]
    exact Finset.sum_le_sum (fun s _ => h2 s)
  have s8 : ∑ s ∈ range P, c (3 * s + 2) ≤
      1 / 4 * ∑ s ∈ range P, c (12 * s + 10) + 3 / 2 * ∑ s ∈ range P, c (2 * s + 1) := by
    rw [Finset.mul_sum, Finset.mul_sum, ← Finset.sum_add_distrib]
    exact Finset.sum_le_sum (fun s _ => h8 s)
  have s5 : ∑ s ∈ range P, c (3 * s + 1) ≤ 1 / 4 * ∑ s ∈ range P, c (12 * s + 6) := by
    rw [Finset.mul_sum]
    exact Finset.sum_le_sum (fun s _ => h5 s)
  have tight_sum : ∑ s ∈ range P, (1 / 4 * c (12 * s + 2) + 3 / 4 * c (4 * s) - c (3 * s)) = 0 := by
    rw [Finset.sum_sub_distrib, Finset.sum_add_distrib, ← Finset.mul_sum, ← Finset.mul_sum]
    rw [hC, hS4] at s2 ⊢
    rw [hB, hS2] at s8
    rw [hA] at s5
    linarith
  have tight_lt := (Finset.sum_eq_zero_iff_of_nonneg (fun s _ => by linarith [h2 s])).1 tight_sum
  have ht : ∀ s, c (3 * s) = 1 / 4 * c (12 * s + 2) + 3 / 4 * c (4 * s) := by
    intro s
    have hs := tight_lt (s % P) (Finset.mem_range.2 (Nat.mod_lt _ hP))
    have e1 : c (3 * s) = c (3 * (s % P)) := per_cong c hper (mul_mod_cong 3 s P)
    have e2 : c (12 * s + 2) = c (12 * (s % P) + 2) := per_cong c hper (by
      rw [Nat.add_mod, mul_mod_cong 12 s P, ← Nat.add_mod])
    have e3 : c (4 * s) = c (4 * (s % P)) := per_cong c hper (mul_mod_cong 4 s P)
    rw [e1, e2, e3]; linarith
  have hconst := const_of c ht K hper
  have h50 := h5 0
  simp only [mul_zero, zero_add] at h50
  rw [hconst 1, hconst 6] at h50
  linarith [hpos 0]

end KLTwo

#print axioms KLTwo.kl_infeasible_at_two
