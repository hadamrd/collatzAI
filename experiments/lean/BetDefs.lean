import PhaseEdgesQ
import EQexp

/-!
# Bet 2′ / Theorem A in Lean, step A0 + A1 (orders (13) item 1; plan `paper/bet2prime_lean_plan.md`)

The E-chain law `syr L P n x` (PhaseEdgesQ) is Tao's law with multiplier 2. Theorem A averages over the multiplier,
so we need the same law with an arbitrary multiplier `g` coprime to 3 (g ≡ 2 mod 3 is the minus half).

* `syrg g L P n x` : mass of residue x < 3^n of Y_g = Σ 3^i g^{-(a₁+…+a_{i+1})}, letters a ∈ [0, L) with weights P.
  Recursion Y_{aω} = g^{-a}(1 + 3Y_ω): x is valid for letter a iff g^a x ≡ 1 (mod 3), child (g^a x − 1)/3 mod 3^n.
* `branch_sum_g` : for g coprime to 3, each branch is a bijection onto the residues of the previous level.
* `Q_expansion_g` (A1) : Q_{n+1}(g) = 3 Σ_a P(a)² · Q_n(g) + X_n(g), the exact diagonal/off-diagonal split.
* `syrg_two` : `syrg 2 = syr` (the port is faithful to the E-chain).
-/

open Finset

namespace BetDefs

noncomputable def syrg (g L : ℕ) (P : ℕ → ℝ) : ℕ → ℕ → ℝ
  | 0, x => if x = 0 then 1 else 0
  | n + 1, x => ∑ a ∈ (range L).filter (fun a => g ^ a * x % 3 ^ (n + 1) % 3 = 1),
      P a * syrg g L P n (g ^ a * x % 3 ^ (n + 1) / 3)

theorem syrg_two (L : ℕ) (P : ℕ → ℝ) : ∀ n x, syrg 2 L P n x = syr L P n x
  | 0, x => by simp [syrg, syr]
  | n + 1, x => by
    simp only [syrg, syr]
    exact sum_congr rfl (fun a _ => by rw [syrg_two L P n])

theorem mul_pow_inj (g n a x x' : ℕ) (hg : Nat.Coprime 3 g) (hx : x < 3 ^ (n + 1)) (hx' : x' < 3 ^ (n + 1))
    (h : g ^ a * x % 3 ^ (n + 1) = g ^ a * x' % 3 ^ (n + 1)) : x = x' := by
  have hc : Nat.gcd (3 ^ (n + 1)) (g ^ a) = 1 := Nat.Coprime.pow _ _ hg
  have := Nat.ModEq.cancel_left_of_coprime hc h
  unfold Nat.ModEq at this
  rwa [Nat.mod_eq_of_lt hx, Nat.mod_eq_of_lt hx'] at this

theorem branch_sum_g (g n a : ℕ) (hg : Nat.Coprime 3 g) (f : ℕ → ℝ) :
    ∑ x ∈ (range (3 ^ (n + 1))).filter (fun x => g ^ a * x % 3 ^ (n + 1) % 3 = 1),
        f (g ^ a * x % 3 ^ (n + 1) / 3) = ∑ y ∈ range (3 ^ n), f y := by
  set M := 3 ^ (n + 1) with hM
  have hM3 : M = 3 * 3 ^ n := by rw [hM, pow_succ]; ring
  have hsurj : ∀ t ∈ range M, ∃ x ∈ range M, t = g ^ a * x % M := by
    intro t ht
    have := Finset.surj_on_of_inj_on_of_card_le (s := range M) (t := range M)
      (fun x _ => g ^ a * x % M)
      (fun x _ => mem_range.mpr (Nat.mod_lt _ (by positivity)))
      (fun x₁ x₂ h₁ h₂ h => mul_pow_inj g n a x₁ x₂ hg (mem_range.mp h₁) (mem_range.mp h₂) h)
      le_rfl t ht
    obtain ⟨x, hx, hxt⟩ := this
    exact ⟨x, hx, hxt⟩
  have step1 : ∑ x ∈ (range M).filter (fun x => g ^ a * x % M % 3 = 1), f (g ^ a * x % M / 3) =
      ∑ t ∈ (range M).filter (fun t => t % 3 = 1), f (t / 3) := by
    refine sum_bij (fun x _ => g ^ a * x % M) ?_ ?_ ?_ ?_
    · intro x hx
      simp only [mem_filter, mem_range] at hx ⊢
      exact ⟨Nat.mod_lt _ (by positivity), hx.2⟩
    · intro x₁ h₁ x₂ h₂ h
      simp only [mem_filter, mem_range] at h₁ h₂
      exact mul_pow_inj g n a x₁ x₂ hg h₁.1 h₂.1 h
    · intro t ht
      simp only [mem_filter, mem_range] at ht
      obtain ⟨x, hx, hxt⟩ := hsurj t (mem_range.mpr ht.1)
      refine ⟨x, ?_, hxt.symm⟩
      simp only [mem_filter, mem_range]
      exact ⟨mem_range.mp hx, hxt ▸ ht.2⟩
    · intro x _; rfl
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

/-- Branch piece of letter a at level n+1, multiplier g. -/
noncomputable def gbrg (g L : ℕ) (P : ℕ → ℝ) (n a x : ℕ) : ℝ :=
  if g ^ a * x % 3 ^ (n + 1) % 3 = 1 then P a * syrg g L P n (g ^ a * x % 3 ^ (n + 1) / 3) else 0

/-- Normalized collision energy Q_n(g) = 3^n Σ_x law(x)². -/
noncomputable def Qgm (g L : ℕ) (P : ℕ → ℝ) (n : ℕ) : ℝ := 3 ^ n * ∑ x ∈ range (3 ^ n), (syrg g L P n x) ^ 2

/-- Off-diagonal part X_n(g) = 3^{n+1} Σ_x Σ_{a ≠ b} piece_a(x) piece_b(x). -/
noncomputable def Xg (g L : ℕ) (P : ℕ → ℝ) (n : ℕ) : ℝ :=
  3 ^ (n + 1) * ∑ x ∈ range (3 ^ (n + 1)), offd (range L) (fun a => gbrg g L P n a x)

theorem syrg_succ_eq (g L : ℕ) (P : ℕ → ℝ) (n x : ℕ) :
    syrg g L P (n + 1) x = ∑ a ∈ range L, gbrg g L P n a x := by
  simp only [syrg, gbrg]
  rw [sum_filter]

theorem syrg_nonneg (g L : ℕ) (P : ℕ → ℝ) (hP : ∀ a, 0 ≤ P a) : ∀ n x, 0 ≤ syrg g L P n x
  | 0, x => by simp only [syrg]; split_ifs <;> norm_num
  | n + 1, x => by
    simp only [syrg]
    exact sum_nonneg (fun a _ => mul_nonneg (hP a) (syrg_nonneg g L P hP n _))

theorem gbrg_nonneg (g L : ℕ) (P : ℕ → ℝ) (hP : ∀ a, 0 ≤ P a) (n a x : ℕ) : 0 ≤ gbrg g L P n a x := by
  unfold gbrg
  split_ifs
  · exact mul_nonneg (hP a) (syrg_nonneg g L P hP n _)
  · exact le_refl 0

theorem gbrg_sq_sum (g L : ℕ) (P : ℕ → ℝ) (hg : Nat.Coprime 3 g) (n a : ℕ) :
    ∑ x ∈ range (3 ^ (n + 1)), (gbrg g L P n a x) ^ 2
      = P a ^ 2 * ∑ y ∈ range (3 ^ n), (syrg g L P n y) ^ 2 := by
  have h := branch_sum_g g n a hg (fun y => P a ^ 2 * (syrg g L P n y) ^ 2)
  rw [mul_sum, ← h, sum_filter]
  refine sum_congr rfl (fun x _ => ?_)
  unfold gbrg
  split_ifs <;> ring

/-- **A1.** Exact split Q_{n+1}(g) = A₂(P)·Q_n(g) + X_n(g) for any multiplier g coprime to 3. -/
theorem Q_expansion_g (g L : ℕ) (P : ℕ → ℝ) (hg : Nat.Coprime 3 g) (n : ℕ) :
    Qgm g L P (n + 1) = 3 * (∑ a ∈ range L, P a ^ 2) * Qgm g L P n + Xg g L P n := by
  have hdiag : ∑ x ∈ range (3 ^ (n + 1)), ∑ a ∈ range L, (gbrg g L P n a x) ^ 2 =
      (∑ a ∈ range L, P a ^ 2) * ∑ y ∈ range (3 ^ n), (syrg g L P n y) ^ 2 := by
    rw [sum_comm, sum_mul]
    exact sum_congr rfl (fun a _ => gbrg_sq_sum g L P hg n a)
  unfold Qgm Xg offd
  simp_rw [syrg_succ_eq]
  rw [sum_sub_distrib, hdiag, pow_succ]
  ring

theorem Xg_nonneg (g L : ℕ) (P : ℕ → ℝ) (hP : ∀ a, 0 ≤ P a) (n : ℕ) : 0 ≤ Xg g L P n := by
  unfold Xg
  exact mul_nonneg (by positivity)
    (sum_nonneg (fun x _ => offd_nonneg _ _ (fun a _ => gbrg_nonneg g L P hP n a x)))

/-- Total mass is (Σ P)^n for any multiplier coprime to 3. -/
theorem syrg_mass (g L : ℕ) (P : ℕ → ℝ) (hg : Nat.Coprime 3 g) :
    ∀ n, ∑ x ∈ range (3 ^ n), syrg g L P n x = (∑ a ∈ range L, P a) ^ n
  | 0 => by simp [syrg]
  | n + 1 => by
    simp_rw [syrg_succ_eq]
    rw [sum_comm]
    have key : ∀ a ∈ range L, ∑ x ∈ range (3 ^ (n + 1)), gbrg g L P n a x
        = P a * (∑ b ∈ range L, P b) ^ n := by
      intro a _
      calc ∑ x ∈ range (3 ^ (n + 1)), gbrg g L P n a x
          = ∑ x ∈ (range (3 ^ (n + 1))).filter (fun x => g ^ a * x % 3 ^ (n + 1) % 3 = 1),
              P a * syrg g L P n (g ^ a * x % 3 ^ (n + 1) / 3) := by
            rw [sum_filter]; exact sum_congr rfl (fun x _ => by unfold gbrg; rfl)
        _ = ∑ y ∈ range (3 ^ n), P a * syrg g L P n y :=
            branch_sum_g g n a hg (fun y => P a * syrg g L P n y)
        _ = P a * (∑ b ∈ range L, P b) ^ n := by rw [← mul_sum, syrg_mass g L P hg n]
    rw [sum_congr rfl key, ← sum_mul]
    ring

end BetDefs
