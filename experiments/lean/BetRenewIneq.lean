import BetRenewSerg

/-!
# E1 renewal port, step R2: the renewal inequality (finite letters)

With letters in `Fin K`, weights `P` and `Cs n = Σ_{x < 3^n} syrg(x)²` (so `Qgm = 3^n · Cs`):

* `Cs_eq` : `Cs n = Σ_{(w, w')} P(w) P(w') [serg w = serg w']`, the collision-sum form.
* `block_le` : for a prefix pair `(U, V)` of length `ℓ ≤ n` with equal totals and equal prefix parts at level `n`,
  the word pairs starting with `(U, V)` contribute at least `P(U) P(V) · Cs (n - ℓ)`. The injection is
  `(t, t') ↦ (U·t, V·t')`, and `BetRenewSerg.serg_cat_eq_n` carries tail collisions to collisions.
* **`renewal_ineq`** : for a finite prefix-free list of such blocks,
  `Σ_b P(U_b) P(V_b) · Cs (n - ℓ_b) ≤ Cs n`, and `renewal_Qgm`: `Σ_b 3^{ℓ_b} P(U_b) P(V_b) Q_{n-ℓ_b} ≤ Q_n`.

Prefix-free: for `b ≠ c` with `ℓ_b ≤ ℓ_c` the pair `(U_b, V_b)` is not the length-`ℓ_b` prefix pair of
`(U_c, V_c)`. Only the direction "tail collision ⇒ collision" is used, so no injectivity of `serg` is needed.
-/

open Finset BetDefs BetWords BetRenewSerg

namespace BetRenewIneq

/-- Weight of a word. -/
noncomputable def wP {n K : ℕ} (P : ℕ → ℝ) (w : Fin n → Fin K) : ℝ := ∏ i, P (w i)

/-- The word as a sequence (padded by 0). -/
def wn {n K : ℕ} (w : Fin n → Fin K) : ℕ → ℕ := wext (fun i => (w i : ℕ))

/-- Collision sum. -/
noncomputable def Cs (g K : ℕ) (P : ℕ → ℝ) (n : ℕ) : ℝ := ∑ x ∈ range (3 ^ n), (syrg g K P n x) ^ 2

/-- Collision term of a word pair. -/
noncomputable def coll (g K : ℕ) (P : ℕ → ℝ) (n : ℕ) (p : (Fin n → Fin K) × (Fin n → Fin K)) : ℝ :=
  wP P p.1 * wP P p.2 * (if serg g n (wn p.1) = serg g n (wn p.2) then 1 else 0)

theorem coll_nonneg (g K : ℕ) (P : ℕ → ℝ) (hP : ∀ a, 0 ≤ P a) (n : ℕ) (p) : 0 ≤ coll g K P n p := by
  unfold coll wP
  refine mul_nonneg (mul_nonneg (prod_nonneg (fun i _ => hP _)) (prod_nonneg (fun i _ => hP _))) ?_
  split_ifs <;> norm_num

theorem ind_sum (M : ℕ) [NeZero M] (a b : ZMod M) :
    ∑ x ∈ range M, (if a = (x : ZMod M) then (1 : ℝ) else 0) * (if b = (x : ZMod M) then 1 else 0) =
      if a = b then 1 else 0 := by
  have e : ∀ x ∈ range M, (if a = (x : ZMod M) then (1 : ℝ) else 0) * (if b = (x : ZMod M) then 1 else 0) =
      if x = a.val then (if a = b then 1 else 0) else 0 := by
    intro x hx
    have hxv : ((x : ZMod M)).val = x := ZMod.val_natCast_of_lt (mem_range.mp hx)
    by_cases h : x = a.val
    · have hax : a = (x : ZMod M) := by rw [h, ZMod.natCast_zmod_val]
      rw [if_pos h, if_pos hax, ← hax]
      by_cases hab : a = b
      · rw [if_pos hab.symm, if_pos hab]; ring
      · rw [if_neg (fun h' => hab h'.symm), if_neg hab]; ring
    · have hax : a ≠ (x : ZMod M) := fun h' => h (by rw [h', hxv])
      rw [if_neg h, if_neg hax, zero_mul]
  rw [sum_congr rfl e, sum_ite_eq' (range M) a.val, if_pos (mem_range.mpr (ZMod.val_lt a))]

/-- **Collision-sum form.** -/
theorem Cs_eq {g : ℕ} (hg : Nat.Coprime 3 g) (K : ℕ) (P : ℕ → ℝ) (n : ℕ) :
    Cs g K P n = ∑ p : (Fin n → Fin K) × (Fin n → Fin K), coll g K P n p := by
  have : NeZero (3 ^ n) := ⟨by positivity⟩
  unfold Cs
  rw [sum_congr rfl (fun x hx => by rw [syrg_eq_lawKg hg P K n x (mem_range.mp hx)])]
  unfold lawKg
  simp only [sq, sum_mul_sum]
  rw [sum_comm, Fintype.sum_prod_type]
  refine sum_congr rfl (fun w _ => ?_)
  rw [sum_comm]
  refine sum_congr rfl (fun w' _ => ?_)
  have e : ∀ x ∈ range (3 ^ n), (∏ i, P (w i)) *
      (if serg g n (wext (fun i => (w i : ℕ))) = (x : ZMod (3 ^ n)) then (1 : ℝ) else 0) *
      ((∏ i, P (w' i)) * (if serg g n (wext (fun i => (w' i : ℕ))) = (x : ZMod (3 ^ n)) then 1 else 0)) =
      ((∏ i, P (w i)) * (∏ i, P (w' i))) *
      ((if serg g n (wext (fun i => (w i : ℕ))) = (x : ZMod (3 ^ n)) then (1 : ℝ) else 0) *
        (if serg g n (wext (fun i => (w' i : ℕ))) = (x : ZMod (3 ^ n)) then 1 else 0)) := by
    intro x _; ring
  rw [sum_congr rfl e, ← mul_sum, ind_sum]
  rfl

theorem pre_congr (g N ℓ : ℕ) (a b : ℕ → ℕ) (h : ∀ j < ℓ, a j = b j) : pre g N ℓ a = pre g N ℓ b := by
  unfold pre
  refine sum_congr rfl (fun i hi => ?_)
  rw [sum_congr rfl (fun j hj => h j (by have := mem_range.mp hi; have := mem_range.mp hj; omega))]

theorem coe_append {ℓ r K : ℕ} (u : Fin ℓ → Fin K) (t : Fin r → Fin K) :
    (fun i => ((Fin.append u t i : Fin K) : ℕ)) = Fin.append (fun i => (u i : ℕ)) (fun i => (t i : ℕ)) := by
  funext i
  refine Fin.addCases (fun i => ?_) (fun i => ?_) i <;> simp

theorem wn_append {ℓ r K : ℕ} (u : Fin ℓ → Fin K) (t : Fin r → Fin K) :
    wn (Fin.append u t) = cat ℓ (wn u) (wn t) := by
  unfold wn; rw [coe_append, wext_append]

theorem wP_append {ℓ r K : ℕ} (P : ℕ → ℝ) (u : Fin ℓ → Fin K) (t : Fin r → Fin K) :
    wP P (Fin.append u t) = wP P u * wP P t := by
  unfold wP
  rw [Fin.prod_univ_add]
  simp

theorem wn_lt {n K : ℕ} (w : Fin n → Fin K) {j : ℕ} (hj : j < n) : wn w j = (w ⟨j, hj⟩ : ℕ) := by
  simp [wn, wext, hj]

/-- The prefix word built from a sequence with letters `< K`. -/
def mkw (ℓ K : ℕ) (U : ℕ → ℕ) (hU : ∀ j < ℓ, U j < K) : Fin ℓ → Fin K := fun i => ⟨U i, hU i i.2⟩

theorem wn_mkw (ℓ K : ℕ) (U : ℕ → ℕ) (hU : ∀ j < ℓ, U j < K) {j : ℕ} (hj : j < ℓ) :
    wn (mkw ℓ K U hU) j = U j := by
  rw [wn_lt _ hj]; rfl

theorem wP_mkw (ℓ K : ℕ) (P : ℕ → ℝ) (U : ℕ → ℕ) (hU : ∀ j < ℓ, U j < K) :
    wP P (mkw ℓ K U hU) = ∏ j ∈ range ℓ, P (U j) := by
  unfold wP mkw
  exact Fin.prod_univ_eq_prod_range (fun j => P (U j)) ℓ

/-- Word pairs with prefix pair `(U, V)` of length `ℓ`. -/
def Sb {n K : ℕ} (ℓ : ℕ) (U V : ℕ → ℕ) : Finset ((Fin n → Fin K) × (Fin n → Fin K)) :=
  univ.filter (fun p => ∀ j < ℓ, wn p.1 j = U j ∧ wn p.2 j = V j)

theorem append_inj {ℓ r K : ℕ} (u : Fin ℓ → Fin K) {t t' : Fin r → Fin K}
    (h : Fin.append u t = Fin.append u t') : t = t' := by
  funext i
  have := congrFun h (Fin.natAdd ℓ i)
  simpa using this

/-- **One block.** -/
theorem block_le {g : ℕ} (hg : Nat.Coprime 3 g) (K : ℕ) (P : ℕ → ℝ) (hP : ∀ a, 0 ≤ P a)
    (ℓ n : ℕ) (hn : ℓ ≤ n) (U V : ℕ → ℕ) (hU : ∀ j < ℓ, U j < K) (hV : ∀ j < ℓ, V j < K)
    (hT : ∑ j ∈ range ℓ, U j = ∑ j ∈ range ℓ, V j) (hA : pre g n ℓ U = pre g n ℓ V) :
    (∏ j ∈ range ℓ, P (U j)) * (∏ j ∈ range ℓ, P (V j)) * Cs g K P (n - ℓ) ≤
      ∑ p ∈ (Sb (n := n) (K := K) ℓ U V), coll g K P n p := by
  obtain ⟨r, rfl⟩ := Nat.exists_eq_add_of_le hn
  rw [show ℓ + r - ℓ = r by omega, Cs_eq hg, mul_sum]
  set u := mkw ℓ K U hU
  set v := mkw ℓ K V hV
  set φ : (Fin r → Fin K) × (Fin r → Fin K) → (Fin (ℓ + r) → Fin K) × (Fin (ℓ + r) → Fin K) :=
    fun q => (Fin.append u q.1, Fin.append v q.2) with hφ
  have hinj : Set.InjOn φ ↑(univ : Finset ((Fin r → Fin K) × (Fin r → Fin K))) := by
    intro q _ q' _ h
    simp only [hφ, Prod.mk.injEq] at h
    exact Prod.ext (append_inj u h.1) (append_inj v h.2)
  have hsub : (univ : Finset _).image φ ⊆ Sb ℓ U V := by
    intro p hp
    obtain ⟨q, _, rfl⟩ := mem_image.mp hp
    simp only [Sb, mem_filter, mem_univ, true_and, hφ, wn_append]
    intro j hj
    simp only [cat, hj, if_true]
    exact ⟨wn_mkw ℓ K U hU hj, wn_mkw ℓ K V hV hj⟩
  have hU' : ∀ j < ℓ, wn u j = U j := fun j hj => wn_mkw ℓ K U hU hj
  have hV' : ∀ j < ℓ, wn v j = V j := fun j hj => wn_mkw ℓ K V hV hj
  have hterm : ∀ q, (∏ j ∈ range ℓ, P (U j)) * (∏ j ∈ range ℓ, P (V j)) * coll g K P r q ≤
      coll g K P (ℓ + r) (φ q) := by
    intro q
    unfold coll
    simp only [hφ, wP_append, wn_append]
    rw [← wP_mkw ℓ K P U hU, ← wP_mkw ℓ K P V hV]
    by_cases hc : serg g r (wn q.1) = serg g r (wn q.2)
    · have hT' : ∑ j ∈ range ℓ, wn u j = ∑ j ∈ range ℓ, wn v j := by
        rw [sum_congr rfl (fun j hj => hU' j (mem_range.mp hj)),
          sum_congr rfl (fun j hj => hV' j (mem_range.mp hj)), hT]
      have hA' : pre g (ℓ + r) ℓ (wn u) = pre g (ℓ + r) ℓ (wn v) := by
        rw [pre_congr g _ ℓ _ _ hU', pre_congr g _ ℓ _ _ hV', hA]
      have hc' := serg_cat_eq hg ℓ r (wn u) (wn v) (wn q.1) (wn q.2) hT' hA' hc
      rw [if_pos hc, if_pos hc']
      apply le_of_eq; ring
    · rw [if_neg hc, mul_zero, mul_zero]
      have hw : ∀ {m : ℕ} (w : Fin m → Fin K), 0 ≤ wP P w := fun w => prod_nonneg (fun i _ => hP _)
      exact mul_nonneg (mul_nonneg (mul_nonneg (hw _) (hw _)) (mul_nonneg (hw _) (hw _)))
        (by split_ifs <;> norm_num)
  calc ∑ q, (∏ j ∈ range ℓ, P (U j)) * (∏ j ∈ range ℓ, P (V j)) * coll g K P r q
      ≤ ∑ q, coll g K P (ℓ + r) (φ q) := sum_le_sum (fun q _ => hterm q)
    _ = ∑ p ∈ (univ : Finset _).image φ, coll g K P (ℓ + r) p := (sum_image hinj).symm
    _ ≤ ∑ p ∈ Sb ℓ U V, coll g K P (ℓ + r) p :=
        sum_le_sum_of_subset_of_nonneg hsub (fun p _ _ => coll_nonneg g K P hP _ p)

/-- **Renewal inequality (collision sums).** -/
theorem renewal_ineq {g : ℕ} (hg : Nat.Coprime 3 g) (K : ℕ) (P : ℕ → ℝ) (hP : ∀ a, 0 ≤ P a) (n : ℕ)
    {ι : Type*} [DecidableEq ι] (B : Finset ι) (ℓ : ι → ℕ) (U V : ι → ℕ → ℕ)
    (hn : ∀ b ∈ B, ℓ b ≤ n) (hU : ∀ b ∈ B, ∀ j < ℓ b, U b j < K) (hV : ∀ b ∈ B, ∀ j < ℓ b, V b j < K)
    (hT : ∀ b ∈ B, ∑ j ∈ range (ℓ b), U b j = ∑ j ∈ range (ℓ b), V b j)
    (hA : ∀ b ∈ B, pre g n (ℓ b) (U b) = pre g n (ℓ b) (V b))
    (hpf : ∀ b ∈ B, ∀ c ∈ B, b ≠ c → ℓ b ≤ ℓ c → ∃ j < ℓ b, U b j ≠ U c j ∨ V b j ≠ V c j) :
    ∑ b ∈ B, (∏ j ∈ range (ℓ b), P (U b j)) * (∏ j ∈ range (ℓ b), P (V b j)) * Cs g K P (n - ℓ b) ≤
      Cs g K P n := by
  set S : ι → Finset ((Fin n → Fin K) × (Fin n → Fin K)) := fun b => Sb (ℓ b) (U b) (V b) with hS
  have hdisj : (B : Set ι).PairwiseDisjoint S := by
    intro b hb c hc hbc
    rw [Function.onFun, Finset.disjoint_left]
    intro p hpb hpc
    simp only [hS, Sb, mem_filter, mem_univ, true_and] at hpb hpc
    rcases le_total (ℓ b) (ℓ c) with hle | hle
    · obtain ⟨j, hj, hne⟩ := hpf b hb c hc hbc hle
      have e1 := hpb j hj
      have e2 := hpc j (lt_of_lt_of_le hj hle)
      rcases hne with h | h
      · exact h (e1.1.symm.trans e2.1)
      · exact h (e1.2.symm.trans e2.2)
    · obtain ⟨j, hj, hne⟩ := hpf c hc b hb (Ne.symm hbc) hle
      have e1 := hpc j hj
      have e2 := hpb j (lt_of_lt_of_le hj hle)
      rcases hne with h | h
      · exact h (e1.1.symm.trans e2.1)
      · exact h (e1.2.symm.trans e2.2)
  calc ∑ b ∈ B, (∏ j ∈ range (ℓ b), P (U b j)) * (∏ j ∈ range (ℓ b), P (V b j)) * Cs g K P (n - ℓ b)
      ≤ ∑ b ∈ B, ∑ p ∈ S b, coll g K P n p :=
        sum_le_sum (fun b hb => block_le hg K P hP (ℓ b) n (hn b hb) (U b) (V b) (hU b hb) (hV b hb)
          (hT b hb) (hA b hb))
    _ = ∑ p ∈ B.biUnion S, coll g K P n p := (sum_biUnion hdisj).symm
    _ ≤ ∑ p, coll g K P n p :=
        sum_le_sum_of_subset_of_nonneg (subset_univ _) (fun p _ _ => coll_nonneg g K P hP n p)
    _ = Cs g K P n := (Cs_eq hg K P n).symm

/-- **Renewal inequality for `Qgm`.** -/
theorem renewal_Qgm {g : ℕ} (hg : Nat.Coprime 3 g) (K : ℕ) (P : ℕ → ℝ) (hP : ∀ a, 0 ≤ P a) (n : ℕ)
    {ι : Type*} [DecidableEq ι] (B : Finset ι) (ℓ : ι → ℕ) (U V : ι → ℕ → ℕ)
    (hn : ∀ b ∈ B, ℓ b ≤ n) (hU : ∀ b ∈ B, ∀ j < ℓ b, U b j < K) (hV : ∀ b ∈ B, ∀ j < ℓ b, V b j < K)
    (hT : ∀ b ∈ B, ∑ j ∈ range (ℓ b), U b j = ∑ j ∈ range (ℓ b), V b j)
    (hA : ∀ b ∈ B, pre g n (ℓ b) (U b) = pre g n (ℓ b) (V b))
    (hpf : ∀ b ∈ B, ∀ c ∈ B, b ≠ c → ℓ b ≤ ℓ c → ∃ j < ℓ b, U b j ≠ U c j ∨ V b j ≠ V c j) :
    ∑ b ∈ B, 3 ^ ℓ b * (∏ j ∈ range (ℓ b), P (U b j)) * (∏ j ∈ range (ℓ b), P (V b j)) *
      Qgm g K P (n - ℓ b) ≤ Qgm g K P n := by
  have h := renewal_ineq hg K P hP n B ℓ U V hn hU hV hT hA hpf
  have e : ∀ b ∈ B, 3 ^ ℓ b * (∏ j ∈ range (ℓ b), P (U b j)) * (∏ j ∈ range (ℓ b), P (V b j)) *
      Qgm g K P (n - ℓ b) = (3 : ℝ) ^ n *
      ((∏ j ∈ range (ℓ b), P (U b j)) * (∏ j ∈ range (ℓ b), P (V b j)) * Cs g K P (n - ℓ b)) := by
    intro b hb
    unfold Qgm
    rw [← Cs]
    have : (3 : ℝ) ^ n = 3 ^ ℓ b * 3 ^ (n - ℓ b) := by rw [← pow_add, Nat.add_sub_cancel' (hn b hb)]
    rw [this]; ring
  rw [sum_congr rfl e, ← mul_sum]
  unfold Qgm
  rw [← Cs]
  exact mul_le_mul_of_nonneg_left h (by positivity)

end BetRenewIneq
