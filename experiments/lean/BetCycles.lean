import Mathlib.Algebra.Order.Field.Basic
import Mathlib.Algebra.Order.Field.Power
import Mathlib.Algebra.BigOperators.Group.List.Basic
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp

/-!
# Track X closing lemma (orders (11) item 1): cheap cycle words ⟺ negative cycles at θ = ½

Words `w = [w₁,…,w_k]` of positive letters act by `φ_w = φ_{w₁} ∘ … ∘ φ_{w_k}`,
`φ_a(y) = (3y + 1)/2^a` (over ℚ). `φ_w` is affine, `y ↦ α y + β` with `α = 3^k/2^S`, `S = Σ wᵢ`,
and `β > 0`. Its fixed point `fixW w = β/(1 − α)` is a rational cycle point of the word maps.
Weights: `P(a) = (1−θ) θ^(a−1)`, `P(w) = ∏ P(wᵢ) = (1−θ)^k θ^(S−k)`.

* `fixW_neg_iff` : `fixW w < 0 ↔ 2^S < 3^k` (for `w ≠ []`).
* `Pw_half`      : at θ = ½, `P(w) = (1/2)^S`.
* `cheap_half_iff_neg` : at θ = ½, `P(w) > 3^(−k)` (i.e. `P(w)^(1/k) > 1/3`, "cheap") `↔ fixW w < 0`.
* `rho_two_never_cheap` : if `S = 2k` (ρ = 2) then `P(w) < 3^(−k)` for every θ ∈ [0,1].
-/

namespace BetCycles

/-- Affine coefficients `(α, β)` of `φ_w` (first letter applied last, as in `Y = φ_{a₁}(Y')`). -/
def aff : List ℕ → ℚ × ℚ
  | [] => (1, 0)
  | a :: w => (3 * (aff w).1 / 2 ^ a, (3 * (aff w).2 + 1) / 2 ^ a)

theorem aff_fst (w : List ℕ) : (aff w).1 = 3 ^ w.length / 2 ^ w.sum := by
  induction w with
  | nil => simp [aff]
  | cons a w ih =>
    simp only [aff, ih, List.length_cons, List.sum_cons, pow_succ, pow_add]
    field_simp

theorem aff_snd_pos (w : List ℕ) (hw : w ≠ []) : 0 < (aff w).2 := by
  induction w with
  | nil => exact absurd rfl hw
  | cons a w ih =>
    simp only [aff]
    rcases w with _ | ⟨b, w⟩
    · simp [aff]
    · have := ih (List.cons_ne_nil b w); positivity

theorem aff_snd_nonneg (w : List ℕ) : 0 ≤ (aff w).2 := by
  rcases w with _ | ⟨a, w⟩
  · simp [aff]
  · exact (aff_snd_pos _ (List.cons_ne_nil a w)).le

/-- The fixed point of `φ_w`. -/
def fixW (w : List ℕ) : ℚ := (aff w).2 / (1 - (aff w).1)

theorem fixW_spec (w : List ℕ) (h : (aff w).1 ≠ 1) :
    (aff w).1 * fixW w + (aff w).2 = fixW w := by
  unfold fixW
  have : (1 - (aff w).1) ≠ 0 := sub_ne_zero.mpr (Ne.symm h)
  field_simp
  ring

/-- **Sign of the cycle point**: negative iff `2^S < 3^k`. -/
theorem fixW_neg_iff (w : List ℕ) (hw : w ≠ []) :
    fixW w < 0 ↔ (2 : ℚ) ^ w.sum < 3 ^ w.length := by
  have hb := aff_snd_pos w hw
  have h2 : (0 : ℚ) < 2 ^ w.sum := by positivity
  rw [fixW, aff_fst, div_neg_iff]
  constructor
  · rintro (⟨_, h⟩ | ⟨h, _⟩)
    · rw [sub_neg, one_lt_div h2] at h; exact h
    · exact absurd h (not_lt.mpr hb.le)
  · intro h
    left; refine ⟨hb, ?_⟩
    rw [sub_neg, one_lt_div h2]; exact h

/-- Word weight `P(w) = ∏ (1−θ) θ^(a−1)`. -/
def Pw (θ : ℚ) : List ℕ → ℚ
  | [] => 1
  | a :: w => (1 - θ) * θ ^ (a - 1) * Pw θ w

/-- Closed form `P(w) = (1−θ)^k θ^(S−k)` for positive letters. -/
theorem Pw_closed (θ : ℚ) (w : List ℕ) (hpos : ∀ a ∈ w, 1 ≤ a) :
    Pw θ w = (1 - θ) ^ w.length * θ ^ (w.sum - w.length) := by
  induction w with
  | nil => simp [Pw]
  | cons a w ih =>
    have ha : 1 ≤ a := hpos a (List.mem_cons_self ..)
    have hw : ∀ b ∈ w, 1 ≤ b := fun b hb => hpos b (List.mem_cons_of_mem _ hb)
    have hsum : w.length ≤ w.sum := by
      clear ih hpos
      induction w with
      | nil => simp
      | cons b w ih2 =>
        have hb := hw b (List.mem_cons_self ..)
        have := ih2 (fun c hc => hw c (List.mem_cons_of_mem _ hc))
        simp only [List.length_cons, List.sum_cons]; omega
    rw [Pw, ih hw, List.length_cons, List.sum_cons]
    have hexp : a + w.sum - (w.length + 1) = (a - 1) + (w.sum - w.length) := by omega
    rw [hexp, pow_add, pow_succ]; ring

/-- At θ = ½: `P(w) = (1/2)^S`. -/
theorem Pw_half (w : List ℕ) (hpos : ∀ a ∈ w, 1 ≤ a) : Pw (1 / 2) w = (1 / 2) ^ w.sum := by
  induction w with
  | nil => simp [Pw]
  | cons a w ih =>
    have ha : 1 ≤ a := hpos a (List.mem_cons_self ..)
    rw [Pw, ih (fun b hb => hpos b (List.mem_cons_of_mem _ hb)), List.sum_cons, pow_add]
    obtain ⟨c, rfl⟩ : ∃ c, a = c + 1 := ⟨a - 1, by omega⟩
    simp only [Nat.add_sub_cancel, pow_succ]; ring

/-- **Cheap ⟺ negative at θ = ½**: `P(w) > 3^(−k)` iff the cycle point of `w` is negative. -/
theorem cheap_half_iff_neg (w : List ℕ) (hw : w ≠ []) (hpos : ∀ a ∈ w, 1 ≤ a) :
    (1 / 3 : ℚ) ^ w.length < Pw (1 / 2) w ↔ fixW w < 0 := by
  rw [fixW_neg_iff w hw, Pw_half w hpos, one_div_pow, one_div_pow]
  have h2 : (0 : ℚ) < 2 ^ w.sum := by positivity
  have h3 : (0 : ℚ) < 3 ^ w.length := by positivity
  exact one_div_lt_one_div h3 h2

/-- **ρ = 2 is never cheap**: if `S = 2k`, `k ≥ 1`, then `P(w) < 3^(−k)` for all θ ∈ [0,1]. -/
theorem rho_two_never_cheap (θ : ℚ) (h0 : 0 ≤ θ) (h1 : θ ≤ 1) (w : List ℕ) (hw : w ≠ [])
    (hpos : ∀ a ∈ w, 1 ≤ a) (hS : w.sum = 2 * w.length) :
    Pw θ w < (1 / 3) ^ w.length := by
  rw [Pw_closed θ w hpos, hS, show 2 * w.length - w.length = w.length by omega, ← mul_pow]
  have hk : w.length ≠ 0 := by simpa [List.length_eq_zero_iff] using hw
  have hq : (1 - θ) * θ ≤ 1 / 4 := by nlinarith [sq_nonneg (θ - 1 / 2)]
  have hq0 : 0 ≤ (1 - θ) * θ := mul_nonneg (by linarith) h0
  calc ((1 - θ) * θ) ^ w.length ≤ (1 / 4) ^ w.length := pow_le_pow_left₀ hq0 hq _
    _ < (1 / 3) ^ w.length := pow_lt_pow_left₀ (by norm_num) (by norm_num) hk

end BetCycles
