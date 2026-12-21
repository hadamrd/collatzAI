import BetAE
import BetWords
import Mathlib.NumberTheory.Padics.Hensel
import Mathlib.NumberTheory.Padics.RingHoms

/-!
# Overlap points: a positivity lower bound for `Q_{n+3}` from colliding letter blocks

If two 2-letter prefixes `(a₁,a₂)`, `(b₁,b₂)` with `a₁+a₂+1 = b₁+b₂` have equal centres,
`h^{a₁} + 3h^{a₁+a₂} = h^{b₁} + 3h^{b₁+b₂}` in `ZMod 3^{n+3}` (`h = g⁻¹`), then for every `c` the blocks
`(a₁,a₂,c+1)` and `(b₁,b₂,c)` are the same affine map mod `3^{n+3}` (`serg_pair`), so their branch terms
coincide (`blk_pair`). Positivity of all cross terms then gives (`Qgm_overlap`)

  `Q_{n+3} ≥ 27·((Σ_a P(a)²)³ + 2·Σ_{c∈C} P(a₁)P(a₂)P(c+1)·P(b₁)P(b₂)P(c))·Q_n`.
-/

open Finset BetDefs BetWords BetA10 Filter Topology

namespace BetOverlap

/-- Branch operator: the level-`(m+1)` contribution of letter `a`, applied to a level-`m` function. -/
noncomputable def br (g m a : ℕ) (F : ℕ → ℝ) (x : ℕ) : ℝ :=
  if g ^ a * x % 3 ^ (m + 1) % 3 = 1 then F (g ^ a * x % 3 ^ (m + 1) / 3) else 0

theorem syrg_succ_br (g L : ℕ) (P : ℕ → ℝ) (m x : ℕ) :
    syrg g L P (m + 1) x = ∑ a ∈ range L, P a * br g m a (syrg g L P m) x := by
  simp only [syrg, br, sum_filter]
  refine sum_congr rfl (fun a _ => ?_)
  split_ifs <;> simp

theorem br_nonneg (g m a : ℕ) (F : ℕ → ℝ) (hF : ∀ y, 0 ≤ F y) (x : ℕ) : 0 ≤ br g m a F x := by
  unfold br; split_ifs
  · exact hF _
  · exact le_rfl

theorem br_sq_sum (g m a : ℕ) (hg : Nat.Coprime 3 g) (F : ℕ → ℝ) :
    ∑ x ∈ range (3 ^ (m + 1)), (br g m a F x) ^ 2 = ∑ y ∈ range (3 ^ m), (F y) ^ 2 := by
  have h := branch_sum_g g m a hg (fun y => (F y) ^ 2)
  rw [sum_filter] at h
  rw [← h]
  refine sum_congr rfl (fun x _ => ?_)
  unfold br; split_ifs <;> simp

/-- The block term of the three letters `a b c` (level `n+3` → level `n`). -/
noncomputable def blk (g L : ℕ) (P : ℕ → ℝ) (n a b c : ℕ) (x : ℕ) : ℝ :=
  br g (n + 1 + 1) a (br g (n + 1) b (br g n c (syrg g L P n))) x

theorem blk_nonneg (g L : ℕ) (P : ℕ → ℝ) (hP : ∀ a, 0 ≤ P a) (n a b c x : ℕ) :
    0 ≤ blk g L P n a b c x :=
  br_nonneg _ _ _ _ (br_nonneg _ _ _ _ (br_nonneg _ _ _ _ (syrg_nonneg g L P hP n))) x

theorem blk_sq_sum (g L : ℕ) (P : ℕ → ℝ) (hg : Nat.Coprime 3 g) (n a b c : ℕ) :
    ∑ x ∈ range (3 ^ (n + 1 + 1 + 1)), (blk g L P n a b c x) ^ 2 =
      ∑ y ∈ range (3 ^ n), (syrg g L P n y) ^ 2 := by
  unfold blk
  rw [br_sq_sum _ _ _ hg, br_sq_sum _ _ _ hg, br_sq_sum _ _ _ hg]

theorem br_sum (g m a : ℕ) (s : Finset ℕ) (w : ℕ → ℝ) (F : ℕ → ℕ → ℝ) (x : ℕ) :
    br g m a (fun y => ∑ b ∈ s, w b * F b y) x = ∑ b ∈ s, w b * br g m a (F b) x := by
  unfold br; split_ifs <;> simp

theorem br_sum_fun (g m a : ℕ) (s : Finset ℕ) (w : ℕ → ℝ) (F : ℕ → ℕ → ℝ) :
    br g m a (fun y => ∑ b ∈ s, w b * F b y) = fun x => ∑ b ∈ s, w b * br g m a (F b) x :=
  funext (br_sum g m a s w F)

/-- Three unfoldings of the recursion. -/
theorem syrg_three (g L : ℕ) (P : ℕ → ℝ) (n x : ℕ) :
    syrg g L P (n + 1 + 1 + 1) x =
      ∑ a ∈ range L, ∑ b ∈ range L, ∑ c ∈ range L, P a * P b * P c * blk g L P n a b c x := by
  have e2 : syrg g L P (n + 1 + 1) = fun y => ∑ b ∈ range L, P b * br g (n + 1) b (syrg g L P (n + 1)) y :=
    funext (syrg_succ_br g L P (n + 1))
  have e1 : syrg g L P (n + 1) = fun y => ∑ c ∈ range L, P c * br g n c (syrg g L P n) y :=
    funext (syrg_succ_br g L P n)
  rw [syrg_succ_br, e2]
  refine sum_congr rfl (fun a _ => ?_)
  rw [br_sum, mul_sum]
  refine sum_congr rfl (fun b _ => ?_)
  rw [e1, br_sum_fun, br_sum, mul_sum, mul_sum]
  refine sum_congr rfl (fun c _ => ?_)
  unfold blk
  ring

/-- Word form of a block term. -/
theorem blk_eq_word {g : ℕ} (hg : Nat.Coprime 3 g) (K : ℕ) (P : ℕ → ℝ) (n a b c x : ℕ) :
    blk g K P n a b c x = ∑ w : Fin n → Fin K, (∏ i, P (w i)) *
      (if serg g (n + 1 + 1 + 1) (wext (Fin.cons a (Fin.cons b (Fin.cons c (fun i => (w i : ℕ))))
        : Fin (n + 1 + 1 + 1) → ℕ)) = (x : ZMod (3 ^ (n + 1 + 1 + 1))) then 1 else 0) := by
  simp only [serg_cons_eq_iff hg]
  unfold blk br
  have hlt : ∀ m y : ℕ, g ^ c * y % 3 ^ (m + 1) / 3 < 3 ^ m := by
    intro m y
    have := Nat.mod_lt (g ^ c * y) (show 0 < 3 ^ (m + 1) by positivity)
    rw [pow_succ'] at this
    omega
  split_ifs with h1 h2 h3
  · rw [syrg_eq_lawKg hg P K n _ (hlt n _)]
    unfold lawKg
    refine sum_congr rfl (fun w _ => ?_)
    simp only [h1, h2, h3, true_and]
  all_goals
    symm
    refine sum_eq_zero (fun w _ => ?_)
    have e : n + 2 + 1 = n + 1 + 1 + 1 := rfl
    simp only [e]
    rw [ite_eq_right_iff.mpr (fun h => absurd h (by tauto)), mul_zero]

/-- Expansion of `serg` on a word with three given first letters. -/
theorem serg_three (g n x y z : ℕ) (w : Fin n → ℕ) :
    serg g (n + 1 + 1 + 1) (wext (Fin.cons x (Fin.cons y (Fin.cons z w)) : Fin (n + 1 + 1 + 1) → ℕ)) =
      (((g : ℕ) : ZMod (3 ^ (n + 1 + 1 + 1)))⁻¹) ^ x +
      3 * (((g : ℕ) : ZMod (3 ^ (n + 1 + 1 + 1)))⁻¹) ^ (y + x) +
      9 * (((g : ℕ) : ZMod (3 ^ (n + 1 + 1 + 1)))⁻¹) ^ (z + y + x) +
      27 * (((g : ℕ) : ZMod (3 ^ (n + 1 + 1 + 1)))⁻¹) ^ (z + y + x) *
        ∑ i ∈ range n, (3 : ZMod (3 ^ (n + 1 + 1 + 1))) ^ i *
          (((g : ℕ) : ZMod (3 ^ (n + 1 + 1 + 1)))⁻¹) ^ (∑ j ∈ range (i + 1), wext w j) := by
  set W := (wext (Fin.cons x (Fin.cons y (Fin.cons z w)) : Fin (n + 1 + 1 + 1) → ℕ)) with hW
  have p0 : ∑ j ∈ range (0 + 1), W j = x := by
    simp [hW, ext_cons_zero]
  have p1 : ∑ j ∈ range (0 + 1 + 1), W j = y + x := by
    rw [sum_range_succ, p0, hW, ext_cons_succ, ext_cons_zero]; ring
  have p2 : ∑ j ∈ range (0 + 1 + 1 + 1), W j = z + y + x := by
    rw [sum_range_succ, p1, hW, ext_cons_succ, ext_cons_succ, ext_cons_zero]; ring
  have pk : ∀ i, ∑ j ∈ range (i + 1 + 1 + 1 + 1), W j = (∑ j ∈ range (i + 1), wext w j) + z + y + x := by
    intro i
    rw [sum_range_succ', sum_range_succ', sum_range_succ']
    simp only [hW, ext_cons_succ, ext_cons_zero]
  unfold serg
  rw [Finset.sum_range_succ' _ (n + 1 + 1), Finset.sum_range_succ' _ (n + 1), Finset.sum_range_succ' _ n]
  simp only [pk, p0, p1, p2]
  rw [mul_sum]
  have hsum : ∀ i ∈ range n, (3 : ZMod (3 ^ (n + 1 + 1 + 1))) ^ (i + 1 + 1 + 1) *
      (((g : ℕ) : ZMod (3 ^ (n + 1 + 1 + 1)))⁻¹) ^ ((∑ j ∈ range (i + 1), wext w j) + z + y + x) =
      27 * (((g : ℕ) : ZMod (3 ^ (n + 1 + 1 + 1)))⁻¹) ^ (z + y + x) *
        ((3 : ZMod (3 ^ (n + 1 + 1 + 1))) ^ i *
          (((g : ℕ) : ZMod (3 ^ (n + 1 + 1 + 1)))⁻¹) ^ (∑ j ∈ range (i + 1), wext w j)) := by
    intro i _
    rw [show (∑ j ∈ range (i + 1), wext w j) + z + y + x = (∑ j ∈ range (i + 1), wext w j) + (z + y + x) by ring,
      pow_add, pow_succ, pow_succ, pow_succ]
    ring
  rw [sum_congr rfl hsum]
  ring

/-- Equal centres of the 2-letter prefixes make the 3-letter blocks equal maps, for every tail. -/
theorem serg_pair (g n a₁ a₂ b₁ b₂ c : ℕ) (hs : a₁ + a₂ + 1 = b₁ + b₂)
    (hrel : (((g : ℕ) : ZMod (3 ^ (n + 1 + 1 + 1)))⁻¹) ^ a₁ +
        3 * (((g : ℕ) : ZMod (3 ^ (n + 1 + 1 + 1)))⁻¹) ^ (a₂ + a₁) =
      (((g : ℕ) : ZMod (3 ^ (n + 1 + 1 + 1)))⁻¹) ^ b₁ +
        3 * (((g : ℕ) : ZMod (3 ^ (n + 1 + 1 + 1)))⁻¹) ^ (b₂ + b₁))
    (w : Fin n → ℕ) :
    serg g (n + 1 + 1 + 1) (wext (Fin.cons a₁ (Fin.cons a₂ (Fin.cons (c + 1) w)) : Fin (n + 1 + 1 + 1) → ℕ)) =
      serg g (n + 1 + 1 + 1) (wext (Fin.cons b₁ (Fin.cons b₂ (Fin.cons c w)) : Fin (n + 1 + 1 + 1) → ℕ)) := by
  rw [serg_three, serg_three, show c + 1 + a₂ + a₁ = c + b₂ + b₁ by omega]
  linear_combination hrel

theorem blk_pair {g : ℕ} (hg : Nat.Coprime 3 g) (K : ℕ) (P : ℕ → ℝ) (n a₁ a₂ b₁ b₂ c x : ℕ)
    (hs : a₁ + a₂ + 1 = b₁ + b₂)
    (hrel : (((g : ℕ) : ZMod (3 ^ (n + 1 + 1 + 1)))⁻¹) ^ a₁ +
        3 * (((g : ℕ) : ZMod (3 ^ (n + 1 + 1 + 1)))⁻¹) ^ (a₂ + a₁) =
      (((g : ℕ) : ZMod (3 ^ (n + 1 + 1 + 1)))⁻¹) ^ b₁ +
        3 * (((g : ℕ) : ZMod (3 ^ (n + 1 + 1 + 1)))⁻¹) ^ (b₂ + b₁)) :
    blk g K P n a₁ a₂ (c + 1) x = blk g K P n b₁ b₂ c x := by
  rw [blk_eq_word hg, blk_eq_word hg]
  refine sum_congr rfl (fun w _ => ?_)
  rw [serg_pair g n a₁ a₂ b₁ b₂ c hs hrel]

/-- Keeping the diagonal and a family of disjoint off-diagonal pairs in `(Σ u)²`. -/
theorem sq_sum_ge {ι κ : Type*} [DecidableEq ι] [DecidableEq κ] (T : Finset ι) (u : ι → ℝ)
    (hu : ∀ t, 0 ≤ u t) (C : Finset κ) (p q : κ → ι) (hp : ∀ c ∈ C, p c ∈ T) (hq : ∀ c ∈ C, q c ∈ T)
    (hpq : ∀ c ∈ C, ∀ c' ∈ C, p c ≠ q c') (hpi : Set.InjOn p C) (hqi : Set.InjOn q C) :
    ∑ t ∈ T, u t ^ 2 + 2 * ∑ c ∈ C, u (p c) * u (q c) ≤ (∑ t ∈ T, u t) ^ 2 := by
  classical
  rw [sq, sum_mul_sum, ← sum_product']
  set D1 := T.image (fun t => (t, t))
  set D2 := C.image (fun c => (p c, q c))
  set D3 := C.image (fun c => (q c, p c))
  have i1 : Set.InjOn (fun t : ι => (t, t)) T := fun a _ b _ h => (Prod.mk.inj h).1
  have i2 : Set.InjOn (fun c => (p c, q c)) C := fun a ha b hb h => hpi ha hb (Prod.mk.inj h).1
  have i3 : Set.InjOn (fun c => (q c, p c)) C := fun a ha b hb h => hqi ha hb (Prod.mk.inj h).1
  have d12 : Disjoint D1 D2 := by
    rw [Finset.disjoint_left]
    intro x h1 h2
    obtain ⟨t, _, rfl⟩ := mem_image.mp h1
    obtain ⟨c, hc, he⟩ := mem_image.mp h2
    have e := Prod.mk.inj he
    exact hpq c hc c hc (e.1.trans e.2.symm)
  have d13 : Disjoint (D1 ∪ D2) D3 := by
    rw [Finset.disjoint_left]
    intro x h1 h3
    obtain ⟨c, hc, he⟩ := mem_image.mp h3
    rcases mem_union.mp h1 with h1 | h2
    · obtain ⟨t, _, rfl⟩ := mem_image.mp h1
      have e := Prod.mk.inj he
      exact hpq c hc c hc (e.2.trans e.1.symm)
    · obtain ⟨c', hc', he'⟩ := mem_image.mp h2
      rw [← he] at he'
      have e := Prod.mk.inj he'
      exact hpq c' hc' c hc e.1
  have hsub : D1 ∪ D2 ∪ D3 ⊆ T ×ˢ T := by
    intro x hx
    rcases mem_union.mp hx with hx | hx
    · rcases mem_union.mp hx with hx | hx
      · obtain ⟨t, ht, rfl⟩ := mem_image.mp hx; exact mem_product.mpr ⟨ht, ht⟩
      · obtain ⟨c, hc, rfl⟩ := mem_image.mp hx; exact mem_product.mpr ⟨hp c hc, hq c hc⟩
    · obtain ⟨c, hc, rfl⟩ := mem_image.mp hx; exact mem_product.mpr ⟨hq c hc, hp c hc⟩
  have hD : ∑ x ∈ D1 ∪ D2 ∪ D3, u x.1 * u x.2 =
      ∑ t ∈ T, u t ^ 2 + 2 * ∑ c ∈ C, u (p c) * u (q c) := by
    rw [sum_union d13, sum_union d12, sum_image i1, sum_image i2, sum_image i3]
    simp only [sq]
    rw [two_mul, ← add_assoc]
    congr 1
    exact sum_congr rfl (fun c _ => mul_comm _ _)
  rw [← hD]
  exact sum_le_sum_of_subset_of_nonneg hsub (fun x _ _ => mul_nonneg (hu _) (hu _))

theorem cube_sum (s : Finset ℕ) (f : ℕ → ℝ) :
    (∑ a ∈ s, f a) ^ 3 = ∑ a ∈ s, ∑ b ∈ s, ∑ c ∈ s, f a * f b * f c := by
  rw [pow_three, sum_mul]
  refine sum_congr rfl (fun a _ => ?_)
  rw [sum_mul_sum, mul_sum]
  refine sum_congr rfl (fun b _ => ?_)
  rw [mul_sum]
  refine sum_congr rfl (fun c _ => ?_)
  ring

/-- **Overlap lower bound (finite letters).** -/
theorem Qgm_overlap {g : ℕ} (hg : Nat.Coprime 3 g) (L : ℕ) (P : ℕ → ℝ) (hP : ∀ a, 0 ≤ P a)
    (n a₁ a₂ b₁ b₂ : ℕ) (hab : a₁ ≠ b₁) (hs : a₁ + a₂ + 1 = b₁ + b₂)
    (hrel : (((g : ℕ) : ZMod (3 ^ (n + 1 + 1 + 1)))⁻¹) ^ a₁ +
        3 * (((g : ℕ) : ZMod (3 ^ (n + 1 + 1 + 1)))⁻¹) ^ (a₂ + a₁) =
      (((g : ℕ) : ZMod (3 ^ (n + 1 + 1 + 1)))⁻¹) ^ b₁ +
        3 * (((g : ℕ) : ZMod (3 ^ (n + 1 + 1 + 1)))⁻¹) ^ (b₂ + b₁))
    (C : Finset ℕ) (hCL : ∀ c ∈ C, c + 1 < L) (h1 : a₁ < L) (h2 : a₂ < L) (h3 : b₁ < L) (h4 : b₂ < L) :
    27 * ((∑ a ∈ range L, P a ^ 2) ^ 3 +
        2 * ∑ c ∈ C, (P a₁ * P a₂ * P (c + 1)) * (P b₁ * P b₂ * P c)) * Qgm g L P n ≤
      Qgm g L P (n + 1 + 1 + 1) := by
  classical
  set T := range L ×ˢ (range L ×ˢ range L) with hT
  set wt : ℕ × ℕ × ℕ → ℝ := fun t => P t.1 * P t.2.1 * P t.2.2 with hwt
  set u : ℕ → ℕ × ℕ × ℕ → ℝ := fun x t => wt t * blk g L P n t.1 t.2.1 t.2.2 x with hu
  set S := ∑ y ∈ range (3 ^ n), (syrg g L P n y) ^ 2 with hS
  have hsy : ∀ x, syrg g L P (n + 1 + 1 + 1) x = ∑ t ∈ T, u x t := by
    intro x
    rw [syrg_three, hT, sum_product]
    refine sum_congr rfl (fun a _ => ?_)
    rw [sum_product]
  have hun : ∀ x t, 0 ≤ u x t := fun x t =>
    mul_nonneg (mul_nonneg (mul_nonneg (hP _) (hP _)) (hP _)) (blk_nonneg g L P hP n _ _ _ x)
  set p : ℕ → ℕ × ℕ × ℕ := fun c => (a₁, a₂, c + 1)
  set q : ℕ → ℕ × ℕ × ℕ := fun c => (b₁, b₂, c)
  have hpT : ∀ c ∈ C, p c ∈ T := fun c hc => by
    simp only [hT, p, mem_product, mem_range]; exact ⟨h1, h2, hCL c hc⟩
  have hqT : ∀ c ∈ C, q c ∈ T := fun c hc => by
    simp only [hT, q, mem_product, mem_range]; exact ⟨h3, h4, by have := hCL c hc; omega⟩
  have hpq : ∀ c ∈ C, ∀ c' ∈ C, p c ≠ q c' := fun c _ c' _ h => hab (Prod.mk.inj h).1
  have hpi : Set.InjOn p C := fun c _ c' _ h => by
    have := (Prod.mk.inj (Prod.mk.inj h).2).2; omega
  have hqi : Set.InjOn q C := fun c _ c' _ h => (Prod.mk.inj (Prod.mk.inj h).2).2
  have hpt : ∀ x, ∑ t ∈ T, u x t ^ 2 + 2 * ∑ c ∈ C, u x (p c) * u x (q c) ≤
      (syrg g L P (n + 1 + 1 + 1) x) ^ 2 := fun x => by
    rw [hsy]; exact sq_sum_ge T (u x) (hun x) C p q hpT hqT hpq hpi hqi
  have hdiag : ∑ x ∈ range (3 ^ (n + 1 + 1 + 1)), ∑ t ∈ T, u x t ^ 2 = (∑ a ∈ range L, P a ^ 2) ^ 3 * S := by
    rw [sum_comm]
    have : ∀ t ∈ T, ∑ x ∈ range (3 ^ (n + 1 + 1 + 1)), u x t ^ 2 = wt t ^ 2 * S := by
      intro t _
      simp only [hu, mul_pow]
      rw [← mul_sum, blk_sq_sum g L P hg]
    rw [sum_congr rfl this, ← sum_mul]
    congr 1
    rw [cube_sum, hT, sum_product]
    refine sum_congr rfl (fun a _ => ?_)
    rw [sum_product]
    refine sum_congr rfl (fun b _ => ?_)
    refine sum_congr rfl (fun c _ => ?_)
    simp only [hwt]
    ring
  have hoff : ∑ x ∈ range (3 ^ (n + 1 + 1 + 1)), ∑ c ∈ C, u x (p c) * u x (q c) =
      (∑ c ∈ C, (P a₁ * P a₂ * P (c + 1)) * (P b₁ * P b₂ * P c)) * S := by
    rw [sum_comm, sum_mul]
    refine sum_congr rfl (fun c _ => ?_)
    have e : ∀ x, u x (p c) * u x (q c) = ((P a₁ * P a₂ * P (c + 1)) * (P b₁ * P b₂ * P c)) *
        (blk g L P n a₁ a₂ (c + 1) x) ^ 2 := fun x => by
      simp only [hu, hwt, p, q]
      rw [← blk_pair hg L P n a₁ a₂ b₁ b₂ c x hs hrel]
      ring
    simp only [e]
    rw [← mul_sum, blk_sq_sum g L P hg]
  have hsum := sum_le_sum (fun x (_ : x ∈ range (3 ^ (n + 1 + 1 + 1))) => hpt x)
  rw [sum_add_distrib, ← mul_sum, hdiag, hoff] at hsum
  unfold Qgm
  rw [← hS]
  have h27 : (3 : ℝ) ^ (n + 1 + 1 + 1) = 27 * 3 ^ n := by ring
  rw [h27]
  have h3n : (0 : ℝ) ≤ 3 ^ n := by positivity
  nlinarith [mul_le_mul_of_nonneg_left hsum (by positivity : (0 : ℝ) ≤ 27 * 3 ^ n)]

/-- **Overlap lower bound for the infinite geometric law.** -/
theorem QgInf_overlap {g : ℕ} (hg : g % 3 = 2) {θ : ℝ} (h0 : 0 ≤ θ) (h1 : θ < 1)
    (n a₁ a₂ b₁ b₂ : ℕ) (hab : a₁ ≠ b₁) (hs : a₁ + a₂ + 1 = b₁ + b₂)
    (hrel : (((g : ℕ) : ZMod (3 ^ (n + 1 + 1 + 1)))⁻¹) ^ a₁ +
        3 * (((g : ℕ) : ZMod (3 ^ (n + 1 + 1 + 1)))⁻¹) ^ (a₂ + a₁) =
      (((g : ℕ) : ZMod (3 ^ (n + 1 + 1 + 1)))⁻¹) ^ b₁ +
        3 * (((g : ℕ) : ZMod (3 ^ (n + 1 + 1 + 1)))⁻¹) ^ (b₂ + b₁))
    (C : Finset ℕ) (L0 : ℕ) :
    27 * ((∑ a ∈ range L0, Pgeo θ a ^ 2) ^ 3 +
        2 * ∑ c ∈ C, (Pgeo θ a₁ * Pgeo θ a₂ * Pgeo θ (c + 1)) * (Pgeo θ b₁ * Pgeo θ b₂ * Pgeo θ c)) *
        BetKinf.QgInf g (Pgeo θ) n ≤ BetKinf.QgInf g (Pgeo θ) (n + 1 + 1 + 1) := by
  have hcop := BetKinf.coprime_of_mod hg
  have hP := BetA10.Pgeo_nonneg h0 h1.le
  have hm := BetAE.mass_range_le h0 h1
  set K := 27 * ((∑ a ∈ range L0, Pgeo θ a ^ 2) ^ 3 +
        2 * ∑ c ∈ C, (Pgeo θ a₁ * Pgeo θ a₂ * Pgeo θ (c + 1)) * (Pgeo θ b₁ * Pgeo θ b₂ * Pgeo θ c)) with hK
  have hl := (BetKinf.tendsto_Qgm hcop (Pgeo θ) hP hm n).const_mul K
  have hr := BetKinf.tendsto_Qgm hcop (Pgeo θ) hP hm (n + 1 + 1 + 1)
  refine le_of_tendsto_of_tendsto hl hr ?_
  rw [Filter.EventuallyLE, Filter.eventually_atTop]
  refine ⟨L0 + C.sup id + a₁ + a₂ + b₁ + b₂ + 2, fun L hL => ?_⟩
  have hCL : ∀ c ∈ C, c + 1 < L := fun c hc => by
    have : c ≤ C.sup id := Finset.le_sup (f := id) hc
    omega
  have hmain := Qgm_overlap hcop L (Pgeo θ) hP n a₁ a₂ b₁ b₂ hab hs hrel C hCL (by omega) (by omega)
    (by omega) (by omega)
  have hsub : (∑ a ∈ range L0, Pgeo θ a ^ 2) ≤ ∑ a ∈ range L, Pgeo θ a ^ 2 :=
    sum_le_sum_of_subset_of_nonneg (range_subset_range.mpr (by omega)) (fun a _ _ => sq_nonneg _)
  have hcube : (∑ a ∈ range L0, Pgeo θ a ^ 2) ^ 3 ≤ (∑ a ∈ range L, Pgeo θ a ^ 2) ^ 3 :=
    pow_le_pow_left₀ (sum_nonneg (fun a _ => sq_nonneg _)) hsub 3
  have hQ : 0 ≤ Qgm g L (Pgeo θ) n := by
    unfold Qgm; exact mul_nonneg (by positivity) (sum_nonneg (fun _ _ => sq_nonneg _))
  calc K * Qgm g L (Pgeo θ) n ≤ 27 * ((∑ a ∈ range L, Pgeo θ a ^ 2) ^ 3 +
        2 * ∑ c ∈ C, (Pgeo θ a₁ * Pgeo θ a₂ * Pgeo θ (c + 1)) * (Pgeo θ b₁ * Pgeo θ b₂ * Pgeo θ c)) *
        Qgm g L (Pgeo θ) n := by
        apply mul_le_mul_of_nonneg_right _ hQ
        rw [hK]; linarith
    _ ≤ Qgm g L (Pgeo θ) (n + 1 + 1 + 1) := hmain

/-! ## The overlap point D2: the 3-adic root of `x³ + x² + 3` -/

/-- Lower bound for the letter weights on `[1/2, 501/1000]`. -/
noncomputable def lb (a : ℕ) : ℝ := if a = 0 then 0 else (499 / 1000) * (1 / 2) ^ (a - 1)

theorem lb_nonneg (a : ℕ) : 0 ≤ lb a := by unfold lb; split_ifs <;> positivity

theorem lb_le {θ : ℝ} (h0 : 1 / 2 ≤ θ) (h1 : θ ≤ 501 / 1000) (a : ℕ) : lb a ≤ Pgeo θ a := by
  unfold lb Pgeo
  split_ifs
  · exact le_rfl
  · exact mul_le_mul (by linarith) (pow_le_pow_left₀ (by norm_num) h0 _) (by positivity) (by linarith)

theorem m2 {a b c d : ℝ} (h1 : a ≤ c) (h2 : b ≤ d) (ha : 0 ≤ a) (hb : 0 ≤ b) : a * b ≤ c * d :=
  mul_le_mul h1 h2 hb (ha.trans h1)

/-- The constant of the D2 pair family `(1,3,c+1) ~ (3,2,c)`, `c ∈ {1,2,3}`, diagonal truncated at 8 letters. -/
noncomputable def KD2 (θ : ℝ) : ℝ :=
  27 * ((∑ a ∈ range 8, Pgeo θ a ^ 2) ^ 3 +
    2 * ∑ c ∈ ({1, 2, 3} : Finset ℕ), (Pgeo θ 1 * Pgeo θ 3 * Pgeo θ (c + 1)) * (Pgeo θ 3 * Pgeo θ 2 * Pgeo θ c))

theorem KD2_gt_one {θ : ℝ} (h0 : 1 / 2 < θ) (h1 : θ ≤ 501 / 1000) : 1 < KD2 θ := by
  have l := lb_le h0.le h1
  have hd : ∑ a ∈ range 8, lb a ^ 2 ≤ ∑ a ∈ range 8, Pgeo θ a ^ 2 :=
    sum_le_sum (fun a _ => pow_le_pow_left₀ (lb_nonneg a) (l a) 2)
  have hd3 : (∑ a ∈ range 8, lb a ^ 2) ^ 3 ≤ (∑ a ∈ range 8, Pgeo θ a ^ 2) ^ 3 :=
    pow_le_pow_left₀ (sum_nonneg (fun a _ => sq_nonneg _)) hd 3
  have hp : ∀ c : ℕ, lb 1 * lb 3 * lb (c + 1) * (lb 3 * lb 2 * lb c) ≤
      Pgeo θ 1 * Pgeo θ 3 * Pgeo θ (c + 1) * (Pgeo θ 3 * Pgeo θ 2 * Pgeo θ c) := by
    intro c
    have n := lb_nonneg
    exact m2 (m2 (m2 (l 1) (l 3) (n 1) (n 3)) (l (c + 1)) (mul_nonneg (n 1) (n 3)) (n _))
      (m2 (m2 (l 3) (l 2) (n 3) (n 2)) (l c) (mul_nonneg (n 3) (n 2)) (n _))
      (mul_nonneg (mul_nonneg (n 1) (n 3)) (n _)) (mul_nonneg (mul_nonneg (n 3) (n 2)) (n _))
  have hps : ∑ c ∈ ({1, 2, 3} : Finset ℕ), lb 1 * lb 3 * lb (c + 1) * (lb 3 * lb 2 * lb c) ≤
      ∑ c ∈ ({1, 2, 3} : Finset ℕ), Pgeo θ 1 * Pgeo θ 3 * Pgeo θ (c + 1) * (Pgeo θ 3 * Pgeo θ 2 * Pgeo θ c) :=
    sum_le_sum (fun c _ => hp c)
  have hnum : 1 < 27 * ((∑ a ∈ range 8, lb a ^ 2) ^ 3 +
      2 * ∑ c ∈ ({1, 2, 3} : Finset ℕ), lb 1 * lb 3 * lb (c + 1) * (lb 3 * lb 2 * lb c)) := by
    simp only [Finset.sum_range_succ, Finset.sum_range_zero, lb]
    norm_num
  unfold KD2
  linarith

theorem exists_D2 : ∃ z : ℤ_[3], z ^ 3 + z ^ 2 + 3 = 0 ∧ ‖z - 2‖ < 1 := by
  set F : Polynomial ℤ := Polynomial.X ^ 3 + Polynomial.X ^ 2 + Polynomial.C 3 with hF
  have h2 : F.aeval (2 : ℤ_[3]) = 15 := by simp [hF, map_ofNat]; norm_num
  have hd : F.derivative.aeval (2 : ℤ_[3]) = 16 := by simp [hF, map_ofNat]; norm_num
  have n15 : ‖(15 : ℤ_[3])‖ < 1 := by
    have := (PadicInt.norm_int_lt_one_iff_dvd (p := 3) 15).mpr (by norm_num)
    simpa using this
  have n16 : ‖(16 : ℤ_[3])‖ = 1 := by
    refine le_antisymm (PadicInt.norm_le_one _) (not_lt.mp (fun h => ?_))
    have := (PadicInt.norm_int_lt_one_iff_dvd (p := 3) 16).mp (by simpa using h)
    norm_num at this
  obtain ⟨z, hz, hz2, -⟩ := hensels_lemma (F := F) (a := 2) (by rw [h2, hd, n16]; simpa using n15)
  refine ⟨z, by simpa [hF, map_ofNat] using hz, by rwa [hd, n16] at hz2⟩

theorem appr_close (z : ℤ_[3]) (N : ℕ) : ‖((z.appr N : ℕ) : ℤ_[3]) - z‖ ≤ (3 : ℝ) ^ (-(N : ℤ)) := by
  rw [norm_sub_rev]
  have h := (PadicInt.norm_le_pow_iff_mem_span_pow (p := 3) (z - ((z.appr N : ℕ) : ℤ_[3])) N).mpr
    (PadicInt.appr_spec N z)
  exact_mod_cast h

theorem appr_class (z : ℤ_[3]) (hz : ‖z - 2‖ < 1) (N : ℕ) (hN : 1 ≤ N) : z.appr N % 3 = 2 := by
  have ha := appr_close z N
  have h3 : (3 : ℝ) ^ (-(N : ℤ)) < 1 := zpow_lt_one_of_neg₀ (by norm_num) (by omega)
  have hlt : ‖((z.appr N : ℕ) : ℤ_[3]) - 2‖ < 1 := by
    have e : ((z.appr N : ℕ) : ℤ_[3]) - 2 = (((z.appr N : ℕ) : ℤ_[3]) - z) + (z - 2) := by ring
    rw [e]
    exact lt_of_le_of_lt (PadicInt.nonarchimedean _ _) (max_lt (lt_of_le_of_lt ha h3) hz)
  have hd := (PadicInt.norm_int_lt_one_iff_dvd (p := 3) ((z.appr N : ℤ) - 2)).mp (by push_cast; exact hlt)
  omega

theorem appr_rel (z : ℤ_[3]) (hz : z ^ 3 + z ^ 2 + 3 = 0) (N : ℕ) :
    (((z.appr N : ℕ) : ZMod (3 ^ N))) ^ 4 - ((z.appr N : ℕ) : ZMod (3 ^ N)) ^ 2 +
      3 * ((z.appr N : ℕ) : ZMod (3 ^ N)) - 3 = 0 := by
  set a : ℤ_[3] := ((z.appr N : ℕ) : ℤ_[3]) with ha
  have hq : a ^ 4 - a ^ 2 + 3 * a - 3 = (a - z) * (a ^ 3 + a ^ 2 * z + a * z ^ 2 + z ^ 3 - a - z + 3) := by
    have : z ^ 4 - z ^ 2 + 3 * z - 3 = 0 := by linear_combination (z - 1) * hz
    linear_combination this
  have hk : ‖(((z.appr N : ℤ) ^ 4 - (z.appr N : ℤ) ^ 2 + 3 * (z.appr N : ℤ) - 3 : ℤ) : ℤ_[3])‖ ≤
      (3 : ℝ) ^ (-(N : ℤ)) := by
    push_cast
    rw [← ha, hq, norm_mul]
    calc ‖a - z‖ * ‖a ^ 3 + a ^ 2 * z + a * z ^ 2 + z ^ 3 - a - z + 3‖ ≤ (3 : ℝ) ^ (-(N : ℤ)) * 1 :=
          mul_le_mul (appr_close z N) (PadicInt.norm_le_one _) (norm_nonneg _) (zpow_nonneg (by norm_num) _)
      _ = _ := mul_one _
  have hdvd := (PadicInt.norm_int_le_pow_iff_dvd (p := 3)).mp hk
  have hz0 := (ZMod.intCast_zmod_eq_zero_iff_dvd _ (3 ^ N)).mpr (by exact_mod_cast hdvd)
  push_cast at hz0
  exact hz0

theorem appr_mod (z : ℤ_[3]) {n m : ℕ} (h : n ≤ m) : z.appr m % 3 ^ n = z.appr n := by
  have hd := PadicInt.dvd_appr_sub_appr z n m h
  have hle := PadicInt.appr_mono z h
  have hmod : z.appr n ≡ z.appr m [MOD 3 ^ n] := (Nat.modEq_iff_dvd' hle).mpr hd
  unfold Nat.ModEq at hmod
  rw [← hmod, Nat.mod_eq_of_lt (PadicInt.appr_lt z n)]

theorem QgInf_zero (g : ℕ) (P : ℕ → ℝ) : BetKinf.QgInf g P 0 = 1 := by
  have hl : BetKinf.lawInf g P 0 0 = 1 := by
    unfold BetKinf.lawInf
    rw [tsum_eq_single (fun i => i.elim0) (fun b hb => (hb (funext fun i => i.elim0)).elim)]
    simp [BetKinf.term, BetKinf.wtN]
    exact Subsingleton.elim _ _
  simp [BetKinf.QgInf, hl]

/-- **D2 is an exceptional point above ½.** The root `z ∈ ℤ₃` of `x³ + x² + 3` with `z ≡ 2 (mod 3)` has
  `Q_n(z) → ∞` for every `θ ∈ (1/2, 501/1000]` (`Q_n(z) = QgInf (z.appr n) n`, which only depends on
  `z mod 3^n` by `BetAE.QgInf_mod`). -/
theorem D2_exceptional : ∃ z : ℤ_[3], z ^ 3 + z ^ 2 + 3 = 0 ∧ ‖z - 2‖ < 1 ∧
    ∀ θ : ℝ, 1 / 2 < θ → θ ≤ 501 / 1000 →
      Tendsto (fun n => BetKinf.QgInf (z.appr n) (Pgeo θ) n) atTop atTop := by
  obtain ⟨z, hz, hz2⟩ := exists_D2
  refine ⟨z, hz, hz2, fun θ h0 h1 => ?_⟩
  have ht0 : (0 : ℝ) ≤ θ := by linarith
  have ht1 : θ < 1 := by linarith
  set Qf : ℕ → ℝ := fun n => BetKinf.QgInf (z.appr n) (Pgeo θ) n with hQf
  have hcompat : ∀ n m, n ≤ m → BetKinf.QgInf (z.appr m) (Pgeo θ) n = Qf n := by
    intro n m h
    rw [hQf, ← BetAE.QgInf_mod, appr_mod z h]
  have hK := KD2_gt_one h0 h1
  have hstep : ∀ n, KD2 θ * Qf n ≤ Qf (n + 1 + 1 + 1) := by
    intro n
    set g := z.appr (n + 1 + 1 + 1) with hg
    have hcl : g % 3 = 2 := appr_class z hz2 _ (by omega)
    have hcop := BetKinf.coprime_of_mod hcl
    have hrel0 := appr_rel z hz (n + 1 + 1 + 1)
    rw [← hg] at hrel0
    have e := BetWords.g_mul_inv hcop (n + 1 + 1 + 1)
    set G : ZMod (3 ^ (n + 1 + 1 + 1)) := ((g : ℕ) : ZMod (3 ^ (n + 1 + 1 + 1))) with hG
    set h : ZMod (3 ^ (n + 1 + 1 + 1)) := G⁻¹ with hh
    have hrel : h ^ 1 + 3 * h ^ (3 + 1) = h ^ 3 + 3 * h ^ (2 + 3) := by
      linear_combination h ^ 5 * hrel0 -
        (h * (1 + G * h + (G * h) ^ 2 + (G * h) ^ 3) - h ^ 3 * (1 + G * h) + 3 * h ^ 4) * e
    have := QgInf_overlap hcl ht0 ht1 n 1 3 3 2 (by norm_num) (by norm_num) hrel ({1, 2, 3} : Finset ℕ) 8
    rw [hcompat n _ (by omega)] at this
    exact this
  have hmono : Monotone Qf := by
    refine monotone_nat_of_le_succ (fun n => ?_)
    have := BetAE.QgInf_step (BetKinf.coprime_of_mod (appr_class z hz2 (n + 1) (by omega))) ht0 ht1 n
    rw [hcompat n (n + 1) (by omega)] at this
    exact this
  have hpow : ∀ m, KD2 θ ^ m ≤ Qf (3 * m) := by
    intro m
    induction m with
    | zero => simp [hQf, QgInf_zero]
    | succ m ih =>
      calc KD2 θ ^ (m + 1) = KD2 θ * KD2 θ ^ m := by ring
        _ ≤ KD2 θ * Qf (3 * m) := mul_le_mul_of_nonneg_left ih (by linarith)
        _ ≤ Qf (3 * m + 1 + 1 + 1) := hstep _
        _ = Qf (3 * (m + 1)) := by congr 1
  rw [tendsto_atTop]
  intro b
  obtain ⟨m, hm⟩ := (tendsto_atTop.mp (tendsto_pow_atTop_atTop_of_one_lt hK)) b |>.exists_forall_of_atTop
  rw [eventually_atTop]
  exact ⟨3 * m, fun n hn => (hm m le_rfl).trans ((hpow m).trans (hmono hn))⟩

/-! ## The quadratic overlap point E1 (orders 18/19): root of g² + g + 3, pair (1,2,c+1) ~ (3,1,c) -/

/-- Lower bound for the letter weights on `[1/2, 101/200]`. -/
noncomputable def lbE (a : ℕ) : ℝ := if a = 0 then 0 else (99 / 200) * (1 / 2) ^ (a - 1)

theorem lbE_nonneg (a : ℕ) : 0 ≤ lbE a := by unfold lbE; split_ifs <;> positivity

theorem lbE_le {θ : ℝ} (h0 : 1 / 2 ≤ θ) (h1 : θ ≤ 101 / 200) (a : ℕ) : lbE a ≤ Pgeo θ a := by
  unfold lbE Pgeo
  split_ifs
  · exact le_rfl
  · exact mul_le_mul (by linarith) (pow_le_pow_left₀ (by norm_num) h0 _) (by positivity) (by linarith)

/-- The constant of the E1 pair family `(1,2,c+1) ~ (3,1,c)`, `c ∈ {1,2,3}`, diagonal truncated at 8 letters. -/
noncomputable def KE1 (θ : ℝ) : ℝ :=
  27 * ((∑ a ∈ range 8, Pgeo θ a ^ 2) ^ 3 +
    2 * ∑ c ∈ ({1, 2, 3} : Finset ℕ), (Pgeo θ 1 * Pgeo θ 2 * Pgeo θ (c + 1)) * (Pgeo θ 3 * Pgeo θ 1 * Pgeo θ c))

theorem KE1_gt_one {θ : ℝ} (h0 : 1 / 2 < θ) (h1 : θ ≤ 101 / 200) : 1 < KE1 θ := by
  have l := lbE_le h0.le h1
  have hd : ∑ a ∈ range 8, lbE a ^ 2 ≤ ∑ a ∈ range 8, Pgeo θ a ^ 2 :=
    sum_le_sum (fun a _ => pow_le_pow_left₀ (lbE_nonneg a) (l a) 2)
  have hd3 : (∑ a ∈ range 8, lbE a ^ 2) ^ 3 ≤ (∑ a ∈ range 8, Pgeo θ a ^ 2) ^ 3 :=
    pow_le_pow_left₀ (sum_nonneg (fun a _ => sq_nonneg _)) hd 3
  have hp : ∀ c : ℕ, lbE 1 * lbE 2 * lbE (c + 1) * (lbE 3 * lbE 1 * lbE c) ≤
      Pgeo θ 1 * Pgeo θ 2 * Pgeo θ (c + 1) * (Pgeo θ 3 * Pgeo θ 1 * Pgeo θ c) := by
    intro c
    have n := lbE_nonneg
    exact m2 (m2 (m2 (l 1) (l 2) (n 1) (n 2)) (l (c + 1)) (mul_nonneg (n 1) (n 2)) (n _))
      (m2 (m2 (l 3) (l 1) (n 3) (n 1)) (l c) (mul_nonneg (n 3) (n 1)) (n _))
      (mul_nonneg (mul_nonneg (n 1) (n 2)) (n _)) (mul_nonneg (mul_nonneg (n 3) (n 1)) (n _))
  have hps : ∑ c ∈ ({1, 2, 3} : Finset ℕ), lbE 1 * lbE 2 * lbE (c + 1) * (lbE 3 * lbE 1 * lbE c) ≤
      ∑ c ∈ ({1, 2, 3} : Finset ℕ), Pgeo θ 1 * Pgeo θ 2 * Pgeo θ (c + 1) * (Pgeo θ 3 * Pgeo θ 1 * Pgeo θ c) :=
    sum_le_sum (fun c _ => hp c)
  have hnum : 1 < 27 * ((∑ a ∈ range 8, lbE a ^ 2) ^ 3 +
      2 * ∑ c ∈ ({1, 2, 3} : Finset ℕ), lbE 1 * lbE 2 * lbE (c + 1) * (lbE 3 * lbE 1 * lbE c)) := by
    simp only [Finset.sum_range_succ, Finset.sum_range_zero, lbE]
    norm_num
  unfold KE1
  linarith

theorem exists_E1 : ∃ z : ℤ_[3], z ^ 2 + z + 3 = 0 ∧ ‖z - 2‖ < 1 := by
  set F : Polynomial ℤ := Polynomial.X ^ 2 + Polynomial.X + Polynomial.C 3 with hF
  have h2 : F.aeval (2 : ℤ_[3]) = 9 := by simp [hF, map_ofNat]; norm_num
  have hd : F.derivative.aeval (2 : ℤ_[3]) = 5 := by simp [hF, map_ofNat]; norm_num
  have n9 : ‖(9 : ℤ_[3])‖ < 1 := by
    have := (PadicInt.norm_int_lt_one_iff_dvd (p := 3) 9).mpr (by norm_num)
    simpa using this
  have n5 : ‖(5 : ℤ_[3])‖ = 1 := by
    refine le_antisymm (PadicInt.norm_le_one _) (not_lt.mp (fun h => ?_))
    have := (PadicInt.norm_int_lt_one_iff_dvd (p := 3) 5).mp (by simpa using h)
    norm_num at this
  obtain ⟨z, hz, hz2, -⟩ := hensels_lemma (F := F) (a := 2) (by rw [h2, hd, n5]; simpa using n9)
  refine ⟨z, by simpa [hF, map_ofNat] using hz, by rwa [hd, n5] at hz2⟩

theorem appr_relE (z : ℤ_[3]) (hz : z ^ 2 + z + 3 = 0) (N : ℕ) :
    (((z.appr N : ℕ) : ZMod (3 ^ N))) ^ 3 + 2 * ((z.appr N : ℕ) : ZMod (3 ^ N)) - 3 = 0 := by
  set a : ℤ_[3] := ((z.appr N : ℕ) : ℤ_[3]) with ha
  have hq : a ^ 3 + 2 * a - 3 = (a - z) * (a ^ 2 + a * z + z ^ 2 + 2) := by
    have : z ^ 3 + 2 * z - 3 = 0 := by linear_combination (z - 1) * hz
    linear_combination this
  have hk : ‖(((z.appr N : ℤ) ^ 3 + 2 * (z.appr N : ℤ) - 3 : ℤ) : ℤ_[3])‖ ≤ (3 : ℝ) ^ (-(N : ℤ)) := by
    push_cast
    rw [← ha, hq, norm_mul]
    calc ‖a - z‖ * ‖a ^ 2 + a * z + z ^ 2 + 2‖ ≤ (3 : ℝ) ^ (-(N : ℤ)) * 1 :=
          mul_le_mul (appr_close z N) (PadicInt.norm_le_one _) (norm_nonneg _) (zpow_nonneg (by norm_num) _)
      _ = _ := mul_one _
  have hdvd := (PadicInt.norm_int_le_pow_iff_dvd (p := 3)).mp hk
  have hz0 := (ZMod.intCast_zmod_eq_zero_iff_dvd _ (3 ^ N)).mpr (by exact_mod_cast hdvd)
  push_cast at hz0
  exact hz0

/-- **E1 is an exceptional point above ½.** The root `z ∈ ℤ₃` of `x² + x + 3` with `z ≡ 2 (mod 3)`
  (E1 = (−1+√−11)/2, ≡ 424491824 mod 3^19) has `Q_n(z) → ∞` for every `θ ∈ (1/2, 101/200]`. -/
theorem E1_exceptional : ∃ z : ℤ_[3], z ^ 2 + z + 3 = 0 ∧ ‖z - 2‖ < 1 ∧
    ∀ θ : ℝ, 1 / 2 < θ → θ ≤ 101 / 200 →
      Tendsto (fun n => BetKinf.QgInf (z.appr n) (Pgeo θ) n) atTop atTop := by
  obtain ⟨z, hz, hz2⟩ := exists_E1
  refine ⟨z, hz, hz2, fun θ h0 h1 => ?_⟩
  have ht0 : (0 : ℝ) ≤ θ := by linarith
  have ht1 : θ < 1 := by linarith
  set Qf : ℕ → ℝ := fun n => BetKinf.QgInf (z.appr n) (Pgeo θ) n with hQf
  have hcompat : ∀ n m, n ≤ m → BetKinf.QgInf (z.appr m) (Pgeo θ) n = Qf n := by
    intro n m h
    rw [hQf, ← BetAE.QgInf_mod, appr_mod z h]
  have hK := KE1_gt_one h0 h1
  have hstep : ∀ n, KE1 θ * Qf n ≤ Qf (n + 1 + 1 + 1) := by
    intro n
    set g := z.appr (n + 1 + 1 + 1) with hg
    have hcl : g % 3 = 2 := appr_class z hz2 _ (by omega)
    have hcop := BetKinf.coprime_of_mod hcl
    have hrel0 := appr_relE z hz (n + 1 + 1 + 1)
    rw [← hg] at hrel0
    have e := BetWords.g_mul_inv hcop (n + 1 + 1 + 1)
    set G : ZMod (3 ^ (n + 1 + 1 + 1)) := ((g : ℕ) : ZMod (3 ^ (n + 1 + 1 + 1))) with hG
    set h : ZMod (3 ^ (n + 1 + 1 + 1)) := G⁻¹ with hh
    have hrel : h ^ 1 + 3 * h ^ (2 + 1) = h ^ 3 + 3 * h ^ (1 + 3) := by
      linear_combination h ^ 4 * hrel0 - (h * (1 + G * h + (G * h) ^ 2) + 2 * h ^ 3) * e
    have := QgInf_overlap hcl ht0 ht1 n 1 2 3 1 (by norm_num) (by norm_num) hrel ({1, 2, 3} : Finset ℕ) 8
    rw [hcompat n _ (by omega)] at this
    exact this
  have hmono : Monotone Qf := by
    refine monotone_nat_of_le_succ (fun n => ?_)
    have := BetAE.QgInf_step (BetKinf.coprime_of_mod (appr_class z hz2 (n + 1) (by omega))) ht0 ht1 n
    rw [hcompat n (n + 1) (by omega)] at this
    exact this
  have hpow : ∀ m, KE1 θ ^ m ≤ Qf (3 * m) := by
    intro m
    induction m with
    | zero => simp [hQf, QgInf_zero]
    | succ m ih =>
      calc KE1 θ ^ (m + 1) = KE1 θ * KE1 θ ^ m := by ring
        _ ≤ KE1 θ * Qf (3 * m) := mul_le_mul_of_nonneg_left ih (by linarith)
        _ ≤ Qf (3 * m + 1 + 1 + 1) := hstep _
        _ = Qf (3 * (m + 1)) := by congr 1
  rw [tendsto_atTop]
  intro b
  obtain ⟨m, hm⟩ := (tendsto_atTop.mp (tendsto_pow_atTop_atTop_of_one_lt hK)) b |>.exists_forall_of_atTop
  rw [eventually_atTop]
  exact ⟨3 * m, fun n hn => (hm m le_rfl).trans ((hpow m).trans (hmono hn))⟩

end BetOverlap
