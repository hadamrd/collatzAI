/-
  ETaoLimit.lean — director's orders (7) item 1: Tao's Lemma 1.12 with all Geom(1/2) letters.

  Letters a_0, a_1, … iid Geom(1/2) on {1, 2, …}: P(a) = G a = [a ≠ 0]·2^{−a}.
  Syrac = Σ_{i≥0} 3^i 2^{−(a_0+…+a_i)}; mod 3^n only the terms i < n survive (`ser_reduce`: the
  mod-3^n reduction of the length-m series, m ≥ n, is the length-n series), so
      P(Syrac ≡ x mod 3^n) = Σ_{w : Fin n → ℕ} Π_i G (w i) · [ser n w = x]        (a convergent sum).
  Theorem (`tao_law_hasSum`): that sum converges to syr (L n) (Pfold (L n)) n x, L n = 2·3^(n−1).
  Corollaries: the law has total mass 1 (`tao_law_mass`), and the headline Q n is its normalized
  L² mass (`Q_eq_tao`): Q n = 3^n Σ_x P(Syrac ≡ x mod 3^n)².
-/
import ETao
import ELink

open Finset Filter Topology

/-- Reduction from 3^m to 3^n (n ≤ m) kills the terms i ≥ n of the series. -/
theorem ser_reduce (n k : ℕ) (a : ℕ → ℕ) :
    ZMod.castHom (pow_dvd_pow 3 (Nat.le_add_right n k)) (ZMod (3 ^ n)) (ser (n + k) a) = ser n a := by
  set ψ := ZMod.castHom (pow_dvd_pow 3 (Nat.le_add_right n k)) (ZMod (3 ^ n))
  have hinv : ψ ((2 : ZMod (3 ^ (n + k)))⁻¹) = (2 : ZMod (3 ^ n))⁻¹ := by
    symm
    apply ZMod.inv_eq_of_mul_eq_one
    have h := congrArg ψ (two_mul_inv (n + k))
    rw [map_mul, map_one, map_ofNat] at h
    exact h
  have h3 : (3 : ZMod (3 ^ n)) ^ n = 0 := by
    exact_mod_cast ZMod.natCast_self (3 ^ n)
  unfold ser
  rw [sum_range_add, map_add, map_sum, map_sum]
  have htail : ∀ i ∈ range k, ψ ((3 : ZMod (3 ^ (n + k))) ^ (n + i) *
      ((2 : ZMod (3 ^ (n + k)))⁻¹) ^ (∑ j ∈ range (n + i + 1), a j)) = 0 := by
    intro i _
    rw [map_mul, map_pow, map_ofNat, pow_add, h3, zero_mul, zero_mul]
  rw [sum_eq_zero htail, add_zero]
  refine sum_congr rfl (fun i _ => ?_)
  rw [map_mul, map_pow, map_pow, map_ofNat, hinv]

/-- The word-sum weight of the event {Syrac ≡ x mod 3^n}. -/
noncomputable def taoTerm (n x : ℕ) (w : Fin n → ℕ) : ℝ :=
  (∏ i, G (w i)) * (if ser n (wext w) = (x : ZMod (3 ^ n)) then 1 else 0)

theorem taoTerm_nonneg (n x : ℕ) (w : Fin n → ℕ) : 0 ≤ taoTerm n x w := by
  unfold taoTerm
  refine mul_nonneg (prod_nonneg (fun i _ => G_nonneg _)) ?_
  split_ifs <;> norm_num

/-- Words with all letters < K, as a finset of Fin n → ℕ. -/
def box (n K : ℕ) : Finset (Fin n → ℕ) :=
  (univ : Finset (Fin n → Fin K)).image (fun w i => (w i : ℕ))

theorem box_sum (n K x : ℕ) : ∑ w ∈ box n K, taoTerm n x w = lawK G K n x := by
  unfold box lawK
  rw [sum_image]
  · rfl
  · intro u _ v _ h
    funext i
    exact Fin.ext (congrFun h i)

theorem subset_box (n : ℕ) (s : Finset (Fin n → ℕ)) :
    ∃ K, s ⊆ box n K := by
  refine ⟨s.sup (fun w => univ.sup w) + 1, fun w hw => ?_⟩
  unfold box
  rw [mem_image]
  have hle : ∀ i, w i < s.sup (fun w => univ.sup w) + 1 := by
    intro i
    have h1 : w i ≤ univ.sup w := le_sup (mem_univ i)
    have h2 : univ.sup w ≤ s.sup (fun w => univ.sup w) := le_sup (f := fun w => univ.sup w) hw
    omega
  exact ⟨fun i => ⟨w i, hle i⟩, mem_univ _, rfl⟩

/-- **Tao's Lemma 1.12 (Geom(1/2) letters).** P(Syrac ≡ x mod 3^n) = syr (L n) (Pfold (L n)) n x. -/
theorem tao_law_hasSum (n x : ℕ) (hn : 1 ≤ n) (hx : x < 3 ^ n) :
    HasSum (taoTerm n x) (syr (Lh n) (Pfold (Lh n)) n x) := by
  set l := syr (Lh n) (Pfold (Lh n)) n x
  have hlim := syr_link_headline n x hn
  have hboxK : ∀ K, ∑ w ∈ box n K, taoTerm n x w = syr K G n x := fun K => by
    rw [box_sum, syr_eq_lawK G K n x hx]
  have hup : ∀ K, syr K G n x ≤ l := fun K => (syr_G_mono n x).ge_of_tendsto hlim K
  refine hasSum_of_isLUB_of_nonneg l (taoTerm_nonneg n x) ⟨?_, ?_⟩
  · rintro _ ⟨s, rfl⟩
    obtain ⟨K, hK⟩ := subset_box n s
    calc ∑ w ∈ s, taoTerm n x w ≤ ∑ w ∈ box n K, taoTerm n x w :=
          sum_le_sum_of_subset_of_nonneg hK (fun w _ _ => taoTerm_nonneg n x w)
      _ = syr K G n x := hboxK K
      _ ≤ l := hup K
  · intro b hb
    have hKb : ∀ K, syr K G n x ≤ b := fun K => by
      rw [← hboxK K]
      exact hb ⟨box n K, rfl⟩
    exact le_of_tendsto' hlim hKb

/-- The law of Syrac mod 3^n is a probability vector. -/
theorem tao_law_mass (n : ℕ) (hn : 1 ≤ n) :
    ∑ x ∈ range (3 ^ n), ∑' w, taoTerm n x w = 1 := by
  rw [sum_congr rfl (fun x hx => (tao_law_hasSum n x hn (mem_range.mp hx)).tsum_eq), syr_mass,
    Pfold_sum _ (Lh_pos n), one_pow]

/-- **Headline, probabilistic form.** Q n = 3^n Σ_x P(Syrac ≡ x mod 3^n)². -/
theorem Q_eq_tao (n : ℕ) (hn : 1 ≤ n) :
    Q n = 3 ^ n * ∑ x ∈ range (3 ^ n), (∑' w, taoTerm n x w) ^ 2 := by
  unfold Q
  congr 1
  exact sum_congr rfl (fun x hx => by rw [(tao_law_hasSum n x hn (mem_range.mp hx)).tsum_eq])

/-- Pratiher's c_n → ∞, stated for the law of Tao's Syrac. -/
theorem tao_L2_mass_tendsto :
    Tendsto (fun n => 3 ^ n * ∑ x ∈ range (3 ^ n), (∑' w, taoTerm n x w) ^ 2) atTop atTop := by
  refine (tendsto_congr' ?_).mp Q_tendsto_atTop
  filter_upwards [eventually_ge_atTop 1] with n hn
  exact Q_eq_tao n hn

#print axioms ser_reduce
#print axioms tao_law_hasSum
#print axioms tao_law_mass
#print axioms Q_eq_tao
#print axioms tao_L2_mass_tendsto
