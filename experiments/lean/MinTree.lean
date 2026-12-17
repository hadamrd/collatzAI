import Mathlib

/-!
# KL without the min: the abstract core of Theorem 13 (`paper/kl_limit_theory.md`)

`L` is a positive (monotone) linear operator on real functions; in the application it is the backward-tree operator
`(L c)(m) = λ⁻² c(4m) + [m ≡ 2 mod 9] λ^(α−2) c((4m−2)/3) + [m ≡ 8 mod 9] λ^(α−1) c((2m−1)/3)` and `L^n 1` is the
λ-weighted size of the depth-`n` backward tree of a 3-adic root.

* `cert_le`      : if `u ≤ L^n u` then `c = Σ_{j<n} L^j u` satisfies `c ≤ L c`   (a certificate from a thick tree).
* `lower_bound`  : if `c ≤ L c` and `m ≤ c ≤ M` then `m/M ≤ L^n 1` for every `n`  (a certificate forces thick trees).
* `supermul`     : `a ≤ L^n 1`, `b ≤ L^m 1`  ⇒  `ab ≤ L^(n+m) 1`                   (so the minimal growth rate exists).
-/

namespace MinTree
open Finset

variable {ι : Type*}

/-- The truncated resolvent `Σ_{j<n} L^j u`. -/
def cert (L : (ι → ℝ) →ₗ[ℝ] (ι → ℝ)) (u : ι → ℝ) (n : ℕ) : ι → ℝ := ∑ j ∈ range n, (L ^ j) u

lemma pow_succ_apply (L : (ι → ℝ) →ₗ[ℝ] (ι → ℝ)) (n : ℕ) (u : ι → ℝ) : (L ^ (n + 1)) u = L ((L ^ n) u) := by
  rw [pow_succ']; rfl

theorem telescope (L : (ι → ℝ) →ₗ[ℝ] (ι → ℝ)) (u : ι → ℝ) (n : ℕ) :
    L (cert L u n) - cert L u n = (L ^ n) u - u := by
  induction n with
  | zero => simp [cert]
  | succ n ih =>
    unfold cert at *
    rw [sum_range_succ, map_add, ← pow_succ_apply]
    linear_combination ih

/-- **Certificate from a thick tree.** -/
theorem cert_le (L : (ι → ℝ) →ₗ[ℝ] (ι → ℝ)) (u : ι → ℝ) (n : ℕ) (h : u ≤ (L ^ n) u) :
    cert L u n ≤ L (cert L u n) := by
  have h2 : 0 ≤ L (cert L u n) - cert L u n := by rw [telescope]; exact sub_nonneg.mpr h
  exact sub_nonneg.mp h2

lemma pow_monotone {L : (ι → ℝ) →ₗ[ℝ] (ι → ℝ)} (hL : Monotone L) (n : ℕ) : Monotone (L ^ n) := by
  induction n with
  | zero => intro a b h; simpa using h
  | succ n ih => intro a b h; rw [pow_succ_apply, pow_succ_apply]; exact hL (ih h)

lemma iterate_le {L : (ι → ℝ) →ₗ[ℝ] (ι → ℝ)} (hL : Monotone L) {c : ι → ℝ} (hc : c ≤ L c) (n : ℕ) :
    c ≤ (L ^ n) c := by
  induction n with
  | zero => simp
  | succ n ih => rw [pow_succ_apply]; exact hc.trans (hL ih)

/-- **A certificate forces thick trees.** -/
theorem lower_bound {L : (ι → ℝ) →ₗ[ℝ] (ι → ℝ)} (hL : Monotone L) {c : ι → ℝ} (hc : c ≤ L c) {m M : ℝ}
    (hM : 0 < M) (hlo : ∀ i, m ≤ c i) (hhi : ∀ i, c i ≤ M) (n : ℕ) (i : ι) :
    m / M ≤ (L ^ n) (1 : ι → ℝ) i := by
  have h1 := iterate_le hL hc n i
  have h2 : (L ^ n) c ≤ (L ^ n) (M • (1 : ι → ℝ)) := pow_monotone hL n (fun i => by simpa using hhi i)
  have h3 := h2 i
  rw [map_smul] at h3
  simp only [Pi.smul_apply, smul_eq_mul] at h3
  rw [div_le_iff₀ hM]
  linarith [hlo i]

/-- **Supermultiplicativity** of the minimal tree size. -/
theorem supermul {L : (ι → ℝ) →ₗ[ℝ] (ι → ℝ)} (hL : Monotone L) {a b : ℝ} (hb : 0 ≤ b) {n m : ℕ}
    (hn : a • (1 : ι → ℝ) ≤ (L ^ n) 1) (hm : b • (1 : ι → ℝ) ≤ (L ^ m) 1) :
    (a * b) • (1 : ι → ℝ) ≤ (L ^ (n + m)) 1 := by
  calc (a * b) • (1 : ι → ℝ) = b • (a • (1 : ι → ℝ)) := by rw [mul_comm, mul_smul]
    _ ≤ b • (L ^ n) 1 := smul_le_smul_of_nonneg_left hn hb
    _ = (L ^ n) (b • (1 : ι → ℝ)) := (map_smul _ _ _).symm
    _ ≤ (L ^ n) ((L ^ m) 1) := pow_monotone hL n hm
    _ = (L ^ (n + m)) 1 := by rw [pow_add]; rfl

end MinTree

#print axioms MinTree.cert_le
#print axioms MinTree.lower_bound
#print axioms MinTree.supermul
