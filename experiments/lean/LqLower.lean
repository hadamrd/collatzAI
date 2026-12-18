/-
  LqLower.lean — core Lean 4, no Mathlib.

  Finite (integer-weight) form of the L^q lower bound (L) in paper/lq_3adic.md §0:
    sum_y mu_n(y)^q >= sum_{|w|=n} P(w)^q = (sum_a p_a^q)^n      (q >= 1 integer).
  Ingredients:
   (1) superadditivity of x^q on Nat:  (sum xs)^q >= sum (x^q);
   (2) grouped form: for any grouping of a list of weights into buckets (the residues y mod 3^n),
       sum over buckets of (bucket sum)^q >= sum over all items of x^q;
   (3) product identity: sum over all length-n words over an alphabet of weights of the product
       of the letter weights = (sum of weights)^n.
  With integer weights w_a (P proportional to w), mu_n(y) is the bucket sum of word weights over
  words with F(w) = y mod 3^n, so (1)-(3) give the bound.
-/

theorem add_pow_ge (a b : Nat) : ∀ q, 1 ≤ q → a ^ q + b ^ q ≤ (a + b) ^ q := by
  intro q hq
  induction q with
  | zero => omega
  | succ q ih =>
      rcases Nat.eq_zero_or_pos q with h0 | hpos
      · subst h0; simp
      · have ih' := ih hpos
        rw [Nat.pow_succ, Nat.pow_succ, Nat.pow_succ]
        have h1 : a ^ q * a + b ^ q * b ≤ (a ^ q + b ^ q) * (a + b) := by
          rw [Nat.add_mul, Nat.mul_add, Nat.mul_add]; omega
        exact Nat.le_trans h1 (Nat.mul_le_mul_right _ ih')

def powSum (q : Nat) : List Nat → Nat
  | [] => 0
  | x :: xs => x ^ q + powSum q xs

def lsum : List Nat → Nat
  | [] => 0
  | x :: xs => x + lsum xs

theorem sum_pow_ge (q : Nat) (hq : 1 ≤ q) : ∀ xs : List Nat, powSum q xs ≤ (lsum xs) ^ q := by
  intro xs
  induction xs with
  | nil => simp [powSum, lsum]
  | cons x xs ih =>
      simp only [powSum, lsum]
      exact Nat.le_trans (Nat.add_le_add_left ih _) (add_pow_ge x (lsum xs) q hq)

/-- Grouped form: buckets is a list of buckets (each a list of item weights). -/
def bucketPow (q : Nat) : List (List Nat) → Nat
  | [] => 0
  | g :: gs => (lsum g) ^ q + bucketPow q gs

def itemPow (q : Nat) : List (List Nat) → Nat
  | [] => 0
  | g :: gs => powSum q g + itemPow q gs

theorem grouped_ge (q : Nat) (hq : 1 ≤ q) : ∀ gs, itemPow q gs ≤ bucketPow q gs := by
  intro gs
  induction gs with
  | nil => simp [itemPow, bucketPow]
  | cons g gs ih =>
      simp only [itemPow, bucketPow]
      exact Nat.add_le_add (sum_pow_ge q hq g) ih

/-- All length-n words over an alphabet given as a list of letter weights, represented by the
    product of their letter weights (one entry per word). -/
def wordWeights (A : List Nat) : Nat → List Nat
  | 0 => [1]
  | n + 1 => A.flatMap (fun a => (wordWeights A n).map (fun w => a * w))

theorem lsum_map_mul (a : Nat) : ∀ ws : List Nat, lsum (ws.map (fun w => a * w)) = a * lsum ws := by
  intro ws
  induction ws with
  | nil => simp [lsum]
  | cons w ws ih => simp [lsum, ih, Nat.mul_add]

theorem lsum_append : ∀ xs ys : List Nat, lsum (xs ++ ys) = lsum xs + lsum ys := by
  intro xs ys
  induction xs with
  | nil => simp [lsum]
  | cons x xs ih => simp [lsum, ih, Nat.add_assoc]

theorem lsum_flatMap (A : List Nat) (f : Nat → List Nat) :
    lsum (A.flatMap f) = lsum (A.map (fun a => lsum (f a))) := by
  induction A with
  | nil => simp [lsum]
  | cons a A ih => simp [List.flatMap_cons, lsum_append, lsum, ih]

theorem lsum_map_mul_right (c : Nat) : ∀ A : List Nat, lsum (A.map (fun a => a * c)) = lsum A * c := by
  intro A
  induction A with
  | nil => simp [lsum]
  | cons a A ih => simp [lsum, ih, Nat.add_mul]

/-- Product identity: total weight of length-n words = (sum of letter weights)^n. -/
theorem word_total (A : List Nat) : ∀ n, lsum (wordWeights A n) = (lsum A) ^ n := by
  intro n
  induction n with
  | zero => simp [wordWeights, lsum]
  | succ n ih =>
      simp only [wordWeights]
      rw [lsum_flatMap]
      have : (A.map (fun a => lsum ((wordWeights A n).map (fun w => a * w))))
           = A.map (fun a => a * lsum A ^ n) := by
        apply List.map_congr_left
        intro a _
        rw [lsum_map_mul, ih]
      rw [this, lsum_map_mul_right, Nat.pow_succ, Nat.mul_comm]

theorem map_pow_flatMap (B : List Nat) (q : Nat) : ∀ A : List Nat,
    (A.flatMap (fun a => B.map (fun w => a * w))).map (fun w => w ^ q)
      = (A.map (fun a => a ^ q)).flatMap (fun a => (B.map (fun w => w ^ q)).map (fun w => a * w)) := by
  intro A
  induction A with
  | nil => simp
  | cons a A ih =>
      simp only [List.flatMap_cons, List.map_append, List.map_cons, ih, List.map_map]
      congr 1
      apply List.map_congr_left
      intro w _
      simp [Function.comp, Nat.mul_pow]

/-- Word weights raised to q are the word weights of the alphabet raised to q. -/
theorem wordWeights_pow (A : List Nat) (q : Nat) :
    ∀ n, (wordWeights A n).map (fun w => w ^ q) = wordWeights (A.map (fun a => a ^ q)) n := by
  intro n
  induction n with
  | zero => simp [wordWeights]
  | succ n ih =>
      simp only [wordWeights]
      rw [map_pow_flatMap, ih]

theorem powSum_eq_lsum_map (q : Nat) : ∀ xs : List Nat, powSum q xs = lsum (xs.map (fun x => x ^ q)) := by
  intro xs
  induction xs with
  | nil => simp [powSum, lsum]
  | cons x xs ih => simp [powSum, lsum, ih]

/-- The counting form of (L): for any bucketing of the length-n words (gs flattens to the word
    weights in some order, here stated for gs whose concatenation is the word list),
    sum over buckets (bucket mass)^q >= (sum_a w_a^q)^n. -/
theorem lower_bound_L (A : List Nat) (q n : Nat) (hq : 1 ≤ q) (gs : List (List Nat))
    (hflat : gs.flatten = wordWeights A n) :
    (lsum (A.map (fun a => a ^ q))) ^ n ≤ bucketPow q gs := by
  have key : itemPow q gs = powSum q gs.flatten := by
    clear hflat
    induction gs with
    | nil => simp [itemPow, powSum]
    | cons g gs ih =>
        simp only [itemPow, List.flatten_cons]
        rw [ih, powSum_eq_lsum_map, powSum_eq_lsum_map, powSum_eq_lsum_map, List.map_append,
          lsum_append]
  have hP : powSum q gs.flatten = (lsum (A.map (fun a => a ^ q))) ^ n := by
    rw [hflat, powSum_eq_lsum_map, wordWeights_pow, word_total]
  rw [← hP, ← key]
  exact grouped_ge q hq gs

-- Non-vacuity: alphabet weights [1,2], n = 2, q = 2: (1+4)^2 = 25; words [1,2,2,4].
example : wordWeights [1, 2] 2 = [1, 2, 2, 4] := by decide
-- bucketing {1,2} | {2,4}: (3)^2 + (6)^2 = 45 >= 25; strict because of collisions.
example : bucketPow 2 [[1, 2], [2, 4]] = 45 := by decide
example : (lsum ([1, 2].map (fun a => a ^ 2))) ^ 2 = 25 := by decide

#print axioms lower_bound_L
