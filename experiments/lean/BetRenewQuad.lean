import BetRenewE1

/-!
# Renewal port to the norm-3 family `x² + b x + 3` (generic relation)

`BetRenewE1` hard-codes `E1² = -E1 - 3` (`b = 1`). Here the relation is a parameter `b : ℤ`:
`G² = -b·G - 3`. Elements of `ℤ[G]` are pairs `(x, y) ↦ x + y·G` (`BetRenewE1.ev`).

* `powQ b k` : the coordinates of `G^k`, computable (`G·(x + yG) = -3y + (x - b y) G`).
* `wQ b u` : the coordinates of `W(u) = Σ_i 3^i G^{T - T_{i+1}}`, via `W(a :: u') = G^{T(u')} + 3·W(u')`.
* `preL_mul_powQ`, **`preL_eq_of_wQ`**, **`pre_eq_of_wQ`** : as in `BetRenewE1`, for any commutative ring element
  `G` with `G² + b G + 3 = 0`; the last is the hypothesis `hA` of `BetRenewSerg.serg_cat_eq` at level `N`.
* `okB b m K` : the Boolean block check (equal lengths in `[1, m]`, equal totals, equal `wQ b`, letters `< K`),
  to be run by `decide +kernel` on generated tables.
* `powE_eq_powQ`, `wE_eq_wQ` : the E1 recursion is the case `b = 1`.
-/

open Finset BetWords BetRenewSerg BetRenewE1

namespace BetRenewQuad

/-- Coordinates of `G^k` in the basis `1, G`, where `G² = -b G - 3`. -/
def powQ (b : ℤ) : ℕ → ℤ × ℤ
  | 0 => (1, 0)
  | k + 1 => (-3 * (powQ b k).2, (powQ b k).1 - b * (powQ b k).2)

/-- Coordinates of `W(u)`. -/
def wQ (b : ℤ) : List ℕ → ℤ × ℤ
  | [] => (0, 0)
  | _ :: u => ((powQ b u.sum).1 + 3 * (wQ b u).1, (powQ b u.sum).2 + 3 * (wQ b u).2)

theorem ev_powQ {R : Type*} [CommRing R] (b : ℤ) (G : R) (hG : G ^ 2 + (b : R) * G + 3 = 0) :
    ∀ k, ev G (powQ b k) = G ^ k
  | 0 => by simp [ev, powQ]
  | k + 1 => by
    have ih := ev_powQ b G hG k
    unfold ev at ih ⊢
    simp only [powQ]
    push_cast
    rw [pow_succ, ← ih]
    linear_combination (-((powQ b k).2 : R)) * hG

theorem preL_mul_powQ {R : Type*} [CommRing R] (b : ℤ) (G h : R) (hG : G ^ 2 + (b : R) * G + 3 = 0)
    (hGh : G * h = 1) : ∀ u : List ℕ, preL h u * G ^ u.sum = ev G (wQ b u)
  | [] => by simp [preL, wQ, ev]
  | a :: u => by
    have ih := preL_mul_powQ b G h hG hGh u
    simp only [preL, wQ, List.sum_cons]
    have e1 : ev G ((powQ b u.sum).1 + 3 * (wQ b u).1, (powQ b u.sum).2 + 3 * (wQ b u).2) =
        ev G (powQ b u.sum) + 3 * ev G (wQ b u) := by
      unfold ev; push_cast; ring
    rw [e1, ev_powQ b G hG, ← ih, pow_add]
    have hu : (h * G) ^ a = 1 := by rw [mul_comm, hGh, one_pow]
    linear_combination (G ^ u.sum * (1 + 3 * preL h u)) * hu

/-- **Exact merge in `ℤ[G]` ⇒ equal prefix parts.** -/
theorem preL_eq_of_wQ {R : Type*} [CommRing R] (b : ℤ) (G h : R) (hG : G ^ 2 + (b : R) * G + 3 = 0)
    (hGh : G * h = 1) (u v : List ℕ) (hT : u.sum = v.sum) (hW : wQ b u = wQ b v) : preL h u = preL h v := by
  have hu := preL_mul_powQ b G h hG hGh u
  have hv := preL_mul_powQ b G h hG hGh v
  rw [hW, ← hv, hT] at hu
  have hk : (G * h) ^ v.sum = 1 := by rw [hGh, one_pow]
  calc preL h u = preL h u * (G * h) ^ v.sum := by rw [hk, mul_one]
    _ = preL h u * G ^ v.sum * h ^ v.sum := by ring
    _ = preL h v * G ^ v.sum * h ^ v.sum := by rw [hu]
    _ = preL h v * (G * h) ^ v.sum := by ring
    _ = preL h v := by rw [hk, mul_one]

/-- **`hA` from an exact merge in `ℤ[G]`, `G² + b G + 3 = 0`.** -/
theorem pre_eq_of_wQ {g N : ℕ} (b : ℤ) (hg : Nat.Coprime 3 g)
    (hrel : ((g : ℕ) : ZMod (3 ^ N)) ^ 2 + (b : ZMod (3 ^ N)) * ((g : ℕ) : ZMod (3 ^ N)) + 3 = 0)
    (u v : List ℕ) (hl : u.length = v.length) (hT : u.sum = v.sum) (hW : wQ b u = wQ b v) :
    pre g N u.length (wd u) = pre g N u.length (wd v) := by
  rw [pre_eq_preL, hl, pre_eq_preL]
  exact preL_eq_of_wQ b _ _ hrel (g_mul_inv hg N) u v hT hW

/-- Boolean block check: equal lengths in `[1, m]`, equal totals, exact merge (`wQ b`), letters `< K`. -/
def okB (b : ℤ) (m K : ℕ) (p : List ℕ × List ℕ) : Bool :=
  p.1.length == p.2.length && p.1.sum == p.2.sum && wQ b p.1 == wQ b p.2 &&
    decide (1 ≤ p.1.length) && decide (p.1.length ≤ m) && p.1.all (fun a => decide (a < K)) &&
    p.2.all (fun a => decide (a < K))

theorem okB_spec {b : ℤ} {m K : ℕ} {p : List ℕ × List ℕ} (h : okB b m K p = true) :
    p.1.length = p.2.length ∧ p.1.sum = p.2.sum ∧ wQ b p.1 = wQ b p.2 ∧ 1 ≤ p.1.length ∧
      p.1.length ≤ m ∧ (∀ a ∈ p.1, a < K) ∧ (∀ a ∈ p.2, a < K) := by
  simp only [okB, Bool.and_eq_true, beq_iff_eq, decide_eq_true_eq, List.all_eq_true] at h
  obtain ⟨⟨⟨⟨⟨⟨h1, h2⟩, h3⟩, h4⟩, h5⟩, h6⟩, h7⟩ := h
  exact ⟨h1, h2, h3, h4, h5, h6, h7⟩

/-- The E1 recursion of `BetRenewE1` is the case `b = 1`. -/
theorem powE_eq_powQ : ∀ k, powE k = powQ 1 k
  | 0 => rfl
  | k + 1 => by simp only [powE, powQ, powE_eq_powQ k, one_mul]

theorem wE_eq_wQ : ∀ u : List ℕ, wE u = wQ 1 u
  | [] => rfl
  | _ :: u => by simp only [wE, wQ, powE_eq_powQ, wE_eq_wQ u]

end BetRenewQuad
