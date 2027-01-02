import Mathlib

/-!
# The mirror identity for lattice paths (course Theorem IV.2.2)

A path is a list of steps, `true = R` (right, weight `x`) and `false = U` (up, weight `y`).
Its vertex sum `vsum x y p` is the total weight `x^N y^Z` of the grid points it visits,
both ends included; it satisfies `vsum [] = 1` and `vsum (s :: p) = 1 + w s · vsum p`.

The mirror is `tau p = (p.reverse).map not` (reverse, then swap R and U).

Main results:
* `vsum_tau` : for `x, y ≠ 0`, `vsum x y (tau p) = x^b y^a · vsum (1/y) (1/x) p`, with
  `a = #R p`, `b = #U p` (reflection of the grid `(N, Z) ↦ (b − Z, a − N)`).
* `vsum_tau_t` : the course form, with `x = 3/t`, `y = 1/t`:
  `Π_{τp}(t) = (3/t)^b t^{−a} Π_p(3/t)`.
* `merge_iff_tau` : for paths of equal content, equal vertex sums at `t` iff the mirrored
  paths have equal vertex sums at `3/t`. With `tau_tau` and `countR_tau`/`countU_tau` this is the
  path-level part of `c_{L,E}(g) = c_{E+1,L−1}(3/g)`; the word↔path encoding, Lemma IV.1.2
  (W-merges ⇔ vertex-sum merges) and the counting step are NOT formalized here (audit 2027-01-02).
* `tau_tau`, `countR_tau`, `tau_append_R` (τ is an involutive anti-automorphism that swaps
  the two ways of joining: concatenation `p R q` and gluing `p U q`).
-/

namespace TangentMirror

variable {K : Type*} [Field K]

/-- weight of one step -/
def w (x y : K) (s : Bool) : K := if s then x else y

/-- vertex sum of a path starting at the origin -/
def vsum (x y : K) : List Bool → K
  | [] => 1
  | s :: p => 1 + w x y s * vsum x y p

/-- weight of the end vertex -/
def mono (x y : K) (p : List Bool) : K := x ^ (p.count true) * y ^ (p.count false)

/-- the mirror: reverse, then swap R and U -/
def tau (p : List Bool) : List Bool := (p.reverse).map not

theorem vsum_append (x y : K) (p q : List Bool) :
    vsum x y (p ++ q) = vsum x y p + mono x y p * (vsum x y q - 1) := by
  induction p with
  | nil => simp [vsum, mono]
  | cons s p ih =>
    simp only [List.cons_append, vsum, ih, mono, List.count_cons]
    cases s <;> simp [w] <;> ring

theorem tau_cons (s : Bool) (p : List Bool) : tau (s :: p) = tau p ++ [!s] := by
  simp [tau]

theorem tau_tau (p : List Bool) : tau (tau p) = p := by
  simp only [tau, List.map_reverse, List.reverse_reverse, List.map_map]
  have : (not ∘ not) = id := by funext b; simp
  simp [this]

theorem count_not (b : Bool) (p : List Bool) : (p.map not).count b = p.count (!b) := by
  induction p with
  | nil => simp
  | cons s p ih => cases s <;> cases b <;> simp_all

theorem countR_tau (p : List Bool) : (tau p).count true = p.count false := by
  simp [tau, count_not, List.count_reverse]

theorem countU_tau (p : List Bool) : (tau p).count false = p.count true := by
  simp [tau, count_not, List.count_reverse]

/-- The mirror identity, two-variable form. -/
theorem vsum_tau (x y : K) (hx : x ≠ 0) (hy : y ≠ 0) (p : List Bool) :
    vsum x y (tau p) = x ^ (p.count false) * y ^ (p.count true) * vsum (1 / y) (1 / x) p := by
  induction p with
  | nil => simp [tau, vsum]
  | cons s p ih =>
    rw [tau_cons, vsum_append, ih]
    simp only [mono, countR_tau, countU_tau, vsum, List.count_cons]
    cases s <;> simp [w] <;> field_simp <;> ring

/-- The course form (Theorem IV.2.2): x = 3/t, y = 1/t. -/
theorem vsum_tau_t (t : K) (ht : t ≠ 0) (h3 : (3 : K) ≠ 0) (p : List Bool) :
    vsum (3 / t) (1 / t) (tau p)
      = (3 / t) ^ (p.count false) * (1 / t) ^ (p.count true) * vsum (3 / (3 / t)) (1 / (3 / t)) p := by
  rw [vsum_tau _ _ (by simp [ht, h3]) (by simp [ht])]
  congr 2
  field_simp

/-- Merges are carried to merges at 3/t, for paths of equal content. -/
theorem merge_iff_tau (t : K) (ht : t ≠ 0) (h3 : (3 : K) ≠ 0) (p q : List Bool)
    (hR : p.count true = q.count true) (hU : p.count false = q.count false) :
    vsum (3 / t) (1 / t) p = vsum (3 / t) (1 / t) q ↔
      vsum (3 / (3 / t)) (1 / (3 / t)) (tau p) = vsum (3 / (3 / t)) (1 / (3 / t)) (tau q) := by
  have ht' : (3 / t : K) ≠ 0 := by simp [ht, h3]
  rw [vsum_tau_t _ ht' h3, vsum_tau_t _ ht' h3, ← hR, ← hU]
  have e1 : (3 / (3 / (3 / t)) : K) = 3 / t := by field_simp
  have e2 : (1 / (3 / (3 / t)) : K) = 1 / t := by field_simp
  rw [e1, e2]
  have hm : (3 / (3 / t) : K) ^ (p.count false) * (1 / (3 / t)) ^ (p.count true) ≠ 0 := by
    apply mul_ne_zero <;> apply pow_ne_zero <;> simp [ht, h3]
  constructor
  · intro h; rw [h]
  · intro h; exact mul_left_cancel₀ hm h

/-- The mirror turns concatenation `p R q` into gluing `τq U τp`. -/
theorem tau_append_R (p q : List Bool) : tau (p ++ true :: q) = tau q ++ false :: tau p := by
  simp [tau, List.reverse_append]

theorem tau_append_U (p q : List Bool) : tau (p ++ false :: q) = tau q ++ true :: tau p := by
  simp [tau, List.reverse_append]

/-- Sanity instance (course example): RURU and UURR have vertex sums differing by
`2y(1 + y + 3y²)` when `x = 3y`. -/
theorem example_E1 (y : K) :
    vsum (3 * y) y [true, false, true, false] - vsum (3 * y) y [false, false, true, true]
      = 2 * y * (1 + y + 3 * y ^ 2) := by
  simp [vsum, w]; ring

end TangentMirror
