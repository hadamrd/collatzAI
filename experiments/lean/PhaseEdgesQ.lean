/-
  PhaseEdges.lean — rigorous edges of the entropy phase diagram of Tao's Syracuse law (mission Stage 1).

  Canonical object (Stage 0): Tao's Syrac(Z/3^n) (Tao 2019, (1.5)/(1.21)), equivalently the recursion of his
  Lemma 1.12:  p_{n+1}(x) = Σ_{a valid} P(a) p_n((2^a x - 1)/3).  Letters iid, P(a) ∝ θ^a.

  1b (L^q blow-up).   Σ_x (Σ_b w_b D(f_b x))^q ≥ (Σ_b w_b^q) Σ_y D(y)^q          (`diag_domination_q`)
       with the branch maps bijective mod 3^n                                        (`branch_sum`)
       ⇒ Σ_x p_{n+1}(x)^q ≥ (Σ_a P(a)^q) Σ_y p_n(y)^q, i.e. after normalization
          mean D_{n+1}^q ≥ A_q mean D_n^q,  A_q = 3^{q-1} Σ_a P(a)^q.
       At θ = 1/2: Σ_{a≥1} (2^{-a})^2 = 1/3, so A_2 = 1 exactly                      (`A2_half`).
  1a (thin phase, Rényi form).  If every residue in R has mass ≥ m, then for 0 < s ≤ 1
          |R| m^s ≤ Σ_words P(w)^s = (Σ_a P(a)^s)^N                                  (`renyi_min_bound`, `renyi_words`)
       ⇒ min/mean ≤ A_s^{N/s} · const with A_s = 3^{s-1} Σ_a P(a)^s; A_s < 1 for some s < 1 iff H(P) < log 3.
-/
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Basic.Real.Basic
import Mathlib.Algebra.Order.Ring.Basic
import Mathlib.Data.Nat.ModEq
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

open Finset

/-! ### 1b: q-fold diagonal domination -/

theorem sum_pow_le_pow_sum {ι : Type*} [DecidableEq ι] (s : Finset ι) (f : ι → ℝ)
    (hf : ∀ i ∈ s, 0 ≤ f i) (q : ℕ) (hq : q ≠ 0) :
    ∑ i ∈ s, f i ^ q ≤ (∑ i ∈ s, f i) ^ q := by
  induction s using Finset.induction_on with
  | empty => simp [zero_pow hq]
  | insert a s ha ih =>
    rw [sum_insert ha, sum_insert ha]
    have h1 := ih (fun i hi => hf i (mem_insert_of_mem hi))
    have h2 : 0 ≤ f a := hf a (mem_insert_self a s)
    have h3 : 0 ≤ ∑ i ∈ s, f i := sum_nonneg (fun i hi => hf i (mem_insert_of_mem hi))
    calc f a ^ q + ∑ i ∈ s, f i ^ q ≤ f a ^ q + (∑ i ∈ s, f i) ^ q := by linarith
      _ ≤ (f a + ∑ i ∈ s, f i) ^ q := pow_add_pow_le h2 h3 hq

theorem diag_domination_q {X Y B : Type*} [DecidableEq B] (xs : Finset X) (bs : Finset B) (ys : Finset Y)
    (valid : B → X → Prop) [∀ b x, Decidable (valid b x)] (f : B → X → Y) (w : B → ℝ) (D : Y → ℝ)
    (hD : ∀ y, 0 ≤ D y) (hw : ∀ b, 0 ≤ w b) (q : ℕ) (hq : q ≠ 0)
    (hbij : ∀ b ∈ bs, ∑ x ∈ xs.filter (valid b), D (f b x) ^ q = ∑ y ∈ ys, D y ^ q) :
    (∑ b ∈ bs, w b ^ q) * ∑ y ∈ ys, D y ^ q ≤
      ∑ x ∈ xs, (∑ b ∈ bs.filter (fun b => valid b x), w b * D (f b x)) ^ q := by
  have step1 : ∀ x ∈ xs, ∑ b ∈ bs.filter (fun b => valid b x), (w b * D (f b x)) ^ q ≤
      (∑ b ∈ bs.filter (fun b => valid b x), w b * D (f b x)) ^ q := fun x _ =>
    sum_pow_le_pow_sum _ _ (fun b _ => mul_nonneg (hw b) (hD _)) q hq
  refine le_trans ?_ (sum_le_sum step1)
  have swap : ∑ x ∈ xs, ∑ b ∈ bs.filter (fun b => valid b x), (w b * D (f b x)) ^ q =
      ∑ b ∈ bs, w b ^ q * ∑ x ∈ xs.filter (valid b), D (f b x) ^ q := by
    simp_rw [sum_filter, mul_sum, mul_pow]
    rw [sum_comm]
    refine sum_congr rfl (fun b _ => sum_congr rfl (fun x _ => ?_))
    split_ifs <;> simp
  rw [swap, sum_mul]
  exact le_of_eq (sum_congr rfl (fun b hb => by rw [hbij b hb]))

/-! ### The missing hypothesis: branch maps are bijective mod 3^n

At level n+1 a residue x < 3^(n+1) is valid for branch a iff t = 2^a x mod 3^(n+1) is ≡ 1 mod 3, and then its
child is t / 3 = (2^a x - 1)/3 mod 3^n. -/

theorem mul_pow_two_inj (n a x x' : ℕ) (hx : x < 3 ^ (n + 1)) (hx' : x' < 3 ^ (n + 1))
    (h : 2 ^ a * x % 3 ^ (n + 1) = 2 ^ a * x' % 3 ^ (n + 1)) : x = x' := by
  have hc : Nat.gcd (3 ^ (n + 1)) (2 ^ a) = 1 :=
    Nat.Coprime.pow _ _ (by decide : Nat.Coprime 3 2)
  have := Nat.ModEq.cancel_left_of_coprime hc h
  unfold Nat.ModEq at this
  rwa [Nat.mod_eq_of_lt hx, Nat.mod_eq_of_lt hx'] at this

theorem branch_sum (n a : ℕ) (f : ℕ → ℝ) :
    ∑ x ∈ (range (3 ^ (n + 1))).filter (fun x => 2 ^ a * x % 3 ^ (n + 1) % 3 = 1),
        f (2 ^ a * x % 3 ^ (n + 1) / 3) = ∑ y ∈ range (3 ^ n), f y := by
  set M := 3 ^ (n + 1) with hM
  have hM3 : M = 3 * 3 ^ n := by rw [hM, pow_succ]; ring
  -- step 1: x ↦ t = 2^a x mod M is a bijection onto {t < M : t % 3 = 1}
  have hsurj : ∀ t ∈ range M, ∃ x ∈ range M, t = 2 ^ a * x % M := by
    intro t ht
    have := Finset.surj_on_of_inj_on_of_card_le (s := range M) (t := range M)
      (fun x _ => 2 ^ a * x % M)
      (fun x _ => mem_range.mpr (Nat.mod_lt _ (by positivity)))
      (fun x₁ x₂ h₁ h₂ h => mul_pow_two_inj n a x₁ x₂ (mem_range.mp h₁) (mem_range.mp h₂) h)
      le_rfl t ht
    obtain ⟨x, hx, hxt⟩ := this
    exact ⟨x, hx, hxt⟩
  have step1 : ∑ x ∈ (range M).filter (fun x => 2 ^ a * x % M % 3 = 1), f (2 ^ a * x % M / 3) =
      ∑ t ∈ (range M).filter (fun t => t % 3 = 1), f (t / 3) := by
    refine sum_bij (fun x _ => 2 ^ a * x % M) ?_ ?_ ?_ ?_
    · intro x hx
      simp only [mem_filter, mem_range] at hx ⊢
      exact ⟨Nat.mod_lt _ (by positivity), hx.2⟩
    · intro x₁ h₁ x₂ h₂ h
      simp only [mem_filter, mem_range] at h₁ h₂
      exact mul_pow_two_inj n a x₁ x₂ h₁.1 h₂.1 h
    · intro t ht
      simp only [mem_filter, mem_range] at ht
      obtain ⟨x, hx, hxt⟩ := hsurj t (mem_range.mpr ht.1)
      refine ⟨x, ?_, hxt.symm⟩
      simp only [mem_filter, mem_range]
      exact ⟨mem_range.mp hx, hxt ▸ ht.2⟩
    · intro x _; rfl
  -- step 2: t ↦ t / 3 is a bijection {t < M : t % 3 = 1} → range 3^n, inverse y ↦ 3y + 1
  have step2 : ∑ t ∈ (range M).filter (fun t => t % 3 = 1), f (t / 3) = ∑ y ∈ range (3 ^ n), f y := by
    symm
    refine sum_nbij' (fun y => 3 * y + 1) (fun t => t / 3) ?_ ?_ ?_ ?_ ?_
    · intro y hy
      rw [mem_range] at hy
      rw [mem_filter, mem_range, hM3]
      constructor <;> omega
    · intro t ht
      rw [mem_filter, mem_range, hM3] at ht
      rw [mem_range]
      omega
    · intro y _
      omega
    · intro t ht
      rw [mem_filter, mem_range, hM3] at ht
      omega
    · intro y _
      congr 1
      omega
  rw [step1, step2]

/-! ### θ = 1/2: A_2 = 1 exactly (finite form; the tsum form is in PhaseEdgesRenyi.lean) -/

/-- Σ_{a=1}^{L} (2^-a)^2 = (1 - 4^-L)/3, so the series sums to 1/3 and A_2 = 3 Σ_a P(a)^2 → 1. -/
theorem geom_half_sq_finite (L : ℕ) :
    ∑ a ∈ range L, ((1 / 2 : ℝ) ^ (a + 1)) ^ 2 = (1 - (1 / 4 : ℝ) ^ L) / 3 := by
  induction L with
  | zero => simp
  | succ L ih =>
    rw [sum_range_succ, ih, ← pow_mul, pow_succ (1 / 4 : ℝ) L]
    rw [show (L + 1) * 2 = 2 * L + 2 by ring, pow_add, pow_mul]
    norm_num
    ring

/-! ### Non-vacuity checks -/

/-- `branch_sum` needs the multiplier to be a unit mod 3: with multiplier 3 no residue is ever valid. -/
example (n x : ℕ) : 3 * x % 3 ^ (n + 1) % 3 ≠ 1 := by
  have : 3 ^ (n + 1) = 3 * 3 ^ n := by ring
  rw [this, Nat.mul_mod_mul_left]; omega

/-- `sum_pow_le_pow_sum` needs nonnegative terms. -/
example : ¬ ((1 : ℝ) ^ 2 + (-1) ^ 2 ≤ (1 + -1) ^ 2) := by norm_num


/-! ### End to end: Tao's Syracuse law itself

`syr L P n x` is the mass of residue x < 3^n under Tao's law (Lemma 1.12 recursion) with letters a ∈ [0, L) weighted
by P a (take P 0 = 0 for the Syracuse alphabet a ≥ 1).  Child of x along a: t = 2^a x mod 3^(n+1), valid iff
t % 3 = 1, child t / 3 = (2^a x - 1)/3 mod 3^n. -/

noncomputable def syr (L : ℕ) (P : ℕ → ℝ) : ℕ → ℕ → ℝ
  | 0, x => if x = 0 then 1 else 0
  | n + 1, x => ∑ a ∈ (range L).filter (fun a => 2 ^ a * x % 3 ^ (n + 1) % 3 = 1),
      P a * syr L P n (2 ^ a * x % 3 ^ (n + 1) / 3)

theorem syr_nonneg (L : ℕ) (P : ℕ → ℝ) (hP : ∀ a, 0 ≤ P a) : ∀ n x, 0 ≤ syr L P n x
  | 0, x => by simp only [syr]; split_ifs <;> norm_num
  | n + 1, x => by
    simp only [syr]
    exact sum_nonneg (fun a _ => mul_nonneg (hP a) (syr_nonneg L P hP n _))

/-- Translation check: the law has total mass (Σ_a P a)^n (= 1 when P is a probability). -/
theorem syr_mass (L : ℕ) (P : ℕ → ℝ) : ∀ n, ∑ x ∈ range (3 ^ n), syr L P n x = (∑ a ∈ range L, P a) ^ n
  | 0 => by simp [syr]
  | n + 1 => by
    simp only [syr]
    have swap : ∑ x ∈ range (3 ^ (n + 1)), ∑ a ∈ (range L).filter (fun a => 2 ^ a * x % 3 ^ (n + 1) % 3 = 1),
        P a * syr L P n (2 ^ a * x % 3 ^ (n + 1) / 3) =
        ∑ a ∈ range L, P a * ∑ x ∈ (range (3 ^ (n + 1))).filter (fun x => 2 ^ a * x % 3 ^ (n + 1) % 3 = 1),
          syr L P n (2 ^ a * x % 3 ^ (n + 1) / 3) := by
      simp_rw [sum_filter, mul_sum]
      rw [sum_comm]
      refine sum_congr rfl (fun a _ => sum_congr rfl (fun x _ => ?_))
      split_ifs <;> simp
    rw [swap]
    simp_rw [branch_sum n _ (syr L P n), syr_mass L P n, ← sum_mul, pow_succ]
    ring

/-- L^q growth of Tao's law, one level: (Σ_a P a^q) Σ_y p_n(y)^q ≤ Σ_x p_{n+1}(x)^q. -/
theorem syr_moment (L : ℕ) (P : ℕ → ℝ) (hP : ∀ a, 0 ≤ P a) (q : ℕ) (hq : q ≠ 0) (n : ℕ) :
    (∑ a ∈ range L, P a ^ q) * ∑ y ∈ range (3 ^ n), syr L P n y ^ q ≤
      ∑ x ∈ range (3 ^ (n + 1)), syr L P (n + 1) x ^ q := by
  simp only [syr]
  exact diag_domination_q (range (3 ^ (n + 1))) (range L) (range (3 ^ n))
    (fun a x => 2 ^ a * x % 3 ^ (n + 1) % 3 = 1) (fun a x => 2 ^ a * x % 3 ^ (n + 1) / 3) P (syr L P n)
    (syr_nonneg L P hP n) hP q hq (fun a _ => branch_sum n a (fun y => syr L P n y ^ q))

/-- L^q growth of Tao's law, all levels: Σ_x p_n(x)^q ≥ (Σ_a P a^q)^n.  With K_n = 2·3^(n-1) support points the
normalized moment K_n^(q-1) Σ p_n^q is therefore ≥ const · A_q^n, A_q = 3^(q-1) Σ_a P a^q. -/
theorem syr_moment_iter (L : ℕ) (P : ℕ → ℝ) (hP : ∀ a, 0 ≤ P a) (q : ℕ) (hq : q ≠ 0) :
    ∀ n, (∑ a ∈ range L, P a ^ q) ^ n ≤ ∑ x ∈ range (3 ^ n), syr L P n x ^ q
  | 0 => by simp [syr, zero_pow hq]
  | n + 1 => by
    have hA : 0 ≤ ∑ a ∈ range L, P a ^ q := sum_nonneg (fun a _ => pow_nonneg (hP a) q)
    calc (∑ a ∈ range L, P a ^ q) ^ (n + 1)
        = (∑ a ∈ range L, P a ^ q) * (∑ a ∈ range L, P a ^ q) ^ n := by ring
      _ ≤ (∑ a ∈ range L, P a ^ q) * ∑ y ∈ range (3 ^ n), syr L P n y ^ q :=
          mul_le_mul_of_nonneg_left (syr_moment_iter L P hP q hq n) hA
      _ ≤ _ := syr_moment L P hP q hq n

/-! ### Half ladder: (×2)_* μ ≥ ½ μ on Tao's law (Exp 77/79 structure)

For Tao's letters P(a) = 2^{-a} (a ≥ 1, P 0 = 0) we have P a ≤ 2 P(a+1).  Then
p_{n+1}(2x) ≤ 2 p_{n+1}(x): the density can at most double along ×2 orbits.  (Infinite alphabet: exact identity
p(x) = ½ p(2x) + r(x), r ≥ 0; with a finite alphabet the right side needs one more letter, L+1.) -/

theorem syr_mono_L (L : ℕ) (P : ℕ → ℝ) (hP : ∀ a, 0 ≤ P a) : ∀ n x, syr L P n x ≤ syr (L + 1) P n x
  | 0, x => le_refl _
  | n + 1, x => by
    simp only [syr]
    calc ∑ a ∈ (range L).filter (fun a => 2 ^ a * x % 3 ^ (n + 1) % 3 = 1),
          P a * syr L P n (2 ^ a * x % 3 ^ (n + 1) / 3)
        ≤ ∑ a ∈ (range L).filter (fun a => 2 ^ a * x % 3 ^ (n + 1) % 3 = 1),
          P a * syr (L + 1) P n (2 ^ a * x % 3 ^ (n + 1) / 3) :=
          sum_le_sum (fun a _ => mul_le_mul_of_nonneg_left (syr_mono_L L P hP n _) (hP a))
      _ ≤ ∑ a ∈ (range (L + 1)).filter (fun a => 2 ^ a * x % 3 ^ (n + 1) % 3 = 1),
          P a * syr (L + 1) P n (2 ^ a * x % 3 ^ (n + 1) / 3) :=
          sum_le_sum_of_subset_of_nonneg
            (filter_subset_filter _ (fun y hy => by simp only [mem_range] at hy ⊢; omega))
            (fun a _ _ => mul_nonneg (hP a) (syr_nonneg (L + 1) P hP n _))

theorem syr_half_ladder (L : ℕ) (P : ℕ → ℝ) (hP : ∀ a, 0 ≤ P a) (hP2 : ∀ a, P a ≤ 2 * P (a + 1))
    (n x : ℕ) : syr L P (n + 1) (2 * x % 3 ^ (n + 1)) ≤ 2 * syr (L + 1) P (n + 1) x := by
  have key : ∀ a, 2 ^ a * (2 * x % 3 ^ (n + 1)) % 3 ^ (n + 1) = 2 ^ (a + 1) * x % 3 ^ (n + 1) := by
    intro a
    rw [Nat.mul_mod, Nat.mod_mod, ← Nat.mul_mod]
    congr 1
    ring
  simp only [syr]
  rw [sum_filter, sum_filter, sum_range_succ']
  simp_rw [key]
  have h0 : 0 ≤ (if 2 ^ 0 * x % 3 ^ (n + 1) % 3 = 1 then
      P 0 * syr (L + 1) P n (2 ^ 0 * x % 3 ^ (n + 1) / 3) else 0) := by
    split_ifs
    · exact mul_nonneg (hP 0) (syr_nonneg (L + 1) P hP n _)
    · exact le_refl _
  have hs : ∑ a ∈ range L, (if 2 ^ (a + 1) * x % 3 ^ (n + 1) % 3 = 1 then
        P a * syr L P n (2 ^ (a + 1) * x % 3 ^ (n + 1) / 3) else 0) ≤
      2 * ∑ a ∈ range L, (if 2 ^ (a + 1) * x % 3 ^ (n + 1) % 3 = 1 then
        P (a + 1) * syr (L + 1) P n (2 ^ (a + 1) * x % 3 ^ (n + 1) / 3) else 0) := by
    rw [mul_sum]
    refine sum_le_sum (fun a _ => ?_)
    split_ifs
    · have h1 := syr_mono_L L P hP n (2 ^ (a + 1) * x % 3 ^ (n + 1) / 3)
      have h2 := syr_nonneg L P hP n (2 ^ (a + 1) * x % 3 ^ (n + 1) / 3)
      have h3 : 0 ≤ 2 * P (a + 1) := by linarith [hP (a + 1)]
      calc P a * syr L P n (2 ^ (a + 1) * x % 3 ^ (n + 1) / 3)
          ≤ (2 * P (a + 1)) * syr (L + 1) P n (2 ^ (a + 1) * x % 3 ^ (n + 1) / 3) :=
            mul_le_mul (hP2 a) h1 h2 h3
        _ = 2 * (P (a + 1) * syr (L + 1) P n (2 ^ (a + 1) * x % 3 ^ (n + 1) / 3)) := by ring
    · simp
  linarith

/-- Non-vacuity: the letter hypothesis holds for P a = 2^{-a} (and for Tao's P with P 0 = 0, a ≥ 1 part). -/
example : ∀ a : ℕ, (1 / 2 : ℝ) ^ a ≤ 2 * (1 / 2 : ℝ) ^ (a + 1) := fun a => by apply le_of_eq; ring

example : ∀ a : ℕ, (if a = 0 then (0 : ℝ) else (1 / 2 : ℝ) ^ a) ≤
    2 * (if a + 1 = 0 then (0 : ℝ) else (1 / 2 : ℝ) ^ (a + 1)) := by
  intro a
  rcases a with _ | a
  · norm_num
  · rw [if_neg (Nat.succ_ne_zero a), if_neg (Nat.succ_ne_zero (a + 1))]
    apply le_of_eq; ring
