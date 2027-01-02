> **CORRECTION (2027-01-02, fresh review; see the review section at the end).** The headline below overstates the evidence. Corrected headline: **E1-a stays CONJ. The data are consistent at the ~1e−3 level in θ (INFERENCE), and depths k ≤ 17 cannot test below that.** Specifically:
> - "λ_k < Λ_k with shrinking gap" is not evidence for E1-a. The two numbers are on different footings: even the pure closed part (ζ_k = z_{k+1}/z_k) sits above Λ_k at every tested (θ, k).
> - The support cone a+1 ≤ 2b, b+1 ≤ 2a is **false** (irreducible E1 pair of content (20,10), rechecked exactly). Shells 19–25 are therefore "known cells only", not complete. **CORRECTION (2027-01-02, referee of drafts_merge_slopes, computer-assisted exhaustive):** every content outside the strict cone with a + b ≤ 25 was checked directly (248 contents, 8.2M paths, 43.5M merged ordered pairs): 0 atoms. So shells ≤ 25 ARE complete (computer-assisted); the extrapolations stay INFERENCE. The first cone violation is at N = 27: 160 atoms of content (18, 9) (and 160 at (9, 18)), e.g. u = (5,2,1,2,1,2,1,1,1,1,3,1,1,1,1,1,1,1,1), v = (1,1,1,1,2,2,1,1,1,2,2,1,1,1,2,2,2,2,2). Script experiments/e552_merge_slopes/review_cone_check.py.
> - The claimed agreement "to ~5e−4" fails: the direct extrapolation is still rising.
> - θ_B ∈ [0.5633, 0.5643] is INFERENCE, with 0.5634 its low end. The rigorous bound stays θ_B ≥ 0.562955.

# CONJ E1-a tested with the symmetric object B₀ (draft, e538; 2027-01-02)

Context: drafts_mirror_renewal.md (B = {RR, UU} ∪ B₀, K = 1/(1 − x − y − B₀), Prop 4.1, Cor 4.2), e1_theory §3
(renewal identity, CONJ E1-a in rate form), §9.1; tangent_pairs_course III.4 (CONJ E1-a, threshold form); e336 and
l2_geometry §7.8h (the direct θ_c(E1) ≈ 0.564). Script: `experiments/e538_B0_asymptotics.py` (caches in
`experiments/data/e538_*.json`). Prior-art grep (paper/*.md: "E1-a", "Domb", "recurrent", "null-recurrent"): E1-a
is only stated and argued from the climbing certificates (INFERENCE, "not independent evidence"); no quantitative test
and no growth analysis of B₀ found. Not reviewed yet. **Nothing here bears on the Collatz conjecture.**

## 0. Summary

- **θ_B** := sup{θ : X + Y + B₀(X, Y) > 1}, X = 3(1 − θ)², Y = θ², is the threshold of the full first-return series
  (Prop 4.1), so CONJ E1-a (threshold form) is θ_c(E1) = θ_B. Rigorously θ_c ≥ θ_B (§1), and the window (17, 14)
  gives θ_B ≥ 0.562955 (e537, computer-assisted).
- **Estimate** (INFERENCE, extrapolation): θ_B ≈ 0.5634 (three routes agree: 0.56343, 0.56353, 0.5633–0.5634);
  at most 0.5643 if the series were critical, which the data disfavour.
- **Inside, not on the boundary** (INFERENCE, supported): at the root, the shell sums of B₀ decay with ratio about
  0.88–0.92 per unit of a + b, while those of K are flat (0.995–0.998, a pole). On the slice x = y, B₀ grows about
  2.05 per shell against 2.29 for K. So θ_B is a genuine root (a pole of K), not a branch point. The opposite happens at
  g = −1, which is critical by a closed form (§4.1); it serves as a control.
- **Rate test (VERIFIED, k ≤ 15, six θ ∈ [0.50, 0.57]).** Λ_k is the closed-part growth rate from merges of length
  ≤ k + 1 (a rigorous lower bound for the true rate). The direct single-point ratio λ_k = δ_{k+1}/δ_k (e336) is
  **below** Λ_k at every θ and every depth k = 6..15. The gap shrinks: about −1.2·10⁻³ at k = 10–12, −7.5·10⁻⁴ at
  k = 13–14, −2.6·10⁻⁴ at k = 15. At finite depth, the non-merging pairs never add growth beyond the exact merges.
- **Comparison.**
  - Direct θ_c(E1): 0.5630 (raw λ₁₇ crossing) to 0.5640 (extrapolated), with the reviewer's Aitken range 0.563–0.565.
  - θ_B: 0.5633–0.5635.
  - With the same extrapolation (k_end = 14) the two coincide, 0.56343 against 0.56343. At θ = ½ the rates agree:
    Λ_∞ ≈ 1.1301–1.1302, λ_∞ ≈ 1.1303.
- **Verdict:** E1-a is **supported**, within about 5·10⁻⁴ in θ and about 2·10⁻⁴ in rate. It is undecidable below that
  resolution, because λ_k is not converged at k = 15–17. b = −2 is consistent but noisier (±10⁻³).
- **Diagonal growth of B₀:** not identified analytically.
  - The L = E diagonal b_{n,n} has 3-step growth 3.36, 3.86, 4.43, 4.72 (n = 11..14), still rising; log(b_{n,n}/C(2n,n))
    lies in −3.8…−3.2.
  - The −1 analogue is exactly computable: growth 9 per diagonal step, shared by K and B₀ (critical).
  - A₂ enters only through X + Y = 1 ⟺ A₂ = 1 ⟺ θ = ½.

## 1. Objects and rigorous inequalities

- The weight of a merged pair of content (a, b) = (L − 1, E) is X^{L}Y^{E}. With a time variable z per letter,
  Σ_n z^n (M^n)_{00} = K-type renewal in L, so the closed part grows at the rate Λ(θ) = 1/z*, where z* is the least
  positive root of zX + Y + B₀(zX, Y) = 1 (e1_theory Prop 3.2 in the B₀ form; PROVED (paper), algebra).
- Λ(θ) > 1 ⟺ X + Y + B₀(X, Y) > 1 (the left side of the root equation increases in z). So θ_B = sup{θ : Λ > 1}.
- **Rigorous directions (PROVED (paper)).**
  - λ(E1, θ) := limsup Q_n^{1/n} ≥ Λ(θ) ≥ Λ_k(θ), with Λ_k the rate from the B₀ coefficients with a ≤ k (merges of
    length ≤ k + 1). Reasons: Q_n ≥ (M^n)_{00}, and truncating B₀ is coefficientwise.
  - Q_n(E1) → ∞ wherever X + Y + B₀ > 1: Cor 4.2 applies to a finite truncation as soon as the full sum exceeds 1.
  - Hence θ_c(E1) := sup{θ : Q_n(E1) → ∞} ≥ θ_B, and E1-a is the reverse inequality.
- **CONJ E1-a.** Threshold form (course): θ_c = θ_B. Rate form (e1_theory §3): λ = max(1, Λ). The rate form implies the
  threshold form (with θ_c read as the point where λ crosses 1). Caveat (e1_theory §3(a)): the open part could still
  grow subexponentially, and that matters for boundedness (Lemma D), not for rates.

## 2. Data (VERIFIED, exact integers)

- The E1 table, window L ≤ 17, E ≤ 14 (path grading a ≤ 16, b ≤ 14), is extended by the mirror b_{a,b} = b_{b,a}
  (Theorem 3.2 of the mirror draft, PROVED): 113 nonzero coefficients.
- The b = −2 table, window (16, 13): 89 nonzero.
- Control 0: every e537 box threshold is reproduced from the cache: (7,6) 0.557586, (8,6) 0.559056, (12,10) 0.561913,
  (15,12) 0.562605, (17,14) 0.562955. Wrong variant: without the mirror extension the value is 0.562912.
- **Support cone (VERIFIED on the window; INFERENCE beyond).** Every nonzero E1 coefficient satisfies a + 1 ≤ 2b and
  b + 1 ≤ 2a (edge attained at (7, 13)), so each row of B₀ appears to be a polynomial in y.
  At b = −2 the cone is a ≤ 2b, b ≤ 2a ((14, 7) is nonzero).
- **Shell completeness.** Shells N = a + b are complete for N ≤ 18 rigorously (rows a = 0, 1 vanish, PROVED).
  They are complete for N ≤ 25 if the cone holds.

## 3. θ_B from the shell truncations (INFERENCE; numbers VERIFIED)

- θ_N = root of X + Y + Σ_{a+b≤N} b_{a,b}X^aY^b = 1.
  - N = 12..18: 0.558370, 0.559107, 0.559733, 0.560214, 0.560673, 0.560996, 0.561311 (rigorous).
  - N = 19..25 (cone): 0.561570, 0.561783, 0.562007, 0.562161, 0.562316, 0.562450, 0.562564.
- The sequence has a period-3 modulation (origin not analysed), so it is extrapolated in blocks of 3. The last block ratios are 0.659
  and 0.682, about 0.88 per shell.

| extrapolation from N ≤ 25 | block-geometric | geometric with ratio trend | power law Δ ~ N^{−3.0} |
|---|---|---|---|
| θ_B | 0.56343 | 0.56353 | 0.56425 |

From N ≤ 18 alone the extrapolation is unstable (0.5629 / 0.5645 / 0.5649), so the cone shells matter.

- **Synthetic control.** B₀ = c(1 − √(1 − 4qκxy)), κ = 1/(4X₀Y₀), with c chosen so that the root is exactly
  θ₀ = 0.563; the true per-shell ratio at the root is √q. Shells N ≤ 24:

| q | geometric | power law | true |
|---|---|---|---|
| 0.88² | 0.562992 | 0.563047 | 0.563 |
| 0.95² | 0.562830 | 0.563443 | 0.563 |
| 1 (critical) | 0.556286 | 0.564166 | 0.563 |

  In every synthetic case the truth lies in [geometric, power-law]. At g = −1 (§4.1) the power law misses 1/3 by
  6·10⁻⁵. So the honest bracket is **θ_B ∈ [0.5634, 0.5643]**, and §4 says the geometric end applies.

## 4. Is the root inside the convergence domain of B₀? (INFERENCE, supported)

At θ = 0.56343 (X + Y = 0.8892), with t_N = Σ_{a+b=N} b_{a,b}X^aY^b:
- **Block means of √(t_N/t_{N−2}):** 0.752, 0.805, 0.851, 0.870, 0.876 (N ≤ 13, …, 25).
  - The increments shrink fast: +0.053, +0.046, +0.019, +0.006, i.e. ratios 0.41 then 0.33.
  - In the critical controls the increments decay slowly: −1 gives ratios 0.79–0.83, and the synthetic critical case is
    1/N-like.
- **Domb–Sykes limits** (r_N = r(1 + g/N) through consecutive blocks): 1.034, 1.098, 0.990, 0.923, decreasing.
  - On the controls the method recovers 0.886 (true 0.88), 0.957 (0.95) and 1.010 (1), and 1.04 at −1 (true 1).
  - So the E1 ratio is about 0.88–0.92 < 1. The irregular E1 sequence makes the Domb–Sykes values jumpy.
- **K at the same point** (all merged pairs, N ≤ 16): √(t^K_N/t^K_{N−2}) = 0.995, 0.996, 0.996, 0.997, 0.997, 0.998 → 1,
  as a pole on the curve x + y + B₀ = 1 requires. B₀ at the same N: 0.60–0.96, clearly separated.
- **Slice x = y.**
  - B₀ shell growth (block means): 1.740, 1.886, 1.984, 2.028, 2.043. The increments shrink 0.68 → 0.45 → 0.34, so the
    limit is about 2.05 and the radius about 0.49.
  - K shell growth k_N/k_{N−1} = 2.2827, 2.2833, 2.2849 (N = 14..16).
  - The root of 2x + B₀(x, x) = 1 is 0.43709 at N = 25, geometric limit 0.43633, so 1/x* = 2.292, matching K's growth.
  - So K's singularity is the renewal pole, strictly inside B₀'s radius (0.436 against about 0.49).
  - At −1, by contrast, K and B₀ grow at the same rate (2.937 and 2.805 at N = 24, both → 3).

**Reading.** At E1 the renewal root is reached inside the domain of B₀: a positive-recurrent-type renewal, with
truncation errors decaying like about 0.88^N. So θ_B is a genuine root, and the geometric extrapolation 0.5634 is the
relevant one. INFERENCE: N ≤ 25, and the cone is assumed for N > 18.

### 4.1 The critical control g = −1 (closed form; DRAFT (paper sketch) + VERIFIED)

- At −1 a merge of equal (L, E) means letterwise equal parities. With s = √y,

    K(−1)(x, y) = CT_w[φ/(1 − xφ)],  φ(w) = ½[1/((1 − sw)(1 − s/w)) + 1/((1 + sw)(1 + s/w))].

  The DP from this description matches brute-force W(−1) merges, T ≤ 12, with 0 mismatches; c_{2,2} = 5 and c_{3,1} = 3.
- By the local limit theorem, CT[φ^L] ~ C·φ(1)^L L^{−1/2}. So K converges iff xφ(1) = x(1 + y)/(1 − y)² < 1, and it
  diverges like (1 − xφ(1))^{−1/2} on the curve.
- Hence B₀ = 1 − x − y − 1/K has a square-root branch point there, with x + y + B₀ = 1 exactly **on the boundary of its
  domain: critical.**
- On the θ-curve, xφ(1) = 3ρ > 1 for every θ < 1. The closed-part rate is exactly 3ρ, the full rate of Q_n(−1)
  (course Thm 4.2), and it is set by B₀'s singularity, not by a root.
- Numerics (truncations N ≤ 24):
  - slice roots 0.36908 (N = 8) … 0.34522 (N = 24), against 1/3;
  - shell ratio at the root 0.945 → 0.968;
  - closed rate at θ = 0.6: 1.2615, 1.3576, 1.4106, 1.4442, 1.4674 (N = 8..24), against 3ρ = 1.5937.
- Everything converges slowly (power law), unlike E1.

## 5. Rate test: direct λ_k against the closed Λ_k (VERIFIED; k ≤ 15 own runs, λ₁₆/λ₁₇ SOURCED)

- **Direct.** λ_k = δ_{k+1}/δ_k along E1 comes from e336 (single-point log-Fourier recursion; all 17 digits forced to
  E1 with seed m = 82488215, g = −4^m). It is rerun here for K = 15 (1.8 GB).
  - It reproduces e324/e336: λ₁₂(½) = 1.128738, and λ₁₅ ties in with the published λ₁₆ and λ₁₇.
  - Published values: λ₁₆ (e336 table, 4 digits) and λ₁₇ (l2_geometry §7.8h review, low-memory rewrite): 1.129882 (½),
    1.006168 (0.56), 0.995873 (0.565), 0.985555 (0.57).
- **Closed.** Λ_k comes from the B₀ rows a ≤ k.
  - Rows a ≤ 14 are complete up to the cone edge except b > 16; the missing part is ≲ 2·10⁻⁵ in Λ (estimated from
    the row profiles).
  - Row 15 is cut at b ≤ 14, which lowers Λ₁₅ by roughly 10⁻⁴.

| θ | λ₉ / Λ₉ | λ₁₂ / Λ₁₂ | λ₁₄ / Λ₁₄ | λ₁₅ / Λ₁₅ |
|---|---|---|---|---|
| 0.50 | 1.126574 / 1.127800 | 1.128738 / 1.129185 | 1.129405 / 1.129625 | 1.129633 / 1.129745 |
| 0.56 | 1.000052 / 1.002517 | 1.003700 / 1.004885 | 1.005009 / 1.005738 | 1.005695 / 1.005951 |
| 0.5625 | 0.994796 / 0.997318 | 0.998496 / 0.999722 | 0.999832 / 1.000591 | 1.000542 / 1.000807 |
| 0.565 | 0.989538 / 0.992116 | 0.993288 / 0.994555 | 0.994649 / 0.995440 | 0.995383 / 0.995659 |

- **λ_k − Λ_k < 0 at all 6 θ and k = 6..15**, with one near-tie (+1·10⁻⁵ at θ = ½, k = 8).
  The gap shrinks about 2× every 2–3 levels.
- Since λ ≥ Λ ≥ Λ_k rigorously, the direct finite-depth ratio underestimates the true rate by at least Λ_k − λ_k, and it
  shows no growth from non-merging near-collisions.
- **Extrapolation.** Both sequences get the same 3-level geometric extrapolation (triple k − 6, k − 3, k; the period-3
  modulation again), and the λ_∞ = 1 crossing is linearly interpolated in θ:

| k_end | 12 | 13 | 14 | 15 | 17 (published λ₁₇, triple 11, 14, 17) |
|---|---|---|---|---|---|
| direct θ_c | 0.56244 | 0.56283 | 0.56343 | 0.56402 | 0.56396 |
| closed θ_B | 0.56303 | 0.56331 | 0.56343 | 0.56333 | – |
| Λ_∞(½) / λ_∞(½) | 1.12979 / 1.12936 | 1.13007 / 1.12995 | 1.13017 / 1.13192 | 1.13012 / 1.13026 | – / 1.13030 |

- Raw crossings (no extrapolation): λ₁₄ 0.56242, λ₁₅ 0.56276, λ₁₇ 0.56300; Λ₁₄ 0.56279, Λ₁₅ 0.56289.
- The closed extrapolation is stable (0.5630 → 0.5633, ±10⁻⁴ over k_end = 13..15). The direct one is still drifting
  up (0.5624 → 0.5640).
- **Where "≈ 0.564" comes from, and its error bar.** e336 (overlap_locus census) gave λ₁₆ with a linear crossing at
  0.5629 ("slight underestimate"). The §7.8h reviewer's Aitken on λ₁₇ gave λ_∞(0.56) ∈ [1.0065, 1.0093] and
  λ_∞(0.565) ∈ [0.9962, 0.9995], hence **θ_c(E1) ≈ 0.563–0.565** (INFERENCE, depth 17, ±0.001). The extrapolations here
  sit in the lower half, 0.5634–0.5640.

## 6. b = −2 (second norm-3 point; same pipeline)

- The shell route gives 0.51623 (geometric), 0.51671 (trend) and 0.52125 (power law). The block ratios are noisy, because
  X + Y = 0.969 at the root, so the margin is small.
- The rate route gives closed 0.5153–0.5161 and direct 0.5145–0.5153 (k_end = 14, 15). Raw crossings: λ₁₅ 0.51417,
  Λ₁₅ 0.51460. The rigorous bound is 0.514599 (e537).
- λ_k < Λ_k at every θ ∈ [0.50, 0.52] and k = 6..15 (gap about −10⁻³ at k = 15, shrinking more slowly than at E1).
- Consistent with the b = −2 analogue of E1-a within about ±10⁻³. Inside-versus-critical cannot be decided here:
  the shell ratios are 0.85–0.97 and Domb–Sykes is erratic.

## 7. The diagonal growth of B₀ (question: related to −1 or to A₂?)

- **E1 (VERIFIED, n ≤ 14).**
  - b_{n,n} = 2, 2, 2, 14, 18, 100, 408, 1280, 4236, 15458, 73520, 367368, 1622644 (n = 2..14).
  - The 3-step growth (b_{n,n}/b_{n−3,n−3})^{1/3} is 3.36, 3.86, 4.43, 4.72 (n = 11..14).
  - log(b_{n,n}/C(2n,n)) = −3.45, −3.64, −3.78, −3.82, −3.60, −3.34, −3.21 (n = 8..14).
  - So, up to n = 14, the diagonal behaves like C(2n,n) ~ 4^n times a factor that is rising at the end. The limit is not
    determined (≥ 4 is likely: INFERENCE).
  - The slice growth of B₀ is about 2.05 per shell, close to the single-path count 2.
  - SPECULATION, not supported beyond N = 25: the B₀ domain touches x + y = 1 near the diagonal.
- **−1 (DRAFT + VERIFIED, §4.1).** The diagonal growth is exactly 9 per step (slice 3 per shell), and K and B₀ share it.
  It is a different regime: critical, and on the θ-curve it equals 3ρ.
- **A₂.** On the θ-curve X + Y = 1 ⟺ A₂ = X/(1 − Y) = 1 ⟺ θ = ½. Since B₀ > 0 this gives θ_B > ½ trivially. The E1
  shell ratio at the root (about 0.88) is numerically close to X + Y = 0.889 there. That would hold if B₀ grew like
  C(a+b, a) along the dominant ray (SPECULATION; the data show log(b/C) falling off the diagonal, so this is at best a
  near-coincidence).
- No analytic identification is claimed.

## 8. Verdict and what would change it

- **E1-a: supported at the available resolution; not decided.**
  - The threshold of the full first-return series is θ_B ≈ 0.5634 (bracket [0.5634, 0.5643]).
  - The direct θ_c(E1) is 0.5630–0.5650 (extrapolations 0.5634–0.5640).
  - At matched extrapolation they coincide (0.56343).
  - The rate-level test is sharper: at depths k ≤ 15 the direct growth ratio never exceeds the exact-merge rate of the
    same length, and the gap closes geometrically.
  - Labels: VERIFIED (finite data), INFERENCE (limits).
- **What would contradict E1-a.** Either of:
  - λ_k − Λ_k turning positive and growing with k;
  - a direct θ_c extrapolation converging clearly above 0.5643 (the critical upper end for θ_B).
  Neither is seen. The direct sequence is still rising (the k_end = 15 extrapolation gives 0.5640), so deeper λ_k
  (k ≥ 18) would sharpen the test. That needs a low-memory e336 (the K = 16 run exceeds 4 GB here).
- **Not claimed.** Nothing about subexponential open growth (boundedness at θ > θ_c), Lemma D, or the upper side at E1.
- **Next (cheap).**
  - A low-memory e336 (rfft, int32 tables) to reach λ₁₈–λ₁₉ at θ ∈ {0.5625, 0.565}.
  - A proof of the support cone, which would make shells N ≤ 25 rigorous (an archimedean/𝔭̄ size argument, cf.
    e1_theory Lemma 10.1).

## 9. Reproduce

```
cd experiments
R="./run_capped.sh --mem=3 --rss=4 --cores=2 --timeout=3000"
$R python e538_B0_asymptotics.py tables 1 17 14        # ~30 s
$R python e538_B0_asymptotics.py tables -2 16 13       # ~35 s
$R python e538_B0_asymptotics.py direct 1 15 0.5,0.55,0.56,0.5625,0.565,0.57
$R python e538_B0_asymptotics.py direct -2 15 0.5,0.51,0.5125,0.515,0.5175,0.52
$R python e538_B0_asymptotics.py analyze               # ~2 s
```
(--cores=2 so that the single-threaded job is not pinned to the same core as another agent's job.)


---

## Review (2027-01-02, fresh referee): rigorous chain HOLDS; interpretation FAILS; support cone FALSE

| claim | verdict | label |
|---|---|---|
| θ_c ≥ θ_B and λ ≥ Λ ≥ Λ_k | HOLDS | PROVED (paper) |
| λ_k < Λ_k as evidence for E1-a | FAILS as interpretation | VERIFIED as a number only |
| root strictly inside B₀'s domain | HOLDS WITH CAVEATS | INFERENCE, weakly supported |
| support cone | FAILS | false (explicit counterexample) |
| agreement to ~5e−4 | FAILS | — |

**(1) Rigorous side.** Q_n ≥ z_n, with Σ z_n s^n = 1 + sX·K(sX, Y); Cauchy–Hadamard and Pringsheim finish it. The referee rebuilt Q_n from the cached λ_k and matched an independent exact Q_n(E1) for n ≤ 6, so the indexing is correct. Wording fixes:
- Λ is 1/radius. ("Least root" presumes the root lies inside the domain.)
- Λ_k is the n → ∞ rate of merges whose irreducible factors have R-length ≤ k, not the rate of "merges of length ≤ k+1".

**(1′) Why the rate test is uninformative.** The same-footing closed quantity is ζ_k = z_{k+1}/z_k. It exceeds Λ_k at every tested (θ, k) (by 1.3–3.7e−4 at k = 15), because a renewal ratio approaches its asymptote from above. And λ_k < ζ_k as well. Near θ_c the increments of Q_n are almost entirely non-merged pairs: at θ = 0.5625, z_n ≈ 0.63 is flat while Q_16 = 5.77. Row 15 is cut at b ≤ 14, which biases Λ_15 low by ≈ 1.2e−4. Under an E1-a failure with θ_c − θ_B ≈ 5e−4, the open excess rate would only be ≈ 1e−3 and would first show up beyond depth 17. So the data cannot separate the two cases.

**A better same-footing test (suggested).** The open-excursion weights o_j = [x^j](Q/Z) are positive and decreasing for j ≤ 16 at all six θ. Their ratio rises toward 1 (0.9906 at ½, 0.9973 at 0.5625) and seems to converge to a positive constant. That describes a *neutral*, non-growing open part: consistent with E1-a to depth 16, but unable to resolve a ~1e−3 excess.

**(2) Support cone: FALSE.**
- Counterexample u = (3,1,4,2,1,2,1,2,1,1,1,1,1,2,2,1,1,1,1,1,1), v = (1,2,1,1,1,1,2,2,1,1,1,2,2,1,1,1,2,4,1,1,2). It is merged at E1 with no non-trivial merged prefix, content (20,10), so a+1 = 21 > 2b. Its mirror has content (10,20). I rechecked it with e537's exact ℤ[E1] arithmetic: W equal, only the trivial shared start state.
- A pumpable irreducible family with slope 1/3 also exists (entry, cycle [(1,1)³(2,1)(1,2)(2,2)]^m, exit; checked for m = 0..5; a permuted-cycle wrong variant fails to merge).
- The right question is the **minimum cycle mean of the interior state graph** on states (δ, F), with δ' = δ + a − b and F' = (g^b F + g^{−δ'} − 1)/3. Interior cycles of mean letter 4/3 exist, so no "U ≥ R/2" proof can work.
- The violations sit at shells N ≥ 30, so the window data are unaffected. Numerically, missing edge cells move θ_25 by ~4e−6. Every θ_N is in any case a rigorous lower bound for θ_B.

**Diagnostics.**
- Domb–Sykes is inconclusive: 2 of 4 values exceed 1.
- K's ratio → 1 does not distinguish a pole from a branch point.
- The x = y slice is a different point of the critical curve, and log-convexity does not transfer "inside".
- The geometric extrapolation is biased low in every synthetic case.

**(3) Extrapolation.** The direct crossing rises 0.56244 → 0.56283 → 0.56343 → 0.56402 (k_end 12..15). The k_end = 14 triple uses the anomalous λ₈ (λ₈ > λ₉ at every θ). "0.56343 = 0.56343" is a rising sequence crossing a stable one, not agreement. With the latest data the direct value is 5–7e−4 above the closed one, which is the direction an E1-a failure would point, though it is within the uncertainty.
