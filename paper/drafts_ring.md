# The ring |s| = √3: concentration of the root measure (DRAFT, 2027-01-02)

Course Homework IV.7 (first half). Script: `experiments/e547_ring_jensen.py`. Prior-art grep (course IV.4 "Where the mass
is", drafts_collision_locus, LOG "ring", "Jensen", "Erdős–Turán"): the ring was INFERENCE from data only; no proof
attempted. This note does not bear on the Collatz conjecture.

**Result (PROVED, paper; review pending).** Count roots with multiplicity, over all pruned pairs with total T
(the pair-weighted root measure μ_T on ℂ). For every δ ∈ (0, 1), μ_T({s : |s|/√3 ∉ (1 − δ, 1/(1 − δ))}) → 0 as
T → ∞, at rate O(δ^{−1}√(log T / T)). The arguments equidistribute as well (Erdős–Turán), apart from the same
exceptional fraction.
*Scope.* This is the multiset measure (each pair contributes its roots). It is not a statement about the set Z_T of
distinct points, which weights coincident roots (the atoms −1, −3, E1, …) once.

## 1. The normalized polynomial

Pruned pair: u ≠ v, equal length L and total T, a₁ ≠ b₁, a_L ≠ b_L. Put m = min(a_L, b_L), m′ = min(a₁, b₁).
D = W_u − W_v with W_u(x) = Σ_{i<L} 3^i x^{T − S_{i+1}}. The two i = L − 1 terms (3^{L−1}x⁰) cancel. The lowest
surviving power is x^m, from the i = L − 2 term of the word whose last letter is m (the other word has S_{L−1} < T − m),
so its coefficient is ±3^{L−2}. The highest power is x^{T − m′}, from the i = 0 term of the word with first letter m′,
coefficient ±1. Let Q = D/x^m, of degree n = T − m − m′, and P(z) = Q(√3 z) = Σ_k b_k z^k. Then |b₀| = 3^{L−2} and
|b_n| = 3^{n/2}.

## 2. Jensen count

**Lemma 1 (classical).** Let P have degree n, P(0) ≠ 0, leading coefficient b_n. For 0 < δ < 1 the number of zeros
outside the annulus 1 − δ < |z| < 1/(1 − δ) is at most (2/δ)·log(Σ|b_k| / √|b₀ b_n|).
*Proof.* Jensen: N(1 − δ)·log(1/(1 − δ)) ≤ ∫ log|P(e^{it})| dt/2π − log|b₀| ≤ log(Σ|b_k|/|b₀|), and log(1/(1−δ)) ≥ δ.
Apply the same to the reversed polynomial z^n P(1/z) (zeros 1/z, constant term b_n) for the outer region. Add, and use
log(M/|b₀|) + log(M/|b_n|) = 2 log(M/√|b₀ b_n|). ∎

## 3. The log ratio is a random-walk maximum

Each coefficient of P is a sum of at most two terms ±3^i(√3)^{T − S_{i+1} − m} (one from each word). Writing
X_j = S_j − 2j, the exponent of 3 in the term (i, word) minus the mean of the exponents of |b₀| and |b_n| is
E_i = −X_{i+1}/2 + X_L/4 + (m′ − m)/4. (Term exponent i + (T − S_{i+1} − m)/2, minus (L − 2 + n/2)/2, with
S_{i+1} = X_{i+1} + 2(i + 1) and X_L = T − 2L. e547 checks the resulting bound on every pair.) Hence

  log(Σ|b_k| / √|b₀ b_n|) ≤ log(2L) + log 3 · max_{i, word} |E_i| ≤ log(2T) + log 3 · [(3/4) max_{j ≤ L, word} |X_j| + (m + m′)/4].

## 4. Averaging over pairs

- A uniform composition of T is the same as i.i.d. fair cut indicators between the T unit steps; its letters are then
  geometric(½) with mean 2, so max_j |S_j − 2j| is O(√(T log T)) outside probability T^{−3} (Hoeffding on the cut
  counts plus a union bound). The end letters are O(log T) outside probability T^{−3}.
- Two independent uniform compositions have equal length with probability ≍ T^{−1/2}, and given that, first letters
  differ and last letters differ with probability bounded below. So conditioning on "pruned pair" costs a factor
  O(√T) on probabilities, and the bad event still has probability O(T^{−5/2}).
- On the good event, Lemma 1 bounds the off-annulus count by (2/δ)·O(√(T log T)), while n ≥ T − O(log T).
  Off the good event, the count is ≤ n ≤ T.
- The pair-weighted fraction is therefore O(δ^{−1}√(log T / T)) + O(T^{−5/2}). ∎

*Angles.* Erdős–Turán: the angular discrepancy of the zeros of P is ≤ C·√((1/n)·log(Σ|b_k|/√|b₀ b_n|)), so the same
bound gives equidistribution of arguments, at rate O((log T / T)^{1/4}).

## 5. Remarks

- The ring radius √3 comes from the mean letter 2 of a uniform composition: the terms 3^i x^{−S_{i+1}} are balanced
  exactly when |x|² = 3. Pairs with length L = αT, α ≠ ½, have their own ring near |x| = 3^{α/(1−…)}; they carry a
  vanishing share of pairs. (INFERENCE for the exact radius of off-centre lengths; not needed above.)
- This matches the mirror s ↔ 3/s, which fixes |s| = √3, but the proof does not use it.
- The data (course IV.4: 15–16 % of roots in 1.65 < |s| < 1.82 at T ≤ 15) are consistent with the slow rate √(log T/T).
- Open: the same for the set Z_T of distinct roots; and the second half of Homework IV.7 (connectedness of the closure
  of Z).

## 6. Checks (e547, T ≤ 14, all pruned pairs)

- The bound log(Σ|b_k|/√|b₀b_n|) ≤ log Σ 3^{E_i} and the exact end coefficients |q₀| = 3^{L−2}, |q_n| = 1 are asserted on
  every pair; the Jensen count bound of Lemma 1 holds on all 5,906,984 (pair, δ ∈ {0.1, 0.3}) checks, 0 violations (VERIFIED).
- Pair-averaged fraction of roots with |s|/ρ ∈ (0.9, 1/0.9):

  | T | ρ = √3 | ρ = 1 (wrong variant) | ρ = 3^{1/3} (wrong variant) |
  |---|---|---|---|
  | 8 | 0.212 | 0.300 | 0.147 |
  | 10 | 0.242 | 0.224 | 0.185 |
  | 12 | 0.277 | 0.181 | 0.201 |
  | 14 | 0.306 | 0.152 | 0.213 |

  The ρ = 1 band falls; the 3^{1/3} band rises slowly, but its window (1.298, 1.602) overlaps the √3 window
  (1.559, 1.925), so it is not a clean control. The convergence is slow, consistent with the √(log T / T) rate.
