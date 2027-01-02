# M_q(2): the order-2 span grows like 2q^{3/2} (Homework II.5)

Draft, 2027-01-02. Course Chapter II, Homework II.5: "Is M_q(2) ≍ q^{3/2}? Construct pairs of that span."
Script `experiments/e506_mq2_growth.py`, C helper `experiments/c/e506_mq2_dijkstra.c`, data
`experiments/data/e506_mq2.txt`. Labels as in `QUEUE.md`. Nothing here is LEAN. This note does not touch the
Collatz conjecture.

## 0. Summary

- **Answer: yes, with the constant.** 2(q−1)√(q+1) + 2q − 1/q < M_q(2) ≤ 2q^{3/2} + 4q + 4√q + 7 for every
  q ≥ 2. So M_q(2) = 2q^{3/2} + O(q), and M_q(2)/q^{3/2} → 2.
  - The upper bound is an explicit family (§2). It is PROVED (paper): a sympy polynomial identity plus a parity
    check, and the pairs are checked exactly for q = 2..3000.
  - The lower bound (§3) is PROVED (paper) for q ≥ 8. For q ≤ 7 it follows from the exact values. It replaces
    Theorem P2's constant √2 by the sharp constant 2, and it also gets the second-order term 2q.
- **Exact values** of M_q(2) for q = 2..300 and q = 400, 500, 600, 700, 800, 1000, 1200, 1500, 2000 (VERIFIED: an
  exhaustive Dijkstra search over all lengths, every witness rebuilt as two integer words and T_0, T_1, T_2
  recomputed exactly; an independent letter-level brute force agrees for q = 2..10).
  - New values: M_6(2) = 46 and M_12(2) = 113. M_13(2) = 131 is now certified with no length cap (e489 capped the
    weights at 2^100, so the old value was only certified for words of length ≤ 27).
- **Second-order term (CONJ).** M_q(2) = 2q^{3/2} + 2q + Θ(√q). For all computed q,
  (M_q(2) − 2q^{3/2} − 2q)/√q lies in [0.71, 5.63]. The lower bound gives −1 + o(1) for this quantity; the
  proved upper bound gives 2√q + O(1).
- **Shape of the minimal pairs** (VERIFIED on every computed q): the top carry is g_{t−1} = ∓1, and the carry
  below it is g_{t−2} = ±B with B/√q ∈ [0.85, 1.17] (q ≥ 50), of the opposite sign. The two top levels carry the
  whole balance, and the lower levels only fix a divisibility. This is exactly the configuration where the
  lower-bound proof is tight.
- **Large q** (VERIFIED): constructive three-carry pairs, exactly checked up to q = 10^8, satisfy
  (pair − 2q^{3/2} − 2q)/√q ∈ [0.75, 5.8], while (L(q) − 2q^{3/2} − 2q)/√q = −1.
- **What it does not give.** The lower-bound proof uses only letters ≥ 1 and |δ_t| ≥ 2, not integrality. So it
  also bounds the real relaxation (consistent with the e493 values), and it says nothing toward CONJ E.

## 1. The carry reformulation

Notation of `tangent_span_theory.md` §0: a pair x_0 < … < x_t, y_0 < … < y_t with parity coupling
(Lemma 0.1), ε_i = (−1)^{x_i}, m_i = (x_i + y_i)/2 ∈ ℤ, e_i = (x_i − y_i)/2 ∈ ℤ, d_i = ε_i e_i.

**Lemma 1 (PROVED, paper; checked on every pair handled by e506).**
1. T_1 = 2Σ_i q^i d_i, and, given T_1 = 0, T_2 = 2Σ_i q^i d_i m_i.
2. Put G_r = Σ_{i≤r} q^i d_i. If T_1 = 0, then G_r = −Σ_{i>r} q^i d_i, so G_r = q^{r+1} g_r with g_r ∈ ℤ.
   Also d_i = q g_i − g_{i−1} (with g_{−1} = g_t = 0), d_0 = q g_0 and d_t = −g_{t−1}.
3. Abel summation: Σ_i q^i d_i m_i = −Σ_{r<t} G_r Δ_r with Δ_r = m_{r+1} − m_r. So, given T_0 = T_1 = 0,
     T_2 = 0  ⟺  Σ_{r<t} q^r g_r Δ_r = 0.   (B)
4. The sign of e_i is forced by the midpoint: ε_i = (−1)^{m_i + e_i}, hence e_i = (−1)^{m_i + d_i} d_i and |e_i| = |d_i|.
5. Both sequences increase iff Δ_r ≥ 1 + |e_{r+1} − e_r| for all r. We have min(x_i, y_i) = m_i − |e_i| and
   max(x_i, y_i) = m_i + |e_i|, so the span is N = m_t + |g_{t−1}|.
6. Normalization (shift by an integer, and swap x ↔ y): min(x_0, y_0) = 1 and g_0 > 0, so m_0 = 1 + q g_0 and
   the first gap is |δ_0| = 2q g_0.

Proof. (1) C(x,2) − C(y,2) = δ(2m − 1)/2 with δ = x − y, so T_2 = Σ c_i m_i − ½Σ c_i with c_i = q^i ε_i δ_i = 2q^i d_i,
and Σ c_i = T_1. (2) and (3) are telescoping. (4) x_i = m_i + e_i, and e_i ≡ d_i mod 2. (5) x_{r+1} − x_r = Δ_r + (e_{r+1} − e_r)
and y_{r+1} − y_r = Δ_r − (e_{r+1} − e_r). (6) A shift by s multiplies every ε_i by (−1)^s and keeps ν ⊥ ℝ[x]_{≤2}; a swap
negates every d_i and g_r. ∎

Consequences used below:
- t ≥ 2, because t = 1 would need g_0Δ_0 = 0.
- |g_r| < (N − 1)/(2(q − 1)) for every r, because |d_i| = |e_i| ≤ (N − 1)/2 and |G_r| ≤ ((N−1)/2)(q^{r+1} − 1)/(q − 1).
- The cost is a path length: N = 1 + |e_0| + Σ_r Δ_r + |e_t| ≥ (t + 1) + (total variation of 0, e_0, …, e_t, 0).

**The search (e506, C helper).** The data (g_{r−1}, g_r, m_r mod 2, w_r), with w_r = Σ_{i<r} q^{i−r} g_i Δ_i ∈ ℤ, is a
finite-state description. The step is w_{r+1} = (w_r + g_r Δ_r)/q, which must be an integer. The cost is m_r, the
graph does not depend on r, and it terminates at g_t = 0, w_t = 0, g_{t−1} ≠ 0. Dijkstra on this graph is exact over
all lengths t. The box |g| ≤ (U−1)/(2(q−1)), |w_r| ≤ max|g|·(m_r − m_0)/q is rigorous for spans ≤ U, with U the
family bound of §2. An optional level cap gives the minimum over t ≤ T.

## 2. Upper bound: an explicit family

**Proposition 2 (PROVED, paper).** Let q ≥ 2 and a, b ≥ 1 be integers with:
- parity: a odd; b even if q is odd, b odd if q is even;
- size: b ≥ a − 1 and ab ≥ q + a.

Then

  x = (1, 1 + q(a+b−1) − a, q(a+b) + ab),  y = (1 + 2qa, 1 + q(a+b+1) + a, 2 + q(a+b) + ab)

is an order-2 tangent pair of span N = 2 + q(a+b) + ab. Its letters are u = (1, q(a+b−1) − a, ab + q + a − 1) and
v = (1 + 2qa, q(b−a+1) + a, ab − q − a + 1).

Proof.
- In carry language this is g = (a, −1) with Δ_0 = qb and Δ_1 = ab, so (B) reads a·qb − q·ab = 0.
- The parity conditions make the signs (−1)^{x_i} = (−1)^{y_i} equal to (−1, +1, −1). With these signs, T_0, T_1 and T_2
  vanish identically as polynomials in (q, a, b). T_3 = −q(q³ − q + 3aq² + 3a²q + a³ − a³q² − 3ab²q² − 3a²b²q)/3 (sympy), nonzero on every
  family member checked (q ≤ 3000).
- The size conditions make every letter positive: u_1 = a(q − 1) + q(b − 1) and u_2 = ab + q + a − 1 are always
  positive, v_1 ≥ a ≥ 1 when b ≥ a − 1, and v_2 ≥ 1 when ab ≥ q + a.
- (e506 `symbolic`: sympy identity, and the sign pattern checked on all residues mod 2.) ∎

Examples:
- a = 1, b = q + 1 gives the old family q² + 3q + 3 (LOG 2027-01-01).
- q = 7, a = 3, b = 4 gives (1, 39, 21) | (43, 17, 3) = M_7(2) = 63.

**Corollary 2.1 (PROVED, paper).** M_q(2) ≤ 2q^{3/2} + 4q + 4√q + 7 for every q ≥ 2.
Take a as the odd one of ⌊√q⌋ and ⌊√q⌋ + 1, so |a − √q| < 1, and take b least with the right parity and
b ≥ ⌈(q + a)/a⌉. Then:
- b ≥ a − 1 holds automatically (a(a − 2) ≤ q);
- b ≤ q/a + 3;
- N < 2 + q(a + q/a) + 4q + 3a, and a + q/a − 2√q = (a − √q)²/a < 1/a;
- so N < 2q^{3/2} + 4q + q/a + 3a + 2 ≤ 2q^{3/2} + 4q + 4√q + 7 for q ≥ 4 (q/a ≤ √q + 2, 3a ≤ 3√q + 3); q = 2, 3 directly.

Checked exactly for q = 2..3000 (e506 `family`). The best member of the (a, −1) family over all a with
h = gcd(a, q), (Δ_0, Δ_1) = ((q/h)b, (a/h)b), is better. It equals M_q(2) whenever the minimum has t = 2
(38 of 299 values q ≤ 300).

**Odd squares (PROVED, paper).** For q = a² with a odd, the member Δ_0 = a(q + a), Δ_1 = q + a has
N = 2q^{3/2} + 2q + √q + 2. For t = 2 this is optimal: every pair with t = 2 has N ≥ min_{B∈ℤ≥1}[(q+1)B + q²/B] + 2q + 2
(§3, remarks: for t = 2, ρ = 0, P = 1 + qB, and no G-bound is needed). Over integers B the minimum is at B = a
(f(a − 1) − f(a) = a + 1/(a − 1) > 0 for f(B) = (q + 1)B + q²/B). It equals M_q(2) for q = 9, 25, 49, 121, 169, 225, 289 (data).
It is not always the global minimum: M_81(2) = 1629 < 1631, with a t = 3 pair g = (6, 9, −1).

**A three-carry family (constructive; VERIFIED).** The family g = (c, a, −1) with Δ_0 ∈ q(a−c) + (q/gcd(c,q))ℤ has
m_1 = 1 + qa, whatever c is. The level-0 carry contributes ρ = cΔ_0/q to the top balance, and
aΔ_1 = qΔ_2 − ρ. Choosing c changes the residue of qΔ_2 − ρ mod a at no first-order cost, so Δ_2 can stay at
q + a. This is how most minimal pairs look (§5). e506 `large` builds the best member (a within ±3 of √q, all c)
and checks it exactly. It gives upper bounds at q up to 10^8 (§5.4). No proof that it achieves +2q + O(√q) for
every q: that needs a small j and c with q(q + j) + c² ≡ 0 mod a for some a near √q, a quadratic-residue question
(OPEN).

## 3. Lower bound: the sharp constant

**Theorem 3 (PROVED, paper, for q ≥ 8; for 2 ≤ q ≤ 7 VERIFIED by the exhaustive values; fresh-agent review
NOT yet done. **Update 2027-01-02: fresh review HOLDS WITH CAVEATS**; every step rechecked, independent exhaustive C search for q ≤ 40 and a real-relaxation optimizer found no violation. **CORRECTION:** the remark that integrality is used only through A ≥ 1 is false as written: case (b) also uses B = |g_{t−2}| ≥ 1 (for 1 − G/(qB) ≥ 0). Repair for real carries: if G > qB then N·G ≥ q³, contradicting G < γ_L and N ≤ L; so the real-relaxation claim holds for q ≥ 8 only, and the q = 3 comparison is not covered by the proof).** Every order-2 tangent pair in base
q ≥ 2 has span

  N > L(q) := 2(q − 1)√(q + 1) + 2q − 1/q  =  2q^{3/2} + 2q − √q + O(1).

Proof. Notation of Lemma 1. Put A = |g_{t−1}| ≥ 1 (d_t = −g_{t−1} ≠ 0), B = |g_{t−2}| (t ≥ 2), G = max_r |g_r|,
P = m_{t−2}, D = Δ_{t−2}, and γ = (N − 1)/(2(q − 1)), so G < γ. Suppose N ≤ L(q). Then γ ≤ γ_L := (L − 1)/(2(q − 1)) = √(q + 1) + 1 + 1/(2q),
and γ_L < q for every q ≥ 4.

1. *Top balance.* Divide (B) by q^{t−2}: q g_{t−1}Δ_{t−1} + g_{t−2}D = −ρ with ρ = Σ_{r≤t−3} q^{r−t+2} g_r Δ_r. Each
   weight is ≤ 1/q, so |ρ| ≤ (G/q)(P − m_0) ≤ (G/q)P.
2. *Last step.* |e_t| = A and |e_{t−1}| = |q g_{t−1} − g_{t−2}|, so Δ_{t−1} ≥ 1 + |e_{t−1}| − A.
3. *Ramp.* P = m_{t−2} ≥ 1 + |e_{t−2}| ≥ 1 + qB − G. (|e_{t−2}| ≥ q|g_{t−2}| − |g_{t−3}|; for t = 2, P = 1 + qB exactly.)
4. *Span.* N = P + D + Δ_{t−1} + A.

Case (a): g_{t−2} = 0, or g_{t−2} has the same sign as g_{t−1}.
- Then |e_{t−1}| ≥ qA − B, so Δ_{t−1} ≥ 1 + (q − 1)A − B.
- The two terms on the left of step 1 have the same sign, so qA(1 + (q − 1)A − B) ≤ |ρ| ≤ (G/q)N.
- The left side is increasing in A ≥ 1 (because B < q). Hence q²(q − B) ≤ GN, and then q²(q − γ_L) < γ_L·L.
- This is false for every q ≥ 8. For q ≥ 16 use γ_L ≤ 1.3√q and L ≤ 2q^{3/2} + 2q: the claim reduces to
  q − 1.3√q ≥ 2.6 + 2.6/√q, true at q = 16 and increasing. For q = 8..15 check numerically (e506 `audit`
  checks q = 8..4999). It is true, not false, for q ≤ 7, which is why those q need the exact values.
- So case (a) is impossible when q ≥ 8.

Case (b): g_{t−2} ≠ 0 and it has the sign opposite to g_{t−1}.
- Then |e_{t−1}| = qA + B, so Δ_{t−1} ≥ 1 + (q − 1)A + B.
- Step 1 gives BD ≥ qAΔ_{t−1} − (G/q)P. With step 4:
    N ≥ P(1 − G/(qB)) + Δ_{t−1}(qA/B + 1) + A.
- The second part is increasing in A, so it is ≥ (q/B + 1)(q + B) + 1 = q²/B + 2q + B + 1.
- The coefficient 1 − G/(qB) is ≥ 0 (G < γ_L < q ≤ qB). With step 3,
    P(1 − G/(qB)) ≥ (qB + 1 − G)(1 − G/(qB)) = qB + 1 − 2G + G(G − 1)/(qB) ≥ qB + 1 − 2G.
- Hence N ≥ (q + 1)B + q²/B + 2q + 2 − 2G ≥ 2q√(q + 1) + 2q + 2 − 2G.
- Use G < (N − 1)/(2(q − 1)) and solve for N: N > 2(q − 1)√(q + 1) + 2q − 1/q = L(q). This contradicts N ≤ L(q). ∎

Remarks.
- For t = 2 there is no loss: ρ = 0 and P = 1 + qB, so N ≥ min_{B∈ℤ≥1}[(q + 1)B + q²/B] + 2q + 2. This is attained
  for odd squares (§2).
- The only loss for t ≥ 3 is the 2G ≈ 2√q in case (b), and the data show it is partly real:
  M_400(2) − 2q^{3/2} − 2q = 17 < √q = 20, below the t = 2 floor.
- **Integrality is not used** beyond A ≥ 1, i.e. |δ_t| ≥ 2. Every step is an inequality between real numbers.
  Lemma 1 holds verbatim with free signs and real letters. So L(q) also bounds the real relaxation, and it does:
  L = 13.7, 79.6, 382.9, 2189.9 against the e493 feasible values 19.6, 86.4, 391.8, 2203.1 (q = 3, 10, 30, 100).
  At k = 2, integrality costs only a lower-order term, which sharpens the INFERENCE of LOG 2027-01-01.
- Comparison with Theorem P2 (tangent_span_theory.md §1). P2 gives N > q(√(8q − 7) − 1)/2 ~ √2·q^{3/2}.
  - P2 bounds the top moment crudely, by |δ_t|(m_t − m_{t−1}) < N²/(q(q − 1)), so the span enters squared.
  - The proof above keeps the two costs apart: the ramp P ≈ qB (the total-variation bound after Lemma 1) and the long
    level D ≈ q(q + B)/B, and only then applies AM–GM. That is where √2 becomes 2.
  - The sign analysis (case (a) impossible) adds the second-order term: |e_{t−1}| = qA + B, not qA − B.

**Corollary 3.1 (answer to Homework II.5; PROVED, paper).**
  2q^{3/2} + 2q − √q − O(1) < M_q(2) ≤ 2q^{3/2} + 4q + 4√q + 7,
so M_q(2) ≍ q^{3/2}, with M_q(2) = 2q^{3/2} + O(q) and M_q(2)/q^{3/2} → 2. The exponent 3/2 and the leading
constant 2 are settled. The coefficient of q is in [2, 4] asymptotically.

## 4. Audits (e506 `audit`, `brute`, `symbolic`, `family`)

- Every Dijkstra witness is rebuilt as two integer words, checked against the definition (positive increasing
  sums, x_0 ≠ y_0, x_t ≠ y_t, T_0 = T_1 = T_2 = 0 from exact binomials), and mapped back through Lemma 1 (round trip).
  T_3 ≠ 0 is printed.
- Independent brute force over letters (no reformulation, no length cap; prefix divisibility q^L | T_j only):
  M_q(2) = 13, 21, 31, 43, 46, 63, 68, 77, 91 for q = 2..10, equal to Dijkstra.
  It also agrees with e489 for q = 2..5, 7..11, 13.
- Per-pair audit of every inequality in the proof of Theorem 3 (steps 1 to 4, the case split, the final bound):
  - every pair of span ≤ S found by the letter-level brute force, for (q, S) = (2, 26), (3, 34), (4, 40), (5, 50),
    (6, 56), (7, 70): 5100, 498, 86, 40, 28 and 18 pairs. No violation. Case (a) occurs only at q ≤ 4, where it is
    not excluded;
  - 300 random valid pairs (t = 2..5, built from Lemma 1 and checked against the definition) for each
    q ∈ {7, 10, 13, 31, 64, 100, 257, 512}. No violation;
  - the 308 minimal witnesses (the tight cases). No violation, all of them in case (b), and
    min (M_q(2) − L(q))/√q = 1.72.
- Wrong variants that must fail (checked on the 308 exact values, q ≤ 2000). All fail:
  - N ≥ 2q^{3/2} + 2q + √q fails at 45 values (first q = 102). So Theorem 3 cannot be pushed to the t = 2 floor.
  - N > L(q) + 2√q fails at 43 values (first q = 102). So L(q) is within 2√q of M_q(2) at 43 of the 308 values.
  - N ≥ 2.1q^{3/2} fails at q = 500, …, 2000.
  - N ≥ 2q^{3/2} + 2.5q fails at 287 values.
  - Case (a) exclusion: the inequality q²(q − γ_L) ≥ γ_L L fails exactly for q ≤ 7 (checked q < 5000), as stated.
- Family: exact T_0 = T_1 = T_2 = 0 for q = 2..3000, and the Corollary 2.1 bound is asserted for each q.

## 5. Data

### 5.1 Exact values (VERIFIED; e506 `data`, witnesses re-verified exactly)

All q = 2..300 and q = 400, 500, 600, 700, 800, 1000, 1200, 1500, 2000 are in `experiments/data/e506_mq2.txt`
(columns: q, M, t, carries g, steps Δ, family bound). Selected rows follow. The carries are g_0..g_{t−1}; the
first gap is 2q·g_0. "old LB" is max(P2, 2q + 2).

| q | M_q(2) | t | carries g | M/q^{3/2} | (M − 2q^{3/2} − 2q)/√q | L(q) | old LB | (a,−1) family |
|---|---|---|---|---|---|---|---|---|
| 2 | 13 | 2 | (1,−1) | 4.596 | +2.36 | 7.0 | 6.0 | 13 |
| 3 | 21 | 2 | (1,−1) | 4.041 | +2.66 | 13.7 | 8.0 | 21 |
| 4 | 31 | 3 | (2,2,−1) | 3.875 | +3.50 | 21.2 | 10.0 | 31 |
| 5 | 43 | 3 | (2,3,−1) | 3.846 | +4.76 | 29.4 | 12.0 | 43 |
| 6 | 46 | 2 | (2,−1) | 3.130 | +1.88 | 38.3 | 16.2 | 46 |
| 7 | 63 | 2 | (3,−1) | 3.402 | +4.52 | 47.8 | 21.0 | 63 |
| 8 | 68 | 2 | (2,−1) | 3.005 | +2.38 | 57.9 | 26.2 | 68 |
| 9 | 77 | 2 | (3,−1) | 2.852 | +1.67 | 68.5 | 31.8 | 77 |
| 10 | 91 | 2 | (4,−1) | 2.878 | +2.45 | 79.6 | 37.7 | 91 |
| 11 | 103 | 4 | (2,3,3,−1) | 2.823 | +2.42 | 91.2 | 44.0 | 119 |
| 12 | 113 | 3 | (2,4,−1) | 2.718 | +1.69 | 103.2 | 50.6 | 113 |
| 13 | 131 | 3 | (4,5,−1) | 2.795 | +3.12 | 115.7 | 57.5 | 137 |
| 16 | 165 | 3 | (2,4,−1) | 2.578 | +1.25 | 155.6 | 80.0 | 176 |
| 20 | 225 | 3 | (2,4,−1) | 2.516 | +1.37 | 214.1 | 113.7 | 226 |
| 25 | 307 | 2 | (5,−1) | 2.456 | +1.40 | 294.7 | 161.2 | 307 |
| 40 | 596 | 5 | (2,4,−5,−6,1) | 2.356 | +1.59 | 579.4 | 333.8 | 607 |
| 50 | 821 | 3 | (2,8,−1) | 2.322 | +1.96 | 799.8 | 470.6 | 837 |
| 64 | 1176 | 4 | (4,5,−8,1) | 2.297 | +3.00 | 1143.8 | 687.1 | 1180 |
| 81 | 1629 | 3 | (6,9,−1) | 2.235 | +1.00 | 1610.8 | 984.9 | 1631 |
| 100 | 2234 | 2 | (10,−1) | 2.234 | +3.40 | 2189.9 | 1358.0 | 2234 |
| 150 | 3986 | 3 | (6,12,−1) | 2.170 | +0.96 | 3961.9 | 2515.5 | 3989 |
| 200 | 6091 | 3 | (12,13,−1) | 2.153 | +2.41 | 6042.6 | 3891.2 | 6119 |
| 293 | 10629 | 5 | (4,8,16,17,−1) | 2.119 | +0.72 | 10599.5 | 6935.7 | 10865 |
| 300 | 11009 | 3 | (10,17,−1) | 2.119 | +0.96 | 10974.9 | 7187.7 | 11043 |
| 400 | 16817 | 3 | (10,20,−1) | 2.102 | +0.85 | 16779.9 | 11101.3 | 16864 |
| 500 | 23428 | 4 | (4,8,22,−1) | 2.095 | +3.01 | 23338.3 | 15547.5 | 23522 |
| 700 | 38462 | 5 | (4,8,16,26,−1) | 2.077 | +0.81 | 38414.0 | 25825.2 | 38527 |
| 1000 | 65341 | 3 | (12,32,−1) | 2.066 | +3.02 | 65213.9 | 44201.8 | 65413 |
| 1500 | 119225 | 3 | (12,39,−1) | 2.052 | +0.92 | 119150.7 | 81384.4 | 119538 |
| 2000 | 183019 | 3 | (10,45,−1) | 2.046 | +2.99 | 182840.7 | 125463.4 | 183048 |

Example witness, q = 400 (checked exactly): g = (10, 20, −1), Δ = (4000, 8395, 420), m = (4001, 8001, 16396, 16816).
- Words: u = (1, 10, 15965, 839) | v = (8001, 7990, 825, 1).
- Sums: x = (1, 11, 15976, 16815), y = (8001, 15991, 16816, 16817), so the span is 16817.
- Balance: 10·4000 + 400·20·8395 − 400²·420 = 0. T_3 = 301226501200000 ≠ 0.
- The long level is the third letter of u: 15965 ≈ q^{3/2}·(1 − ε).

### 5.2 Length and shape (VERIFIED, 308 values of q)

- Lengths: t = 2 for 38 values of q, 3 for 194, 4 for 54, 5 for 21, 6 for 1 (q = 220).
- Top of the pair: |g_{t−1}| = 1 and sign(g_{t−1}) = −sign(g_{t−2}) in all 308 cases. So the minimal pairs are always
  in case (b) of Theorem 3, at A = 1.
- Big carry: B = |g_{t−2}| has B/√q ∈ [0.853, 1.172] for q ≥ 50 (median 0.993).
- Long level: B·Δ_{t−2}/q² = 1.40, 1.12, 1.05, 1.034, 1.023 at q = 10, 100, 400, 1000, 2000. This is ≈ 1 + B/q, i.e.
  BΔ_{t−2} ≈ q(q + B).
- Last step: Δ_{t−1} − (q + B) ∈ {0, 2}.
- Ramp: m_{t−2}/(qB) = 1.00 to within 10^{−3} for q ≥ 100.
- Lower levels: ρ/q² ≤ 10^{−2}, decreasing (ρ = O(q)). The levels below t − 2 only fix the residue of
  qΔ_{t−1} − ρ mod B, at no first-order cost: the ramp costs qB however it is split (TV bound). Typical lower
  carries are small or doubling: (2, a), (4, 8, a), (4, 8, 16, a).
- In words: **one big carry ≈ √q, one unit carry on top, and a long level of length ≈ q^{3/2} between them.** The
  first gap is 2q·g_0, with g_0 anywhere from 2 to ≈ √q.

### 5.3 Growth fits (VERIFIED; read with the caveat)

- Pure power law N = Cq^p: p = 1.448 (q ≥ 20), 1.466 (q ≥ 100), 1.482 (q ≥ 300, 10 points). The drift toward 1.5
  is the +2q term. Given Corollary 3.1 the exponent is exactly 3/2, so these fits are biased, not evidence against
  it. The residual-based errors (±0.0008) are meaningless here, because the residuals are arithmetic, not noise.
- Four-term fit N = Aq^{3/2} + Bq + C√q + D: A = 2.005 (q ≥ 20), 2.003 (q ≥ 100). With A fixed to 2:
  B = 2.035 (q ≥ 20), 2.088 (q ≥ 100), 2.11 (q ≥ 300). The max residual is ≈ 60, of order √q: the arithmetic
  fluctuation.
- (M − 2q^{3/2} − 2q)/√q over the 308 values: min 0.718 (q = 293), max 5.628 (q = 227), mean 2.00. By range:
  [1.15, 4.96] for q < 50, [0.76, 5.41] for 50 ≤ q < 200, [0.72, 5.63] for 200 ≤ q < 1000, [0.92, 3.02] for
  1000 ≤ q ≤ 2000. No drift. This is the evidence for CONJ M_q(2) = 2q^{3/2} + 2q + Θ(√q).

### 5.4 Large q: constructive sandwich (VERIFIED; e506 `large`)

The three-carry family (§2) gives exact pairs (T_0 = T_1 = T_2 = 0 checked with big integers), so it is an upper
bound on M_q(2). Against L(q):

| q | L(q) | three-carry pair | (pair − 2q^{3/2} − 2q)/√q | (c, a) |
|---|---|---|---|---|
| 3000 | 334578.7 | 334860 | +4.14 | (0, 55) |
| 10^4 | 2019900.0 | 2020077 | +0.77 | (50, 100) |
| 10007 | 2022014.3 | 2022293 | +1.79 | (80, 101) |
| 65536 | 33685248.0 | 33685699 | +0.76 | (112, 256) |
| 10^5 | 63445237.0 | 63446021 | +1.48 | (46, 317) |
| 10^6 | 2001999000.0 | 2002002754 | +2.75 | (500, 1000) |
| 10^6 + 3 | 2002008006.0 | 2002014794 | +5.79 | (324, 1000) |
| 10^7 | 63265550041.1 | 63265561075 | +2.49 | (552, 3161) |
| 10^7 + 19 | 63265730329.0 | 63265741227 | +2.45 | (838, 3161) |
| 10^8 | 2000199990000.0 | 2000200007503 | +0.75 | (4900, 10000) |

(L(q) − 2q^{3/2} − 2q)/√q = −1.000 throughout. So at each of these q, M_q(2) − 2q^{3/2} − 2q lies between
−√q and +5.8√q (VERIFIED: a proved lower bound and an exactly checked pair). The Corollary 2.1 family is worse by up to ≈ 2q here, e.g.
2003002003 vs 2002002754 at q = 10^6.

## 6. New vs the existing notes; what failed; open

New (vs tangent_span_theory.md §1, course II.4, LOG 2027-01-01):
- the carry reformulation and the exact all-length search;
- the integer family of span 2q^{3/2} + O(q), where the notes had "no integer family proof, data only";
- the sharp lower constant 2 (was √2) with the second-order term 2q;
- exact M_q(2) for q ≤ 300 and selected q ≤ 2000 (was q ≤ 13, with q = 6, 12 missing and q = 13 length-capped).

Failed or not done:
- no fresh-agent adversarial review of Theorem 3 (this worker could not spawn one). The per-pair audits of §4
  are the only adversarial check so far. Before any upgrade or course edit, a fresh review is required.
- no proof that the second-order coefficient is 2 from above (Corollary 2.1 has 4). The three-carry family
  reaches +2q + O(√q) in all tested cases, but the proof needs a residue statement.
- Naive pure power-law fits give exponents 1.448–1.482 (q ≤ 2000), biased low by the +2q term. Given Corollary
  3.1 these fits are not evidence against 3/2. The residual-based error bars (±0.0008) ignore this systematic
  bias and should not be quoted.
- The lower-bound argument is integrality-free (§3 remark), so it does not help CONJ E (the k-direction).

Open:
- CONJ: M_q(2) = 2q^{3/2} + 2q + Θ(√q).
- SPECULATION: M_q(k) ≍ q^{(k+1)/2} at fixed k fits k = 1 (2q + 2) and k = 2. No mechanism has been derived for
  k ≥ 3, and the k = 3 data are far too small to test it (exact 30, 63, 77 for q = 2, 3, 4; real-relaxation local
  exponents 1.47, 1.64 at q = 3 → 10 → 30).
- A k = 3 version of the carry search would need a second carry layer for the cubic moment. Not attempted.
