import BetDefs

/-!
# Branch parity orthogonality (l2_geometry §7.1, the "angles" fact)

For a multiplier g ≡ 2 (mod 3), the letter-a and letter-b branch pieces of the level-(n+1) law have disjoint
supports whenever a and b have different parity: validity of x for letter a needs g^a·x ≡ 1 (mod 3), and
g^a ≡ (−1)^a (mod 3). Hence the off-diagonal part of Q_{n+1} splits exactly into an even-letter part and an
odd-letter part, with no cross term. This is the first step of the Poisson identity (l2_geometry §1): only even
letter differences 2c carry angles.

* `gbrg_parity_orth` : a % 2 ≠ b % 2 → gbrg a x · gbrg b x = 0.
* `offd_parity_split` : offd over all letters = offd over even letters + offd over odd letters.
* `Xg_parity_split`  : the same identity for X_n(g).
-/

open Finset

namespace BetParity

open BetDefs

theorem two_pow_mod_three (a : ℕ) : 2 ^ a % 3 = if a % 2 = 0 then 1 else 2 := by
  induction a with
  | zero => simp
  | succ k ih =>
    rw [pow_succ, Nat.mul_mod, ih]
    by_cases h : k % 2 = 0
    · have h' : ¬ (k + 1) % 2 = 0 := by omega
      simp [h, h']
    · have h' : (k + 1) % 2 = 0 := by omega
      simp [h, h']

/-- g^a·x mod 3 is determined by the parity of a when g ≡ 2 (mod 3). -/
theorem valid_mod_three (g a x : ℕ) (hg : g % 3 = 2) :
    g ^ a * x % 3 = (if a % 2 = 0 then 1 else 2) * (x % 3) % 3 := by
  rw [Nat.mul_mod, Nat.pow_mod, hg, two_pow_mod_three]

theorem gbrg_parity_orth (g L : ℕ) (P : ℕ → ℝ) (hg : g % 3 = 2) (n a b x : ℕ) (hab : a % 2 ≠ b % 2) :
    gbrg g L P n a x * gbrg g L P n b x = 0 := by
  unfold gbrg
  have hd : (3 : ℕ) ∣ 3 ^ (n + 1) := dvd_pow_self 3 (Nat.succ_ne_zero n)
  split_ifs with ha hb
  · exfalso
    rw [Nat.mod_mod_of_dvd _ hd, valid_mod_three g a x hg] at ha
    rw [Nat.mod_mod_of_dvd _ hd, valid_mod_three g b x hg] at hb
    have hx : x % 3 < 3 := Nat.mod_lt _ (by norm_num)
    by_cases h1 : a % 2 = 0
    · have h2 : ¬ b % 2 = 0 := by omega
      simp only [h1, h2, ite_true, ite_false] at ha hb
      omega
    · have h2 : b % 2 = 0 := by omega
      simp only [h1, h2, ite_true, ite_false] at ha hb
      omega
  · ring
  · ring
  · ring

/-- Off-diagonal energy splits by letter parity (no cross term between parities). -/
theorem offd_parity_split (g L : ℕ) (P : ℕ → ℝ) (hg : g % 3 = 2) (n x : ℕ) :
    offd (range L) (fun a => gbrg g L P n a x)
      = offd ((range L).filter (fun a => a % 2 = 0)) (fun a => gbrg g L P n a x)
        + offd ((range L).filter (fun a => ¬ a % 2 = 0)) (fun a => gbrg g L P n a x) := by
  set v : ℕ → ℝ := fun a => gbrg g L P n a x with hv
  have hcross : (∑ a ∈ (range L).filter (fun a => a % 2 = 0), v a) *
      (∑ b ∈ (range L).filter (fun a => ¬ a % 2 = 0), v b) = 0 := by
    rw [sum_mul_sum]
    refine sum_eq_zero (fun a ha => sum_eq_zero (fun b hb => ?_))
    simp only [mem_filter] at ha hb
    exact gbrg_parity_orth g L P hg n a b x (by omega)
  unfold offd
  rw [← sum_filter_add_sum_filter_not (range L) (fun a => a % 2 = 0) v,
      ← sum_filter_add_sum_filter_not (range L) (fun a => a % 2 = 0) (fun a => v a ^ 2)]
  have hsq : ∀ A B : ℝ, (A + B) ^ 2 = A ^ 2 + B ^ 2 + 2 * (A * B) := fun A B => by ring
  rw [hsq, hcross]
  ring

/-- **Parity split of X_n(g)** for g ≡ 2 (mod 3): only same-parity letter pairs contribute. -/
theorem Xg_parity_split (g L : ℕ) (P : ℕ → ℝ) (hg : g % 3 = 2) (n : ℕ) :
    Xg g L P n = 3 ^ (n + 1) * ∑ x ∈ range (3 ^ (n + 1)),
      (offd ((range L).filter (fun a => a % 2 = 0)) (fun a => gbrg g L P n a x)
        + offd ((range L).filter (fun a => ¬ a % 2 = 0)) (fun a => gbrg g L P n a x)) := by
  unfold Xg
  congr 1
  exact sum_congr rfl (fun x _ => offd_parity_split g L P hg n x)

end BetParity
