import BetCS
import BetT2
import BetT1Count

/-!
# Bet 2′ / Theorem A in Lean, step A8 (part 2): fibres and root counts on the minus half

* `SH f M = Σ_{0 ≤ x < 3^M, x ≡ 2 (3)} f x`, the sum over the minus half mod `3^M`.
* `col_mod`, `QH_mod` : level-`n` collisions (and `QH n`) depend only on `h mod 3^n`.
* `SH_fibre` : if `f` depends only on `h mod 3^m` (`m ≥ 1`), then `SH f (m + j) = 3^j · SH f m`.
* `T3b a u b v` : the charged (T3) condition on a pair of 2-blocks.
* `count_nonT3` : for a pair of 2-blocks with distinct first letters that is not T3, every pair of
  tails collides at level `n+2` for at most 3 residues of the minus half mod `3^(n+2)`
  (Z: none, T1: ≤ 1, Z2: none, T2: ≤ 3).
-/

open Finset BetT1

namespace BetAvg2

open BetAvg BetCS

/-- Sum of `f` over the minus half mod `3^M`. -/
noncomputable def SH (f : ℤ → ℝ) (M : ℕ) : ℝ :=
  ∑ x ∈ range (3 ^ M), if (x : ℤ) % 3 = 2 then f x else 0

theorem cast_emod_pow (n : ℕ) (h : ℤ) : ((h % (3 : ℤ) ^ n : ℤ) : ZMod (3 ^ n)) = (h : ZMod (3 ^ n)) := by
  have := ZMod.intCast_mod h (3 ^ n); push_cast at this; exact this

theorem col_mod {n K : ℕ} (w w' : Fin n → Fin K) (h : ℤ) : col w w' h = col w w' (h % 3 ^ n) := by
  unfold col
  have hiff : (3 : ℤ) ^ n ∣ Dh (Ew w) (Ew w') n h ↔ (3 : ℤ) ^ n ∣ Dh (Ew w) (Ew w') n (h % 3 ^ n) := by
    rw [dvd_iff_cast, dvd_iff_cast]
    unfold Dh Yh
    push_cast
    rw [cast_emod_pow]
  by_cases hc : (3 : ℤ) ^ n ∣ Dh (Ew w) (Ew w') n h
  · rw [if_pos hc, if_pos (hiff.mp hc)]
  · rw [if_neg hc, if_neg (mt hiff.mpr hc)]

theorem QH_mod (P : ℕ → ℝ) (K n : ℕ) (h : ℤ) : QH P K n h = QH P K n (h % 3 ^ n) := by
  unfold QH
  congr 1
  refine Finset.sum_congr rfl (fun w _ => Finset.sum_congr rfl (fun w' _ => ?_))
  rw [col_mod w w' h]

/-- A function of `h mod 3^m` is also a function of `h mod 3^M` for `M ≥ m`. -/
theorem mod_up {f : ℤ → ℝ} {m M : ℕ} (hmM : m ≤ M) (hf : ∀ h, f h = f (h % 3 ^ m)) (h : ℤ) :
    f h = f (h % 3 ^ M) := by
  rw [hf h, hf (h % 3 ^ M), Int.emod_emod_of_dvd h (pow_dvd_pow 3 hmM)]

theorem SH_succ {f : ℤ → ℝ} {M : ℕ} (hM : 1 ≤ M) (hf : ∀ h, f h = f (h % 3 ^ M)) :
    SH f (M + 1) = 3 * SH f M := by
  unfold SH
  set N := 3 ^ M
  have hN : 3 ^ (M + 1) = N + N + N := by rw [pow_succ]; ring
  have h3N : (3 : ℤ) ∣ (N : ℤ) := by
    have : (3 : ℕ) ∣ N := dvd_pow_self 3 (by omega)
    exact_mod_cast this
  have hshift : ∀ x : ℕ, (if ((N + x : ℕ) : ℤ) % 3 = 2 then f ((N + x : ℕ) : ℤ) else 0)
      = if (x : ℤ) % 3 = 2 then f x else 0 := by
    intro x
    have h1 : ((N + x : ℕ) : ℤ) % 3 = (x : ℤ) % 3 := by push_cast; omega
    have h2 : f ((N + x : ℕ) : ℤ) = f x := by
      rw [hf ((N + x : ℕ) : ℤ), hf (x : ℤ)]
      congr 1
      push_cast
      have : ((N : ℕ) : ℤ) = (3 : ℤ) ^ M := by simp [N]
      rw [← this, show ((N : ℕ) : ℤ) + (x : ℤ) = (x : ℤ) + ((N : ℕ) : ℤ) * 1 by ring,
        Int.add_mul_emod_self_left]
    rw [h1, h2]
  rw [hN, Finset.sum_range_add, Finset.sum_range_add]
  have e1 : ∑ x ∈ range N, (if ((N + x : ℕ) : ℤ) % 3 = 2 then f ((N + x : ℕ) : ℤ) else 0)
      = ∑ x ∈ range N, (if (x : ℤ) % 3 = 2 then f x else 0) :=
    Finset.sum_congr rfl (fun x _ => hshift x)
  have e2 : ∑ x ∈ range N, (if ((N + N + x : ℕ) : ℤ) % 3 = 2 then f ((N + N + x : ℕ) : ℤ) else 0)
      = ∑ x ∈ range N, (if (x : ℤ) % 3 = 2 then f x else 0) := by
    refine Finset.sum_congr rfl (fun x _ => ?_)
    rw [show N + N + x = N + (N + x) by ring, hshift (N + x), hshift x]
  rw [e1, e2]; ring

/-- **Fibre lemma.** -/
theorem SH_fibre {f : ℤ → ℝ} {m : ℕ} (hm : 1 ≤ m) (hf : ∀ h, f h = f (h % 3 ^ m)) :
    ∀ j : ℕ, SH f (m + j) = 3 ^ j * SH f m := by
  intro j
  induction j with
  | zero => simp
  | succ j ih =>
    rw [← add_assoc, SH_succ (by omega) (mod_up (by omega) hf), ih]; ring

/-- The charged (T3) condition on a pair of 2-blocks `(a,u)`, `(b,v)`. -/
def T3b (a u b v : ℕ) : Prop :=
  a % 2 = b % 2 ∧ (3 : ℤ) ∣ ((a : ℤ) - b) ∧ (a + u) % 2 = (b + v) % 2 ∧
    (3 : ℤ) ∣ ((-1) ^ a * (((a : ℤ) - b) / 3) + (-1) ^ (a + u) * (((a + u : ℕ) : ℤ) - ((b + v : ℕ) : ℤ)))

instance (a u b v : ℕ) : Decidable (T3b a u b v) := by unfold T3b; infer_instance

theorem Ew2_zero {n K : ℕ} (a u : Fin K) (τ : Fin n → Fin K) :
    Ew (Fin.cons a (Fin.cons u τ) : Fin (n + 1 + 1) → Fin K) 0 = a := Ew_cons_zero _ _

theorem Ew2_one {n K : ℕ} (a u : Fin K) (τ : Fin n → Fin K) :
    Ew (Fin.cons a (Fin.cons u τ) : Fin (n + 1 + 1) → Fin K) 1 = (a : ℕ) + u := by
  rw [Ew_cons_succ, Ew_cons_zero]

/-- **Root count for non-charged block pairs.** -/
theorem count_nonT3 {n K : ℕ} (a u b v : Fin K) (hab : a ≠ b) (hT : ¬ T3b a u b v)
    (τ τ' : Fin n → Fin K) :
    ((range (3 ^ (n + 1 + 1))).filter (fun x : ℕ => (x : ℤ) % 3 = 2 ∧ (3 : ℤ) ^ (n + 1 + 1) ∣
      Dh (Ew (Fin.cons a (Fin.cons u τ) : Fin (n + 1 + 1) → Fin K))
        (Ew (Fin.cons b (Fin.cons v τ') : Fin (n + 1 + 1) → Fin K)) (n + 1 + 1) x)).card ≤ 3 := by
  set E := Ew (Fin.cons a (Fin.cons u τ) : Fin (n + 1 + 1) → Fin K)
  set F := Ew (Fin.cons b (Fin.cons v τ') : Fin (n + 1 + 1) → Fin K)
  have hE0 : E 0 = a := Ew2_zero a u τ
  have hF0 : F 0 = b := Ew2_zero b v τ'
  have hE1 : E 1 = (a : ℕ) + u := Ew2_one a u τ
  have hF1 : F 1 = (b : ℕ) + v := Ew2_one b v τ'
  -- an empty filter when no residue collides
  have hempty : (∀ x : ℕ, (x : ℤ) % 3 = 2 → ¬ (3 : ℤ) ^ (n + 1 + 1) ∣ Dh E F (n + 1 + 1) x) →
      ((range (3 ^ (n + 1 + 1))).filter (fun x : ℕ => (x : ℤ) % 3 = 2 ∧ (3 : ℤ) ^ (n + 1 + 1) ∣
        Dh E F (n + 1 + 1) x)).card ≤ 3 := by
    intro hno
    rw [Finset.card_eq_zero.mpr]
    · norm_num
    · rw [Finset.filter_eq_empty_iff]
      intro x _ hx
      exact hno x hx.1 hx.2
  by_cases hp0 : (a : ℕ) % 2 = (b : ℕ) % 2
  · by_cases h30 : (3 : ℤ) ∣ ((a : ℕ) : ℤ) - (b : ℕ)
    · obtain ⟨m, hm⟩ := h30
      by_cases hp1 : ((a : ℕ) + u) % 2 = ((b : ℕ) + v) % 2
      · -- T2
        have hσ : ¬ (3 : ℤ) ∣ ((-1) ^ E 0 * m + (-1) ^ E 1 * ((E 1 : ℤ) - F 1)) := by
          intro hd
          apply hT
          refine ⟨hp0, ⟨m, hm⟩, hp1, ?_⟩
          rw [hm, show (3 : ℤ) * m / 3 = m by omega]
          rw [hE0, hE1, hF1] at hd
          exact hd
        have := BetT2.T2_card_le_three E F n (n + 1)
          (by rw [hE0, hF0]; exact hp0) (by rw [hE1, hF1]; exact hp1) m
          (by rw [hE0, hF0]; exact hm) hσ
        exact this
      · -- Z2: no collision mod 9, hence none mod 3^(n+2)
        apply hempty
        intro x hx hd
        have hz := BetT2.Z2 E F n (by rw [hE0, hF0]; exact hp0) m (by rw [hE0, hF0]; exact hm)
          (by rw [hE1, hF1]; exact hp1) hx
        exact hz (dvd_trans ⟨3 ^ n, by ring⟩ hd)
    · -- T1
      have := BetT1Count.T1_card_eq_one E F (n + 1) (n + 1 + 1) (by omega)
        (by rw [hE0, hF0]; exact hp0) (by rw [hE0, hF0]; exact h30)
      rw [this]; norm_num
  · -- Z: parities of the first letters differ
    apply hempty
    intro x hx hd
    have hz := Z_parity E F (n + 1) (by rw [hE0, hF0]; exact hp0) hx
    exact hz (dvd_trans (dvd_pow_self 3 (by omega)) hd)

end BetAvg2
