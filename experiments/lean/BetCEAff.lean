import BetCESerg
import BetCELog

/-!
# Lemma CE, steps 1+2 assembled: the discrete log of 1 + 3Y is affine along the class g(1 + 3^h t)

In R = ZMod 3^n (n = level), W(g) = 1 + 3·serg g n a (the level-n value of 1 + 3Y_g for the letter sequence a),
Z = zerg g n a (the derivative variable). For n ≤ 2h (`BetCESerg.serg_jet` at level n):
* `unit_one_add_three` : 1 + 3s is a unit of ZMod 3^n.
* `W_shift` : W(g(1+3^h t)) = W(g)·(1 + 3^{h+1} y) with y = −t·Z·W(g)⁻¹.
* **`ce_log_affine`** : there is u ≡ 1 (mod 3) such that for every v with v·u ≡ 1 (mod 3^{n−h−1}), if 4^{e₀} = W(g) then
  4^{e₀ + 3^h·(v·y)} = W(g(1+3^h t)): the discrete log moves by the linear amount 3^h·v·y(t).
  Since y is linear in t, this is the paper's L_t = L_0 − 3^h t ζ (l2_geometry §7.8e, steps 1–2).
Scope: hypothesis n ≤ 2h, one level short of the paper's sharp 2h ≥ n − 1 (the boundary case needs the jet only mod
3^{n−1}, which is not packaged here). Step 3 (Fourier-slice relabelling) is not here; the 2026-12-21 review rates CE as a
relabelling that does not reduce (P).
-/

open Finset BetWords

namespace BetCEAff

open BetCESerg BetCELog

theorem unit_one_add_three (n : ℕ) (s : ZMod (3 ^ n)) : IsUnit (1 + 3 * s) := by
  have h := geom_sum_mul_neg (-(3 * s)) n
  have h0 : (-(3 * s)) ^ n = 0 := by
    rw [neg_pow, mul_pow]
    have : (3 : ZMod (3 ^ n)) ^ n = 0 := by exact_mod_cast ZMod.natCast_self (3 ^ n)
    rw [this]; ring
  rw [h0, sub_zero, sub_neg_eq_add, mul_comm] at h
  exact IsUnit.of_mul_eq_one _ h

/-- The class shift of W = 1 + 3Y. -/
theorem W_shift {n h : ℕ} (hnh : n ≤ 2 * h) {g : ℕ} (hg : Nat.Coprime 3 g) (t : ℕ) (a : ℕ → ℕ) :
    1 + 3 * serg (g * (1 + 3 ^ h * t)) n a =
      (1 + 3 * serg g n a) * (1 + 3 ^ (h + 1) *
        (-(t : ZMod (3 ^ n)) * zerg g n a * (1 + 3 * serg g n a)⁻¹)) := by
  have hu := unit_one_add_three n (serg g n a)
  have hinv : (1 + 3 * serg g n a) * (1 + 3 * serg g n a)⁻¹ = 1 := ZMod.mul_inv_of_unit _ hu
  rw [serg_jet hnh hg t a]
  linear_combination ((3 : ZMod (3 ^ n)) ^ (h + 1) * (t : ZMod (3 ^ n)) * zerg g n a) * hinv

/-- **Lemma CE, steps 1+2**: the discrete log of 1 + 3Y is affine along the class. -/
theorem ce_log_affine {n h : ℕ} (hnh : n ≤ 2 * h) {g : ℕ} (hg : Nat.Coprime 3 g) :
    ∃ u : ℕ, u % 3 = 1 ∧ ∀ v : ℕ, (3 ^ (n - h - 1) : ℤ) ∣ (v * u : ℤ) - 1 →
      ∀ (t : ℕ) (a : ℕ → ℕ) (e₀ : ℕ), (4 : ZMod (3 ^ n)) ^ e₀ = 1 + 3 * serg g n a →
        (4 : ZMod (3 ^ n)) ^ (e₀ + 3 ^ h * (v *
          (-(t : ZMod (3 ^ n)) * zerg g n a * (1 + 3 * serg g n a)⁻¹).val)) =
          1 + 3 * serg (g * (1 + 3 ^ h * t)) n a := by
  obtain ⟨u, hu3, hl⟩ := dlog_lin (n := n) (h := h) (by omega)
  refine ⟨u, hu3, fun v hv t a e₀ he => ?_⟩
  rw [pow_add, he, hl v hv, ZMod.natCast_zmod_val, W_shift hnh hg t a]

end BetCEAff
