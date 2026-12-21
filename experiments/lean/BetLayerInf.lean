import BetLayer
import BetAE

/-!
# Marginal consistency of the level laws in ℕ coordinates (l2_geometry §7.12, step (b))

Summing the level-(n+1) law over the fibre {y < 3^{n+1} : y ≡ z mod 3^n} gives the level-n law:

* `syrg_marg`   : truncated law: Σ_{fibre} syrg_{n+1} = (Σ_{a<K} P a) · syrg_n(z)  (from `BetAE.marg`);
* `lawInf_marg` : infinite geometric law (0 ≤ θ < 1): Σ_{fibre} lawInf_{n+1} = lawInf_n(z).

With `BetLayer.twist_red` this is the input for the orthogonal layer splitting f_{n+1} = ⅓π*f_n + h_{n+1}.
-/

open Finset Filter Topology

namespace BetLayerInf

open BetDefs BetWords BetKinf BetAE BetA10

theorem syrg_marg {g : ℕ} (hg : Nat.Coprime 3 g) (P : ℕ → ℝ) (K n z : ℕ) (hz : z < 3 ^ n) :
    ∑ y ∈ (range (3 ^ (n + 1))).filter (fun y => y % 3 ^ n = z), syrg g K P (n + 1) y
      = (∑ a ∈ range K, P a) * syrg g K P n z := by
  rw [syrg_eq_lawKg hg P K n z hz, sum_filter]
  have h : ∑ y ∈ range (3 ^ (n + 1)), (if y % 3 ^ n = z then syrg g K P (n + 1) y else 0)
      = ∑ y ∈ range (3 ^ (n + 1)), (fun z' : ZMod (3 ^ (n + 1)) =>
          if red n z' = (z : ZMod (3 ^ n)) then mu g P K (n + 1) z' else 0) (y : ZMod (3 ^ (n + 1))) := by
    refine sum_congr rfl (fun y hy => ?_)
    beta_reduce
    rw [map_natCast]
    have hiff : ((y : ZMod (3 ^ n)) = (z : ZMod (3 ^ n))) ↔ y % 3 ^ n = z := by
      rw [ZMod.natCast_eq_natCast_iff', Nat.mod_eq_of_lt hz]
    by_cases h' : y % 3 ^ n = z
    · rw [if_pos h', if_pos (hiff.mpr h'), syrg_eq_lawKg hg P K (n + 1) y (mem_range.mp hy)]
      rfl
    · rw [if_neg h', if_neg (fun e => h' (hiff.mp e))]
  rw [h, sum_range_zmod (n + 1) (fun z' : ZMod (3 ^ (n + 1)) =>
    if red n z' = (z : ZMod (3 ^ n)) then mu g P K (n + 1) z' else 0), ← sum_filter, marg hg P K n z]
  rfl

theorem lawInf_marg {g : ℕ} (hg : Nat.Coprime 3 g) {θ : ℝ} (h0 : 0 ≤ θ) (h1 : θ < 1) (n z : ℕ) (hz : z < 3 ^ n) :
    ∑ y ∈ (range (3 ^ (n + 1))).filter (fun y => y % 3 ^ n = z), lawInf g (Pgeo θ) (n + 1) y
      = lawInf g (Pgeo θ) n z := by
  have hP : ∀ a, 0 ≤ Pgeo θ a := Pgeo_nonneg h0 h1.le
  have hm := mass_range_le h0 h1
  have hl : Tendsto (fun K => ∑ y ∈ (range (3 ^ (n + 1))).filter (fun y => y % 3 ^ n = z),
      syrg g K (Pgeo θ) (n + 1) y) atTop
      (𝓝 (∑ y ∈ (range (3 ^ (n + 1))).filter (fun y => y % 3 ^ n = z), lawInf g (Pgeo θ) (n + 1) y)) :=
    tendsto_finsetSum _ (fun y hy => tendsto_syrg hg _ hP hm (n + 1) y
      (mem_range.mp (mem_filter.mp hy).1))
  have hr : Tendsto (fun K => (∑ a ∈ range K, Pgeo θ a) * syrg g K (Pgeo θ) n z) atTop
      (𝓝 (1 * lawInf g (Pgeo θ) n z)) :=
    (tendsto_mass h0 h1).mul (tendsto_syrg hg _ hP hm n z hz)
  rw [one_mul] at hr
  exact tendsto_nhds_unique (hl.congr (fun K => syrg_marg hg _ K n z hz)) hr

end BetLayerInf
