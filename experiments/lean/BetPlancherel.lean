import BetPoissonElem
import Mathlib.Analysis.Fourier.ZMod

/-!
# Per-lag Plancherel for the twisted autocorrelation (Poisson identity, Fourier step)

For any `f : ZMod N → ℝ` and lag `s`, with the unnormalized DFT `𝓕 f k = Σ_j e(−jk/N) f j` (Mathlib `ZMod.dft`):

  `Σ_j f j · f (j + s) = N⁻¹ · Σ_k 𝓕f(k) · 𝓕f(−k) · e(ks/N)`        (`autocorr_plancherel`).

(For real `f`, `𝓕f(−k) = conj 𝓕f(k)`, so the weight is `|𝓕f(k)|²`.)

Transport (`C_plancherel`): if `ι : ℕ → ZMod 3^n` is a bijection of `[0, 3^n)` onto `ZMod 3^n` that conjugates the
twist `T_c` of `BetPoissonElem.C` to the shift by `c·s` (the discrete log `y ↦ log₄(1+3y)`, with `s = log₄ g²`, is
such a map), and `κ` is the level-`n` law read through `ι`, then
  `C_n(c) = N⁻¹ · Σ_k 𝓕κ(k) · 𝓕κ(−k) · e(k·c·s/N)`.
Together with `BetPoissonElem.Q_twist_expansion` this is the finite-letter Fourier form of the Poisson identity;
the existence of `ι` (4 generates the units ≡ 1 mod 3) is a separate step.
-/

open Finset ZMod

namespace BetPlancherel

variable {N : ℕ} [NeZero N]

/-- Orthogonality of the additive characters of `ZMod N`. -/
theorem char_sum (a : ZMod N) :
    ∑ k : ZMod N, (stdAddChar (k * a) : ℂ) = if a = 0 then (N : ℂ) else 0 := by
  rw [AddChar.sum_mulShift a (isPrimitive_stdAddChar N)]
  simp [ZMod.card]

theorem phase (j j' k s : ZMod N) :
    (stdAddChar (-(j * k)) : ℂ) * stdAddChar (-(j' * -k)) * stdAddChar (k * s) =
      stdAddChar (k * (j' - j + s)) := by
  rw [← AddChar.map_add_eq_mul, ← AddChar.map_add_eq_mul]
  congr 1
  ring

/-- **Autocorrelation Plancherel on `ZMod N`.** -/
theorem autocorr_plancherel (f : ZMod N → ℝ) (s : ZMod N) :
    ((∑ j : ZMod N, f j * f (j + s) : ℝ) : ℂ) =
      (N : ℂ)⁻¹ * ∑ k : ZMod N, 𝓕 (fun j => (f j : ℂ)) k * 𝓕 (fun j => (f j : ℂ)) (-k) *
        stdAddChar (k * s) := by
  set F : ZMod N → ℂ := fun j => (f j : ℂ) with hF
  have h1 : ∀ k : ZMod N, 𝓕 F k * 𝓕 F (-k) * stdAddChar (k * s) =
      ∑ j : ZMod N, ∑ j' : ZMod N, (F j * F j') * stdAddChar (k * (j' - j + s)) := by
    intro k
    rw [dft_apply, dft_apply, sum_mul, sum_mul]
    refine sum_congr rfl (fun j _ => ?_)
    rw [mul_sum, sum_mul]
    refine sum_congr rfl (fun j' _ => ?_)
    rw [← phase j j' k s]
    simp only [smul_eq_mul]
    ring
  have h2 : ∑ k : ZMod N, 𝓕 F k * 𝓕 F (-k) * stdAddChar (k * s) =
      ∑ j : ZMod N, ∑ j' : ZMod N, (F j * F j') * (if j' - j + s = 0 then (N : ℂ) else 0) := by
    rw [sum_congr rfl (fun k _ => h1 k), sum_comm]
    refine sum_congr rfl (fun j _ => ?_)
    rw [sum_comm]
    refine sum_congr rfl (fun j' _ => ?_)
    rw [← mul_sum, char_sum]
  have h3 : ∑ j : ZMod N, ∑ j' : ZMod N, (F j * F j') * (if j' - j + s = 0 then (N : ℂ) else 0) =
      (N : ℂ) * ∑ j' : ZMod N, F j' * F (j' + s) := by
    rw [sum_comm, mul_sum]
    refine sum_congr rfl (fun j' _ => ?_)
    have e : ∀ j : ZMod N, (j' - j + s = 0) ↔ (j' + s = j) := fun j => by
      constructor <;> intro h <;> linear_combination h
    simp_rw [e, mul_ite, mul_zero]
    rw [sum_ite_eq]
    simp only [mem_univ, ite_true]
    ring
  rw [h2, h3, ← mul_assoc, inv_mul_cancel₀ (by exact_mod_cast (NeZero.ne N)), one_mul]
  push_cast
  refine sum_congr rfl (fun j _ => ?_)
  simp [hF]

open BetDefs BetTwist

/-- **Per-lag Plancherel for the twisted autocorrelation `C_n(c)`**, through any bijection `ι` of `[0, 3^n)` onto
  `ZMod 3^n` that turns the twist `T_c` into the shift by `c·s`. -/
theorem C_plancherel (g L : ℕ) (P : ℕ → ℝ) (n c : ℕ) (ι : ℕ → ZMod (3 ^ n)) (s : ZMod (3 ^ n))
    (κ : ZMod (3 ^ n) → ℝ)
    (hinj : Set.InjOn ι (range (3 ^ n) : Set ℕ)) (hsurj : ∀ x : ZMod (3 ^ n), ∃ y < 3 ^ n, ι y = x)
    (htw : ∀ y < 3 ^ n, twist g n c y < 3 ^ n ∧ ι (twist g n c y) = ι y + (c : ZMod (3 ^ n)) * s)
    (hκ : ∀ y < 3 ^ n, syrg g L P n y = κ (ι y)) :
    ((BetPoissonElem.C g L P n c : ℝ) : ℂ) =
      ((3 ^ n : ℕ) : ℂ)⁻¹ * ∑ k : ZMod (3 ^ n), 𝓕 (fun j => (κ j : ℂ)) k * 𝓕 (fun j => (κ j : ℂ)) (-k) *
        stdAddChar (k * ((c : ZMod (3 ^ n)) * s)) := by
  rw [← autocorr_plancherel κ ((c : ZMod (3 ^ n)) * s)]
  congr 1
  unfold BetPoissonElem.C
  refine Finset.sum_nbij ι (fun y _ => mem_univ _) hinj ?_ ?_
  · intro x _
    obtain ⟨y, hy, rfl⟩ := hsurj x
    exact ⟨y, by simpa using hy, rfl⟩
  · intro y hy
    have hy' : y < 3 ^ n := by simpa using hy
    obtain ⟨ht, he⟩ := htw y hy'
    rw [hκ y hy', hκ _ ht, he]

end BetPlancherel
