# L² geometry of μ_g: Poisson-kernel identity and the random-phase model (2026-12-21)

Prompted by the user: "maybe L2 could give us some sort of scalar product and a geometry".
Scripts: experiments/e260_poisson_identity.py and experiments/e261_coupling.py, all runs capped at 10 % CPU.

## 1. Identity (PROVED, paper; VERIFIED to machine precision)

Setting:
- Y = g^{−a}(1+3Y′), with letters P(a) = (1−θ)θ^{a−1}.
- Write W = 1+3Y ∈ 1+3Z₃ (multiplicative coordinates).
- Branches a and b differ by multiplication by g^{b−a}. They are disjoint unless b−a is even.
- K(2c) := Σ_a P_a P_{a+2|c|} = (1−θ)/(1+θ)·θ^{2|c|}.
- κ = law of the discrete log (base 4) of 1+3Y′ mod 3^n, a measure on Z/N with N = 3^{n−1}.
- ℓ = log₄(g²) mod N.

Then:

  **Q_n(g) = Σ_{ξ mod N} W_θ(e(ξℓ/N)) · |κ̂(ξ)|²**, with **W_θ(z) = A₂ · (1−θ⁴)/|1−θ²z|²**

Here W_θ is A₂ times the Poisson kernel of radius θ², A₂ = 3(1−θ)/(1+θ), and Σ_ξ|κ̂(ξ)|² = Q_{n−1}.

Proof: expand Q_n = Σ_{a,b} P_aP_b⟨φ_aν, φ_bν⟩. The cross term is the lag-(b−a)/2·ℓ autocorrelation of κ. Then apply Plancherel and sum the geometric series over c ∈ Z.

Check (e260): |error| ≤ 2e−14.
- Cases: g = 2, 8, 26, 531440 (shells 1, 2, 3, 12) and g = 5, at θ = ½ and 0.6, n ≤ 8.
- Wrong variant (radius θ instead of θ²) fails: 5.95 vs 4.93.
- Cross-check: Q_n(2) increments at ½ are 0.466, matching Pratiher's c_k ≈ 0.47k.

Prior art inside the repo: this generalizes the g = 2 ladder identity (`ladder_sq`, phase_diagram §1c) and item 110 (the lag-j autocorrelation on ⟨4⟩) to all g. It also sums every lag into one closed form. External prior-art grep not yet done; it is not a Lean target yet.

## 2. What the geometry explains (PROVED readings of the identity)

- **Haar mean of W_θ equals A₂.** It is < 1 iff θ > ½. That is the diagonal of the Gram matrix.
- **W_θ(1) = 3ρ₀ = 3(1+θ²)/(1+θ)²**, which is 5/3 at ½. This is Lemma G's constant times 3.
- **Barrier at g = −1.** Here ℓ = 0, so every phase is trivial and Q_n = 3ρ₀·Q_{n−1} exactly. This is (5/3)^n growth at ½, VERIFIED at g = 3¹²−1.
- **Shell s.** v₃(ℓ) = s−1, so frequencies of order ≤ 3^{s−1} are resonant. The first s−1 levels grow by 5/3 (VERIFIED for s = 2, 3, 12).
- **Where the difficulty sits.** All of it is in how the spectral measure of κ_g places its mass against the archimedean position of the phases ξℓ(g)/N.

## 3. Random-phase model (PROVED algebra; VERIFIED against exact shell-1 means)

Replace ℓ by an independent uniform unit. Two facts make the recursion close:
- Mass at frequency order exactly k equals Q_k − Q_{k−1} (subgroup means).
- Let M̄_k be the mean of W_θ over primitive 3^k-th roots of unity: M̄_k = (3m_k − m_{k−1})/2, m_k = A₂(1+r^{3^k})/(1−r^{3^k}), r = θ².

The recursion is then δ_{n+1} = M̄_n·δ_n, with δ_n = D_n − D_{n−1}, δ₁ = 3ρ₀ − 1 and M̄_k → A₂ superexponentially.

**So the model's Q is bounded iff θ > ½: it has the sharp threshold.**

At θ = ½ it gives linear growth with slope (2/3)·Π M̄_k = **0.468636**:
- D₈ = 4.955 vs Q₈(2) = 4.932;
- D₁₆ = 8.704 vs Pratiher's c₁₆ = 8.684948.

Exact shell-1 averages (all g mod 3^n, e261 exhaustive):

| θ | n | E_shell1 Q_n | model D_n | gap |
|---|---|---|---|---|
| ½ | 5 / 6 / 7 | 3.5513 / 4.0214 / 4.4914 | 3.5488 / 4.0174 / 4.4860 | +0.0025 / +0.0040 / +0.0054 |
| 0.6 | 5 / 6 / 7 | 2.2860 / 2.3653 / 2.4248 | 2.2833 / 2.3616 / 2.4203 | +0.0027 / +0.0037 / +0.0045 |

At 0.6 the gap increments (0.0010, 0.0008) are shrinking.

## 4. The coupling, which is the obstruction (VERIFIED data; INFERENCE reading)

Define coupling_n(g) := ⟨W⟩_actual − ⟨W⟩_decoupled, the spectral average with the true ℓ(g) minus the uniform-phase average.

Data:
- The mean over shell 1 is ≈ 0: |mean| ≤ 0.001 for n = 5..7 and θ = ½, 0.51, 0.6.
- Per g it ranges over roughly −0.03..+0.08.
- **Correlation with Q_{n−1}(g) is 0.97–1.00.**

Reading (INFERENCE): positive feedback. Cosets that already have large Q get positive coupling. The exact mean gap above is that covariance.

Lemma D, the sharp a.e. statement, is equivalent to the feedback not winning on a set of positive measure. The top cosets form nested chains (68 → 311 → 1769) whose coupling grows: 0.044 → 0.050 → 0.055 at θ = 0.6. No small rational or simple algebraic point matches. Open question: is this a second barrier point, or only extreme-value growth of a maximum over 3^n cosets?

## 5. Status and next step

- Identity: PROVED (paper) + VERIFIED. Lean candidate: finite Plancherel plus a geometric series. Grep El Jaouhari and Pratiher first.
- Random-phase closed form: PROVED for the model. Its agreement with the true shell mean is VERIFIED to n = 7 (within 0.15 %).
- Next: bound the covariance term.
  - Coupling at order k is Σ_{c≠0} A₂ r^{|c|}·[autocorrelation of κ at lag cℓ, order-k part, minus its unit-average].
  - The c = ±1 term dominates, since r = ¼ at ½.
  - Target: E_shell[coupling_k · Q] ≤ C·λ^k with λ < 1 for θ > ½. That would give the sharp averaged threshold, improving Theorem A from θ* = 0.504 to ½.
  - Note: this is a mean statement, not yet a.e.
  - Caveat: deep shells need the shell-s version of the model. The model's shell-s contribution ~ (5/9)^s converges. Whether the true deep-shell coupling stays controlled for θ slightly above ½ is exactly the barrier question (§4.1 of the note), so the sharp averaged threshold is not claimed.

## 6. Layer geometry: orthogonal tower, product law, cascade (2026-12-21, user: "with a scalar product comes a lot of geometry")

### 6.1 Product law (PROVED, paper; VERIFIED err 7.5e−14, all 729 g ≡ 2 mod 3 mod 3⁷, θ = ½, 0.51)

The 3-adic subgroup tower splits the density vector into orthogonal layers v_k (frequency order k): Q = Σ‖v_k‖².
- Layer k depends only on Y mod 3^k, i.e. on g mod 3^k.
- Its phases depend only on ℓ mod 3^k, i.e. on g mod 3^{k+1}.
- Hence the layers are level-independent, and with δ_k = Q_k − Q_{k−1}:

  **δ_{k+1}(g) = λ_k(g)·δ_k(g)**, where λ_k(g) = ⟨v_k, W(U_ℓ)v_k⟩/‖v_k‖² is the Rayleigh quotient of the Poisson metric on layer k.

So Q_n(g) = Q₁ + δ₁·Σ_j Π_{1≤k<j} λ_k(g).

### 6.2 Harnack band (PROVED)

Q_n/Q_{n−1} and every λ_k equal A₂ times a positive harmonic function at the point θ² of the disc, normalized by its value at 0 (Herglotz). Hence

  (1−θ)²/(1+θ²) · 3 ≤ λ_k ≤ 3(1+θ²)/(1+θ)²,

which is 0.6 ≤ λ ≤ 5/3 at ½. The top is attained by the g ≡ −1 coset (VERIFIED: max λ_k = 5/3 at every k).

### 6.3 First-moment criterion (PROVED, paper)

If Σ_k E_g|λ_k(g) − M̄_k| < ∞, then for θ > ½, Q_n(g) is bounded for almost every g.

Proof: monotone convergence gives Σ|λ_k − M̄_k| < ∞ a.e. With λ, M̄ ≥ W_min > 0 this gives Σ|log λ_k − log M̄_k| < ∞. So Π λ_k ≤ C(g)·Π M̄_k, and M̄_k → A₂ < 1.

This would be the L² content of Lemma D, the sharp a.e. theorem. There is no feedback issue: it is a pure first-moment condition.

Data (VERIFIED, exhaustive, all shells), E|λ_k − M̄_k| for k = 1..6:
- θ = ½: 0.317, 0.211, 0.109, 0.060, 0.034, 0.019 (ratios 0.66, 0.52, 0.55, 0.56, 0.56).
- θ = 0.51: 0.325, 0.216, 0.113, 0.061, 0.035, 0.019.

The decay is geometric, ≈ 0.56/layer, nearly θ-independent, close to ρ₀ = 5/9. **CONJ (Layer Equidistribution, LE): E|λ_k − M̄_k| ≤ C·β^k with β < 1.** LE implies the sharp a.e. L² theorem for all θ > ½.

### 6.4 Digit martingale (PROVED, paper)

The top digit of g (position k) leaves the layer-k spectrum fixed and rotates its phases by cube roots of unity. So

  E[λ_k | g mod 3^k] = A₂·Σ_{3|c} θ^{2|c|}·σ̂_k(c).

Only lags ≡ 0 mod 3 survive, and |X_k| ≤ 2A₂θ⁶/(1−θ⁶) (≈ 0.032 at ½). The remainder is a bounded martingale difference, so (1/n)Σ(log λ_k − E[log λ_k | F_k]) → 0 a.s. (Azuma). Jensen gives E[log λ | F] ≤ log E[λ | F].

Consequence: a.s. lim sup (1/n) log Π λ_k ≤ lim sup avg log(M̄_k + X_k).
- The uniform bound on X_k alone gives only θ > 0.512, worse than Theorem A.
- The gain must come from the decay of X_k (to be measured, e264).

### 6.5 Cascade reading (INFERENCE)

Q is a multiplicative cascade on the boundary of the 3-regular coset tree, with edge weights λ_k.
- The mean (Theorem A) is the annealed quantity, log E λ.
- Lemma D is the quenched quantity, E log λ.
- By Jensen, quenched < annealed: the classic annealed/quenched gap (Kahane–Peyrière, directed polymers). This explains why the a.e. threshold can be ½ while Theorem A's mean method stops at 0.504.

Measured median per-g mean log λ₁..₆: −0.037 at ½, −0.066 at 0.51 (log A₂ = −0.027).

### 6.6 Baire and multifractal structure (VERIFIED at depth ≤ 7; INFERENCE beyond)

B = {g : sup_n Q_n(g) = ∞} is a G_δ set (PROVED: each Q_n is locally constant).

LE extends to K = 7 (e264, θ = ½, all 2187 g mod 3⁸): E|λ₇ − M̄₇| = 0.0107 (ratio 0.57). The predictable part E|X_k| is ≈ 10 % of the total and decays at the same rate.
- Correction to 6.4: |X_k| ≤ 2A₂Σ_j r^{3j}(1 + |ā_k(3j)|). The Ramanujan term gives 1.5× at k = 2 (c₉(3)/6 = −½).
- The bound is attained by the g ≡ −1 coset: max|X_k| = 0.03175 at k ≥ 3, and 0.0476 at k = 2.

Data at θ = 0.51, depth 7:
- **No uniform LE.** The shell-1 max|λ_k − M̄_k| stays at 0.12–0.13 for k = 5..7.
- **Greedy one-step paths fail** (e265): λ drops below 1 after k = 7, and the option spread shrinks to 0.011.
- **The exact branch maximum keeps climbing.** The best shell-1 branch has cumulative Σ_{k=2}^{j} log λ_k = 0.116, 0.183, 0.295, 0.376, 0.461, 0.542 for j = 2..7, about +0.08/layer > 0. Along it, Q grows exponentially although θ > ½.
- **Bad branches are rare but multiply.** The fraction of branches with Σ ≥ 0 decays ≈ 0.82/layer (729 → 242 of 1458), so their measure → 0. Their count grows ≈ (3·0.82)^k = 2.46^k, a supercritical branching set.

Reading (INFERENCE / CONJ): the standard picture of a multiplicative cascade.
- LE ⇒ Lebesgue-a.e. g has bounded Q for θ > ½.
- There is a measure-zero Cantor set of g with exponentially growing Q, of Hausdorff dimension ≈ log 2.46/log 3 ≈ 0.82 at θ = 0.51 (depth-7 estimate).
- If its points are dense, then B is a dense G_δ: topologically generic g fail while almost every g succeeds (measure/category split).
- Density over all cosets is not yet tested.

Consequence for proof strategy: no uniform-in-g argument can reach ½ (consistent with the barrier). The a.e. theorem needs a genuinely probabilistic argument (LE), and the exceptional set is large in the sense of dimension.

### Toolkit status

| tool | result |
|---|---|
| Hilbert / Pythagoras / Rayleigh | product law (PROVED + VERIFIED) |
| Herglotz + Harnack | sharp a-priori band (PROVED) |
| Weyl / Koksma–Hlawka | LE ⟺ layer spectra equidistribute against W (reformulation) |
| Doob / Azuma / Jensen | only the lag-3 predictable part matters a.s. (PROVED) |
| cascades | annealed/quenched explanation (INFERENCE) |
| Baire / multifractal | G_δ (PROVED); supercritical bad-branch tree, dim ≈ 0.82 at θ = 0.51 (INFERENCE, depth 7) |
| Birkhoff–Hopf | candidate to prove the 0.56 decay (not attempted) |

## 7. Per-shell moments (2026-12-21, items 1–3, 5, 6 of the task list; e266)

Data: e266, exhaustive over all g ≡ 2 mod 3 mod 3⁷, split by shell s = v₃(g+1) ∈ {1, 2, 3}, θ = ½, 0.5002, 0.51. The θ = 0.6 run hit the 40-min cap and is not reported.

### 7.1 Monotonicity and the per-shell form of Lemma D (PROVED, paper; VERIFIED)
- Q_{n−1}(g) ≤ Q_n(g) for every g. The law mod 3^{n−1} is the pushforward of the law mod 3ⁿ; Cauchy–Schwarz over the three lifts gives (p₁+p₂+p₃)² ≤ 3(p₁²+p₂²+p₃²). So Q_n is a martingale norm.
- VERIFIED: min over g and k of δ_k = 0.363 (½), 0.362 (0.5002), 0.292 (0.51). Every δ_k > 0.
- Restatement. Q_n(g) depends only on g mod 3ⁿ and is nondecreasing, so Q_∞ = lim Q_n exists in [1, ∞]. By monotone convergence, E_shell Q_∞ = sup_n E_shell Q_n. If that is finite for every s, then Q_∞ < ∞ a.e. on each shell. The shells are countably many and cover all g ≠ −1, a null set.
  - **Lemma D (per-shell form, CONJ):** for θ > ½ and every s ≥ 1, sup_n E_{shell s} Q_n < ∞.
- Remark (INFERENCE; immediate from Theorem A as stated, not in Lean): each shell has positive Haar weight. So E_shell Q_n ≤ (global mean)/(shell weight), and Theorem A gives the per-shell form for θ > θ* = 0.503973. The open range is (½, θ*]. θ = 0.51 is a control inside the known range; θ = 0.5002 is in the open range.

### 7.2 Feedback is real after normalization (VERIFIED)
e261 correlated the coupling with Q_n, which contains it. e266 correlates with Q_{n−1}:

| shell | n = 4 | 5 | 6 | 7 | θ |
|---|---|---|---|---|---|
| 1 | 0.795 | 0.913 | 0.950 | 0.970 | ½ |
| 1 | 0.799 | 0.918 | 0.955 | 0.973 | 0.51 |
| 2 | — | 0.79 | 0.89 | 0.94 | ½ |
| 3 | — | — | 0.82 | 0.91 | ½ |

The mean coupling stays ≈ 0 (|mean| ≤ 1e−3, sd ≈ 0.02). The correlation rises toward 1 with n at both θ. The coupling is a mean-zero term aligned with the past mass: a variance channel, not a drift.

### 7.3 Exact top-digit decoupling recursion (PROVED, paper; VERIFIED err ≤ 3e−15)
- δ_k is F_k-measurable (F_k: g mod 3^k), and E[λ_k | F_k] = M̄_k^{(s)} + X_k (§6.4). Taking expectations in δ_{k+1} = λ_k δ_k gives
  **E δ_{k+1} = M̄_k E δ_k + c_k, with c_k = E[δ_k X_k].**
- c_k = 0 exactly for k ≤ s+1: no lag-3 information yet.
- Table of c_k/E δ_k (this is the per-order "covariance term" of item 3):

| shell | θ | k = s+2 | s+3 | s+4 | s+5 |
|---|---|---|---|---|---|
| 1 | ½ | +2.30e−3 | +8.57e−4 | −8.85e−5 | −8.69e−5 |
| 1 | 0.51 | +2.62e−3 | +9.77e−4 | −1.05e−4 | −9.65e−5 |
| 2 | ½ | +3.56e−3 | −1.64e−3 | −2.70e−5 | |
| 2 | 0.51 | +3.94e−3 | −1.79e−3 | −2.51e−5 | |
| 3 | ½ | +3.56e−3 | +3.85e−3 | | |
| 3 | 0.51 | +3.94e−3 | +4.30e−3 | | |

- Reading: if c_k/E δ_k → γ_s, the shell mean has increment ratio → A₂ + γ_s. It is bounded iff A₂ + γ_s < 1 (borderline aside).
  - At 0.51: 1 − A₂ = 0.0265 ≫ |γ| ≤ 4.3e−3. Shell-1 E δ_k decays at 0.9735 per layer, as predicted (control passes).
  - The shell-1 and shell-2 ratios change sign and shrink after two nonzero orders. Shell 3 has only two nonzero orders at n = 7.

### 7.4 Shell-s random-phase model vs exact (VERIFIED)
The model is M̄^{(s)}_k = W(1) for k < s and mp(k−s+1) for k ≥ s.

E_shell Q₇, exact / model:

| θ | shell 1 | shell 2 | shell 3 |
|---|---|---|---|
| ½ | 4.4914 / 4.4860 | 6.7014 / 6.6957 | 9.8720 / 9.8577 |
| 0.5002 | 4.4842 / 4.4788 | 6.6917 / 6.6859 | 9.8591 / 9.8448 |
| 0.51 | 4.1523 / 4.1469 | 6.2408 / 6.2350 | 9.2610 / 9.2468 |

- The model is exact through level s+2, and within 0.15 % at level 7 on every shell.
- Exact is always above the model: Σ c_k > 0 so far.

### 7.5 θ = 0.5002: undetermined (VERIFIED numbers, no conclusion)
- 1 − A₂ = 5.3e−4. Shells 1 and 2 have γ ≈ −9e−5 and −3e−5 at the last two orders: compatible with boundedness. Shell 3 sits at +3.8e−3, seven times the margin, with only two nonzero orders.
- The shell-1 limit would be ≈ 880 if bounded: not observable at n ≤ 8.
- The question is whether the c_k ratio stays below 1 − A₂ for every shell. That is Lemma D restated, not a bypass.

### 7.6 Prior-art grep for the Poisson identity (item 6)
- El Jaouhari repo (`sources/eljaouhari_audit/repo`): only generic finite DFT Parseval (`tao_dft_bilinear_parseval`, `tao_dft_norm_sq_parseval` in FiniteFourierParseval.lean) and the g = 2 collision file FiniteFourierCollision. No Poisson-kernel or lag identity for general g.
- Pratiher (arXiv:1608.03600): only the g = 2 recursion, as recorded in our notes; not re-read locally.
- External literature check: pending.
- Result: "prior-art grep: none (local); found generic Parseval to reuse".

### 7.7 Two-moment closure (item 4; e267; VERIFIED one-step test at n = 7, the n = 8 test deferred to a compute box)
Exact moment relations, from δ_{k+1} = λ_kδ_k and δ_k ∈ F_k:
- E δ_{k+1} = M̄_k E δ_k + E[δ_k X_k];
- E δ_{k+1}² = E[δ_k² m₂,k], with m₂,k = E[λ_k² | F_k].

Closure, fitted on k ≤ 5 and used to predict δ₇:
- E[δX] is replaced by ρ·sd δ·sd X + E δ·E X, with sd X extrapolated geometrically;
- E[δ² m₂] is replaced by E m₂ · E δ².

| θ, shell | E δ₇ pred / exact | Var δ₇ pred / exact | E Q₇ pred / exact |
|---|---|---|---|
| ½, 1 | 0.470040 / 0.470032 | 6.79e−3 / 6.69e−3 | 4.49143 / 4.49143 |
| 0.51, 1 | 0.387591 / 0.387587 | 5.14e−3 / 5.06e−3 | 4.15233 / 4.15233 |
| 0.51, 3 | 1.124795 / 1.129759 | 3.50e−2 / 2.41e−2 | 9.25601 / 9.26097 |

What the numbers say (VERIFIED, depth 7):
- **Second moments decouple almost exactly.** E[δ²m₂]/(E m₂·E δ²) = 1.00014–1.0006 on shell 1 for k ≥ 4, and 1.002 on the young shell 3.
- **E m₂ = E λ_k² → 1.0002 at ½ and 0.9479 at 0.51.** That is ≈ M̄² plus Var λ. Var λ decays with LE.
- **The relative spread of δ_k saturates.** On shell 1, sd δ/E δ = 0.128, 0.159, 0.169, 0.173 (k = 3..6) at ½, and 0.134, 0.168, 0.178, 0.182 at 0.51. So δ_k concentrates around its mean at fixed relative width ≈ 0.18. Neither a heavy tail nor a collapse.
- **The closure works on mature shell 1** (first moment to 2e−5 relative, variance to 1.6 %). **It fails on shell 3** (variance off by 45 %). There only two nonzero layers exist, and ρ jumps 0.99 → 0.71.

Reading (INFERENCE):
- The two-moment hierarchy is a faithful description, not a proof device.
- The decoupling defect E[δ²m₂]/(E m₂ E δ²) − 1 is again a covariance between past mass and the next-layer quotient: the same feedback as c_k one moment up.
- Proving its summability is Lemma D in L²(g) form. No bypass. Item 4 is closed as "closure valid as a model, no new leverage".
