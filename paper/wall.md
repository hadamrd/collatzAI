# The wall: one object, four views (started 2026-12-26)

Purpose: put every route into the gap (½, 0.50024] (and the θ-uniform version above it) in one language, and say once
what is hard. Most content is cross-referenced, not new. New items carry a label and the date. Nothing here proves
Lemma D, and nothing here bears on the Collatz conjecture.

## 1. The one object

For two letter words w ≠ w′ (partial sums S_i, S′_i), h = 1/g on the lens h ∈ −1 + 3ℤ₃:

  D(h) = D_{ww′}(h) = Σ_i 3^i (h^{S_i} − h^{S′_i}),   Taylor at the barrier: D(−1 + x) = Σ_k (−1)^k T_k x^k,
  T_k = Σ_i 3^i [(−1)^{S_i} C(S_i, k) − (−1)^{S′_i} C(S′_i, k)]   (half_ae_lq §7).

Every quantity in the programme is a functional of the law of the random function D under the pair measure:
- Q_n(g) = 3^n P_pairs(v₃ D(g) ≥ n) (tautology), and for a ball B, by Fubini, E_B Q_n = E_pairs[3^n Haar_B{v₃ D ≥ n}] (exact).
- A_r charge of a coset B = g₀ + 3^{r−1}ℤ₃: D(g) ≡ D(g₀) + D′(g₀)(g − g₀) mod 3^r on B (since 2(r−1) ≥ r), so a pair is
  charged iff D vanishes mod 3^r on all of B. f_r(B) = 3^r × weight of such pairs with a₁ ≠ a₁′ (outline §5b).
- At g = −1: D(−1) = T₀ and v₃(T₀) = J, the parity-tie length (LEAN `BetJet`).

## 2. Four views and the dictionary

| view | object | where the wall shows | refs |
|---|---|---|---|
| Fourier | ν̂_g, Q_n = Σ\|ν̂\|², layer operator H_k | ‖H_k‖ ≤ M, = M·I at −1; mean A₂; need balance | l2_geometry, e399, LEAN `BetPoisson` |
| pairs / chains | pair walk (D_i, carry) under the pair measure | −1 renewal: A₂ + Σg_l vs 1, critical at θ_c | outline §5b, e235, e393, e398 |
| roots / parameter | zeros of D on the lens, Newton polygon at −1 | clusters near −1; Strassmann count N; overlap roots | half_ae_lq §6–7, overlap_locus, `BetJetShell` |
| dynamics | coin-flip Collatz chain on ℤ/3^n | resonant eigenvalue M at −1 | draft Lemma 1, e399 |

Dictionary (each line PROVED or LEAN where cited, otherwise labelled):
- **Diagonal ↔ tied stretches ↔ A₂.** Pairs of equal letters cost 3Σp² = A₂ per letter in every view: the Fourier mean
  eigenvalue (e399), the a = b part of the charge (R_m = A₂R_{m−1} + f′_m, e400), the tied self-loop of the −1 chain.
- **Parity ↔ T₀ ↔ M.** Order 0 sees only the parity sequence. It costs 3((1+θ²)/(1+θ)²) = M per letter: the parity split
  of H_k (Theorem 1 of the external draft), v₃(T₀) = J, the −1 resonance. M > 1 for every θ < 1, so order 0 alone never closes.
- **Order 1 ↔ the −1 coset chain.** T₁ = Σ_i 3^i ε_i (S_i − S′_i) on a parity tie: the digit-carry condition of e235
  (states (carry, D)). With orders ≤ 1 only, the −1 coset closes iff θ > θ_c ∈ (0.50024, 0.50025) (PROVED, computer-assisted, e393/e394/e398).
- **Order 2 ↔ the window twist.** e366's twist Γ = Σ_{i<j} 3^i ε_i (B(S_i) − B(S′_i)) with B(S) = S(S+1)/2 = C(S,2) + S,
  so Γ is the order-2 Taylor term plus the order-1 term, truncated to i < j (PROVED, one line). INFERENCE (sign and
  truncation conventions not matched line by line): the window family −1 + 3^s u, depth s + j ≤ 2s, is "orders ≤ 1 plus one
  order-2 correction". With e401, CONJ M in the window says: switching on the order-2 term never raises the charge.
- **Shell s, level n.** On v₃(h + 1) = s, v₃ D ≥ φ(s) = min_k (v₃T_k + ks), with equality off ties (`BetJetShell`). So only
  orders k ≤ n/s matter at level n. The −1 ball (s ≥ n) is orders 0, 1. Shell 1 needs every order up to n.

## 3. The wall, stated once

Write a pair's difference walk D_i = S′_i − S_i. It alternates **tied stretches** (D_i = 0, equal letters: weight A₂ per
letter) and **excursions** (D_i ≠ 0, ending when the walk returns to 0). Tied stretches contribute nothing to any T_k
with k ≥ 1: they are invisible to all Taylor orders. Excursions contribute to every order.

- At −1 only T₀, T₁ are tested. An excursion of length l survives with weight g_l, and the charge is a renewal:
  growth rate λ with 1 = A₂/λ + Σ g_l λ^{−l}. λ > 1 exactly on (½, θ_c] (PROVED, computer-assisted). This is the barrier.
- On shell s at level n, an excursion must in addition make the orders 2..n/s vanish to precision n − ks. Each fixed
  excursion does so on a set of g of Haar measure → 0 (Strassmann; book ch. 7). So each shell sees a **twisted renewal**:
  same tied weight A₂, excursion weights g_l^{(s, n)} ≤ g_l that shrink with n.
- **Lemma D on shell s ⟺ (INFERENCE, the form used in outline §5d) the twisted renewal is eventually subcritical:**
  A₂ + Σ_l g_l^{(s,n)} < 1 for large n, **with the sum controlled uniformly in the excursion length l.**
  As θ ↓ ½, A₂ ↑ 1, so the total twisted excursion weight must go to 0: almost every excursion must be killed by the
  higher Taylor orders on that shell.

That uniform summability over excursions is the whole wall. It is outline §5d's W_D, book ch. 7 item 3, and P4's
"W_D in miniature", seen from the parameter side. In every view the same gap remains:
- Fourier: spectral balance (λ_k → A₂) needs the off-diagonal (excursion) part of H_k to average out.
- Chains: the −1 renewal must be twisted below criticality by orders ≥ 2.
- Roots: the expected inverse transversality of the excursion parts must be summable.

**Self-reference.** An excursion's contribution to T_k is Σ_i 3^i ε_i [C(S_i,k) − C(S′_i,k)] over its letters: a 3-adic
digit expansion driven by a random walk, i.e. a smaller copy of a Syracuse-type variable. So the equidistribution needed
is a small version of the original problem. This is why every route ends here.

## 4. Root geometry (e402, 2026-12-26)

The Weierstrass degree N of F(t) = D(−1 + 3t) (number of roots in the closed lens disc, with multiplicity) controls
the near-collision measure: Haar{v₃D ≥ n} ≤ N·3^{−⌈(n−m)/N⌉} (half_ae_lq §7). So pairs with N ≤ 1 cost at most 3^m each,
and only clusters (N ≥ 2) can give per-pair growth in n.
- **Prediction (mine, before the run):** 1 − h^{3m} ≡ (1 − h^m)³ mod 3 forces N = 3^{v₃Δ+1}·(…) roots for Δ = a₁′ − a₁ ≡ 0 mod 6.
  **FALSIFIED.** N ≥ 2 never needs more than 3: N ∈ {0, 1, 3} in 15,000 pairs (random gap words, letters ≤ 30, length ≤ 9,
  Δ ∈ {2, 4, 6, 8, 12, 18, 36, 54}). There is no N = 9 even when 9 | Δ or 27 | Δ.
- **What holds (VERIFIED, e402; random pairs; see the CORRECTION below for N = 2):**
  - Δ odd ⇒ N = 0; Δ ≡ 2, 4 mod 6 ⇒ N = 1 (consistent with the PROVED parity and Strassmann laws).
  - N = 3 ⇒ 6 | Δ. Given 6 | Δ and a parity tie J ≥ 3: N = 3 in ~35 % of pairs for v₃Δ = 1, ~10 % for v₃Δ = 2,
    ~2 % for v₃Δ = 3. Otherwise N = 1 (or 0 for short ties).
  - This matches the mod-6 rule for charged pairs (LEAN `BetA10b.T3b_imp`): the charged pairs are exactly the
    potential 3-clusters.
- **e402b/e402c (same day): exhaustive closed excursions.** Tied stretches contribute nothing to D, so a pair's
  collision function is fixed by its excursions. Checked: all closed excursions (equal length E, equal parities, equal
  totals, distinct first letters) with E = 2 (letters ≤ 60), E = 3 (≤ 22), E = 4 (≤ 9): 462,790 cases. Plus 50,000 random
  tied pairs with 6 | Δ, length ≤ 10. **No N ≥ 4** (VERIFIED in this range). The closest misses have
  min_{j≥4} c_j − min_{j≤3} c_j = 1.
  - **CORRECTION** (the "N ∈ {0, 1, 3}, never 2" lead, half_ae_lq §7, and the first bullet of this section): N = 2 occurs, in
    496 length-3 excursions. Both methods agree, e.g. (1, 13, 7) vs (19, 1, 1): T₀ = T₁ = 0 exactly (an exact double root at
    g = −1 itself), Δ = 18. All 496 have Δ ≡ 0 mod 18 and T₀ = T₁ = 0. Random sampling missed them because exact
    cancellation of T₁ is rare.
  - Coordinate used (PROVED, one line): u = −log(1 − 3t)/3 = t·(1 + 3(…)) is an automorphism of the closed disc, so N is
    the largest j minimising v₃(P_j) + j − v₃(j!) with power moments P_j = Σ_i 3^i[(−1)^{S_i}S_i^j − (−1)^{S′_i}S′_i^j].
- Open (CONJ): why N ≤ 3. The m-normalisation (N ≤ m ≤ J) and the 3^k t^k scaling of F prevent the mod-3 multiplicity
  3^{v₃Δ+1} from surviving at scale 3^{−1}. A proof would bound the cluster size once and for all.
- Consequence if N ≤ 3 holds (INFERENCE): per-pair growth is at most 3^{2n/3 + m/3}, so the divergence of E_B Q_n can only
  come from (a) E[3^m; N ≤ 1] (inverse transversality of simple roots), or (b) the 3-clusters with their weight. Both are
  excursion statements in the sense of §3.

### 4b. Kummer cluster bound (2026-12-26; PROVED (paper), elementary; VERIFIED; fresh review HOLDS)

**CORRECTION (CONJ N ≤ 3 is FALSE).** The Kummer analysis below predicted clusters N ≥ 4 once Δ = a₁′ − a₁ and the next
D_i are divisible by high powers of 3 (letters > 27), outside every earlier search. e402d constructs them: N = 4 for
(55, 56, 61, 52) vs (1, 56, 91, 76) and 15 more (both codes agree). All of them have T₁ = 0 exactly.

**Lemma (Kummer cluster bound).** With J the parity-tie length, D_i = S′_i − S_i,
  μ := min( J, min_{i<J, D_i≠0} (i + v₃D_i) )  (the Kummer floor),  m := Newton minimum of F(t) = D(−1+3t),  E := m − μ,
the Weierstrass degree satisfies **N − ⌊log₃N⌋ ≤ E**. So E ≤ 1 ⇒ N ≤ 1, E = 2 ⇒ N ≤ 3, E = 3 ⇒ N ≤ 4, E = 4 ⇒ N ≤ 5.
Corollary: with κ := v₃(T₁) − μ (cancellation excess of the order-1 sum), m ≤ v₃T₁ + 1 gives N ≤ max{k : k − ⌊log₃k⌋ ≤ κ+1}.

*Proof.* s = −h = 1 + y, y = −3t. For i < J the term is 3^iε_i s^{S_i}(1 − s^{D_i}); its y^k coefficient is
−3^iε_i Σ_{l=1}^{k} C(D_i,l)C(S_i,k−l). From C(D,l) = (D/l)C(D−1,l−1) (any integer D), v₃C(D,l) ≥ v₃D − v₃l ≥ v₃D − ⌊log₃k⌋.
Terms i ≥ J (the parity break, unmatched letters) have every coefficient divisible by 3^i, i ≥ J ≥ μ. Hence
v₃ f_k ≥ μ + k − ⌊log₃k⌋ (k ≥ 1), v₃ f₀ ≥ μ, and N attains m. ∎ (Needs F ≢ 0, i.e. w ≠ w′.)

*Checks.* e402e: 48,901 random/constructed pairs plus all 7,240 closed length-3 excursions with T₁ = 0 and the five N = 4
constructions: 0 violations. Wrong variants N ≤ E and N ≤ κ + 1 (no log term) fail 2,128 and 1,280 times. Fresh agent
(own exact code, ~148k pairs incl. unequal lengths, negative D_i, high-valuation perturbations): HOLDS, 0 violations, also of
the per-coefficient bound. Equality attained: N = 1 (1) vs (3); N = 2 (3,5) vs (21,11); N = 3, E = 2: (1,1) vs (7,3).
Reviewer: a routine coefficient bound fed into the Weierstrass degree; the one content is that 1 − s^{D_i} upgrades 3^i to
3^{i+v₃D_i} with only a logarithmic Kummer loss.

*Meaning (INFERENCE).* Multiplicity is paid in excess divisibility: a cluster of size N costs E ≳ N − log₃N extra powers of 3
beyond the Kummer floor, i.e. all low Taylor coefficients must cancel beyond what their leading excursion terms force.
This is the Stepanov-shaped "(multiplicity) ≤ (degree budget)" in our setting. It moves the averaged-energy question to the
joint law of (μ, E) under the pair measure: per pair, 3^n·Haar{v₃D ≥ n} ≤ N·3^{n−⌈(n−m)/N⌉} with m = μ + E.

## 5. Tools (literature search 2026-12-26, agent; "opened" = page or abstract read, else from memory)

Bottom line (INFERENCE, searches may miss things): no published uniform-in-n bound on the averaged collision integral, and no
a.e.-parameter absolute continuity theorem for parametrised self-similar or random-series measures over ℚ_p or ℤ_p.
The 3-adic a.e. question appears to be open as a type of problem, not only for this family.

| tool | statement used | fit here |
|---|---|---|
| Wright, arXiv:1202.2686, Prop. 3.1 (opened, PDF text) | for P = a∏(x − ξ_j)^{e_j} over a discretely valued field, {\|P\| ≤ δ} is exactly a union of balls around the roots, radii given by root clusters and their total multiplicities | exact sublevel formula; with Weierstrass preparation it turns E_B Q_n into a statistic of root clusters near −1 with no loss. A reformulation, not a bound. Sharper than half_ae_lq §7(4) for N = 3 clusters |
| Igusa / Denef (Bourbaki 741) / Cluckers (math/0602438), Cluckers–Mustaţă–Nguyen (1810.11340), Cluckers–Gordon–Halupczok (1111.4405) (abstracts opened) | rationality and uniform bounds for p-adic integrals of definable families; exponents set by log canonical thresholds | breaks: the number of variables grows with n, the weights θ^S are not 3-adically continuous in S (so E_B Q_n is not an Igusa integral), and uniformity is in p and parameters, not degree. For one pair it gives lct = 1/N, the same as Wright |
| Rogers, p-adic van der Corput, math/0311014; Hickman–Wright, 2203.13644 (abstracts) | oscillatory and sublevel bounds, polynomial phases | no uniformity for analytic families |
| Strassmann; van der Poorten–Shparlinski 1992 (abstracts) | zero counts and small values of p-adic exponential sums | they count zeros (≤ ~L); the difficulty is multiplicity and clustering at −1, not the count |
| Peres–Schlag 2000, transversality of degree β (definition via Bárány–Simon–Solomyak–Śpiewak, 2405.06466, opened) | small difference ⇒ derivative ≥ c·d^{1+β} | fails at −1 (every tied pair). The 3-adic substitute is "some derivative of order ≤ N bounded below" plus decay of the mass of high-contact pairs, which leads back to Wright |
| Saglietti–Shmerkin–Solomyak 1709.05092; Hochman 1212.1873; Shmerkin 1303.3992 | Erdős–Kahane + convolution; inverse theorem, dimension-zero exceptional sets | already WALL in the repo (book ch. 8, 11); dimension, not L² |
| Hare–Vávra 2307.07375 (abstract) | p-adic self-similar measures | fixed parameters only |

Reading. The literature supplies an exact language for the parameter side (Wright clusters, Newton polygons), not a
mechanism. The mechanism has to be the excursion statement of §3: a bound on the pair mass with a high-order contact at −1
and a small leading coefficient. The search agent arrived at the same target independently ("bound the p_w p_w′ weight
on pairs with high-order contact at −1 and small leading valuation; with Wright this gives sup_n E_n < ∞"): CONJ.

## 6. What this changes

- Nothing is proved here beyond the one-line identities marked PROVED. The note fixes vocabulary: tied stretches,
  excursions, Taylor orders, twisted renewal.
- Targets that follow: (i) prove CONJ M in the window as "order 2 never raises the charge" (e401); (ii) DONE in corrected form (§4b: N ≤ 3 is false; N − ⌊log₃N⌋ ≤ E is PROVED); (iii) a twisted-renewal statement on one shell, at one θ in (θ_c, 0.501), as a
  computer-assisted certificate (the e398 method extended by one Taylor order).

### 4c. Sup-norm shell energy and the low-multiplicity part of per-shell Lemma D (2026-12-26)

**Lemma S (sup-norm shell energy; PROVED (paper), elementary; e411).** Let θ ∈ (½, 1), s ≥ 1, and let B be a residue ball of shell s (radius 3^{−(s+1)}, centre c). Let φ_B = min_k (v₃d_k(c) + k(s+1)) be the Gauss valuation of D on B, where D = Y_ω − Y_ω′ is the pair difference (distinct first letters) and d_k are its Taylor coefficients at c. Then
  P(φ_B ≥ j) ≤ Π_{i<j} c_{⌈(j−i)/(s+1)⌉},  c₁ = P(a ≡ a′ mod 2),  c_n = P(a ≡ a′ mod 2·3^{e(n)}),  e(n) = ⌊log₃(n−1)⌋ + 1,
and E[3^{φ_B}] < ∞.
*Proof.*
- φ_B ≥ j ⟺ v₃d_k(c) ≥ j − k(s+1) for every k. At digit i, the active components are k < ⌈(j−i)/(s+1)⌉.
- Digit i of d_k = Σ_{i′} 3^{i′}[C(S_{i′},k)c^{S_{i′}−k} − (′)] depends only on letters at positions ≤ i. The new pair (a, a′) enters through F(u+a) − F(u′+a′) mod 3, where F(x) = (C(x,m)(−1)^{x−m})_{m<n} (c ≡ −1 mod 3) and u, u′ are the earlier partial sums. Everything else (carries) is fixed by the past.
- So P(digit-i conditions | past) ≤ max_t P(F(u+a) − F(u′+a′) = t) ≤ max_u P(F(u+a) = F(u+a″)) by Cauchy–Schwarz.
- By Lucas, the residues C(x, 3^t) mod 3 (3^t ≤ n−1) and the sign recover x mod 2·3^{e(n)}. This gives c_n, and sequential conditioning multiplies the levels.
- c_n ↓ Σp_a² = A₂/3. Each component value n is repeated s+1 times, so the terms behave like Π_n (3c_n)^{s+1}, and 3c_n → A₂ < 1. ∎
*Numbers* (e411, the bound on E[3^{φ_B}]):
- θ = 0.5002: 3.8e3 (s = 1), 6.7e3 (s = 2), 2.1e4 (s = 4);
- θ = 0.51: 81, 143, 442;
- θ = 0.6: 10.4, 17.6, 47.9.
- Valid against the MC tail of e408b (bound 2.78 vs MC 0.08 at j = 2). The constants grow with s like (3c₁·3c₂·3c₃)^{s+1}, consistent with the −1 barrier.

**Corollary S1 (balls with ≤ 1 root; PROVED (paper)).**
- If D has no root in B, |D| = 3^{−φ_B} on B, so a pair charged on a depth-r coset inside B has φ_B ≥ r.
- If D has exactly one root in B, D is a 3^{−(φ_B−s−1)}-similarity on B, so the flatness condition D(g₁) − D(g₀) ≡ 0 mod 3^{2r−1} forces φ_B ≥ r + s + 1.
- Hence the part of E_shell f_r carried by (pair, ball) with N_B ≤ 1 is ≤ 2·3^r P(φ_B ≥ r) → 0 geometrically (rate ≈ A₂ for r ≫ s), for every θ > ½.

**Corollary S2 (balls with 2 roots; DRAFT).**
- With N_B = 2, D′ has Weierstrass degree 1 on B (3 ∤ 2), with one root ζ. On B, |D′(x)| = 3^{−(φ′_B−s−1)}|x − ζ|.
- So charged ⇒ v(D′) ≥ r ⇒ x lies within 3^{−(r−φ′_B+s+1)} of ζ, and D(ζ) ≡ 0 mod 3^r. Hence X_r^{(B)} ≤ C·3^{φ′_B}·1{v₃D(ζ) ≥ r}.
- E[3^{φ′_B}] < ∞ by Lemma S applied to D′ (components shifted by one; the same Lucas bound, up to the v₃(k+1) shifts, to be checked). v₃D(ζ) < ∞ a.s. iff there is no exact double root.
- So dominated convergence gives this part → 0, given CONJ "no exact double root a.s.".
- This matches the e406 plateau X = 3^{s+1+α}/2 (α = v₃d₂ = φ′-type quantity).

**What is left (precise).** Balls with N_B ≥ 3 where D′ has ≥ 2 roots, i.e. near-triple and higher clusters. These are the reviewer's growing family, X_r ≈ 3^{r/2} until the cluster resolves. A hierarchical version (recurse to D″, with the cluster tightness σ as an extra weight 3^σ) needs a joint staircase count. The single-quantity worst-case counts all stop at 3c₂ = 3P(a ≡ a′ mod 6) > 1 for θ < 0.51365 whenever a charged point is forced (pointwise D and D′ small). So the joint count must keep the derivative structure, not just pointwise smallness.

**§4c addendum (e404d, e412).**
- *Sizing (VERIFIED, MC 60k pairs, θ = 0.5002, shell 1).* The summed shell charge Σ_r E X_r splits by residue-ball root count as N_B = 0: 4.55e−3, 1: 5.0e−4, 2: 1.5e−3, ≥ 3: 0. So S1 + S2 cover all observed charge; the N_B ≥ 3 remainder is a rare-event tail.
- *Derivative costs (e412).* For the D′ jet (components m ≥ 1), the worst-case costs are c′₁ = 0.610, c′₂ = 0.408, c′₃ = 0.396 at θ = ½. They are worse than for D, because x ≡ 0 mod 3^e kills every component and loses the parity. c′_n → Σp² still holds (P(a ≡ 0 mod 3^e)² → 0), so Lemma S for D′ (needed in S2) stays finite, with a larger constant.
- The leaf envelope for N_B ≥ 3, Σ_leaves 3^{φ′_b−ℓ}, has a worst-case ℓ-direction cost (9c′₁c′₂)^ℓ, which is 1 at θ = 0.7499. So worst-case counting cannot handle the N_B ≥ 3 tail near ½; it needs average-case (g-averaged) control of the tied state, as in I54.

## 5. Refactor: the resolution ladder (2026-12-26, I56, e413)

This section steps back from e409–e412 and abstracts the one method they all use.

**5.1 The single method.** Every count in e409/e411/e412 does the same thing.
- The event is "digits i < j of some Taylor components of D vanish".
- Peel off one digit at a time. At digit i the new letter pair enters only through a feature F(a) (residues of C(·, m) mod 3), and everything else is fixed by the past.
- Bound the digit by the worst case over states, then use Cauchy–Schwarz.
- So the cost per digit is 3·coll(Π) = 3·Σ_blocks P(a ∈ block)², where Π is the fibre partition of F. By Lucas, a jet of order n on a shell ball has Π = residues mod L = 2·3^{e(n)}.
- **Identification (PROVED paper, Lucas; the order statement is SOURCED in the repo, outline l.594):** L is the multiplicative order of g mod 3^{s+1+e}. *The resolution of a digit condition is the order of ⟨g⟩ at the precision it reads.*

**5.2 Thresholds are a function of resolution alone (VERIFIED, exact series, e413).** The threshold θ_L is where 3·coll_L(θ_L) = 1.

| L | θ_L |
|---|---|
| 2 | none: 3·coll₂ = 3q > 1 on (½, 1); at ½ it is **5/3**, the g = −1 barrier factor (Q_n = (5/3)Q_{n−1}, recovered) |
| 4 | 0.58069 |
| 6 | 0.51365 (the e409 wall) |
| 9 | 0.50150 |
| 12 | 0.50018 |
| 18 | 0.5000029 |
| ∞ | ½ (3·Σp² = A₂) |

θ_L − ½ ≈ C·2^{−L}. *Every method whose conditions read letters at bounded resolution L has a threshold θ_L > ½. Reaching ½ requires a resolution that grows with depth.* Lemma S (§4c) works because a Gauss valuation on a fixed ball reads ever more Taylor components; pointwise conditions at a charged point (D and D′ at x) read mod 6, hence 0.51365.

**5.3 Amortization law (VERIFIED numerics, e413).**
- A family of balls of radius 3^{−ℓ}, each required to reach Gauss depth j = mℓ, costs Λ_m^ℓ with Λ_m = 3·Π_{n≤m} 3c_n.
- Λ₁…Λ₄ > 1 for every θ < 0.999. θ(m) (where Λ_m = 1) is 0.621, 0.535, 0.510, 0.5033, 0.50099, 0.50033 for m = 10, 30, 100, 300, 1000, 3000. So θ(m) − ½ ≈ 0.99/m.
- Equivalently, m*(θ) ≈ log Λ_entry/(1 − A₂), with Λ_entry = 3·(3q)·(3c₆)² ≈ 3·(5/3)·1.03² ≈ 5.3: 4952 / 989 / 101 / 12 at θ = 0.5002 / 0.501 / 0.51 / 0.6.
- *Reading (INFERENCE):* each fresh ball pays an entry cost, which is mostly the −1 parity factor 5/3. This is because at its first digit every shell ball reads the letter mod 2, exactly like g = −1. The ball recovers at rate A₂ per digit of over-resolution. The scale 1/(1−A₂) is the same one as the −1 renewal time (≈ 1900 levels at 0.5002, e403).

**5.4 Consequences for the open tail (INFERENCE; this sets direction).**
- The N_B ≥ 3 tail (near-triple clusters, X_r ≈ 3^{r/2}) has cluster radius ℓ ≈ r/2 and needs depth j ≈ r, so m = O(1) ≤ 4. Worst-case staircase counting therefore fails at **every** θ < 0.999 there, not just near ½. The tail is purely average-case.
- This matches the VERIFIED θ-independence of per-shell decay (×⅓ per level for θ = 0.3 … 0.9, e224). The mechanism controlling the tail does not see θ.
- *Design rule:* the tail lemma should be θ-free. Fix the word pair, average only over g (Haar on the shell), and bound the charged Haar mass by Weierstrass/Newton data of that fixed pair (cluster sizes k, tightness σ, leading valuation α). Only then take the letter-law expectation of those data. The letter-law step is a full-resolution energy (like Lemma S) whose threshold is ½. This is I54's mechanism, now with a reason: low-resolution digits must be averaged over g, because only high-resolution digits can be counted worst-case.
- Not explained by the ladder (checked, no fit): θ* = 0.503973 (Theorem A) would correspond to m ≈ 250, with no natural meaning. θ_c = 0.500242 is a renewal threshold, not a resolution one. They are left as they are.

## 6. Lemma H: θ-free fixed-word envelope (2026-12-27, I57, e414)

**Definition.** For a fixed pair (letters ω, ω′, distinct first letters), let D(h) = Σ3^i(h^{S_i} − h^{S′_i}) with h = 1/g. Build the *D′-tree* of shell s:
- start from the 2 residue balls (radius 3^{−(s+1)});
- split a ball into 3 children while D′ has Weierstrass degree ≥ 2 on it;
- the leaves b (radius 3^{−ℓ_b}, Gauss valuation φ′_b of D′) are the balls where D′ has degree ≤ 1.
Then E_H := Σ_leaves 3^{φ′_b − ℓ_b + s + 1}. No θ enters.

**Lemma H (PROVED (paper), not reviewed).** sup_r X_r(pair) ≤ C·E_H(pair), with C absolute.
*Proof sketch.*
- With Δ = h₁ − h₀ (v(Δ) = r − 1), D(h₁) − D(h₀) = D′Δ + d₂Δ² + …, and the higher terms have v ≥ 2r − 2. So flatness mod 3^{2r−1} forces v(D′(h₀)) ≥ r − 1.
- On a degree-0 leaf, |D′| = 3^{−φ′_b} is constant. So φ′_b ≥ r − 1, and the leaf's charge is ≤ 3^r·3^{r−1−ℓ}/(2·3^{r−2−s}) ≤ 3^{φ′_b−ℓ+s+O(1)}.
- On a degree-1 leaf, v(D′(x)) = φ′_b − ℓ + v(x − ζ). So the charged cosets lie within 3^{−(r−1−φ′_b+ℓ)} of ζ: at most 3^{φ′_b−ℓ+O(1)} of them, and none if φ′_b < ℓ.
- Leaves are disjoint and cover the shell. ∎ (The constants are to be fixed; the data give C ≤ 0.5 in this normalization.)

**Corollary H1 (PROVED (paper), given Lemma H).** Assume:
- (i) E_pairs[E_H] < ∞;
- (ii) a.s. D has no root that is also a root of D′, and D′ has no multiple root, so the tree is finite and X_r → 0 per pair.
Then E_shell f_r → 0 (per-shell Lemma D, L² content) by dominated convergence. (ii) is a measure-zero statement. So per-shell Lemma D ⟸ **CONJ H: E_pairs[E_H] < ∞**, a single θ-free-defined energy. This is the rigorous form of I52's CONJ B′.

**Tests (VERIFIED, e414).**
- Reviewer profile reproduced exactly.
- Charged MC pairs: max sup X/E_H = 0.5 over 116 (θ = 0.5002, 300k pairs) and 212 (θ = 0.6, 200k), r ≤ 9.
- Forced near-triple constructions of length 11/13/15: sup X = 3280.5 / 9841.5 / 29524.5 (r ≤ 16), against E_H = 17442 / 26190 / 118044 (ratio ≤ 0.38).
- Wrong variant E_0 = Σ 3^{φ_B} (residue balls only) stays at 756, ratio 4.3 → 13 → 39: it fails, as it must.
- Energy (MC, 300k pairs, s = 1): mean E_H = 5.46 at θ = 0.5002 and 5.03 at θ = 0.6. Tail 3^j P(E_H ≥ 3^j) for j = 2..6:
  - θ = 0.5002: 2.46, 0.065, 0.049, 0.019, 0.005;
  - θ = 0.6: 1.91, 0.17, 0.11, 0.047, 0.007.
  - Both decay, with nearly θ-independent sizes, consistent with §5.4.

**Where CONJ H sits.** The root-ball part of E_H is Lemma S for D′ (full resolution, threshold ½, §4c/e412). The deep-leaf part (m = O(1) regime) is exactly what §5.4 says cannot be done by worst-case counting at any θ. Note that E_H involves no g-average at all: it is a letter-law moment of fixed-word data. So the averaging I54 wanted is already spent inside Lemma H (counting cosets is the Haar measure), and CONJ H must be proved from the letter law. Its deep-leaf part needs average-case (not worst-case) control of near-double roots of D′. That is the honest residue.

**§6 addendum: locality of E_H (VERIFIED with caveat, e415; 40k untied pairs per θ, s = 1).**
- E[E_H] = 5.42 / 5.46 / 4.94 at θ = 0.5002 / 0.50005 / 0.6.
- The root-ball part carries almost all of it (5.41 / 5.44 / 4.88); the deep-leaf part is 0.010 / 0.026 / 0.059.
- Truncation: E_H computed from the first K letters equals the full E_H in every sample once K ≥ 6 (θ = 0.5002, 0.50005) or K ≥ 8 (θ = 0.6). Control at full length: error 0.
- At θ near ½ the deep part sits entirely on pairs whose difference walk never returns to 0 in the first 20 letters. So it is *not* tie-renewal.
- Caveat: 40k samples are blind to events rarer than about 1/40000. Long deep leaves exist (the length-15 constructions of e414). So this supports locality in mean, not a tail bound.
- *Reading (INFERENCE):* CONJ H splits into the root-ball part (Lemma S for D′: full resolution, worst-case, closes at ½) and a deep-leaf part that is small and local near ½. That makes "finite prefix enumeration plus a proven tail" the plausible route. The missing piece is a tail bound for deep leaves generated after letter K, i.e. P(a deep leaf first appears at letter K) decaying fast enough against its weight.

**§6 Lemma L (tail stability; PROVED (paper), elementary; VERIFIED e416).**
- Write D = D_K + 3^K R. Every Taylor coefficient of the tail's derivative has v ≥ K. So at any ball b with φ′_b(D_K) < K, all terms at or near the Gauss minimum are untouched, and the Gauss value and the Weierstrass degree are the same for D and D_K.
- Hence E_H(K) ≠ E_H ⟹ F_K: some node of D_K's D′-tree has φ′_b(D_K) ≥ K.
- e416 (θ = 0.5002, 20k pairs, K = 3..10): 0 violations. The wrong variant (threshold K+3) has 10/5/4 violations at K = 3/4/5.
- P(F_K) = 2.4e−3, 6.5e−4, 2.5e−4, 1.0e−4, 0 for K = 3..7. The root-ball share dominates up to K = 5.
- **Tail inequality (PROVED paper):** E|E_H − E_H(K)| ≤ E[Σ_{b node, φ′_b(D_K) ≥ K} E_H^{(b)}(D) + E_H^{(b)}(D_K)], where E_H^{(b)} is the leaf sum of the subtree under b.
- Subtree multiplier (DRAFT): going down one level raises the Gauss value by at most the degree. So below a degree-2 node, leaf weights grow at most like 3^{Δℓ} until the two D′-roots separate, giving E_H^{(b)} ≤ C·3^{φ′_b − ℓ_b + s + 1}·3^{σ_b} (σ_b = separation depth). This is I52's 3^{(k−2)δ} weight for k = 3, now derived from the tree.
- So the tail needs E[3^{φ′_b(D) + σ_b} ; φ′_b(D_K) ≥ K] → 0: a joint (flatness, tightness) moment. Next unit: measure it, and compute the worst-case staircase bound for the root-ball part (Lemma S for D′, with c′_n from e412).

**§6 root-ball tail, worst case (e417; PROVED (paper) bound, numbers exact series).** P(φ′_B ≥ j) ≤ Π_{i<j} cmax(A(i)), where A(i) = {m : i < j − (m−1)(s+1) − v₃(m)} (the v₃(k+1) shifts of d′_k = (k+1)d_{k+1} included; m ≤ 9 kept, which is valid since dropping components only weakens the condition).
- Σ_j (4/3)3^j P bound, s = 1: ≤ 37 (θ = 0.6), 115 (0.55), 376 (0.52, truncation tail 0.37). At 0.5002 the terms still grow at j = 80: the m ≤ 9 cap fixes resolution mod 18, with threshold 0.5000029 (§5.2), so convergence is extremely slow.
- Compared with MC at θ = 0.5002, j = 3: bound 4.1 vs observed 0.065, so it is about 60× loose.
- **Consequences.**
  - (a) The root-ball (degree ≤ 1 at the root) part of E[E_H] is finite for every θ > ½. This is S2's missing check, done.
  - (b) "Prefix enumeration + worst-case tail" cannot give *small* explicit tails: at 0.6, T(K) < 0.1 needs K ≈ 30 letters, far beyond enumeration. Quantitative closure is impractical; only finiteness is in reach.
  - (c) CONJ H is now exactly the degree ≥ 2 part: E[Σ_{nodes b with deg_b ≥ 2} E_H^{(b)}] < ∞, the near-double roots of D′.

## 7. Step back (loop it. 3, 2026-12-27): where CONJ H sits, a correction, and θ-uniformity

**CORRECTION (2026-12-27).** In §4c, §5, I55–I58 and the chat reports, I called "beating 0.51365" the bar. That is wrong.
- Theorem A (LEAN instances, method limit θ* = 0.503973) bounds the global g-average of Q_n. Each shell has positive Haar mass, so per-shell Lemma D already holds wherever ρ(θ) < 1 (outline l.529: "worse than Theorem A").
- **The open window for per-shell Lemma D is (½, θ*].** Any route that closes only above ≈ 0.504 adds nothing. In particular the worst-case counts of §4c/e417 matter only as finiteness statements, not as thresholds.

**Is CONJ H a restatement of W_D? Mostly yes in substance, but decoupled.**
- W_D (outline §5d hostile review) is the joint control of the class condition (v(Δ″) large: near-double roots of the derivative) and the charged condition, with the same coset digits pinned by both ("ζ pinned"). Lemma C died on that double use.
- Lemma H removes g entirely: the coset counting is done exactly inside each leaf. CONJ H is a pure letter-law moment of fixed-word root geometry, the deg ≥ 2 nodes of D′, i.e. W_D's class ≥ 1 pairs.
- So the coupling that killed Lemma C is gone. The review's objection to e259 ("unconditioned weights are not what Lemma C needs") does not apply to CONJ H, because E_H is an unconditioned expectation by construction.
- What is *not* gained: the residue is still the near-double-root content, and worst-case counting cannot reach it (§5.4).

**θ-uniformity hypothesis (CONJ HU; VERIFIED-in-progress, e418).**
- Per-shell f_r = Σ_k A₂^k·X_{r−k}^{untied}, up to the flatness bookkeeping: common prefixes of length k give D = 3^k h^{S_k} D_untied.
- So the whole ½ threshold sits in the geometric factor Σ A₂^k, and CONJ H need not see ½ at all. Data:
  - E[E_H] = 5.59 (θ = ½), 6.02 (0.45), 6.24 (0.4), 6.86 (0.35) (20k pairs each);
  - against 5.46 (0.5002) and 5.03 (0.6) (300k).
  - This fits the θ-free ×⅓ per-shell decay for θ = 0.3…0.9 (e224).
- If E_θ[E_H] < ∞ uniformly for θ in a neighbourhood of ½ (including θ = ½, the actual Collatz letter law), per-shell Lemma D holds on (½, ½+ε], which covers the open window.
- *The deep reading (INFERENCE):* the L² threshold is a renewal phenomenon of common prefixes only. Everything else (excursions, clusters, near-double roots) is θ-regular and lives equally well below ½. This also explains why every worst-case method stalls near ½: worst-case counts cannot tell internal ties (harmless, e415) from common-prefix ties (the renewal).
- Caveat: at θ = 0.5 and 0.45 the 20k tails rest on single samples. 300k runs are under way (e418).

### 7.1 Theorem R (reduction with renewal; PROVED (paper), not reviewed; VERIFIED e419)
**Lemma H′.** For a common prefix of length k (letter sum T) followed by an untied pair, sup_r X_r ≤ C·3^k·E_H(pair).
*Proof.*
- D_full = 3^k h^T D_u. In D_full(h₁) − D_full(h₀), the cross term (h₁^T − h₀^T)D_u(h₀) has v ≥ k + (r−1) + (r−k) = 2r−1, so it drops out.
- For k ≥ 1 the second-order term of D_u has v ≥ 2r−2 ≥ 2r−1−k. So charged at depth r ⟺ D_u(h₀) ≡ 0 (3^{r−k}) and v(D_u′(h₀)) ≥ r−k.
- The leaf count of Lemma H with r−k in place of r−1 gives the factor 3^k. ∎
- e419 (θ = 0.5002, 12 charged MC pairs + 2 near-triple constructions, k = 1,2,3, r ≤ 14): max X/(3^k E_H) = 0.500, the same constant as Lemma H. The wrong variant without 3^k reaches 13.5.

**Theorem R.** Fix θ > ½ and a shell s.
- Prefix weights are (Σp²)^k, so 3^k becomes A₂^k, and every (prefix, pair) is dominated by C·3^k E_H(pair) with total mass ≤ C·E[E_H]/(1−A₂).
- If CONJ H holds at θ (E[E_H] < ∞ on shell s) and a.s. no pair has an exact common root of D_u and D_u′ (so X_r → 0 pointwise), then E_shell f_r → 0 by dominated convergence, which is per-shell Lemma D.
- So **per-shell Lemma D ⟸ CONJ H**, with the full θ-dependence of the threshold in the explicit factor 1/(1−A₂).
- Status: every link is PROVED (paper) except CONJ H itself and the measure-zero statement (INFERENCE: an exact double root is a codimension-2 condition on a nondegenerate random series). Not reviewed.

### 7.2 Anatomy of the E_H tail (loop it. 5; VERIFIED, θ = ½, 60k untied pairs)
- Write D = Σ_{i: Z_i ≠ 0} 3^i h^{S′_i}(h^{Z_i} − 1), with Z_i = S_i − S′_i. Zero-walk positions drop out, so ties at Z = 0 inside an untied pair are exactly harmless (no renewal; this explains e415's "deep part not on walk returns").
- The 44 pairs with E_H ≥ 81 (out of 60000; top value 918) all have max v₃(Z_i) = 1 over even Z_i: **no high-order folds**. Instead the walk *sits on multiples of 6*, e.g. Z = 6, 5, 6, 6, 6, … and −6, −5, −6, −6, −9, −8, −12, −12.
- A letter tie at a resonant nonzero Z = z contributes (h^z − 1)·Σ 3^i h^{S′_i}, a single-word series times a factor of valuation s + v₃(z) (z even).
- So the tail is the **mod-6 resonance**: the order of g at the next precision, the same direction as the 0.51365 worst case (§5.2) and W_D's near-tied pairs. It is present but rare.
- Implication: CONJ H near ½ is governed by how long the walk lingers on resonant values. The resonant-lingering weight per tied letter is Σp² with factor 3 from... (to be measured: whether lingering at z ≠ 0 multiplies E_H by 3 per letter, which would be an A₂-renewal at nonzero z and would break CONJ HU).
- Next unit: an exact test. Take a resonant pair, append t letter ties at Z = 6, and measure E_H as a function of t.

### 7.3 The cascade structure of E_H and the only renewal (loop it. 6, step back; e418, e420, e421)
**Facts (VERIFIED).**
- *Deterministic exits (e420 + first-letter map, θ = ½).* E_H = 2 exactly, for every tail, unless D′(c) ≡ 0 mod 3 at the ball centre. At h ≡ −1 that means a ≡ b (mod 6) for equal parity, or a + b ≡ 3 (mod 6) for unequal parity (40/56 first-letter pairs a, b ≤ 8 are deterministic, with value 2).
  - After a ≡ b mod 6 with a tie at position 1, E_H = 6 exactly (150/150 MC; 400/400 at Z₀ = 6 for every number t ≥ 1 of ties).
  - Lingering of the walk at a resonant Z ≠ 0 does **not** renew E_H.
- *Root survival (e421, multilevel splitting, NPOP = 20000, θ = ½).* 3^K·P(φ′_B ≥ K) = 1.24, 2.45, 0.062, 0.046, 0.026, 0.0019, 0.0003 for K = 1..7, with no survivors at K = 8. It decays in steps with cliffs at K = 3 and K = 6, not flat. The control against direct MC (θ = 0.5002, K = 3..5) agrees within noise. Caveat: at K ≥ 7 the population descends from few ancestors.
- *e418 (300k, θ = ½):* mean E_H = 5.505, tail 3^j P(E_H ≥ 3^j) = 0.073, 0.057, 0.026, 0.012, 0.007 (j = 3..7), decaying at about ×0.5 per step.

**Principle (CONJ F, "only exact ties renew"; INFERENCE with the evidence above).**
- E_H is a stopping-time functional: digits peel until a unit appears, which freezes the leaf. Three ways to keep going:
  - (i) exact ties, Z = 0 terms vanish: free, but they add nothing to D, so they cannot extend flatness except as a *common prefix*, which is the A₂-renewal handled exactly by Theorem R;
  - (ii) folds, letter differences ≡ 0 mod ord(g mod 3^m) = 2·3^{m−s}: weight θ^{2·3^{m−s}}, superexponentially small (SOURCED in repo: outline §3, (T^pair) counterexample and (T_G));
  - (iii) fresh cancellation: a generic per-digit cost.
- Worst-case counts fail near ½ because they cannot tell (i) from a genuine pass: the "tied zero-carry state" of e255/e409 is (i), and it is free *but sterile*.
- If CONJ F holds, the survival probability decays like Π(generic) × (fold weights), with no θ-dependence at ½. Then E_θ[E_H] is finite and continuous through ½ (CONJ HU), and Theorem R gives per-shell Lemma D on the whole open window (½, θ*].
- **Relation to (T_G) (outline §3).** (T_G) is the D-tree analogue over all of G; it would give θ* = ½ for the *global* average. CONJ H is the D′-tree, per-shell version, which is weaker and suffices for a.e. Both are "folds are the only non-renewal resonance" statements. That makes CONJ F the common core, a candidate for the single structural lemma behind the whole programme.
- Next unit: try to *prove* CONJ F in its simplest instance. Root survival past the first cliff (K = 3 at s = 1) needs a ≡ b mod 6 or a + b ≡ 3 mod 6 *and* a condition on the second letters; compute the exact conditional survival law by enumeration over residues (exact rationals) and identify the fold structure of the cliff at K = 6.

### 7.4 Sterile ties, quantified (loop it. 7; e421b, θ = ½, NPOP = 8000)
- The worst-case DP (e255, e409, e417) stores the carry as one residue. The real carry after K digits is the frozen 3-adic number D_past/3^K. During a tie run (Z = 0 terms vanish), flatness continues **exactly while φ′(D_past) − K > 0**, deterministically.
- Measured frozen excess φ′(D_K) − K among level-K survivors (400-sample subsets):
  - K = 2: {0: 398, 1: 1, 2: 1};
  - K = 3: {0: 53, 1: 21};
  - K = 4: {0: 340, 1: 60};
  - K = 5: {0: 394, 1: 6};
  - K = 6: {0: 121}.
- So a tie run buys at most about one digit; the DP's unlimited Σp²-per-digit passes are an artefact of truncating the carry.
- **CONJ E (excess ⇒ fold):** excess(D_K) ≥ t forces a fold of order about t (some walk value Z_i ≡ 0 mod 2·3^{t−c}). Then tie runs cost θ^{2·3^{t−c}} beyond the first c digits, and a DP with carry tracked to depth c plus the fold weights would be a rigorous bound with no A₂ ≈ 1 slack. Under test.

**CORRECTION (loop it. 8, e422): CONJ E (excess ⇒ fold) is FALSE.** Exhaustive enumeration (θ = ½, s = 1; K = 2 with letters ≤ 20, K = 3 with letters ≤ 9) finds prefixes flat to depth K with excess 2 and 3 and *no* fold (no even walk value, or v₃ = 0). Example: K = 3, excess 3, with fold class −1 (2 prefixes). Excess can come from fresh cancellation.
**What holds instead (VERIFIED, exact weights on the enumerated range): the excess law is super-geometric.**
- Given flatness at K, P(excess ≥ 1) ≈ 0.29 (K = 2), 0.30 (K = 3); P(≥ 2) ≈ 0.0062 / 0.0084; P(≥ 3) ≈ 4e−6 / 5e−6.
- Ratios 0.3, 0.025, 0.0007, faster than any geometric.
- **CONJ E′:** P(excess ≥ t | flat_K) ≤ η_t, uniformly in K, with Σ_t η_t·C^t < ∞ for every C.
- Under E′, tie runs (cost Σp² per letter, gain 3 per digit) contribute Σ_t η_t A₂^t < ∞ at *every* θ, so they are sterile in the strong sense. A carry-tracked DP plus the E′ table would then be a rigorous route to the root part of CONJ H near ½.
- E′ is about the arithmetic of frozen 3-adic sums of short words, still a statement about random letters, but no longer about A₂ ≈ 1.

### 7.5 Step back (loop it. 9): the fewnomial view, and why folds are the only enemy
- **Structure.** D_K = Σ_{i<K} 3^i h^{S′_i}(h^{Z_i} − 1) is a 2K-term exponential polynomial. By Lemma L the whole D′-tree of D equals that of D_K, where K is the depth of the first flat node. So the cluster complexity of a pair is the root geometry of a *fewnomial* with 2K terms, whatever the exponents.
- **Tool (SOURCED).** Lenstra (1999, Prop. 7.2, as quoted in arXiv:1008.4808): a polynomial with t+1 terms over a finite extension of Q_p has at most c·t²(p^f − 1)(1 + e·log(et/log p)/log p) roots in that field, *independent of the degree*. Poonen (arXiv:math/9806070) proves the q^k bound only in characteristic p. Constants not verified from the original.
- **Why it does not apply directly.** The Weierstrass degrees in the D′-tree count roots in C₃ (the closure), and over C₃ no degree-free bound exists: x^{3^m} − 1 has 3^m roots in one small disc. In D these are exactly the factors h^{Z_i} − 1 with Z_i ≡ 0 mod 2·3^m: **folds**.
- **Synthesis (INFERENCE).** Three independent views now name the same single enemy:
  - (a) the resolution ladder: thresholds are set by the orders of ⟨g⟩;
  - (b) CONJ F: only exact ties renew, and folds are the remaining resonance;
  - (c) the fewnomial obstruction over C₃: cyclotomic clustering.
- **CONJ F′ (cyclotomic fewnomial).** For D_K of our shape, the D′-Weierstrass degree of any ball in the shell is ≤ P(K) + Σ_{i<K} 3^{max(0, v₃(Z_i) − c)}·1{Z_i even}, with P a polynomial.
  - The non-cyclotomic complexity is Lenstra-type, poly(K).
  - The cyclotomic part costs θ^{2·3^m} per unit of 3^m, superexponentially rare.
  - With Lemma L, Lemma H, Theorem R and the super-geometric excess law (CONJ E′), F′ would leave only the flat-depth decay Σ_K 3^K P(F_K)·poly(K) < ∞. At θ = ½ the data show c_K = 3^K P(F_K) falling 0.062 → 0.0003 by K = 7 (e421).
- Next unit: test F′ numerically (root-ball D′-degree of D_K for K = 3..12 against the fold profile of Z).

**§7.5 addendum (loop it. 10, e423). CORRECTION to CONJ F′: the cyclotomic part is empty on shells.**
- *Lemma Cy (PROVED, elementary).* The roots of h^Z − 1 in C₃ are ±ζ (ζ^{3^j} = 1) with v(h+1) ∈ {∞} ∪ {1/φ(3^j)}, all ≤ ½ except h = −1. A shell ball (v(h+1) = s ≥ 1, radius 3^{−(s+1)}) contains none of them. So folds never create root clusters in shells. They only shift valuations uniformly (|h^Z − 1| = 3^{−(s + v₃(Z))} on the shell for even Z), which is flatness, not degree.
- *e423 (θ = ½, s = 1):*
  - pure folds (first-letter difference 2, 6, 18, 54, identical tails): root D′-degree 0 in 30/30 each;
  - random pairs with K = 3, 6, 10 (3000 each): root D′-degree ≤ 1 in every sample, whatever the fold class.
- *Consequence.* CONJ F′ reduces to "non-cyclotomic Weierstrass degree on shell balls ≤ poly(K)", and the data put it at ≤ 1 except for rare near-triple clusters. The live difficulty of CONJ H is **flatness** (Gauss valuation: e421 cliffs, e422 excess law), not root multiplicity.
- A p-adic Tijdeman/Vandermonde route (write f on the disc as Σ α_j e^{λ_j z} with λ_j = exponents; then φ ≤ min v(α) + (t−1)(s+1) + v₃(det V(λ))) bounds flatness by exponent near-coincidences mod 3-powers. It is too weak as stated (v₃ det V ≈ K² for random exponents). Recorded, not pursued.

### 7.6 Two-state bound: the root part of CONJ H ⟸ CONJ E′, at every θ including ½ (loop it. 11; DRAFT; e424)
**Costs at θ = ½ (exact over residues, e424).** For component set A (Lucas period L):
- all-state max 3c_A (attained at the tie u = u′, t = 0);
- untied max 3c*_A (u ≢ u′ mod L);
- tied-state exit 3·max_t P(collision, a ≠ b).

| A | 3c_A | 3c*_A (untied) | tied exit (3×) |
|---|---|---|---|
| D: [0,1] (mod 6) | 1.032 | 0.889 | 0.431 |
| D: [0..3] (mod 18) | 1.000 | 0.803 | 0.375 |
| D′: [1,2,3] (mod 18) | 1.188 | 0.962 | 0.516 |
| D′: [1..4] (mod 18) | 1.188 | 0.949 | 0.422 |

- Full-resolution limits: untied → 3·max_{d≠0} P(a−b = d) = 3θ(1−θ)/(1+θ) (= ½ at θ = ½, ≤ 0.515 for all θ); tie entry ≤ the same; tie exit → about the same.
- Single-component sets cost > 1 (D: 1.33, D′: 1.82). But in the Lemma S staircase at depth j only (s+1) digits per component count n have n components, so these give a constant factor C_N.

**Proposition T2 (DRAFT, conditional).** Assume CONJ E′: given flatness to depth K, the frozen excess satisfies P(excess ≥ t) ≤ η_t, uniformly, with Σ_t η_t A₂^t =: B < ∞ (measured at θ = ½: η = 0.3, 0.007, 5e−6, so B ≈ 1.31).
- Sequential conditioning with the state split untied / tied gives a renewal: untied digits cost ≤ 3c*, a tie excursion costs ≤ (entry)·B·(exit).
- Hence 3^j P(φ′_B ≥ j) ≤ C_N·λ^j, where λ solves λ² = (3c*_∞)λ + (3c*_∞)²B. At θ = ½: λ ≈ 0.875 < 1.
- So the root part of E[E_H] is finite, with no A₂ ≈ 1 slack. The θ-dependence enters only through B(θ) and c*(θ), both regular at ½.

**Caveats (must be closed before any upgrade).**
- (1) Fold states (Z ≡ 0 mod L, Z ≠ 0) behave like ties for v₃(Z) digits. At L = 6 (≤ 2 components) these are the mod-6 lingering states of §7.2. They need their own excess bookkeeping, plausibly absorbed into C_N because they matter only at low resolution.
- (2) E′ is used conditionally on the entire past (flatness *and* the untied history). The measured η is conditional on flatness only.
- (3) The per-digit sup bounds must be taken over the joint (state, carry target); e424 does this for the target t but takes the max over states separately per digit (valid as a sup bound).
- (4) The deep-leaf part of CONJ H (deg ≥ 2 nodes) is not covered. Lemma Cy plus the data (degree ≤ 1 at the root in 9000 samples) say it is rare, not that it is summable.
- **Status:** DRAFT conditional reduction. Root part of CONJ H ⟸ E′ + (1)–(3). E′ is a statement about the arithmetic of frozen 3-adic sums of short words, with super-geometric numerics (e422).

**§7.6 addenda (loop its. 12–13).**
- *Step back: is T2 new?* Outline §5d (l.760) already says "a pair reaches the tied state only after an excursion whose 3-adic sum vanishes to the current precision", and asks for a *g-transversality* lemma. T2 is that same insight implemented on the **letter side**, after Lemma H removed g: the tied state is sterile because the frozen excursion sum has bounded excess. CONJ E′ is the letter-side transversality statement. Verdict: the outline's own named next lemma, made quantitative and conditional. Not a bypass of W_D; a precise form of what W_D needs.
- *Caveat (2) checked (e421c, θ = ½, NPOP = 12000).* The relevant conditional is the excess at the moment a tie is in progress (Z_K = 0). Measured: K = 2: 400/400 excess 0; K = 4: 25/25; K = 5: 41/42 (one excess 1); K = 6: 8/8. So conditional on a tie, flatness essentially never survives the next tie digit: B ≈ 1, and T2's rate improves to λ ≈ (0.5 + √1.25)/2 ≈ 0.81 at θ = ½. Small samples at K ≥ 4.
- *e418, θ = 0.45 (300k):* E[E_H] = 5.89, tail 0.037, 0.035, 0.023, 0.010, 0.015 (j = 3..7; the last rests on 2 samples). Consistent with finiteness below ½ (CONJ HU).
- *Caveat (1), fold states (loop it. 14, e421d, θ = ½, NPOP = 12000).* Excess among survivors in a mod-6 fold state (Z_K ≡ 0 mod 6, Z_K ≠ 0):
  - K = 2: {0: 137, 1: 9, 2: 1}; K = 3: {0: 19, 1: 8, 2: 1}; K = 4: {0: 213, 1: 187}; K = 5: {0: 398, 1: 1, 2: 1}; K = 6: {0: 26}.
  - So folds are *less* sterile than ties (P(excess ≥ 1) up to 0.47) but excess ≥ 2 is rare. Fold-block weight B_f ≲ 1.5.
  - Where folds occur (INFERENCE): a fold state at digit i needs Z_i ≡ 0 mod L(n(i)), with L ≈ 2·3^{⌊log₃ n⌋+1} and n(i) = ⌈(j−i)/(s+1)⌉. The walk spread is |Z_i| ~ 2√i (θ = ½). So folds are frequent only where L(n(i)) ≲ √j: O(√j) digits at depth j, giving a factor exp(O(√j)), subexponential.
  - Hence caveat (1) is absorbed: Σ_j e^{O(√j)}λ^j < ∞ for λ < 1. To be made rigorous: a fold-state bound uniform in the past, like E′.

### 7.7 Step back (loop it. 15): untied amortization and the exact residue (e425)
- Untied per-digit costs for the D′-jet [1..n] at θ = ½ (e425): 3c* = 1.823, 1.040, 0.962, 0.949, 0.949, 0.754, 0.754, 0.754, 0.802, 0.753, 0.753, 0.753 (n = 1..12; mod 6/18/54), against all-state 1.830, 1.225, 1.188, …, 1.003.
- **Untied amortization m* = 11 at θ = ½**, against all-state "never at ½" (≈ 5000 at 0.5002, §5.3). Once ties are sterile (T2), a fresh ball pays its entry cost back after depth ≈ 11 × radius, essentially θ-free.
- **The residue (exact).** Near-triple clusters have depth/radius m ≈ 2. With two D′-roots at separation 3^{−(s+1+σ)}, a union bound over the 3^σ cluster positions and point conditions on d′₀, d′₁, the cost per unit σ is 9·c*_{[1,2]}·c*_{[1]} = 9·0.347·0.608 ≈ 1.90 > 1 (all-state: 2.24). Point conditions read letters mod 6 only, which is the resolution wall of §5.2.
- So, after Lemma H, Theorem R, Lemma L, T2 and sterility, **the whole open content is: near-double roots of D′ in shell balls**, controlled by point-resolution features and a union bound over the cluster position.
- **Proposed fix:** replace the union bound by the discriminant of the quadratic Weierstrass factor of D′ on the parent ball. It is centre-independent, so there is no 3^σ loss. The needed cost is then 3·(cost of two discriminant digits) < 1, i.e. a per-digit discriminant collision below 1/√3 ≈ 0.577. Data: e410 tightness decays at about ×1/9 per level (generic), which would give 1/3.
- **Discriminant route, crude version: FAILS (loop it. 16, e426).** At θ = ½ the law of the D′-jet digit difference δ ∈ F₃³ (components [1,2,3], mod 18) is so concentrated that its 9 heaviest atoms carry 0.969 of the mass (15 heaviest: 0.995), over untied and all states alike. A worst-case quadric condition therefore passes almost surely, giving 3·b² ≈ 2.8 ≫ 1.
  - *Reading:* the fresh randomness per digit is low-entropy (H(a) = 2 bits at θ = ½; letters 1, 2 carry 75%). Any bounded-resolution condition with an *adversarial carry target* can absorb it.
  - The deep residue therefore needs the carries treated as *random*: the target at digit i is the frozen 3-adic number D_past/3^i, not a free parameter. That is an infinite state, which is the structural reason no finite worst-case or carry-truncated DP closes the near-double-root part.
  - What would: a statement that the frozen carry digits are equidistributed (or merely not concentrated on the few atoms of δ) along near-double-root configurations, i.e. letter-side transversality for D′. Same species as CONJ E′, one derivative higher.

### 7.8 p-adic root repulsion for D′ (loop it. 17, e427; VERIFIED numerics, INFERENCE reading)
**Test.** For untied pairs (a₁ ≠ a′₁), walk the D′-tree of shell 1 and record d, the deepest node of Weierstrass degree ≥ 2 (d = 0: the root ball itself; d = −1: none). Need: the per-level ratio P(d ≥ k+1 | d ≥ k), summed over child positions, must be < 1/3 for the deep part of CONJ H to converge (subtree weight 3 per level). Generic random analytic function (two net digits per level: 2 on D′, 1 on D″, minus 1 absorbed by the position): 1/9. Worst-case carries (§7.7): 9c*₁c*₂/3 ≈ 0.63.
- **Control (non-vacuity):** e414's adversarial constructions give d = 3, 3, 4, 5 (reviewer, build11/13/15).
- **θ = ½, 10⁶ pairs:** P(d ≥ 0) = 8.1e−5, P(d ≥ 1) = 1.4e−5, P(d ≥ 2) = 2e−6, P(d ≥ 3) = 1e−6. Ratios 0.17, 0.14, then counts 2 → 1.
- **The same statistic for D (control):** P(d ≥ 0) = 4.2e−5, ratio 0.12 (e410 saw ≈ 1/8 for D).
- **Root-jet anatomy (20k pairs, centres 2, 5):** v(D′(c)) has tail 0.58, 0.28, 0.10, 0.03, 0.010 for v = 0..4. Joint (v(d′₀), v(d′₁)): when d′₀ ≡ 0 mod 3, d′₁ is almost always a unit (top atoms (1,0,·), (2,0,·), (3,0,·)). This is the mod-3 face of the repulsion: the i = 0 term fixes (d′₀, d′₁) mod 3 by (a₁, a′₁) mod 6, and a common zero needs a special residue pair.

**Reading (INFERENCE).** The near-double-root residue, which worst-case bounds price at 0.63 per level, behaves at θ = ½ like a generic 3-adic analytic function, with ratio ≈ 0.15 < 1/3 (margin about 2). The deep part of E[E_H] it feeds is of order 8e−5·Σ_k 3^k·0.16^k ≈ 1.6e−4, against the e415 measured deep part 0.010 at 0.5002. So the measured deep part is dominated by degree-1 leaves with large φ′ (that is, the root-tail/E′ species), not by double roots.

**Step-back framing (for it. 18).** "deg ≥ 2 at depth d" means that the 2-jets (Y, ∂Y, ∂²Y)(c) of the two branches collide to precisions (≈ 2l, ≈ l, 0), given distinct first letters. So the deep part is bounded by an *untied jet-collision probability*: an L² mass of the jet law of one word, with the tie channel removed. That is the derivative-lifted analogue of Q_n (cf. the (Y, Z) self-similar rule, l2_geometry l.475). The repulsion ratio is its per-level growth rate. Closing it would need an averaged (L²/Rényi-2) statement about the jet digit process. The worst-case digit law is too concentrated (e426), but collision probabilities average over the carries, which is what the data show.
- SOURCED (pointer only, statements not checked): p-adic Kac–Rice and root repulsion for Haar-random polynomials, Evans [arXiv:math/0602478], Caruso [arXiv:2110.03942]. Their coefficient models are Haar, ours are lacunary with letter-driven exponents, so they give no theorem here.

### 7.9 Step back (loop it. 18): T2 + E′ is I41 v2 made g-free; the translation-state death law is the whole content
- **Dictionary.**
  - A "tie in progress" (Z_K = 0 after a divergence, with frozen difference D_K ≠ 0) is exactly I41's *translation state* (α ≡ 1, β = D_K ≠ 0). I41 v1 died because a lift adversary kept these alive, "although they truly die after v₃(β) steps".
  - E′'s excess t is v₃(β) − K, measured as a Gauss norm on the shell ball. So **CONJ E′ = the death law of translation states**: P(survive t more tied digits | reached) = η_t, super-geometric.
  - T2's B = Σ_t η_t A₂^t is I41 v2's defective-return weight G_def, written per pair after Lemma H has removed g. At θ = ½, A₂ = 1, so B = Σ η_t ≈ 1.31 (e422), or ≈ 1 when a tie is in progress (e421c).
- **Is this a restatement?** Yes, of W_D (outline §5d), in its cleanest form so far. Three things are new:
  - (i) the form is g-free: a statement about one pair of words and the shell ball, not about g;
  - (ii) the untied part is θ-free and < 1 at every θ, with no lift adversary (e424/e425);
  - (iii) near-double roots are repelled (e427: ratio 0.15 vs 1/3) and are not the issue.
- **The barrier, located.** At g = −1 (s = ∞) frozen sums are integer identities, so η_t = 1 for all t. In shell s the ball misses −1 by 3^{−s}, so η_t can stay large only for t ≲ s, and the per-shell constant blows up with s. This is consistent with the shell structure of Lemma D (a countable union).
- **Why η should be super-geometric (heuristic, INFERENCE).** Excess t means the frozen 2K-nomial vanishes mod 3^{K+t} *identically on the ball*. Each new digit is a function of a finer grid coordinate, so it imposes many point conditions. A fewnomial has only about 2K free exponents, so these conditions are dependent, but their number grows with t while the frozen data do not. Data: η = 0.3, 0.007, 5e−6.
- **Decision.** Attack E′ directly as a finite, exact statement for small K: an exact rational excess law at a tie, by enumeration with letter truncation and a rigorous tail bound. Then look for the mechanism that makes excess ≥ 2 cost about ×1/40 (resolution refinement?).

### 7.10 Exact tie excess (loop it. 19, e428) and a CORRECTION to T2's rate
**e428 (exact rationals, θ = ½, s = 1, letters ≤ AMAX, conditional on the truncated set).** Pairs tied at K (S_K = S′_K) and flat to K on a root ball; excess t = φ′(D_K) − K.

| K (AMAX) | flat & tied mass | P(t ≥ 1) | P(t ≥ 2) |
|---|---|---|---|
| 2 (12) | 4.2e−2 | 0 | 0 |
| 3 (12) | 4.5e−5 | 0.474 | 1.1e−3 |
| 4 (9 / 12) | 1.6e−5 | 0.0247 / 0.0265 | 2.0e−5 / 2.0e−5 |
| 5 (8) | 2.2e−6 | 0.0095 | 1.1e−3 |

- K = 3 (the first cliff) is dominated by mod-6 folds at the first letter, Z₁ = ±6 (80 + 80 + 30 + 30 of the top structures). K = 4 has Z = (±3, 0, ±1, 0) and fold mixtures.
- The tail is *not* super-geometric at K = 5 (P(t ≥ 2)/P(t ≥ 1) = 0.12), with AMAX = 8 truncation. "Super-geometric" in E′ is withdrawn. What T2 needs is only Σ_{t≥1} η_t small uniformly in K; observed ≤ 0.48, and ≤ 0.03 for K ≥ 4.

**CORRECTION (T2's rate, §7.6 and its addenda).** λ ≈ 0.875 and λ ≈ 0.81 used an untied per-digit cost 3c* → 3θ(1−θ)/(1+θ) = 0.5 "at full resolution". That limit is unsupported. e424 printed it as an assumption, and e425 shows 3c* stable near 0.753 at mod 18 and mod 54 (n = 6..12 components): the jet digit difference is not a function of a − b.
- With realistic costs u = 0.753, entry ≤ 0.5, exit 0.38–0.52, B ≈ 1.01–1.31, the worst-case renewal gives λ ≈ 0.97–1.08: **marginal, does not close as stated**.
- The true (MC) combined rate within a resolution band is ≈ 0.7 (e421: 3^K P(flat_K) = 0.075, 0.053, 0.036 for K = 3..5), with extra drops at the cliffs (K = 3, 6).
- So T2's renewal with separate sup bounds loses the margin. The fix is a joint DP on the residue state (u, u′ mod L) with the adversary only on the carry target, and ties weighted by η (caveat (3) of §7.6 is now essential, not cosmetic).

**CORRECTION to the it. 19 correction (loop it. 20, e429).** The "λ ≈ 0.97–1.08, marginal" verdict counted tie entry twice. Entry to a tie is one branch of the untied collision mass, not an extra factor on top of it.
- *Proper Bellman bound (e429).* Residue model at period L; sup over carry targets at every untied digit. Untied mass splits into U_s(t) (next untied) + E(t) (next tied); tied states exit with x* or stay with weight A₂·η.
  - Fixed point: λ = max_t [U_s + E·x*/(λ − A₂η)].
  - θ = ½: λ(η) = U_tot (0.962 / 0.949 / 0.754 / 0.754 for A = [1..3], [1..4], [1..6], [1..8]) for all η ≤ 0.47.
  - The threshold η* (λ = 1) = 0.68 / 0.74 / 0.81 / 0.81.
  - Controls: η = 1 (no sterility) gives λ = 1.16–1.24 > 1, so it fails as it must. The it.19-style separate-sup variant gives 1.32–1.68 (the wrong variant fails).
- *What the bound needs (made precise).* The decomposition by tie excursions is rigorous by the chain rule if
  - (E′_unif): for every prior excursion pattern π, P(excess ≥ t+1 | excess ≥ t, tie_i, flat_i, π) ≤ η, with A₂η < η*.
  - The untied segments use sup bounds, valid because fresh letters are independent of the past and carries are functions of the past.
  - Inside a tie the pass event is a deterministic function of the past, so η must be an *average* over pasts. It cannot be put inside a sup-over-carries DP, and the chain-rule decomposition is the only way to use it.
- *Data vs need (θ = ½).* Per-step continuation from e428: 0.47 (K = 3, mod-6 folds), 0.025, 0.0095 (K = 4, 5); 0.002–0.12 for t = 1 → 2. Mod-6 fold states (e421d): ≤ 0.47. All < η* = 0.68, so the margin is a factor ≈ 1.45 at the worst level (K = 3) and ≳ 25 for K ≥ 4. Not uniform in π (caveat (2) stands).
- **Status:** Proposition T2′ (DRAFT, conditional). Root part of CONJ H at θ = ½ ⟸ E′_unif with η < 0.68 for ties and mod-L folds, plus the O(√j) fold band (it. 14) and the constant from ≤ 2-component digits. This supersedes λ ≈ 0.875/0.81 (wrong ingredient) and the "marginal" verdict (double count).

### 7.11 Step back (loop it. 21): intermittency, and why pointwise sterility cannot go below ≈ 0.524
- **Abstract picture.** The pair process alternates two regimes.
  - Untied, "chaotic" digits: fresh letters enter every digit, and a sup over carries already contracts (U_tot ≈ 0.75 at θ = ½, θ-free).
  - Tied and folded, "laminar" digits: no fresh input, and the frozen past decides. Their loop weight is A₂ = 3(1−θ)/(1+θ): contracting for θ > ½, **neutral at θ = ½**, expanding below.
  - So θ = ½ is an intermittency (Pomeau–Manneville-type) transition. Lemma D near ½ is the statement that laminar phases are *leaky*: they end because the frozen sum's excess runs out, not because noise kicks them out.
  - The shell index s is the distance to the neutral point: at g = −1 laminar phases never end (integer identities, Q_n = (5/3)Q_{n−1}), and in shell s they can last about s digits. This matches the per-shell, countable-union structure of Lemma D.
- **General principle (all routes so far).** Sup-over-carries bounds work exactly where fresh randomness enters a digit. On the resonant set (ties, folds) the pass event is a deterministic function of the past, so only averages over pasts can bound it. This is why I41 v1, e426 and T2's first form failed, and why T2′ (e429) isolates E′_unif as the single input.
- **Calibration: pointwise sterility from the entry letter.** At a tie entry a − b = −Z is fixed, and a is the only fresh variable. Its conditional law is geometric with ratio θ², with atom 1 − θ² (= 0.75 at θ = ½). An adversarial past can align with that atom for *all* later tie digits (the same a feeds them), so the pointwise sterility bound is η ≤ 1 − θ².
  - Closing T2′ then needs A₂(1−θ²) = 3(1−θ)² < η* ≈ 0.68, i.e. **θ > 0.524**. That is worse than the elementary per-shell mean bound (θ > 0.51365) and Theorem A (0.504).
  - So *no argument using only fresh letters at the tie can beat the known bounds.* Going below needs equidistribution of frozen carries conditional on flatness, which is the content of E′_unif. (INFERENCE, simple arithmetic; θ_c = 1 − √(η*/3) ≈ 0.524.)
- **Heuristic for E′_unif.** If frozen carry digits were equidistributed in the n(K) ≈ K/2 active components, η_K ≈ 3^{−n(K)}. e428: 0.47, 0.025, 0.0095 for K = 3, 4, 5. These decrease, but more slowly than 3^{−n}: the low-resolution components share digits.
- **Decision.** The line is not a restatement of a *solved* wall, but it is W_D in its sharpest form (I41 v2 → E′_unif). Next units:
  - (a) measure E′ *conditionally on the excursion pattern* (caveat (2)) at K ≤ 6, exactly, with e428 extended to two-tie patterns;
  - (b) look for an algebraic reason the frozen carry at a tie is spread: the entry term's higher digits are fixed by a, but the earlier terms' higher digits come from S_k at resolution beyond its size (Lucas/binomial digits of the partial sums).

**§7.11 addenda (loop it. 22: e428b pattern-conditional sterility; e427 at θ = 0.6).**
- P(excess ≥ 1 | tie_K, flat_K, pattern), exact, θ = ½ (patterns: prior exact tie at some k < K; prior mod-6 fold):

| K | no tie, no fold | no tie, fold | tie, no fold | tie, fold |
|---|---|---|---|---|
| 3 | 0.0037 | **0.637** | | |
| 4 | 0.144 | 0.041 | 0.044 | 0.0023 |
| 5 | 0.126 | 0.0026 | 0.018 | 0.0011 |

  - The only large value is the K = 3 fold pattern (Z₁ = ±6), which lies in the low-resolution band where the ≤ 2-component costs already exceed 1 (a constant factor).
  - From K = 4 on, every pattern is ≤ 0.15 < η* = 0.68. A prior tie *lowers* the continuation, with no sign of tie clustering. E′_unif is consistent at the pattern level checked (K ≤ 5).
- e427 at θ = 0.6 (10⁶ pairs): D′ near-double-root ratios 0.126, 0.10 (θ = ½: 0.17, 0.14); D control 0.048. Repulsion strengthens mildly with θ and is not critical anywhere.

**§7.11 addenda (loop it. 23: deeper K by splitting; shell 2 exact).**
- *e421e (θ = ½, s = 1, NPOP = 25000).* 3^K P(flat_K) = 1.27, 2.53, 0.083, 0.066, 0.029, 0.0031, 0.0002 for K = 1..7. The population died at K = 8 (effort-limited, not a zero).
  - Tie-in-progress excess ≥ 1: K = 4: 3/68 (no prior tie), 0/147 (prior tie); K = 5: 1/129, 1/28; K = 6: 0/38; K = 7: 0/11.
  - Sterility tightens with K, as the equidistribution heuristic predicts. The root sum Σ_K 3^K P(flat_K) ≈ 4.0 in data.
- *e428 at shell s = 2 (exact, θ = ½).* The intermittency picture predicts longer laminar phases closer to −1.

| K (AMAX) | P(t ≥ 1) | P(t ≥ 2) | max over patterns of P(t ≥ 1 \| pattern) |
|---|---|---|---|
| 3 (12) | 0.0034 | 2e−6 | 0.475 (prior fold, mass 0.4%) |
| 4 (10) | 0.163 | 0.041 | 0.339 (prior fold) |
| 5 (7) | 0.074 | 0.0030 | 0.207 (prior tie + fold) |

  - Compared with s = 1 at K = 4 (P(t ≥ 2) = 2e−5), shell 2 has P(t ≥ 2) = 0.041: laminar phases do last longer as s grows, as predicted.
  - All pattern values stay < η* = 0.68 (VERIFIED for K ≤ 5, letter truncation AMAX). The prediction to test next: sterility fails at small K once s ≳ K, but recovers for K ≫ s. That would make the per-shell constant ~ exp(O(s)), consistent with Lemma D's countable union.
- The e427 θ = 0.45 run was lost in a worker restart and not rerun (θ < ½ is not the target).

### 7.12 Step back (loop it. 24): the shell index, and T2′ as a softened −1 renewal
**Data.**
- *e428 at s = 3 (exact, θ = ½).*
  - K = 3: P(excess ≥ 1 | tie, flat) = 0.646 and P(≥ 2) = 0.221, both patterns ≈ 0.63–0.66.
  - K = 4: overall 0.0065, but the prior-tie-and-fold pattern is 0.754 (mass 0.6%).
  - K = 5: overall 0.250, with the prior-tie pattern at 0.603.
  - So once s ≳ K, the sterility η approaches or exceeds η* = 0.68 (at s = 1, 2 it stays below 0.48). This is the predicted laminar band of length ≈ s. Recovery at K ≫ s is not reachable exactly here (K ≤ 5).
- *e418 per shell (θ = ½, MC).* E_s[E_H] = 5.51 (s = 1, 300k), 6.98 (s = 2, 60k), 8.28 (s = 3, 30k).
  - The tail profile 3^j P(E_H ≥ 3^j) is a plateau ≈ 1.2 for 1 ≤ j ≤ s, then a bump (2.5 / 2.4 / 2.2) at j = s+1, then a cliff (≤ 0.06).
  - **Each extra shell adds one plateau level: E_s[E_H] ≈ 4.1 + 1.4s, linear, not exponential.**
**Reading (INFERENCE).**
- *T2′ at s = ∞ is the outline §5b −1 renewal.* §5b's φ_r chain solves 1 = A₂/λ + Σ_j g_j λ^{−j} (no sterility: frozen sums at −1 are integer identities). T2′ solves λ = U_s + E·x*/(λ − A₂η). With η = 1 both reduce to "A₂ + (excursion weight) < 1".
  - The difference is in the excursion weight: §5b's exact chain has G(1) ≈ 10⁻⁴-scale, while T2′'s sup bound pays E·x* ≈ 0.2.
  - So T2′ is very lossy on excursions. Its margin comes entirely from sterility η < 1, which only exists at finite s.
- *Per-shell picture.* In shell s the first ≈ s digits are laminar (η ≈ 1, the −1 identities hold mod 3^{s+1}); after that, sterility applies. The plateau of e418 is that band. Each band level costs a constant, so C_s grows linearly in s for E_H (at θ = ½, for the envelope only; Theorem R's prefix factor 1/(1−A₂) is separate).
- *Consistency check.* §5b's barrier (φ_r → ∞ on (½, 0.50024], PROVED computer-assisted) concerns the −1 ball at finite depth, i.e. s ≥ r. A linear C_s for E_H does not contradict it: the barrier says finite-depth coset certificates cannot close, not that per-shell envelopes are infinite. But **if** Theorem R + CONJ H held with C_s = O(s) uniformly in θ ↓ ½, the Haar average Σ_s 3^{−s}C_s/(1−A₂) would be finite for every θ > ½. That reaches below θ_c = 0.500242, which means global average boundedness below the coset-certificate limit. Not a contradiction with anything PROVED (Theorem A's limit is method-specific), but it is a sharp, checkable consequence. It should be grepped against outline §5b's "average" statements before anything is claimed.
- **Decision.** The cheapest way to make T2′ stronger is to replace its sup-bounded excursion part by the exact near-tie chain of §5b (states (c̃, D, sign)) restricted to shell s. That is I41 v2's design (positive untied certificate ⊕ exact near-tied chain), now with the untied part θ-free < 1.

### 7.13 The shell plateau is a capped pair statistic, critical at θ = ½ (loop it. 25, e418 s = 1..5)
- *Data (MC, the same seeded pairs for every s).* 3^j P(E_H ≥ 3^j) at θ = ½:
  - s = 4: 1.259, 1.202, 1.152, 1.243 (j = 1..4), then 2.30 at j = 5, then 0.036;
  - s = 5: identical for j ≤ 4, then 1.300 (j = 5), 2.52 (j = 6).
  - Means E_s[E_H] = 5.51, 6.98, 8.28, 10.04, 11.89 (s = 1..5): linear, +1.6 per shell.
  - θ = 0.51, s = 3: plateau 1.222, 1.166, 1.098 (ratio ≈ 0.95 per level; A₂ = 0.9735), bump 2.10, then a tail ≈ 0.11.
- *Reading (INFERENCE).* For j ≤ s the event {E_H ≥ 3^j} is the same set of pairs in every shell s ≥ j. So E_H ≈ 3^{min(m, s+1)} × O(1) for a letter-intrinsic statistic m of the pair, with P(m ≥ j) ≈ 1.2·3^{−j}·ρ_θ^j, where ρ_{½} = 1 and ρ_{0.51} ≈ 0.95 ≈ A₂-like.
  - The plateau is the in-pair face of the A₂ neutrality: shell s caps m at s+1, and g = −1 (s = ∞) removes the cap, so E_H = ∞ there.
  - (Checked: m is *not* v₃ D(−1) = "Z_i even for i < j", whose frequency is (5/9)^j at θ = ½ and would give a (5/3)^j growth, the Q_n(−1) barrier rate. The plateau is flat, not 5/3-growing.)
- **Tension to resolve (it. 26).** If the plateau decays like ρ_θ^j with ρ_θ < 1 for every θ > ½, then sup_s E_s[E_H] ≤ C/(1−ρ_θ). Theorem R + CONJ H would then bound the conditional average of Q on B_r(−1) uniformly in r. But on (½, 0.50024], φ_r → ∞ (PROVED computer-assisted, e393). Possible resolutions:
  - (a) ρ_θ ≥ 1 on (½, θ_c), i.e. the plateau is not A₂-governed but carries the −1 excursion weight (A₂ + G(1) ≥ 1 is exactly §5b's condition);
  - (b) Theorem R's constant depends on s;
  - (c) φ_r → ∞ does not force ball averages of Q to diverge.
  - MC cannot separate these at θ − ½ ~ 10⁻⁴ (plateau steps of 4e−4). So this must be settled on paper: compare Theorem R's pair decomposition with the §5b φ_r chain on B_r(−1).

**Resolution of the §7.13 tension (loop it. 26, paper).** It is resolution (b), and a CORRECTION to §7.12's consistency paragraph.
- Theorem R bounds the *charge*, sup_r E_s f_r ≤ C·E_s[E_H]/(1−A₂), and gives E_s f_r → 0 by dominated convergence. Per-shell Lemma D then follows from closing at the first depth r₀(s) with E_s f_{r₀} < 1 − A₂ (the §5b renewal criterion inside the shell).
- The resulting bound on sup_n E_s Q_n carries the renewal growth up to depth r₀, at most Π_{r < r₀}(A₂ + E_s f_r), and r₀(s) ≥ s + 2, because the plateau and bump of §7.13 sit at depths ≤ s+1 and the cliff comes after.
- So **the per-shell Q constant is exponential in s even though E_s[E_H] is linear in s.** E_H measures charge, not accumulated Q.
- *The §5b barrier is diagonal.* φ_r = f_r(B_r(−1)) looks at shells s ≈ r−1, r−2 at their bump depth j ≈ s+1, a non-vanishing constant per shell (§7.13). That is why φ_r does not decay while every fixed shell has f_r → 0. Fixed-s statements (Theorem R, Lemma D) and diagonal statements (finite-depth coset certificates, θ_c) are compatible. The bump level is what feeds φ_r.
- **CORRECTION (§7.12).** "Theorem R + CONJ H with C_s = O(s) would make Σ_s 3^{−s}C_s/(1−A₂) finite, reaching below θ_c" conflated the charge constant with the Q constant. It is withdrawn. The Haar average is governed by Σ_s 3^{−s}·(per-shell Q constant), which grows like a renewal product over ≈ s depths. Its finiteness near ½ is the global (T_G) question, unchanged by this note.
- *Testable prediction.* The bump height at j = s+1 (2.5, 2.37, 2.16, 2.30, 2.52 for s = 1..5; θ = ½) is the diagonal charge behind φ_r. Its s → ∞ limit times the normalization should match φ_r ≈ 7e−4 (§5b, θ = ½). Not checked: the normalizations differ (E_H's 3^{φ′} weights vs f_r's 3^r survival).

### 7.14 Step back (loop it. 27): the θ-ledger of the E_H route, and a CORRECTION to §7.11's calibration
**Unconditional root part (e429 at η = 1: sup over carries everywhere, ties not sterile; components [1..6], mod 18).** λ = 1.030 (θ = 0.55), 1.0038 (0.56), 0.978 (0.57), 0.952 (0.58), 0.901 (0.6). At 0.6 the other component sets give [1,2,3]: 0.999, [1..4]: 0.952.
- So the root part of CONJ H closes **with no conjecture at all** for θ ≳ 0.561 in this model, given T2′'s bookkeeping (folds via the O(√j) band, low-component digits as a constant).
- Wrong variant (separate sups) at θ = 0.6, [1..6]: 1.018 > 1, so it fails there too.

**CORRECTION (§7.11 calibration "θ > 0.524").** That figure used the entry-letter atom 1 − θ² as a *per-digit* sterility. But the same entry letter a feeds every digit of the excursion, so an adversarial past aligned with its atom passes *all* tie digits at once. The correct pointwise statement is a one-time factor (1 − θ²) per excursion, with the per-digit stay weight A₂ unchanged.
- Recomputed: λ = 0.987 (0.55), 0.959 (0.56), 0.932 (0.57), 0.905 (0.58), so the pointwise-sterility route closes for θ ≳ 0.545, not 0.524.
- The conclusion of §7.11 stands and is stronger: fresh-letter arguments stop well above the known bounds 0.51365 (elementary mean bound) and 0.503973 (Theorem A).

**Ledger (per-shell Lemma D, s = 1).**

| route | closes for | status |
|---|---|---|
| Theorem A (global average) | θ > 0.503973 | LEAN |
| elementary mean bound | θ > 0.51365 | PROVED (paper) |
| E_H route, sup carries, no sterility | θ ≳ 0.561 | DRAFT (root part only; deep part by union bound not yet costed) |
| E_H route + pointwise excursion sterility | θ ≳ 0.545 | DRAFT, same caveats |
| E_H route + E′_unif (η < 0.68) | θ > ½ (root part) | conditional (CONJ) |

- **Abstract lesson.** The E_H route is a θ-free machine whose only θ-sensitive input is how laminar (tied/folded) phases end. Any input that treats the frozen past adversarially lands at θ ≈ 0.55. Everything below that is carried by equidistribution of frozen carries. This is the same lesson as I41 (positive truncation impossible, e368) and §5d (W_D), now with the exact ledger.
- **Decision.** Two honest options:
  - (A) Make the θ ≳ 0.56 end-to-end certificate rigorous, including the deep part and the constants. That would be an independent proof route in a range where Lemma D is already known: a validation, not progress on the frontier.
  - (B) Attack E′_unif itself, i.e. why frozen carries at ties look random.
  - Pick (B) for the next unit, with one concrete question: is the frozen carry digit vector at a tie close to uniform *given* the low-resolution letter residues? That would be a measurable "mixing of carries" statement, and a decay rate in K would be the target lemma.

### 7.15 Mixing of frozen carries at ties (loop it. 28, e431; exact, θ = ½, s = 1, letters truncated)
**What is measured.** For pairs tied at K and flat to K at a root-ball centre c, the frozen next-digit carry vector is w = (digit K − 2m of d′_m(c))_m over all components needed at K+1. Excess ≥ 1 iff w = 0. Its law is given per visible class S_K mod 18. Pairs flat at both centres are split between them.
- **Control:** P(w = 0 at some flat centre) = 0.4740 / 0.0255 / 0.0102 (K = 3/4/5), against e428's 0.474 / 0.025–0.026 / 0.0095. This agrees (AMAX differs at K = 5).

| K (n comps; uniform 3^{−n}) | heavy classes: P(w = 0 \| class) | other classes | H(w) / uniform (bits) | I(w; class) |
|---|---|---|---|---|
| 3 (2; 0.111) | S = 9: **0.333** (mass 0.51), S = 10: 0.167, 11: 0.115 | 0.03–0.10 | 2.95 / 3.17 | 0.30 |
| 4 (3; 0.037) | S = 10: **0** (0.36), S = 11: **0** (0.30), 12: 0.023 | 0.07–0.12 | 2.70 / 4.75 | 0.24 |
| 5 (3; 0.037) | S = 11, 12, 13: **0** (mass 0.74 together) | 0.026–0.12 | 4.00 / 4.75 | 0.85 |

**Reading (VERIFIED numbers; INFERENCE reading).**
- Carries at ties are *not* uniform and *not* independent of the visible class (I = 0.2–0.85 bits). But the dependence runs **toward sterility**:
  - From K = 4 on, the heaviest tie classes (the smallest letter sums, i.e. the most likely ties) have P(w = 0) = 0 *exactly*: structural sterility.
  - Elsewhere P(w = 0) ≤ 0.12, i.e. ≤ 3.3× uniform.
  - The only class above η*-relevant size is K = 3, S = 9 (1/3: the mod-6 fold band).
- So E′_unif could be proved in two parts:
  - (i) a *structural-zero lemma* for low-sum ties, which is exact arithmetic (mechanism unknown);
  - (ii) a crude ≤ C·3^{−n} bound with C ≈ 3 on the rest, enough because η* ≈ 0.68 ≫ 3^{1−n}.
- **Next (it. 29):** find the mechanism of the structural zeros. Take S_K = 10, K = 4: list the tied flat pairs and the forced nonzero component of w. Then try to prove it.
- *Structural zeros dissected (loop it. 29, e431b).* At K = 4 the class S_K = 10 contains only 4 distinct tied flat pairs (8 pair-centre entries), e.g. (1,2,6,1)/(7,1,1,1) with Z = (−6, −5, 0) and (3,4,2,1)/(6,1,1,2) with Z = (−3, 0, 1). In every one w₀ ≠ 0.
  - S_K = 11: 24 entries, all with w ≠ 0. S_K = 12: 54 entries, 2 with w = 0.
  - Nearly all heavy configurations start with a first-letter difference of ±6 or ±3 (the mod-6/mod-3 resonance needed to be flat at all with small letters).
  - **So the zeros are a small-numbers fact, not a mechanism.** The heaviest classes are heavy because they contain the few most likely letter configurations, and each of those has a deterministic, nonzero carry.
  - Consequence for E′_unif: low K is a finite exact enumeration (done to K = 5). The real content is the large-K regime, where mass spreads over many configurations and the crude ≤ C·3^{−n} bound is the pure mixing question. No structural lemma is available from this data. (INFERENCE.)

### 7.16 Step back (loop it. 30): where the E_H route can and cannot be new
- **What is already known per shell.** Theorem A (LEAN, θ > 0.503973) bounds the Haar average, hence every shell. So per-shell Lemma D is known for θ > 0.504, and only (½, 0.504] is open. The E_H route is new only if it reaches below 0.504.
- **Unconditional floor.** Any bound that treats frozen carries adversarially keeps the tie loop at weight A₂ (no sterility), so λ ≥ A₂ → 1 as θ ↓ ½. Its threshold is where the tie–untied coupling stops pushing λ over 1.
  - e429/e430 (sup over states *and* targets per digit): 0.561.
  - A state-aware Bellman (max over targets only, real (u, u′) transitions: caveat (3), never computed) would lower it, but it is unlikely to beat 0.504. Theorem A is itself an exact spectral computation of the same flavour, and it stops at 0.504.
  - So **no adversarial-carry version of the E_H route can be new.** (INFERENCE, structural.)
- **The one concrete averaging mechanism.**
  - The components m ≥ 3^e of w read Lucas digits of the partial sums S_i at 3-adic positions ≥ e. Partial sums of i.i.d. aperiodic letters equidistribute mod 3^{e+1} at an exponential rate (Fourier: |φ(ξ)| < 1 for ξ ≢ 0).
  - So *if* flatness did not bias the high digits, the high components of w would be nearly uniform, and P(w = 0) ≲ C·3^{−(#high components)} would give E′_unif at large K.
  - The open point is exactly whether conditioning on flat_K biases the high digits of S_i: a "conditioned local limit theorem" for partial sums mod 3^e under a nested family of digit constraints.
  - Is this a restatement? It is the letter-side form of W_D, in the language of e256 (the tied-vs-untied split) and §5d's "transversality of excursion sums". What is new is the identification of *which* digits must equidistribute: the Lucas digits of S_i above the low-resolution band.
- **Next (it. 31): test the mechanism.** Among flat-and-tied survivors at K = 4..7 (splitting populations), measure the distribution of S_K mod 162 split by its low part (mod 18), and the dependence of P(w = 0) on the high digit. The mechanism predicts: high digits ≈ uniform given the low part, and P(w = 0) ≈ independent of them.
- **REFUTED (loop it. 31, e432): the §7.16 Lucas-digit mechanism.** At depth K the needed Lucas positions satisfy 3^{e+1} ≈ 1.5K–4.5K. But S_K has mean 2K and spread 2√K (θ = ½), so S_K mod 3^{e+1} sits in a window of width O(√K) in a modulus of order K.
  - Measured TV distance to uniform: 0.44, 0.35, 0.65, 0.54, 0.75 (K = 8, 12, 20, 40, 80). It does not decrease. The high digits of the partial sums are fixed by their size, not mixed.
  - *What is left as a source of carry randomness* is the 3-adic arithmetic of the exponential polynomial Σ 3^i(h^{S_i} − h^{S′_i}) itself on the shell ball, i.e. the digit structure of powers h^S (the ×2/×3 flavour of "ternary digits of 2^n").
  - Read this way, E′_unif says that the law of the pair difference, as a random function on the ball, has no excess concentration beyond the forced digits, *in the resonant (tied) state*. That is an L²-smoothness statement about the same self-similar pair structure that Lemma D is about. **So E′_unif is a reformulation of W_D, not a reduction of it** (INFERENCE). The E_H route has localized the difficulty (a tie state, a single next-digit vector, θ-free elsewhere) but not lowered it.

### 7.17 State-aware Bellman (loop it. 32, e433): the root part closes for every θ > ½, and the obstacle is the deep part
**Computation.** Residue model as in e429, but the adversary picks only the carry target t at each digit; states (u, u′ mod L) follow their true transitions. Tied residue states are *not* sterile (fully adversarial). Wrong variant (sum over targets): λ = 3.000 exactly, as it must be.

| component set (mod L) | θ = 0.5 | 0.504 | 0.51 | 0.53 | 0.56 |
|---|---|---|---|---|---|
| [1..6] (18) | 1.00001 | 0.98937 | 0.97352 | 0.92159 | 0.84621 |
| A₂ | 1 | 0.98937 | 0.97352 | 0.92159 | 0.84621 |
| [1..3], [1..4] (18) | 1.0035 | | 0.9773 | | |
| [1,2] (6) | 1.058 | | 1.036 | | |
| [1] (6) | 1.384 | | 1.366 | | |

- **λ([1..6]) = A₂ to five digits at every θ.** The tied loop is the Perron mode: V_tied = 1, V_untied = θ, so untied rows feed the tie and contract on their own. With fewer components (non-injective Lucas map), λ is slightly above A₂.
- **CORRECTION (§7.14 ledger, §7.16 "unconditional floor").** "Sup carries, no sterility: closes for θ ≳ 0.561" and "no adversarial-carry version of the E_H route can be new" both came from e429/e430's per-digit sup over states, whose sups are not simultaneously attainable. State-aware, the **root part closes for every θ > ½ with no conjecture**:
  - 3^K P(φ′_B ≥ K) ≤ C·A₂^{K−11}, where the last ≈ 11 digits carry fewer than 6 active components and add a constant ≤ 1.83^{11}.
  - This is the D′ analogue of Lemma S (the sup-norm energy is finite iff θ > ½). DRAFT: the residue model is a relaxation whose digit conditions must be checked to be necessary (they are, by Lucas, with the v₃(j) shifts handled by dropping conditions), and λ is a float power iteration, not certified.
- **CORRECTION (scope of T2/T2′/E′).** Tie sterility is needed only for θ-uniformity through ½ (CONJ HU). At a *fixed* θ > ½ the laminar loop has weight A₂ < 1 and needs no sterility. §7.9–§7.15 answer the uniformity question, not per-shell Lemma D at fixed θ.
- **The deep part is the obstacle.** A node of degree ≥ 2 at depth σ needs v(d′₀(c)) ≥ 2l and v(d′₁(c)) ≥ l at one of 3^σ centres. Only components [1,2] and then [1] are active, at mod-6 resolution. State-aware cost per level λ([1,2])·λ([1]):

| θ | 0.5 | 0.51 | 0.55 | 0.6 | 0.65 | 0.7 | 0.8 |
|---|---|---|---|---|---|---|---|
| λ[1]·λ[1,2] | 1.46 | 1.415 | 1.244 | 1.069 | 0.937 | 0.841 | 0.724 |

  - So the fully adversarial chain closes only for θ ≳ 0.62.
  - The averaged truth (e427 repulsion: 0.15–0.17 per level at θ = ½, i.e. 0.45–0.5 in these units; 0.13 at 0.6) has a margin of about 2–3.
- **Localization, now sharp.** Per-shell Lemma D at fixed θ ∈ (½, 0.504] ⟸ Lemma H + Theorem R + Lemma L (paper) + root part (e433, all θ > ½) + **CONJ Rep: averaged near-double-root repulsion for D′**, i.e. E Σ_{deep nodes} 3^{σ} < ∞, with the per-level ratio < 1/3 on average.
  - CONJ Rep is the only θ-sensitive input, and it is where the mod-6 resolution wall (§5.2) lives: single-component digit conditions read letters mod 6 only.

### 7.18 Step back (loop it. 33): CONJ Rep is §5d's transversality lemma; what the E_H route has bought
- **Is CONJ Rep a restatement?** Yes.
  - A near-double root of D′ in a shell ball is a pair whose difference is tangent to zero to second order *as a function of g*. That is exactly §5d's "excursion sums vanishing to high order", whose control is "a transversality statement about excursion sums as functions of g" (outline l.760).
  - The g-average is what the union over 3^σ centres throws away. Putting it back turns the deep part into an a.e.-g statement on 2-jet collisions, the derivative-lifted Q_n (I63), which is the same species as Lemma D.
- **Why no adversarial argument can do the deep part.** The deep event reads one component (d′₀) at most digits, and the fresh digit of each term of d′₀ is S_i·(−1)^{S_i−1} mod 3: it sees S_i mod 6 only, at any resolution. So the per-digit adversarial cost has a hard floor λ[1] ≥ 1.04–1.38 for θ ≤ 0.8. The deep chain then closes only for θ ≳ 0.62, and averaging over carries (or over g) is the only way down.
- **What the E_H route has bought (net, all unreviewed).**
  - Lemma H, Theorem R, Lemma L: PROVED (paper).
  - D′ root part for every θ > ½: DRAFT, computer-assisted in a residue model.
  - The localization: per-shell Lemma D at fixed θ ⟸ CONJ Rep alone, with a θ-free numeric margin of about 2–3 at θ = ½ (e427), where the adversarial value is 1.46.
  - Before this, W_D was a statement about pair sums at fixed g. Now it is "the expected number of near-double D′-roots of a random untied pair in a shell ball, weighted 3^σ, is finite". That is a single-pair, g-free, testable statement with a measured margin.
- **Should be reviewed before any upgrade.** Theorem R + e433 together claim more than Theorem A's method for the root part. A fresh-agent review is overdue under CLAUDE.md, but the user has suspended reviews; labels stay DRAFT/CONJ.
- **Next (it. 34): s- and θ-dependence of Rep.** e427 at s = 2 (θ = ½) and θ = 0.504 (s = 1), running. Rep must hold in every shell with the per-level ratio < 1/3.

### 7.19 Exact certificate for the D′ root part (loop it. 34, e434; DRAFT, computer-assisted)
**Lemma RootCert (DRAFT).** Take D′-jet components [1..6] (Lucas period 18), residue masses q(r) = (1−θ)θ^{r−1}/(1−θ^{18}), and the max-linear operator (M V)(u,u′) = max_t Σ_{F(u+a)−F(u′+b)=t} 3q(a)q(b)V(u+a, u′+b) of e433. The Collatz–Wielandt bound λ(M) ≤ max_s (MV)_s/V_s, checked in exact rationals with V the numerical eigenvector rounded to 10⁻¹²:

| θ | certified λ ≤ | A₂ | min V |
|---|---|---|---|
| 51/100 | 0.97352290 | 0.97350993 | 0.0047 |
| 501/1000 | 0.99734475 | 0.99733511 | 0.0040 |
| 3/5 | 0.75018621 | 0.75000000 | 0.0202 |

- *Proof of the consequence (paper).*
  - For monotone, positively homogeneous M, MV ≤ ρV with V > 0 gives M^k 𝟙 ≤ ρ^k V/min V.
  - The digit conditions of φ′_B ≥ K are necessary conditions of this model on the digits i < K − 11 (Lucas: C(S, j) mod 3 depends on S mod 3^e, 3^e > j, and is 0 when S < j; c^{S−j} ≡ (−1)^{S−j} mod 3; the carry into digit i is a function of letters ≤ i).
  - The last 11 digits cost at most Π (operator norms) ≤ 1.83^{11}.
  - Hence 3^K P(φ′_B ≥ K) ≤ 2·1.83^{11}·ρ^{K−11}/min V, which is summable.
- *Wrong variants (e434a).* The guessed vector V = (1 tied, θ untied) FAILS at the tied state (8,8) (excess 1.7e−3 at θ = 0.51, from non-injectivity of the Lucas map). V ≡ 1 fails. Replacing A₂ by 0.99A₂ fails. So the certificate is not vacuous and the margin is real but thin (ρ − A₂ ≈ 1e−5).
- **Status.** The root part of CONJ H at θ = 0.501 (below Theorem A's 0.503973) is certified in the residue model. It is not LEAN, not reviewed, float-free only in the final check. The deep part (CONJ Rep) is still open, so **per-shell Lemma D at θ = 0.501 is NOT claimed.** Note that θ = 0.501 itself is already done by e348/e384 (coset certificates, given Theorem A_r); the point here is the method, which has no θ-floor in the root part.
- *e427 at s = 2 (θ = ½, 400k pairs):* no node of degree ≥ 2 at all (D′ and D). s = 1 had 8.1e−5. Near-double roots are much rarer in deeper shells, which fits a deep part that does not grow with s, unlike the root plateau of §7.13.

### 7.20 Carry-window certificate for the deep part, W = 1 (loop it. 35, e435)
**Model (exact relaxation).** For d_j(c) = Σ_k 3^k T_k, flatness to digit i gives an integer carry R_i = (Σ_{k<i}3^k T_k)/3^i. Digit i vanishes iff R_i + T_i ≡ 0 (3), and R_{i+1} = (R_i + T_i)/3.
- The next digit of R_i, δ = ⌊R_i/3⌋ mod 3, depends only on letters ≤ i. So the adversary must choose it *before* a_{i+1}, b_{i+1} are drawn.
- Then R_{i+1} mod 3 = δ + (T_i div 3) + [R_i + T_i = 3], so the letter's second digit enters the next condition for real.
- State: (S mod 18, S′ mod 18, R mod 3 per component), with T mod 9 depending on S mod 18 and the centre c mod 9 (2 or 5 in shell 1).
- *Control:* letting the adversary pick R_{i+1} mod 3 after seeing the new state reproduces e433 exactly (1.38443 for [1], 1.05786 for [1,2]). A first control that let it pick *before* the letters gave 1.25: that is not a valid bound, and it was discarded.

| θ | λ[1] (c = 2 / 5) | λ[1,2] | deep product λ[1]·λ[1,2] (W = 1) | W = 0 (e433) |
|---|---|---|---|---|
| 0.5 | 1.2226 / 1.2192 | 1.0071 | 1.231 | 1.46 |
| 0.504 | 1.2160 / 1.2126 | 0.9968 | 1.212 | |
| 0.55 | 1.1492 / 1.1473 | 0.8828 | 1.015 | 1.244 |
| 0.6 | 1.0956 / 1.0943 | 0.7695 | 0.843 | 1.069 |

- One window digit moves the adversarial deep threshold from θ ≈ 0.62 to θ ≈ 0.555 (product 1.015 at 0.55).
- With the root certificate (e434: every θ > ½), the whole E_H chain is then *adversarially* closed for θ ≳ 0.555 (DRAFT; float λ for the deep part; constants not assembled). That is still above the known 0.504 / 0.51365.
- Reading: each window digit lets one more digit of fresh letter information through (T mod 9 instead of mod 3). If the gain per window digit stayed around ×0.84 at θ = ½ (1.46 → 1.23), W ≈ 2–3 would bring the product below 1 at ½. That is INFERENCE from one step and must be measured (W = 2 needs S mod 54, R mod 9: about 2.6e4 states for [1], 2.4e5 for [1,2]).

### 7.21 Window W = 2 for the single component [1] (loop it. 36, e436)
e436 generalizes e435 to any W: R mod 3^W is tracked exactly, the adversary commits digit W of R before the next letters, T mod 3^{W+1}, S mod 2·3^{W+1}. *Check:* W = 1 reproduces e435 exactly (1.22264, 1.00708).

λ[1] at θ = ½, over the six shell-1 centres mod 27:

| c mod 27 | 2 | 11 | 20 | 5 | 14 | 23 |
|---|---|---|---|---|---|---|
| λ[1], W = 2 | 1.13558 | 1.13576 | 1.13741 | 1.13347 | 1.13299 | 1.13434 |

- The sequence in W is 1.384 (W = 0), 1.223 (W = 1), 1.137 (W = 2, max over centres). Differences 0.161 and 0.086, ratio 0.53.
- **A floor to remember.** For a single component the true averaged rate cannot go below 1: if d₁(c) has a bounded positive density at 0, then 3^K P(d₁ ≡ 0 mod 3^K) tends to that density. So λ[1] can only tend to some value ≥ 1, and the closing has to come from λ[1,2] < 1.
  - A geometric extrapolation of the λ[1] sequence gives a limit ≈ 1.04 (INFERENCE, three points).
  - λ[1,2] went 1.058 → 1.007 from W = 0 to 1. If it keeps the same ratio its limit is about 0.95, and the product limit is ≈ 0.99 at θ = ½. That is a borderline guess, not a bound.
- **Compute wall here.** [1,2] at W = 2 needs 54²·81 ≈ 2.4e5 states × 9 commitments × 2916 letter pairs ≈ 6e9 operations per iteration. That is out of reach in this 4-core container with numpy. It is the natural job for the compute box (or a C/CuPy rewrite).
- **Honest reading.** The window method converges toward the averaged answer, but slowly (each digit about halves the excess over the limit). At θ = ½ it is borderline even in the limit. Below θ ≈ 0.53 the window certificate probably needs W ≥ 3–4, and in the limit its closing threshold is unknown. The window method does not, by itself, get past CONJ Rep near ½.

### 7.22 Step back (loop it. 37): carry relaxations versus the true jet rates (e437)
**The true rates, measured.** e437 gives R_A(K) = 3^K P(d_j ≡ 0 mod 3^K, j ∈ A) for two independent walks at centre c = 2, θ = ½, N = 3e7, K ≤ 7.

| A | adversarial λ (W = 0 / 1 / 2) | true per-digit ratio, untied first letter | R_A(7), untied |
|---|---|---|---|
| [1] | 1.384 / 1.223 / 1.137 | 1.0 ± 0.1 (R plateaus at 1.5–1.6) | 1.64 |
| [1,2] | 1.058 / 1.007 / – | 0.22–0.49, mean ≈ 0.33 | 1.1e−4 |
| [0] | (root analogue) | ≈ 0.9–1.0 | 0.61 |

With ties included ("all"), every set has ratio ≈ 1.0–1.1: the diagonal carries weight (Σ P(a)²)^K·3^K = 1 at ½, the A₂ = 1 channel.

**Principle 1: why the carry relaxation fails on the deep part.** An event with |A| components has codimension |A| per digit. The adversary chooses |A| carry trits per digit (one per component). For [1,2] the two free trits cancel the two conditions, so λ_adv ≈ 1 at every window size tried, while the truth is ≈ 1/3. For [1] the truth is 1 and the adversary only adds a fixed excess that the window shrinks.
- *Root part, for contrast.* There the six-component target is a single joint choice t, but the Lucas digit vectors of the letters spread the mass over many targets. That is why λ = A₂ could still come out.
- *Lesson.* Relaxing carries to adversarial ones is only useful when the event is effectively one-dimensional. The deep part ([1,2]) needs the average.

**Principle 2: what the average is.** S and S′ are independent, so by Parseval
  3^K P(d_j ≡ 0 mod 3^K) = Σ_{ξ mod 3^K} |φ_ξ|², with φ_ξ = E e(ξ X_j / 3^K) and X_j = Σ_k 3^k C(S_k, j) c^{S_k − j}.
- X₀ is the Syracuse-type sum at g = 1/c. So R_{[0]} is the normalized L² mass Q_K at that g, and its growth with ties is the familiar Q → ∞ at g = 2 (EHead).
- X₁ = ∂_c X₀ and (X₁, X₂) is the jet. So the deep part of E_H is exactly the L² mass of the 1- and 2-jet law of Y at the centre, with the tie channel removed. This is I63's "derivative-lifted Q_n", now with numbers: untied [1] is bounded (≈ 1.6), and untied [1,2] decays like 3^{−K}, so it is very far from critical.
- φ_ξ is a product along a Markov chain on S mod (Lucas period), the same structure as κ̂ in the Poisson identity. So **CONJ Rep is a jet-version of the l2_geometry layer problem (Poisson identity / layer product law / LE)**. By the restatement rule it is not a new wall, but it is a *much easier instance*: the true rate is 1/3, not borderline.
- **Decision.** Drop the carry-window line (e435/e436) for the deep part: it cannot see the 1/3. Next, write the deep part as Σ_ξ |φ_ξ^{jet}|² and bound it by a transfer-operator norm on the jet characteristic function. That is a pair-free, adversary-free route whose true rate has a factor-3 margin. Ties must be removed first: the diagonal is the A₂ channel, already closed in the root part.

### 7.23 Exact jet L² masses (loop it. 38, e438)
A backward DP on the tail law g_m(s), s mod 2·3^m, gives R_A(K) = 3^K Σ_x p(x)² exactly (letters cut at 50, mass 1e−15). "Untied" means the first letters differ; later re-ties are allowed. *Control:* it matches the e437 Monte Carlo to 3 digits.

θ = ½, centre c = 2:

| K | [0] all / untied | [1] all / untied | [1,2] untied (ratio) | [0,1] all / untied (ratio) |
|---|---|---|---|---|
| 1 | 1.667 / 1.000 | 1.830 / 1.245 | 0.0658 | 1.0318 / 0.0476 |
| 2 | 2.143 / 0.714 | 2.262 / 1.512 | 0.0319 (0.485) | 1.0418 / 0.0151 (0.318) |
| 3 | 2.664 / 0.782 | 2.756 / 1.551 | 0.00962 (0.301) | 1.0456 / 0.00561 (0.371) |
| 4 | 3.094 / 0.645 | 3.322 / 1.696 | 0.00223 (0.231) | 1.0463 / 0.00109 (0.195) |
| 5 | 3.493 / 0.599 | 3.608 / 1.543 | 0.000761 (0.342) | 1.0465 / 0.000310 (0.284) |
| 6 | 3.893 / 0.600 | 4.126 / 1.582 | 0.000277 (0.364) | 1.04656 / 9.1e−5 (0.295) |
| 7 | 4.296 / 0.604 | 4.600 / 1.621 | | |
| 8 | 4.703 / 0.610 | 5.014 / 1.612 | | |

- **Single components.** The "all" mass grows linearly (≈ +0.4 per digit): codimension-1 events collect one unit from every "re-tie at depth k" configuration, which is the Q_n → ∞ mechanism at ½ (EHead). With the first tie removed, [1] plateaus at ≈ 1.61, while [0] sits at 0.60 and creeps up (+0.006 per digit at K = 8). That creep is probably the re-tie channel; it is not settled.
- **Two components.** [0,1] "all" *converges* (1.04656): the joint law of (Y, ∂Y) has bounded L² mass at ½ even with ties, because every tie channel is codimension 2. Untied [1,2] and [0,1] decay at ratio ≈ 0.3–0.36, though the last two [1,2] ratios rise (0.342, 0.364). Whether the limit is 1/3 or higher is open. K = 7 for two components needs 3^14 values, beyond this box.
- **For E_H.** The deep part's true per-level cost (≈ [1]-rate 1 × [1,2]-rate ≈ 0.35) is near 0.35, where the adversarial bound is 1.23–1.46. The deep part is a codimension-2 L² mass, structurally far from critical at ½. Turning this into a bound for all K needs an operator inequality, not more finite K.
- **Next (it. 39).** c = 5 and θ = 0.504 (do the centres differ?). Then an operator inequality for the untied two-component mass: split by the first re-tie time, so that a never-re-tied pair contributes a codimension-2 renewal with a computable per-step factor.

### 7.24 Centres, θ, re-ties; the real reason the adversary wins on [1,2] (loop it. 39, e437/e438)
**Data (exact, e438).**

| setting | untied [1,2] at K = 4, 5, 6 | ratios | untied [1] |
|---|---|---|---|
| θ = ½, c = 5 | 2.48e−3, 9.18e−4, 3.11e−4 | 0.370, 0.339 | 0.81 (flat, K = 5..7) |
| θ = 0.504, c = 2 | 2.34e−3, 7.99e−4, 2.90e−4 | 0.342, 0.363 | 1.52, 1.56, 1.60 |
| θ = 0.6, c = 2 | 6.19e−3, 2.06e−3, 7.03e−4 | 0.333, 0.340 | |

- The two-component ratio is 0.33–0.37 at both centres and all three θ: nearly θ-free, as the margin of a codimension-2 event should be.
- *Never re-tied pairs* (e437, NORETIE = 1, θ = ½, 3e7 pairs): [0] still creeps (0.73 → 0.75, ratio 1.026 at K = 7). So the creep of [0] is not from exact re-ties; near-ties (folds) feed it. This is the root part, already closed in the g-average, and it is not pursued here. [1] ≈ 1.5–1.6, [1,2] ratios 0.30–0.53 (noisy).

**CORRECTION to §7.22 Principle 1 / I71 (mechanism).** "One free carry trit per component cancels one condition each" is the wrong picture. In R units the adversarial λ[1,2] ≈ 1 means P decays like 1/3 per digit, so only *one* of the two conditions is cancelled; the truth (ratio 1/3 in R) is P ≈ 1/9 per digit. The actual mechanism:
- The fresh digit of each component reads only S mod 6. Using c ≡ −1 and Lucas, T₁ = S(−1)^{S−1} and T₂ = C(S,2)(−1)^S mod 3 give the map
  S mod 6 ↦ (T₁, T₂): 0 ↦ (0,0), 1 ↦ (1,0), 2 ↦ (1,1), 3 ↦ (0,0), 4 ↦ (2,0), 5 ↦ (2,2).
- So the per-digit fresh vector lives on 5 points of (ℤ/3)², nearly a line. Against a chosen target it is hit with probability ≈ 1/3, not 1/9.
- The second dimension of real randomness is the carry R_i mod 3. It is built from the *higher* 3-adic digits of earlier T(S_k), which depend on high digits of S_k. The truth gets 1/9 because R_i is roughly equidistributed given the state; the adversary picks the worst R_i.
- Windows help little because the state already holds S_i mod 2·3^{W+1}, so the digit of T(S_i) that enters next is *known*. The genuinely random part sits W + 1 digits up.

**What a certificate for the deep part needs, therefore.** A *carry equidistribution* lemma: given survival and the residue state, the law of the next carry trit pair is close to uniform on (ℤ/3)², averaged over the past. That is weaker than e432's Lucas-digit equidistribution, which was refuted in total variation (0.35–0.75), because only one trit pair is needed, conditionally, and on average. Next: measure that conditional carry law exactly (K ≤ 6, pair DP or MC) and see how far from uniform it is.

### 7.25 Step back (loop it. 40): the E_H line has walked into §5d; what is genuinely different
**Grep result (outline §5d, updates 3–5, Lemma R/T, Lemma C and the 2026-12-21 hostile review).** Nearly every structural finding of it. 32–39 has a §5d ancestor:

| E_H finding (wall §7.17–7.24) | §5d ancestor |
|---|---|
| untied states contract; ties carry the excess (e433) | 5d update 3/5: N₂-avoiding windows ≤ 0.902–0.94 per level at ½ (float + proved tail); unrestricted 1.029–1.042, the excess being tied/near-tied |
| deep part = near-double roots, needs CONJ Rep | Lemma C / delay classes j = v(Δ″) − 1; FATAL in review: the class cost and the window bound are not independent, because z ≈ z*(L) is pinned by the letters (W_D) |
| the adversary's max over carries kills [1,2] (codimension) | "crude bounds do not close W_D′: max-target probability ≈ Σp², per-level factor A₂" |
| carry equidistribution needed (I72) | "averaging over g should charge each cancellation"; Lemma G_j: the coset digit gives the free ⅓ only after a delay |

So **CONJ Rep / I72 is W_D**, in the same form the review called FATAL for Lemma C. It is not a new gap.

**Self-check that matters: e437/e438 measure the wrong thing for the deep part.** They compute, at a *fixed* centre c, the letter probability of a jet collision. The deep event of E_H is a degree-≥ 2 node *somewhere* in the ball, i.e. at the letter-dependent point z*(L). That is exactly the "pinned" sum Σ_L w·1{E(L, z*(L))} that the review says per-z bounds cannot control.
- *Control confirming it:* at c = 3⁹ − 1 ≡ −1 (mod 3⁹), e438 gives untied [1,2] = 1.16e−2, 3.52e−3, 1.18e−3, 3.37e−4 (K = 3..6; ratios 0.30, 0.34, 0.285). So it still decays at the −1 centre, where the barrier lemma says the honest quantity blows up for θ ≤ 0.50024. Only [1] grows there (1.19 → 1.26 → 1.32).
- So the fixed-centre rate 1/3 says nothing about the barrier. It is not evidence for CONJ Rep. The honest deep-part data remain e427's (pinned, deepest node over the ball): per-level ratio 0.15–0.17 at ½ against a needed < 1/3.
- **CORRECTION to §7.22–7.24.** The phrases "the deep part is the L² mass of the jet law at the centre" and "true deep cost ≈ 0.35" are withdrawn. That is the *unpinned* (per-z) quantity. The deep part is its pinned sup over the ball.

**What the E_H line genuinely adds over §5d (unreviewed).**
1. The root part *with ties included* closes at every fixed θ > ½ (e433/e434: rate A₂ exactly). §5d had only N₂-avoiding windows plus the failed Lemma R → T renewal. The A₂ loop handles ties without any renewal argument, and Theorem R needs no h_m. This is the piece most worth a hostile review.
2. A clean localization: per-shell Lemma D at fixed θ ⟸ one pinned statement (deepest D′-node of degree ≥ 2 over a shell ball decays faster than 3^{−level}), with data margin ≈ 2.
3. The intermittency / laminar-band reading of s (§7.11–7.13).

**Decision.** Stop the fixed-centre jet computations. The next units, in order:
- (a) Re-derive why the root part does not suffer the Lemma R → T fatality (the A₂ loop does contain re-entries, so check that e433's sup over states really covers re-entry from untied states with the pinned centre fixed);
- (b) an *exact* small-depth enumeration of the pinned deep event (e427 in Fractions), to look for a Lemma-G-type exact constant in its per-level ratio.

### 7.26 Root part vs the R → T fatality; the deep event as a critical-value law; who the deep pairs are (loop it. 41, e427b)
**(a) The root part does not inherit the Lemma R → T fatality (DRAFT argument).**
- Lemma R failed because it *reduced* to h_m, the weight of entries into N₂, and h_m is a fixed fraction of E f_m.
- e433/e434 reduce nothing. They bound the whole chain, tied and residue-tied states included, by one finite max-linear operator with a certified sub-eigenvector. Re-entries from untied to tied states are ordinary transitions of that operator, so the sup over states covers them.
- The root part is legitimately a fixed-centre quantity: the root balls are fixed (centres 2, 5), and only the deep part involves pinned points.
- *Consequence to keep in mind.* The residue model uses c only mod 3, so the root bound is uniform in the centre, including centres ≡ −1 to high order. The barrier blow-up (θ ≤ 0.50024, near −1) must therefore live entirely in the deep part (and in s → ∞). That is a consistency requirement, not a contradiction.

**(b) Pinned deep event = critical-value law.** A ball of radius 3^{−l} on which D′ has Weierstrass degree 2 contains the Hensel-pinned critical point z* (the root of D″, when D‴ is a unit). It needs v(D′(z*)) ≥ v(d₂) + 2l. Each level shrinks the radius by 3 and costs **two** digits of the critical value CV = D′(z*(L)), against a weight gain of 3. So:
- if CV had a bounded density at 0, the per-level ratio would be 1/9 (e427's "repulsion" value);
- the deep part of CONJ H converges iff P(v(CV) ≥ m) ≤ C·3^{−m(1/2+ε)}, i.e. the law of CV has local dimension > 1/2 at 0.

That is W_D in its cleanest single-variable form (INFERENCE that it is equivalent, not just sufficient; Hensel needs class 0, and higher classes add the 5d delays).

**(c) Who the deep pairs are (e427b, θ = ½, s = 1, 2e6 untied pairs).**
- P(d ≥ 0) = 7.95e−5, P(d ≥ 1) = 9.5e−6, ratio **0.119** (159 and 19 events; the 1e6-pair run gave 0.17, so this is 0.12–0.17, consistent with the generic 1/9 within noise).
- The deep pairs are **mod-6 near-tied but not tied**:
  - The number of i < 12 with Z_i ≡ 0 (mod 6) has mean ≈ 3.6 on deep pairs against ≈ 1.8 on all pairs. Only 0.6% of deep pairs have none, against 21%.
  - Exact re-ties are *rarer* on deep pairs: 78.6% have none, against 54.8% of all pairs.
- This is ideas.md's "sustained mod-6 tie (D_i ≡ 0 mod 6, D_i ≠ 0) keeping jet components small" (I-entry near line 499), and §5d's N₁ \ N₂ layer.
- **Reading.** The deep part is the mod-6 near-tied layer of §5d, which update 5 found to be one real intermediate layer (≈ 12% of weight), with everything beyond mod 18 exactly tied. Exact ties, the A₂ channel, are not deep: the root part already absorbs them.
- **Next.** A pinned-CV computation restricted to the mod-6 near-tied layer: on that layer D′'s low jets are degenerate mod 3, so the CV's first digits are forced. Measure the digit law of CV beyond the forced ones (exact on short prefixes). If the unforced digits are close to uniform, the excess over 1/9 is a bounded number of forced digits, which a finite computation could certify.

### 7.27 The pinned deep event, importance-sampled (loop it. 42, e427c)
- **Fact used.** At θ = ½, s = 1, *all* deep pairs (d ≥ 0) have first letters a ≡ b (mod 6): 23 of 23 in a plain run of 3e5 pairs. This is the digit-0 condition of §5d. So we importance-sample b | a on {b ≡ a mod 6, b ≠ a}, with weight P(b ≡ a mod 6, b ≠ a) ≈ 0.0106 on average.
- *Control:* the IS estimate P(d ≥ 0 | untied) = 7.92e−5 (2e4 samples) and 7.53e−5 (2e6) agree with the plain runs (7.95e−5, 7.67e−5).

**θ = ½, s = 1, 2e6 IS samples (≈ 1.3e8 plain-equivalent):**

| k | P(d ≥ k \| untied) | ≈ events | ratio P(d ≥ k+1)/P(d ≥ k) |
|---|---|---|---|
| 0 | 7.53e−5 | 9500 | 0.150 |
| 1 | 1.13e−5 | 1420 | 0.152 |
| 2 | 1.71e−6 | 215 | **0.028** |
| 3 | 4.8e−8 | 6 | (0.28, 2 events) |
| 4 | 1.3e−8 | 2 | |

- **Reading (VERIFIED for k ≤ 2; INFERENCE beyond).**
  - The per-level ratio is a stable 0.150–0.152 for two levels. That is above the generic 1/9 (forced digits on the mod-6 near-tied layer, as guessed in §7.26) but well below the critical 1/3.
  - Then it drops sharply at depth 2 → 3 (0.028 from 6 events; a 95% range of about 0.01–0.06).
  - This fits "a bounded number of forced levels, then generic or better": the near-tie degeneracy buys two levels, and after that the critical value's digits are no longer forced.
  - Truncation does not explain the drop: depth 3 is l = 5, with precision 42 digits, words of 44 letters and jets to order 10.
- **What it would mean.** If the shape holds in every shell and for θ near ½, the deep part of CONJ H is a finite-depth phenomenon. A certificate would need (i) an exact enumeration of the first ~3 levels (letters ≡ mod 6 classes, so finite) and (ii) a generic tail bound (ratio ≤ 1/3 for levels past the forced ones). (ii) is still the pinned W_D statement, now only for "generic" pairs whose low jets are not degenerate. Whether (ii) is easier is the real question.
- **Next.** Repeat at s = 2 and θ = 0.504 (does the forced depth grow with s? The §7.13 plateau says the root part has s forced levels). Then dump the depth-2 survivors to see which letter pattern lets them through and why depth 3 kills most of them.

### 7.28 Shell 2, importance-sampled (loop it. 43)
- θ = ½, s = 2, 1e6 IS samples: P(d ≥ 0 | untied) = 9.4e−7 (about 59 events), P(d ≥ 1) = 6.0e−8 (about 4), ratio 0.064.
- Deep pairs are about 80× rarer than in shell 1, and the ratio is no larger (noisy). This fits §7.18's s = 2 plain run (0 events in 4e5).
- *Caveat:* the IS restricts to a ≡ b (mod 6). That was verified only at s = 1, so at s = 2 this is a lower bound on P(d ≥ k), not an estimate.
- **Step-back verdict (it. 43).** The deep part shrinks with s and its ratios stay far below 1/3 wherever measured. But every route to a *bound* hits the same pinned/transversality statement (W_D): 5b, 5d Lemma C, the l2_geometry LE, and now the critical-value law. More sampling sharpens the picture but cannot cross it. The productive moves are (i) consolidation: write the conditional theorem "per-shell Lemma D at fixed θ > ½ ⟸ CONJ CV (dimension > 1/2)" with the e434 root certificate, and get it hostile-reviewed; (ii) the cheap decisive test of the survivor mechanism (DUMP of depth-2 pairs: are they near-tied mod 18?).

### 7.29 Who survives to depth 2 (loop it. 44, e427 DUMP; partial run, 37 survivors so far)
- Every survivor has first letters differing by exactly 6 (b = a + 6). None comes back to 0 mod 18 later, so the "near-tie mod 18" guess of §7.27 is **REFUTED**.
- The dominant shape is a *parallel run with constant offset −6*: Z = (−6, −5, −6, −6, −6, …). After the first two letters, w′ repeats w with Z frozen at −6 (13 of 37 survivors start with Z = −6, −5, −6, −6, −6).
- On such a run D = (1 − h^{−6})·(tied-type sum) + short terms, and v(1 − h^{−6}) ≥ 2 because h² ≡ 1 (mod 3). So each parallel level costs only A₂ in letters, like a tie, while staying off the exact diagonal.
- This is the mod-6 analogue of §5b's −1 locks ("k = 0 fixed by equal pairs"). The deep part's persistent mass is an *offset-tie lock*. INFERENCE from 37 cases. Its loop weight is presumably A₂ times a fixed factor, which would make it close at fixed θ > ½ like the root part. Not checked.
- Raw dump: experiments/e427d_survivors_theta05_s1.txt.

### 7.30 CORRECTION: the root certificate has a floor (2026-12-29, e434 at θ near ½)
- "The root part closes for every θ > ½" (§7.17, §7.19, I69) is false in the [1..6], mod-18 model.
- The exact certified λ exceeds A₂ by a nearly θ-independent ≈ 9.4e−6 (0.50001 → 0.5002), and by 1.3e−5 at 0.51. This matches §7.17's own float λ = 1.00001 at θ = ½.
- The certificate passes at θ = 0.50001 and fails at 0.5000025 and 0.500001, so the edge is ≈ ½ + 3.5e−6.
- Larger Lucas periods are untested.
- Consolidated conditional theorem: paper/conditional_theorem.md (DRAFT, out for hostile review).
