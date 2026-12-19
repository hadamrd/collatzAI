# GC(ρ), attack C: transferring real-line absolute-continuity proofs to Z₃

Written 2026-12-19 by attack C of four parallel attacks on Lemma GC(ρ) (bet1_outline §3). Retargeted mid-run after the coordinator's correction: **GC(ρ) is false for ρ ∈ (ρ₁, 2)** (attack A, gc_attack_A.md §1, prefix Rényi-2 obstruction).

Labels:
- PROVED: a complete argument written here and checked by me. It is not audited and not in Lean.
- DRAFT: argument written, with a step not fully checked.
- CONJ: conjecture.
- INFERENCE: from numerics.
- SOURCED: from a paper, with the theorem number, read via web fetch of arXiv/ar5iv.

Scripts:
- `experiments/e205_gcC_fourier.py` (single-frequency DP, validated against FFT to 2e−16);
- `experiments/e205_gcC_ipp.py`;
- `experiments/e205_gcC_mi.py`.

Data: `experiments/data/e205_*.txt`.

## Verdict

There is **no complete argument**. Three translations went through exactly, and two of them change the target.

1. **Shmerkin–Solomyak L^p lemma → Z₃: PROVED (§2).** Littlewood–Paley pieces become martingale differences, and Riesz–Thorin gives an **L^p head/tail inequality A3_p** for every p ∈ (1, 2].
   - Consequence: GC can be replaced by **GC_p(ρ)**, where F_p(n,k,l) ≤ Cn^C for one fixed p ∈ (1, q*(θ_ρ)).
   - Attack A's obstruction is a p = 2 phenomenon. Its L^p version has exponent exactly log A_p(θ_ρ).
     - So GC_p is **false for p > q*(θ_ρ)** (PROVED).
     - For p < q*(θ_ρ) the prefix lower bound stays ≤ 1, checked exactly at n ≤ 300 (§2.3; INFERENCE).
   - So the L² failure near θ₁ is avoidable without a prefix gate, provided one works in L^p with p < q*. GC_p is open.
2. **Kittle–Kogler (2026) a.c. ⇒ L^p, plus pure type → Z₃: PROVED (§3).** For μ_θ,

   μ_θ ≪ Haar ⟺ ∃p > 1: f ∈ L^p ⟺ **sup_n KL(μ_θ mod 3^n ‖ Haar) < ∞** ⟺ ∃ε: ω(ε) < 1.

   - The entropy deficits d_j = log 3 − H(digit j | digits < j) are **non-increasing**.
   - So the a.c. side of the target theorem is *equivalent* to a bounded Shannon-entropy deficit, the exact Z₃ form of Varjú's criterion.
   - A **pure-type non-concentration criterion** also follows. It needs no Fourier decay at all (§3.4).
3. **Varjú / Breuillard–Varjú / Kittle entropy-increase engine: WALL (§4).** The criterion transfers exactly, but the engine does not. It needs unboundedly many independent pieces active at each scale, which on ℝ comes from λ → 1.
   - In Z₃ the contraction is |3|₃ = 1/3, rigid. For any block decomposition, only a bounded number ≈ 1 + 2E[a]·log₃2 of conditionally independent pieces are active at a given digit.
   - The only growing source is the digits of the random rotation 2^{−A}, which gives ~½·log₃ j active terms. That is Tao's polylog mechanism, not Varjú's.
4. **Shmerkin–Solomyak in full form (dimension + power decay): WALL (§5).** It needs **power** Fourier decay |μ̂_θ| ≤ C·3^{−σj}.
   - In SS that input comes from Erdős–Kahane averaging over the *contraction parameter*. Our family has no contraction parameter: θ is a weight, and the maps are fixed.
   - Numerically (beam search to n = 40–50, validated exact at n ≤ 12, robust to beam width):
     - the decay is super-polynomial everywhere;
     - it is exponential-looking at θ ≥ 0.55 (rates 0.128 and 0.195 nats/digit);
     - at θ ≤ ½ the per-digit rate is still falling at n = 40–50, which is consistent with a small limit ∝ (1 − (1−θ)log₂3) (§6.1).
   - Even granted power decay, the remaining input is a "weak GC_p" (L^p-dimension of the gated head), also open.

**Recommended target after this attack:** **GC_p(ρ)** for some p ∈ (1, q*(θ_ρ)), feeding A3_p + A4. Or, equivalently for the theorem, the entropy statement **sup_n KL_n(μ_θ) < ∞** (§3).

## 0. Notation

- μ = μ_θ, f_n = 3^n μ(cell) is the level-n density, and m is Haar measure.
- D_j := m_j − m_{j−1}, where m_j is Haar measure on 3^jZ₃ (so μ ∗ m_j has density f_j).
- KL_n := Σ_x μ_n(x) log(3^n μ_n(x)) = n log 3 − H_n(μ).
- θ_ρ := 1 − 1/ρ.
- A_p(θ) := 3^{p−1} Σ_a p_a^p = 3^{p−1}(1−θ)^p/(1−θ^p).
- q*(θ) is the root of A_q = 1 in q > 1. It exists and exceeds 1 iff H(θ) > log 3, since d/dp log A_p at p = 1 equals log 3 − H. The value is q* = ∞ when no root exists (θ ≥ 2/3).
- Class head: w is uniform in C(k, l), h_l is the law of O_k(w) mod 3^n, and F_p(n,k,l) := 3^{n(p−1)} Σ_x (c(x)/N)^p = ‖dh_l/dm‖_p^p. F_2 = F of bet1_outline.

## 1. Source map: what produces a.c. in each real-line proof

| Source | (1) step that gives a.c. | (2) structure needed | (3) does Y supply it? | (4) Z₃ translation |
|---|---|---|---|---|
| Shmerkin–Solomyak, Trans. AMS 2016, **Lemma 4.3** (= Shmerkin GAFA [25] Lemma 2.1) and **Thm 4.4** (SOURCED, ar5iv 1406.0204) | Lemma 4.3: D₂μ = d and dim_F ν > 0 ⇒ μ∗ν ∈ L². Thm 4.4: p ∈ (1,2] and d − D_pμ < dim_F ν ⇒ μ∗ν ∈ L^p, via Littlewood–Paley, Plancherel on the decay factor, trivial L¹ bound, then Riesz–Thorin | an **exact convolution** μ = ν_k ∗ η_k from splitting Σ T^{n−1}A_n by n mod k (§2.3). ν_k gets full dimension (Hochman, upgraded to L^q dim in §5). η_k gets power Fourier decay outside a zero-dimensional parameter set (Erdős–Kahane, Prop 3.1/3.3/3.5) | **no exact factorization**: 2^{−A} couples all terms. There is a *conditional* one: given A_k = l (or all block totals), Y = O_k + 3^k 2^{−l} Y′ is an exact convolution | the inequality is exact (§2.1). The factorization is replaced by the class decomposition (A3_p, §2.2). The Erdős–Kahane input has **no analogue** (no contraction parameter), see §5 |
| Shmerkin, Annals 2019, §9 | same mechanism, L^q dim = 1 for all q, plus power decay ⇒ L^q density for all q | same | same | same. Already noted as gap (M1) in lq_3adic §9.1. Conditional factorization fills (M1) only for upper bounds (Minkowski) |
| Varjú, JAMS 2019 (arXiv 1602.00261); Breuillard–Varjú | entropy at small scales: deficit 1 − H(μ; r\|2r) ≤ (log r^{−1})^{−β}, β > 1, summed over scales | many independent pieces ν^{(j)} active at each small scale, which needs λ close to 1 (depending on Mahler measure); a quantitative entropy-increase theorem | the criterion transfers exactly (§3.3). The **many-pieces-per-scale** structure fails (§4) | §3.3 (criterion, PROVED) and §4 (wall) |
| Kittle 2021 (2103.12684) Thm 1.13; Kittle–Kogler 2024 (2409.18936) Thm 1.4 | detail s_r ≤ (log r^{−1})^{−β}, β > 1 ⇒ a.c. (Lemma 1.18), with detail of convolutions ≤ product (Thm 1.19) | an entropy within a cubic margin of log M (splitting rate) | ac_tao_route.md: M = ∞ in Z₃, so the condition fails for every θ | calculus exact (lq_3adic §12). Detail is not summable at θ = ½ (s_n ~ 1.8/n, e105), yet μ_{1/2} ≪ m. So **no summed-detail route can work at θ ≤ ½** |
| **Kittle–Kogler, arXiv 2611.17277 (Nov 2026), Thm 1.1** (SOURCED via web fetch of the HTML) | a.c. self-similar ⇒ L^p density for some p > 1. Weak reverse Hölder (Lemma 2.1) plus the self-similarity inequality (2.3) ν(E) ≤ ω(c\|E\|/\|B\|)ν(2B) | similarities with ratio bounded below, Lebesgue differentiation, Vitali covering | **yes, exactly** (common ratio 1/3, ultrametric cells) | §3.1–3.2, PROVED, shorter than on ℝ (no stopping time, no 2B) |

## 2. Translation 1: the L^p convolution lemma and the L^p head/tail inequality

### 2.1 Lemma C1 (Z₃ Shmerkin–Solomyak, L^p form). PROVED.

**Statement.** Let ν, τ be probability measures on Z₃ and p ∈ (1, 2]. Put t := 2(1 − 1/p) ∈ (0, 1]. Suppose that
- (i) ‖ν ∗ m_j‖_p ≤ C₁·3^{a j} for all j, and
- (ii) max_{ξ primitive of level j} |τ̂(ξ)| ≤ C₂·3^{−σ j},

with a < tσ. Then ν ∗ τ has an L^p density.

**Proof.**
- **Martingale differences.** D_j ∗ D_j = D_j, and D_j ∗ m_i = D_j for i ≥ j (both computed on characters: D̂_j is the indicator of level-j characters). So

  (ν∗τ) ∗ D_j = (ν ∗ m_j) ∗ (τ ∗ D_j).

- **Bound for one piece.** Let g := τ ∗ D_j, a signed measure with ‖g‖₁ ≤ 2 and ĝ supported on level-j characters, where |ĝ| ≤ C₂3^{−σj}.
  - The operator T: φ ↦ φ ∗ g has ‖T‖_{1→1} ≤ 2 and ‖T‖_{2→2} = ‖ĝ‖_∞ (Plancherel on Z/3^N).
  - Riesz–Thorin gives ‖T‖_{p→p} ≤ 2^{1−t}‖ĝ‖_∞^t.
  - Hence ‖(ν∗τ)∗D_j‖_p ≤ 2·C₁C₂^t·3^{(a − tσ) j}.
- **Summation.** The sum over j converges in L^p. Its partial sums are the densities of (ν∗τ)∗m_J, which converge weakly to ν∗τ. ∎

**Remark.** For p = 2 the condition reads "dim₂ν > 1 − 2σ": with ‖ν∗m_j‖₂² = 3^jΣν(cell)² ≤ 3^{j(1−D₂)}, it is a = (1 − D₂)/2 < σ. That is SS Lemma 4.3(ii) exactly. Thm 4.4's p ≤ 2 case is the same computation; their p > 2 case is not needed.

### 2.2 Lemma C2 (A3_p, the L^p head/tail inequality). PROVED.

**Setup.** Take the head/tail setup of bet1_outline A3 with gate G (any set of heads of length k), m with k < m ≤ n, and δ*_{m−k} := sup_{i ≥ m−k} δ_i, where δ_i is the max primitive coefficient of μ at level i. Then for every p ∈ (1,2] and t = 2/p′:

  ‖f_n − E[f_n | 𝓕_m]‖₁ ≤ 2P(G^c) + 2^{1−t}(δ*_{m−k})^t · Σ_l P(A_k = l, G) · F_p^G(n,k,l)^{1/p},

where F_p^G is F_p of the gated class law (normalized).

**Proof.**
- On {A_k = l} ∩ G, the law mod 3^n is ρ_l = h_l ∗ τ_l with τ_l = (3^k 2^{−l})_*μ. This is exact: the tail is independent and its rotation is fixed.
- Write ρ_l − E[ρ_l | 𝓕_m] = (h_l ∗ m_n) ∗ (τ_l ∗ (m_n − m_m)).
- g := τ_l ∗ (m_n − m_m) has ‖g‖₁ ≤ 2. Its transform is τ̂_l on levels (m, n] and 0 elsewhere.
- Level j for τ_l means level j − k for μ (2^{−l} is a unit), so ‖ĝ‖_∞ ≤ δ*_{m−k}.
- Apply the Riesz–Thorin bound of C1, then ‖·‖₁ ≤ ‖·‖_p on a probability space, then Minkowski over l, and add 2P(G^c). ∎

**Corollary (assembly with Tao decay). PROVED given A4.**
- With δ_i ≤ C_A i^{−A} (A4) and m − k ≍ n, the error is ≤ 2P(G^c) + C_A n^{−At}·Σ_l P(l)F_p^{1/p}.
- So A7 goes through verbatim if, for one fixed p > 1:

  **GC_p(ρ):** ∃C: for all n, all k ≤ n and all l with N(k,l) ≥ 3^n n^C (on the window), F_p(n,k,l) ≤ C n^C.

  A is free, so any fixed p > 1 works.
- GC_p is implied by GC = GC_2 (Hölder: F_p ≤ F_2^{p−1} for p ∈ (1,2]). It is **strictly weaker in its known obstructions**, by §2.3.

### 2.3 Attack A's obstruction disappears for p < q*(θ_ρ)

**Lemma C3 (L^p prefix bound). PROVED.** This is attack A's Lemma 1.1 with x² replaced by x^p:

  F_p(n,k,l) ≥ IP_m^{(p)} := 3^{m(p−1)} Σ_{|v|=m} (N_v/N)^p.

*Proof.*
- c = Σ_v c_v with c_v ≥ 0, so Σ c^p ≥ Σ_v Σ c_v^p by superadditivity of x^p.
- Same-prefix words collide mod 3^n iff their suffixes collide mod 3^{n−m}.
- Jensen over the 3^{n−m} residues gives Σ_x c_v^p ≥ N_v^p 3^{−(n−m)(p−1)}. ∎

**Rate (PROVED in the growth direction).** Redo attack A's Prop 1.2 with exponent p. Use one term t = τm of IP_m^{(p)}, k = n, l = ρn and m = εn. Then

  Φ_p(ε) = ε(p−1)log 3 + ε g(τ) + p(1−ε) g((ρ−ετ)/(1−ε)) − p g(ρ).

- Choose τ with g′(τ) = p g′(ρ), i.e. θ_τ = θ^p and τ = 1/(1−θ^p), where θ = θ_ρ.
- Using g(x) − x g′(x) = log(x−1):

  Φ_p′(0) = (p−1) log 3 + log(τ−1) − p log(ρ−1) = (p−1) log 3 + p log(1−θ) − log(1−θ^p) = **log A_p(θ_ρ)**.

- Hence **GC_p(ρ) is false for every p > q*(θ_ρ)** (PROVED; same argument as A, with N/3^n super-polynomial at k = n).
- For p < q*(θ_ρ), Φ_p′(0) < 0. That the maximum over all m then sits at m ≈ 0 is checked exactly below, but not proved (it would follow from concavity of Φ_p, which I did not check).
- q*(θ_ρ) is also the exponent of the L^q endpoint theorem (lq_3adic §9.5). So the obstruction to GC_p is the class-level shadow of "μ_θ ∉ L^p for p ≥ q*", and **the admissible range p ∈ (1, q*(θ_ρ)) is forced**.
- Values: q*(θ) = 1.023 at θ = 0.395, 1.051 (0.40), 1.178 (0.42), 1.414 (0.45), 1.727 (0.48), 2 (0.5), 3.09 (0.55), 5.72 (0.6).

**Exact check** (e205_gcC_ipp.py, log-binomials, k = n). Columns are max_m log IP^{(p)}, with the location m in parentheses.

| n | l | ρ | p = 1.05 | p = 1.1 | p = 1.2 | p = 1.3 | p = 1.5 | p = 2 |
|---|---|---|---|---|---|---|---|---|
| 300 | 540 | 1.80 | −0.006 (m=1) | −0.009 (1) | −0.011 (1) | −0.006 (1) | +0.35 (37) | +6.6 (90) |
| 300 | 510 | 1.70 | −0.002 (1) | −0.001 (1) | +0.16 (56) | +0.83 (87) | +3.5 (113) | **+15.9 (135)** = A's 7.96·10⁶ |
| 200 | 345 | 1.725 | −0.003 (1) | −0.003 (1) | +0.006 (9) | +0.24 (38) | +1.57 (62) | +8.7 (82) |

- The sign of log A_p(θ_ρ) predicts in every row whether the maximum sits at m = 1 (no obstruction) or in the bulk. For example, at ρ = 1.7: log A_{1.1} = −0.0009 and log A_{1.2} = +0.0058, so q*(θ_{1.7}) ≈ 1.12.
- **So GC_p with p < q*(θ_ρ) survives the only known counterexample mechanism.** There is no gate, and no prefix gate is needed.

**Caveats (trying to break it).**
- (a) q*(θ_ρ) → 1 as ρ ↓ ρ₁. The admissible p shrinks, the Riesz–Thorin exponent t = 2/p′ → 0, and the decay n^{−At} needs A ≫ C/t. A is free (A4 holds for every A), so this costs only constants that blow up near θ₁. They are uniform on compacts of (θ₁, 1).
- (b) The off-diagonal sector. Attack A's OD dilation correlations would have to be controlled in L^p, not L². No argument is given. I have **no evidence that GC_p holds**, only that its one known killer is absent. CONJ.
- (c) Since q* ≤ 2 for θ ≤ ½, GC_p at those θ is a statement strictly below L². That matches §3: near θ₁ the density, if it exists, lies in L^p only for p < q*.

## 3. Translation 2: Kittle–Kogler (a.c. ⇒ L^p) and pure type, made exact in Z₃

### 3.1 Lemma C4 (pure type). PROVED.

**Statement.** μ_θ is either ≪ m or ⊥ m.

**Proof.**
- Write μ = μ_ac + μ_s (Lebesgue decomposition) and apply stationarity μ = Σ_a p_a (φ_a)_*μ.
- φ_a is a bijection Z₃ → φ_a(Z₃) that scales Haar measure by 1/3. So (φ_a)_* maps a.c. measures to a.c. measures, and maps a measure carried by a null set S to one carried by the null set φ_a(S).
- A countable union of null sets is null. So Σ p_a(φ_a)_*μ_ac is a.c. and Σ p_a(φ_a)_*μ_s is singular.
- Uniqueness of the decomposition gives μ_s = Σ p_a(φ_a)_*μ_s.
- If μ_s ≠ 0, then μ_s/|μ_s| is a stationary probability measure. The IFS is uniformly contracting (ratio 1/3) on compact Z₃, so the stationary law is unique (Wasserstein-1 contraction by 1/3, which holds for countable alphabets as well). So μ_s/|μ_s| = μ, and μ_ac = 0. ∎

### 3.2 Lemma C5 (self-similar non-concentration, the exact form of KK (2.3)). PROVED.

**Statement.** Put ω(t) := sup{μ(E) : m(E) ≤ t}. For every level-j cell B and every Borel E ⊂ B:

  μ(E) ≤ ω(3^j m(E)) · μ(B).

**Proof.**
- μ|_B = Σ_{|w|=j, φ_w(Z₃)=B} P(w)(φ_w)_*μ (ball identity; hochman_3adic row 3).
- (φ_w)_*μ(E) = μ(φ_w^{−1}E), and m(φ_w^{−1}E) = 3^j m(E).
- Sum over w. ∎

There is no stopping time and no 2B: in Z₃ the maps at depth j have equal ratio, and their images are exactly the cells.

### 3.3 Theorem C6 (equivalent forms of μ_θ ≪ m). PROVED.

**Statement.** The following are equivalent:
- (a) μ ≪ m;
- (b) ω(ε) < 1 for some ε > 0;
- (c) f ∈ L^p for some p > 1;
- (d) sup_n KL_n < ∞;
- (e) Σ_j d_j < ∞, where d_j := log 3 − H(Y_j | Y mod 3^j) and Y_j is the j-th digit.

Moreover:
- d_j is **non-increasing** (Lemma C7), and KL_n = Σ_{j<n} d_j.
- So (e) forces j·d_j → 0.
- By lq_3adic §9.5, the p in (c) satisfies p < q*(θ).

**Proof.**
- **(a)⇒(b):** ω(ε) → 0 as ε → 0 by absolute continuity of the integral.
- **(b)⇒(a):** if μ ⊥ m, then μ is carried by a null set, so ω ≡ 1. Then Lemma C4.
- **(a)⇒(c)** (3-adic Kittle–Kogler Lemma 2.1, Calderón–Zygmund on the 3-adic tree):
  - **Choice of constants.** Fix ε with η := ω(ε) < 1/2. By C5, every cell B and every E ⊂ B with m(E) ≤ ε m(B) satisfy μ(E) ≤ ημ(B).
  - **Stopping cells.** For t > 1, let {B_i} be the maximal cells with avg_{B_i} f > t. Then avg_{B_i} f ≤ 3t (parent average ≤ t, ratio 3), and {f > t} ⊂ ∪B_i a.e. (martingale differentiation).
  - **Inside one stopping cell.** Put λ := 3/ε. The maximal sub-cells C ⊂ B_i with avg_C f > λt are disjoint, with total Haar ≤ ∫_{B_i} f/(λt) ≤ ε m(B_i), and they cover {f > λt} ∩ B_i a.e.
  - Hence ∫_{f>λt} f ≤ η Σ μ(B_i).
  - **Comparing μ(B_i) with the level set.** t·m(B_i) < μ(B_i) gives μ(B_i) ≤ 2∫_{B_i∩{f>t/2}} f.
  - **Iteration.** Φ(s) := ∫_{f>s} f satisfies Φ(2λs) ≤ 2ηΦ(s) for s ≥ ½. Hence Φ(s) ≤ C s^{−β} with β = log(1/(2η))/log(2λ) > 0, and f ∈ L^p for every p < 1 + β (layer-cake).
- **(c)⇒(d):** ∫ f log f < ∞, and KL_n = ∫ f_n log f_n ≤ ∫ f log f by conditional Jensen.
- **(d)⇒(a):** bounded ∫ f_n log f_n makes (f_n) uniformly integrable (de la Vallée-Poussin). So the martingale converges in L¹, and A1 applies.
- **(d)⟺(e):** the chain rule. ∎

**Lemma C7 (d_j non-increasing). PROVED.**
- Under (φ_a)_*μ, the map z ↦ 2^{−a}(3z+1) induces bijections Z/3^{j+1} → (its image mod 3^{j+2}) and Z/3^j → (image mod 3^{j+1}).
- So the conditional entropy of digit j+1 given the lower digits equals H_μ(Z_j | Z mod 3^j).
- H(X|W) is concave in the joint law, and μ is the p_a-mixture. Hence H_μ(Y_{j+1}|Y mod 3^{j+1}) ≥ H_μ(Y_j | Y mod 3^j). ∎

**Why this matters.**
- (d)/(e) is the exact Z₃ form of Varjú's entropy criterion. It is an **equivalence** here, not just a sufficient condition.
- Every proof of the a.c. side must, implicitly, bound the Shannon deficit KL_n uniformly. Tao's proof does this at θ = ½.
- Sanity check of the numerics against the theorem: at θ = ½, Tao ⇒ a.c. ⇒ KL_n bounded. The data give KL_12 = 1.1008 with d_n = 0.0244, 0.0211, 0.0183 at n = 10, 11, 12 (ratio ≈ 0.87, and n·d_n falling from 0.24 to 0.22). That is consistent with a limit ≈ 1.2–1.3 (INFERENCE).
- Shannon has **no prefix obstruction**: the Shannon analogue of IP_m is governed by log 3 − H(θ_ρ) < 0 for every ρ > ρ₁. This is the p → 1 limit of §2.3.

### 3.4 Corollary C8 (pure-type non-concentration criterion; no Fourier input). PROVED.

**Statement.** Suppose there are c > 0 and K < ∞ such that for infinitely many n there is a sub-measure ν_n ≤ μ mod 3^n with mass ≥ c and KL(ν_n/|ν_n| ‖ Haar_n) ≤ K. Then μ_θ ≪ m.

**Proof.**
- Suppose μ ⊥ m, carried by a null set S.
- Take an open U ⊃ S with m(U) < ε. U is a disjoint union of cells; take a finite sub-union U′ with μ(U′) ≥ 1 − c/4. Then for all n ≥ n₀, U′ is a union of ≤ ε3^n level-n cells.
- Entropy concentration: ν(E)/|ν| ≤ (K + log 2)/log(1/u(E)). So μ(U′) ≤ (1 − c) + c(K + log 2)/log(1/ε) < 1 − c/2 once log(1/ε) > 2(K + log 2).
- Contradiction at the infinitely many good n ≥ n₀. Then Lemma C4. ∎

**Instance (GE).** Take ν_n = Σ_{l ∈ window} P(A_n = l)·h_l^{(n)}, the class laws with k = n. Convexity of KL gives:

  **GE(ρ):** KL(O_n(w) mod 3^n ‖ Haar) ≤ K for w uniform in C(n, l), l/n in a compact subset of (ρ₁, ∞) ⟹ μ_θ ≪ m for every θ > θ₁.

- **No A4 (Fourier decay) and no tail are used.**
- GE is θ-free.
- GE is implied by GC_p with *bounded* F_p (Rényi monotonicity D₁ ≤ D_p). It is not implied by GC_p with polynomial F_p.

**Honest reading.** Σ_l P(l)·KL(h_l) = KL_n + I(Y mod 3^n; A_n) (chain rule). So averaged GE ⟺ [a.c., by C6] + [bounded mutual information between the residue and the letter total]. GE is therefore close to a *restatement* of the target, not a reduction of it. Its value is that it needs no Fourier input and has no Rényi-2 obstruction. Numerics for I_n are in §6.

## 4. Wall for the Varjú / Breuillard–Varjú / Kittle engine

**What the engine does on ℝ** (SOURCED abstracts; mechanism as in ac_tao_route.md, Kittle section).
- μ_λ = ∗_j ν^{(j)}, where ν^{(j)} is the law of Σ_{n∈[N_j, N_{j+1})} ±λ^n.
- When λ is close to 1, every block has natural size ≈ 1. Each block has positive entropy at every scale between 1 and its separation scale M_λ^{−N_{j+1}}.
- So at scale r, about log(r^{−1})/(block length · log M_λ) independent pieces are active.
- The entropy-increase theorem then drives the deficit to (log r^{−1})^{−β}.

**Z₃ situation.**
- Conditioned on all block totals, Y is an exact convolution of independent pieces. Block b covers letters [qb, qb+q), and its piece is 3^{qb}2^{−A_{qb}}·O_q(bridge_b). Concavity of entropy makes this conditioning legitimate for *lower* bounds on H.
- But piece b sits at digits ≥ qb, a rigid shift, since |3|₃ = 1/3 is not close to 1. It is injective modulo 3^{q + 2l·log₃2} (Separation.lean), so it carries conditional entropy only on digits [qb, qb + q(1 + 2E[a] log₃ 2)).
- **So at any digit j, only ≈ 1 + 2E[a]·log₃2 pieces are active** (3.52 at θ = ½), whatever q is. Coarsening (larger q) does not help, because the active window scales with q.
- The BV iteration therefore gains only a bounded factor per digit and cannot produce d_j → 0.
- Kittle's explicit threshold fails numerically as well: at θ = ½, with log M = log 3 + 2E[a] log 2 = 3.87 and λ = 1/3, the left side is ≈ 37 and the right side ≈ 0.09.

**What does grow.** Term i contributes digit j − i of the unit 2^{−A_{i+1}}. Given the lower digits, this digit is undetermined only while A_{i+1} has spread ≳ 3^{j−i}, i.e. j − i ≲ ½ log₃ i. So about ½·log₃ j terms are active at digit j. Their randomness is the shared random walk A, not independent pieces.
- This is exactly the 2-adic-walk mechanism of Tao §7, and it explains the polylog: (1 − c)^{O(log j)} = j^{−O(c)}.
- Whether that exponent exceeds 1 (so that Σd_j < ∞) is not decided by any transferred argument.

**The wall, precisely.** Varjú's step "unboundedly many independent pieces carry entropy at each scale" has no Z₃ analogue for Y. The contraction is the fixed 3-adic absolute value 1/3, so independent pieces are active on windows of bounded length. The only unbounded source of randomness at a digit is the 3-adic expansion of the single random unit 2^{−A}, which is not a convolution factor.

## 5. Wall for Shmerkin–Solomyak in full (dimension + power decay)

**Lemma C9 (conditional). PROVED given its hypotheses.** Suppose:
- (P) δ_j ≤ C 3^{−σj} for some σ > 0, and
- (W_p) "weak GC_p": F_p(n, k, l) ≤ C 3^{ε n} on the window, with ε < t σ (κ′ − κ) p for some admissible κ < κ′ < 1.

Then μ_θ ≪ m.
- *Proof:* A3_p with m − k = (κ′−κ)n. The error is ≤ 2P(G^c) + C 3^{−tσ(κ′−κ)n + εn/p}, which is exponentially small. Then A2. ∎
- (W_p) is a *dimension-level* statement, an L^p-dimension ≥ 1 − ε/(p−1) for the gated head mod 3^n. It is the kind of statement a Shmerkin-type L^q theorem would give (lq_3adic §1, modulo the Z/3^m inverse theorem gap A4 there).

**Why (P) is the wall.**
- In SS, (P) comes from Erdős–Kahane: *for all but a zero-dimensional set of contraction parameters*. Our maps are fixed (×3 and the units 2^{−a}), and θ only changes weights. There is no parameter to average over.
- Tao's §7 proves only j^{−A}. A proof of (P) would be a new 3-adic Rajchman-with-rate theorem.
- Heuristic for the true rate (INFERENCE, not a proof). Black triangles in the (i, A_i)-lattice can cover the first ≈ (log₂3/E[a])·n steps of the mean path. An example is ξ = 2^L/3^n with L ≈ n log₂ 3, black for i ≲ L/E[a]. The remaining (1 − log₂3/E[a])·n steps see generic phases.
  - So the heuristic rate is σ(θ) ≈ c_gen·(1 − (1−θ) log₂ 3), which → 0 as θ ↓ θ_dyn.
  - This is the same factor as (R-a) in ac_tao_route.md.

**Numerics** (§6) were taken to n = 40–50, using the single-frequency DP plus a beam search over the recursion's lifts b′ ≡ 2^a b (mod 3^n). The beam is a lower bound on M_n. It equals the exact FFT max at n = 11 and 12 at every θ tested.

## 6. Numerics (INFERENCE; all runs capped at 0.4 GB, 6% CPU)

### 6.1 Worst Fourier coefficient M_n (e205_gcC_fourier.py)

**Method and validation.**
- The single-frequency DP computes μ̂(b/3^n) by recursion over (depth i, A_i), at cost O(n²·amax²) per frequency. It matches the FFT of the exact law to ≤ 2·10⁻¹⁶ (θ = 0.42, 0.5, 0.7, n = 8, 28 frequencies each).
- Beam search starts from the top 6 exact frequencies at level 10 and follows the lifts b′ ≡ 2^a b mod 3^n, a ≤ 6, three lifts each.
- At θ = ½ it equals the exact max at n = 11 and 12. A 16-wide beam with a ≤ 10 gives *identical* values to n = 30. So the beam is robust but remains a lower bound.

**Local rates.** c_n := log(M_{n−5}/M_n)/5 per digit (nats). Data in data/e205_theta*.txt.

| θ | M at largest n | c₂₀ | c₃₀ | c₄₀ | c₅₀ | heuristic factor 1 − (1−θ)log₂3 | reading |
|---|---|---|---|---|---|---|---|
| 0.42 | 8.8e−3 (n = 50) | 0.084 | 0.054 | 0.041 | 0.036 | 0.081 | rate still falling; local power β = 1.5 → 1.7 |
| 0.45 | 3.8e−3 (50) | 0.099 | 0.067 | 0.054 | 0.048 | 0.128 | falling; β = 1.7 → 2.3 |
| 0.50 | 1.38e−3 (40) | 0.121 | 0.095 | 0.084 | — | 0.208 | falling slowly; β = 2.1 → 3.2 |
| 0.55 | 5.4e−5 (50) | 0.159 | 0.137 | 0.130 | 0.128 | 0.287 | **levelling at ≈ 0.128** |
| 0.60 | 2.3e−6 (50) | 0.203 | 0.193 | 0.193 | 0.197 | 0.366 | **flat at ≈ 0.195** |

**Reading (INFERENCE).**
- The decay is super-polynomial at every θ: the local power β rises with n, which is consistent with Tao.
- It looks exponential at θ ≥ 0.55. The ratio c/(heuristic factor) is ≈ 0.45 at 0.55 and 0.53 at 0.6. Near ½ and below, the rate is still falling at n = 40–50. Extrapolating the same ratio predicts limits ≈ 0.09 (½), 0.06 (0.45) and 0.04 (0.42), not contradicted.
- So power decay (P) is *plausible* for all θ > θ_dyn, with a small rate σ(θ) → 0 at θ_dyn. It is **not demonstrated** near ½, and it is not proved anywhere.

### 6.2 KL_n (exact law, n ≤ 12)

| θ | KL₁₀ | KL₁₁ | KL₁₂ | d₁₁ | d₁₂ | d₁₂/d₁₁ | 12·d₁₂ |
|---|---|---|---|---|---|---|---|
| 0.42 | 1.7432 | 1.8210 | 1.8940 | 0.0778 | 0.0730 | 0.94 | 0.88 |
| 0.45 | 1.4451 | 1.4957 | 1.5420 | 0.0506 | 0.0464 | 0.92 | 0.56 |
| 0.50 | 1.0615 | 1.0825 | 1.1008 | 0.0211 | 0.0183 | 0.87 | 0.22 |
| 0.55 | 0.8025 | 0.8093 | 0.8149 | 0.0069 | 0.0055 | 0.81 | 0.07 |
| 0.60 | 0.6397 | 0.6413 | 0.6425 | 0.0016 | 0.0012 | 0.73 | 0.015 |

- d_n is decreasing at every θ (Lemma C7 predicts this). At θ ≥ ½ the pattern is geometric-looking with ratio < 1, so KL converges.
- At θ = ½ this is *required* by Tao + C6, which makes it a passed sanity check.
- At 0.42 and 0.45, n·d_n is not yet decreasing at n = 12. That is pre-asymptotic near θ₁ and undecided.
- Q_n (L²), by contrast, grows like A₂^n there (Q₁₂ = 33.3 at 0.42), as the endpoint theorem forces.
- So the **Shannon deficit is the norm that behaves**, in line with C6 and with the coordinator's retargeting.

### 6.3 Class-level entropy: mutual information I(Y mod 3^n; A_n) and the GE statistic (e205_gcC_mi.py, k = n)

**Cross-validation.** KL_n computed from the exact class counts (e202 DP, summed over l) agrees with KL_n from the law recursion to 5 digits: 1.44512 at θ = 0.45 and 1.06145 at θ = ½, both n = 10. These are two independent codes.

| θ (ρ_θ) | n | KL_n | I_n | avgKL = KL_n + I_n | window-avg class KL | modal-class KL |
|---|---|---|---|---|---|---|
| 0.45 (1.82) | 6 | 1.182 | 0.804 | 1.987 | 2.064 | 1.799 (l = 10) |
|  | 8 | 1.328 | 0.801 | 2.129 | 2.194 | 2.216 (l = 13) |
|  | 10 | 1.445 | 0.793 | 2.238 | 2.294 | 1.968 (l = 17) |
| 0.50 (2.00) | 6 | 0.935 | 0.660 | 1.595 | 1.653 | 1.799 |
|  | 8 | 1.009 | 0.623 | 1.632 | 1.670 | 1.606 |
|  | 10 | 1.061 | 0.587 | 1.648 | 1.656 | 1.471 |
| 0.60 (2.50) | 6 | 0.623 | 0.361 | 0.984 | 1.007 | 0.699 |
|  | 8 | 0.634 | 0.289 | 0.923 | 0.921 | 0.641 |
|  | 10 | 0.640 | 0.234 | 0.873 | 0.870 | 0.626 |

**Reading (INFERENCE, n ≤ 10).**
- **I_n is bounded and slowly decreasing** at all three θ: 0.80, 0.59 and 0.23 at n = 10. At θ = 0.6 the window-average class KL is itself decreasing. So the class-level entropy statement GE tracks KL_n up to a bounded shift, as C8's "honest reading" requires for GE to be a viable target.
- At θ = 0.45 the class heads sit at ρ ≈ 1.8 < 2, where F₂ grows like A₂(θ_ρ)^m (attack A). The class **KL** stays at ≈ 2 and grows only by the d_n increments, which are themselves decreasing.
- At ½ the window-average class KL is flat (1.653, 1.670, 1.656), and the modal class KL *decreases*.
- There is no Shannon analogue of A's obstruction in these data.

## 7. Reusable lemmas

| Lemma | Content | Label |
|---|---|---|
| C1 | Z₃ Shmerkin–Solomyak L^p lemma (martingale-difference Littlewood–Paley + Riesz–Thorin) | PROVED |
| C2 = A3_p | L^p head/tail inequality; GC can be replaced by GC_p (any fixed p > 1) | PROVED |
| C3 | L^p prefix lower bound F_p ≥ IP_m^{(p)}. Its rate is log A_p(θ_ρ), so **GC_p is false for p > q*(θ_ρ)** | PROVED (bound and growth). Harmless for p < q*: INFERENCE (exact at n ≤ 300) |
| C4 | pure type: μ_θ ≪ m or μ_θ ⊥ m | PROVED |
| C5 | μ(E) ≤ ω(3^j m(E))μ(B) for E ⊂ B a level-j cell | PROVED |
| C6 | a.c. ⟺ ω(ε) < 1 ⟺ L^p for some p > 1 ⟺ sup KL_n < ∞ ⟺ Σd_j < ∞ | PROVED |
| C7 | d_j non-increasing | PROVED |
| C8 | pure-type non-concentration criterion; GE(ρ) ⇒ a.c. with no Fourier input | PROVED (GE itself OPEN) |
| C9 | power decay + weak GC_p ⇒ a.c. | PROVED (conditional; both inputs OPEN) |
| GC_p(ρ) | F_p ≤ Cn^C for one p ∈ (1, q*(θ_ρ)) | CONJ (survives A's obstruction) |

## 8. Walls, stated precisely

1. **Shmerkin–Solomyak (full form).**
   - The step "η_k has power Fourier decay outside a zero-dimensional parameter set" (SS Prop 3.1/3.3/3.5, Erdős–Kahane) has no analogue. The Syracuse family has fixed maps (×3 and the units 2^{−a}) and only a weight parameter θ.
   - Tao's j^{−A} decay is the only proved substitute, and with it SS reduces to the class lemma GC_p (§2). It gives no dimension-level relaxation.
   - The residue-mod-k splitting of the random sum also has no analogue, since 2^{−A} couples all terms. The exact substitute is conditioning on letter totals (A3_p).
2. **Varjú / Breuillard–Varjú / Kittle.**
   - The step "unboundedly many independent pieces are active at each small scale" (λ → 1) has no analogue, because |3|₃ = 1/3 is rigid.
   - Conditionally independent block pieces are active only on bounded digit windows, ≈ 1 + 2E[a] log₃2 pieces per digit.
   - The only unbounded source is the digit expansion of one random unit 2^{−A}, which is Tao's mechanism (§4).
   - The *criterion* side transfers and is an equivalence (C6).
3. **What remains open (the single lemma, in two equivalent-strength forms):**
   - **Fourier route:** GC_p(ρ) for one p ∈ (1, q*(θ_ρ)), feeding A3_p + A4 + A7. The range of p is forced (C3), and A's counterexample does not apply.
   - **Entropy route:** sup_n KL_n(μ_θ) < ∞, which is *equivalent* to the a.c. theorem (C6). A class form is GE (C8), which needs no Fourier input; numerically I_n is bounded, so GE ≈ KL_n.
   - Neither is proved. The off-diagonal (dilation-correlation) sector of attack A is where either one must be won. In L^p or in entropy it is no longer required to be bounded *in L²*, which A shows is false near θ₁.

## 9. Next steps (not done)

- Prove or kill the concavity of Φ_p. That would make "C3 is harmless for p < q*" PROVED instead of INFERENCE.
- Rerun attack A's OD statistic in L^p (p = 1.2 at θ_ρ ≈ 0.42) and in entropy form. That decides whether GC_p or GE is the better-conditioned target.
- Look for a Lean target. C4, C5, C7 and the C6 direction (d)⇒(a) are short measure-theoretic statements. C7 needs only concavity of conditional entropy on finite sets.
