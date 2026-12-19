/-
  RateLemma.lean — core Lean 4, no Mathlib.  (paper/lq_3adic.md §11.5, items 41/47)

  Pair-transfer path counts: K 0 s = 1, K (m+1) s = Σ_{(t,w) ∈ edges s} w · K m t
  (weights scaled to Nat).  Rate lemma: a path s ⇝ u of length d and weight W gives
      W · K m u ≤ K (m + d) s      for all m,
  so mutually reachable states have comparable growth (equal exponential rates).
-/

variable {S : Type}

def lsum : List Nat → Nat
  | [] => 0
  | x :: xs => x + lsum xs

theorem le_lsum_of_mem (x : Nat) : ∀ l : List Nat, x ∈ l → x ≤ lsum l
  | [], h => by cases h
  | y :: ys, h => by
    simp only [lsum]
    cases h with
    | head => omega
    | tail _ h' => have := le_lsum_of_mem x ys h'; omega

def Kc (edges : S → List (S × Nat)) : Nat → S → Nat
  | 0, _ => 1
  | m + 1, s => lsum ((edges s).map (fun e => e.2 * Kc edges m e.1))

theorem one_step (edges : S → List (S × Nat)) (s t : S) (w m : Nat) (h : (t, w) ∈ edges s) :
    w * Kc edges m t ≤ Kc edges (m + 1) s := by
  simp only [Kc]
  apply le_lsum_of_mem
  exact List.mem_map.mpr ⟨(t, w), h, rfl⟩

/-- weighted paths: Reach s u d W  — a path from s to u with d edges and weight product W -/
inductive Reach (edges : S → List (S × Nat)) : S → S → Nat → Nat → Prop
  | refl (s : S) : Reach edges s s 0 1
  | step {s t u : S} {w d W : Nat} : (t, w) ∈ edges s → Reach edges t u d W →
      Reach edges s u (d + 1) (w * W)

theorem rate_lemma (edges : S → List (S × Nat)) {s u : S} {d W : Nat} (h : Reach edges s u d W) :
    ∀ m, W * Kc edges m u ≤ Kc edges (m + d) s := by
  induction h with
  | refl s => intro m; simp
  | @step s t u w d W he _ ih =>
    intro m
    have h1 := ih m
    have h2 := one_step edges s t w (m + d) he
    rw [show m + (d + 1) = (m + d) + 1 by omega]
    calc w * W * Kc edges m u = w * (W * Kc edges m u) := Nat.mul_assoc _ _ _
      _ ≤ w * Kc edges (m + d) t := Nat.mul_le_mul_left _ h1
      _ ≤ Kc edges (m + d + 1) s := h2

/-- mutual reachability: two-sided comparison, hence equal exponential growth rates -/
theorem mutual_rate (edges : S → List (S × Nat)) {s u : S} {d₁ W₁ d₂ W₂ : Nat}
    (h₁ : Reach edges s u d₁ W₁) (h₂ : Reach edges u s d₂ W₂) (m : Nat) :
    W₁ * Kc edges m u ≤ Kc edges (m + d₁) s ∧ W₂ * Kc edges m s ≤ Kc edges (m + d₂) u :=
  ⟨rate_lemma edges h₁ m, rate_lemma edges h₂ m⟩

/-! Non-vacuity: two states; 0 has a self-loop of weight 2 and an edge to 1 of weight 3; 1 → 0 weight 1. -/
def ex : Bool → List (Bool × Nat)
  | false => [(false, 2), (true, 3)]
  | true => [(false, 1)]

example : Kc ex 3 false = 41 := by decide   -- K1 = 5, K2 = 2·5+3·1 = 13, K3 = 2·13+3·5
example : Kc ex 2 true = 5 := by decide
-- the path false → true → false has weight 3 * 1 = 3, length 2:  3 * K 1 false ≤ K 3 false  (15 ≤ 41)
example : Reach ex false false (0 + 1 + 1) (3 * (1 * 1)) :=
  Reach.step (s := false) (t := true) (w := 3) (by decide)
    (Reach.step (s := true) (t := false) (w := 1) (by decide) (Reach.refl false))
example : 3 * Kc ex 1 false ≤ Kc ex 3 false := by decide

#print axioms rate_lemma
#print axioms mutual_rate
