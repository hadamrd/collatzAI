# 5. The geometry of L²

This chapter follows `paper/l2_geometry.md`, the core note on the L² geometry of the measures μ_g. It covers the Poisson identity, what the identity explains, a solvable random-phase model, the layer tower, and the layer-equidistribution conjectures. It also records which of those conjectures died, and why.

Nothing here proves the Collatz conjecture. Everything is about the L² collision energy Q_n of a 3-adic random variable (l2_geometry §1).

Section pointers like (§6.1) refer to `paper/l2_geometry.md` unless another file is named. Labels are copied from the source; where the source later corrected itself, the correction is stated.

## 5.1 Notation

| symbol | meaning | source |
|---|---|---|
| Y | Y = g^{−a}(1+3Y′), letters P(a) = (1−θ)θ^{a−1}, g ≡ 2 mod 3 | §1 |
| W | 1+3Y ∈ 1+3Z₃, the multiplicative coordinate | §1 |
| κ | law of the discrete log (base 4) of 1+3Y′ mod 3^n, a measure on Z/N, N = 3^{n−1} | §1 |
| ℓ | log₄(g²) mod N | §1 |
| r | θ², the Poisson radius | §1, §7.1 |
| A₂ | 3(1−θ)/(1+θ); A₂ < 1 iff θ > ½ | §1, §2 |
| ρ₀ | (1+θ²)/(1+θ)², equal to 5/9 at θ = ½ | §2 |
| δ_k | Q_k − Q_{k−1}, the layer increment | §6.1 |
| λ_k | δ_{k+1}/δ_k, the layer Rayleigh quotient | §6.1 |
| M̄_k | mean of W_θ over primitive 3^k-th roots of unity | §3 |
| shell s | s = v₃(g+1) | §8 |

## 5.2 The Poisson identity

The central identity writes Q_n as a weighted spectral sum (§1).

```latex
Q_n(g) \;=\; \sum_{\xi \bmod N} W_\theta\!\big(e(\xi\ell/N)\big)\,\big|\hat\kappa(\xi)\big|^2,
\qquad
W_\theta(z) \;=\; A_2\,\frac{1-\theta^4}{|1-\theta^2 z|^2},
\qquad
\sum_\xi |\hat\kappa(\xi)|^2 = Q_{n-1}.
```

So W_θ is A₂ times the Poisson kernel of radius θ² (§1).

**Why it holds.** Two letter branches a and b differ by multiplication by g^{b−a}. They are disjoint unless b − a is even (§1). The even-difference pair weight is (§1):

```latex
K(2c) \;=\; \sum_a P_a P_{a+2|c|} \;=\; \frac{1-\theta}{1+\theta}\,\theta^{2|c|}.
```

The cross term at difference 2c is the autocorrelation of κ at lag cℓ. Plancherel and a geometric series over c ∈ Z then give the closed form (§1).

**Status: LEAN.** The theorem is `BetPoisson.QgInf_poisson`, for g ≡ 2 mod 3, 0 ≤ θ < 1 and infinite geometric letters (§1). In Lean the level is shifted by one: the statement is about Q_{n+1} with N = 3^n (§1). Companion lemmas are `parseval_kap` (Σ_ξ|κ̂(ξ)|² = Q_n) and `W_eq` (the A₂·Poisson form) (§1). The Lean scope is g a natural number at a fixed level (BetPoisson.lean docstring).

**Checks (VERIFIED, e260).** The error is at most 2e−14 (§1). Cases: g = 2, 8, 26, 531440 (shells 1, 2, 3, 12) and g = 5, at θ = ½ and 0.6, n ≤ 8 (§1). The wrong variant with radius θ instead of θ² fails: 5.95 against 4.93 (§1). The increments of Q_n(2) at θ = ½ are 0.466, matching Pratiher's c_k ≈ 0.47k (§1).

**Prior art.** The identity generalizes the g = 2 ladder identity and the lag-j autocorrelation on ⟨4⟩ to all g (§1). The local grep found only generic finite DFT Parseval in El Jaouhari's repository, and only the g = 2 recursion in Pratiher. The recorded result is "prior-art grep: none (local); found generic Parseval to reuse" (§8.6). An external literature check is listed as pending (§8.6).

**Resolvent form (PROVED, paper; VERIFIED 8.9e−16, e272).** Without Fourier analysis, the same identity reads (§7.10):

```latex
\frac{Q_{n+1}}{Q_n} \;=\; 3(1-\theta)^2(1+\theta^2)\,
\frac{\big\|(I-\theta^2 U_g)^{-1} f_n\big\|^2}{\|f_n\|^2}.
```

Here f_n is the law of Y mod 3^n, and U_g is the unitary permutation f ↦ f∘T with T(y) = (g²(3y+1) mod 3^{n+1} − 1)/3 (§7.10, corrected typo). The Lean route went through `BetTwistPerm`, `BetPythagoras`, `BetGeomRes` and `BetGeomResInf.QgInf_geom_resolvent`, all LEAN (§7.11). The identification O_∞ = (1−θ)(I−θ²U_g)^{−1}f_n is a one-line Neumann-series step that is not stated in Lean (INFERENCE-level bookkeeping, §7.11).

## 5.3 Readings of the identity

These are direct consequences, labelled PROVED in the source (§2, §7.1, §7.10, §7.11).

| reading | statement | source |
|---|---|---|
| Haar mean | the Haar mean of W_θ is A₂, which is < 1 iff θ > ½ | §2 |
| peak | W_θ(1) = 3ρ₀ = 3(1+θ²)/(1+θ)², i.e. 5/3 at ½ | §2 |
| barrier g = −1 | ℓ = 0, every phase is trivial, Q_n = 3ρ₀·Q_{n−1} exactly; VERIFIED at g = 3¹²−1 | §2 |
| shell s | v₃(ℓ) = s−1, so the first s−1 levels grow by 5/3 at ½; VERIFIED for s = 2, 3, 12 | §2 |
| angles | odd letter differences are exactly orthogonal; only even differences 2c carry angles, with weight (A₂/3)θ^{2\|c\|} | §7.1 |
| spectral monotonicity | Q_{n+1}/Q_n = A₂∫P_{θ²}dμ_n, so ∫P_{θ²}dμ_n ≥ 1/A₂ at every level; f_n is never spectrally Haar-generic for θ > ½ | §7.11 |
| equality case | the upper Harnack bound is attained iff U_g f_n = f_n, which holds on the coset g² ≡ 1 mod 3^{n+1} (the `QgInf_barrier` hypothesis), containing the barrier g = −1 | §7.10 |

The source summarizes where the difficulty sits. It is in how the spectral measure of κ_g places its mass against the archimedean positions of the phases ξℓ(g)/N (§2).

The resolvent reading says the same thing in operator language. Growth above 1 means f_n is nearly g²-invariant. Lemma D says that for almost every g the level laws do not stay correlated with their own g²-twist (§7.10).

## 5.4 The random-phase model

Replace ℓ by an independent uniform unit. The recursion then closes, because the mass at frequency order exactly k is Q_k − Q_{k−1} (§3). Label: PROVED algebra; VERIFIED against exact shell-1 means (§3).

```latex
\bar M_k = \tfrac12\,(3m_k - m_{k-1}),\qquad
m_k = A_2\,\frac{1+r^{3^k}}{1-r^{3^k}},\qquad
\delta_{n+1} = \bar M_n\,\delta_n,\qquad \delta_1 = 3\rho_0 - 1 .
```

M̄_k tends to A₂ superexponentially (§3). **So the model's Q is bounded iff θ > ½: it has the sharp threshold** (§3).

At θ = ½ the model grows linearly with slope (2/3)·Π M̄_k = 0.468636 (§3). It gives D₈ = 4.955 against Q₈(2) = 4.932, and D₁₆ = 8.704 against Pratiher's c₁₆ = 8.684948 (§3).

Exact shell-1 means over all g mod 3^n (e261, exhaustive) against the model (§3):

| θ | n | E_shell1 Q_n | model D_n | gap |
|---|---|---|---|---|
| ½ | 5 / 6 / 7 | 3.5513 / 4.0214 / 4.4914 | 3.5488 / 4.0174 / 4.4860 | +0.0025 / +0.0040 / +0.0054 |
| 0.6 | 5 / 6 / 7 | 2.2860 / 2.3653 / 2.4248 | 2.2833 / 2.3616 / 2.4203 | +0.0027 / +0.0037 / +0.0045 |

The agreement with the true shell mean is VERIFIED to n = 7, within 0.15 % (§5). Deeper shells use a shell-s version of the model; it is exact through level s+2 and within 0.15 % at level 7 on every shell (§8.4). The model's agreement with the mean is not a bound: the sharp averaged threshold is not claimed (§5).

## 5.5 The coupling obstruction

Define coupling_n(g) as the spectral average with the true ℓ(g) minus the uniform-phase average (§4). Label: VERIFIED data; INFERENCE reading (§4).

- The shell-1 mean coupling is ≈ 0: |mean| ≤ 0.001 for n = 5..7 and θ = ½, 0.51, 0.6 (§4).
- Per g it ranges over roughly −0.03..+0.08 (§4).
- **Its correlation with the past mass is 0.97–1.00** (§4).

The source reads this as positive feedback: cosets that already have large Q get positive coupling (§4, INFERENCE). Lemma D is equivalent to the feedback not winning on a set of positive measure (§4).

The per-shell table uses the normalized statistic, correlation with Q_{n−1} (e266) (§8.2):

| shell | n = 4 | 5 | 6 | 7 | θ |
|---|---|---|---|---|---|
| 1 | 0.795 | 0.913 | 0.950 | 0.970 | ½ |
| 1 | 0.799 | 0.918 | 0.955 | 0.973 | 0.51 |
| 2 | — | 0.79 | 0.89 | 0.94 | ½ |
| 3 | — | — | 0.82 | 0.91 | ½ |

The coupling is a mean-zero term aligned with the past mass: a variance channel, not a drift (§8.2). The top cosets form nested chains 68 → 311 → 1769 with coupling 0.044 → 0.050 → 0.055 at θ = 0.6; no small rational point matches (§4).

## 5.6 Layer geometry

### 5.6.1 Orthogonal tower and product law

The 3-adic subgroup tower splits the density vector into orthogonal layers v_k, with Q = Σ‖v_k‖² (§6.1). Layer k depends only on g mod 3^k; its phases depend only on g mod 3^{k+1} (§6.1). Hence (§6.1):

```latex
\delta_{k+1}(g) = \lambda_k(g)\,\delta_k(g),\qquad
\lambda_k(g) = \frac{\langle v_k,\,W(U_\ell)\,v_k\rangle}{\|v_k\|^2},\qquad
Q_n(g) = Q_1 + \delta_1 \sum_j \prod_{1\le k<j} \lambda_k(g).
```

Label in the note: PROVED (paper); VERIFIED with error 7.5e−14 on all 729 g ≡ 2 mod 3 mod 3⁷, θ = ½ and 0.51 (§6.1). The Fourier form is now LEAN: `BetLayerFourier.layer_parseval` gives the layer Parseval, and `BetLayerPoisson.layer_quotient` gives λ as a W_θ-average over 3 ∤ k (BetLayerPoisson.lean, BetLayerFourier.lean). The Lean statements hold at a fixed level and assume δ ≠ 0 where needed (BetLayerPoisson.lean docstring).

In resolvent coordinates the new layer is h_{n+1}, with δ_{n+1} = 3^{n+1}‖h_{n+1}‖² (§7.12; LEAN `BetLayerProduct.delta_layer`). λ is then a Rayleigh quotient of the resolvent on the new layer alone (§7.12, BetLayerProduct.lean).

### 5.6.2 Harnack band

Every λ_k is A₂ times a positive harmonic function at θ², normalized at 0 (Herglotz). Hence (§6.2, PROVED):

```latex
\frac{3(1-\theta)^2}{1+\theta^2} \;\le\; \lambda_k \;\le\; \frac{3(1+\theta^2)}{(1+\theta)^2}.
```

This is 0.6 ≤ λ ≤ 5/3 at θ = ½. The top is attained by the g ≡ −1 coset (§6.2, VERIFIED).

**Shell-1 sharpening (§6.2).** In shell 1, κ is supported on j ≢ 0 mod 3 (PROVED). A 2×2 Bloch symbol then gives 0.714 ≤ λ ≤ 1.349 at θ = ½. The upper bound is PROVED (paper) for the unprojected quotient; the lower bound is VERIFIED numerically only (§6.2). It does not by itself bound Q, since the upper constant is > 1 for every θ < 1 (§6.2).

### 5.6.3 First-moment criterion

**PROVED (paper).** If Σ_k E_g|λ_k(g) − M̄_k| < ∞, then for θ > ½, Q_n(g) is bounded for almost every g (§6.3). The proof is monotone convergence plus λ, M̄ ≥ W_min > 0 (§6.3). This would be the L² content of Lemma D, with no feedback issue (§6.3).

### 5.6.4 Digit martingale

The top digit of g leaves the layer-k spectrum fixed and rotates its phases by cube roots of unity (§6.4, PROVED paper). So only lags ≡ 0 mod 3 are predictable:

```latex
\mathbb E\big[\lambda_k \,\big|\, g \bmod 3^k\big] \;=\; A_2 \sum_{3\mid c} \theta^{2|c|}\,\hat\sigma_k(c).
```

The predictable part X_k is small (≈ 0.032 at ½ numerically; the corrected bound of §6.6 gives 0.0476 at k = 2, attained at the g ≡ −1 coset). The remainder is a bounded martingale difference (§6.4, §6.6). The uniform bound on X_k alone gives θ > 0.51365, the same threshold as the one-step bound λ₁ (CORRECTION in §6.4: the earlier "0.512" froze X at its θ = ½ value), worse than Theorem A.

### 5.6.5 Cascade picture

**INFERENCE.** Q is a multiplicative cascade on the boundary of the 3-regular coset tree, with edge weights λ_k (§6.5). The mean (Theorem A) is the annealed quantity log E λ. Lemma D is the quenched quantity E log λ (§6.5). Jensen makes quenched < annealed. This would explain why the a.e. threshold can be ½ while Theorem A's mean method stops at 0.504 (§6.5).

The measured median per-g mean of log λ₁..₆ is −0.037 at ½ and −0.066 at 0.51; log A₂ = −0.027 (§6.5).

| tool | result (§6 toolkit table) |
|---|---|
| Hilbert / Pythagoras / Rayleigh | product law (PROVED + VERIFIED) |
| Herglotz + Harnack | sharp a-priori band (PROVED) |
| Weyl / Koksma–Hlawka | LE ⟺ layer spectra equidistribute against W (reformulation) |
| Doob / Azuma / Jensen | only the lag-3 predictable part matters a.s. (PROVED) |
| cascades | annealed/quenched explanation (INFERENCE) |
| Baire / multifractal | G_δ (PROVED); bad-branch tree (INFERENCE; see 5.9) |

## 5.7 The archimedean spectral measure σ_g

Layer k of κ sits at frequencies with atoms at e(uℓ/3^k), independent of n (§7.2). Define the positive atomic measure on R/Z (§7.2, PROVED paper):

```latex
\sigma_g \;=\; \sum_{k\ge 0}\ \sum_{3\nmid u \bmod 3^k} |\hat\kappa_k(u)|^2\,\delta_{e(u\ell/3^k)},
\qquad
Q_n = A_2 \int P_{\theta^2}\, d\sigma_n,\qquad \sigma_n(\mathbb R/\mathbb Z) = Q_{n-1}.
```

Here σ_n is the truncation to k < n (§7.2). Two consequences follow (§7.2):

- **sup Q < ∞ ⟺ σ_g is finite.**
- In that case ∫(A₂P_{θ²} − 1) dσ_g = 0 (a balance law, by monotone convergence).

Where σ_g's mass sits classifies the cases: all at the point 1 for g = −1; equidistributed high layers in the random-phase model; atoms crowding toward 0 on the exceptional tree (§7.2).

g acts on frequencies by dilation ξ ↦ ℓξ, not by rotation (§7.2). For every unit ℓ the multiset {uℓ/3^k} is exactly equidistributed, so no Diophantine condition on ℓ alone exists (§7.2). The small divisors come from the correlation between ℓ and κ_g, a self-referential cocycle (§7.2, INFERENCE). The ×2×3 analogy is SPECULATION (§7.2), and was raised earlier in the log (§7.9).

**Depth picture (§7.3).** Q_n/A₂ is the Poisson integral of σ_n at θ². Raising θ sharpens the kernel onto the resonance at 1. Since σ_g also depends on θ, this is a guiding picture only (§7.3).

**Why L² closes and L⁴ does not (§7.4).** On (Z/3^{k+1})^*, multiplication by g^{−a} is a translation, so for every character χ (PROVED factorization; VERIFIED ≤ 1e−14):

```latex
\hat\nu_{k+1}(\chi) = S_\theta(\chi(g))\cdot \hat\kappa_k\big(\chi|_{1+3\mathbb Z}\big),
\qquad S_\theta(z)=\sum_a P_a \bar z^{\,a}.
```

p = 2 closes because ℓ² is invariant under y ↦ log(1+3y) (Plancherel on both sides) (§7.4). p = 4 does not close; this is an observation, not a theorem that no closure exists (§7.4). The INFERENCE reading: LE is an L⁴, sum-product-type statement about 1+3Y seen through multiplicative characters (§7.4).

## 5.8 Layer equidistribution: LE and its variants

### 5.8.1 CONJ LE and its data

**CONJ (Layer Equidistribution, LE):** E|λ_k − M̄_k| ≤ C·β^k with β < 1 (§6.3). LE implies the sharp a.e. L² theorem for all θ > ½, through the first-moment criterion (§6.3).

E|λ_k − M̄_k| at θ = ½, exhaustive (VERIFIED):

| k | value | source |
|---|---|---|
| 1..6 | 0.317, 0.211, 0.109, 0.060, 0.034, 0.019 | §6.3 |
| 7 | 0.0107 | §6.6 (e264) |
| 8..12 | 6.221e−3, 3.616e−3, 2.106e−3, 1.250e−3, 7.273e−4 | §7.5 (e267) |
| 13 | 4.302e−4 (ratio 0.592) | §7.6 |
| 14 | 2.526e−4 (ratio 0.587) | §7.8i |

The early ratio estimate "≈ 0.56 ≈ ρ₀" was revised: at depth 8–14 the ratio is ≈ 0.58–0.59, close to 3^{−1/2} (§7.5, §7.8i). It is nearly θ-independent: 0.58–0.60 at θ = 0.51 and ≈ 0.60 at θ = 0.6 (§7.8j, §7.8k).

The source caveats that LE is likely a layer-normalized cousin of Lemma D, not a bypass (CLAUDE.md summary; see §7.4 and §8.5).

### 5.8.2 The L⁴ mechanism and its correction

The deviation is a lag sum (§7.4):

```latex
\lambda_k - \bar M_k \;=\; A_2 \sum_{c\neq 0} r^{|c|}\,\big[\Phi_k(c\ell) - \rho_k(c)\big],
\qquad
\Phi_k(m) = \sum_{3\nmid u} p_u\, e(um/3^k).
```

Here p_u is the layer-normalized spectrum and π_k = Σ_u p_u² is the layer multiplicative energy (§7.4). A flat spectrum predicts β = 3^{−1/2} = 0.577 (§7.4).

- **Spectral factor (VERIFIED).** E π_k·|P_k| rises 1.00 → 2.18 for k = 1..11 at θ = ½, overshooting the Gaussian value 2 slowly (§7.6).
- **Phase factor.** At θ = ½ an independent-Gaussian-phase prediction matched to ≈ 2 % (§7.6). **CORRECTION (§7.7):** that agreement is not evidence for the model, because the model's ingredients fail.
- In shell 1 the dilation hypothesis (correlation of Φ(ℓ) and Φ(2ℓ)) is FALSIFIED (§7.7).
- The shell-1 deviation is intermittent: the kurtosis of Φ₁ grows ≈ ×2.4 per level (§7.7).

### 5.8.3 CONJ LE₂

**CONJ LE₂ (shell 1):** E_shell1 Φ_k(cℓ)² ≤ Cγ^k with γ < 1, uniformly over units c (§7.7). LE₂ ⇒ LE in shell 1 ⇒ the first-moment criterion there (§7.7). Data at c = 1: γ ≈ 0.36 (½) and ≈ 0.37 (0.6) (§7.7).

The unnormalized variant Σ E|δ_{k+1} − M̄_kδ_k| < ∞ is not new. It is e266's decoupling recursion, equivalent in strength to the per-shell Lemma D (§7.7).

**Top-digit identity (PROVED, paper; §7.8).** Fix g mod 3^k and let t ∈ Z/3 be the top digit. For 3 ∤ c:

```latex
\Phi_k(c\ell) = A_+(c\ell_0)\,\omega^{ct} + \overline{A_+(c\ell_0)}\,\omega^{-ct},
\qquad
\mathbb E_t\,\Phi_k(c\ell)^2 = 2\,|A_+(c\ell_0)|^2 .
```

Here A₊(m) = Σ_{u≡1 (3)} p_u e(um/3^k) and ℓ₀ = ℓ mod 3^{k−1} (§7.8). Because ℓ₀ uses the same digits as the spectrum, the self-reference cannot be averaged away by one digit (§7.8).

### 5.8.4 Windows: which forms died

V_{w,k}(m₀) denotes the average of Φ_k² over the top w digits, on shell-1 classes m₀ mod 3^{k−w} (§7.8d). Every LE₂ variant compares V_{w,k} with V_{w−1,k−1}.

| variant | statement | status | source |
|---|---|---|---|
| two-digit pointwise (w = 2) | per-class contraction at fixed width 2 | kill criterion met, then CORRECTED: the kill is uninformative, an artefact of the window | §7.8c + review |
| LE₂-Q (mass-weighted quantile) | E Φ_k² ≤ (γ + ε_w) E Φ_{k−1}² | a restatement of the L² content, not a reduction | §7.8d |
| fixed-window LE₂-W | max over classes ≤ γ < 1 at fixed w | **dead**: w = 4 crosses 1 at k = 10 (1.20, 1.45, 1.58, then 2.07 at k = 13); fails under the fair rotation null too | §7.8c, §7.8g review, §7.8i |
| growing-window LE₂-W | w(k) = ⌈log₃k⌉ + c | CONJ; at w = 6 the max drifts 0.439, 0.488, 0.601 (k = 10–12), still < 1 | §7.8d, §7.8f |
| (P)+(LS)+(T) split | participation × large sieve × top-digit coupling | **dead as a reduction** (see 5.8.5) | §7.8e, §7.8f |
| half-window LE₂-H | w = ⌈k/2⌉ + 2 | CONJ; VERIFIED max ≤ 0.41 for k ≤ 13 at θ = ½ | §7.8g, §7.8i |

The k = 12, w = 6 excursion (0.601) was one class, m₀ = 608 mod 3^6, a phase event (§7.8g review). At k = 13 the w = 6 max is 0.542, inside the rotation null's range (§7.8i).

### 5.8.5 The (P)+(LS)+(T) split

LE₂-W was split into three named estimates (§7.8e, DRAFT):

| piece | content | outcome | source |
|---|---|---|---|
| (P) | participation π_k/π_{k−1} ≤ (1+ε)/3, class-wise | VERIFIED, uniform, improving with k; no proof | §7.8e, §7.8l |
| (LS) | two-sided 3-adic large sieve at the self-referential phase | per m: FALSE; class-wise two-sided: FALSE; one-sided: LE₂-W restated | §7.8e, §7.8f |
| (T) | spectrum depends weakly on the top w digits | not small; U-shaped in w with minimum near w = 5, rising for w ≥ 6 | §7.8e review, §7.8f |

The verdict: (T) saturates, so the split is lossy, and after merging the needed bound is LE₂-W restated (§7.8f). **The (P)+(LS)+(T) split is dead** (§7.8f).

**(P) data.** Class-wise max of π̄_k/π̄_{k−1} falls toward ⅓ as the number of classes grows (§7.8e, e329). This is the opposite of the V class max, which drifts up (§7.8e). Values at θ = ½: 0.3471 (w = 3) at k = 13 (§7.8i). At k = 14 the class max is 0.3515 / 0.3497 / 0.3493 / 0.3430 for w = 1 / 2 / 3 / 5 (§7.8l review). So (P) is VERIFIED to k = 14. It holds at θ = 0.51 and 0.6 with the same values (§7.8j, §7.8k).

**(P) has no small closure.** The 4th moment does not close on a small state space, and a Prony fit finds no linear recurrence of order ≤ 4 (§7.8e, e331). P(2) as posed is not available; (P) stays an L⁴ statement (§7.8e).

**Lemma CE (§7.8e).** This is an exact Fourier-slice identity: the class-averaged layer energy equals the 4th moment of a 2-D joint law at a single point, assuming 2h ≥ n−1. Label after review: PROVED (paper), VERIFIED (e330); it restates the unnormalized class energy and does not reduce (P) (§7.8e CORRECTION). It is the next Lean lemma (CLAUDE.md; §7.8e).

### 5.8.6 The half-window conjecture LE₂-H

**CONJ LE₂-H:** max_{m₀} V_{w,k}(m₀)/V_{w−1,k−1}(m₀) ≤ γ < 1 with w = ⌈k/2⌉ + 2 (§7.8g).

| c (w = ⌈k/2⌉ + c) | k = 7 | 8 | 9 | 10 | 11 | 12 | 13 |
|---|---|---|---|---|---|---|---|
| 0 | 0.50 | 0.72 | 0.55 | 0.84 | 0.49 | 0.60 | 0.465 |
| +1 | 0.39 | 0.56 | 0.44 | 0.44 | 0.43 | 0.46 | 0.404 |
| +2 | 0.36 | 0.39 | 0.41 | 0.40 | 0.40 | 0.39 | 0.382 |

(θ = ½; k ≤ 12 from §7.8g, k = 13 from §7.8i.) At θ = 0.6 the c = +2 max for k = 7…11 is 0.362, 0.417, 0.401, 0.430, 0.407 (§7.8j). At θ = 0.51 it is 0.357, 0.395, 0.406, 0.396, 0.398 (§7.8k).

**Review corrections (§7.8g).**
- The first null was unfair; "the data track independent phases" is WITHDRAWN.
- "LE₂-H ≈ mean contraction + concentration" is WRONG: residue variance grows ≈ 2.4× per level, faster than the class size.
- **LE₂-H implies the shell-1 LE₂ step**, so it cannot be easier than LE₂ (§7.8g review, §7.8i status).

### 5.8.7 Persistent branches are overlap roots

The heaviest residues are 3-adic branches (§7.8h, VERIFIED). The z-weighted local ratio ρ = y/z is bimodal, at ≈ ½ and ≈ 0, with the same law at k = 9…12 (§7.8h).

Branch identification (e336, VERIFIED by congruence; review CONFIRMED with a caveat) (§7.8h):

| branch | overlap root | λ along it at θ = ½ |
|---|---|---|
| A | E1, root of g² + g + 3 | → 1.1287 at k = 12; λ_∞(½) ≈ 1.1303 |
| B | D2, root of g³ + g² + 3 | see source |
| C | R1b | see source |

Numerical θ_c(E1) ≈ 0.563–0.565 after the review (§7.8h). Along E1, Φ_k tends to ≈ 0.2505, not exactly ¼ (§7.8h CORRECTION).

**Corrections recorded in §7.8h.**
- The "ρ = ½ mechanism" is a restatement, not a proof; PROVED is withdrawn beyond the identity.
- PROVED (reviewer): a persistent path needs a geometric mean of ρ ≥ ½. So ½ is a lower bound for persistent branches, not a worst case.
- "Half-window class max → ½" is WITHDRAWN: a branch-dominated class tends to ⅓.

Later tests narrowed the role of the roots. At w ≤ 7 the class maxima are generic phase events unrelated to the known roots (§7.8h, e338). At k = 13 the c = +2 max is class 65 mod 3^4, a generic class; E1's class ranks second (§7.8o review).

### 5.8.8 Depth 14 and robustness

At θ = ½, K = 14, LE stays geometric at 0.58–0.59 per level, and (P) keeps tightening (§7.8i). Across θ ∈ {0.5, 0.51, 0.6} the same structure appears: LE β ≈ 0.58–0.60, (P) → ⅓, LE₂-H c = +2 max ≤ 0.43, one dominant ρ = ½ residue, and a bimodal ρ law (§7.8k, VERIFIED, K = 12–14). Only θ = 0.6 shows a w = 4 maximum outside the null range (§7.8k).

### 5.8.9 Reviews that found restatements

Three readings from 2026-12-22 were judged restatements or overreach by fresh reviewers.

| section | claim | review verdict | what survives |
|---|---|---|---|
| §7.8l | pointwise (P): R_k = π_k/π_{k−1} concentrates at ⅓ | mostly TRIVIAL / RESTATEMENT: R_k = ⅓·X_k/X_{k−1}, and every null reproduces the concentration | X_k(g) = π_k\|P_k\| appears to converge per g to a non-constant X_∞(g) (VERIFIED); e341: X_∞ is a low-digit function (VERIFIED) |
| §7.8m | the class ratio factors as rP·rC; all open content is the phase factor, CONJ PF | SOUND-BUT-RESTATEMENT: the factorization holds by definition; CONJ PF is equivalent to LE₂-H given (P); the 7.8e KILL bullet restated | per-θ numbers (VERIFIED); data max rC is below the shuffled null's max |
| §7.8o | regrowth law; root-class prediction | OVERREACH: E_1 = ½ is a tautology; G_1 → 0 is the 7.8h sibling death; old cohorts at 3γ are the null; the root-class prediction is WITHDRAWN | a stable root-ball excess; CONJ: the root-ball class ratio stays ≈ 0.38–0.39 |

Between these, §7.8n found that the true 3-adic arrangement of residues lowers the class maxima: half window 0.382 against 0.472 for a random arrangement at k = 13 (VERIFIED). The source reads this as the Fourier-slice structure of the frozen-spectrum average, "not new mechanism" (§7.8n, INFERENCE).

### 5.8.10 Literature for the L⁴ factor

Bourgain–Chang (2004) is SOURCED and does not apply: the modulus 3^{n+1} has a fixed prime with unbounded exponent, the excluded case (§7.8p). Orponen–de Saxcé–Shmerkin (arXiv:2309.03068) is SOURCED, real line only (§7.8p). Net: no off-the-shelf theorem covers the L⁴ factor for modulus 3^n (§7.8p, SOURCED negative).

### 5.8.11 Status table

| object | label | source |
|---|---|---|
| LE | CONJ; VERIFIED geometric decay to k = 14 | §6.3, §7.8i |
| LE₂ | CONJ | §7.7 |
| LE₂-Q | restatement | §7.8d |
| LE₂-W, fixed window | dead | §7.8g, §7.8i |
| LE₂-W, growing window | CONJ; w = 6 drifting | §7.8d, §7.8f |
| (P)+(LS)+(T) split | dead | §7.8f |
| (P) | VERIFIED to k = 14; no proof, no small closure | §7.8e, §7.8l |
| LE₂-H | CONJ; VERIFIED max ≤ 0.41 (k ≤ 13, θ = ½) | §7.8i |
| CONJ PF | equivalent to LE₂-H given (P) | §7.8m review |
| Lemma CE | PROVED (paper), VERIFIED; a relabelling | §7.8e |

## 5.9 The exceptional set

**B = {g : sup_n Q_n(g) = ∞} is a G_δ set** (PROVED: each Q_n is locally constant) (§6.6).

At θ = 0.51 and depth 7, the data showed (§6.6, VERIFIED at depth ≤ 7):
- no uniform LE: the shell-1 max|λ_k − M̄_k| stays at 0.12–0.13 for k = 5..7;
- the best shell-1 branch climbs ≈ +0.08 per layer, so Q grows exponentially there although θ > ½;
- the fraction of branches with cumulative log λ ≥ 0 decays ≈ 0.82 per layer, while their count grows ≈ 2.46^k.

The INFERENCE reading is a measure-zero Cantor set of g with exponentially growing Q, of Hausdorff dimension ≈ log 2.46/log 3 ≈ 0.82 at θ = 0.51 (depth-7 estimate) (§6.6). If its points are dense, B is a dense G_δ; density over all cosets is not yet tested (§6.6).

**CORRECTION (§7.5).** In shell 1 at θ = 0.51, the fraction decays faster with depth (ratios 0.80 down to 0.67 at j = 12). The depth-7 estimate "dim ≈ 0.82" is not stable: the same formula gives ≈ 0.64 at j = 12, still falling. The source says "Do not quote 0.82" (§7.5). overlap_locus §3 (reviewer) adds that 0.82 "was never a dimension measurement": the cumulative-S bad tree was dominated by early-level noise, and overlap_locus §6 resolves the §6.6 tension as a mis-reading. The figure is withdrawn.

At θ = 0.6 the supercritical fraction falls 0.0059 → 0.00093 for j = 7…12 (§7.8j).

Consequence for strategy: no uniform-in-g argument can reach ½; the a.e. theorem needs a probabilistic argument such as LE (§6.6).

## 5.10 The elementary mean bound

A uniform one-step bound on the coset-average statistic gives (bet2prime_outline §5b; LOG 2026-12-19):

```latex
\lambda_1 \;=\; A_2\,\frac{1+\theta^6}{1-\theta^6} \;<\; 1 \iff \theta > 0.51365 .
```

It was checked exactly by enumerating all states (bet2prime_outline §5b). It is worse than Theorem A (θ* = 0.503973) (bet2prime_outline §5b). The top-digit dephasing identity (e289, VERIFIED 3.3e−11) reproduces it in operator form, "not new as a bound" (deep_dive_2026-12-21; LOG 2026-12-21). The same constant bounds the energy ratio of ν above, so that energy is finite for θ > 0.51365 (PROVED paper; LOG 2026-12-22, e358).

The digit-martingale route gives the same threshold: A₂ + 2A₂θ⁶/(1−θ⁶) = λ₁, so the uniform bound on X_k yields θ > 0.51365 (§6.4, CORRECTION 2026-12-25).

## 5.11 Per-shell moments

Data: e266, exhaustive over g ≡ 2 mod 3 mod 3⁷, by shell s ∈ {1, 2, 3}, at θ = ½, 0.5002, 0.51 (§8).

**Monotonicity (PROVED, paper; VERIFIED).** Q_{n−1}(g) ≤ Q_n(g) for every g, by Cauchy–Schwarz over the three lifts (§8.1). The minimum δ_k over g and k is 0.363 (½), 0.362 (0.5002), 0.292 (0.51) (§8.1).

**Lemma D, per-shell form (CONJ).** For θ > ½ and every s ≥ 1, sup_n E_{shell s} Q_n < ∞ (§8.1). By monotone convergence and a countable union over shells, this gives Q_∞ < ∞ a.e. (§8.1). Theorem A already gives it for θ > θ* = 0.503973; the open range is (½, θ*] (§8.1, INFERENCE, not in Lean).

**Exact top-digit decoupling recursion (PROVED, paper; VERIFIED ≤ 3e−15)** (§8.3):

```latex
\mathbb E\,\delta_{k+1} = \bar M_k\,\mathbb E\,\delta_k + c_k,\qquad c_k = \mathbb E[\delta_k X_k],
\qquad c_k = 0 \text{ for } k \le s+1 .
```

c_k/E δ_k by shell (§8.3):

| shell | θ | k = s+2 | s+3 | s+4 | s+5 |
|---|---|---|---|---|---|
| 1 | ½ | +2.30e−3 | +8.57e−4 | −8.85e−5 | −8.69e−5 |
| 1 | 0.51 | +2.62e−3 | +9.77e−4 | −1.05e−4 | −9.65e−5 |
| 2 | ½ | +3.56e−3 | −1.64e−3 | −2.70e−5 | |
| 3 | ½ | +3.56e−3 | +3.85e−3 | | |

If c_k/E δ_k → γ_s, the shell mean is bounded iff A₂ + γ_s < 1 (§8.3). At θ = 0.51 the control passes: shell-1 E δ_k decays at 0.9735 per layer (§8.3).

**Shell-s model vs exact, E_shell Q₇ (VERIFIED)** (§8.4):

| θ | shell 1 | shell 2 | shell 3 |
|---|---|---|---|
| ½ | 4.4914 / 4.4860 | 6.7014 / 6.6957 | 9.8720 / 9.8577 |
| 0.5002 | 4.4842 / 4.4788 | 6.6917 / 6.6859 | 9.8591 / 9.8448 |
| 0.51 | 4.1523 / 4.1469 | 6.2408 / 6.2350 | 9.2610 / 9.2468 |

Exact is always above the model so far (§8.4).

**θ = 0.5002 is undetermined (§8.5).** 1 − A₂ = 5.3e−4. Shells 1 and 2 look compatible with boundedness; shell 3 sits at +3.8e−3 with only two nonzero orders. Whether c_k stays below 1 − A₂ for every shell is Lemma D restated, not a bypass (§8.5).

**Two-moment closure (§8.7, VERIFIED at depth 7).** Second moments decouple almost exactly on shell 1, and δ_k concentrates at relative width ≈ 0.18. The closure works on mature shell 1 and fails on shell 3. Reading (INFERENCE): a faithful description, not a proof device; its summability is Lemma D in L²(g) form (§8.7).

## 5.12 The layer operator H_k (external note, checked here)

An external collaborator's note (not held in the repository) recasts the layer increments as quadratic forms of one operator per level. The statements below come from that note. They were re-checked independently in this repository on 2026-12-25 by `experiments/e399_layer_operator.py` (output `experiments/data/e399_out.txt`; LOG 2026-12-25, I44).

**Set-up.** Split the iterated Fourier identity by the parity of j:

```latex
\hat\nu(\xi) \;=\; \sum_j w_j\, e(\xi g^{-j})\,\hat\nu(3\xi g^{-j}),
\qquad
H_k \;=\; 3\sum_\eta \big(|A_\eta|^2 + |B_\eta|^2\big),
\qquad
\delta_k = \langle v_{k-1},\, H_k\, v_{k-1}\rangle .
```

Here v_{k−1} is the vector of Fourier coefficients on the layer of order 3^{k−1}. A_η and B_η are the even and odd parts.

**Claims and labels.**

| claim | label |
|---|---|
| δ_k = ⟨v_{k−1}, H_k v_{k−1}⟩ | PROVED (paper) in the external note, not yet refereed here + VERIFIED (e399: error ≤ 2e−15 at g = 2, E1, D2, −1, k = 4..6, θ = ½ and 0.51) |
| 0 ≤ H_k ≤ M(θ)·I, M(θ) = 3(1+θ²)/(1+θ)², by Cauchy–Schwarz; top eigenvalue < M for g ≠ −1 (1.6662 at k = 6, θ = ½) | PROVED (paper) in the external note, not yet refereed here; VERIFIED (e399) |
| H_k = M(θ)·I exactly at g = −1 | PROVED (paper) in the external note; VERIFIED (e399) |
| mean eigenvalue A₂ + O(θ^{P}), P = multiplicative order of g mod 3^{k−1} (so not at g = −1, where the mean is M) | PROVED (paper) in the external note; VERIFIED (e399: 1.00000 at θ = ½, 0.97351 at θ = 0.51) |
| spectrum in [0.600, 1.666] at θ = ½, [0.572, 1.657] at θ = 0.51 (k = 6) | VERIFIED (e399) |
| lower edge m(θ) = 3(1−θ)²/(1+θ²) | numerical only |

Re-checked layer quotients (e399, k = 6): at θ = ½, λ₆ = 1.0014 (g = 2), 1.1179 (E1), 1.1094 (D2), 5/3 (−1); at θ = 0.51, λ₆ = 0.9714 (g = 2, below 1), 1.0967 (E1), 1.0845 (D2), 1.6580 = M (−1). The two wrong variants (H_k ≤ A₂·I; mean = M) fail.

**How it fits.**
- H_k is an operator form of the LEAN layer identities, in particular `BetLayerPoisson.layer_quotient` (λ as a W_θ-average over the new layer).
- M(θ) is the Harnack upper constant W_θ(1) = 3ρ₀ of §6.2, and H_k = M·I at g = −1 is the barrier of §2.
- m(θ) equals the Harnack lower constant of §6.2. That band is PROVED (paper) for the actual quotients λ_k. As an edge of the full H_k spectrum, m(θ) is numerical only.
- The note's "spectral balance" conjecture coincides with CONJ LE (§6.3). It is not a new route to Lemma D.

## 5.13 Notes on the sources

These are inconsistencies inside the sources, found while drafting. The source text governs; each needs a check there.

| issue | where |
|---|---|
| §5 still says the identity is "PROVED (paper) + VERIFIED. Lean candidate", and §1 says "not a Lean target yet"; the §1 header says LEAN | l2_geometry §1, §5 |
| §4 says the coupling correlates with Q_{n−1} at 0.97–1.00; §8.2 says e261 correlated with Q_n and e266 with Q_{n−1} (0.970 at n = 7, shell 1) | l2_geometry §4, §8.2 |
| (resolved) the 0.82 "dimension" is withdrawn: §7.5 "Do not quote 0.82"; overlap_locus §3, §6 call it a mis-reading; CLAUDE.md updated 2026-12-25 | l2_geometry §6.6, §7.5; overlap_locus §3, §6 |
| CLAUDE.md gives the LE₂-H max as ≤ 0.41 for θ ∈ {0.5, 0.51, 0.6}; §7.8j gives 0.430 at θ = 0.6, k = 10 | CLAUDE.md, l2_geometry §7.8j |
| CLAUDE.md gives β ≈ 0.56; §7.5 revises it to ≈ 0.58 | CLAUDE.md, l2_geometry §7.5 |
| the CLAUDE.md "elementary mean bound" says per-shell boundedness for θ > 0.51365; the outline states it for the coset-average statistic E_B f_r, and §6.4's "0.512" for the X_k route was an arithmetic slip (CORRECTION 2026-12-25: same threshold 0.51365) | CLAUDE.md, bet2prime_outline §5b, l2_geometry §6.4 |
