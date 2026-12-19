/-! Item 214: the thin-parent reduction (doubling_route.md §11), abstract finite core.

Per lift x = x̄ + 3^k t, Nat-scaled:
  F = f_k(x̄) (parent),  G = f_{2k}(x) (lift),  m = m_k (least unit atom),
  (S1):  G·S = F·T,  T = Σ_w p_w f(y_w),  S = Σ_w p_w,
  unit images: T ≥ m·Su  (Su = weight of unit images; each unit has f ≥ m),
  Corollary U:  u_den·Su ≥ u_num·S   (U ≥ u = u_num/u_den).
Heavy branch (F > θ):  u_num·θ·m ≤ u_den·G.
Thin branch (F ≤ θ):   c_num·F ≤ c_den·G  (R♭ ≥ c)  and m ≤ F  ⇒  c_num·m ≤ c_den·G.
Combined: κ·m ≤ G whenever κ ≤ c and κ ≤ θ·u. Then min over lifts and the doubling floor give
DI♭ ⇒ polynomial floor. -/

theorem heavy_branch (F G S T Su m un ud θ : Nat) (hS : 0 < S)
    (hS1 : G * S = F * T) (hunit : m * Su ≤ T) (hU : un * S ≤ ud * Su) (hF : θ ≤ F) :
    un * θ * m ≤ ud * G := by
  -- (un·θ·m)·S ≤ (ud·G)·S, then cancel S
  apply Nat.le_of_mul_le_mul_right _ hS
  have h1 : un * θ * m * S ≤ un * F * m * S :=
    Nat.mul_le_mul_right S (Nat.mul_le_mul_right m (Nat.mul_le_mul_left un hF))
  have h2 : un * F * m * S = F * m * (un * S) := by grind
  have h3 : F * m * (un * S) ≤ F * m * (ud * Su) := Nat.mul_le_mul_left _ hU
  have h4 : F * m * (ud * Su) = ud * F * (m * Su) := by grind
  have h5 : ud * F * (m * Su) ≤ ud * F * T := Nat.mul_le_mul_left _ hunit
  have h6 : ud * F * T = ud * G * S := by rw [Nat.mul_assoc, ← hS1]; grind
  calc un * θ * m * S ≤ un * F * m * S := h1
    _ = F * m * (un * S) := h2
    _ ≤ F * m * (ud * Su) := h3
    _ = ud * F * (m * Su) := h4
    _ ≤ ud * F * T := h5
    _ = ud * G * S := h6

theorem thin_branch (F G m cn cd : Nat) (hR : cn * F ≤ cd * G) (hm : m ≤ F) :
    cn * m ≤ cd * G :=
  Nat.le_trans (Nat.mul_le_mul_left cn hm) hR

/-- the per-lift reduction: κ = kn/kd with κ ≤ c = cn/cd and κ ≤ θ·u = θ·un/ud
(denominators cd, ud positive). -/
theorem thin_parent_reduction (F G S T Su m un ud θ cn cd kn kd : Nat) (hS : 0 < S)
    (hcd : 0 < cd) (hud : 0 < ud)
    (hS1 : G * S = F * T) (hunit : m * Su ≤ T) (hU : un * S ≤ ud * Su) (hm : m ≤ F)
    (hthin : F ≤ θ → cn * F ≤ cd * G)
    (hkc : kn * cd ≤ cn * kd) (hku : kn * ud ≤ un * θ * kd) :
    kn * m ≤ kd * G := by
  by_cases hF : F ≤ θ
  · have h := thin_branch F G m cn cd (hthin hF) hm
    apply Nat.le_of_mul_le_mul_right _ hcd
    calc kn * m * cd = m * (kn * cd) := by grind
      _ ≤ m * (cn * kd) := Nat.mul_le_mul_left m hkc
      _ = kd * (cn * m) := by grind
      _ ≤ kd * (cd * G) := Nat.mul_le_mul_left kd h
      _ = kd * G * cd := by grind
  · have h := heavy_branch F G S T Su m un ud θ hS hS1 hunit hU (by omega)
    apply Nat.le_of_mul_le_mul_right _ hud
    calc kn * m * ud = m * (kn * ud) := by grind
      _ ≤ m * (un * θ * kd) := Nat.mul_le_mul_left m hku
      _ = kd * (un * θ * m) := by grind
      _ ≤ kd * (ud * G) := Nat.mul_le_mul_left kd h
      _ = kd * G * ud := by grind

/-! Chaining to the polynomial floor (copy of Doubling.lean's core, so this file is self-contained). -/

theorem doubling_pow' (m : Nat → Nat) (a b : Nat)
    (hd : ∀ k, 1 ≤ k → a * m k ≤ b * m (2 * k)) :
    ∀ j, a ^ j * m 1 ≤ b ^ j * m (2 ^ j) := by
  intro j
  induction j with
  | zero => simp
  | succ j ih =>
    have hk : 1 ≤ 2 ^ j := Nat.one_le_two_pow
    have h1 : a * (a ^ j * m 1) ≤ a * (b ^ j * m (2 ^ j)) := Nat.mul_le_mul_left a ih
    have h2 : b ^ j * (a * m (2 ^ j)) ≤ b ^ j * (b * m (2 * 2 ^ j)) := Nat.mul_le_mul_left _ (hd _ hk)
    calc a ^ (j+1) * m 1 = a * (a ^ j * m 1) := by rw [Nat.pow_succ]; grind
      _ ≤ a * (b ^ j * m (2 ^ j)) := h1
      _ = b ^ j * (a * m (2 ^ j)) := by grind
      _ ≤ b ^ j * (b * m (2 * 2 ^ j)) := h2
      _ = b ^ (j+1) * m (2 ^ (j+1)) := by rw [Nat.pow_succ, Nat.pow_succ, Nat.mul_comm (2 ^ j) 2]; grind

/-- DI♭ ⇒ polynomial floor.  Abstract data per level k: for every lift index x (of level 2k),
the parent value F k x, lift value G k x, word sums S, T, Su obey the hypotheses above with
constants independent of k; m (2k) is attained at some lift; m is non-increasing. -/
theorem thin_parent_floor (m : Nat → Nat) (F G S T Su : Nat → Nat → Nat)
    (un ud θ cn cd kn kd : Nat) (hcd : 0 < cd) (hud : 0 < ud)
    (hmono : ∀ n n', n ≤ n' → m n' ≤ m n)
    (hatt : ∀ k, 1 ≤ k → ∃ x, m (2 * k) = G k x)
    (hS : ∀ k x, 0 < S k x)
    (hS1 : ∀ k x, G k x * S k x = F k x * T k x)
    (hunit : ∀ k x, m k * Su k x ≤ T k x)
    (hU : ∀ k x, un * S k x ≤ ud * Su k x)
    (hm : ∀ k x, m k ≤ F k x)
    (hthin : ∀ k x, F k x ≤ θ → cn * F k x ≤ cd * G k x)
    (hkc : kn * cd ≤ cn * kd) (hku : kn * ud ≤ un * θ * kd) :
    ∀ j n, n ≤ 2 ^ j → kn ^ j * m 1 ≤ kd ^ j * m n := by
  have hd : ∀ k, 1 ≤ k → kn * m k ≤ kd * m (2 * k) := by
    intro k hk
    obtain ⟨x, hx⟩ := hatt k hk
    rw [hx]
    exact thin_parent_reduction (F k x) (G k x) (S k x) (T k x) (Su k x) (m k) un ud θ cn cd kn kd
      (hS k x) hcd hud (hS1 k x) (hunit k x) (hU k x) (hm k x) (hthin k x) hkc hku
  intro j n hn
  exact Nat.le_trans (doubling_pow' m kn kd hd j) (Nat.mul_le_mul_left _ (hmono n (2 ^ j) hn))

/-! Non-vacuity: a constant instance satisfies all hypotheses. -/
example : ∀ j n, n ≤ 2 ^ j → 1 ^ j * (fun _ => 3) 1 ≤ 1 ^ j * (fun _ : Nat => 3) n :=
  thin_parent_floor (fun _ => 3) (fun _ _ => 3) (fun _ _ => 3) (fun _ _ => 3) (fun _ _ => 3)
    (fun _ _ => 1) 1 3 3 1 1 1 1 (by decide) (by decide)
    (fun _ _ _ => Nat.le_refl _) (fun _ _ => ⟨0, rfl⟩) (fun _ _ => by decide)
    (fun _ _ => by decide) (fun _ _ => by decide) (fun _ _ => by decide) (fun _ _ => Nat.le_refl _)
    (fun _ _ _ => Nat.le_refl _) (by decide) (by decide)
