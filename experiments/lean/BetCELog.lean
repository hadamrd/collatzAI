import BetDlog

/-!
# Lemma CE, step 2: the discrete log is linear on 1 + 3^{h+1}·(ZMod) (l2_geometry §7.8e)

In ZMod 3^n with n ≤ 2h + 2, write 4^{3^h} = 1 + 3^{h+1}u with u ≡ 1 mod 3 (`BetDlog.four_pow_three_pow`).
* `one_add_pow_sq_zero` : (1 + ε)^j = 1 + jε when ε² = 0 (any commutative ring).
* `four_pow_lin`        : 4^{3^h·j} = 1 + 3^{h+1}·u·j for every j, in ZMod 3^n, n ≤ 2h + 2.
* `dlog_lin`            : if v·u ≡ 1 mod 3^{n−h−1}, then 4^{3^h·(v·y)} = 1 + 3^{h+1}·y for every y, i.e. the discrete
  log of 1 + 3^{h+1}y is 3^h·(v y), linear in y. (In the paper: log₄(1 + 3^{h+1}y) is linear in y mod 3^{2h+1}.)
Scope: step 2 of the paper proof of Lemma CE. Combined with `BetCESerg.serg_jet` (step 1, on the law's own offset) it gives
L_t = L_0 − 3^h t ζ; that assembly and the Fourier-slice relabelling (step 3) are not here.
-/

namespace BetCELog

theorem one_add_pow_sq_zero {R : Type*} [CommRing R] {ε : R} (hε : ε ^ 2 = 0) (j : ℕ) :
    (1 + ε) ^ j = 1 + (j : R) * ε := by
  induction j with
  | zero => simp
  | succ j ih => rw [pow_succ, ih]; push_cast; linear_combination (j : R) * hε

theorem three_pow_zero {n k : ℕ} (hk : n ≤ k) : ((3 : ZMod (3 ^ n)) ^ k) = 0 := by
  obtain ⟨d, rfl⟩ := Nat.exists_eq_add_of_le hk
  rw [pow_add]
  have : ((3 : ZMod (3 ^ n)) ^ n) = 0 := by exact_mod_cast ZMod.natCast_self (3 ^ n)
  rw [this, zero_mul]

theorem four_pow_lin {n h : ℕ} (hn : n ≤ 2 * h + 2) :
    ∃ u : ℕ, u % 3 = 1 ∧ ∀ j : ℕ, (4 : ZMod (3 ^ n)) ^ (3 ^ h * j) = 1 + 3 ^ (h + 1) * (u : ZMod (3 ^ n)) * j := by
  obtain ⟨u, hu, hu3⟩ := BetDlog.four_pow_three_pow h
  refine ⟨u, hu3, fun j => ?_⟩
  have hb : (4 : ZMod (3 ^ n)) ^ 3 ^ h = 1 + 3 ^ (h + 1) * (u : ZMod (3 ^ n)) := by exact_mod_cast congrArg (Nat.cast (R := ZMod (3 ^ n))) hu
  have hε : ((3 : ZMod (3 ^ n)) ^ (h + 1) * (u : ZMod (3 ^ n))) ^ 2 = 0 := by
    rw [mul_pow, ← pow_mul, three_pow_zero (by omega), zero_mul]
  rw [pow_mul, hb, one_add_pow_sq_zero hε]; ring

theorem dlog_lin {n h : ℕ} (hn : n ≤ 2 * h + 2) :
    ∃ u : ℕ, u % 3 = 1 ∧ ∀ v : ℕ, (3 ^ (n - h - 1) : ℤ) ∣ (v * u : ℤ) - 1 →
      ∀ y : ℕ, (4 : ZMod (3 ^ n)) ^ (3 ^ h * (v * y)) = 1 + 3 ^ (h + 1) * (y : ZMod (3 ^ n)) := by
  obtain ⟨u, hu3, hl⟩ := four_pow_lin hn
  refine ⟨u, hu3, fun v hv y => ?_⟩
  rw [hl]
  obtain ⟨q, hq⟩ := hv
  have hq' : ((v : ZMod (3 ^ n)) * u) = 1 + 3 ^ (n - h - 1) * (q : ZMod (3 ^ n)) := by
    have := congrArg (Int.cast (R := ZMod (3 ^ n))) hq; push_cast at this; linear_combination this
  by_cases hnh : n ≤ h + 1
  · rw [three_pow_zero hnh]; simp
  · have h3 : ((3 : ZMod (3 ^ n)) ^ (h + 1) * 3 ^ (n - h - 1)) = 0 := by
      rw [← pow_add]; exact three_pow_zero (by omega)
    push_cast
    linear_combination (3 ^ (h + 1) * (y : ZMod (3 ^ n))) * hq' + (q * y : ZMod (3 ^ n)) * h3
