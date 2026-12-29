# Finite-field / cycle lens vs the 3-adic (Tao) lens: toward a dictionary (started 2026-12-29)

Grind programme: each iteration is one experiment or proof step, with a step back every third. Nothing here proves the Collatz conjecture. Labels as in ROADMAP.md.

## 1. The exact bridge (iteration 1, e449)

**Setting.** A parity word v of the map x ↦ x/2, (3x + d)/2 has length L, k odd steps, first step odd. Put c_v = Σ 3^{k−1−i} 2^{j_i}, D = 2^L − 3^k, and let x_v = c_v/D be the word's rational periodic point (Lagarias). Since D ≡ 2^L (mod 3) is a 3-adic unit, x_v ∈ ℤ₃.

**Lemma B1 (PROVED, elementary).** Let m_v = c_v·|D|⁻¹ mod 3^k ∈ [0, 3^k). Then v gives an integer cycle of T_d (d = sign D) iff m_v = c_v/|D| as rationals.
- *Proof.* If |D| divides c_v, then n = c_v/|D| is a positive integer below 3^k (n ≤ c_v/|D| ≪ 3^k), so n = m_v. Conversely, if m_v = c_v/|D|, then c_v/|D| is an integer.
- Checks: 16,777,214 words, L ≤ 24, 0 violations; 65 cycle words, all found. Wrong variant (D⁻¹ in place of |D|⁻¹): fails on 53/53 of the d = −1 cycle words.
- So the finite-field condition |D| divides c_v and the 3-adic condition "the Syracuse residue equals the real value" are one condition. Its three faces:
  - D-adic: D divides c_v;
  - 3-adic: the residue m_v;
  - archimedean: the real number c_v/|D|.

**Lemma B2 (PROVED, standard; Tao's mechanism).** If an integer n′ has parity word v under T_d, then T_d^L(n′) = (3^k n′ + d·c_v)/2^L ≡ m_v (mod 3^k), independently of n′. So m_v is the Syracuse residue of the word: the value mod 3^k of every endpoint of every integer orbit segment along v.

**Observation B3 (VERIFIED, then explained).**
- *The effect.* Over all words of a shape, the small values of m_v (m_v < 3^k·t) are depleted on 3n + 1 shapes and enriched on 3n − 1 shapes.
  - At t = 1/W: 0 words on every +1 shape with L = 15..24 (about 1 expected), against 4–12× on −1 shapes.
  - At t = W^{−0.8}: 0–0.2× on +1, 1.3–2.8× on −1.
- *Not a correlation with the target.* The near-cycle count |m_v − c_v/|D|| < X matches a shuffled null exactly, so the effect is entirely the small-m law.
- *The explanation (by B2).* On −1 shapes the small m_v are the elements of the actual 3n − 1 cycles {1}, {5, 7, 10} and {17, 25, 37, 55, 82, 41, 61, 91, 136, 68, 34}.
  - This holds even on shapes with no exact cycle word: (23, 15) has m_v ∈ {1, 5, 7, 10, 25, 34, …}. Any word whose letters run along a cycle segment ends at a cycle element.
  - On +1 shapes the only small integer orbits fall into 1–2–1, whose words (2r, r) are far from the critical line, so small m_v are rare.
- So the statistic is sign-sensitive because it sees real integer orbit segments. That is the size–digit link of pointwise_plan.md filter 3, appearing exactly where B1 says it must. It is not new information about 3n + 1: it is "3n − 1 has small cycles" seen through the Syracuse residue.

**Reading (INFERENCE).** The two lenses are not dual in a deep sense; they are the same count read at two primes. The finite field sees c_v mod p for p dividing D; Tao's lens sees c_v·2^{−L} mod 3^k; the cycle condition ties both to the real size. What can differ is which side's equidistribution theory is stronger at which scale.

## 2. The mean-letter axis: one variable, four regimes (iteration 2, e450, e450b, e450c)

**The common variable.** The words of shape (L, k) have mean letter μ = L/k. Their Syracuse residues c_v mod 3^k (equivalently m_v, a unit multiple) are thrown into 3^k bins. The θ-model of the repo is the canonical version: geometric letters, mean μ = 1/(1 − θ). Fixed-shape words are the microcanonical version: the geometric law conditioned on the total, uniform on the shape for any θ.

**Thresholds (exact).**
- μ = log₂3 = 1.58496: zero drift. Cycles sit exactly here (2^L ≈ 3^k); divergent orbits need μ < log₂3 forever.
- μ_c = 1.64179, where μ·H₂(1/μ) = log₂3, i.e. W = C(L−1, k−1) ≈ 3^k: the counting (Shannon) threshold. In the canonical model this is θ_S ≈ 0.391, the entropy dimension-1 point of Y_θ.
- μ = 2, i.e. θ = ½, where A₂(μ) = 3/(2μ − 1) = 1: the L² (Rényi-2) threshold. Collatz's typical orbit sits exactly here.

**Data (VERIFIED, k = 11, exact DP mod 3^k).**
- *Below μ_c the residues are random throws.* Q/Q_null = 1.05 and coverage 0.0164 against the null 0.0168 at μ = 1.455. Q/Q_null = 1.14 at μ = 1.545. Words land almost injectively.
- *Above μ_c coverage saturates at exactly 2/3.* c_v ≡ 2^{j_{k−1}} ≢ 0 (mod 3) (PROVED, trivial), so only 2·3^{k−1} residues are admissible. All of them are filled by μ ≈ 2.3.
- *The excess collision mass rises to Q/Q_null ≈ 2.*
- *Wrong variant* (c ← 3c + 1, no powers of 2): Q/Q_null = 6·10⁴.
- *Criticality at μ = 2 matches θ = ½ (VERIFIED).*
  - The fixed-shape Q′_k (admissible-normalized) at L = 2k grows linearly: 1.735 → 2.143 for k = 5..12, increments 0.055–0.062.
  - Q_m of the canonical Syracuse variable at θ = ½ also grows linearly: 1.667 → 6.334 for m = 1..11, increment ≈ 0.467. This matches the banked LEAN result that Q_n → ∞ at θ = ½.
  - At μ = 2.25 and 2.5 Q′_k stays bounded (1.3–1.6), as A₂ < 1 predicts. μ = 1.8 is inconclusive: the rounding L = round(μk) and the diagonal term 3^k/W dominate.
  - The constants differ between the ensembles (0.057 against 0.467 per level). So the dictionary is criticality-to-criticality, not value-to-value.
- *Construction bug caught on the way.* Mod 3^k, c ↦ 3c + 2^j is 3-to-1. Fancy-index `+=` drops the duplicates and gave zero mass; np.add.at is required. Mod a prime p ∤ 3 (e448) the step is a bijection, so e448 is unaffected.

**The four regimes (INFERENCE: the picture; the thresholds are exact).**

| regime | mean letter | what happens | who lives there | which methods work |
|---|---|---|---|---|
| L²-flat | μ > 2 (θ > ½) | residues equidistribute with bounded collision mass | Lemma D's θ > ½ | Fourier/L², Theorem A, finite-field sieves |
| L²-singular, Shannon-full | μ_c < μ ≤ 2 | residues cover everything, with growing multiplicity spikes | typical Collatz orbits (μ = 2, critical) | Tao: log-density "almost all", at the critical edge |
| sparse, contracting | log₂3 < μ < μ_c | fewer words than residues; random-like throws | slowly descending orbits | counting bounds only |
| sparse, non-contracting | μ ≤ log₂3 | the same, and orbits do not shrink | **cycles (μ = log₂3), divergent orbits (μ < log₂3)** | no equidistribution method can exclude them; only "is this sparse random-like set disjoint from a target" |

- **The wall, unified (INFERENCE).** Both bad objects live strictly below the counting threshold, by Δμ = 0.057, i.e. an entropy deficit of log₂3 − μH₂(1/μ) ≈ 0.08 bits per odd step at μ = log₂3. There the words are too few to equidistribute modulo 3^k, modulo D, or modulo any p | D, so equidistribution theorems give expected counts (2^{−0.08k}), never zero.
- **All our lenses work at μ ≥ μ_c**: Tao, Theorem A, Lemma D, the finite-field sieve. The hard part of Collatz is a question in the sparse regime: does a set that behaves like random throws avoid specific targets (0 mod D for cycles; the archimedean shrinking set for divergence)? That is a pointwise, "no conspiracy" statement. It is the same shape as "√2 is normal" or Mahler's 3/2 problem.
- **Likely prior art (to check).** The entropy heuristics of Lagarias–Weiss and Kontorovich–Lagarias (stochastic models) and the classical cycle-counting heuristic W/|D|. The framing as the barrier common to every equidistribution method may be the only new part.

## 3. The 2-adic face, and the step back (iteration 3, e451)

**The 2-adic count (VERIFIED; the exponent is very likely classical, see prior art below).**
- Terras's map sends n mod 2^L to its parity word of length L, bijectively.
- A class is *non-descending to depth L* when 3^{j_t} > 2^t for every t ≤ L, where j_t is the number of odd steps among the first t steps. This is the linear criterion; it ignores the additive term.
- Exact DP up to L = 1280: log₂(#classes)/L = 0.600, 0.737, 0.814, 0.868, 0.901, 0.921, 0.933, 0.9405 at L = 10, 20, 40, …, 1280.
  - The limit is H₂(1/log₂3) = 0.94996.
  - The gap closes like (0.5 to 1)·log₂L/L: the ballot correction.
- So the 2-adic exceptional set K = {x ∈ ℤ₂ : x never descends} has dimension H₂(1/log₂3) (INFERENCE; it is a standard ballot subshift).

**The same exponent on both faces (PROVED, one line).**
- At the drift line L = k·log₂3, the number of words is W = 2^{L·H₂(k/L)} = 2^{0.94996·L} = 3^{0.94996·k}.
- So the words of cycle shape fill a fraction 2^{−0.05004·L} of ℤ/2^L (2-adic face, Terras) and a fraction 3^{−0.05004·k} of ℤ/3^k (3-adic face, Tao's residues).
- The "0.08 bits per odd step" of §2 is this exponent 0.05004 per step, times log₂3.
- One deficit, η = 1 − H₂(1/log₂3) = 0.05004, measured at both primes. Hence the dictionary: the 2-adic Cantor set K and the 3-adic residue set of the critical-line words are two coordinate charts of one word set, with equal dimension.

**Where the integers sit (VERIFIED, small).**
- −1, −5 and −17 never descend under 3n + 1 (checked to L = 200). These are the 3n − 1 cycles, seen in ℤ₂ with eventually-1 digits.
- On the positive side of 3n − 1, the elements 1, 5 and 17 survive.
- For 3n + 1, no positive n has survived (the conjecture). Positive integers are the points of ℤ₂ with eventually-0 digits; negative ones have eventually-1 digits.
- Dimension and measure cannot tell these two countable sets apart. K contains points of the second (cycles of 3n − 1). The conjecture says it contains none of the first except via 1.
- That is filter 2 of pointwise_plan.md, on the 2-adic face: any proof must see the digit tail (0̄ versus 1̄), which is the sign.

### Step back: the dictionary so far (INFERENCE unless labelled)

| | finite-field lens (cycles, e447/e448) | 3-adic lens (Tao, repo) | 2-adic lens (Terras) |
|---|---|---|---|
| object | c_v mod p, for p dividing D | m_v = c_v·2^{−L} mod 3^k (the Syracuse residue) | n mod 2^L ↔ the word v |
| what is known | equidistribution mod p | equidistribution in log density; Q_n | the density of the stopping set |
| exact link | D divides c_v | B1: m_v = c_v/\|D\| | K ∋ n |
| threshold | W ≈ \|D\| | W ≈ 3^k (μ_c), plus A₂ = 1 at μ = 2 | the drift line, η = 0.05004 |
| where cycles and divergence live | W/\|D\| ≈ 2^{−ηL} | W/3^k ≈ 3^{−ηk} | dim K = 1 − η |
| what is missing | the sign of d (parity barrier) | pointwise (log density only) | the digit tail (0̄ versus 1̄) |

- **Answer to "is there a duality between the approaches" (INFERENCE, to be reviewed).**
  - Yes, but it is an identity more than a duality. The three lenses are three charts (D-adic, 3-adic, 2-adic) of one finite set: the parity words of a shape.
  - Each lens can only prove statistical statements about that set, and the set is too small to equidistribute (deficit η) exactly where cycles and divergence live.
  - The missing input is the same in every chart: the archimedean size, which becomes the sign of d in the D-adic chart and the digit tail in the 2-adic chart. Lemma B1 is the formula that couples the three.
- **What would be new (target).** A statement that uses two charts at once, for example: the residues m_v of critical-line words cannot be simultaneously small (3-adic) and have 2-adic tail 0̄. One chart alone is blind (B3 shows that the 3-adic small-ball statistic only sees the 3n − 1 cycles). Next iteration: test whether the joint statistic (m_v small) ∧ (the word comes from a positive integer) distinguishes ±1 already at L ≤ 24, and whether it gives anything better than Steiner/Baker-type bounds.

## 4. Two charts of one periodic point: prefix vs suffix (iteration 4, e452)

**Setting.** x_v = c_v/D is the rational periodic point of the word v, for T(x) = x/2, (3x + 1)/2 with D = 2^L − 3^k. It has two charts:
- r_v = x_v mod 2^L, the Terras class: it reproduces v under T, 0/3000 failures;
- m_v = x_v mod 3^k, the Syracuse residue.

**Lemma B4 (PROVED, elementary).** v is a cycle iff r_v = c_v/D iff m_v = c_v/D. On L = 24, k = 15: no word with r_v = m_v other than a cycle, and no cycles. Below the size bounds, then, the cycle condition is the coincidence of the two charts: the same integer read 2-adically and 3-adically.

**Lemma B5 (PROVED, Horner).** r_v mod 2^a is a function of the first a letters of v. m_v mod 3^b is a function of the positions of the last b odd steps (counted from the end).
- So the 2-adic chart reads the prefix and the 3-adic chart reads the suffix. This is the classical reversal (Tao's Syracuse variable is built from the reversed word).
- The cycle condition is the wrap-around where the two ends meet.

**Measured dependence (VERIFIED, L = 24, k = 15, W = 817,190).**
- χ²/dof of (r_v mod 2^a, m_v mod 3^b) against the product of marginals:
  - (a, b) = (2, 1) → 87; (3, 2) → 101; (5, 3) → 31; (7, 4) → 6.9; (8, 4) → 4.3.
  - The effect size is small: φ ≈ (χ²·dof/W)^{1/2} ≈ 0.02 at (2, 1), and it decays with scale. INFERENCE: this is the coupling through the fixed total length (exchangeable letters), not arithmetic.
- Wrong variant (a 3-adic residue built from the prefix, overlapping r_v's window): χ²/dof = 440–630. So the near-independence of the true pair is not an artefact of the test.

**Consequence for a Furstenberg ×2×3 route (INFERENCE; adelic_view §6 left this as "conceivable").**
- At every partial scale the two charts are nearly independent, so any statement that sees only 2^a·3^b with a + b·log₂3 < L sees no constraint.
- The constraint lives only at full scale, where each chart reads the whole word.
- The dimension form of transversality (Shmerkin 2019, Wu 2019: dim(A ∩ B) ≤ max(0, dim A + dim B − 1) for ×2- and ×3-invariant sets in ℝ, which settles Furstenberg's intersection conjecture) would give 0.95 + 0.95 − 1 = 0.90 > 0 here. It forbids nothing.
- So the two-chart idea of §3 does not escape the deficit η: P(r_v = m_v) ≈ 1/min(2^L, 3^k) gives W·3^{−k} = 3^{−ηk} again.
- **Kill (of the §3 target in its naive form):** a joint two-chart *statistic* is still a statistic. Only something that sees the full-scale wrap-around exactly (Baker / continued fractions of log₂3, as in Steiner, Simons–de Weger and Eliahou) can exclude cycles. That is a pointwise tool of Diophantine-approximation type, and it says nothing about divergence.

**§2 addendum (e450d, k ≤ 14).** At μ = 2 the fixed-shape Q′_k = 1.735, 1.790, …, 2.206, 2.268 for k = 5..14.
- Increments: 0.0550, 0.0582, 0.0549, 0.0573, 0.0606, 0.0611, 0.0617, 0.0622, 0.0624.
- Ratios: 1.0317 → 1.0283, decreasing.
- A fixed exponential rate would hold the ratio constant, so the data favours linear growth with a slope still converging (≈ 0.063–0.065?). "Linear" stays INFERENCE at k ≤ 14; the earlier "linear" in §2 is downgraded to this wording.

## 6. Hostile review of §1–§2 (fresh agent, 2026-12-29): CORRECTIONS

Verdict: HOLDS WITH CAVEATS for the algebra of §1; WRONG or overclaimed in several data readings of §2; largely KNOWN. Corrections, in the reviewer's order of severity:

- **CORRECTION 1 (§2, the regime table, ideas I78).** "Below μ_c the residues are random throws" is **false for pair collisions**.
  - Near μ = log₂3, the off-diagonal pair count relative to random admissible throws is 1.14, 2.81, 3.76, 5.68, 6.76 at k = 9, 11, 12, 13, 14. The growth is roughly A₂(μ)^k ≈ 1.38^k.
  - The colliding pairs are suffix-tied (they differ only in early odd positions). This is the same A₂ tie mechanism as Q_n, and A₂(μ) = 3/(2μ − 1) > 1 for every μ < 2.
  - So the L² singularity persists through the sparse regime. Only *typical* words (Shannon sense) are near-injective, so Q/Q_null = 1.05 was a diagonal-dominated number. The L²/Shannon split of the four-regime table is withdrawn. The table survives only as a Shannon-count table: words vs residues.
- **CORRECTION 2 (§2 "linear growth", e450d addendum).** It is not supported. At μ = 2, k = 5..14, an exponential fit is slightly better (rms 0.0028, ratio 1.030) than a linear one (rms 0.0039).
  - The apparent linearity is two effects cancelling. The diagonal (2/3)·3^k/W decays from 1.29 to 0.16. The off-diagonal part is concave: 0.449 → 2.109, increments ×0.88 per level, best fit a + b·log k.
  - "Bounded at μ = 2.25, 2.5" is a rounding sawtooth. With L = round(μk) and k ≤ 12, those rows are μ = 2 rows at offsets L − 2k = 1..3, each growing about +0.05 per level.
  - The comparison 0.057 vs 0.467 per level is meaningless. "Criticality matches at μ = 2" survives only as a heuristic: the reviewer's tie-exponent derivation gives f′(0) = ln A₂(μ) by Legendre duality, so it is first-order in both ensembles. The canonical and microcanonical ensembles differ on global statistics: the canonical diagonal is A₂^n, the microcanonical one is 3^k/W.
- **CORRECTION 3 (§1, B1 label).** n = c_v/|D| < 3^k is not elementary. It needs |2^L − 3^k| > 2^{L−k}, a linear-forms-in-logarithms bound (Ellison 1971). The reviewer verified it exactly for L ≤ 1200. Relabel B1 (and B4 in §4) **PROVED using a Baker/Ellison bound**.
  - B1 is also near-tautological: the same proof works for any modulus M > n coprime to D. The checks of e449 are self-referential, and its wrong variant is a sign flip.
  - B2 is Tao 1909.03562, eq. (1.7): KNOWN.
- **CORRECTION 4 (prior art; the pre-claim grep was not done).**
  - μ_c = 1.64179 is the Lagarias–Weiss branching constant: ones-ratio 0.609091 in Kontorovich–Lagarias arXiv:0910.1944. It is already in syracuse_tilt.md (≈ l.297), covering_note.md, ROADMAP.md and LOG.md.
  - θ_S = 0.3909 is the repo's own θ₁.
  - η = 1 − H₂(1/log₂3) = 0.05004 is the Terras / Lagarias 1985 stopping-time exponent, so §3's "same deficit at three primes" is a rewording of known facts.
  - The "wall" paragraph is Lagarias's Overview (arXiv:2111.02635) §7.
- **CORRECTION 5 (§2, "too few to equidistribute modulo any p | D").** This contradicts our own e448 (exact equidistribution mod p | D). The scarcity is relative to |D|, not to each prime factor. The right expected count is W/|D|, not W/3^k; at convergents these differ by a factor ~k.
- **CORRECTION 6 (§1, B3 ranges).** At L = 24 the +1 row (24, 15) gives 0.985 and the −1 row (24, 16) gives 1.019 at a = 0.8. The quoted ranges "0–0.2× / 1.3–2.8×" omitted these.
  - The effect fades with L, as it must: the set of 3n − 1 cycles is fixed and finite.
  - The shuffled-null claim was backed only by a scratch script. It is now committed as e449b, and its output is the data quoted in §1.
- **CORRECTION 7.** Q/Q_null ≈ 2 is mostly the trivial ×1.5 from the c_v ≢ 0 (mod 3) admissibility. Against the admissible null the excess at k = 11, L = 28 is about 1.28.
- **CORRECTION 8 (§2 "no method can exclude cycles in the sparse regime").** Rhetoric. Baker-type and continued-fraction methods exclude infinite families of sparse-regime cycles: Steiner (1-cycles), Simons–de Weger, Hercher 2023 (m ≤ 91). They use the archimedean product formula 2^L/3^k = Π(1 + 1/(3n_i)), which pins shapes to convergents. What survives is a parity-barrier-type heuristic: an argument using only statistics that a random set of W points also satisfies cannot reach zero when W < |D|.
- **Strengthened (B3′, reviewer; PROVED, elementary).** The converse direction of B3 needs no 2-adic parity condition. Since 2^L m_v ≡ d c_v (mod 3^k), n′ = (2^L m_v − d c_v)/3^k is an integer, and the backward steps y ↦ 2y, (2y − d)/3 keep all intermediate values integral with the right parities. Reviewer check: 0 failures on 2,097,150 words, L ≤ 21. Exactly, then: m_v is the least positive endpoint of a real T_d orbit along v, and #{v : m_v < X} = #{shape-(L, k) ancestor paths of 1, …, X − 1}. So the small-ball statistic is a backward-tree count (Lagarias–Weiss / Applegate–Lagarias territory). This identity is the one piece the reviewer flagged as possibly new in form.

**Net (after review).** §1's bridge is a tautology plus Tao's (1.7). §2's thresholds are known. §2's "random throws" is false in L², and that is the interesting part: the A₂ > 1 tie mechanism is what makes Q_n blow up for θ ≤ ½, and it is also present at the cycle line. That is a real link between the two lenses, and §7 should test it properly.

## 5. The spectral (finite-field) lens as a trace formula (iteration 5, e453, e453b)

(Numbered §5, but written after §6; §6 is the review of §1–§2.)

**Lemma S1 (PROVED, elementary; very likely folklore: fixed points of affine maps mod D).**
- For q coprime to 6, P0: x ↦ x/2 and P1: x ↦ (3x + 1)/2 are permutations of ℤ/q. For a word v of shape (L, k), Tr(P_v) = #{x : D·x ≡ c′_v (mod q)}.
- Taking q = |D|:
  N(L, k) = (1/|D|)·[z^k] Tr((P0 + z·P1)^L),
  where N(L, k) counts the cyclic words of shape (L, k) whose periodic point is an integer, i.e. an integer cycle of 3n + 1 on ℤ. It is positive when D > 0 (a 3n + 1 cycle) and negative when D < 0 (a 3n − 1 cycle).
- **Check (e453).** The identity holds exactly on 7 shapes: 11 at (11, 7), the 17-cycle of 3n − 1; 3 at (6, 4); 0 elsewhere. Wrong variant q = |D| + 2: non-integer values (1.43, 3.73, 2.34, …).
- **The trivial eigenvalue** (constant vector, eigenvalue 1 + z) contributes exactly C(L, k)/|D|, the classical heuristic count. It gives 2.37 at (11, 7), where the truth is 11, and 0.79 at (13, 8), where the truth is 0. So the heuristic is the trivial eigenvalue, and "no cycles" means the nontrivial spectrum cancels the trivial one exactly.

**The spectrum is random-like (VERIFIED).**
- mod 1631 the eigenvalue moduli of P0 + P1 have rms radius 1.106 (nontrivial part). For a random pair of permutations of the same size: 1.108.
- Angles are uniform.
- Same at q = 6487: rms 1.108, top nontrivial |λ| = 1.531, 68 % of |λ| > 1.
- So mod |D| the Collatz pair is spectrally indistinguishable from a random pair at this resolution (Basak–Cook–Zeitouni regime).

**The spectral wall.**
- The trivial bound Σ_{λ≠triv}|λ|^L/|D| is 19 at L = 13 and 47 at L = 16, growing like ≈ 1.35^L. The actual |Σ λ^L|/|D| is ≈ 0.7–1.2: it has to cancel the main term to within < 1.
- Proving N = 0 by spectral means therefore needs phase cancellation among |D| eigenvalues to absolute precision O(1). That is as strong as the count itself.
- No gap or circular-law statement can deliver this: a random pair satisfies all of them and has a Poisson(C(L, k)/|D|) count.

**Exact sign-blindness (PROVED, one line).**
- Negation x ↦ −x conjugates the 3n + 1 pair mod q to the 3n − 1 pair, since −(3x + 1)/2 = (3(−x) − 1)/2. So every spectral invariant mod q is identical for d = ±1.
- The sign enters the trace formula only through which q = |2^L − 3^k| is attached to which shape, and through sign(D) deciding the sign of the cycle.
- So the finite-field spectral lens fails filter 2 (pointwise_plan) identically. Whatever it proves mod q also holds for 3n − 1, which has cycles. This makes e448's "parity-type barrier" exact.

**Reading (INFERENCE).**
- The "spectral sieve" of the old notes lives here. Its main term is the heuristic, its error term is the whole problem, and its operator cannot see the sign.
- What could still distinguish ±1 is the arithmetic of the family {|2^L − 3^k|}: which primes divide which D and how D sits relative to C(L, k). That is again the Baker / continued-fraction side (CORRECTION 8), not spectral theory.

## 7. Step back after six iterations: what the duality is, and where the wall sits in each chart (INFERENCE unless labelled)

**The equivalence chain that actually holds.**
- (i) Cycle words ⟷ D | c_v (finite field, e448) ⟷ the trivial plus nontrivial spectrum of P0 + zP1 mod |D| (S1, PROVED).
- (ii) Small Syracuse residues m_v ⟷ backward-tree ancestor counts (B3′, PROVED).
- (iii) Those ancestor counts, λ-weighted, are exactly Tao's Syracuse law. This is the Krasikov–Lagarias system (syracuse_tilt.md §1, §11; kl_limit_theory.md; already in the repo).
- So the finite-field/cycle lens and the Tao lens are linked by exact identities, and the link runs through the backward tree. That is the "duality" in the sense the grind could establish.
- The "three primes, one deficit" picture is just the classical constants: Lagarias–Weiss μ_c, θ₁, and Terras–Lagarias η.

**Where each chart is blind.**

| chart | what it proves well | exact blind spot | evidence |
|---|---|---|---|
| 3-adic (Tao, Q_n, Lemma D) | statistics in log density; L² for θ > ½ (Theorem A, CONJ D) | the suffix-tie singularity: A₂(μ) > 1 for every μ < 2, so L² fails throughout the regime where cycles and divergence live; pointwise needs size | review CORRECTION 1 (excess 1.14 → 6.76, k = 9..14) |
| D-adic / finite field (sieve, spectrum) | exact equidistribution mod p \| D; trace formula | sign-blind (negation conjugates ±1); count-limited (main term C(L,k)/\|D\| < 1, error ≈ 1.35^L before cancellation) | e448, e453 |
| 2-adic (Terras) | density of the stopping set, 2^{−ηL} | the digit tail 0̄ vs 1̄ (= the sign) is invisible to measure | e451 |
| archimedean (Baker, continued fractions) | excludes cycle families pointwise and is sign-sensitive | cycles only; divergence untouched; finite families (m ≤ 91) | Steiner, Simons–de Weger, Hercher |
| backward tree (KL) | pointwise lower bounds for every n (x^{0.84}) | lower bounds only; it cannot see an orbit escaping | ROADMAP, kl_limit_theory |

**What the two lenses share.**
- The 3-adic lens and the finite-field lens agree on the main term: the trivial eigenvalue, or the Lagarias–Weiss count.
- They differ in exactly one structural respect. The 3-adic chart carries the suffix-tie singularity (words that agree at the end are 3-adically close), while the D-adic chart does not (e448: mod p | D the residues equidistribute exactly at ratio 1.0000).
- So the L² obstruction behind Q_n → ∞ at θ = ½ is an artefact of the 3-adic coordinate, and it disappears mod D. But mod D the sign disappears too.
- No single chart has both the sign and equidistribution. The only sign-sensitive tools are archimedean or Diophantine, and those are pointwise but have no equidistribution.

**Decision (next).**
- The finite-field lens is now closed as a route to new theorems: the KILLs are I80 and I81, plus the reviewer's points.
- The one live structural question it produced is the coordinate dependence of the L² singularity: the 3-adic chart has it, the D-adic chart does not. In repo language: Q_n measured in a chart where suffix ties are not close.
- Proposed next unit: the collision mass of c_v mod p for primes p not dividing D, on fixed shapes, as a function of p, against mod 3^k. Does the A₂ tie singularity appear only for p = 3? If so, the Lemma D obstruction at θ ≤ ½ is "3-adic geometry", and the tie mechanism is the precise thing Tao's method pays for by working 3-adically.

## 8. The tie singularity is 3-adic only (iteration 7, e454)

**Data (VERIFIED, exact DP).** Fixed shapes near μ = log₂3. Off-diagonal collision pairs of c_v, divided by the expectation for random throws on the admissible residues:

| k | L | W | mod 3^k | mod p (prime ≈ 3^k, p ∤ D) | mod 2·3^k (control) |
|---|---|---|---|---|---|
| 9 | 14 | 1,287 | 1.141 | 0.666 (19687) | 1.141 |
| 11 | 17 | 8,008 | 2.807 | 0.282 (177167) | 2.807 |
| 12 | 19 | 31,824 | 3.764 | 0.454 (531457) | 3.764 |
| 13 | 20 | 50,388 | 5.677 | 0.799 (1594331) | 5.677 |

- The mod 3^k column reproduces the reviewer's numbers independently.
- The control column has the 3-adic part inside it, so it must show the excess, and it reproduces mod 3^k exactly. The script prints twice these values because it normalizes by all residues mod 2. In fact c_v is always odd (the j₀ = 0 term is 3^{k−1}), so the admissible set is the same size as mod 3^k; halving the printed values gives this column.
- Mod a prime p of the same size there is **no excess**. There is a deficit: the words collide less than random throws (0.28–0.80, erratic in k). Expected pair counts are 1.3e2–1.6e3, so the deficit is significant. Its cause is not identified. The c_v are distinct integers spread over [0, 3^k·2^{L−k}], so mod p collisions come only from wrap-around.

**Reading (INFERENCE).**
- The A₂ > 1 suffix-tie mechanism, which drives Q_n → ∞ for θ ≤ ½ and was found at the cycle line by the review, is a property of the 3-adic coordinate. It is not a property of the word set: in a prime coordinate of the same size it is absent.
- Tao's method has to work 3-adically, because the Syracuse map is affine in ℤ₃ with unit multipliers. In the sparse regime it inherits this singularity, which is one concrete form of the price it pays (log density, critical θ = ½).
- This does not touch Lemma D, which is a statement about the 3-adic measure itself.
- It does say that the obstruction at θ ≤ ½ belongs to the 3-adic lens, not to Collatz. A pointwise method in another coordinate would not meet it. But per §5 such a method meets the sign-blindness instead.

**Next (open).** Explain the mod-p deficit. Is it the real-line distribution of c_v, i.e. a repulsion from the archimedean structure? If so it would be the first statistic seen here where the archimedean chart leaks into a finite coordinate. Test against a model of distinct random integers with the same real-line law.

## 9. The graph on ℤ/p^m, p ≥ 5 (iteration 8, e455, e455b, e455c; asked by the user)

**Layer structure (PROVED, one line).** With h = 2⁻¹ mod q, q = p^m: P0 e_ξ = e_{hξ} and P1 e_ξ = e(hξ/q)·e_{3hξ}.
- So ℓ²(ℤ/p^m) splits into invariant layers, by v_p(ξ). Layer m (ξ a unit) is a twisted Cayley graph on the cyclic group (ℤ/p^m)^*, with generators h and 3h and the phase e(hξ/q).
- The spectrum mod p^m is the union of the primitive spectra of layers 1..m: checked exactly, p = 5, m = 3 and p = 7, m = 2.
- <2, 3> has index 1 in the units for all p ≤ 43 except p = 23 (index 2).
- The reverse graph (x ↦ 2x, (2x − 1)/3) uses the inverse permutations, so it has the same spectrum.
- For p = 2 and 3 the maps are not bijections on one level, and the graph links levels instead (Tao's 3-adic tower). That is why p ≥ 5 is the "one-level" case.

**Directed spectrum = free probability (VERIFIED).**
- On the primitive layer of (P0 + P1)/2, the rms radius is 0.553–0.554 for every p = 5..43, m ≤ 5.
- The Haagerup–Larsen Brown measure of (u + v)/2, with u, v free Haar unitaries, has rms √(1 − ln 2) = 0.5539 and edge 1/√2 = 0.7071. The measured spectral radius is 0.66–0.73, at the edge up to finite size.
- So every p-adic layer looks spectrally like a random pair of permutations (Basak–Cook–Zeitouni regime, SOURCED-unchecked), with no decay of the radius in m.
- Untwisted control (phase removed): radius 1, as it must be.

**Undirected expansion dies like 1/log q (VERIFIED; the qualitative fact is SOURCED).**
- Measured: 1 − λ_max((B + B*)/2) = 0.287, 0.187, 0.151, 0.114, 0.085 for q = 5..3125. gap·log₂q = 0.98–1.08 for every q ≥ 100, prime powers and primes alike.
- Klawe (FOCS 1981; SIAM J. Comput. 13 (1984)): graphs on ℤ/n defined by finitely many rational affine maps are never expanders. Our rate ≈ 1/log₂q is the measured form.
- ‖B^t‖^{1/t} at t = log₂q rises 0.77 → 0.85: non-normal transients.
- So the directed radius stays at the free-probability edge, while the symmetric gap closes.

**What the slow mode is (VERIFIED, q = 3203 and 809).**
- The top nontrivial eigenvector of the symmetrized operator has inverse participation ratio 6.4 (Gaussian 3).
- Its largest entries are the reductions of low-height rationals: −1, −1/2, −1/4, −2, −2/3, −3/2, −3/4, 0, −4/3, −5/8, …
  - Median height is 6 for the top 30 entries, against 41 for random residues (√q = 56).
  - The masses on |x| ≤ q^{1/4} and |x + 1| ≤ q^{1/4} are 13× the uniform share.
- So the Klawe obstruction is the global rational structure: near the fixed points 0 and −1, the graph mod q is a faithful copy of the dynamics on low-height rationals in ℚ, and it is the slow part.
- **This is the archimedean/rational chart leaking into the finite one, and it is sign-sensitive.** For 3n + 1 the mode sits on negative rationals around the fixed point −1 of (3x + 1)/2. For 3n − 1, negation conjugates the operator, so the spectrum is identical (§5), but the mode sits on positive rationals around +1.
- **Refinement of §5 (INFERENCE).** Eigenvalues are sign-blind. Eigenvectors are not, through their height-localization.

**Reading (INFERENCE).** In the finite-field lens, size enters through height: residues that are reductions of small rationals carry the real dynamics. A statement about low-height eigenvector mass is a statement that sees the sign. This is the first object in the grind with both a finite-field definition and sign-sensitivity. Next: how the slow-mode mass on the height ball scales with q, and whether it sits on the 3n − 1 cycles (rationals 5, 7, 17, … mod q, i.e. positive integers for d = −1, negative for d = +1).

## 10. Anatomy of the slow eigenvectors (iteration 9, e456, e456b, e456c, e457)

**Setup.** Every residue x mod q is the reduction a·b⁻¹ of fractions a/b. Its height is H(x) = min max(|a|, b), computed by Gauss lattice reduction; H ≤ √q always (Thue). S = (A + Aᵀ)/2 with A = (P0 + P1)/2, q prime.

**Data (VERIFIED, q = 809, 1601, 3203).**
1. **The top nontrivial eigenvalue of S is exactly double** (0.904149 twice at q = 1601; 0.915380 twice at 3203), and so is the next one. No affine or c/x involution commutes with S (tested). The symmetry behind the degeneracy is **unexplained**.
   - **CORRECTION to §9:** "the mode sits on negative rationals" described one vector of a 2-dim eigenspace, a basis artefact.
   - The rotation-invariant density ρ (the sum over the eigenspace) is only mildly sign-biased: ρ(−r) > ρ(r) in 75 % of 55 pairs at H ≤ 9 and 62 % of 255 at H ≤ 20, with geometric-mean ratio 1.24 and 1.19. Bias toward negatives for 3n + 1; mirrored for 3n − 1, where the conjugacy is exact (e456 (c): overlap 1.0000).
2. **Height localization.**
   - Mass per uniform share: 16× on H ≤ 3, 9.9× on H ≤ 6, 4.8× on H ≤ 12, 2.0× on H ≤ 25.
   - IPR 3.6–7.
   - The same holds for the next modes ((1 − λ)·log₂q = 1.32).
3. **The slow modes are a q-independent function on ℚ.** Restricted to the 111 rationals of height ≤ 9, the 2-dim top eigenspaces at q = 1601 and q = 3203 have principal cosines **0.993 and 0.980** (random control: 0.17, 0.08). The finite graphs carry the same low-height eigenfunction, up to normalization.
4. **It lives on ℤ[1/6].**
   - Mean ρ (uniform = 2) on rationals with denominator 2^i·3^j is 17.3 at H ≤ 9 and 10.3 at H ≤ 20. On denominators with a prime ≥ 5 it is 2.3 and 1.1, at or below uniform.
   - Spearman correlations: v₂(b) +0.42, v₃(b) +0.26, height −0.49; the real value a/b is not significant.
   - Top entries: −1, 0, −1/2, −1/4, 1/2, 1, −1/3, −2/3, −2, 1/4, 2, −1/6, …; bottom entries: denominators 7 and 5.
   - The real-value binning test explains little (R² = 0.15–0.34 against a 0.09 control). The mode is not a function of the real position alone.
5. **The directed spectral edge is different.** The eigenvectors of A for |λ| = 0.690 have mass 0.6–0.7× uniform on H ≤ 6 and IPR 2.2, i.e. delocalized and random-like. Height structure appears only in the expansion (symmetric) modes, i.e. in the Klawe obstruction, not in the long-time decay rate.

**Why ℤ[1/6] (PROVED, one line).** The four maps x/2, 2x, (3x + 1)/2 and (2x − 1)/3 preserve ℤ[1/6], and more generally each class (1/m)·ℤ[1/6] with gcd(m, 6) = 1. So ℚ splits into invariant pieces, and the piece ℤ[1/6] contains the integers and both fixed points 0 and −1. The slow modes of every finite graph mod q are, at low height, the dynamics of the Collatz maps on ℤ[1/6].

**Reading (INFERENCE).** ℤ[1/6] sits diagonally as a lattice in ℝ × ℚ₂ × ℚ₃ (adelic_view §6). So the slow part of the finite-field lens is the reduction of the S-arithmetic (solenoid) dynamics. It contains:
- the archimedean chart (heights, the sign bias);
- the 2-adic chart (v₂(b), Terras);
- the 3-adic chart (v₃(b), Tao).

This is the meeting point of the lenses. Klawe's non-expansion is exactly this copy of ℤ[1/6] inside ℤ/q: a large structured set that the maps barely move off. The rate gap·log₂q ≈ 1 says how its height scale fits inside ℤ/q.

**Residue coverage from 1 (e457; the user's point: reaching every integer requires reaching every residue).**
- Integer reverse tree of 1 (children 2y and odd (2y − d)/3):
  - d = +1: covers every residue for all 175 moduli tested (primes 5..997 and 5^m, 7^m, 11², 13²) by depth 31. Examples: q = 997 at depth 29, 3125 at depth 31.
  - d = −1: also covers all 175 moduli by depth 32, although the tree misses 5, 7, 17 and their basins (28 % of [1, 10⁴] reached at depth 50).
- So residue coverage is necessary and true, but it cannot be what forces "the tree is all of ℕ": the 3n − 1 tree has it and is not all of ℕ (VERIFIED, control).
- Which residue-level statements could separate the two trees? By §5 and the conjugacy, none that are invariant under x ↦ −x. The sign-biased density of item 1 is the only candidate seen so far.

**Next.**
- The symmetry behind the exact double eigenvalue.
- The limit eigenfunction on ℤ[1/6] computed directly (a truncated graph on ℤ[1/6] of bounded height, Dirichlet boundary), compared with the mod-q restriction.
- Whether its sign bias is a fixed q-independent function, and how it relates to the real attractor of {x/2, (3x + 1)/2}.

## 11. The slow modes are the Dirichlet modes of a ℤ[1/6] ball (iteration 10, e458–e459b)

**Mirror symmetry (PROVED mechanism, one line; VERIFIED 45/54).**
- In Fourier coordinates, P0 e_ξ = e_{hξ} and P1 e_ξ = e(hξ/q)·e_{3hξ}. If a character χ of (ℤ/q)^* has χ(2) = −1 and χ(3) = +1, then the diagonal unitary e_ξ ↦ χ(ξ)e_ξ multiplies both edge weights by −1, so it conjugates Ŝ to −Ŝ on the nonzero frequencies. The nontrivial spectrum is then exactly symmetric under λ ↦ −λ.
- Such a χ exists iff the image of 2 in (ℤ/q)^*/⟨3⟩ has even order. This predicts exactness of the mirror for 45 of the 54 primes in [1000, 1400] (e458c).
- 9 primes (1013, 1049, 1051, 1181, 1193, 1229, 1279, 1289, 1303) have an exact mirror with no such χ: a second mechanism, **unidentified**.
- Number-theoretic, not Collatz content.

**Top-pair near-degeneracy (VERIFIED, unexplained).**
- It is not a symmetry. The whole spectrum is not paired (4 exact pairs out of 1600 gaps at q = 1601).
- The splitting of the top pair ranges from 1e−15 to 1.4e−3 over q ∈ [1000, 1400] and correlates with none of (2/q), (3/q), (−1/q), the index of ⟨2,3⟩, ord₂ or ord₃ (table e458c).
- Both vectors of the pair live on ℤ[1/6]: mass on minimal denominators 2^i3^j is 0.64 and 0.54, against a uniform 0.26. One sits at low height (the wells at 0 and at −1). The other sits at heights 24–√q, at the rim of the embedded ball.
- Not the Fourier side: mass on small-height frequencies is 0.04, about uniform.

**The ℤ[1/6] box (VERIFIED, e459).**
- Box: X_H = {a/b : b = 2^i3^j ≤ H, |a| ≤ H}, the Collatz operator with Dirichlet boundary.
- (1 − λ₁)·log₂H = 0.564, 0.577, 0.597, 0.594, 0.589, 0.584 for H = 16..512 (|X_H| up to 15,551). **The gap is ≈ 0.59/log₂H**, the Dirichlet gap of a ball of graph-radius ~log H in an amenable (solvable-group) Schreier graph.
- Mod q, an embedded ball of height H_eff ≈ 2.3√q gives gap ≈ 1.1/log₂q, against the measured 0.98–1.08. The eigenvalue at q = 3203 is 0.91538; the box at H = 128 gives 0.91520.
- **So Klawe's non-expansion has an explicit form: mod q the graph contains a ball of the ℤ[1/6] Collatz graph of height ~√q, and its Dirichlet gap is the spectral gap of the whole graph (INFERENCE, quantitatively supported).**
- Eigenvectors: the box's top-2 space against the mod-3203 top-2 space, on the 79 small ℤ[1/6] rationals, has principal cosines 0.923/0.793 (H = 16) → 0.998/0.991 (H = 128) → 0.996/0.987 (H = 512).
- **The sign bias fades** (CORRECTION-type caveat to §10 item 1). In the box, the density ratio ρ(−r)/ρ(r) is 1.451, 1.284, 1.209, 1.136, 1.120, 1.084 for H = 16..512, decaying (faster than 1/log H). INFERENCE: the bias is a finite-size effect tending to 1. Then the only sign-sensitive eigenvector feature seen so far disappears in the limit.

**Reading (INFERENCE).**
- The deep structure of the finite graphs mod p^m, the part that is not random, is the infinite Collatz graph on ℤ[1/6], seen through a window of height ~√q.
- Everything else (the directed edge |λ| → 1/√2, the bulk Brown measure) is random-like.
- So "what the finite graph knows about Collatz" is "what the Collatz Schreier graph on ℤ[1/6] knows". That graph is amenable, has no spectral gap, and has the fixed points 0 and −1 as wells.
- The integer question (is the component of 1 inside ℤ_{>0} all of ℤ_{>0}?) is a connectivity question about the subset ℤ_{>0} ⊂ ℤ[1/6]. No reduction mod q can see it, because the reduction does not know which residues are integers.
- The natural sign-sensitive spectral object is therefore the graph on ℤ_{>0} itself (or on positive ℤ[1/6]): the number of its components equals the number of cycles, if there is no divergence. That is the conjecture itself, restated spectrally, not a lever.

**Next.** A fresh adversarial review of the box claim. If it holds, the finite-field programme reduces to the ℤ[1/6] graph. Then the right question becomes: which ℤ[1/6]-graph invariants, if any, distinguish d = +1 from d = −1 at all (they are isomorphic under x ↦ −x on ℤ[1/6] too)? Answer, one line: none, unless they refer to the positive cone.

## 12. Cone-restricted modes: does the spectrum see the 3n − 1 cycles? (iteration 11, e460)

**Setup.** The ℤ[1/6] box of §11 for 3n + 1, with Dirichlet boundary outside a cone: C+ = {x > 0} or C− = {x < 0}. Under x ↦ −x, C− is the 3n − 1 positive dynamics. C− contains the cycles {−1}, {−5, −7, −10} and the 11-cycle from −17. C+ contains only {1, 2}.

**Data (VERIFIED, H = 64..512, density of the top-6 eigenspace).**
- **Top eigenvalue.** C− > C+ at every H: 0.8796 vs 0.8607 at H = 64, 0.9217 vs 0.9128 at H = 512. The difference shrinks: 0.019, 0.014, 0.011, 0.009.
- **Enrichment at the cycle elements,** relative to the other integers of the same size:

| H | {−1} in C− | {1} in C+ | {−5, −7, −10} (real) | {5, 7, 10} in C+ (fake) | 11-cycle (real) | fake 11-cycle |
|---|---|---|---|---|---|---|
| 64 | 2.34 | 1.16 | 2.83 | 0.99 | 0.89 | 1.16 |
| 128 | 2.41 | 1.12 | 2.13 | 1.07 | 1.80 | 1.76 |
| 256 | 2.11 | 1.10 | 1.59 | 1.23 | 1.74 | 1.89 |
| 512 | 1.80 | 0.99 | 1.37 | 1.20 | 1.46 | 1.91 |

**Reading (INFERENCE).**
- −1 is the real fixed point of (3x + 1)/2, a well of the real dynamics, so its enrichment is not about integer cycles. The positive cycle {1, 2} is not enriched.
- The 3-cycle is enriched (2.8 → 1.4), but the effect decays with H.
- The 11-cycle is indistinguishable from the fake control.
- This is the generic graph-spectral effect of a short closed loop (it raises the local return probability). It is the trace formula of §5 seen locally: a closed walk of length L contributes with weight ~ c^L. So the spectrum detects a cycle exactly to the extent that it already counts its closed walks.
- No sign of a spectral feature that "knows" about a cycle before the cycle is found. **KILL (provisional)** of "cone spectra detect cycles": only short loops are detected, and only at small H.

## 13. Hostile review of §9–§11 (fresh agent, 2026-12-29): CORRECTIONS

Verdict: the qualitative picture survives (slow modes height-localized on ℤ[1/6]; Klawe non-expansion). Three quantitative laws break on a wider range. Both "unexplained" phenomena have arithmetic explanations. The scratch evidence is in the session scratchpad (review3/).

- **CORRECTION 9 (§9, §11: "gap ≈ 1/log₂q").**
  - It holds only on q ≤ ~6000. With sparse eigsh to q = 2·10⁷, gap·log₂q = 1.035 (q = 1069), 0.897 (2·10⁴), 0.769 (3.7·10⁵), 0.683 (4·10⁶), 0.633 (2·10⁷).
  - c/L is rejected (16 % residual); c/(L + L₀)² fits at 2.9 % (c ≈ 26, L₀ ≈ 6). The local exponent rises from 1.1 to 1.6.
  - In the box (to H = 2^17, 11M points): (1 − λ₁)·log₂H falls from 0.597 to 0.501. c/(L + L₀)² fits at 0.10 % (c ≈ 17.8, L₀ ≈ 7.6).
  - The "Dirichlet gap ~ 1/radius" heuristic is not supported. The expected form is ~1/(log H)²: the symmetrized walk is symmetric in log|x| and log b, the Baumslag–Solitar-type profile (reviewer, from memory, unchecked).
- **CORRECTION 10 (§11: H_eff ≈ 2.3√q).** A one-point fit. Matching the mod-q gap on the box curve gives H_eff/√q = 1.7, 2.5, 6.2, 14, 41 for q = 1069 … 4·10⁶ (roughly H_eff ~ q^0.89). The embedded √q ball gives only an upper bound on the gap, not the gap. "Klawe's rate explained" is withdrawn; "the non-expanding set is an embedded ℤ[1/6] ball" stands qualitatively.
- **CORRECTION 11 (§11: the "second mirror mechanism").** It does not exist. e458c tested only λ₂ + λ_min. For the 9 primes the full spectrum is not symmetric (error 1.3–2.3e−3); only the extreme pair coincides to below machine precision.
  - Explanation: let L_odd be the shortest relation 2^{−i}3^j ≡ 1 with i odd, the frustration of the 2-colouring of Cay(⟨2,3⟩, {h, 3h}). Then |λ₂ + λ_min| ≈ 10^{−0.25·L_odd} (Spearman −0.97), and the 9 primes have L_odd ≥ 47.
  - Wording: the χ-criterion predicts exactness for 16 primes; "45/54" was the number of correct classifications.
- **CORRECTION 12 (§10, §11: the double eigenvalue).** Explained (PROVED, one line, by the reviewer). S is real, so its Fourier block on the coset −C of ⟨2,3⟩ is the complex conjugate of the block on C. If −1 ∉ ⟨2,3⟩, the whole nontrivial spectrum is exactly double (q = 1031: 515 pairs). If −1 ∈ ⟨2,3⟩, the split correlates with the word length of −1 in ⟨2,3⟩ (Spearman −0.75): tunnelling. "Exactly double" at q = 1601 and 3203 is really split 8e−13 and 5e−14.
- **CORRECTION 13 (§10, the q-independence cosine test).** Generic. Every rational affine system gives first cosines 0.97–0.996 between q = 1601 and 3203: x/2, (5x+1)/2 0.976; x/3, (2x+1)/3 0.991; 2x, x+1 0.996.
  - The proper control is a different eigenspace of the same graph, which reaches 0.95–0.96 on the 79-point set. So the box/mod-q match (0.998/0.991) is low-resolution: it matches box modes 1 and 2, whose eigenvalues differ (0.9152, 0.8936).
  - The test does discriminate between systems (cross-system cosines are low). The e456b random control was too weak.
- **CORRECTION 14 (§11, box sign-bias decay).** Shape-dependent. In the height box it plateaus near 1.06 at H = 2048–8192; real-window boxes stay at 1.2–1.9. Better evidence comes from mod q (with eigsh k = 6, needed because k = 3 misses degenerate partners): 1.263 → 1.061 for q ≈ 1.6·10³ → 4·10⁶, roughly bias − 1 ≈ 29/(log₂q)². This is consistent with limit 1, so the conclusion "the sign bias is a finite-size effect" stands, on better evidence.
- **CORRECTION 15 (prior art).**
  - The non-expanding sets for x ↦ x + 1, λx mod p built from reductions of ℤ[1/λ] rationals appear in the Cilleruelo / Fiz Pontiveros construction quoted in Helfgott's survey (arXiv:1303.0239, §3.3.2). So "slow structure = ℤ[1/s] small rationals" is essentially known, and a ~1/log upper bound follows from it.
  - Martin–Valette (Experiment. Math. 9 (2000)) study Markov operators on solvable Baumslag–Solitar groups: unchecked.
  - Nothing found on eigenvectors of the Collatz graph mod p.
- **Tooling note.** scipy eigsh with small k silently misses degenerate partners. Use dense eigh or k ≥ 6 whenever a degeneracy is possible.

**Net after the review.**
- The finite-field / prime-power graph has a random bulk (Brown measure, the directed edge at 1/√2) and a structured slow part made of reductions of ℤ[1/6] rationals, with a gap that decays like 1/(log q)^{1+}. Both are known-type phenomena for rational affine maps (Klawe; Cilleruelo / Fiz Pontiveros).
- The mirror and the doublet are number theory of ⟨2,3⟩ in (ℤ/q)^*.
- Sign-sensitive features (the density bias, the cone-loop enrichment of §12) fade or reduce to short-loop counting.
- **Verdict on the lens (INFERENCE):** it is closed as a route to Collatz content. It sees the ℤ[1/6] graph, which is sign-symmetric, and it cannot tell which residues are positive integers.
