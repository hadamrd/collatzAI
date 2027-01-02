# Draft: the splitting program on tangent pairs (Homework II.4)

Internal draft, 2027-01-02. Experiment: `experiments/e505_split_program.py` (reference run `26 36 72`, about 10 min, 1 core).
Notation as in `tangent_pairs_course.md` Chapter II (base q = p = 3). A pair has levels 0..t, d_i(P) = ε_i(P(x_i) − P(y_i)),
and the carry at a cut r < t is G_r(P) = Σ_{i≤r} 3^i d_i(P) = −Σ_{i>r} 3^i d_i(P).
The map P ↦ G_r(P) is a linear functional g_r on Int_k/constants ≅ ℤ^k (binomial basis C(x, j), j = 1..k).
- g_r = 0 exactly when the prefix is itself order-k balanced (then "decomposable at r").
- A pair of minimal span has g_r ≠ 0 at every cut (Corollary II.6.2).

**Summary.**
1. The homework as literally posed has a negative answer on all three minimal pairs. Lemma II.6.1 holds there only
   *trivially*: every P satisfying both hypotheses has d_i(P) = 0 on the whole prefix or on the whole suffix.
   This is PROVED (paper argument plus exact integer computation, §2); no search is involved.
2. The reason is a clean statement (Proposition U, PROVED). If the suffix matrix at the cut has a k × k minor prime
   to 3, the lemma can only certify prefix-null P. This holds generically, and in particular whenever the suffix
   is 3-adically "generic". Every pair of order 2 or 3 found (613 pairs) ends with |δ_t| = 2.
3. A *level-wise* version of the lemma (II.6.1′, PROVED, trivial) does make one step work on the minimal order-3
   pair, with the digit polynomial P = x = C(x, 3^0) at the cut r = 1. It forces the pair to contain an order-1
   tangent pair in its first two levels and another in its last four (§3).
4. The program cannot produce a recursion M(k) ≥ 3·M(k − O(1)) in the form stated (INFERENCE, §5).
   - Failure of splitting only forces a *suffix* digit to be nonzero, and that is the cheap direction: minimal pairs
     end with gap 2.
   - Exact decompositions, which do give a doubling bound (Proposition D, PROVED), are not forced: REFUTED as a
     universal mechanism at k = 2 and k = 3 by the minimal pairs themselves and the exhaustive lists.

## 1. Data (VERIFIED unless labelled)

- **Pairs.** Exhaustive DFS with exact 3-adic pruning. All translation-primitive tangent pairs (x_0 = 1 < y_0):
  - k = 1: 107375 pairs of span ≤ 26.
  - k = 2: 590 pairs of span ≤ 36.
  - k = 3: 23 pairs of span ≤ 72.
  - Least spans 8, 21, 63, each attained by exactly one primitive pair. This re-confirms M_3(3) = 63 with a
    unique minimal pair; e505's search is exhaustive in span, with no length cap.
  - Next spans at k = 3: 65 (×3), 67 (×3), 68 (×3), 69 (×3), 70.
  - **|δ_t| = 2 for all 590 + 23 pairs of order 2 and 3.** At k = 1: 96973 pairs with |δ_t| = 2, 9476 with 4,
    885 with 6 and 41 with 8.
- **Test polynomials, per pair and per cut.**
  - Explicit family: 3 polynomials at k = 1, 83 at k = 2 and 1407 at k = 3 (for the minimal pairs). It contains:
    - binomial combinations Σ c_j C(x, j) with |c_j| ≤ 3;
    - the Lucas polynomials C(x, 3^s) with 3^s ≤ k;
    - shifted binomials C(x − a, j) for −2 ≤ a ≤ N + 2;
    - products (x − a)(x − b), (x − a)C(x − b, 2) and (x − a)(x − b)(x − c) with a, b, c at or next to the pair's points.
  - Lattice search: for each m the P satisfying (p) form a lattice Λ_m, computed exactly. It is LLL-reduced with
    respect to the prefix values and small combinations are enumerated. This runs on every pair at k = 2, 3; at
    k = 1 it is unnecessary, since P = x is the only P up to scale.
- **Sanity and non-vacuity.**
  - Lemma II.6.1 (uniform m): 0 violations over all P, cuts and pairs.
  - Level-wise form II.6.1′ (§3): 0 violations.
  - Wrong variant "(∞) with 3·3^m": fails 33276 times (k = 2) and 12135 times (k = 3).
  - Wrong variant "(p) with 3^{m−1}": fails 356176, 109959 and 34780 times (k = 1, 2, 3).
  - At k = 1 the 3·3^m variant never fails. Reason (PROVED): if all d_i(P) are even (true for P = x), G_r is even,
    and the lemma holds with (∞) relaxed to |d_i| ≤ 4·3^m. That version has 0 violations; the 6·3^m variant fails
    356176 times.
- **Periodicity lemma (PROVED, Vandermonde + Kummer).** C(x + 3^{m+e}, n) ≡ C(x, n) mod 3^m with e = ⌊log_3 n⌋,
  so every P ∈ Int_k has period 3^{m+⌊log_3 k⌋} mod 3^m.
  - Check: 0 failures in 9360 tests (n ≤ 9, m ≤ 4, −60 ≤ x < 200).
  - Wrong variant, period 3^{m+e−1}: fails in 36/36 (n, m) cases.
  - Consequence: (p) at level m holds for every P ∈ Int_k as soon as 3^{m+⌊log_3 k⌋} divides every suffix gap.

## 2. The lemma as stated (II.6.1) is blind on minimal pairs

Call a split (a P satisfying (∞) and (p) at some m) *prefix-null* if d_i(P) = 0 for all i ≤ r, *suffix-null* if
d_i(P) = 0 for all i > r, and *nontrivial* otherwise. Prefix-null and suffix-null P have G_r(P) = 0 for free. They
span V_r + V^r, where V_r = {P(x_i) = P(y_i), i ≤ r} and V^r is the same condition for i > r.

**Room (PROVED).** At r = 0 a split has G_0 = d_0 = 0, so it is prefix-null. At r = t − 1 it has G = −3^t d_t = 0,
so it is suffix-null. A split with (∞) at m = 0 is prefix-null by the top-coin argument of Lemma II.1.2, since
|d_i| ≤ 2 and Σ_{i≤r} 3^i d_i = 0. So a nontrivial split needs 1 ≤ r ≤ t − 2 and m ≥ 1.

**Proposition U (PROVED, paper).** Let D_suf be the (t − r) × k matrix D[i][j] = ε_i(C(x_i, j) − C(y_i, j)), i > r.
- If D_suf has a k × k minor not divisible by 3, every split at cut r is prefix-null.
- More generally, let a_1 ≤ … ≤ a_ρ be the 3-adic valuations of the elementary divisors of D_suf. If all a_l = 0,
  every split has the form P = 3^m P′ + W with W ∈ V^r integral and |d_i(P′) + 3^{−m} d_i(W)| ≤ 2 on the prefix.

*Proof.*
1. (p) at level m says D_suf c ≡ 0 mod 3^m, where c is the coefficient vector of P.
2. In Smith coordinates this is 3^{m−a_l} | (Vc)_l for l ≤ ρ, and no condition on the kernel coordinates. So
   Λ_m = 3^m ℤ^k + (V^r ∩ ℤ^k) when all a_l = 0. In the unit-minor case ρ = k, so Λ_m = 3^m ℤ^k and P = 3^m P′.
3. Then (∞) reads |d_i(P′)| ≤ 2 on the prefix. The lemma gives G_r(P) = 3^m G_r(P′) = 0, and top-coin forces
   d_i(P′) = 0 for every i ≤ r. ∎

**Rank-2 extension, k = 3 (PROVED, paper).** Suppose the suffix has rank 2 and trivial invariants, V^r = ℤW_0, and
ker g_r ∩ ℤ^3 = ℤW_0 ⊕ ℤU. Then every split is P = 3^m(αW_0 + βU) + λW_0, and it is nontrivial only if β ≠ 0.
So a nontrivial split needs dist_∞(d_pre(U), ℝ·d_pre(W_0)) ≤ 2/|β| ≤ 2. The distance is computed exactly (LP over
breakpoints, with Fractions) and cross-checked on a grid.

**The three minimal pairs (PROVED: the arguments above, with exact integer arithmetic for the minors and the distance).**

| pair | cut r | verdict | g_r | P = x: (m_∞, m_p) | C(x,3): (m_∞, m_p) |
|---|---|---|---|---|---|
| k=1 (1,6)\|(7,8) | 0 | room | [6] | (1, 0) | — |
| k=2 (1,12,19)\|(7,20,21) | 0 | room | [6, 21] | (1, 0) | — |
| | 1 | room | [−18, −351] | (2, 0) | — |
| k=3 (1,16,18,31,52,61)\|(19,22,54,55,62,63) | 0 | room | [18, 171, 969] | (2, 0) | (6, 0) |
| | 1 | Prop U (unit minor) | [0, −162, −1971] | (2, 0) | (6, 0) |
| | 2 | Prop U (unit minor) | [−324, −11664, −217863] | (3, 0) | (9, 0) |
| | 3 | rank 2, dist = 144975/9029 ≈ 16.06 > 2 | [324, 15876, 369117] | (3, 0) | (9, 0) |
| | 4 | room | [−486, −29889, −904203] | (3, 0) | (9, 0) |

Here m_∞ is the least m for which (∞) holds and m_p the largest m for which (p) holds. The lemma needs m_∞ ≤ m_p; it
fails at every cut, for both digit polynomials, by 1 to 9 powers of 3.
- *Trivial* splits do exist. At k = 3, r = 0: 497 prefix-null polynomials (family plus lattice search), spanning V_0
  of rank 2 = rank ker g_0. At k = 3, r = 4: 335 suffix-null ones. So "a digit-type polynomial and a cut where both
  hypotheses hold" exists, but only in the useless sense.
- Per-m view at k = 3, r = 1, over the 1407-member explicit family:
  - (p) holds for all 1407 at m = 0, for 235 at m = 1 and for none at m ≥ 2;
  - (∞) holds for none at m ≤ 1, for 1 at m = 2 and for 8 at m = 3;
  - so both hypotheses never hold together.
  - At r = 2 the gap is wider: (∞) first holds at m = 3, for 1 member.

**Why the digit polynomials miss (PROVED).**
- For P = x the top level has d_t = ±δ_t = ±2, a 3-adic unit. So (p) fails at every m ≥ 1 and every cut, and at
  m = 0 splits are prefix-null.
- For C(x, 3) and |δ_t| = 2, the top level has C(u + 2, 3) − C(u, 3) = u², with u = min(x_t, y_t). So (p) at m ≥ 1
  needs 3 | u; at the k = 3 minimal pair u = 61.
- On the (∞) side, C(x, 3^s) is of size C(N_r, 3^s) on the prefix: m_∞ = 6 and 9 at k = 3.
- This is the tension Lecture II.6 predicted, now with numbers. The (p) side is killed by the *top gap being a unit*,
  not only by (∞) being large.

**k = 1, exactly (PROVED).** P = c·x is the only P, and the best choice is c = ±3^a. A nontrivial II.6.1 split at
cut r holds iff:
- every nonzero suffix gap is divisible by 3^μ, μ = min_{i>r} v_3(δ_i) ≥ 1; and
- max_{i≤r}|δ_i| ≤ 2·3^μ.

In particular 6 | δ_t. Over all 683634 cuts of the 107375 pairs of span ≤ 26, exactly **one** cut splits
nontrivially: (1,6,7,20)|(7,8,25,26) at r = 1, with δ = (−6, −2, −18, −6). The least span of an order-1 pair with a
nontrivial II.6.1 split is therefore 26 (VERIFIED, exhaustive). A hand-built example, (1,6,27,28)|(7,8,9,22), has
span 28.

**Statistics.** Exact verdicts on all cuts:
- k = 1: 214716 room, 468591 Prop U, 327 undecided (suffix invariant ≥ 1; decided exactly by the k = 1 criterion).
- k = 2: 1180 room, 1241 Prop U, 398 undecided.
- k = 3: 46 room, 69 Prop U, 23 dist > 2, 10 undecided.
- On every non-decomposable cut in the data, the span of the II.6.1-certified P equals dim(V_r + V^r). The lemma
  never certifies more than the trivially balanced polynomials (VERIFIED; the search never contradicts the exact
  verdicts).

## 3. A level-wise lemma, and one working step

**Lemma II.6.1′ (level-wise splitting; PROVED, elementary).** Put
- R_pre = Σ_{i≤r} 3^i|d_i(P)|, R_suf = Σ_{i>r} 3^i|d_i(P)|;
- v_pre = min_{i≤r}(i + v_3 d_i(P)), v_suf = min_{i>r}(i + v_3 d_i(P)).

If min(R_pre, R_suf) < 3^{max(v_pre, v_suf)}, then G_r(P) = 0.
*Proof.* G_r ≠ 0 would give 3^{v_3(G_r)} ≤ |G_r|, with v_3(G_r) ≥ both valuations and |G_r| ≤ both sums. ∎
- II.6.1 is the special case v_suf ≥ r + 1 + m, R_pre ≤ 2·3^m(3^{r+1} − 1)/2.
- The gain is that upper suffix levels need less 3-divisibility (level i needs v_3(d_i) ≥ m + r + 1 − i, not m). So
  a unit top gap no longer blocks.

**The step that works (PROVED, exact numbers).** On the minimal order-3 pair, at cut r = 1, with P = x:
- R_pre = 18 + 3·6 = 36;
- v_suf = min(2+2, 3+1, 4+0, 5+0) = 4, from δ_2..δ_5 = −36, −24, −10, −2;
- 36 < 3^4 = 81, so G_1(x) = 0 is *forced*.

So the levels i ≤ 1 are T_1-balanced. The first two levels form an order-1 tangent pair, (1,16)|(19,22) of span 22.
The last four, translated by 17, form an order-1 tangent pair, (1,14,35,44)|(37,38,45,46) of span 46. Both are
checked exactly.

The staircase a_i = i + v_3(δ_i) = (2, 2, 4, 4, 4, 5) is what makes it work: the suffix gaps' valuations drop by one
per level, exactly compensating the weights. At r = 3, lattice polynomials of degree 3 are also certified, with
prefix values around 2.7·10^5 and suffix values 3^9·5 and 3^8·5. The certified span there is rank 2 = rank ker g_3.

Statistics for II.6.1′:
- k = 1: certifies 111416 of the 112328 decomposable cuts (99.2 %).
- k = 2: goes beyond the trivial span on 171 of 2819 cuts, and on each of them reaches all of ker g_r.
- k = 3: goes beyond the trivial span on 27 of 148 cuts.
- By construction it can never reach rank k on a real pair, since g_r ≠ 0.

## 4. Decompositions give doubling, but are not forced

**Proposition D (PROVED, paper).** Suppose the prefix of an order-k pair at cut r is balanced for T_0..T_j, j ≥ 1.
Then:
- the trimmed prefix is an order-j tangent pair of span ≤ max(x_r, y_r);
- the suffix, trimmed at the bottom, rescaled and translated by min(x_{r″}, y_{r″}) − 1, is an order-j tangent pair;
- hence N ≥ M(j) + max(x_r, y_r) − |δ_r| ≥ 2M(j) − |δ_r|.

*Proof.* Translation and a global sign preserve (T). Zero-gap levels contribute nothing. min(x_{r+1}, y_{r+1}) >
min(x_r, y_r). ∎ Checked on every decomposition in the data: both halves are tangent and the inequality holds,
112328 + 145 + 10 cases.

A recursion through exact decompositions would need every order-k pair to have an order-(k − c) decomposition.
**REFUTED** for c = 1:
- the minimal order-2 pair has none (j_r = 0 at both cuts);
- of the 590 order-2 pairs of span ≤ 36, 445 have none;
- none of the 23 order-3 pairs of span ≤ 72 has an order-2 decomposition (max j_r = 1), and 13 of them have no
  decomposition at all.

## 5. Where this leaves the program (INFERENCE)

- Any splitting certificate (II.6.1 or II.6.1′) only ever certifies P ∈ ker g_r, and g_r ≠ 0 on a minimal pair. So
  the "contradiction with minimality" branch cannot fire on actual pairs. It has to be run on a *hypothetical
  shorter* pair, and it needs a mechanism by which shortness forces suffix 3-adic degeneracy (some a_l ≥ 1, i.e.
  all k × k suffix minors divisible by 3).
- The data show no such mechanism. Short pairs are 3-adically generic at the top: |δ_t| = 2 in all 613 pairs of
  order 2 and 3, and 59–63 % of cuts are unit-minor cuts.
- The "forced nonzero digit" the program hoped to charge a factor 3 for is exactly this unit top gap, and it costs
  nothing. Corollary II.3.2 says the top gap *wants* to be small.
- The costly structure is at the *bottom*: Theorem F, and the staircase a_i ≈ const that II.6.1′ exploits at r = 1.
  A working recursion would have to propagate the bottom's 3-divisibility upward level by level. Concretely: prove
  that the staircase a_i = i + v_3(δ_i) cannot drop by more than one per level over long stretches. This is open
  (CONJ-level, no evidence beyond the minimal k = 3 pair).

**New here.** Proposition U and its exact k = 3 rank-2 extension; the exact negative answer on the three minimal
pairs; the k = 1 characterization and the least span 26 of a nontrivially splitting order-1 pair; the level-wise
Lemma II.6.1′ and its working step on the order-3 minimal pair; Proposition D and the refutation of forced
decompositions; the parity-strengthened constant 4·3^m for even d_i. No fresh-agent review yet; the statements in
§2 to §4 are elementary, but the exact-decision code (e505 `exact_split_decision`) is the part most worth auditing.
