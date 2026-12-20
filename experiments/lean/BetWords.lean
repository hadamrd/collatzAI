import ETao
import BetDefs

/-!
# Bet 2′ / Theorem A in Lean, step A0′: the word-sum form of `syrg` (port of ETao.syr_eq_lawK to multiplier g)

For a multiplier g coprime to 3, with h = g⁻¹ in ZMod (3^n):
  serg g n a = Σ_{i<n} 3^i · h^(a_0+…+a_i)               (the series Y_g mod 3^n, computed literally),
  lawKg g P K n x = Σ_{w : Fin n → Fin K} (Π P(w i)) · [serg g n w = x].
Theorem `syrg_eq_lawKg`: syrg g K P n x = lawKg g P K n x for x < 3^n. So the recursion `syrg` (BetDefs) computes
exactly the law of the series Y_g = Σ 3^i g^{−(a₁+…+a_{i+1})} over independent letters with weights P.
-/

open Finset BetDefs

namespace BetWords

def serg (g n : ℕ) (a : ℕ → ℕ) : ZMod (3 ^ n) :=
  ∑ i ∈ range n, (3 : ZMod (3 ^ n)) ^ i * (((g : ℕ) : ZMod (3 ^ n))⁻¹) ^ (∑ j ∈ range (i + 1), a j)

noncomputable def lawKg (g : ℕ) (P : ℕ → ℝ) (K n x : ℕ) : ℝ :=
  ∑ w : Fin n → Fin K, (∏ i, P (w i)) *
    (if serg g n (wext (fun i => (w i : ℕ))) = (x : ZMod (3 ^ n)) then 1 else 0)

theorem g_mul_inv {g : ℕ} (hg : Nat.Coprime 3 g) (m : ℕ) :
    ((g : ℕ) : ZMod (3 ^ m)) * ((g : ℕ) : ZMod (3 ^ m))⁻¹ = 1 :=
  ZMod.coe_mul_inv_eq_one g (Nat.Coprime.pow_right m hg.symm)

theorem serg_cons (g n a : ℕ) (w : Fin n → ℕ) :
    serg g (n + 1) (wext (Fin.cons a w : Fin (n + 1) → ℕ)) =
      (((g : ℕ) : ZMod (3 ^ (n + 1)))⁻¹) ^ a * (1 + 3 * ∑ i ∈ range n, (3 : ZMod (3 ^ (n + 1))) ^ i *
        (((g : ℕ) : ZMod (3 ^ (n + 1)))⁻¹) ^ (∑ j ∈ range (i + 1), wext w j)) := by
  unfold serg
  rw [sum_range_succ']
  have hS : ∀ i, ∑ j ∈ range (i + 1 + 1), wext (Fin.cons a w : Fin (n + 1) → ℕ) j =
      (∑ j ∈ range (i + 1), wext w j) + a := by
    intro i
    rw [sum_range_succ']
    simp only [ext_cons_succ, ext_cons_zero]
  simp only [hS, zero_add, sum_range_one, ext_cons_zero, pow_zero, one_mul]
  rw [add_comm (∑ i ∈ range n, _), mul_add, mul_one]
  congr 1
  rw [Finset.mul_sum (range n), Finset.mul_sum (range n)]
  refine sum_congr rfl (fun i _ => ?_)
  rw [pow_add, pow_succ]
  ring

theorem red_inv_g {g : ℕ} (hg : Nat.Coprime 3 g) (n : ℕ) :
    red n (((g : ℕ) : ZMod (3 ^ (n + 1)))⁻¹) = ((g : ℕ) : ZMod (3 ^ n))⁻¹ := by
  symm
  apply ZMod.inv_eq_of_mul_eq_one
  have h := congrArg (red n) (g_mul_inv hg (n + 1))
  rw [map_mul, map_one, map_natCast] at h
  exact h

theorem red_serg {g : ℕ} (hg : Nat.Coprime 3 g) (n : ℕ) (w : Fin n → ℕ) :
    red n (∑ i ∈ range n, (3 : ZMod (3 ^ (n + 1))) ^ i *
        (((g : ℕ) : ZMod (3 ^ (n + 1)))⁻¹) ^ (∑ j ∈ range (i + 1), wext w j)) = serg g n (wext w) := by
  simp only [map_sum, map_mul, map_pow, map_ofNat, red_inv_g hg]
  rfl

theorem serg_cons_eq_iff {g : ℕ} (hg : Nat.Coprime 3 g) (n a x : ℕ) (w : Fin n → ℕ) :
    serg g (n + 1) (wext (Fin.cons a w : Fin (n + 1) → ℕ)) = (x : ZMod (3 ^ (n + 1))) ↔
      (g ^ a * x % 3 ^ (n + 1) % 3 = 1 ∧
        serg g n (wext w) = ((g ^ a * x % 3 ^ (n + 1) / 3 : ℕ) : ZMod (3 ^ n))) := by
  have : NeZero (3 ^ (n + 1)) := ⟨by positivity⟩
  have : NeZero (3 ^ n) := ⟨by positivity⟩
  set v := serg g n (wext w) with hv
  set t := g ^ a * x % 3 ^ (n + 1) with ht
  have hvlt : v.val < 3 ^ n := ZMod.val_lt v
  have htlt : t < 3 ^ (n + 1) := Nat.mod_lt _ (by positivity)
  have h3 : 3 ^ (n + 1) = 3 * 3 ^ n := pow_succ' 3 n
  rw [serg_cons, three_mul_red, red_serg hg, ← hv]
  have hunit : ((g : ℕ) : ZMod (3 ^ (n + 1))) ^ a * (((g : ℕ) : ZMod (3 ^ (n + 1)))⁻¹) ^ a = 1 := by
    rw [← mul_pow, g_mul_inv hg, one_pow]
  have key : (((g : ℕ) : ZMod (3 ^ (n + 1)))⁻¹) ^ a * (1 + 3 * ((v.val : ℕ) : ZMod (3 ^ (n + 1)))) =
      (x : ZMod (3 ^ (n + 1))) ↔ 1 + 3 * v.val = t := by
    constructor
    · intro h
      have h' : (((1 + 3 * v.val : ℕ)) : ZMod (3 ^ (n + 1))) = ((g ^ a * x : ℕ) : ZMod (3 ^ (n + 1))) := by
        push_cast
        rw [← h, ← mul_assoc, hunit, one_mul]
      rw [ZMod.natCast_eq_natCast_iff', ← ht] at h'
      rwa [Nat.mod_eq_of_lt (by omega)] at h'
    · intro h
      have h' : (((1 + 3 * v.val : ℕ)) : ZMod (3 ^ (n + 1))) = ((g ^ a * x : ℕ) : ZMod (3 ^ (n + 1))) := by
        rw [ZMod.natCast_eq_natCast_iff', ← ht, Nat.mod_eq_of_lt (by omega), h]
      push_cast at h'
      rw [h', ← mul_assoc, mul_comm ((((g : ℕ) : ZMod (3 ^ (n + 1)))⁻¹) ^ a), hunit, one_mul]
  rw [key]
  have hval : v = ((t / 3 : ℕ) : ZMod (3 ^ n)) ↔ v.val = t / 3 := by
    constructor
    · intro h; rw [h, ZMod.val_natCast, Nat.mod_eq_of_lt (by omega)]
    · intro h; rw [← h, ZMod.natCast_zmod_val]
  rw [hval]
  omega

/-- **Word-sum form (A0′).** The recursion `syrg` computes the law of Y_g mod 3^n over independent letters. -/
theorem syrg_eq_lawKg {g : ℕ} (hg : Nat.Coprime 3 g) (P : ℕ → ℝ) (K : ℕ) :
    ∀ n x, x < 3 ^ n → syrg g K P n x = lawKg g P K n x
  | 0, x => by
    intro hx
    have hx0 : x = 0 := by simpa using hx
    subst hx0
    simp [syrg, lawKg, serg]
  | n + 1, x => by
    intro _
    have hsplit : lawKg g P K (n + 1) x = ∑ a : Fin K, ∑ w : Fin n → Fin K,
        (P a * ∏ i, P (w i)) * (if serg g (n + 1) (wext (Fin.cons (a : ℕ) (fun i => (w i : ℕ)) :
          Fin (n + 1) → ℕ)) = (x : ZMod (3 ^ (n + 1))) then 1 else 0) := by
      unfold lawKg
      rw [← Fintype.sum_prod_type']
      refine (Fintype.sum_equiv (Fin.consEquiv fun _ => Fin K) _ _ (fun p => ?_)).symm
      simp only [Fin.consEquiv_apply]
      rw [Fin.prod_univ_succ, cons_coe]
      simp only [Fin.cons_zero, Fin.cons_succ]
    rw [hsplit]
    simp only [serg_cons_eq_iff hg]
    have hinner : ∀ a : Fin K, ∑ w : Fin n → Fin K, (P a * ∏ i, P (w i)) *
        (if (g ^ (a : ℕ) * x % 3 ^ (n + 1) % 3 = 1 ∧ serg g n (wext (fun i => (w i : ℕ))) =
          ((g ^ (a : ℕ) * x % 3 ^ (n + 1) / 3 : ℕ) : ZMod (3 ^ n))) then 1 else 0) =
        if g ^ (a : ℕ) * x % 3 ^ (n + 1) % 3 = 1 then
          P a * syrg g K P n (g ^ (a : ℕ) * x % 3 ^ (n + 1) / 3) else 0 := by
      intro a
      have hlt : g ^ (a : ℕ) * x % 3 ^ (n + 1) / 3 < 3 ^ n := by
        have := Nat.mod_lt (g ^ (a : ℕ) * x) (show 0 < 3 ^ (n + 1) by positivity)
        rw [pow_succ'] at this
        omega
      split_ifs with hA
      · rw [syrg_eq_lawKg hg P K n _ hlt]
        unfold lawKg
        rw [mul_sum]
        refine sum_congr rfl (fun w _ => ?_)
        simp only [hA, true_and]
        ring
      · refine sum_eq_zero (fun w _ => ?_)
        rw [if_neg (fun h => hA h.1), mul_zero]
    rw [sum_congr rfl (fun a _ => hinner a)]
    simp only [syrg]
    rw [sum_filter]
    exact (Fin.sum_univ_eq_sum_range (fun a => if g ^ a * x % 3 ^ (n + 1) % 3 = 1 then
      P a * syrg g K P n (g ^ a * x % 3 ^ (n + 1) / 3) else 0) K).symm

end BetWords
