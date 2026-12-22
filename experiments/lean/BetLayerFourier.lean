import BetPoisson
import BetLayerProduct

/-!
# The layer form of the Poisson identity (l2_geometry §1, §6)

Infinite geometric letters P = Pgeo θ (0 ≤ θ < 1), g ≡ 2 (mod 3). In discrete-log coordinates κ_m = `kap g P m` on
ZMod 3^m, the level-(n+1) spectrum splits along 3-divisibility of the frequency:

* `layer_parseval` : Σ_{k ∈ ZMod 3^{n+1}, 3 ∤ k} |𝓕κ_{n+1}(k)|² = Q_{n+1} − Q_n   (the new layer, δ_{n+1});
* `low_parseval`   : Σ_{k ∈ ZMod 3^{n+1}, 3 ∣ k} |𝓕κ_{n+1}(k)|² = Q_n.

Mechanism. Write κ_{n+1} = hk + lk with lk(x) = κ_n(x mod 3^n)/3 (the lift) and hk the real-space new layer
`BetLayerProduct.hv` read through the discrete log.
* `ft_lk_zero` : lk is invariant under the log-shift by 3^n, so 𝓕lk vanishes off 3 ∣ k;
* `ft_hk_zero` : for 3 ∣ k the character x ↦ e(−xk/3^{n+1}) factors through x mod 3^n, and the discrete log is
  compatible with reduction (`iota_red`), so `BetLayerProduct.hv_orth` kills 𝓕hk(k);
* then Parseval and `BetLayerProduct.delta_layer`.
Compatibility lemmas: `iota_red` (red ∘ ι_{n+1} = ι_n ∘ (· mod 3^n)), `unlog_red`.
The split is coordinate-generic: it holds in any coordinates compatible with reduction mod 3^n (raw y included),
given marginal consistency (`lawInf_marg`); the discrete log enters only through `iota_red`. Its arithmetic content
(the Poisson weights W_θ(e(kℓ/N))) is used in `BetLayerPoisson.layer_poisson`, not here.
Scope: an identity at a fixed level; nothing about boundedness of Q_n.
-/

open Finset ZMod

namespace BetLayerFourier

open BetDefs BetTwist BetDlog BetKinf BetA10 BetPoisson BetLayerProduct BetLayerInf

theorem hdvd (n : ℕ) : 3 ^ n ∣ 3 ^ (n + 1) := pow_dvd_pow 3 (Nat.le_succ n)

/-- Reduction ZMod 3^{n+1} → ZMod 3^n. -/
noncomputable def red (n : ℕ) : ZMod (3 ^ (n + 1)) →+* ZMod (3 ^ n) := ZMod.castHom (hdvd n) (ZMod (3 ^ n))

theorem red_apply (n : ℕ) (x : ZMod (3 ^ (n + 1))) : red n x = (x.val : ZMod (3 ^ n)) := by
  unfold red; rw [ZMod.castHom_apply, ZMod.cast_eq_val]

theorem red_natCast (n a : ℕ) : red n (a : ZMod (3 ^ (n + 1))) = (a : ZMod (3 ^ n)) := map_natCast _ a

theorem red_three_pow (n : ℕ) : red n ((3 : ZMod (3 ^ (n + 1))) ^ n) = 0 := by
  rw [map_pow, show (3 : ZMod (3 ^ (n + 1))) = ((3 : ℕ) : ZMod (3 ^ (n + 1))) by norm_num, red_natCast,
    ← Nat.cast_pow, ZMod.natCast_self]

theorem dvd_of_red_zero (n : ℕ) (z : ZMod (3 ^ (n + 1))) (h : red n z = 0) : 3 ^ n ∣ z.val := by
  rw [red_apply, ZMod.natCast_eq_zero_iff] at h; exact h

/-- The discrete log is compatible with reduction: ι_{n+1}(y) mod 3^n = ι_n(y mod 3^n). -/
theorem iota_red (n y : ℕ) : red n (iota (n + 1) y) = iota n (y % 3 ^ n) := by
  unfold iota
  rw [red_natCast]
  rw [← pow_eq_iff n, dl_spec n (y % 3 ^ n)]
  have h := dl_spec (n + 1) y
  have h2 := congrArg (ZMod.castHom (pow_dvd_pow 3 (Nat.le_succ (n + 1))) (ZMod (3 ^ (n + 1)))) h
  simp only [map_pow, map_add, map_one, map_mul, map_natCast, map_ofNat] at h2
  rw [h2]
  have e : ((3 * y : ℕ) : ZMod (3 ^ (n + 1))) = ((3 * (y % 3 ^ n) : ℕ) : ZMod (3 ^ (n + 1))) := by
    rw [ZMod.natCast_eq_natCast_iff', pow_succ', Nat.mul_mod_mul_left,
      Nat.mod_eq_of_lt (Nat.mul_lt_mul_of_pos_left (Nat.mod_lt _ (by positivity)) (by norm_num) :
        3 * (y % 3 ^ n) < 3 * 3 ^ n)]
  push_cast at e
  rw [e]

theorem unlog_red (n : ℕ) (x : ZMod (3 ^ (n + 1))) : unlog (n + 1) x % 3 ^ n = unlog n (red n x) := by
  have hx := iota_unlog (n + 1) x
  conv_rhs => rw [← hx, iota_red]
  rw [unlog_iota n _ (Nat.mod_lt _ (by positivity))]

/-- Complex sums over [0, 3^n) read in discrete-log coordinates. -/
theorem sum_unlog_c (n : ℕ) (F : ℕ → ℂ) : ∑ x : ZMod (3 ^ n), F (unlog n x) = ∑ y ∈ range (3 ^ n), F y := by
  refine sum_nbij' (unlog n) (iota n) ?_ ?_ ?_ ?_ ?_
  · intro x _; exact mem_range.mpr (unlog_lt n x)
  · intro y _; exact mem_univ _
  · intro x _; exact iota_unlog n x
  · intro y hy; exact unlog_iota n y (mem_range.mp hy)
  · intro x _; rfl

/-- The lift of κ_n to level n+1, divided by 3. -/
noncomputable def lk (g : ℕ) (θ : ℝ) (n : ℕ) (x : ZMod (3 ^ (n + 1))) : ℝ := kap g (Pgeo θ) n (red n x) / 3

/-- The new layer in discrete-log coordinates. -/
noncomputable def hk (g : ℕ) (θ : ℝ) (n : ℕ) (x : ZMod (3 ^ (n + 1))) : ℝ := hv g θ n (unlog (n + 1) x)

theorem kap_split (g : ℕ) (θ : ℝ) (n : ℕ) (x : ZMod (3 ^ (n + 1))) :
    kap g (Pgeo θ) (n + 1) x = hk g θ n x + lk g θ n x := by
  unfold hk lk hv kap
  rw [unlog_red]
  ring

theorem ft_add {N : ℕ} [NeZero N] (f h : ZMod N → ℝ) (k : ZMod N) :
    ft (fun x => f x + h x) k = ft f k + ft h k := by
  rw [ft_eq, ft_eq, ft_eq, ← sum_add_distrib]
  refine sum_congr rfl (fun j _ => ?_)
  push_cast; ring

theorem mul_three_pow_ne (n : ℕ) (k : ZMod (3 ^ (n + 1))) (hk : ¬ 3 ∣ k.val) :
    k * (3 : ZMod (3 ^ (n + 1))) ^ n ≠ 0 := by
  intro h
  rw [← ZMod.natCast_zmod_val k, show (3 : ZMod (3 ^ (n + 1))) = ((3 : ℕ) : ZMod (3 ^ (n + 1))) by norm_num,
    ← Nat.cast_pow, ← Nat.cast_mul, ZMod.natCast_eq_zero_iff] at h
  have h' : 3 * 3 ^ n ∣ k.val * 3 ^ n := by rw [← pow_succ']; exact h
  exact hk (Nat.dvd_of_mul_dvd_mul_right (by positivity) h')

/-- The lift has no spectrum off 3 ∣ k. -/
theorem ft_lk_zero (g : ℕ) (θ : ℝ) (n : ℕ) (k : ZMod (3 ^ (n + 1))) (hk : ¬ 3 ∣ k.val) :
    ft (lk g θ n) k = 0 := by
  set s : ZMod (3 ^ (n + 1)) := (3 : ZMod (3 ^ (n + 1))) ^ n
  have hinv : (fun j => lk g θ n (j + s)) = lk g θ n := by
    funext j; unfold lk; rw [map_add, red_three_pow, add_zero]
  have hs := ft_shift (lk g θ n) s k
  rw [hinv] at hs
  have hne : (stdAddChar (k * s) : ℂ) ≠ 1 := by
    intro h1
    rw [← AddChar.map_zero_eq_one (stdAddChar (N := 3 ^ (n + 1)))] at h1
    exact mul_three_pow_ne n k hk (injective_stdAddChar h1)
  have : (1 - (stdAddChar (k * s) : ℂ)) * ft (lk g θ n) k = 0 := by linear_combination hs
  rcases mul_eq_zero.mp this with h | h
  · exact absurd (sub_eq_zero.mp h).symm hne
  · exact h

/-- For 3 ∣ k, the character x ↦ e(−xk) only sees x mod 3^n. -/
theorem char_factor (n : ℕ) (k : ZMod (3 ^ (n + 1))) (hk : 3 ∣ k.val) (a : ZMod (3 ^ (n + 1))) :
    a * k = (((red n a).val : ℕ) : ZMod (3 ^ (n + 1))) * k := by
  rw [← sub_eq_zero, ← sub_mul]
  set z := a - (((red n a).val : ℕ) : ZMod (3 ^ (n + 1)))
  have hz : red n z = 0 := by
    simp only [z, map_sub, red_natCast, ZMod.natCast_zmod_val, sub_self]
  obtain ⟨c, hc⟩ := dvd_of_red_zero n z hz
  obtain ⟨d, hd⟩ := hk
  rw [← ZMod.natCast_zmod_val z, ← ZMod.natCast_zmod_val k, hc, hd, ← Nat.cast_mul, ZMod.natCast_eq_zero_iff]
  exact ⟨c * d, by ring⟩

/-- The new layer has no spectrum on 3 ∣ k. -/
theorem ft_hk_zero {g : ℕ} (hg : g % 3 = 2) {θ : ℝ} (h0 : 0 ≤ θ) (h1 : θ < 1) (n : ℕ) (k : ZMod (3 ^ (n + 1)))
    (hk3 : 3 ∣ k.val) : ft (hk g θ n) k = 0 := by
  set C : ℕ → ℂ := fun z => (stdAddChar (-((((iota n z).val : ℕ) : ZMod (3 ^ (n + 1))) * k)) : ℂ)
  have e1 : ft (hk g θ n) k = ∑ y ∈ range (3 ^ (n + 1)), C (y % 3 ^ n) * (hv g θ n y : ℂ) := by
    rw [ft_eq]
    have := sum_unlog_c (n + 1) (fun y => (stdAddChar (-(iota (n + 1) y * k)) : ℂ) * (hv g θ n y : ℂ))
    simp only [iota_unlog] at this
    unfold hk
    rw [this]
    refine sum_congr rfl (fun y _ => ?_)
    simp only [C]
    rw [char_factor n k hk3 (iota (n + 1) y), iota_red]
  rw [e1]
  have e2 : ∀ y, C (y % 3 ^ n) * (hv g θ n y : ℂ)
      = ((hv g θ n y * (C (y % 3 ^ n)).re : ℝ) : ℂ) + ((hv g θ n y * (C (y % 3 ^ n)).im : ℝ) : ℂ) * Complex.I := by
    intro y
    conv_lhs => rw [← Complex.re_add_im (C (y % 3 ^ n))]
    push_cast; ring
  rw [sum_congr rfl (fun y _ => e2 y), sum_add_distrib, ← sum_mul, ← Complex.ofReal_sum, ← Complex.ofReal_sum,
    hv_orth hg h0 h1 n (fun z => (C z).re), hv_orth hg h0 h1 n (fun z => (C z).im)]
  simp

/-- **Layer Parseval.** The frequencies 3 ∤ k carry exactly δ_{n+1} = Q_{n+1} − Q_n. -/
theorem layer_parseval {g : ℕ} (hg : g % 3 = 2) {θ : ℝ} (h0 : 0 ≤ θ) (h1 : θ < 1) (n : ℕ) :
    ∑ k ∈ univ.filter (fun k : ZMod (3 ^ (n + 1)) => ¬ 3 ∣ k.val), ‖ft (kap g (Pgeo θ) (n + 1)) k‖ ^ 2
      = QgInf g (Pgeo θ) (n + 1) - QgInf g (Pgeo θ) n := by
  have hsplit : ∀ k, ft (kap g (Pgeo θ) (n + 1)) k = ft (hk g θ n) k + ft (lk g θ n) k := by
    intro k
    rw [← ft_add]
    congr 1
    funext x
    exact kap_split g θ n x
  have e1 : ∑ k ∈ univ.filter (fun k : ZMod (3 ^ (n + 1)) => ¬ 3 ∣ k.val), ‖ft (kap g (Pgeo θ) (n + 1)) k‖ ^ 2
      = ∑ k ∈ univ.filter (fun k : ZMod (3 ^ (n + 1)) => ¬ 3 ∣ k.val), ‖ft (hk g θ n) k‖ ^ 2 := by
    refine sum_congr rfl (fun k hk => ?_)
    rw [hsplit, ft_lk_zero g θ n k (mem_filter.mp hk).2, add_zero]
  have e2 : ∑ k ∈ univ.filter (fun k : ZMod (3 ^ (n + 1)) => 3 ∣ k.val), ‖ft (hk g θ n) k‖ ^ 2 = 0 := by
    refine sum_eq_zero (fun k hk => ?_)
    rw [ft_hk_zero hg h0 h1 n k (mem_filter.mp hk).2]; simp
  have e3 := sum_filter_add_sum_filter_not univ (fun k : ZMod (3 ^ (n + 1)) => 3 ∣ k.val)
    (fun k => ‖ft (hk g θ n) k‖ ^ 2)
  rw [e2, zero_add] at e3
  rw [e1, e3, ← parseval, delta_layer hg h0 h1 n]
  unfold hk
  rw [sum_unlog (n + 1) (fun y => hv g θ n y ^ 2)]
  push_cast; ring

/-- The frequencies 3 ∣ k carry exactly Q_n. -/
theorem low_parseval {g : ℕ} (hg : g % 3 = 2) {θ : ℝ} (h0 : 0 ≤ θ) (h1 : θ < 1) (n : ℕ) :
    ∑ k ∈ univ.filter (fun k : ZMod (3 ^ (n + 1)) => 3 ∣ k.val), ‖ft (kap g (Pgeo θ) (n + 1)) k‖ ^ 2
      = QgInf g (Pgeo θ) n := by
  have h := sum_filter_add_sum_filter_not univ (fun k : ZMod (3 ^ (n + 1)) => 3 ∣ k.val)
    (fun k => ‖ft (kap g (Pgeo θ) (n + 1)) k‖ ^ 2)
  rw [layer_parseval hg h0 h1 n, parseval_kap] at h
  linarith

end BetLayerFourier
