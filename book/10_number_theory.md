# 10. The number theory behind the wall

Without the Collatz details, the wall is this:

> Prove that two random lacunary 3-adic sums almost never agree to more digits than volume allows. The bound must be uniform enough to sum over all depths, and it must hold at the exact entropy threshold.

This chapter gives five readings of that sentence and says what each one does and does not buy. Its labels are mostly INFERENCE. It is the interpretive chapter of the book, and the place to start for a reader coming from number theory or fractal geometry.

Sources: the Claude Doc "The wall behind the 3-adic Syracuse L² problem" (§6, §7), `paper/bet2prime_prior_art.md`, `paper/l2_geometry.md`, `paper/overlap_locus.md`.

## 10.1 A 3-adic Solomyak problem on the critical line

For real Bernoulli convolutions Σ ±λ^n, Solomyak (Ann. Math. 1995) proved an L² density for almost every λ ∈ (½, 1), using transversality of power series. (SOURCED via Varjú's survey, prior-art note §2.) Peres–Solomyak (1998) treated biased weights, with threshold Σp_i² < λ, the direct analogue of our A₂ = 3Σp_a² < 1 (cited from memory, unverified: prior-art note §12).

- Theorem A (Chapter 4) is a transplant of this method to the 3-adic parameter g. Our search found no p-adic analogue of Solomyak, Peres–Solomyak or Shmerkin–Solomyak (prior-art note, "not found").
- **Charged pairs are tangencies.** A pair is charged when the word difference Δ(g) and its derivative Δ′(g) both vanish to depth r: transversality failing to order two.
- **W_D is a hierarchy of higher tangencies.** The class j of a near-tied pair is the 3-adic order of the next derivative Δ″ (Chapter 7).
- **Overlap roots play the role of Pisot parameters.** The points −1, E1 = (−1 + √−11)/2, D2 and the other overlap roots, where two word families have identically equal sums, correspond to the exceptional algebraic parameters (Erdős's Pisot reciprocals) of Bernoulli convolutions. Exact overlap roots are countable, so they are trivially Haar-null. CONJ OL (overlap_locus §6) says more: the exceptional set B_θ lies in super-exponentially small neighbourhoods of the roots. OL is strictly stronger than Lemma D, so it is not a route to it by itself. The earlier dimension estimate 0.82 for the exceptional set is withdrawn (l2_geometry §7.5).
- **The difference from the real case** (INFERENCE; the real-case facts are recalled from memory). In the real case transversality holds just above the L² edge, and the convolution trick (ν_λ as a convolution involving ν_{λ²}) carries results *away* from the edge into the rest of (½, 1). Here transversality fails exactly at the edge θ → ½, where it is needed. A convolution trick would not help there, since it moves results away from the edge, not toward it (Chapter 12, P10).

## 10.2 Mean squares of Dirichlet characters of 3-power conductor

The Poisson identity (LEAN, `BetPoisson.QgInf_poisson`) writes Q_n through the discrete-log law κ of 1 + 3Y_g. The characters of 1 + 3ℤ₃ are e(c·L(x)/3^k), with L the base-4 discrete log on 1 + 3ℤ₃ (l2_geometry §1),, i.e. Dirichlet characters of conductor 3^{k+1}. Schematically:

```latex
Q_n(g) \;=\; A_2 \sum_{\chi \bmod 3^{n}} P_{\theta^2}\big(\chi(g^2)\big)\; \big|\mathbb{E}\,\chi(1+3Y_g)\big|^2 .
```

So the wall is a **mean-square bound for depth-aspect character sums with random input**, in which the input itself depends on g. The depth aspect (conductor p^k, p fixed) is the setting where p-adic stationary phase gives strong bounds for fixed sums (Postnikov, Gallagher, Iwaniec, …). Here the sum is a random series, not an algebraic one, and l2_geometry §7.8e records why the standard tools do not transfer: Postnikov's formula linearizes only at high levels, and stationary phase applies only to complete sums.

## 10.3 Single powers are easy; whole words are hard

**Lifting the exponent (elementary).** For g ≡ 2 (mod 3) and even D,

```latex
v_3(g^D - 1) = v_3(g^2 - 1) + v_3(D),
```

and for odd D, g^D ≢ 1 (mod 3). Every near-coincidence of a single power with 1 is explicit, with no Baker-type input.

- The equal-run law of the −1 chain, E_t ≤ (A₂/κ₀)^{v₃D}κ₀^t (PROVED (paper), e397, Chapter 6), is sharp, and its exponent v₃D is this valuation (INFERENCE as to the link: at g = −1 itself v₃(g² − 1) = ∞, so LTE degenerates and the valuation enters through D alone).
- What is hard is the combinatorics of **whole words**: carries, pair walks, and the correlation between the delay digits of a near-tied pair and the digits already paid for. Both live on the same D-walk.
- So the 3-adic problem differs from its real twin, where 3^m ≈ 2^k is controlled by linear forms in logarithms (Baker). On the 3-adic side the single-power arithmetic is free. All the difficulty is combinatorial.

## 10.4 No Diophantine condition on g alone

For every 3-adic unit ℓ, the frequencies {uℓ/3^k}, u a unit mod 3^k, are exactly equidistributed (multiplication by a unit permutes the units). So **no condition on ℓ(g) by itself can separate good g from bad g**, unlike the circle-rotation small-divisor problems it superficially resembles.

- The small divisors come from the correlation between the phase ℓ(g) and the weights κ_g, which depend on g too. The cocycle is self-referential.
- Its fingerprint (VERIFIED, INFERENCE as to meaning): the coupling term, true phase minus uniform phase, has a tiny shell mean (< 10⁻³). Yet its correlation with Q_{n−1}(g) rises from about 0.8 to 0.97 for n = 4..7 in shell 1, and is 0.79–0.94 in shells 2–3 (e266, l2_geometry §8.2; the earlier 0.97–1.00 of §4 correlated with Q_n, which contains the term). Cosets that already carry excess energy receive more. This is a positive feedback.
- The layer operator (e399, I44) puts the same fact in spectral form. 0 ≤ H_k ≤ M·I with equality only at g = −1, and the mean eigenvalue is A₂ up to O(θ^P), P the order of g mod 3^{k−1}. Good g keep the Rayleigh quotient near the mean (0.9714 at g = 2, θ = 0.51, k = 6). Bad g push it above (1.08–1.10 at E1 and D2), and −1 sits at the top, M (e399).

## 10.5 What it says about 2 versus 3

At θ = ½, g = 2 the variable is not L² (LEAN). So L² methods cannot reach Collatz directly. Tao's almost-all theorem needs only polylogarithmic Fourier decay, which does not imply L²: it holds at (2, ½), where L² fails.

Behind both sits **base-2 versus base-3 independence**: how the base-3 digits of 2^S behave for a random exponent S.
- Fixed-exponent versions are famous open problems: Furstenberg's ×2×3 philosophy, and Erdős's question whether 2^n has a digit 2 in base 3 for every n > 8.
- Random geometric exponents smooth the problem. θ = ½ is exactly where that smoothing (the Rényi-2 entropy of the letters) balances the 3-adic volume.
- Reading (INFERENCE): **our wall is what remains of 2-versus-3 independence after that averaging.**
  - Above ½ the averaging is conjecturally enough for almost every base g (Lemma D).
  - At ½ it is exactly critical, and for g = 2 it is not enough for L².
  - For g = −1, with no independence at all, it fails for every θ.

## 10.6 Dictionary across the places

The same random series viewed at ℝ (g = 2) and at ℚ₃ (generic g). The left column is from the external spectral note; the right is ours.

| real / spectral side (g = 2) | 3-adic side (generic g) |
|---|---|
| E_θ(t) = 2^t − θ − (1−θ)3^t; Kesten exponent t* = 1 iff θ = ½ | A₂ = 3Σp_a² = 1 iff θ = ½ (Rényi-2 against 3-adic volume) |
| the two agree because p_a = 2^{−a} at ½ | 3(1−θ)/(1+θ) and 3(1−θ)/(2−θ) are different functions crossing 1 at the same point |
| near-coincidence 3^m ≈ 2^k, controlled by Baker | v₃(g^D − 1) = v₃(g² − 1) + v₃(D), exact (LTE) |
| exact coincidences 4 = 3 + 1, 9 = 8 + 1 set amoeba edges | exact word overlaps (−1, E1, D2, …) set renewal thresholds |
| dilation identity with constant coefficients | the same identity with a carry phase e(−{ξ}₃) (Ch. 9 §9.6) |
| roots of an exponential polynomial in t | roots in g of word-difference series Y_w(g) − Y_{w′}(g) |

## 10.7 The shape of a proof, if there is one

Every attack in this book has ended at the same statement in a different coordinate system:
- *pair language (Ch. 7):* near-tied pairs of class j have cost c^j with √c·λ < 1, λ the worst-case per-level letter growth. This is the corrected form of the gap; the summability form W_D′ was too strong (outline §5d, correction of 2026-12-21);
- *spectral language (Ch. 5):* the layer Rayleigh quotients λ_k(g) stay summably close to their mean A₂ for a.e. g (CONJ LE, spectral balance);
- *root language (Ch. 7, P5 of Ch. 12):* the overlap roots, indexed by total letter sum A and by shell v₃(g + 1) = s, are few enough, weighted by word probability, that their neighbourhoods have summable Haar mass.

INFERENCE: a proof must exploit **non-uniformity in g** (the barrier at −1 forbids uniform bounds; Chapter 6) and **memory across levels** (history-uniform bounds stop at M; e255, e399). The three languages differ in which of these two is easiest to express.
