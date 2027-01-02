# The ring |s| = √3: concentration of the root measure (DRAFT, 2027-01-02)

Course Homework IV.7 (first half). Script: `experiments/e547_ring_jensen.py`. Prior-art grep (course IV.4 "Where the mass
is", drafts_collision_locus, LOG "ring", "Jensen", "Erdős–Turán"): the ring was INFERENCE from data only; no proof
attempted. This note does not bear on the Collatz conjecture.

**Result (PROVED, paper; reviewed HOLDS WITH CAVEATS; a routine corollary of Hughes–Nikeghbali 2008 plus
Erdős–Turán).** Let μ_T be the average over pairs (u, v) in class 𝒫_T of (1/n)·Σ_{roots s of D/x^m} δ_s, roots with
multiplicity, the root s = 1 included (multiplicity 1 or 2 in the data; it changes μ_T by O(1/T)). Here 𝒫_T is either
(a) pairs with total exactly T, equal length, a₁ ≠ b₁, a_L ≠ b_L ("pruned" below), or (b) the course's class of
Def IV.4.1 (additionally m = m′ = 1); ordered or unordered. For every δ ∈ (0, 1),
μ_T({s : |s|/√3 ∉ (1 − δ, 1/(1 − δ))}) = O(δ^{−1}√(log T / T)), uniformly in δ. The same holds for total ≤ T
(pair counts grow like 4^T/√T) and for the alternative normalization Σ_pairs Σ_roots δ_s / Σ n. Arguments: every
pair outside an exceptional set of pairs of probability O(T^{−5/2}) has angular discrepancy O((log T / T)^{1/4}).
**CORRECTION (review):** the first statement did not fix μ_T, the class, or the treatment of s = 1, and called the
draft's class "pruned as in Def IV.4.1" (it is about 1.8 times larger; the theorem holds for both).
*Sources.* Lemma 1 is Hughes–Nikeghbali, Compositio Math. 144 (2008) 734–746, Thm 1 (same constant 2/δ); the angle
bound is Erdős–Turán, Ann. Math. 51 (1950) (constant improved by Ganelius 1954). The only new input here is that the
log-coefficient profile after rescaling by √3 is a random-walk bridge, so the log ratio is O(√T) = o(T).
*Scope.* This is the multiset measure (each pair contributes its roots). It is not a statement about the set Z_T of
distinct points, which weights coincident roots (the atoms −1, −3, E1, …) once.

## 1. The normalized polynomial

Pruned pair: u ≠ v, equal length L and total T, a₁ ≠ b₁, a_L ≠ b_L. Put m = min(a_L, b_L), m′ = min(a₁, b₁).
D = W_u − W_v with W_u(x) = Σ_{i<L} 3^i x^{T − S_{i+1}}. The two i = L − 1 terms (3^{L−1}x⁰) cancel. The lowest
surviving power is x^m, from the i = L − 2 term of the word whose last letter is m (the other word has S_{L−1} < T − m),
so its coefficient is ±3^{L−2}. The highest power is x^{T − m′}, from the i = 0 term of the word with first letter m′,
coefficient ±1. No cancellation is possible: within a word the exponents are distinct, and the other word's
exponents are ≥ b_L > m at the bottom and ≤ T − max(a₁, b₁) < T − m′ at the top (review; exact check T ≤ 12, 0
violations). Also n ≥ 1, since D(1) = 0. Let Q = D/x^m, of degree n = T − m − m′, and P(z) = Q(√3 z) = Σ_k b_k z^k. Then |b₀| = 3^{L−2} and
|b_n| = 3^{n/2}.

## 2. Jensen count

**Lemma 1 (SOURCED: Hughes–Nikeghbali 2008, Thm 1).** Let P have degree n, P(0) ≠ 0, leading coefficient b_n. For 0 < δ < 1 the number of zeros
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

- A uniform composition of T is the same as a uniform subset of cut points in {1, …, T − 1}, i.e. i.i.d. fair cut
  indicators. Let N(p) ~ Bin(p, ½) count the cuts in {1, …, p}. The index is the part count j, so use the inverse
  relation: S_j > 2j + t iff N(2j + t) < j (Hoeffding: ≤ exp(−t²/(2(2j + t))); impossible if 2j + t ≥ T), and
  S_j < 2j − t iff N(2j − t) ≥ j. With t = C√(T log T) and a union bound over j ≤ T, max_j |S_j − 2j| ≤ t outside
  probability T^{−3}. The end letters satisfy P(a₁ > k) = P(a_L > k) = 2^{−k}.
- Two independent uniform compositions have equal length with probability ≍ T^{−1/2}, (Σ_L C(T−1, L−1)² = C(2T−2, T−1) ~ 4^{T−1}/√(πT)), and for L ∈ [T/3, 2T/3] the first and last letters differ
  with probability bounded below (outside that range the length itself is exponentially unlikely). Exact counts:
  2·#pruned·√T/4^{T−1} = 0.2165 … 0.2426 for T = 3 … 12. So conditioning on "pruned pair" costs a factor
  O(√T) on probabilities, and the bad event still has probability O(T^{−5/2}).
- On the good event, Lemma 1 bounds the off-annulus count by (2/δ)·O(√(T log T)), while n ≥ T − O(log T).
  Off the good event, the count is ≤ n ≤ T.
- The pair-weighted fraction is therefore O(δ^{−1}√(log T / T)) + O(T^{−5/2}). ∎

*Angles.* Erdős–Turán: |N(α, β)/n − (β − α)/2π| ≤ 16·√((1/n)·log(Σ|b_k|/√|b₀ b_n|)), so every pair in the good event
has angular discrepancy O((log T / T)^{1/4}).

*Rate (review, INFERENCE from Monte Carlo, T = 25 … 800).* The log ratio J is Θ(√T) with no log (mean J/√T 0.71 → 0.54),
so the log in the rate can be removed (e.g. a maximal inequality for sampling without replacement, given L), giving
O(δ^{−1}T^{−1/2}), the limit of the Jensen method. The true off-annulus fraction looks like ≈ 0.4/(δ²T), as the
Newton-polygon / concave-majorant picture of a Brownian bridge suggests (Hadamard–Ostrowski; Kabluchko–Zaporozhets,
Ann. Probab. 2014).

## 5. Remarks

- The ring radius √3 comes from the mean letter 2 of a uniform composition: the terms 3^i x^{−S_{i+1}} are balanced
  exactly when |x|² = 3. Pairs with length L have geometric-mean root radius exactly 3^{(L−2)/n} (from |q₀| = 3^{L−2},
  |q_n| = 1), so length L = αT gives a ring at 3^α; the same proof with ρ = 3^{(L−2)/n} makes this PROVED (paper)-able
  (review, VERIFIED at T = 300: median log₃|s| = 0.296, 0.499, 0.700 for α = 0.3, 0.5, 0.7). These lengths carry a
  vanishing share of pairs. **CORRECTION (review):** the first version wrote a garbled radius "3^{α/(1−…)}".
- This matches the mirror s ↔ 3/s, which fixes |s| = √3, but the proof does not use it.
- **CORRECTION (review):** the first version said the course IV.4 data (15–16 % of roots in 1.65 < |s| < 1.82) were
  consistent with this theorem. They are not evidence for it: e508 counts roots of *distinct* normalized polynomials
  first appearing at total T, with (x − 1) divided out. That measure is neither μ_T nor Z_T, and the multiplicity of the
  map pair ↦ D is probably e^{O(√T)}, so the theorem does not transfer to it. At T ≤ 15 and δ = 0.1 we are also
  pre-asymptotic (T < 1/δ²).
- Open: the same for the set Z_T (and for the e508 measure) of distinct roots; and the second half of Homework IV.7 (connectedness of the closure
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
  (1.559, 1.925), so it is not a clean control. **CORRECTION (review):** these checks do not test the theorem: at
  T ≤ 14 and δ = 0.1 the Jensen bound is ≥ 1, i.e. vacuous (it first drops below 1 near T ≈ 100–200). Only Lemma 1
  and the identities are really checked here. The controls are replaced below by non-overlapping ones.

**Control result (e547 rerun, T ≤ 13).** The non-overlapping controls ρ = 3^{1/4} and 3^{3/4} (equal fractions, as the
mirror s ↦ 3/s predicts) still **grow** at these T: 0.1319 → 0.1383 from T = 10 to 13, against 0.2423 → 0.2914 for √3.
So the pre-registered "controls must not grow" criterion FAILS at T ≤ 13: the exhaustive range is pre-asymptotic (mass
is still leaving the unit circle, where the atoms −1, −3 sit). Recorded as failed, not reinterpreted.

**Large-T test (e549, Monte Carlo, 150 uniform pruned pairs per T, seed 7; root-product check ≤ 2.5e−15).**
Pre-registered: the √3 band grows and the three control bands decrease from T = 60 to 240. PASS.

| T | ρ = 1 | ρ = 3^{1/4} | ρ = √3 | ρ = 3^{3/4} |
|---|---|---|---|---|
| 30 | 0.069 | 0.109 | 0.462 | 0.135 |
| 60 | 0.034 | 0.066 | 0.620 | 0.072 |
| 120 | 0.017 | 0.036 | 0.753 | 0.050 |
| 240 | 0.009 | 0.022 | 0.853 | 0.024 |

The ρ = 1 band halves each time T doubles, consistent with the reviewer's ≈ 1/T rate (INFERENCE).

## Review (fresh referee, 2027-01-02): HOLDS WITH CAVEATS, no step FAILS

§1 HOLDS (exact check T ≤ 12); Lemma 1 HOLDS (SOURCED, Hughes–Nikeghbali 2008); §3 HOLDS (recomputed, exact check);
§4 HOLDS WITH CAVEATS (inverse relation, length window and μ_T definition now written out); Erdős–Turán HOLDS; §5
off-centre radius FAILED as written (fixed: 3^α, PROVED-able), §5 data remark FAILED as evidence (fixed, CORRECTION);
§6 checks do not test the theorem at T ≤ 14 (fixed, CORRECTION, e549 added). Novelty: a routine corollary of published
results; new input only J = O(√T). In-repo: upgrades the ring from INFERENCE to PROVED (paper) for μ_T only.
