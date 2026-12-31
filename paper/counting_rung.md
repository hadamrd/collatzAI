# The counting rung: atom floor ⇒ harmonic mass per generation (started 2026-12-30)

Nothing here proves Collatz. Labels as in ROADMAP.md. **Status after hostile review (2026-12-30):** P1 is PROVED (paper), conditional on (F), and it is **NOT NEW**. See the CORRECTION at the end.

## Setting

- Syr is the Syracuse map on odd integers.
- For odd R with 3 ∤ R, Pred_n(R) = {odd y ≥ 1 : Syr^n(y) = R}.
- Tao's law: Syrac_n = Σ_{j=1}^n 3^{j−1} 2^{−(a_1+…+a_j)} mod 3^n, with i.i.d. letters P(a) = 2^{−a}.
- El Jaouhari's syracuseLaw (X_{k+1} = 2^{−a}(3X_k + 1), X_0 = 0) has the same law. The letters are just read in reverse order.

## Inputs

**(F) Atom floor.** El Jaouhari, `MainTheoremA`: there is c > 0 such that P(Syrac_n ≡ r mod 3^n) ≥ c/3^n for every n ≥ 1 and every unit r.
- Status in our repo: the build passed and the axioms were audited on 2026-12-18 (LOG.md around line 1490). That is VERIFIED-by-replay of a third-party Lean proof, which is unrefereed.
- e463 shows the least normalized unit atom at 0.0609, 0.0545, 0.0529 for n = 10, 11, 12: decreasing and slowing down.

**(L20) Fibre lemma.** Our Lemma 20, LEAN as `Fibre.key`. Words w ∈ ℕ_{≥1}^n with Syrac_n(w) ≡ R mod 3^n are in bijection with Pred_n(R), via y = (2^{L(w)} R − c_w)/3^n, where c_w = Σ_j 3^{j−1} 2^{L−A_j} > 0.
- Every backward iterate is a positive odd integer, so positivity is automatic.

## Proposition P1 (DRAFT, paper proof)

Let R be odd with 3 ∤ R, and suppose R is not Syracuse-periodic. Assume (F). Then:

1. For every n: Σ_{y ∈ Pred_n(R)} 1/y ≥ 3^n P(Syrac_n ≡ R)/R ≥ c/R.
2. Fix μ > μ*, where μ* ≈ 5.28 solves (CORRECTION: first written as ≈ 5.35) μ(1 − H₂(1/μ)) = log₂3. Then for every n, Σ_{y ∈ Pred_n(R), y ≤ R·2^{(μ − log₂3)n}} 1/y ≥ (c − ε_n)/R with ε_n → 0 exponentially.
3. Consequently Σ_{y ∈ Pred(R), y ≤ x} 1/y ≥ c′ log x − C′ for all x ≥ 2, with c′ = c/(R(μ − log₂3) ln 2). So **Pred(R) has positive lower logarithmic density.**
4. Hence it has positive upper natural density: if #Pred(R) ∩ [1, t] = o(t), the harmonic sum would be o(log x).

The same holds for the set of n ≥ 1 whose Collatz orbit reaches 1, taking R = 5 and even multiples.

*Proof.*
1. By (L20), 2^{−L(w)} = (3^n/R)·(y + c_w/3^n)^{−1}·…; precisely, 3^n 2^{−L} = R/(y + c_w/3^n) ≤ R/y. Summing over the words with Syrac_n(w) ≡ R gives Σ R/y ≥ 3^n P(Syrac_n ≡ R) ≥ c.
2. The words with L(w) > μn carry 3^n-weighted mass Σ 3^n 2^{−L} ≤ 3^n P(L_n > μn) = 3^n P(Bin(⌊μn⌋, ½) < n) → 0, exponentially when μ > μ*. Every remaining word has y ≤ 2^L R/3^n ≤ R·2^{(μ − log₂3)n}.
3. Since R is not periodic, each y lies in exactly one generation. Summing (2) over n ≤ N = ⌊log₂(x/R)/(μ − log₂3)⌋ gives the bound.
4. Write H(x) = Σ_{y ≤ x, y ∈ S} 1/y = π_S(x)/x + ∫_1^x π_S(t) t^{−2} dt. ∎

**Check (e463, VERIFIED).** For R = 5, the per-generation harmonic mass Σ_{y ≤ 3·10^6} 5/y is ≥ 3^n P(Syrac_n ≡ 5) at every n ≤ 12. For example n = 12 gives 0.504 ≥ 0.464, even with the tree truncated.

**What would be new.** As far as we know, no positive-density statement (natural or logarithmic) for the integers reaching 1 is known. Krasikov–Lagarias give x^0.84 and El Jaouhari gives x·exp(−C√(log x·log log x)). P1 would be a corollary of (F) that is not stated in El Jaouhari's Lean release; grep found no "logarithmic density" or "harmonic" there.
- **This is exactly why it is suspicious and must be reviewed hard.** Candidate failure points:
  - (F) being weaker than read;
  - the generation disjointness;
  - the bijection;
  - an existing statement in the literature.

**CORRECTION (2026-12-30, hostile review; scripts in the session scratchpad review4).**
- **Steps.** Every step checks out exactly. The bijection with Pred_n(R) matched brute force for R ∈ {5, 7, 11, 13, 17}, n ≤ 5. FloorAt is literally (F). The large-deviation constant is μ* = 5.283, not 5.35. Step 1's first formula is garbled; the "precisely" form is right.
- **"What would be new" is WRONG, and the prior-art rule was skipped.** Our own notes already list stronger claims:
  - syracuse_tilt.md around line 188, ROADMAP.md line 48 and LOG.md line 903: El Jaouhari, Zenodo 24143728 (11 Nov 2026), Theorem C, π_a(X) ≥ cX/a uniformly in a. That is positive LOWER NATURAL density, unrefereed.
  - His paper has a section "Harmonic predecessor mass" with exactly P1's ingredients. He explains that the marginal floor alone gives only this, and that linear counts need conditioned (fixed-total) atoms.
  - LOG.md around line 1031: Mazur (Sept 2026), positive lower density, Lean (reported).
- So P1 is the easy half of a known (claimed) result. SOURCED as subsumed.
- **Kept, as a tension:** our exact least atoms 0.0771, 0.0609, 0.0529, 0.0469, 0.0441 (n = 7, 10, 12, 14, 15) decay like n^−0.79 with no flattening. This is compatible with ℓ > 0 only if ℓ is very small.

## Floor stress test (e464, n ≤ 16; VERIFIED, matches the review's exact values to n = 15)
- Least normalized unit atom, n = 9..16: 0.0667, 0.0609, 0.0545, 0.0529, 0.0501, 0.0469, 0.0441, **0.0429**. Successive ratios are 0.94–0.97.
- Three fits on n ≥ 9 are equally good (rms 7–8e−4): power law n^−0.77; ℓ + c·n^−1.47 with ℓ = 0.025; ℓ + c·0.81^n with ℓ = 0.036.
- **Undecided.** The data neither support nor threaten (F) at n ≤ 16. A meaningful test needs n large enough that a power law and a floor of order 10^−2 separate. Rough guess n ≳ 25 (INFERENCE), out of reach by direct computation.
- The argmin residue wanders (−164, 2023, …, −17510744). It is not a small rational. The atom at −1 grows like (3/2)^n (resonance, as known).

## Audit of El Jaouhari's uniform linear count (Zenodo 24143728, Thm C) — in progress

**Statement read (Lean, `conditioned-residue-laws/PaperUniformCountMain.lean`).** `PaperUniformCountMainStatement`:
- ∃ c > 0 such that for all a > 0 with 3 ∤ a and all X ≥ a, cX/a ≤ #{1 ≤ x ≤ X : ∃ j ≤ (2/log(4/3))·log(X/a), T^j(x) = a}. The same bound holds untimed, and for the ordinary map.
- For b < 2/log(4/3), the timed count of a = 1 at clock b·log X is o(X).
- Definitions are faithful: T(m) = m/2 or (3m+1)/2 on ℤ, and the ordinary map is x/2 or 3x+1.
- The C++ certificate is used only for Thm D, not for B or C (paper TeX, §Formal verification).
- Code scan: no IO, extern, native_decide or sorry. The run_cmd blocks are axiom checks.

**e465 (VERIFIED, exact, all m ≤ 10^7), timed count · a/X:**

| clock | a = 1 | a = 5 | a = 7 |
|---|---|---|---|
| critical | 0.616 (stable) | 2.45 | 1.02 |
| 0.8× critical | 0.52 → 0.40 (decaying) | 2.04 → 1.55 | 0.79 → 0.71 |
| 1.1× critical | grows | grows | grows |

Consistent with both clauses. Since c is existential, clause 1 is not numerically falsifiable.

**Build (2026-12-30, this container, elan 4.5.0, Lean v4.30.0-rc2, Mathlib 5450b53 from cache): PASSED**, 4112 jobs, 0 failures.
- First pass: 8 modules hit the author's per-file `-M3072` threshold ("excessive memory consumption at 'interpreter'"). That is an environment failure, not a kernel rejection: WindowWordFamilies compiles with `-M8192` at a peak RSS of only 0.8 GB, and its axiom checks pass.
- Local change, recorded: all 516 `-M3072`/`-M2048` flags in his lakefile were raised to `-M8192`. Nothing else differs (git diff). This is a resource knob only.
- His check: `full_paper_uniform_count_main` depends only on [propext, Classical.choice, Quot.sound], and its type is defeq to `PaperUniformCountMainStatement`.

**Our own audit** (`experiments/audits/eljaouhari_uniform_count/OurAudit.lean`, compiled against his build):
- Our own `ourCollatz x = if x % 2 = 0 then x/2 else 3x+1` and our own `ourCount X = #{x ∈ [1, X] : ∃ j, ourCollatz^j x = 1}`.
- `positive_density_reach_one : ∃ c > 0, ∀ X ≥ 1, c·X ≤ ourCount X` is derived from his theorem. Axioms: [propext, Classical.choice, Quot.sound] (VERIFIED).
- leanchecker, module-level on PaperUniformCountMain: passed. The full-closure `--fresh` replay is running.
- **Label:** VERIFIED-by-replay of a third-party, unrefereed Lean proof. It is not our result. The constant c is existential and not evaluated.
- It says nothing about every orbit reaching 1: a positive proportion is not all.
- **Statement-weakness review (fresh agent, 2026-12-30): FAITHFUL.**
  - The quantifier order is ∃c ∀a ∀X, and the count is over positive integers. Orbits of positive integers stay positive (`ordinaryCollatz_iterate_pos`). Allowing j = 0 adds exactly 1, and the proof uses it only for bounded X/a.
  - `decide +kernel` proves ordinaryPositivePredecessorCount 1 100 = 100.
  - A meta-walk of the closure (54,612 constants, 5,737 of them from the project) finds no sorryAx, ofReduceBool or trustCompiler. Only the three standard axioms appear, and the opaques are Mathlib/core only.
  - The conditioned-atom floor (`full_paper_central_atoms`) and Tao mixing (`taoProp114FineScaleMixing`) are theorems in the closure, not hypotheses. The dependency packages are clean upstream checkouts.
  - The test files are in experiments/audits/eljaouhari_uniform_count/.
- **Kernel replay from scratch: PASSED.** `leanchecker --fresh PaperUniformCountMain` (replayFromFresh: the whole closure, Mathlib included, re-added through the kernel) exited 0 after 787 s with no errors.
- **Overall (2026-12-30):** El Jaouhari's uniform linear count is VERIFIED-by-replay here: build, axioms, our own restatement, closure walk and fresh kernel replay. That gives a positive lower density of positive integers reaching 1 under 3x+1.
  - It is a third-party result, unrefereed. The constant c is non-effective. It is not a proof that every orbit reaches 1.
  - Remaining trust gap: an independent mathematical reading of the conditioned floor (Thm B). Trust in the Lean toolchain v4.30.0-rc2 is the usual caveat.

## MF(μ): the fixed-total floor off the central window (2026-12-31; I89)

**Definition.** A(n, s, r) = #{w of shape (n, s) : Syrac_n(w) ≡ r} · 2·3^{n−1}/C(s−1, n−1) is the fixed-total atom, normalized by the fair share over units.
- **CONJ MF(μ):** for μ ∈ (μ_c, 2), with μ_c = 1.6418 (the Lagarias–Weiss constant, where words begin to outnumber residues), A(n, ⌊μn⌋, r) ≥ c_μ > 0 for all large n and all units r.
- **El Jaouhari's Thm B** (LEAN, replayed here) is the window |s − 2n| ≤ δ√n only.
- His paper (§3.2) notes that the conditioned law is θ-free and that this "does not supply a fixed nonfair all-depth floor". His general-q floors (`full_global_tilt_comparison`) decay like (4q(1−q))^n. So MF(μ) for μ < 2 is not in his release (prior-art grep: none in our notes; his paper: explicitly not supplied).

**Small-R test by integer enumeration (e466, VERIFIED, exact).**
- Every shape-(n, s) word hitting R gives a predecessor y ≤ 2^s R/3^n. For μ < 2 that is a small integer, so A(n, s, R) is computable exactly at depth n ≈ 100+ by enumerating orbits of all odd y ≤ Y.
- R = 5, Y = 2^24:
  - μ = 1.75: A = 0.21, 0.22, 0.22, 0.21, 0.23, 0.22, 0.18, 0.20, 0.20, 0.20 (n = 80..125; fair share 131 → 9,940 words per residue);
  - μ = 1.85: A ≈ 0.43–0.52 (n = 35..80);
  - μ = 2.0: A ≈ 0.30–0.36 (n = 20..50);
  - μ = 1.6 < μ_c: A = 0, as it must be (fair share < 10^−7).
- **Flat along rays, not decaying.** It is consistent with MF(μ) at this residue. INFERENCE: the limit A(μ, R) depends on μ.

**Conditional consequence (DRAFT, heuristic derivation; not yet a proof).**
- Shortcut stopping time τ = s and log y ≈ s ln 2 − n ln 3 give Γ(μ) = μ/(μ ln 2 − ln 3) and the count exponent e(μ) = (μH₂(1/μ) ln 2 − ln 3)/(μ ln 2 − ln 3).
- MF on (μ_c, 2) would give N_Γ(X) ≥ X^{e(Γ) − ε} for every Γ ∈ (2/log(4/3), 41.68).

| μ | 2.0 | 1.953 | 1.9 | 1.8 | 1.75 | 1.7 | 1.65 |
|---|---|---|---|---|---|---|---|
| Γ | 6.95 | 7.65 | 8.70 | 12.08 | 15.30 | 21.32 | 36.60 |
| e | 1 | 0.998 | 0.988 | 0.925 | 0.843 | 0.666 | 0.170 |

- Compare El Jaouhari's Thm D (certificate-based): N_{7.65}(X) ≫ X^{0.8968}, and Γ only up to ≈ 7.66.
- The endpoint Γ → 41.68 is the Lagarias–Weiss maximal stopping ratio. INFERENCE: e(Γ) is probably the stochastic-model prediction (Lagarias–Weiss 1992); check this before claiming anything.
- **Open points:**
  - the derivation must handle the R vs 1 targeting;
  - the window of s around μn;
  - distinctness;
  - the fact that floors at small R are needed only at R itself, not uniformly. **A floor at one small R would already suffice, which is much weaker than MF uniform over units.**

**Proposition P2 (PROVED (paper), elementary; replaces the heuristic above).**
- **Setting.** Fix μ ∈ (μ_c, 2), s_n = ⌊μn⌋, and R = 5. Assume MF(μ) at the single residue R: A(n, s_n, 5) ≥ c > 0 for all large n.
- **Claim.** For every ε > 0 and all large X, N_{Γ(μ)−ε}(X) ≥ X^{e(μ)−ε}. Here N_Γ counts n ≤ X with τ(n) ≥ Γ log n (shortcut map, finite τ).
- **Proof.**
  1. Each shape-(n, s_n) word hitting 5 gives a distinct odd y. Its T-orbit reaches 5 after exactly s_n steps, because each T-step carries exactly one halving. Since 5 → 8 → 4 → 2 → 1, τ(y) = s_n + 4.
  2. By (L20), y ≤ X_n := 5·2^{s_n}/3^n. So τ(y)/log y ≥ (s_n + 4)/log X_n → Γ(μ).
  3. The number of such y is ≥ c·C(s_n−1, n−1)/(2·3^{n−1}) = exp(n(μH₂(1/μ) ln 2 − ln 3) + O(log n)) = X_n^{e(μ)+o(1)}.
  4. X_{n+1}/X_n → 2^μ/3, which is bounded, so the bound extends to every X between consecutive X_n. ∎
- **What it needs.** A floor at one residue along one ray; it does not need uniformity over units, and the floor can even decay like n^{−A} (that costs only o(1) in the exponent).
- **So the weakest useful hypothesis is "A(n, ⌊μn⌋, 5) ≥ n^{−A}".** That is exactly what e466 measures. It is far weaker than El Jaouhari's uniform floor and than MF.
- **CORRECTION (2026-12-31, self-review, same day).** P2 is nearly an equivalence, not a reduction. The y's it counts are exactly the predecessors of 5 of shape (n, s_n), so N_Γ(X_n) ≥ X_n^{e−ε} follows from, and essentially implies, A(n, s_n, 5) ≥ e^{−εn}. The hypothesis is as hard as the conclusion.
  - The real content is the data: A is flat along rays (e466). That is a local-limit-type statement, A(n, ⌊μn⌋, R) → A(μ, R) ∈ (0, ∞) (CONJ LL(μ)), much stronger than what P2 needs. The values seem non-monotone in μ (0.21 at 1.75, 0.45 at 1.85, 0.33 at 2.0); check the dependence on the rounding of s before reading anything into it.
- **Prior art (SOURCED, 2026-12-31 literature agent).**
  - The exponent function. e(Γ) = 1 − Γg(1/Γ) is Lagarias–Weiss 1992 Thm 2.2, proved for the RRW stochastic model (upper bound in expectation, and the reverse bound), for 2/log(4/3) < Γ < 41.677647. It is restated as Kontorovich–Lagarias arXiv 0910.1944 Thm 4.2. Rozier arXiv 1510.01610 Lemma 4.2 identifies g with our entropy form; the two agree numerically to 1e−15. For 3x+1 itself it is a heuristic prediction only (Applegate–Lagarias math/0103054 §3).
  - Proved for 3x+1:
    - infinitely many n with τ ≥ Γ log n: Applegate–Lagarias 2003, Γ = 6.14316; Amano 2021 preprint, Γ = 6.9521;
    - counts: Applegate–Lagarias Thm 4.2 gives x^{1/59} at Γ ≈ 5.82; El Jaouhari Thm D (unrefereed) gives X^{0.8968} at Γ = 7.65.
  - Wirsching's conjectures and Tavares's proofs (arXiv 2608.27617) use only the central window.
  - So: e(Γ) is KNOWN as the model prediction. Our contribution is limited to (i) the exact small-R integer-enumeration test of fixed-total atoms at depth ~100+, and (ii) the observation that they are flat along rays. That is direct evidence that 3x+1 predecessor counts at slopes μ < 2 follow the RRW model, at the specific residue (VERIFIED for the tested n only).
- **CORRECTION (2026-12-31, after the full (n, s) table, data/e466_hist_Y22.json).** "Flat along rays" overstated what the data show.
  - A(n, s, R) is smooth in s, so there is no parity or rounding artifact. But it has a hard dynamical edge. At n = 50, R = 5, A = 0 for s ≤ 85 even though the fair share is ≈ 14 words per residue: every such word would give a predecessor y ≤ 5·2^s/3^n ≈ 270, and no integer that small has a 50-odd-step orbit to 5.
  - Just above the edge A swings widely: 3.31 at (n, s) = (40, 67), where y ≤ 60.
  - So A depends on (n, s) through the size scale X_n = R·2^s/3^n as well as through μ. The ray values at μ = 1.75 (n = 80..125) sit at X_n ≈ 2^13–2^20, a finite-size regime. What survives: there is no exponential decay of A at these sizes, consistent with the RRW model up to constant factors. A clean limit A(μ, R) is NOT supported; CONJ LL(μ) is withdrawn as stated.
  - R = 7 behaves like R = 5 with smaller A (0.03–0.16). Predecessors of 7 form a sub-tree of those of 5 (7 → 11 → 17 → 13 → 5).
- **Canonical vs fixed-total (e467).** The canonical density (2/3)3^n P_q(Syrac_n ≡ 5), with q = 1 − 1/μ and n ≤ 15, is 0.29–0.33 at q = ½ (close to A ≈ 0.33). It is 0.18–0.23 at μ = 1.85 against A ≈ 0.45, and 0.12–0.16 at μ = 1.75 against A ≈ 0.21. Equivalence of ensembles is not visible at these sizes (n ≤ 15 against n ≈ 50–125). Not pursued.
- **Polynomial floor suffices.** syracuse_tilt.md §4: the canonical least atom for q ≈ 0.455 decays like n^−1.08, polynomially. P2 needs only a subexponential floor, so "Thm B at slope μ < 2 with a polynomial floor" is the natural target.

## Why Thm B is central-only: the same wall as Tao off ½ (2026-12-31; INFERENCE, careful)

- His Thm A.1 = Thm B (paper App. A) uses "polynomial selected scales … with Tao's published nonnegative Fourier estimate as its analytic input". The window enters through the local limit of S_n. The conditioned law is θ-free, so slope μ means working with Geom(q), q = 1 − 1/μ, at its own center. The needed input is then Tao's fine-scale mixing (Prop 1.14) at θ = q.
- **ac_tao_route.md (2026-12-19):** Tao's proof of Prop 1.14 closes only at θ = ½. The obstruction is the §6 gate collision count. The head numerators must stay < 3^n for injectivity, which forces the head total l ≤ n log₂3 (an archimedean cap). On the gate, 3^n Σh² ≈ 3^{n(1 − h₂(θ))}, an exponential deficit for θ ≠ ½ that Tao's polynomial δ cannot absorb.
- **Fixed-total version, same deficit.** Condition on S_n = μn and use Geom(½) as the reference (head probabilities then depend only on the head total). The head words at slope μ with total l ≤ n log₂3 number ≈ 2^{l H₂(1/μ)}. So 3^n Σh² ≈ 3^{n(1 − H₂(1/μ))}, with H₂(1/μ) = h₂(q). It vanishes at μ = 2 only, on both sides.
  - Forcing the head to slope 2 instead costs e^{−cn} of the conditioned mass. That gives exponentially decaying floors, hence non-sharp exponents, the regime of El Jaouhari's Thm D (0.8968 < e = 0.998 at Γ = 7.65).
- **Conclusion (INFERENCE).** Three statements are faces of one wall, the archimedean injectivity cap against head entropy (ac_tao_route.md R4):
  - MF(μ) for μ ≠ 2;
  - Tao/El Jaouhari fine-scale mixing for Geom(q ≠ ½);
  - sharp RRW high-stopping counts.
  - Thm B lives at the single point μ = 2 where the cap and the entropy balance exactly (2^l = 3^n at H₂ = 1).
  - The MF(μ) line is therefore closed as "a restatement of a known wall", unless the cap can be broken. ac_tao_route lists the two known repair routes: (R-a) exponential Fourier decay, numerically only θ ≳ 0.8; (R-b) L² flattening of the gated head.
- **Y = 2^27 (data/e466_rays_Y27.txt).**
  - R = 5: A ≈ 0.10 at μ = 1.72 (n = 130–175), 0.17–0.22 at μ = 1.75 (n = 105–150), 0.41–0.52 at μ = 1.85.
  - The R-dependence is strong: R = 23 is about 5× R = 5, and R = 7 is about 0.1×. That is consistent with a residue-dependent constant A(μ, R) times a size-dependent factor. No exponential decay in n is visible along any ray with μ ≥ 1.72, which is the regime P2 needs (VERIFIED for the tested ranges only).
- **Control e470 (exact DP over (total, residue), independent of the integer enumeration).** At n = 8, s = 12..18 and six R, the DP matches e466's Y = 2^27 counts in 42/42 entries, exactly. So, where valid, the e466 numbers are exact 3-adic fixed-total atoms (Lemma 20).
  - Consequence: the "dynamical edge" belongs to the 3-adic law itself. A(n, s, R) = 0 whenever 2^s R < min_w c_w. For instance at n = 8, R = 5, every s ≤ 15 is zero (fair share ≥ 0.1).
  - So MF(μ) uniform over all units r is false for small residues near the edge. Only single-residue/one-ray versions (all that P2 needs) can hold. PROVED (paper, one line from y ≥ 1), VERIFIED.
- **Review of the wall section (fresh agent, 2026-12-31): HOLDS WITH CAVEATS.** CORRECTIONS:
  - **Input misdescribed.** The paper's proof of Thm A.1 uses Tao's §7 Fourier decay (Lemma C.1). Its own packing/Parseval mixing (Prop C.2) stops the head at S_j > 8n/5, past the injectivity cap, and uses numerator spacing (34). There is also selected-block counting (Lemma D.1). The Lean release uses a total-retaining version of Tao's §6 head gate (JointGatedCollision imports Tao.Section6.HeadGateIndex). So the input is "total-retaining joint mixing at Geom(q)", not "Prop 1.14 at θ = q".
  - **Deficit on all three routes.** The same 3^{n(1−h₂(q))} appears on every route: packing balances 3^n·2^{−a h₂} against 2^{a(1−h₂)} at a ≈ n log₂3, and block counting gives 2^{dμ(1−h₂)} per block. The fair case closes only because 2^{−a}·2^a = 1. The author says as much (paper l.525, l.2029).
  - **Two layers.** Prop C.2 is an L¹ bound averaged over totals, which cannot see exponentially rare totals and forces a tilt. The wall then bites at the tilted parameter.
  - **Wording.** The head probability depends on both length and total; this is harmless because the gate fixes both. "Structural reason" should read **"method reason"**: the barrier is shared by every known proof, and it is not a proof that MF(μ) fails.
  - **The rates are tiny.** 1 − H₂(1/μ) ≈ 0.019, 0.015 and 0.0047 at μ = 1.72, 1.75 and 1.85 (deficit ≈ 8 at n = 125, μ = 1.75), so e466 can neither show nor refute the wall.
  - **Consistency.** q = 1 − 1/μ_c = 0.391 = θ₁, so MF's conjectured range is exactly where repair (R-b), L² flattening beyond injectivity, would work by word counting.
  - **Target.** A constant-c MF(μ) may be false (the canonical least atom decays polynomially); the target is the polynomial floor, which is equally blocked.

## The L² route is dead for every μ < 2, at the gate too (e471, e472; 2026-12-31)

- **Prop T (PROVED paper, elementary; fresh review pending).** Take the uniform law on words of n letters ≥ 1 with total s (Tao's law conditioned on S_n = s, θ-free), reduced mod 3^n. For every 1 ≤ j < n,

  Q^fix(n,s) := 2·3^{n−1}Σ_r p(r)² ≥ 3^j·Σ_t C(t−1, j−1)·[C(s−t−1, n−j−1)/C(s−1, n−1)]².

  - *Proof.* Split each word into a prefix of length j and the rest. p = Σ_prefix w(prefix)·(push-forward of the rest's law by the prefix's affine map, which is injective from Z/3^{n−j} to Z/3^n). All terms are ≥ 0, so drop the cross terms. The rest's collision is ≥ 1/#units mod 3^{n−j}. ∎
  - The same bound holds for Tao's gated head (k letters, fixed total l, modulus 3^n beyond injectivity), word for word.
- **Exponent.** The large-n exponent of max_j of the bound has slope ln A₂(q) at j = 0, with q = 1 − 1/μ and A₂ = 3(1−q)/(1+q). That slope is > 0 iff μ < 2 (Legendre duality between the shared-prefix slope and Σ_a P_q(a)²).
  - (1/n) ln max_j LB at n = 100…2000 (e472): +0.0748 (μ = 1.65), +0.0358 (1.75), +0.0122 (1.85), +0.0013 (1.95), 0 (2.0), → 0⁻ (2.1). VERIFIED (exact log-binomials, stable in n).
  - LB ≤ Q^fix holds in all six exact e471 checks (n ≤ 11).
- **e471 (exact Q^fix, n ≤ 11).** At μ = 2, Q^fix grows about 0.06 per level (1.72 → 2.08 for n = 4 → 11), against the canonical θ = ½ growth of about 0.3 per level. Below μ = 2 it grows faster; above μ = 2 it grows slowly (n ≤ 11 cannot decide boundedness).
- **Consequence (INFERENCE, careful).** Repair (R-b) asks for L² flattening of the gated head beyond injectivity, collision ≤ n^{O(1)}3^{−n}. By Prop T it is **impossible for every q < ½ (μ < 2)**, including the window (θ₁, ½) where word counting alone would allow it. That corrects the reading in the review above that MF's range "is exactly where (R-b) would work by word counting".
  - Consequently, any Cauchy–Schwarz/L² proof of an off-center floor at slope μ < 2 is blocked by tied prefixes (A₂ > 1), not only by Tao's injectivity cap. The high-stopping direction μ < 2 is exactly the bad side of the same A₂ < 1 ⟺ θ > ½ dichotomy that runs through the whole L² program.
  - Floors are not refuted. Canonical Geom(q < ½) laws have exponentially growing Q but only polynomially decaying minimal atoms (syracuse_tilt.md §4). An off-center floor needs an L¹ or L^{p<2} method.
- Prior-art grep: ac_tao_route.md (R-b) notes that the *global* L² dimension is < 1 for θ < ½ "from atypical words", so "(R-b) must use the gate". Prop T shows the gate does not help: the obstruction comes from typical words with shared prefixes.
- **CORRECTION (fresh review, 2026-12-31): Prop T is a REDISCOVERY, and its consequence is WITHDRAWN.**
  - The inequality is correct; the reviewer brute-forced it independently by both recursions (suffix version for El Jaouhari's order). But it is exactly **gc_attack_A.md Lemma 1.1 (prefix Cauchy–Schwarz, PROVED 2026-12-19)**, with Prop 1.2 there giving Φ′(0) = log A₂. LOG 2026-12-19 "Attack A result" already records "GC(ρ) is FALSE for ρ ∈ (ρ₁, 2)".
  - The prior-art grep missed LOG, bet1_outline §3 and gc_attack_A. This is the third time a grep-skip has been caught in this file.
  - **What fails is only the total-only gate.** The repo's repair **GC_G** (gc_attack_A §2) adds a multiscale prefix-likelihood gate. It makes the diagonal sector polynomial, at a cost of only n^{−c} in probability (Ville). The reviewer checked it numerically: P(G) ≈ 0.98 at μ = 1.75, n = 1000, and the gated LB is ≤ 2e3 ≪ n².
  - The dominant prefixes have letter mean 4/3 at the optimal j/n = 3(2−μ)/2, a macroscopic large deviation. So the line "the gate does not help, the obstruction comes from typical words" was **false**.
  - The exponent is 2μ(ln 2 − h(1/μ)) nats (0.0359 at μ = 1.75), matching e472.
  - **Withdrawn:**
    - "the L² route is dead for every μ < 2";
    - "(R-b) impossible for every q < ½";
    - "off-center floors need non-L² methods";
    - the "correction" of the earlier review. That review's reading, that (R-b) works by counting for q > θ₁, is consistent with GC_G.
  - **What stands:** the prefix-gated (R-b) = GC_G reduces to the dilation-correlation bound OD, which is open (gc_attack_A §3–§4). e471's exact Q^fix values are VERIFIED data. I90 is marked REDISCOVERY.
  - Net for the MF(μ) line: off-center floors run into the same open wall as Theorem-A-type L² work (OD). There is no new impossibility.
