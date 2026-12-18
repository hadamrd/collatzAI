# The θ-phase diagram of Syracuse laws, seen as 3-adic self-similar measures with rotations

Labels: LEAN, PROVED (paper), VERIFIED (numerics), SOURCED, INFERENCE, SPECULATION. No claim about Collatz itself.
Started 2026-12-18; re-anchored the same day after reviewer notes.

**Context.**
- At Tao's point θ = ½, β = 1, ℓ > 0, absolute continuity and x^{1−o(1)} counting are machine-checked by El Jaouhari (unrefereed). Our independent audit: build ✓, own axiom checks ✓, statement faithfulness ✓, leanchecker 390/390 ✓; see LOG.
- Our own β ≤ 1.0791 certificate is now independent corroboration.
- What nobody else has, as far as we found, is the **θ-family**: the phase diagram below, and the separation lemma that makes a sharp threshold plausible.

## 0. The phase diagram (centre of gravity)

Letters P(a) = (1−θ)θ^{a−1}, a ≥ 1; θ = ½ is Tao's law. There are three thresholds, and they have different meanings:

| threshold | value | meaning |
|---|---|---|
| θ_dyn = 1 − log₃2 | 0.3691 | mean letter 1/(1−θ) = log₂3: the **real** Lyapunov exponent log 3 − E[a] log 2 of the random Syracuse map is 0. Orbits grow below it and shrink above it on average. A **dynamical** threshold. |
| θ₁ | 0.3909 | Shannon entropy H(θ) = log 3, the **3-adic** contraction rate. The **measure-theoretic** threshold. |
| θ₂ = ½ | 0.5 | Rényi-2: A₂ = 3Σ P(a)² = 3(1−θ)/(1+θ) = 1. The **L²** threshold. |

| θ range | orbits on average | the law μ_θ | status |
|---|---|---|---|
| θ < 0.369 | grow | singular | **LEAN** core (Rényi/Shannon bound) + PROVED (Kakutani, SOURCED) |
| 0.369 < θ < 0.391 | shrink | still singular (entropy deficit) | same |
| θ = 0.391 | shrink | expected: full dimension but **singular** | SPECULATION (critical case) |
| 0.391 < θ < ½ | shrink | conjectured **absolutely continuous**, with L² divergent: normalized L² ≥ A₂^n, A₂ > 1 | L² divergence **LEAN** (`syr_moment_iter`, general weights); a.c. SPECULATION |
| θ = ½ | shrink | absolutely continuous (Tao's Prop 1.14 ⇒ L¹-Cauchy densities), exactly L²-critical, ℓ > 0 (El Jaouhari) | PROVED given Tao (SOURCED); LEAN by El Jaouhari, audited |
| θ > ½ | shrink | conjectured a.c. with bounded L² (Conjecture R) | VERIFIED numerics only |

**Conjecture (sharp transition; SPECULATION).** μ_θ ≪ Haar if and only if θ > θ₁. At θ = θ₁ itself, μ_θ has dimension 1 but is singular.

**Reading the two lower thresholds.**
- θ_dyn concerns the real size of orbits; θ₁ concerns the 3-adic law. They differ, and the window between them is real: orbits shrink there, yet the law is provably singular.
- So a drift condition θ > θ_dyn, which Tao's §7 appears to need (§4), can be a requirement of the *method*. It cannot be the threshold for absolute continuity, because the law is singular just above 0.369.
- The binding threshold for a.c. is θ₁.

**Why a sharp threshold is plausible here and not in general.**
- For real Bernoulli convolutions the entropy threshold fails because of algebraic coincidences between the maps (Pisot parameters: high entropy, yet singular).
- In our family the maps φ_a never change with θ; only the weights do.
- The separation lemma (§2, **LEAN**) rules out exact overlaps and gives exponential separation for every word. That removes the Pisot-type obstruction for all θ at once.

## 1. The frame

- **Tao's law is an IFS stationary measure** (SOURCED: Tao 2019, Remark 1.13; the θ-family is ours).
  - φ_a(y) = 2^{−a}(3y+1) on Z₃, and μ_θ = Σ_a P(a)·(φ_a)_*μ_θ.
  - Our recursion p_{n+1}(x) = Σ_a P(a)·p_n(φ_a^{−1}x) is exactly the stationarity equation read modulo 3^{n+1}.
- **Contraction plus rotation.** Each φ_a multiplies by 3·2^{−a}: a contraction by |3|₃ = 1/3, composed with multiplication by the 3-adic unit 2^{−a}, which is an isometry of Z₃.
  - So μ_θ is **a 3-adic analogue of a self-similar measure with rotations**, the setting of Hochman's ℝ^d inverse theorem in the real case.
  - The pure-power case (multipliers ±p^k) is Hare–Vávra's class (SOURCED, see §5); ours lies outside it.
- **Skew-product picture** (PROVED, elementary; SOURCED in part via Petojević–Tamura).
  - Collatz on Z₂ × Z₃: the 2-adic coordinate is the Bernoulli shift (Bernstein–Lagarias) and drives a passive 3-adic fiber; the integers are the diagonal.
  - Biased parity bits after each odd step give the θ-family.

## 2. No exact overlaps and exponential 3-adic separation (**LEAN**, `experiments/lean/Separation.lean`)

- **Encoding.** For a word w = (a₁, …, a_k), φ_w(y) = 3^k 2^{−S}y + F(w), with F(w) = Σ_j 3^{j−1}2^{−(a₁+…+a_j)} and S = Σ a_j.
  - In Lean, the reversed word r carries S r and G r = 2^S F(w) ∈ ℕ, with G(b :: r) = 2^b·G r + 3^{|r|}.
  - Translation validated: G(reverse w)/2^S = F(w) exactly, and G is odd, on 20,000 random words (VERIFIED).
- **Results** (core Lean, no Mathlib, standard axioms, 541 MB):
  - `G_odd`: G is odd for nonempty words with letters ≥ 1, so F = G/2^S is in lowest 2-adic terms.
  - `offset_inj`: **no exact overlaps**. Equal offsets and equal length force equal words.
  - `G_lt`: G r < 3^k·2^{S}.
  - `separation`: if 3^e divides the nonzero integer 2^{S+S'}(F(w) − F(w')), i.e. F(w) ≡ F(w') mod 3^e in Z₃, then 3^e < 3^k·2^{S}·2^{S'}. In other words |F(w) − F(w')|₃ > 3^{−k}2^{−(S+S')}: the product formula.
  - Non-vacuity: `decide` examples, including that (S, G) are both needed, since [1] and [2] share G = 1.
  - Brute-force cross-check: injectivity on all 26,332 words with k ≤ 7 and S ≤ 16 (VERIFIED).
- For typical words S ≈ k/(1−θ), so the separation is exponential in k, uniformly in θ.

## 3. Dimension min(1, H/log 3)

- **Upper bound (LEAN core).** H(μ mod 3^n) ≤ n·H(θ), hence singular for θ < θ₁.
- **Lower bound (SPECULATION, strongly supported).** dim μ_θ = min(1, H(θ)/log 3). This would be a 3-adic Hochman theorem with rotations, under §2.
  - e88 (VERIFIED numerics, n ≤ 13), Aitken limits of the entropy increments:
    - θ = 0.20: 0.626 vs 0.6255;
    - θ = 0.25: 0.747 vs 0.750;
    - θ = 0.30: 0.868 vs 0.873;
    - θ = ½: 1.096 vs log 3 = 1.099.
  - Near θ₁ the convergence is too slow to extrapolate.

## 4. Tao's route, read for θ-dependence (SOURCED reading of the Erdos1135 formalization + INFERENCE)

- **§6 (Prop 1.17 ⇒ Prop 1.14) is a Shmerkin-type split.**
  - Osc² ≤ δ_tail²·3^n·Σh², where the head h is gated to fixed length and exact letter-sum and is injective mod 3^n (Cor 6.3). Σh² ≤ 2^{−l}.
  - On the gate all words are equiprobable, so the collision exponent is the **Shannon** entropy, not the Rényi-2 entropy.
  - Filling the 3^n cells needs head fraction k/n = log 3/H(θ): 0.79 at θ = ½, against Tao's 0.85. A positive tail fraction requires exactly θ > θ₁.
- **§7 (Prop 1.17, Fourier decay).**
  - Pair grouping: given the pair-sum b, the split is uniform for every geometric law (PROVED, one line), so the b = 3 cancellation factor is θ-free.
  - Renewal centring s/E[b] has a tight margin 4/5 − log₂9/E[b] = 0.0075 at θ = ½. With the split constants retuned it needs E[a] > log₂3, i.e. θ > θ_dyn.
  - **Second-moment check (reviewer step 2).** §7 contains **no** Parseval, collision, `normSq` or sum-of-squares of the Syracuse law (grep over Fourier/ and Renewal/).
    - Its squares are Gaussian local-limit bounds for the letter random walk, e.g. exp(−r²/2m) tails of a fair-binomial row ("Pascal" formula), and Euclidean norms in the lattice geometry.
    - These are moments of the step law, finite for all θ. θ = ½ enters as "fair binomial", which becomes a biased binomial for other θ.
    - So §7 is **not L²-based** in the A₂ sense, and A₂ > 1 does not block pushing it below ½. Caveat: established by grep and reading the relevant files, not a line-by-line read of ~100k lines.
  - e85 (VERIFIED numerics): finest-scale Fourier decay at every θ tested, thin included, with no break at θ_dyn, θ₁ or ½.
- **CORRECTION (2026-12-18 night, see `paper/ac_tao_route.md`).** The head-fraction reading above is wrong *as a reading of Tao's §6*.
  - The head's injectivity mod 3^n is archimedean (2^l ≲ 3^n), which caps l ≤ n log₂3.
  - The gated collision is then 3^n·e^{−l h(θ)} ≈ 3^{n(1−h₂(θ))}, so §6 as written closes **only at θ = ½**.
  - The log 3/H(θ) condition needs a collision bound beyond injectivity, which is an L² flattening input that is not available.
- **Route to the conjecture (INFERENCE, superseded by the correction):**
  - §7 for Geom(θ): biased-binomial local limits plus retuned split constants, valid for θ > θ_dyn;
  - plus §6 with head fraction log 3/H(θ) < 1, valid for θ > θ₁;
  - together they would give μ_θ ≪ Haar for θ > θ₁.
  - Open risks: the Cor 6.3 typicality window, and the m ≥ 0.9n large-branch constraint, as the head fraction tends to 1 near θ₁.

## 5. Literature (SOURCED via a search agent, 2026-12-18; not all links re-opened by us)

- **Known.**
  - Tao, Remark 1.13: the stationary-measure view.
  - Bernstein–Lagarias: the 2-adic conjugacy.
  - Petojević–Tamura (arXiv 2611.39424): the S-adic Collatz map on ℝ×ℤ₃×ℤ₂ is ergodic.
  - Siegel: (p,q)-adic analysis.
  - An unrefereed preprint (preprints.org 202608.0627) reportedly states the similarity dimension H/log a for actual valuation laws, with no θ.
- **Nearest theory.**
  - Hare–Vávra (J. Fractal Geom. 2024): p-adic self-similar measures with multipliers ±p^k, i.e. no rotations.
  - Rapaport–Varjú (Duke 2024): Hochman's method over function fields.
  - Lindenstrauss–Meiri–Peres (Annals 1999); Bourgain (2007).
- **Not found:** the θ-family transition, a 3-adic Hochman/Shmerkin theorem with rotations, §6 as a Shmerkin split, the §7 drift threshold. "Not found" is a search result, not proof of novelty.
- **Targeted search (2026-12-18, second agent, about a dozen queries).** Phrases: "p-adic Bernoulli convolutions", "self-similar measures local fields", random affine maps on ℚ_p, p-adic Furstenberg / Ledrappier–Young / Hochman / Shmerkin. **No source treats p-adic self-similar measures with unit (rotation) factors, their dimension or their absolute continuity.** Nearest:
  - Aoun–Guivarc'h (arXiv 1705.09593, JEMS 2020): stationary measures of affine random walks over any local field, units included. Hölder regularity only.
  - Rapaport–Varjú (arXiv 2010.01022): a Hochman method in a characteristic-0 power-series field, not locally compact, so not ℚ_p.
  - Lindenstrauss–Varjú (Duke 2016) and Kittle–Kogler (arXiv 2409.18936, 2610.10511): rotations and absolute continuity, real case only.
  - **Verdict:** dim μ_θ = min(1, H/log 3) and a.c. above θ₁ appear open or unrecorded. Keep them labelled as conjectures. Still to check: papers citing Hare–Vávra, and "Erdős–Kahane p-adic".
  - Agent's heuristic (INFERENCE): units preserve every ball 3^k Z₃, so at scale 3^{−n} rotations may cost nothing. A 3-adic inverse theorem could then be easier than the ℝ^d one.

## 6. Direction only

(SPECULATION) Z[1/6] is a lattice in ℝ×ℚ₂×ℚ₃, and the Syracuse maps act on its solenoid. A link to Furstenberg ×2×3 rigidity is conceivable but unsubstantiated.

## 7. Next steps

1. Targeted literature search (phrases in §5).
2. §7 for Geom(θ): list the fair-binomial lemmas (Lemma77PascalGaussian, LocalLimit) and the split constants that need biased versions.
3. Cor 6.3's typicality window as k/n → 1.
4. e88 at larger n near θ₁.
