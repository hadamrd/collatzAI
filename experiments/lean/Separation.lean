/-!
# No exact overlaps + exponential 3-adic separation for the Syracuse IFS (paper/adelic_view.md §2)

Core Lean only (no Mathlib).  Maps: φ_a(y) = 2^{-a}(3y+1) on Z_3.  A word w = (a₁,…,a_k) gives
φ_w(y) = 3^k 2^{-S} y + F(w), with F(w) = Σ_j 3^{j-1} 2^{-(a₁+…+a_j)}.

Encoding: `r` is the REVERSED word (head = last letter a_k).  Then
  `S r` = a₁+…+a_k  and  `G r` = 2^{S} F(w) ∈ ℕ,  via  G (b :: r) = 2^b · G r + 3^{|r|}.
(Check: w = [a₁,a₂] ↦ r = [a₂,a₁]: G = 2^{a₂}·1 + 3, F = G/2^{a₁+a₂} = 2^{-a₁} + 3·2^{-(a₁+a₂)}.)

Results:
* `G_odd`: G r is odd for nonempty words with letters ≥ 1, so F(w) = G/2^S is in lowest 2-adic terms.
* `offset_inj` (no exact overlaps): F(w) = F(w')  (i.e. G r · 2^{S r'} = G r' · 2^{S r})  with equal length
  ⇒ w = w'.
* `G_lt`: G r < 3^k · 2^{S r}.
* `separation`: if F(w) ≠ F(w') and 3^e divides the (nonzero) integer 2^{S+S'}(F(w) − F(w')) — which, 2 being a
  3-adic unit, is exactly F(w) ≡ F(w') mod 3^e in Z_3 — then 3^e < 3^k · 2^{S r} · 2^{S r'}.
  I.e. |F(w) − F(w')|₃ > 3^{-k} 2^{-(S+S')}  (product formula).
-/

def S : List Nat → Nat
  | [] => 0
  | b :: r => b + S r

/-- `G r = 2^{S} F(w)` for the reversed word `r`. -/
def G : List Nat → Nat
  | [] => 0
  | b :: r => 2 ^ b * G r + 3 ^ r.length

theorem pow3_mod2 : ∀ n : Nat, 3 ^ n % 2 = 1
  | 0 => rfl
  | n + 1 => by
    have h := pow3_mod2 n
    rw [Nat.pow_succ]
    omega

theorem two_pow_succ_mul (k x : Nat) : 2 ^ (k + 1) * x = 2 * (2 ^ k * x) := by
  rw [Nat.pow_succ, Nat.mul_comm (2 ^ k) 2, Nat.mul_assoc]

theorem G_odd : ∀ r : List Nat, (∀ x ∈ r, 1 ≤ x) → r ≠ [] → G r % 2 = 1
  | [], _, h => absurd rfl h
  | b :: t, hpos, _ => by
    have h3 := pow3_mod2 t.length
    cases t with
    | nil => simp [G]
    | cons c u =>
      have hb : 1 ≤ b := hpos b (List.mem_cons_self ..)
      obtain ⟨d, rfl⟩ : ∃ d, b = d + 1 := ⟨b - 1, by omega⟩
      show (2 ^ (d + 1) * G (c :: u) + 3 ^ (c :: u).length) % 2 = 1
      rw [two_pow_succ_mul]
      omega

/-- Cancelling powers of two between odd cofactors. -/
theorem two_pow_odd_cancel : ∀ (m n x y : Nat), x % 2 = 1 → y % 2 = 1 →
    2 ^ m * x = 2 ^ n * y → m = n ∧ x = y
  | 0, 0, x, y, _, _, h => by simp at h; exact ⟨rfl, h⟩
  | 0, n + 1, x, y, hx, _, h => by
    rw [two_pow_succ_mul] at h; simp at h; omega
  | m + 1, 0, x, y, _, hy, h => by
    rw [two_pow_succ_mul] at h; simp at h; omega
  | m + 1, n + 1, x, y, hx, hy, h => by
    rw [two_pow_succ_mul, two_pow_succ_mul] at h
    have h' : 2 ^ m * x = 2 ^ n * y := by omega
    have ⟨hmn, hxy⟩ := two_pow_odd_cancel m n x y hx hy h'
    exact ⟨by omega, hxy⟩

/-- The pair (S, G) together with the length determines the word. -/
theorem G_inj : ∀ (r r' : List Nat), (∀ x ∈ r, 1 ≤ x) → (∀ x ∈ r', 1 ≤ x) →
    r.length = r'.length → S r = S r' → G r = G r' → r = r'
  | [], [], _, _, _, _, _ => rfl
  | [], _ :: _, _, _, hl, _, _ => by simp at hl
  | _ :: _, [], _, _, hl, _, _ => by simp at hl
  | b :: t, b' :: t', hp, hp', hl, hs, hg => by
    have hlen : t.length = t'.length := by simpa using hl
    have hpt : ∀ x ∈ t, 1 ≤ x := fun x hx => hp x (List.mem_cons_of_mem _ hx)
    have hpt' : ∀ x ∈ t', 1 ≤ x := fun x hx => hp' x (List.mem_cons_of_mem _ hx)
    simp only [G, hlen] at hg
    simp only [S] at hs
    have hg2 : 2 ^ b * G t = 2 ^ b' * G t' := by omega
    cases t with
    | nil =>
      cases t' with
      | nil => simp [S] at hs; simp [hs]
      | cons _ _ => simp at hlen
    | cons c u =>
      cases t' with
      | nil => simp at hlen
      | cons c' u' =>
        have ho := G_odd (c :: u) hpt (by simp)
        have ho' := G_odd (c' :: u') hpt' (by simp)
        have ⟨hbb, hgg⟩ := two_pow_odd_cancel b b' _ _ ho ho' hg2
        have hst : S (c :: u) = S (c' :: u') := by omega
        have ih := G_inj (c :: u) (c' :: u') hpt hpt' hlen hst hgg
        rw [hbb, ih]

/-- **No exact overlaps.**  Equal offsets F(w) = F(w') (cross-multiplied) and equal length force equal words. -/
theorem offset_inj (r r' : List Nat) (hp : ∀ x ∈ r, 1 ≤ x) (hp' : ∀ x ∈ r', 1 ≤ x)
    (hne : r ≠ []) (hl : r.length = r'.length)
    (h : G r * 2 ^ S r' = G r' * 2 ^ S r) : r = r' := by
  have hne' : r' ≠ [] := by
    intro h0; subst h0; cases r with
    | nil => exact hne rfl
    | cons _ _ => simp at hl
  have h' : 2 ^ S r' * G r = 2 ^ S r * G r' := by
    rw [Nat.mul_comm, h, Nat.mul_comm]
  have ⟨hs, hg⟩ := two_pow_odd_cancel _ _ _ _ (G_odd r hp hne) (G_odd r' hp' hne') h'
  exact G_inj r r' hp hp' hl hs.symm hg

theorem G_lt : ∀ r : List Nat, G r < 3 ^ r.length * 2 ^ S r
  | [] => by simp [G, S]
  | b :: t => by
    have ih := G_lt t
    have hP : 2 ^ b * (3 ^ t.length * 2 ^ S t) = 3 ^ t.length * 2 ^ (b + S t) := by
      rw [Nat.pow_add, Nat.mul_left_comm]
    have h1 : 2 ^ b * G t < 3 ^ t.length * 2 ^ (b + S t) := by
      rw [← hP]; exact Nat.mul_lt_mul_of_pos_left ih (Nat.pow_pos (by decide : 0 < 2))
    have h2 : 3 ^ t.length ≤ 3 ^ t.length * 2 ^ (b + S t) :=
      Nat.le_mul_of_pos_right _ (Nat.pow_pos (by decide : 0 < 2))
    have h3 : 3 ^ (b :: t).length * 2 ^ S (b :: t) = 3 * (3 ^ t.length * 2 ^ (b + S t)) := by
      simp only [List.length_cons, S, Nat.pow_succ]
      rw [Nat.mul_comm (3 ^ t.length) 3, Nat.mul_assoc]
    rw [h3]; simp only [G]; omega

/-- **Exponential 3-adic separation** (product formula): a nonzero difference
`G r · 2^{S r'} − G r' · 2^{S r}` divisible by `3^e` forces `3^e < 3^k · 2^{S r} · 2^{S r'}`. -/
theorem separation (r r' : List Nat) (e : Nat)
    (hlt : G r' * 2 ^ S r < G r * 2 ^ S r')
    (hdvd : 3 ^ e ∣ G r * 2 ^ S r' - G r' * 2 ^ S r) :
    3 ^ e < 3 ^ r.length * 2 ^ S r * 2 ^ S r' := by
  have hle : 3 ^ e ≤ G r * 2 ^ S r' - G r' * 2 ^ S r := Nat.le_of_dvd (by omega) hdvd
  have hA : G r * 2 ^ S r' < 3 ^ r.length * 2 ^ S r * 2 ^ S r' :=
    Nat.mul_lt_mul_of_pos_right (G_lt r) (Nat.pow_pos (by decide : 0 < 2))
  omega

/-! Non-vacuity / sanity checks. -/
-- w = [1,1]: F = 1/2 + 3/4 = 5/4, so G = 5, S = 2.
example : G [1, 1] = 5 ∧ S [1, 1] = 2 := by decide
-- (S, G) both matter: [1] and [2] share G = 1 but differ in S (F = 1/2 vs 1/4).
example : G [1] = G [2] ∧ S [1] ≠ S [2] := by decide
-- a genuine 3-adic near-coincidence is bounded: words [2,1] and [1,3] (reversed), both length 2.
example : G [2, 1] * 2 ^ S [1, 3] ≠ G [1, 3] * 2 ^ S [2, 1] := by decide

#print axioms offset_inj
#print axioms separation
