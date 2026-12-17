# Transplanting the template to Collatz

Labels: **VERIFIED** (checked in code, Lean, or computation here), **SOURCED** (cited), **INFERENCE**,
**SPECULATION**. Experiments are in `experiments/` (see its README). Lean is in `experiments/lean/BasinDeficit.lean`.
Notation: Terras map T(n) = n/2 (n even), (3n+1)/2 (n odd); E(x) = #{n ≤ x : n does not reach 1}.
**Nothing here proves anything about Collatz beyond the stated lemmas.**

## 0. Summary of the slot-by-slot verdict

| Slot | RH proof | Best Collatz candidate | Status |
|---|---|---|---|
| 1 Positivity → one-sided bound | Λ(n)(1−χ_d(n)) ≥ 0, Landau, explicit formula | **E(x)** and the basin counts π_C(x). One bad orbit ⇒ E(x) ≥ x^{0.84} (Krasikov–Lagarias). So an upper bound E(x) ≪ x^{0.84−δ} implies Collatz | **Transfers** (§1). Elementary version formalized |
| 2 Integral object | jets of theta lifts, Gram determinants | (a) N_L = 3^k n₀ + c_v = 2^L·T^L(n₀); (b) cycle equation n₀(2^L − 3^k) = c_v | Exists, but sees *one* orbit, not the statistic E(x) |
| 3 Divisibility, local gains | p^{Σ(a/p^h − w)⁺} at every inert p | only **one prime**: 2^L ∥ N_L (and 3-adic structure) | Degenerate: one place, not many |
| 4 Independent size | Gaussian integrals, periods, mass formula; main terms cancel | **none**: the size of N_L *is* the unknown orbit value | **Fails** (§3). This is the first failure point |
| 5 Amplification | m lifts, gains add, cost paid once | cycle repetition: exact, gains nothing; the backward tree (x^{0.84} members) is a candidate | Unknown (§6) |
| 6 Optimization | m ≈ √x ⇒ 1/2 | — | — |

**Single most important missing ingredient (INFERENCE):** slot 4, an *independent* archimedean evaluation
of the integral object, accurate to the linear term, whose main term matches the statistic's expected
value. In the RH proof, the Chowla–Selberg period links the size side to L′/L(1, χ_d) on the prime side. For
Collatz no formula computes the size of 2^L·T^L(n₀), or of anything built from many orbits, other than
running the orbit.

## 1. The "explicit formula" question (the key gap)

**Question.** Is there a quantity in which a single bad orbit forces a detectable signal?

**Answer: yes, the exceptional/basin counting function.**
- *Signal theorem (SOURCED: Krasikov & Lagarias, Acta Arith. 109 (2003), arXiv:math/0205002).* For every
  a ≢ 0 (mod 3), π_a(x) = #{n ≤ x : a ∈ orbit(n)} ≥ x^{0.84} for x ≥ x₀(a). A nontrivial cycle or divergent
  orbit contains such an a (any element reached by an odd step is ≢ 0 mod 3). So **Collatz false ⇒
  E(x) ≥ x^{0.84} for large x**.
- *Landau form (INFERENCE, elementary).* D_E(s) = Σ_{n∈E} n^{−s} has nonnegative coefficients. By Landau it is
  singular at its real abscissa σ_E. Collatz ⇔ D_E ≡ 0 ⇔ σ_E < 0.84. This is the precise analogue of "an
  upper bound on a positive statistic excludes zeros right of β".
- *Formalized, weak signal (VERIFIED in Lean, `BasinDeficit.lean`).* `le_E_of_bad`: one bad a ⇒
  E(2^j a) ≥ j + 1. `collatz_of_E_small`: if every a ≥ 1 has some j with E(2^j a) ≤ j, then every n ≥ 1 reaches 1.
  `E_eq_zero_of_collatz` gives the converse. Axioms: propext, Classical.choice, Quot.sound.
- *Amplitude (VERIFIED numerically, Exp. 3).*
  - Every planted cycle in 3x+d (d = −1, 5, 7, …, 25; 41 cycles) has a basin growing with exponent 1.00 ± 0.02
    between 2^16 and 2^24, i.e. **positive density**.
  - The 3x+1 trees π_a(x) grow linearly too, with a·density ∈ [1.3, 14.4] for a ∈ {5, …, 10007}.
  - Across cycles of 3x+d, density ≈ min^{−0.5}.
  - So the true signal of a bad orbit of size m is plausibly ≈ c·x/m^α: a *linear* term with a small amplitude.
    Compare an off-line zero ρ, which contributes x^β/|ρ|: linear-power growth, amplitude suppressed by the
    height. INFERENCE: the analogy is close. A Collatz counterexample with minimum > 2^{68} would show up in
    E(x) only for x far beyond computation, exactly as a high zero shows up only at large x.
- *Average statistics are blind (VERIFIED, Exp. 3d).*
  - The map n mod 2^L ↦ (first L parities) is a bijection for every odd d (checked for d = 1, −1, 5). So all
    parity-vector and stopping-time densities (Terras, Everett, Korec, Allouche) are **identical** for 3x+1 and
    3x−1, although 3x−1 has three cycles with basins of density ≈ 1/3 each.
  - Tao's statistic (Syracuse iterates mod 3^r) for 3x−1 equals the mirror image of 3x+1's, up to sampling
    noise: TV = 0.0085 vs a noise floor of 0.0076.
  - INFERENCE: statistics computed from finitely many steps of random large orbits cannot detect cycles. E(x)
    can, because it is defined by *eventual* behaviour.

**Where the analogy breaks (INFERENCE).** For ζ, the statistic ψ(x) − x has an *exact* expansion over zeros
and a priori control (PNT error terms). For Collatz:
1. E(x) has no exact formula. There is only the one-sided inequality E ≥ (basin of a bad orbit).
2. Not even E(x) = o(x) is known. To my knowledge it is open whether the set of n reaching 1 has density 1:
   Tao (2019) proves almost all orbits attain almost bounded values, which is weaker than reaching 1. I did not
   re-check this against a survey.
3. E(x) has no Euler product and no analytic continuation, so the Landau step is merely *available*; it does no
   work until someone bounds E(x).

## 2. One-sidedness: which Collatz statement is an upper bound?

- E(x) ≤ x^{0.84−δ} (§1). This is the template-shaped target.
- Along an orbit: divergence of n₀ needs the parity sequence to be **1-heavy** (odd density ≥ θ = log 2/log 3 ≈
  0.6309 in the liminf sense), since T^L(n₀) ≈ n₀·3^k/2^L·∏(1 + 1/(3nᵢ)). An upper bound "odd density < θ − δ
  eventually" excludes divergence. Cycles need 2^L > 3^k exactly (1-light).
- **Sign is essential (VERIFIED, Lean `Tz_neg`, `neg_of_heavy_cycle_eq`).**
  - T_{3,1}(−n) = −T_{3,−1}(n): 3x+1 on ℤ is conjugate to 3x−1, which has nontrivial cycles (5 → 7 → 10, and
    one of length 11 through 17). Any argument invariant under n ↦ −n cannot prove Collatz. That includes every
    statement about |n|_∞ and every |n|_p.
  - In the cycle equation n₀(2^L − 3^k) = c_v with c_v > 0, a 1-heavy period forces n₀ < 0. Exp. 1 confirms:
    the 1-heavy periodic patterns 1, 110 and 1110 have 2-adic values −1, −5 and −19/11.
  - So **the "critical line" of Collatz is the sign of 2^L − 3^k**, i.e. odd density θ. Positivity of n is
    the one-sided input. This is the closest analogue of "zeros come in pairs ρ, 1−ρ; show none on one side".

## 3. Divergence as a 2-adic rationality problem: the squeeze leaks

*Setup (SOURCED: Lagarias 1985; Bernstein–Lagarias 1996).* The parity map Φ: ℤ₂ → ℤ₂ is a measure-preserving
bijection. The periodicity conjecture says Φ(ℚ ∩ ℤ₂) = ℚ ∩ ℤ₂. Inversely, n₀ = −Σ_i 2^{d_i}/3^{i+1} in ℤ₂, where
d_i are the positions of the odd steps. A divergent n₀ is a positive integer with a non-periodic 1-heavy parity
sequence.

*Squeeze (VERIFIED algebra).* N_L := 3^k n₀ + c_v is divisible by 2^L, and N_L = 2^L·T^L(n₀). Chebyshev's
inequality then reads 2^L ≤ N_L, i.e. T^L(n₀) ≥ 1: **tautological**. The divisibility *defines* the next orbit
value, and the size is that same value. The RH proof had divisibility and size coming from different formulas
(slots 3 and 4). Here they come from one formula, so the squeeze has no content without an independent bound on
T^L(n₀).

*Exp. 1 (VERIFIED).* Slack S_L = L − log₂ r_L, where r_L is the implied start mod 2^L:
- random 1-heavy, critical Sturmian, and periodic sequences: mean S_L ≈ 1.44 ≈ 1/ln 2, with no growth to
  L = 3000. They behave like random 2-adic integers.
- adversarial (smallest start with a 1-heavy prefix of length L, from exhaustive search to 2^34):
  log₂ n_min grows linearly in L. L/log₂ n_min rises from 9 to 16.3 over the range, approaching the
  counting-heuristic value 1/(1 − h(θ)) = 19.98, where h(θ) = 0.95 is the binary entropy at θ.

**Interpretation (INFERENCE).** The 2-adic constraints are a *measure*: 1-heavy prefixes of length L occupy a
2^{−0.05L} fraction of ℤ/2^L. The squeeze therefore "leaks" at **(1 − h(θ)) ≈ 0.05 bits per step**, and this
leak is entropic, not Baker-type. A single integer needs slope 1, while counting predicts slope 0.95 for the
best *changing* start. Excluding a *fixed* integer needs deterministic information: the measure statement can
never exclude a single point. That is exactly the "every orbit vs average" gap.

*p-adic vs archimedean (INFERENCE).* Yu's p-adic linear forms in logs bound v₂(3^k − 2^L·u)-type quantities.
For divergence the relevant 2-adic quantity is v₂(N_L) = L exactly, which needs no bound. The missing piece is
archimedean (the size of N_L). A 3-adic squeeze runs into the same tautology with the roles of 2 and 3 swapped.

## 4. Cycles: why Baker plus verification gives lower bounds only

*Pipeline reproduced (VERIFIED, Exp. 2).*
1. The cycle equation n₀(2^L − q^k) = d·Σ q^{k−1−i}2^{A_i}, solved exhaustively for L ≤ 18, finds exactly the
   known cycles: 3x+1 {1,2}, and on negatives −1, −5, −17; 3x−1 {1}, {5,7,10}, {17,…}; 5x+1 {1}, {13}, {17};
   3x+5's seven cycles.
2. Inequality (A): 0 < L ln 2 − k ln 3 ≤ k ln(1 + 1/(3m)), with m the minimum odd element.
3. Verification: all n < 2^34 reach 1 (my C run), so m ≥ 2^34.
4. Continued fractions of log₂ 3 ([1;1,1,2,2,3,1,5,2,23,2,2,1,1,55,…]) give:

   | Verified bound M | Smallest admissible cycle |
   |---|---|
   | 2^34 | k ≥ 190,537, L ≥ 301,994 |
   | 2^40 | L ≥ 17,087,915 (= Eliahou 1993) |
   | 2^68 | L ≥ 114,208,327,604 |

   The 2^68 figure agrees with the number I recall from Hercher (2023); I did not re-check it against the paper.
5. The true linear form Λ_k = min over L of (L ln 2 − k ln 3 > 0), for k ≤ 3·10⁷, gives the cap
   m ≤ k/(3Λ_k), with record caps at convergent denominators (10^{14.5} at k = 10,781,274).
6. 1-cycles (Steiner): (2^L − 3^k) | (3^k − 2^k) holds only for k = 1 (checked k ≤ 3000).

*Why there is no nonexistence proof (INFERENCE).*
- Both constraints push k *up*. Verification (m ≥ M) requires k/(3Λ_k) ≥ M. Baker gives Λ_k ≥ k^{−C}, so
  k ≥ (3M)^{1/(C+1)}. Nothing bounds k from above.
- A contradiction would need m ≤ g(k) < M(k) with M growing with k, i.e. infinite verification.
- In template terms: slots 2–4 exist (integral object: c_v; divisibility: D | c_v; size: c_v vs D·m). But
  - the size bound is an inequality, not a computation to the linear term, and
  - **there is no amplification**. The k rotations give equivalent divisibilities: 2^{a_i}c_{i+1} = 3c_i + D, so
    D | c_i ⇔ D | c_{i+1}. Repeating the cycle multiplies (L, k) and Λ by the same factor.
- *Leak* (SOURCED: Steiner 1977 m=1; Simons–de Weger 2005 m ≤ 68; Hercher 2023 m ≤ 91): in m-block cycles each
  block adds a variable to the linear form, so Baker-type losses grow with m. This confirms the expected
  failure mode for cycles. For divergence the loss is the entropy of §3 instead.

## 5. Conway: what is specific to 3n+1?

Generalized Collatz maps are undecidable (Conway 1972; SOURCED). Within the one-parameter family 3x+d (Exp. 3),
every d tested except d = 1 has extra positive cycles: d = −1, 5, 7, 11, 13, 17, 19, 23, 25 give 3, 6, 2, 3, 10,
3, 2, 4, 8 cycles (all cycles entered by some n ≤ 2^24). Lagarias (SOURCED): integer cycles of 3x+d correspond to rational cycles of 3x+1 with
denominator dividing d. So what is specific to d = 1 is:
1. **Denominator 1.** The cycle value c_v/(2^L − 3^k) must be an integer, not merely have denominator | d. A
   proof must show 2^L − 3^k almost never divides c_v. This is a statement about the *arithmetic* of 2^L − 3^k
   (its large prime factors), not about dynamics.
2. **Sign.** By `Tz_neg`, 3x+1 and 3x−1 are the same map on ℤ. Collatz is the statement about the positive
   half. Any proof must break for 3x−1 on positives (equivalently, for 3x+1 on negatives).
3. **No other structural feature was found.** Parity statistics, drift (both −0.288 per Syracuse step vs
   log(3/4) = −0.2877) and Tao's 3-adic statistic are d-independent up to symmetry (VERIFIED, Exp. 3).

## 6. What could play the theta-lift tower? (amplification)

INFERENCE / SPECULATION. The tower works because *distinct* objects (lifts with different twists) carry the
*same* gain while their costs are controlled individually. Candidates for Collatz:
- **Repetition of a cycle:** exact, so zero gain (VERIFIED algebra above). Rejected.
- **Composition of affine maps:** T^L(n) = (3^k n + c)/2^L, so 2-adic valuations add and archimedean factors
  multiply. This is formally the "gains add, size multiplies" structure, but it is the orbit itself, so it
  inherits slot 4's failure. Rejected.
- **The backward tree of a bad orbit (SPECULATION, most promising):** if a bad orbit O exists, ≥ x^{0.84}
  starting points n ≤ x merge into it, each giving 3^{k_n}n + c_n = 2^{L_n}o_n with o_n ∈ O. These are *many
  distinct* integral relations sharing the same tail. Their number grows with x (a rank parameter, like the
  ranks r ≈ x⁵), and they would have to be "integral but too small" collectively. No construction exists, and
  it collapses back to bounding E(x) (Attack 1). The first unknown is a lattice whose covolume can be computed
  independently of the tree.
- **Field tower analogue:** Alpöge's cyclotomic tower replaced F_{qⁿ}/F_q. For Collatz the analogous object is
  the tower ℤ/2^L (or ℤ/3^L): Terras's uniformity at level 2^L and Tao's decay at level 3^L. These already
  exist and give only density results. No new idea here.

## 7. Related structure

- **Terras (VERIFIED, Exp. 3d):** parity vectors are exactly uniform mod 2^L, for every odd d. This is the
  reason parity statistics are d-blind.
- **Tao (SOURCED, 2019, arXiv:1909.03562):** Fourier decay of the Syracuse random variable mod 3^n. It gives
  "almost all" (logarithmic density) results. Exp. 3 shows its coarse residues are non-uniform (TV 0.35 from
  uniform mod 27) and mirror-symmetric between 3x±1.
- **Furstenberg ×2×3 / Rudolph (SOURCED, recalled):** rigidity of invariant sets and positive-entropy measures for
  the commuting maps ×2, ×3 on ℝ/ℤ. Collatz's "+1" breaks commutativity, and the rigidity statements are about
  closed invariant sets / measures, i.e. again averages. INFERENCE: a measure-rigidity theorem might constrain
  the 2-adic/3-adic joint distribution of a divergent orbit's *empirical measures*. It cannot see a single orbit
  unless the orbit's empirical measure is forced to be a non-generic invariant measure. Not pursued.
- **Mahler's 3/2 problem (SOURCED, recalled: Flatto–Lagarias–Pollington):** whether some ξ > 0 has
  {ξ(3/2)ⁿ} ∈ [0, 1/2) for all n. Same carries and same status: measure-zero / counting results only.
  INFERENCE: it is a "Collatz without the +1 but with a fractional-part constraint". It shares the slot-4 failure.
- **F₂[x] analogue (SOURCED: Hicks–Mullen–Yucas–Zavislak 2008; VERIFIED Exp. 4):** see §8.

## 8. The polynomial/integer dictionary

Map: f ↦ f/x if x | f, else ((x+1)f + 1)/x. Exp. 4 (VERIFIED, all f with deg ≤ 14):
- every f reaches 1;
- worst stopping time ≈ 3·deg (14 → 43), consistent with the published O(deg^{1.5}) bound;
- 0 violations of the exact degree formula;
- longest run of odd steps = deg;
- the only odd fixed point is f = 1.
Multipliers of degree ≥ 2 (x²+x+1, x²+1, x³+x+1) have dozens of nontrivial cycles, consistent with Nichols.

**Exactly which properties the proof uses:**
1. **P1 (exact, non-expanding size).** deg((x+1)f + 1) − deg x = deg f: odd steps preserve degree, even steps
   lower it by 1. There are no carries, so size is tracked *exactly and worst-case*, not on average.
2. **P2 (finite balls).** {deg ≤ D} is finite, so a degree-nonincreasing orbit is eventually periodic.
3. **P3 (rationality of periodic patterns).** A periodic orbit at constant degree is all-odd. The all-odd
   x-adic fixed point solves (x+1)f + 1 = xf, i.e. f = 1 (char 2: −1 = 1).

**Integer substitutes:**

| Property | ℤ | Substitute in the RH-proof style? |
|---|---|---|
| P2 | Holds ({n ≤ B} is finite) | not needed |
| P3 | Holds: periodic parity ⇔ 2-adic rational, and 1-heavy periodic ⇒ **negative** (Lean `neg_of_heavy_cycle_eq`). The F₂[x] fact "the all-odd point is 1" becomes, over ℤ, "the all-odd point is −1, excluded by sign" | **already present**: this is where positivity enters |
| P1 | **Fails.** \|3\|_∞ ≠ \|2\|_∞: odd steps expand by 3/2 and only the *average* step contracts (drift log(3/4)). In F₂[x], \|x+1\|_∞ = \|x\|_∞, so every step is non-expanding | Needs an **amortized size**: a height-like function H(n) mixing archimedean and 2-/3-adic data with H(T(n)) ≤ H(n) + o(1) on every orbit. That is an "every-orbit Lyapunov function", essentially equivalent to the conjecture. The RH proof's analogue was computing the size of a huge composite object exactly (Gaussian norms plus periods) instead of controlling each step |

INFERENCE: the RH proof transferred Stepanov's *multiplicity* (missing over ℤ) via a long chain of lifts, and
F_q-*finiteness* via the cyclotomic tower. For Collatz, P2 and P3 already transfer. The single non-transferring
property is P1, the worst-case non-expansion. The RH proof offers no template for P1: its size control was
always about one global object, never about each step of a dynamical system. To use the RH template, one would
have to replace "every step contracts" by "a global integral object built from all orbits up to x has
computable size". §1 says that object should encode E(x).

## 9. New bridge (Exp. 5): cycles as point counting mod D, i.e. a circle method on ℤ/D

For each (L, k) with 3^k < 2^L, cycles are solutions of c_v ≡ 0 (mod D = 2^L − 3^k), so

  N₀(L,k) = (1/D)·Σ_t S(t),  where S(t) = Σ_v e(t·c_v/D)

(VERIFIED identity; `experiments/e5_cycle_fourier.py`, all admissible pairs with L ≤ 24).

**Findings (VERIFIED numerically):**
- The only solutions are at L = 2k with n₀ = 1, i.e. the trivial cycle repeated.
- The c_v are almost distinct mod D (collision ratio 1.03–1.3).
- **Generic frequencies cancel at exactly square-root strength:** mean |S(t)|/√C = 0.59–0.82.
- **The resonances are exactly the ⟨2,3⟩-orbit of ±1:** every one of the top-8 |S(t)| (up to 256·√C) has
  t ≡ ±2^{−a}3^{−i} (mod D). Random t are at multiplicative "height" ~10³–10⁴ from that orbit. Small
  integers t are not resonant.
- **The square-root barrier:** bounding each term (triangle inequality) gives N₀ ≤ C/D + ~0.6√C (≈ 600 at
  L = 24), while random phases across t would give N₀ ≈ C/D ± √(C/D) ≈ 0.1–0.6, consistent with N₀ = 0.

**Reformulation (INFERENCE).** Collatz cycles of length L reduce to a circle-method problem on ℤ/D:
- **major arcs** = the ⟨2,3⟩-orbit of ±1, of size ≤ 2Lk. Their structure is explicit, because
  2^L ≡ 3^k (mod D) makes the phases e(2^a3^i·c_v/D) wrap around; this should allow exact evaluation;
- **minor arcs** = everything else, already at square-root size.
- The missing step is the RH-proof one: *one-sided*. N₀ ≥ 0 is a nonnegative count, so an **upper-bound
  sieve / Beurling–Selberg majorant whose Fourier support lies on the major arcs** would bound N₀ using
  major-arc information only, with minor-arc phases never needed.
- First unknown (SPECULATION, next experiment): can such a majorant be built on ℤ/D with total mass < 1 on
  the set {c_v}? If C/D ≈ 2^{−0.05L} and the major arcs are only ~L² frequencies, the dimension count is
  not obviously hopeless.

**Update (same day; see `paper/LOG.md`).**
- **Prior work (SOURCED):** Tao's blog post of 25 Aug 2011 treats this exact setup, the sums mod 2^a − 3^k, with
  Littlewood–Offord, Riesz-product and Bohr-set methods. It gets equidistribution but not exclusion of 0.
  The bridge is therefore *not new*. What follows is a refinement.
- **Exact major-arc identity (VERIFIED numerically, elementary proof).**

      S(q⁻¹) = Σ_v e(c_v/(qD))·e(j_v/q),   j_v ≡ −c_v·D⁻¹ (mod q),   for q = 2^a3^i.

  The resonances are q⁻¹ for small q (18, 27, 54, 162, …), and the peak q tracks the typical real size of
  n₀ = c_v/D. So the major arcs encode the archimedean size of n₀. The "size" side and the "Fourier" side are
  one object.
- **Majorant caveat (INFERENCE):** a nonnegative majorant with spectrum Ω has main term ≥ C/(1+2|Ω|). It can
  only win through non-random placement of {c_v} relative to Ω. That is tested in Exp 6.
- **Critique accepted:**
  - square-root noise cannot certify a count of exactly 0;
  - the target is "N₀ = trivial contribution" (shapes (2m, m));
  - convergent shapes need separate treatment;
  - L ≤ 24 is structural evidence only.
