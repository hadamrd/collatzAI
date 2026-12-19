/-! Item 197: the affine constant c of X = 2^{-a}(3X' + c) is not special for a 3-adic unit c.
Integer core of the conjugacy X ↦ c·X: a mod-3^n transition of the c = 1 map is carried to a
transition of the c-map, and back when c is invertible mod 3^n. -/

/-- forward: if 3y + 1 ≡ 2^a x (mod M) then 3(cy) + c ≡ 2^a (cx) (mod M). -/
theorem affine_scale (M c x y a : Int) (h : M ∣ 2 ^ a.toNat * x - 3 * y - 1) :
    M ∣ 2 ^ a.toNat * (c * x) - 3 * (c * y) - c := by
  have e : 2 ^ a.toNat * (c * x) - 3 * (c * y) - c = c * (2 ^ a.toNat * x - 3 * y - 1) := by grind
  rw [e]; obtain ⟨k, hk⟩ := h; exact ⟨c * k, by rw [hk]; grind⟩

/-- backward: with c·d ≡ 1 (mod M), a transition of the c-map pulls back to the c = 1 map at (d x, d y). -/
theorem affine_unscale (M c d x y a : Int) (hcd : M ∣ c * d - 1)
    (h : M ∣ 2 ^ a.toNat * x - 3 * y - c) :
    M ∣ 2 ^ a.toNat * (d * x) - 3 * (d * y) - 1 := by
  have e : 2 ^ a.toNat * (d * x) - 3 * (d * y) - 1
      = d * (2 ^ a.toNat * x - 3 * y - c) + (c * d - 1) := by grind
  rw [e]; obtain ⟨k, hk⟩ := h; obtain ⟨k2, hk2⟩ := hcd
  exact ⟨d * k + k2, by rw [hk, hk2]; grind⟩
