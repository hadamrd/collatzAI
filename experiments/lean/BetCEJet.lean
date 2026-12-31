import Mathlib

/-!
# Lemma CE, step 1: the first-order jet of the word offset in the parameter g (l2_geometry §7.8e)

A word is a list of letters `w = [a₁, …, a_k]`; `c` plays g⁻¹. The 3-adic offset and its derivative variable are
* `off c (a :: w) = c^a · (1 + 3·off c w)`,                        (`off c w = Σ_i 3^i c^{a₁+…+a_{i+1}}`)
* `dZ c (a :: w)  = c^a · (a·(1 + 3·off c w) + 3·dZ c w)`,          (Z = −g ∂Y/∂g, the self-similar rule of §7.8e)
both `0` on the empty word.

* `off_jet` (any commutative ring): if ε² = 0 then off (c(1−ε)) w = off c w − ε·dZ c w.
* `off_jet_three` (the 3-adic instance used by Lemma CE): in ZMod 3^m, if 2h ≥ m, g·c = 1 and
  g' = g(1 + 3^h t), then c' = c(1 − 3^h t) is the inverse of g' and off c' w = off c w − 3^h t · dZ c w.

Scope: step 1 of the paper proof of Lemma CE (the binomial step). The log-linearization (step 2) and the
Fourier-slice relabelling (step 3) are not here. Audit: e468 (exact; wrong variants 2h = m − 1, no a-term and
sign + all fail).
-/

namespace BetCEJet

variable {R : Type*} [CommRing R]

/-- Word offset: `off c (a :: w) = c^a (1 + 3 off c w)`. -/
def off (c : R) : List ℕ → R
  | [] => 0
  | a :: w => c ^ a * (1 + 3 * off c w)

/-- Derivative variable: `dZ c (a :: w) = c^a (a (1 + 3 off c w) + 3 dZ c w)`. -/
def dZ (c : R) : List ℕ → R
  | [] => 0
  | a :: w => c ^ a * ((a : R) * (1 + 3 * off c w) + 3 * dZ c w)

/-- (1 − ε)^a = 1 − aε when ε² = 0. -/
theorem one_sub_pow {ε : R} (hε : ε ^ 2 = 0) (a : ℕ) : (1 - ε) ^ a = 1 - (a : R) * ε := by
  induction a with
  | zero => simp
  | succ a ih =>
    rw [pow_succ, ih]; push_cast
    linear_combination (a : R) * hε

/-- The first-order jet of the offset (dual numbers). -/
theorem off_jet {ε : R} (hε : ε ^ 2 = 0) (c : R) : ∀ w : List ℕ, off (c * (1 - ε)) w = off c w - ε * dZ c w
  | [] => by simp [off, dZ]
  | a :: w => by
    simp only [off, dZ]
    rw [off_jet hε c w, mul_pow, one_sub_pow hε a]
    linear_combination ((3 : R) * (a : R) * c ^ a * dZ c w) * hε

/-- 3-adic instance: in ZMod 3^m with 2h ≥ m, the offset at g(1 + 3^h t) is the offset at g minus 3^h t times the
derivative variable at g, word by word; and c(1 − 3^h t) is the inverse of g(1 + 3^h t). -/
theorem off_jet_three {m h : ℕ} (hmh : m ≤ 2 * h) (g c t : ZMod (3 ^ m)) (hgc : g * c = 1) :
    (g * (1 + 3 ^ h * t)) * (c * (1 - 3 ^ h * t)) = 1 ∧
    ∀ w : List ℕ, off (c * (1 - 3 ^ h * t)) w = off c w - 3 ^ h * t * dZ c w := by
  have hε : ((3 : ZMod (3 ^ m)) ^ h * t) ^ 2 = 0 := by
    have h0 : ((3 : ZMod (3 ^ m)) ^ (2 * h)) = 0 := by
      obtain ⟨k, hk⟩ := Nat.exists_eq_add_of_le hmh
      rw [hk, pow_add]
      have : ((3 : ZMod (3 ^ m)) ^ m) = 0 := by exact_mod_cast ZMod.natCast_self (3 ^ m)
      rw [this, zero_mul]
    calc ((3 : ZMod (3 ^ m)) ^ h * t) ^ 2 = 3 ^ (2 * h) * t ^ 2 := by ring
      _ = 0 := by rw [h0, zero_mul]
  refine ⟨?_, off_jet hε c⟩
  linear_combination (1 - ((3 : ZMod (3 ^ m)) ^ h * t) ^ 2) * hgc - hε
