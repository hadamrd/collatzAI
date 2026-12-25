# 4. Theorem A and the coset method

This chapter covers the averaged theorem (Theorem A), the 3-adic transversality idea behind it, the depth-r refinement per coset (Theorem A_r), and the coset certificates that push the result below Theorem A's threshold. The best of these is a computer-assisted a.e. result at the single value θ = 0.501.

**Scope.** Every statement here is about Haar-almost every g, or about averages over g. None says anything about g = 2, the Collatz point (paper/bet2prime_outline.md, preamble). Nothing here proves the Collatz conjecture.

## 4.1 Setting and the reduction chain

Fix θ ∈ (0, 1) and i.i.d. letters with p_a = (1−θ)θ^{a−1}, a ≥ 1. For a unit g ∈ ℤ₃^×, μ_{θ,g} is the law of

```latex
Y_\omega(g) = \sum_{i \ge 0} 3^i\, g^{-(\omega_1 + \dots + \omega_{i+1})},
\qquad
Q_n(g) = 3^n \sum_{x \bmod 3^n} \mu_{\theta,g}(x + 3^n\mathbb{Z}_3)^2 .
```

Q_n(g) depends only on g mod 3^n. A₂ = 3Σp_a² = 3(1−θ)/(1+θ) (paper/bet2prime_outline.md §1).

The **minus half** is g ≡ 2 (mod 3); the **plus half** is g ≡ 1 (mod 3). Theorem A lives on the minus half (paper/bet2prime_outline.md §1).

The reduction chain is elementary (paper/bet2prime_outline.md §2, §9):

| Lemma | Statement | Label |
|---|---|---|
| L0 | Q_n is nondecreasing, and sup_n Q_n < ∞ ⟺ μ has an L² density | PROVED (standard) |
| L1 | If sup_n E_G Q_n < ∞ on a Borel set G of positive Haar measure, a.e. g ∈ G has an L² density | PROVED |
| L2 | Q_m = A₂Q_{m−1} + R_m per g, with R_m the off-diagonal collision mass | PROVED |
| L3 | Averaged over all units, E Q_n ≥ n + 1 for every θ, so localization is needed | PROVED; VERIFIED |

L1 is monotone convergence. It is the step that turns an averaged bound into an a.e. statement (paper/bet2prime_outline.md §2).

For θ < ½, A₂ > 1 and Q_n ≥ A₂^n → ∞ for every g. So the a.e. L² threshold should be exactly ½ (paper/bet2prime_outline.md §1, "Target theorem").

## 4.2 Transversality: a 3-adic transplant

**The real template (SOURCED).** For Bernoulli convolutions, Solomyak proved an L² density for a.e. λ ∈ (½, 1). The criterion P(|ΣX_jλ^j − ΣX′_jλ^j| < r) ≤ Cr gives an L² density; Peres–Solomyak simplified the proof (Varjú, arXiv:1608.04210, Thm 2.6 and §2.3; paper/bet2prime_outline.md §10).

**The 3-adic copy.** Replace the contraction λ by |3|₃ = 1/3 and the parameter λ by the multiplier g. The threshold λ > Σp² becomes A₂ < 1 (paper/bet2prime_outline.md §3).

The collision function of two words with first letters a ≠ b, d = b − a, is controlled by

```latex
\Psi(z) = d\,z + \log W_u(z) - \log W_v(z), \qquad g = \varepsilon e^{z},\ z \in 3\mathbb{Z}_3,
```

with W = 1 + 3Y. A collision at level m happens iff v₃(Ψ(z)) ≥ m (paper/bet2prime_outline.md §3).

**The unweighted pair condition is false (PROVED).** By the lifting-the-exponent lemma, pairs with v₃(d) = t collide on every g with v₃(z) ≥ m − t. Their weight is about θ^{3^t}, superexponentially small, so only a weighted, averaged condition survives (paper/bet2prime_outline.md §3).

**Exact lemmas** (paper/bet2prime_outline.md §4; all PROVED, VERIFIED in e220):

| Type | Condition (minus half) | Behaviour of Ψ | Collision set |
|---|---|---|---|
| T1 | 3 ∤ d, d even | isometry of 3ℤ₃ | one ball; Haar measure exactly 3^{−(m−1)} |
| T2 | 3 ∣ d (so 6 ∣ d on the minus half), u₁ ≡ v₁ (2), σ ≢ 0 | 1/3-similarity | one ball or empty |
| Z | d odd, or 6 ∣ d with u₁ ≢ v₁ (2) | never zero mod 9 | empty for m ≥ 2 |
| T3 | σ ≡ 0 | no information at depth 2 | bounded by Cauchy–Schwarz |

The key tool is a difference-quotient lemma (DQ): (Ψ(z) − Ψ(z′))/(z − z′) ≡ d − 3(u₁ε^{u₁} − v₁ε^{v₁}) (mod 9), valid for all z ≠ z′ in 3ℤ₃ (paper/bet2prime_outline.md §4, (★)).

**What is easier over ℤ₃** (paper/bet2prime_outline.md §7):
- collision sets are exact balls, with exact Haar measures;
- there is no transversality interval: T1 holds on a whole half;
- the parameter space is compact, and E_g Q_n is an exact finite average.

**What is harder** (paper/bet2prime_outline.md §7):
- when 3 ∣ d, transversality is locked by whole 3-adic digits, not by an analytic double zero;
- on the plus half every transversal collision ball sits at g = 1.

## 4.3 Theorem A

**Block weights.** For two-letter blocks (a, u₁) and (b, v₁), w₃⁻ is the weight of the T3 pairs. A pair at d = 6t carries weight Σp²·θ^{6|t|} (paper/bet2prime_outline.md §5).

**Cauchy–Schwarz on blocks.** For a 2-block w, the law of φ_w(Y) mod 3^m is an injective image of the level-(m−2) law. Hence R^{T3}_m(g) ≤ 9w₃⁻·Q_{m−2}(g), pointwise (paper/bet2prime_outline.md §5, "CS").

**Theorem A (PROVED (paper)).** Put ρ₋(θ) = A₂ + 9w₃⁻. If ρ₋(θ) < 1, then sup_n E_{g ≡ 2 (3)} Q_n(g) ≤ B(θ) < ∞. Hence μ_{θ,g} has an L² density for Haar-a.e. g ≡ 2 (mod 3) (paper/bet2prime_outline.md §0, §5, §9).

Proof outline (paper/bet2prime_outline.md §5):
1. Let x_m be the minus-half average of Q_m.
2. L2 + T1 + T2 + Z + CS give x_m ≤ A₂x_{m−1} + 9w₃⁻x_{m−2} + c, with c = 3P(T1⁻) + 9P(T2⁻).
3. If ρ₋ < 1, induction bounds x_m.
4. L1 on the minus half gives the a.e. statement.

A fresh adversarial audit (2026-12-19) found no error, with an independent script sharing no code with e220 (paper/bet2prime_outline.md §5, audit note).

**The threshold θ*.** ρ₋ has a closed form 3σ + 9σ(H₋ + H₊), σ = (1−θ)/(1+θ). Exact Sturm sequences show ρ₋ is strictly decreasing on (0, 1) and crosses 1 once, at **θ* = 0.503973** (VERIFIED, exact; e250) (paper/bet2prime_outline.md §5, caveat 1).

| θ | 0.50 | 0.55 | 0.60 | 0.70 | 0.80 | 0.90 |
|---|---|---|---|---|---|---|
| ρ₋ = A₂ + 9w₃⁻ | 1.0101 | 0.8885 | 0.7783 | 0.5917 | 0.4468 | 0.3361 |
| bound B | — | 6.90 | 3.87 | 2.53 | 2.16 | |
| E₋Q₇ (exact) | 5.86, linear | 4.23 | 3.30 | 2.44 | 2.13 | |

Source: paper/bet2prime_outline.md §5, "Values" (e220).

At θ = 0.7 and 0.8 the bound sits about 2 % above the extrapolated limit, so the inequality is nearly sharp there (paper/bet2prime_outline.md §5).

**Where the loss sits.** Cauchy–Schwarz on T3 blocks ignores the g-average for them. At θ = ½ the A₂ term alone equals 1, so θ* > ½ is forced. θ* is the limit of depth-2 Cauchy–Schwarz, not of the a.e. L² property (paper/bet2prime_outline.md §5; paper/bet2prime_lean_plan.md, θ = 0.504 audit).

**Lean status.** The finite averaged form is LEAN for any weights with ρ < 1 (`BetThmAg.thmA_g`). Unconditional instances are LEAN at θ = 3/5, 101/200 and 63/125 (`BetA10`, `BetA10b`, `BetA10bInf`, `BetA10c`), each with the finite a.e. form (`BetAE.ae_finite` and analogues). The Haar packaging and "sup Q_n < ∞ ⇒ L² density" are not in Lean (paper/bet2prime_lean_plan.md; chapter 3, §3.4).

**The plus half.** The depth-2 argument provably cannot close there: A₂ + 9w₃⁺ ≥ 1 for every θ (barrier B+, PROVED). The depth-3 version also fails (VERIFIED). The named wall is W+, a second-order transversality at g = 1 (paper/bet2prime_outline.md §6).

## 4.4 Prior-art status

| Source | Content | Bearing on Theorem A | Label |
|---|---|---|---|
| Varjú, arXiv:1608.04210 | Solomyak's theorem; transversality interval; L² criterion | real template; no non-archimedean analogue listed | SOURCED |
| Shmerkin–Solomyak, arXiv:1406.0204 | small exceptional parameter sets | real/Euclidean only | SOURCED |
| Hare–Vávra, arXiv:2307.07375 | p-adic self-similar sets and measures | no parameter families, no a.c. in the abstract | SOURCED (abstract) |
| Tao, arXiv:1909.03562 | Syrac(ℤ₃) at g = 2, θ = ½ | single parameter, Fourier/mixing | SOURCED |
| El Jaouhari, Zenodo 2026 | Tao's law has a density in L^q exactly for q < 2 | one point, at the threshold; not L² | SOURCED |
| Peres–Solomyak 1996, 1998 | simple proof; biased convolutions | methods transplanted here | SNIPPET / from memory |

Source: paper/bet2prime_prior_art.md, "Verdict" and items 1–12.

**Verdict.** No p-adic analogue of Solomyak, Peres–Solomyak or Shmerkin–Solomyak was found. The a.e.-g statement appears not to be in the literature found (paper/bet2prime_prior_art.md, "Verdict").

**Caveats** (paper/bet2prime_prior_art.md):
- The search was limited: no MathSciNet, no full text of Hare–Vávra.
- Theorem A transplants a standard real-line method. A referee may judge the T1/T2 computation routine, since collision sets are exact balls.
- The p-adic-specific parts (LTE locking, the 0.004 loss, the g ≡ 1 wall) were not found anywhere.

## 4.5 Theorem A_r: depth r, per coset

**Setup.** A depth-r coset is B = {g ≡ g₀ mod 3^{r−1}} inside the minus half. There are 3^{r−2} of them; r = 2 gives the whole half (paper/bet2prime_outline.md §5b, "Setup").

**Lemma DQ_r** classifies every pair of r-blocks with a ≡ b (mod 2) on B into three cases (paper/bet2prime_outline.md §5b):
- (i) k = v₃(q) < r: Ψ is a 3^{−k}-similarity, so at most 3^k residues collide; bounded contribution.
- (ii) q ≡ 0 but ψ₀ ≢ 0 mod 3^r: no collision at any level ≥ r.
- (iii) both congruent: the pair is **charged**, and r-block Cauchy–Schwarz gives 3^m⟨ν_w, ν_{w′}⟩ ≤ 3^r Q_{m−r}(g).

**Theorem A_r (PROVED (paper), given DQ_r).** Let f_r(B) = 3^r × (weight of charged pairs on B). For m ≥ r,

```latex
\mathbb{E}_B Q_m \;\le\; A_2\,\mathbb{E}_B Q_{m-1} + f_r(B)\,\mathbb{E}_B Q_{m-r} + c_B .
```

If A₂ + f_r(B) < 1, a.e. g ∈ B has an L² density. For r = 2 this is Theorem A (paper/bet2prime_outline.md §5b).

| Item | Status | Source |
|---|---|---|
| DQ_r and the three cases | PROVED (paper, 2026-12-20); fresh-agent referee: correct, minor fixes applied | paper/bet2prime_outline.md §5b, status update |
| Brute-force check of the classification | VERIFIED: r = 3, 4 (e223), r = 5, 6 (audit extension) | paper/bet2prime_outline.md §9, DQ_r row |
| Case (iii) at r = 6..9 on the θ = 0.501 leaves | VERIFIED (e385) | LOG 2026-12-24 |
| Theorem A_r in exp/log form | not LEAN | LOG 2026-12-24 (e384 review) |

**The mean of f_r decays** (VERIFIED, e222, letters ≤ 10), at about 0.47 per level at θ = ½ (paper/bet2prime_outline.md §5b, "Numerics"; the truncation undercounts slightly: at r = 4, letters ≤ 14 give a 2.5 % larger mean):

| θ = ½ | r = 2 | 3 | 4 | 5 |
|---|---|---|---|---|
| mean_B f_r | 0.00984 | 0.00498 | 0.00229 | 0.00107 |
| max_B f_r (coset of −1) | 0.00984 | 0.00713 | 0.00574 | 0.00482 |

The maximum sits on the coset shrinking to g = −1. That is why no uniform version can reach ½ (paper/bet2prime_outline.md §5b).

**Reduction to Lemma D.** If the coset average of f_r tends to 0 for every θ > ½ (Lemma D, CONJ), or if the Haar mass of non-closing cosets tends to 0 (Lemma D′, CONJ), then a.e. g ≡ 2 (mod 3) has an L² density for every θ > ½. The reductions are PROVED given A_r (paper/bet2prime_outline.md §5b). Chapter 7 treats Lemma D.

## 4.6 The coset method: certified closing depths

**Method.** A coset B *closes* at depth r if A₂ + f_r(B) < 1. If every coset of a partition of the minus half closes, Theorem A_r plus a countable union gives the a.e. result (paper/bet2prime_outline.md §5b, "Certified closing depths").

The computation (e224) propagates log-free signatures (Y_w(g₀), D_w) mod 3^r by an exact letter recursion. Letters are cut at 30, with a rigorous tail bound. It reproduces e222 exactly (paper/bet2prime_outline.md §5b).

"Certified" meant: given Theorem A_r and float64 rounding (paper/bet2prime_outline.md §5b). For θ = 0.501 the float64 caveat was later removed (§4.8).

**Closing depths at depth 7** (VERIFIED; e224), by shell s = v₃(g+1) (paper/bet2prime_outline.md §5b):

| θ | s = 1 | 2 | 3 | 4 | 5 | ≥ 6 | share closed |
|---|---|---|---|---|---|---|---|
| 0.501 | 4, 5 | 5 | 5, 6 | 6 | 7 | fail | 99.59 % |
| 0.5005 | 4–6 | 5, 6 | 6, 7 | 7 or fail | fail | fail | 97.94 % |
| 0.5002 | 5–7 | 6, 7 | fail | fail | fail | fail | 88.89 % |

At θ = 0.501 this gave L² densities for a.e. g in a set of relative measure 242/243 of the minus half, certified given A_r. It was the first result below θ*, but positive-measure only (paper/bet2prime_outline.md §5b).

**Depth 8–9** (e348, GPU port of e224, letters ≤ 40; VERIFIED, certified given Theorem A_r and float64) (paper/bet2prime_outline.md §5b; LOG 2026-12-22):

| θ | 1 − A₂ | depth 7 | depth 8 | depth 9 |
|---|---|---|---|---|
| 0.5002 | 5.3e−4 | 88.89 % | 96.57 % | 98.90 % |
| 0.5001 | 2.7e−4 | 88.48 % | 94.92 % | 96.52 % |
| 0.50005 | 1.3e−4 | 68.31 % | 88.75 % | 95.84 % |

Every open coset is certified-fail at its depth; none is undecided. The failures sit in shells near −1 (paper/bet2prime_outline.md §5b).

INFERENCE: the closing depth is about s + C(θ), with C(θ) gaining about one level each time θ − ½ halves (paper/bet2prime_outline.md §5b; LOG 2026-12-22).

## 4.7 The coarse Theorem A_r in Lean (θ = 0.502)

The paper's A_r needs 3-adic exp/log. A coarse version compares Y_w(h₀) mod 3^r and the formal derivative Y′_w(h₀) mod 3^{r−1}, in h = g⁻¹ coordinates. Every step is then a polynomial congruence (paper/bet2prime_Ar_lean_plan.md, "Why coarse").

- The coarse charge satisfies f′_r ≥ f_r and costs about one level of depth (e349) (paper/bet2prime_Ar_lean_plan.md).
- At θ = 0.502, depth 4: f′₄ = 0.002938 on g₀ ∈ {5, 14, 23} mod 27, against 1 − A₂ = 0.005326 (paper/bet2prime_Ar_lean_plan.md).
- The other cosets give 0.005922 (g ≡ 2 mod 9) and 0.012328 (g ≡ 8 mod 9) and do not close (paper/bet2prime_Ar_lean_plan.md).

**Result (LEAN).** `BetArInf.thmAr_502_inf`: for g₀ ∈ {5, 14, 23} and every m ≥ 3, the average of Q_m(g) over g ≡ g₀ (mod 27) is ≤ 3^6/δ, with δ = 1.7196e−3. `BetArInf.ae_502` is the finite Markov form (LOG 2026-12-22; experiments/lean/BetArInf.lean).

This is the first LEAN boundedness result below θ*, but on a third of the minus half only. The Haar-a.e. step is not in Lean (LOG 2026-12-22). Chapter 3, §3.10 lists the modules.

## 4.8 θ = 0.501: the whole minus half closes

**e348 (2026-12-22).** At θ = 501/1000 the minus half is partitioned into 27 cosets, of depths 4 to 9. Each satisfies A₂ + f_r^U(B) < 1 (LOG 2026-12-22, θ = 0.501 entry).
- Open share by depth r = 2..9: 1, 1, 0.444, 0.074, 0.012, 0.0041, 0.0014, 0.
- The last open coset is always the one around −1; it closes at depth 9.
- Minimum margin 5.4e−5, against 1 − A₂ = 2.665e−3.
- A fresh agent recomputed independently (e235 pair chain, brute force, e224); all agree to ≤ 3e−14.
- Fresh agent: HOLDS WITH CAVEATS.

This replaced CONJ M at depth 9 by direct computation (paper/bet2prime_outline.md §5b).

**e384 (2026-12-24): the float64 caveat is removed** (LOG 2026-12-24).
- Depth ≤ 7 (22 leaves): exact integer arithmetic; worst margin 5.411199e−5 (coset 5,71).
- Depth 8–9 (5 leaves, up to 3^18 states): float64 with a proven a-priori rounding bound. Worst rigorous margin 5.77e−5 (leaf 9,6560), against a proven slack of 4.3e−7.
- The partition was re-checked exactly: 27 disjoint leaves of total Haar mass 1 in g ≡ 2 mod 3.
- Wrong variants are rejected: three open cosets give A₂ + fU > 1, and leaf 5,71 fails at θ = 0.5005.
- Fresh review: HOLDS WITH CAVEATS. An independent brute force reproduced the margins to the same digits.

**e385 (2026-12-24).** The DQ_r case (iii) claims were brute-force checked at r = 6..9 on the 12 leaves with r ≥ 6. All 480 tested charged pairs pass; 478 of 480 near-miss pairs violate the claim, as the wrong variant must (LOG 2026-12-24).

**Label.** "a.e. L² density at θ = 0.501" is **PROVED (paper), given Theorem A_r, with a rigorous computer-assisted certificate** (e384, independently reproduced) and the DQ_r classification audited at every depth used (e385). **Not LEAN** (LOG 2026-12-24, review status line; CLAUDE.md §5).

The only unformalized input is the paper proof of A_r/DQ_r (LOG 2026-12-24, e385). The depth-9 tables are far beyond `decide +kernel` (LOG 2026-12-24, e384).

## 4.9 Limits of the coset method

| Limit | Value | Status | Source |
|---|---|---|---|
| Single θ only | f_r is not known to be monotone in θ | stated limitation | LOG 2026-12-22 (θ = 0.501 entry) |
| Depth 9 closes the −1 coset only above | θ ≳ 0.50098 (φ₉ < (4θ−2)/(1+θ)) | computed | LOG 2026-12-22 (θ = 0.501 entry) |
| No finite uniform-depth certificate below | θ_c ≈ 0.500242 | see chapter 6 | paper/bet2prime_outline.md §5b; CLAUDE.md §5 |
| a.e. statements and g = 2 | say nothing about g = 2 | by construction | paper/bet2prime_outline.md, preamble |

**The −1 barrier (chapter 6).** At g = −1 every phase is resonant. On the coset of −1, exact first-order overlaps make the charged weight φ_r grow for θ in (½, θ_c] (paper/bet2prime_outline.md §5b).
- The −1 threshold is now two-sided in (0.50024, 0.50025) on θ ≤ 0.9 (e393, e394, e398; PROVED, computer-assisted, given the −1 chain formula) (paper/bet2prime_outline.md §5b, upgrade of 2026-12-25).
- **Scope (CORRECTION from review).** This rules out only finite, uniform-depth coset certificates. Lemma D′ needs only Haar(NC_r) → 0, and one never-closing coset of measure about 3^{−r} does not block it (paper/bet2prime_outline.md §5b).

So finite uniform-depth coset certificates stop at θ_c (INFERENCE as to any further reach). For θ ∈ (θ_c, θ*) other than 0.501 the a.e. statement still needs CONJ M or a per-coset computation (CLAUDE.md §5; e398 docstring). The interval (½, θ_c] needs a per-shell argument, i.e. Lemma D′ (Barrier, INFERENCE) (paper/bet2prime_outline.md §5b, "Consequences"; chapter 7).

## 4.10 Summary of labels

| Result | θ | Label | Source |
|---|---|---|---|
| Theorem A, a.e. g ≡ 2 (3) has an L² density | θ > 0.503973 | PROVED (paper) | paper/bet2prime_outline.md §9 |
| Theorem A, finite averaged form, any weights with ρ < 1 | conditional | LEAN | experiments/lean/BetThmAg.lean, `thmA_g` |
| Theorem A instances, plus finite a.e. form | 3/5, 101/200, 63/125 | LEAN | paper/bet2prime_lean_plan.md |
| ρ₋ decreasing, unique crossing at θ* | all θ ∈ (0, 1) | VERIFIED (exact Sturm, e250) | paper/bet2prime_outline.md §5 |
| Theorem A_r per coset | conditional | PROVED (paper, given DQ_r) | paper/bet2prime_outline.md §5b |
| Coarse A_4 on g ≡ 5 (mod 9) | 0.502 | LEAN (finite form) | experiments/lean/BetArInf.lean, `thmAr_502_inf` |
| 242/243 of the minus half | 0.501 | certified given A_r (depth 7) | paper/bet2prime_outline.md §5b |
| Whole minus half, a.e. L² density | 0.501 | PROVED (paper), given A_r, rigorous computer-assisted certificate; not LEAN | LOG 2026-12-24 |
| Lemma D, Lemma D′ | θ > ½ | CONJ | paper/bet2prime_outline.md §5b, §9 |
| Plus half, depth-2 closure impossible | all θ | PROVED (B+) | paper/bet2prime_outline.md §6.1 |
