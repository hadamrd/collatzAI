# Bet 1′, route W: the off-diagonal term X_n = R_n for θ > ½

Written 2026-12-19 by the route-W agent. Labels:
- **PROVED** means a complete argument written here and checked by me. It is not audited and not Lean.
- **DRAFT**, **CONJ** and **INFERENCE** (numerics, float64) as usual.

Scripts, all run under `run_capped.ps1 --mem=0.5 --cpu=10` with OPENBLAS_NUM_THREADS=1:

| script | what it computes |
|---|---|
| `experiments/e212_W_law.py` | exact law mod 3^n in discrete-log coordinates; Q_n, R_n, K(d), multiplicative spectrum of W |
| `experiments/e212_W_opnorm.py` | the level operator T_k; worst-case m-step growth Λ_{k,m} |
| `experiments/e212_W_eigvec.py` | anatomy of the worst-case vector |
| `experiments/e212_W_reach.py` | worst case over reachable subspaces |
| `experiments/e212_W_digit.py` | pair-state law mod 3^ℓ, propagation identity, digit discrepancy |
| `experiments/e212_W_apriori.py` | the closed-form one-step bound λ₁(θ) |

Validation:
- `e212_W_law` reproduces Q₁ = 5/3 and Q₂ = 15/7 at θ = ½, R_n ≈ 0.466 at θ = ½, and R_∞(0.7) = 0.8202 and Q_∞(0.7) = 1.743 (lq_3adic §9.3).
- R_N recomputed from the dilation correlations agrees to 10 digits.
- Iterating T_k from the level-1 law reproduces Q_k − Q_{k−1} to 10 digits.
- The propagation identity of §6 reproduces E_{ℓ+m} to 10 digits.

Notation: A₂ = 3(1−θ)/(1+θ), p_o = 1/(1+θ), p_e = θ/(1+θ), R_n = X_n = Q_n − A₂Q_{n−1}, and E_k := Q_k − Q_{k−1} (E₀ = 1).

## Verdict

1. **No theorem: I have no θ₀ < 1 with sup_n Q_n < ∞ proved.** The wall is located precisely (§7). Every argument in the families (i)–(iii) either provably fails or reduces to the wall itself:
   - **(iii) self-improvement** "expand j steps, then Cauchy–Schwarz at the end states" provably cannot close for any j, any centering, or any θ (W4, PROVED).
   - **(i) Lyapunov:**
     - A positive (cone) supersolution on relation states is either forced to be exactly harmonic (Haar-invariance) or is the tautology V = sup K_m.
     - A quadratic Lyapunov function comparable to the energy norm cannot contract uniformly in the level. The worst-case one-step growth over the exact range of the dynamics satisfies Λ_{k,1} ≤ λ₁(θ), with λ₁(θ) > 1 for every θ < 1 (W3, PROVED). Λ_{k,1} exceeds 1 in practice: 1.12 at θ = 0.6 and 1.002 at θ = 0.7, at k = 10. Λ_{k,m} rises with k for every m tested (INFERENCE).
     - The contraction constant therefore never drops below 1: **there is no θ₀ for this family.**
   - **(ii) Low-height reduction:** truncating in the dilation d is free, but each K(d) is a sum over all multiplicative levels. The summable decomposition is by level, not by relation height (§4.3).
2. **New exact structure (PROVED, numerically validated).** In discrete-log coordinates the L² problem becomes a level-raising linear chain W^_{k+1} = T_k W^_k with ‖T_k x‖² = ⟨x, G_k x⟩. Here G_k is the Poisson multiplier A₂·P_{θ²}. Hence **E_{k+1} = A₂ ∫ P_{θ²} dS_k** (W2). The L² density holds as soon as the level-k multiplicative spectrum of W = 1+3Y does not over-weight archimedean-small frequencies by more than a factor 1/A₂.
3. **What the numerics say (INFERENCE, n ≤ 12):**
   - ∫P_{θ²} dσ_k → 1 (equidistribution), with large margin against the threshold 1/A₂ (1.33, 1.89, 3, 6.3 at θ = 0.6, 0.7, 0.8, 0.9).
   - Every trajectory started at a fixed low level, not only the true one, contracts at rate → A₂ ("spectral mixing", §5).
   - So the mechanism is dynamical mixing along the actual orbit. No property shared by all admissible vectors suffices.

## 1. Exact data, θ ∈ {0.6, 0.7, 0.8, 0.9}, n ≤ 12 (e212_W_law; INFERENCE for limits)

| θ | A₂ | Q₁₂ | R₁₂ | R₂ | R₁₂ − R₂ | E₁₂/E₁₁ | ∫P dσ₁₁ | 1/A₂ |
|---|---|---|---|---|---|---|---|---|
| 0.6 | 0.750 | 2.37968 (still rising) | 0.601497 | 0.658642 | −0.0571 | 0.7463 | 0.9950 | 1.333 |
| 0.7 | 0.529 | 1.742925 | 0.820229 | 0.854992 | −0.0348 | 0.5202 | 0.9827 | 1.889 |
| 0.8 | 0.333 | 1.575765 | 1.050510 | 1.062133 | −0.0116 | 0.3255 | 0.9765 | 3.000 |
| 0.9 | 0.158 | 1.515587 | 1.276284 | 1.277758 | −0.0015 | 0.1560 | 0.9879 | 6.333 |

**Decomposition by the depth of first difference** (prefix splitting, D3′).
- Q_n = A₂^n + Σ_{j<n} A₂^j R_{n−j}. This is summable iff R is bounded, and R_n is monotone decreasing at every θ ≥ 0.6 (table above).
- At θ = ½, R_n settles near 0.466, which is Pratiher's linear growth.

**Decomposition by the dilation d** (R_n = A₂ Σ_{d≠0 even} θ^{|d|} K_{n−1}(d), K symmetric in d).
- K_{n−1}(d) is almost exactly its **mod-9 baseline** K₁(d): 3(p_e² + p_o²) for d ≡ 0 (mod 6), and 3p_ep_o otherwise. Departures appear only at d with v₃(d) ≥ 2.
- At θ = 0.7, n = 12, normalized by Q₁₁ = 1.7429:

| d | contribution to R | K(d) | K(d)/Q₁₁ | baseline K₁(d) |
|---|---|---|---|---|
| ±2 | 0.353 | 0.680 | 0.39 | 0.727 |
| ±4 | 0.178 | 0.701 | 0.40 | 0.727 |
| ±6 | 0.184 | 1.479 | 0.85 | 1.547 |
| ±8 | 0.048 | 0.793 | 0.45 | 0.727 |
| ±18 | 0.003 | 1.658 | 0.95 | (level-2 baseline) |

- So R_n ≈ R₂ (the mod-9 forced part, A₂ Σ θ^{|d|} K₁(d) = R₂) up to 0.1–9.5% (table). The genuinely fine-scale off-diagonal sector is small and negative.

**Decomposition by multiplicative level k** (§2): E_{k+1}/E_k = A₂ ∫P_{θ²} dσ_k.

| θ | ∫P dσ_k at k = 1, 3, 5, 7, 9, 11 | σ₁₁(g > 1) |
|---|---|---|
| 0.6 | 0.58, 0.92, 0.96, 0.98, 0.99, 0.995 | 0.266 |
| 0.7 | 0.44, 0.76, 0.91, 0.95, 0.97, 0.983 | 0.168 |
| 0.8 | 0.29, 0.54, 0.88, 0.92, 0.95, 0.976 | 0.102 |
| 0.9 | 0.14, 0.25, 0.78, 0.95, 0.98, 0.988 | 0.047 |

The last column is the mass in the window where A₂P > 1; its uniform share is 0.27, 0.17, 0.10 and 0.05 respectively.

- **This is the summable decomposition: geometric with ratio → A₂.**
- σ₁₁ against uniform, in 18 t-bins: 0.97–1.05 at θ = 0.7. The shares in |t| < 0.002, 0.01, 0.03 and 0.1 match the character shares to within 10%.
- At θ = ½: ∫P dσ_k ∈ [0.9985, 1.0057] for k = 3..7, i.e. equidistributed. Then E_k → 0.466, which is Q_n ~ 0.466n.

## 2. The multiplicative picture (PROVED; validated)

**W2.1 (log coordinates).**
- Units mod 3^n form a cyclic group of order M = 2·3^{n−1}, generated by 2.
- Let λ_n(i) := P(Y ≡ 2^i mod 3^n). Since Y = 2^{−a}W with a ⊥ W = 1 + 3Y′:

  λ_n = γ_n ⊛ Z_*λ_{n−1},

  where γ_n is the law of −a mod M (Geom smoothing in the cyclic order) and Z: i′ ↦ log₂(1 + 3·2^{i′}) is an injective Zech-type relabelling.
- *Proof:* log₂ Y = −a + log₂ W, with a independent of W. ∎

**W2.2 (spectral identity).**
- For a character η of (1+3Z)/(1+3^{k+1}Z) of exact order 3^k (level k), put W^(η) := E η(W), and let t_η ∈ R/Z be defined by η(4) = e(t_η).
- Let S_k := Σ_{η level k} |W^(η)|² δ_{t_η}. Its mass is E_k.
- Put g(t) := A₂·P_{θ²}(t) = A₂(1−θ⁴)/|1 − θ²e(t)|².
- Then **for k ≥ 1: E_{k+1} = ∫ g dS_k**, Q₁ = g(0), and so Q_n = Q₁ + Σ_{k=1}^{n−1} A₂ ∫P_{θ²} dS_k.

*Proof.*
1. Plancherel on (Z/3^m)^× (Y is a unit) gives Q_m = (3/2) Σ_{χ mod 3^m} |E χ(Y)|² for m ≥ 1.
2. Y = 2^{−a}W gives E χ(Y) = γ^(χ(2))·W^(χ|_{1+3Z}), where γ^(ω) = Σ_a p_a ω^{−a} and |γ^(ω)|² = (1−θ)²/|1 − θω|².
3. χ has conductor exactly 3^{k+1} (k ≥ 1) iff η = χ|_{1+3Z} has level k. Each η has the two lifts χ and χε, with χ(2) = ±ω and ω² = η(4).
4. So E_{k+1} = Σ_η (3/2)(|γ^(ω)|² + |γ^(−ω)|²)|W^(η)|². The bracket equals 3(1−θ)²(1+θ²)/|1 − θ²η(4)|² = g(t_η).
5. The level-k mass of S is Q_k − Q_{k−1}, by Plancherel on (1+3Z)/(1+3^{k+1}Z), since W mod 3^{k+1} ↔ Y mod 3^k. ∎

**Corollary (PROVED).**
- For θ > ½: if there are k₀ and λ < 1 with A₂ ∫P_{θ²} dσ_k ≤ λ for all k ≥ k₀ (σ_k := S_k/E_k), then sup Q_n ≤ Q_{k₀} + E_{k₀}/(1−λ) < ∞.
- Since ∫P_{θ²} dt = 1, the hypothesis asks only that σ_k not over-weight the archimedean window around t = 0 by the factor 1/A₂.
- Remark: ∫(P_{θ²} − 1) dS_k = Σ_{e≠0} θ^{2|e|} Ŝ_k(e), and K_{n−1}(2e) = Σ_{k<n} Ŝ_k(e). So this identity is the level-resolved form of R_n = A₂Σθ^{|d|}K(d), and of A's §4.2.

**W2.3 (the level operator).**
- Coordinates: s = log₄ W, and x = 3^{k/2}·h on Z/3^k (Euclidean).
- Define T_k := √3 · Push ∘ Smooth ∘ Even:
  - Even places x on the even residues of Z/2·3^k;
  - Smooth convolves with the law of a;
  - Push relabels by y ↦ 1 + 3y into Z/3^{k+1}.
- PROVED:
  - (a) ‖T_k x‖² = ⟨x, G_k x⟩, with G_k the Fourier multiplier g. This is the computation in W2.2, done for arbitrary x.
  - (b) T_k maps level-exactly-k to level-exactly-(k+1). Pushforwards by affine maps with unit slope send 3^{k−1}-coset-mean-zero functions to 3^k-coset-mean-zero ones.
  - (c) The level-(k+1) component of the law of W is T_k applied to the level-k component, because μ = Pμ and P raises levels by exactly one.
- So **W^_{k+1} = T_k W^_k exactly**: a linear, level-raising cocycle, and Q_n − Q₁ = Σ_{k≥1} ‖W^_k‖_g².

## 3. The closed-form one-step bound (PROVED) and why no θ₀ comes from it

**W3.** For k ≥ 2, E_{k+1} ≤ λ₁(θ)·E_k, where

  λ₁(θ) = A₂·[1 + (2θ/(1+θ²))·S₁ + 2S₃],  S₃ = θ⁶/(1−θ⁶),  S₁ = θ²/(1−θ²) − S₃.

*Proof.*
- Let h be the level-k component of the density of W (k ≥ 2). Then h = D_k − D_{k−1}, where D_j is the density at resolution 3^{j+1} ≥ 9.
- (1) **Support.** W ∈ 1 + 3Z_3^×, so h vanishes on 1 + 9Z. On the classes C₄ = 4 + 9Z and C₇ = 7 + 9Z, multiplication by 4^e with 3 ∤ e sends C₄ → C₇ → C₁ (e ≡ 1 mod 3) or C₇ → C₄ → C₁ (e ≡ 2 mod 3).
  - Hence σ^_k(e) = ⟨h, h∘M_{4^e}⟩/‖h‖² satisfies |σ^_k(e)| ≤ ‖h1_{C₄}‖‖h1_{C₇}‖/‖h‖².
- (2) **Relation.** P(Y ≡ y) = θ·P(Y ≡ 2y) for y ≡ 1 mod 3, at every resolution. The reason: y ≡ 1 forces a even ≥ 2, and p_{b+1} = θp_b.
  - On W-side this reads D_j(W) = θ·D_j(2W − 1) on C₄, where W ↦ 2W − 1 is a measure-preserving bijection C₄ → C₇.
  - So ‖h1_{C₄}‖ = θ‖h1_{C₇}‖, and the product in (1) is θ/(1+θ²).
- (3) |σ^_k(e)| ≤ 1 for 3 | e.
- (4) Then ∫P_{θ²} dσ_k = Σ_e θ^{2|e|} σ^_k(e) ≤ 1 + 2(θ/(1+θ²))S₁ + 2S₃. Apply W2.2. ∎

**Values (e212_W_apriori):**

| θ | 0.5 | 0.6 | 0.7 | 0.8 | 0.9 | 0.95 | 0.99 |
|---|---|---|---|---|---|---|---|
| λ₁ | 9/7 | 1.1633 | 1.0822 | 1.0328 | 1.0074 | 1.00175 | 1.000067 |

- (λ₁ − 1)/(1−θ)² → 2/3 as θ → 1. So **λ₁ > 1 for every θ < 1**.
- Consequences:
  - Q_n ≤ C·λ₁(θ)^n, which improves the Cauchy–Schwarz rate r(θ) = 3(1+θ²)/(1+θ)² ∈ (1.5, 1.67).
  - dim₂ μ_θ ≥ 1 − log₃ λ₁(θ). This is weaker than the e103 certificates at θ = 0.6 and 0.8, but closed-form for all θ.
- **The bound is essentially sharp for one-step arguments.** The exact worst case over Range(T_k) (§4.2) reaches 1.12 at θ = 0.6, k = 10, against λ₁ = 1.163. All computed Λ_{k,1} are ≤ λ₁.

## 4. The three ideas, evaluated

### 4.1 (iii) Self-improving inequalities: PROVED obstruction (W4)

**Claim.** R_j ≥ (1−A₂)Q_j ≥ (1−A₂)Q₁ > 1 − A₂ for every j ≥ 1. This uses Q_{j−1} ≤ Q_j (conditional Jensen) and Q₁ = r(θ) > 1.

**The natural self-improvement.** Expand K_{n−1}(y_d) j steps along the pair operator 𝓛 and apply Cauchy–Schwarz at the end states:
- either K ≤ Q, or the centered form |K − K_L| ≤ Q − Q_L;
- this gives R_n ≤ R_{j+1+L} + R_{j+1}·(sup_{m<n} Q_m − Q_L).

**Why it cannot close.** Closing needs the coefficient R_{j+1} < 1 − A₂, which the claim forbids for every j, L and θ. So "α < 1 − A₂" is unreachable by any "path weight × sup over end states" bound. Some decorrelation between end states is required.

### 4.2 (i) Lyapunov / supermartingale functions

**Positive cone.**
- On the full state space Z₃^× × Z₃, 𝓛* preserves Haar. So a bounded V ≥ 1 with 𝓛V ≤ V must satisfy 𝓛V = V a.e.
- On the countable orbit of (1, 0) (rational states 2^e, β ∈ Z[1/2]), V := sup_m K_m is a supersolution iff the claim holds. That is a tautology, not a reduction.
- Cell-constant certificates have ρ_j ≥ 1 (l2_endpoint_note §4).

**Quadratic, in the multiplicative Fourier basis.** By W2.3, a Lyapunov function contracting uniformly would need sup_k Λ_{k,m} < 1 for some m, where

  Λ_{k,m} := sup_x ‖T_{k+m}⋯T_k x‖²/‖T_k x‖² = sup over level-k states of E_{k+m+1}/E_{k+1}.

Worst-case growth (e212_W_opnorm, Lanczos on T_{k+m}⋯T_k G_k^{−1/2}; INFERENCE):

| θ | Λ_{k,1}, k = 2, 4, 6, 8, 10 | Λ_{k,2}, k = 2, 5, 7, 9 |
|---|---|---|
| 0.6 | 1.003, 1.078, 1.092, 1.114, **1.120** | 0.864, 0.984, **1.054**, **1.106** |
| 0.7 | 0.80, 0.94, 0.968, 0.993, **1.002** | 0.49, 0.66, 0.75, 0.83 |
| 0.8 | 0.58, 0.81, 0.85, 0.87, 0.889 | 0.22, 0.39, 0.46, 0.57 |
| 0.9 | 0.28, 0.67, 0.71, 0.74, 0.770 | 0.06, 0.15, 0.18, 0.27 |

At θ = 0.7, Λ_{k,3} = 0.45, 0.51, 0.57, 0.63 at k = 5..8, rising by about 0.06 per level.

**What the table shows.**
- Every column increases with k. Λ_{k,1} is bounded by λ₁ (W3) and appears to approach it.
- The k-growth is delayed when 1/(1−θ) is large.

**Anatomy of the extremal vector** (e212_W_eigvec, θ = 0.7, k = 8):
- 61% of its spectral mass sits where g > 1, against 17% for a uniform spectrum.
- It is smooth in s: the autocorrelation at shift 3 is 0.79.
- It is physically spread (participation 0.21).
- Its class masses are C₇ : C₄ = 1 : θ², as forced by W3(2).

**Heuristic (DRAFT).**
- Such a vector needs h|_{C₇} and h|_{C₇}∘(2W − 1) both multiplicatively smooth. Combining V ↦ 64V and V ↦ 64V + 63 generates the translations by 9Z₃.
- So smoothness is possible only up to scale ≍ k. Once k ≳ log-scale of 1/(1−θ), smooth vectors fit inside the bad window |t| ≲ c(1−θ).
- This explains the slow rise of Λ_{k,m} to a limit ≥ 1.

**Conclusion (INFERENCE).** No norm-equivalent Lyapunov function, quadratic or not, contracts uniformly in the level. The decay E_{k+1}/E_k → A₂ is not a property of the cocycle T_k on all vectors. **The θ₀ asked for in (i) does not exist for this family.**

### 4.3 (ii) Finite-state / low-height reduction

- **Truncation in d is free (PROVED, trivial):** A₂Σ_{|d|>D} θ^{|d|} K(d) ≤ 2A₂θ^{D+2}/(1−θ²)·Q_{n−1}.
- **The obstruction is per relation.** K_{n−1}(2e) = Σ_{k<n} Ŝ_k(e) is a sum over all multiplicative levels. A bound K(d) ≤ c_d Q + C with Σθ^{|d|}c_d < (1−A₂)/A₂ is equivalent to the spectral statement of §2. So the reduction to finitely many low-height relations Z′ = 2^d Z + c gives no new handle.
- **Self-loop modes are harmless for θ > ½.** By lq_3adic §11.5 Lemma A, every non-diagonal state has self-loop weight ≤ 3p₁² = 3(1−θ)² < 3/4.
- **Numerically R_n ≈ R₂** to 0.1–9.5% (§1). The off-diagonal is the mod-9 forced part plus a small, negative fine-scale correction.

## 5. What does contract: spectral mixing of reachable subspaces (INFERENCE + CONJ)

Let V_{ℓ,j} := T_{j−1}⋯T_ℓ(level-ℓ space). Its dimension is 2·3^{ℓ−1} for every j, and it contains the true W^_j. Put

  ρ_{ℓ,j} := sup_{v ∈ V_{ℓ,j}} ‖T_j v‖²/‖v‖².

Exact Gram-matrix computation (e212_W_reach):

| θ, ℓ | ρ_{ℓ,j}, j = ℓ+1 … 10 | inf, j = 10 | A₂ |
|---|---|---|---|
| 0.55, 3 | 1.146, 1.033, 0.975, 0.942, 0.924, 0.909, 0.900 | 0.772 | 0.871 |
| 0.6, 3 | 1.067, 0.929, 0.860, 0.823, 0.805, 0.788, 0.780 | 0.661 | 0.750 |
| 0.6, 4 | 1.078, 0.936, 0.879, 0.847, 0.825, 0.812 | 0.629 | 0.750 |
| 0.7, 3 | 0.924, 0.748, 0.652, 0.603, 0.587, 0.564, 0.563 | 0.468 | 0.529 |
| 0.9, 3 | 0.562, 0.390, 0.251, 0.204, 0.185, 0.179, 0.168 | 0.144 | 0.158 |

- Both the sup and the inf over the whole reachable family converge to A₂, from above and from below. The true ratio lies in between.
- Low-level perturbations never become "smooth". The bad vectors of §4.2 are prepared at high levels and are unreachable from low ones.

**CONJ SM (spectral mixing).** For each ℓ ≥ 1 and θ > ½, ρ_{ℓ,j} → A₂ as j → ∞. Equivalently, all Lyapunov exponents of the cocycle (T_j) on V_{ℓ,•} equal ½ log A₂ in the energy norm.

**PROVED (trivial).** If limsup_j ρ_{ℓ,j} < 1 for one ℓ, then sup Q_n < ∞, since W^_j ∈ V_{ℓ,j}.

SM is uniform over a fixed finite-dimensional family, which is the reason it may be approachable. It is still an infinite-horizon statement and is not provable from finite data.

## 6. Pair-state (digit) form of the same wall

**W6 (propagation identity, PROVED; checked to 10 digits).** Let h_ℓ be the level-ℓ component of the density of μ. Let ρ_j be the irreducible pair-state measure on (Z/3^ℓ)^× × Z/3^ℓ:
- its weight is 3^j p_w p_{w′} over word pairs of length j with distinct first letters and O_j(w) ≡ O_j(w′) mod 3^j;
- the state is ψ = φ_{w′}^{−1}φ_w : z ↦ 2^{S′−S}z + 2^{S′}(O_j(w) − O_j(w′))/3^j, reduced mod 3^ℓ;
- its mass is R_j.

Then

  E_{ℓ+m} = A₂^m ‖h_ℓ‖² + Σ_{i<m} A₂^i ⟨ρ_{m−i}, C_{h_ℓ}⟩,  C_h(α,β) := 3^{−ℓ}Σ_z h(z)h(αz+β).

*Proof.*
- The level-(ℓ+m) component is P^m h_ℓ = Σ_{|w|=m} p_w (φ_w)_* h_ℓ.
- Balls φ_w(Z₃) coincide or are disjoint, according to whether the offsets collide mod 3^m.
- Substitute z = φ_w^{−1}y, and split the pairs by their common prefix. Pairs sharing a prefix v of length i carry weight A₂^i and the same ψ as their suffixes. ∎

**Remarks.**
- C_h has zero means on 3^{ℓ−1}-cosets in β. So only the β-nonuniform part of ρ_j contributes, and |⟨ρ_j, C_h⟩| ≤ ‖h_ℓ‖²·D_j, where D_j is the ℓ¹ β-discrepancy of ρ_j.
- **Honesty check.** At ℓ = 1, C_{h₁} = a − 1 exactly, where a(α,β) is the admissible next-letter weight. So ⟨ρ_j, C_{h₁}⟩ = R_{j+1} − R_j, and W6 is the recursion E_n = A₂E_{n−1} + ΔR_n restated. At ℓ = 2 the functionals are again shifted ΔR's (numerically identical).
- W6 is therefore a reformulation, not a reduction. What is finer is D_j, which controls 2·φ(3^ℓ)·3^{ℓ−1}-dimensional bias, not one functional.

**W6′ (PROVED, conditional).** If Σ_j D_j^{(ℓ)} < ∞ for some ℓ, then:
- sup Q_n ≤ Q_ℓ + ‖h_ℓ‖²(A₂/(1−A₂) + Σ_j D_j/(1−A₂)) for θ > ½;
- Q_n = O(n) at θ = ½.

D_j/R_j decays geometrically (e212_W_digit, ℓ = 1; INFERENCE):

| θ | ratio per step | value at j = 9 (θ = 0.9: j = 8) |
|---|---|---|
| 0.5 | ≈ 0.75 | 0.053 |
| 0.6 | ≈ 0.50 | 1.6·10⁻³ |
| 0.7 | ≈ 0.36 (also for ℓ = 2) | — |
| 0.9 | ≲ 0.1 | 8·10⁻¹⁰ |

In words, H(ℓ) says: conditional on an irreducible collision mod 3^j, the next ℓ digits of the offset difference, jointly with 2^{S′−S} mod 3^ℓ, are equidistributed up to exponentially small error. That is a Tao-type fine-scale mixing statement for colliding pairs of Syracuse offsets. Route K's Fourier decay would be the natural tool; I did not attempt it.

## 7. The precise wall

> **(W)** For θ ∈ (½, 1): limsup_{k→∞} ∫ P_{θ²}(t) dσ_k(t) < 1/A₂(θ) = (1+θ)/(3(1−θ)).
>
> Here σ_k is the normalized level-k multiplicative spectral measure of W = 1 + 3Y: the mass of |E η(W)|² at t_η, with η(4) = e(t_η) and η of exact order 3^k.

- By W2.2, (W) implies sup Q_n < ∞. It is equivalent to eventual geometric decay of E_k.
- Numerically the left side is 0.98–0.995 at k = 11. So (W) holds with a factor 1.3 to 6.4 to spare.

**The exact inequality that fails.**
- Every bound on E_{k+1}/E_k that uses only constraints valid on all of Range(T_k) fails. These include the support of W, the relation ν(y) = θν(2y), positivity of g, and Cauchy–Schwarz on relation states.
- Such a bound is at best Rayleigh(G_{k+1}, u) ≤ λ for all u ∈ Range(T_k). That supremum is ≥ 1 already at θ = 0.6 (k ≥ 2) and θ = 0.7 (k = 10). Its closed-form envelope λ₁(θ) = 1 + (2/3)(1−θ)² + O((1−θ)³) exceeds 1 for every θ < 1.

**θ-range where the best argument works.**
- *Proved:* contraction nowhere. Exponential growth at rate λ₁(θ) everywhere, with λ₁ → 1 as θ → 1.
- *Numerically* (finite k only): worst-case contraction for θ ≥ 0.8 up to k = 10, and for θ ≥ 0.55 on reachable subspaces from level 3.

**Sufficient conditions closer to the mechanism:** SM(ℓ) (§5) and H(ℓ) (§6).

## 8. Reusable lemmas

| label | statement | status |
|---|---|---|
| W2.1 | log-coordinate form λ_n = γ ⊛ Z_*λ_{n−1} (Geom smoothing ∘ Zech relabelling) | PROVED |
| W2.2 | E_{k+1} = A₂∫P_{θ²} dS_k (k ≥ 1); Q_n = Q₁ + Σ_k A₂∫P dS_k; criterion limsup ∫P dσ_k < 1/A₂ ⇒ L² | PROVED, validated |
| W2.3 | level cocycle W^_{k+1} = T_k W^_k, ‖T_k x‖² = ⟨x, G_k x⟩, T_k raises level by exactly 1 | PROVED, validated |
| W3 | E_{k+1} ≤ λ₁(θ)E_k (k ≥ 2), λ₁ explicit, λ₁ > 1 ∀θ < 1; dim₂ μ_θ ≥ 1 − log₃ λ₁ | PROVED |
| W3(2) | P(Y ≡ y) = θ·P(Y ≡ 2y) for y ≡ 1 mod 3, all resolutions | PROVED |
| W4 | R_j ≥ (1−A₂)Q_j; the j-step end-state Cauchy–Schwarz self-improvement never closes | PROVED |
| W6 | E_{ℓ+m} = A₂^m‖h_ℓ‖² + Σ A₂^i⟨ρ_{m−i}, C_{h_ℓ}⟩; at ℓ = 1 it equals the recursion | PROVED, validated |
| W6′ | Σ_j D_j^{(ℓ)} < ∞ ⇒ L² density (θ > ½), and Q_n = O(n) at θ = ½ | PROVED (conditional) |
| Λ | worst-case Λ_{k,m} rises with k; > 1 at θ = 0.6 (m = 1, 2) and θ = 0.7 (m = 1) | INFERENCE |
| SM | reachable-subspace growth ρ_{ℓ,j} → A₂ (sup and inf) | CONJ (numerics ℓ = 3, 4, j ≤ 10) |
| (W) | limsup ∫P_{θ²} dσ_k < 1/A₂ | OPEN (the wall); INFERENCE: holds with value ≈ 1 |

## 9. Files

- This file.
- Scripts `experiments/e212_W_law.py`, `e212_W_opnorm.py`, `e212_W_eigvec.py`, `e212_W_reach.py`, `e212_W_digit.py` and `e212_W_apriori.py`.
- No other file was edited.
