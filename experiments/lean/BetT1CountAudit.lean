import BetT1Count

open BetT1 BetT1Count

#print axioms BetT1Count.three_dvd_D
#print axioms BetT1Count.T1_card_eq_one

def ofL (l : List ℕ) : ℕ → ℕ := fun i => l.getD i 0

-- Instance: E = (1,3), F = (5,6), level k = 4: exactly one root (consistent with BetT1Audit's decide).
example : ((Finset.range (3 ^ 4)).filter
    (fun x : ℕ => (x : ℤ) % 3 = 2 ∧ (3 : ℤ) ^ 4 ∣ Dh (ofL [1, 3]) (ofL [5, 6]) (1 + 1) x)).card = 1 :=
  T1_card_eq_one (ofL [1, 3]) (ofL [5, 6]) 1 4 (by norm_num) (by decide) (by decide)

-- Wrong variant k = 0 (hk dropped): the filter is over {0} and 0 % 3 ≠ 2, so the count is 0, not 1.
example : ((Finset.range (3 ^ 0)).filter
    (fun x : ℕ => (x : ℤ) % 3 = 2 ∧ (3 : ℤ) ^ 0 ∣ Dh (ofL [1, 3]) (ofL [5, 6]) (1 + 1) x)).card = 0 := by
  decide
