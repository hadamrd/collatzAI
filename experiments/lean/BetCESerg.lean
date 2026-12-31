import BetWords
import BetCEJet

/-!
# Lemma CE, step 1 on the law's own offset `BetWords.serg` (l2_geometry §7.8e)

`serg g m a = Σ_{i<m} 3^i (g⁻¹)^{S_i}` with S_i = a₀ + … + a_i is the offset used by `BetKinf.lawInf`.
Its derivative variable is `zerg g m a = Σ_{i<m} 3^i S_i (g⁻¹)^{S_i}` (= −g ∂/∂g of serg).

* `inv_shift`  : in ZMod 3^m with m ≤ 2h and 3 ∤ g, (g(1 + 3^h t))⁻¹ = g⁻¹(1 − 3^h t).
* `serg_jet`   : serg (g(1 + 3^h t)) m a = serg g m a − 3^h t · zerg g m a, for every letter sequence a.

So, word by word, the law at g_t = g(1 + 3^h t) is the push-forward of the word measure under
serg g − 3^h t·zerg g (the paper's Y_t ≡ Y₀ − 3^h t Z). Step 2 is `BetCELog`; the slice relabelling is not here.
-/

open Finset

namespace BetCESerg

open BetWords

/-- Derivative variable of `serg`. -/
noncomputable def zerg (g m : ℕ) (a : ℕ → ℕ) : ZMod (3 ^ m) :=
  ∑ i ∈ range m, (3 : ZMod (3 ^ m)) ^ i * ((∑ j ∈ range (i + 1), a j : ℕ) : ZMod (3 ^ m)) *
    (((g : ℕ) : ZMod (3 ^ m))⁻¹) ^ (∑ j ∈ range (i + 1), a j)

theorem eps_sq {m h : ℕ} (hmh : m ≤ 2 * h) (t : ZMod (3 ^ m)) : ((3 : ZMod (3 ^ m)) ^ h * t) ^ 2 = 0 := by
  have h0 : ((3 : ZMod (3 ^ m)) ^ (2 * h)) = 0 := by
    obtain ⟨k, hk⟩ := Nat.exists_eq_add_of_le hmh
    rw [hk, pow_add]
    have : ((3 : ZMod (3 ^ m)) ^ m) = 0 := by exact_mod_cast ZMod.natCast_self (3 ^ m)
    rw [this, zero_mul]
  calc ((3 : ZMod (3 ^ m)) ^ h * t) ^ 2 = 3 ^ (2 * h) * t ^ 2 := by ring
    _ = 0 := by rw [h0, zero_mul]

theorem inv_shift {m h : ℕ} (hmh : m ≤ 2 * h) {g : ℕ} (hg : Nat.Coprime 3 g) (t : ℕ) :
    (((g * (1 + 3 ^ h * t) : ℕ) : ZMod (3 ^ m)))⁻¹ =
      ((g : ℕ) : ZMod (3 ^ m))⁻¹ * (1 - 3 ^ h * (t : ZMod (3 ^ m))) := by
  rcases Nat.eq_zero_or_pos h with rfl | hh
  · have : m = 0 := by omega
    subst this
    have : Subsingleton (ZMod (3 ^ 0)) := by rw [pow_zero]; infer_instance
    exact Subsingleton.elim _ _
  have hg' : Nat.Coprime 3 (g * (1 + 3 ^ h * t)) := by
    refine Nat.Coprime.mul_right hg ?_
    rw [Nat.Prime.coprime_iff_not_dvd Nat.prime_three]
    have h3 : 3 ∣ 3 ^ h * t := Dvd.dvd.mul_right (dvd_pow_self 3 (by omega)) t
    omega
  have h1 := g_mul_inv hg' m
  have h2 := g_mul_inv hg m
  have hε := eps_sq hmh (t : ZMod (3 ^ m))
  set G := (((g * (1 + 3 ^ h * t) : ℕ) : ZMod (3 ^ m)))
  set c := ((g : ℕ) : ZMod (3 ^ m))⁻¹
  have hG : G = ((g : ℕ) : ZMod (3 ^ m)) * (1 + 3 ^ h * (t : ZMod (3 ^ m))) := by simp [G]
  have hprod : G * (c * (1 - 3 ^ h * (t : ZMod (3 ^ m)))) = 1 := by
    rw [hG]; linear_combination (1 - ((3 : ZMod (3 ^ m)) ^ h * t) ^ 2) * h2 - hε
  calc G⁻¹ = G⁻¹ * (G * (c * (1 - 3 ^ h * (t : ZMod (3 ^ m))))) := by rw [hprod, mul_one]
    _ = (G * G⁻¹) * (c * (1 - 3 ^ h * (t : ZMod (3 ^ m)))) := by ring
    _ = c * (1 - 3 ^ h * (t : ZMod (3 ^ m))) := by rw [h1, one_mul]

theorem serg_jet {m h : ℕ} (hmh : m ≤ 2 * h) {g : ℕ} (hg : Nat.Coprime 3 g) (t : ℕ) (a : ℕ → ℕ) :
    serg (g * (1 + 3 ^ h * t)) m a = serg g m a - 3 ^ h * (t : ZMod (3 ^ m)) * zerg g m a := by
  have hε := eps_sq hmh (t : ZMod (3 ^ m))
  unfold serg zerg
  rw [inv_shift hmh hg t, mul_sum, ← sum_sub_distrib]
  refine sum_congr rfl (fun i _ => ?_)
  rw [mul_pow, BetCEJet.one_sub_pow hε]
  ring
