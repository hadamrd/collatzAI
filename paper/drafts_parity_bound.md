# Level-wise parity against the real relaxation (Homework II.3)

*Internal draft, 2027-01-02. Homework II.3 of `tangent_pairs_course.md`: "Theorem C uses only 'ν kills polynomials'.
Use the level-wise parity (Lemma II.1.2) to beat the real relaxation, about 4.4k²." Script
`experiments/e536_parity_bound.py` (every number below is printed by one of its subcommands, named in brackets).
Notation of Chapter II, base q = 3 unless stated. Labels as in CLAUDE.md §2. Nothing here is LEAN. Nothing here bears
on the Collatz conjecture.*

## 0. Summary

Lemma II.1.2 gives two facts at every level i: the gap δ_i = x_i − y_i is **even**, and the sign is **tied**,
ε_i = (−1)^{x_i} = (−1)^{y_i}. The question is whether either fact, fed into an archimedean argument, beats the real
relaxation R_3(k) (e493 feasible points 7.5, 19.57, 39.57, 69.2, 109.8 for k = 1..5).

1. **New theorem, Theorem C⁺ (PROVED, paper; fresh review NOT done).** Every base-3 tangent pair of order k ≥ 1 has
   span N ≥ 4k² + 3. In base q ≥ 3: N > 2(q − 1)k² + 2. This replaces Theorem C's 3.24k² by the Markov constant 4k²
   (19, 39, 67, 103 instead of 15, 31, 54, 83 for k = 2..5). The proof is one line longer than Theorem C's: the
   Chebyshev polynomial is stretched over [1, N − 1] instead of [1, N], which is allowed because every point below the
   top level lies at most at N − 1 (letters ≥ 1), while the top dipole sits at N and N − 2. It uses **no** parity and no integrality beyond
   "the last gap is 2 or ≥ 4". So it also holds for the real relaxation and does **not** beat it (it is below R_3(k) for
   every k = 2..5, by 0.6 to 6.8).
2. **Negative result: parity is inert for archimedean arguments when k ≥ 2 (PROVED given exact certificates,
   k = 2..5; INFERENCE beyond). At k = 1 it is not: Proposition 2.2 below proves M_3(1) ≥ 8 > 7.5 from C⁺ plus a
   parity-class spread count, with no carry.**
   - **CORRECTION (2027-01-02, C⁺⁺ review, exact LP certificates):** the "INFERENCE beyond" is false at large k. At k = 15 and k = 20 the L_1 relaxation is infeasible at N*(k) only because of parity and the 1/3 box *together*; dropping either makes it feasible (exact certificates). The exact L_1 ceilings are 906 and 1608 against N* = 905 and 1607, and 3616 against N* = 3612 at k = 30. Float scans suggest an excess of ≈ 0.004k² (k = 30, 40, 50: +4, +6, +10). So parity plus the box is worth a little at large k. It is still far below the relaxation constant ≈ 4.4, so the conclusion "parity as an inequality cannot reach the relaxation" stands (INFERENCE); "inert" does not.
   - Single test function. For the LP relaxation "top level exact, rest = point masses with the parity sign pattern,
     each side of total weight < 3^t/2, each point ≤ 3^{t−1}, integer points, letter gaps kept", the least feasible span
     is exactly 4k² + 3 for k = 2..5, with or without the parity constraints. The upper side is an exact rational
     certificate at N = 4k² + 3, the lower side is Theorem C⁺. So C⁺ is optimal in this class, and parity adds nothing
     to it [`lp`, `lpcert`].
   - Two exact top levels (parity, integer points), rest as above: still 19 and 39 at k = 2, 3 [`lp K 2 … box`].
   - The archimedean shadow of parity inside the real relaxation (same-sign consecutive letters ≥ 2, all gaps ≥ 2,
     opposite-class points ≥ 1 apart): feasible spans 8.0, 20.04, 40.35, 70.02 for k = 1..4 against 7.5, 19.57, 39.57, 69.20
     (VERIFIED feasible points) [`relax`]. Parity costs O(1) there.
   - Mechanism (PROVED, elementary): the real optima use *constructive* coincidences (a point shared by two levels
     i ≠ j with charge 3^i + 3^j) and *twin levels* (shift by 1, same sign). Under the sign tie every coincidence is
     destructive and twins have opposite signs. A unit shift repairs either, at O(1) cost in span (§3).
3. **Where parity does beat the relaxation: through the carries (arithmetic, not archimedean).**
   - k = 1: M_3(1) = 8 > 7.5 (known: Proposition II.4.2, LEAN `Mq1`; the carry 3 | δ_0/2).
   - k = 2: **Proposition 4.2 (PROVED, computer-assisted, exact).** Even gaps alone, through the integrality of the
     linear carries, force N ≥ 20 > 19.567, with real midpoints and *free* signs. The bound 20 is attained by the
     integer even-gap pair (1, 2, 9, 18) | (7, 12, 19, 20) with signs (+, +, −, +), which is not parity-tied. The sign tie
     then gives M_3(2) = 21 [`carry2`, `intdfs`].
   - k = 3: integer points with even gaps and free signs already need span **56** (VERIFIED, exhaustive DFS; tied:
     63; real relaxation 39.57). So about 16 of the 23 units of the integer excess at k = 3 come from integrality of
     the points with even gaps, and 7 from the sign tie. At k = 4 they need > 88 (tied 149, relaxation 69.2)
     [`intdfs`].
4. **Reading (INFERENCE).** Level-wise parity beats the real relaxation only through the 3-adic carry congruences. As
   inequalities, parity is worth O(1) per level, and single-function duality is stuck at 4k² + 3 < R_3(k). A proof of
   M_3(k) ≥ C k² with C > 4.4, let alone of CONJ E, must use the carry congruences at many levels at once. This agrees
   with drafts_m34.md §5 (top-down archimedean search much weaker than bottom-up 3-adic search).

## 1. Theorem C⁺

**Theorem C⁺ (PROVED, paper).** Let q ≥ 3. Every base-q tangent pair (Definition II.1.1) of order k ≥ 1 has span
N > 2(q − 1)k² + 2. For q = 3: **M_3(k) ≥ 4k² + 3.**

*Proof.* t ≥ 1 (one level cannot balance (T_1), since x_0 ≠ y_0). By Lemma II.1.2 |δ_t| is even.

*Case |δ_t| = 2.* Swapping x and y negates every T_j, so assume x_t = N and y_t = N − 2. For i < t the points are
integers with 1 ≤ x_i ≤ x_t − 1 = N − 1 and 1 ≤ y_i ≤ y_t − 1 = N − 3. So every point of the levels below t lies in
[1, N − 1]. Let

  P(x) = T_k(1 + 2(x − (N − 1))/(N − 2)),

which maps [1, N − 1] onto [−1, 1], so |P| ≤ 1 at every point of the levels i < t. By Reformulation II.1.3 (LEAN
`TangentPair.annihilate`),

  q^t |P(N) − P(N − 2)| = |Σ_{i<t} q^i ε_i (P(x_i) − P(y_i))| ≤ 2 Σ_{i<t} q^i = 2(q^t − 1)/(q − 1).

Put s = 2/(N − 2). Then P(N) − P(N − 2) = T_k(1 + s) − T_k(1 − s) = 2 Σ_{j odd} T_k^{(j)}(1) s^j / j!. All
derivatives of T_k at 1 are ≥ 0 (Known: T_k^{(j)}(1) = Π_{i<j} (k² − i²)/(2i + 1)), so the difference is
≥ 2T_k′(1)s = 4k²/(N − 2). Hence 4k²/(N − 2) ≤ 2(1 − q^{−t})/(q − 1) < 2/(q − 1), i.e. N > 2(q − 1)k² + 2.

*Case |δ_t| ≥ 4.* Theorem C (LEAN `TangentPair.span_bound_q`) gives N > 1 + 8/(1 − cos(φ_q/k)). With
1 − cos x ≤ x²/2 this is ≥ 1 + 16k²/φ_q².
- q = 3: φ_3 = π/2, so N > 1 + 64k²/π² ≥ 4k² + 2 + (64/π² − 4)k² − 1 > 4k² + 2 (since 2.48k² > 1).
- q ≥ 4: φ_q = 2 arcsin(1/√(q − 1)) and arcsin y ≤ y/√(1 − y²), so φ_q² ≤ 4/(q − 2). Then
  N > 1 + 4(q − 2)k² ≥ 2(q − 1)k² + 2, because 2(q − 3)k² ≥ 1 for q ≥ 4. ∎

Remarks.
- **Checks** [`cplus`]. Exact fractions: T_k^{(j)}(1) ≥ 0 and f_k(W) := T_k(1 + 2/W) − T_k(1 − 2/W) ≥ 4k²/W for
  k ≤ 40 at W ∈ {4k², 4k² + 1, 2k², k² + 1}; the large-gap inequality for k < 2000 (minimum margin 3.0, at k = 1). On
  the exact minimal pairs k = 1..4 the proof's chain holds literally: (★) = 0 exactly with this P, the rest points lie
  in [1, N − 1], and f_k(N − 2) = 0.667, 0.842, 0.590, 0.436 < 1.
- **Wrong variants.** The statement N ≥ 4k² + 5 fails at k = 1 (M_3(1) = 8). Dropping the key hypothesis (lower-level
  points may reach N, i.e. the normalization of Theorem C on [1, N]) makes the LP relaxation of §2 feasible already at
  N = 16, 32, 54 for k = 2, 3, 4 [`lp K 1 … par_full`]. These are ≈ Theorem C's 15, 31, 54. So the whole gain over
  Theorem C is the letter gap at the top.
- **Against the course's barrier (B∞) / Proposition II.3.3.** The Markov ceiling says no argument with |P| ≤ 1 on
  [1, N] proves more than N > 1 + 2(q − 1)k² at |δ_t| = 2. C⁺ proves N > 2(q − 1)k² + 2, one more. This is no
  contradiction, because P is bounded only on [1, N − 1] and P(N) > 1. The ceiling should be read for that class.
  Asymptotically C⁺ meets the ceiling's constant 2(q − 1). §2 shows that 4k² + 3 is also the exact ceiling of the
  enlarged class at q = 3, k = 2..5.
- **C⁺ is archimedean.** It uses letters ≥ 1 and |δ_t| ∈ {2} ∪ [4, ∞), and nothing else. For real configurations the
  gap window (2, 4) needs one more line (T_k is decreasing on [1 − 6/(N − 2), 1] when N − 2 ≈ 4k², so P(N − δ) ≤ P(N − 2);
  INFERENCE, not written out). Consistently, R_3(k) > 4k² + 2 at every k ≤ 5: 7.5 > 6, 19.57 > 18, 39.57 > 38,
  69.2 > 66, 109.8 > 102.
- Prior art: not searched this session. The course's prior-art box (Erdélyi 2016, via Lemmas 3.5–3.10) gives
  1 + (q − 1)k²; C⁺ doubles it. Novelty of the constant 4 at q = 3: unchecked.
- Lean: C⁺ is a natural small strengthening of `TangentCheb.thmC` / `TangentPair.span_bound` (same Chebyshev API,
  plus the Taylor positivity of T_k at 1). Not attempted.

## 2. The single-function ceiling, with integer points and parity

**The relaxation L_1.** Fix N and a top dipole {x_t, y_t} = {N, N − δ} (δ even, δ < (N − 1)(1 − cos(π/2k))/2 by
Corollary II.3.2, LEAN `corC`). Scale the top weight to 1. The rest is replaced by two nonnegative mass functions:
p on the integers of [1, x_t − 1] (x-side), n on the integers of [1, y_t − 1] (y-side). Constraints:
- the signed measure ν = (−1)^{x_t}(δ_{x_t} − δ_{y_t}) + Σ_z (−1)^z (p(z) − n(z)) δ_z kills ℝ[x]_{≤k} (this is the
  sign tie: an x-point at z carries sign (−1)^z, a y-point the opposite);
- Σp = Σn < 1/2 (the rest weights Σ_{i<t} 3^{i−t} < 1/2 on each side);
- p(z), n(z) ≤ 1/3 (each point carries at most one level on each side, of weight ≤ 3^{t−1}/3^t).
"free": the signs of the rest masses are free (total variation per side < 1/2), which drops the sign tie.
"H = 2": the level t − 1 is also an exact integer parity-tied dipole of weight 1/3, the rest is as above with totals < 1/6
and masses ≤ 1/9, supports below level t − 1; a tie at level t − 1 is covered by the H = 1 problem with total < 1/6.

Every integer tangent pair of span N gives a feasible point (its own rest levels). Any argument that uses only these
constraints (in particular every Theorem C-type argument with one test polynomial) is therefore capped by the least
feasible N.

**Results (HiGHS LP scans; the two endpoints rigorous).**

| k | Theorem C | C⁺ = 4k²+3 | L_1 parity | L_1 free | L_1, rest may reach N (control) | H = 2, parity, box | R_3(k) (e493) |
|---|---|---|---|---|---|---|---|
| 1 | 6 | 7 | **8** | 7 | 7 | – | 7.5 |
| 2 | 15 | 19 | 19 | 19 | 16 | 19 | 19.57 |
| 3 | 31 | 39 | 39 | 39 | 32 | 39 | 39.57 |
| 4 | 54 | 67 | 67 | 67 | 54 | – | 69.2 |
| 5 | 83 | 103 | 103 | – | – | – | 109.8 |

- **Exact certificates (PROVED, computer-assisted; `lpcert`).** At N = 4k² + 3 and top (N, N − 2), an exact rational
  feasible point of L_1 (with parity and the 1/3 box) exists for k = 2, 3, 4, 5. It is re-checked in exact arithmetic
  (every moment, signs, box, side total < 1/2). Examples:
  - k = 2, N = 19: x-side masses 7/48 at 9 and 1/3 at 18; y-side masses 7/48 at 1, 1/4 at 8 and 1/12 at 10. Side
    total 23/48 < 1/2.
  - k = 3, N = 39: x-side 179/3360 at 1, 173/1680 at 29, 1/3 at 38; y-side 1/160 at 9, 3/20 at 11, 1/3 at 28. Side total
    47/96.
  - k = 4 (N = 67, side total 0.4942) and k = 5 (N = 103, side total 0.4969): 7 and 9 points.
- Together with Theorem C⁺ (infeasible at 4k² + 2), the least feasible span of L_1 is exactly 4k² + 3 for k = 2..5.
  **Corollary (PROVED, computer-assisted): no argument that uses only the L_1 constraints, with or without the sign tie,
  proves M_3(k) ≥ 4k² + 4 for k = 2..5.** Since 4k² + 3 < R_3(k) there, such arguments cannot beat the relaxation.
- The H = 2 scans are floating-point LPs (no certificates). They show no gain from a second exact top level:
  VERIFIED, not PROVED.
- The side totals of the certificates approach 1/2 (0.479, 0.490, 0.494, 0.497): the extremal configuration needs
  an almost full budget, as in Theorem C.

**Proposition 2.2 (k = 1: parity beats the relaxation archimedeanly; PROVED, paper).** Every base-3 tangent pair of
order 1 has N ≥ 8. This proof uses C⁺, Corollary II.3.2 and the parity classes, and no carry.
*Proof.* By C⁺, N ≥ 7. Suppose N = 7. Corollary II.3.2 (k = 1) gives |δ_t| < (N − 1)/2 = 3, so |δ_t| = 2. After a
swap, x_t = 7 and y_t = 5, so ε_t = −1 and (T_1) reads Σ_{i<t} 3^i ε_i δ_i = 2·3^t. Each lower level lies in one
parity class, with x_i ≤ 6 and y_i ≤ 4.
- An even level (ε_i = +1) has x_i ∈ {2, 4, 6} and y_i ∈ {2, 4}, so ε_i δ_i = x_i − y_i ≤ 4.
- An odd level (ε_i = −1) has x_i ∈ {1, 3, 5} and y_i ∈ {1, 3}, so ε_i δ_i = y_i − x_i ≤ 2.
Hence Σ_{i<t} 3^i ε_i δ_i ≤ 4 Σ_{i<t} 3^i = 2(3^t − 1) < 2·3^t, a contradiction. ∎
- Without the sign tie the same count allows a level from 1 to 6 (spread 5, either sign), and the free LP is indeed
  feasible at N = 7. The real optimum (span 7.5; x = (1, 2, 5.5), y = (5.5, 6.5, 7.5)) uses two twin lower levels of
  spread 4.5 with the same sign, which the parity classes forbid.
- This is a second proof of M_3(1) ≥ 8 (the first is the carry argument of Proposition II.4.2). It shows that the sign
  tie can act as an inequality, but only at spans where the integer grid is coarse compared with N/k². For k = 2..5 the
  exact certificates above are parity-consistent, so the same idea gives nothing there.

## 3. Why parity is inert as an inequality

**Lemma 3.1 (PROVED, elementary).** Write ν = Σ_z ν(z)δ_z for an integer pair. Then ν(z) = (−1)^z μ(z), with
μ(z) = Σ_{i: x_i = z} 3^i − Σ_{i: y_i = z} 3^i.
1. A point shared by x_i and y_j (i ≠ j; two points of the same sequence never coincide) carries |ν(z)| = |3^i − 3^j|,
   never 3^i + 3^j.
2. If consecutive levels have the same sign, ε_{i+1} = ε_i, then both letters x_{i+1} − x_i and y_{i+1} − y_i are even,
   hence ≥ 2. If the signs differ, both letters are odd.
*Proof.* ν = Σ 3^i ε_i(δ_{x_i} − δ_{y_i}) with ε_i = (−1)^{x_i} = (−1)^{y_i}. (2): x_{i+1} − x_i ≡ 0 mod 2 iff
ε_{i+1} = ε_i, and the same for y. ∎

In the real relaxation (free signs) both patterns are allowed, and the numerical optima use them systematically
(VERIFIED, e493-type runs in `relax`, k ≤ 3):
- k = 1 (span 7.5): x = (1, 2, 5.5), y = (5.5, 6.5, 7.5), signs (+, +, −). Levels 0 and 1 are twins (shift 1, same
  sign), and x_2 = y_0.
- k = 3, L = 4 (span 40.26): x = (1, 13.615, 29.398, 38.258), y = (13.615, 29.398, 39.258, 40.258), signs alternating.
  It is a chain y_0 = x_1, y_1 = x_2 whose shared points carry 1 + 3 = 4 and 3 + 9 = 12.
- k = 3, L = 5 (span 39.567, the best): twins at levels 0, 1 and the constructive coincidence x_3 = y_2 (charge 27 + 9).

Lemma 3.1 forbids exactly these. But moving one point by 1 (z, z + 1 are in different parity classes) restores a
nearly identical measure, at O(1) cost in span. The **parity shadow** of the relaxation measures that cost:
- P: same-sign consecutive letters ≥ 2, every gap |δ_i| ≥ 2.
- PS: P, and points of different sign classes at distance ≥ 1.

| k | R0 (e493) | P | PS | integer truth M_3(k) |
|---|---|---|---|---|
| 1 | 7.5 | 8.0 | 8.0 | 8 |
| 2 | 19.567 | 20.000 | 20.042 | 21 |
| 3 | 39.567 | 40.258 | 40.347 | 63 |
| 4 | 69.204 | – | 70.018 | 149 |

(VERIFIED: feasible points of a local optimizer, so upper bounds on each relaxation; multistart SLSQP, all sign
patterns, lengths L ≤ k + 3 for k ≤ 2, L ≤ 7 for k = 3, and 5 ≤ L ≤ 7 with 3 starts per pattern for k = 4;
residuals < 1e−9. At k = 4 the R0 optimum again has twins at levels 0, 1 and the chain x_3 = y_2, x_4 = y_3.) At k = 1
the shadow already reaches the truth. At k = 3 it gives +0.8 against the +23 needed, at k = 4 +0.8 against +80.
INFERENCE: PS(k) − R0(k) = O(number of levels) = O(k), so parity as an inequality cannot move the
constant 4.4.

## 4. Where parity does beat the relaxation: the carries

**4.1. k = 1.** M_3(1) = 8 > 7.5. Known (Proposition II.4.2, LEAN `TangentLucas.Mq1`). The proof is arithmetic:
the linear carry gives 3 | δ_0/2, so |δ_0| ≥ 6. The real optimum has δ_0 = 4.5.

**4.2. k = 2: even gaps, free signs, real midpoints.**
Setting (drafts_mq2.md Lemma 1, valid verbatim with real midpoints and free signs): half-gaps e_i = δ_i/2 and
d_i = ε_i e_i. If the e_i are integers and T_1 = 0, the carries g_r = Σ_{i≤r} 3^{i−r−1} d_i are integers and
d_i = 3g_i − g_{i−1}. Given T_1 = 0, T_2 = 0 ⟺ Σ_r 3^r g_r Δ_r = 0, with Δ_r = m_{r+1} − m_r ≥ 1 + |e_{r+1} − e_r|
(letters ≥ 1), and N = 1 + |e_0| + Σ_r Δ_r + |e_t| after translation.

**Proposition 4.2 (PROVED, computer-assisted, exact arithmetic).** Let a configuration have real letters ≥ 1, even
integer gaps δ_i, free signs ε_i ∈ {±1}, x_0 ≠ y_0, x_t ≠ y_t, and T_1 = T_2 = 0. Then N ≥ 20. The bound is attained by
the integer configuration x = (1, 2, 9, 18), y = (7, 12, 19, 20), ε = (+, +, −, +) (carries g = (1, 2, −1); gaps
−6, −10, −10, −2). It is not parity-tied, even up to a global sign: ε_i(−1)^{x_i} = (−, +, +, +) is not constant.
*Proof.*
- For fixed carries g and signs, the minimum over Δ is a one-equality LP with lower bounds. Its value is
  Σ lo_r + |S_0| / max{|w_r| : w_r S_0 < 0}, with lo_r = 1 + |e_{r+1} − e_r|, w_r = 3^r g_r and S_0 = Σ w_r lo_r.
- A priori box for N < 20: |e_i| ≤ (N − 1)/2, so |g_r| < (N − 1)/4 < 4.75 (mq2 Lemma 1 consequences).
- Normalization: g_0 ≥ 1 and e_0 = 3g_0 > 0 (swap, and global sign flip of all e_i with the ε_i).
- A depth-first search over g_r ∈ {−4, …, 4} (intermediate zeros allowed, g_0 > 0, g_{t−1} ≠ 0) and all signs, pruned
  by the admissible bound 1 + |e_0| + Σ_{r<R} lo_r + 1 + |e_R|, visits 31 853 nodes. It finds no LP value < 20, in
  exact rational arithmetic [`carry2`]. ∎
- Controls. The true minimal pair g = (1, −1) has LP value 21 = M_3(2). The e493 real point, fed into the same closed
  form with its real carries g = (−1.248, −1.664, 1), gives 19.567 [`controls`].
- Wrong variant (must fail, and does): allowing half-integer carries gives LP value 12 < 20.
- The integer DFS with even gaps and free signs (`intdfs 2 22 free`) also finds exactly 20, and the tied control 21.

So at k = 2 the even-gap half of Lemma II.1.2 beats the relaxation through the integrality of the linear carries
(20 > 19.567), and the sign tie adds the last unit. As a bound for integer pairs, M_3(2) ≥ 20 is weaker than the known
M_3(2) = 21 (exhaustive). The content is the *mechanism*, not the number.

**4.3. k = 3, 4: integer points, even gaps, free signs (VERIFIED, exhaustive DFS; `intdfs`).**
- The search is bottom-up with the carry congruences mod 3 level by level (drafts_m34 (R1), here with free signs),
  ties allowed, stop at closure, normalization x_0 = 1 < y_0.
- Tied control: 8, 21, 63 (the known values) with the known minimal pairs.
- Free signs: 8, 20, **56** for k = 1, 2, 3. The k = 3 pair is x = (1, 4, 5, 19, 22, 45, 54),
  y = (19, 46, 47, 49, 50, 55, 56), ε = (+, −, −, −, +, −, +); it is re-checked exactly.
- k = 4, free signs: no pair of span ≤ 88 (exhaustive, 1.25·10^7 nodes). So the value is > 88 > R_3(4) = 69.2
  (tied: 149).
- Compare e494 (integer points, free signs, gaps of any parity): 5, 12, 30. Even gaps move k = 3 from 30 to 56.
  The sign tie moves it from 56 to 63.

## 5. The three suggested routes, and why they fail

(a) *Parity + carries at the bottom, then Chebyshev.* The Chebyshev inequality is driven by the top level, and level i
enters with weight 3^{i−t}. A lower bound on the bottom levels' total variation (Theorem F: |δ_0| ≥ 18 for
3 ≤ k ≤ 8; LOG: forcing it into the relaxation moves k = 3 only to 40.8) enters archimedean inequalities with weight
3^{−t}. It therefore cannot change the k² constant unless t stays bounded, and short pairs are exactly what Theorem C
controls. Parity at the top is inert (§2: L_1 and H = 2 unchanged by parity). Verdict: fails for a structural reason.

(b) *Carry reformulation at k = 3.* At k = 2 it works (Proposition 4.2) because the midpoints enter linearly. At k = 3,
T_3 = 0 ⟺ Σ_i 3^i d_i (3m_i² + e_i²) = 0 (given T_1 = T_2 = 0; exact identity, since
C(m + e, 3) − C(m − e, 3) = e(3m² + e² − 6m + 2)/3). So each carry pattern gives a nonconvex quadratic program. Not
attempted. The free-sign integer value 56 says the integer-carry route has room at k = 3: a relaxation with integer
carries for j ≤ 3 and real midpoints could land anywhere in [39.57, 56].

(c) *LP with integrality on the lowest levels.* For the same weight reason as (a), exact bottom levels are invisible to
an LP whose objective is driven by the top. Exact *top* levels (H = 2) give nothing either (§2). The integer excess is
not located in any fixed window of levels. This agrees with drafts_m34.md §5: the top-down archimedean search was 10 to
1000 times larger than the bottom-up 3-adic one.

## 6. Table (k ≤ 5)

| k | Thm C (LEAN) | **C⁺ (PROVED)** | single-function ceiling (cert.) | parity shadow PS | R_3(k) (e493) | integer, even gaps, free signs | M_3(k) |
|---|---|---|---|---|---|---|---|
| 1 | 6 | 7 | 8 (Prop. 2.2) | 8.0 | 7.5 | 8 | 8 |
| 2 | 15 | 19 | 19 | 20.04 | 19.57 | 20 (and the LP with real midpoints: 20, PROVED c.-a.) | 21 |
| 3 | 31 | 39 | 39 | 40.35 | 39.57 | 56 | 63 |
| 4 | 54 | 67 | 67 | 70.02 | 69.2 | > 88 | 149 |
| 5 | 83 | 103 | 103 | – | 109.8 | – | > 135 (exhaustive DFS, VERIFIED) |

- For k = 5, C⁺ gives the best *paper* lower bound, M_3(5) ≥ 103 (Theorem C: 83). The exhaustive tied DFS
  (`intdfs 5 135 tied`, 3 542 532 nodes, 227 s) finds no order-5 pair of span ≤ 135, so M_3(5) ≥ 136 > R_3(5) = 109.8
  (VERIFIED; at S = 111: 305 000 nodes). Grep of LOG/drafts_m34: no earlier k = 5 search bound was found.
  The same Python DFS reproduces e534's node count exactly at (k, S) = (4, 100): 1 755 423 (a third independent
  implementation of drafts_m34 (R0)–(R3)). No exact value of M_3(5) is known.
- Bounds that beat R_3(k) with a proof: k = 1 (Proposition II.4.2; also Proposition 2.2) and k = 2 (Proposition 4.2,
  computer-assisted).
  For k = 3, 4, 5 the exhaustive searches beat it (VERIFIED), but no structural proof does.

## 7. Audits, failures, open

- Statement audit of C⁺: (1) exact-fraction checks [`cplus`]; (2) wrong variants fail (N ≥ 4k² + 5 at k = 1; dropped
  letter gap, §1); (3) **fresh-agent review: not done** (this worker cannot spawn one). Until then C⁺ is PROVED (paper),
  unreviewed.
- Proposition 4.2 rests on `carry2` implementing the closed-form LP and the box correctly. Cross-checks: the
  independent integer DFS gives the same 20; the real e493 point reproduces 19.567 through the same closed form; the
  half-integer wrong variant fails.
- The parity-shadow values are local-optimizer upper bounds, not minima. The e493 R_3(k) values are numerical
  feasible points (residual < 1e−9). "Beats R_3" means beats those feasible values, which is conclusive for upper
  bounds.
- Failed or not done: no structural (non-exhaustive) proof of M_3(3) > 39.57; the k = 3 carry QCQP (route (b)); the
  real-point version of C⁺ in the gap window (2, 4) (INFERENCE only); P at k = 4 and P/PS at k = 5 (not run).
- Open: is M_3(k)/k² → ∞? C⁺ shows the archimedean method now sits at 4k², 10 % below the relaxation. Any further
  progress has to be arithmetic.

---

## Review (2027-01-02, fresh referee): HOLDS WITH CAVEATS throughout

- **Theorem C⁺: HOLDS WITH CAVEATS.** Every step is checked. The budget is 2(1 − q^{−t})/(q − 1). All lower points lie in [1, N − 1]. T_k^{(j)}(1) = Π_{i<j}(k² − i²)/(2i + 1) ≥ 0, with equality in 4k²/(N − 2) for k = 1, 2. Strictness comes from 1 − q^{−t} < 1, so N ≥ 4k² + 3 follows as an integer bound. The |δ_t| ≥ 4 case works for q ≥ 3 (it fails at q = 2, hence the hypothesis). No known M_q value violates it, including all 308 values of e506's M_q(2).
  - **CORRECTION (citation):** `TangentPair.span_bound_q` is the |δ_t| ≥ 2 form only. The |δ_t| ≥ 4 case uses `TangentCheb.thmC` + `annihilate`, or paper Theorem II.3.1.
  - **CORRECTION (wording):** "uses no parity" is loose, since evenness of δ_t (Lemma II.1.2) gives the split {2} ∪ [4, ∞). "Holds for the real relaxation" covers real δ_t ∈ (2, 4) as INFERENCE only.
  - The wrong variant 4k² + 5 fails only at k = 1; the data cannot separate +3 from +4. Only the LP certificates show the method stops at +3.
  - Prior art: this is the standard BEK / Erdélyi stretched-T_k device, so novelty is low; the exact constant is probably not in print.
- **Proposition II.3.3:** mis-scoped, not false. It holds for P bounded on [1, N]; the gloss "no argument of this shape" and (B∞) are false as worded. The course now carries a CORRECTION line.
- **LP ceiling: HOLDS WITH CAVEATS.** The k = 2 and 3 certificates were rechecked exactly (moments vanish, the next moment is nonzero, side totals 23/48 and 47/96). By duality, feasibility is exactly the limit of one polynomial plus the budget and box constraints.
  - **CORRECTION (summary item 2):** "letter gaps kept" should read *top gap only*. The LP also drops level pairing (weights exactly 3^{i−t}, each used once) and the nested gaps; the k = 2 certificate is not level-realizable.
  - The "second exact level gives nothing" claim is float-only (VERIFIED).
- **Proposition 4.2: HOLDS.** The witness and the logic were checked. An independent re-implementation (prefix divisibility, no carry variables) finds nothing below 20 (22,994 nodes), and its minimum is exactly 20 at the same witness. Proposition 2.2 (k = 1) also HOLDS.
- **M_3(5): HOLDS, improved.** The independent exact-carry C DFS (tp.c) finds 0 pairs at S = 100, 111, 135, 170, **200**. Node counts at 111 and 135 equal the draft's. The residue key is valid for k ≤ 8 (it first fails at k = 9). **M_3(5) ≥ 201 (VERIFIED).** An S = 230 run was stopped unfinished.


**Update 2027-01-02 (LEAN).** Theorem C⁺ is now `TangentCPlus.M3_cplus` (base 3: 4k² + 3 ≤ N) and `cplus_q` (q ≥ 3: 2 + 2(q−1)k² < N), with `cplus_abstract` and `cheb_gap`; replay passed. Fresh statement audit HOLDS: `IsTangentPair` is faithful, non-vacuous (`TangentExist.exists_pair`), no hidden orientation or t hypotheses, k = 1 abstract constant sharp. Its two extra wrong variants (`cplusq_plus4_fails`, `abstract_2q_fails`) were added to `TangentCPlusAudit`. Whether +3 or +4 is the sharp additive constant is not settled.

---

## C⁺⁺: the sharp form of the same argument (2027-01-02, e542; review pending)

The proof of C⁺ used only the linear lower bound J_k(s) := T_k(1+s) − T_k(1−s) ≥ 2k²s. The argument itself shows more. For a pair with top gap 2 (which parity forces unless the gap is ≥ 4), the top jump J_k(2/(N−2)) must be smaller than the lower-level budget 1 − 3^{−t} < 1. So **M_3(k) ≥ N*(k) := min{N : J_k(2/(N−2)) < 1}**; the gap ≥ 4 case is Theorem C, ≈ 6.48k². **PROVED (paper)**: this is the C⁺ argument with the exact jump.

**Asymptotics (PROVED paper, sketch).** Put 1 + s = cosh u, so u = √(2s)(1 + O(s)). Then T_k(1 + s) = cosh(ku) and T_k(1 − s) = cos(k·arccos(1 − s)). With v = k√(2s) fixed and k → ∞, J_k → cosh v − cos v = v² + v⁶/360 + …. So N*(k) ~ (4/v*²)k², where cosh v* − cos v* = 1:
- v* = 0.99862133827…;
- **4/v*² = 4.01105214433…**

Numbers (VERIFIED, mpmath 40 digits):

| k | 1–9 | 10 | 12 | 15 | 20 | 30 | 50 | 100 | 200 |
|---|---|---|---|---|---|---|---|---|---|
| N*(k) | 4k² + 3 | 404 | 580 | 905 | 1607 | 3612 | 10030 | 40113 | 160445 |
| N* − (4k² + 3) | 0 | 1 | 1 | 2 | 4 | 9 | 27 | 110 | 442 |

Consequences:
- For k ≥ 10 the additive question "+3 or +4" is settled in favour of ≥ +4 (in base 3).
- The leading constant of the one-polynomial method rises from 4 to at least 4.01105. That is still far below the relaxation's ≈ 4.4 and tells us nothing about CONJ E.
- The data are consistent with the LP ceiling 4k² + 3 at k = 2..5: N* = 4k² + 3 there.
- Open: is the stretched T_k optimal in the enlarged one-polynomial class for large k (LP ceiling at k ≥ 10)?

**Is the stretched T_k optimal in the one-polynomial class for large k? (2027-01-02, e542 `lp`; VERIFIED, float LP, review pending.)** Near-optimal, up to O(1). I solved the relaxation L_1 of §2 (top dipole (N, N−2); parity-signed rest, masses ≤ 1/3 per point, side totals < 1/2, supports [1, N−1] and [1, N−3]) in a Chebyshev moment basis. Its least feasible N is the ceiling of every one-polynomial-plus-budget argument:

| k | 2 | 10 | 15 | 20 | 30 |
|---|---|---|---|---|---|
| LP ceiling | 19 (value 23/48, = exact certificate) | 404 | 906 | 1608 | 3616 |
| N*(k) (stretched T_k) | 19 | 404 | 905 | 1607 | 3612 |

~~So 4/v*² = 4.01105 is plausibly the asymptotic constant of the entire method.~~ **CORRECTION (review, same day):** retracted. The ceilings above are now exact (dual certificates for infeasibility, exact vertex reconstruction for feasibility; below N* infeasibility follows from C⁺⁺), so **every base-3 pair of order 15, 20, 30 has N ≥ 906, 1608, 3616 (PROVED, computer-assisted, exact)**, which beats C⁺⁺. The excess over N* grows like ≈ 0.004k² (float, k = 30–50) and comes from parity plus the box together; with free signs, or with box 1/2, the ceiling is only N* + 1. **CORRECTION (Chapter IV review, same day):** precisely, at k = 15 and 20 dropping either constraint makes the relaxation feasible *at* N* (exact certificates), so there the ceiling of the weaker class is exactly N*; "N* + 1" is the float value at k = 30, 40, 50 only. The stretched T_k is essentially sharp for the pure "one polynomial + total budget" class, but not once parity and the box are added. The constant of the parity+box class is plausibly ≈ 4.015 (INFERENCE), still far below 4.4.

**CORRECTION (numerics of e536 `lp`):** the binomial-moment-basis LP is numerically unreliable at large k. At k = 15 it reports "feasible" at N = 880, below the Lean bound 4k² + 3 = 903, which is impossible. Every claim in §2 used k ≤ 5 with exact rational certificates and is unaffected. For k ≥ 10 use e542 `lp`; it passes the controls (k = 2 reproduces 23/48, and N below 4k² + 3 is infeasible at k = 15).


### Review of C⁺⁺ (2027-01-02, fresh referee): C⁺⁺ HOLDS WITH CAVEATS; the LP reading FAILED and was corrected above

- **Argument.** Test polynomial, signs, budget (J ≤ 1 − 3^{−t}) and monotonicity are all checked. J is strictly increasing in s for s ≤ 2 (Markov), so it decreases in N.
- **Rigorous asymptotics.** Termwise, T_k^{(j)}(1)s^j/j! ≤ (2k²s)^j/(2j)!, so **J_k(s) ≤ cosh v − cos v for all k** (v = k√(2s)). This gives N*(k) = 4k²/v*² + O(1); in fact N* = ⌊2 + 4k²/v*²⌋ + 1 for k ≤ 60, except k = 33 and 53, where it is one less. The same bound shows Theorem C's gap ≥ 4 case exceeds N* for every k, since (64/π² − 4/v*²)k² ≥ 2.47.
- **Exact table.** Every N* was reproduced in Fractions (checked at N* − 1 and N* for k ≤ 60, 100, 200). The closest call is a margin of 7e−7.
- **"+4 for k ≥ 10"** is PROVED (paper) for all k ≥ 10, by the linear + cubic Taylor terms at N = 4k² + 3. It is not uniform in k: k = 3..5 rest on DFS, and k = 6..9 are open.
- **Novelty:** low (Chebyshev outside the interval; Mehler–Heine-type scaling). The constant 4.01105 is an exercise.
- **LP:** the encoding matches L_1. The e536 k = 15 result is confirmed to be a numerical failure. Exact ceilings are 404, 906, 1608, 3616, and "3613–3616" is corrected.
