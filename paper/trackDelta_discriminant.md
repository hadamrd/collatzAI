# Track Δ: 3-adic roots of collision polynomials (e228). Nothing here is a statement about Collatz itself.

Script: `experiments/e228_discriminant_roots.py` (modes t1, roots, dist, twovar, tvgrid; every run capped at 1 GB and 10% CPU, peak 0.6 GB).
P_{w,w'}(g) = Σ_{j<k} 3^j (h^{S_j} − h^{S'_j}), with h = g^{−1}. A common prefix u factors out as P_{uv,uv'} = 3^{|u|} h^{ΣS(u)} P_{v,v'}. So **every root set is the root set of a primitive pair** (a_1 ≠ a'_1), and d := |a_1 − a'_1|.
Sizes: roots mod 3^12, all 354294 units, every primitive pair of length k ≤ 5 with letters ≤ 5 (3.9M pairs at k = 5, 470 s). k = 6 would cost 6× that.
Distances: mod 3^19 in int64, k ≤ 7, letters ≤ 6 (≤ 5 at k = 7), the 7 named g plus 200 random units (seed 228). The task's "30 random units" became 200, for percentiles.

## 1. Checks against BetT1 (VERIFIED)
- **Per-pair check.** Mod 3^8 (k = 3) and mod 3^9 (k = 4, 156250 pairs) there are 0 violations: same parity and 3 ∤ d gives exactly one minus-half root; odd d gives none; 3 ∤ d gives a single plus-half root, at h = 1.
- **Count check.** Mod 3^12 for k ≤ 5, the minus-half root count equals the number of even-d pairs exactly (e.g. 1562500 at k = 5).
- **Plus half.** Every pair vanishes at g = 1. When 3 | d (d = 3), the roots are non-simple clusters at 1: per-pair residue counts are 3, 9, 27, … up to 729.

## 2. Clustering (VERIFIED numerics + PROVED lemma)
**Lemma (PROVED on paper from the BetT1 isometry, 3 lines; not in Lean).** Take an even-d pair with minus-half root ρ. Then v_3(1+ρ) = v_3(P(−1)) = min{ j : S_j ≢ S'_j mod 2 } ≤ k−1. If all partial-sum parities agree, ρ = −1 exactly.
Proof: P(−1) = Σ 3^j c_j with c_j ∈ {0, ±2}, and v(P(h)) = v(h − ρ) on the minus half.
- **Minus half (k = 5, mod 3^12).** Share of roots at v(g+1) = s:

  | s | 1 | 2 | 3 | 4 | 5..11 | 12+ (exactly −1) |
  |---|---|---|---|---|---|---|
  | roots | 0.480 | 0.250 | 0.130 | 0.067 | 0 | 0.073 |
  | Haar | 0.667 | 0.222 | 0.074 | 0.025 | | |

  - Ratio to Haar is 0.72, 1.12, 1.75, 2.73: roots follow a ~2^{−s} law instead of 3^{−s}, so the pull toward −1 is mild.
  - At θ = 1/2 and θ = 0.6 the weighted shares are the same within ±0.05. The atom at −1 holds 10.0% of the weight at θ = 0.6.
  - The gap s ∈ [k, M−1] is exactly empty, as the lemma predicts.
- **Plus half.** By T1, apart from h = 1 itself, all residues come from d = 3 clusters. Their mass is about 0.07 per shell s = 1..11, i.e. about 3^s × Haar, so they **pile up hard at +1**. h = ±1 exactly carries 23% of all root mass at θ = 1/2.
- **Verdict.** Minus-half roots are spread (2-adic parity law) plus an atom at −1. Plus-half roots are all torsion-degenerate.

## 3. Distance from g to the root set, D_k(g, m) (VERIFIED numerics)
- **Baseline.** By T1 the Haar mean on the minus half is exactly W_even·3^{1−m}. The 200-unit mean reproduces it (0.95–1.00 for m ≤ 8).
- **The clean level is m = k.** There D_k equals the exact level-k primitive collision mass of the letter-truncated μ_θ.
- **Collatz g = 2, ratio D/Haar (percentile among 108 random minus-half units):**

| k | θ=1/2 | θ=0.6 | θ=0.3 | rnd median θ=0.3 | EP share θ=1/2 / 0.6 / 0.3 | θ=0.3 excl. EP |
|---|---|---|---|---|---|---|
| 3 | 0.655 (.27) | 0.664 (.15) | 0.757 (.48) | 0.757 | .90 / .81 / .99 | 0.006 |
| 4 | 0.660 (.40) | 0.645 (.17) | 1.124 (.67) | 0.587 | .61 / .43 / .90 | 0.114 |
| 5 | 0.661 (.41) | 0.634 (.11) | 1.662 (.82) | 0.503 | .35 / .18 / .80 | 0.330 |
| 6 | 0.663 (.41) | 0.629 (.10) | 2.451 (.94) | 0.516 | .22 / .07 / .78 | 0.533 |
| 7 | 0.679 (.45) | 0.604 (.16) | 3.702 (.98) | 0.500 | .18 / .04 / .78 | 0.816 |

- Controls: g = 5, 11, 14 at m = k sit at percentiles .27–.89 for all θ and k (e.g. k = 7, θ = 0.3: ratios 0.50 for g = 5, 0.91 for g = 11).
- **θ = 1/2 and 0.6:** g = 2 is **typical**, slightly below the median, at every k.
- **θ = 0.3:** g = 2 is **anomalous and growing**, ×1.48 per level. This matches the R_n growth of lq_3adic §11.1.
- EP = truncations of exact rational coincidences of eventually periodic infinite words (prefix ≤ 4, period ≤ 2), e.g. (a+2, 1^∞) ~ (a, 2, 1^∞).
  - There are 254–760 such pairs at g = 2 and **0** at g = 5, 11, 14, 7, 4, 10.
- Excluding EP brings g = 2 back to typical at θ = 0.3: percentile .00, .00, .00, .52, .66 for k = 3..7.
  - **But the remainder also grows about ×1.5 per level.** INFERENCE: it is the same mode, carried by longer-preperiod or low-height relations that the EP enumeration misses (lq_3adic §11.2). EP pairs explain 78–99% of the excess at k ≤ 7, not all of it.
- **Deep near-roots (m > k) are depleted at g = 2.** Examples: k = 5, m = 10, ratio 0.04; k = 7, m = 12, ratio 0.14. Both are at percentile 0.00. Unweighted max_pairs v_3(P(2)) is 14 at k = 5 and 16 at k = 7, against 12–17 and 17–19 (capped) for random units.
  - PROVED (trivial): P(2) ≠ 0, because Y_w(2) has 2-adic valuation −S_{k−1} and N_w = Σ 3^j 2^{S−S_j} determines w. Hence 2^{max S} P(2) is a nonzero integer of size ≲ 3^k 2^{max S}, and v_3 is at most log_3 of that.
  - INFERENCE: this archimedean height cap causes the depletion. At g = 2, deep collisions are structured (exact EP) rather than accidental.

## 4. Link to the generator-2 slowdown (INFERENCE)
- On the minus half only even d collide (T1). The d = 2 share is similar for g = 2, 5, 11, 14 (0.78–0.88 at m = 3), so the d-split does not single out 2.
- What singles out 2 is the EP-exact family (Syracuse identity φ_{a+2}(4y+1) = φ_a(y) plus rational tails), plus low-height continuations. That family is absent for the other tested generators.
- It dominates the m = k excess where the L² slowdown is strong (θ = 0.3). It is a minority, but still present, at θ ≥ 1/2.

## 5. Two variables: φ_a(y) = g^{−a}(t y + 1), Collatz point (g, t) = (2, 3) (mode twovar)
- **(i) Exact overlaps at (2,3).** EP words have prefix ≤ 3, period ≤ 2, letters ≤ 4 (1024 words). There are 32 exact overlap pairs with different first letters.
  - VERIFIED: their numerators (Y_u − Y_u')(g, t) give **15 distinct irreducible curves through (2,3)**, with pairwise non-proportional gradients, so they cross transversally.
  - PROVED (algebra; sympy agrees): the lead's family (a+2, 1^∞) vs (a, 2, 1^∞) has numerator (g−1)(g+1−t). So it persists exactly on **g = t − 1**, gradient (−1, 1).
  - **g² = t + 1 is not an overlap curve in this list** (its gradient (4, −1) matches none). Reason (PROVED): the Syracuse identity φ_{a+2}(g²y + (g²−1)/t) = φ_a(y) holds for all (g, t). An overlap also needs a tail relation, and that relation is what cuts out a curve. "4y+1" is only the value of the offset at (2,3).
  - The other curves have degree 3–9, e.g. g³ + g² = gt + 2t, gradient (−13, 4).
- **Is (2,3) special?** VERIFIED, small search, same enumeration: (2,3) has 32 overlaps, (−2,3) has 9, (4,5) and (3,4) have 2 each (both on g = t − 1). (4,3), (5,3), (7,3), (2,5), (3,5), (6,5), (3,2), (2,1) and (5,4) have 0.
  - So (2,3) is a **multiple transversal intersection point** of overlap curves; the line g = t − 1 is only one of them. INFERENCE: it may lie on infinitely many.
- **(ii) Finite pairs** (k ≤ 4, letters ≤ 3, 2460 primitive pairs, sympy factor_list):
  - **No factor vanishes at (2,3)**, consistent with P(2) ≠ 0 above.
  - (g − 1) divides every P. The other factors are 1206 distinct irreducibles, mostly of total degree 5–8; low-degree ones are few (g+1, g²+t, g+t, t−g², …, none through (2,3)).
  - The nearest real zeros on t = 3 are at |g − 2| ≈ 0.006 (e.g. g⁶ = g²t² + t³).
  - Reading (INFERENCE): for finite words the bad locus near (2,3) looks **generic**, a large family of high-degree curves. The structure (low-height, many curves through (2,3)) only appears for infinite eventually periodic words, i.e. in the limit.

## Open
- Extend EP to prefix ≤ 6 and period ≤ 3. Test whether the θ = 0.3 remainder then shrinks toward the random median.
- Count overlap curves through (2,3) as the EP size grows (finite or not?).

## 6. Crossing multiplicity, orders (12) (script `experiments/e231_crossings.py`)
Fixed cutoff for every point: EP infinite words, prefix ≤ 3, period ≤ 2, letters ≤ 4 (1024 words). Overlap curves = irreducible factors of numer(Y_u − Y_u') through the point.

**Table (VERIFIED):**

| Point | Where | Exact overlaps | Distinct curves |
|---|---|---|---|
| (2,3) | on g = t−1 | 32 | **15** |
| (4,5), (6,7), (8,9) | on g = t−1 | 2 each | 1 each (the line) |
| (−2,3) | on g² = t+1 | 9 | 9 |
| (2,7) | off both | 1 | 1 |
| (2,5), (4,3), (5,3), (7,3) | off both | 0 | 0 |
| (3,8), (−3,8), (4,15) | on g² = t+1 | 0 | 0 |

**Verdict on (2,3).**
- (2,3) is the maximal crossing point among these.
- g = t−1 explains only 1 of its 15 curves, and the other 14 pass through no other tested point.
- g² = t+1 does not explain the extras either: none of the 14 passes through (−2,3).
- INFERENCE: the extras come from periodic tails whose fixed-point denominator g^s − t^r is a unit at (2,3). These are 2−3 (period 1^∞, value −1), 4−3 (2^∞, value 1) and 8−9 ((12)^∞, (21)^∞, values −7 and −5). 13 of the 14 extra curves use such tails.
- PROVED (classical, Gersonides): |2^s − 3^r| = 1 only for (s,r) = (1,1), (2,1), (3,2).

**The 15 curves** (pairs written as prefix(period)^∞; each has a twin with every first letter shifted by +1):
- g − t + 1 = 0 (pairs 3(1)~12(1), 4(1)~22(1)) carries **0.771 of D_6(2,6) at θ = 0.3**. With letters ≤ 6, e228 measured an EP share of 0.78.
- The other 14 together carry 0.001 (each ≤ 0.0002). Generators per curve:
  - g³+g²−gt−2t = 0: 14(2)~31(2)
  - deg-4 quartics: 14(1)~33(2); 14(21)~33(12) and 33(21)~124(12); 123(2)~311(2)
  - deg 5: 33(2)~122(1); 123(1)~313(2); 123(21)~313(12)
  - deg 6: 142(1)~314(2); 142(21)~314(12)
  - deg 7: 14(41)~312(23); 142(1)~331(2); 144(12)~314(1)
  - deg 8: 143(21)~332(1)
  - deg 9: 144(12)~333(2)

  Full equations and gradients are in the e231 output.
- **Marking:** only g = t−1 carries the θ = 0.3 excess (VERIFIED at this cutoff).
