# Route K: Korobov-type exponential sums for exponential Fourier decay of μ_θ, θ near 1 (2026-12-19)

Labels: PROVED (complete argument, checked here), DRAFT, CONJ, INFERENCE (numerics), SOURCED (paper + statement
checked this session), CITED (standard statement from memory, not re-checked this session).
Nothing here concerns the Collatz conjecture itself.
Scripts: `experiments/e211_K_*.py`. Data: `experiments/data/e211_K_*.txt`. All runs used the 0.5 GB / 10 % CPU cap.

Notation (as in bet1prime.md):
- Letters a_i are iid Geom(θ), p_a = (1−θ)θ^{a−1}. Partial sums are A_k = a_1 + … + a_k. L := 1/(1−θ) = E a.
- χ_m(ξ) := E e(ξY/3^m) for 3 ∤ ξ, and M_m := max over such ξ.
- λ := (1−θ)·log₂3, the fraction of levels that the wedge stays black (gc_attack_B §2.3).
- Field: Φ(e, m) := (2^e mod 3^m)/3^m ∈ [0,1), for e ∈ Z (exponent taken mod 2·3^{m−1}).

## 0. Verdict

**Outcome (b): Korobov-type bounds cannot give the decay theorem, at any fixed θ < 1.**

*Scope.* This covers any argument that feeds the one-variable / one-level exponential sums that χ_j presents into
bounds uniform in the character. That includes Korobov, VMVT, BGK, and even an ideal Korobov conjecture.

Such arguments give no exponential decay of M_j at all, let alone a rate above ½ log 3 ≈ 0.5493. So route K yields
**no θ₀**. The coordinator's target
θ₀ ∈ [0.85, 0.99] is not reachable on this route. The obstruction is structural, and it is not a matter of constants.

The walls, in increasing strength:

- **W1 (length, provable bounds).**
  - Every exponent variable that χ_j presents to an exponential-sum bound ranges over at most A_j ≈ jL integers. That
    is O(log q) for the modulus q = 3^j.
  - Each single variable, conditioned on the others, ranges over an interval whose length a_i + a_{i+1} − 1 does not
    depend on j (Lemma K3).
  - The best provable Korobov bound (SOURCED, §3) saves the factor exp(−c(log M)³/(log q)²). It is nontrivial only
    once log M ≳ (log q)^{2/3}.
  - Summed over all levels, these savings total at most exp(O(log³(jL))). That is sub-exponential: no rate.
- **W2 (wedge threshold, even for ideal bounds).**
  - Any bound on a single-level window Σ_{u≤N} e(η2^{−u}/3^m) that is uniform in η is false for N < m log₂3 − O(1)
    (Lemma K2).
  - The windows the walk produces exceed m log₂3 only on O(1/λ) levels (single-variable windows). Averaging over the
    walk's spread instead, they exceed it only on O(√j/λ) levels.
  - So even square-root cancellation for every window of length ≥ C·log q would buy a saving of at most
    exp(O(√j/λ)). That is stretched-exponential, not exponential.
- **W3 (ceiling of the decoupling paradigm; INFERENCE).**
  - Consider the best bound obtainable by "decouple pairs of letters (Tao), bound each short sum (by any method, even
    exactly), then use the triangle inequality". It is the pair majorant F_j.
  - Numerically, max F_j decays at rate ≲ 0.55 at θ = 0.9. That is at the 0.5493 threshold; the exhaustive values at
    m ≤ 12 are 0.45–0.49. The rate is ≲ 0.74 at θ = 0.95 and ≲ 1.23 at 0.99. The true rates are ≈ 1.03 at θ = 0.9 and
    ≈ 1.52 at 0.95.
  - So about half of the true decay lives in the **coupling across levels** (each letter shifts every later
    exponent). No one-variable exponential sum sees that coupling.
  - Blocks of 4 letters recover much of it: the ceiling is ≲ 0.76 at θ = 0.9 and ≲ 1.14 at 0.95. But the block factors
    are multi-level sums, which no Korobov-type theorem covers.

**What is actually missing.**
- The exponential decay is real (e92, e210). It comes from the random walk meeting few "bad" windows.
- That is a *non-uniform*, path-wise statement: B's cross-run black budget (gc_attack_B §2.4), a Diophantine
  statement about partial quotients of 2^Δ/3^m.
- §6 states it in the form needed, with the implication to an explicit θ₀ (Proposition K6, PROVED). It gives an
  explicit θ₀ only if hypothesis BB is proved. BB is open and is not an exponential-sum statement.

## 1. Exact identities

### 1.1 Path form (PROVED)
Y = Σ_{i≥0} 3^i 2^{−A_{i+1}}. Terms with i ≥ j are in Z₃ and contribute nothing to e(ξY/3^j). So

  χ_j(ξ) = E e( Σ_{i<j} ξ 2^{−A_{i+1}} / 3^{j−i} ),

where each summand is read in Q₃/Z₃, and e(n/3^k) = exp(2πi n/3^k). Since 2 generates (Z/3^m)^×, write ξ = 2^r. Then
the i-th phase is Φ(r − A_{i+1}, j − i). The walk starts at (r, j) and moves (e, m) → (e − a, m − 1).

### 1.2 Lemma K1 (block decoupling; PROVED)
Fix K ≥ 2 and let P_K(b) = C(b−1, K−1)(1−θ)^K θ^{b−K}, the law of A_K. Then:

1. **Conditional uniformity.** Given A_K = b, the vector (A_1, …, A_{K−1}) is uniform on the (K−1)-subsets of
   {1, …, b−1}. Each composition of b into K parts has probability (1−θ)^K θ^{b−K}, which does not depend on the
   composition.
2. **Exact block recursion.**
   χ_m(ξ) = Σ_b P_K(b) · G̃_m(ξ, b) · e(ξ2^{−b}/3^{m−K+1}) · χ_{m−K}(ξ2^{−b} mod 3^{m−K}),
   where G̃_m(ξ, b) = C(b−1,K−1)^{−1} Σ_{0<s_1<…<s_{K−1}<b} Π_{t=1}^{K−1} e(ξ2^{−s_t}/3^{m−t+1}).
3. **Majorant.** Hence |χ_m(ξ)| ≤ F^K_m(ξ), where
   F^K_m(ξ) := Σ_b P_K(b)|G̃_m(ξ,b)| F^K_{m−K}(ξ2^{−b}), with F^K_m := |χ_m| for m < K.

*Proof.*
- For part 2, the phases i ≥ K equal (ξ2^{−b})·2^{−(A_{i+1}−b)}/3^{(m−K)−(i−K)}. They are built from letters
  a_{K+1}, a_{K+2}, …, which are independent of the block. So they average to χ_{m−K}(ξ2^{−b}).
- Condition on A_K = b and use part 1 for the K−1 interior phases.
- Part 3 follows from the triangle inequality and induction. ∎

**The case K = 2 is Tao's pairing.** There G̃ is the uniform average over the window of b − 1 consecutive columns at a
single level:

  T_m(ξ, L) := L^{−1} Σ_{u=1}^{L} e(ξ2^{−u}/3^m).

So F²_m(ξ) = Σ_b P_2(b)|T_m(ξ, b−1)| F²_{m−2}(ξ2^{−b}). This is the natural entry point for any Korobov-type input:
every factor is a one-variable sum over a segment of the orbit of 2^{−1} mod 3^m. Brute-force check of the nested-sum
evaluation of G̃: `e211_K_check_nested.py`, error 2e−16.

### 1.3 Lemma K3 (conditional spread; PROVED)
- **Single-variable window.** Conditional on all A_k with k ≠ i, A_i is uniform on {A_{i−1}+1, …, A_{i+1}−1}. That is a
  window of length a_i + a_{i+1} − 1, whose law, NegBin(2,θ) − 1, does not depend on j or i. Its mean is
  (1+θ)/(1−θ) ≈ 2L, and P(length ≥ x) ≤ (1 + x(1−θ))θ^{x−1}. This is part 1 of K1 with K = 2, applied to the pair
  (a_i, a_{i+1}).
- **Total exponent range.** Every exponent in χ_j lies in [1, A_j]. E A_j = jL, and P(A_j > 2jL) ≤ e^{−c(θ)j} by
  Cramér.

**Consequence.** Let ℓ be the conditional range of one exponent variable. Then ℓ = O(L) with exponential tails, and
ℓ ≤ 2jL = O(L·log q/log 3) for q = 3^j, outside an event of probability e^{−cj}.

### 1.4 Dual form of the window sums (PROVED, elementary)
For 0 ≤ η < 3^m, put z := −η/3^m ∈ Z₂ and x₀ := η/3^m. Then

  (η2^{−u} mod 3^m)/3^m = ((z mod 2^u) + x₀)/2^u.

*Proof.* 3^m(z mod 2^u) + η ≡ 0 mod 2^u. Divided by 2^u it is ≡ η2^{−u} mod 3^m, and it lies in [0, 3^m). ∎

Consequences:
- T_m(η, L) is the Weyl average over L consecutive points of the binary-digit shift of the periodic fraction η/3^m.
  This is exactly the object of Korobov's 1972 paper on the digits of periodic fractions.
- T is close to 1 in modulus iff the 2-adic digits of z have a run of equal digits there. This is Tao's black triangle,
  seen 2-adically.
- Periodic digit patterns of period p give |T| ≈ |average of e over a p-cycle of ×2|. For example, p = 2 gives 1/2,
  and p = 3 ({1/7, 2/7, 4/7}) gives √2/3. So "bad" windows (|T| > δ with δ < ½) are more than black runs.

## 2. The 3-adic analytic reduction (task 1)

**Lemma K5 (PROVED).** Let s ≥ 1 and τ_s := 2·3^{s−1} = ord_{3^s}(2).
1. 2^{−τ_s} = 1 + 3^s v_s with v_s ∈ Z₃^×. By lifting the exponent, v₃(4^{3^{s−1}} − 1) = v₃(3) + v₃(3^{s−1}) = s.
2. For x = x₀ + τ_s t with t ∈ Z_{≥0}:
   2^{−x} ≡ 2^{−x₀} Σ_{k=0}^{d} C(t,k) 3^{sk} v_s^k  (mod 3^n),  d := ⌈n/s⌉ − 1.
   This is the binomial expansion of (1 + 3^s v_s)^t. The terms with sk ≥ n vanish mod 3^n because C(t,k) ∈ Z.
3. Hence e(ξ2^{−x}/3^n) = e(P(t)), where P(t) = Σ_{k≤d} c_k C(t,k) and c_k = ξ2^{−x₀}v_s^k 3^{sk−n}. So P is a real
   polynomial of degree ≤ d. The coefficient c_k has denominator 3^{n−sk}.

(This is the same as the exp₃/log₃ form 2^{τ_s t} = exp₃(t·log₃ 2^{τ_s}) with v₃(log₃ 2^{τ_s}) = s. The binomial form
avoids the k! denominators.)

**Applied to χ_j.** Write A_{i+1} = x_i + τ_s t_i. The phase of χ_j becomes Σ_i P_{i,x_i}(t_i), where P_{i,x_i} has
degree d_i = ⌈(j−i)/s⌉ − 1. Two counts follow.

- **Range vs degree.** t_i ≤ T_s := 1 + 2jL/τ_s, except with probability e^{−cj}.
  - If τ_s > 2jL, i.e. s > log₃(jL) + 1, then t_i ≡ 0 and there is nothing to sum.
  - Otherwise d_i ≥ T_s − 1 on all levels with j − i ≥ s·T_s ≈ jsL/3^{s−1}.
  - A function on T points is a polynomial of degree T − 1, so the polynomial structure carries no information there.
- **Best possible Weyl/VMVT saving.**
  - For a degree-d sum of length T, Weyl's inequality with the Vinogradov mean value theorem (BDG 2016, §3) saves at
    most T^{−1/(d(d−1))}.
  - Grant (unrealistically) an independent complete sum at every level. The total saving is then at most
    exp(Σ_{m ≥ 2s} s² log T_s/m²) · (trivial factor on m < 2s) ≤ exp(O(s log T_s) + O(s)) = exp(O(log²(jL))).
  - That is **quasi-polynomial in j, not exponential.**

So task 1's reduction holds, but it presents the phases as polynomials whose degree (≈ m/s) is comparable to or larger
than their range (≈ jL/3^s). That is the regime where the Korobov method gives nothing.

## 3. Korobov-type bounds: exact forms (task 2)

1. **Kerr–Mérai–Shparlinski, *On digits of Mersenne numbers*, arXiv:2001.03380, Corollary 2.12 (SOURCED).**
   - Hypotheses: q ≥ 3 prime, g ∈ Z with q ∤ g, z ∈ Z with q ∤ z, γ ≥ 1, and M ≤ q^{Aγ}.
   - Statement: Σ_{m=K+1}^{K+M} e(zg^m/q^γ) ≪ M^{1−cρ²} log M + M^{1−c} q^{8G}, where ρ = log M/log q^γ.
   - Here G = ν_q(g^{τ} − 1) with τ = ord_q g. The constant c depends only on A, and the implied constant depends on
     q and A.
   - Lemma 2.11 is the base case (M ≤ q^{2γ/65}, explicit c = 10^{−11}). Proposition 2.7 assumes γ > 16G and, without
     loss, M ≥ (log q^γ)^{32}.
   - The paper says the bound is trivial unless M^{cρ²} ≥ (log M)². Its Theorem 1.1 is nontrivial for
     q^{γ^{2/3+ε}} ≤ X.
   - The method is "a variation of Korobov [Mat. Sb. 1972, Lemma 3]" with Ford's explicit Vinogradov mean value
     theorem.
   - **Saving:** M^{−cρ²} = exp(−c(log M)³/(log q^γ)²).
   - For our case, q = 3, g = 2 (or 2^{−1}) and G = ν₃(2² − 1) = 1.
2. **Korobov's complete-type bound (SOURCED via Vandehey, arXiv:1606.07911, introduction).**
   - Statement: |Σ_{n≤N} e(ab^n/m)| ≤ √m(1 + log m) for gcd(a,m) = 1 and N ≤ ord_m(b).
   - This is nontrivial only for N > √m log m, i.e. for sums longer than the square root of the modulus.
3. **Vinogradov mean value theorem (CITED).**
   - Bourgain–Demeter–Guth, Ann. Math. 184 (2016): J_{s,k}(X) ≪ X^{s+ε} + X^{2s−k(k+1)/2+ε}. Wooley's efficient
     congruencing gives the same.
   - Consequence: Weyl sums of degree k on minor arcs save X^{−1/(k(k−1))+ε}.
   - In Korobov's p-adic method (Lemma K5 with s chosen optimally), this improves only the constant c above. The shape
     exp(−c(log M)³/(log q)²) is intrinsic: the degree is ≈ (log q)/(s log 3) for a range of ≈ M/3^s.
4. **Subgroup bounds (CITED).**
   - Bourgain–Glibichuk–Konyagin (J. LMS 2006), for prime moduli: |H| ≥ p^δ ⇒ max_{p∤a}|Σ_{h∈H} e(ah/p)| ≤ |H|p^{−ε(δ)}.
   - Bourgain (J. Anal. Math. 2005), for arbitrary moduli, also needs |H| ≥ q^δ.
   - **For q = 3^n these are empty (PROVED, trivial).** The subgroups of (Z/3^n)^× of 3-power order k ≥ 1 are
     {x ≡ 1 mod 3^{n−k}} (up to the ±1 factor). Their sums are e(a/3^n)Σ_{t<3^k} e(at/3^k) = 0 for 3 ∤ a.
   - So everything rests on *incomplete* orbit segments {2^x : x < N}, N ≪ 2·3^{n−1}. That is Korobov's problem, item 1.
5. **Multilinear sum–product bounds (CITED: Bourgain, GAFA 2009, "optimal entropy").** They need each source set
   to have size ≥ q^ε. Ours have size O(L) (Lemma K3).

## 4. Does Korobov give a per-level gain? (task 3)

### 4.1 Lemma K2: no per-block gain, for any block, at any θ (PROVED)
Fix D ≥ 1. Let r_j := max{r : 2^r < 3^j 2^{−D}} (so r_j = j log₂3 − D − O(1)), and ξ_j := 2^{r_j}. Let
O_K := Σ_{i<K} 3^i 2^{−A_{i+1}}, the K-letter head. Then for every θ ∈ (½, 1) and every K ≤ j:

  |E e(ξ_j O_K/3^j)| ≥ 1 − 2π·2^{−D}·(1−θ)/(2θ−1) − 2·P(A_K > r_j).

*Proof.*
- On {A_K ≤ r_j}, the i-th phase is the rational 2^{r_j − A_{i+1}}·3^{i−j}, with integer numerator. So e(·) is the
  real exponential of x_i := 2^{r_j−A_{i+1}}3^{i−j}, and 0 < x_i < 2^{−D}3^i2^{−A_{i+1}}.
- Hence |1 − e(Σx_i)| ≤ 2π2^{−D}·O_K^{ℝ}, where O_K^{ℝ} is O_K read as a real number.
- E O_K^{ℝ} = (1/3)Σ_{i<K} q^{i+1}, with q = 3E2^{−a} = 3(1−θ)/(2−θ). For θ > ½ this is ≤ q/(3(1−q)) = (1−θ)/(2θ−1).
- Off the event, the modulus is ≤ 1 and loses at most 2P(A_K > r_j). ∎

**Consequences.**
- *(a) One step.* Take K = 1: sup_ξ |Σ_a p_a e(ξ2^{−a}/3^j)| → 1 as j → ∞, for every fixed θ.
  - So the single-step sum, a geometric-weighted sum over a segment of the orbit of 2^{−1} of effective length L, has
    no uniform bound.
  - **The segment length must grow with j:** at least to m log₂3 at level m (item (c)).
- *(b) Blocks.* For K ≤ κj with κ < λ = (1−θ)log₂3, Cramér gives P(A_K > r_j) ≤ e^{−c(κ)j}.
  - So the first λj levels give *no* decay at ξ_j, uniformly in the grouping.
  - No recursion of the form M_j ≤ ρ_K M_{j−K} with ρ_K < 1 can hold for any fixed K: its ρ_K would have to be
    ≥ 1 − 2π2^{−D}(1−θ)/(2θ−1) − o(1).
  - Numerically, the one-pair sup factor ρ_m = max_ξ Σ_b P_2(b)|T_m(ξ, b−1)| rises to 0.92 (θ = 0.85, m = 12),
    0.80 (θ = 0.9) and 0.59 (θ = 0.95). It is still rising (`e211_K_pairmajorant_J12.txt`).
- *(c) Windows.* For η = 2^r with 2^r < 3^m 2^{−D} and N ≤ r: |T_m(η, N) − 1| ≤ 2π2^{−D}.
  - So no window bound uniform in η holds below the length m log₂3 − D − O(1).
  - The same is true for every multiplicative shift of the window.

### 4.2 W1: the provable bounds are vacuous (PROVED, given §3.1)
- At level m, the one-variable sums of χ_j have length M ≤ 2jL, outside probability e^{−cj} (Lemma K3).
- Kerr–Mérai–Shparlinski save at most exp(−c(log 2jL)³/(m log 3)²) at that level. It is nontrivial only if
  c(log M)³ ≥ 2(m log 3)² log log M, i.e. only on the levels m ≲ (log jL)^{3/2}.
- Even granting one independent application per level, Σ_m (log 2jL)³/m² = O(log³(jL)).
- **Total saving ≤ exp(O(log³ jL)).** For comparison, R0 needs e^{0.5493j}.
- Korobov's complete-type bound (§3.2) needs M > 3^{m/2}·m. That fails at every level m ≥ 2 log₃(jL) + O(log log).

### 4.3 W2: even ideal exponential-sum input gives no exponential rate (PROVED as a level count)
**Hypothesis K_ideal(C, δ).** For every m, every unit η mod 3^m and every N ≥ C·m:
|N^{−1}Σ_{u=1}^{N} e(η2^{−u}/3^m)| ≤ δ, and likewise for every multiplicative shift of the window.
- By Lemma K2(c), C ≥ log₂3 is forced. This is the strongest conceivable "Korobov conjecture" for this problem.
- It is far beyond the known exp((log q)^{2/3}).

How many levels can K_ideal reach in χ_j? There are two ways to produce a long window.

1. **Single-variable windows (decoupling, any K).**
   - The window at the level of a fixed letter has length a_i + a_{i+1} − 1 (Lemma K3).
   - P(a_i + a_{i+1} − 1 ≥ Cm) ≤ (1 + Cm(1−θ))θ^{Cm−1} ≤ (1 + Cm/L)e^{−Cm/L}.
   - So the expected number of levels with a long window is Σ_m (1 + Cm/L)e^{−Cm/L} = O(L/C) = O(1/λ).
   - **The saving is bounded independently of j.**
2. **Averaging over the walk's spread.**
   - At level m the walk's column r − A_{j−m} has standard deviation σ_m = √((j−m)θ)·L.
   - Convert "few bad windows in every column interval of length ≥ Cm" into "few bad steps": this needs σ_m ≳ Cm,
     i.e. m ≲ √(jθ)·L/C ≈ √j/λ.
   - That is a vanishing fraction ≈ (λ√j)^{−1} of the levels. **The saving is at most exp(O(√j/λ)).**

**Conclusion of W2.** With the strongest exponential-sum input one could hope for, uniform-in-η bounds act on
O(1/λ), or at best O(√j/λ), of the j levels. The decay they certify is at most stretched-exponential. On the other
j − O(√j/λ) levels, the walk's windows are shorter than the wedge threshold m log₂3. There, uniform bounds are false
(Lemma K2), not merely unproven.

### 4.4 Multi-step grouping: what it costs
A block of K letters with its total fixed gives the (K−1)-dimensional sum G̃ of Lemma K1.
- *Length.* The block's interior partial sums sweep an interval of length ≈ KL. But each one, given the others, still
  ranges over a window of length a_i + a_{i+1} − 1 (Lemma K3). The block sum is long only as a multi-dimensional sum.
- *Structure.*
  - Without the ordering constraint s_1 < … < s_{K−1}, G̃ would factor into K−1 short one-level windows, which are
    exactly the objects of §4.3.
  - With the constraint, G̃ is the conditional characteristic function of the K-letter head, i.e. the original
    problem at scale K.
  - No theorem of Korobov, VMVT or sum–product type applies to such sums when each source set has size O(L)
    (§3.4–3.5).
- *Uniformity.* Lemma K2(b): sup_ξ |G̃| → 1 for every K ≤ κj with κ < λ.
- *Cost.* So grouping does not restore a usable length. It moves the problem back into the full χ.

### 4.5 Answer to "does the segment length need to grow with j?"
**Yes (PROVED).** A uniform single-step or single-level bound needs a window of length > m log₂3 − O(1) at level m
(Lemma K2(a),(c)). With fixed θ, the geometric weights have a fixed effective length L. Korobov needs
log(length) ≳ (log 3^m)^{2/3} even to be nontrivial. Such lengths arise at a fixed θ on O(1/λ) levels only.

## 5. Numerics: the decoupling ceiling (W3; INFERENCE)

`e211_K_pairmajorant.py` (exhaustive, all primitive ξ, m ≤ 12) computes max|χ_m| (the exact recursion, matching e92
to all printed digits) and the pair majorant max F²_m. Local rates are c = −log(M_m/M_{m−2})/2.

| θ | c_χ at m = 10, 11, 12 | c_F² at m = 10, 11, 12 | ρ_12 (one-pair sup) |
|---|---|---|---|
| 0.85 | 0.92, 0.72, 0.78 | 0.39, 0.32, 0.44 | 0.916 |
| 0.90 | 1.07, 1.05, 1.06 | 0.47, 0.45, 0.49 | 0.804 |
| 0.95 | 1.61, 1.49, 1.67 | 0.62, 0.68, 0.63 | 0.590 |

**Wedge family to j = 160** (`e211_K_blockmajorant.py fam`, ξ = 2^r, r = ⌈j log₂3⌉ − d, d ≤ 8).

*What F_lo means.*
- F_lo is a rigorous lower bound on F^K_j(ξ) for that ξ, hence on max F^K_j, up to floating-point error.
- It truncates the walk to ±W sd per block and the block sums at a 1e−14 tail. Both truncations only drop nonnegative
  terms.
- So **−log F_lo / j is an upper bound on the decay rate of max F^K_j** at that j, and so are the local rates below,
  read as ceilings.
- The companion F_up sets F = 1 outside the window. It is dominated by the out-of-window mass (≈ 1e−9 at W = 14,
  ≈ 1e−13 at W = 28). It is not informative and is not used.

*Window stability, K = 2.*
- Going from W = 14 to W = 28 raises F_lo at θ = 0.9 by a factor 1.6 at j = 80 and 1.5 at j = 120.
- The rate changes by < 0.006.
- The table uses W = 28 where it is available (j = 80, 120) and W = 14 at j = 40 and 160.

| K | θ | −log F_lo / j at j = 80, 120 (160) | local ceilings 40→80, 80→120 (120→160) | true max-rate (e210, j = 300→400) |
|---|---|---|---|---|
| 2 | 0.90 | 0.537, 0.544 (0.542) | 0.53, 0.56 (≈ 0.52 at W = 14) | 1.03 |
| 2 | 0.95 | 0.780, 0.766 (0.767) | 0.78, 0.74 (0.74) | 1.52 |
| 2 | 0.98 | 1.050, 1.040 (1.037), W = 14 | 1.02, 1.02 (1.03) | — |
| 2 | 0.99 | 1.261, 1.249 (1.234) | 1.22, 1.23 (1.24) | — |
| 4 | 0.90 | 0.809, 0.794 | 0.79, 0.76 | 1.03 |
| 4 | 0.95 | 1.158, 1.152 | 1.14, 1.14 | 1.52 |
| 4 | 0.99 | 1.906, 1.871 | 1.85, 1.80 | — |

(The K = 4 rows use W = 20.)

*Exhaustive K-block maxima, m ≤ 10* (`data/e211_K_blockmajorant_exh.txt`, all primitive ξ). The 4-level local rates
oscillate with m mod K, so only the block-aligned values are read off:
- K = 4: 0.74–0.80 at θ = 0.9 and 1.03–1.13 at θ = 0.95 (m = 8–10). These agree with the family.
- K = 2: 0.51–0.54 at θ = 0.9 and 0.67–0.72 at θ = 0.95.

**Reading.**
- **Pairing caps the rate at about half the truth.**
  - At θ = 0.9 the pair majorant is at the threshold: the family ceiling is 0.53–0.56.
  - The exhaustive maximum at m ≤ 12 decays more slowly still (0.45–0.49), and its maximizers leave the wedge family
    (argmax 134912 at m = 12). So the true pair ceiling is ≤ the family ceiling, and probably below 0.5493.
  - So an argument through Tao's pairing plus per-window bounds, however sharp, **cannot satisfy R0 at θ = 0.9 with
    any margin** (INFERENCE).
- At θ = 0.95 the pair ceiling is ≲ 0.74: a margin of ≤ 0.19 nats, against ≈ 1 nat for the truth.
- The pair ceiling grows slowly in θ, roughly like ¼ log L + const. That fits generic |T| ≈ (π/(8L))^{1/2} on one
  window per two levels.
- **4-letter blocks recover most of the gap** (0.76 vs 1.03 at θ = 0.9; 1.14 vs 1.52 at θ = 0.95). The recovered part
  is the inter-level coupling of Lemma K1(2), carried by the ordering constraint in G̃. It is exactly the part that no
  one-variable exponential sum represents.

### 5.1 Code checks
- The exact χ recursion in `e211_K_pairmajorant.py` reproduces e92's max|χ_m| (for example 1.50e−4 at θ = 0.8,
  m = 8).
- The family mode reproduces the exhaustive F² at the wedge argmax (4.0781e−3 at θ = 0.9, m = 8, ξ = 2^{11}).
- The nested evaluation of G̃ matches brute force over subsets to 2e−16 (`e211_K_check_nested.py`).
- An earlier version of the K ≥ 3 loops skipped s = 1..K−2. It was fixed before the runs reported here. K = 2 was not
  affected.

## 6. What would give an explicit θ₀ (the named missing input)

**Proposition K6 (PROVED, elementary).** Fix θ, δ ∈ (0,1) and β ∈ [0,1). Suppose, for every j and every primitive ξ,

  (BB_{β,δ})  P( #{k ≤ j/2 : |T_{j−2k+2}(ξ2^{−A_{2k−2}}, a_{2k−1}+a_{2k}−1)| > δ} ≥ βj/2 ) ≤ C₁e^{−c₁j}.

Then |χ_j(ξ)| ≤ δ^{(1−β)j/2 − 1} + C₁e^{−c₁j}.

*Proof.* Use Lemma K1 with K = 2, written path-wise: |χ_j| ≤ E Π_k |T_k|. On the complement of the event, at least
(1−β)j/2 − 1 factors are ≤ δ, and all factors are ≤ 1. ∎

So R0 holds with r = max(δ^{(1−β)/2}, e^{−c₁}), once (1−β)log(1/δ) > log 3 and c₁ > ½ log 3.

**Status and size of BB.**
- BB is a statement about how often the Syracuse walk, started at the worst ξ, meets bad windows of the universal
  field Φ.
- By §4.3 it cannot follow from any bound uniform in the window's position.
- By §1.4 a bad window is a run (or near-period) of the 2-adic digits of the current residue. Two consecutive deep runs
  impose B's lattice condition: a large partial quotient of 2^Δ/3^m (gc_attack_B §2.4).
- So **BB is exactly B's cross-run black budget**, with the extra numerical constraint that the parameters must
  beat W3. BB with (1−β)log(1/δ) > log 3 and c₁ > ½ log 3 would force max F²_j to decay faster than 0.5493. Hence:
  - at θ = 0.9 it is at best marginal and probably false (§5);
  - at θ = 0.95 it is not contradicted, with a margin ≤ 0.19;
  - at θ = 0.99 the margin is ≤ 0.68.
- **The cheapest explicit θ₀ any decoupling proof could aim at** is therefore θ₀ ≈ 0.95 with pairs (K = 2), or
  θ₀ ≈ 0.9 with 4-letter blocks. Both need the corresponding BB, which is open.
- For K = 4, BB_K's "windows" are the 3-level nested sums G̃ of §4.4. The hypothesis is then a large-deviation bound
  for the conditional characteristic function of 4-letter heads along the walk. No exponential-sum theorem bears on
  it.

**One partial handle (DRAFT, not developed).**
- The giant black triangles are the wedges W_R = {(e, m) : 0 ≤ e − D_R(m) < m log₂3 − log₂R}, with R a small
  integer, 3 ∤ R, and D_R(m) the discrete log of R mod 3^m.
- Two such wedges, with R/R′ not a power of 2, can both be entered deeply by one walk only if v₃(2^cR − R′) ≥ m₂ for
  some |c| ≤ 2jL. Here m₂ is the lower entry level.
- Linear forms in two 3-adic logarithms (Bugeaud–Laurent 1996, CITED) give v₃(2^cR − R′) ≪ log R·log R′·(log jL)².
- So chaining of *bounded-height* wedges is limited to polylog(j) levels.
- This handles the main wedge and its small-R relatives. It does not handle triangles of height ≍ m, which is where
  Baker is too weak (B §2.4). So it does not give BB.

## 7. Summary table

| Item | Content | Label |
|---|---|---|
| K1 | block decoupling, exact recursion, majorant F^K (K = 2: Tao's pairing) | PROVED |
| K2 | sup_ξ \|head_K char. fn.\| ≥ 1 − 2π2^{−D}(1−θ)/(2θ−1) − 2P(A_K > r_j); no per-block or per-window gain below length m log₂3 | PROVED |
| K3 | conditional window = a_i + a_{i+1} − 1 (law independent of j); total exponent range ≤ 2jL | PROVED |
| K5 | 3-adic analytic reduction: degree ⌈n/s⌉ − 1 polynomial in t; degree ≳ range; total VMVT saving ≤ exp(O(log² jL)) | PROVED |
| §1.4 | window sums = digit-segment Weyl sums of the periodic fraction η/3^m | PROVED |
| §3.1 | Kerr–Mérai–Shparlinski Cor. 2.12: saving exp(−c(log M)³/(log q^γ)²) | SOURCED |
| §3.4 | subgroup sums mod 3^n are 0; BGK/Bourgain need \|H\| ≥ q^δ | PROVED / CITED |
| W1 | provable Korobov: total saving ≤ exp(O(log³ jL)) | PROVED (given §3.1) |
| W2 | ideal Korobov (length ≥ Cm, C ≥ log₂3 forced): acts on O(1/λ) or O(√j/λ) levels; ≤ stretched-exponential | PROVED (level count) |
| W3 | pair-majorant decay-rate ceiling ≈ 0.55 (θ = 0.9, at the threshold), ≲ 0.74 (0.95), ≲ 1.23 (0.99); K = 4: ≲ 0.76 / 1.14 / 1.80; truth 1.03 / 1.52 | INFERENCE |
| K6 | BB_{β,δ} ⇒ explicit r; BB = B's black budget; marginal or false at θ = 0.9 for R0 parameters (K = 2) | PROVED (implication) / INFERENCE (falsity) |

## 8. Files
- `experiments/e211_K_pairmajorant.py`: exhaustive χ and pair majorant, m ≤ 12. Data: `data/e211_K_pairmajorant_J12.txt`.
- `experiments/e211_K_blockmajorant.py`: K-block majorants. The `exh` mode is exhaustive; the `fam` mode covers the
  wedge family to large j. The walk window is set by the E211_WSD environment variable. Data:
  `data/e211_K_blockmajorant_exh.txt`, `data/e211_K_blockmajorant_fam2.txt`,
  `data/e211_K_blockmajorant_fam_check.txt`.
- `experiments/e211_K_check_nested.py`: brute-force check of the nested evaluation of G̃.
