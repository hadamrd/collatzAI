# L² geometry of μ_g: Poisson-kernel identity and the random-phase model (2026-12-21)

Prompted by the user: "maybe L2 could give us some sort of scalar product and a geometry".
Scripts: experiments/e260_poisson_identity.py and experiments/e261_coupling.py, all runs capped at 10 % CPU.

## 1. Identity (LEAN; VERIFIED to machine precision)

**LEAN (2026-12-22):** `BetPoisson.QgInf_poisson`, for g ≡ 2 mod 3, 0 ≤ θ < 1, infinite geometric letters. There n is shifted by one: Q_{n+1}, N = 3^n. `parseval_kap` is Σ_ξ|κ̂(ξ)|² = Q_n; `W_eq` is the A₂·Poisson form of W_θ.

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

**Shell-1 sharpening (2026-12-21; found by the fresh-agent re-review of overlap_locus §10, reproduced in e306).**
- Y is a unit, so log₄(1+3Y) ≢ 0 mod 3: (1+3x ≡ 1 mod 9 ⟺ 3 | x), so κ is supported on j ≢ 0 mod 3 (PROVED).
- In position space, W acts as A₂Σ_n r^{|n|} times translation by nℓ (r = θ²). In shell 1, ℓ is a unit mod 3, so along each ℓ-orbit the support pattern is (allowed, allowed, forbidden), period 3.
- The compressed Toeplitz form has a 2×2 Bloch symbol. At Bloch phase 0 it has diagonal (1+r³)/(1−r³) and off-diagonal (r+r²)/(1−r³). Its eigenvalues give

  A₂(1−r)²(1+r)/(1−r³) ≤ λ ≤ A₂(1+r)(1+r²)/(1−r³)   (0.714 ≤ λ ≤ 1.349 at ½; 0.684, 1.333 at 0.51).

- Status:
  - The upper bound is PROVED (paper) for the unprojected quotient (Perron–Frobenius: positive coefficients, so the maximum is at Bloch phase 0).
  - The lower bound at phase 0 is VERIFIED numerically only.
  - The layer-projected quotient is VERIFIED for k ≤ 6: sup 1.3275 (k = 3) increases to 1.34918 (k = 6) from below.
  - Wrong variant (all j allowed) gives back 5/3. Shell 2 also gives 5/3.
  - Sampled shell-1 λ_k (k ≤ 17) have max 1.148.
- The upper bound is still > 1 for every θ < 1 (it tends to 1 as θ → 1), so this tightens constants but does not by itself bound Q.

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
  - CORRECTION (2026-12-25, book review): arithmetic slip. With |X_k| ≤ 2A₂θ⁶/(1−θ⁶), A₂ + 2A₂θ⁶/(1−θ⁶) = A₂(1+θ⁶)/(1−θ⁶) = λ₁ exactly, so the X_k route gives the same threshold 0.5136486 as the one-step bound. The 0.512 came from freezing X at its θ = ½ value (0.032).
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

## 7. The archimedean spectral measure σ_g, and LE as an L⁴ (sum-product) statement (2026-12-21)

Prompted by the user's notes on "angles, a spectrum, and a way to move". Script: experiments/e267_le_gpu.py.

### 7.1 Angles (PROVED, restating §1)
Branches with odd letter difference are exactly orthogonal (sign character, disjoint residues). Only even differences 2c carry angles. Their pair weight is (A₂/3)θ^{2|c|}, which is the origin of the radius r = θ². The angle at difference 2c is the autocorrelation of κ at shift cℓ, along the single direction g².

### 7.2 The archimedean spectral measure (PROVED, paper; a direct consequence of §1 and the layer stability of §6.1)
- Layer k of κ_{n−1} sits at frequencies ξ = 3^{n−1−k}u, 3∤u. Its weight is |κ̂_k(u)|² and its atom is at e(uℓ/3^k), so the layer is independent of n.
- Define σ_g := Σ_{k≥0} Σ_{3∤u mod 3^k} |κ̂_k(u)|² δ_{e(uℓ/3^k)}, a positive **atomic** measure on the 3-adic rationals of the ordinary circle R/Z. Let σ_n be its truncation to k < n.
- §1 reads **Q_n = A₂·∫P_{θ²} dσ_n**, with σ_n(R/Z) = Q_{n−1}, where P is the Poisson kernel.
- Hence **sup Q < ∞ ⟺ σ_g is finite**. In that case it obeys the balance **∫(A₂P_{θ²} − 1) dσ_g = 0** (monotone convergence).
- Literal Bochner/spectral type gives nothing: the dual of Z₃ (the Prüfer group) is discrete, so every spectral measure there is pure point. The meaningful classification is where σ_g's archimedean mass sits:
  - g = −1: all mass at the point 1;
  - random-phase model: high layers equidistributed;
  - exceptional tree (§6.6): atoms crowd toward 0.
- g acts on frequencies by **dilation** ξ ↦ ℓξ, an automorphism of the dual group, not by rotation. For every unit ℓ the multiset {uℓ/3^k} is exactly equidistributed. So no Diophantine condition on ℓ alone exists. The small divisors come from the correlation between ℓ and κ_g, which itself depends on g: a self-referential cocycle (INFERENCE).
- The analogy with ×2×3-type questions (3-adic dilation seen through archimedean distance to 0) is closer than the almost Mathieu one (SPECULATION).
- Avila-type tools need a stationary cocycle f(Tᵏg). Our λ_k(g) is non-stationary along the tree. A renormalization T with λ_{k+1}(g) ≈ λ_k(Tg) is unknown (open).

### 7.3 Depth picture (PROVED identity; corrected direction)
- Q_n/A₂ is the Poisson integral of σ_n at the real point θ² of the disc.
- P_r ∗ P_s = P_{rs}. **Lowering θ moves toward the centre**, where the kernel is flatter: the heat flow runs forward. Raising θ sharpens the kernel onto the resonance at 1.
- θ > ½ lowers the kernel mean below 1 (A₂ < 1) but narrows its peak (width ≈ 1 − θ²).
- σ_g itself also depends on θ, so this is a guiding picture only.

### 7.4 Why L² closes and L⁴ does not (PROVED factorization; VERIFIED ≤ 1e−14 via the e267 check)
- On (Z/3^{k+1})^*, multiplication by g^{−a} is a translation, so for every character χ:
  **ν̂_{k+1}(χ) = S_θ(χ(g)) · κ̂_k(χ restricted to 1+3Z)**, with S_θ(z) = Σ_a P_a z̄^a.
- Consequence: every Fourier moment of ν_{k+1} is a sum over the layer spectrum of κ_k weighted by |S|^p.
- **p = 2 closes** because physical ℓ² is invariant under the injection y ↦ log(1+3y) (Plancherel on both sides): this is the Poisson identity, Theorem A, the product law.
- **p = 4 does not close** (observation; no theorem that no closure exists): that injection turns additive structure into multiplicative structure and does not preserve the Fourier ℓ⁴ norm.
- Deviation: λ_k − M̄_k = A₂ Σ_{c≠0} r^{|c|}[Φ_k(cℓ) − ρ_k(c)], where Φ_k(m) = Σ_{3∤u} p_u e(um/3^k), p_u = |κ̂_k(u)|²/Σ_layer|κ̂_k|², and ρ_k is the Ramanujan average over primitive phases.
- Independent-phase heuristic: E|Φ_k|² ≈ π_k := Σ_u p_u², the layer-normalized **multiplicative energy** of 1+3Y. It is the count of (1+3Y₁)(1+3Y₃) ≡ (1+3Y₂)(1+3Y₄), divided by δ_k².
- Prediction: E|λ_k − M̄_k| ≍ E√π_k. A flat spectrum gives π_k ≈ 2/|P_k| = 3^{1−k}, hence β = 3^{−1/2} = 0.577; β = 3^{−D₂/2} in general.
- **Reading (INFERENCE):** LE is an L⁴ statement about a self-similar measure seen through multiplicative characters, i.e. a sum-product phenomenon. This would explain why every L² route ends as "Lemma D in disguise".
- Literature to check before any claim (NOT yet SOURCED): Bourgain's sum-product theorem and exponential-sum estimates over subgroups in Z/q for arbitrary q (including prime powers).

### 7.5 Numerics at depth 12–13 (VERIFIED, e267; exhaustive over g mod 3^{K+1}; GPU recursion checked against brute force ≤ 2e−14, wrong variant fails; fresh-agent audit: no defect)
- E|λ_k − M̄_k|, θ = ½: k = 8..12: 6.221e−3, 3.616e−3, 2.106e−3, 1.250e−3, 7.273e−4. Ratios 0.584, 0.581, 0.582, 0.594, 0.582.
- θ = 0.51: 7.657e−4 at k = 12, with the same ratios.
- E·3^{k/2} = 0.505, 0.504, 0.512, 0.526, 0.530 (k = 6, 8, 10, 11, 12): close to 3^{−k/2}, drifting slightly slower. This revises §6.3's "≈ 0.56 ≈ ρ₀".
- **CORRECTION to §6.6 (exceptional tree, θ = 0.51, shell 1):**
  - The fraction of branches with S_j ≥ 0 decays at ratio 0.80, 0.78, 0.79, 0.75, 0.67, 0.67 (j = 7..12), i.e. faster with depth (3.4 % at j = 12).
  - The depth-7 estimate "dim ≈ 0.82" is not stable. The same formula gives ≈ 0.64 at j = 12 and is still falling. Do not quote 0.82.
  - The best shell-1 branch still climbs, ≈ +0.09/layer (S₁₂ = +0.988).
- All-shell max S_j and max λ only show the trivial g ≡ −1 branch.

### 7.6 Test of the L⁴ mechanism (VERIFIED, e267 with the PI output, exhaustive mod 3^12, k ≤ 11)
Decomposition: E|λ_k − M̄_k| = [spectral factor E√π_k] × [phase factor R_k].
- **Spectral factor:** E π_k·|P_k| = 1.00, 1.32, 1.55, 1.67, 1.81, 1.91, 1.99, 2.06, 2.11, 2.16, 2.18 (θ = ½, k = 1..11); θ = 0.6 is within 0.03 of this.
  - A Gaussian (chaotic) layer spectrum gives exactly 2 (E|X|⁴ = 2(E|X|²)²). The data approach 2 and overshoot slowly (+1.5 %/layer at k = 11).
  - This matches β ≈ 0.58 being slightly above 3^{−1/2}.
- **Phase factor**, with a parameter-free Gaussian prediction: Φ ~ N(0, π_k), independent over the lags c, gives R = √(2/π)·A₂·√(2r²/(1−r²)).
  - θ = ½: predicted 0.2913; measured R_k = 0.289, 0.287, 0.286, 0.285, 0.291 (k = 7..11). **Agreement ≈ 2 %.**
  - θ = 0.6: predicted 0.3266; measured 0.374, 0.385, 0.399, 0.410, 0.434 (k = 7..11). **Above the prediction and rising ≈ 3–6 %/layer.** At larger r the phases are not decorrelated.
  - Candidate cause (CONJ, to test): near-invariance of the layer spectrum under u ↦ 2u (g ≡ 2 mod 3), which correlates Φ(2ℓ) with Φ(ℓ).
  - E|λ−M̄| still decays at θ = 0.6, because the spectral factor shrinks ≈ 0.58/layer.
- **Reading:**
  - LE ⟸ (a) layer multiplicative energy π_k ≤ C(1+ε)^k·3^{−k} (near-Gaussian L⁴), and (b) a phase factor of subexponential growth.
  - (a) is a sum-product-type Fourier statement about 1+3Y. (b) is the self-referential coupling between ℓ(g) and κ_g.
  - At θ = ½ the data say (b) is pure decorrelation. At θ = 0.6 (b) carries real, slowly growing structure. This is the next thing to understand.
- Depth-13 LE (θ = ½, all 1 594 323 g mod 3^14, 1898 s GPU): E|λ_13 − M̄| = 4.302e−4, ratio 0.592. E·3^{k/2} = 0.543 at k = 13 (0.505 at k = 6).

### 7.7 Lag diagnostics: CORRECTION to §7.6, and the LE₂ form (VERIFIED, e267, k ≤ 10, exhaustive mod 3^12)
**CORRECTION (§7.6):** the 2 % agreement at θ = ½ with the "independent Gaussian phase" prediction is **not** evidence for that model. The model's ingredients fail:
- All shells: E Φ₁²/E π grows 1.00 → 1.75 (½) and → 2.18 (0.6) at k = 10, and corr(Φ(ℓ), Φ(2ℓ)) ≈ +0.39–0.66.
- Both effects come from the high shells, where v₃(ℓ) ≥ 1 folds the phases onto coarser layers.

Shell 1 only (no folding):
- corr(Φ₁, Φ₂) ∈ [−0.03, +0.04] for k ≥ 5. **The dilation hypothesis of §7.6 is FALSIFIED in shell 1.**
- E Φ₁²/E π = 0.30–0.42 (½) and 0.37–0.65 (0.6): below 1, slowly rising (≈ 1.04–1.10/layer). At its own phase ℓ(g) the layer spectrum of g is *less* resonant than at a random phase. That is a favourable self-reference.
- Kurtosis of Φ₁: 1.5, 2.5, 3.4, 6.2, 12, 30, 69, 166, 405 (½, k = 2..10), ≈ ×2.4/layer. The deviation is **intermittent**: carried by sparse sets of g (cascade picture, §6.5), far from Gaussian.
- The phase factor E|λ−M̄|/E√π in shell 1: 0.19–0.20 (½) and 0.25–0.30 (0.6).

**CONJ LE₂ (shell 1):** E_shell1 Φ_k(cℓ)² ≤ Cγ^k with γ < 1, uniformly over units c.
- LE₂ ⇒ LE in shell 1 (Cauchy–Schwarz, then the r^{|c|}-weighted sum over c) ⇒ the first-moment criterion of §6.3 there.
- Data (c = 1): γ ≈ 0.36 (½) and ≈ 0.37 (0.6), far below 1.
- LE₂ is a normalized 4-copy quantity: δ_k·Φ_k(ℓ) is the layer-k twisted-collision increment at twist g².
- Not new: the unnormalized variant Σ E|δ_{k+1} − M̄_kδ_k| < ∞ is e266's decoupling recursion, equivalent in strength to the per-shell Lemma D (annealed).

### 7.8 Top-digit identity for the phase sums (PROVED, paper)
- Fix g mod 3^k. Then κ_k, hence the layer spectrum p_u, is fixed, and so is ℓ₀ := ℓ mod 3^{k−1}.
- g ↦ g + j3^k changes g² by the factor 1 + 2jg^{−1}3^k. Since log₄(1 + 3^k Z₃) = 3^{k−1}Z₃, ℓ runs bijectively over ℓ₀ + 3^{k−1}t, t ∈ Z/3.
- e(u3^{k−1}t/3^k) = ω^{ut} depends only on u mod 3, and p_{−u} = p_u. Hence, for 3 ∤ c:
  **Φ_k(cℓ) = A₊(cℓ₀)ω^{ct} + conj(A₊(cℓ₀))ω^{−ct}**, with A₊(m) := Σ_{u≡1 (3)} p_u e(um/3^k).
  - E_t Φ_k(cℓ) = 0: this is §6.4's "only lags ≡ 0 mod 3 are predictable".
  - **E_t Φ_k(cℓ)² = 2|A₊(cℓ₀)|²**, exactly.
- Consequence: the whole martingale part of λ_k is a cube-root rotation of the half-spectrum sums A₊ evaluated at ℓ₀. ℓ₀ is measurable with respect to the same digits (g mod 3^k) as the spectrum, so the self-reference cannot be averaged away by the top digit.
- LE₂ (§7.7) ⟺ geometric decay of E_g|A₊,k(ℓ₀(g))|² (up to the predictable lags 3 | c).
- Data (shell 1): 2E|A₊|²/E π ≈ 0.30–0.42 (½) and 0.37–0.65 (0.6), against 1 for an independent phase.
- Next (theory): find the mechanism making ℓ₀(g) avoid the half-spectrum peaks of κ_g; and an exact recursion for A₊ along the letter expansion (Y = g^{−a}(1+3Y′) relates κ_k to κ_{k−1} through the multiplier S_θ).

### 7.8b LE₂ via two-digit averaging: set-up (orders 20, "resume LE2"; DRAFT plan, nothing proved yet)
- **Coordinates.** Write g = −4^m. The layer spectrum p_u at level k depends on m mod 3^{k−1}; the phase ℓ = 2m mod 3^k depends on m mod 3^k.
- **One-digit average (§7.8, PROVED).** Averaging over m ↦ m + t·3^{k−1} gives E_t Φ_k(cℓ)² = 2|A₊(cℓ₀)|². The spectrum stays fixed, so the self-reference survives.
- **Two-digit average.** Fix m₀ = m mod 3^{k−2} and average over m = m₀ + s·3^{k−2}, s ∈ Z/9.
  - s mod 9 moves the phase.
  - s mod 3 also moves the spectrum: the level-k multiplier uses z = e(mξ/3^{k−1}), which changes by e(sξ/3) on the top layer 3 ∤ ξ of κ_{k−1}.
- **If the spectrum were frozen**, the average would be E_s Φ_k² = 2Σ_{r∈{1,4,7}} |A_r|², with A_r = Σ_{u≡r (9)} p_u e(uℓ₀′/3^k): one more dephasing step.
- **Target lemma (LE₂-step).** An exact formula for E_{s∈Z/9} Φ_k(cℓ)² in terms of level-(k−1) spectral data and the top-layer rotation e(sξ/3). Then a contraction E_{2 digits} Φ_k² ≤ γ·E_{2 digits} Φ_{k−1}² + (small), with γ < 1 in shell 1.
- Data to match: γ ≈ 0.36 at θ = ½ (§7.7).
- **Kill.** The exact formula contains a term not controlled by level-(k−1) data, e.g. one depending on the self-referential phase at the same digits. In that case record that two-digit averaging fails for the same reason one-digit averaging does.

### 7.8c LE₂ two-digit averaging: result (e305; VERIFIED numerics, kill criterion met for the pointwise form)
- **Data.** e267 at K = 11, all 59,049 base residues (Φ_k = F1 now saved), θ = ½ and 0.51, shell 1. For each m₀ mod 3^{k−2}:
  - V2_k(m₀) = E_{s∈Z/9}Φ_k² (top two digits of m at level k);
  - V1_{k−1}(m₀) = E_{s mod 3}Φ_{k−1}² (top digit at level k−1).
  - Group means are exact uniform digit averages: the groups have equal size, and the global mean reproduces E Φ_k².
- **Mean ratio.** E V2_k / E V1_{k−1} = 0.36–0.37 for k = 5…10, at both θ (k = 4: 0.32). This is the known γ ≈ 0.36 (§7.7).
- **Pointwise ratio: no uniform contraction.**
  - The median of V2/V1 is 0.45.
  - The max ratio grows: 4.6, 53, 25, 110, 231, 5645 for k = 5…10 at ½ (13,583 at 0.51 for k = 10).
  - max(V2 − 0.36·V1)/E V2 grows about 1.65× per level: 1.3, 1.8, 2.8, 4.7, 7.6, 12.7.
- **L¹ forms: no decay.** corr(V2, V1) → 0.994 and the LS slope is 0.33, but the L¹ residual E|V2 − 0.33·V1|/E V2 stays at 0.45–0.50 for k = 5…10. The positive part E(V2 − γV1)₊/E V2 is 0.27, 0.20 and 0.16 for γ = 0.36, 0.5 and 0.7, flat in k.
- **Concentration.** The top 1 % of m₀ carry 14 % of the V2 mass at k = 7, rising to 31 %, 36 % and 37 % at k = 8, 9, 10. Both θ agree to 2 %. For k = 3, 4, 5 the worst m₀ is the residue of D2, E1, D2; from k = 6 on it is none of E1, D2, R1b, X5.
- **Verdict (kill criterion of §7.8b met).**
  - The two-digit average at a fixed m₀ is not controlled by level-(k−1) data at the same m₀, up to a small error. The non-decaying 48 % fluctuation and its growing concentration on a sparse set of m₀ are the cascade/exceptional picture (§6.6) seen at window width 2.
  - Any fixed-width digit average therefore inherits the intermittency. Pointwise control would need a window growing with k, which is LE itself (INFERENCE).
  - The 0.36 contraction exists only in aggregate over m₀.
- **What remains of LE₂.** It must be proved as an averaged statement whose error term is measured in a norm that sees concentration (e.g. an L^q bound on V2 with q < 1, or a large-deviation count of the m₀ where V2 > γ^k·t), not by a per-window inequality.
- **Tail count (e305, same data; VERIFIED).** Write x = V2_k/E V2_k over shell-1 m₀ (k = 4…10, θ = ½; 0.51 agrees within 5 %).
  - **The body is stationary.** Var log x is 1.60, 1.84, 1.43, 1.58, 1.50, 1.51, 1.54. It does not grow linearly in k, so this is not a multiplicative cascade in the bulk. P(x > 2) is stable at 0.08–0.09 from k = 6.
  - **The mean drifts off the body.** E log x falls from −0.58 to −1.14. E√V2/√(E V2) falls 0.89 → 0.70, about 0.96 per level. So the typical m₀ contracts at about 0.365·e^{−0.07} ≈ 0.34 per level, faster than the mean.
  - **The far tail consists of a few isolated m₀.** x > 30 and x > 100 hold 2–3 residues out of 1458 at k = 9 and 10, with the max x growing. These are the supercritical branches of §6.6.
  - Reading (INFERENCE): the contraction rate γ of E Φ² splits into a bulk part (stationary log shape, contracting at about 0.34) and an exceptional part (count × size of supercritical residues), whose mass share is rising (top 1 %: 37 % at k = 10).
    - If the share tends to 1, γ is a pressure: γ = lim (Σ over exceptional residues of V2)^{1/k}. Then LE becomes a thermodynamic-formalism statement about the branch tree of §6.6: pressure < 0 at ½ after the 3^{−k} normalization.
    - This is the first formulation of LE in which the exceptional set enters as a counted object rather than as an error. It is SPECULATION until the share is measured at K ≥ 12.
- **K = 12 check (θ = ½; VERIFIED).** k ≤ 10 reproduces K = 11 exactly, since Φ_k depends on m mod 3^k only. At k = 11:
  - The top-1 % share rises again: 0.14, 0.31, 0.36, 0.37, 0.41 for k = 7…11.
  - The body is unchanged: var log = 1.54, L¹ residual 0.49, slope 0.331.
  - E√V2/√(E V2) = 0.68, still falling.
  - Residues with x > 100 number 2, 3, 5 for k = 9, 10, 11, out of 1458, 4374, 13122. The count grows about 1.6× per level against 3× for all residues. Too few to fit an exponent.
  - The speculation survives one more level and remains SPECULATION. A real test needs the share at k ≥ 13 (K = 14 is about 4 h, deferred) or a direct count of supercritical branches.

- **V2 against the cumulative growth (e305; VERIFIED).** Let S(m₀) = Σ_{i=2}^{k−2} log λ_i, an exact function of m₀.
  - corr(log V2_k, S) = 0.67–0.76 at both θ (k = 6…11).
  - At θ = 0.51 the supercritical set {S ≥ 0} shrinks from 31 % to 13 % of residues (k = 6…10). Its mean x rises from 2.1 to 3.9, and it carries 67 % → 51 % of the V2 mass.
  - Regression log V2 = a_k + b_k·S + ε:
    - b_k ≈ 5.0–5.5 at ½ and 4.6–5.0 at 0.51, slowly falling;
    - R² ≈ 0.45;
    - the residual variance grows slowly, 0.61 → 0.85;
    - a lognormal residual undershoots E V2 by a factor rising from 1.02 to 1.48, so the residual is heavy-tailed too.
  - Reading (SPECULATION, recorded as I33): E Φ_k² ≈ c·E exp(b·S_{k−2}) with b ≈ 5. Then γ = 0.365 is an exponential moment, a pressure at exponent b ≈ 5 of the log-growth walk S, and LE becomes a large-deviation bound for S at that exponent.
    - Caution: S and V2 share layer history, so the correlation may partly be built in. b ≈ 5 is a fit, not a derived exponent.

- **CORRECTION (fresh-agent review of §7.8c, 2026-12-21; scripts in the session scratchpad review9/; mechanics verified to 5e−14 by brute force at K = 7).** The numbers above hold. Most of their reading does not.
  - **"No pointwise / L¹ contraction" is mostly an artefact of the window.** An independent-random-phase null with the data's own π̄ reproduces both symptoms:
    - L¹ residual 0.70, flat in k (data: 0.48, tighter than random);
    - max ratio 10 → 1700, a denominator effect (V1/E V1 is 1e−3 to 1e−6 at the argmax).
    - A fixed window of width 2 can never give a pointwise inequality, even in the most favourable world. The "kill" of §7.8b is therefore uninformative, not a structural obstruction.
  - **Wider windows contract pointwise.** Compare V_{w,k} (average over the top w digits) with V_{w−1,k−1}:
    - L¹ residual 0.48, 0.30, 0.15–0.20, 0.08–0.14 for w = 2…5, scaling about 3^{−w/2};
    - max ratio at w = 5 ≤ 0.8 for every k ≤ 11; at w = 4 ≤ 0.83 for k ≤ 9 (1.2, 1.4 at k = 10, 11). (VERIFIED by the reviewer; to be reproduced.)
  - **Decomposition V2 = π̄ × phase factor.**
    - The participation π̄_k/π̄_{k−1} contracts pointwise: L¹ residual 0.096 → 0.010, ratio 0.337, and 2·3^{k−1}·π̄ → 2.03 (the Gaussian value).
    - All the non-contraction sits in the phase factor V2/π̄, which grows about 1.07 per level (mean 0.33 → 0.45).
    - So γ ≈ 0.365 ≈ (1/3 dimension count) × 1.08. LE₂ needs the phase factor to grow by less than 3 per level.
  - **"Rising top-1 % share" is a sample-size effect** (the sample grows 3× per level; at k = 7, "top 1 %" is one residue). At a fixed subsample of 162 the medians are 0.14, 0.25, 0.10, 0.11, 0.13: no rise. Fixed-threshold tails are stationary or thinning, with Hill index about 1–1.6: a stationary power tail.
  - **The V2–S correlation is real but coarse.**
    - It survives the random-phase control: {S ≥ 0} would carry 13 % at random phase, against 51 % observed.
    - But sd(S) saturates at 0.17, and S is 95 % determined by m₀ mod 3^4. About 85–90 % of the correlation is a fixed mod-81 class effect.
    - Within classes the slope is 9, 12, 17 (mod 27, 81, 243): not one exponent.
  - **I33 is contradicted.** At ½, E e^{5S} stays at 1.29 (per-level ratios → 1.001), while E V2 contracts at 0.367 at both θ. γ is carried by the intercept (π̄ × phase factor), not by any moment of S. The "pressure" reading is withdrawn.
  - Surviving target (DRAFT): a pointwise wide-window lemma, V_{w,k} ≤ γ_w·V_{w−1,k−1} with γ_w < 1 for w ≥ 5. Equivalently, the phase factor E[Φ²/π̄] grows by less than 3 per level, uniformly over coarse classes.

- **Independent reproduction of the wide-window contraction (e313, K = 12, θ = ½; VERIFIED).** max_{m₀} V_{w,k}/V_{w−1,k−1} over shell-1 classes m₀ mod 3^{k−w}:
  - w = 5: 0.42, 0.38, 0.56, 0.55, 0.84, 0.63 for k = 6…11. This reproduces the reviewer's "≤ 0.8" (0.84 at k = 10).
  - w = 6: 0.36 … 0.49 (k ≤ 11).
  - **Caveat (new).** At fixed w the max ratio rises with k as the number of classes grows (an extreme-value effect): w = 4 gives 0.38, 0.60, 0.50, 0.72, 0.83, 1.20, 1.45 for k = 5…11, crossing 1 at k = 10.
  - The p99 is steadier (w = 4: 0.81–0.93; w = 5: 0.52–0.60).
  - So a pointwise lemma with a *fixed* window is unlikely to hold uniformly in k (INFERENCE). The usable form is a window w(k) → ∞, or a p-quantile (large-deviation) statement. Recorded as the LE₂ target in this form.

### 7.8d LE₂ stated in growing-window and quantile form (orders 22 main line; e319, K = 12, θ = ½; 2026-12-21)
Notation: V_{w,k}(m₀) is the average of Φ_k² over the top w digits (e313); classes m₀ mod 3^{k−w}, shell 1.

- **(LE₂-Q), mass-weighted quantile form.** ε_w(k;γ) := Σ_{m₀}(V_{w,k} − γV_{w−1,k−1})₊ / Σ V_{w−1,k−1}. The classes have equal size, so exactly E Φ_k² ≤ (γ + ε_w) E Φ_{k−1}².
  - Data (γ = ½): γ + ε = 0.574 (w = 2), 0.535 (3), 0.513 (4), ≤ 0.503 (5), 0.500 (w ≥ 6), flat for k = 8…11.
  - **Caveat (honest).** ε ≤ Σa/Σb = mean ratio, so LE₂-Q with γ = ½ follows trivially from the mean contraction 0.365, and conversely implies a mean contraction.
  - So LE₂-Q is a *restatement* of the L² content, not a reduction. It helps only if ε_w can be bounded class by class from local structure. Recorded as such.
- **(LE₂-W), growing-window pointwise form (CONJ, the real target).** For w(k) = ⌈log₃ k⌉ + c:

  max_{m₀} V_{w(k),k}(m₀) / V_{w(k)−1,k−1}(m₀) ≤ γ_c < 1 for all k.

  - Data (VERIFIED, k ≤ 11): c = 2: max 0.38–0.84; c = 3: 0.39–0.56; c = 4: 0.36–0.44. Compare fixed w = 4, which crosses 1 at k = 10 (e313).
  - Pointwise for every class ⇒ mean contraction ⇒ the L² content of LE (via §7.8a).
- **Why log₃ k.** If the class-wise deviation of the normalised top-digit average has sub-Gaussian tails at scale σ_w ≈ C·3^{−w/2} (the L¹ residual scales like this, §7.8c), then the max over 3^{k−w} classes is ≈ mean + C·3^{−w/2}·√(2(k−w) ln 3). This stays bounded iff 3^{w/2} ≳ √k, i.e. w ≥ log₃ k + O(1). INFERENCE; it matches the data, where c = 3 is flat.
- **Proof plan (DRAFT).**
  1. Factor V_w = π̄ × (phase factor) (§7.8c review). The participation ratio π̄_k/π̄_{k−1} contracts pointwise (L¹ residual 0.010). Prove this from the layer product law: π̄ is a deterministic function of the layer weights, with a Gaussian limit 2·3^{k−1}π̄ → 2.03.
  2. **Top-digit averaging is exact Parseval.** For k − w ≥ w, the top-w-digit subgroup of the units mod 3^k is {1 + 3^{k−w}t}. On it, x ↦ x^a is affine mod 3^k (since (1 + 3^{k−w}t)^a ≡ 1 + a·3^{k−w}t when 2(k−w) ≥ k).
     - So the top-digit average of Φ_k² is a *complete* character sum and evaluates to a sum of squared sub-layer coefficients. V_{w,k}(m₀) becomes an explicit positive quadratic form in the level-(k−w) data of m₀. Here w ≤ k/2 holds automatically for w ≈ log₃ k.
  3. LE₂-W becomes a comparison of two explicit quadratic forms per class: V_{w,k} vs V_{w−1,k−1}.
     - The ratio is ≤ γ if the "new top digit" coefficients are spread (no single sub-frequency dominates). This is a 3-adic analogue of a large-sieve inequality.
     - The needed input is a sub-Gaussian (or 2p-th moment with p ≈ log k) bound on the class-wise fluctuation. That is the named missing estimate.
  4. Union bound over 3^{k−w} classes with w = log₃ k + c.
- **Next.** Do step 2 exactly (a closed form for V_{w,k} as a quadratic form; check against e313 to 1e−12). That is the first falsifiable piece.

### 7.8e LE₂-W: the needed sum bound (orders 26, L; e323; 2026-12-21)
- **Exact Fourier form (VERIFIED, err ≤ 2e−16, k ≤ 9).** Let Φ̂_k(η) = 3^{−k}Σ_m Φ_k(m)e(−ηm/3^k) on Z/3^k (shell-1 restricted). For each class m₀ mod 3^{k−w}:

  V_{w,k}(m₀) = Σ_{r ∈ (Z/3^w)^*} \|F_{k,r}(m₀)\|²,  F_{k,r}(m₀) = Σ_{η≡r (3^w)} Φ̂_k(η) e(ηm₀/3^k).

  - **All the m-spectral mass lies on 3 ∤ η, exactly** (e323: 1.000 for k = 4…11). This is §7.8's E_tΦ_k = 0, so the classes 3 \| r drop out.
- **Honest kill check.** Written this way, LE₂-W is Σ_r\|F_{k,r}(m₀)\|² ≤ γΣ_{r'}\|F_{k−1,r'}(m₀)\|². That is the statement itself, so the Fourier rewriting alone is **tautological** and meets the kill criterion's spirit. "Complete character sum" gives exactness, not a bound. Content enters only through the layer recursion.
- **Decomposition through the recursion (DRAFT).** Φ_k(m) = Σ_u p_u(m) e(2um/3^k), with the spectrum p_u depending on m mod 3^{k−1}. So Φ̂_k(η) = Σ_u p̂_u(η − 2u): a phase part (frequency 2u) convolved with the m-dependence of the spectrum. LE₂-W follows from three named estimates:
  1. **(P) participation contraction, pointwise:** π_k(m₀)/π_{k−1}(m₀) ≤ (1+ε)/3, uniformly over classes. Data (§7.8c review): ratio 0.337, L¹ residual 0.010. It looks provable from the layer product law (π is a deterministic function of the layer weights).
  2. **(LS) the needed sum bound, a 3-adic large sieve at the self-referential phase.** For the frozen spectrum, with A_{k,r}(m₀) = Σ_{u≡r (3^w)} p_u e(2um₀/3^k):

     c₁ π_k(m₀) ≤ Σ_{r∈(Z/3^w)^*} \|A_{k,r}(m₀)\|² ≤ C₁ π_k(m₀),  uniformly in k and m₀, with C₁/c₁ < 3(1−ε)/(1+ε).

     - Two-sided because the comparison is level to level.
     - The random-phase value of the middle sum is π_k. Data: phase factor 0.33 → 0.45, growing about 1.07 per level. So the upper constant is not uniform yet; what is needed is growth below 3 per level.
  3. **(T) top-digit coupling:** p̂_u(ζ) for ζ ≢ 0 (mod 3^{k−w}) carries a fraction ≤ η_w → 0 of the spectral mass. That is, the spectrum depends only weakly on the top w digits of m (S_θ multipliers at the top levels).
- **Status.** (P) is plausibly provable. (LS) is the genuine sum-product-type content (cf. §7.4: an L⁴ / multiplicative-energy statement). (T) is testable. None of the three is equivalent to LE alone, but (LS) uniform in k is at least as hard as the pointwise phase-factor control. So the kill criterion is **not met in the strict sense**, but the hard core is identified as (LS).
- **Next test (needs spectra, not stored in the npz).** Dump p_u(m) per class from e267 at K ≤ 12. Measure C₁, c₁ in (LS) and η_w in (T) for w = log₃k + 3. This is a GPU job (one generator at a time, K ≤ 12).
- **Test of (P), (LS), (T) (e324 GPU + e325, K = 11, θ = ½, exhaustive; w = 1 exactness check VF₁ = E_tΦ² ≤ 2.6e−14).**
  - **(P) holds class-wise and uniformly (VERIFIED).** max_{m₀} π̄_k/π̄_{k−1} over classes mod 3^{k−w}:
    - w = 3: 0.36–0.39;
    - w = 4: 0.354–0.365;
    - w = 5: 0.348–0.355;
    - w = 6: 0.344–0.346 (k ≤ 10).

    The participation contracts at ≈ 1/3 in every class: a genuine pointwise contraction, and a candidate lemma in its own right.
  - **(LS) per m: FALSE.** VF_w(m)/π_k(m) has max 7.0, 21, 62 (w = 3, k = 8, 9, 10), growing ≈ 3× per level, and min → 0.01. The frozen phase sum at a single m is as intermittent as Φ (the self-reference sits in m itself).
  - **(LS) class-wise: no easier than LE₂-W.** max VF̄/VF̄_prev is 0.36, 0.38, 0.56, 0.67, 1.40 (w = 4, k = 6…10), tracking V/V_prev (0.60, 0.50, 0.72, 0.83, 1.20). Freezing the spectrum removes none of the difficulty.
  - **(T) top-digit coupling** \|V − VF̄\|/V: median 0.10–0.28, max up to 0.79, slowly falling in k at fixed w. Not small.
  - **KILL (orders 26 criterion met).** After factoring out (P), the needed bound is the class phase-factor bound

    max_{m₀} [V_w/π̄]_k / [V_{w−1}/π̄]_{k−1} ≤ γ/0.36 < 2.8,

    which is LE₂-W restated. The frozen-spectrum large sieve gives no independent handle: pointwise it is false, class-wise it is equivalent.
    - **Recorded:** the 3-adic large-sieve decomposition of LE₂-W is dead as a reduction.
    - **What survives:** (P), the uniform class-wise participation contraction at ≈ 0.35. It is a true, clean statement about the layer spectrum's L⁴ norm (no self-reference) and is worth proving as a lemma. It does not alone give LE.
    - The data still show the target (max ratio ≤ 0.56 at w = ⌈log₃k⌉ + 3), with the phase-factor growth ≤ 1.6 per level against 2.8 allowed.
- **Review of the kill (fresh agent, 2026-12-21).**
  - **VF code: CORRECT.**
    - It was rebuilt independently from e260.level_laws at K = 6 (error ≤ 2e−15 for w ≤ 5).
    - VF_w equals the explicit phase average E_s\|Σp_u e(u(ℓ+2s·3^{k−w})/3^k)\|² to 1.5e−15.
    - A K = 9 rerun matches the stored K = 11 table where they overlap.
    - The w = 1 check is exact but cannot see w ≥ 2 bugs; the brute force covers those.
  - **(LS) per m: FALSE at every w (strengthened).** max/min of VF/π is ≈ 265 at w = 5 and ≈ 85 at w = 6 (k = 10). Two-sided (LS) also fails class-wise: max/min VF̄/π̄ ≈ 38 at w = 6, k = 10.
  - **CORRECTION ("class-wise no easier than LE₂-W").** This was inferred from the w = 4 row only. At the program's window w = 5–6, the frozen class ratio is clearly easier than V:

    | w, k | VF̄ ratio | V ratio | (P) ratio |
    |---|---|---|---|
    | 6, 10 | 0.362 | 0.439 | 0.344 |
    | 5, 10 | 0.593 | 0.837 | 0.348 |

    The frozen phase factor grows only ≈ 1.05 per level at w = 6, so the excess sits in **(T)**.
  - **CORRECTION ((T) trend).** The (T) fraction rises with k at fixed w; it is not "slowly falling".
  - **CORRECTION to the line above (re-read of data/e325_K11.txt).** Both trends hold, for different statistics. The median of (T) *falls* at fixed w (w = 5: 0.235, 0.192, 0.171, 0.130, 0.101 for k = 6…10). Its max *rises* (0.31 → 0.76). The class-max of the frozen ratio VF̄/VF̄_prev also drifts upward at fixed w (w = 5: 0.34, 0.35, 0.36, 0.42, 0.59; w = 6: 0.33…0.36). This is the same extreme-value drift as V (§7.8c). So the frozen object is uniformly smaller, but it is not free of the class-max problem.
  - **Corrected status.**
    - The large-sieve reduction *as stated* (uniform two-sided (LS)) is dead.
    - The one-sided class-wise frozen bound is not refuted at w ≥ 5 (k ≤ 10).
    - So the remaining obstruction is (T): the top-digit dependence of the spectrum, median 0.10–0.28, max 0.79, rising.
    - The "V ratio = (P) × phase factor" bookkeeping is a tautology, so after (P) the content is LE₂-W's, now localized to (T) at w ≥ 5.
- **(P) has no extreme-value drift (e324 K = 11, θ = ½, shell 1; VERIFIED; e329, data/e329_K11.txt).**
  - Class-wise max (median) of π̄_k/π̄_{k−1}:
    - w = 3: 0.390 (0.349) at k = 7, falling to 0.353 (0.337) at k = 11;
    - w = 5: 0.355 → 0.346;
    - w = 8: 0.340 → 0.339.

    The max *decreases* toward 1/3 as the number of classes grows. This is the opposite of V and VF̄, whose class max drifts up (§7.8c, the e325 table).
  - The unnormalized class energy δ_k²π_k (class average) has ratio range 0.322–0.346 (w = 5) and 0.334–0.340 (w = 7) at k = 11.
  - The class-averaged δ_k ratio is 1.000 ± 0.001 for w ≥ 3 (the digit martingale of §6.4: E[λ | F] = M̄ + X with X tiny).
  - Shell-1 E π_k|P_k|: 1.739, 1.812, 1.882, 1.940, 1.976, 2.010, 2.032 (k = 5…11). The per-level ratios 1.042, 1.039, 1.031, 1.019, 1.017, 1.011 decay roughly geometrically (≈ 0.75), so the extrapolated limit is ≈ 2.06, near the complex-Gaussian value 2 (INFERENCE: L⁴ dimension of the layer spectrum = 1).
  - **K = 12 extension (e324 K = 12, 313 s GPU; data/e329_K12.txt, e325_K12.txt).**
    - At k = 12 the class max (median) is 0.3485 (0.3364) for w = 3, 0.3445 for w = 5 and 0.3379 for w = 8. It is still falling.
    - The shell-1 E π|P| is 2.050 (ratio 1.0090).
    - In e325 at k = 11:
      - LE₂-W at w = 6 gives a max V ratio of 0.488;
      - the (T) median is 0.152 / 0.116 / 0.107 / 0.126 for w = 3…6 (stable);
      - the (T) max is 0.80–0.83.
  - **Reading.** Of the three pieces, (P) is the one that is uniform and improving with k.
- **Lemma CE (class energy = joint energy with the derivative coordinate). PROVED (paper); VERIFIED exact (e330); fresh review pending.**
  - **Setting.** Fix level n with N = 3^{n−1}, and let L = log₄(1+3Y) ∈ Z/N. The layer energy is E(g) = Σ_{3∤u}\|κ̂_g(u)\|⁴. Take the class g_t = g₀(1+3^h t), t ∈ Z/M, M = 3^{n−1−h}, and assume **2h ≥ n−1**.
  - **Statement.**

    mean_t E(g_t) = (1/M)·Σ_{3∤u}Σ_{v mod M} \|μ̂_{g₀}(u,v)\|⁴,

    where μ_{g₀} is the joint law of (L, ζ) at the single point g₀ and ζ = −dl(1 − 3^{h+1}ZW^{−1})/3^h mod M.
  - Here Z = Σ_i 3^i A_{i+1} g₀^{−A_{i+1}} = −g·∂Y/∂g is the derivative variable. It satisfies the self-similar rule (Y,Z) = g^{−a}(1+3Y′, a(1+3Y′) + 3Z′).
  - *Proof.*
    1. x^{−A} ≡ 1 − A3^h t mod 3^{2h}, so Y_t ≡ Y₀ − 3^h tZ mod 3^{n−1}.
    2. log₄(1+3^{h+1}y) is linear in y mod 3^{2h+1}, so L_t ≡ L₀ − 3^h tζ mod N.
    3. Expand \|κ̂_t(u)\|⁴ over four copies. Averaging over t gives the indicator of Δζ ≡ 0 mod M (3∤u). That is the 2-D Parseval. ∎
  - **Checks (e330).**
    - Brute force over the M class members vs the 2-D formula: rel. err ≤ 7e−16 at n = 5 (h = 2) and n = 7 (h = 3), θ = ½ and 0.6, g₀ ∈ {2, 5, 8, 11, 26}.
    - Wrong variant (no ζ constraint, i.e. g₀ alone) fails by 6–94 %.
    - Control with the hypothesis violated (n = 7, h = 2): err 2–5e−3, so 2h ≥ n−1 is needed.
  - **What it buys.** The class-averaged (P) at window w (h = k−w+1) becomes a **single-point, phase-free** statement: the 2-D layer energy of the self-similar pair (log W, ζ) contracts by about 1/3 per level. The self-referential phase ℓ(g) is gone, and the top-digit average has become an extra coordinate. This is the 4th-moment analogue of §7.8d step 2 (top-digit averaging is Parseval).
  - **What it does not buy.** The pair measure is still seen through multiplicative characters (the sum-product content of §7.4). So (P) is now a clean single-g L⁴ statement for a 2-D self-similar measure, but it is not proved.
  - Lean candidate (finite, exact): the identity at the level of finite sums (next session's lemma; prior-art grep needed).
  - **CORRECTION (fresh-agent review, 2026-12-21).**
    - **Identity: CORRECT.** The binomial step is exact mod 3^{2h}, and the log step is linear mod 3^{2h+1}. The quadratic binomial term makes **2h ≥ n−1 sharp**: the boundary cases (7,3) and (9,4) are exact to 6e−16, while (6,2) and (8,3) fail at 3e−4 to 7e−2.
    - Independent checks: a Monte Carlo of the joint (Y,Z) law gives TV ≤ 0.005 (sampling noise); the pushforward of μ equals the law of L at each g_t pointwise (3e−17); e330 is exact for n ≤ 9.
    - **"What it buys" is OVERSTATED and withdrawn.**
      - For 3∤u, μ̂(u,v) = κ̂_{g_t}(u) with t = −vu^{−1} mod M, term by term. So CE is a **Fourier-slice relabelling**: the 2-D spectrum is the class's M one-dimensional spectra stacked together, not a reduction.
      - It covers the *unnormalized* class energy, not π̄ = E_t[E/δ²]. δ varies by 1.5–1.8× within a class, and E[π] differs from E₂/D₂² by 2.5–3.8 %.
      - "Phase-free" adds nothing, since (P) never contained ℓ(g).
      - It needs w ≤ k/2 + 1. The e329 rows with w = 8 (k ≤ 12) are outside the lemma.
    - The mechanism is the 4th-moment version of §7.8 / §7.8d step 2 (top-digit average = complete sum), so it is not new in substance.
    - Correct label: **Lemma CE, an exact Fourier-slice identity (PROVED paper, VERIFIED); it restates the unnormalized class energy and does not reduce (P).** Still a cheap finite Lean target.
    - Test-design flaw: g₀ = 8, 26, 80 lie in the same class, not in different shells.
- **Orders 28, P(2): the closure test (2026-12-21).**
  - The 4th moment does not close on a small state space. The letter step W = 1 + 3g^{−a}W′ does not preserve the 4-copy relation W₁W₂ ≡ W₃W₄ (the "p = 4 does not close" observation of §7.4). The only exact finite recursion is the transfer operator on the 4-copy joint law, with 3^{4k} states, whose size grows with k.
  - **Empirical check for a hidden small closure (Prony, e331 on e324 K = 12, data/e331_K12.txt; exact data to 1e−14).**
    - The shell-1 mean layer energies E_k have ratios 0.347, 0.344, 0.340, 0.339, 0.337, 0.336 (k = 7…12).
    - Best linear recurrences of order 1–4 leave relative residuals 3.5e−3, 8.4e−4, 1.3e−3, 3.5e−4, with unstable roots (0.350; 0.349 / −0.23; …).
    - All-g data: residuals 4e−2 … 6e−4.
    - So there is **no linear recurrence of order ≤ 4**, i.e. no small closed state space visible.
  - **Verdict on the kill criterion.** The leading rate is 1/3-ish: 0.336 ≈ (1/3)(1.009), drifting down. But P(2) fails earlier, at the *closure* step: there is no k-uniform finite recursion whose eigenvalue could be computed. The honest operator is the 4-copy operator, and its contraction rate *is* (P). Recorded as: **P(2) as posed is not available. (P) stays an L⁴ / sum-product statement (§7.4).**
  - P(3) tools.
    - Postnikov's formula (χ on 1+pZ = additive character of the p-adic log) is what our log₄ coordinates and Lemma CE already use. It gives linearization at high levels (2h ≥ n−1), never across all digits.
    - p-adic stationary phase for analytic phases (Iwaniec–Kowalski ch. 12, to be checked against the book before any use) evaluates *complete* sums. The layer spectrum of a self-similar measure is not a complete sum, so stationary phase applies only to the fixed kernel K_k (the §7.8e speculation), not to the 4th moment itself.
    - So no tool closes (P) directly. INFERENCE.
 The obstruction to LE₂-W is entirely the phase-factor/(T) part, which is where the self-reference lives.
  - **Proof idea for (P) (SPECULATION; literature not checked).** κ̂_{k+1} = K_k·(S_θ ⊙ κ̂_k), where K_k(u,ξ) = Σ_{σ,j} e(ξj/3^k)e(−u·log₄(1+3σ4^j)/3^{k+1}) is a fixed mixed exponential sum modulo a prime power. Such sums have exact stationary-phase evaluations. Lead, from secondary sources only (arXiv 2311.17706, 2508.11231): Cochrane–Zheng's p-adic stationary phase gives closed forms mod p^m for *rational* phases, and Cochrane–Granville (arXiv 2604.02614) refine it to explicit bounds for mixed sums. Caveat: our phase j ↦ log₄(1+3σ4^j) is 3-adic analytic, not rational, so the theory applies only by analogy. The primary paper has not been read. A near-Gaussian L⁴ of the image would then follow from the critical-point structure of K_k. Not pursued yet.

### 7.9 Link to the affine pair operator (cross-reference; nothing new claimed)
- LEAN `BetPoissonElem.Q_twist_expansion` (2026-12-21): Q_{n+1} = 3^{n+1}Σ_{a≡b (2)} P_aP_b C_n(|a−b|/2), where C_n(c) is the overlap of the level-n law with its image under the affine map T_c(y) = g^{2c}y + (g^{2c}−1)/3.
- The family {C_n(c)} does **not** close under one more letter step. Expanding C_{n+1}(c) produces overlaps along general affine maps y ↦ uy + b: the additive "1+" in Y = g^{−a}(1+3Y′) breaks the pure twist family. This is the algebraic face of §7.4 (L² closes one step; nothing beyond).
- The family that does close is indexed by the affine group. That is **already in the repo**: LOG ≈ line 501 (C_n(ψ) for affine isometries ψ), the pair transfer operator 𝓛 (`lq_3adic.md` §9, LEAN `PairRec.lean`), and the pair chain of outline §5d.
- The ×2×3 / Einsiedler–Lindenstrauss analogy of §7.2 was also raised before (LOG ≈ line 2301). §7.2's version (dilation on the frequency side, archimedean distance to 0) is a restatement, not a new connection.
- What the two pictures add to each other:
  - The Poisson twists are the one-step image of the diagonal pair state.
  - LE₂ (§7.7) is a statement about the pair chain started at the lag-1 twist state (u = g², b = (g²−1)/3), compared with the random-phase surrogate (u an independent unit).

### 7.10 Resolvent form of the Poisson identity (PROVED, paper, elementary; VERIFIED 8.9e−16, e272)
- Let f_n be the law of Y mod 3^n, a vector on [0, 3^n).
- Let T(y) = (g²(3y+1) mod 3^{n+1})/3. It is a permutation of [0, 3^n), with T_c = T^c.
  - CORRECTION (2026-12-25, book review): typo; T(y) = (g²(3y+1) mod 3^{n+1} − 1)/3 (as in workstream0 and `BetTwistPerm`: 3·T_c(y)+1 = g^{2c}(3y+1)).
- Let (Uf)(y) = f(Ty), a unitary permutation operator, and R = (I − θ²U)^{−1}.
- Even letters a = 2i act on the class x ≡ 1 (mod 3) as U^i; odd letters a = 2i+1 act on x ≡ 2 as U^i (`BetParity`, `BetTwist`). Summing the geometric weights:

  **Q_{n+1}/Q_n = 3(1−θ)²(1+θ²) · ‖(I − θ²U_g)^{−1} f_n‖² / ‖f_n‖²**

  - The even part is (1−θ)θ·UR f and the odd part is (1−θ)·R f; ‖URf‖ = ‖Rf‖.
- This is the Poisson identity with no Fourier analysis and no discrete logarithm. Its spectral form is §1, because A₂(1−θ⁴) = 3(1−θ)²(1+θ²).
- **Harnack band, operator proof.** (1−θ²)‖h‖ ≤ ‖(I−θ²U)h‖ ≤ (1+θ²)‖h‖ for unitary U gives 3(1−θ)²/(1+θ²) ≤ Q_{n+1}/Q_n ≤ 3(1+θ²)/(1+θ)².
  - The upper bound for the ratio Q_{n+1}/Q_n is LEAN for finite alphabets (`BetGrowth.Q_succ_le`, via Cauchy–Schwarz). It is not a Lean bound on λ_k (§6.2's λ-band is stronger, and stays PROVED paper). The factor 3ρ₀ is the infinite-alphabet limit.
  - Equality on top ⟺ U f_n = f_n, i.e. f_n is invariant under multiplication by g² (the barrier g = −1).
- **Reading.** Growth above 1 means f_n has a large component near the eigenvalue 1 of U_g, i.e. is nearly g²-invariant. Lemma D (a.e. boundedness for θ > ½) says that for almost every g the level laws do not stay correlated with their own g²-twist.
- Wrong variant (resolvent radius θ instead of θ²) fails by ≥ 0.65.
- **Lean route** to the full identity, avoiding ZMod DFTs: T_c = T^c, then the finite "Pythagoras" form Q_{n+1} = 3^{n+1}(‖Σ_i P_{2i}U^i f‖² + ‖Σ_i P_{2i+1}U^i f‖²), then the infinite-letter limit.

### 7.11 Lean route to the resolvent form; spectral reading of monotonicity (2026-12-21)
- **LEAN** (`BetTwistPerm`, replay passed; e274 audit, wrong variants fail; fresh-agent audit: no defect).
  - For g coprime to 3: 3·T_c(y)+1 = g^{2c}(3y+1) mod 3^{n+1}.
  - T_{c+d} = T_d ∘ T_c, and T_c = T_1^[c] on [0, 3^n).
  - T_c maps [0, 3^n) injectively into itself, so Σ_y F(T_c y) = Σ_y F(y).
  - Hence U_g f = f ∘ T_1 is norm-preserving (a one-line corollary, not stated as a separate theorem).
- **LEAN** (`BetPythagoras`, replay passed; e275 audit: 3528 exact checks, four wrong variants fail).
  - autocorr: Σ_y f(T_i y)·f(T_j y) = C_n(|i−j|).
  - Q_pythagoras (g ≡ 2 mod 3, any finite letter weights): Q_{n+1} = 3^{n+1}(‖ψ₀‖² + ‖ψ₁‖²), with ψ_p = Σ_{a<L, a≡p (2)} P(a)·U^{⌊a/2⌋} f.
- **LEAN** (`BetGeomRes`, replay passed; e276: 20664 exact checks, four wrong variants fail; fresh agent: no defect, L → ∞ wording relabelled).
  - If P(0) = 0 and P(2i+2) = θP(2i+1), then E_{m+1} = θ·O_m∘T_1, so Q_{n+1} = 3^{n+1}(‖O_L‖² + θ²‖O_{L−1}‖²) (finite alphabet, g ≡ 2 mod 3).
- **LEAN** (`BetGeomResInf.QgInf_geom_resolvent`, replay passed; e277 against the independent e260 law: 2.2e−15, four wrong variants fail; fresh agent: no defect; e260 = lawInf confirmed by direct word enumeration).
  - Infinite geometric letters, g ≡ 2 mod 3, 0 ≤ θ < 1: QgInf_{n+1} = 3^{n+1}(1+θ²)·Σ_y O_∞(y)², with O_∞(y) = Σ'_{a odd} P(a)·lawInf_n(T_{⌊a/2⌋}y).
  - The identification O_∞ = (1−θ)(I−θ²U_g)^{−1}f_n is a one-line Neumann-series step (INFERENCE-level bookkeeping, not stated in Lean).
- (superseded by the two LEAN items above) **PROVED (paper; not yet in Lean): specialization.** For the geometric letters a ≥ 1, ψ₁ = (1−θ)(I−θ²U)^{−1}f and ψ₀ = θUψ₁ (infinite alphabet). This is the resolvent form of §7.10. The finite-L version has boundary terms; the limit needs the BetKinf pattern.
- **PROVED (paper), a corollary of §7.10 and `BetAE.QgInf_mono`.** Let μ_n be the spectral measure of f_n for the unitary U_g at level n. Then
  - Q_{n+1}/Q_n = A₂·∫P_{θ²} dμ_n (P_r(ω) = (1−r²)/|1−rω|², with Haar mean 1);
  - monotonicity forces ∫P_{θ²} dμ_n ≥ 1/A₂ at every level and for every g;
  - so f_n is never spectrally Haar-generic for U_g when θ > ½ (A₂ < 1);
  - at g = −1 (U = I, μ = δ₁) the ratio is A₂(1+θ²)/(1−θ²) = W(1) = 5/3 at θ = ½, which is the barrier.
  - Lemma D is equivalent to: for a.e. g, the excess ∫P_{θ²}dμ_n − 1/A₂ is summable in n (an equivalent restatement; INFERENCE that this is the natural form, not new content).
- The full Poisson identity in Lean is then the cycle decomposition of U_g. The orbits are the cosets of ⟨ℓ⟩ in ℤ/3^n, with ℓ = log₄ g², and the DFT runs on each cycle. That is the next, heavier Lean target.

### 7.12 The layer product law in resolvent form (PROVED, paper; a restatement of §6 in cycle coordinates, nothing new claimed)
- Reduction mod 3^n intertwines the twists at levels n+1 and n, so lifts and their orthocomplement are both U_g-invariant.
- Write f_{n+1} = ⅓π*f_n + h_{n+1} with h ⊥ lifts. Then:
  - δ_{n+1} = 3^{n+1}‖h_{n+1}‖²;
  - δ_{n+2} = 3^{n+2}(1−θ)²(1+θ²)‖(I−θ²U)^{−1}h_{n+1}‖²;
  - λ_{n+1} = A₂·∫P_{θ²}dν_{n+1}/ν_{n+1}(𝕋), where ν_{n+1} is the spectral measure of the new layer h_{n+1}.
- ν lives on the primitive 3^{n+1−v}-th roots of unity, v = v₃(log₄ g²), the eigenvalues new at this level. M̄ is the uniform average of A₂P_{θ²} over them (ma(k) = A₂(1+r^{3^k})/(1−r^{3^k}) is the average over all 3^k-th roots).
- So **LE says:** on average over g, the new layer's spectral measure is equidistributed over the new primitive roots (INFERENCE: the same content as §6, in the coordinates in which Lean now works).
- Lean plan: workstream0 "Next lemma".

### 7.13 The Collatz generator g = 2 against the layer model (2026-12-21; e283, e284; director's orders (16) items 1–3)
- **Cross-check.** e283 (log-coordinate recursion, one g, depth 18, 12 s) reproduces the old-PC law17 values exactly: Q₁₇(2) = 9.156767868 vs c₁₇ = 9.1567688, δ₁₈ = 0.4722335 vs s₁₈ = 0.4722335 (VERIFIED). Also Q vs the e260 fold ≤ 2e−15; the shell-1 exhaustive mean of λ_k/M̄_k = 1.000 (k ≥ 4; k = 3: 1.003, the known bump).
- **θ = ½ (VERIFIED, k ≤ 17).**
  - λ_k(2)/M̄_k > 1 for every k ≥ 7.
  - The excess 0.00167 (k = 10) → 0.00088 (k = 17) decays at ≈ 0.88–0.89/layer.
  - Σ_{k≤17} log(λ_k/M̄_k) = +0.00765.
  - Extrapolated limit of Π λ_k/M̄_k: 1.0142 if the excess decays geometrically, 1.011 if linearly. So σ(2) ≈ 0.4737–0.4753 against the model's 0.468636.
  - Consistent with the director's 1.014 and with σ ≈ 0.475 ± 0.002 (sigma_status), not sharper (INFERENCE).
- **Percentile of λ_k(2) among shell-1 g (sampled, NS = 3000 → 40).**
  - θ = ½: 47 % (k = 6) → 87 % (10) → 97 % (12) → above every sample for k ≥ 14; z = +3.7 (k = 13), +17 (k = 17).
  - θ = 0.51: the same climb (z = +2.4 at k = 13, +14 at k = 17).
  - Typical generators concentrate on M̄_k at ≈ 0.58/layer (LE), while g = 2 keeps a coherent positive excess decaying only at ≈ 0.89/layer.
  - **g = 2 is an increasingly extreme outlier in the layer quotients, yet still converging** (VERIFIED).
- **θ > ½ (VERIFIED, k ≤ 17).**
  - At θ = 0.501, 0.505, 0.51, 0.55, 0.6, λ_k(2) < 1 for all k ≥ 4, so δ_k(2) decreases. λ_k(2)/A₂ − 1 = +0.00086, +0.00082, +0.00076, +0.00033, −0.0005 at k = 17 (A₂ = M̄_∞).
  - So g = 2 is on a good branch just above ½ (Q_n(2) bounded if the decaying excess persists; INFERENCE), not on an exceptional branch.
  - The cumulative Σ log(λ/M̄) is negative for θ ≥ 0.505 (early layers below the model) and positive at 0.501 (+0.0042).
- **Mechanism hypothesis (INFERENCE).** For g = 2, ℓ = log₄ g² = 1: U_2 is the unit shift in log coordinates, a single 3^n-cycle. The low log-frequencies of κ̂, where its mass sits, land at the smallest phases ξ/3^k, near the Poisson peak at 1. A generic ℓ scatters them. Prediction for item 4: on 2 + 3^k j, ℓ ≡ 1 to depth ≈ k, so the excess should persist to level ≈ k and then randomize.
- **Item 3 (e284, n ≤ 10).**
  - **Ladder identity** (PROVED paper, any g ≡ 2 mod 3; VERIFIED ≤ 4e−17 for 12 g): f_{n+1} vanishes on x ≡ 0 mod 3. On x ≡ 2 it is (1−θ)R_n f_n, and on x ≡ 1 it is θ(1−θ)U_n R_n f_n, each pulled back to level n. These are the ψ vectors of `BetPythagoras`, and the "c R r" form holds with r = f_n at the lower level.
  - **3a.** With r = (I−θ²U)f at the same level the double-resolvent growth formula is a tautology. The cross-level version (growth_{n+1} = K‖R_n²f_n‖²/‖R_nf_n‖²) is **REFUTED**: it overshoots by exactly the Cauchy–Schwarz factor, ≈ 1.14 for every g tested (1.455 vs 1.215 at n = 1; 1.241 vs 1.080 at n = 9, g = 2).
  - **3b.** ‖R²r‖²‖r‖² ≥ ‖Rr‖⁴ holds for every r and g (PROVED, paper: R is normal, so it is Cauchy–Schwarz). Applied within one level it would make the growth ratios nondecreasing, while they decrease to 1. The gain is lost in the cross-level gluing. So log-convexity is no growth mechanism.
  - **3c.** The spectral mass of f_n near eigenvalue 1 is 3× Haar (|φ| < 1/27: 0.221 vs 0.074 at n = 9). That is typical: comparators give 0.196–0.248, and r_n gives 0.185 vs 0.179–0.197. At n ≤ 10 the gross spectral profile of g = 2 is not special. The outlier status above shows only at k ≥ 12 and in the fine layer quotient.
  - **3d.** The ladder structure is identical for every g ≡ 2 mod 3 (the derivation never uses g = 2). The "(4,5), (6,7)" line was not run: in this project's 3-adic family it has no unambiguous reading (likely the 5-adic and 7-adic analogues g = p − 1, which need a separate code base). Deferred.

### 7.14 Height test, layer spectrum, neighbours, rates (director's orders (17); e285, e286; 2026-12-21)
- **CORRECTION to the mechanism hypothesis of §7.13** (ℓ(2) = 1 puts the low log-frequencies on the Poisson peak). It is not supported: items 1–2 below contradict it.
- **Item 1, height test: FALSIFIED** by the pre-registered criterion ("falsified if only g = 2 stands out").
  - Layer tables at θ = ½ and 0.51, k ≤ 17, for g = 2^m (m = 5, 7, 11, 13; ℓ = m; shell 1) and g = 2^{−1}, 2^{−5} ∈ ℤ₃ (ℓ = −1, −5).
  - At k = 15–17 all six are typical among shell-1 generators: percentiles 3–95 %, |z| ≤ 2, excess ≤ 3e−4 in modulus with changing sign.
  - ℓ = −5 is high up to k = 13 (98 %, z = +2.2), then typical.
  - g = 2 alone climbs to z = +17 (½) and +14 (0.51) at k = 17 (VERIFIED; samples NS = 40–3000 per level, so z at k ≥ 14 is rough).
  - So the excess of λ_k(g) is not controlled by the archimedean size of ℓ(g). The height conjecture of item 5 is not stated.
- **Item 2, layer spectrum (k = 12, θ = ½; e286): VERIFIED negative.**
  - For g = 2, 2⁵, 2^{−1} and three random g, the spectrum S_u = |κ̂_k(u)|² has the Haar share on |u| < 3^{k−j} (j = 1..5) to ±1 %, and the same holds in phase. It is not concentrated at small u for any g.
  - The excess λ_k − M̄_k = Σ_shell (W − W̄)(p − 1/N) comes from the coarse phase shells |φ| > 1/81 (j ≤ 3) as ≈ 0.5 % modulations, not from the fine phases near the peak.
  - At a single level g = 2 is not unique: a random g gives +0.00118 against +0.00144 at k = 12. g = 2 and g = 2^{−1} have identical Poisson weights (ℓ = ±1) but excesses +0.00144 and +0.00022: the difference is in S(g), not in the phase map.
- **Item 3, neighbours 2 + j·3^k (k = 2..8, j = 1, 2): VERIFIED.**
  - λ_i agrees with λ_i(2) for i ≤ k − 1, which is forced since λ_i depends on g mod 3^{i+1}.
  - After that the neighbours turn typical within a few levels: crude turn-off (|λ_i − λ_i(2)| > 0.5 sd onward) at levels 5–13, no clear trend in k. 2 + 3² shadows 2 up to i = 10.
  - None keeps the excess: it is a property of the exact point 2, not of a 3-adic neighbourhood.
- **Item 4, rates (g = 2, k = 12..17, e285_rate_table): no single number.**
  - θ = ½: successive excess ratios 0.948, 0.896, 0.912, 0.893, 0.881, still drifting down. The σ slow-mode fits (k ≤ 19) gave 0.82–0.85. At ½, M̄ = 1, so this excess is (s_{k+1} − s_k)/s_k: the same quantity as the slow mode by construction, and "0.89" is pre-asymptotic.
  - θ = 0.51: 0.95 → 0.905, drifting.
  - θ = 0.55: the excess changes sign near k = 14, so there are two components: fast negative, slow positive.
  - θ = 0.6: one fast negative component, ratio 0.68 → 0.64, approaching 1 − θ² = 0.640 (the 2Z+1 loop rate; suggestive only).
  - At ½ the slow rate is not 1 − θ² = 0.75, consistent with sigma_status ("X rate = slow mode" FALSIFIED).
- **Reading (INFERENCE).** What singles out g = 2 is algebraic, not Diophantine. The candidate is the exact pair-state self-loop 2Z+1 (ψ(x) = 2x + 1 commutes with φ₁, fixed point −1; LEAN `loop_2z1`), which carries ≈ 98 % of D_k (sigma_status). A test: does the analogous dilation exist and carry mass for other g, and does its absence explain why 2^m, 2^{−1} and the neighbours are typical?

### 7.15 Overlap points and CONJ-R (director's orders 18–20; details in overlap_locus.md)
- **LEAN.** Two explicit exceptional points above ½:
  - D2, root of x³ + x² + 3 (`BetOverlap.D2_exceptional`, θ ≤ 0.501);
  - E1, root of x² + x + 3 (`E1_exceptional`, θ ≤ 0.505).
  - Both are roots of low-height, trinomial-like polynomials. They agree with 2 to only 1 and 2 digits (D2 ≡ 5 mod 9, E1 ≡ 2 mod 9).
- **LEAN `BetHeight.root_sep_eq`.** Every overlap root ρ of a pair of length k and total A has |ρ − 2|₃ > 3^{−k}2^{−A}.
- **Orders 19.**
  - G: no ergodic invariance (g⁻¹, g⁵, g⁷, 4g).
  - T: both formulations reduce to LE.
  - S: no sharpening.
  - E: the m-fold determinant gives nothing beyond pairwise.
  - **Standing wall:** where the layer spectral mass sits, i.e. how much mass ν puts near the resonant roots. The supremum of the layer quotient is W_θ(1) = 3ρ₀ > 1 for every g.
- **CONJ-R.** Suppose g ∈ 2 + 3Z₃ and C ≥ 1 are such that, for every pair of distinct words (w, w′) of equal length k and equal total A, every root ρ ∈ Z₃ of P_{w,w′} satisfies |g − ρ|₃ ≥ C^{−1}3^{−k}2^{−A}. Then θ_c(g) = ½, i.e. sup_n Q_n(g) < ∞ for every θ > ½.
  - H proves the hypothesis for g = 2 with C = 1. So CONJ-R ⇒ θ_c(2) = ½.
  - **How restrictive is the hypothesis (e301, VERIFIED for short pairs, INFERENCE beyond)?** Fraction of random shell-1 units satisfying it with C = 1:

    | pairs used | fraction | median margin |
    |---|---|---|
    | L ≤ 4 (300 units) | 0.953 | −2.79 |
    | L ≤ 5 (40 units) | 0.900 | −2.20 |

    - The margin is max over pairs of v₃(g − ρ) − (k + A log₃2).
    - The fraction falls with L. A covering heuristic with unrestricted letters, Σ_k C(A−1, k−1)²·3^{−k}·2^{−A} ~ ((1+3^{−½})²/2)^A ≈ 1.24^A, diverges.
    - So the hypothesis probably fails for almost every g (INFERENCE). CONJ-R is then a statement about well-separated (badly approximable) parameters such as 2, and it does not conflict with Lemma D (an a.e. statement).
  - CONJ-R is the current attack target. Evidence for or against it is in overlap_locus.md §12 onwards.

## 8. Per-shell moments (2026-12-21, items 1–3, 5, 6 of the task list; e266)

Data: e266, exhaustive over all g ≡ 2 mod 3 mod 3⁷, split by shell s = v₃(g+1) ∈ {1, 2, 3}, θ = ½, 0.5002, 0.51. The θ = 0.6 run hit the 40-min cap and is not reported.

### 8.1 Monotonicity and the per-shell form of Lemma D (PROVED, paper; VERIFIED)
- Q_{n−1}(g) ≤ Q_n(g) for every g. The law mod 3^{n−1} is the pushforward of the law mod 3ⁿ; Cauchy–Schwarz over the three lifts gives (p₁+p₂+p₃)² ≤ 3(p₁²+p₂²+p₃²). So Q_n is a martingale norm.
- VERIFIED: min over g and k of δ_k = 0.363 (½), 0.362 (0.5002), 0.292 (0.51). Every δ_k > 0.
- Restatement. Q_n(g) depends only on g mod 3ⁿ and is nondecreasing, so Q_∞ = lim Q_n exists in [1, ∞]. By monotone convergence, E_shell Q_∞ = sup_n E_shell Q_n. If that is finite for every s, then Q_∞ < ∞ a.e. on each shell. The shells are countably many and cover all g ≠ −1, a null set.
  - **Lemma D (per-shell form, CONJ):** for θ > ½ and every s ≥ 1, sup_n E_{shell s} Q_n < ∞.
- Remark (INFERENCE; immediate from Theorem A as stated, not in Lean): each shell has positive Haar weight. So E_shell Q_n ≤ (global mean)/(shell weight), and Theorem A gives the per-shell form for θ > θ* = 0.503973. The open range is (½, θ*]. θ = 0.51 is a control inside the known range; θ = 0.5002 is in the open range.

### 8.2 Feedback is real after normalization (VERIFIED)
e261 correlated the coupling with Q_n, which contains it. e266 correlates with Q_{n−1}:

| shell | n = 4 | 5 | 6 | 7 | θ |
|---|---|---|---|---|---|
| 1 | 0.795 | 0.913 | 0.950 | 0.970 | ½ |
| 1 | 0.799 | 0.918 | 0.955 | 0.973 | 0.51 |
| 2 | — | 0.79 | 0.89 | 0.94 | ½ |
| 3 | — | — | 0.82 | 0.91 | ½ |

The mean coupling stays ≈ 0 (|mean| ≤ 1e−3, sd ≈ 0.02). The correlation rises toward 1 with n at both θ. The coupling is a mean-zero term aligned with the past mass: a variance channel, not a drift.

### 8.3 Exact top-digit decoupling recursion (PROVED, paper; VERIFIED err ≤ 3e−15)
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

### 8.4 Shell-s random-phase model vs exact (VERIFIED)
The model is M̄^{(s)}_k = W(1) for k < s and mp(k−s+1) for k ≥ s.

E_shell Q₇, exact / model:

| θ | shell 1 | shell 2 | shell 3 |
|---|---|---|---|
| ½ | 4.4914 / 4.4860 | 6.7014 / 6.6957 | 9.8720 / 9.8577 |
| 0.5002 | 4.4842 / 4.4788 | 6.6917 / 6.6859 | 9.8591 / 9.8448 |
| 0.51 | 4.1523 / 4.1469 | 6.2408 / 6.2350 | 9.2610 / 9.2468 |

- The model is exact through level s+2, and within 0.15 % at level 7 on every shell.
- Exact is always above the model: Σ c_k > 0 so far.

### 8.5 θ = 0.5002: undetermined (VERIFIED numbers, no conclusion)
- 1 − A₂ = 5.3e−4. Shells 1 and 2 have γ ≈ −9e−5 and −3e−5 at the last two orders: compatible with boundedness. Shell 3 sits at +3.8e−3, seven times the margin, with only two nonzero orders.
- The shell-1 limit would be ≈ 880 if bounded: not observable at n ≤ 8.
- The question is whether the c_k ratio stays below 1 − A₂ for every shell. That is Lemma D restated, not a bypass.

### 8.6 Prior-art grep for the Poisson identity (item 6)
- El Jaouhari repo (`sources/eljaouhari_audit/repo`): only generic finite DFT Parseval (`tao_dft_bilinear_parseval`, `tao_dft_norm_sq_parseval` in FiniteFourierParseval.lean) and the g = 2 collision file FiniteFourierCollision. No Poisson-kernel or lag identity for general g.
- Pratiher (arXiv:1608.03600): only the g = 2 recursion, as recorded in our notes; not re-read locally.
- External literature check: pending.
- Result: "prior-art grep: none (local); found generic Parseval to reuse".

### 8.7 Two-moment closure (item 4; e273, numbered e267 on the old PC; VERIFIED one-step test at n = 7, the n = 8 test deferred to a compute box)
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

### 7.8f Orders 28, T and LS: top-digit coupling against the window w (e324 K = 13, 3210 s GPU, w ≤ 8; e332, e325; θ = ½, shell 1; 2026-12-21)
- **(T) vs w at fixed k (VERIFIED).** Median over classes of \|V_w − VF̄_w\|/V_w:

  | w | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
  |---|---|---|---|---|---|---|---|
  | k = 11 | 0.156 | 0.152 | 0.116 | 0.107 | 0.126 | 0.214 | 0.331 |
  | k = 12 | 0.157 | 0.152 | 0.115 | 0.092 | 0.109 | 0.178 | 0.284 |

  - p90 ≈ 0.27–0.55; max ≈ 0.8–0.99 for w ≥ 4.
  - **U-shaped, minimum near w = 5, rising for w ≥ 6.**
  - Reading (INFERENCE): once w approaches k/2, the top w digits include digits that move the spectrum itself. The frozen-spectrum approximation then degrades as the window grows.
  - So (T) **does not shrink with w; it saturates and then grows** at the program's window w(k) = ⌈log₃k⌉ + 3 = 6 (for k = 10…27). By the orders' criterion, the split (P)+(LS)+(T) is **lossy**.
- **Merged (LS)** (T folded in: R_w = V_w/π̄_w per class, i.e. the m-dependent spectrum inside the phase sum):
  - **Two-sided form: FALSE.** C₁/c₁ = 82, 229, 994 at w = 6 (k = 10, 11, 12), growing ≈ 3–4× per level. c₁ → 0 because some classes have tiny V. Fixed-w rows grow at the same ≈ 3× per level (w = 4: 977, 3034, 11917).
  - **One-sided growth is mild.** max_cls R_w(k) / max_cls R_{w−1}(k−1) = 1.17–1.22 (w = 5…8, k = 12); the median ratio is 1.03–1.12. The allowed value is < 2.8.
  - But a one-sided max bound does not give a per-class ratio bound: the lower side is needed and is false. So merged (LS) in the stated two-sided form is dead. What remains is LE₂-W itself (the per-class ratio). **Kill recorded:** after merging, the needed bound is LE₂-W restated.
- **LE₂-W at k = 12 (new level).** max_cls V_{w,k}/V_{w−1,k−1}:
  - w = 6 (the program's window): 0.439, 0.488, **0.601** for k = 10, 11, 12;
  - w = 7: 0.43, 0.46;
  - w = 8: 0.396, 0.394;
  - w = 5: 0.84, 0.63, 0.85;
  - w = 4: 1.20, 1.45, 1.58.
  - The drift at w = 6 is visible because w(k) stays at 6 for k = 10…27 (⌈log₃k⌉ is constant). It is still < 1, but rising ≈ +0.06 per level. This weakens the c = 3 window choice (INFERENCE). A window w(k) ≈ k/2 (e.g. w = 8 at k = 12: 0.394, flat) may be needed. That would be compatible with Lemma CE's range w ≤ k/2 + 1, although CE is only a relabelling.
- **Status after orders 28.**
  - **(P):** the class contraction toward 1/3 is VERIFIED to k = 12 (max 0.338–0.349), but there is no proof and no small closure (P(2) not available).
  - **(T):** saturates, so the split is lossy.
  - **(LS), merged:** two-sided is false; one-sided is LE₂-W.
  - The open core is still LE₂-W, now with a better-motivated window w ≈ k/2.

### 7.8g LE₂ with a half window, against an independent-phase null (e333, e334; K = 13 data, θ = ½, shell 1; 2026-12-21)
- **Half window (e333, VERIFIED).** max over classes of V_{w,k}/V_{w−1,k−1}, with w = ⌈k/2⌉ + c:

  | c | k = 7 | 8 | 9 | 10 | 11 | 12 |
  |---|---|---|---|---|---|---|
  | 0 | 0.50 | 0.72 | 0.55 | 0.84 | 0.49 | 0.60 |
  | +1 | 0.39 | 0.56 | 0.44 | 0.44 | 0.43 | 0.46 |
  | +2 | 0.36 | 0.39 | 0.41 | 0.40 | 0.40 | 0.39 |

  - The median is 0.36–0.38 and the mean ratio 0.364–0.369 throughout (the known γ ≈ 0.365).
  - The number of classes is ≈ 3^{k/2−c}, so it still grows.
- **Independent-phase null (e334).** Φ_k(m) ~ N(0, π_k(m)) is drawn independently per residue m mod 3^k, with the data's own π; same classes, 5 repetitions. (A first version drew per base point; that is wrong, because Φ_k depends on m mod 3^k only. It was fixed before any use.)
  - **Fixed windows fail under the null too.** At w = 4 the null max is 0.83, 1.06, 1.08, 1.18 for k = 9…12; the data give 0.83, 1.20, 1.45, 1.58. So the crossing of 1 at fixed w is mostly an **extreme-value effect present in the most favourable (random) world**, with a data excess of about 1.1–1.35×. CONFIRMS the §7.8c review's point. Fixed-window LE₂-W is not a viable target, even if LE is true.
  - **Half window, c = +2.** Null max 0.372, 0.377, 0.371, 0.378, 0.365, 0.366 (k = 7…12) against data 0.358, 0.392, 0.405, 0.395, 0.396, 0.394: data/null = 0.96–1.09, flat.
  - **c = +1.** data/null = 0.86–1.24.
  - **w = 6 at k = 12.** Data 0.601 against null 0.478 [0.44–0.53]: a genuine excess, at one level only.
  - Medians: data 0.36–0.38 against null 0.336–0.342. The ≈ 7–10 % excess is the known phase-factor growth (§7.6: at θ = ½ the phase factor is ≈ pure decorrelation, ≈ 1.07 per level).
- **Reading (INFERENCE).** At θ = ½ the class-wise top-digit statistics of Φ_k are those of independent phases with the true participation, up to a 5–10 % excess in the bulk and occasional outlier classes. The window question is a pure extreme-value question: with a window w ≥ k/2 + 2 the null's max stays ≈ 0.37, and the data follow it.
- **Revised target (CONJ LE₂-H).** max_{m₀} V_{w,k}(m₀)/V_{w−1,k−1}(m₀) ≤ γ < 1 with w = ⌈k/2⌉ + 2. Data: ≤ 0.41 for k ≤ 12.
  - Caveat: at this window there are only ≈ 3^{k/2} classes, and class means average 3^{k/2+2} phases. The statement is close to the mean contraction plus a √(class size) concentration bound. Reading it as "LE₂-H ≈ mean contraction + concentration of the top-half-digit average" (INFERENCE), the needed input is a concentration inequality for the half-digit average of Φ_k², not a pointwise bound.
  - Whether such concentration is easier than LE is open. At w ≤ k/2 + 1, Lemma CE's linear structure is available, since the top-w-digit subgroup acts affinely.
- **CORRECTION (fresh-agent review of §7.8g, 2026-12-21; scripts in the session scratchpad le2hreview/).**
  - **Computation: CORRECT.** Base points map one-to-one to m mod 3^12. Classes are equal-size and identical at both levels. A brute-force recount gives 0.600582.
  - **The null was unfair, and the "tracks independent phases" reading is WITHDRAWN.**
    - **Rotation null** (the top digit is a cube-root rotation: Φ = 2Re(A₊ω^t), complex-Gaussian A₊ per residue mod 3^{k−1}). At k = 12 (20 reps) the max is 0.372 (c = +2), 0.506 [0.47–0.54] (w = 6) and 1.80 (w = 4).
    - At w = 4 the data (1.20, 1.45, 1.58 for k = 10–12) are *at or below* this null (1.35, 1.59, 1.80). The "data excess 1.1–1.35×" was an artefact of the e334 null's extra degrees of freedom.
    - **The Gaussian match is a coincidence.** The per-residue energy x = E_tΦ²/π has median 0.19, var 1373 and max 9563 at k = 12 (Gaussian: var ≤ 1), and its variance grows ≈ 2.4× per level: heavy-tailed, intermittent (§7.7).
    - Permutation null (x shuffled): max 2.63 / 22.8 / 413 at c = +2 / w = 6 / w = 4.
    - Joint-permutation null (the pair (E_tΦ_k², Φ_{k−1}²) per residue kept together, corr 0.94): 0.482 / 0.830 / 4.90. The data are below even its minimum, and at c = +2 that null drifts 0.37 → 0.48 while the data stay flat.
    - corr(log V_k, log V_{k−1}) across classes is 0.999 (w = 8), 0.993 (w = 6), 0.946 (w = 4).
    - **So the data are not independent phases.** They are heavy-tailed, strongly inherited from level k−1, and arranged favourably within classes.
  - **"LE₂-H ≈ mean contraction + concentration" is WRONG.**
    - Concentration fails: residue variance grows ≈ 2.4× per level, faster than the class size (√3 per level).
    - **LE₂-H implies the shell-1 LE₂ step** (sum the class inequality over equal classes), so it cannot be easier than LE₂.
  - **What LE₂-H needs (restated).** For each class C of 3^{w−1} residues r mod 3^{k−1}: Σ_C 2\|A₊,k(r)\|² ≤ γ·Σ_C Φ_{k−1}(r)². This is a mass balance: the excess Σ(y − γz)₊ must be absorbed within the class. Globally the excess at γ = 0.4 is ≈ 0.15 of Σz.
  - **New observation (reviewer, to be checked: §7.8h).** The heaviest residues have local ratio y/z ≈ **½ or ≈ 0**. At k = 12 the top z-shares are 6.7 %, 4.4 % and 2.7 % with ratios 0.502, 0.487, 0.509, then 1.7 % and 1.7 % with ratio 0.000. Wide classes mix the two kinds.
  - **The w = 6, k = 12 outlier is one class**, m₀ = 608 mod 3^6 (ratio 0.601; next 0.553, 0.502; 3 of 486 classes exceed 0.5).
    - It is a phase event: π̄ ratio 0.340, phase factor 0.454 → 0.802.
    - It is driven by its w = 5 subclass 1337 (ratio 0.836, 65.5 % of the class mass).
    - It is new at k = 12, and diluted at w = 7, 8.

### 7.8h Persistent resonant branches and the local ratio ½ (e335; K = 13, θ = ½, shell 1; 2026-12-21)
- **Stationary local-ratio law (VERIFIED, k = 9…12).** For a residue r mod 3^{k−1}, set z = Φ_{k−1}(r)², y = E_tΦ_k(r + t3^{k−1})² = 2\|A₊,k(r)\|², and ρ = y/z. The z-weighted law of ρ is the same at every level checked:

  | ρ range | < 0.05 | 0.05–0.15 | 0.15–0.25 | 0.25–0.45 | 0.45–0.55 | 0.55–1 | > 1 |
  |---|---|---|---|---|---|---|---|
  | z-mass | 0.27–0.29 | 0.17–0.18 | 0.09–0.11 | 0.11–0.12 | **0.22–0.23** | 0.06–0.07 | 0.04 |

  Its mean, Σy/Σz = 0.365, 0.366, 0.364, 0.369, is the known γ. The bimodality {0, ½} found by the reviewer holds for heavy residues and makes up ≈ half of the mass. The light 10 % of z-mass has mean ρ ≈ 1.1–1.17.
- **The heaviest residues are 3-adic branches (VERIFIED).** At each level the top residue extends the previous one by one prepended digit: …1120002 → 11120002 → 211120002 → 2211120002 → 12211120002 (branch A). Along it:
  - Φ_{k−1} = 0.2472, 0.2475, 0.2493, 0.2492, 0.2496 → **¼**;
  - its three lifts are ≈ (+¼, −⅛, −⅛), so ρ = 0.501, 0.507, 0.499, 0.502;
  - λ_k → **1.1287** (1.1237, 1.1269, 1.1266, 1.1278, 1.1284, 1.1287 for k = 7…12), and Q_k(g_A) = 12.56 at k = 13 against a shell-1 mean of 7.31. This is the supercritical branch of §6.6/§7.5 (+0.12/layer at ½).
  - Branches B (Φ ≈ 0.21 → 0.20, slowly falling) and C (Φ ≈ 0.16) behave the same way, with ρ ≈ 0.49.
  - The −⅛ siblings die at the next level (ρ ≈ 0.000–0.005): they are the ρ ≈ 0 mode.
  - No small-rational form for the limit points: rational reconstruction of g mod 3^12 gives 599/160, −376/409, 79/269.
- **Mechanism for ρ = ½ (PROVED, elementary).** Φ_k(r,t) = 2\|A\|cos(α + 2πt/3) with A = A₊,k(r) (§7.8). If the branch persists, i.e. the continuing lift has α → 0 and Φ_k(lift) = Φ_{k−1}(r), then the lifts are (2a, −a, −a) with 2a = Φ_{k−1}. So y = 2a² and z = 4a², giving ρ = ½ exactly. Persistence of Φ is also what keeps λ_k − M̄ ≈ 2A₂r·Φ + … bounded away from 0, so persistent branches are the supercritical ones.
- **Consequence for LE₂-H (INFERENCE, testable).** A branch keeps z ≈ Φ² ≈ 1/16, while a half-window class (3^{w−1} residues, w ≈ k/2) has total mass ≈ 3^{k/2}·EΦ² ∝ (√3·0.365)^k = 0.632^k. So **the branch increasingly dominates its class, and the class max at the half window should rise toward ½ from below.** Data: 0.39–0.46, pre-asymptotic. So LE₂-H's sharp constant would be γ = ½, set by the supercritical branches, not the mean 0.365.
  - A single path cannot keep ρ > ½ forever with aligned phases: z would grow like (2ρ)^k, against \|Φ\| ≤ 1. This suggests ½ is the asymptotic worst case for persistent branches (heuristic, not proved; transient ρ > ½ is allowed).
  - Test: at K = 14 (running), the class containing branch A should have ratio closer to ½ than at K = 13.
- **Identification and depth-16 follow-up (e336, single-point log-Fourier recursion; reproduces the e324 values along branch A for k ≤ 12 exactly: Φ 0.2472…0.2496, λ₁₂ = 1.128738).**
  - **The branches are the overlap roots of overlap_locus.md (VERIFIED by congruence).**
    - Branch A = **E1** (root of g² + g + 3): g_A ≡ E1 mod 3^17, and the greedy continuation from k = 12 to 16 follows E1's digits.
    - Branch B = **D2** (root of g³ + g² + 3), mod 3^12.
    - Branch C = **R1b**, mod 3^12.
    - So the heavy residues that set the LE₂ class maxima are exactly the overlap points of CONJ-R, consistent with the late-growth census in overlap_locus §183 ff. (This reconciles §7.8c's "from k = 6 the worst m₀ is none of E1, D2, R1b, X5", which concerned the width-2 window V2.)
  - **CORRECTION to "Φ → ¼".** Along E1 at θ = ½, Φ_k = 0.24989, 0.25010, 0.25030, 0.25041 (k = 13…16). It crosses ¼ and keeps creeping up, so the limit is ≈ 0.2505, not exactly ¼ (INFERENCE). The ρ = ½ mechanism does not depend on the value. ρ along E1 is 0.5011, 0.5008, 0.5008, 0.5005.
  - **λ along E1 at depth 16** (the digits are θ-independent):

    | θ | 0.5 | 0.51 | 0.53 | 0.54 | 0.55 | 0.56 | 0.57 | 0.6 |
    |---|---|---|---|---|---|---|---|---|
    | λ₁₆ | 1.1298 | 1.1089 | 1.0676 | 1.0471 | 1.0266 | 1.0060 | 0.9854 | 0.9227 |

    So the numerical **θ_c(E1) ≈ 0.563** (λ_∞ = 1). λ is still rising by about +0.0005 per 2 levels, so the estimate is a slight underestimate (INFERENCE, depth 16). It is consistent with the certified θ_c^(7)(E1) ≥ 0.534 (overlap_locus) and with log λ ≈ +0.10 at 0.51 (overlap_locus §183: +0.10).
  - π_k\|P_k\| along E1 is 2.44–2.50, above the shell mean of 2.05: the spectrum at the overlap point is less flat.
- **CORRECTION (fresh-agent review of §7.8h, 2026-12-21; scripts in the session scratchpad branchreview/).**
  - **The ρ = ½ "mechanism" is a restatement, not a proof.** Exactly, ρ = (Φ_k(sel)/Φ_{k−1})²/(2cos²α). Once α → 0 is given, "ρ = ½" is just "Φ is constant along the branch". The label PROVED is withdrawn for anything beyond this identity.
    - What stays unexplained is why α → 0 (sin α ≈ 3e−4 at 0.565, 7e−4 at 0.6), why Φ converges (it is still creeping up), and why the siblings die.
  - **Better elementary statement (PROVED, reviewer).** \|Φ_k(lift)\| ≤ 2\|A\|, so every lift has Φ_k² ≤ 2y. Along any path, Φ_K² ≤ Φ_{k₀}²·Π_j(2ρ_j). **A persistent path therefore needs a geometric mean of ρ ≥ ½.** So ½ is a *lower* bound for persistent branches, not a worst case. A misaligned persistent branch could keep ρ = 1/(2cos²α) > ½. The sub-bullet "½ is the asymptotic worst case" is reversed.
  - **e336: CONFIRMED.**
    - An independent brute force (e260.level_laws at E1, then κ, spectrum, Φ, λ) agrees to 6 digits for k ≤ 9 (½) and k ≤ 10 (0.6).
    - λ_k(spectral) equals δ_{k+1}/δ_k to 1e−6 per g (the product law at E1).
  - **Identification: CONFIRMED,** with a caveat. The first 12 digits of A come from the seed, so the independent evidence is the 6 greedy digits (k = 12…17, at all five θ). B ≡ D2 and C ≡ R1b mod 3^12. In the e324 data the top 3 residues at k = 10–12 are E1, D2, R1b, and ranks 4–5 are E1's −⅛ siblings.
  - **θ_c(E1) holds, slightly low.**
    - λ₁₇ (reviewer, low-memory rfft rewrite) = 1.129882 (½), 1.006168 (0.56), 0.995873 (0.565), 0.985555 (0.57).
    - Near θ_c the drift is ≈ +0.0010 per 2 levels, with odd/even oscillation (the "+0.0005" quoted earlier was the θ = ½ drift).
    - Aitken: λ_∞(0.56) ∈ [1.0065, 1.0093], λ_∞(0.565) ∈ [0.9962, 0.9995], so **θ_c(E1) ≈ 0.563–0.565**, and λ_∞(½) ≈ 1.1303.
    - "λ_∞ > 1 ⇒ Q_n → ∞" is correct, since δ_{k+1} = λ_kδ_k exactly.
    - Side note: geometric extrapolation of the certified F_L sequence for E1 (0.5199, 0.5261, 0.5308, 0.5344) saturates near 0.546, so the certificates may not converge to θ_c (INFERENCE).
  - **"Half-window class max → ½" is WRONG as argued (WITHDRAWN).**
    - The branch's siblings always share its class (they differ only in the top digit), with z = Φ²/4 each and ρ = 0. So a branch-dominated class tends to (1 + ρ_sib)/3 = **⅓**, below γ.
    - Data for E1's class at c = +2: ratio 0.385, 0.375, 0.394 at k = 10–12. At k = 12 the branch has z-share 0.41 (ρ = 0.502), the siblings 0.20 (ρ = 0), so the family ratio is ≈ 0.336. The remaining 0.39 has ratio 0.488: regrowing lineages of *older* siblings, with ρ from 0.24 to 66.
    - The observed class maxima 0.39–0.41 come from that non-family remainder, whose share does not decay (0.32, 0.40, 0.39 at k = 10–12). The 0.632^k argument assumed a typical class, which E1's ball is not.
    - The K = 14 test "closer to ½" is dropped.
  - **What survives.** The heavy residues are the overlap roots E1, D2, R1b plus their sibling trees. Within an overlap root's ball the class ratio is set by the regrowth of older-sibling lineages. Next: measure that regrowth directly (the ρ-law of sibling lineages vs age).
- **Lineage regrowth around E1 (e337; K = 13, θ = ½; ball depth A = 7; VERIFIED).** Residues in E1's ball, by age a (levels since splitting from E1's digits):

  | age | 0 (branch) | 1 (siblings) | 2 | 3 | 4 | 5 | 6 | 7 |
  |---|---|---|---|---|---|---|---|---|
  | z-share, k = 12 | 0.410 | 0.205 | 0.0000 | 0.009 | 0.037 | 0.143 | 0.096 | 0.102 |
  | lineage ratio, k = 12 | 0.502 | 0.0000 | 66 | 1.29 | 1.41 | 0.42 | 0.24 | 0.38 |
  | lineage ratio, k = 10 / 11 | 0.507 / 0.499 | 0.0002 / 0.0001 | 33 / 32 | 0.78 / 0.95 | 0.96 / 1.17 | 0.27 / 0.23 | 0.39 / 0.44 | 0.34 / 0.37 |

  - Siblings die (Φ ≈ 0 at age 2). Their descendants **regrow from ≈ 0 over ages 2–4** (ratio > 1), then join the bulk contraction (0.23–0.44).
  - The regrowth wave holds only ≈ 5 % of the ball's z-mass. Its ratio > 1 is what lifts the class ratio from the family value ⅓ to 0.375–0.394.
  - E1's class is the argmax of the c = +2 half-window statistic (0.394 = max at k = 12, review §7.8h). So **the LE₂-H maximum is set by the E1 sibling tree**: branch ½, siblings 0, regrowth > 1 on a small share, bulk ≈ 0.36.
  - Reading (INFERENCE): near an overlap root the class ratio is a fixed mixture, stable in k, which makes the half-window max ≈ 0.39–0.40 rather than drifting. Proving it would need (i) the sibling-death identity (why α → 0 and the siblings cancel), (ii) the regrowth rate from Φ ≈ 0, and (iii) a bulk bound away from the roots. None is proved.
- **Sibling death and regrowth along a single path (e336 with a sibling seed: E1's digits to level 12, a sibling digit at level 13, then greedy; θ = ½; VERIFIED).** Both siblings behave identically:
  - At level 13, Φ = −0.12495 and λ = 0.9363 (a deficit).
  - At level 14, the lifts are (2.2e−4, −3e−5, −1.9e−4): **a 600× cancellation**, ρ ≈ 0.
  - At levels 15 and 16 the greedy path regrows to Φ = 0.0064 and 0.0074 (ρ = 456, then 1.6), with λ = 1.0028, 1.0037.
  - For scale, the bulk \|Φ\| is ≈ √(EΦ²) ≈ 3e−4 at k ≈ 16, so the regrown descendants stay ≈ 20× heavier than the bulk.
  - The cancellation is not exact: \|A₊\| ≈ 1.3e−4 against ⅛ on the branch. Its cause (how the sibling's own level-14 spectrum, built from its different digit, nearly annihilates the half-spectrum sum at its phase) is unexplained.
- **CORRECTION (self-check of the bullet above).** "600× cancellation" over-reads it. The rms of Φ_k over all g is 1.4e−3, 9.0e−4 and 5.7e−4 at k = 10, 11, 12 (e324 K = 13), extrapolating to ≈ 3.5e−4 at k = 14. So the sibling's level-14 value of 2e−4 is **the bulk scale**: the sibling *loses its resonance and becomes typical*, rather than being specially annihilated.
  - The greedy "regrowth" to 0.007 picks the largest of three lifts at every level, so it is biased upward by selection.
  - The unselected aggregate (e337) is the fair statistic. There, ages 3–4 carry ≈ 7e−4 of the ball's z-mass per residue, against ≈ 7e−5 per residue at age 7: still ≈ 10× above the bulk, and with ratio ≈ 1.
- **CORRECTION to the correction (wrong numbers were written before the check finished).** The true rms of Φ_k is 1.6e−2, 9.8e−3, 6.3e−3, 3.8e−3 for k = 9…12, and the median of \|Φ_k\| is 3.7e−3, 2.2e−3, 1.3e−3, 7.5e−4 (×0.58 per level).
  - Extrapolated to k = 14: median ≈ 2.5e−4, rms ≈ 1.4e−3. So the sibling's 2e−4 at level 14 sits at the **bulk median**, about 7× below the (tail-dominated) rms. The conclusion "loss of resonance to a typical value" stands; the quoted rms figures were wrong.
  - At k = 16 the greedy descendant's 0.0074 is ≈ 90× the extrapolated median and ≈ 15× the rms. That is selection-biased, as stated.
- **Are the top LE₂ classes root balls? Mostly no (e338; K = 13, θ = ½; VERIFIED).** For each window, the top-6 classes were compared digit by digit with the seven overlap roots (E1, D2, R1b, S2, L5, D4, R5), and the max recomputed after excising the root classes.
  - **w = 6, 7 (k = 11, 12).** The top classes agree with their closest root on only 1–3 of 5–6 digits, the chance level for the best of 7 roots. Excising the 6 shell-1 root classes leaves the max unchanged (0.601, 0.488, 0.460).
  - **w = 8, k = 12 (c = +2).** The top class *is* E1's class (4/4 digits, 0.394). The next ones are near L5 (3/4: 0.393, 0.390).
  - **w = 4, k = 12.** Two of the top-6 classes (5510, 1136, ratio ≈ 1.41) agree with E1 on 7/8 digits: they are E1's **regrowing sibling lineages** (ratio > 1, cf. e337). The rest are generic.
  - **CORRECTION (scope of the §7.8h-review bullet "the LE₂-H maximum is set by the E1 sibling tree").** This holds only for the widest window (c = +2 at k = 12). At w ≤ 7 the class maxima are **generic phase events** (e.g. class 608 at w = 6, k = 12; §7.8g review) unrelated to the known roots. So the overlap roots set the c = +2 max and part of the small-w tail, but not the w ≈ 6–7 outliers.

### 7.8i Depth K = 14 (e267 K = 14 on GPU, 20 918 s, all 4 782 969 g mod 3^15, θ = ½; e329, e333, e334 --rot, e335; 2026-12-22)
- **LE at a new level (VERIFIED).** E\|λ₁₄ − M̄\| = 2.526e−4, ratio 0.587 (k = 13: 4.302e−4, ratio 0.592). Still geometric, ≈ 0.58–0.59 per level.
- **(P) keeps tightening.** Class max (median) of π̄_k/π̄_{k−1} at k = 13 is 0.3471 (0.3351) for w = 3, 0.3416 for w = 6 and 0.3368 for w = 8. The shell-1 E π\|P\| is 2.0606 and 2.0701 at k = 13, 14 (ratios 1.0051, 1.0046).
- **Half-window LE₂-H at k = 13.** Class max of V_{w,k}/V_{w−1,k−1}:
  - c = 0 (w = 7): 0.465;
  - c = +1 (w = 8): 0.404;
  - c = +2 (w = 9): 0.382, after 0.36, 0.39, 0.41, 0.40, 0.40, 0.39 for k = 7…12. It stays flat.
  - The mean ratio is 0.363.
- **Fixed windows.**
  - w = 6 at k = 13: 0.542. The k = 12 value of 0.601 was a one-level excursion.
  - w = 4 at k = 13: **2.07**. Under the rotation null it is 2.20 [1.82–2.81], so the fixed-window failure is confirmed at both the data and null level.
- **Rotation null (fair), k = 13.**
  - w = 6: data 0.542 against null 0.532 [0.503–0.555], i.e. inside the range.
  - Half windows: data 0.465 / 0.404 / 0.382 against null 0.421 / 0.376 / 0.355, i.e. data/null = 1.07–1.10.
  - Medians: data 0.357–0.360 against null 0.335–0.336, the same ≈ 7 % bulk excess (phase-factor growth).
  - So at depth 13 the class-max statistics are those of the rotation null with the true participation, inflated by the bulk excess. No class anomaly beyond that is visible at this depth (contrast §7.8g review at k = 12, w = 6).
- **Local-ratio law at k = 13 (e335).** Σy/Σz = 0.3625. The two heaviest residues (z-share 0.099) have ρ = 0.496 (the E1 / D2 branches), and the next 33 residues have ρ split between ½ and 0 (0.50 / 0.48 shares). Stationary.
- **Status.** LE₂-H (c = +2) is VERIFIED at k ≤ 13 with max ≤ 0.41. It implies LE₂ (§7.8g review), so its proof is still LE₂'s. Data/null ≈ 1.08 at the max.

### 7.8j Robustness at θ = 0.6 (e267 θ = 0.6 K = 12 on GPU, 216 s, all g mod 3^13; e329, e333, e334 --rot, e335; 2026-12-22)
- **LE (VERIFIED).** E\|λ_k − M̄\| drops by 0.60 per level for k = 7…12, reaching 1.118e−3 at k = 12. θ = ½ gives ≈ 0.59, so β is again nearly θ-independent.
  - max λ = A₂(1+r)/(1−r) = 1.5938 at every k. That is the g = −1 point (§barrier).
  - The supercritical fraction frac(S_j ≥ 0) falls 0.0059 → 0.00093 for j = 7…12, about 0.6–0.77 per level. It decays, unlike at θ = ½.
- **(P) (VERIFIED).** Class max (median) of π̄_k/π̄_{k−1} at k = 12:
  - 0.3437 (0.3345) at w = 3;
  - 0.3369 at w = 6;
  - 0.3354 at w = 8.
  - These are the same as at θ = ½, falling toward ⅓.
  - The shell-1 E π\|P\| ratios are 1.0041 and 1.0032 at k = 11, 12.
  - The δ ratio is 0.7500 ± 0.0001 at w ≥ 7. This is A₂ = ¾, the digit martingale scaled by A₂.
- **Half-window LE₂-H.** c = +2 max for k = 7…11 is 0.362, 0.417, 0.401, 0.430, 0.407. It stays flat and below 0.44.
- **Bulk.** The mean ratio is 0.376 against 0.363 at θ = ½. The medians are 0.371–0.393 against the null's 0.335–0.337, so the bulk excess is ≈ 1.12 (θ = ½: ≈ 1.07).
- **Rotation null, k = 11.**
  - Data/null: c = +2: 0.407 / 0.362 (1.12); c = +1: 0.477 / 0.399 (**1.20**); c = 0: 0.492 / 0.478.
  - Fixed w = 4: data 2.31 against null 1.40 [1.14–1.81]. The data lies **above** the null range here, unlike at θ = ½.
  - So at θ = 0.6 the fixed-window max does carry a class anomaly beyond the bulk excess. The half windows sit at about the bulk excess, except c = +1 (1.20). INFERENCE: the narrow-window anomaly at θ = 0.6 is the heavy residue below, whose class dominates small windows.
- **Local-ratio law (e335).**
  - Σy/Σz = 0.376–0.381 for k = 9…11.
  - The single heaviest residue holds z-share 0.069–0.088 with ρ = 0.50–0.51 (one residue at each k).
  - The z-weighted ρ histogram is again bimodal: 0.22–0.25 of the mass at ρ ≈ ½, 0.26–0.28 at ρ < 0.05.
- **Status.** Every qualitative feature of §7.8g–i holds at θ = 0.6: geometric LE with β ≈ 0.6, (P) → ⅓, a flat LE₂-H max, the bimodal ρ law and ρ = ½ heavy branches. Only the bulk excess and the narrow-window anomaly are larger.

### 7.8k Robustness at θ = 0.51 (e267 θ = 0.51 K = 12, 215 s; same analyses; 2026-12-22)
- **LE.** The ratio is 0.58–0.60 for k = 8…12; E\|λ₁₂ − M̄\| = 7.657e−4.
- **Supercritical fraction.** frac(S_j ≥ 0) falls 0.186 → 0.070 for j = 7…12, a ratio of 0.80–0.86 per level. That is slow, consistent with the exceptional tree having dimension ≈ 0.82 at θ = 0.51 (§6.6, INFERENCE).
- **(P).** Class max (median) at k = 12: 0.3479 (0.3361) at w = 3, 0.3405 at w = 6, 0.3376 at w = 8.
  - The shell-1 E π\|P\| ratio is 1.0082 at k = 12.
  - The δ ratio is 0.9735 = A₂.
- **LE₂-H.** c = +2 max for k = 7…11 is 0.357, 0.395, 0.406, 0.396, 0.398.
- **Rotation null, k = 11.**
  - Data/null: c = +2: 0.398 / 0.365 (1.09); c = +1: 0.439 / 0.401 (1.09); c = 0: 0.489 / 0.482.
  - Fixed w = 4: 1.505 against 1.405 [1.14–1.81], inside the null range.
  - The bulk medians are 0.358–0.364 against 0.337–0.340 (excess 1.07).
- **e335.**
  - Σy/Σz = 0.365–0.367.
  - One heaviest residue at each k (z-share 0.074–0.096) has ρ = 0.50–0.52.
- **Robustness summary over θ ∈ {0.5, 0.51, 0.6} (VERIFIED, K = 12–14).**
  - The same structure appears at all three: LE β ≈ 0.58–0.60, (P) → ⅓, LE₂-H c = +2 max ≤ 0.43, one dominant ρ = ½ residue, and a bimodal ρ law.
  - The bulk excess over the rotation null is 1.07 at θ = 0.5 and 0.51 and 1.12 at θ = 0.6.
  - Only θ = 0.6 shows a narrow-window (w = 4) maximum outside the null range.

### 7.8l Where the participation excess lives; pointwise (P) (e340, K = 14, θ = ½; θ = 0.6 at K = 12; 2026-12-22)
Notation: X_k(g) = π_k(g)·|P_k|, with |P_k| = 2·3^{k−1}. A complex-Gaussian spectrum with the u ↔ −u pairing gives E X → 2; the data give E X₁₄ = 2.070.
- **(a) The excess is bulk, not tail (VERIFIED).**
  - At k = 14: median 2.060, mean 2.070, q99 2.188, max 2.579.
  - The top 1 % of g carries 3.3 % of (mean − 2), and the top 0.1 % carries 0.5 %.
  - X is inherited: corr(X_k, X_{k−1}) rises 0.80 → 0.98 for k = 10…14.
- **(b) The overlap roots do not carry it (VERIFIED).**
  - Excising the 7 root balls m ≡ root mod 3^d (d = 2…13) leaves mean X within 0.003 of the full mean, the same as 7 random balls.
  - The root balls themselves have X rising with d: 2.07 at d = 4, 2.15 at d = 8, 2.21 at d = 13. They are heavy but of negligible mass.
  - The top 0.1 % of X shares 4.2 digits on average with the nearest root (random g: 2.3), and 21 % of it shares ≥ 6 digits (random 1.3 %).
- **(c) Pointwise (P): the per-g ratio R_k = π_k/π_{k−1} concentrates at ⅓ (VERIFIED, new).**
  - sd(R_k) = 0.0416, 0.0262, 0.0193, 0.0128, 0.0090, 0.0058, 0.0043, 0.0027, 0.0019, 0.0013 for k = 5…14. That is ≈ 0.68 per level; independent Gaussian averaging over |P_k| frequencies would give 3^{−1/2} = 0.577.
  - The median is 0.3349 at k = 14; the 0.1 %/99.9 % quantiles are 0.3297 / 0.3396.
  - θ = 0.6, K = 12: sd 0.0024 at k = 12, median 0.3345 (the same).
- **(d) The max of R_k decays slowly and is mostly not at the roots.**
  - max R_k for k = 8…14: 0.3906, 0.3723, 0.3662, 0.3589, 0.3524, 0.3511, 0.3515.
  - The excess over ⅓ falls 0.057 → 0.017 and flattens. Argmaxes share only 3–4 digits with a root for k ≤ 13. At k = 14 the argmax is in E1's ball (10 digits); with it excised the max is 0.3505.
  - **CONJ (pointwise P):** sup_g R_k(g) ≤ ⅓(1 + ε_k) with ε_k → 0 off the persistent branches. The data cannot distinguish ε_k → 0 from a floor ≈ 0.05.
- **Reading (INFERENCE).**
  - (P) is not an average-only phenomenon. At almost every single g the participation contracts by ⅓ per level, with fluctuations ≈ 0.68^k.
  - The class-averaged (P) of §7.8e is therefore implied by the pointwise law plus a tail bound. A proof could target the per-g recursion of π_k directly.
  - Fresh-agent review pending.
- **Review of 7.8l (fresh agent, 2026-12-22): mostly TRIVIAL / RESTATEMENT, no bug.**
  - The reviewer reimplemented the recursion on the CPU; it matches the stored PI to 8e−14.
  - Nulls at K = 11 on 1500 g. The table gives sd R₁₁, the sd decay per level, max R₁₁ and corr(X_k, X_{k−1}):

    | model | sd R₁₁ | decay per level | max R₁₁ | corr |
    |---|---|---|---|---|
    | true | 0.0042 | 0.66–0.72 | 0.355 | 0.87 |
    | random m per level | 0.0074 | 0.69–0.72 | 0.370 | 0.48 |
    | random phases | 0.0034 | 0.57 | 0.344 | ≈ 0 |
    | random injection | 0.0027 | 0.55–0.61 | 0.343 | ≈ 0 |
    | iid Gaussian | 0.0028 | 0.57–0.61 | 0.342 | ≈ 0 |

  - Scripts: experiments/review/e340_rev_*.py; output: data/e340_rev_nulls_K11.txt.
  - **CORRECTION.**
    - R_k = ⅓·X_k/X_{k−1}. The ⅓ is the frequency count, and concentration needs only X_k = O(1) plus averaging, which every null reproduces. The data are *less* concentrated than the phase nulls.
    - The 0.68 decay comes from the positive kernel (shared by the random-m null), not from extra rigidity.
    - "(P) is not an average-only phenomenon" is WITHDRAWN. Pointwise (P) is the w = 1 end of the class family of §7.8e: at k = 14 the class max is 0.3515 / 0.3497 / 0.3493 / 0.3430 for w = 1 / 2 / 3 / 5.
    - "Class (P) is implied by pointwise" is trivially true and buys nothing.
  - **What survives (VERIFIED).**
    - X_k(g) appears to converge at each g to a **non-constant** limit X_∞(g). At k = 14, sd over g of X₁₄ is 0.0405 (≈ 25× the Gaussian value) and barely shrinks (≈ 0.96 per level). Meanwhile sd(X₁₄ − X_k) falls 0.098 → 0.008 for k = 6…13, and sd(X_k − X_{k−1}) is 0.0079 at k = 14.
    - The tail of R_k is heavy: max R = 0.3515 is ≈ 30 Gaussian-model sds above ⅓, but only 0.005 % of g have R > 0.345.
  - So the meaningful (P)-type statements are: (i) X_k(g) is Cauchy at each g (CONJ), and (ii) sup_g R_k ≤ ⅓(1+ε) off the persistent branches (CONJ, the w = 1 case of §7.8e).
- **e341: X_∞ is a low-digit function; the phase energy is a top-digit function (VERIFIED, 2026-12-22).**
  - Method: the variance share of X_K explained by m mod 3^d, R²_d = Var E[X | m mod 3^d] / Var X, over shell-1 g.
  - θ = ½, K = 14, for d = 1…12: R²_d = 0.086, 0.123, 0.451, 0.775, 0.905, 0.957, 0.978, 0.990, 0.995, 0.997, 0.9985, 0.9993. The unexplained share halves per digit for d ≥ 5.
  - Control, Φ₁² at level 13 (it depends on m mod 3^13): R²_d ≤ 0.013 for d ≤ 8, 0.22 at d = 11, 0.67 at d = 12.
  - θ = 0.6, K = 12: R²_d = 0.84 (d = 5), 0.95 (d = 8), 0.98 (d = 10); the unexplained share falls ≈ 0.7 per digit. The control is again ≤ 0.08 for d ≤ 8.
  - corr(X_K, Q_K) = +0.21 at both θ; corr(X_K, λ_{K−1}) ≈ 0.
  - **Reading (INFERENCE).** The two factors of the layer energy Φ_k² ≈ π_k × (phase factor) separate in 3-adic scale. The participation is set by the lowest ~6 digits of m (coarse g); the phase factor is set by the top digits. This is the scale separation a product/decoupling argument for E Φ_k² would need: E Φ_k² ≈ E_low[π_k · E_top(phase | low)]. It is not a proof; the coupling term is (T) of §7.8f, which does not vanish.

### 7.8m The LE₂ class ratio factors into participation × phase; the phase factor carries everything (e342; 2026-12-22)
- **Exact identity.** For shell-1 classes m₀ mod 3^{k−w}, let V = class mean of Φ_k², Π = class mean of π_k and C = V/Π (the phase factor). Then
  r = V_{w,k}/V_{w−1,k−1} = rP · rC, with rP = Π_{w,k}/Π_{w−1,k−1} and rC = C_{w,k}/C_{w−1,k−1}.
  The check rP·rC = r holds to 4e−16.
- **Variance shares across classes (VERIFIED; θ = ½ K = 14, θ = 0.51 and 0.6 K = 12).**
  - var(log rP)/var(log r) ≤ 0.008 in every half-window and fixed-window row with k ≥ 8.
  - var(log rC)/var(log r) = 0.96–1.04, with |2cov| ≤ 0.05.
  - The participation factor is uniform: max rP ≤ 0.346 (half windows k ≥ 9: ≤ 0.341; k = 13: 0.336).
- **The class max is the phase factor.** At the argmax class, rP sits at 0.334–0.347 every time, and rC is:
  - half window c = +2: 1.14–1.20 (θ = ½), 1.21–1.29 (θ = 0.6);
  - fixed w = 6: up to 1.77;
  - fixed w = 4: 2.1 → 6.2 (k = 8 → 13), which is why fixed w = 4 dies.
- **The bulk excess is the phase factor too.** median rC = 1.07–1.10 (θ = ½, 0.51) and 1.12 (θ = 0.6). These are the bulk excesses of §7.8i–k.
- **Consequence for the program (INFERENCE, review pending).**
  - (P), the participation contraction, contributes < 1 % of the class-to-class variation of the LE₂ ratio and sets none of its maxima. Proving (P) alone (orders 28 top priority) would leave LE₂-H open.
  - All of the open content is the phase-factor bound: **CONJ (PF):** sup over half-window classes of rC ≤ 3(1−ε). Observed ≤ 1.29, so the margin is large.
  - The global phase factor E Φ²/E π grows ≈ 1.07–1.12 per level (the e267 column E Φ₁²/E π: θ = 0.6 rises 0.43 → 0.73 over k = 6…11). This is the coherent (non-random-phase) part, consistent with the heavy residues of §7.8g/h.
- **Review of 7.8m (fresh agent, 2026-12-22): SOUND-BUT-RESTATEMENT, no bug. CORRECTION:**
  - r = rP·rC holds by definition (C := V/Π); the 4e−16 check tests nothing.
  - rP equals the class mean of the pointwise ratio R_k to within 6e−4, so its spread is bounded by the trivially concentrated pointwise spread (7.8l review).
  - A phase-shuffled null (keep π, permute Φ²/π across g at each level) reproduces the < 1 % rP variance share. So "rC carries all variance" is not a property of the data.
  - The programmatic consequence is the **7.8e KILL bullet restated** at w = ⌈k/2⌉+2: "after factoring out (P), the needed bound is the class phase-factor bound … which is LE₂-W restated". (P) was never claimed to control the max.
  - **CONJ PF is equivalent to LE₂-H given (P)**: a relabelling, not a reduction. The "consequence for the program" bullet above is WITHDRAWN as new; it stands only as a restatement of 7.8e.
  - Kept: the per-θ numbers (VERIFIED). Side observation: the data's max rC (1.14–1.29 at half windows) is **below** the shuffled null's max (1.1–2.5, growing with k). This agrees with the 7.8g review: the within-class arrangement is favourable.
  - Review script: experiments/review/e342_rev_shuffle.py.

### 7.8n The 3-adic arrangement lowers the LE₂ class maxima (e343; K = 14, θ = ½; 2026-12-22)
- **Setup.** For residues r mod 3^{k−1}, z = Φ_{k−1}(r)² and y = the mean of Φ_k² over the 3 lifts. The class ratio Σ_C y / Σ_C z is the §7.8h mass balance; it matches e333 to 1e−13.
- **Null N3.** Keep each residue's pair (z, y), so the joint law of (z, ρ) is exact, and assign residues to classes at random.
- **Result (VERIFIED).** Data max against N3 max (mean of 10 draws):
  - half window c = +2: 0.382 vs 0.472 (k = 13) and 0.394 vs 0.480 (k = 12); the data are below at every k = 8…13;
  - fixed w = 6, k = 13: 0.542 vs 1.32;
  - fixed w = 4, k = 13: 2.07 vs 9.6.
  - Medians are unchanged (the mean is the same).
  - So **the true arrangement of residues into 3-adic balls lowers the class maxima**, by ≈ 20 % at the half window and ≈ 5× at w = 4. The heavy tail of §7.8g would produce larger maxima under a random arrangement.
- **Group-preserving nulls.** Keeping groups of 3^j residues that share r mod 3^{k−1−j} intact (j = 1…4) does not recover the data: at the half window, k = 13, the null maxima are 0.440, 0.456, 0.559, 0.411.
  - So the compensation is not a sibling-triple effect alone. A (2a, −a, −a) sibling triple does have group ratio exactly ⅓, but keeping triples is not enough.
  - The ladder is not monotone, because larger intact groups mean fewer independent units per class. Sanity: at w = 4, j = 3 = w − 1 keeps whole classes and reproduces the data exactly.
- **Reading (INFERENCE).** A class sum Σ_{r ∈ ball} \|A₊(r)\|² is a Fourier slice: averaging over the ball kills the cross terms u ≠ u′ unless u ≡ u′ mod 3^{w−1}. This is the frozen-spectrum average VF̄ of §7.8e/f. The favourable arrangement is therefore this slice structure, which a random null destroys. It is not new mechanism, but it quantifies how much LE₂-H gains from it: the half-window max 0.38 against 0.47 for the same residues arranged at random.

### 7.8o Regrowth law of sibling lineages (e345; K = 14, θ = ½; roots E1, D2, R1b; 2026-12-22)
- **Definitions.** Cohort energy in branch units: E_a(k) = Σ_{age a} Φ_{k−1}(r)² / Φ_{k−1}(branch)². Growth over one level: G_a(k) = E_{a+1}(k+1)/E_a(k). Age is as in e337.
- **Siblings (VERIFIED).** E_1 = 0.5000 at all three roots for k ≥ 9 (E1), k ≥ 10 (R1b), and 0.5017 at k = 14 (D2, still converging). This is the (2a, −a, −a) triple: 2(⅛)²/(¼)² = ½.
  - The siblings die more and more completely: G_1 = 0.020, 0.003, 0.001, 0.000 (E1, k = 7…10) and 0.030 at k = 13 (D2).
- **Old cohorts (VERIFIED).** G_a ≈ 1.10 ± 0.1 for a ≥ 5 at every root. That is 3γ with γ = Σy/Σz ≈ 0.367: an old lineage behaves like bulk, and its share grows against the constant branch.
- **Young cohorts are depleting: the regrowth is pushed outward (VERIFIED; it is not stationary).**
  - E1: E_2 = 0.0101 → 0.0000 and E_3 = 0.085 → 0.012 for k = 8…14 (≈ ×0.75 per level); E_4 = 0.27 → 0.08.
  - R1b: E_2, E_3 → 0 similarly; E_4 ≈ 0.18 (flat).
  - D2 (Φ_b² still falling, 0.058 → 0.039): every fixed a ≥ 2 decays ≈ ×0.65 per level.
  - So the 3-adic neighbourhood of radius 3^{−(k−1−a)} around a persistent branch becomes cleaner as k grows, for each fixed a. Correspondingly G_2, G_3 blow up (E1: 33 → 371; R1b: G_3 up to 52) because they regrow from ever smaller energies.
- **Root-class formula (INFERENCE).** A half-window class around a root contains the branch (ρ = ½), the siblings (E_1 = ½, ρ ≈ 0) and cohorts a ≥ 2 of total energy S at lineage ratio ≈ γ. Its ratio is therefore ≈ (½ + γS + excess of young cohorts)/(3/2 + S).
  - The branch-plus-siblings unit has ratio exactly ⅓, so as the young cohorts deplete the root class tends to ≤ max(⅓, γ) ≈ 0.367.
  - Data at c = +2 (E1's class): 0.394 (k = 12), 0.382 (k = 13), falling. This is consistent with the 7.8h-review withdrawal of "class max → ½".
  - The residual excess comes from the regrowing cohorts of ages 3–4 (lineage ratios 1.3–1.6, energy ≈ 0.1 in branch units).
  - Prediction: the E1-class ratio at the half window keeps falling toward ≈ 0.37.
- **Review of 7.8o (fresh agent, 2026-12-22): OVERREACH. No bug; numbers reproduce.**
  - Checks: the root m values agree with the largest-|Φ| lift at every level j = 5…13 (both θ); Φ is constant on residues; the age definition is the same as e337.
  - **CORRECTION: E_1 = ½ is a tautology.** The three lifts sum to 0 exactly, so E_1 = 3/(2cos²α) − 1 ≥ ½, with equality iff the siblings are equal (α → 0, already in 7.8h).
  - **CORRECTION: G_1 → 0** is the 7.8h sibling death.
  - **CORRECTION: "old cohorts at 3γ" is the null.** Around 200 random shell-1 points the cohort ratios have median 0.367–0.358 for ages 5–8. "±0.1" was too tight (E1: G₅, G₆ = 1.27, 0.73, 1.25, 0.64).
  - **CORRECTION: the root-class prediction is WITHDRAWN.**
    - The young-cohort z-energy depletes, but its y-excess over γ does not. In branch units at E1 it is +0.023, 0.052, 0.099, 0.099, 0.120, 0.113 (k = 8…13), and 0.07–0.17 at θ = 0.6. That excess alone keeps E1's class above ⅓.
    - E1's class ratio for k = 7…13 is 0.358, 0.367, 0.377, 0.385, 0.375, 0.394, 0.379: a parity sawtooth, rising at even k, not falling.
  - **CORRECTION to 7.8o and to the 7.8h attribution at c = +2.** The k = 13 c = +2 max 0.3821 is class 65 mod 3^4, a generic class matching none of the 7 roots. E1's class (2 mod 81) is 0.3790, rank 2. So the c = +2 max is not E1's class at k = 13.
  - **Kept (VERIFIED, new but small).** The regrowth output of ages 3–4 is stable in branch units: E_5(k+1) = 0.34, 0.35, 0.38, 0.37 at E1. That points to a fixed root-ball excess, not a vanishing one. CONJ: the root-ball class ratio stays ≈ 0.38–0.39 and could only approach γ from above, through slow growth of the old-cohort mass.
  - Review scripts: experiments/review/e345_rev_r*.py.

### 7.8p Literature check for the L⁴ factor (§7.4 "NOT yet SOURCED" item; 2026-12-22)
- **Bourgain–Chang, C. R. Acad. Sci. Paris Ser. I 339 (2004) 463–466, "Sum-product theorem and exponential sum estimates in residue classes with modulus involving few prime factors" (SOURCED; read in full).**
  - Hypotheses throughout: q = p₁^{α₁}⋯p_r^{α_r} with **α₁+…+α_r < C** and **every p_i > q^{ε₀}**.
  - Results:
    - Thm 1.1 (sum-product): |A+A| + |A·A| < |A|^{1+ε} forces \|A\| > q^{2−δ} or \|π_p(A)\| < Cq^δ for some p\|q.
    - Thm 2.1: \|Σ_{x∈H} e_q(ax)\| < C\|H\|q^{−δ} for subgroups with \|π_p(H)\| > q^ε.
    - Thm 2.5: incomplete sums Σ_{s≤t} e_q(aθ^s), assuming O_p(θ) > q^ε.
  - **Not applicable to our modulus q = 3^{n+1}.** p = 3 is fixed and the exponent is unbounded, so both hypotheses fail.
  - It is in fact the excluded case. The obstruction to sum-product mod q is "large intersection with a translate of a subring", and mod 3^n the subrings 3^jℤ and the groups 1 + 3^jℤ (≅ ℤ/3^{n−j} through log₄) are exactly the structure of κ. The fixed-p, r → ∞ regime is the p-adic one; the relevant tools there are the director's list: Postnikov's linearization and p-adic stationary phase.
- **Orponen–de Saxcé–Shmerkin, arXiv:2309.03068, "On the Fourier decay of multiplicative convolutions" (SOURCED, abstract and Thm 1.5).**
  - Statement: for probability measures μ_j on [−1,1] with δ-scale s_j-energy ≤ δ^{−ε} and Σs_j > 1, the transform of the multiplicative convolution decays: \|∫e(−ξx₁⋯x_n)dμ₁⋯dμ_n\| ≤ \|ξ\|^{−τ}.
  - Real line only; no p-adic analogue is stated.
  - Relevance (INFERENCE): structurally the closest known statement to the L⁴ factor (a), the Fourier decay of the multiplicative structure of 1+3Y. A p-adic analogue would need a replacement for the subring obstruction.
- **Net (SOURCED negative).** No off-the-shelf theorem covers (a) for the modulus 3^n. This is consistent with §7.4's reading that LE is a sum-product-type statement in a regime (fixed p) where the generic sum-product machinery is degenerate.
