/-
  ELink.lean — E-chain E6′ (paper/workstream0.md): the syr ↔ Tao link.
  Tao's Lemma 1.12 recursion with Geom(1/2) letters a ≥ 1, truncated to letters a < K, is
    syr K G n,   G a = [a ≠ 0]·(1/2)^a.
  Theorem (syr_link): if L ≥ 1 and 2^L ≡ 1 [MOD 3^n], then for every x,
    syr K G n x → syr L (Pfold L) n x   as K → ∞.
  Corollary (Q_link): the headline Q n is the K → ∞ limit of the L² mass 3^n Σ_x (syr K G n x)² of the
  truncated recursion (n ≥ 1).
  Kept out of EHead's import graph (it needs EPfoldSeries / SpecificLimits).
-/
import EFold
import EPfoldSeries
import EHead

open Finset Filter Topology

/-- Geom(1/2) letter weights, letter 0 unused. -/
noncomputable def G (a : ℕ) : ℝ := if a = 0 then 0 else (1 / 2 : ℝ) ^ a

theorem G_nonneg (a : ℕ) : 0 ≤ G a := by unfold G; split_ifs <;> positivity

/-- syr is continuous in the (finitely many relevant) weights. -/
theorem syr_tendsto_weights (L : ℕ) (Pm : ℕ → ℕ → ℝ) (P : ℕ → ℝ)
    (h : ∀ b < L, Tendsto (fun m => Pm m b) atTop (𝓝 (P b))) :
    ∀ n x, Tendsto (fun m => syr L (Pm m) n x) atTop (𝓝 (syr L P n x))
  | 0, x => by simp only [syr]; exact tendsto_const_nhds
  | n + 1, x => by
    simp only [syr]
    refine tendsto_finsetSum _ (fun a ha => ?_)
    rw [mem_filter, mem_range] at ha
    exact (h a ha.1).mul (syr_tendsto_weights L Pm P h n _)

/-- The folded weights of G converge to Pfold. -/
theorem foldW_G_tendsto (L : ℕ) (hL : 1 ≤ L) (b : ℕ) (hb : b < L) :
    Tendsto (fun m => foldW L m G b) atTop (𝓝 (Pfold L b)) := by
  rcases Nat.eq_zero_or_pos b with hb0 | hbpos
  · subst hb0
    rw [← tendsto_add_atTop_iff_nat 1]
    have e : (fun m => foldW L (m + 1) G 0) = fun m => ∑ j ∈ range m, (1 / 2 : ℝ) ^ ((j + 1) * L) := by
      funext m
      unfold foldW
      rw [sum_range_succ']
      have h0 : G (0 * L + 0) = 0 := by simp [G]
      rw [h0, add_zero]
      refine sum_congr rfl (fun j _ => ?_)
      unfold G
      have hpos : 0 < (j + 1) * L := Nat.mul_pos (Nat.succ_pos j) hL
      rw [if_neg (by omega), add_zero]
    rw [e]
    exact (Pfold_zero_hasSum L hL).tendsto_sum_nat
  · have e : (fun m => foldW L m G b) = fun m => ∑ j ∈ range m, (1 / 2 : ℝ) ^ (b + j * L) := by
      funext m
      unfold foldW
      refine sum_congr rfl (fun j _ => ?_)
      unfold G
      rw [if_neg (by omega), add_comm]
    rw [e]
    exact (Pfold_hasSum L b hbpos hb).tendsto_sum_nat

theorem syr_G_mono (n x : ℕ) : Monotone (fun K => syr K G n x) :=
  monotone_nat_of_le_succ (fun K => syr_mono_L K G G_nonneg n x)

/-- **E6′.** -/
theorem syr_link (L n : ℕ) (hL : 1 ≤ L) (h : 2 ^ L ≡ 1 [MOD 3 ^ n]) (x : ℕ) :
    Tendsto (fun K => syr K G n x) atTop (𝓝 (syr L (Pfold L) n x)) := by
  set l := syr L (Pfold L) n x
  -- along K = m·L
  have hsub : Tendsto (fun m => syr (m * L) G n x) atTop (𝓝 l) := by
    have e : (fun m => syr (m * L) G n x) = fun m => syr L (foldW L m G) n x := by
      funext m; exact syr_fold_general L m G n h x
    rw [e]
    exact syr_tendsto_weights L (fun m => foldW L m G) (Pfold L) (foldW_G_tendsto L hL) n x
  have hmonoS : Monotone (fun m => syr (m * L) G n x) :=
    fun a b hab => syr_G_mono n x (Nat.mul_le_mul_right L hab)
  have hup : ∀ K, syr K G n x ≤ l := by
    intro K
    have hK : K ≤ (K + 1) * L := by nlinarith
    exact le_trans (syr_G_mono n x hK) (hmonoS.ge_of_tendsto hsub (K + 1))
  have hdiv : Tendsto (fun K => K / L) atTop atTop :=
    tendsto_atTop_atTop.mpr (fun b => ⟨b * L, fun K hK => (Nat.le_div_iff_mul_le hL).mpr hK⟩)
  have hlow : Tendsto (fun K => syr (K / L * L) G n x) atTop (𝓝 l) := hsub.comp hdiv
  refine tendsto_of_tendsto_of_tendsto_of_le_of_le hlow tendsto_const_nhds (fun K => ?_) hup
  exact syr_G_mono n x (Nat.div_mul_le_self K L)

/-- E6′ at the headline's L n = 2·3^(n−1). -/
theorem syr_link_headline (n x : ℕ) (hn : 1 ≤ n) :
    Tendsto (fun K => syr K G n x) atTop (𝓝 (syr (Lh n) (Pfold (Lh n)) n x)) := by
  obtain ⟨m, rfl⟩ : ∃ m, n = m + 1 := ⟨n - 1, by omega⟩
  rw [Lh_succ]
  exact syr_link _ _ (by have : 0 < 3 ^ m := by positivity
                         omega) (two_pow_order m) x

/-- The headline Q n is the limit of the L² mass of Tao's truncated recursion. -/
theorem Q_link (n : ℕ) (hn : 1 ≤ n) :
    Tendsto (fun K => 3 ^ n * ∑ x ∈ range (3 ^ n), (syr K G n x) ^ 2) atTop (𝓝 (Q n)) := by
  unfold Q
  exact tendsto_const_nhds.mul (tendsto_finsetSum _ (fun x _ => (syr_link_headline n x hn).pow 2))

/-- **E7, limit form.** Q n → ∞ (Q is nondecreasing and unbounded). -/
theorem Q_tendsto_atTop : Tendsto Q atTop atTop :=
  tendsto_atTop_atTop_of_monotone Q_mono (fun b => (Q_unbounded b).imp (fun _ h => h.le))

#print axioms Q_tendsto_atTop
#print axioms syr_link
#print axioms syr_link_headline
#print axioms Q_link
