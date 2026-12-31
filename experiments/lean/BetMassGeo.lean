import BetAE

/-!
# The infinite-letter law is a probability law mod 3^n for every geometric parameter

`BetKinf.lawInf_mass` was stated at θ = 3/5 only. Here, for every 0 ≤ θ < 1 and 3 ∤ g:
* `lawInf_mass_geo` : Σ_{x < 3^n} lawInf g (Pgeo θ) n x = 1.
Same proof (finite-letter masses (Σ_{a<K} P a)^n → 1), with `BetAE.mass_range_le` in place of `BetKinf.mass_range`.
Use: non-vacuity of the θ = 251/500 statements (BetArInf, BetHaarZ3).
-/

open Finset Filter Topology

namespace BetMassGeo

open BetDefs BetKinf BetA10

theorem lawInf_mass_geo {g : ℕ} (hg : Nat.Coprime 3 g) {θ : ℝ} (h0 : 0 ≤ θ) (h1 : θ < 1) (n : ℕ) :
    ∑ x ∈ range (3 ^ n), lawInf g (Pgeo θ) n x = 1 := by
  have hP := Pgeo_nonneg h0 h1.le
  have hm := BetAE.mass_range_le h0 h1
  have hlim : Tendsto (fun K => ∑ x ∈ range (3 ^ n), syrg g K (Pgeo θ) n x) atTop
      (𝓝 (∑ x ∈ range (3 ^ n), lawInf g (Pgeo θ) n x)) :=
    tendsto_finsetSum _ (fun x hx => tendsto_syrg hg _ hP hm n x (Finset.mem_range.mp hx))
  have hlim2 : Tendsto (fun K => ∑ x ∈ range (3 ^ n), syrg g K (Pgeo θ) n x) atTop (𝓝 1) := by
    simp only [syrg_mass g _ (Pgeo θ) hg n]
    have := (tendsto_mass h0 h1).pow n
    simpa using this
  exact tendsto_nhds_unique hlim hlim2

/-- Instance used by the θ = 251/500 results. -/
theorem lawInf_mass_502 {g : ℕ} (hg : Nat.Coprime 3 g) (n : ℕ) :
    ∑ x ∈ range (3 ^ n), lawInf g (Pgeo (251 / 500)) n x = 1 :=
  lawInf_mass_geo hg (by norm_num) (by norm_num) n

end BetMassGeo
