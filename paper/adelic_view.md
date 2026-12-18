# The 2-adic/3-adic view: Syracuse laws as 3-adic Bernoulli convolutions

Labels: LEAN, PROVED (paper), VERIFIED (numerics), SOURCED, INFERENCE, SPECULATION. No claim about Collatz itself.
Started 2026-12-18 after the "step back, new point of view" discussion.

## 1. The frame (PROVED, elementary)

- **Skew product.** On Z₂ × Z₃ let T̃(x, y) = (T(x), y/2) if x is even, and ((3x+1)/2, (3y+1)/2) if x is odd.
  - The first coordinate is the 2-adic Collatz map. It is conjugate to the full one-sided shift and preserves Haar (SOURCED: Lagarias 1985; Bernstein–Lagarias).
  - The second coordinate is passive: it is driven by the parity sequence of x.
  - The integers sit on the diagonal Δ = {(n, n)}, which T̃ preserves.
  - The "fight between 2 and 3" in this picture: the 2-adic place decides, the 3-adic place records.
- **Tao's law is an IFS stationary measure.**
  - In Syracuse (odd-only) form the 3-adic fiber maps are φ_a(y) = 2^{−a}(3y+1), a ≥ 1.
  - Each φ_a contracts Z₃ by exactly |3|₃ = 1/3.
  - With weights P(a) = (1−θ)θ^{a−1}, the stationary measure μ_θ = Σ_a P(a)·(φ_a)_*μ_θ is Tao's Syrac law (θ = ½) and our θ-family. The recursion p_{n+1}(x) = Σ_a P(a)·p_n(φ_a^{−1}x) is exactly the stationarity equation read modulo 3^{n+1}.
  - So **μ_θ is a 3-adic Bernoulli convolution**: equal contraction 1/3, countably many translations 2^{−a}, geometric weights.
- **Entropy vs Lyapunov.** The letter entropy is H(θ); the Lyapunov exponent (the log of the contraction) is log 3. Our θ₁ = 0.3909 is H(θ₁) = log 3, the classical threshold of the theory.

## 2. Separation comes for free (PROVED, short)

For a word w = (a₁, …, a_k), φ_w(y) = 3^k 2^{−S}y + F(w), with S = Σa_j and F(w) = Σ_j 3^{j−1}2^{−(a₁+…+a_j)}.

- **No exact overlaps.** Distinct words of the same length give distinct offsets, hence distinct maps.
  - v₂(F(w)) = −S(w): the last term has the strictly most negative 2-adic valuation. So equal offsets force equal S.
  - For a fixed S, 2^S F(w) = Σ_{j=1}^{k} 3^{j−1}2^{e_j} with e₁ > … > e_k = 0.
  - Subtracting the known top term 3^{k−1} leaves a number whose 2-adic valuation is e_{k−1}: only one term has the minimal exponent, and its coefficient is odd. Recursing recovers every e_j, hence w.
- **Exponential separation (product formula).**
  - If F(w) ≠ F(w') then x = 2^{S+S'}(F(w) − F(w')) is a nonzero integer with |x|_∞ < 3^k·2^{S+S'}.
  - Hence |F(w) − F(w')|₃ ≥ 1/|x|_∞ > 3^{−k}2^{−(S+S')}.
  - For typical words, S ≈ k/(1−θ), so the separation is exponential in k.
  - In the real Bernoulli-convolution theory this is the hard hypothesis: it fails for some parameters, and is known only for algebraic ones and for all but a small exceptional set. Here it holds for every word, because a real and a 3-adic absolute value multiply to at least 1 on nonzero integers.

## 3. Dimension: min(1, H/log 3)

- **Upper bound (LEAN core / PROVED).** μ_θ mod 3^n is the image of the first n letters, so H(μ mod 3^n) ≤ n·H(θ). This is our Shannon/Rényi bound; thin θ ⇒ singular.
- **Lower bound (SPECULATION, strongly supported).** dim μ_θ = min(1, H(θ)/log 3), i.e. no entropy is lost to near-overlaps.
  - This is the non-archimedean analogue of Hochman's theorem (SOURCED for ℝ: Hochman 2014, Annals) under the separation of §2.
  - **e88 (VERIFIED numerics, n ≤ 13).** The increments H(μ mod 3^{n+1}) − H(μ mod 3^n) rise monotonically. Aitken-extrapolated limits versus the prediction:
    - θ = 0.20: 0.626 vs 0.6255;
    - θ = 0.25: 0.747 vs 0.750;
    - θ = 0.30: 0.868 vs 0.873;
    - θ = 0.50: 1.096 vs log 3 = 1.099.
  - Near θ₁ the convergence is too slow to extrapolate.
  - Consequence if true: the thin-phase measures have exactly the dimension the entropy allows. That would be a quantitative upgrade of "singular".

## 4. Tao's §6 read as a Shmerkin-type decomposition (SOURCED reading + INFERENCE)

- **What §6 does** (Erdos1135/Tao/Section6, `taoSection6FixedSliceOscillation_sq_le`, read 2026-12-18):
  Osc_{m,n}(slice)² ≤ δ_tail² · 3^n · Σ h².
  - The head h has k+1 letters, gated to an exact letter-sum l and typicality, and is injective mod 3^n (Cor 6.3).
  - Σ h² ≤ 2^{−l} because all gated words have the same weight.
  - The tail supplies the Fourier decay δ (Prop 1.17).
- **Shmerkin's scheme** (SOURCED for ℝ: Shmerkin 2014, GAFA): a measure with full L²-dimension convolved with a measure with power Fourier decay is absolutely continuous. Tao's head plays the "full L²-dimension" role, the tail plays "Fourier decay".
- **Why gating matters.** On the gate every word has the same probability, so the collision exponent is the Shannon entropy H(θ), not the Rényi-2 entropy. The global L² criticality at θ = ½ (A₂ = 3(1−θ)/(1+θ) = 1) therefore never enters.
- **Head fraction.** Injectivity forces e^{H·k} ≲ 3^n, and filling the 3^n cells needs e^{H·k} ≳ 3^n. So k/n = log 3 / H(θ).
  - At θ = ½ this is 0.79 (Tao's constraint is 20k ≤ 17n, i.e. 0.85).
  - The tail fraction 1 − log 3/H(θ) is positive **iff θ > θ₁**.
- **Reduction (INFERENCE, to be proved).** For every θ > θ₁: Prop 1.17 for Geom(θ) (polynomial finest-scale Fourier decay for tails of length εn), plus the θ-version of §6's gate/concentration bookkeeping, gives Prop 1.14(θ), hence μ_θ ≪ Haar.
  - This would cover the whole thick phase, θ > ½ included, where a.c. is currently only Conjecture R (numerics).
- **e85 (VERIFIED numerics).** Finest-scale Fourier decay holds at every θ tested, thin included (θ = 0.25: 0.72 → 0.34; θ = 0.5: 0.58 → 0.027, n ≤ 12), with no break at θ₁.
  - So the Fourier input looks θ-robust, and the phase transition sits entirely in the head's entropy. This is consistent with the reduction.
- **Where it could break.**
  - (a) **Tao's §7 (Prop 1.17), read 2026-12-18 in the formalization (SOURCED reading + INFERENCE).** Its θ-sensitive inputs are:
    - **Pair grouping.** §7 groups the letters in pairs and conditions on the pair-sum b = a + a′. For Geom(θ), P(a, a′) = (1−θ)²θ^{b−2} depends only on b, so given b the split is uniform for every θ (PROVED, one line; memorylessness). The b = 3 cancellation factor is therefore θ-free; only the law of b changes, to (b−1)(1−θ)²θ^{b−2}.
    - **Renewal centring.** Lemma 7.7 / (7.52)–(7.54) centre the horizontal displacement at s/E[b] with E[b] = 4.
      - The Case 3 split uses the thresholds Jtot ≥ 9m/10 and prefix J ≥ 4m/5. "BadPre" must be a large deviation, which needs log₂9/E[b] < 4/5.
      - At θ = ½ the margin is 0.8 − 0.7925 = 0.0075 (`currentScaleHighJMargin`). This is razor-thin, and it is the only tight θ-dependent constant found.
      - The constants 4/5 and 9/10 appear to be free split parameters, needing only log₂9/E[b] < 4/5 < 9/10 < 1.
      - So §7 should need only E[b] > log₂9, i.e. E[a] > log₂3: **negative drift of the random Syracuse model, θ > θ* = 1 − 1/log₂3 = 0.3691.** Tao's literal constants work down to θ ≈ 0.495 only.
    - **Not checked:** the local-limit and Pascal-Gaussian lemmas (θ enters only through the moments of b), and the white-point counting (a geometric argument, apparently θ-free).
    - **Thresholds so far:** θ* = 0.369 (drift, §7) < θ₁ = 0.391 (entropy, §6) < ½ (L², used by neither). The binding one is θ₁, which is exactly where singularity begins.
    - **Conjecture (SPECULATION, with a concrete route): sharp phase transition, μ_θ ≪ Haar iff θ > θ₁.** The case θ = θ₁ is open. The route is §7 with retuned split constants (θ > θ*) plus §6 with head fraction log 3/H(θ) < 1 (θ > θ₁).
  - (b) The Cor 6.3 typicality window and the m ≥ 0.9n large-branch constraint may need c bounded away from 1. That would leave a gap above θ₁ even if (a) holds.

## 5. Furstenberg ×2×3 and the solenoid (SPECULATION, directions only)

- Z[1/6] is a cocompact lattice in ℝ × ℚ₂ × ℚ₃. Multiplication by 2 and by 3 are automorphisms of the solenoid (ℝ × ℚ₂ × ℚ₃)/Z[1/6].
- The Syracuse maps are affine maps x ↦ 2^{−a}(3x+1) in this group. The branch choice (the parity) is a 2-adic digit, which is what breaks the group structure.
- Rigidity theorems (Rudolph, Host, Lindenstrauss) classify positive-entropy measures invariant under the whole ×2,×3 action. Collatz is a single "chosen" path, not the whole action.
- No mechanism linking this to cycles or divergence has been identified. The only rigorous bridge so far is §2: the product formula gives separation.

## 5b. Literature check (2026-12-18, via a search agent; SOURCED as reported, links not all re-opened by us)

- **Known.**
  - Tao (arXiv 1909.03562, Remark 1.13) already identifies Syrac(Z₃) as "the unique stationary measure" of x ↦ (3x+1)/2^a with probability 2^{−a}. So §1's frame is Tao's; our additions are the θ-family and the dimension/separation analysis.
  - Bernstein–Lagarias: the 2-adic shift conjugacy.
  - Petojević–Tamura (arXiv 2611.39424, Nov 2026, §10): Collatz on Ω = ℝ×ℤ₃×ℤ₂, proving ergodicity of the S-adic map. No Furstenberg, solenoid or Z[1/6].
  - Siegel's (p,q)-adic analysis (arXiv 2412.02902, 2601.17030).
  - An unrefereed preprint (preprints.org 202608.0627, "Coincidence of critical thresholds for Collatz-type maps") reportedly states the similarity dimension H(ν_q)/log a for countable affine IFS laws. It appears to cover only actual valuation laws, with no free θ. Not read by us.
- **Nearest theory.**
  - Hare–Vávra (J. Fractal Geom. 2024, arXiv 2307.07375): p-adic self-similar sets and measures with multipliers ±p^k. Our multipliers 3·2^{−a} include unit factors, so we fall outside their class.
  - Rapaport–Varjú (Duke 2024, arXiv 2010.01022): Hochman's entropy-increase method over function fields.
  - Lindenstrauss–Meiri–Peres (Annals 1999): entropy of convolutions via subgroups of Z/p^k.
  - Bourgain (2007): sum-product in Z/qZ.
- **Not found (apparently new):**
  - the θ-family and a dimension or a.c. transition at H(θ) = log 3;
  - a Hochman/Shmerkin-type theorem for 3-adic self-similar measures with unit multipliers;
  - Tao's §6 read as a Shmerkin decomposition;
  - the §7 drift threshold θ* = 1 − 1/log₂3;
  - any ×2×3-rigidity link.
  - "Not found" is only a search result, not proof of novelty.

## 6. Next steps

1. Read Tao §7 (Erdos1135/Tao/Renewal, Fourier) for every use of θ = ½: the per-letter law, the renewal density, the white-point density.
2. Read Cor 6.3's typicality range for θ-dependence.
3. Prove the no-overlap lemma and the separation bound in Lean (elementary integer arithmetic).
4. e88 at larger n for θ near θ₁, as a test of the dimension formula where convergence is slowest.
5. Literature check (running): p-adic Hochman theorems, Tao's law as an IFS measure, Collatz skew products.
