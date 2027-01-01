import BetRenewSerg
import Mathlib.Tactic.LinearCombination

/-!
# E1 renewal port, step R3: exact merges in `ℤ[E1]` give equal prefix parts

`E1` is a root of `x² + x + 3`. Elements of `ℤ[E1]` are pairs `(x, y) ↦ x + y·E1`.

* `powE k` : the coordinates of `E1^k` (`E1² = -E1 - 3`), computable.
* `wE u` : the coordinates of `W(u) = Σ_i 3^i E1^{T - T_{i+1}}` for a list of letters `u`, via the recursion
  `W(a :: u') = E1^{T(u')} + 3·W(u')`. Computable, so block tables can be checked by `decide`.
* `preL_mul_pow` : in any commutative ring with `G² + G + 3 = 0` and `G·h = 1`,
  `preL h u · G^{T(u)} = eval (wE u)`, where `preL h (a :: u') = h^a (1 + 3·preL h u')` is the prefix part.
* **`preL_eq_of_wE`** : `wE u = wE v` and equal totals give `preL h u = preL h v`.
* `pre_eq_preL` : the bridge to `BetRenewSerg.pre` (prefix part of `serg`), `h = g⁻¹` in `ZMod (3^N)`.
* **`pre_eq_of_wE`** : the hypothesis `hA` of `BetRenewSerg.serg_cat_eq`, from an exact merge in `ℤ[E1]`, for every
  natural `g` coprime to 3 with `g² + g + 3 = 0` in `ZMod (3^N)`.
-/

open Finset BetWords BetRenewSerg

namespace BetRenewE1

/-- Coordinates of `E1^k` in the basis `1, E1`. -/
def powE : ℕ → ℤ × ℤ
  | 0 => (1, 0)
  | k + 1 => (-3 * (powE k).2, (powE k).1 - (powE k).2)

/-- Coordinates of `W(u)`. -/
def wE : List ℕ → ℤ × ℤ
  | [] => (0, 0)
  | _ :: u => ((powE u.sum).1 + 3 * (wE u).1, (powE u.sum).2 + 3 * (wE u).2)

/-- Evaluation of coordinates at `G`. -/
def ev {R : Type*} [CommRing R] (G : R) (p : ℤ × ℤ) : R := (p.1 : R) + (p.2 : R) * G

theorem ev_powE {R : Type*} [CommRing R] (G : R) (hG : G ^ 2 + G + 3 = 0) :
    ∀ k, ev G (powE k) = G ^ k
  | 0 => by simp [ev, powE]
  | k + 1 => by
    have ih := ev_powE G hG k
    unfold ev at ih ⊢
    simp only [powE]
    push_cast
    rw [pow_succ, ← ih]
    linear_combination (-((powE k).2 : R)) * hG

/-- Prefix part as a list recursion: `Y(a :: u) = h^a (1 + 3 Y(u))`. -/
def preL {R : Type*} [CommRing R] (h : R) : List ℕ → R
  | [] => 0
  | a :: u => h ^ a * (1 + 3 * preL h u)

theorem preL_mul_pow {R : Type*} [CommRing R] (G h : R) (hG : G ^ 2 + G + 3 = 0) (hGh : G * h = 1) :
    ∀ u : List ℕ, preL h u * G ^ u.sum = ev G (wE u)
  | [] => by simp [preL, wE, ev]
  | a :: u => by
    have ih := preL_mul_pow G h hG hGh u
    simp only [preL, wE, List.sum_cons]
    have e1 : ev G ((powE u.sum).1 + 3 * (wE u).1, (powE u.sum).2 + 3 * (wE u).2) =
        ev G (powE u.sum) + 3 * ev G (wE u) := by
      unfold ev; push_cast; ring
    rw [e1, ev_powE G hG, ← ih, pow_add]
    have hu : (h * G) ^ a = 1 := by rw [mul_comm, hGh, one_pow]
    linear_combination (G ^ u.sum * (1 + 3 * preL h u)) * hu

/-- **Exact merge ⇒ equal prefix parts.** -/
theorem preL_eq_of_wE {R : Type*} [CommRing R] (G h : R) (hG : G ^ 2 + G + 3 = 0) (hGh : G * h = 1)
    (u v : List ℕ) (hT : u.sum = v.sum) (hW : wE u = wE v) : preL h u = preL h v := by
  have hu := preL_mul_pow G h hG hGh u
  have hv := preL_mul_pow G h hG hGh v
  rw [hW, ← hv, hT] at hu
  have hk : (G * h) ^ v.sum = 1 := by rw [hGh, one_pow]
  calc preL h u = preL h u * (G * h) ^ v.sum := by rw [hk, mul_one]
    _ = preL h u * G ^ v.sum * h ^ v.sum := by ring
    _ = preL h v * G ^ v.sum * h ^ v.sum := by rw [hu]
    _ = preL h v * (G * h) ^ v.sum := by ring
    _ = preL h v := by rw [hk, mul_one]

/-- The word of a list, padded by `0`. -/
def wd (u : List ℕ) (j : ℕ) : ℕ := u.getD j 0

theorem pre_succ (g N : ℕ) (a : ℕ) (u : List ℕ) :
    pre g N (a :: u).length (wd (a :: u)) =
      (((g : ℕ) : ZMod (3 ^ N))⁻¹) ^ a * (1 + 3 * pre g N u.length (wd u)) := by
  unfold pre
  rw [List.length_cons, sum_range_succ']
  have hS : ∀ i, ∑ j ∈ range (i + 1 + 1), wd (a :: u) j = (∑ j ∈ range (i + 1), wd u j) + a := by
    intro i
    rw [sum_range_succ']
    simp [wd]
  simp only [hS, zero_add, sum_range_one, pow_zero, one_mul]
  have h0 : wd (a :: u) 0 = a := by simp [wd]
  rw [h0, mul_add, mul_one, add_comm, mul_sum, mul_sum]
  congr 1
  refine sum_congr rfl (fun i _ => ?_)
  rw [pow_add, pow_succ]
  ring

theorem pre_eq_preL (g N : ℕ) : ∀ u : List ℕ,
    pre g N u.length (wd u) = preL (((g : ℕ) : ZMod (3 ^ N))⁻¹) u
  | [] => by simp [pre, preL]
  | a :: u => by rw [pre_succ, pre_eq_preL g N u]; rfl

/-- **`hA` from an exact merge in `ℤ[E1]`.** -/
theorem pre_eq_of_wE {g N : ℕ} (hg : Nat.Coprime 3 g)
    (hrel : ((g : ℕ) : ZMod (3 ^ N)) ^ 2 + ((g : ℕ) : ZMod (3 ^ N)) + 3 = 0)
    (u v : List ℕ) (hl : u.length = v.length) (hT : u.sum = v.sum) (hW : wE u = wE v) :
    pre g N u.length (wd u) = pre g N u.length (wd v) := by
  rw [pre_eq_preL, hl, pre_eq_preL]
  exact preL_eq_of_wE _ _ hrel (g_mul_inv hg N) u v hT hW

/-- Totals of the padded word agree with the list sum. -/
theorem sum_wd (u : List ℕ) : ∑ j ∈ range u.length, wd u j = u.sum := by
  induction u with
  | nil => simp
  | cons a u ih =>
    rw [List.length_cons, sum_range_succ', List.sum_cons]
    simp only [wd, List.getD_cons_succ, List.getD_cons_zero] at ih ⊢
    rw [ih, add_comm]

end BetRenewE1
