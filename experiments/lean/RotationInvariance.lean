import Mathlib.Data.ZMod.Units
import Mathlib.Data.Nat.Prime.Basic
import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.NormNum

/-!
# Rotation invariance of multiscale entropy on Z_3 (mission Step 1b; paper/adelic_view.md §1)

Multiplication by a 3-adic unit `u` maps every coset of `3^n Z_3` onto a coset, so it cannot change the entropy of a
measure at any scale.  Finitary form, uniform in all scales at once: for every `N`, every function `ν` on
`ZMod (3^N)` (a measure on Z_3 seen down to scale 3^{-N}), every unit `u` of `ZMod (3^N)` and EVERY `n ≤ N`,
  H_n^φ(u_* ν) = H_n^φ(ν),     H_n^φ(ν) := Σ_z φ(ν mod 3^n (z)),
for EVERY φ : ℝ → ℝ.  Shannon entropy is φ = −x log x (`Real.negMulLog`), Rényi/collision entropies are φ = x^q;
all are covered.  (Stated for general φ so that no logarithm/analysis import is needed: importing
`Real.negMulLog` alone exceeded the 4 GB memory cap.)
(A measure on Z_3 and a unit of Z_3 are determined, at scales ≤ N, by their images mod 3^N, so this is the
statement for Z_3 for all n.)  Non-vacuity: multiplication by 3 (a non-unit) changes the collision
functional (φ = x², 1/3 ↦ 1) at n = 1, hence the statement fails for non-units.
-/

open Finset

noncomputable section

/-- Pushforward of a weight function along a map of finite types. -/
def push {X Y : Type*} [Fintype X] [DecidableEq Y] (f : X → Y) (p : X → ℝ) : Y → ℝ :=
  fun y => ∑ x, if f x = y then p x else 0

/-- Additive functional `Σ φ(p z)`; Shannon entropy is `φ = Real.negMulLog`. -/
def ent (φ : ℝ → ℝ) {Z : Type*} [Fintype Z] (p : Z → ℝ) : ℝ := ∑ z, φ (p z)

theorem push_comp {X Y Z : Type*} [Fintype X] [Fintype Y] [DecidableEq Y] [DecidableEq Z]
    (f : X → Y) (g : Y → Z) (p : X → ℝ) : push g (push f p) = push (g ∘ f) p := by
  funext z
  have inner : ∀ x, ∑ y, (if g y = z then (if f x = y then p x else 0) else 0) =
      if g (f x) = z then p x else 0 := by
    intro x
    rw [Finset.sum_eq_single (f x)]
    · simp
    · intro y _ hy
      have : f x ≠ y := fun h => hy h.symm
      simp [this]
    · simp
  calc push g (push f p) z
      = ∑ y, ∑ x, (if g y = z then (if f x = y then p x else 0) else 0) := by
        unfold push
        refine Finset.sum_congr rfl (fun y _ => ?_)
        split_ifs <;> simp
    _ = ∑ x, ∑ y, (if g y = z then (if f x = y then p x else 0) else 0) := Finset.sum_comm
    _ = push (g ∘ f) p z := by
        unfold push
        exact Finset.sum_congr rfl (fun x _ => inner x)

theorem push_equiv {X : Type*} [Fintype X] [DecidableEq X] (e : X ≃ X) (p : X → ℝ) :
    push e p = p ∘ e.symm := by
  funext y
  unfold push
  rw [Finset.sum_eq_single (e.symm y)]
  · simp
  · intro x _ hx
    have hne : e x ≠ y := fun h => hx (by rw [← h, Equiv.symm_apply_apply])
    simp [hne]
  · simp

theorem ent_comp_equiv (φ : ℝ → ℝ) {X : Type*} [Fintype X] (e : X ≃ X) (p : X → ℝ) :
    ent φ (p ∘ e.symm) = ent φ p := by
  unfold ent
  exact Equiv.sum_comp e.symm (fun x => φ (p x))

/-- Reduction `ZMod (3^N) → ZMod (3^n)` for `n ≤ N`. -/
def red (N n : ℕ) (h : n ≤ N) : ZMod (3 ^ N) →+* ZMod (3 ^ n) :=
  ZMod.castHom (pow_dvd_pow 3 h) (ZMod (3 ^ n))

/-- Entropy at scale `3^{-n}` of a weight function on `ZMod (3^N)`. -/
def Hn (φ : ℝ → ℝ) (N n : ℕ) (h : n ≤ N) (ν : ZMod (3 ^ N) → ℝ) : ℝ := ent φ (push (red N n h) ν)

/-- **Rotation invariance, all scales at once.** -/
theorem Hn_unit_mul (φ : ℝ → ℝ) (N : ℕ) (u : (ZMod (3 ^ N))ˣ) (ν : ZMod (3 ^ N) → ℝ) :
    ∀ (n : ℕ) (h : n ≤ N), Hn φ N n h (push (fun x => (u : ZMod (3 ^ N)) * x) ν) = Hn φ N n h ν := by
  intro n h
  let π := red N n h
  let ub : (ZMod (3 ^ n))ˣ := Units.map π.toMonoidHom u
  have hcomm : (π ∘ fun x => (u : ZMod (3 ^ N)) * x) = (Units.mulLeft ub) ∘ π := by
    funext x
    simp [ub, Units.mulLeft_apply, map_mul]
  unfold Hn
  rw [push_comp, hcomm, ← push_comp, push_equiv, ent_comp_equiv]

/-- Corollary in elementary terms: multiplication by any natural `u` with `3 ∤ u` (e.g. `u = 2^a`). -/
theorem Hn_coprime_mul (φ : ℝ → ℝ) (N u : ℕ) (hu : ¬ 3 ∣ u) (ν : ZMod (3 ^ N) → ℝ) :
    ∀ (n : ℕ) (h : n ≤ N), Hn φ N n h (push (fun x => (u : ZMod (3 ^ N)) * x) ν) = Hn φ N n h ν := by
  have hcop : Nat.Coprime u (3 ^ N) :=
    Nat.Coprime.pow_right N ((Nat.Prime.coprime_iff_not_dvd Nat.prime_three).2 hu).symm
  have := Hn_unit_mul φ N (ZMod.unitOfCoprime u hcop) ν
  simpa using this

/-! ## Non-vacuity: multiplication by 3 (not a unit) changes the functional (φ = x², collision probability). -/

/-- Uniform weights on `ZMod 3`. -/
def unif3 : ZMod 3 → ℝ := fun _ => 1 / 3

def collφ (x : ℝ) : ℝ := x ^ 2

theorem coll_unif3 : ent collφ unif3 = 1 / 3 := by
  unfold ent unif3 collφ
  rw [Finset.sum_const, Finset.card_univ, ZMod.card]
  norm_num

theorem coll_times_three : ent collφ (push (fun x : ZMod 3 => (3 : ZMod 3) * x) unif3) = 1 := by
  have h3 : ∀ x : ZMod 3, (3 : ZMod 3) * x = 0 := by decide
  have hp : push (fun x : ZMod 3 => (3 : ZMod 3) * x) unif3 = fun y => if (0 : ZMod 3) = y then 1 else 0 := by
    funext y
    unfold push unif3
    simp only [h3]
    by_cases hy : (0 : ZMod 3) = y
    · simp only [hy, ite_true, Finset.sum_const, Finset.card_univ, ZMod.card, nsmul_eq_mul]
      norm_num
    · simp [hy]
  rw [hp]
  unfold ent collφ
  rw [Finset.sum_eq_single (0 : ZMod 3)]
  · simp
  · intro y _ hy
    have : (0 : ZMod 3) ≠ y := fun h => hy h.symm
    simp [this]
  · simp

theorem times_three_not_invariant :
    ent collφ (push (fun x : ZMod 3 => (3 : ZMod 3) * x) unif3) ≠ ent collφ unif3 := by
  rw [coll_times_three, coll_unif3]
  norm_num

#print axioms Hn_unit_mul
#print axioms Hn_coprime_mul
#print axioms times_three_not_invariant
