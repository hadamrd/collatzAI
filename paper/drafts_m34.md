# M_3(4) = 149 (Homework II.2)

*Draft, 2027-01-02. Answers Homework II.2 of `tangent_pairs_course.md` ("Compute M_3(4) exactly; is it 141?"). Code:
`experiments/c/e534_m34_search.c` (search), `experiments/e534_m34.py` (driver, exact verifier, controls). Labels as in
CLAUDE.md §2. Nothing here is LEAN. This note does not bear on the Collatz conjecture.*

## 0. Result

**Theorem (VERIFIED, exhaustive computation over all lengths).** M_3(4) = 149. Up to the free value c of one tie
level, exactly one translation-primitive pair (x_0 = 1 < y_0) has span 149, and none has a smaller span:

  x = (1, 16, c, 26, 29, 39, 64, 82, 105, 145, 147),  y = (19, 22, c, 32, 67, 87, 96, 102, 125, 135, 149),  c ∈ {23, 24, 25}.

As words: (1, 15, c−16, 26−c, 3, 10, 25, 18, 23, 40, 2) | (19, 3, c−22, 32−c, 35, 20, 9, 6, 23, 10, 14).

- The order is exactly 4: T_0 = … = T_4 = 0 and T_5 = 7370411238. Checked in exact integers from the raw
  Definition II.1.1 for all three values of c (`e534_m34.py verify`).
- Length 11 (t = 10). Gaps δ_i = x_i − y_i = (−18, −6, 0, −6, −38, −48, −32, −20, −20, 10, −2).
- First gap: δ_0 = −18, so Theorem F (δ_0 ≡ 0 mod 18) is sharp at k = 4 as well. Last gap: δ_t = −2.
- Level 2 is a tie (x_2 = y_2). It contributes nothing to any T_j, but the carry must be ≡ 0 mod 3 there. Its value
  is free in (max(x_1, y_1), min(x_3, y_3)) = (22, 26), which gives the three variants. The search reports these as
  three pairs (they are distinct sequences); there is no tie-free pair of span ≤ 150.

So the answer to "is it 141?" is **no**. The earlier bound "M_3(4) ≥ 141 among words of length ≤ 40" (LOG 2027-01-01,
from the e486 weight null result) is consistent: the minimal pair has weight 3^{11}·2^{−296} ≈ 1.39·10^{−84} < 10^{−82}.

| k | M_3(k) | length t+1 | δ_0 | δ_t | T_{k+1} | Theorem C bound | real relaxation R_3(k) (e493) |
|---|---|---|---|---|---|---|---|
| 1 | 8 | 2 | −6 | −2 | −18 | 6 | 7.5 |
| 2 | 21 | 3 | −6 | −2 | 524 | 15 | 19.6 |
| 3 | 63 | 6 | −18 | −2 | 206712 | 31 | 39.6 |
| 4 | **149** | 11 | −18 | −2 | 7370411238 | 54 | 69.2 |

Ratios M_3(k)/M_3(k−1) = 2.63, 3.00, 2.37. Four values cannot separate CONJ E (exponential) from fast polynomial
growth. INFERENCE only: M_3(4)/R_3(4) = 2.15, against 1.07, 1.07, 1.59 for k = 1, 2, 3, so the integer problem keeps
pulling away from the real relaxation.

## 1. Setting

A tangent pair of order k (Definition II.1.1, Lean `TangentPair.IsTangentPair`):
- x_0 < … < x_t and y_0 < … < y_t are positive integers, with x_0 ≠ y_0 and x_t ≠ y_t;
- T_j = Σ_{i≤t} 3^i ((−1)^{x_i} C(x_i, j) − (−1)^{y_i} C(y_i, j)) = 0 for 0 ≤ j ≤ k.

The span is N = max(x_t, y_t). Write c_j(n) = (−1)^n C(n, j) and b_i = (c_j(x_i) − c_j(y_i))_j. Write
T_j^{(≤L)} for the partial sum over levels 0..L.

## 2. Pruning rules, each a necessary condition

**(R0) Normalization. PROVED (paper).** Every pair of span ≤ S can be translated to one with min(x_0, y_0) = 1 and
swapped so that x_0 = 1 < y_0. Its span stays ≤ S, and it is still a tangent pair of the same order.
*Proof.*
- Swap: exchanging x and y negates every T_j.
- Translation by an integer c, keeping the points positive: (−1)^{x+c} = (−1)^c (−1)^x, and by Vandermonde
  C(x + c, j) = Σ_{l≤j} C(c, j − l) C(x, l).
- So T_j(translated) = (−1)^c Σ_{l≤j} C(c, j − l) T_l(original). This system is triangular with unit diagonal, so
  the translated pair has T_0 = … = T_k = 0 if and only if the original does.
- Equivalently, by `TangentPair.annihilate` and `TangentSplitCor.annihilate_converse` (both LEAN), tangency of order
  k means that the signed measure ν kills every real polynomial of degree ≤ k, and that class is translation
  invariant. ∎

**(R1) Carry integrality, level by level. PROVED (paper).** For every L ≤ t and j ≤ k, 3^{L+1} divides T_j^{(≤L)}.
*Proof.* T_j^{(≤L)} = −Σ_{i>L} 3^i b_{i,j}, and every term on the right is a multiple of 3^{L+1}. ∎

- This is the carry divisibility G_L(P) ≡ 0 mod 3^{L+1} of Lecture II.6 for P = C(x, j), j ≤ k. Those P span Int_k
  over ℤ (Pólya; Known), so the binomials already give the full condition for every integer-valued P of degree ≤ k.
- Implementation: keep the normalized carry g = T^{(≤L−1)}/3^L ∈ ℤ^{k+1}. Level L with points (x, y) is allowed iff
  g_j + c_j(x) − c_j(y) ≡ 0 mod 3 for all j ≤ k. The new carry is (g + b)/3.
- **Residue lemma. PROVED (Lucas), also checked at run time for n ≤ S.** For j ≤ 4, c_j(n) mod 3 depends only on
  n mod 18: the parity, plus the base-3 digits n_0 and n_1 through C(n, j) ≡ C(n_1, j_1)·C(n_0, j_0). For k ≥ 3,
  the key n mod 18 ↦ (c_j(n) mod 3)_{j≤k} is injective; the C code aborts if it is not. So, given x and g mod 3,
  y mod 18 is unique, and for k = 4 only about 2 of the 18 residues of x admit any y.
- Special cases, which are therefore *implied* by (R1) and need no separate rule:
  - j = 0 gives parity coupling (Lemma II.1.2, LEAN `TangentPair.parity_coupling`).
  - L = 0 gives Theorem F: δ_0 ≡ 0 mod 18 at k = 3, 4 (LEAN `TangentLucas.thmF`). Here y_0 ≡ x_0 mod 18 because the
    key is injective.

**(R2) Span.** All points are ≤ S.

**(R3) Stop at closure. PROVED (paper).** Suppose that after some level L the carry is 0 and x_L ≠ y_L. Then levels
0..L already form a tangent pair, of span max(x_L, y_L) ≤ S. Any pair that extends this prefix has span at least
that large. So for the *minimum* it is enough to record the prefix and not extend it. With stop = 0 the code extends
such prefixes anyway; that mode is used for the count controls.

**Exhaustiveness. PROVED (paper), given that the code implements the rules.** Take any order-k pair of span ≤ S,
normalized by (R0). Each of its prefixes satisfies (R1) and (R2). So the DFS, which tries every (x_L, y_L) with
x_L > x_{L−1}, y_L > y_{L−1}, both ≤ S, in the residue classes allowed by (R1), visits its whole path. The only
exception is a path cut at a closed prefix by (R3), which is then reported with a span that is no larger. No length
cap is needed: every level raises both x and y, so t < S, and the tree is finite.

**Not used for pruning** (checked on the output only):
- Theorem C (LEAN `TangentPair.span_bound`: N > 53.5 at k = 4);
- Corollary II.3.2 (LEAN `TangentChebCor.corC`: |δ_t| < (N − 1)(1 − cos(π/8))/2, i.e. |δ_t| ≤ 4 at N = 149).

They constrain only the last level, whose nodes are leaves of the tree, so they save almost nothing. Both hold on
every reported pair (asserted in `verify`).

**(R3′) State-Chebyshev lemma (optional pruning, used as a cross-check). PROVED (paper).**
- *Setting.* After level L, let g(P) = Σ_{i≤L} 3^{i−L−1} ε_i (P(x_i) − P(y_i)). Let lo = min(x_L, y_L) + 1. Suppose
  the pair continues to a top level t > L, with N = max(x_t, y_t) and s = |x_t − y_t|.
- *Claim.* Let Q be any real polynomial of degree ≤ k with |Q| ≤ B on [lo, N] and |Q(N) − Q(N − s)| ≥ B. Then
  |g(Q)| ≥ |Q(N) − Q(N − s)|.
- *Proof.*
  - Annihilation (LEAN `annihilate`) gives g(Q) = −Σ_{n=0}^{u} 3^n d_{L+1+n}(Q), where u = t − L − 1 and
    d_i(Q) = ε_i (Q(x_i) − Q(y_i)).
  - Every future point lies in [lo, N], so |d_i(Q)| ≤ 2B for i < t.
  - Hence |g(Q)| ≥ 3^u |d_t(Q)| − (3^u − 1)B ≥ |d_t(Q)|, because |d_t(Q)| ≥ B. ∎
- *Use.* Test Q = W^m T_m((2x − A − N)/W), with W = N − A, A ≤ lo and m ≤ k; this is exact integer arithmetic. A
  node is pruned iff every candidate top (N, s) is killed by some test. The candidates are: N from max(x_L, y_L) + 1
  to S; s even; 2 ≤ s ≤ N − lo; and s < (N − 1)(1 − cos(π/2k))/2 (`corC`).
- *Performance.* The rule is valid: all count controls below are unchanged with it. But at k = 4 it removes only
  about 40 % of the nodes and costs 3–7× in time, so the production search does not use it.

## 3. Runs (2 threads, `run_capped.sh --mem=4 --rss=4 --cores=2`; RSS is a few MB, since the DFS stores no states)

Nodes counted for k = 4, stop = 1, all lengths:

| S | nodes | pairs found | wall |
|---|---|---|---|
| 60 | 3 897 | 0 | <1 s |
| 80 | 89 756 | 0 | <1 s |
| 100 | 1 755 423 | 0 | <1 s |
| 120 | 34 251 499 | 0 | 1 s |
| 141 | 771 435 766 | 0 | 14 s |
| 150 | 2 937 404 762 | 3 (all span 149) | 58 s |
| 160 | 12 991 979 359 | 9 (spans 149 ×3, 154 ×4, 156, 160) | 379 s |

- The tree grows by about ×4.4 for every +10 in S, i.e. about e^{0.148 S}.
- At S = 150 with (R3′) switched on (the same code path except the extra pruning; a different tree of 1.97·10^9
  nodes, 254 s), the search finds exactly the same 3 pairs.

**All order-4 pairs of span ≤ 160** (VERIFIED: exhaustive, each re-verified exactly). Translation-primitive, x_0 = 1:

| N | t | x | y | T_5 |
|---|---|---|---|---|
| 149 | 10 | (1,16,c,26,29,39,64,82,105,145,147) | (19,22,c,32,67,87,96,102,125,135,149), c = 23, 24, 25 | 7370411238 |
| 154 | 8 | (1,13,28,80,87,126,132,143,152) | (19,43,58,116,125,140,142,153,154) | −117889452 |
| 154 | 14 | (1,16,c,26,58,75,76,100,110,137,143,144,146,153,154) | (19,22,c,32,38,39,48,52,68,93,97,126,128,141,152), c = 23, 24, 25 | 115897918932 |
| 156 | 10 | (1,7,27,28,43,80,107,130,146,155,156) | (37,49,63,76,77,94,97,126,134,145,154) | 2125108710 |
| 160 | 10 | (1,2,34,69,70,98,99,101,137,151,158) | (55,56,58,63,64,80,81,117,127,159,160) | −2190629502 |

- Every one has order exactly 4 and |δ_t| = 2.
- First gaps: δ_0 = −18, −18, −18, −36, −54. All are multiples of 18, and not all are multiples of 54 (this is why
  the wrong variant fails).
- One span-154 pair shares its first four levels (1, 16, c, 26) | (19, 22, c, 32) with the minimal pair.
- This table lists pairs with no closed proper prefix. It omits extensions of a shorter pair, which stop = 1 does
  not extend. A rerun with stop = 0 (12 991 985 767 nodes, 381 s) gives the same 9 pairs: no extension closes within
  span 160. So the table is the **complete list** of translation-primitive order-4 pairs of span ≤ 160 (VERIFIED).

## 4. Controls

All are run by `python3 e534_m34.py controls` (2 s). All PASS.
1. **Same code at k = 1, 2, 3, stop = 0.** 107375, 590 and 23 pairs of span ≤ 26, 36 and 72: the e505 counts
   (drafts_split_program.md §1). Least spans 8, 21, 63.
2. **k = 3, stop = 1, S = 72.** The unique minimal pair is (1,16,18,31,52,61) | (19,22,54,55,62,63). The next spans
   are 65 (×3), 67 (×3), 68 (×3), 69 (×3), 70, as e505 found. Every reported pair is re-verified exactly.
3. **Independent implementation, the e505 `gen` (Python, written in an earlier session).** DFS node counts agree
   *exactly* with the C code: 2005714 (k = 3, S = 72), 399090, 1755423 and 7761611 (k = 4, S = 90, 100, 110).
4. **Second independent check, `py_dfs` in e534_m34.py.** It uses no residue tables: every y of the right parity is
   tried and the partial sums are tested directly mod 3^{L+1}. Node counts and pair lists agree exactly at (k, S) =
   (2, 30), (3, 50), (4, 60), (4, 70).
5. **Wrong variant (non-vacuity).** Adding the invalid rule δ_0 ≡ 0 mod 54 loses every pair: k = 3, S = 72 finds
   none (so the 63 pair is missed), and k = 4, S = 150 finds none (so the 149 pair is missed).
6. **Exact verification of the minimal pairs** from the raw definition, with Python integers: order 4, T_5 as above.
   Theorem C, Corollary II.3.2 and Theorem F hold on them.

## 5. What failed

- **Top-down search.** It starts from the top gap (|δ_t| ≤ 0.038(N − 1)) and, at every level, prunes with the
  dual-ball condition: the carry is the functional of a measure of total variation < 1 on [1, max − 1]. It is
  exhaustive and reproduces M_3(2) = 21 and M_3(3) = 63. But its tree is far larger than the 3-adic bottom-up one:
  - 1.8·10^7 nodes at k = 4, N = 100 (bottom-up: 1.8·10^6);
  - 8.6·10^9 nodes at N = 141 even when cut at height 70.
  INFERENCE: the archimedean constraints are much weaker than the level-wise 3-adic ones on this range. This fits
  Lecture II.5: integrality enters through the carries.
- **(R3′)** is valid but not cost-effective (§2).
- For the record, the earlier e492 Dijkstra hit MemoryError from edge storage. The DFS here stores nothing.

## 6. Observations (labels as given)

- **Shared start.** Both the order-3 and the order-4 minimal pairs begin with (1, 16) | (19, 22). That prefix is
  itself an order-1 pair (carry g^{(1)} = 0 after level 1). Observation, VERIFIED on these two pairs only.
- **Staircase.** The staircase i + v_3(δ_i) of the order-4 pair is 2, 2, –, 4, 4, 6, 6, 7, 8, 9, 10, nondecreasing
  (compare Theorem F's staircase in drafts_split_program.md). Observation.
- **Consequence for the ladder.** INFERENCE, Heuristic as in Lecture II.1; it has not been checked against e485's
  exact core convention (tie levels, multiplicity 3).
  - The order-4 rung is governed by pairs of total ≈ 296, weight ≈ 1.4·10^{−84} (three tie variants, so about
    4·10^{−84}).
  - This is far heavier than the ≈ 10^{−112} that the "×3.25 per decade" tree extrapolation predicted
    (LOG 2027-01-01, θ^{(4)} entry).
  - So θ^{(4)} − ½ is plausibly of order 10^{−84}, not 10^{−112}.
  - The exponents −3.3, −10.6, −34.5, −83.9 grow by factors 3.2, 3.3, 2.4.

## 7. Caveats

- VERIFIED, not LEAN. Exhaustiveness rests on the C code implementing (R0)–(R3); the pruning lemmas themselves are
  PROVED (paper). The evidence is: exact agreement of node counts with two independent implementations on smaller
  cases; the k ≤ 3 counts; the (R3′) run reaching the same pairs by a different tree; the wrong variant failing; and
  exact re-verification of every reported pair. A Lean certificate would have to replay about 3·10^9 nodes, which
  is out of reach for `decide`. A smaller certificate would need a much stronger pruning rule.
- Arithmetic: int64 carries; |c_j(n)| ≤ C(160, 4) ≈ 2.6·10^7, so there is no overflow. Integer division by 3 is
  exact by construction.
- A fresh adversarial review of this note and of the code has not been done yet.
