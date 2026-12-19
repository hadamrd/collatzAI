# GC(ρ), attack D: the contour / complex-tilt route

Written 2026-12-19 by attack D of four parallel attacks on Lemma GC(ρ) (bet1_outline §3).
Labels:
- PROVED means a complete argument written here and checked by me. It is not audited and not Lean.
- DRAFT, CONJ and INFERENCE (numerics) as usual.

Scripts, all run through `run_capped.ps1 --mem=0.4 --cpu=6`, with OPENBLAS_NUM_THREADS=1:
- `experiments/e206_gcD_prefixLB.py`: prefix lower bounds, rates, explicit witnesses, and an exact check against `e202.class_counts`.
- `experiments/e206_gcD_contour.py`: the exact complex-weighted head law via discrete-log FFT, validated against brute force on 4 cases with max error 5e−13. Its modes are `char`, `compare`, `irr` and `renewal`.
- `experiments/e206_gcD_firr.py`: the class-level irreducible collision.

Notation:
- r ∈ (0,1) is a tilt, and P_r is iid Geom(r) letters, P_r(a) = (1−r)r^{a−1}.
- r₀ = 1 − 1/ρ is the tilt that makes l = ρk typical.
- A₂(r) = 3(1−r)/(1+r); at r = r₀ this is 3/(2ρ−1).
- Q_{k,n}(r) = 3^n Σ_x P_r(O_k ≡ x mod 3^n)² is the ungated head collision.
- N = N(k,l) = C(l−1, k−1), and g(ρ) = ρh(1/ρ) = ρ log ρ − (ρ−1) log(ρ−1).

## Verdict

1. **GC(ρ) is FALSE on (ρ₁, 2)** (PROVED, §2). This agrees with attack A and the coordinator.
   - New here is a closed form: **F(n,k,l) ≥ (3/64)·4^l / ((4t+1)(k−3t)·N²)** for l = 2k − 2t, where k ≤ n and 3t ≤ k−1.
   - That is, F ≳ 4^l/N² = e^{2ρk(ln 2 − h(1/ρ))}. This is the optimal prefix-diagonal rate.
   - So below ρ = 2, GC can hold only inside |ρ − 2| ≲ √(log k / k), which is exactly Tao's window at θ = ½.
2. **The contour route reduces to positivity plus a tilt, and the complex phase buys at most a polynomial factor** (PROVED, §1).
   - The coordinator's sketch, F ≲ poly·Q_{k,n}(r), is true but useless off a Rényi window. Q_{k,n}(r) ≥ 3^{n−k}A₂^k, which is exponentially large unless k·log(2ρ−1) ≥ n log 3. At r = ½ this forces k = n.
   - The fix is to subtract the exact diagonal *before* tilting (Lemma D3): **F ≤ 3^n/N + Q^off_{k,n}(r₀)/P_{r₀}(A_k = l)²**.
3. **The wall for ρ ≥ 2 is W_D**: a polynomial bound on the irreducible (first-letter-distinct) head collision IrrQ_{k′,n′}(r) for r ≥ ½.
   - At k′ = n′ this is exactly R_n(μ_r), the L² excess of the full law.
   - So W_D ⟹ Q_n(μ_r) ≤ poly(n). At r = ½ that is a polynomial upper bound on Pratiher's c_k, where only γ^k is known. At r > ½ it is the polynomial form of l2_endpoint_note §6 Open 1.
   - Numerically IrrQ ≤ 0.47 at r = ½ and ≤ 0.61 at r = 0.6, for n ≤ 13 (INFERENCE).
4. **The gated version (A's GC_G) cannot be closed by a product tilt for θ < ½** (INFERENCE, §4).
   - In the iid model the ungated irreducible collision IrrQ(θ) itself grows exponentially for θ < ½. The per-level ratio is 1.02 at 0.45 and 1.17 at 0.38.
   - So the gate must be kept inside the tilted suffix measure, and the problem stays an L² pair-operator problem.
   - Complex weights do not damp the nonzero frequencies (§3).

## 1. Contour and tilt bounds

**D0 (identities, PROVED).**
- Let C_z(x) := Σ_{w ∈ Z_{≥1}^k, O_k(w) ≡ x} z^{|w|}. Then c(x) = [z^l] C_z(x) = (1/2π)∫ r^{−l} e^{−ilt} C_{re^{it}}(x) dt.
- Put Q(t) := 3^n Σ_x |C_{re^{it}}(x)|² / (r/(1−r))^{2k}. Then Q(0) = Q_{k,n}(r).
- Since |C_z| ≤ C_r pointwise, Q(t) ≤ Q(0).
- The normalization uses N = P_r(A_k = l)·r^{−l}(r/(1−r))^k.

**D1 (three bounds, PROVED). For every r ∈ (0,1):**
- (Minkowski) F^{1/2} ≤ P_r(A_k=l)^{−1}·(1/2π)∫ Q(t)^{1/2} dt.
- (double contour + positivity) F ≤ P_r(A_k=l)^{−2}·(1/2π)∫ Q(t) dt.
  - Here (1/2π)∫Q dt = 3^n Σ_L Pairs(L)·r^{2L}/(norm)², where Pairs(L) counts equal-total pairs; keep only L = l.
- (trivial) F ≤ Q_{k,n}(r)/P_r(A_k=l)².
  - Proof: 3^n Σ_x h_l(x)² ≤ 3^n Σ_x ν(x)², with h_l = P(A=l)·c/N ≤ ν. No contour is needed.

**D2 (positivity barrier, PROVED).**
- Q_{k,n}(r) ≥ 3^n Σ_w P_r(w)² = 3^{n−k}A₂(r)^k, because the cross terms are ≥ 0.
- (1/2π)∫Q dt ≥ the same diagonal: the t-average of the off-diagonal part is Σ_{L} (equal-length off-diagonal pairs) ≥ 0.
- So both positivity bounds are ≥ 3^n Σ_L N(k,L) r^{2(L−l)} / N(k,l)².
  - This is exponentially large unless r is within O(k^{−1/2}) of √r₀. But the factor 1/P_r(A_k=l)² is exponentially large unless r is within O(k^{−1/2}) of r₀.
  - Large deviations of Stirling give min_r ≥ e^{ck}, unless k log(2ρ−1) ≥ n log 3 − O(log n). Note (1+r₀)/(1−r₀) = 2ρ−1.
- *Correction to the coordinator's (i):* the all-ones head (3^n(1−r)^{2k}) is not the binding term. The full diagonal 3^{n−k}A₂^k is, and at r = ½ it equals 3^{n−k}. So "borderline at κ = log₄3" becomes "borderline at κ = 1".
- *Caution (checked numerically):* Q(t) ≥ diagonal holds only on t-average, not pointwise. At r = 0.6, n = k = 10, Q(π)/Q(0) = 0.005 < diag/Q(0) = 0.024. So D2 does not formally cover the Minkowski form.
  - But on 5 exact cases the Minkowski bound equals the diagonal barrier to within 10% (INFERENCE):

| (n,k,l) | ρ | F exact | Q(r₀)/P² | (1/2π)∫Q/P² | Minkowski² | diag barrier |
|---|---|---|---|---|---|---|
| (10,10,18) | 1.8 | 5.14 | 1282 | 407 | 366 | 389 |
| (10,10,20) | 2.0 | 3.03 | 756 | 149 | 122 | 129 |
| (10,10,25) | 2.5 | 1.96 | 568 | 37.5 | 16.8 | 13.6 |
| (10,8,20) | 2.5 | 2.69 | 549 | 186 | 182 | 174 |
| (12,12,26) | 2.17 | 2.52 | 772 | 85.1 | 56.6 | 54.9 |

**D3 (diagonal-subtracted tilt, PROVED).** For every r ∈ (0,1):

  **F(n,k,l) ≤ 3^n/N + Q^off_{k,n}(r)/P_r(A_k=l)²,** where Q^off_{k,n}(r) := 3^n P_r(O_k(w) ≡ O_k(w′) mod 3^n, w ≠ w′) for w, w′ iid.

- Proof: Σ_x c(x)² = N + #{w ≠ w′ in the class, O ≡ O′}.
  - Every word in the class has P_r-weight (1−r)^k r^{l−k}, so the second term is ≤ P_r(w≠w′, O≡O′)/((1−r)^{2k} r^{2(l−k)}).
  - Multiply by 3^n/N². ∎

**D3′ (renewal, PROVED).** Decompose by the length j of the maximal common prefix:

  Q^off_{k,n}(r) = Σ_{j=0}^{k−1} A₂(r)^j · IrrQ_{k−j, n−j}(r), with IrrQ_{k,n}(r) := 3^n P_r(a₁ ≠ a′₁, O_k ≡ O′_k mod 3^n).

- This holds because O(vu) − O(vu′) = 3^j 2^{−A(v)}(O(u) − O(u′)) and Σ_{|v|=j} P_r(v)² = ((1−r)/(1+r))^j.
- Equivalently IrrQ_{k,n} = Q_{k,n} − A₂ Q_{k−1,n−1}.
- The class-level analogue (exact prefixes, no tilt) is A's first-disagreement identity.

**Corollary D3″ (PROVED).**
- Case ρ ≥ 2: take r = r₀ ≥ ½. Then A₂ ≤ 1, and F ≤ 3^n/N + k·max_{k′ ≤ n′} IrrQ_{k′,n′}(r₀)·P_{r₀}(A_k=l)^{−2}, with P^{−2} ≈ 2πk·r₀/(1−r₀)² by the local CLT.
- Case |l − 2k| ≤ C√(k log k): take r = ½. Then P_{1/2}(A_k = l)^{−2} = poly(k).
- Hence **GC on ρ ≥ 2 − C√(log k/k) ⟸ W_D: IrrQ_{k′,n′}(r) ≤ C n′^C for all k′ ≤ n′, r ∈ [½, 1)** (uniform in r on compacts).
- The contour phase t could replace one factor 1/P by ∫, but that only changes the polynomial factor.

**Data for D3** (`renewal` mode; the bounds are polynomially lossy but finite):
- At (10,10,25), F = 1.96 and the bound is 554.
- At (12,12,26), F = 2.52 and the bound is 717.
- In every case the loss is the factor 1/P² ≈ 100–700. The sum Σ_j A₂^j IrrQ is 2–6.

**Converse direction (PROVED, trivial; partial).**
- By Cauchy–Schwarz, Σ_x c_l c_{l′} ≤ (Σ c_l²)^{1/2}(Σ c_{l′}²)^{1/2}. Hence **Q_{k,n}(r) ≤ (Σ_l P_r(A_k=l)·F(n,k,l)^{1/2})²**.
- So a GC-type bound uniform over *all* totals l would give polynomial Q_{k,n}. But GC says nothing on large-deviation l, where F can be as large as 3^n. So this is not a clean equivalence (A notes the same).

## 2. The kill on (ρ₁, 2): closed form

**Prop D4 (PROVED).** Let k ≤ n and t ≥ 0 with 3t ≤ k−1, and put l = 2k − 2t. Then

  F(n,k,l) ≥ 3^{3t}·N(3t,4t)·N(k−3t, 2(k−3t))² / N(k,l)² ≥ (3/64)·4^l / ((4t+1)(k−3t)·N(k,l)²).

*Proof.*
- First inequality: this is the prefix bound F ≥ F(j,k,l) ≥ 3^j Σ_{|v|=j} P(v | class)², with j = 3t ≤ min(k,n). Keep only the prefixes with sum 4t.
  - F is nondecreasing in the modulus by Cauchy–Schwarz on fibres. O_k mod 3^j is a function of the prefix of length j. P(v | class) = N(k−j, l−A(v))/N.
- Second inequality:
  - N(3t,4t) = C(4t−1, t) = (3/4)·C(4t,t) ≥ (3/4)(256/27)^t/(4t+1), using C(n,k) ≥ e^{nh(k/n)}/(n+1).
  - N(m,2m) = C(2m,m)/2 ≥ 4^m/(4√m).
  - Then 27^t·(256/27)^t·16^m = 2^{8t+4m} = 2^{4k−4t} = 4^l, with m = k − 3t. ∎
- (For odd l, use the remainder class (m, 2m−1). This loses a constant factor.)

**Corollary (PROVED).** Fix ρ ∈ (ρ₁, 2), and let l ≈ ρk be even with n = k.
- Then F ≥ e^{2k(ρ ln 2 − g(ρ)) − O(log k)}, and ρ ln 2 − g(ρ) = ρ(ln 2 − h(1/ρ)) > 0.
- Meanwhile N/3^n = e^{k(g(ρ) − ln 3) − O(log k)} → ∞ superpolynomially.
- So for every C the hypothesis of GC holds and its conclusion fails for large k.

**Remarks.**
- The scan max_j LB_j over all prefix lengths and sums (`rate` mode) gives exactly ψ* = 2(ρ ln 2 − g(ρ)), e.g. ψ*(1.7) = 0.0532 and ψ*(1.8) = 0.0223. The optimum is at prefix ratio 4/3 with remainder ratio 2. So D4 is the sharp prefix-diagonal bound.
- Explicit witnesses (`witness` mode, ρ = 1.7, n = k):
  - With C = 2, the hypothesis holds and the closed form violates F ≤ Cn^C from k = 400 (l = 680) on.
  - With C = 5, from k = 800 on.
  - The coordinator's n = k = 300, l = 510 example is consistent: the exact LB there is 7.96e6.
- Exact sanity check (n = k = 10, l = 18): F(j,10,18) ≥ LB_j for every j ≤ 10.

## 3. Complex weights: what the director's numerics show (INFERENCE, n ≤ 12)

`char` mode, z = re^{it}, ν_z normalized by Φ_k(0; r):
- **The complex-normalized characteristic function** max_{ξ≢0}|ν̂_z(ξ)|/|ν̂_z(0)| is 0.54–0.62 at t = 0, with the max at ξ of level 1. It **exceeds 1 somewhere in 0.4 < |t| < 0.8**, and reaches 10²–10⁴ at t = π, because |ν̂_z(0)| = D(t)^k collapses.
  - So there is no "complex Prop 1.17" in normalized form off the real axis.
- **The r-normalized |ν̂_z(ξ)| does not decay with t.** It plateaus around 0.005–0.07 while D(t)^k → 10^{−5}.
- **Q(t)/Q(0) plateaus.** It falls to 0.02–0.5 by |t| ≈ 0.8, then stays roughly flat; the plateau is roughly the equal-length pair mass.
  - So the t-integral is *not* dominated by |t| ≲ k^{−1/2}. The coordinator's step (local CLT, ∫ ≈ k^{−1/2}) fails, and the gain over Q(0) is only the factor (1/2π)∫Q/Q(0) = 0.07–0.74 in the table above.

| r, n, k | t: 0 | 0.2 | 0.4 | 0.8 | 1.6 | π |
|---|---|---|---|---|---|---|
| 0.5, 10, 10: Q(t)/Q(0) | 1 | 0.70 | 0.38 | 0.21 | 0.10 | 0.067 |
| 0.6, 10, 10: Q(t)/Q(0) | 1 | 0.32 | 0.056 | 0.024 | 0.010 | 0.005 |
| 0.6, 12, 9: Q(t)/Q(0) | 1 | 0.64 | 0.50 | 0.48 | 0.53 | 0.51 |

The (0.6, 12, 9) row has k < n, so the diagonal 3^{n−k}A₂^k dominates Q and gives a t-flat plateau. This is D2 in action.

## 4. ρ ≥ 2 and the gated version: where the wall is

**W_D numerics** (`irr` mode, along the diagonals n = k + d, n ≤ 13; INFERENCE):

| θ | d = 0 (= R_n) | d = 2 | d = 4 |
|---|---|---|---|
| 0.5 | 0.666, 0.476, 0.462, …, 0.4696 (k = 13) | rising to 0.436 (k = 11) | rising to 0.308 (k = 9) |
| 0.6 | 0.844, 0.659, …, 0.6015 (k = 13) | rising to 0.600 (k = 11) | rising to 0.566 (k = 9) |

- IrrQ is bounded and increases along each diagonal toward the d = 0 value. At fixed n it increases in k.
- **CONJ D5:** IrrQ_{k,n}(r) ≤ C·sup_m R_m(μ_r) for k ≤ n. With this, W_D ⟺ sup R_m ≤ poly, i.e. polynomial L² growth of μ_r.
  - I found no proof. Adding inner letters is not a convolution, because the added term 3^k 2^{−A_k}(·) is correlated with the head.

**Ungated irreducible collision below ½ grows** (`irr`, d = 0 = R_n of μ_θ, n ≤ 13). Per-level ratios at n = 13:

| θ | 0.45 | 0.43 | 0.41 | 0.38 |
|---|---|---|---|---|
| ratio | 1.022 | 1.047 | 1.087 | 1.17 |

- This exceeds the self-loop rate 3(1−θ)² (< 1 for θ > 0.4226), so another relation mode is growing. Hence D3 with an iid tilt, and A's OD with the gate dropped on suffixes, both lose exponentially for θ < ½.

**At the class level the same sector is small** (`e206_gcD_firr.py`, k = n, F_irr = first-letter-distinct part of F):
- ρ = 1.7: F_irr = 0.09 … 0.317 at n = 6..12, slowly rising, while F = 5.4–11.8 is almost entirely shared-first-letter.
- ρ = 2.5: F_irr ≈ 0.60, flat, matching IrrQ(0.6).
- So the exponential growth of the iid IrrQ(θ < ½) is created by mixing over totals and atypical letters. The fixed class removes it.
- **Consequence:** for GC_G at ρ < 2, any tilt must carry both the gate and the total constraint into the suffix measure. Then it is no longer a product, and the contour variable buys nothing.

**Check of A's prefix gate against the explicit self-loop family (DRAFT).**
- Take the pairs (u·(a,2)·1^L·…, u·(a+2,1)·1^L·…) from lq_3adic §11.4, Identities 1–2.
- Their level-m cross term is 3^{|u|}P(u)²·(3(1−θ)²)^L.
- The gate at level |u| + L + 2 forces 3^{|u|}P(u)·(3(1−θ))^L ≤ n^{C₀}. So the family contributes ≤ n^{C₀}(1−θ)^L·ΣP(u) ≤ n^{C₀}.
- So the known self-loop does not break GC_G. This rules out one obstruction; it does not prove GC_G.

## 5. Reusable lemmas

| Label | Statement | Status |
|---|---|---|
| D1 | F ≤ Q_{k,n}(r)/P_r(A_k=l)² for every r (no contour needed) | PROVED |
| D2 | Q_{k,n}(r) ≥ 3^{n−k}A₂(r)^k; positivity-contour bounds ≥ diagonal barrier; useless unless k log(2ρ−1) ≥ n log 3 − O(log n) | PROVED |
| D3 | F ≤ 3^n/N + Q^off_{k,n}(r)/P_r(A_k=l)² | PROVED |
| D3′ | Q^off = Σ_j A₂^j IrrQ_{k−j,n−j}; IrrQ_{k,n} = Q_{k,n} − A₂Q_{k−1,n−1} | PROVED |
| D3″ | GC on ρ ≥ 2 − C√(log k/k) ⟸ W_D (IrrQ_{k′,n′}(r) ≤ poly, r ≥ ½) | PROVED |
| CS | Q_{k,n}(r) ≤ (Σ_l P_r(A_k=l) F_l^{1/2})² | PROVED |
| D4 | F ≥ (3/64)4^l/((4t+1)(k−3t)N²), l = 2k−2t; GC false on (ρ₁, 2) | PROVED |
| D5 | IrrQ_{k,n} ≤ C sup_m R_m | CONJ (numerics n ≤ 13) |
| — | complex z damps the mass but not the nonzero frequencies; Q(t) plateaus | INFERENCE |

**Wall (named precisely).** For ρ ≥ 2 the wall is W_D: a polynomial bound on the first-letter-distinct collision of Geom(r) heads, r ≥ ½. At k = n this is the L² excess R_n(μ_r). It needs a transient bound for the pair operator 𝓛 off the diagonal (l2_endpoint_note §4: positivity certificates have ρ_j ≥ 1, so they cannot give it). The contour adds nothing here.
