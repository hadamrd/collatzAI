# Research log: Collatz as a counting problem

The running notebook. Newest entry at the bottom. Labels:
- **VERIFIED**: computed or checked here;
- **SOURCED**: from the literature;
- **INFERENCE**: argued, not checked;
- **SPECULATION**.

No claim of a proof about Collatz is made anywhere in this folder.

Index of the other files:
- `../docs/` (proof map, template, translation, attacks);
- `../experiments/README.md` (all numerics);
- `ideas.md` (live ideas and their status: alive / dead / why).

---

## 2026-11-30: state at the start of the log

**Done earlier (see `../docs/SUMMARY.md`):**
- RH-proof analysis.
- Exps 1–4.
- Lean lemmas (VERIFIED).
- The Lean build of the RH proof is still running: 9118/9620 modules at ~10:00.

**Exp 5 (VERIFIED, L ≤ 24): cycles as a Fourier point count mod D = 2^L − 3^k.**
- N₀ = (1/D) Σ_t S(t), S(t) = Σ_v e(t c_v / D).
- Generic t shows square-root cancellation (mean |S|/√C ≈ 0.6–0.8).
- Every large |S(t)| sits at t ∈ ±⟨2,3⟩·1 mod D.

## 2026-11-30: external critique received (pasted by the user) and my response

All five points are accepted.

1. **Square-root cancellation can never certify a zero count.** The main term C/D ≈ 0, and exactness needs
   algebra or size. (INFERENCE, standard.)
2. **The trivial cycle.** Repeating 1→2→1 gives shapes (2m, m) with a genuine solution. The target is
   "N₀ = trivial contribution". e5 already sees exactly these (VERIFIED: the only solutions are L = 2k, n₀ = 1).
3. **Convergent shapes** (L/k near log₂3) have small D and larger C/D. They need separate treatment.
4. **L ≤ 24 is deep inside the proven zone.** The data is structural only, not evidence.
5. Asked for:
   - closed forms of S on the resonances;
   - folding in the size condition n₀ ≥ 2^68;
   - a literature search (running).

**My own extra caveat on the majorant idea (INFERENCE, elementary).** Take F ≥ 0 with F(0) = 1 and spectrum in
Ω∪{0}. Then |F̂(t)| ≤ F̂(0) = a₀, so 1 = F(0) ≤ (1 + 2|Ω|)·a₀. The main term of the bound is therefore
C·a₀ ≥ C/(1 + 2|Ω|).
- So a majorant using only the ~2Lk resonant frequencies can beat 1 only if the set {c_v mod D} avoids the
  bulk of F's mass.
- That would require the c_v to be very non-random relative to Ω.
- This is exactly what Exp 6 measures. A random control set Ω of the same size must fail, which makes it a
  built-in sanity check.

## 2026-11-30: literature check (SOURCED; web/arXiv search, not zbMATH)

- **Tao, blog post, 25 Aug 2011**, "The Collatz conjecture, Littlewood–Offord theory, and powers of 2 and 3".
  - Same setup as Exp 5: the sums Σ 3^{k−i}2^{a_i} mod q = 2^a − 3^k.
  - Littlewood–Offord, Riesz products and Bohr sets give equidistribution but cannot exclude the residue 0.
  - Conclusion there: transcendence theory or new ideas are needed.
  - **This corrects my earlier sentence "nobody seems to have tried it".** Tao did, at least heuristically.
- **No peer-reviewed circle-method or large-sieve paper on c_v mod D was found.** I also found no work on sums over
  ⟨2,3⟩ mod D.
  - An unrefereed GitHub record ("Collatz-Junction-Theorem", 2026) tried exponential sums. Its erratum
    retracts its no-cycle claim.
- **Tao 2019 (almost all orbits)** runs Fourier analysis mod 3^n, where it works because the sums are dense.
  Reducing the cycle equation mod 3^k gives only n₀ ≡ 2^{−L}c_v (mod 3^k), a necessary condition.
- **Current numbers:**
  - verification to 2^71 (Barina, J. Supercomputing 2025);
  - cycle length ≥ 217,976,794,617 shortcut steps (Wikipedia, citing Barina 2025; it agrees with Hercher's
    Cor. 29);
  - m-cycles: none with m ≤ 91 (Hercher 2023).
- **The only rigorous count of cycles per odd-length** is Belaga 2003 (Acta Arith. 106), which uses transcendence
  theory.

## 2026-11-30: Exp 7, size window and resonance anatomy

**(a) Size (VERIFIED, exact for L ≤ 20, Monte Carlo above that).**
- Identity: log₂ n₀ = log₂ Σ_i 2^{W_i} − log₂3 − log₂(2^δ − 1), with W_i = A_i − i·log₂3 and δ = L − k·log₂3.
- For random orderings, log₂ n₀ ≈ 0.55√k (median):

  | L | 10³ | 10⁴ | 10⁵ | 10⁶ |
  |---|---|---|---|---|
  | median log₂ n₀ | 15 | 50 | 144 | 441 |
  | P(n₀ ≥ 2^68) | 0 | 0.26 | 0.86 | 0.98 |

  **So the size floor alone does not kill most orderings once L ≳ 10⁵.** This answers critique point 5b
  negatively.
- If n₀ must be the cycle **minimum**, log₂ n_min stays at 2–14 bits (L ≤ 4000, convergent shapes included). It is
  always below the cap log₂(k/(3(2^δ − 1))). This is the known Eliahou/Hercher squeeze, already reproduced in
  Exp 2.

**(b) Anatomy (VERIFIED, L = 16, 19, 22).**
- All the large resonances are t = q⁻¹ mod D with q = 2^a·3^i small, e.g. q = 18, 27, 54, 162, 8.
- (The "spread 0" check in the script is a tautology: (a, i) and (a+L, i−k) give the same t. Ignore it.)

**(c) Exact major-arc identity (VERIFIED numerically to 4·10⁻¹¹; elementary proof below).**

    S(q⁻¹ mod D) = Σ_v e( c_v/(qD) ) · e( j_v / q ),     j_v ≡ −c_v·D⁻¹ (mod q).

- *Proof.* x = (c_v + j_v D)/q is an integer ≡ q⁻¹c_v (mod D), and x/D = c_v/(qD) + j_v/q. ∎
- So each resonance factors into an archimedean phase n₀(v)/q, where n₀(v) = c_v/D is the real size, times a local
  phase (c_v mod q, which depends only on the first a bits and the last i odd steps of v).
- **The major arcs are literally the size information.**
- The resonant q tracks the n₀ scale:

  | L | median n₀ | peak q |
  |---|---|---|
  | 16 | 36 | 162–243 |
  | 19, 22 | 4–5.5 | 18–54 |

- |S|/C at the peak is ≈ 0.2–0.3, roughly constant in L. So the major arcs carry a fixed fraction of the mass.
- **Consequence (INFERENCE):**
  - "Fourier" and "size" are not two separate tools here. The major arcs of the circle method on ℤ/D *are*
    the size/Baker side.
  - The minor arcs are the noise that critique point 1 says can never certify a zero count.
  - As L → ∞, the resonant q should move up to ≈ 2^{0.55√k}. The number of q = 2^a3^i below that is only
    O(k), so the major-arc set stays polynomial in size. (To test.)

## 2026-11-30: Exp 6, one-sided majorant on the resonant frequencies: DEAD (VERIFIED, L ≤ 14)

- **Setup.** LP: minimise Σ_v F(c_v) subject to F ≥ 0 on ℤ/D and F(0) = 1, with spectrum in Ω = {±2^a3^i}. Solved
  by cutting planes, with an exact check that min F ≥ −10⁻¹².
- **Result.** The optimal bound grows like ≈ 11·C/|Ω|:

  | L | 8 | 10 | 12 | 14 |
  |---|---|---|---|---|
  | bound | 1.4 | 14 | 58 | 200 |

- **Control.** Random Ω of the same size gives 1.0–1.35× the bound, and at L = 13 it is better.
- **So the resonant set gives no special leverage for one-sided bounds.** The uncertainty floor C/(1+2|Ω|) wins.
- **Lesson.** For a majorant to work, Ω must have size ≳ C (most of ℤ/D), and that puts us back in minor-arc
  territory. This closes the "RH-style one-sided sieve on major arcs" route in its naive form.

## 2026-11-30: Exp 8, do the major arcs reproduce the trivial cycle? NO (VERIFIED, L ≤ 22)

- **Quantity:** N_major(Q) = (1/D)·Σ S(t) over t ∈ {0} ∪ {±q⁻¹ : q = 2^a3^i ≤ Q}. Computed for Q = 10 … 10¹².
- **Trivial shapes (L = 2k, N₀ = 1):** N_major = 0.10–0.35 for L ≥ 12, never close to 1.
- **Non-trivial shapes (N₀ = 0):** N_major ≈ (0.1–1.5)·C/D, sometimes negative. The value is unstable in Q at
  small D (e.g. L = 10, k = 6: from +0.34 down to −0.96).
- **Reading.**
  - The major arcs act like a "singular series" correction to C/D, not an exact count.
  - The trivial solution c_v = D, the n₀ = 1 coincidence, is carried by the full spectrum, i.e. by the minor
    arcs.
  - This confirms critique point 1 concretely: exact solutions are an algebraic event, invisible to any
    bounded set of frequencies.
- **Status:** I4/I8 remain structural results only. Fourier on ℤ/D gives no proof route.

**Where this leaves the cycle problem (INFERENCE).** Every exact tool that has worked on cycles is a
size-versus-arithmetic squeeze on the minimum element:
- Steiner and Simons–de Weger: Baker;
- Eliahou and Hercher: continued fractions plus verification.

The Fourier picture adds a clean dictionary:
- major arcs = archimedean size;
- minor arcs = noise;
- exact solutions = invisible to both, short of the full sum.

It does not add leverage. The next honest line (I9) is to quantify how few orderings survive the
minimality + size squeeze at the frontier shapes (L ≈ 2.2·10¹¹), as a counting problem in its own right.

## 2026-11-30: Exp 9, the minimality + size squeeze at the frontier (I9) (`e9_frontier_squeeze.py`, `e9b_threegap.py`)

**Exact reduction (derivation; each step elementary).**
- Notation: α = log₂3, W_i = A_i − iα, δ = L − kα. Start at the cycle minimum n₀.
- (E1) X := Σ_i 2^{W_i} = 3(2^δ − 1)·n₀ (from n₀ = c_v/D).
- (E2) n_j ≥ n₀ ⇔ Σ_{i<j} 2^{W_i} ≥ 3n₀(2^{W_j} − 1).
  - With n₀ ≥ M = 2^71 and j < 2^40, this forces W_j ≲ 10⁻¹⁰.
  - So A_j ≤ ⌊jα⌋: the word lies below the Sturmian word, A_i = ⌊iα⌋ − d_i with d_i ≥ 0.
- Hence X ≤ X_max(k) = Σ 2^{−{iα}} ≈ k/(2 ln 2) = 0.7213k.
- Survivors must have deficit Σ 2^{−{iα}}(1 − 2^{−d_i}) ≤ B := X_max − 3(2^δ − 1)M.
- Every i with d_i ≥ 1 costs > 1/4, so a survivor differs from the Sturmian word in < 4B places.

**(a) The frontier is reproduced (VERIFIED).** Exact three-gap enumeration; it matches brute force exactly on
all 1648 test shapes for M = 2^22, k ≤ 2·10⁵.
- The first admissible shape for M = 2^71 is k = 72,057,431,991, L = 114,208,327,604. With 2^68 this was
  Exp 2's number.
- The **second** is k = 137,528,045,312, L = **217,976,794,617**: exactly the published bound (Barina
  2025 / Hercher Cor. 29, SOURCED).
- So the literature kills the first shape with a refinement my crude X_max does not have. That shape has
  B/k = 0.18, so the refinement must cut X_max by ≳ 18% there (INFERENCE; I have not identified Hercher's exact
  inequality).
- Shapes come in families with identical B/k (multiples j·k₀ keep δ/k fixed): 0.1796 at k₀ = 7.2·10¹⁰,
  0.6751 at k₀ = 1.375·10¹¹, and so on.

**(b) Survivors are not near-Sturmian (VERIFIED).**
- There are 66,111 admissible shapes with 10⁹ ≤ k ≤ 3·10¹³.
- B/k: min ≈ 0, 1% quantile 0.0072, median 0.36, max 0.72.
- Only 1.4% of shapes have B/k < 0.01, and even those allow ~10⁹–10¹¹ defects.
- **So I9's hope is DEAD.** "Few defects ⇒ short S-unit equation ⇒ Baker/LLL" needs B = O(1), i.e. shapes
  sitting exactly on the threshold.

**(c) Where the obstruction really lives (INFERENCE).**
- The hardest shapes are those with B/k ≈ 0.72, i.e. δ far below the threshold. These are the
  deep-convergent shapes (k = 890,638,885,193; 1,643,749,725,074; …), where D = 3^k(2^δ − 1) is tiny relative to
  2^L.
- There the size condition reduces to the ballot constraint "word below the Sturmian line" and nothing more.
- Survivors then have entropy ≈ 1.506 bits per odd step against log₂D ≈ 1.585 bits per odd step.
- The heuristic expected count, 2^{−0.08k}, is astronomically small, but it is only a heuristic. This is
  critique point 3, now quantified.

## 2026-11-30: Hercher's refinement located; two new inequalities (one sharper constant, one "spacing squeeze")

**Source:** `sources/papers/hercher/hercher2023.pdf` (arXiv:2201.00406), §4 (SOURCED).
- **Theorem 27:** δ/K < (1/(3 ln 2))·(3/4)/X₀ = 0.3607/X₀. Excluding the shape k = 72,057,431,991 needs
  X₀ ≥ 2836·2^60.
- **Corollary 29** (five weeks of C++ that tracks residue classes of n_i mod 2^t): X₀ ≥ 1536·2^60 = 3·2^69
  suffices to get K > 1.375·10¹¹.
- Barina's 2^71 = 2048·2^60 exceeds this. **This explains exactly why my first admissible shape is excluded in
  the literature and my second (L = 217,976,794,617) is the bound.** The discrepancy is resolved.

**(i) A sharper constant (derivation complete; INFERENCE until written carefully).**
- From (E1) and W ≤ 0: 2^δ − 1 = X/(3n₀) ≤ X_max/(3n₀), with X_max = Σ_{i<k} 2^{−{iα}} = k/(2 ln 2) + O(Σ a_i).
- Hence δ/k ≤ 1/(6(ln 2)²·n₀) = 0.3469/n₀, against Hercher Thm 27's 0.3607/X₀. **3.8% sharper**: excluding
  k = 72,057,431,991 needs X₀ ≥ 2727·2^60, against 2836·2^60.
- Still far weaker than Hercher's computer-assisted 1536·2^60. The 1/(2 ln 2) is just the mean of 2^{−u} on
  [0, 1). It may already be known in some form; I have not found it.

**(ii) Spacing squeeze (new constraint, elementary).**
- Distinct cycle elements below n₀ + 2^t are distinct mod 2^t. By the Terras bijection their t-step parity
  futures are therefore distinct.
- Take t = ⌈log₂ n₀⌉ + 1. An odd element j with d_j = 0 (n_j ∈ [n₀, 2n₀)) whose next t steps contain no defect
  has a future equal to a Sturmian factor of length t. There are only t + 1 of those.
- So **at most t + 1 elements are "clean"**, and every other odd position is a defect or lies within t steps
  before one. Each defect covers ≤ t + 1 positions, so #defects ≥ (k − t − 1)/(t + 1).
- Each defect costs > 1/4 of deficit. Hence **B ≥ (k − t − 1)/(4(t + 1)) ≈ k/296** for t ≈ 73.
- Effect: X_max,eff ≈ 0.7213k − 0.0034k. A **0.47% gain**, i.e. 2727 → 2714 (·2^60). Rigorous but tiny, because
  windows have length log₂ n₀ ≈ 73.
- A refined version (windows must also be *pairwise distinct*, not merely defect-containing) heuristically
  forces ~8 defects per window of ~46 odd positions. That would be X_max,eff ≈ 0.63k (~12% gain).
  - My rigorous counting of window descriptions loses this, because a drop can have any of ~t sizes.
  - Status: SPECULATION for the 12%.
- **Qualitative point (INFERENCE):** size pushes the cycle word *toward* Sturmian (low complexity). Spacing pushes
  it *away* (it needs ~k distinct futures of length ≈ log₂ n₀).
  - The two constraints are opposed, which is a genuine squeeze.
  - It bites only because log₂ n₀ (≈ 73) ≪ L (≈ 2·10¹¹). That is specific to 3x+1 at the frontier. For the
    3x+D "rational" cycles, log₂ n₀ ≈ 1.58k ≥ L, so it is vacuous there, as it must be.

## 2026-11-30: Exp 10, size versus entropy Pareto curve (I11, heuristic) (`e10_spacing_tradeoff.py`)

- **Model.** An entropy-regularised MDP over the defect level d.
  - Sanity checks pass: τ → 0 gives the Sturmian word (X/k = 0.7213, 0 bits); large τ gives unconstrained
    words. The mean gap is α throughout.
- **Pareto curve (VERIFIED for the model):**

  | h (bits/Terras step) | 0.30 | 0.40 | 0.49 | 0.60 |
  |---|---|---|---|---|
  | max X/k | 0.674 | 0.644 | 0.609 | 0.548 |

- The spacing squeeze needs ~36 bits of distinct futures per 74-step window, i.e. h ≈ 0.49. So
  **X_eff ≈ 0.61k (heuristic)**, a 15.5% cut.
- **Comparison with the state of the art (computed from Hercher Cor. 29).** Excluding k = 72,057,431,991 at
  X₀ = 1536·2^60 is equivalent to X_eff ≤ 3 ln 2·X₀·δ/k = **0.406k**.
  - Hercher's per-element residue tracking is already much stronger than my global spacing heuristic. **I11
    does not improve the state of the art.** It is plausibly a coarse shadow of what his program exploits.
- **What it would take to move the cycle-length bound (VERIFIED arithmetic).** The next blocking shape is
  k = 137,528,045,312 (a deep convergent, B/k = 0.675).
  - Excluding it at X₀ = 2^71 needs X_eff ≤ 0.046k: an order of magnitude beyond any known size argument.
  - With Hercher-strength X_eff ≈ 0.406k it needs X₀ ≈ 2^74.1. That is within Angeltveit's projected 2^77.
  - **So progress on cycle length is currently a verification race. Size refinements give constant-factor
    gains only.** This is consistent with I10: the deep convergents are the wall.

## 2026-11-30: Exp 11, pushing Krasikov–Lagarias beyond k = 11 (`e11_kl_powerit.py`)

- **Source (SOURCED).** Krasikov & Lagarias 2003 (arXiv:math/0205002, in `sources/papers/krasikov-lagarias/`).
  - Thm 2.2: if the LP L_k^NT(λ) is feasible, then π_a(x) ≥ x^{log₂λ} for every a ≢ 0 (mod 3) and large x.
  - Their record is k = 11, λ = 1.7922310, giving **x^0.84175**. This remains the best published lower bound
    (to be confirmed by the literature check).
- **Method (mine).** The LP map F_λ is monotone, 1-homogeneous and concave (positive coefficients plus a min over
  the three lifts). So feasibility ⇔ cone spectral radius ≥ 1.
  - Solve by nonlinear Perron–Frobenius power iteration plus bisection on λ.
  - Certificate: a vector c > 0 with min_m F(c)_m/c_m ≥ 1 (Collatz–Wielandt). It is re-checked independently in
    the script.
- **Validation (VERIFIED).** All ten published values for k = 2 … 11 are reproduced to 7 digits, and so is
  C_max (k = 11: 98.40 against 98.4009647). k = 11 takes 5 s.
- **Running:** k = 12 … 16 (up to 14.3M variables).
- **Rigour note.** The certificate is in float64, with min ratio ≥ 1 + 10⁻¹⁰. For a publishable claim, re-verify
  at λ(1 − 10⁻⁸) with interval arithmetic. That is cheap and on the to-do list.

**Literature check on Exp 11 (SOURCED; unvetted, not peer-reviewed).**
- GitHub `msharpe248/collatz`, Aug–Sep 2026, `analysis/KL_RECORD.md`, uses **the same idea**: F_λ is monotone,
  homogeneous and concave, so power iteration replaces the LP solver.
- Their exact λ_k: 12 → 1.8064235, 13 → 1.8188238, 14 → 1.8307723, 15 → 1.8419683.
- At k = 16 and 17 they report one-shot lower bounds only: λ ≥ 1.8506 and λ ≥ 1.8596, giving **x^0.895**, with
  exact integer certificates.
- They claim Lean kernel checks of x^0.8676 (k = 14) and x^0.8569 (k = 13).
- **So pushing KL is not new.** What my run adds:
  1. an independent reproduction of their exact λ₁₂…λ₁₅ (written before I saw them; the method was found
     independently);
  2. the true optima λ₁₆ and λ₁₇, which they did not compute, so possibly a slightly larger γ.
- Lagarias's 2021 overview (arXiv:2111.02635) still cites x^0.84 as the best published bound.

**Exp 11 results so far (VERIFIED, float certificates).**
- λ₁₂ = 1.8064236 (γ = 0.85314) and λ₁₃ = 1.8188238 (γ = 0.86301). These match msharpe248's exact values
  1.8064235 and 1.8188238: **an independent reproduction of their unvetted claim.** k = 14 … 16 are running.

**Exp 11b: structure of the optimal vectors (`e11b_structure.py`, VERIFIED k = 3 … 13).**
- c^(k) ≈ const·c^(k−1)(m mod 3^{k−1}): correlation of the logs 0.950 → 0.998.
- The spread of the log-ratio falls 0.26 → 0.075, slowly, roughly geometrically at ~0.92 per level.
- No dependence on the top 3-adic digit (the three means agree to 10⁻³ for k ≥ 9).
- By class mod 9, mean log₂ c differs: m ≡ 5 is ≈ 1.7 bits below m ≡ 2, 8 (the classes with no odd predecessor).
- **Reading (INFERENCE).** c^(k) converges to a function c_∞ on {m ∈ ℤ₃ : m ≡ 2 (mod 3)}, possibly unbounded,
  since sd(log c) grows slowly (0.63 → 1.18).
- At λ = 2 the limit equations are the inverse-tree density equations:
  - c(m) = c(4m)/4 + (3/4)·c((4m−2)/3) for m ≡ 2 (mod 9);
  - c(m) = c(4m)/4 for m ≡ 5 (mod 9);
  - c(m) = c(4m)/4 + (3/2)·c((2m−1)/3) for m ≡ 8 (mod 9).
- **λ_k → 2 (hence π_a(x) ≥ x^{1−ε}) ⇔ these equations have a positive solution compatible with the min-over-lifts
  structure.** This is very likely Wirsching's functional-equation programme (LNM 1681, 1998), so the target is
  known territory (SOURCED: Wirsching studies predecessor densities on ℤ₃; exact equivalence not yet checked).
- **Trend (INFERENCE).** 1 − γ_k = 0.158, 0.147, 0.137, 0.128, 0.119 for k = 11 … 15. This fits both a geometric
  law (ratio ≈ 0.93) and 1 − γ_k ≈ 1.98/(k + 1.5).
  - Either way γ_k → 1, but slowly: γ = 0.95 would need k ≈ 30–40, far beyond computation (3^k classes).
  - **Pushing k is not the road; proving the limit is.**

**Exp 11, final for now:** λ₁₄ = 1.8307724 (γ = 0.87245). This matches msharpe248's 1.8307723. The run was
stopped at k = 15 at the user's request (PC load). Resume with `e11_kl_powerit.py 15 16` when the machine is
free; it needs ~2–6 GB RAM.

## 2026-11-30: Exp 12, Wirsching's condition (⋆1) (`e12_wirsching_uniformity.py`, `e12b_kmin.py`)

- **Source.** Wirsching 2003 (`sources/papers/wirsching2003/posden.pdf`). Uniform positive predecessor density
  follows from (⋆1): min_a e_ℓ(k, a)/ē_ℓ(k) ≥ μ > 0 for |k − ℓ| ≤ β√ℓ.
  - Tavares (arXiv:2608.27617, Aug 2026, unvetted) claims Conjectures 1 and 3. Conjecture 2, the transfer to
    the limiting Markov operator W₃, remains open.
- **VERIFIED.** The exact counts e_ℓ(k, a) for all a mod 3^ℓ, ℓ ≤ 11, reproduce Wirsching's average
  ē_ℓ(k) = C(k+ℓ, ℓ)/(2·3^{ℓ−1}).
- **VERIFIED.** k_min(ℓ), the fewest halvings that reach every unit class, is:

  | ℓ | 10 | 11 | 12 | 13 | 14 | 15 |
  |---|---|---|---|---|---|---|
  | k_min | 15 | 16 | 17 | 18 | 19 | 20 |

  - That is **k_min = ℓ + 5**, a constant offset.
  - My first reading ("(⋆1) false because classes are empty near k = ℓ") is **RETRACTED**. Classes are empty
    only for k < ℓ + 5, which a fixed β absorbs.
- **Open numerical question.** At k = ℓ + 2√ℓ the min ratio is 0.45, 0.33, 0.16, 0.06, 0.21, 0.15, 0.13,
  0.11, 0.088 (ℓ = 3 … 11). It is still drifting down. Larger β, larger ℓ, and a fit are needed to see whether it
  stabilises (⋆1 plausible) or → 0 (the route is blocked). Next run: a low-memory version, ℓ ≤ 13.

## 2026-11-30: theory consolidation (user asked: theory and Lean, no unbounded computation)

**`paper/kl_limit_theory.md`: proved statements (elementary, complete arguments in the file).**
- **Lemma 1:** index bijections; Haar version.
- **Prop 2:** mass identity. Feasibility at level k forces g(λ) ≥ 1, where g(λ) = λ⁻² + (λ^{α−2} + λ^{α−1})/3 and
  g(2) = 1.
- **Thm 3:** λ_k < 2 strictly for every k ≥ 2.
  - Proof: tightness at λ = 2 forces equal lifts; descent through the levels makes c constant; the class-5
    equation then gives c = c/4. Contradiction.
- **Prop 4:** the limit dual chain on ℤ₃ moves y → y/4, (3y+2)/4, (3y+1)/2 with probabilities (1/4, 1/4, 1/2).
  - Its exact projections satisfy the KL equations with the **average** over lifts where KL has the **min**.
- **Prop 5:** d_n(−1) ≥ (3/2)^{n−1}. The stationary measure has no bounded density. This **explains KL's C_max
  growth of ≈ 1.5 per level** through the negative cycle −1 of 3x+1. VERIFIED: d_10(−1) = 42.09 ≥ 38.4.
- **Open (CONJ A/B in the file):** a lower bound on the density, and a truncation argument absorbing the min-versus-
  average loss. These would give λ_k → 2, i.e. π_a(x) ≥ x^{1−ε}.

**Dropped:** Exp 14 (minimal C_max at fixed λ). It is vacuous, since lifting preserves feasibility and C_max, so
the quantity is non-increasing in k. A reasoning slip on my part, caught from the partial output (constant 4.45).

**Lean (VERIFIED, compiled against Mathlib 56a00585): `experiments/lean/Terras.lean`.**
- `pv_eq_iff`: the length-t parity vectors agree ⇔ m ≡ n (mod 2^t) (Terras).
- `pv_ne_of_close`: m < n < m + 2^t ⇒ the t-step parity futures differ (the spacing lemma behind I11).
- Axioms: [propext, Classical.choice, Quot.sound]. No `sorry`.
- **Next Lean target:** Thm 3 (λ = 2 infeasible at every level), stated over ZMod (3^k).

## 2026-11-30: Thm 3 formalized and validated

**Lean (VERIFIED): `experiments/lean/KLTwo.lean`, `KLTwo.kl_infeasible_at_two`.**
- Statement: for every K, no positive 3^K-periodic c : ℕ → ℝ satisfies
  - c(3s+1) ≤ ¼·c(12s+6),
  - c(3s) ≤ ¼·c(12s+2) + ¾·c(4s),
  - c(3s+2) ≤ ¼·c(12s+10) + (3/2)·c(2s+1),
  for all s.
- Axioms: [propext, Classical.choice, Quot.sound]. No `sorry`. It compiled after fixing two no-op `simp`s.
- Proof structure: period sums via the affine bijections s ↦ 4s+b and s ↦ 2s+1 mod 3^K (through ZMod); then
  tightness; then descent from period 3^{j+1} to 3^j; then c constant, and the class-5 inequality gives c ≤ c/4.

**Validation of the KL → Lean translation (VERIFIED).**
- The certified KL vectors from Exp 11 (k = 4, 6, 8, 10, 11) satisfy the translated λ-inequalities. The min
  RHS/LHS equals their certificate margin (1 + 10⁻¹⁰ … 10⁻⁹) in all three classes.
- A deliberately wrong index (2s instead of 2s+1) fails (ratio 0.02–0.34).
- The first attempt failed only because I had typed λ rounded to 7 decimals, above the certified value.
  Corrected.
- So: **KL-feasible at λ ⇒ the Lean hypotheses hold at λ**. At λ = 2 the Lean theorem gives the contradiction,
  hence **λ_k < 2 at every level (machine-checked)**.

**Independent numerical cross-check (VERIFIED).** The spectral radius of the KL map (min over lifts) at λ = 2:

| K | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|---|---|
| r_K(2) | 0.250 | 0.606 | 0.77 | 0.823 | 0.861 | 0.880 | 0.895 | 0.910 |

- r_K(2) < 1 at every level, consistent with the theorem.
- 1 − r_K(2) ≈ 0.6/K, a slow approach to 1, consistent with λ_k → 2 at rate ~1/k (INFERENCE).
- A first version of this check reported 1.5. That was my bug (an array assignment kept one lift instead of the
  min). It never contradicted the theorem, whose hypotheses quantify over all s.

## 2026-11-30 — Prop 5 (−1 singularity) formalized and validated

- **VERIFIED (Lean).** `experiments/lean/KLSingularity.lean` compiles with axioms [propext, Classical.choice,
  Quot.sound] and no `sorry`.
  - `KLSing.key`: for j+1 ≤ N, (3y+1)/2 ≡ −1 (mod 3^{j+1}) ⇔ y ≡ −1 (mod 3^j), with residues encoded in ℕ and
    h = (3^N+1)/2 = 2⁻¹.
  - `KLSing.mass_step`: if π ≥ 0 is stationary mod 3^N, then mass(y ≡ −1 mod 3^{j+1}) ≥ p3 · mass(y ≡ −1 mod 3^j).
    Derived from stationarity by swapping sums; the other two moves f1, f2 are arbitrary.
  - `KLSing.density_singular`: at p3 = ½, 3^i·mass(1+i) ≥ (3/2)^i·mass(1).
- **VERIFIED (Exp 15, < 1 s).**
  - The key lemma holds by brute force for N = 2..8. Control: a wrong inverse h+1 breaks it at every N.
  - The real KL chain's stationary π (N = 6, 8) satisfies the Lean hypothesis (residual ≤ 3e-17) with mass_1 = 1.
  - The bound holds at every level. Control: a (1.8)^i bound fails, so the check bites.
  - The ratio per level is 0.524, 0.509, 0.505, … → 0.5, so the rate (3/2)^i is sharp.
- **What this certifies.** No stationary density of the λ = 2 dual chain is bounded, and this is machine-checked.
  It is about the *upper* side. CONJ A (the lower side, inf d > 0) remains open and is the real target.

## 2026-11-30 — CONJ A probably false; KL vector ≈ truncated stationary density; gap law ≈ 1/k

- **VERIFIED (cheap: d_11 and d_12 take 0.1 s and 0.3 s; the power iteration converges in about 40 steps).** n·min d_n =
  0.58 (n=4), 0.54 (6), 0.60 (8), 0.60 (9), 0.61 (10), 0.60 (11), 0.635 (12).
  - **INFERENCE:** min d_n ≈ 0.6/n → 0, so CONJ A (density bounded below) is probably false. I dropped it as a target.
  - The argmin is 3-adically coherent between consecutive levels at times (argmin d_12 ≡ argmin d_11 mod 3^11; d_9 and
    d_10 share argmin 10121), but it jumps between branches.
- **VERIFIED.** The KL eigenvectors c^{(k)} (e11 data) against the stationary density d_k(λ_k) at the same λ:
  - corr(log) = 0.991 / 0.994 / 0.996 / 0.996 at k = 6 / 8 / 10 / 12;
  - the middle 98% of c/d lies in [0.78, 1.20];
  - the deviation sits near −1 (argmax c ≡ −1 only mod 3^{k−2..k−4}).
  This is the CONJ B picture: the KL solution is the stationary density with the −1 spike truncated.
- **INFERENCE (fit).** 2 − λ_k ≈ 3.08/(k + 3.97) on k = 6..14 (max residual 1.2%). The data are consistent with KL's
  conjecture λ_k → 2 at a rate of about 1/k. Caveat: k·gap is still creeping up, so (log k)/k is not excluded.
- **Exp 16 (e16_low_points.py, < 5 s).** Periodic points of backward words, up to length 8.
  - High density is explained by words made of the move 3 near −1 (the top values are all 3333333x).
  - Low density is NOT explained by a single loop: corr(weight per step, log d) = 0.55. The lowest periodic points
    have d ≈ 0.057 against min 0.053.
  - **INFERENCE:** small density is a collective effect of the whole backward tree (cascade-like), not one orbit.
- **Next.** Make CONJ B quantitative. Bound the min-versus-average loss of the stationary density outside a
  3^{−j}-neighbourhood of −1 by the Fourier energy at order 3^n. Per-level ℓ² recursion:
  a_n = (I − ¼S)⁻¹·B·a_{n−1}, where S is the ×4 cyclic shift on characters of exact order 3^n. Crude norms give no
  decay (1.73 per level), so cancellation in the phases of B must be used.

## 2026-11-30 — Fourier energy: λ = 2 is the L²-critical point (Prop 6); RETRACTION of an L^p claim

- **RETRACTION.** kl_limit_theory.md claimed d ∈ L^p for p < 2.7. That counted only the −1 spike.
  - **VERIFIED (Exp 17):** at λ = 2 the energy per level E_n stays ≈ 0.28 for n = 2..12 (ratio 0.9985–1.0017), so
    ‖d_n‖₂² ≈ 1 + 0.28n → ∞ and d ∉ L².
- **Bonus check.** An apparent "fiber cancellation" in the y-coordinates turned out to be the trivial fact that
  supp ν ⊂ {y ≡ 2 mod 3}. I recoordinatized with y = 2 + 3x before going further.
- **PROVED (paper; Prop 6).** ‖B‖² = 3(p₂² + p₃²)E_{n−1} exactly. Hence (1−p₁)²E_n ≤ 3(p₂²+p₃²)E_{n−1} ≤ (1+p₁)²E_n.
  At λ = 2 this gives E_n/E_{n−1} ∈ [0.6, 1.67].
- **INFERENCE → VERIFIED to about 3e-3.** The decoupled prediction r(λ) = 3(p₂²+p₃²)/(1−p₁²) matches the measured ratios
  at λ = 2, 1.95, 1.9, 1.8, 1.7. r = 1 exactly at λ = 2, because Σ p_i²/r_i = p₁² + 3p₂² + 3p₃² = 1 there.
  - Algebraic identity: Σ p_i²/r_i = g(λ²)/g(λ)². At λ = 2 both g(2) and g(4) equal 1, since 4^α = 9.
- **Exp 17b (λ < 2).** E_n decays geometrically and H_n saturates, so the stationary density is in L² for λ < 2. This
  is exactly where KL operates.
- **Consistency picture (INFERENCE).** Three numerical laws all look like λ = 2 criticality:
  - min d_n ≈ 0.6/n;
  - E_n flat;
  - 2 − λ_k ≈ C/k.
  SPECULATION: k·(1 − r(λ_k)) ≈ const would produce the 1/k gap law.
- **Next / Lean target.**
  - Formalize the energy identity on ZMod 3^N. It needs a finite Fourier/Parseval setup, so it is non-trivial.
  - Theory: bound the cross term 2p₁Re⟨Ta, B⟩ to turn the prediction into a theorem, at least for λ ≤ λ₀ < 2.

## 2026-11-30 — Cross term measured; exact κ form of Prop 6; odometer formalized

- **VERIFIED (Exp 18, e18_cross_term.py).**
  - The Fourier recursion F(ξ) = p₁e(ξ/2)F(ξ/4) + B(ξ) holds to 3e-16. Control: the wrong-sign phase fails at 0.16.
  - ‖B‖²/E_{n−1} = 3(p₂²+p₃²) to 6 digits.
  - The exact expansion E_n(1−p₁²) = ‖B‖² + 2Σ_{m≥1}p₁^m Re⟨T^mB, B⟩ reconstructs E_n exactly.
  - The correlations Re⟨T^mB, B⟩/‖B‖² are ≲ 0.01 for m ≤ 8 (larger at m = 9: 0.007–0.07). The total cross term is
    +0.0017‖B‖² at λ = 2 and −0.0014‖B‖² at λ = 1.8 (n = 11).
- **PROVED (algebra, from a = p₁Ta + B with T unitary).**
  E_n/E_{n−1} = 3(p₂²+p₃²)/(1 + p₁² − 2p₁κ_n), where κ_n = Re⟨Ta, a⟩/‖a‖².
  - VERIFIED to 1e-9 at all n and λ.
  - The L² threshold is κ* = (1 + p₁² − 3(p₂²+p₃²))/(2p₁). It equals p₁ exactly at λ = 2, and 0.373 / 0.481 / 0.576 at
    λ = 1.9 / 1.8 / 1.7.
  - Measured κ_n → p₁ (0.2531 at λ = 2; 0.2725, 0.2946, 0.3198 at the others). There is a large margin for λ < 2, so
    **the target theorem is: κ_n ≤ κ* − ε for λ ≤ λ₀ < 2, which gives d_λ ∈ L².**
- **VERIFIED (Lean).** `experiments/lean/Odometer.lean`: `Odometer.single_cycle`, axioms [propext,
  Classical.choice, Quot.sound].
  - Statement: x ↦ 4x+2 mod 3^n is a single 3^n-cycle. The proof uses LTE, v₃(4^k−1) = 1 + v₃(k), via Mathlib's
    `padicValNat.pow_sub_pow`.
  - Validation: 4x+2 inverts the chain move (x−2)/4 (n ≤ 8), and the period is 3^n. Control: 4x+3 has period
    2187 < 3^8.
  - **Meaning.** The isometric move of the dual chain is an odometer, conjugate to x ↦ x+1 on ℤ₃. So κ_n is the
    lag-1 autocorrelation of the level-n detail along that odometer, i.e. a cos(2πθ)-weighted spectral average.
    κ_n near 1 would mean the detail varies slowly along the odometer.
- **Next (theory).** Bound κ_n. In odometer coordinates, the detail at level n is built from level n−1 through
  the two contracting moves. The target is to show the detail cannot concentrate at small odometer frequencies (θ near
  0), which would cap κ.

## 2026-11-30 — Physical-space class structure; exact correlation transfer over Aff(ℤ₃)

- **Housekeeping.** The "stopped" 07:02 build was still running, and my 10:26 restart was duplicating it. I killed
  the duplicate tree (bash 9720/13524/29000, lake 35276/4100, lean 30824/24888). One build remains, at about 9415/9620.
- **VERIFIED (Exp 19, e19_class_structure.py, N = 10, λ = 2 and 1.8).** Residuals are ~1e-14; the controls are O(1).
  Notation: x-coordinates, detail h_n = f_n − lift(f_{n−1}), (Tu)(x) = u(4x+2).
  1. h_n = p₁Th_n + B_n, where B_n = 3p₂·h_{n−1}(4x/3) on x ≡ 0 and 3p₃·h_{n−1}((2x−1)/3) on x ≡ 2. B vanishes on
     x ≡ 1, and T cycles the classes 0 → 1 → 2.
  2. a₁ = p₁Ta₀ exactly, so ‖a₁‖ = p₁‖a₀‖.
  3. ⟨B₀, TB₂⟩ = 3p₂p₃⟨D, D∘φ⟩ with D = h_{n−1}, where φ = g₃⁻¹∘g₁⁻¹∘g₂, i.e. y ↦ 2y+1. φ fixes −1.
  4. κ − p₁ = [p₁Re⟨T²a₀, B₂⟩ + Re⟨Ta₂, B₀⟩]/‖a‖², exactly.
- **PROVED (structure).** Since T, g₂⁻¹ and g₃⁻¹ are affine, C_n(ψ) := ⟨h_n, h_n∘ψ⟩ for affine isometries ψ(y) = uy + b
  satisfies an exact linear recursion C_n = 𝓛C_{n−1}. Every inner product ⟨B∘α, B∘β⟩ reduces to 3p_ip_j·C_{n−1}(χ)
  with χ affine and u a unit. E_n = C_n(id). The total absolute weight of 𝓛 is ≤ 3, so sup-norm bounds do not close;
  a proof must use cancellation or smallness off the identity.
- **VERIFIED (Exp 19b, 539 maps uy+b, |u| ≤ 22, b < 27).**
  - The dominant correlation is ψ = T = 4y+2, which is κ_n ≈ p₁.
  - Along the T-orbit the correlations are structural: ψ = T² = 16y+10 gives 0.086 ≈ p₁² at λ = 1.8.
  - All other correlations decay geometrically, about ×0.72 per level at λ = 2: max off-orbit 0.51 → 0.069 over
    n = 4..10, e.g. 10y+9, 7y+6, 22y+21.
  - At λ = 2 a small residue κ − p₁ ≈ 0.003 persists. ρ(2y+1) decays only slowly (0.019 → 0.009). INFERENCE: the
    residue is tied to the −1 fixed point.
- **Proof strategy (INFERENCE).** Split the correlation function into the T-orbit part (≈ p₁^{|k|}, consistent with
  decoupling) and the complement. Show 𝓛 contracts on the complement in a weighted ℓ² norm over Aff(ℤ₃/3^n), with
  the −1 neighbourhood treated separately (as in KL truncation). Pointer (SOURCED by memory only, relevance not
  checked): Shmerkin, Annals 2019, L^q norms of self-similar measures, which handles overlapping IFS via similar
  dynamical correlation arguments.
- No new Lean this round: the new identities are one-line algebra (φ = 2y+1) or direct verification. The worthwhile
  Lean target is the correlation-transfer lemma on ZMod 3^N, and it needs the class-decomposition setup first.

## 2026-11-30 — Residue locus (hypothesis refuted); level-map operator norms (naive route fails)

- **REFUTED (Exp 20, e20_residue_locus.py).** I had guessed that the residue κ − p₁ (about +0.003 at λ = 2) is tied
  to −1. At n = 11 the ball x ≡ −1 (mod 3^j) carries ≤ 1% of it for every j, the same as a control ball.
- **What the cloud holds.**
  - The top 1% of density values carry 85% (λ = 2) to 92% (λ = 1.8) of the residue.
  - But they also carry 75% / 60% of the fine-scale energy E_n. Relative to the local energy, the residue is about
    +0.0035 inside the cloud and +0.0019 outside.
  - **INFERENCE:** the residue is a small, diffuse ~0.3% effect that follows the energy. A proof should aim for
    uniform relative bounds, not local surgery.
  - Side fact (VERIFIED): at λ = 2, 75% of the fine-scale energy sits on 1% of space (95% on 10%).
- **Coherent worst case (paper + check).** Using only the class structure, the one-level gain is at most
  W(λ) = (1+p₁²)c² + (p₁²c + t)², where c = (s + p₁t)/(1 − p₁³), s = √3p₂ and t = √3p₃. W > 1 for every λ ∈ (1, 2]
  (1.04 at λ → 1, 1.29 at λ = 2), so no one-level worst-case argument exists.
- **VERIFIED (Exp 21, e21_opnorm.py).** Level map R_n : detail_{n−1} → detail_n, R = (I − p₁T)⁻¹(3p₂S₂ + 3p₃S₃).
  - Validation: R·h_{n−1} = h_n to about 5e-15.
  - Power-iteration norms at n = 9 (k-th root of a k-level product):

    | λ | k = 1 | k = 2 | k = 3 | k = 4 |
    |---|---|---|---|---|
    | 2 | 1.118 | 1.098 | 1.084 | 1.070 |
    | 1.8 | 1.086 | 1.058 | 1.039 | 1.021 |
    | 1.5 | 1.038 | 0.992 | 0.965 | 0.939 |
    | 1.2 | 0.988 | 0.917 | 0.879 | 0.841 |

  - **But the norms grow with n at fixed k.** λ = 1.2, k = 1: 0.950 → 0.987 for n = 4..9. λ = 1.5, k = 2:
    0.952 → 0.992. Bigger spaces admit more coherent vectors.
- **NEGATIVE RESULT (INFERENCE).** A finite-level operator-norm contraction cannot certify L² uniformly in n. (Power
  iteration only gives lower bounds on the norm anyway.) The actual detail decays because it is not a worst-case
  vector. A proof must restrict to a cone or invariant class that contains the true details, e.g. via correlation
  bounds (Exp 19b) or positivity: d is a density, so the details are not arbitrary signed vectors.
- **Next.**
  - Identify the near-maximizing vectors of R_n (where they localize, and which affine fixed points they sit on).
  - Check whether positivity of f_n excludes them.

## 2026-11-30 — Anatomy of the worst-case vector (Exp 22): delocalised vs sparse

- **VERIFIED (e22_maximizer.py, n = 9).** The top singular vector v of R_n against the true detail h:
  - v is delocalised. Participation ratio (PR) = 0.33 at λ = 2 and 0.34 at λ = 1.5. Its argmax is at −1 (mod 3^8),
    but its mass in every ball around −1 or around the argmax equals the ball's Haar measure.
  - The true detail is sparse: PR = 0.0095 at λ = 2 and 0.052 at λ = 1.5. It is nearly orthogonal to v (overlap 0.02
    and 1e-4).
  - Growth factor ‖Rh‖/‖h‖ = 1.0008 / 0.824, against ‖R‖ ≈ 1.122 / 1.039.
- **INFERENCE.** The n-growth of ‖R_n‖ (Exp 21) comes from delocalised, phase-coherent vectors. The real fine
  structure is the opposite: sparse and spiky. A proof must exploit sparsity or positivity. This is the setting of
  L^q-dimension "inverse theorems" (Hochman/Shmerkin style: if the L^q norm fails to drop, the measure must be
  structured at many scales). SOURCED by memory only; whether it applies to an overlapping affine system with one
  isometric map is UNCHECKED.
- **Checked a tempting shortcut (does not work).** Tao's Syrac variable satisfies X = (1 + 3X′)/2^a, a ~ Geom(1/2).
  - That is an infinite system of contracting maps with no isometric map, so it is a different measure from ours.
    (INFERENCE: ours may relate to it by inducing on the contracting moves; not verified.)
  - Tao's fine-scale mixing bounds single Fourier coefficients (sup ≪ n^{−A}). That is far too weak for E_n, a sum
    over about 3^n coefficients.

## 2026-11-30 — Proof attempt: L² for λ < 2. Exact reduction (Thm 7) + structural obstruction (Prop 8)

- **Target.** The stationary density of the dual chain is in L² for every λ < 2 (the provable rung below CONJ B).
- **PROVED + VERIFIED (Exp 23, e23_block_collision.py).** ‖f_n‖² = r‖f_{n−1}‖² + O_{n−1}, exact to 1e-14.
  - r = 3ΣP(b)² is exactly the decoupled ratio.
  - O_m = 0.277–0.281 at λ = 2, flat, and entirely from depth-0 relation maps. The independence value is 2/7.
  - Corollary: sup O < ∞ ⇒ L² for every λ < 2, with ‖f‖² ≤ 1 + K/(1−r).
- **PROVED (Prop 8).** F_n = 𝓛^n·1 with 𝓛 positive and Haar-mass-conserving (∫F_n = 1). The only slack is at ψ = id
  (Haar-null). ⇒ (INFERENCE) No LP/majorant/supersolution certificate can work; a proof must use cancellation.
  This explains why Exp 21 and the correlation-transfer sup bounds failed.
- **PROVED (partial).** Odometer-spectral two-sided bounds; near λ = 1 they miss by 4% (U = 1.04), only because of the
  g₂/g₃ cross-correlation term.
- **The remaining lemma.** Every route reduces to one statement, spectral non-concentration (SU): the level-n fluctuation
  of the stationary density is not concentrated at low odometer frequencies; quantitatively κ_n ≤ κ* − ε, or the
  cross-correlation under ≈ 2y+1 is ≤ 1 − ε. Measured κ_n → p₁ and the correlations are ~0.01, but a proof needs a new
  idea. Candidate: a renormalisation of the spectral measure. The conjugated odometers S⁻¹T³S are again single-cycle
  maps y ↦ 64y + b, b ∈ {56, 49} (VERIFIED by hand algebra), so the lag-3e autocorrelation at level n relates to lag-e
  autocorrelations at level n−1 along a family of conjugate odometers.
- **Honest status.** No unconditional L² theorem yet. The reduction (Thm 7) and the obstruction (Prop 8) are new
  rigorous content and tell us exactly what kind of argument can work.

## 2026-11-30 — Proof progress: 3-fold symmetry bound (Prop 9) ⇒ conditional L² below λ_sym = 1.9392 (Thm 9)

- **Key observation (PROVED).** B lives on classes 0 and 2, and T rotates the classes, so the T-spectral measures of B₀
  and B₂ are exactly 2π/3-rotation invariant. This is the cancellation that Prop 8 said was necessary.
- **Exact formula (PROVED).** K_sym(p) = p/(1 − p + p²) via R(θ) = [p − p⁵ + (p² − p⁴)cos 3θ]/(1 − p⁶). VERIFIED against a
  grid max to 2e-16.
- **VERIFIED (e24_threefold.py, e24b_weighted.py).** The bound κ_n ≤ (K_sym S₀ + c_N)/(S₀ − c_D) holds in all 15 cases.
  The lag-weighted cross terms are ≤ 1.2% of S₀ and decay.
- **Result.** For λ < λ_sym = 1.9392, L² ⇐ (H_η), weak decorrelation under a few explicit reflection maps (dominant:
  2y+1). Tolerance η₀ is 0.024–0.128; measured 0.0004–0.0115.
- **Started on (H).** 2y+1 is σ₃-self-similar (exact). Leading renewal weight ≈ 0.70 at λ = 1.8, matching the observed
  ×0.65 decay.
- **Next.** Close the reflection-type recursion: bound the family {σ₂h^mσ₃⁻¹, 2y+1 and their conjugates} with a weighted
  sup norm. Then (H) and Thm 9 would become unconditional for λ < 1.9392.
- **Lean.** Not yet. Prop 9 needs the spectral decomposition of a permutation operator. That is feasible in finite
  dimension (T is a permutation matrix, so Fourier on its cycles), but it is a real formalization project. The algebraic
  core (K_sym closed form and the R(θ) identity) is a cheap next Lean target.
- **VERIFIED (Lean).** `experiments/lean/KSym.lean`: `KSym.R_le_Ksym` (R(p, c) ≤ p/(1−p+p²) for 0 ≤ p < 1, c ≤ 1) and
  `KSym.R_one` (equality at c = 1). Axioms [propext, Classical.choice, Quot.sound].
  - Validation: R(θ) equals the directly computed 3-fold averaged ratio to machine precision over 2000 random (p, θ).
    Control: cos θ in place of cos 3θ is off by O(0.1).

## 2026-11-30 — Organized roadmap; (H) steps 1–3 done (Lemmas 10, 11, Obs 12)

- New `paper/ROADMAP.md`: goal, dependency tree, a status table of every result, open nodes, dead ends, and the
  current plan. Keep it updated.
- **Lemma 10 (exact recursion for reflection correlations).** Direct = recursion to 6 digits (Exp 25,
  e25_reflection_recursion.py).
- **Lemma 11 (PROVED).** Structural (T-orbit) correlations never feed C(2y+1) exactly, since that would need
  4^l(1+4^{−k}) = 1/2. At level m the feed is ≤ C·p₁^{0.79m}, by a height argument. VERIFIED: none for k, l ≤ 20.
- **Obs 12.** The self-term rate 3p₃²/r < 1 for all λ (PROVED). The 2y+1 correlation is localised at −1 and decays
  ≈ ×0.6–0.76 per level at λ = 1.8 (VERIFIED). At λ = 2 it is weaker (critical).
- **Open (step 4).** Non-local cancellation in the R/O family. Absolute weights ≈ 1.13 at λ = 1.8, so this needs
  cancellation (Prop 8 again).

## 2026-11-30 — (H) step 4: local-energy hypothesis refuted; (H) split into a spike part and a generic part

- **REFUTED (Exp 26, e26_local_energy.py).** Correlation size is unrelated to local energy at the fixed point for generic
  reflection maps (Spearman ≈ 0; mean |ρ| 0.0035, max 0.022). 2y+1 is special because −1 is the densest point.
- **(H) = (H-spike) + (H-generic).**
  - (H-spike) is a local problem at −1. Its rate is proved; the next target is to make it rigorous.
  - (H-generic) needs an equidistribution/mixing input for ν under affine maps. That is the hard core, and Prop 8 rules
    out majorant arguments.
- **Necessity.** The coherent configuration has W > 1 for every λ, so some form of (H) is unavoidable for L².

## 2026-11-30 — Step back: KL without the min (Theorem 13). New target (MIN)

- **Why.** The (H) line had reached an equidistribution wall, and L² does not even imply CONJ B. Stepped back to ask
  what the KL conjecture really needs.
- **Exp 27 (e27_adversary.py). VERIFIED.** The KL system is a game: an adversary picks the unknown top 3-adic digit.
  - With the optimal policy fixed, the system is linear and its Perron root is 1.000000000 at λ_k (k = 4..12).
  - The policy has no digit structure (mutual information with any single digit → 0; digits uniform).
  - It agrees with "pick the lift of lowest stationary density" only 78% of the time.
  - Median relative gap between the best and second-best lift ≈ 0.38/k.
  - The dual (left Perron) measure has entropy ratio H/Hmax ≈ 0.73–0.74, stable in k.
- **PROVED (Theorem 13, `kl_limit_theory.md`).** {ρ_min > 1} ⊆ ⋃_k{L_k feasible} ⊆ {ρ_min ≥ 1}, where ρ_min(λ) is the
  growth rate of the *thinnest* λ-weighted backward tree over all 3-adic roots, and ρ_min = g(λ)·e^{−δ(λ)} with δ the
  exponential decay rate of the minimum stationary density. No min over lifts is left.
  - Certificate: c = Σ_{j<n} L^j 1 whenever min L^n 1 ≥ 1.
- **New target (MIN).** δ(λ) < log g(λ) for λ < 2; e.g. subexponential decay of min d_n. KL-conj follows.
- **Exp 28 (e28_min_tree.py). VERIFIED.** Lemma 13b holds at λ_k; min d_n at λ = 2 decays slower than 1/n for n ≤ 12;
  at λ = 1.8 min Z_n is already increasing.
- **Exp 28b (e28b_min_anatomy.py).** The thinnest roots are all ≡ 5 mod 9, not small rationals, with shrinking
  per-level loss.
- **INFERENCE (reorientation).** The upper-tail work (−1 spike, L², (H), Thm 9) is a side branch: KL-conj is governed
  by the lower tail only. CONJ A is replaced by (MIN); CONJ B is no longer needed.
- **Lean.** `MinTree.lean` (telescoping certificate, lower bound, supermultiplicativity): see the entry below for the
  compile result.
- **Lean result (LEAN).** `experiments/lean/MinTree.lean` compiles with no errors and no sorry; `cert_le`, `lower_bound`, `supermul` depend only on [propext, Classical.choice, Quot.sound]. Scope: the abstract operator statements (Lemmas 13b–d for any monotone linear operator). Not formalized: the identification of that operator with the KL system (Lemma 13a).

## 2026-12-01 — First attack on (MIN): lemmas 14–16, toy-model control, deep search

- **PROVED.** Lemma 14 (reverse Hölder on every ball with the global L² constant; VERIFIED Exp 29), Lemma 15
  (negative-moment form: bounded moment of order s > log 3/log g ⇒ (MIN)), Lemma 16 (exact sibling relations
  B = 2A+1, A₁ = 2B₁−2, C_B = 2C_A+1; brute-force checked mod 3⁶). Details in `kl_limit_theory.md`.
- **Exp 31 (e31_linear_toy.py). VERIFIED.** A linear digit model with the same self-similarity has an exponentially thin
  point (−3/2, ratio 0.4940 per level, exact for n = 3..12). So (MIN) must use the ×2 / +1 arithmetic.
- **Exp 29 (e29_lower_tail.py). VERIFIED.** Exhaustive n ≤ 13: min d_n fits n^{−0.75}, n^{−0.60}, n^{−0.47}, n^{−0.25} at
  λ = 2, 1.9, 1.8, 1.6. The Haar lower tail is far lighter than a power near the minimum.
- **Exp 30 (e30_thin_search.py). VERIFIED (upper bounds).** Exact single-root evaluator (layered DP, error 0 against
  the exhaustive level) + beam search to n = 31. λ = 2: min d_n ≤ 0.0403 at n = 31 (from 0.0613 at n = 13).
  No exponentially thin root found. Beam 500 took 147 s on one core.
- **Retraction.** "CONJ A probably false" (2026-11-30) rested on n ≤ 12. Now UNDECIDED.
- **Failed approaches** (recorded in the theory file): soft two-scale argument; Hölder recursion for negative moments;
  any fixed-depth relation argument.
- **Sharpened target (EQ):** quenched equidistribution of the next digits of Tao's offset map in every fibre.

## 2026-12-01 — Exp 32: the (EQ) imbalance along thin roots (inconclusive beyond level 12)

- **Measurement pitfall found (VERIFIED).** Z_n(y) formally depends on y mod 3^{n+1}, but the top digit enters only
  through the single all-τ path. In practice Z_n resolves about 0.8·n digits. A first version of Exp 32 compared the
  three lifts at depth n and got imbalance 0 at every level: an artifact. Fixed by comparing lifts at a much larger
  depth, averaged over random completions. Theorem 13 and the exhaustive minima are unaffected (they are statements
  about Z_n as defined).
- **Exp 32 (e32_imbalance.py), λ = 2, thinnest root found by Exp 30.** Imbalance η = 1 − (min lift)/(mean lift):
  - levels 2–6: 0.32; levels 7–11: 0.15 (stable across tree depths 22, 26, 30, 33: 0.138, 0.154, 0.149, 0.141);
  - levels 12–16: 0.044, 0.051, 0.061, 0.069 at depths 22, 26, 30, 33: NOT converged, still rising;
  - levels 17–20: not resolved.
- **INFERENCE.** The converged part is compatible with η_n ≈ 1.3/n (non-summable, power-law minimum). It does not
  support a fast (geometric) decay of the imbalance. Whether Σ η_n converges (positive infimum, CONJ A) stays
  UNDECIDED; resolving levels beyond 12 needs depth > 40, outside the cheap range of the current evaluator.
- Random roots show the same order of imbalance (0.39, 0.20 on levels 2–6, 7–11), so thin roots are not special in
  the *size* of the available imbalance, only in consistently taking the losing lift.

## 2026-12-05: New direction: parity bits as Boolean polynomials in the bits of n (user's suggestion)

- **Setup.** Write n = Σ x_i 2^i and p_k(n) = T^k(n) mod 2. Terras gives p_k = x_k ⊕ f_k(x_0..x_{k−1}), where
  f_k(r) = T^k(r) mod 2 for r < 2^k (SOURCED, classical). The object of study is f_k : F_2^k → F_2.
  - "Arithmetic machine" form: f_k(r) = bit k of 3^{S}r + c, with S and c read off the parity vector
    (SOURCED, Terras/Lagarias).
  - One Terras step as a carry machine on bits: y_j = x_{j+1} ⊕ x_0(x_j ⊕ c_j), with c_0 = 1 and
    c_{j+1} = maj(x_j, x_{j+1}, c_j). (VERIFIED by hand: for x_0 = 1 this is n + ⌊n/2⌋ + 1 = (3n+1)/2.)
- **Exp 33 (e33_parity_anf.py, k ≤ 20). VERIFIED.**
  - GF(2) algebraic normal form (ANF) of f_k: degree exactly k, and about 2^{k−1} monomials, as for a random function.
  - Linear part = {x_i : i ≡ k (mod 2), i ≤ k−2}. This is trivial: the coefficient of x_i is T^k(2^i) mod 2.
  - In general the ANF coefficient of x^S is ⊕_{U⊆S} p_k(Σ_{i∈U} 2^i). So low-degree coefficients encode the
    orbits of numbers with few 1-bits.
- **Theorem A (PROVED; LEAN `experiments/lean/ParityDegree.lean`, `w_odd`, axioms [propext, Classical.choice,
  Quot.sound]).** For every k ≥ 2, w_k = #{r < 2^k : T^k r odd} is odd. Hence f_k contains the top monomial
  x_0⋯x_{k−1}, and **the k-th Collatz parity bit has GF(2) degree exactly k** in the bits of n.
  - Proof: split r by its last bit. The odd half is T^{k−1}(3s+2), and Terras gives
    p_{k−1}(u + qM) = p_{k−1}(u) ⊕ q (mod 2), with M = 2^{k−1}. The map s ↦ (3s+2) mod M is a permutation, and its
    carries q sum to exactly M + 1. So w_k ≡ 2w_{k−1} + M + 1 ≡ 1 (mod 2).
  - The same proof works for every qx+1 map with q odd: the carry sum is (q−1)(M−1)/2 + (q+1)/2.
  - Translation check: Python truth tables give top ANF coefficient = 1 = w_k mod 2 for all 2 ≤ k ≤ 22.
    Control: w_1 = 0 (checked in Lean), so the hypothesis k ≥ 2 is needed.
- **The sign of the bias.** w_k − 2^{k−1} < 0 for every 2 ≤ k ≤ 22 (−1, −3, …, −1241, −2103). Its size is about
  2^{k/2}, but the sign never changes. UNEXPLAINED.
- **Exp 33b (e33b_char_peaks.py, k ≤ 22). VERIFIED.** The additive characters e(tr/2^k) give structured,
  non-random correlations:
  - The largest |Σ(−1)^{f_k(r)} e(tr/2^k)|/2^k sit exactly at t = ±(3^j ± 1)/2, with phase ≈ 0 or π.
  - Their size is **≈ 0.97/k** (k·|Z| = 0.977, 0.974, 0.958, 0.971 at k = 12, 16, 20, 22). The random level is
    ≈ 0.002 at k = 22.
  - The best j grows with k: j = 3–4, 5–6, 7–8, 8–9.
  - Walsh (XOR-character) maxima also decay slowly, ≈ 2^{−0.24k}; a random function gives 2^{−k/2}·√k. The
    maximizing masks sit on the high bits.
  - INFERENCE: f_k is random-like algebraically but has an archimedean (real-position) component. Heuristic: in the
    class of r with j odd steps, T^k(r) ≈ 3^j r/2^k, so the parity correlates with the square wave (−1)^{⌊3^j r/2^k⌋},
    whose fundamental frequency is 3^j/2.
- **Prop B (exact frequency recursion; PROVED on paper, VERIFIED to 1.7e−14 for K ≤ 14, e34_fourier_recursion.py).**
  Let Ẑ_K(θ) = Σ_{r<2^K} (−1)^{f_K(r)} e(θr/2^K) for real θ, and M = 2^{K−1}. Then
  Ẑ_K(θ) = Ẑ_{K−1}(θ) + Σ_{b=0}^{2} C_b(θ) Ẑ_{K−1}((θ + bM)/3),
  with C_b(θ) = (1/3)Σ_{q=0}^{2} (−1)^q e(θ(qM − ½)/(3M)) e(b(qM − 2)/3).
  Control: dropping the carry sign (−1)^q gives error 0.5.
  - Meaning: in the frequency x = θ/2^K the even branch acts as x ↦ 2x, and the odd branch as the three 3-adic
    lifts x ↦ (2x + b)/3.
  - So G_K(x) = 2^{−K}Ẑ_K(2^K x) is a product of K transfer operators applied to 1. The peaks at
    θ = (3^j ± 1)/2 are chains of j odd-branch moves leading back to θ ≈ ½.

## 2026-12-05 (cont.): Exps 35–38: small-n bias, 3-adic frequencies, the peak mechanism, the sign of the bias

- **Exp 36 (e36_threeadic_freq.py). VERIFIED, K ≤ 22.** Correlation of f_K with r mod 3^j (frequencies a/3^j,
  j ≤ 5, the closed 3-adic subsystem of Prop B) is at the square-root level: |G_K(a/3^j)|·2^{K/2} = 0.07–5.3.
  So the parity bit is 3-adically equidistributed with square-root cancellation. Only archimedean low frequencies are
  anomalous.
- **Exp 37 (e37_peak_mechanism.py). VERIFIED, K = 16, 20.** Correlation with the square wave (−1)^{⌊3^j r/2^K⌋}
  peaks at K·corr ≈ 2.4–2.5 (j = 5 and 7 respectively).
  - The naive mechanism "only the class S = j carries it" is **wrong**. The within-class correlation is −0.6 to −0.85,
    and the other classes give a larger positive part.
  - Corrected picture (INFERENCE): in class S = s, T^K(r) = 3^s r/2^K + δ_v with δ_v = c_v/2^K. So f_K is a
    superposition of shifted square waves of frequency 3^s/2. Square waves whose frequencies differ by an odd factor
    3^{|j−s|} correlate with weight 3^{−|j−s|}, which gives the peaks at 3^j/2.
  - The amplitude is set by P(S = s) and by the spread of δ: E δ ≈ 0.4–1.1 for s ≤ 0.4K, and the spread grows
    quickly beyond that.
  - So the "≈ 1/K" law at K ≤ 22 is not distinguishable from a slow exponential e^{−0.034K}/√K, which is what the
    large-deviation picture predicts. UNDECIDED, and it matters: the rate of sup_θ|G_K(θ)| controls how far beyond
    the bit length the parities of n ∈ [N, 2N) can be shown balanced. The bias of p_k on such an interval is
    ≲ ε_k·2^m·m with k = log₂N + m. Rate 1/k only reaches m ≈ log₂ k; rate 2^{−ck} reaches m ≈ ck.
- **Exp 35 (e35_small_n_bias.py). VERIFIED, K = 14, 18, 20.** Bias of p_k over n < 2^K:
  - near the √ level for k/K ≤ 1.5;
  - ±0.05–0.18 for k/K ≈ 2–6 (among orbits not yet on the 1–2 cycle). That comes from orbits merging into common
    trunks, not from the polynomial structure.
- **Exp 38/38b (e38_bias_sign.py, c/parity_bias.c). VERIFIED, K ≤ 27 (30 s).**
  β_K = Σ_{r<2^K} (−1)^{T^K r} = 2^K − 2w_K:
  - 2, 6, 6, 14, 18, 34, 34, 30, 14, 38, 42, 114, 178, 282, 362, 354, 570, 790, 1042, 2482, 4206, 4254, 8054,
    12150, 13738, 16890;
  - **positive for every 2 ≤ K ≤ 27**, with β_K/2^{K/2} ∈ [0.44, 3.0];
  - β_K ≡ 2 (mod 4) is exactly Theorem A.
  - Split by S-class (K = 22), the classes s = 2..7 give +13, +36, +113, +198, +257, +392, systematically positive
    and about 1 sd each. The classes with s > K/2 average out.
  - **CONJ C: β_K > 0 for all K ≥ 2, and β_K ≍ 2^{K/2}.** A deterministic, square-root-size even bias of T^K on a
    full period. Exact recursion: β_K = 2Σ_{u<2^{K−1}, u ≢ a_K (mod 3)} (−1)^{f_{K−1}(u)}, with a_K ≡ 2 − 2^{K−1}
    (mod 3). So CONJ C is a statement about the mod-3 class sums one level down, and recursively about the mod-3^j
    class sums.

## 2026-12-05 (cont.): Exp 39: the (S, δ) model; the Fourier peaks are end-of-orbit effects

- **Model (INFERENCE).** In the class S_K = s, T^K(r) = 3^s(r/2^K) + δ_v. Assume the integer y_v = T^K(r) is uniform
  among the 3^s integers in (δ, δ + 3^s), independently of δ. Summing the geometric series then gives
  Ẑ_K((3^j ± 1)/2)/2^K ≈ ±(2i/π) Σ_{s≤j} P(S_K = s)·χ_{K,s}(π3^{j−s}), with χ_{K,s}(ξ) = E[e^{−iξδ} | S_K = s].
  Here δ follows the random affine system δ ↦ δ/2, δ ↦ (3δ+1)/2, started at 0.
- **VERIFIED, part 1 (exact enumeration, K = 12, 16, 20).** The model reproduces the shape and location of the peaks
  in j. It is low by a factor of about 1.5–2.5 at the maximum, so the independence assumption is only qualitatively
  right.
- **VERIFIED, part 2 (Monte Carlo, K = 100, 400, 2·10^5 samples).** |χ_ρ(π)| = 0.46, 0.36, 0.27, 0.20, 0.15, 0.12,
  0.10 at ρ = 0.30, 0.35, 0.40, 0.44, 0.47, 0.49, 0.50. It is stable in K, and **nonzero at the critical density
  ρ = ½**.
  - My guess that χ vanishes like (½ − ρ) (Kesten heavy tail) is **refuted**: the median of δ stays about 2.
- **Consequence (INFERENCE).** The class S ≈ K/2 has probability about K^{−1/2} and an O(1) correlation, so
  sup_t|Ẑ_K(t)|/2^K decays polynomially (between K^{−1/2} and K^{−1}), **not exponentially**.
  Exact data at j = K/2: 0.017, 0.021, 0.017 at K = 12, 16, 20, consistent with about 0.06/√K. So a global
  sup-norm Fourier bound can never carry parity equidistribution past k = log₂N + O(log log N).
- **But the peaks are not the obstruction (INFERENCE).** A peak at t ≈ 3^j/2 only matters for intervals of n of
  length ≲ 2^k/3^j. That is the regime N·3^j/2^k = O(1), where T^k(n) has already come down to O(1): the end of
  the orbit, not the bulk.
- **Bulk heuristic.** In class S, f_K is a square wave of frequency 3^S/2 and has no mass below it, apart from
  noise. So for n ∈ [N, 2N), k = log₂N + μk, the bias is ≲ 2^{μk}·P(S_k ≤ μk/log₂3). That is exponentially small
  while μ − 1 + H(μ/log₂3) < 0, i.e. μ < 0.30, i.e. k < 1.43 log₂N.
  - This matches Exp 35 directly: √-noise bias up to k ≈ 1.5K.
  - A rigorous version needs cancellation of Σ_{v∈class S}(−1)^{y_v}e(t r_v/2^k) for t ≪ 3^S. That is a joint
    equidistribution of y_v mod 2 (archimedean) against r_v (2-adic): Tao-type input again.

## 2026-12-05 (cont.): The bias recursion is in Lean

- **LEAN** `experiments/lean/ParityDegree.lean`, `ParityDegree.β_succ`, axioms [propext, Classical.choice,
  Quot.sound], compile time 41 s. For j ≥ 1:
  β(j+1) = 2·Σ_{u<2^j, (u + 2^j) mod 3 ≠ 2} (−1)^{T^j u},
  where β(k) = Σ_{r<2^k} (−1)^{T^k r}.
  - Lemmas used: `carry_one_iff` (the carry q of 3s+2 over 2^j is 1 iff u + 2^j ≡ 2 mod 3) and `carry_le_two`.
    `perm_sum` and `sum_range_two_mul` were generalized to any additive commutative monoid.
  - Translation checks: `β 2 = 2` and `β 3 = 6` evaluate in Lean, and the Python recursion matches brute force for
    K ≤ 20.
  - This is the exact identity behind CONJ C. CONJ C itself (β > 0) stays open.

## 2026-12-05 (cont.): Exp 40, mechanism of CONJ C; reduction of "β_K = o(2^K)" to Tao's 3-adic decay

- **Window lemma (PROVED, elementary).** In class S = s ≥ 1:
  - y_v = T^K(r_v) is the unique integer in [δ_v, δ_v + 3^s) congruent to c_v 2^{−K} mod 3^s, and y_v ≢ 0 mod 3.
  - Suppose that residue were uniform over the units mod 3^s. A window [a, a + 3^s) holds 2·3^{s−1} units, with an
    even-minus-odd surplus of +2, 0 or −2 according as a mod 6 is 2, one of {0, 1, 3, 4}, or 5. The reason:
    3^s ≡ 3 mod 6, and the units mod 6 are 1 (odd), 2, 4 (even) and 5 (odd).
  - δ concentrates on small values (median 0.4–2), so a = ⌈δ⌉ = 2 dominates, which gives a positive bias.
- **Exp 40 (e40_bias_mechanism.py). VERIFIED, K = 16, 20, 22.** Split β_K by ⌈δ⌉ mod 6:
  - the group ⌈δ⌉ ≡ 2 carries +346 of 362, +1174 of 1042, and +2868 of 4206;
  - the ≡ 4 group is negative (−94, −263, −540);
  - the ≡ 1 group is mixed (+69, −70, +1445).
  - The mechanism is confirmed qualitatively. But the uniform-residue model predicts only 27, 86 and 153, about
    13–27× too small. So the residue c_v 2^{−K} mod 3^s is correlated with δ_v = c_v/2^K, which is natural because
    both come from c_v. The quantitative size is UNEXPLAINED.
- **Reduction (INFERENCE, a promising rigorous route).** For large s, parity(y_v) = parity(ρ̃_v) ⊕ [ρ̃_v < δ_v], where
  ρ̃_v ∈ [0, 3^s) is the least residue of c_v 2^{−K}.
  - The function x ↦ (−1)^x on ℤ/3^s has Fourier mass concentrated at ξ ≈ (3^s ± 1)/2 ≡ ±2^{−1}, with ℓ¹ norm
    O(s).
  - So the class-s bias is ≲ s·sup_{3∤ξ}|E e(ξ c_v 2^{−K}/3^s)| + P(ρ̃ < δ). That sup is the characteristic
    function of Tao's Syracuse offset mod 3^s, here conditioned on the total length K.
  - Tao (2019, SOURCED from memory; the exact statement must be checked before use) proves that sup is ≪_A s^{−A}.
    If it survives the conditioning on Σ(valuations) = K, it gives |β_K| ≪_A 2^K K^{−A}: the K-th parity of K-bit
    numbers is equidistributed with polynomial rate. (By Terras, the bias of p_K over n ∈ [2^K, 2^{K+1}) is exactly
    −β_K/2^K.)
  - The observed β_K ≍ 2^{K/2} matches the conjectured *exponential* decay of Tao's characteristic function.
- **CONJ C therefore splits in two.**
  - Size: β = O(2^{(1/2+ε)K}). This is the 3-adic equidistribution side (Tao-type).
  - Sign: β > 0. This is a deterministic window effect from the classes with small δ, together with the
    unexplained δ-residue correlation.

## 2026-12-05 (cont.): Tao's statement checked (SOURCED, arXiv 1909.03562v7, read via web fetch)

- **Definition (eq. 1.22, 1.29).** Syrac(ℤ/3^n) ≡ Σ_{j=0}^{n−1} 3^j 2^{−a_{[1,j+1]}} mod 3^n with a⃗ ~ Geom(2)^n,
  so P(a⃗) = 2^{−|a⃗|}.
- **Prop 1.17.** For 3 ∤ ξ, E e^{−2πiξ Syrac(ℤ/3^n)/3^n} ≪_A n^{−A}, uniformly in n and ξ. Exponential decay is
  only suggested (Remark 1.15 and the end of §1.4); it is not proved.
- **The dictionary to our variable (PROVED, bookkeeping).** Take the class S = s and odd positions
  d_0 < … < d_{s−1}. Set a_1 = K − d_{s−1} and a_i = d_{s−i+1} − d_{s−i}. Then
  c_v 2^{−K} = Σ_j 3^j 2^{−a_{[1,j+1]}}, exactly Tao's formula. Uniform parity vectors in class s correspond to
  Geom(2)^s *conditioned on |a⃗| = L*, mixed uniformly over L = K − d_0 ∈ [s, K].
- **The gap that remains.** Tao states Prop 1.17 only for the unconditioned law. His proof (§7, Prop 7.1) conditions
  on the pair sums b_j = a_{2j−1} + a_{2j}. Fixing the total Σb_j = L makes the b_j exchangeable instead of
  independent.
  - INFERENCE: the "many good pairs" argument should survive when L/s ≈ 2, the typical case and the one that dominates
    β_K. Not checked line by line, so the route to |β_K| ≪_A 2^K K^{−A} stays a route, not a theorem.

## 2026-12-15 — External doc on a Stepanov dictionary for cycles: one claim explained, one sharper form found
- **Source.** paper/external/stepanov_dictionary.md (copy of the user's Claude Doc). Its numbers are not reproduced here except as stated below.
- **Exp 33 (e33_coset_bias.py). VERIFIED.** Their coset bias (chi2/dof = 20.5 at p = 67033) is reproduced exactly: shape L = 20, k = 11, index 72, chi2/dof = 20.45 over words. Over rotation orbits it is 1.02. Since a rotation orbit lies in one coset (their Lemma A = our I7), chi2_words = L * chi2_orbits exactly. So the reported deviation from randomness is the rotation lumps, not new arithmetic. The second case (p = 11113) was not found with D > 0 and k >= L/2; not checked.
- **PROVED (counting argument) + VERIFIED (Exp 34, e34_ideal_membership.py).** For gcd(L,k) = 1: Res(Z^k - 2, Z^L - 3) = +-D, so Z[Z]/(Z^k - 2, Z^L - 3) = Z/D with Z -> u. Hence an integer cycle with word v exists iff P_v(Z) lies in the ideal (Z^k - 2, Z^L - 3) of Z[Z], iff (alpha^L - 3) divides P_v(alpha) in Z[alpha], alpha = 2^(1/k). Checked on all 330 words of shape (11,7), D = -139: the two criteria agree on 330/330, with 11 = L members (the rotations of the cycle through -17).
- **VERIFIED on that one example (not proved).** The cofactor P_v(alpha)/(alpha^L - 3) has coefficients -(2^7*91, 2^8*41, 2^8*37, 2^9*17, 2^7*61, 2^7*55, 2^8*25): the odd elements of the cycle times powers of 2. The orbit is the cofactor.
- **INFERENCE.** This gives the missing slot-2 object for cycles in the RH-proof template: an algebraic integer in Z[2^(1/k)] whose divisibility by one element of norm D is the cycle condition, with computable archimedean size at all k embeddings. It does not see divergent orbits or the counting function.
- **2026-12-15, follow-up. PROVED + VERIFIED.** Prop 17 (d·P(X) + nX^k − n2^L = (X−3)·Q(X), Q = orbit), exact on 44 cycles of 3x+d (Exp 35, e35_cofactor.py). Obs 18: repeating a cycle m times multiplies P(β) by m·2^{(m−1)L}, so there is no tower. Assessment: the Stepanov/RH template applied to cycles lands on Baker's method (known). Write-up: paper/cycles_stepanov.md. Not Lean-formalized (Horner's rule).

## 2026-12-15 — Pasted note 'A prime number theorem for Collatz trajectories': reproduced, then corrected
- **VERIFIED (Exp 36, e36_descent_primes.py).** All tabulated S(n), B(n) reproduce exactly. But B(n) has no limit: S(n) ~ Phi({n log_3 2}) rho^n n^(-3/2) with a fixed periodic Phi (profiles on n = 300–700 and 800–1200 agree to 0.0023; amplitude 6%, sawtooth). Cause (PROVED): the walk lives on a shifted lattice of span log 3. The 'zeros' are the saddle points t0 + 2 pi i m / log 3, all with |f| = rho. B = 10.4 underestimates the mean level (fits: 10.8–11.2). The prime count is exactly 0 on a Beatty set of lengths (442 of n <= 1200), and the note's constant misses a factor 1/rho. Rate eta = 1 - H(theta) is old (Lagarias 1985, from memory).
- **Write-up:** paper/descent_primes.md. Follow-up idea: test the KL gap-law residuals against {k log_3 2}.
- **Follow-up (VERIFIED, inline check on e11 data).** KL gap-law residuals (k = 6..14, fit 3.14/(k+4.26)) show no dependence on {k log_3 2}: corr = +0.01, only 9 points. They show a smooth arch instead (+0.011 at k = 10, −0.017 at k = 14), i.e. the a/(k+b) form is itself misfit. That is consistent with the earlier caveat of a log correction. No lattice wobble is visible at this resolution.

## 2026-12-15 — Stepanov program: dictionary, Theorem 19 (Weil-shaped count), Hardy–Littlewood decomposition
- **PROVED.** Lemma 19a: depth-L predecessors of x with k odd steps ↔ words v with x ≡ 2^{−L}c_v mod 3^k; positivity automatic. Theorem 19: a uniform fibre bound (UNIF_ε(κ)) gives π_x(X) ≥ X^{γ(κ)−O(ε)}, with γ(κ) = (H(κ) − κ log₂3)/(1 − κ log₂3); γ(1/2) = 1, γ(0.342) ≈ 0.84.
- **VERIFIED (Exp 37 e37_syracuse_fibers.py, Exp 38 e38_local_density.py; seconds).** N_{L,k}(x) ≈ mean·σ_κ(x)·(1+E), with σ_κ = Tao's Syracuse law at gap parameter κ. The profile is stable in L to 3 digits; E falls like ~1/L (systematic, not √-noise); no empty fibre at κ = 1/3 up to L = 30 (min/mean → 0.254). min σ_κ decays like r^s with s = −0.05, −0.16, −0.36, −0.60, −0.92 at κ = 1/4, 1/3, 0.4, 0.45, 1/2: never exponential.
- **INFERENCE (main).** Stepanov/Weil tooling addresses the error term E, which looks tame. The hard part is the 'singular series' σ_κ, a self-similar 3-adic density whose positivity is (MIN). Cycles fail the Weil shape (need sub-square-root counts). Write-up: paper/stepanov_program.md.
- **2026-12-15, user review + Exp 39/40.** The 0.84 ↔ κ = 0.342 match is automatic (γ is a bijection); the dominant slice for a λ-weighting is κ* = 1/(1+3^{1−γ}), where exponential loss is affordable (Theorem 19 with loss: γ_f). Exp 39: no fixed per-scale loss; decay slows at finer scales (consistent with the user's Harnack picture, not decisive at r ≤ 13). Exp 40: even assuming exponential decay at the fitted rates, γ_f peaks at 0.884 (κ ≈ 0.42), between the computed KL frontier 0.872 (k = 14) and 0.895 (k = 17, SOURCED). Details: stepanov_program.md §6.

## 2026-12-15 (overnight) — Lean for Lemma 19a; literature check; Syracuse form of the reduction; thin atoms are long-word atoms
- **LEAN.**
  - `experiments/lean/Fibre.lean`: Lemma 19a (`key`, `fibre`, `word_unique`), standard axioms; `decide` sanity checks
    on 7 → 13 pass. The first compile failed: the goal had shape (head ∧ tail) ∧ iterate; fixed with an explicit
    `linear_combination`.
  - `experiments/lean/CutSet.lean`: abstract flow-over-cut-set lemma (`flow`, `count`), standard axioms, compiled first
    try.
- **SOURCED (literature; all 2026 items unrefereed).**
  - Wirsching (1997/98/2003): positive predecessor density reduced to uniform lower bounds of predecessor counts
    relative to the ℤ₃* average. Our fibre formulation (19a/Thm 19) is in this lineage: **not new**.
  - KL 2003 (arXiv math/0205002): handles the min with auxiliary variables; no Thm 13-style iff; attributes "λ_k → 2
    ⇔ x^{1−ε}" to Applegate–Lagarias.
  - rstation.ai collatz paper 14 (22 Oct 2026): λ_k → 2 conditional on El Jaouhari's atoms + Tao mixing, via the
    "Syracuse dual". Reports λ_15..18 = 1.8419684, 1.8522348, 1.8616888, 1.8703250, and min V_j ≈ 0.039 at j = 20
    (power ≈ 0.7). The latter matches our Exp 30.
  - **El Jaouhari, Zenodo 23377671 (14 Oct 2026)**: 3^n min_r P(Syrac(ℤ/3^n) = r) ↓ ℓ > 0, plus density results.
    - Lean repo: `main_theorem_A` has no hypotheses; it depends on `thm_mixing`, proved from an imported `Erdos1135`
      Lean development of Tao's Prop 1.17 → 1.14. Not audited by us.
  - Zenodo 24143728 (11 Nov 2026): claims a uniform linear predecessor count (Wirsching's Conjecture 2 conclusion).
  - Exponents reported elsewhere: 0.88 (k = 15), 0.889 (k = 16), 0.901 (k = 18), 0.9145 (k = 20), 0.9294 (k = 23),
    0.93756 (k = 25).
- **VERIFIED (Exp 41, e41_syracuse_atoms.py; exact FFT law mod 3^n, validated vs brute force).**
  - q = 1/2 (Tao): 3^n min ν = 0.0771 (n = 7), 0.0609 (10), 0.0529 (12), 0.0469 (14). Monotone, roughly n^{−0.7}, no
    flattening yet.
  - So El Jaouhari's ℓ, if positive, is ≤ 0.04692. This is consistent with his claim but cannot confirm it.
  - Geom(1/λ) letters: polynomial decay at every λ, exponent 0.18 / 0.40 / 0.53 / 0.70 / 1.08 at λ = 1.6 / 1.8 / 1.9 /
    2 / 2.2.
- **PROVED (syracuse_tilt.md).**
  - Prop 22: S_λ(n, y) = G(λ)^n · 3^n ν_{1/λ,n}(y) exactly, with tilt form 3^n ν_{1/2}(y) E[(2q)^{L−αn} | y].
  - Prop 23: least atoms are supermultiplicative.
  - Thm 21: a one-level condition (H) ⇒ π_a(X) ≥ (X/Ka)^{log₂λ}.
  - Cor 21′: G ⇐ δ_q < log G(1/q) for all q ∈ (1/2, 1). Subexponential decay is enough; no uniform floor is needed.
  - Naive transfer from q = 1/2 to q > 1/2 fails: per-letter factor 2λ^{α−1}/3 < 1.
- **VERIFIED (Exp 42).** The constant test function at levels ≤ 8 / 11 / 14 certifies exponents 0.612 / 0.659 / 0.691.
  This is a sanity check only; it is below KL's LP-optimized values.
- **VERIFIED (Obs 24, n = 12).** The thinnest atoms have conditional mean letter β(x) = E[L|x]/n ≈ 2.77 (thinnest 1%:
  2.53–2.77). Every atom with β(x) < α has 3^n ν ≥ 8.9.
  - Mechanism: the heavy short letter dies (e.g. x ≡ 7 mod 9 kills a = 2), forcing long letters.
  - INFERENCE: λ = 2 is the worst case for (MIN). The λ < 2 tilt rewards exactly the thin atoms, which matches the q-scan.
- **Honest assessment.**
  - No breakthrough by us. The bottleneck (MIN) is *claimed* solved at the critical point in an unrefereed Lean-backed
    preprint.
  - Our new pieces: the exact tilt dictionary, Obs 24, the q-scan, Thm 21 in Syracuse form with a Lean core.
  - Best next step: audit the El Jaouhari Lean chain (needs the user's OK: untrusted code, heavy build), or prove
    "thin ⇒ long" (Obs 24) as a lemma.
- **Addendum (same night).**
  - VERIFIED: g_15(1/2) = 0.04411 (one run, ~3 s). The log-log slope is ≈ 0.79 on both n = 6–10 and 10–15. The
    per-level log decrement shrinks, so the decay is polynomial, not exponential. ℓ ≤ 0.04411.
  - SOURCED (definition audit, read-only): El Jaouhari's `syracuseLaw` uses the recursion z ↦ (3z+1)/2^a with
    P(a) = 2^{−a}. That equals our ν_{1/2,n} (letters reversed; iid). `normalizedMinimum n` = our g_{n+1}. The axiom
    gate is a transitive whitelist {propext, choice, Quot.sound}, so a passing build means ℓ > 0 is a Lean theorem.
    Not built by us.
  - PROVED (Prop 25):
    - S_λ(n, x) ≥ min(1, 3^n ν_{1/2,n}(x)) for all λ ≤ 2.
    - Off a set of ≤ C(ηn, n) = 3^{(1−θ)n} atoms (η < η* = 1.6418), S_λ ≥ 3^n ν_{1/2} · (2q)^{(η−α)n}.
    - So (MIN) can only fail on an exponentially sparse set of critical-length atoms.

## 2026-12-15 — User question: why no Weil/Stepanov world for Collatz? (answer recorded as ideas.md I17)
- VERIFIED (Exp 43, inline FFT): worst primitive Syracuse character |E e(ξ Syrac_n/3^n)| = 0.0961, 0.0383, 0.0221
  at n = 6, 10, 13; per-level ratio rising 0.66 → 0.83. Exponential ("Collatz-RH") vs super-polynomial: UNDECIDED.
- INFERENCE: obstruction = carries between 2 and 3 (local-global), cf. the proved F_2[x] analogue (from memory).

## 2026-12-15 — Pasted external analysis ("integral points, solvable symmetry"): checked
- AGREE (PROVED earlier / SOURCED): per-shape algebra exists (Prop 17, Exp 34 ideal membership); dynamical zeta of
  the 2-adic shift is 1/(1−2z) (= #A¹(F_{2^n})); cycles are an integral-points/integrality question; finite quotients of
  solvable (amenable) groups are not uniform expanders (Lubotzky–Weiss, from memory).
- ALREADY DONE in the literature (SOURCED, from memory): "integral points for m-cycles" is the Simons–de Weger method
  (Baker linear forms + de Weger/LLL reduction; no m-cycles for m ≤ 68; Hercher extended to m ≤ 91).
- REFUTED (naive form), VERIFIED: "distance of staircase vectors to Λ_u = {P : P(u) ≡ 0 mod D}". Z^N/Λ_u ≅ Z/D via
  P ↦ P(u), so distance to Λ_u only sees c_v mod D. At (L,k) = (11,7), D = 139, N = 77: every residue already has a
  representative ±Z^j (norm 1), so every vector is within distance 1 of Λ_u. In general, support ~ L/log₂(2Lk)
  suffices, which is below the staircase norm √k. A squeeze must use height/structure, not plain distance.
- CORRECTED: "k×k transfer matrices / Lyapunov exponents". With state = #odd steps so far, the position-by-position
  matrices are bidiagonal with diagonal 1, so in fixed dimension all Lyapunov exponents are 0 and carry no information.
  The real transfer operator acts on frequencies t·3^j mod D (dual of the affine walk), dimension ~ ord_D(3).
- PROVED (arithmetic) + INFERENCE: the cycle heuristic C(L,k)/D ≈ 2^{(H(k/L)−1)L} at k/L ≈ 1/α has entropy margin
  1 − H(1/α) = 0.050. This is the same number as θ in Prop 25 (sparse critical-length atoms). Both fronts are
  short of counting by exactly the entropy deficit at the critical ratio.

## 2026-12-15 — "What extra structure do staircase vectors have?" Local obstructions (Exp 44)
- PROVED: Lemma 26 (rotation orbits ⇒ k | N_p for gcd(L,k) = 1; N_p < k at one p | D excludes the shape).
- VERIFIED (Exp 44): the zero-residue excess is exactly the repeated words; primitive orbits look Poisson; χ²/dof ≈ 1.
  Single-prime obstructions found for (17,10), (18,11), (19,11), (21,13), (25,15).
- INFERENCE: no mod-p structure beyond orbits + repeats. The squeeze must be archimedean (Baker). Details:
  cycles_stepanov.md addendum.

## 2026-12-15 — Tropical shadow of (MIN) (Exp 45–46)
- VERIFIED: atom mass ≈ function of the shortest word length Lmin (corr −0.93…−0.96, n ≤ 14).
- VERIFIED: max Lmin_n = 2n+4 (n ≤ 9), 2n+5 (n = 10..14).
- VERIFIED: finite-memory covering game values v_m = 4, 3, 8/3, 5/2, 5/2, 2.4, 2.32 (m = 1..7), decreasing to 2
  like 2 + 2/m. This is the tropical analogue of λ_k < 2.
- New conjecture CONJ T (max Lmin_n = 2n + O(1)). Prop 25's critical window is empty in practice; the S_λ minimizers
  have Lmin ≈ 2.4n. Details: syracuse_tilt.md §8.
- PROVED (exact integer certificate, Exp 47): max Lmin_n ≤ (44/19) n + C. A potential V with F^19 V ≤ V + 44 for
  the m = 7 covering game. Lower bound (counting): ≥ 1.642n. Data: 2n + 5. Worst atoms all start with the 3-adic
  digits 1222… (near −2), then scatter: there is no single extremal 3-adic point.
- RETRACTED (same day): CONJ T (max Lmin_n = 2n + O(1)) downgraded to UNDECIDED/doubtful. Lmin_n(1) = 2n only for
  n ≤ 21 (trivial cycle), then falls via record orbits: −11 at n = 39 (z = 31), −13 at n = 55. The true rate lies in
  [1.642, 44/19]; the random-covering value 1.642 is a live candidate.
- 2026-12-15 (later). **Covering rate = Lagarias–Weiss branching model.**
  - Fibre.key holds over all of ℤ, so Lmin_n(r) = cheapest backward integer chain from any representative of r.
    VERIFIED: 694 residues × 3 reps, 0 mismatches.
  - η*/((η*−α) ln 2) = 41.6776477 = LW γ (SOURCED, garbled abstract). So η* is LW's constant; not new.
  - Exp 48 (exact distribution, n ≤ 15):
    - mean slope 1.75, fits η* + 1.6/n;
    - upper tail doubly exponential (log-ratios 1.06, 1.82, 3.49, 6.94);
    - max − median = O(log n).
    - New CONJ M: max Lmin_n = η* n + O(log n). SPECULATION.
  - Exp 49 (sparse game): certificates improve with m: 2.25 (m=8), 2.222, 2.2, 2.167, **2.1447 = 163/76 (m=12)**.
    Prop 28′ PROVED. Lean `TropicalCert.bound` compiled (standard axioms).
  - Cor 28″: every x>0, 3∤x has an n-odd-step predecessor ≤ C x 1.474^n. Novelty unknown.
- 2026-12-15 (later still).
  - Exp 50 block games: best certificate **175/82 = 2.1341** at (m, j) = (12, 2) (PROVED, exact check).
    Memory beats lookahead.
  - Lemma 30 (child ladder c → 4c+1, every third rung dead): LEAN `Ladder.lean`.
  - Obs 31: the covering recursion is a tropical iteration of a 3-adic Zech log Z(k) = dlog₂ k + (1-Lipschitz).
    The only chaotic piece is k ↦ dlog₂ k, which is the target for Jacobi-sum decorrelation. See ideas I18.
- 2026-12-15 (review response). Exp 51: the counting (sum-min) game at memory m reproduces the KL λ_{m+1} exactly
  (m = 2..8). So "counting block game at κ ≈ 0.47" = Krasikov–Lagarias LP = Exp 11; frontier 0.872 (k = 14),
  0.895 (k = 17, msharpe248). Not a new route. A fresh audit of TropicalCert vs Prop 28′/28‴ claims has been
  requested (pending).
- 2026-12-15 (audit). A fresh independent audit of Prop 28′/28‴ found no mathematical error, but the label overstated
  how it was checked: Lean covers only the abstract iteration lemma.
  - Fixes (e52):
    - step inequalities U_n ≤ F(U_{n−1}) and U_n ≤ G(U_{n−j}) checked against exact Lmin tables
      (m = 3..6, n ≤ 13): 0 failures;
    - sentinel-never-selected asserts;
    - certificates archived in `experiments/certs/prop28_certificates.npz`.
  - Relabelled "PROVED, computer-assisted". The `TropicalCert.lean` header is corrected.
- 2026-12-15 (lit + Exp 53).
  - Exp 53: block counting game loses to pure memory (KL) at equal depth.
  - Literature (SOURCED, unrefereed):
    - Tavares arXiv 2608.27617 reduces Wirsching's density program to (⋆3) (claims Conj 1, restricted Conj 3);
    - Mazur 2026 claims x^0.90 via the level-18 KL LP, Lean-formalized (secondhand; not checked).
  - Next: relate (⋆3) ↔ (MIN) precisely.
- 2026-12-15 (⋆3 test, Exp 54).
  - (⋆3) (Wirsching via Tavares) = UNIF₀(κ = 1/2) of Thm 19 on a √ℓ-window. It implies MIN at q = 1/2 and also a
    covering rate ≤ 2 (max Lmin ≤ 2n − δ√n).
  - VERIFIED: (⋆3) fails for every ℓ ≤ 13 (empty central fibres), so ℓ₀ ≥ 16.
  - Fixed-offset slice minima decline ~×0.87 per level (n ≤ 12). Pre-asymptotic: undecided.
- 2026-12-15 (Exp 55).
  - The covering game in Zech form (gather by Z(t) = dlog((4^t−1)/3), 6-rung window-min, max over the top digit) is
    identical elementwise to e49 and 12× cheaper.
  - New certificates: 17/8 (m=13), 19/9 (m=14), **90/43 = 2.0930 (m=15)**, PROVED computer-assisted.
  - Fitted law v_m ≈ η* + 1.745/√m (flat to ±0.012 for m = 8..15; SPECULATION): the game looks asymptotically tight,
    and rate < 2 needs m ≈ 24–32.
- 2026-12-15 (LIT). Mazur (Sept 2026, ProofAtlas) claims, Lean-formalized with standard axioms (reported):
  (A) positive density of n < X reaching 1 within 10.46 ln n steps;
  (B) positive lower density of the predecessors of every a with 3 ∤ a.
  Unreviewed, no independent replay. If true, it supersedes the exponent race (KL/0.90) and Wirsching's goal.
  Statement-level read only. Deep audit pending the user's OK. See syracuse_tilt.md §15.
- 2026-12-15 (Exp 56).
  - Exact eigenvalues of the Zech game for m ≤ 16. **New bound 27/13 = 2.0769 (m = 16)**, PROVED computer-assisted.
  - Out-of-sample: η* + b/√m predicted v₁₆ to 0.0005; the 1/m model misses by 0.009. So the 1/√m law with limit η*
    is now INFERENCE.
  - The reviewer's closed form b = σ*√(2/ln2) = 1.7437 is consistent but not pinned down (SPECULATION).
- 2026-12-15 (Exp 57, 5x+1).
  - The covering game generalized to p = 5 and validated (p = 3 identical; p = 5 brute-force step test passes).
  - The closed form b = σ*√(2/ln2) predicts 3.047 at p = 5, but the data give ≈ 3.8. **REFUTED** (the p = 3 match
    was a coincidence).
  - The anchored √m law is the worst predictor at p = 5. Downgraded to a p = 3 empirical fit.
  - Fixed: 81/39 → 27/13 everywhere.
- 2026-12-15 (audit steps 1–2, no build).
  - AxiomMath/CollatzPosDens (Kenny Lau / AxiomProver; refines Mazur): no unsafe keywords and no native_decide.
  - The human challenge file states positive lower density of the predecessors of every t with 3 ∤ t
    (c = 2^{−2^{2^163}}), with no vacuous hypotheses.
  - The comparator enforces the exact types and the standard axioms, and cross-checks with nanoda.
  - CLEAN at statement level. The build is pending the user's OK.
- 2026-12-16 (step back). Reflection recorded as ideas I19.
  - Corrected Obs 31: dlog is 3-adically analytic; the difficulty is the coupling of the 3-adic structure with the
    archimedean cost.
  - New (PROVED, short):
    - MIN ⇔ ν_q ≥ c·Haar;
    - minimum principle: lsc + superharmonic + dense children ⇒ positivity, so MIN is purely regularity from below.
  - VERIFIED: f_n(−2) = 2[f_n(−1) − 1.5 f_{n−1}(−1)]. The point −2 is thin but not thinning; the true minima wander.
- 2026-12-16 (Exp 58, CoverCert). **Kernel-checked covering bound 11/5 (Thm 32, LEAN).**
  - `CoverCert.lean` (core Lean 4.35, no Mathlib):
    - generic soundness `cover` (any certificate ⇒ all depths);
    - `Good.lift` (v_{m+1} ≤ v_m);
    - instances m = 6, 8, 10 by sliced `decide +kernel`.
  - `Cover10.main`: every x with 3 ∤ x has, at every depth n, a backward chain of cost ≤ 21 + 11⌊n/5⌋.
    Integer form: y ≤ 2²¹·x·1.532ⁿ.
  - Axioms: standard only. Controls:
    - `ctrl_*` match brute force;
    - a wrong certificate (c = 11) is rejected at the wrap phase.
  - The §11 audit gap (operator hypotheses assumed in `TropicalCert`) is closed for rates down to 11/5.
- 2026-12-16 (infra).
  - The user's PC was hit by an uncapped local compile (21.7 GB). Since then:
    - every local heavy run goes through `run_capped.ps1` (Windows Job Object: memory and CPU cap, kill on close);
    - all Lean runs on the retrobot server (`ssh kamator-prod`) inside a systemd cgroup scope (`remote_lean.sh`:
      MemoryMax 2.5 GB, no swap, 1 core, nice 19). An OOM kill was tested and stays confined to the job.
  - m = 6 + 8 + 10 on the server: 2785 s, 1.94 GB peak.
  - **Side effect, caught and fixed.**
    - The 2.6 GB toolchain pushed the server disk 74% → 81%.
    - The hourly retrobot disk-trim (line 75%) then deleted about 3 GB of CI checkouts and Go/npm caches. These
      are caches by design, so nothing was lost; CI re-clones.
    - The toolchain was pruned to 622 MB (core-only: Init + `lean`, `leanexport`, `nanoda`, `leanchecker`), and
      smoke-tested. Disk now 67%.
    - Residual: if the CI caches regrow, the box can cross 75% again (it was at 74% before). This is the user's
      call.
- 2026-12-16 (second kernel). nanoda 0.4.19 (independent Rust kernel), via `remote_second_kernel.sh`.
  - **m = 6 PASS**: 2096 declarations, standard axioms only (others are a hard error), and the statements are
    printed back.
  - Negative controls, all rejected for the right reason:
    - T0: axiom gate;
    - T1: statement swap, rejected by the type checker;
    - T2: one table entry corrupted, `def_eq` fails after evaluation.
    - A first T1 failed in the parser (forward reference). That was the wrong reason, so it was replaced.
  - m = 8, 10: running.
- 2026-12-16 (Exp 59, `e59_cert_compress.py`; the first test from I20, about 1 min under a 2 GB local cap). Can the exact
  certificates V (m = 6, 8, 10) be compressed?
  - VERIFIED, rigid phase structure: V_{j+1}(s) − V_j(s) ∈ {2, 3} for every state and phase. So per state exactly
    c − 2p threes occur in a period (m = 10: one 3 in 5 steps). This is integer max-plus rounding; INFERENCE: not new.
  - VERIFIED, no digit truncation: R² of V explained by the lowest d digits rises slowly (m = 10: 0.07, 0.38, 0.54,
    …, 0.95, 1). The top digit still carries 9.4%, 6.2%, 5.0% of the variance at m = 6, 8, 10 (≈ 0.5/m).
    Flipping the top digit changes V by 0/1/2 (m = 10: 51%/47%/1.5%).
  - VERIFIED, not a local additive potential (least squares over windows of w adjacent digits):
    - s-digits, w = 4: R² 0.88 → 0.77 → 0.71 (m = 6, 8, 10), max residual up to 4.1, 38% rounded-exact;
    - Zech coordinates are worse: R² ≤ 0.49, falling to 0.40.
  - **Fit quality falls with m at fixed w.**
  - INFERENCE: the simplest route to a parametric certificate (I20) is closed. If a compressed certificate exists,
    it is tropical (min/max of a few additive pieces), not additive. SPECULATION whether one exists.
- 2026-12-16 (infra, owner's decision). The server's disk-trim pressure line was raised 75% → 78% (option b): one
  commented line `HIGH_PCT=78` appended to `/etc/retrobot/archive.env`, the host's non-secret tunables file, which
  install.sh never overwrites.
  - Verified: append-only (original bytes unchanged), and systemd parses HIGH_PCT=78. The 88% alert line is unchanged.
  - Context: the 75% line came from the 2026-12-05 disk-full incident (Loki lost logs). This change gives up about
    1 GB of that margin.
- 2026-12-16 (second kernel, done). **nanoda PASS on the full CoverCert file (m = 6 + 8 + 10).**
  - 2574 declarations, no errors, standard three axioms only (any other axiom is a hard error). The printed
    statements match the source.
  - Costs: Lean compile 2822 s with a 2.10 GB peak, nanoda 4427 s with a 1.30 GB peak, both inside the 2.5 GB cgroup.
  - Thm 32 (rate 11/5) is now checked by two independent kernels. The tamper controls (axiom gate, statement swap,
    corrupted table entry) show that this nanoda check is not vacuous.
- 2026-12-16 (Exp 60, `e60_density_bridge.py`, seconds under a 2 GB local cap). Does the density side control
  covering? Candidate certificate V_β = −(1/β) log Z_β, where Z_β is the Perron vector of the tilted transfer
  operator with the adversary's digit AVERAGED (the KL / stationary-density object).
  - VERIFIED: L_β^m has rank one (it converges in exactly m steps). ρ(β) = (1/3) Σ_{a≤12} e^{−βa}, and the averaged
    rate −log ρ/β peaks at 1.640 ≈ η*. So the density side reproduces the counting floor, as expected.
  - VERIFIED: as covering certificates they fail. Best certified one-step rate: 3.04 (m = 6) and 3.11 (m = 8),
    against v_m = 2.40 and 2.25. The rate tends to 4.0 as β → ∞, and the gap grows with m.
  - Fair comparison: a real one-step potential achieving v_m exists (Krasnoselskii–Mann reaches 2.4000 and 2.2500
    exactly).
  - INFERENCE: the covering rate is set by the adversary's worst-case digit (L∞), not by densities (averages over
    digits). Densities give η*; worst-case play gives v_m. Their gap is the adversary's power.
  - Together with Exp 59, the cheap structural routes are closed: brute force tops out near 13/6; the certificate is
    neither additive nor a soft-min of the density. A proof of v_m < 2 needs a genuinely game-theoretic idea.

## 2026-12-16 — Wording corrections after external review

- **Item 1 (T32) overstated in the chat summary.** It is a *reachability* bound: one ancestor y ≤ 2²¹·x·1.532ⁿ at every
  depth. It counts nothing, so it says nothing about thinness. Thinness is MIN. Added a scope note to `covering_note.md`.
- **Item 5 (T3) overstated in the chat summary.** Correct form: no single finite KL level reaches exponent 1. If λ_k → 2
  (the KL conjecture), every exponent 1 − ε is reached at some finite k. ROADMAP T3 row made explicit.
- **1.414 → 1.406** in `syracuse_tilt.md` Prop 28⁵ (2^{27/13}/3 = 1.4064).
- **1.532 vs 1.406** explained in `covering_note.md`: Lean-checked m = 10 vs Python-checked m = 16.

## 2026-12-16 — Literature check (agent read AL03, AL-I, AL-II, KL03, Wirsching preprint)

| Item | Closest prior work | Verdict |
|---|---|---|
| Covering rate (T32 11/5, Prop 28⁵ 27/13) | **Applegate–Lagarias 2003** (Math. Comp. 72), Thm 3.1(i)+4.1: certificate for ρ = 14/29 ⇒ rate **29/14 = 2.0714**, better than our 27/13 | **PARTIALLY KNOWN.** Rate known and beaten. Ours: formal verification (Lean + nanoda), explicit constant |
| Floor η* and game values v_m | AL03 §5: η* as *heuristic* limit of the method; AL-I §2: worst-case max-weight mw_k(a) | Counting floor (rigorous), exact v_m m = 2..16, √m law: **LIKELY NEW** |
| T3: λ_k < 2 for each k | KL03 §6 (λ_k ≤ λ_{k+1}, λ_11 = 1.79223; strict increase open); AL-II §4 | **LIKELY NEW** (modest) |
| Thm 13 / MIN reduction | Wirsching, "On positive predecessor density" (uniform 3-adic lower bound ⇒ density), LNM 1681 | **PARTIALLY KNOWN** (direction in Wirsching's program; KL-equivalence not found) |

- I personally checked the AL03 text (Def 3.2, Thm 3.1, Thm 4.1, table row 14/29, depth 60) and the ones-ratio ↔ cost
  translation (T-map: k T-steps = halvings, ones = odd steps). VERIFIED.
- Caveat: AL03 Thm 3.1(i) as stated gives infinitely many good nodes on one path, not every depth. The every-depth
  form is INFERENCE (bounded block depth ⇒ additive constant).
- Not read: Lagarias–Weiss 1992, LNM 1681 itself, the annotated bibliographies, arXiv 2608.27617 (2026, claims
  Wirsching Conj. 1 and 3; unverified, may matter for MIN).
- Formalizations: no peer-reviewed machine-checked backward-tree bound found (snippets only). INFERENCE: T32 as a
  formal verification looks new.
- **Consequence:** an arXiv note must lead with (i) formal verification, (ii) exact game values + rigorous floor,
  (iii) T3, (iv) the MIN reduction, citing AL03 / AL-I / AL-II / KL03 / Wirsching. No rate-record claim.

## 2026-12-16 — Tavares 2026 (arXiv 2608.27617) read (agent; HTML, §§7–9 only in summary)

- Proves Wirsching Conj. 1 as an implication ((⋆2) ⇒ (⋆1), elementary, looks sound) and Conj. 3 (asymptotic of φ on
  Wirsching's restricted class, limit e^{H(0)} ≈ 0.53412, interval-arithmetic certificate). (⋆4) proved directly.
- **Conj. 2 ((⋆4) ⇒ (⋆3)) open.** (⋆3) is a residue-level uniform lower bound over Z₃^×: the same wall as MIN.
  Positive density is only conditional (Cor 4.4). SOURCED (partial read).
- Consequence: does not supersede MIN; corroborates that MIN/(⋆3) is the single bottleneck. Cite it.
- Drafted `arxiv_outline.md` (no rate-record claim; lead with formal verification + exact v_m + T3 + MIN reduction).

## 2026-12-17 — Step back + Exp 61: adaptive potential certificates; shared-digit lemma

**Shared-digit lemma (PROVED, elementary; VERIFIED 7983 random cases, 0 violations).** Shifting digit k of x by d
leaves every depth-j ancestor's residue mod 3^{k−j} unchanged and shifts its digit k−j by (−1)^{A}·d (A = path cost).
So the backward tree is a branching walk in a time-inhomogeneous environment (generation j reads x's digit j+1).
Dictionary covering / MIN / Tao / Lagarias–Weiss in `ideas.md` I21.

**Applegate–Lagarias certificate, read closely (SOURCED, AL03 Table 3 + §4).**
- 29/14 needs 350,688,758 prefix-code cells (max-weight 29, depth 60). A literal Lean `decide` check is ~6000× our
  m = 10 run: infeasible.
- Their certificate = our Bellman inequality with **zero potential** (each block pays for itself, eq. (11)) on an
  **adaptive** partition. Ours = potential on a **uniform** partition.

**Exp 61 (`e61_adaptive_cert.py`, `e61_single.py`, `e61_multi.py`; capped 1.5 GB / 25% CPU).**
- Game on an adaptive partition (prefix code) with a potential. Validated: uniform depth m = 2..8 reproduces
  v_m exactly (3, 8/3, 5/2, 5/2, 12/5, 44/19, 9/4). VERIFIED.
- Bottom-up greedy refinement **fails**: it chases one 2-cycle to depth 185 at 5/2 (v_4 = v_5 = 5/2: the coarse bulk
  is itself critical). Killed.
- Top-down greedy merging with exact re-solve (sound: each accepted partition has exact value ≤ v_m):

| rate | uniform leaves | adaptive leaves | AL03 cells at nearest ρ |
|---|---|---|---|
| 12/5 (m=6) | 486 | **70** | 1,522–2,404 |
| 44/19 (m=7) | 1,458 | **232** | ≈ 10,646 |

- Only 3/162 (m=6) and 15/486 (m=7) sibling triples need the top digit. Rate gains come from a few hot cells.
- Hot cells: no small-rational location; apparent ± pairing is **not** a symmetry (V(r) ≠ V(−r), F does not commute
  with negation; VERIFIED negative).
- INFERENCE: potential ≈ 7× and adaptivity ≈ 6–7× fewer cells than AL03 at equal rate (≈ 46× at 44/19). The gain
  does not grow fast enough: 29/14 still extrapolates to ~10^7 cells, beyond `decide +kernel`. A formally verified
  record needs a verified checker or a theoretical certificate.
- Soundness for adaptive partitions is the same argument as Lean `cover` (player information ⊆ truth); not yet
  formalized. INFERENCE.

## 2026-12-17 (cont.) — Is the true tree MORE uniform than the random model? (Exp 61b, 62, 62b, 63; literature)

**Exp 61b (`e61_batch.py`, batched bisection, exact re-solve; capped).** Adaptive + potential certificates:
| rate | uniform | adaptive | AL03 nearest ρ | ×AL03 |
|---|---|---|---|---|
| 12/5 | 486 | 70 | ≈ 2,404 | 34 |
| 44/19 | 1,458 | 232 | ≈ 10,646 | 46 |
| 9/4 | 4,374 | **540** | 48,718 (ρ = 4/9) | **90** |
VERIFIED (each final partition re-solved exactly). The advantage over AL03 grows with m. m = 9, 10 running.

**Exp 62 / 62b (`e62_brw_vs_true.py`, `e62b_tail_compare.py`; exact both sides).** Decoupled model = Lagarias–Weiss
with the exact local rule (child_{a+2} = 4·child_a + 1 ⇒ child types cycle c0, c0+1, c0+2; fresh c0 per node).
- True Lmin_n over all units (e48) vs the decoupled BRW: the true mean is lower by ≈ 0.57 (constant in n); the true
  **upper tail is far lighter**: at the true max (n = 10, 12, 14) log10 P = −4.3/−5.1/−6.0 (true) vs −2.1/−2.4/−2.7
  (BRW). Independent roots would predict max = 2n + 7; truth 2n + 5. VERIFIED.
- So the shared digit does NOT give the adversary extra power; the correlations make the worst case milder.

**Exp 63 (`e63_mass_brw.py`; Laplace recursion + Chernoff).** Minimal mass over 2·3^{n−1} independent roots
(Chernoff estimate) vs true min of 3^n ν_n / 1.5 (Exp 41): n = 7: 0.0127 vs 0.0514; 10: 0.0068 vs 0.0406;
12: 0.0049 vs 0.0353; 14: 0.0039 vs 0.0313. Decay ≈ n^{−1.7} (model) vs n^{−0.7} (true). INFERENCE (Chernoff
underestimates the model's minimum; the widening ratio is the robust part).

**Literature (agent; SOURCED where read).** No theorem applies off the shelf.
- Open systems (Keller–Liverani, Demers–Young, Bunimovich–Yurchenko): uniform pointwise survival needs a spectral
  gap / cone for an EXPANDING map; our density operator sums over expanding images (wrong direction), and d_n(x) is
  a matched-scale local-limit statement. Demers–Young Ex. 6 (cone ⇒ P^N g bounded away from 0) would apply only
  after recoding as an expanding Markov map with a finite hole.
- BRW in time-inhomogeneous / random environment (Mallein 2015 variational speed + n^{1/3}; Huang–Liu quenched
  speed): need independent offspring given the environment; nothing adversarial or sign-dependent.
- Wirsching 2003 Thm 1: "quenched ≥ δ·annealed uniformly over Z_3^×" ⇒ positive density = MIN in counting form.
- No Collatz paper found using quenched/annealed language or the shared-digit structure.

**Exp 64 (`e64_u_control.py q N`; exact both sides).** Min-cost U-test for qx+1. q = 3 reproduces Exp 62b exactly.
q = 5: the true upper tail is also lighter than independent, but less: at the true max (n = 8) −5.49 vs −4.18
(1.3 orders) vs 2.7 orders for q = 3 (n = 12). So the min-cost half of U is generic to qx+1 ladders, not 3-specific.
The 5x+1 control was the wrong control for U (5x+1 fails on mass, not min-cost). VERIFIED.

**Exp 65 (`e65_toy_u.py`; true exact, independent model by Laplace + Chernoff).** The linear toy (Exp 31) has the
shared-digit structure but sign +1 on every branch (no 2^a). True min density / independent-roots minimum:
1.01, 1.00, 0.87, 0.64, 0.44, 0.28, 0.16, 0.098, 0.055, 0.030, 0.017, **0.0092** (n = 1..12): the toy is
exponentially THINNER than its random model. 3x+1 (sign (−1)^cost): true/independent 4×, 6×, 7×, **8×** (n = 7..14):
THICKER than random. VERIFIED numbers (Chernoff caveat on the independent side applies to both equally).
- **Conclusion (INFERENCE, strong).** The shared digit alone is not the danger; the sign is decisive. Uniform sign ⇒
  correlations aggregate ⇒ thin point (worse than random). Parity sign ⇒ correlations hedge ⇒ more uniform than
  random. This is the first mechanism we have that separates Collatz from the toy, and it points at a provable
  per-generation statement (see ideas.md I22).

**Exp 66 (`e66_signed_toy.py`; exact).** Breaking my own mechanism. Signed linear toy child = ((−1)^a y − a)/3
(sign pattern of Collatz, no multiplication by 2): **still exponentially thin** (min/mean ratio per level ≈ 0.55–0.63;
thin point near digits 111… = −1/2). Unsigned toy: 0.494 per level (thin point 0111…). VERIFIED.
- **Correction.** The sign alone does NOT explain Collatz's uniformity (I22's "sign hedging" retracted as the whole
  story). The remaining difference is multiplicative scrambling: Collatz siblings are y′ and 4y′ + 1 (not translates),
  descendants carry 2^{cost}·x with 2 a primitive root mod 3^k. Linear toys: descendants are translates of one fixed
  multiset, so one coset can be starved. INFERENCE: U for Collatz = a quenched (every-x) form of Tao's 3-adic mixing
  of powers of 2; this is our EQ target again, now with a sharp comparison principle and two controls.

**Exp 61b, m = 9 / 10 (background, capped).** m = 9: rate 20/9 with **1,180 leaves** (uniform 13,122; ×11.1), exact
re-check OK, 857 s. AL03 needs ρ ≥ 9/20 = 0.45 → 282,326 cells (Table 3, ρ = 19/42): **×239**. Compression factor vs
uniform by m = 6..9: 6.9, 6.3, 8.1, 11.1 (growing). m = 10 hit the 3000 s cap after its top level (13,260 leaves);
not rerun. VERIFIED.

## 2026-12-17 (cont.) — Minimal ingredient (Exp 67) + LEAN `LadderCycle.lean`

**Exp 67 (`e67_multiplier_family.py`; exact).** Family child = (m^a y − 1)/3, weights 2^{−a}, m ≡ 2 mod 3 (all have
the Collatz sign). m = 2 reproduces Exp 41 exactly (0.0514, 0.0406, 0.0353). min/mean over units mod 3^n:
- m = −1, 26, 8 (v₃(m²−1) = ∞, 3, 2): **0 from n = 2 on** (empty fibres).
- m = 2, 5, 11 (v₃(m²−1) = 1): positive, slow decay (step ratios → 0.9–0.97). VERIFIED.
- Mechanism (PROVED, LEAN below): siblings obey c_{a+2} = m²c_a + k, k = (m²−1)/3; mod 3 this adds k. If 3 ∤ k the
  ladder cycles all classes (one dead in three); if 3 ∣ k all siblings share a class, so some nodes have every child
  dead. For m = 2 the ladder c ↦ 4c+1 is a FULL cycle mod every 3^n (Hull–Dobell / LTE).
- Ingredient ladder now: full-cycle ladder (v₃(m²−1) = 1) is NECESSARY for non-empty fibres; not SUFFICIENT for
  thickness (the translation toys have full-cycle ladders c ↦ c − 1 and are exponentially thin). Collatz's ladder is
  multiplicative (×4), the toys' is a translation. INFERENCE: thickness needs the full cycle AND the multiplicative
  scrambling.

**LEAN `LadderCycle.lean`** (Mathlib, narrow imports; compiled locally under a 4 GB job cap, peak 3.47 GB; axioms
propext, Classical.choice, Quot.sound; no sorry):
- `ladder_gen`: m^a x − 1 = 3c, m² − 1 = 3k ⇒ m^{a+2} x − 1 = 3(m²c + k).
- `step_mod3`: (m²c + k) % 3 = (c + k) % 3.
- `closed_form`: 3·τ^i(c) + 1 = 4^i (3c + 1), τ c = 4c + 1.
- `cycle_iff`: 3^n ∣ τ^i c − c ↔ 3^n ∣ i (via Mathlib `padicValNat.pow_sub_pow`, LTE).
- `distinct`: τ^i c, i < 3^n, pairwise distinct mod 3^n (full cycle at every scale).
- Translation validated: 3000 random (n ≤ 6, i ≤ 800, c) cases of cycle_iff, 0 mismatches; dichotomy checked for
  m = −1, 26, 8 (1 class) and 2, 5, 11 (3 classes). VERIFIED.

## 2026-12-17 (cont. 2) — Archimedean traps (Exp 68/69) + LEAN `NoTrap.lean`

**Exp 68 (`e68_ladder_vs_offset.py`; exact densities to n = 14).** Family child = (m^a y − b_a)/3, weights 2^{−a}.
Varies ladder type (m = 2 multiplicative, m = ±1 translation) and offsets independently. min/mean, late step ratios:
- collatz (2, b=1): 0.0313 at n=14, ratios 0.94–0.97; poly fit s = −0.76.
- mult+rnd (2, random 3-adic units): 6.8e-4, ratios 0.91–0.93. trans+rnd (1, random 3-adic units): 3.7e-5, ratios ~0.9.
- lin toy (1, b=a): r = 0.4940 exactly (rms 0); sign toy (−1, b=a): 0.55/0.62 alternating.
- **RETRACTION of last entry's INFERENCE**: a multiplicative ladder is NOT what separates Collatz from the toys.
  A translation ladder with random offsets looks Collatz-like at n ≤ 14.

**Exp 69 (`e69_finite_trap.py`).** Mechanism found. For x = p/q (3 ∤ q) the children keep denominator q. If |m| = 1
the branches contract in R, so every rational has a FINITE backward closure; the density there obeys a finite
nonnegative matrix exactly, so D_n(x) ~ rate^n with rate = growth of (3/Σw)·M. Predicted vs observed (Exp 68):

| variant | predicted (finite trap) | observed | argmin (rational reconstruction mod 3^14) |
|---|---|---|---|
| lin toy (1, b=a) | 0.4940 | 0.4940 | −3/2, closure 23 points, rate 0.4940 |
| sign toy (−1, b=a) | 0.5845 | 0.587 (geo. mean) | 17/2, closure 33, rate 0.5845 |
| trans+small (1, b ≤ 29 random) | 0.3524 | 0.3518 | 2, closure 16, rate 0.3524 |
| sign+small (−1, b ≤ 29) | 0.7538 | 0.752 (noisy) | not yet the trap at n=14 (generic) |
| mult+small (2, b ≤ 28) | no finite closure | ratios → 0.93, s = −1.0 | generic (661/1360, infinite closure) |
| collatz | no finite closure | s = −0.76 | generic (−1295/202, infinite closure) |

VERIFIED (exact densities + exact closures). Exponential thinness of every toy = a finite archimedean trap at a small
rational. trans+rnd (offsets up to 3^14) is predicted to turn exponential once n ≫ 14 (traps of size ~3^14): INFERENCE.

**LEAN `NoTrap.lean`** (narrow imports; 4 GB cap, peak 3.30 GB; axioms propext, Classical.choice, Quot.sound; no sorry):
- `toy_closure_bounded`: |s| = 1, |p| ≤ R, |bq| ≤ 2R, s p − b q = 3c ⇒ |c| ≤ R (toy closures are finite).
- `no_finite_trap`: for Collatz (2^a p − q = 3c, 3 ∤ q) no nonempty finite set of unit numerators is closed under the
  live branches. Proof: take max |p|; valid branches recur with period 2; ladder c ↦ 4c+q is never ≡ 0 twice in a row;
  a branch with 2^a > 3|p| + |q| gives a live child with |c| > |p|.
- Helpers `valid_step`, `valid_far`, `valid_start`, `ladder_next`, `live_one`, `grow`.
- Translation validated (`e69b_notrap_validate.py`): 20000 random toy_closure_bounded cases, 0 violations; 300 random
  Collatz live closures all exceed 5000 points; 20000 random proof witnesses valid, live, larger. VERIFIED.

**Meaning (INFERENCE).** Thinness in every toy we built is an archimedean phenomenon: the backward branches contract
in R, so small rationals are trapped and the 3-adic density there decays at a finite-matrix rate. Collatz cannot be
thin this way (LEAN): its expanding branches (2^a/3 > 1, a ≥ 2) leave every finite set. This is a real-place /
3-adic-place interaction, not a property of the 3-adic ladder alone. The converse ("no finite trap ⇒ polynomial
thinness only") is open and is again MIN-strength; it is now a precise question: can an infinite-closure point be
exponentially thin?

**Break-it check (Q-TRAP, I23).** mult+lin (m = 2, b_a = a-th non-multiple of 3; infinite closures) to n = 14: min
1.93e-5, late ratios 0.75, 0.93, 0.86; poly fit s = −3.0 (rms 0.125) beats exp r = 0.747 (rms 0.170). Support is
degenerate (only y ≡ 2 mod 3 alive). Not a clear counterexample; inconclusive at n = 14. VERIFIED numbers, no verdict.

## 2026-12-17 (cont. 3) — Temperature family (Exp 70), L² criticality (Exp 71) + LEAN `DiagL2.lean`

**Exp 70 (`e70_drift.py`; exact to n = 13).** Collatz branches, tilted weights w_a = θ^a (θ = 1/2 is Collatz/Tao;
θ → 0 is the covering game). min/mean at n = 13: θ = .15: 1.8e-9 (ratios ≤ 0.5 throughout, exp fit r = 0.36);
.25: 5.4e-6; .30: 7.5e-5; .35: 5.8e-4; .40: 3.0e-3; .45: 1.1e-2; .50: 3.3e-2; .60: 0.15. Exp fit beats poly for
θ ≤ .35, tie at .40, poly wins for θ ≥ .45. Argmins generic (no small rational). VERIFIED numbers.
- **Q-TRAP (I23) REFUTED (INFERENCE, strong):** θ = .15 is exponentially thin, yet NoTrap.lean rules out finite traps
  for every weighting. Weights, not only branches, decide thinness.
- Low-temperature check: rate ≈ 3(1−θ)θ^{ρ−1} with ρ ≈ 2.04 at θ = .15, near the covering rate (θ → 0 limit =
  covering game). INFERENCE.
- The "archimedean drift" threshold θ* = 0.369 is NOT a meaningful 3-adic invariant (densities mod 3^n see m only
  mod 3^n); dropped.

**Exp 71 (`e71_l2_critical.py`; exact to n = 13).** S_n = mean D_n² over units. Exact decomposition
S_n = A·S_{n−1} + OFF_n, A = 3(1−θ)/(1+θ), OFF_n = ladder cross-correlations ≥ 0. Measured diag/S_{n−1} = A to 4
decimals at every n and θ. VERIFIED.
- θ = .40/.45: S_n/S_{n−1} → A from above (1.307 vs 1.286; 1.170 vs 1.138) — exponential growth.
- **θ = 1/2 (Collatz): A = 1 exactly; increments S_n − S_{n−1} = 0.3103 … 0.3131 (n = 3..13), slowly rising —
  linear growth, S_13 = 4.85.** Collatz is exactly at the L² phase boundary.
- θ = .55/.60: bounded (increments shrink ×0.87/×0.74; limits ≈ 2.6/1.6).
- Mechanism: two backward paths choosing the same branch sequence collide; this costs Σp_a² = (1−θ)/(1+θ) per level
  against 1/3 for uniform, ratio 3(1−θ)/(1+θ) = 1 iff θ = 1/2. If the ladder cross terms were fully uncorrelated,
  OFF = 66/189 = 0.349; observed 0.31 (INFERENCE: mild negative correlation under the ×4^j ladder maps).

**LEAN `DiagL2.lean`** (4 GB cap, peak 3.31 GB; axioms propext, Classical.choice, Quot.sound; no sorry):
- `sum_sq_le_sq_sum`, `diag_domination`: Σ_x (Σ_{b valid} w_b D(f_b x))² ≥ (Σ w_b²)·Σ_y D(y)² when each branch is a
  bijection from its validity set (hypothesis hbij, summed form).
- `diag_factor`: normalization algebra gives exactly A(θ) = 3(1−θ)/(1+θ); `A_eq_one`: A(1/2) = 1;
  `A_gt_one_iff`: A > 1 ↔ θ < 1/2.
- Hence S_n ≥ A S_{n−1}: for θ < 1/2 the density is exponentially non-uniform in L² (PROVED modulo hbij), θ = 1/2 is
  the boundary.
- Validation (`e71b_diag_validate.py`): 3000 random diag_domination instances, 0 violations; hbij for Collatz branch
  maps (n ≤ 9, a ≤ 30): 240/240 bijective; diag_factor matches Exp 71. VERIFIED.

**Literature (quick search, 2026-12-17).** Tao 2019 notes Syrac(Z/3^n) is not uniform but mixes at fine scales; no
L² / second-moment criticality statement found. LIKELY NEW, unchecked against the full paper.

## 2026-12-18 — Mission "entropy phase diagram": Stage 0 + Stage 1 (LEAN) + literature (details: paper/phase_diagram.md)

- **Stage 0 (VERIFIED).** The brief's recursion X_k = 2^{−a_k}(3^{k−1} + X_{k−1}) is NOT Tao's Syrac: one index is flipped. Tao's mod-9 table [0, 8, 16, 0, 11, 4, 0, 2, 22]/63 is reproduced exactly by our law (Lemma 1.12) and not by X. The reference minima 0.2493 / 0.1924 / 0.2036 are the X-law. Canonical object = Tao's law. `e72_stage0_reconcile.py`.
- **Stage 1 (LEAN).**
  - `PhaseEdgesQ.lean`: `diag_domination_q`, `branch_sum` (bijectivity mod 3^n, previously the missing hypothesis), `geom_half_sq_finite`.
  - `PhaseEdgesSeries.lean`: Σ4^{−a} = 1/3, A₂(1/2) = 1.
  - `PhaseEdgesRenyi.lean`: Rényi thin-phase bound `renyi_min_bound`, `renyi_words`, self-contained `rpow_add_le'`.
  - All standard axioms, non-vacuity examples included. Peaks 3.3 / 3.74 / 4.07 GB under the 4 GB cap.
- **CORRECTION to LOG 2026-12-17 (cont. 3), "L² criticality LIKELY NEW".**
  - The θ = 1/2 facts are already in the literature: "not L²" is claimed by El Jaouhari (Zenodo 2026), and linear L² growth is found numerically by Pratiher (arXiv 1608.03600; his slope 0.47 = (3/2)·0.313, our slope).
  - What remains likely new: the θ-family, the A_q / Rényi criterion, the Lean proofs, and the criticality reading.

## 2026-12-18 (night) — Stage 2 done, end-to-end Lean on Tao's law

- **LEAN, end to end** (PhaseEdgesQ.lean): `syr` = Tao's law (Lemma 1.12 recursion), `syr_mass`, `syr_moment`, `syr_moment_iter` (Σ p_n^q ≥ (ΣP^q)^n). Standard axioms. Definition validated exactly against Tao's mod-9 table (`e76_syr_def_validate.py`).
- **Stage 2 (VERIFIED numerics, INFERENCE verdict).** Conjecture R is NOT REFUTED for q > 1 across p = 3, 5, 7.
  - The predicted thresholds H_q = log p are bracketed by two estimators with opposite finite-size biases (N·g crossing biased high; dα/dN sign change biased low).
  - The literal falsification rule, applied with the biased estimator only, flags q = 1.2/1.5; explained by the bias (critical α = N/(N+2.5), not 1).
  - Table in paper/phase_diagram.md.
- **Stage 1c numerics:** OFF_15 = 0.3139, extrapolated OFF_∞ ≈ 0.318 (uniform-D value 66/189 = 0.349).

## 2026-12-18 (night, cont.) — Stage 1c: closed form of OFF_n, a dichotomy theorem, least-atom data

- **Closed form (PROVED, paper; VERIFIED).**
  - At θ = 1/2 the ladder p_n(x) = ¼·p_n(4x) + r_n(x) gives **S_n − S_{n−1} = 3·Σ_{d≥1} 4^{−d}·Γ_{n−1}(d)**.
  - Here Γ_m(d) = E[D_m·D_m∘T_d] and T_d y = 4^d·y + (4^d − 1)/3, a Haar-preserving isometry of Z_3.
  - General θ: S_n = A₂·[S_{n−1} + 3·Σ_d θ^{2d}·Γ_{n−1}(d)].
  - Checked to 1e−15 at θ = 1/2 (n ≤ 12) and at θ = 0.4 and 0.6 (n ≤ 9): `e77_off_decomposition.py`, `e77b_theta_identity.py`.
- **LEAN core** (`LadderL2.lean`, standard axioms): `ladder_sq`, (1−c²)Σp² = Σr² + 2cΣ(p∘σ)r for any bijection σ; and `ladder_sq_ge`.
- **Dichotomy theorem (PROVED, paper; measure-theory steps SOURCED, not Lean).** At θ = 1/2:
  1. S_n → ∞ **unconditionally**.
  2. If μ = Syrac(Z_3) is not singular with respect to Haar, then liminf OFF_n > 0, so S_n grows at least linearly.
  - Proof: singular case by martingale differentiation plus Fatou; otherwise Fatou on Γ_m(d) ≥ (4/9)·∫ f·f∘T_d, with T_{3^v} → id for positivity.
  - Compared with El Jaouhari: he needs a least atom ℓ > 0. We need only non-singularity, which is strictly weaker. LIKELY NEW as a route; the q = 2 conclusion itself is claimed there.
- **Least atom (VERIFIED numerics, `e78_min_density.py`, n ≤ 15).**
  - min D_n falls about ×0.94 per level, to 0.0294 at n = 15.
  - The share of units with D < 0.05 is rising.
  - The argmin wanders 3-adically.
  - So ℓ ≤ 0.044 and still decreasing: ℓ > 0 is unsupported, though not refuted (INFERENCE).
- **Side observations.**
  - D_n(−1) = (3/2)^n·const exactly.
  - D_n(1), the trivial cycle's 3-adic point, drifts down from 0.76 to 0.31, limit undecided.
  - Γ_m(d) converges for each fixed d (Γ(1) ≈ 0.3225, Γ(2) ≈ 0.2103, Γ(3) ≈ 0.5498).
- **Open, and the natural next target.**
  - Upper bound S_n ≤ C·n. It would follow from Γ_m(d) ≤ C·(1 + v₃(d)) uniformly in m.
  - Absolute continuity of μ: the q < 2 half.
- **Pure type (PROVED, paper).**
  - μ_s is again stationary, since the 3-adic similarities ψ_a preserve the Lebesgue decomposition.
  - The stationary law is unique, so μ is purely a.c. or purely singular.
  - So the dichotomy reads: μ singular, or (a.c. and S_n ≥ c·n).
- **Kakutani/Hellinger test, `e79_hellinger.py` (n ≤ 14, θ = 0.35, 0.45, 0.5, 0.6).** H_n = E_units[√D_n] is nonincreasing, with limit 0 iff μ is singular.
  - **θ = ½:** H_n ≈ 0.815 + 0.38/n. Richardson estimates 0.81521 → 0.81512 are stable, so μ is **absolutely continuous** (INFERENCE).
  - **θ = 0.35:** the same estimator falls steadily (singular, as proved).
  - **θ = 0.6:** fast geometric convergence to 0.9415.
  - **θ = 0.45:** slowly falling, undecided.
  - **Singular side PROVED:** for θ < θ₁ = 0.3909, the Lean `renyi_words` bound gives H_n(s) ≤ C·A_s^n → 0.
- **Net picture at θ = ½.** μ looks a.c. numerically. Then the dichotomy gives linear L² growth, with no least-atom hypothesis.
  - Open: a.c. for θ > θ₁, the 3-adic analogue of the Bernoulli-convolution problem.
  - Open: S_n ≤ C·n.
- **Literature: Tao's blog post "Equidistribution of Syracuse random variables and density of Collatz preimages" (2020-01-25)** (SOURCED via a WebFetch agent; re-check the quotes before citing).
  - Tao's least atom c_n = inf_{3∤b} P(Syrac(Z/3^n) = b) equals our min D_n / (2·3^{n−1}). c₂ = 2/63 matches our 0.1905.
  - **Conjecture β = 1**, i.e. c_n = 3^{−n+o(n)}, i.e. min D_n = 3^{o(n)}. Tao: "I cannot prove this."
    - Under β = 1, Prop. 3 gives #{N ≤ x : N reaches 1} ≫ x^{1−o(1)}.
    - Proved there: supermultiplicativity c_{n₁+n₂−1} ≥ c_{n₁}·c_{n₂}, hence β ≤ 1.283 (n = 10).
  - El Jaouhari's ℓ > 0 is the much stronger "min D_n ≥ const". Our min D_n data (still decreasing, ratio per level rising toward 1) is consistent with β = 1 and is silent on ℓ.
  - A blog commenter reports c₁₉ ≈ 3.42e−11, i.e. min D₁₉ ≈ 0.0265 (unverified). Against our 0.0294 at n = 15, that is a ratio of about 0.974 per level, so the decay is slowing.
  - With Tao's Lemma 2, our n = 15 value gives β ≤ 1 + (log 2 − log min D₁₅)/(14·log 3) = **1.2743**: a small improvement on 1.283. VERIFIED in float64, not interval-certified.
  - **Absolute continuity of Syrac(Z_3) is not stated** in the post or its comments, nor in the search hits. Our a.c. question appears open (INFERENCE from a quick search).
- **n = 16** (`e80_level16.py`, chunked, peak 1.07 GB).
  - S₁₆ = 5.789965, so OFF₁₆ = 0.3142.
  - H₁₆ = 0.838670. Richardson values 0.815116 → 0.815178 → 0.815355 (n = 14..16) now rise; local increment power 2.10. This strengthens the a.c. inference.
  - min D₁₆ = 0.028619 (×0.973 per level, slowing).
  - Tao-style bound **β ≤ 1.2577**.
- **LEAN: half ladder on Tao's law** (appended to `PhaseEdgesQ.lean`; standard axioms; peak 3.3 GB).
  - `syr_half_ladder`: if P a ≤ 2·P(a+1), then syr L P (n+1) (2x mod 3^{n+1}) ≤ 2·syr (L+1) P (n+1) x. Equivalently p_n(2x) ≤ 2·p_n(x), i.e. (×2)_*μ ≥ ½μ.
  - `syr_mono_L`: syr is monotone in the alphabet size.
  - Non-vacuity: the hypothesis holds for 2^{−a} and for Tao's P (P 0 = 0).
  - Validated by `e81_half_ladder_validate.py`: 0/1092 violations, tight (slack 0). The control P = 3^{−a} violates the hypothesis and gives 523/1092 violations.
  - Infinite-alphabet form (PROVED, paper): p(x) = ½·p(2x) + r¹(x), with r¹ the a = 1 branch. Iterated twice, this is the ¼-ladder behind the OFF_n formula.
- **Least-atom localization (PROVED, paper; uses LEAN `syr_half_ladder` and the fact that 2 generates (Z/3^m)^×, cf. `LadderCycle.lean`).**
  - For every depth-m cylinder C of units and every n ≥ m: **min D_n ≥ 4^{−3^{m−1}} · min_{x∈C} D_n(x)**.
  - Proof: some k < 2·3^{m−1} puts 2^k x in C; then iterate D(x) ≥ ½·D(2x).
  - Hence ℓ > 0 (El Jaouhari) iff D_n stays bounded below on one fixed cylinder. Likewise β = 1 (Tao) iff some fixed cylinder has min_C D_n = 3^{o(n)}.
  - The m = 1 case: the minima over the classes 1 and 2 mod 3 are within a factor 2 of each other.
  - Break-attempt: combining it with the a = 1 self-similarity at −1 (min_{C_m(−1)} D_n ≥ (3/2)^m·min D_{n−m}) gives only min D_n ≥ ρ^{n/m} with ρ = (3/2)^m·4^{−3^{m−1}} < 1, i.e. β ≤ 1.89. That is weaker than Tao's bound. Single-path (tropical) lower bounds are lossy: at the fixed point 1/13 the best path gives (3/16)^n, while the true D ≈ 0.1. The sum over paths is essential.

## 2026-12-18 (day) — Relaxed adversary game: certified β ≤ 1.0791; audit of the claimed Lean proof of β = 1

- **Relaxed game (PROVED, paper, elementary).**
  - Lemma: D_n(x) = 3Σ_a 2^{−a}·D_{n−1}(pre_a x), and pre_a x mod 3^k depends only on x mod 3^{k+1}.
  - Hence D_n(x) ≥ W_n(x mod 3^k), where W_{n+1}(r) = min over the 3 lifts of r of Σ_a 3·2^{−a}·W_n(child), and W_k = D_k.
  - Validated against the true densities with 0 violations for k = 4, n ≤ 12 (`e82b_relaxed_game_big.py validate`). Exact at n = k+1.
- **Certificates (VERIFIED, exact integer arithmetic, `e83_certify_beta.py`).**
  - An integer v > 0 with T_trunc v ≥ (P/Q)·v (36 letters, a valid truncation since all terms are ≥ 0) gives c_n ≥ C·(P/Q)^n·3^{−n}.
  - Results: β ≤ 1.23614 (k = 4), 1.16912 (k = 6), 1.12173 (k = 8), 1.09738 (k = 10), 1.08723 (k = 11), **1.07910 (k = 12)**.
  - This improves Tao's posted 1.2830 (n = 10) and the 1.163 implied by a commenter's c₁₉.
  - Not yet Lean-checked. The certificate check is a finite integer computation, so it is Lean-able in principle.
- **Observed law (SPECULATION):** k·(1 − ρ_k) = 1.0006, 1.016, 1.015, 1.005, 0.999 for k = 8..12, i.e. ρ_k ≈ 1 − 1/k. That suggests ρ_k → 1, hence β = 1, but it is not proved.
- **Literature (SOURCED via WebFetch agent, comments feed read verbatim).**
  - Tao (post body): "In principle, one could then improve the Krasikov-Lagarias result γ = 0.84 by getting a sufficiently good upper bound on β."
  - A "f(β)" with f(β) → 1 as β → 1 is mentioned but no formula is given. A candidate γ = (log 4 − β log 3)/log(4/3) was NOT found verbatim; it came from an agent summary and is unverified.
  - Tao, 27 Jan 2020: "it doesn't look like brute force by itself is going to lead to any computationally feasible improvement of the Krasikov-Lagarias exponent."
  - **kronpost, 14 Oct 2026** (no reply from Tao): "we prove your conjectured minimum-atom exponent β = 1 … 3^n c_n decreases to a positive limit ℓ", with a paper and a Lean formalization.
- **Audit of github.com/neljaouh/uniform-syracuse-atoms-lean** (commit e4a195f, 2026-11-11). Read-only clone in sources/eljaouhari_audit; NOT built.
  - Definitions faithful: `syracuseLaw` is Tao's law (letters Geom(½) on a ≥ 1; X = (3Y+1)/2^a mod 3^{n+1}).
  - `MainTheoremA` = uniform atom floor ∃c > 0 ∀n ∀ unit r, c/3^n ≤ P(r); normalized minimum antitone → ℓ ∈ (0, 3/2]; minimum exponent → 1. That is β = 1 and ℓ > 0.
  - `MainTheoremB` = μ ≪ Haar_units ≪ μ, with ess inf density = (2/3)ℓ. That is a.c., our open question.
  - No sorry/axiom/native_decide. The checker enforces {propext, Classical.choice, Quot.sound}. All 413 run_cmd blocks only inspect the environment; no OS, file or network IO found.
  - Proof architecture: `atom_floor` = `paper_thm_construction` (a cylinder with a uniform density floor) + `uniform_density_of_positive_cylinder`.
    - The second is **exactly our least-atom localization lemma** (constant 3·2^{−2·3^q}·κ), found independently last night.
    - The depth is entirely in the positive-cylinder construction, which uses a formalization of Tao's fine-scale mixing (`Erdos1135`: 273 modules, ~108k lines; corrected 2026-12-18 — an earlier "~2300-file" count wrongly included the separate `conditioned-residue-laws` subproject).
  - **Status:** the claims are consistent with all our numerics: min D_n decreasing, a.c. via Hellinger ≈ 0.815, linear S_n. If the build passes, β = 1, ℓ > 0 and a.c. are machine-checked (unrefereed). That would supersede our β bound and settle our a.c. question. Building needs the user's OK: Mathlib pin 5450b53, Lean v4.30.0-rc2, ~750 MB source.
- **Reviewer notes (2026-12-18), adopted.**
  - (a) **Dropped:** the candidate threshold γ = (log 4 − β log 3)/log(4/3), i.e. "β ≈ 1.04 needed". It is not derived and not found verbatim, so no conclusion is to be drawn from it.
  - (b) Per its abstract (SOURCED via the reviewer, Zenodo), El Jaouhari's counting theorem gives N_a(x, (2/log(4/3))·log x + D_a·Ψ(x)) ≥ c₀·x / exp(C₀Ψ(x)) = x^{1−o(1)}. If the build passes, this supersedes Krasikov–Lagarias 0.84; our β work would then be independent corroboration only.
  - (c) The reduction lemma behind the β certificate must be checked independently (Lean), before any formalization of the certificate itself.
  - (d) "ρ_k ≈ 1 − 1/k" is a pattern, not evidence. Falsification test: run the same game for (2, 5) at θ = ½ (thin phase, β > 1 known), plus p = 3, θ = 0.35.
  - (e) Build checks: `#print axioms` on each main theorem directly, then nanoda/lean4checker. Confirm the mixing input is proved inside the closure, not carried as a hypothesis. Record failure type (environment vs kernel).
  - (f) Next research question: does the cylinder-floor argument extend to general θ, exactly when the Shannon surplus is positive (θ > 0.391)?
- **Build pass 1** (lake build CheckMainTheorems, capped 4 GB / 25% CPU): most of the 3836 jobs done. 8 modules failed, all **environment failures**: parallel processes hit the shared 4 GB cap ("INTERNAL PANIC: out of memory", mmap "failed to read file …olean", exit 0xC0000409). None is a kernel rejection or elaboration error in their proofs. The only other messages were linter-style `ring` hints inside successful modules. Pass 2 resumed with the same cap.
- **Build pass 3: PASSED** ("Build completed successfully (3836 jobs)", peak 2863 MB under the 4 GB cap). Passes 1–2 failed only for environment reasons (see above).
  - Their checker (CheckMainTheorems): ENDPOINT_OK for all 13 endpoints, each depending only on [propext, Classical.choice, Quot.sound]; MAIN_THEOREMS_OK.
  - **Our own audit** (`scratchpad/OurAudit.lean`, compiled inside their environment, peak 651 MB):
    - `#print axioms` run directly on main_theorem_A/B/C and main_quantitative_counting: standard three axioms only (VERIFIED).
    - `example : MainTheoremA := main_theorem_A` and likewise for B and C typecheck, so the theorems prove exactly the audited statements.
    - The definitions print as read: collatz, Reaches, predecessorCount, FloorAt.
    - Corollary compiled by us: ∀ε>0 ∃x₀ ∀x ≥ x₀, x^{1−ε} ≤ #{|m| ≤ x : m reaches 1} (`audit_reaches_one`).
  - **Mixing is proved, not assumed (VERIFIED by reading + axioms).** MixingBridge.paper_thm_mixing is derived from `Erdos1135.Tao.taoProp114FineScaleMixing`, a theorem (via Prop 1.17 polynomial decay) in a ~108k-line formalization of Tao's §6–7. The main theorem types are closed propositions, and the axiom check covers the whole closure.
- **Where θ = ½ enters (reviewer question (f)).** Read from the sources:
  - (i) The mixing input: Tao's Prop 1.14 is formalized only for Geom(½) (`letterLaw_eq_geom2PNat : letterLaw = geom2PNat := rfl`).
  - (ii) The selected blocks are centred at letter-sum 2b, the mean 1/(1−θ) at θ = ½, with a window of about b^{3/5}.
  - (iii) `letterLaw_next`: P(a+1) = P(a)/2, which is our half ladder.
  - (iv) Explicit constants: 2^{b₀+1} + 16^{b₀}, b₀ = 10⁶.
  - Items (ii)–(iv) are mechanical in θ. Item (i) is not.
- **Observation: Tao's Prop 1.14 already implies μ ≪ Haar at θ = ½.** PROVED (paper, short), given Tao's Prop 1.14 (SOURCED, Tao 2022, Forum Math. Pi; formalized in their repo).
  - Osc_{m,n} = Σ_Y |c_n(Y) − 3^{m−n} c_m(Y mod 3^m)| is, up to the factor 2/3, the L¹(Haar) distance between the level-n and level-m step densities.
  - Prop 1.14 bounds it by C_A m^{−A} for all n ≥ m, so the densities are L¹-Cauchy with a limit f.
  - Then μ(C) = ∫_C f for every cylinder, so μ = f·Haar.
  - Consequences:
    - Our "a.c. at θ = ½" question was already settled by Tao (2019/2022). The Hellinger/Kakutani numerics were evidence for a known corollary, not a new result.
    - With our dichotomy, S_n ≥ cn at θ = ½ holds unconditionally (given Tao).
    - The new content in El Jaouhari is the LOWER floor (Haar ≪ μ, ℓ > 0, β = 1).
- **Answer to (f) (INFERENCE).**
  - For θ < θ₁ = 0.3909, μ is singular (our Lean Rényi bound + Kakutani). So the θ-analogue of Prop 1.14 must FAIL there, since it would force a.c.
  - Hence the θ-dependence of the whole El Jaouhari argument sits in the mixing input. A θ-general cylinder floor needs a θ-general Prop 1.14, which can only hold for θ ≥ θ₁.
  - Whether Tao's §7 Fourier/renewal proof extends all the way down to the Shannon threshold is open (SPECULATION). His argument is not entropy-based, so it might cover only part of the thick phase.
  - Numerical check queued: `e86_oscillation_theta.py`, Osc_{m,n} across θ.
- **e86 (VERIFIED numerics, NOT a decisive test).** Osc_{m,n} for θ = 0.30, 0.35 (thin) and 0.45, 0.5, 0.6 (thick), n ≤ 13.
  - At m = 1, n = 9 → 11 → 13:
    - θ = 0.35: 1.354 → 1.409 → 1.457.
    - θ = 0.45: 0.982 → 1.016 → 1.040.
    - θ = 0.5: 0.803 → 0.822 → 0.835.
  - Thin θ drifts up faster (toward 2, as singularity requires), and all increments decelerate.
  - At n ≤ 13 the split between phases is one of degree, not kind. This is consistent with the inference above but does not test it. Hellinger (`e79`) remains the sharper diagnostic.
- **leanchecker** (ships with v4.30.0-rc2: re-runs every declaration of a module through the kernel from its imports; detects environment hacking; NOT an independent kernel).
  - Driver: `experiments/leanchecker_batches.ps1`, all 390 own modules, under run_capped 4 GB / 25%.
  - Batches of 4 modules hit the 4 GB cap (environment failure: "failed to read file …olean", peak 4097 MB). Rerunning one module per call (~50 s each).
- **e84: falsification test of ρ_k ≈ 1 − 1/k (reviewer (d)). The pattern SURVIVED** (VERIFIED numerics; the pattern itself stays SPECULATION).
  - (2, 5), θ = ½, THIN (H = 1.386 < log 5): k(1−ρ_k) = 0.84, 1.68, 2.44, 2.88, 3.07, 3.39 for k = 1..6. It grows, and ρ_6 = 0.434 sits near the true per-level min decay (0.41–0.54).
  - (2, 3), θ = 0.35, THIN: k(1−ρ_k) = 2.12, 2.40, 2.44, 2.59 for k = 5..8. It grows.
  - (2, 5), θ = 0.7, THICK (H = 2.036 > log 5): k(1−ρ_k) = 1.08, 1.36, 1.27, 1.18, 1.14 for k = 2..6. It falls toward ≈ 1, as at (2, 3), θ = ½.
  - Reading: the 1/k law appears only in the thick phase, where β = 1 is expected, and fails where β > 1 is forced. So it is not an artifact of the method.
  - Small k only. The value of the constant (≈ 1) is unexplained.

## 2026-12-18 (afternoon) — Reviewer round 2: which law is verified; where Tao's L² step sits

- **Law cross-check (reviewer item 1; `e87_law_crosscheck.py`, VERIFIED exact).** The reviewer's independent code gave mean-1 least atoms 0.19–0.20 (n = 10–13, not monotone), about 6× ours. Checks:
  - (A) a verbatim transcription of El Jaouhari's Lean `syracuseLaw` (letters 2^{−a}, a ≥ 1; X' = 2^{−a}(3X+1) mod 3^{n+1}). Exact rationals; letters summed over the exact period 2·3^n of 2 mod 3^{n+1}.
  - (B) Tao's explicit formula Σ_j 3^j 2^{−(a₁+…+a_{j+1})} mod 3^n, exact DP.
  - (C) our production recursion (e78/e80/e86).
  - Results:
    - A = B exactly for n ≤ 4; |A − C| ≤ 4e−17 for n ≤ 6. All mass is on units.
    - Their normalizedMinimum 3^n·min = 1, 2/7, 0.16459, 0.14492, 0.10803, 0.09039 (n = 1..6): decreasing, as their Antitone theorem says.
    - Mean-1 min D_n = 0.0603 (n = 6) … 0.0334 (n = 13), consistent with Exp 41 (3^7·min = 0.0771 ⇒ mean-1 0.0514) and e80 (min D_16 = 0.0286).
  - **Conclusion:** our logs, Exp 41, e78–e86 and the verified theorem all concern the same law, Tao's Syrac. The reviewer's code computes something else.
  - Variants tried (mean-1 min at n = 13):
    - 2^{+a} convention: 0.0206;
    - letters a ≥ 0: 0.0090;
    - neither matches 0.19.
    - Reversed 3-powers Σ_j 3^{n−1−j} 2^{−S_{j+1}} (a "suffix" sum) gives 0.290 (n = 6) and 0.249 (n = 7). It is the only variant in the right range, a candidate (not confirmed; n ≥ 8 too costly for its joint state).
    - Also, the n = 2 value is 4/21 = 0.1905, close to 0.19. A code stuck at a fixed depth would also produce numbers like the reviewer's.
  - Exact reference atoms for debugging:
    - n = 1: {1: 1/3, 2: 2/3};
    - n = 2: {1: 8/63, 2: 16/63, 4: 11/63, 5: 4/63, 7: 2/63, 8: 22/63}.
- **Where Tao's proof of Prop 1.14 uses second moments (reviewer item 2). Read from the formalization (Erdos1135/Tao/Section6), SOURCED.**
  - §6 derives Prop 1.14 from Prop 1.17 (Fourier decay) through one L² step, `taoSection6FixedSliceOscillation_sq_le`:
    Osc_{m,n}(slice)² ≤ δ_tail² · 3^n · Σ_y h(y)², with the head L² cap Σ h² ≤ 2^{−l}.
  - h is the head submass restricted to a gate: fixed length k+1, exact letter-sum l, typicality. Corollary 6.3 makes the residue injective on the gate. Constraints in force: 20k ≤ 17n, k+1 ≤ m, 9n ≤ 10m.
  - So the second moment is a **collision bound on a typical set**, not the global L² norm of the Syracuse density. The cap holds because all gated words have the same probability 2^{−l}.
- **Consequence for the θ window (INFERENCE).**
  - For Geom(θ), P(word) still depends only on (length, sum). At typical l ≈ (k+1)/(1−θ) the gated collision is e^{−H(θ)(k+1)}, where H is the **Shannon** entropy per letter.
  - The §6 factor 3^n·e^{−H(θ)k} with head fraction c = k/n decays iff c·H(θ) > log 3. At θ = ½: 0.85 × log 4 = 1.178 > log 3 = 1.099 (Tao's slack).
  - As c → 1 the condition becomes H(θ) > log 3, i.e. θ > θ₁ = 0.391: the Shannon threshold, not θ = ½.
  - So the global-L² criticality at θ = ½ (A₂ = 3(1−θ)/(1+θ) = 1) does not appear to be an obstruction for Tao's §6. Tao's reduction is already entropy-based in the needed sense.
  - The real open input is the Geom(θ) version of Prop 1.17 (§7 renewal/Fourier argument), plus whether the §6 parameter constraints (tail length, m ≥ 0.9n, the Cor 6.3 typicality range) can be pushed to c → 1.
- **e85 (VERIFIED numerics): finest-scale Fourier decay is NOT phase-sensitive at n ≤ 12.**
  - M_n = max_{3∤ξ} |E e(ξX/3^n)| decays for every θ: 0.72 → 0.34 (θ = 0.25), 0.65 → 0.156 (0.35), 0.58 → 0.027 (0.5), 0.55 → 0.0044 (0.6).
  - Per-level ratio at n = 12: 0.97, 0.94, 0.91, 0.87, 0.83, 0.76 for θ = 0.25, 0.30, 0.35, 0.45, 0.5, 0.6. This is smooth in θ, with no visible break at θ₁ or at ½.
  - Reading (INFERENCE): a Prop 1.17-type decay plausibly holds in the thin phase too, where μ is singular. That is consistent only if the entropy condition enters through §6's collision step, which is what the formal proof shows.
- **Refined target (SPECULATION, well-posed):** for θ ∈ (θ₁, ½), prove μ_θ ≪ Haar by:
  - (i) Prop 1.17 for Geom(θ);
  - (ii) Tao's §6 with head fraction c > log 3 / H(θ).
  - No global L² control is needed. Step (i) is the hard part; step (ii) needs reading Cor 6.3's typicality constraints for θ.

## 2026-12-18 (evening) — New frame: Syracuse laws as 3-adic Bernoulli convolutions (`paper/adelic_view.md`)

- **Frame (PROVED, elementary).** Collatz on Z₂ × Z₃ is a skew product: the 2-adic Bernoulli shift drives a passive 3-adic fiber, and the integers are the diagonal. μ_θ is the stationary measure of the IFS φ_a(y) = 2^{−a}(3y+1) on Z₃ (contraction exactly 1/3, Geom(θ) weights): a 3-adic Bernoulli convolution, with θ₁ as its entropy = Lyapunov threshold.
- **No exact overlaps + exponential separation (PROVED, short; VERIFIED by brute force on 26,332 words, k ≤ 7, S ≤ 16).**
  - Distinct words of a given length have distinct offsets F(w).
  - |F(w) − F(w')|₃ > 3^{−k}2^{−(S+S')}, by the product formula.
  - In the real Bernoulli-convolution theory this is the hard hypothesis; here it is free.
- **e88 (VERIFIED numerics, n ≤ 13): entropy dimension ≈ min(1, H/log 3).** Aitken limits of the entropy increments: 0.626 / 0.747 / 0.868 at θ = 0.20 / 0.25 / 0.30 (predicted H = 0.6255 / 0.750 / 0.873); 1.096 at θ = ½ (log 3 = 1.099). Conjecture: the non-archimedean analogue of Hochman's theorem (SPECULATION, supported).
- **Tao §6 = Shmerkin-type split (INFERENCE).** The head fills the 3^n cells with its Shannon entropy, so the head fraction is log 3 / H(θ) (0.79 at θ = ½, within Tao's 0.85). The tail fraction is positive iff θ > θ₁.
- **Reduction (INFERENCE, to be proved).** Prop 1.17 for Geom(θ), plus the θ-version of §6, would give μ_θ ≪ Haar for all θ > θ₁. e85 suggests the Fourier input is θ-robust.
- **Next:** read Tao §7 for θ = ½ dependence; Lean the separation lemma; literature check running.
- **Tao §7 read for θ-dependence (SOURCED reading + INFERENCE; details in adelic_view.md §4).**
  - Pair grouping with uniform split given the pair-sum holds for every geometric θ (PROVED, one line).
  - The only tight θ-dependent constant found is the renewal centring margin 4/5 − log₂9/E[b] = 0.0075 at θ = ½ (E[b] = 4).
  - With the split constants 4/5 and 9/10 retuned, §7 needs only negative drift, θ > θ* = 0.369. That is below θ₁ = 0.391, so the binding threshold for a.c. would be the entropy threshold.
  - Conjecture (SPECULATION): sharp transition, μ_θ ≪ Haar iff θ > θ₁.
- **Literature check (SOURCED via search agent; see adelic_view.md §5b).**
  - The stationary-measure view is Tao's own (Remark 1.13). The S-adic/skew-product framing appears in Petojević–Tamura (Nov 2026). Hare–Vávra treat p-adic self-similar measures only with p-power multipliers.
  - Not found: the θ-family transition at H = log 3, a p-adic Hochman/Shmerkin theorem with unit multipliers, §6 as a Shmerkin split, the §7 drift threshold.
- **leanchecker replay of El Jaouhari's repo: PASSED, 390/390 modules, 0 failures** (VERIFIED). Ran 14:58–20:24 one module per call under run_capped 4 GB / 25% CPU, peak 591 MB. Log: `experiments/lean/eljaouhari_audit/leanchecker_390.txt`.
  - Every declaration of every module was re-checked by the kernel from its imports, so no environment hacking was detected.
  - This is the same kernel, not an independent one. nanoda was skipped as agreed with the reviewer.
  - Audit status: build ✓, own `#print axioms` ✓, statement faithfulness ✓, law cross-check ✓ (e87), mixing proved in-closure ✓, kernel replay ✓.

## 2026-12-18 (night) — Reviewer round 3

- **Separation lemma: LEAN** (`experiments/lean/Separation.lean`; core Lean v4.35.0, no Mathlib, standard axioms, 541 MB).
  - Results: `G_odd`, `offset_inj` (no exact overlaps), `G_lt`, `separation` (|F(w) − F(w')|₃ > 3^{−k}2^{−(S+S')}).
  - Encoding validated: G(reverse w)/2^S = F(w) exactly on 20,000 random words (VERIFIED). Non-vacuity checked with `decide` examples.
  - Why it matters (reviewer 4): the maps never depend on θ, so ruling out overlaps removes the Pisot-type obstruction for every θ at once.
- **Tao §7 second-moment check (reviewer 2; SOURCED reading).**
  - There is no Parseval, collision, normSq or sum of squares of the Syracuse law anywhere in Fourier/ or Renewal/.
  - The squares that do appear are Gaussian local-limit bounds for the letter random walk (fair-binomial "Pascal" tails exp(−r²/2m)) and Euclidean norms in the lattice. These are step-law moments, finite for all θ.
  - So §7 is not L²-based in the A₂ sense, and A₂ > 1 does not block extending it below ½. The θ = ½ specialisation is "fair binomial", which would need biased-binomial versions.
- **Thresholds clarified (reviewer 1).**
  - θ_dyn = 1 − log₃2 = 0.369: zero real Lyapunov exponent (mean letter = log₂3); orbits grow below it and shrink above it. A dynamical threshold.
  - θ₁ = 0.391: Shannon entropy = log 3. The measure-theoretic threshold.
  - The law is singular on (0.369, 0.391), so the §7 drift condition is a requirement of the method, not the a.c. threshold.
  - Full conjecture: μ_θ ≪ Haar iff θ > θ₁; at θ₁, dimension 1 but singular (SPECULATION).
- **Reviewer's `minhunt.py` numbers: settled.**
  - Stage 0 (`e72`, 2026-12-18) had already identified the reviewer's recursion X_k = 2^{−a_k}(3^{k−1} + X_{k−1}) as one index off from Tao's.
  - e87's "reversed 3-powers" variant V3 reproduces the reviewer's reference value exactly: 0.2493 at n = 7.
  - Their code computes the X-law, not Tao's law. minhunt.py itself is not on this machine, so it was not run.
  - Our tilt and phase-diagram numbers use Tao's law (Stage 0 reconciliation).
- **Note re-anchored on the phase diagram** (`paper/adelic_view.md`): a three-threshold table, the "3-adic self-similar measures with rotations" framing, Furstenberg cut to one sentence.
- **Replication report drafted** (`paper/eljaouhari_replication_report.md`), with the audit evidence under `experiments/lean/eljaouhari_audit/` (OurAudit.lean, build endpoints, leanchecker 390/390). Not sent to anyone.
- **Correction:** the formalization is 390 modules (119 top-level + 273 Erdos1135), not "~2300 files". The repo's 1938-file `conditioned-residue-laws` subproject is outside the closure.
- **Targeted literature search (SOURCED via agent).**
  - No p-adic self-similar-measure result with unit/rotation factors, and none on their dimension or absolute continuity, was found.
  - Nearest: Aoun–Guivarc'h (local fields, Hölder regularity only), Rapaport–Varjú (characteristic-0 function field), Lindenstrauss–Varjú and Kittle–Kogler (real only).
  - The dimension formula and the a.c. threshold for μ_θ appear open; they stay labelled as conjectures. Details in adelic_view.md §5.

## 2026-12-18 (late) — Mission: 3-adic Hochman track for (D), Steps 1–4 (checkpoint; Tao route for (A) NOT started)

- **1a separation: LEAN** (earlier today).
- **1b rotation invariance: LEAN** (`experiments/lean/RotationInvariance.lean`, Mathlib, standard axioms, 3.4 GB).
  - For every φ, every n ≤ N and every unit u: Σφ(ν mod 3^n) is invariant (`Hn_unit_mul`; `Hn_coprime_mul` for 3 ∤ u). Shannon and all Rényi entropies are instances.
  - Non-vacuity: ×3 breaks it, via the collision functional on Z/3, 1/3 ↦ 1 (`times_three_not_invariant`).
  - First attempt with `Real.negMulLog` hit the 4 GB cap (environment failure), so the lemma was generalised to arbitrary φ.
  - Numerical cross-check with Shannon on Z/3^6: |ΔH_n| ≤ 2e−15 for units; ×3 changes it by ≥ 0.98 (VERIFIED).
- **Step 2 verdict: (ii), routine modification, with a sketch to write up** (paper/hochman_3adic.md).
  - LMP (SOURCED, read via agent with exact quotes) has no quantitative multiscale inverse theorem: Thm 1.1, Lemmas 5.1–5.4, Prop 6.1 and Cor 6.2 are qualitative or monotonicity results. So not (i).
  - Claim 2 (sketch): a 3-adic Cor 5.5 via carry-free conditioning on both prefixes, the equality case in Z/3^m (subgroup chain 3^iZ/3^m), compactness at fixed m, and averaging over window offsets. This replaces Hochman §4 (Berry–Esseen).
- **Step 3 truncation: PROVED (paper).** Chernoff gives P(S > Ck) ≤ e^{−I(C)k}. The separation scale is N_k = ⌈k(1+2C log₃2)⌉ + 1. H(W|good) ≥ kH − O(1), and the tail changes H_n by O(1) for n ≍ k.
- **Step 4: ingredient table** (10 rows). Rows 1 and 1b are LEAN; rows 2–6 and 8 routine or PROVED; row 7 (the inverse theorem) is a sketch; row 9 (conclusion) is conditional on row 7.
- **Estimate: (D) is "one gap"** (row 7 write-up). (D) is stated for entropy dimension.
- Drafted `paper/expert_question_draft.md` (not sent).
- Note: the reading agent assumed |r|₃ = 1 and called units the "main obstacle". That is wrong: |3·2^{−a}|₃ = 1/3, so τ is a scaled, rotated copy and 1b handles the rotation.

## 2026-12-18 (night) — Row 7 and row 9 written out in full; Tao 2010 checked; expert note revised

- **Tao 2010 (SOURCED, arXiv 0906.4387 v5, read via agent with quotes).**
  - Thm 1.11(i) is the *symmetric* equality case: σ[X] = 1 iff X is uniform on a coset of a subgroup. The proof goes through X1+X2 ⊥ X2.
  - The asymmetric case we need follows from the same argument plus (81), but is not stated.
  - All of his inverse theorems (1.11(ii)–(iii), 3.1 entropic BSG) need small symmetric doubling or small Ruzsa distance. They do not cover H(X+Y) − H(X) small with H(Y) ≪ H(X).
  - So: cite Tao for the equality argument. The stability step is ours.
- **Claim 2′ (row 7): PROVED (paper)**, `paper/hochman_3adic.md` Step 2′. Not expert-checked.
  - It is an affine bound: Δ ≥ c₁[H(Y) − (ζ/2)(N−k₀) − m log 3].
  - ε₀ = min((1−α)/2, ζ/(8 log 3)) is independent of m, so there is no circularity with m₀(ε).
  - The "most scales" bookkeeping is additive: the (U) exceptions and the Markov exceptions are each bounded by log 3. Nothing is intersected over infinitely many scales.
- **Rows 3, 4, 9: PROVED (paper)**, Step 5.
  - Fekete gives H_n ≤ αn log 3 exactly.
  - Every component's window entropy is ≥ H_m(μ) pointwise, which makes uniform entropy dimension two Markov steps.
  - The contradiction is H − α log 3 ≤ (ζ/2)(q−1) < ζq.
  - ⇒ **(D) for entropy dimension, for all θ ∈ (0,1)**, conditional on an unrefereed ~2-page argument.
  - Not addressed: exact or Hausdorff dimension, and (A).
- **e89 (VERIFIED):**
  - (I) the alignment inequality holds in all 200 random pairs on Z/3^6 (m = 2), with a smallest margin of +0.24;
  - (B1) the equality case matches the subgroup structure in all 2000 pairs on Z/27.
- **Expert note revised** per reviewer #5: question first, AI disclosure, El Jaouhari credited on the θ = ½ line, entropy-dimension caveat (Feng–Hu), repo link, ~2/3 length. **Not sent**; it needs the user's OK and choice of recipient.
- Next: formalize B1 (the finite-group equality case) in Lean, under the cap. Still not starting the Tao route for (A).

## 2026-12-18 (night, 2) — Research update: R1 re-audit, R2 Shmerkin table and L^q numerics, R5 falsification (`paper/lq_3adic.md`)

- **R1:** Claim 2′ and the row-9 contradiction (`hochman_3adic.md` Step 2′ and Step 5) were re-audited line by line. No change.
  - The "most scales" combination is additive (log 3 per exceptional window); ε₀ is free of m.
  - Tao 2010 was checked before the proof: symmetric equality case only, no asymmetric stability.
- **R2, two exact facts:**
  - (L) g∞ ≥ g, i.e. dim_q ≤ min(1, τ/(q−1)). PROVED.
  - (U) D_n is subadditive, from ball mixtures + convexity + 1b. PROVED. So the L^q spectrum exists with rigorous brackets g ≤ g∞ ≤ D_n/n.
- **R2, Shmerkin 2019 (SOURCED via agent):**
  - His inverse theorem is elementary and does not use Hochman as a black box.
  - The mixture over s matches his Prop 6.8, and rotations are harmless (1b LEAN).
  - The only gap is Bourgain's multiscale theorem (Thm 3.1). Candidate replacement (INFERENCE): Claim 2′'s local dichotomy on regular sets, made exact by integer branching numbers.
  - Unchecked: the Tao–Vu asymmetric BSG in general groups, and Prop 4.13 localization.
- **R2 numerics (VERIFIED, C, N ≤ 17 for p = 3, ≤ 12 for p = 5, ≤ 1.0 GB):**
  - q > q*: d_17 − g ∈ [+0.010, +0.065], decreasing. Power fits undershoot g, which (L) shows is impossible, so the convergence is not power-law at these N.
  - θ = ½, q = 2: 3^N‖μ_N‖² grows linearly (+0.47 per level), a log divergence.
  - Below q*: θ = ½, q = 1.5 gives β = 1.47 and rising (bounded L^q, INFERENCE); q = 1.8 has just turned (β = 1.11). θ = 0.42, q = 1.05/1.10 are **unresolved** (β ≈ 0.7).
- **R5 (VERIFIED):**
  - The (2,5) family at θ = ½ agrees with the log 5 formula to 4 digits.
  - The {0,1,3} overlap control equals the transfer-matrix rates exactly (0.21835, 0.49483), while the no-overlap formula would give 0.
- R3 (exact dimension) and R4 (a.c. interval) not started this round.

## 2026-12-18 (night, 3) — R3 exact dimension, A4 bypass, Carry.lean

- **R3: μ_θ is exact dimensional for every θ: PROVED (paper)**, `paper/exact_dim_3adic.md`.
  - The exact ball identity φ_a(B_{n−1}(y)) = B_n(φ_a y) makes −log μ(B_n) telescope into an iid sum plus the information I(ξ₁ | π⁻¹Q_n), a genuine martingale because Z₃ balls are nested partitions.
  - Maker's ergodic theorem plus Chung's lemma give local dim = (H − H(ξ₁|π))/log 3 = entropy dimension.
  - Corollary, given (D): for θ < θ₁ the coding map is a.e. injective.
  - e91 (VERIFIED): sd(I_n)/n → 0 for θ = 0.2, 0.3, 0.42, 0.5. For θ < θ₁, sd/√n rises toward the predicted CLT constant σ(θ) = |log θ|√θ/(1−θ).
- **R2 A4: Bourgain bypass (INFERENCE, sketch)**, `paper/lq_3adic.md` §4.
  - Shmerkin's Thm 5.1 uses only (A-i)–(A-iv) and the aggregate count (vi), and Bourgain is applied only to the BSG set H.
  - In Z₃: asymmetric BSG, then regularize, then Claim 2′'s local dichotomy. Integer branching makes it exact, giving (vi) without Bourgain.
  - Open checks: Tao–Vu BSG in general groups with K^C; normalisations; Prop 4.13.
- **LEAN: `experiments/lean/Carry.lean`** (core, no Mathlib, standard axioms, 519 MB).
  - `window_add`: the window of a sum is (u + v + carry) mod 3^m, with the carry a function of the prefixes.
  - `carry_le_one`.
  - `window_add_congr`: given the prefixes, the sum-window depends only on the windows. This is the structural core of Claim 2′ step (I).
  - `ball_image`: the ball identity behind R3, in Nat form.
  - Non-vacuity by `decide`.

## 2026-12-18 (night, 4) — R4 verdict, BSG check, ShiftChain.lean, e92

- **R4 (SOURCED ledger + INFERENCE): Tao's a.c. proof as written closes only at θ = ½.**
  - The §6 closing collision count uses 2^{−l} ≈ 3^{−n}. For Geom(θ) the gated collision is 3^n·e^{−l h(θ)} ≈ 3^{n(1−h₂(θ))}, because l ≤ n log₂3 is forced by archimedean injectivity.
  - All other steps (§6 setup, Cor 6.3, all of §7) need only μ_a > log₂3 (θ > θ_dyn) after retuning free constants. The tightest is Prop 7.8 case 3, 0.8 vs 0.7925.
  - **Correction:** the earlier "§6 needs only head fraction log 3/H" (adelic_view §4, LOG evening) assumed a collision bound beyond injectivity, i.e. an L² flattening input. Now marked as corrected.
  - Notes in `paper/ac_tao_route.md`.
- **e92 (VERIFIED): finest-scale Fourier decay M_n, n ≤ 14.**
  - At θ = ½, c_n·n ≈ 2 flat, so the decay looks polynomial in this window.
  - For θ ≥ 0.8 it looks exponential (c ≈ 0.60 at 0.8, ≈ 1.05 at 0.9), with c > c_req.
  - So repair (R-a) is plausible only for θ ≳ 0.8 (SPECULATION).
- **BSG (SOURCED via agent):** Tao–Vu 2.35 holds in any abelian group. Shmerkin's Thm 3.2 gives the exponential-regime form. Item (a) of the A4 bypass is settled.
- **LEAN `ShiftChain.lean`** (core): translation-invariances are closed under gcd with the period; divisors of 3^m are powers of 3. Hence the invariance groups are the chain K_i (the B1 algebraic core). Axioms: propext + Quot.sound. Non-vacuity examples included.
- **LEAN `LqLower.lean`** (core): `lower_bound_L` holds for every integer q ≥ 1 and any bucketing of the length-n words, i.e. any map w ↦ F(w) mod 3^n:
  - Σ_buckets (bucket weight)^q ≥ (Σ_a w_a^q)^n, the integer-weight form of the L^q lower bound (L);
  - built from superadditivity of x^q, the grouped form, and the word-product identity;
  - non-vacuity: [1,2], n = 2, q = 2 gives 45 ≥ 25 with collisions.
- **A4 bypass: flaw found and repaired** (lq_3adic.md §5).
  - Digit-wise regularity (old step 5) costs 3^{−cN}. Block regularity done before the entropy step needs log D ≲ η(D), which is false.
  - Repair: run the entropy dichotomy on the unregularized BSG pieces (κ after D), take one split per block by a median argument, then prune and regularize.
  - Output: B has no branching on [sD, n_s) and A is almost full on [n_s, (s+1)D). This is Bourgain-type structure for the pair, and it gives (vi).
  - Still INFERENCE.
- **Fresh-agent audits (items 15–16): no fatal issues in either (D)-proof or the exact-dimension proof.**
  - Fixes applied in hochman_3adic.md:
    - the 1a prose said ≢ where ≡ is meant (Lean was correct);
    - explicit ε₁ = (ε/2)⁴ and n ≫ m;
    - the (1−ε_k) and k ≥ k₀(m,ε) notes;
    - stale table-row-9 and Step-2-sketch text marked.
  - Fixes applied in exact_dim_3adic.md:
    - the indicator and n ≥ 1;
    - the exact identity H(μ,Q_n) = nH − Σ H_m;
    - the Hausdorff upper bound by ultrametric covering;
    - the injectivity chain (θ ≤ θ₁).
  - New VERIFIED diagnostic: H_m decreases to H − α log 3 with excess ratios 0.826 (θ = 0.2), ≈ 0.90 (0.3), ≈ 0.95 (0.42), ≈ 0.89 (0.5), consistent with (D).
  - The auditor flags Claim 2′'s strength — one digit of ν near-deterministic at most scales — as the step an expert should look at. No counterexample was found in the test families it tried.
- **Shmerkin transfer (item 4, SOURCED via agent + INFERENCE):**
  - Thm 5.1 needs only Cor 4.8, Lemmas 4.9–4.10 and Prop 4.13.
  - In Z₃ rotations cost nothing: units preserve balls, giving an exact bijection D_{s+m}(B) → D_m.
  - Coincidences are excluded by LEAN `offset_inj`.
  - **R2 now reduces to the Z/3^m inverse theorem (the §5 bypass sketch).**
- **q < 1 (item 9, VERIFIED):** consistent with dim_q = min(1, τ/(q−1)). The rigorous bound D_n ≤ min(0, n g) holds, and convergence is slow near q₀.
- **Phase diagram (item 14):** added an update table covering (D), exact dimension, L^q status, the R4 verdict and the e92 hint.

## 2026-12-18 (night, cont.) — items 11, 12, 13

- **Crossover (item 11, VERIFIED + INFERENCE).** Near θ₁ the L^{1.1} increment, and the entropy-increment deficit, decay like n^{−1/2}. The crossover n* ≈ σ²/(H−log 3)² orders the observed β trends. N = 17 cannot resolve θ ∈ (θ₁, 0.44). lq_3adic.md §8.
- **Exact L² recursion (item 12, PROVED paper + VERIFIED e97 to 1e−9).** Q_n = A₂Q_{n−1} + R_n.
  - μ_{1/2} has no L² density: Q_n ≈ 0.466n. This explains the earlier +0.47 per level.
  - For θ > ½, L² density ⟺ sup R_n < ∞. The convergence rate is A₂ (e96).
- **Pair transfer operator + certificate (item 12, PROVED reduction, VERIFIED float64).** K_m = 𝓛^m 1. A finite-digit supersolution gives rigorous dim₂ lower bounds: 0.99983 (θ = 0.8), 0.982 (0.6), 0.912 (0.5), 0.738 (0.4, vs the upper bound 0.771). These beat brute force at N = 17. Positive certificates can never reach 1 (Haar invariance), so ρ_j → 1? is a theory question. lq_3adic.md §9.
- **Kittle detail (item 13, SOURCED + INFERENCE).** The calculus transfers exactly to Z₃, but the threshold is "h ≈ log M" with M = ∞. Not a route. ac_tao_route.md.
- Queue extended with items 17–23.
- **LEAN Subadd.lean** (core, item 7) gives the per-ball step of (U).
  - mixture_pow_le: Σ_i (Σ_k l_k x(s_k i))^{q+1} ≤ (Σ l_k)^{q+1} Σ_i x_i^{q+1}, whenever each s_k preserves Σ x^{q+1}. This is the case for unit rotations, which permute cells.
  - alls_sum is the summed-over-balls form, S_{j+m} ≤ S_j S_m in integer weights.
  - Route: two-term rearrangement, Chebyshev cross lemma, weighted power mean, exchange of sums. Axioms: propext, Quot.sound. Non-vacuity: 32 ≤ 40.
- **Multifractal (item 8):** consistent, with low information. Lattice artefacts and the finite-N shift dominate, and the test is redundant with the L^q increments (lq_3adic.md §10).
- **Generator universality (item 10, VERIFIED N = 14):** φ_a = g^{−a}(3y+1) for g ∈ {2, 4, 5, 7, 8, 10, 28, −2, 1/2} all converge toward the same g(q). The Collatz g = 2 is uniquely slow (θ = 0.3, q = 2: excess 0.012 vs ≤ 0.0004). Height, mod-3 and fixed-point explanations were falsified. Item 24 added (lq_3adic.md §11).
- **Endpoint theorem (item 21, PROVED paper, lq_3adic.md §9.5).** For q > 1 with A_q = 3^{q−1}Σp_a^q ≥ 1 (i.e. q ≥ q*(θ)), μ_θ has no L^q density.
  - Proof: Q_n = A_q Q_{n−1} + E_n. At A_q = 1, an L^q density forces Σ E_n < ∞. Martingale convergence plus Fatou then make the image densities F_a pairwise disjoint, but infinitely many odd a map into the same ball 2 + 3Z₃, each image of measure Haar(supp f)/3. Contradiction.
  - With Tao's Prop 1.14 (μ_{1/2} ≪ Haar): **the density of μ_{1/2} is in L¹ \ L²**.
  - The Bernoulli-convolution analogue fails at λ = ½ (disjoint images, uniform density), so the infinitely-many-maps-per-ball structure is essential.
- **Fresh-agent audit of the endpoint theorem: verdict correct, no gap.** Text fixes applied: real-q superadditivity (Lean covers integer q only), the Jensen citation, the alphabet-size remark (any k ≠ 3 suffices), the q* = ∞ convention for θ ≥ 2/3, and §9.3's 'lim inf R_n > 0' marked superseded.
- **Certificates at j = 4 (item 17) and theory (item 23).**
  - Rigorous (float64, positive sums) dim₂ ≥ 0.9999814 at θ = 0.8, 0.99258 at 0.6, 0.93215 at ½, and 0.74483 at 0.4 (upper bound 0.77124).
  - Lemma: uniform convergence of the pair densities ⟹ ρ_j → 1 ⟹ dim₂ = 1.
  - Conjecture: ρ_j − 1 ≍ A₂^{2j} for θ > ½. It fits 9.6/9.26 vs 9.0 at θ = 0.8 and 42.3 vs 40.1 at 0.9. The pre-registered θ = 0.6, j = 4 interval test passed.
- **Exact certificates (item 18):** dim₂ μ_{4/5} ≥ 0.999827963 and dim₂ μ_{3/5} ≥ 0.981611562, from exact rational arithmetic (computer-assisted proof). The operator implementation was validated against Q_m from the law to 7 digits (e104).
- **LEAN `PairRec.lean`** (core, item 19): `pair_collision`. (3z+1) − u(3z′+1) − bt ≡ 0 mod 3^{m+1} ⟺ 3 ∣ bt − 1 + u ∧ z − uz′ ≡ (bt − 1 + u)/3 mod 3^m. These are the admissibility condition and the branch image of the pair operator 𝓛. `diagonal` is the ball-identity case u = 1. Axioms: propext, Quot.sound. Non-vacuity examples: one collision mod 9, one non-collision (u ≡ 2 mod 3).
- **Detail sequence (item 20):** s_n ≤ √(Q_n − Q_{n−1}) (trivial). Observed rate √A₂ for θ > ½, s_n ~ 1.8/n at θ = ½ (not summable, consistent with L¹ \ L²), and s_n → const for θ < θ₁. For θ ∈ (θ₁, ½] a.c. needs non-summed L¹ control, as in Tao (lq_3adic.md §12).
- **q = 3, 4 rate anomaly (item 22):** the hypothesis 'rate = shell-energy decay of f^{q−1}' is consistent at θ = 0.7 (all → A₂) and pre-asymptotic at θ = 0.6. Inconclusive (lq_3adic.md §13).
- **Generator-2 excess located (item 24):** over 90% of R_n comes from letter pairs (a, a±2), via the exact Syracuse identity φ_{a+2}(4y+1) = φ_a(y). The pair density along Z′ = 4Z+1 is ≈ 12% of the diagonal for g = 2, ≈ 1% for g = 5. The cause of the correlation is open. Items 25–28 added.
- **Collatz subdominant mode (item 25):** the g = 2 relation state (1/4, −1/4) has K_k growing ×1.475 per step on low-height relations Z′ = 2^k Z + c, against A₂ = 1.615 (θ = 0.3). The predicted excess decay 0.913^n matches the observed 0.898 to about 2%. For g = 5 it stays bounded. The mode is subdominant, so the dimension is unchanged. Falsification item 29 queued (map r(θ) vs A₂).
- **Internal note (item 28):** `paper/l2_endpoint_note.md` collects tonight's PROVED, LEAN and CAP results with full proofs and labels, ready for a later expert check. **Not sent.**
- **A₂^{2j} falsification test (item 26):** θ = 0.7 passed (ρ₄ − 1 = 6.67e−4, inside the pre-registered interval). θ = 0.9 was a partial miss (5.5e−8 vs 4.6e−8). The conjecture is downgraded to a rough description. New rigorous bounds: dim₂ μ_{0.7} ≥ 0.99939 and dim₂ μ_{0.9} ≥ 1 − 5e−8. Item 30 (convergence rerun) queued.
- **Rigorous j = 4 certificates (items 27, 30):** directed rounding gives dim₂ μ_{4/5} ≥ 0.99998141 and dim₂ μ_{9/10} ≥ 0.99999995 (CAP). The runs had converged by 40 iterations, so the θ = 0.9 miss of the A₂^{2j} description is real.
- **Collatz mode across θ (item 29): no falsification.** κ_m = K_m(rel)/Q_m → 0 geometrically for θ ∈ {0.05, 0.1, 0.2, 0.3, 0.42}. The ratio r/A₂ ≈ 1 − 1.1θ², so the mode is nearly degenerate as θ → 0 (numerics cannot test the conjecture at small θ; a proof must beat an O(θ²) gap). At θ = 0.3 the ratio 0.900 matches the observed L² excess decay 0.898. Items 31–33 added.
- **θ = 0.2 at N = 17 (item 31):** the relation-mode ratio is 0.9532 and converging to ≈ 0.955 < 1. No falsification of the q = 2 conjecture for g = 2. Memory peak was 1.51 GB under the 1.5 GB cap.
- **Exact Collatz mechanism (item 32).** ψ(x) = 2x+1 commutes with φ₁ (common fixed point −1), so Z′ = 2Z+1 is a self-loop of the pair operator with weight 3p₁², a rate of 1 − θ² relative to the diagonal.
  - It is fed by the Syracuse identity φ_{a+2}(4y+1) = φ_a(y) through branch (2,1), which gives a PROVED lower bound on the L² excess of c(3p₁²)^m.
  - g = 5 has the same self-loop (κ ratio 0.9101 vs 1 − θ² = 0.91) but no feeding, so its L² norm is not slowed.
  - Items 34 (systematic cycle bound) and 35 (Lean identities) queued.
- **Items 33 + 35, LEAN (PairLoop.lean, core Lean, about 530 MB).**
  - `pair_le_diag`: if s preserves Σx², then Σ x_i x_{s i} ≤ Σ x_i². This is the finite core of K_m ≤ Q_m; the cell map c ↦ α⁻¹(c − β) is a bijection of Z/3^m.
  - A decide counterexample shows the hypothesis is necessary.
  - `commute_phi1` (φ₁(2y+1) = 2φ₁(y)+1) and `syracuse_4y1` (φ_{a+2}(4y+1) = φ_a(y)) are stated in ℤ with powers of 2 cleared.
  - Axioms: propext and Quot.sound only.
  - Translation gap (INFERENCE): the real-valued statement follows by clearing a common denominator of the cell masses, since the inequality is homogeneous.
- **Item 34 (lq_3adic.md §11.5).**
  - PROVED Lemma A: a non-diagonal self-loop requires b = b′ and ψ fixing x_b = 1/(2^b − 3), so its weight is ≤ 3p₁².
  - PROVED Lemma B: the φ_a generate a free semigroup (VERIFIED: 9330 words, 0 collisions), so no feed state y_{aa′} has the diagonal as a successor.
  - FALSIFIED the naive uniform bound: the states Z′ = 2^kZ grow like Q (e109), because they are diagonal predecessors.
  - VERIFIED with e110: R_m/R_{m−1} = 2.7075 / 2.4300 / 1.9201 / 1.4716 against 3p₁² = 2.7075 / 2.43 / 1.92 / 1.47 at θ = 0.05 / 0.1 / 0.2 / 0.3. At θ = 0.42 it is still falling (1.0635); at θ = 0.5 R_m ≈ const.
  - The earlier "1.1θ²" fit was pre-asymptotic.
  - Sharp conjecture (INFERENCE): R_m ≍ max(3p₁², 1)^m, which gives dim₂ μ_θ = log₃((1+θ)/(1−θ)) for θ < ½. That matches the rigorous upper bound 0.77124 at θ = 0.4 (formula 0.7712).
  - GAP: the spectral bound on the feed-closure.
  - Items 36–40 queued.
- **Item 36.** New laws at θ = 0.35, 0.45 (N = 14) and θ = 0.42 (N = 16).
  - The R ratio falls toward 3p₁² at θ = 0.35 (1.2741).
  - At θ = 0.42 the D-ratio rate is stable at ≈ 1.03 > 3p₁² = 1.0092, so the refinement R_m ≍ max(3p₁², 1)^m is likely FALSIFIED near the crossing θ = 0.4226.
  - Reading (INFERENCE): one strongly connected off-diagonal component, whose radius ρ_off ≥ 3p₁² is raised by level repulsion with the "1" mode.
  - The dim₂ formula log₃((1+θ)/(1−θ)) survives, since it needs only ρ_off < A₂ (margin 1.03 vs 1.225).
  - Items 41 (BFS connectivity) and 42 (direct ρ_off) queued.
- **Items 37–38 (e111).**
  - The b = 2 loop family grows toward 3p₁² from below, so it is fed and in the same component.
  - Self-caught error: states Z′ = AZ + C with A not a power of 2 change identity with the level (primitive root), so the e109 7Z+1 / 5Z+1 rows are void.
  - The second mode is not resolvable at float32.
- **Item 39, LEAN (Free.lean, about 530 MB).** Freeness of the semigroup ⟨φ_a⟩ in cleared Nat form:
  - `free`: (len, S, c) determine the word;
  - `val_eq`: well-definedness of the 2-adic valuation;
  - `comp_rel`: the recursion is the composite.
  - Non-vacuity examples by decide.
- **Item 40: self-caught circularity.** log₃((1+θ)/(1−θ)) = 1 − log₃A₂ is the trivial upper bound from R_n ≥ 0.
  - The "sharp conjecture" dimension formula is therefore just the q = 2 conjecture. The θ = 0.4 "match" with 0.77124 was circular, and the certificate comparison is vacuous.
  - Corrected framing: the new conjecture is ρ_off < A₂, which gives Q_m ~ C·A₂^m with no sub-exponential correction.
  - Fixed in §11.5, phase_diagram and the LOG line above.
- **Items 41–42 (e112, e113).**
  - Exact BFS: loop ⇄ b = 2 family are mutually reachable, and the diagonal is never reached. Rate lemma (PROVED): mutually reachable states share growth rates.
  - Restricted Perron lower bound: 1.92008 at θ = 0.2 (above 3p₁² = 1.92, matching R ratio 1.9201). Near the crossing it falls toward 3p₁²; the 1.03 is not reproduced, consistent with that rate coming from generic high-height states.
  - No falsification (all ≪ A₂).
  - Items 43–47 queued.
- **Item 43 (θ = ½, N = 16): UNDECIDED.**
  - R_m = 0.4708, 0.4714 at m = 15, 16, still rising.
  - The increments fit both geometric decay (0.91, R_∞ ≈ 0.477) and harmonic decay (≈ 0.009 log m).
  - Amended the §9.3 reading to Q_n = (0.47 ± 0.01)n + o(n). The endpoint theorem is unaffected.
- **Item 44 (e114 Prony).**
  - The excess of the top off-diagonal rate over max(3p₁², 1) peaks at the crossing θ* = 0.4226 (0.052), with complex Prony roots in [0.40, 0.45].
  - Broke my own reading: a near-degenerate transient gives the same peak, and the three estimators disagree at θ = 0.42 (1.01 / 1.03 / 1.057). So repulsion vs transient is UNDECIDED, and the item-36 "likely FALSIFIED" was softened to "in doubt".
  - Everything stays ≪ A₂.
- **Item 45: CAP.**
  - The exact Collatz–Wielandt sub-solution on the loop's 9115-state SCC gives K_m(½, −½) ≥ c·1.920004^m at θ = 1/5, strictly above the self-loop rate 3p₁² = 1.92 (float Perron root 1.920007435).
  - So path entropy is real, and the cycle bound is not the radius.
  - On the way: plain power iteration failed (the 1.92 isolated loops are nearly degenerate with the root), and the ARPACK vector was inaccurate on small entries. Fixed by power-iterating inside the SCC.
- **Item 46 (theory + e116).**
  - The near-identity part of an off-diagonal certificate is solvable (PROVED algebra, D′ ≥ W/(A₂−λ)). The far part reduces circularly to near-relation counting (GAP).
  - FALSIFIED the two-scale profile prediction: κ(v) for Z′ = Z + 3^v is erratic, with mean slope ≈ A₂, because ψ_v lands on generic translation states.
  - So a level-only h is inadequate.
  - Items 48 (translation states) and 49 (exact small-m R_m validation) queued.
- **Item 47, LEAN (RateLemma.lean).** The path-count recursion K₀ = 1, K_{m+1}(s) = Σ w·K_m(t) over an edge list.
  - `rate_lemma`: a weighted path s ⇝ u (d steps, weight W) gives W·K_m(u) ≤ K_{m+d}(s).
  - `mutual_rate`: the two-sided version for mutually reachable states.
  - Translation gap (INFERENCE): the real-weight statement follows by scaling the weights to integers, as with e115's exact weights 48·5^{−(b+b′)}.
- **Item 48 (e111 + e117).**
  - Inversion symmetry K(ψ) = K(ψ⁻¹) with an equivariant graph. This caught a BFS target bug, plus an earlier Dijkstra misuse: weights > 1 mean −log w < 0.
  - The translation states Z′ = Z ± 1 and ±4 connect exactly to the loop class (rate ≥ 3p₁²); ±2 via a b = 2 member; 5, 8, 16 reach no loop family in 10⁶ states (growth ≈ 1).
  - This explains item 46's erratic κ(v).
- **Item 49 (e118).**
  - Exact rational Q_m, R_m at θ = 1/5 (m ≤ 7) validate the float32 law pipeline: ≤ 1e−8 relative in Q, ≤ 1e−6 absolute in R.
  - Items 50 (growing-cap falsification of ρ_off < A₂), 51 (certify the near-crossing excess) and 52 (literature) queued.
- **Item 52: literature (agent).**
  - PRIOR ART: Pratiher arXiv:1608.03600's c_k is exactly our Q_m at θ = ½ (VERIFIED: 5/3, 15/7, c₁₆ = 8.684948 = our e^{2.16159…}). Their Conjecture 5.7, c_k ≈ 0.47k, pre-dates our observation.
  - Our endpoint theorem proves no L² density at θ = ½ outright. Their full text still needs checking (item 53).
  - Kleptsyn–Pollicott–Vytnova 2022 is prior art for the pair-difference certificate method.
  - No p-adic L^q theory found.
- **Item 50:** restricted SCC Perron roots saturate with the cap. No climb toward A₂.
- **Item 51: CAP.** ρ_off(21/50) ≥ 1.0115 > 3p₁² = 1.0092. The near-crossing excess is real but only ≥ 0.0023 is certified.
- **Item 53 (Pratiher §5 verbatim).**
  - Their c_k = c_{k−1} + s_k is our recursion at θ = ½ (prior art); s₁₆ = 0.47135 matches our R₁₆.
  - They leave boundedness and L² density open (Conj 5.7). Our endpoint theorem proves no L² density, answering the question they leave open.
  - Cite them, and cite KPV for the certificate method.
- **Item 57 (theory): NEGATIVE.** Reverse Cauchy–Schwarz on the shared ball 2 + 3ℤ₃ cannot make the endpoint theorem quantitative; the bound is useless once Q_{n−1} > 4/3.
  - The missing lemma for Q_n ≥ cn at θ = ½ (lower half of Pratiher's Conj 5.7) is K_m(y_{aa′}) ≥ c uniformly, e.g. at the 4Z+1 state.
  - Items 58 (Lean, file written) and 59 queued.
- **Item 55: CAP.** Rigorous dim₂ μ_{1/2} ≥ 0.935518511 (j = 4, directed rounding). So γ = lim c_k^{1/k} ≤ 1.07341, improving Pratiher's 1.1447. The iteration had not yet converged.
- **Item 58, LEAN (LowerHalf.lean).**
  - `lower_half`: dropping the nonnegative cross terms gives Σ_aΣ_x f_a(x)² ≤ Σ_x(Σ_a f_a(x))².
  - `recursion_lower`: combined with the diagonal identity, Q_n ≥ A₂Q_{n−1}. This also formalizes the inequality c_k ≥ c_{k−1} in Pratiher's Thm 5.6(i).
- **Item 56 (θ = ½, N = 17, chunked).**
  - R₁₇ = 0.471820, with D₁₇ = 4.686e−4 below both pre-registered predictions; m·D_m is falling.
  - So convergence R_m → ≈ 0.476 is favoured over log growth (INFERENCE).
  - R₁₆ = 0.471352 matches Pratiher's s₁₆.
- **Item 59 (e120).**
  - At θ = ½ the feed-state values stay bounded below and converge (4Z+1 → ≈ 0.74, 16Z+5 → 0.4733, 64Z+21 → 1.2370). The pre-registration passed.
  - **New PROVED identity:** K_m(4Z+1) = θ·K_m(2Z+1) for all m, θ. It comes from the two-map form μ = (1−θ)φ₁*μ + θh*μ plus unit support, and is VERIFIED as the ratio 1/θ to 4 digits at three θ.
  - This opens same-level identity systems; items 60–62 queued.
- **Item 60 (e121).**
  - 6/6 same-level halving identities K(χ) = θK(χ∘h) (condition α/2 + β ≡ 0 mod 3, plus inversion) hold to 6 digits at θ = 0.3 and 0.7; the control fails.
  - This explains the factor 1/θ in item 48.
  - Halving applies at most once per side (PROVED).
- **Item 61 (e122): closed form R_m = (2θ/(1+θ))·L_m.**
  - L_m = 3^m Σ_y μ_m(1+3y)μ_{m−1}(y), the overlap of the two branches h_*μ and φ₁_*μ.
  - PROVED via the two-map split; VERIFIED to about 1e−9 / 1e−6 at θ = 0.3, 0.5, 0.7.
  - At θ = ½, L₂ = 5/7 and L_m → ≈ 0.71.
  - The missing lemma for Q_n ≥ cn is now the single inequality L_m ≥ c. Items 63–65 queued.
- **Item 62, LEAN (Halving.lean).** Core facts for the halving identity and the two-branch closed form:
  - φ_{a+1} = h∘φ_a;
  - the φ₁-branch lands in 3ℤ;
  - the h-branch gives 4z+1 = 2y+1;
  - 3 ∤ φ_a(y) (unit support);
  - the pointwise mixture-square identity.
  - Gap: the probabilistic assembly (mass decomposition) is not formalized.
- **Item 63 (e123).**
  - L_m unfolds exactly into the feed states 4^jZ + (4^j−1)/3 (PROVED, VERIFIED).
  - Lower bound R_m ≥ (6θ³(1−θ)/(1+θ))·K_{m−1}(2Z+1).
  - At θ = ½, Q_n ≥ cn ⇐ inf_m K_m(2Z+1) > 0. In dilation form, U = Z+1 is stationary for {(3/2)u, (u+1)/2} and K_m(2Z+1) is the overlap of law(U) with its dilate by 2 (GAP).
  - Item 66 queued.
- **Item 64 (e124).**
  - The closed form R_m = (2θ/(1+θ))L_m holds as an exact rational equality (m ≤ 7 at θ = ½, m ≤ 5 at 3/10).
  - Parseval gives Σ_unit|μ̂_m|² = R_m + (A₂−1)Q_{m−1}, i.e. Pratiher's s_m at θ = ½.
  - Exact L₂ = 5/7; s₇ < s₆ reproduced.
- **Item 65, LEAN (TwoBranch.lean).**
  - `two_branch`: the summed two-branch square identity.
  - `solve_same_level`: the cleared "solve for Q" step behind R_m = (2θ/(1+θ))L_m.
  - The link to the bijection and ball identity is in prose (PairRec/Carry cover those pieces).
- **Item 66 plus a self-caught CORRECTION.**
  - Dilation split VERIFIED: D_m(2,0) = (3/4)D_{m−1} + I_m, with I_m ≈ 0.366 at θ = ½.
  - While building a Fatou proof of positivity, I found that phase_diagram §1c (T38, 2026-12-18) already has the ladder identity (= items 61/63's closed form) and the dichotomy theorem (Q_n ≥ cn − C if μ is non-singular). With Tao, linear growth at θ = ½ is PROVED.
  - So items 57/63's "missing lemma" claims were wrong and are now corrected. Pratiher's Conj 5.7 is settled qualitatively in our notes; only σ is open.
  - Genuinely new from items 59–66: the halving identities and the two-branch interpretation.
  - Items 67 (consolidation) and 68 queued.
- **Item 67: consolidation.** phase_diagram §1d is now the single table of what is proved about L² at θ = ½, with the retraction.
  - Grep check: the pair-level halving identities are new relative to ROADMAP/phase_diagram. They refine the earlier measure inequality `syr_half_ladder`.
- **Item 68.** The halving identities are independent of the §1c ladder: a pure h² identity would need α/2 + β ≡ α/4 + β ≡ 0 (mod 3), which is impossible.
  - Items 69 (constrained certificates), 70 (σ from the overlap formula) and 71 (θ > ½ L² convergence check) queued.
- **Item 71.** For θ > ½, Q_n converges geometrically at rate A₂ to R_∞/(1−A₂).
  - θ = 0.6: Q₁₄ = 2.39113 vs Q_∞ ≈ 2.4058. The pre-registered 4-digit target FAILED at n = 14 (residual 0.6%, matching 0.75¹⁴), but the convergence itself is clean.
  - θ = 0.7: Q₁₄ matches Q_∞ to 5 digits.
  - D_n < 0 for θ > ½ versus D_n > 0 at θ = ½: a sign flip at the endpoint (INFERENCE).
- **Item 69: no gain, PROVED.** The halving identities are identities of the pair operator itself: (Lk)(α,β) = θ(Lk)(α/2,β) for every k, by a letter shift b′ → b′+1 plus a vanishing b′ = 1 branch.
  - Constrained certificates give the identical ρ̂ = 1.101991939 at θ = ½, j = 3 (e126, all four modes).
  - LEAN: HalvingOp.lean (`shift_sum`, `branch_vanish`).
  - The identities are a redundancy of L (state-space reduction only); they cannot improve γ.
- **Item 70.** The overlap formula gives σ ≈ 0.4767 ± 0.0014, consistent with item 56.
  - Break-test: almost all the uncertainty, and about 90% of D₁₄, comes from the single state 4Z+1 (= θ·2Z+1, the dilation state). Its increments fit m^{−1.09} better than geometric, so log growth is not excluded at m ≤ 14.
  - The overlap route adds no precision over item 56.
  - Net: Pratiher's Conj 5.7 concentrates numerically on convergence of K_m(2Z+1). Item 73 queued to localize further.
- **Item 72: FALSIFIED.** D_n is not a phase marker: it turns positive above ½ (θ = 0.52 at m ≈ 12; 0.55 at m = 16) after a fast negative transient.
  - The slow positive mode sits in K(4Z+1) with ratio ≈ 0.9 at θ = 0.48, 0.5 and 0.52 alike. It is not critical at ½, which weakens item 70's log-growth alternative (INFERENCE).
  - Item 74 queued to identify the 0.9 rate (Prony / SCC spectrum).
- **Item 73 (partial).** At θ = ½ the slow drift of K(2Z+1) enters through the inflow: mostly the mixed slope-3 branch E (75%), amplified about 5.7× by the 3/4 self-loop. dI ≈ (r − 3/4)dD with r ≈ 0.91 checks.
  - The slope classes form an unbounded valuation walk, so there is no finite closed system. The 0.9 rate is a spectral property of the full pair operator (item 74).
- **Item 74 (partial self-correction).** The slow root is ≈ 0.91 at θ = ½ and ≈ 0.90 at 0.48, stable across windows and models.
  - At 0.52 the fits drift into a near-double root ≈ 0.79 (an (a+bm)r^m bump), so the pre-registered falsification fired. Item 72's "same rate across ½" is withdrawn for 0.52; the sign-flip result stands.
  - Continuity of r(θ) through ½ is open. Item 75 queued (operator spectrum instead of fits).
- **Item 75.** Finite-depth coarse-grainings are blind to the slow mode. The cell-averaged operator satisfies T_j^m 1 = K_j for m ≥ j (PROVED: averaging over a cell gives the depth-j marginal; VERIFIED at j = 3).
  - The 0.91 rate is the decay of the shell increments d_m = L d_{m−1} at growing resolution, i.e. the Fourier shell-energy differences. It is not a finite-matrix eigenvalue.
  - Items 76 (θ = 0.51 at N = 17, continuity of the rate) and 77 (Pratiher's s_k table as an independent check) queued.
- **Item 76.** θ = 0.51 at N = 17 shows the (a+bm)r^m bump with r ≈ 0.794. But the same form fits the θ = ½ data with r ≈ 0.80 (better than geometric for R), so the rate looks continuous through ½. The "0.91" was the slow approach of a Jordan-type mode.
  - The T₃ cell double eigenvalue 0.806/0.796/0.786 tracks the fitted r in θ. Item 78 (j = 4 via a C matvec + ARPACK) tests whether that is a coincidence.
  - σ ∈ [0.474, 0.477] under both readings; log growth fits worst throughout.
- **Item 77.** Pratiher's Table 4 (arXiv v9; independent pipeline accurate to 1e−23) matches our float32 c_k to 6 decimals and s_k to 5 decimals for k ≤ 16. Our pipeline is validated externally. Their data are too coarse for the slow-rate question.
- **Item 78: coincidence.** The j = 4 cell spectrum (C matvec + ARPACK, validated) has new top eigenvalues 0.974 and 0.903, so the T₃ ≈ slow-rate match was a depth artifact.
  - The gap closes with j at every θ (0.970 at 0.52 and 0.965 at 0.55, both above A₂), which falsifies my follow-up "accumulates at A₂" guess.
  - The finite-depth spectral route to σ is closed.
- **Item 79: pre-registered test passed by the Jordan reading.** R₁₈ = 0.4722335, computed from law17 via the overlap formula (validated: R₁₇ and Pratiher's c₁₆ reproduced).
  - The Jordan (a+bm)r^m prediction missed by 1.5e−6; geometric missed by 2.2e−5 and harmonic by 3e−5 (both rejected).
  - The slow mode is r ≈ 0.80 with a double-root shape, continuous with 0.51/0.52. σ ≈ 0.475.
  - Next pre-registered test: D₁₉ (item 80).
- **Item 81: LEAN OK.** Marginal.lean (`lift_count`), the marginalization identity behind item 75.
- **Item 83: LEAN OK.** EvenLetter.lean: 2^a ≡ 1 (mod 3) ⟺ a is even, plus the even-letter preimage map T_j, i.e. the arithmetic of the item 79 overlap route.
- **Item 80: second pre-registered test.** R₁₉ = 0.4725926, from one exact pair-operator step on law17 (route validated at R₁₅).
  - D₁₉ = 3.591e−4: the Jordan prediction passed (miss 2.9e−6), two-rate failed marginally (3.4e−6), geometric and harmonic were rejected again.
  - The D ratios fall steadily (0.914, 0.895, 0.882, 0.869). σ ≈ 0.4747 ± 0.0002. New c₁₈ = 9.6290023, c₁₉ = 10.1015949.
- **Item 82: the two-rate mechanism survives.** Inflow increments of the dilation state are about geometric (ratio 0.85 ± 0.02 at θ = ½ up to m = 18; 0.82 at 0.52).
  - So s_k's slow mode is the 3p₁² = 3/4 self-loop convolved with a rate-0.85 inflow; the asymptotic rate is 0.85 (geometric), with σ ≈ 0.4747 unchanged.
  - Item 85 queued (what fixes r₂).
- **Item 84.** σ = 0.4747 ± 0.0002 (conservatively [0.4726, 0.4761]) and c_k ≈ 0.4747k + 1.07, using model-controlled tails from c₁₂..c₁₉.
  - The pre-registered drift criterion was mis-specified and has been replaced by intercept agreement across models, which holds to ±0.006.
  - phase_diagram §1d updated.
- **Item 85.** I derived and verified (≤ 2e−9) the chain into the dilation state: translation Z−1 → 2Z−1 → G → E → 2Z+1, via E = θ(1−θ)θG, G = 3(1−θ)K(2Z−1) + θH, K(2Z−1) = θK(Z−1).
  - E has no self-loop (the pre-registered falsification fired). It decays at 0.82 ± 0.01; the translation state alternates around 0.84.
  - So the slow rate is collective. Items 86 (multi-state DMD) and 87 (LEAN chain identities) queued.
- **Item 86 (partial).** Multi-state DMD of the shell increments.
  - The pure dilation states K(2^k z) leak the diagonal's linear growth (an eigenvalue-1 mode; I had wrongly included them).
  - Without them, the leading decaying eigenvalue is 0.80–0.81 (amplitude-weighted) or 0.84–0.86 (normalized): several modes in 0.78–0.9, pre-asymptotic. The 0.84 ± 0.03 prediction is a borderline pass; the negative mode is not robust.
- **Item 87: LEAN OK.** EChain.lean (the chain identities' integer cores). Items 88 (protocol test at θ = 0.6) and 89 (internal status note) queued.
- **Item 88: CORRECTION.** A cutoff backtest at θ = ½ (fit on m ≤ M for M = 14..19) moves the σ estimate over 0.4733–0.4769.
  - Items 80/84's ±0.0002 was only the between-model spread and understated the uncertainty about 10×.
  - Corrected: σ ≈ 0.475 ± 0.002, C ≈ 1.07 ± 0.04. The Jordan/two-rate models still beat geometric out-of-sample at most cutoffs.
  - phase_diagram §1d and the item 84 header are corrected.
- **Item 89.** Internal note paper/sigma_status.md: what is proved, the data to k = 19, the pre-registered tests with commits, the mechanism, and σ ≈ 0.475 ± 0.002. Items 90 (positivity of D_k) and 91 (literature check for an O(1) bound on s_k) queued.
- **Item 90: dead end for a proof.** Above ½ the early negative D transient comes from the dilation state's initial increments (dD₃ flips sign at θ₊ ∈ (0.50, 0.52)), not from the inflow, which is positive from m ≈ 8 at every θ.
  - θ = ½ is inside a positivity interval with a small margin, and s₇ < s₆. No criticality-specific monotonicity mechanism exists.
- **Item 91.** No O(1) bound on s_k exists in our sources.
  - PROVED reduction: uniform decorrelation sup_m K_m(T_j) ≤ C(1+v₃(j)) gives sup s_k ≤ 0.698C, using v₃(4^j − 1) = 1 + v₃(j).
  - The K₁₈(T_j) data stratify cleanly by v₃(j) (about 0.65 + 0.7v₃), supporting the condition. Items 92 (out-of-sample stratification test) and 93 (LEAN period-3 step) queued.
- **Item 92.** The pre-registered slope 0.7 per v₃ FAILED (K₁₇(T₂₇) = 2.36, K₁₇(T₈₁) = 2.78).
  - New pattern: **K(T_j) < Q_{v₃(j)} for all 17 tested j.** As the "ladder comparison conjecture" it would give sup s_n ≤ 0.688 (proved implication), i.e. S_n = Θ(n) given Tao.
  - It is false for general near-diagonal states, so it is ladder-specific. Item 94 (stress test, falsification first) queued.
- **Item 93: LEAN OK.** LTEStep.lean: 4^j mod 9 has period 3, so v₃(4^j − 1) = 1 iff 3 ∤ j. The general LTE is a Lean GAP.
- **Item 94.** The ladder comparison conjecture survives at θ = ½ (about 55 j, m ≤ 17, worst margin 0.020 at j = 9, m = 8) and at 0.52–0.6.
  - It FAILS at θ = 0.48 (K₈(T₉) > Q₂ by 0.027): a θ-sensitive quantitative inequality, not structural.
  - Items 95 (locate θ_c) and 96 (what a CAP route would need) queued; sigma_status.md has an addendum.
- **Item 95.** The ladder comparison's failure threshold is θ_c ≈ 0.4902 (pre-registered (0.485, 0.495): pass). The binding level is m = 8, and the margin at ½ is 0.020.
- **Item 96 (note).** A CAP route to sup s_n < ∞ needs a uniform-in-m decorrelation bound that finite-depth certificates cannot give (item 75). Within reach: finite-box certification plus the conditional theorem. Items 97 (exact finite box) and 98 (θ-uniform form) queued.
- **Item 97: CAP on a finite box.** The ladder comparison K_m(T_j) < Q_{v₃(j)} is certified in exact rationals for j ≤ 30, m ≤ 9 at θ = ½. The worst margin is +0.020149857881 at the binding (j, m) = (9, 8), matching float32 to 1e−6. Item 99 (extend to m ≤ 12) queued.
- **Item 98.** A θ-uniform "A₂-adapted ladder comparison" K_m(T_j) ≤ Q_{v₃(j)}·max(A₂,1)^{m−v₃(j)} holds at all 12 θ tested (m ≤ 10).
  - If true for all m, it would give sup R_n < ∞ for θ ≥ ½ and the dim₂ formula γ = A₂ for θ < ½: the whole q = 2 column from one ladder-state inequality.
  - Weak evidence for θ ≪ ½, where it is equivalent to ρ_off ≤ A₂. Added to phase_diagram §1d.
- **Item 102: LEAN OK.** CondBound.lean: weighted-sum monotonicity (axiom-free) plus decide-checked ladder weight sums, the finite arithmetic of the conditional bound on s_n. Done while item 99 (exact m = 10) runs.
- **Item 99.** The m = 10 exact run was too slow (more than 2 CPU-hours, pure Fractions) and was stopped. The exact box stays m ≤ 9.
- **Item 100: FALSIFIED.** The comparison does not extend to exact-distance states: 4z fails (diagonal leak), and translation-type fails at 8/252 (worst −26z+3).
  - T_j is singled out as the multiplication by 4^j in u = 3z+1. Items 103 (conjecture U, u-multiplicative states) and 104 (integer exact rewrite) queued.
- **Item 101: PASSES (not falsified).** The A₂-adapted comparison holds at θ = 0.4226, 0.45, 0.48 with no late increase.
  - Below ½ the off-diagonal K_m(T_j) is flat in m while Q_m grows at A₂, so the bound binds only at the first separation m = v₃(j)+1.
  - Peak ratio there: 0.891 (θ = 0.48, v = 9), creeping up with increments ×0.8 toward about 0.91 (INFERENCE).
  - Item 105 queued: first-separation ratio ρ_v(θ) across all θ.
- **Item 103: FALSIFIED, and the important correction of the night.** Conjecture U is equivalent to the ladder comparison over ALL j: 4 generates 1+3Z₃, and T_j depends only on j mod 3^m, so the all-j check is an exhaustive residue scan.
  - At θ = ½ the all-j form is FALSE. Exact counterexample K₆(T₁₂₀) − Q₁ = +0.011148 (Fractions); exact v₀ violation at m = 7, j = 937; 262/59048 residues at m = 10.
  - Exhaustive m ≤ 10: zero violations at 0.45, 0.48 (adapted), 0.55 and 0.6.
  - What survives: the truncated hypothesis (j ≤ m+1) gives sup R ≤ 0.688 + 1/6 < 0.86 (PROVED), and is VERIFIED to m ≤ 17. The smallest violator is ≥ 120.
  - phase_diagram §1d and sigma_status corrected. Items 106–108 queued.
- **Item 107: LEAN OK.** `trunc_bound` and `tail_check` in CondBound.lean formalize the arithmetic of the corrected (truncated) implication H_trunc ⟹ sup R ≤ 0.86.
- **Item 105: PROVED + LEAN.** First-separation identity 2K_{v+1}(T_j) = 3Q_v − Q_{v+1} for v₃(j) = v, any law. T_j mod 3^{v+1} is a top-digit shift, and (a+b+c)² = Σa² + 2e₂.
  - So the first-separation comparison is just Q monotonicity. ρ_∞ = (3−A₂)/(2A₂) below ½ (data match: 0.4276/0.4286 at 0.3), 1 above.
  - FirstSep.lean (`sum_sq3`, `first_sep_le`, `shiftOK`).
- **Item 109.** Clean-regime decomposition PROVED + VERIFIED (≤ 6e−14): for m ≤ 2v+1, K_m(T_j) = (3Q_v − Q_{v+1})/2 + C, with C a low-digit/top-block correlation, so the comparison ⟺ C ≤ R_{v+1}/2.
  - No violations in the clean regime; max C/threshold 0.67 at ½.
  - Caveat: H_trunc lives mostly in the twisted regime m > 2v+1. Item 110 queued: multiplicative-character expansion K_m(T_j) = Σ_χ|μ̃^(χ)|²χ(4)^j.
- **Items 110 + 106.** The ladder overlaps are an autocorrelation: K_m(T_j) = Σ|ν̂_k|²cos(2πkj/3^m) on ⟨4⟩ ≅ Z/3^m, with Q_v the subgroup mean (PROVED). Shell decomposition K = (3Q_v−Q_{v+1})/2 + Σ_{c≥v+2}S_c(j).
  - One FFT per level gives the exhaustive scan to m = 14 in seconds.
  - CORRECTION: the all-j form also fails at θ = 0.52 (from m = 11). Clean at 0.45/0.48/0.55/0.6.
  - H_trunc exhaustively VERIFIED for m ≤ 14 (smallest violator 366 at ½). The v₀ sup looks saturating (INFERENCE).
  - Items 111–113 queued.
- **Items 104 + 108.** Exact integer law (no gcds; 7 s to level 10). H_trunc exactly certified for every m ≤ 10 (m = 10: worst +0.034194 at j = 9).
- **Item 111.** Radix-9 split FFT to m = 16 (peak 1.49 GB). H_trunc exhaustively VERIFIED for m ≤ 16 at ½ and 0.52 (smallest violators 366 and 3036). All-j worst margins at ½ look saturating (v₀ −0.083, v₁ −0.117).
- **Item 112.** Shells are level-independent, so S_m(j) = K_m(T_j) − K_{m−1}(T_j). Fixed-j tails converge geometrically for θ ∈ [0.48, 0.6].
  - CORRECTION: H_trunc is eventually false (j = 366 at m ≥ 365, INFERENCE). Replaced by H_δ (all j, additive slack δ): sup R ≤ 0.688 + 2δ/3; data allow δ = 0.12.
  - Items 114 (uniform-in-v excess) and 115 (LEAN H_δ) queued.
- **Item 113.** All-j failure window at m = 14 is [½, θ₂), θ₂ ∈ (0.52, 0.53); none at 0.49, 0.495, 0.53, 0.54. New law14 files at 7 θ values (scratchpad e97).
- **Item 114: H_δ not falsified.** Per-class excess has onset m₀ ≈ v+7 and a v-independent age profile (INFERENCE: stationarity, so sup δ ≈ 0.12–0.15 and sup R ≤ 0.79, CONJECTURE).
  - CORRECTION: clean-regime violations exist for v ≥ 5 (item 109's no-violation claim was a small-m artefact).
  - Item 116 queued.
- **Item 115: LEAN OK.** `wsum_add_const` (no axioms) formalizes H_δ ⟹ R_n ≤ 0.688 + 2δ/3.
- **Item 116.** Stationarity holds: the excess at fixed depth beyond v is flat in v (v ≥ 2) and shifts down smoothly toward the window edge. Items 117 (right-edge drift) and 118 (angular shell profile) queued.
- **Item 117.** Pre-registered onset at 0.53 by m = 16 FAILED (still clean). The edge extrapolates to θ₂(∞) ≈ 0.525.
- **Item 118.** σ = 2/3 + Σ_c ρ_c with ρ_c = R_{c+1} − R_c = 2∫h dP^{(c)} (PROVED/VERIFIED). Shell spectra equidistribute in angle.
  - The shell discrepancy plateaus at about 0.13, so H_δ cannot be proved shell-by-shell; it needs cross-shell phase incoherence.
  - Items 119–120 queued.
- **Item 119.** The ladder excess is a tree martingale (zero-sum children, orthogonal shells; PROVED). Spread ~3^{−c/2}; the BRW prediction 0.447 matches the actual max 0.4065. Heavy-tailed increments. Item 121 queued.
- **Item 120.** The shell identity holds for all θ (PROVED/VERIFIED). Angular equidistribution of the shells is universal; the ½ transition is a shell-mass effect (∝ A₂^c).
- **Item 121.** The heavy tails are each shell's coarse angular profile (resolution 3^4–3^5, stationary ~10% non-uniformity). A uniform Chernoff bound fails (max log-mgf grows like 3^{c/2}; the mean is constant). Items 122–123 queued.
- **Item 122.** Coarse shell profiles are stationary in a frame rotating by ×(−1/2) per level (best rotation a = −1/2 mod 3^d at every c; rotated TV → 0.019). Non-uniformity 12–15% fixed. Item 124 queued (derive it).
- **Item 123.** Shell level-independence PROVED exactly (F_{m−1}(k) = F_m(3k)).
- **Item 124: FALSIFIED at fine resolution.** The ×2 rotation is coarse-only (d ≤ 5); fine shell structure is unrelated between levels. Items 125–126 queued.
- **Item 125 (e156).** The digit-side conditional spectrum W_v converges geometrically (≈×0.82/level, θ=½ and 0.6) to a v₃(k)-orbit-constant limit (coarse angular equidistribution). The deviation is transported by k↦2k on the top-block frequency; the low-digit class is not relabelled (correcting the queued hypothesis). The transfer operator is not derived (GAP). Items 127–128 queued.
- **Item 126.** sigma_status.md consolidated: the 103–125 chain and a logic map. e157 spot checks pass all 7 PROVED identities. The negative control shows that identities 1–5 are structure-free (true for any measure); Collatz content enters only via the overlap formula and the shell identity. The remaining gap is the coarse profile derivation (item 127).
- **Items 127–128 (e158).** The digit-side spectrum satisfies W_v = D W_{v−1} + X_v exactly (branch decomposition). The u₀-marginal of D is diagonal in the characters of ⟨2⟩, with relative eigenvalues |ĝ(2πr/ord)|, ĝ the characteristic function of the squared-geometric law of a (PROVED; VERIFIED ½/0.6, L=3/4). The slowest mode is 0.974 (½, L=3), so the 0.82 rate is FALSIFIED as asymptotic: it is pre-asymptotic and rises to 0.892 on law17 (pre-registered). The gap closes like 9^{−L}. The ×2 rotation is transport by 2^{−a} with a=1 dominant (ω₁ = 1−θ²). Items 129–130 queued.
- **Item 127 LEAN.** `DigitOp.lean`: branch top-block identity, generators mod 27/81, lift bijection mod 27, geometric weight sum. Compiles; standard axioms only.
- **Item 129 (e159).** The coarse shell profile is exactly the u₀-twisted digit spectrum (VERIFIED ≤6e−15). Item 122's 'stationary' profile is FALSIFIED: it decays geometrically at d=2,3 (½: 0.78, 0.94; 0.6: 0.645, 0.89), slowly at d=4. D alone decays at |ĝ| (r=2); the cross-branch inflow X sustains the profile and sets the rate. Corrected item 127: only even characters are excited (slowest 0.910). Item 131 queued.
- **Item 130 (e158).** X's non-constant part decays at ≈1−θ² (0.751/0.733/0.66 at ½/0.52/0.6), not at the sigma slow-mode rate (FALSIFIED by ≈0.1). d=2 twisted rates fit max(D, X); d=3 does not (item 132).
- **Item 131 (scoped, e160).** X decomposes exactly into a θ²-tower over the (1, 1+2s) cross terms (PROVED via β_{a+1} = θβ_a(2·); VERIFIED). (1,3), the near-T₁ sector, carries 93–99% and decays at ≈1−θ² (±0.02, INFERENCE). Item 133 queued.
- **Item 132 (e159, e161).** The d=3 twisted rate is D's r=2 mode: law17 rate 0.9157→0.9124 (pre-registered decline toward 0.910 CONFIRMED). D is nilpotent on the u₀-dependent part, giving non-normal transients (θ=0.6: 0.885 > 0.842, item 134). 1−θ² for X: passes at 0.4, inconclusive at 0.7. Net: the coarse profile rate = max(|ĝ| r=2, X) → 1 with resolution.
- **Item 133.** The T₁ sector (source of X) has no self-loop. Its predecessors are odd-dilation affine states only (PROVED, brute force, LEAN `t1_pred_parity`). The 1−θ² self-loop explanation is FALSIFIED; the rate stays an empirical inference.
- **Item 134.** Pre-registered turnover CONFIRMED on law16_0.6 (peak 0.8847 at v=11, then declining). Item 135 queued (cross-θ test of the X rate via the d=2 profile).
- **Item 135.** The pre-registered TV test of the 1−θ² X rate is FALSIFIED (window pre-asymptotic). Linear diagnosis: X's own rate = 1−θ² ± 0.01 (θ=0.3–0.5). Item 136 pre-registered before running.
- **Item 136.** Pre-registered law17 d=2 rate CONFIRMED (0.7545, 0.7492 ∈ [0.745, 0.762]). Caveat: v=15 = 0.7437 is still falling below 1−θ²; the asymptote is undecided.
- **Item 137 (e162, LEAN).** Mechanism for X's 1−θ² rate CONFIRMED (pre-registered). The 2Z+1 dilation state has a unique single-branch self-loop (weight 3p₁², relative ω₁ = 1−θ²) and feeds the identity sector via 2Z+1 →(2,1)→ T₁ →(1,3)→ identity. Its refined non-constant part decays at 1−θ² ± 0.02 (½, 0.6). So the coarse shell profile and the s_k slow mode go through the same pair state.
- **Item 138 (e163).** The 2Z+1 inflow is orbit-constant at the refined level (non-constant share ≤ 0.1%). The self-loop carries the digit structure (98.5% at ½) and 3p₁² of the mass. This separates the mass and increment part (slow mode) from the non-uniform part (1−θ², which reaches the coarse profile).
- **Item 139 (e164–e166).** A closed three-sector model (2Z+1 → T₁ → identity, exact class-level maps) iterated from truth at v₀=6 reproduces the d=2 coarse-profile rate to ≤0.003 through v=15 on law17 (pre-registered, CONFIRMED), including the dip below 0.75. LOOP's relative eigenvalues are exactly 1−θ² (PROVED). Model asymptote 0.75 after a damped transient (minimum 0.732 at v=20). Items 140–142 queued.
- **Item 140.** The closed model at d=3 is FALSIFIED (pre-registered). Diagnosis: at ½ the dropped 2Z+1 inflow is the whole error (with the true 2Z+1 sector the miss is ≤0.002); at 0.6 T₂ and other T₁ predecessors also matter. Items 143–144 queued.
- **Item 141 (e167).** The resolvent formula for the forced regime matches the closed model to 0.3% at v=40–45. The asymptotic coarse profile (d=2) is a fixed resolvent image of the 2Z+1 digit non-uniformity, decaying at exactly 1−θ².
- **Item 144.** At θ=0.6, d=3, T₂ is not the missing piece (≤0.004). With the true T₁ sector the miss drops 0.023 → ≤0.007, so T₁'s other predecessors (2W+3, 8W+5, (W+1)/2) are what A must include. Item 145 queued.
- **Item 142 (rescoped, e168).** The clean-regime excess is a coherent sum over resolutions. The worst j attains the all-j maximum at every d simultaneously (½ and 0.52). Per-d maxima peak at d=4 (≈0.065), stationary in v for d≥4. Violations occur when the sum exceeds (Q_{v+1}−Q_v)/2. Extrapolated sup excess ≈ +0.1 (INFERENCE). Items 146–147 queued.
- **Item 145 (e169, LEAN).** Refined halving: G^{T₁}_w(Y/2,δ) = θ·G^{2Z+1}_w(Y,δ) exactly (VERIFIED 1e−8). The model is two-sector (identity, 2Z+1). The exact predecessor decomposition shows the only missing piece is the non-constant inflow into 2Z+1, from (Z+1)/2 (which has a b=2 self-loop), 8Z+5 and 2Z+3.
- **Item 143.** Closing the 2Z+1 inflow: the scalar-slaving hypothesis is FALSIFIED (the inflow is ⟂ to the loop image). The inflow comes from (Z+1)/2 (= transposed 2Z−1, the sigma slow-mode chain), 8Z+5, 2Z+3, … No finite closure yet; item 148 queued.
- **Item 147 (e170).** The pre-registered per-d maxima at v=8 are FALSIFIED (d4 0.0575 just out of range; the worst j misses the d3 max). The decay front moves to larger d as v grows. The worst excess +0.026 at (8,17) persists; H_δ with δ ≈ 0.03–0.04 stays consistent (CONJECTURE). Item 146 is blocked on 148; items 149–150 queued.
- **Item 148 (e171).** The multi-state closure is FALSIFIED. The predecessor graph is an open tree with only two loops (2Z+1, (Z+1)/2), so no finite state set closes (item 73 at the digit level). The 2-state model stays the best finite description. Item 146 is not pursued.
- **Items 149–150 (e170).** The decay-front prediction at v=9 is FALSIFIED (small misses; d5 flat). The clean-regime Σ-max bound minus base plateaus at ≈+0.03 for v=6..9 and the actual worst excess is ≤ +0.026. The tail-inclusive clause fires (non-clean shells). The δ≈0.12 excesses live at small v / non-clean. Items 151–152 queued.
- **Item 151 (e168).** The small-v excess (δ≈0.11) lives in low conductor shells c=3..6, not in coherent sums (FALSIFIED at v=0,1). New reduction (PROVED from earlier steps): H_Ψ (Σ_c S_c(j) ≤ Ψ·max s) with Ψ < 3/2 ⇒ sup s < ∞. Data suggest Ψ ≈ 0.6 (CONJECTURE). Items 153–154 queued.
- **Item 152.** Consolidated items 142–151 into sigma_status. The logic flow is now: overlap → shell decomposition → H_δ/H_Ψ; GAP split into (a) a clean-regime tree-sum bound and (b) finitely many low conductor shells. Corrected the item-140 table row (0.6 miss = T₁ predecessors, not T₂).
- **Item 153 (e172).** Exhaustive Ψ scan: sup Ψ = 0.620 at m=15, argmax always v=0, increments shrinking ×0.78, extrapolating to ≈0.64. The falsification (>1.2 / trend past 1.5) did NOT fire; H_Ψ is consistent with a factor-2.3 margin (CONJECTURE).
- **Item 154 (LEAN).** PsiBound.lean: `psi_bound` (running-max induction, integer-scaled; axioms propext and Quot.sound only), translation validated numerically. Conditional on H_Ψ with Ψ ≈ 0.64: sup s ≤ 1.20.
- **Items 155–156 (e173).** For m=8..15 the v=0 sup runs along one 3-adic integer j* (each argmax lifts the previous). Its shell series is 0.027, 0.115, 0.043, 0.079, … with tail ratios 0.71–0.81 (pre-registered band CONFIRMED), extrapolating to Ψ_∞ ≈ 0.635. Lineage-switch risk queued as item 159.
- **Item 157 (e174).** Exact rational low-conductor certificate for m≤8: v=0 Σ_{c≤8} S_c ≤ 0.358256846122, v=1 ≤ 0.292471538049. Float agrees to ≤5.6e−10. H_Ψ at v≤1 reduces to a fine-tail bound Σ_{c≥9} ≤ 0.64 (observed ≈0.065). Item 158 rescoped (most of it is already covered by item 103).
- **Item 158 (rescoped, e172).** The comparison survives at 0.45 (adapted), 0.55 and 0.6 for m≤14. I self-corrected the 0.45 criterion: the absolute form is the wrong object below ½. sup Ψ saturates at 0.25 (0.6) and 0.36 (0.55), versus ≈0.64 at ½ with slow ×0.78 convergence (critical slowdown, INFERENCE). Item 160 queued.
- **Item 159 (e175–e177).** FALSIFIED. A near-T₁ path j*₁ = 1+2·3⁸+3⁹+… has flat shells ≈0.012 for c=11..17, while j*'s decay ×0.76. The all-j sup may be unbounded, so the all-j H_δ/H_Ψ are at risk and item 153's →0.64 is withdrawn. s_k is unaffected: truncated H_Ψ,trunc (j≤n) still closes the induction. Items 161–162 queued.
- **Item 160 (e175).** Leader tail ratio is monotone toward ½ (CONFIRMED). The near-T₁ gain ≈ κ(θ)·s_c (κ≈0.035 at ½ → 0.015 at 0.6) decays at A₂, so at ½ (A₂=1) it does not decay: the critical point is where the all-j uniform forms can break (INFERENCE). Items 163–164 queued.
- **Items 161+164 (e178).** Near-T₁ plateaus end at c=2k+1 (k=4–7 visible) with heights ×0.745 per k (≈1−θ²?), so the near-T₁ contribution is bounded (max ≈0.35 at k=4 < 0.42 for j*). Item 159's 'unbounded' reading is withdrawn and 153's →0.64 restored as INFERENCE. 164's criterion was ill-posed (noted). Item 165 queued (off-½ test of 2k+1 and 1−θ²).
- **Item 162 (e179).** H_Ψ,trunc: Ψ converged to 0.2995 (J=m+1) and 0.338 (J=3m) to m=17, max 0.493 at J=10m; not falsified. Conditional sup s ≲ 0.86. The δ=0 form at J=10m is nearly violated (m=14, j=131, +0.0045).
- **Item 163.** The pre-registered near-T₁ law at θ=0.53 is CONFIRMED on all 3 counts (ratio 0.919 vs A₂ 0.922, κ 0.03, leader 0.676). κ(θ) is smooth: 0.035 → 0.015 over ½ → 0.6.
- **Item 165 (e178).** Off ½ the near-T₁ plateau ends at 2k+1 (CONFIRMED). Height law (b) as written MISSES on raw heights. After s_c-normalization, heights scale as (1−θ²)^k at ½, 0.53 and 0.55 (post hoc): separable law S_c ≈ g(c−k)(1−θ²)^k s_c. Items 166 (pre-registered at 0.52) and 167 (structural cross-correlation proof) queued.
- **Item 166.** The pre-registered separable near-T₁ law at θ=0.52 is CONFIRMED 3/3: S_c ≈ g(c−k)(1−θ²)^k s_c for k+1≤c≤2k+1, with g θ-independent to ≈5%.
- **Item 167 (e180, CrossSep.lean).** PROVED: the 2k+1 boundary (ε(u₁+u₂)=ε(u₁)+ε(u₂)+3^{k+1}ε(u₁)ε(u₂), LEAN) and the ladder group law (LEAN). Near-T₁ values are cross-correlations of (T₁*μ, μ). The zero-sum holds to 9e−16, so the jump is the antisymmetric part J_k, with |J_k| ×0.75 at ½ and alternating sign. Items 168–169 queued.
- **Item 168 (e180).** The original test was defective (it fired on data already seen). The genuine pre-registered test at θ=0.53 is CONFIRMED: J_k/s_{k+1} ∝ (−(1−θ²))^k, normalized ratios −0.712..−0.731. The derivation is re-queued as item 170.
- **Item 169.** Consolidated items 151–168 into sigma_status: reduction (PROVED+LEAN), data (Ψ_trunc ≈ 0.30), mapped all-residue structure (identity and T₁ clean regimes, 2k+1 PROVED), and a GAP (i)–(iii).
- **Item 170 (e181).** DERIVED the near-T₁ jump law: an exact predecessor identity for the top-digit antisymmetric part J (item-80 corollary, VERIFIED ≤4e−10, LEAN parity). All b′ odd ⇒ sign flip. J_k = −3(1−θ)²J_{k−1} + R_k with |R|/|J| ≤ 1.5% at k≥6, J^{T₁} = θJ^{2Z+1}, and 3(1−θ)² = (1−θ²)A₂. Items 171–172 queued.
- **Item 171 (e182).** The antisymmetric inflow is tree-controlled in the data: sup_P |J^P|/|J^{2Z+1}| ≈0.5 with no growth, and the absolute one-step bound is 1–6% of |J|. A worst-case-C bound does not close (0.75+0.29 > 1), so this is a GAP. A dedup self-correction is noted.
- **Item 172 (e183).** FALSIFIED: plateau heights are not a loop recursion along the greedy path. The plateau is max(S₀, −S₀/2+|J|) over children, the path changes state each level, and the per-state identity stays exact with one dominant predecessor. The plateau mechanism remains open; item 173 queued.
- **Item 173 (e184).** The dominant predecessor chain on the plateau is (2,1)·(1,1)^≈(k−1). β unwinds one 3-adic digit per loop step (PROVED, LEAN loop_unwind) and the step count is independent of c, so the (1−θ²)^k heights are (3p₁²)^{k−1} and the plateau is flat (INFERENCE). The pre-registered distance clause fired. Item 174 queued.
- **Item 174.** PROVED the entry offset v₃(β_P−β*) = k−1 (LEAN entry_offset + LTE), so the chain makes exactly k−1 loop steps. The exit-J pre-registration FIRED (outlier where J≈0; 15% drift), but exit values are θ-independent to ≤7%. Items 175–176 queued.
- **Item 175.** Consolidated items 170–174 (near-T₁ mechanism) in sigma_status. ROADMAP side branch now records the H_Ψ,trunc reduction and states that the s_k line is upper-tail side-branch work, not on the (MIN)→G path.
- **Item 176.** Identity neighbourhood: every (b,b) loop unwinds one digit (LEAN loop_unwind_b) with total weight A₂ (=1 at ½), explaining the v-stationarity of the per-d maxima. The d-decay (normalized 0.77/0.74 at ½/0.55) is a different, nearly θ-flat rate; 'not loop-explained' is not falsified (narrowly). Item 177 queued.
- **Item 177.** The identity-neighbourhood d-rate (normalized 0.774/0.742/0.712 at ½/0.55/0.6) is not θ-flat, not |ĝ|², and not 1−θ². The pre-registration FIRED on its second clause. A post-hoc fit 0.774·A₂^0.3 goes to the out-of-sample test, item 178.
- **Item 178.** The post-hoc d-rate fit passes at 0.52 but FAILS at 0.7, so it is withdrawn. The normalized identity d-rate is 0.774→0.762→0.742→0.712→≈0.70 over θ=½…0.7, levelling off; its mechanism is unidentified (GAP). Item 179 queued.
- **Item 179.** FALSIFIED: the identity d-rate is not a single-shell resolution rate. At fixed c the rate is 0.815/0.780 (½/0.6) against 0.774/0.712, with the ½ miss borderline. The fixed-v rate is exactly the resolution rate times the fixed-d level drift (0.987/0.953). The d-decay is cancellation, not amplitude: A ≤ 2TV holds but TV rises with d. Twisted duality VERIFIED at d=4..7; LEAN phase_reduction. Items 180–182 queued (uniform-in-c envelope first).
- **Item 180.** Uniform-in-c envelope E(d)=max_c A(c,d): sup at c≈2d+1..2d+2, so clause (a) (c≤2d+1) FAILS marginally at ½, d=4 (0.19%). It decays at mean ratio 0.81 (½) / ≈0.73 (0.6). The decoupled envelope sum is ≈1.0 < 3/2 at ½ (INFERENCE: tail extrapolated, E(7) censored at c=14). Item 183 queued (law17 via twisted duality).
- **Item 181.** Fixed-c resolution decay for d≥4 is NOT falsified at 0.52/0.55 (max 0.869/0.845 ≤ 0.92). But the ratios drift up with c (d4→5: 0.69→0.83; d3→4: 1.06→1.76), so it is not uniform in c and is the wrong lemma form. The envelope E(d) is the right object (item 183).
- **Item 182.** Consolidated items 176–181 (identity neighbourhood) in sigma_status: proved structure, why amplitude bounds fail (decay in d is cancellation), the envelope E(d) as the uniform object (decoupled sum ≈1.0 < 3/2, INFERENCE), and GAP (i)–(iv).
- **Item 183.** law17 via the twisted duality (validated against law14 to 1e−7): E(7) = 0.0643 is final at c = 14, so the location clause FAILS (item 180's 'censored' caveat was wrong). The decay clause holds: E(8)/E(7) = 0.753 and E(9)/E(8) = 0.752. Envelope sum ≈ 0.96 < 3/2 (INFERENCE). The ratios ≈ 1 − θ² are post hoc; item 184 tests them at 0.52 and 0.6.
- **Item 184.** Pre-registered: the identity envelope ratio E(8)/E(7) = 1−θ². CONFIRMED at 0.6 (0.641 vs 0.640, uncensored); consistent at 0.52 (0.732 vs 0.730, censored); ½ gave 0.753 (post hoc). It is the same factor as the near-T₁ depth law (INFERENCE). Item 185 (θ=0.4, 0.7) queued.
- **Item 185.** Envelope rate 1−θ² CONFIRMED far out at 0.7 (0.520 vs 0.510, uncensored; |ĝ|² excluded by ½ and 0.6). INCONCLUSIVE at 0.4: the sup over c is still rising at c=16 (censored). Running record: ½ 0.753, 0.52 0.732, 0.6 0.641, 0.7 0.520. Items 187–188 queued.
- **Item 186.** ROADMAP side-branch line and sigma_status updated: both neighbourhood rates (near-T₁ depth, identity envelope) = 1−θ² per digit (INFERENCE, pre-registered at 0.6 and 0.7); decoupled identity envelope sum ≈ 0.96 < 3/2 at ½.
- **Item 187.** New generator e187 (bit-exact against e90). With non-geometric weights (0.5, 0.1, tail 0.5) the identity envelope E(8)/E(7) = 0.781, against the pre-registered (1,1)-loop share p₁²/Σp² = 0.798; the rivals P(a≤2) = 0.60 and p₁/P(odd) = 0.65 are excluded. Near-T₁ heights are consistent (≈0.80, post hoc). Items 189 ((1,1) loop vs heaviest loop) and 190 (mechanism) queued.
- **Item 188.** θ = 0.4 on law17: the sup over c is finite, peaking at c = 2d+2 (E(7) = 0.0815 at c = 16; A(17,7) is lower). E(8)/E(7) ≥ 0.830 (censored) and E(7)/E(6) = 0.831, against 1−θ² = 0.84.
- **Item 189.** FALSIFIED both readings. With p₂ > p₁ the identity envelope ratio is 0.820 and rising (0.44→0.62→0.82), against p₁²/Σp² = 0.33 and p₂²/Σp² = 0.59. Item 187's (1,1)-loop reading is refuted as a general law; the geometric 1−θ² result stands, with its mechanism open. Item 191 (law17 asymptote + near-T₁ on the same weights) queued.
- **Item 190.** FALSIFIED H_unwind: loop-only paths carry L/S = 0.70–0.75 of the identity envelope at d = 5–7 (0.36 at d = 4), so the X inflow carries ≈25–30%. The loop endpoints are exactly all unit translations mod 3^d, so L is the non-uniformity of a multiplicative unit walk. Item 192 queued.
- **Item 191.** Weights b (p₂ > p₁): the envelope ratio does not settle by d = 9 (0.820 → 0.556, oscillating; FALSIFIED settling), and near-T₁ has no clean plateau law. So the 1−θ² picture is specific to geometric / p₁-dominant weights (INFERENCE). Item 193 (consolidation) queued.
- **Item 192.** The loop-only share of the identity envelope is stable at 0.70–0.75 (d=5..8; 0.701 at d=8, pre-registered). The unit-walk non-uniformity decays only ≈0.95/digit (FALSIFIED as the rate source), so the decay sits in the unit-translation shells S_d(z+u), which are the v=0 / near-T₁ family.
- **Item 193.** Consolidated items 183–192 (identity envelope) in sigma_status: table, logic flow, GAP (i)–(iv). Items 194 (unit-translation shell rate, 1−θ² vs √(1−θ²)) and 195 (side-branch status note) queued.
- **Item 194.** The unit-translation shells do NOT decay: T(d) → 0.189 (½) / 0.229 (0.6), stationary, attained at u → ±1/4 in Z₃. Both pre-registered rates (1−θ², √(1−θ²)) are FALSIFIED. So the identity envelope's decay is a walk-profile overlap effect, and any proof must use that overlap. Item 196 (why ±1/4) queued.
- **Item 195.** ROADMAP §5 has a side-branch status note: the s_k/σ branch (items 56–194) is at diminishing returns, and its best result (rate 1−θ², INFERENCE) would not advance (MIN)/KL-conj/G even if proved. Open (MIN) items are listed. Item 196 (side branch) is held pending the user's redirect decision.
- **2026-12-19, loop fix.** The user flagged the overnight commits as a loop. Cause: the cron prompt's 'append new items and continue' rule fed the queue, so items 175–194 drifted on the side branch. Fix: guardrails at the top of QUEUE.md (ROADMAP node per item, 10-item unattended budget, items appended only at checkpoints, scope flag = stop). The old cron is cancelled; Night 2 queue (items 197–202) is on the (MIN) path.
- **Item 197** [(MIN) I22]. The affine constant is not special: for unit c, μ_c = (×c)_*μ_1 (PROVED; VERIFIED to 1.5e−16 for c = 5, 7, 2, −1; LEAN AffineConst.lean). So the I22 'without −1' toy test is vacuous; ×2^a on a unit constant is the operative ingredient.

## 2026-12-19 — Item 198 [(MIN) §5 step 3, Exp 32]: exact lift imbalance along the thinnest chain (e191, law17_0.5)

- **Method (exact law, VERIFIED).** D_n = 2·3^{n−1}μ_n on units. The three lifts average exactly to D_n. Here η_n = 1 − (min lift)/D_n. The chain is the reductions of the level-16 argmin x₁₆ = 25535977 (D₁₆ = 0.02862). This replaces Exp 32's approximate evaluator.
- **Data (VERIFIED).**

  | n | 9 | 10 | 11 | 12 | 13 | 14 | 15 |
  |---|---|---|---|---|---|---|---|
  | η_n | 0.141 | 0.138 | 0.036 | 0.084 | 0.047 | 0.023 | 0.080 |
  | n·η_n | 1.27 | 1.38 | 0.39 | 1.01 | 0.61 | 0.33 | 1.19 |

  The chain takes the **losing lift at every level n = 9..15** (and at n = 7).
- **Pre-registered** (QUEUE commit 3f12073): n·η_n stays in [0.8, 2.0] for n = 10..15.
  - **FALSIFIED** pointwise: 3 of 6 values are below the band. η fluctuates by a factor of 6 between neighbouring levels.
  - The stated falsification clause (a *monotone* trend outside the band) did not fire. Neither reading is clean.
- **Averaged (VERIFIED arithmetic).** Since the chain always takes the losing lift, Π_{n=10}^{15}(1 − η_n) = D₁₆/D₁₀ = 0.652. That is a mean η of 0.069, or a mean n·η ≈ **0.82** at n ≈ 12.5.
  - This is the same order as the least-atom exponent (min D_n ~ n^{−0.76}, phase_diagram §1c), as it must be, since the chain ends at the argmin.
- **Correction to Exp 32 (VERIFIED).** Its "η ≈ 0.15 on levels 7–11" was an overestimate by the approximate evaluator: the exact mean is 0.096. On levels 12–15 the exact mean is 0.059, inside Exp 32's unconverged 0.044–0.069.
- **Reading (INFERENCE).**
  - Pointwise, η_n is too erratic for a per-level law. On average, η ≈ 0.8/n.
  - That is non-summable, i.e. a polynomially decaying minimum, consistent with every earlier least-atom fit. This does not support CONJ A (positive infimum). It does not refute it either, since n ≤ 16.
  - For a proof of (MIN) this means the thinnest chain loses a fraction ~c/n per level with c < 1. A (MIN)-type statement needs only Π(1 − η_n) ≥ n^{−A}, i.e. Σ η_n ≤ A log n. **The data are comfortably inside that (Σ_{n=6}^{15} η_n = 0.86 vs log(15/6)·0.82 ≈ 0.75).** The quantity to bound is the *average* loss per level, not the pointwise one.

## 2026-12-19 — Item 199 [(MIN) I24(b)]: is Collatz strictly inside the thick phase? UNINFORMATIVE at n ≤ 14 (e192, law14)

- **Data (VERIFIED).** min D_n for n = 7..14 at θ = 0.35, 0.40, 0.42, 0.44, 0.45, 0.48, 0.5, 0.55 (e192 output).
  - At ½: 0.0514 → 0.0313. Fitted polynomial exponent −0.77 (window 9..14), matching phase_diagram §1c.
  - At 0.35: 2.7e−3 → 4.7e−4.
- **Fits (VERIFIED).** On the window 9..14 the polynomial fit beats the exponential fit at **every** θ. The RSS ratio exp/poly is 2.05, 1.95, 1.92, 1.90, 1.88, 1.83, 1.74, 1.43 for θ = 0.35 … 0.55. On the window 7..14 it is ≈ 1.0–1.3, and θ = 0.35 is a tie (0.96).
- **Pre-registered** (QUEUE): θ_min ∈ [0.38, 0.45]; falsified if the exponential fit wins at any θ ≥ 0.45.
  - **NOT falsified** (it never wins). But the prediction placed the exponential regime below 0.38, and it is not found there either.
  - **The test is uninformative:** the discriminator is almost θ-independent, so it measures the window's curvature, not the decay law.
- **Break attempt: local exponents (VERIFIED from the same data).** Two-step local exponents d log D/d log n for n = 7..12:
  - 0.35: −1.80, −2.77, −3.68, −3.06, −2.10, −2.70;
  - ½: −0.58, −0.94, −1.01, −0.77, −0.50, −0.78.
  - The **same oscillation shape at every θ**: steepest at n = 9, flattest at n = 11.
  - No monotone steepening, which is the exponential signature, appears even at 0.35.
- **Consequences (INFERENCE).**
  - (a) Exp 70's "exponential wins for θ ≤ 0.35" is window-dependent and not robust. Weakened.
  - (b) At n ≤ 14 the least-atom series is dominated by a θ-independent structural oscillation, plausibly the wandering argmin (phase_diagram §1c). θ_min cannot be located by curve fitting.
  - (c) A "robust MIN with margin" (θ_min < ½ strictly) needs a structural argument, not more levels. Two more levels (law16) would not change (b).
- **2026-12-19, scope flag: grind paused, awaiting user.** The user objected to markdown-only output with no proofs. I asked them to choose: proof-only attempt at the polynomial floor (with a Lean fallback), or stop. Item 200's computation is not run until they decide.

## 2026-12-19 — Item 203 [(MIN) doubling]: the doubling ratio R_k = min_x D_{2k}(x)/D_k(x) (e193)

- **Data (VERIFIED, exact laws).**

  | k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
  |---|---|---|---|---|---|---|---|---|
  | ½ (law17) | 0.286 | 0.219 | 0.183 | 0.179 | 0.165 | 0.142 | 0.139 | 0.131 |
  | 0.6 (law16) | 0.435 | 0.427 | 0.408 | 0.433 | 0.437 | 0.425 | 0.438 | 0.446 |

  - Sanity check: R_k ≤ m_{2k}/m_k holds throughout (½: 0.57 at k = 8).
  - The minimizing x is the same at both θ for k = 2, 3, 5, 7 (35, 53, 3401, 2694383).
- **Pre-registered** (½): R₈/R₅ ≥ 0.8. **FALSIFIED marginally (0.795).** The clause "every step < 0.9" did not fire: the steps are 0.98, 0.92, 0.86, 0.98, 0.95.
- **Key observation (PROVED, elementary; formal core is item 204).**
  - m_{2k} ≥ R_k·m_k, so m_{2^j} ≥ m₁·Π_{i<j} R_{2^i}.
  - So **any polynomial bound R_k ≥ k^{−A} already gives m_n ≥ n^{−(A/2)log₂n}·C**, which is subexponential, i.e. δ_q = 0. A uniform R_k ≥ c gives a true polynomial floor.
  - The target is weaker than "m_n polynomial": R_k is allowed to decay polynomially.
- **Reading (INFERENCE).**
  - At ½, R_k ≈ k^{−0.45} (k = 4..8), compatible with δ_{1/2} = 0.
  - At **q = 0.6, R_k is flat at ≈ 0.43–0.45**: a uniform doubling constant. T21 needs δ_q = 0 only for q ∈ (½, 1), and there the data support the strongest form.
  - **Doubling inequality conjecture DI(q):** R_k(q) ≥ c(q) > 0 for all k, q ∈ (½, 1). DI(q) ⇒ polynomial floor ⇒ δ_q = 0, and for all q this gives G via T21. CONJECTURE, VERIFIED k ≤ 8 at q = 0.6.
- **Item 204** [(MIN) doubling, LEAN]. `Doubling.lean`: `doubling_pow` and `doubling_floor`, axioms propext, Classical.choice, Quot.sound. Statement: if m is non-increasing and a·m(k) ≤ b·m(2k) for all k ≥ 1, then a^j·m(1) ≤ b^j·m(n) for every n ≤ 2^j, i.e. m(n) ≥ m(1)·n^{−log₂(b/a)}. This is the formal core of 'doubling inequality DI ⇒ polynomial floor'. The instantiation needs only min D_n non-increasing (lifts average to the parent; PROVED) and DI itself (open).
- **Item 205** [(MIN) doubling, theory]. New paper/doubling_route.md. PROVED and VERIFIED (e194, ≤ 8e−7): the affine-average representation f_{2k}(x̄+3^k t) = f_k(x̄)·(P_x̄ f_k)(t). So the doubling inequality DI ⇔ inf of an affine-average operator ≥ c, which reduces to the missing lemma ML ('no conspiracy': the affine images of a point cannot all land in the thin set). The L² route fails at L²→L^∞ (loses 3^k); the failure is documented.
- **Item 206** [(MIN)/T21]. The doubling ratio increases with q: R₈ = 0.259 (0.55; pre-registered ≥ 0.3 FALSIFIED, though flat over the last 3 k), 0.446 (0.6), 0.858 (0.7, rising). At 0.7 the least atom converges to ≈ 0.36 (positive infimum, INFERENCE). q = ½ is the critical point.
- **Item 207** [(MIN) checkpoint]. The doubling route is consolidated (doubling_route.md §7, ROADMAP §5). Self-correction: "positive infimum at q = 0.7" is withdrawn, since 0.96 per doubling is consistent with n^−0.06. ML is recast as Push_k of the thick-set indicator, which is exactly computable. Items 208–212 queued: ML measurement, scale-induction proof attempt, LEAN, argmin structure, checkpoint.
- **Item 208** [(MIN) doubling]. ML measured (e195). The pre-registered pass is degenerate: no thin units at 0.6, so W = the unit-landing weight. NEW shift-Harnack lemma, PROVED + VERIFIED sharp (e196): Push_s(y′) ≥ q^e·Push_s(y). Corollary: backward words never put more than 1/(1+q²+q⁴) of their weight on non-units, uniformly in k. R_k = U·C; C ≈ 1.005 at 0.6 and ≈ 0.49 at ½. The open part is C.
- **Item 209** [(MIN) proof attempt]. No proof; the failure is located (doubling_route §9). The window-shift inequality is PROVED but dominated by the chain rule (0/819 triples). Meta-lemma: lower bounds uniform in the outer length are capped at m_{b+1}/min f₁, so single-step Harnack cannot prove DI. VERIFIED: ρ(n, n+b) increases in n and decreases in b. At 0.6, ρ ≈ Φ(b/n) (scaling, INFERENCE). Target SL(q).
- **Item 210** [(MIN) LEAN]. ShiftHarnack.lean: fold_shift (folded-geometric shift inequality, exact without wrap-around, slack (d/n)^L with it), pushIter_preserves, and shift_harnack. Standard axioms. The Syracuse/dlog translation is checked by hand (GAP noted).
- **Item 211** [(MIN) doubling]. The R_k minimizer is at the heavy atoms −1 / −1/2 at every k (both q); "t thin" is FALSIFIED. R_k is a spike proxy. Thin-parent R♭ ≈ 2× R_k; flat at 0.64 at q = 0.6; at ½ R♭₈/R♭₄ = 0.82 (pre-registration FALSIFIED, drift ≈ k^−0.29).
- **Checkpoint 212** [(MIN)]. 208–211 consolidated (doubling_route §11, ROADMAP §5). Item 200 closed (κ_n increasing to 0.380 at ½; PASS). NEW PROVED reduction: m_{2k} ≥ min(R♭_k(θ), θ·u(q))·m_k, so heavy parents (the spike) are harmless and (MIN) needs only thin-parent doubling DI♭. Items 213–217 queued. Counter reset.
- **Item 213** [(MIN) proof]. The thin-parent reduction m_{2k} ≥ min(R♭_k(θ), θu)·m_k is PROVED and VERIFIED (all k ≤ 8 and θ, at ½ and 0.6). The heavy branch has 5–18× slack. DI♭ ⇒ polynomial floor ⇒ δ_q = 0.
- **Item 214** [(MIN) LEAN]. ThinParent.lean: thin_parent_reduction plus thin_parent_floor (DI♭ ⇒ polynomial floor, checked end to end in core Lean; standard axioms; non-vacuity instance). The hypotheses (S1) and U are hand-translated (GAP noted).
- **Item 215** [(MIN)/T21]. R♭ is flat at 0.55 (≈ 0.46; pre-registration PASSED, 0.968), at 0.6 (0.65), and rising at 0.7 (0.92). At ½ the thinnest parents (θ = 0.25) are flat at ≈ 0.38. DI♭ is plausible across the board (k ≤ 8).
- **Item 216** (data). N_eff (exact, squared-weight recursion) grows 1.44×/level at 0.6 and 1.91× at 0.7, but ≈ 1 at ½ (collision-critical). Thin parents are more diffuse. Missing lemma recorded as CONJ HMD. **Queue closed: the user replaced the rules (standard of truth = Lean + statement audit; Workstream 0).**
- **2026-12-19: rule change by the user.** Standard of truth = Lean + leanchecker + statement audit; no item queues; Workstream 0 outline in paper/workstream0.md. Built experiments/lean_replay.ps1. **E1 LEAN** (Z3Lib.lean: sum_lift, the lift bijection). Its audit found and fixed a weak docstring. The endpoint theorem at θ = ½ now has a fully finite DRAFT proof (Cauchy–Schwarz on the ball 2 + 3ℤ₃, no martingales); it is outlined as E2–E9.
- **2026-12-19, director's orders.**
  - E-chain headline redefined: Q_n via `syr` (PhaseEdgesQ, Mathlib) is unbounded. It uses the exact fold Pfold of Geom(½), with Q₁ = 5/3 checked by hand. The plan is in workstream0.md (E2–E7 plus the headline audit).
  - The cron now works the E-chain only and stops when the headline is LEAN or a lemma fails twice.
  - **paper/bet1_outline.md written (Bet 1: μ_θ ≪ Haar ⟺ θ > θ₁).**
    - Singular side for θ ≤ θ₁, including the boundary, by a new short argument: f_k(Y) ≥ 3^k P(ω|k), plus zero-drift lim sup = +∞, plus Lévy upward. DRAFT.
    - a.c. side reduced, via Tao's head/tail scheme per l-class, to one OPEN lemma GC (gated equal-total L² collision of heads mod 3^n), plus a ROUTINE transfer of Prop 1.17.
  - El Jaouhari import parked.
- **2026-12-19, director's orders (2).**
  - (1) The h(θ) observation is VERIFIED: H/E[a] = h(θ) ≤ ln 2, with equality only at ½. Tao's entropy and injectivity windows are disjoint off ½, so GC must be purely 3-adic. Added to bet1_outline §3.
  - (3) Fresh-agent audit of the singular side, fixed: S6 now gives μ ⊥ m via the m-martingale f_k; S3 uses only finite variance; S4 normalization corrected.
  - (4) Own Lake project at experiments/lean, with Mathlib pinned at 56a00585 and no grh-compact imports. PhaseEdgesQ builds there (1036 jobs, 3.4 GB).
  - **(2) GC kill test (e202, pre-registered in 50a4c9e): NOT KILLED at θ ∈ {0.42, 0.45, 0.48, 0.55, 0.6}, n ≤ 14.**
    - Near ½ the threshold k exceeds n at every feasible n. The DP was extended to k > n, where the invisible inner letters add only multiplicity; this was validated against brute force.
    - E is a step function, flat within strata. At 0.55 and 0.6, E ≈ 2–2.6 with ratios → 1.
    - Deviation k = n (out of regime): E grows, with steadily decreasing ratios (subexponential).
    - Caveats: small n; the surrogate regime near ½; no power check. Details in bet1_outline §5.1.
- **2026-12-19, director's orders (4), speed mode.**
  - **Power check FLAG.** At θ = 0.35 and 0.38 the k > n surrogate also "passes" the kill rule. E grows about 1.2× per n on average, as it does at 0.42, so the surrogate cannot separate θ₁.
    - Cause (PROVED): letters beyond n are invisible mod 3^n.
    - **GC restated with k ≤ n.** Below θ₁ the hypothesis is then empty.
  - **Director's idea (θ drops out) checked: correct.** bet1_outline is rewritten around the θ-free **GC(ρ)**.
    - Statement: uniform compositions, k ≤ n, N(k,l) ≥ 3^n n^C ⇒ F(n,k,l) ≤ Cn^C.
    - The gate is just an l-window (A5 PROVED).
    - Known for l ≤ n log₂3; the open part is l > n log₂3.
  - Four parallel attacks launched, writing to paper/gc_attack_{A,B,C,D}.md: A pair operator, B entropy/Claim 2′, C real-line transfer, D contour.
- **Attack A result (2026-12-19).** **GC(ρ) is FALSE for ρ ∈ (ρ₁, 2).**
  - The prefix Cauchy–Schwarz gives F ≥ A₂^{εn} with A₂ = 3/(2ρ−1).
  - Counterexample n = 300, l = 510 checked independently.
  - My "an l-window suffices" claim was wrong.
  - Repaired to GC_G (multiscale prefix gate, cost via Ville), which reduces exactly to the dilation correlation bound **OD** (wall; it needs cancellation beyond Cauchy–Schwarz). For θ > ½, OD is the open L²-density problem.
  - B, C and D were notified and retargeted. Details in paper/gc_attack_A.md.
- **Attack D result (2026-12-19): contour route, WALL.**
  - The coordinator's sketch F ≤ Q_{k,n}(r)/P_r(A_k = l)² holds, but Q ≥ 3^{n−k}A₂^k is exponential. The t-integral is not concentrated (Q(t)/Q(0) levels off at 0.02–0.5).
  - Fix D3: subtract the diagonal before tilting. Then GC on ρ ≥ 2 − C√(log k/k) ⇐ W_D, a polynomial bound on the irreducible collision IrrQ for r ≥ ½. At k = n, W_D implies Q_n(μ_r) ≤ poly, so at ½ it would be a polynomial bound on Pratiher's c_k.
  - D4 (closed form; agent-PROVED, not independently re-checked): GC fails off Tao's window |ρ − 2| ≲ √(log k/k) below 2. This confirms A.
  - Complex weights give no "complex Prop 1.17". The numerics show no decay in t.
  - IrrQ is bounded numerically (≤ 0.47 at ½, ≤ 0.60 at 0.6, n ≤ 13). CONJ D5.
  - **Wall W_D = polynomial off-diagonal transient of the pair operator 𝓛, the same as A's OD.** Positivity certificates cannot give it. Details in paper/gc_attack_D.md.
- **Attack B result (2026-12-19): entropy route.** No proof. A new reduction that bypasses GC/GC_G/OD.
  - **Entropy cannot give F bounds** (PROVED, by example). With polynomial Fourier decay the entropy route cannot close: the head's deficit is bounded below by a constant, because the digits mod 9 are never uniform.
  - **Theorem B1 (PROVED reduction; agent-checked, not yet independently re-checked):** E1 (exponential Fourier decay δ_j ≤ e^{−cj}) + H\* (Shannon deficit of O_k mod 3^n given A_k ≤ n/(log n)^{1+ε} for iid heads, k = κn) ⇒ μ_θ ≪ Haar.
    - No gate, no L² bound on the head.
    - Immune to A's counterexample (checked at n = 300, l = 510).
  - **B1′:** with E1, GC_G/OD only needs e^{βn} rather than n^C (β ≈ 0.005 at θ = 0.45).
  - **E1 is CONJ.** For j ≤ 13 the exhaustive maximum lies on "wedge" characters ξ = 2^r, r ≈ j·log₂3 − D. Extending that family to j = 400 gives a superpolynomial lower bound on δ_j, at a rate ≈ KL(Geom(θ_dyn) ‖ Geom(θ)). That is evidence that polynomial decay is not sharp, not a proof of exponential decay.
  - **Walls.**
    - E1: chains of black triangles reduce (DRAFT) to large partial quotients of 2^Δ/3^m. That is a Diophantine input beyond Baker.
    - H\*: the rate (log n)^{−1−ε}; uniform entropy dimension (U) is not effective.
  - Details in paper/gc_attack_B.md.
- **Attack C result (2026-12-19): borrowed from the real line.** No proof.
  - Exact Z₃ translations: 3-adic Littlewood–Paley gives A3_p. So **GC_p(ρ)** suffices for some p ∈ (1, q*(θ_ρ)); A's counterexample is a p = 2 effect.
  - **C6:** μ_θ ≪ m ⟺ sup_n KL_n < ∞ ⟺ Σ d_j < ∞, with d_j non-increasing. This uses Kittle–Kogler arXiv 2611.17277 Thm 1.1 (SOURCED) plus pure type.
  - Walls: Varjú-type engines need λ → 1 (here only about 3.5 active pieces per digit). Shmerkin–Solomyak needs power Fourier decay with parameter averaging, which is unavailable here.
  - Numerics: exponential decay at θ ≥ 0.55, rates 0.13–0.20 nats per digit. KL_n bounded at ½ (sanity check passed).
- **Synthesis: bet1_outline §6.** The L² attacks meet at the single wall OD. The entropy attacks reduce Part II to B1 or C6 without GC. Next: fresh-agent audit of B1 and C6.
- **Audit of B1 and C6 (fresh agent, 2026-12-19).**
  - B1 is CONFIRMED as a reduction. New: Δ_n ≥ log(3/2), so H\* is non-trivial. One INFERENCE label is still missing.
  - The C6 chain is CONFIRMED, with a citation gap: Kittle–Kogler Thm 1.1 covers only finitely many similarities on ℝ^d. C's own 3-adic proof of a.c. ⇒ L^p is self-contained, so relabel that step as proved here.
  - C1/C2 (L^p transfer) CONFIRMED.
  - Warning: "Σ d_j < ∞" is Part II restated, not progress. j·d_j at n ≤ 12 cannot separate 0.35 from 0.42.
  - Details in paper/audit_B1_C6.md.
- **E2 LEAN (2026-12-19, cron E-chain).** `EPfold.lean`: Pfold nonnegative, mass 1, ≥ 2^{−a}, and the exact fold (HasSum); ℚ twins of syr/Pfold with cast lemmas.
  - Replay passed, including leanchecker on PhaseEdgesQ. Lean values match the independent Python (Q₁ = 5/3, Q₂ = 15/7 kernel-checked).
  - A fresh-agent gap ("exact fold" was a definition only) is fixed.
  - Noted for E7: the 3^{−a} wrong variant in the audit spec is wrong (3ΣP² = 3/2 > 1).
- **E7 audit spec fixed (2026-12-19).** The wrong variant 2(a) is now folded Geom(2/3) letters: E5 is false at L = 6 (3ΣP² = 2379/3325) and at L = 18; at L = 2 it still holds. The old 3^{−a} variant satisfied E5 (3/2 > 1). The spec no longer claims Q_n is bounded for the variant; that is open.
- **Orders (5), 2026-12-19: pivot to θ > ½ (Bet 1′).** paper/bet1prime.md: R0 Parseval reduction PROVED (max decay rate > ½ log 3 ⇒ L² density). Routes K (Korobov) and W (OD/W_D) launched. Workstream 0: E6′ syr↔Tao link lemma added; EPfold split (core 3.4 GB / series 3.9 GB), replayed; build-memory rule.
- **Orders (5) results (2026-12-19).** Neither route gave a theorem.
  - Route K, NAMED WALL: Korobov/KMS bounds give no exponential decay at any fixed θ < 1.
    - The sum windows have j-independent length; the wedge characters force windows of length ≥ m·log₂3.
    - What remains is the Diophantine "few bad windows" BB, the same as attack B's.
  - Route W, NAMED WALL (W): limsup ∫P_{θ²}dσ_k < (1+θ)/(3(1−θ)).
    - Numerically 0.98–0.995 against 1.33–6.3, so it is true with a big margin, but no worst-case-vector bound gives it.
    - CONJ SM (spectral mixing on the reachable subspace).
  - Wedge numerics: the R0 max criterion is impossible for θ ≤ 0.78.
  - Details in paper/bet1prime*.md.
- **E3 LEAN (2026-12-19, cron E-chain).** EFold.lean: fold invariance under 2^L ≡ 1 mod 3^n. Spec corrected (L′ > 0). Added two_pow_order (2^(2·3^n) ≡ 1 mod 3^(n+1)) and the m = 3 instance. Replay passed; Python, kernel wrong variants and fresh-agent audit clean. The E6′ spec was switched to ModEq.
- **E3g LEAN (2026-12-19).** Generic fold invariance for any weights (syr_fold_general); Pfold E3 is now a corollary. Replay passed and audit kernel-checked with non-geometric weights.
- **E-chain HEADLINE LEAN (2026-12-19, orders (6) item 2).** `Q_unbounded : ∀ C, ∃ n, C < Q n` and `Q_tendsto_atTop` (Q n → ∞) for Q n = 3^n Σ_{x<3^n} syr(2·3^{n−1}, Pfold, n, x)², i.e. Pratiher's c_n → ∞ for the explicitly defined syr-law. Chain: E4g Q-expansion + E6g ball Cauchy–Schwarz (EQexp), E5 A₂ = (2^L+1)/(2^L−1) (EDiag), E7 (EHead), E6′ link to Tao's truncated recursion + Q_link (ELink). Standard axioms, leanchecker passed, audits (Python exact, kernel wrong variants, fresh agents) clean. Caveat: Lean has no Syrac random variable; "syr = law of Syrac mod 3^n" is Tao's Lemma 1.12 (paper) + exact checks n ≤ 4. Not a Collatz claim.
- **Orders (7), item 1 LEAN: Tao's Lemma 1.12 (2026-12-19).** `ETao.syr_eq_lawK`: syr = word-sum law of Tao's series Σ 3^i (2⁻¹)^(a₀+…+a_i) in ZMod 3^n, for any weights. `ETaoLimit.tao_law_hasSum`: Geom(½) letters, all words, convergent; mass 1; `tao_L2_mass_tendsto`: 3^n Σ P(Syrac≡x)² → ∞. Standard axioms, leanchecker, audits clean. Caveat: no probability space in Lean; word sum = P(·) is a modelling step.
- **PRIOR-ART CORRECTION (2026-12-19).** El Jaouhari's Lean repo (e4a195f, which we replayed 2026-12-18) already proves linear growth of collisionEnergy = (2/3)Q_n (`collisionEnergy_linear` + `atom_floor`) and no L² density (`model_not_memLp_two`), via Tao's mixing. Our headline is not new as a result; it is a mixing-free proof. Orders (7) items 2 and E9 are covered by that prior art. A direct axiom print is blocked: build artifacts deleted, disk 97%.
- **Orders (7) item 4: E7g LEAN (2026-12-19).** `EGen.generic_unbounded` (compatible data, δ ≥ 0 with Σδ ≤ D, multiplicity, P ≥ 0, mass 1 ⇒ Q unbounded); headline re-derived as instance. Kernel: dropping multiplicity is false (U135: Q ≡ 3). Fresh audit: faithful. DRAFT: compatibility and summability are not needed (single-data recursion Q_{m+1} ≥ (A₂−c)Q_m + cK).
- **Bet 2′ outline (2026-12-19, orders (7) item 3).** `paper/bet2prime_outline.md`, `e220_bet2p_collisions.py`.
  - Theorem A (DRAFT, paper proof, unaudited): for Haar-a.e. g ≡ 2 mod 3, μ_{θ,g} has an L² density when ρ₋(θ) = A₂ + 9w₃⁻ < 1, i.e. θ > θ*₋ ≈ 0.50397. The loss against ½ is one Cauchy–Schwarz step.
  - Transversality T1 (3 ∤ d: isometry) and T2 (3 | d: 1/3-similarity) are PROVED on paper.
  - Localization to one residue class of g is necessary: averaged over all units, E Q_n ≥ n + 1.
  - Wall W+: the g ≡ 1 half needs second-order transversality; the additive degeneration at g = 1 has exact overlaps.
  - Numerics: exact averages over units mod 3⁹ match T1/T2; localized E Q_n is flat for θ > ½ and grows linearly at θ = ½.
  - Next: fresh-agent audit of T1, T2 and Theorem A.
- 2026-12-19, orders (8) items 1a, 1b, 1c and 2 (Bet 2′, Theorem A).
  - 1a: a fresh adversarial audit of T1, T2, Z, CS and Theorem A came back **clean**. It used an independent script: T1/T2/Z brute force at m = 6, the recursion checked at m = 2..6, θ\*₋ = 0.503973 reproduced. The only errors were cosmetic or labelling (two overstated "converges"/"flat to 4 digits" claims, a wrong overlap example); all are fixed in bet2prime_outline.md.
  - 1b: prior-art search (`bet2prime_prior_art.md`). No p-adic transversality or a.e.-multiplier result was found. The closest is El Jaouhari's Zenodo note: Tao's law (g = 2, θ = ½) is in L^q exactly for q < 2. That is one point, consistent with ½ being the L² threshold.
  - 1c: the gap is **not closed**; it is reduced to one conjecture (Lemma D).
    - Depth-r Theorem A_r per coset mod 3^{r−1}. PROVED on paper, given the DQ_r classification, which is VERIFIED by brute force (e223, 0 BAD, wrong variant fails).
    - Lemma D (CONJ): the coset-average Cauchy–Schwarz loss E_B f_r → 0. Lemma D implies L² for a.e. g ≡ 2 (3) for every θ > ½.
    - Numerics (e222): at θ = ½, E_B f_r = 0.0098, 0.0050, 0.0023, 0.0011 for r = 2..5, a ratio of about 0.47 per level. At θ = 0.501, depth-5 cosets close on 92.6% of g.
    - The uniform one-step bound λ₁ = A₂(1+θ⁶)/(1−θ⁶) only works for θ > 0.51365. The next attack is a k-step window.
  - 2: Lean plan in `bet2prime_lean_plan.md`. Prior-art grep of El Jaouhari's repo and Pratiher: none. Key simplification: T1 in g-coordinates needs no p-adic log (h^A − h′^A = (h−h′)S_A, S_A ≡ A(−1)^{A−1} mod 3).
- 2026-12-19, orders (9).
  - Item 1: Lemma D′ (Haar(NC_r) → 0) implies the a.e. theorem. PROVED given A_r: the bad set lies in ⋂_r NC_r up to a null set; no nesting is needed.
  - Items 2 and 4, certified closing depths (e224, log-free signatures, letters ≤ 30 with a rigorous tail bound).
    - At θ = 0.501 the closing depth grows with s = v₃(g+1): s = 1 → 4–5, s = 2 → 5, s = 3 → 5–6, s = 4 → 6, s = 5 → 7.
    - The only depth-7 coset that fails is the one containing −1. The director's torsion-localization prediction holds.
    - Certified given A_r: at θ = 0.501 (< 0.50397), a.e. g on 242/243 of the minus half has an L² density.
    - Torsion lemma PROVED and VERIFIED (e226): Q_n(g) = (3ρ₀)^n for n ≤ v₃(g+1).
  - Item 5: BetT1.lean is LEAN (T1 isometry, at most one root mod 3^k, Z parity): standard axioms, leanchecker passed, e225 + decide instances. Prior-art grep: none. Fresh-agent statement audit: faithful for the Theorem A use; narrower in (a) ≤ 1 not = 1, (b) no plus half, (c) Z only for odd d. Logged in the Lean plan.
  - Item 2 follow-up (e224, θ = 0.5005 and 0.5002). C(θ) grows as θ → ½. Failures are confined to s ≥ 4 and s ≥ 3 respectively. The certified-closing share at depth 7 is 97.9% and 88.9%. The torsion-localization prediction holds on all data.
- 2026-12-20, orders (10).
  - Dictionary added to phase_diagram.md.
  - Track R (agent, `trackR_rigidity.md`): **clear NO, stop.**
    - μ_θ has no invariance beyond stationarity. It is not invariant under y ↦ uy or y ↦ y + t when θ < 2/3 (PROVED in the note); θ ≥ 2/3 is open. The halving, ladder and Syracuse identities are identities between maps, not invariances of μ.
    - The closest theorem is Einsiedler–Lindenstrauss ×2×3 rigidity on the solenoid (ℝ×ℚ₂×ℚ₃)/ℤ[1/6]. Its failing hypothesis: stationary measure of a solvable affine walk, with no equivariant lift.
  - Lean: T1 plus half is LEAN in BetT1 (`root_unique_of_factor`, `T1_factor_plus`, `T1_card_le_one_plus`; no parity condition). Standard axioms, leanchecker passed, e225 (550 pairs, BAD = 0), plus a decide instance. This closes audit narrowing (b).
  - Track X (agent, `trackX_cycles.md`, e227; exact ν_n, n ≤ 14): the conjecture **as stated is FALSIFIED both ways.**
    - A non-cycle point with anomalous scaling: −1/2. PROVED: ν_n(−1/2) = θ·ν_n(−1).
    - Cycle points with typical scaling: every cycle with P(w)^{1/|w|} < 1/3.
    - Where α_w < 1 the formula holds, as the PROVED upper bound.
    - Amended CONJ: dim(x) = min(typical, inf α_w over x = φ_u(fix φ_w)).
    - argmax ν_n = −1 for every n ≤ 14.
    - The L^q "sum over cycles" reduces to the existing τ(q) = min(q−1, T(q)) conjecture.
- 2026-12-20, orders (11).
  - Track X closing lemma is LEAN (BetCycles): cycle sign ⟺ 2^S vs 3^k; P(w) = (1−θ)^kθ^{S−k}; at θ = ½, cheap ⟺ negative cycle; ρ = 2 is never cheap. Audit: e230 BAD = 0 on 19530 words, wrong variants fail, norm_num instances.
  - New nuance (PROVED): the cheapness threshold is ρ\* = 1.64179 > log₂3, so positive cycles with ρ ∈ (1.585, 1.642) are cheap at some θ ≠ ½. Example [1,1,2,2,2] at θ = 0.39.
  - Track X CLOSED, with the record written in trackX_cycles.md.
  - Track Δ (agent, `trackDelta_discriminant.md`, e228):
    - Roots on the minus half are spread, roughly a 2^{−s} law plus an atom at −1.
    - g = 2 is typical at θ = ½ and 0.6, and anomalous at θ = 0.3 (×1.48 per level, 98th percentile). Exact Syracuse-type overlaps carry 78–99% of the excess.
    - Two variables: (a+2,1^∞) overlaps persist on g = t − 1. **g² = t + 1 is NOT an overlap curve; the lead's guess was wrong.** (2,3) is a transversal crossing of 15 overlap curves, with 32 exact overlaps against 9 at (−2,3). Finite-pair factors look generic.
- 2026-12-20, orders (12) item 3: ρ\* = η\* = 1.64179. The cheap-at-some-θ threshold (1/ρ)(1−1/ρ)^{ρ−1} = 1/3 is the same equation as the Lagarias–Weiss covering constant η\* in covering_note.md, row D.
- 2026-12-20, orders (12) items 1–2. Track Δ is **CLOSED** (agent, e231; cutoff: eventually periodic words, prefix ≤ 3, period ≤ 2, letters ≤ 4).
  - (2,3) is the maximal crossing point: 15 curves and 32 overlaps. Compare (4,5), (6,7), (8,9): 1 curve each; (−2,3): 9; (2,7): 1; (2,5), (4,3), (5,3), (7,3): 0.
  - Only 1 of the 15 is the line g = t − 1, but it carries 0.771 of the θ = 0.3 level-6 excess. The other 14 carry 0.001 together.
  - INFERENCE: the 14 extras come from periodic tails with fixed-point denominator g^s − t^r = ±1 at (2,3) (2−3, 4−3, 8−9). By Gersonides (PROVED, classical), 2^s − 3^r = ±1 only for (s,r) ∈ {(1,1), (2,1), (3,2)}.
  - g² = t + 1 explains none of them.
- 2026-12-20, night loop N1: per-shell decay table (VERIFIED).
  - At θ = ½ and 0.6, the mean f_r in shell s falls geometrically after the shell: about ×½ for about s levels, then about ×⅓ per level. The degenerate value D_s decreases slowly in s.
  - Empirical shell law (INFERENCE): f_r ≈ D_s 2^{−(r−s−1)}, then 3^{−(r−2s−1)}. As a bound it would give Lemma D′, with closing depth ≈ s + C(θ).
  - Missing: a proof, and control of the cosets above the mean.
- 2026-12-20, night tick 1, N2: shell-lemma attempt (DRAFT).
  - The expansion Δ = Σ(−z)^k M_k/k! in shell s gives several pieces: charged ⇒ ε agrees on s digits (PROVED); a ζ-similarity when M₂ is a unit; and a window decay rate ρ₀ = π²+(1−π)². ρ₀ matches the observed 0.53–0.55 (½) and 0.52 (0.6).
  - The shell bound gives Lemma D′ via Markov inside each shell (PROVED, robust to λ₁ > 1).
  - Gap W_D: every depth-2-charged pair has v(M₂) ≥ 1 (3 ∣ d). We need weight{v(M₂) ≥ μ} to decay faster than 3^{−μ}ρ₀^{−1}; the crude (3κ)^μ does not close.
- 2026-12-20, night loop N3: **torsion lemma core, LEAN** (`experiments/lean/BetTorsion.lean`).
  - `torsion_collide`: if 3^n ∣ h+1 then 3^n ∣ Dh E F n h ⟺ ∀ i<n, E i ≡ F i (mod 2). Pieces: `Yh_torsion` (Y ≡ Σ3^i(−1)^{E i}) and `signed_inj` (balanced ternary injective mod 3^n).
  - Standard axioms; leanchecker passed; builds at peak 3.5 GB under caps.
  - Prior-art grep (El Jaouhari repo, Pratiher): none.
  - Audit: e232, 4000 random cases BAD=0; wrong variant (only 3^{n−1} ∣ h+1) violated 1258×; Lean instances in BetTorsionAudit.lean, including the failing variant h=2, E=(1,0), F=(3,0), Dh=−6.
  - Fresh-agent audit: faithful. Narrowings: integer h (harmless, only residues matter); hypothesis on h=g⁻¹ (v₃(h+1)=v₃(g+1), one line). Not formalized: the step from parity agreement to Q_n=(3ρ₀)^n (bijection by increments plus independence; elementary).
- 2026-12-20, night loop N4: **T1 exact count = 1, LEAN** (`experiments/lean/BetT1Count.lean`), closing audit narrowing (a) of BetT1.
  - `T1_card_eq_one`: for k ≥ 1, equal first-letter parity, 3 ∤ E0−F0 ⇒ exactly one 0≤x<3^k, x≡2 (3), with 3^k ∣ D(x). Proof: x ↦ D(x) mod 3^k is injective from the 3^{k−1} classes ≡2 into the classes ≡0, hence bijective.
  - Standard axioms; leanchecker passed.
  - Audit: e233, 2000 cases BAD=0. W1 (3 ∣ E0−F0) fails 200/200, W2 (parity differs) fails 200/200, W3 (k=0) fails.
- 2026-12-20 (user: "keep busy, don't wait for ticks"), main line. **The −1 coset: exact pair chain, CONJ M, θ_c = 0.50024** (outline §5b; e234–e237).
  - N4 fresh-agent audit: faithful (h→g transfer informal; plus half only ≤ 1).
  - Correction (PROVED): D′ ⟸ per-shell D, i.e. ∀s E_{shell s} f_r → 0, by dominated convergence. The window r ≤ 2s is not the needed regime.
  - Exact pair chain for φ_r = f_r(B_r(−1)) (PROVED derivation, using BetTorsion.signed_inj). It matches e224 to every digit at r ≤ 7 and gives φ_r to r = 25 cheaply.
  - CONJ M: the −1 coset maximizes f_r. VERIFIED 34/34 (θ 0.3–0.9, r 3–7), with a thin margin at θ = 0.9.
  - The rate of φ_r is ≈ max(λ, ρ₀). The tied mode comes from exact first-order overlaps at −1 (PROVED example: (1,10,x,…)/(7,2,x+2,…)). Renewal: φ_r → 0 iff A₂ + G(1) < 1. G(1) = 6.4·10⁻⁴ at ½.
  - **θ_c = 0.500242**: on (½, θ_c) the worst coset is supercritical (INFERENCE). CONJ M + φ_r → 0 would give the a.e. theorem for θ > 0.50024 (from 0.503973). At θ = 0.501, φ₉ < 1 − A₂.
  - The route "−1 is the worst coset" cannot reach ½. Below θ_c only per-shell D′ can work.
- 2026-12-20, barrier lemma (PROVED on paper; e238 exact Fractions).
  - Length-3 return weight at −1 in closed form: g₃ = 54(1−θ)⁴/((1+θ)²(1−θ⁴))·[θ¹⁸/(1−θ¹⁶) + θ¹²/(1−θ¹²)]. It matches the chain.
  - τ_r ≥ A₂τ_{r−1} + g₃τ_{r−3}. Hence for θ ∈ (½, 0.50014917) the −1 coset never closes: no uniform-depth closure reaches below θ₃.
  - Fresh-agent adversarial audit launched.
- 2026-12-20, D4: **Theorem A_r: full written proof** (outline §5b), lifting the DRAFT label on DQ_r.
  - Valuation lemmas: (e^y−1)/y ≡ 1 mod 3^{r−1}; log(1+t)/t ≡ 1 mod 3^r.
  - The block-only difference quotient q, then cases (i) similarity, (ii) no collision, (iii) Cauchy–Schwarz via Y_{wτ} = Y_w + 3^r g^{−S(w)}Y_τ.
  - Exact link to e224's signature. Fresh-agent referee check launched.
- 2026-12-20, D2: φ_r to r = 300 matches the renewal rate λ to 4 digits (½: 1.0006; 0.5001: 1.0004; 0.5004: 0.9996). φ_r turns up at θ = ½ (VERIFIED, lower-bound values).
- 2026-12-20, D3 (θ = 0.5002, inside the barrier interval; e224 depth 7, letters ≤ 30, certified given A_r).
  - Shells 1–2 close by depth ≤ 7: s=1 at depth 5 (126), 6 (33) or 7 (3); s=2 at depth 6 (36) or 7 (18). That is 216/243 = 88.9% of the minus half.
  - Shells ≥ 3 fail at depth 7, as expected. CONJ M: 5/5 more (39/39 total).
  - So below θ_c the bulk closes while the −1 coset cannot: exactly the per-shell picture.

### Summary of the 2026-12-20 day session (D5)
1. LEAN: BetTorsion.torsion_collide (near −1: collision mod 3^n ⟺ parities agree) and BetT1Count.T1_card_eq_one (exactly one root). Both audited.
2. PROVED (paper, refereed): a full written proof of Theorem A_r (DQ_r classification). Every conditional result rests on it.
3. PROVED: D′ ⟸ per-shell D (dominated convergence). The window r ≤ 2s is not the needed regime.
4. Exact pair chain for the −1 coset (matches e224 to every digit, reaches r = 300). CONJ M (−1 is the worst coset): VERIFIED 39/39.
5. Renewal: φ_r ~ λ^r, with 1 = A₂/λ + Σg_jλ^{−j}. λ < 1 iff θ > θ_c = 0.500242 (VERIFIED; the r = 300 rates match to 4 digits).
6. Barrier PROVED: closed-form g₃; for θ ∈ (½, 0.5001492), f_r(B_r(−1)) → ∞. "Never closes" is VERIFIED for r ≤ 300.
7. Conditional: CONJ M + φ_r → 0 ⇒ the a.e. theorem for θ > 0.50024 (Theorem A has 0.503973).
8. The uniform/worst-coset route cannot reach ½. Below θ_c only per-shell D′ can work. D3 confirms that the bulk closes at θ = 0.5002.
9. Open: Lemma D′ (per-shell, regime r > 2s); CONJ M; the untied-rate premise behind θ_c.
10. Process: one bad launch (θ = 0.99 with a meaningless truncation, and a second heavy job) was stopped within minutes.
- 2026-12-20, orders (13) item 2: sharp gap closed as NO.
  - λ_deg = 3ρ₀ = 3(1+θ²)/(1+θ)² (PROVED via BetTorsion); λ_deg(½)/3 = 0.556.
  - Measured average-loss decay: 0.40–0.47 (e239), faster than 0.556 and near the two-phase √(ρ₀/3) = 0.43.
  - Per 2d: stopped, wall recorded (outline §5c). θ* = 0.503973 stays the theorem. CONJ M and the worst-coset route dropped.
  - Item 4 was already delivered (Track Δ table: orders (12), 52b7383; Track R: trackR_rigidity.md).
- 2026-12-20, orders (13) item 1 (Theorem A in Lean, top item): **A0 + A1 LEAN** (`BetDefs.lean`).
  - syrg with multiplier g, syrg_two (faithful to the E-chain), branch_sum_g, Q_expansion_g, Xg_nonneg, syrg_mass.
  - Audit e240: BAD = 0; wrong variants fail.
- 2026-12-20, item 1 continued: **A0′ LEAN** (`BetWords.syrg_eq_lawKg`, the word-sum form of the g-law).
  - **A6 (T2 in h-coordinates) derived on paper and VERIFIED (e241).** Z2: 539 pairs, BAD 0. T2: v(U) = 1 and ≤ 3 roots, BAD 0. T3: 9·w(T3) reproduces f₂ exactly (0.010084 at ½, 0.028342 at 0.6).
  - Pairwise wrong variants fail: W1 230/520, W2 117/520 (correct σ: 0/520).
  - The σ formula is in bet2prime_lean_plan.md.
- 2026-12-20, item 1 continued: **A6 LEAN** (`BetT2.lean`: Z2, U ≡ −3σ mod 9, T2 factor, ≤ 3 roots).
  - Standard axioms; leanchecker passed.
  - decide audit: a sharp instance (exactly 3 roots) and a wrong variant (T3 pair, 9 roots).
  - BetDefs/BetWords statement audit: FAITHFUL. Four notes for A8 are recorded in bet2prime_lean_plan.md.
  - Remaining for the finite Theorem A: A7 (block Cauchy–Schwarz), A8 (pair-sum + g-average, mod-3^n dependence, g↔h reindex), A9.
- 2026-12-20, item 1 continued: **A8 part 1 LEAN** (`BetAvg.lean`: QH in h-coordinates, Yh_cons, col_diag, QH_succ). e242: BAD 0/120; wrong variant fails 28/33.
  - BetT2 fresh audit: FAITHFUL (0 failures; σ_Lean ≡ −σ_paper).
  - Next: BetCS (the T3 Cauchy–Schwarz bound), then BetAvg2 (fibres and type counts), then BetThmA.
- 2026-12-20, item 1 continued: **A7 LEAN** (`BetCS.lean`).
  - Theorems: `cs_affine` (affine Cauchy–Schwarz for collision counts mod 3^n; any real weights; α, β units), `col_T3_le`, and `T3_block_le` (2-block pair sum ≤ QH_n(h)/3^n on the minus half; the paper's 3^m⟨ν_w, ν_w′⟩ ≤ 9Q_{m−2}).
  - Standard axioms; leanchecker passed.
  - e243: T3 bound 150 cases, BAD 0; cs_affine 400 cases (signed weights), BAD 0.
  - Wrong variants fail: factor 3 in place of 9, 34/150; α = 3, 29/400.
- 2026-12-20, **orders (13) item 1, milestone: Theorem A (finite averaged form) LEAN in h-coordinates** (`BetAvg2.lean`, `BetThmA.lean`).
  - `S_rec`: x_{n+2} ≤ 3ΣP²·x_{n+1} + 9w₃·x_n + 9.
  - `thmA_finite`: ρ = 3ΣP² + 9w₃ < 1 ⇒ x_n bounded.
  - Standard axioms. leanchecker passed for BetAvg2 and BetThmA, run separately (both in one process hit the 4 GB cap).
  - e244: S_rec BAD 0/24; W1 violated 10/24; W2 not violated (weak variant, recorded).
  - The Lean w₃ gives 9w₃(½) = 0.010084 and ρ = 1 at θ = 0.503973: θ* is reproduced from the Lean definitions.
  - Fresh audit: FAITHFUL, but narrower than the paper headline. Open: (a) bridge QH ↔ Qgm (the g-law), (b) K → ∞, (c) ρ < 1 at a concrete θ in Lean (A10), plus the a.e. step (parked).
  - README updated with a second Lean section that lists these gaps.
- 2026-12-20, item 1: **gap (a) closed**. `BetBridge` (Qgm_eq_QH, sum_Qgm_eq) and `BetThmAg.thmA_g` (Theorem A, finite averaged form, stated for the g-law syrg/lawKg).
  - Standard axioms; leanchecker passed.
  - e245: BAD 0/30; plus-half wrong variant differs 21/30.
  - README updated. Remaining: K → ∞, A10, and the a.e. step (parked).
- 2026-12-20, item 1: **A10 LEAN** (`BetA10.lean`). `thmA_three_fifths`: at θ = 3/5, avg_g Q_n(g) ≤ 310 for every truncation K and every n ≥ 1. This is unconditional; the ρ < 1 hypothesis of thmA_g is discharged.
  - The proof bounds ρ crudely: ΣP² ≤ 1/4, and charged pairs need a ≡ b (mod 6), so 9w₃ ≤ 18r·ΣP². This gives ρ ≤ 0.9702; the true value is about 0.778.
  - Standard axioms; leanchecker passed.
  - e246: BAD 0 for K = 1..15. W1 (mod 12) is violated 8/15. W2: the crude bound fails at θ = 0.5, 0.55 and 0.8, and works exactly on [0.567, 0.764].
  - At θ = 3/5, gap (b) (K → ∞) is now only a monotone limit; not yet in Lean.
- 2026-12-20, item 1: **gap (b) closed** (`BetKinf`). The infinite-letter law is a tsum over ℕ^n words, and the K-truncations converge to it.
  - `thmA_three_fifths_inf`: avg Q_n ≤ 310 for the untruncated geometric law at θ = 3/5.
  - `lawInf_mass`: the limit law has mass 1.
  - e247: independent exact folding of letters mod ord(g⁻¹); BAD 0.
- 2026-12-20, item 1: **a.e. step in finite cylinder form** (`BetAE`, separate file per orders (13)).
  - Results: Q_n(g) is monotone (marginal identity plus Cauchy–Schwarz on 3-element fibres); Q_n(g) depends only on g mod 3^n.
  - `ae_finite`: #{g mod 3^N : max_{n≤N} Q_n > T} ≤ 310·3^(N−1)/T.
  - e248: BAD 0. Wrong variants fail 48/192 and 12.
  - Remaining on paper: the N, T → ∞ measure packaging, and sup Q < ∞ ⇒ L² density.
  - leanchecker passed for BetKinf and BetAE, run separately. One earlier BetKinf run stalled (no CPU or I/O for 14 min); it was killed and rerun.
  - Fresh-agent statement audit: all four claims FAITHFUL. Caveats are in the README.
- 2026-12-20, item 1: **A10′ LEAN: Theorem A at θ = 101/200** (`BetA10b`, `BetA10bInf`). This is within 0.0011 of the method's θ* = 0.503973.
  - T3b reduces exactly to residue conditions: a ≡ b (6), u ≡ v (2), and u − v ≡ (−1)^u·(a−b)/6 (mod 3).
  - Hence w₃ ≤ ΣP²·(H₋ + H₊), using exact geometric class sums. The bound is tight in the limit (ratio 1.0000 at K = 26).
  - norm_num shows ρ ≤ 0.997406 < 1 − 9/3500.
  - Consequences: avg Q_n ≤ 3500 for the truncated and untruncated laws, and the a.e. finite form with constant 3500.
  - e249: BAD 0. W1 (θ = ½) gives 1.0101; W3 fails 34,200 times. W2 turned out vacuous (Cinf(1) = Cinf(2)), recorded as such.
- 2026-12-20: **outline §5 caveat 1 resolved** (VERIFIED, exact; `experiments/e250_rho_symbolic.py`). The closed form ρ₋(θ) = 3σ + 9σ(H₋ + H₊) is strictly decreasing on (0,1), and crosses 1 exactly once, at θ* = 0.503973.
  - Method: Sturm sequences in Fractions. The numerator, after removing (1−θ) factors, has degree 28. The derivative numerator has no root in (0,1).
  - W1 (no factor 9) gives a different root, 0.500422.
- 2026-12-20, item 1: **Theorem A at θ = 63/125 = 0.504 LEAN** (`BetA10c`), 2.7·10⁻⁵ above θ*.
  - Built on a generic certificate theorem `thmA_of_num`, which covers the truncated law, the untruncated law and the a.e. finite form.
  - The certificate is checked by norm_num, with C = 150000.
  - e251: BAD 0. W1 (θ = 0.5039) is impossible (ρ_b > 1); W2 fails.
- 2026-12-20, ops note: builds of BetKinf, BetAE, BetA10b and BetA10bInf peaked at 3.85–3.92 GB, including the run_capped wrapper. That is under the 4 GB cap but over the Workstream 0 "split above 3.8 GB" rule.
  - The cost is the topology/limits imports (InfiniteSum, SpecificLimits).
  - Rule for future files: finite-level work must not import BetKinf. Import BetA10/BetThmAg instead (about 3.5 GB).
- 2026-12-20 (self-directed, after the user's "pick the next frontier"): ideas I26 (six-facet synthesis reviewed) and **Lemma D reopened** (outline §5d, ideas I27).
  - e252: charged weight split by v(Δ″). Cross-check against the e224 dump: 0 mismatches (r ≤ 5). Shell-1 class ≥ 1 share 0.30 → 0.13 (r = 3..6).
  - **Lemma G (DRAFT proof, VERIFIED e253):** per parent coset, the good part (v(Δ″) = 1) contracts by ≤ ρ₀ = (1+θ²)/(1+θ)². θ = ½: 39 parents, 0 violations, max ratio 0.5556 = ρ₀ (tight); W1 (⅓) violated 20×.
  - Lemma G_j (DRAFT, shell average): class j contracts by ρ₀ once m ≥ 2j+2. Reduction: Lemma D ⟸ gap W_D′ (delayed classes). Crude bounds miss by a factor ≈ 1.15.
  - CONJ S1: 3^r·E_{shell 1} f_r ≈ 0.11–0.12 (θ = ½), ≈ 0.35 (θ = 0.6) for r = 3..7 (VERIFIED from the e224 dump).
  - Bug fix (same day): e252's same-first-letter correction for the Y″ classes assumed injectivity of labels; fixed by grouping labels by Y″ value, and checked against an independent brute-force pair enumeration (r = 3, 4, letters ≤ 9: max relative mismatch 1e-12). Rerun of e253 with the fix: θ = ½: 0 violations / 39, max good ratio 0.5556 = ρ₀; θ = 0.6: 0 violations / 39, max 0.5312 = ρ₀ (tight at both); W1 (⅓) violated 20× at both; max per-parent bad ratio 0.937 (½), 0.707 (0.6). The bad-share figures in outline §5d came from the unfixed split and are to be re-measured (the shell-split rerun was interrupted).
- 2026-12-20, W_D′ data. The fixed e252 split reproduces the earlier numbers exactly, so outline §5d stands. e254 splits by delay class j = v(Δ″)−1 ∈ {0, 1, ≥2} via Y″ mod 27; brute-force cross-check at r = 4, letters ≤ 9: mismatch 1.6e-11.
  - θ = ½, shell 1, r = 4 → 5: ratios f⁽⁰⁾ 0.375, f⁽¹⁾ 0.222, f⁽≥²⁾ 0.137 (ρ₀ = 0.556). The delayed classes decay *faster* than the good class. G_1 (global, m = 4) holds there.
  - Shells 2–3 (near −1): f⁽¹⁾ ratio up to 0.948 and f⁽≥²⁾ 0.640. The slow delayed decay sits near −1, where Haar mass is small.
  - The r = 6 run at letters ≤ 30 hit the 30-minute cap; it was rerun at letters ≤ 16.
- 2026-12-20, W_D′ lead. e256: bulk-shell tied share ≈ 1% (r = 4, 5). e255 restricted to untied paths: worst-case per-level factor 0.886, 0.863, 0.839 (k = 1..3, letters ≤ 8), below the needed 0.962; unrestricted 1.029–1.042. So the only obstruction to a history-uniform bound is the tied/near-tied states. Outline 5d update 3 gives the three-part plan. Heavy runs paused: the user reported the PC slow (Chrome/VS Code load; my job had finished, peak 528 MB, capped 15% CPU).
- 2026-12-21, long run (user: "do a long run with multiple steps"), Lemma D bulk program, all capped at 10% CPU:
  - Window bound vs θ (N₂ = {D ≡ 0 mod 18} avoided, letters ≤ 16 + proved tail): k = 2 per level 0.940 (½), 0.938 (0.501), 0.916 (0.51), 0.731 (0.6); k = 3: 0.902 (½, shell 1), 0.909 (0.501, all g). The k = 3 runs at 0.51 and 0.6 hit the 30-min cap.
  - e258: exact Fractions forward enumeration reproduces the DP (0.880763 at letters ≤ 8).
  - Lemma R (renewal) reduces bulk Lemma D to Lemma T (N₂ part). Correction: W_D′ summability was too strong; the finite j-range needs only √c·λ < 1.
  - Jet hierarchy: degenerate share 0.418 → 0.035 → 0.0167 (orders 3, ≤4, ≤5; stable mod 9). Next: the precision-27 step for the 1.67% residue.
- 2026-12-21: fresh-agent hostile review of 5d. Two FATAL findings: Lemma C (class cost and window bound are not independent: same coset
  digits, i.e. W_D again) and Lemma R→T (h_m counts N₂ entries, so Lemma T ⟺ Lemma D). Status reset: Lemma D CONJ, gap W_D. Survives:
  Lemma G and G_j (DRAFT, checked), the N₂-avoiding window bound (VERIFIED float + tail; all-g 0.940/level at ½), and the numerics.
  The earlier commit messages "reduces to Lemma T" and "Lemma C margin enormous" overstated; corrected in outline 5d.
- 2026-12-21: L² geometry (user idea "scalar product + geometry"), paper/l2_geometry.md, e260/e261.
  - Poisson-kernel identity Q_n(g) = Σ_ξ W_θ(e(ξℓ/N))|κ̂(ξ)|², with W_θ = A₂·Poisson(θ²) and κ = discrete-log law of 1+3Y. PROVED (paper) + VERIFIED ≤ 2e−14 (shells 1, 2, 3, 12; θ = ½, 0.6); the wrong radius fails. Generalizes ladder/item 110 to all g.
  - Readings: Haar mean of W = A₂ (θ = ½ threshold); W(1) = 3ρ₀ (Lemma G constant); g = −1 has all phases trivial, so Q_n = (5/3)Q_{n−1} exactly (the barrier).
  - Random-phase model (ℓ uniform) closes exactly: δ_{n+1} = M̄_n δ_n, bounded iff θ > ½; slope 0.468636 at ½ (D₁₆ = 8.704 vs Pratiher c₁₆ = 8.685).
  - Exact shell-1 means agree with the model to 0.15 % for n ≤ 7 (gap +0.0054 at ½, +0.0045 at 0.6, the latter with shrinking increments).
  - Obstruction = coupling ⟨W⟩_true − ⟨W⟩_random: mean ≈ 0, but corr(coupling, Q) = 0.97–1.00 (positive feedback). Next: bound the covariance.
- 2026-12-21: L² geometry §6 (user: "apply powerful geometry/topology"):
  - Product law δ_{k+1} = λ_k δ_k on orthogonal layers (PROVED + VERIFIED 7.5e−14); Harnack band 0.6 ≤ λ ≤ 5/3.
  - First-moment criterion: Σ E|λ_k − M̄_k| < ∞ ⇒ a.e.-bounded Q for θ > ½ (PROVED).
  - LE data: geometric ≈ 0.56/layer, θ-independent, VERIFIED to k = 7 (0.0107 at ½).
  - Digit martingale: only lag-3 survives conditioning, bound attained at the −1 coset.
  - θ = 0.51: no uniform LE (shell-1 max dev ≈ 0.12). Best branch Σ log λ grows +0.08/layer; good-branch count ≈ 2.46^k ⇒ measure-zero exceptional Cantor set, dim ≈ 0.82 (INFERENCE). B is G_δ.
  - CAVEAT: LE is likely a layer-normalized cousin of Lemma D (lag ±1 = rotation by g² = first-letter-differ-by-2 pairs); the relation to f_r is not yet written.
- 2026-12-21, new compute box (shared Linux box, 32 GB cgroup, B200 MIG 1g.23gb slice) + theory/Lean turn (user: "spend more on theory and theorem proving").
  - Infra: `experiments/run_capped.sh` (timeout/nice/taskset/prlimit; self-test passes) and `lean_replay.sh` (bash port); CuPy installed. Lean needs --mem=0 (prlimit breaks thread creation).
  - e267 (GPU log-coordinate Fourier recursion, cost 3^{2K} instead of 3^{3K}). Checked against the e260/e266 brute force ≤ 2e−14; the wrong variant (conj z) fails by 0.06–0.66. Fresh-agent audit: no defect (independent full-table brute force at K = 6; product law holds to 2.6e−14 on the K = 12 output).
  - LE VERIFIED to k = 12 (θ = ½, 0.51; exhaustive mod 3^13): E|λ_12 − M̄| = 7.27e−4 (½), with ratio 0.58–0.59, stable. E·3^{k/2} ≈ 0.50–0.53, so the decay is close to 3^{−k/2}, not ρ₀. Depth 13 at ½: see the next entry.
  - CORRECTION (l2_geometry §6.6): at θ = 0.51, the shell-1 exceptional fraction decays faster with depth (ratio 0.67 at j = 11, 12). The "dim ≈ 0.82" estimate is not stable (≈ 0.64 at j = 12, falling).
  - Theory, l2_geometry §7 (user's "angles / spectrum / motion" notes):
    - archimedean spectral measure σ_g: sup Q < ∞ ⟺ σ_g finite, with the balance ∫(A₂P_{θ²} − 1)dσ_g = 0 (PROVED, paper);
    - g acts by dilation, not rotation;
    - depth direction corrected: lowering θ = forward heat flow;
    - multiplicative factorization ν̂(χ) = S_θ(χ(g))κ̂: L² closes, L⁴ does not;
    - LE read as an L⁴ / sum-product statement (INFERENCE).
  - LEAN: `BetParity` (gbrg_parity_orth, offd_parity_split, Xg_parity_split): for g ≡ 2 mod 3, branches of different letter parity are exactly orthogonal. Replay PASSED (standard axioms, leanchecker exit 0). Prior-art grep (EJ e4a195f, re-cloned): none. Audit e268 (exact Fractions): 0 failures; 2112 nonzero same-parity cross terms (non-vacuous); the wrong variant g ≡ 1 mod 3 fails (84 nonzero cross-parity products). Fresh-agent statement audit: no defect. It proved in Lean that the split fails without hg (g = 1: X = 6 vs 0) and that X ≠ 0 (non-vacuous). Scope: every finite letter truncation L; the infinite-letter limit (routine monotone) is not in Lean.
  - Next: the twist lemma (cross term = P_aP_b·twisted autocorrelation at g^{2c}) in Lean; the L⁴ participation test (e267 PI output).
- 2026-12-21, L⁴ mechanism test (e267 PI, k ≤ 11) and depth 13 (l2_geometry §7.6).
  - Depth 13 (θ = ½): E|λ_13 − M̄| = 4.30e−4, ratio 0.592 (VERIFIED).
  - Layer participation: π_k·|P_k| → 2.18, near the Gaussian value 2.
  - Phase factor at θ = ½: 0.285–0.291, against the parameter-free Gaussian prediction 0.2913 (≈ 2 %).
  - At θ = 0.6 it rises 0.37 → 0.43, above the prediction 0.327: the phases are not decorrelated there.
  - Next: test the u ↦ 2u near-invariance of the layer spectrum (corr Φ(ℓ), Φ(2ℓ)); Lean twist lemma.
- 2026-12-21, lag diagnostics (l2_geometry §7.7).
  - CORRECTION: the §7.6 Gaussian-independence agreement at ½ is coincidental. All-shell E Φ²/E π → 1.75 and lag corr ≈ 0.4 (high-shell folding).
  - Shell 1: lag correlation ≈ 0, so the dilation hypothesis is FALSIFIED. E Φ²/E π = 0.3–0.65 < 1 (favourable self-reference). Kurtosis ×2.4/layer (intermittent).
  - New CONJ LE₂ (shell-1 L² decay of Φ, γ ≈ 0.36–0.37 measured) ⇒ LE in shell 1.
- 2026-12-21, LEAN `BetTwist.cross_twist` (twist lemma). Branch cross terms are twisted autocorrelations along g^{2c}. Replay PASSED; e269 audit PASSED (2940 exact checks + 2 wrong variants); prior-art grep none. Fresh-agent statement audit: no defect (two mirror-labelling fixes applied). Next: assemble the elementary Poisson identity (truncated weights, g ≡ 2 mod 3). Theory: top-digit identity E_t Φ² = 2|A₊(ℓ₀)|² (l2_geometry §7.8, PROVED paper).
- 2026-12-21, LEAN `BetPoissonElem.Q_twist_expansion`: the elementary finite Poisson identity, Q_{n+1} = 3^{n+1}Σ_{a≡b}P_aP_b C_n(|a−b|/2), plus `C_zero`.
  - Replay PASSED; e270 audit PASSED (144 exact + 3 wrong variants); fresh agent no defect, with the Fourier link verified independently to 4e−15.
  - l2_geometry §7.9: the twist family closes only over the affine group. That closure is already in the repo (pair operator 𝓛), and the ×2×3 remark was raised before: cross-referenced, nothing new claimed.
  - Next: Lean per-lag Plancherel, then the infinite-letter limit, which completes the Poisson identity in Lean.
- 2026-12-21, LEAN `BetGrowth.Q_succ_le`: universal one-step growth bound Q_{n+1} ≤ 3((ΣP_even)² + (ΣP_odd)²)Q_n for g ≡ 2 mod 3, P ≥ 0 (top of the Harnack band, for the ratio Q_{n+1}/Q_n only, NOT for the layer quotients λ_k).
  - Replay PASSED; prior-art grep none; e271 exact audit: 108 checks, 0 violations; equality at g = 3^{n+1}−1 (6/6, sharpness VERIFIED, not Lean); wrong variants (g ≡ 1 mod 3; diagonal factor) fail.
  - Fresh agent: no defect. The parity bound is strictly stronger than the trivial 3(ΣP)². Scope: finite L; the factor 5/3 = 3ρ₀ is the infinite-geometric-alphabet limit (PROVED paper, not Lean). It gives a sharp ceiling, not a step toward Lemma D.
  - Theory: resolvent form Q_{n+1}/Q_n = 3(1−θ)²(1+θ²)‖(I−θ²U_g)^{−1}f_n‖²/‖f_n‖² (PROVED paper, VERIFIED 8.9e−16, e272), l2_geometry §7.10. It gives a Fourier-free Poisson identity and an operator proof of both Harnack bounds.
- 2026-12-20, item 1: **A10′ LEAN: Theorem A at θ = 101/200** (`BetA10b`, `BetA10bInf`). This is within 0.0011 of the method's θ* = 0.503973.
  - T3b reduces exactly to residue conditions: a ≡ b (6), u ≡ v (2), and u − v ≡ (−1)^u·(a−b)/6 (mod 3).
  - Hence w₃ ≤ ΣP²·(H₋ + H₊), using exact geometric class sums. The bound is tight in the limit (ratio 1.0000 at K = 26).
  - norm_num shows ρ ≤ 0.997406 < 1 − 9/3500.
  - Consequences: avg Q_n ≤ 3500 for the truncated and untruncated laws, and the a.e. finite form with constant 3500.
  - e249: BAD 0. W1 (θ = ½) gives 1.0101; W3 fails 34,200 times. W2 turned out vacuous (Cinf(1) = Cinf(2)), recorded as such.
- 2026-12-20: **outline §5 caveat 1 resolved** (VERIFIED, exact; `experiments/e250_rho_symbolic.py`). The closed form ρ₋(θ) = 3σ + 9σ(H₋ + H₊) is strictly decreasing on (0,1), and crosses 1 exactly once, at θ* = 0.503973.
  - Method: Sturm sequences in Fractions. The numerator, after removing (1−θ) factors, has degree 28. The derivative numerator has no root in (0,1).
  - W1 (no factor 9) gives a different root, 0.500422.
- 2026-12-20, item 1: **Theorem A at θ = 63/125 = 0.504 LEAN** (`BetA10c`), 2.7·10⁻⁵ above θ*.
  - Built on a generic certificate theorem `thmA_of_num`, which covers the truncated law, the untruncated law and the a.e. finite form.
  - The certificate is checked by norm_num, with C = 150000.
  - e251: BAD 0. W1 (θ = 0.5039) is impossible (ρ_b > 1); W2 fails.
- 2026-12-20, ops note: builds of BetKinf, BetAE, BetA10b and BetA10bInf peaked at 3.85–3.92 GB, including the run_capped wrapper. That is under the 4 GB cap but over the Workstream 0 "split above 3.8 GB" rule.
  - The cost is the topology/limits imports (InfiniteSum, SpecificLimits).
  - Rule for future files: finite-level work must not import BetKinf. Import BetA10/BetThmAg instead (about 3.5 GB).
- 2026-12-20 (self-directed, after the user's "pick the next frontier"): ideas I26 (six-facet synthesis reviewed) and **Lemma D reopened** (outline §5d, ideas I27).
  - e252: charged weight split by v(Δ″). Cross-check against the e224 dump: 0 mismatches (r ≤ 5). Shell-1 class ≥ 1 share 0.30 → 0.13 (r = 3..6).
  - **Lemma G (DRAFT proof, VERIFIED e253):** per parent coset, the good part (v(Δ″) = 1) contracts by ≤ ρ₀ = (1+θ²)/(1+θ)². θ = ½: 39 parents, 0 violations, max ratio 0.5556 = ρ₀ (tight); W1 (⅓) violated 20×.
  - Lemma G_j (DRAFT, shell average): class j contracts by ρ₀ once m ≥ 2j+2. Reduction: Lemma D ⟸ gap W_D′ (delayed classes). Crude bounds miss by a factor ≈ 1.15.
  - CONJ S1: 3^r·E_{shell 1} f_r ≈ 0.11–0.12 (θ = ½), ≈ 0.35 (θ = 0.6) for r = 3..7 (VERIFIED from the e224 dump).
  - Bug fix (same day): e252's same-first-letter correction for the Y″ classes assumed injectivity of labels; fixed by grouping labels by Y″ value, and checked against an independent brute-force pair enumeration (r = 3, 4, letters ≤ 9: max relative mismatch 1e-12). Rerun of e253 with the fix: θ = ½: 0 violations / 39, max good ratio 0.5556 = ρ₀; θ = 0.6: 0 violations / 39, max 0.5312 = ρ₀ (tight at both); W1 (⅓) violated 20× at both; max per-parent bad ratio 0.937 (½), 0.707 (0.6). The bad-share figures in outline §5d came from the unfixed split and are to be re-measured (the shell-split rerun was interrupted).
- 2026-12-20, W_D′ data. The fixed e252 split reproduces the earlier numbers exactly, so outline §5d stands. e254 splits by delay class j = v(Δ″)−1 ∈ {0, 1, ≥2} via Y″ mod 27; brute-force cross-check at r = 4, letters ≤ 9: mismatch 1.6e-11.
  - θ = ½, shell 1, r = 4 → 5: ratios f⁽⁰⁾ 0.375, f⁽¹⁾ 0.222, f⁽≥²⁾ 0.137 (ρ₀ = 0.556). The delayed classes decay *faster* than the good class. G_1 (global, m = 4) holds there.
  - Shells 2–3 (near −1): f⁽¹⁾ ratio up to 0.948 and f⁽≥²⁾ 0.640. The slow delayed decay sits near −1, where Haar mass is small.
  - The r = 6 run at letters ≤ 30 hit the 30-minute cap; it was rerun at letters ≤ 16.
- 2026-12-20, W_D′ lead. e256: bulk-shell tied share ≈ 1% (r = 4, 5). e255 restricted to untied paths: worst-case per-level factor 0.886, 0.863, 0.839 (k = 1..3, letters ≤ 8), below the needed 0.962; unrestricted 1.029–1.042. So the only obstruction to a history-uniform bound is the tied/near-tied states. Outline 5d update 3 gives the three-part plan. Heavy runs paused: the user reported the PC slow (Chrome/VS Code load; my job had finished, peak 528 MB, capped 15% CPU).
- 2026-12-21, long run (user: "do a long run with multiple steps"), Lemma D bulk program, all capped at 10% CPU:
  - Window bound vs θ (N₂ = {D ≡ 0 mod 18} avoided, letters ≤ 16 + proved tail): k = 2 per level 0.940 (½), 0.938 (0.501), 0.916 (0.51), 0.731 (0.6); k = 3: 0.902 (½, shell 1), 0.909 (0.501, all g). The k = 3 runs at 0.51 and 0.6 hit the 30-min cap.
  - e258: exact Fractions forward enumeration reproduces the DP (0.880763 at letters ≤ 8).
  - Lemma R (renewal) reduces bulk Lemma D to Lemma T (N₂ part). Correction: W_D′ summability was too strong; the finite j-range needs only √c·λ < 1.
  - Jet hierarchy: degenerate share 0.418 → 0.035 → 0.0167 (orders 3, ≤4, ≤5; stable mod 9). Next: the precision-27 step for the 1.67% residue.
- 2026-12-21: fresh-agent hostile review of 5d. Two FATAL findings: Lemma C (class cost and window bound are not independent: same coset
  digits, i.e. W_D again) and Lemma R→T (h_m counts N₂ entries, so Lemma T ⟺ Lemma D). Status reset: Lemma D CONJ, gap W_D. Survives:
  Lemma G and G_j (DRAFT, checked), the N₂-avoiding window bound (VERIFIED float + tail; all-g 0.940/level at ½), and the numerics.
  The earlier commit messages "reduces to Lemma T" and "Lemma C margin enormous" overstated; corrected in outline 5d.
- 2026-12-21: L² geometry (user idea "scalar product + geometry"), paper/l2_geometry.md, e260/e261.
  - Poisson-kernel identity Q_n(g) = Σ_ξ W_θ(e(ξℓ/N))|κ̂(ξ)|², with W_θ = A₂·Poisson(θ²) and κ = discrete-log law of 1+3Y. PROVED (paper) + VERIFIED ≤ 2e−14 (shells 1, 2, 3, 12; θ = ½, 0.6); the wrong radius fails. Generalizes ladder/item 110 to all g.
  - Readings: Haar mean of W = A₂ (θ = ½ threshold); W(1) = 3ρ₀ (Lemma G constant); g = −1 has all phases trivial, so Q_n = (5/3)Q_{n−1} exactly (the barrier).
  - Random-phase model (ℓ uniform) closes exactly: δ_{n+1} = M̄_n δ_n, bounded iff θ > ½; slope 0.468636 at ½ (D₁₆ = 8.704 vs Pratiher c₁₆ = 8.685).
  - Exact shell-1 means agree with the model to 0.15 % for n ≤ 7 (gap +0.0054 at ½, +0.0045 at 0.6, the latter with shrinking increments).
  - Obstruction = coupling ⟨W⟩_true − ⟨W⟩_random: mean ≈ 0, but corr(coupling, Q) = 0.97–1.00 (positive feedback). Next: bound the covariance.
- 2026-12-21: L² geometry §6 (user: "apply powerful geometry/topology"):
  - Product law δ_{k+1} = λ_k δ_k on orthogonal layers (PROVED + VERIFIED 7.5e−14); Harnack band 0.6 ≤ λ ≤ 5/3.
  - First-moment criterion: Σ E|λ_k − M̄_k| < ∞ ⇒ a.e.-bounded Q for θ > ½ (PROVED).
  - LE data: geometric ≈ 0.56/layer, θ-independent, VERIFIED to k = 7 (0.0107 at ½).
  - Digit martingale: only lag-3 survives conditioning, bound attained at the −1 coset.
  - θ = 0.51: no uniform LE (shell-1 max dev ≈ 0.12). Best branch Σ log λ grows +0.08/layer; good-branch count ≈ 2.46^k ⇒ measure-zero exceptional Cantor set, dim ≈ 0.82 (INFERENCE). B is G_δ.
  - CAVEAT: LE is likely a layer-normalized cousin of Lemma D (lag ±1 = rotation by g² = first-letter-differ-by-2 pairs); the relation to f_r is not yet written.
- 2026-12-21: per-shell moments (task list items 1–6; e266, e267; l2_geometry §7). All exhaustive mod 3⁷, capped at 10 % CPU.
  - (1) Q_n is nondecreasing for every g (PROVED, Cauchy–Schwarz; VERIFIED min δ = 0.363 at ½, 0.292 at 0.51). Lemma D is restated per shell: sup_n E_shell Q_n < ∞ for all s (monotone convergence + countable union). For θ > θ* = 0.504 this already follows from Theorem A (INFERENCE, not in Lean). So the open range is (½, θ*].
  - (2) Feedback is real after normalization: corr(coupling, Q_{n−1}) = 0.80 → 0.97 (shell 1, n = 4..7), similar on shells 2–3 and at 0.51.
  - (3) Exact recursion E δ_{k+1} = M̄_k E δ_k + c_k (err ≤ 3e−15). c_k/Eδ_k on shell 1 = +2.3e−3, +8.6e−4, −8.9e−5, −8.7e−5 at ½.
  - (5) The shell-s model is within 0.15 % of exact at n = 7 on shells 1–3, at ½, 0.5002 and 0.51 (exact is always above the model).
  - θ = 0.5002 is undetermined: the margin 1 − A₂ = 5.3e−4; shells 1–2 are below it, but shell 3 (+3.8e−3) has only two nonzero orders.
  - (4) e267 two-moment closure: one-step prediction of δ₇ to 2e−5 (mean) and 1.6 % (variance) on shell 1. It fails on young shell 3 (variance off by 45 %). Second moments decouple to 1.4e−4. sd/mean of δ_k saturates at ≈ 0.18. INFERENCE: the decoupling defect is the same feedback one moment up, so there is no bypass. The n = 8 test is deferred to a compute box.
  - (6) Prior-art grep for the Poisson identity: none locally (EJ only has generic DFT Parseval to reuse); the external check is pending.
  - θ = 0.6 e266 run hit the 40-min cap (not needed: inside Theorem A range).
  - Next: Lean for the Poisson identity's core (the finite geometric/Poisson series).
- 2026-12-21, merge note: the old-PC commit ad89288 (entry above, "per-shell moments") was merged into the compute-box line. Renumbered on merge to avoid collisions: its l2_geometry §7 → **§8**, its idea I29 → **I30**, and its script e267_two_moment.py → **e273_two_moment.py** (e267 is the GPU LE recursion). References to "e267 two-moment" and "§7" in the entry above mean e273 and §8. No content changed.
- 2026-12-21, **LEAN BetTwistPerm + BetPythagoras** (l2_geometry §7.11). Prior-art grep (EJ repo, Pratiher): none for the twist permutation; EJ's `DensityEnergy.finite_affine_energy_balance` is an abstract permutation energy balance (related tool, not this map).
  - BetTwistPerm: three_twist_add_one, twist_comp (T_{c+d} = T_d∘T_c), twist_iter (T_c = T_1^[c]), twist_lt, twist_injOn, sum_twist (T_c permutes [0,3^n)). Replay PASSED. e274: 0 failures; wrong variants 3|g, g^c, no +1 fail 16/16, 80/80, 34/34 (W3 excluded where g² ≡ 1 mod 3^{n+1}: every twist is then the identity). Fresh agent: no defect; unitarity of U_g is a one-line corollary, the resolvent formula itself is not Lean.
  - BetPythagoras: autocorr (Σ f(T_i)f(T_j) = C_n(|i−j|)), Q_pythagoras: Q_{n+1} = 3^{n+1}(‖ψ₀‖²+‖ψ₁‖²), ψ_p = Σ_{a≡p} P(a)U^{⌊a/2⌋}f. Replay PASSED. e275: 3528 exact checks, 0 failures; wrong variants T_a / merged / g≡1 / lag i+j fail 9, 72, 16, 814 (T_a coincides when a class has one letter, by the permutation invariance).
  - Fresh agent on BetPythagoras: no defect in the statements; the e275 grid was weak (variant (i) blind for n ≤ 1, L = 2, U = id). Fixed: n ≤ 3, g ∈ {…,17,20,23}: 6480 checks, 0 failures; wrong variants fail 36, 144, 20, 2094. Added `psi_U` (ψ_p = Σ P(a)·f∘T_1^[⌊a/2⌋], U = T_1 literally); replay PASSED.
  - Paper corollary (PROVED, paper): Q_{n+1}/Q_n = A₂∫P_{θ²}dμ_n, so monotonicity forces ∫P_{θ²}dμ_n ≥ 1/A₂ for every g. A restatement of Lemma D as summable spectral excess, not new content.
  - Next: geometric-letter specialization in Lean (finite L with boundary terms, then the BetKinf limit), then the cycle decomposition of U_g.
- 2026-12-21, **LEAN BetGeomRes + BetGeomResInf: the resolvent form of the Poisson identity is now a Lean theorem** for the infinite geometric law (l2_geometry §7.11). Prior-art grep: none (EJ has no twist/resolvent; Tannery is Mathlib).
  - BetGeomRes: even_eq_shift_odd, Q_geom_resolvent (finite: Q_{n+1} = 3^{n+1}(‖O_L‖²+θ²‖O_{L−1}‖²)). Replay PASSED; e276 20664 checks, 0 failures; wrong variants fail 672/336/210/168. Fresh agent: no defect; it flagged that the docstring stated the L → ∞ limit as if proved, and the line was relabelled.
  - BetGeomResInf: Pgeo_rec, syrg_le_one, vec_eq_tsum, tendsto_vec (Tannery), QgInf_geom_resolvent: QgInf_{n+1} = 3^{n+1}(1+θ²)‖O_∞‖². Replay PASSED; e277 2.2e−15 against e260. Wrong variants fail; (iii) T_a is exact when U³ = I (U² = U^{−1}, real f), excluded with reason; the closest remaining case is 4.8e−6, about 10⁹ × noise. Fresh agent: no defect, and Oinf's series is summable (no junk tsum).
- 2026-12-21, **LEAN BetBarrier**: the barrier is exactly multiplicative, and 3ρ₀ is the sharp one-step factor (infinite geometric law). Prior-art grep: none.
  - QgInf_barrier: g ≡ 2 mod 3, g² ≡ 1 mod 3^{n+1}, 0 ≤ θ < 1 ⇒ QgInf_{n+1} = 3(1+θ²)/(1+θ)²·QgInf_n.
  - QgInf_succ_le: QgInf_{n+1} ≤ 3(1+θ²)/(1+θ)²·QgInf_n for every g ≡ 2 mod 3 (the L → ∞ limit of BetGrowth.Q_succ_le). Sharpness, previously VERIFIED, is now LEAN.
  - Helpers: twist_of_sq, hasSum_odd_Pgeo (1/(1+θ)), hasSum_even_Pgeo (θ/(1+θ)). Replay PASSED.
  - e278: barrier identity matches e260 to 6.6e−16; wrong variants (no hypothesis, θ-free 5/3, mod 3^n only) fail by ≥ 4.6e−2; θ = 0 skipped with reason. Upper bound: 160 cases, 0 violations; 0.99·3ρ₀ violated (16).
  - Fresh agents (two rounds): no Lean defect. Docstring defects found and fixed: "ρ₀ = 1/3" was false (ρ₀ = (1+θ²)/(1+θ)² > ½); "attained" needed the Lean upper bound, now added; "sup_g Q_n = ∞" was false for fixed n (max over finitely many residues), now "max_g Q_n ≥ (3ρ₀)^n Q_0 → ∞"; the iterate and the ratio form are labelled INFERENCE.
- 2026-12-21, **LEAN BetLayer + BetLayerInf**: steps (a)–(c) of the layer product law in resolvent form (l2_geometry §7.12). Prior-art grep: none (EJ's marginal results are in ZMod/word form; our BetAE.marg is reused).
  - twist_red: T^{(n+1)}_c(y) mod 3^n = T^{(n)}_c(y mod 3^n), for any g (so lifts are U-invariant).
  - twist_of_pow, twist_totient: Euler period φ(3^{n+1})k.
  - orth_twist: for 3 ∤ g, h ⊥ lifts ⇒ h∘T_i ⊥ lifts (the new layer is invariant).
  - syrg_marg, lawInf_marg: the fibre sum of the level-(n+1) law is the level-n law, in ℕ coordinates; infinite geometric law.
  - Replays PASSED. e279 (326700 exact checks; wrong variants fail; one "wrong variant" turned out TRUE and was replaced), e280 (1120 exact checks, lawInf 2.2e−16), e281 (4576 exact checks; 3 | g and the period one level short both fail).
  - Fresh agents (three): no Lean defect. Docstring fixes: the orthocomplement claim needs 3 ∤ g (counterexample g = 3); "g = 3 twists are constant" holds only for 2c ≥ n.
  - Next: BetLayerProduct, giving δ_{n+1} = 3^{n+1}‖h‖² and δ_{n+2} = 3^{n+2}(1+θ²)‖O(h)‖².
- 2026-12-21, **LEAN BetLayerProduct: the layer product law in resolvent form**, for the infinite geometric law, g ≡ 2 mod 3.
  - delta_layer: δ_{n+1} = 3^{n+1}‖h‖², with h = f_{n+1} − (lift f_n)/3 the new layer (hv_orth: h ⊥ every lift).
  - delta_layer_succ: δ_{n+2} = 3^{n+2}(1+θ²)‖O h‖². The lifted part contributes exactly Q_{n+1} and nothing to the increment.
  - Helpers: lift_sum3, fiber_sum, Ov_add, Ov_lift, Ov_orth (O preserves the new layer, via orth_twist inside the tsum).
  - Replay PASSED.
  - e282 (written by the auditing agent): all identities hold to ≤ 2.3e−14 over 168 cases. δ_{n+2}/δ_{n+1} = λ_{n+1} of §6 (1.4e−14, VERIFIED). Five wrong variants fail; coincidences explained (θ = 0; g² ≡ 1 mod 3^{n+2}).
  - Fresh agent: no Lean defect. Docstring relabelled: the ratio form needs δ_{n+1} > 0; λ identification VERIFIED not LEAN; O = (1−θ)R is INFERENCE.
- 2026-12-21, **director's orders (16), items 1–3** (l2_geometry §7.13; e283, e284).
  - Depth-18 recursion for g = 2 reproduces law17 exactly.
  - θ = ½: λ_k(2)/M̄_k − 1 decays 0.00167 → 0.00088 (k = 10 → 17); Σ log = +0.00765; Π-limit 1.011–1.014 (director's 1.014 consistent).
  - Percentile of λ_k(2) among shell-1 g rises to above every sample for k ≥ 14 (z = +17 at k = 17; same at 0.51): g = 2 is an extreme but converging outlier.
  - θ > ½: λ_k(2) < 1 for k ≥ 4, so g = 2 is on a good branch.
  - Item 3: ladder identity VERIFIED; cross-level double resolvent REFUTED (overshoots by the CS factor ≈ 1.14); 3b true but not a growth mechanism; spectral mass near 1 typical at n ≤ 10.
  - Mechanism hypothesis ℓ(2) = 1 with a testable prediction for item 4. Next: items 4, 5.
- 2026-12-21, **director's orders (17)** (l2_geometry §7.14; e285, e286).
  - Item 1, height test: FALSIFIED by the pre-registered criterion. 2^m (ℓ = 5, 7, 11, 13) and ℓ = −1, −5 are typical by k = 15–17; only g = 2 stands out (z = +17).
  - Item 2: the layer spectrum is Haar-flat (±1 %) by size and by phase for every g; the excess sits at coarse phases. CORRECTION of the §7.13 mechanism hypothesis.
  - Item 3: the neighbours 2 + j·3^k turn typical soon after the forced agreement (levels 5–13).
  - Item 4: the excess rate drifts (0.95 → 0.88 at ½); at ½ it is the σ slow mode by construction; at 0.55 two components; at 0.6 the rate approaches 1 − θ².
  - Item 5 not stated. Next candidate: the algebraic 2Z+1 dilation as what distinguishes g = 2.
- 2026-12-21, **deep dive + overlap points** (paper/deep_dive_2026-12-21.md; e288, e289, e290).
  - H\* (integer fixed point) FALSIFIED: 11/4, 16/5, 25/8 typical. H\*1 (lag-1 fixed-point resonance), pre-registered in f432a62, FALSIFIED by its own criterion. Only 2 and B (root of g³ − 2g² − 3) remain slow outliers (z = +17, +14.7 at k = 17); post hoc, SPECULATION.
  - **Overlap points (new):** D2 (x³ + x² + 3), D4, D6, D7 have exact word-map collisions (3-adic Garsia/Pisot), e.g. (1,3,a+1) ≡ (3,2,a) at D2. Layer tables: λ(D2) = 1.072 at θ = 0.51 (stationary), so Q grows exponentially above ½; subcritical at 0.55.
  - **Exact certificate (e290; elementary positivity bound Q_{n+L} ≥ F_L Q_n, classes exact in Q(α)):** Q_n(D2) → ∞ for θ ∈ (½, 0.51512). Control g = 2: F_L = A₂^L exactly. Pending adversarial review; not LEAN.
  - Top-digit dephasing identity VERIFIED to 3.3e−11 (e289); it is the operator form of the elementary bound 0.51365 (not new as a bound; Lean-able). The k-digit martingale variant is no easier than Theorem A (noted so it is not retried).
  - Next: fresh-agent review of the certificate; Lean target BetOverlap (positivity block bound + the D2 rewrite family) after prior-art grep.

- 2026-12-21, **director's orders (18), the overlap locus** (paper/overlap_locus.md; e291–e295; BetOverlap).
  - Item 1, **LEAN `BetOverlap.D2_exceptional`**: the root z ≡ 2 mod 3 of x³ + x² + 3 has QgInf(z mod 3^n) → ∞ for every θ ∈ (½, 0.501].
    - Replay PASSED; prior-art grep none; audit e292; the fresh-agent statement attack found no defect.
    - The range up to 0.51512 is computer-assisted only.
  - Item 2, catalogue e291 (L ≤ 5, letters ≤ 6): 48005 roots, 843 with certified θ_c^(4) > ½, 5 ≥ 0.505, 1 ≥ 0.51 (E1, root of g² + g + 3, 0.51989).
    - Every exact overlap root has θ_c > ½ (PROVED paper; reviewer confirms).
    - **CORRECTION** before commit: the draft's "E1 only above 0.51" is an L_cert = 4 artefact. At L = 5, R1b certifies 0.5103.
  - Item 3, e293, K = 12, θ = 0.51:
    - the top-40 cumulative-S branches all sit on E1 or D2;
    - the reviewer showed that cumulative S is fixed by levels ≤ 4 (corr 0.974), so the "dim ≈ 0.82" of §6.6 was a count decay, not a dimension (CORRECTION);
    - the clean late-sum statistic (Σ_{7..11} log λ ≥ 0) selects 78 residues, all near overlap roots (E1 27, D2 28, R1b 9, D4 1, R5 1, the L = 5 root 911060057 12). VERIFIED, reproduced.
    - K = 14 run pending.
  - Item 4, e294: sep_L(2) = 1, 4, 7, 9 for L = 2…5. This is median-typical at L ≤ 4, and at L = 5 it equals the minimum over 300 random units (13 % tie). g = 2 sits at the well-separated extreme. sep_L = root_L (PROVED paper, Hensel, letters ≤ 6).
  - Item 5: the half-spin condition z*₁/z*₂ = −g^{±1} has solution set exactly {2, B}, so it gives no third point.
    - **CORRECTION** in the deep-dive note: g = 2 is −g^{−1}, not −g.
    - The third-point test from the overlap condition is pre-registered (ef44279, plus an addendum before the run: R1b not a true prediction, k ≤ 11 already computed).
  - Item 6: CONJ OL recorded, restated after review. Index by word total, not length, since roots of a fixed length accumulate. OL ⇒ dim B_θ = 0 ⇒ Lemma D.
  - Next: e293 K = 14 class counts and late sums; e295 run; E1 Lean instance.

- 2026-12-21, **director's orders (19), borrowed ideas: H and E** (overlap_locus.md §7, §8; e296, e297).
  - **H: LEAN `BetHeight.root_sep_eq`.** Every 3-adic overlap root z of two distinct words of length k and total A satisfies v₃(z − 2) < k + A log₃2.
    - Squeeze via the factor theorem: (z − 2) ∣ D(2) ≠ 0 (offset_inj), |D(2)| < 3^k 2^A (G_lt). No P′ bound is needed, so the kill criterion does not arise.
    - Replay PASSED; prior-art grep none.
    - Audit e296: 589,898 pair-roots with L ≤ 5, 0 failures; v₃(ρ − 2) = v₃(D) exactly in every case; wrong variants fail.
    - Fresh agent: HOLDS.
    - Rational g ≠ −1: PROVED paper (ℓ-adic freeness plus the same squeeze).
    - Under CONJ OL: θ_c(2) = ½ (conditional).
  - **E: NO** (kill criterion met, both modes).
    - Pairwise separation is vacuous at length n.
    - Binary m-fold determinants factor into pairwise minors (exact), or vanish identically for equal totals.
    - Excess 3-divisibility is random-like (0.40, 0.108 against 1/3, 1/9).
    - The gap to close is a mixing quantity: max multiplicity is 5e5 below trivial at n = 12; max/mean = 12.2.
  - Next: G probes (g versus g^{−1}, g^5, 4g) on the GPU after e293 K = 14 and e295; then T; S.
- 2026-12-21, **orders (19) G, T, S** (overlap_locus.md §9–11; e298, e299).
  - G, kill met: no invariance. Under g⁻¹, g⁵, g⁷ and 4g, the late-growth statistic of g and its image are uncorrelated (|r| ≤ 0.04, all 118,098 shell-1 residues mod 3^12, θ = 0.51). 0/78 late-bad residues map to late-bad ones. The images of the certified-unbounded E1, D2 and R1b decay typically (T ≈ −0.12 against −0.135 typical). VERIFIED.
  - T, killed; it reduces to LE. Variational form: the supremum of the layer Rayleigh quotient is max A₂P_{θ²} over the new primitive roots, which tends to W_θ(1) = 3ρ₀ > 1 for every θ and does not depend on g within a shell (PROVED paper from §7.12). The fixed-point / equivalent-norm form hits the same supremum (INFERENCE).
  - S: no sharpening. Aitken and Prony recover the controls exactly. At θ = 0.6 there is a single mode at 0.680. At ½ the leading mode drifts 0.92 → 0.86 even after cancellation (non-stationary), and a k-parity mode ≈ −0.61 appears. The tail-corrected Π λ/M̄ at ½ is 1.0130, inside the old range.
- 2026-12-21. **LEAN `BetOverlap.E1_exceptional`.** The quadratic point (−1+√−11)/2 has Q_n → ∞ for θ ∈ (½, 0.505]: the length-3 constant KE1 with corner bounds; the 0.51989 value is window-certified only.
  - Replay PASSED; audit e300 (relation, rewrite 0/500 failures, wrong variants; KE1(0.51) = 0.9895 < 1); fresh-agent attack HOLDS (all items; Lean proves the wrong variant KE1(0.51) < 1).
- 2026-12-21, **orders (20) record.**
  - D2 and E1 are LEAN exceptional points: roots of the trinomial-like x³ + x² + 3 and x² + x + 3, agreeing with 2 to 1 and 2 digits.
  - G no; T and S reduce to LE or give nothing. Standing wall: where the layer spectral mass sits.
  - **CONJ-R** stated (l2_geometry §7.15): Diophantine separation from all collision roots, |g − ρ| ≥ C^{−1}3^{−k}2^{−A}, implies θ_c(g) = ½. H gives the hypothesis at g = 2 with C = 1.
  - e301: random units satisfy the hypothesis (C = 1) with frequency 0.953 (L ≤ 4) and 0.900 (L ≤ 5). The covering sum diverges, so the hypothesis is probably measure-zero (INFERENCE), and CONJ-R concerns well-separated g only.
- 2026-12-21, **ops: two workspace restarts diagnosed.**
  - Kernel log: both were cgroup OOM kills of our python (05:22 UTC, a CUDA process with 4.9 GB RSS and the container over its limit; 14:31:38, a 31.7 GB CPU-only python, most likely a reviewer agent's uncapped script). The pod has memory.oom.group = 1, so the whole container died.
  - The cgroup tree is read-only, so no own cgroup is possible. Fix: RLIMIT_DATA, which unlike RLIMIT_AS is compatible with CUDA (verified), applied by run_capped (`--rss`, plus a process-group watchdog) and by a venv sitecustomize.py (12 GB default) for every python, agents included. Rule recorded in CLAUDE.md §3.
  - The e293 K = 14 run was lost. Q_batch has no leak (flat 256 MB over 1000 calls), but K = 14 needs ≈ 4 h of GPU at B = 20. Deprioritised: item 3 is answered by the K = 12 late statistic.
- 2026-12-21, **e295 third-point test (pre-registered ef44279 + addendum).**
  - P1 PASS: D4 and R5 are supercritical at 0.51 (gm λ = 1.0103, 1.0037) beyond their certified θ_c^(4).
  - P2 PASS: B is subcritical (0.9746).
  - P3 FAIL: weak-root excess invisible.
  - P4 PASS: Spearman 0.943.
  - The excess at overlap roots is flat in k (converged supercritical λ); at 2 and B it decays.
- 2026-12-21, **orders (20) P (e302, pre-registered d359fb4).** 28,557 unit roots of irreducible polynomials, deg ≤ 4, height ≤ 6.
  - Shell 1: P(BAD | collision) = 0.42 against P(BAD | non-collision) = 0.0016 at θ = 0.505 and 0.0004 at 0.51 (Fisher p = 1e−11, 4e−14). Kill not met.
  - All 12 collision polynomials have constant term ±3 (x² + x + 3, x³ + x² ± 3, x² − 2x + 3, …). T is monotone in θ_c^(4) except one adjacent pair. C-but-GOOD are all weak (7/7). Certified roots are all BAD.
  - Non-collision BAD roots: at 0.51 all lie near strong roots or the L = 5 root 911060057 (post hoc). At depth 18 they are transient bumps that detach by k ≈ 12.
- 2026-12-21, **orders (20) B and B2** (e303, e304).
  - B: the bump law holds. Detachment n*(m) = m exactly, then x_k ≈ 0 (|x| ≤ 0.008). The plateau is P(m) ≈ ε(z)·m − b(z) (E1: 0.122 m − 0.37; D2: 0.107 m − 0.20 at θ = 0.51) and does not depend on depth. Kill not met.
  - B2: the L ≤ 5 catalogue has no root within more than 9 digits of 2, so it cannot explain 2's excess at k ≥ 9 (H: such roots need pairs of length ≥ 6–10). At k ≤ 8 the magnitudes match, but noisily.
  - **Obstruction:** the additive bump budget Σ_ρ ε(ρ)d(ρ) diverges for every θ < 1, with base (√(1−θ²) + θ)² > 1 (heuristic). So H + additive bump law cannot give θ_c(2) = ½. The missing lemma is a sub-additive (quasi-orthogonal) interaction bound for bumps, i.e. LE in root coordinates.
- 2026-12-21, **LE₂ two-digit averaging (e305; l2_geometry §7.8c). Kill criterion met for the pointwise form.**
  - Data: e267 at K = 11 now saves Φ_k. Shell 1, θ = ½ and 0.51.
  - The mean ratio E V2_k / E V1_{k−1} is 0.36–0.37 (k = 5…10), matching γ ≈ 0.36.
  - Pointwise there is no contraction: the max ratio reaches 5645 at k = 10, and max(V2 − 0.36·V1)/E V2 grows about 1.65× per level.
  - The L¹ residual stays at 0.48 (no decay), and the top 1 % of m₀ carry 37 % of the mass by k = 10. VERIFIED.
  - Reading (INFERENCE): fixed-width digit averaging inherits the cascade intermittency. LE₂ needs a concentration-aware averaged statement.
  - Next: the tail count N_k(t).
- 2026-12-21, **G/T/S re-review (fresh agent): visible CORRECTIONs in overlap_locus §9–§11.**
  - §9: "kill" was a logic error. The maps tested are non-ergodic, and a null set cannot be refuted by moving points. Corrected to "no invariance mechanism found". Added: overlap roots are algebraic integers, so 1/E1 and 1/D2 are roots of no pair.
  - §10: the shell-1 variational supremum is A₂(1+r)(1+r²)/(1−r³) (1.349 at ½), not 3ρ₀. The fixed-point kill is invalid: the m-step norm decays for typical g. "Reduces to LE" is downgraded to INFERENCE.
  - §11: −0.61 is not a stationary mode. The tail-corrected Π at ½ is 1.013–1.017, depending on the tail rate.
- 2026-12-21, **e305 tail count (l2_geometry §7.8c).**
  - The log-body of V2/E V2 is stationary (var log ≈ 1.5, k = 4…10): not a bulk cascade.
  - The typical m₀ contracts at about 0.34 per level, against 0.365 for the mean.
  - The far tail (x > 30) is 2–3 isolated supercritical residues with growing size. VERIFIED.
  - SPECULATION: γ as a pressure of the branch tree. Test: the top-share at K = 12.
- 2026-12-21, **shell-1 λ band (e306; l2_geometry §6.2).** The reviewer's closed form was reproduced independently. In shell 1, 0.714 ≤ λ ≤ 1.349 at ½, against Harnack's [0.6, 5/3].
  - Why: κ is supported off 3Z, and the compressed Toeplitz form has a 2×2 Bloch symbol.
  - Status: the upper bound is PROVED (paper) for the unprojected quotient; the layer-projected quotient is VERIFIED for k ≤ 6. The wrong variant (unrestricted support) gives 5/3.
  - The bound is still > 1 for every θ, so this tightens constants only.
- 2026-12-21, **e305 at K = 12 (θ = ½).** At k = 11 the top-1 % share is 0.41 (rising from 0.37), var log stays at 1.54, and the x > 100 count is 2, 3, 5 for k = 9–11. The pressure speculation survives one level. VERIFIED. Next: the P/B/B2 review, then a direct count of supercritical branches versus V2 mass.
- 2026-12-21, **e305: V2 against S (I33).**
  - corr(log V2, S) ≈ 0.68. The regression slope is b ≈ 5, with R² ≈ 0.45.
  - At 0.51 the supercritical set (13 % of residues at k = 10) carries 51 % of the V2 mass. VERIFIED.
  - SPECULATION: γ is a pressure of the S-walk at exponent about 5.
- 2026-12-21, **P/B/B2 review (fresh agent): visible CORRECTIONs in overlap_locus §12–§14.**
  - §12 holds. It survives dropping the certified roots (p = 1e−4, 3e−11), and a new control (0/633 shape-matched N roots BAD) strengthens it.
  - The "constant term ±3" is forced: h(0) = ±3^{L−2}, j ≥ 1 PROVED for m = 2, plus the height cap. The "no persistent N-bad" verdict is downgraded to INFERENCE.
  - §13 is mostly an identity: n* = m is forced and the slope is the root's mean profile. The content is the m-independence of the dip.
  - §14: the conclusion (a centred interaction bound ≈ LE) holds, but the base-(√(1−θ²)+θ)² argument ignores registration. The cleaner refutation is that the uncentred budget contradicts Theorem A at typical g. The negative-intercept remark is WRONG (registration delay) and is withdrawn.
- 2026-12-21, **e305 review (fresh agent): §7.8c CORRECTION; I33 withdrawn.**
  - The mechanics hold (5e−14).
  - The w = 2 non-contraction is a fixed-window artefact: a random-phase null shows the same symptoms. The rising tail share is a sample-size effect. The V2–S correlation is about 85 % a mod-81 class effect. E e^{5S} is flat at ½, so I33 is contradicted.
  - New lead: the w = 5 window contracts pointwise (max ratio ≤ 0.8, k ≤ 11). γ = π̄ contraction (0.337, pointwise) × phase-factor growth (about 1.08).
  - Next: reproduce w = 5, then state the wide-window lemma.
- 2026-12-21, **adelic picture (I34; paper/adelic.md; e307).** f̂_n(x) = E[e_ℝ(xY_n/3^n)·ē₂(xY_n/3^n)], by the product formula. PROVED; exact check n ≤ 4, error 8e−15; the wrong variant fails by ≥ 1. Next: the real-phase vs twist split of Q_n.
- 2026-12-21, **adelic §3 (I35; e308).**
  - PROVED (paper, elementary): the joint law of (Y_ℝ, Y₃) is singular for every θ ≠ ½ (Shannon–McMillan covering, entropy < log-Jacobian). At ½, P(a) equals the Jacobian, so ½ is the unique candidate for an a.c. joint law. This is a second criticality at ½, independent of A₂ = 1.
  - CONJ "Collatz tile": joint a.c. at ½.
  - e308 Monte Carlo (J₂, H(a₁ | cell)) is inconclusive: the controls at 0.45 and 0.6 behave alike, with deficits of only 0.7 % and 2.9 %.
  - Next: a fresh-agent check of the singularity proof, then an exact joint recursion.
- 2026-12-21, **adelic review (fresh agent).**
  - The §3 singularity Proposition HOLDS. It generalises to all letter laws except 2^{−a}, via λ − H = KL divergence, and is folklore in form.
  - CORRECTIONs: "contract at both places" is wrong (only on average); the transfer-formula indicator is vacuous; "independent criticality" is overstated (same root cause, P = Jacobian).
  - New: at ½, μ is the stationary law of the **Collatz branches** y/2 and (3y+1)/2 on ℝ × Q₃ (each with Jacobian ½). Under entropy regularity, a.c. forces a tile K = K/2 ⊔ (3K+1)/2 (DRAFT).
  - The CONJ is restated as the Collatz tile. Decisive question: m(ψ₀K ∩ ψ₁K) = 0.
- 2026-12-21, **orders (21) received (Collatz tile: K1 exact J₂, K2 contact graph, K3 property-(F) analogue).** Recorded: P as "bad only via collision", and the super-separation of 2, which means CONJ-R must be Hochman-type (overlap_locus §15).
  - Prior-art search for K3: Rozier (arXiv:1805.00133) has a real × 2-adic plane embedding of the parity map, self-similar, dimension 1. Steiner–Thuswaldner (arXiv:1203.0758) give rational self-affine tiles, base 3/2, in ℝ × Q₂ with a single multiplier. Eliahou–Verger-Gaugry (arXiv:2504.13716): base-3/2 numeration and Collatz. None treats the two-multiplier IFS {y/2, (3y+1)/2} on ℝ × Q₃.
- 2026-12-21, **orders (21) K1 and K3 (adelic.md §5; e310, e311).**
  - K1, exact cylinder J₂ (brute-force verified): at θ = ½, J₂ ≈ C·n^{0.72} to n = 23 bits. The increments decay like n^{−0.28}, with no plateau. The kill (linear growth) is not met, but the singular control θ = 0.45 tracks ½ almost exactly, so K1 is undecided. Only bounded J₂ ⇒ L² is proved; the converse is not.
  - K3: the trivial-cycle point (1, 1) has scale-free overlaps from the exact coincidence ψ₀₀₁₁₀(1) = ψ₁₀₀₀₀(1) = 19/32. **Lemma (PROVED):** no Collatz tile contains a box around (1, 1). The Pisot "(F) ⟺ interior point" chain breaks at the lattice step: Z[1/2] is dense, so coincidence points are unavoidable.
  - Generic boxes: overlaps start later as the box shrinks.
  - Next: a fresh-agent review of the §5 lemma, of the J₂ facts and of the a.c. ⇒ tile draft; then K2.
- 2026-12-21, **orders (21) K2 (adelic.md §6).**
  - The relative pair maps live on the lattice Z × Z[1/3]. Each level j is finite, but j is an unbounded walk, so the graph does not close; each signed level saturates at ≈ 0.28.
  - Exact reduction: ΔJ₂(n) = 2⟨P₀g, P₁g⟩, the overlap of the two first pieces. So bounded J₂ ⟺ this overlap is summable. Measured ≈ 0.03·n^{−0.28}: undecided.
  - The Z[1/3]-fundamental-domain speculation is killed by e312: solenoid characters are up to 0.12, against s.e. 3e−4.
- 2026-12-21, **e309 (60M samples):** at ½, D_W in the central windows exceeds 1 (1.075 at n = 10) and is still growing in both directions; no saturation yet. The θ = 0.7 control saturates 3-adically but not in the real direction. Real tail t·P(Y_ℝ > t) → 1.91. Undecided.
- 2026-12-21, **e313: wide-window contraction reproduced** (w = 5 max ≤ 0.84, w = 6 ≤ 0.49, k ≤ 11), **with a caveat:** at fixed w the max ratio grows with k (w = 4 crosses 1 at k = 10). The LE₂ target becomes a growing window or a quantile/large-deviation statement.
- 2026-12-21, **tile review (fresh agent) + e314.**
  - a.c. ⟺ tile is now PROVED (paper) without the entropy condition: the CONJ is exactly "a Collatz tile exists".
  - CORRECTION: J₂ ≤ (n+1)(⌊R⌋+1)/R holds unconditionally (lattice Z[1/3] counting), so the K1 "linear growth" kill was vacuous.
  - The K3 Lemma holds, with a corollary: every positive integer in the backward Collatz tree of 1 is a coincidence point.
  - CORRECTION: the K3 broken step is the two multipliers / no translation tiling, not the lattice. Z[1/3] is preserved, and the parity-selected forward branch on it is Collatz. The chain is ill-posed, not refuted.
  - e314: twelve rational neighbours of 2 (K = 17, θ = 0.51) look typical, with no height effect.
- 2026-12-21, **adelic §9:** (i) tile ⟺ the 2-adic Syracuse map has a geometric natural extension on Z₂ × K (PROVED given §7); (ii) INFERENCE: the 1-D toy tile converges geometrically because its pair dynamics is uniformly expanding, while ours is not (the real factor 2/3 for b = 1 allows returns), which fits the power-law ΔJ₂. Tile question still open.
- 2026-12-21, **orders (22) record.** The Collatz Rauzy fractal K is named, and the open problem is stated in README. CORRECTION (e314): per layer, g = 2 is z = +8 at k = 15–16, matching the earlier z = +17. The 'typical' reading came from an early-layer-dominated average. The other rationals, including ½, are typical, so the excess is specific to 2 and not a height effect.
- 2026-12-21, **orders (22) R0 prior art (adelic §11).** Not found as such. The abstract equivalence (Jacobian sum 1: positive measure ⟺ tile ⟺ normalized Haar) is standard. Steiner–Thuswaldner tiles have a single rational base (3/2 lives in ℝ×Q₂), not two multipliers in ℝ×Q₃. AFS 2008 is numeration only. Akiyama Theorem 2 was verified from the PDF ((F) ⟹ 0 inner point, implication only); the 'exclusive' iff is unverified. Petojević–Tamura 2611.39424 (verbatim §6, §10) is a log-real × Z₃ random walk with nonsingularity and time-n a.c., with no stationary law, tile or natural extension. Next: JT step 1.
- 2026-12-21, **orders (23) Z1 (paper/collatz_zeta.md §1–2, e318).** Z_k(0) = −½(4/3)^k is PROVED (paper) by a last-step recursion S_{k+1} = S_k + 2^{k−1} + (4/3)^k/6 and VERIFIED exactly for k ≤ 14; the wrong variant fails. Lean is deferred (one-lemma rule). Prior art: none found (Applegate–Lagarias I/II have no Dirichlet series; one unreliable preprint has a "Dirichlet transform"). s ↔ θ(s) = 1/(1+3^{−s}).
- 2026-12-21, **JT step 2 (e315, VERIFIED).** At the global rationals r = 2^m/3^k (m ≈ k·E a), the product formula collapses the joint character to a 2-adic character of the reversed Collatz numerator (per-sample identity 1e−9). Measured |μ̂(r, r)| ≈ 0.025/√k for k = 4–16 at θ = ½ (6σ at k = 16); 0.6 and 0.45 are similar. Controls (−r, r) and generic rays are at noise. The leading local-CLT constant C* = Σ_{d≥0} φ_R(2^d) − φ_R(½) ≈ 0.002 ± 0.0015 (≈ 0), because the reversed 2-adic variable is exactly Haar on odd 2-adics at θ = ½. So the observed term is subleading. e316 (semi-exact DP, k ≤ 256) is running.
- 2026-12-21, **e316 (semi-exact DP, k ≤ 256). CORRECTION to the e315 entry above.**
  - At θ = ½, √k\|μ̂(r_k)\| falls 0.0275 → 0.0091 over k = 8 → 64, so \|μ̂\| ≈ k^{−1.3…−1.5}, not k^{−1/2}. The "no L² density ⇒ no tile" speculation is not supported.
  - At θ = 0.6, ≈ 0.009/√k; at θ = 0.45, no decay for k ≤ 256. Both fit the proved singularity.
  - The resonance cancels to leading order exactly at θ = ½ (INFERENCE: a critical-point detector).
  - JT step-1 table in adelic §12: steps 1–4 survive exactly; the 3-adic confinement (7.16) breaks with loss; Prop 7.3 breaks structurally on Z[1/3]-diagonal frequencies (product formula). High-precision θ = ½ rerun pending.
- 2026-12-21, **KT (adelic §13).** KT1 (PROVED paper): in a tile, no incomparable-pair coincidence point is a density point of K. Corollary: (1,1) and the diagonal backward-tree integers are non-density points of K. KT2 KILL: near-coincidence at bounded |j| covers only measure O(ρ²), because coincidence points of bounded-|j| relative maps lie in the locally finite set ∪(3^j−1)^{−1}Z[1/3]. Unbounded |j| needs a density rate (boundary regularity) and is not pursued.
- 2026-12-21, **LE₂ stated (l2_geometry §7.8d, e319).**
  - The quantile form LE₂-Q (γ + ε_w ≤ 0.574 at w = 2, 0.50 at w ≥ 5, flat in k) is only a restatement: it is implied by the mean contraction 0.365.
  - The real target is the growing-window pointwise form LE₂-W with w(k) = ⌈log₃k⌉ + 3: max ratio ≤ 0.56 for k ≤ 11 (VERIFIED); log₃ k is the sub-Gaussian union-bound scale.
  - Proof plan: top-digit averaging is an exact complete character sum, since the subgroup 1 + 3^{k−w}Z acts affinely when w ≤ k/2. So V_{w,k} is an explicit quadratic form, and LE₂-W becomes a 3-adic large-sieve comparison. Next: the closed form, checked against e313.
- 2026-12-21, **referee of JT (adelic §12 review; e320 imported).** A (product formula) and C (DP) are CORRECT by exact and brute-force checks.
  - CORRECTION: C* = 0 holds exactly (3e−15), but by a real-place telescoping C* = −lim φ_R(3^s/2), not by 2-adic Haar.
  - Exact resonant decay at ½: |μ̂(r_k)| ≈ 0.72·k^{−3/2}, VERIFIED to k = 2048 (the earlier exponents were pre-asymptotic). At θ = 0.6 it is ≈ 0.0084/√k; the θ = 0.45 non-decay was a transient.
  - "Critical-point detector" and "L² mass summable" are downgraded to INFERENCE; "fits singularity" is withdrawn.
  - JT verdict: Tao-strength joint decay fails on the Z[1/3]-diagonal set at exponent 3/2 (numerics). The off-resonance bound stays CONJ.
- 2026-12-21, **e317/e321: resonance neighbourhoods.** The ghost factorisation holds for 3-adic offsets but fails for real offsets (ratio ≈ 2, k ≤ 14). Off-centre resonances decay faster than the centre: δ = 0.15 gives 0.0085 → 0.0009 over k = 8 → 32, against the centre 0.0094 → 0.0028. So the L² divergence argument is not revived. An int64 overflow in the direct 3-adic path (k ≥ 20) was caught by the δ = 0 control and is now guarded; e315 is unaffected.
- 2026-12-21, **orders (26) M (adelic §14, e322).** The director's (a) and (b) are PROVED (paper) and VERIFIED to 1e−15 against the independent DP; (b) is the same identity as our C* telescoping. (d): the exact d-sum reproduces e320's k^{−3/2} values identically, with limit π^{−1/2}\|Σ(b−½)d(b)\| = 0.7223. There is no second cancellation (Σd ≠ 0): the resonance sits at the centre of Bin(2k,½), where the pmf difference is O(a^{−3/2}). (c) is not re-derived: it reduces to a cross-term identity, now under review. The DP's never-crossing branch (m < 0) was added.
- 2026-12-21, **orders (26) L (l2_geometry §7.8e, e323).** The exact Fourier form of the top-digit averages is VERIFIED (≤ 2e−16), and all m-spectral mass sits on 3 ∤ η (= §7.8). The rewriting alone is tautological, which honestly meets the kill criterion's spirit. Through the layer recursion, LE₂-W ⟸ (P) pointwise participation contraction + (LS) a two-sided 3-adic large sieve for the frozen spectrum at the self-referential phase (needed: C₁/c₁ < 3) + (T) weak top-digit coupling. (LS) is the hard core. Next: dump spectra (e267 GPU) to measure C₁, c₁, η_w.
- 2026-12-21, **review of M (adelic §14).**
  - (a), (b) and the D > n branch are CORRECT (brute force 2.4e−15).
  - (c) is PROVED (paper) by the referee: the shift acts as e^{2πit} on ℓ², and Σ_a cos^{2a}πt·sin²πt = 1 gives Σ_{Λ∖0}\|μ\|² = Σ_H\|μ\|², with the needed end-decay from Tao Prop 1.17. VERIFIED for u = 1 to 1e−6.
  - CORRECTIONs: the k^{−3/2} limit and Σc = 0 are conditional on decay of φ_R(3^b/2) (VERIFIED, not proved); the no-second-cancellation witness is S ≠ 0.
  - The solenoid L² question reduces to Σ_{u,b}\|μ(3^b u/2)\|².
- 2026-12-21, **L test (e324 GPU, e325; K = 11).**
  - (P), the participation contraction, holds class-wise uniformly (max ≈ 0.35–0.36, w ≥ 4): VERIFIED, a candidate lemma.
  - (LS) is false per m (max VF/π grows 3× per level) and no easier class-wise (it tracks V/V_prev); (T) is 10–28 %.
  - KILL per orders 26: after factoring out (P), the needed bound is LE₂-W again, so the large-sieve reduction is dead.
  - Survivor: prove (P). Its L⁴ layer-spectrum content has no self-reference.
- 2026-12-21, **T (adelic §15, e326): one shot, then parked.**
  - Lemma T1 (PROVED paper): if the parity weight ρ ∈ (0,1) a.e., then g_S > 0 a.e. (×2-ergodicity on the solenoid). With Lemma Z, a tile forces ρ ∈ {0,1} on positive measure, so "no tile" ⟸ (R).
  - Probe: the mixing H = E ρ(1−ρ) falls ≈ 0.95 per 3-adic digit (0.209 → 0.152, J = 2…7), with no saturation and no dependence on real resolution. (R) is open and doubtful, so the tile track is parked.
- 2026-12-21, **orders (23) Z2 (collatz_zeta §3, e327).** Exact backward-tree tables to k = 16; the Hurwitz form is checked against brute force. The increments of D_k(s) decay at s = 0.5, are erratic and non-decaying in [−0.3, 0.2] (exactly 0 at s = 0), and grow for s ≤ −0.25. ν fluctuations decay ≈ 0.84/level, so δ ≈ 0.18 and the predicted σ₀ ≈ −0.16. The data place the edge in (0, 0.5): the prediction is not supported, but not killed (erratic data). Next: a smoother estimator, k = 17–18.
- 2026-12-21, **Z2 smoother estimator (k ≤ 17, chunked under mem=8).** The windowed RMS of \|Δ_k\|/\|s\| decays for s ≥ 0.05 (slowly near 0), is flat at −0.05 and rises for s ≤ −0.1. CORRECTION: the edge is σ₀ ≈ 0 (−0.05…+0.1), not in (0, 0.5); inconsistent with the predictions −0.16 / −0.25. INFERENCE, to be reviewed: the strip closes at s = 0 ↔ θ = ½.
- 2026-12-21, **Review of T1 / e326 / L kill (fresh agent).**
  - T1 CORRECT (a.c. moved into the hypothesis).
  - e326: CORRECTION. Real refinement matters at coarse R, and the probe can only refute (R), never support it. Parking stands.
  - L: VF code CORRECT, and (LS) per m is FALSE at all w. CORRECTION: "class-wise ≡ LE₂-W" rested on w = 4 only. At w = 5–6 the frozen ratio (0.36 vs V 0.44, P 0.34) grows only ≈ 1.05 per level. The obstruction is (T), the top-digit coupling, which rises with k. Next: (P) lemma, and quantify (T).
- 2026-12-21, **Z3 step 1 (e328, k ≤ 22; collatz_zeta §4).**
  - Exact residue-class form: the pole at z = s+w = 1 has residue exactly b(s)^k (PROVED; checks 1e−13, wrong variant fails, s = 0 control).
  - s ∈ (−1,0): Z_k/b^k → ∞ for z > 1 (PROVED, via positivity and the cycle).
  - s > 0: Z_k/b^k → 0 for z > 1 (R → −ζ(z); VERIFIED trend). The pole-line finite part diverges linearly, and z < 1 diverges.
  - No positive-width strip at any s ≠ 0, so the prediction is not confirmed and the kill is not met. Only the convergence *rate* closes at s = 0: D(s) = log cosh(s ln3/2) (INFERENCE).
  - Next: a review; if Z3 continues, a w-dependent growth rate (pressure).
- 2026-12-21, **(P) at K = 11 (e329).**
  - The class-wise max of π̄_k/π̄_{k−1} *falls* toward 1/3 as k grows (w = 3: 0.390 → 0.353; w = 8: 0.339), with no extreme-value drift, unlike V and VF̄.
  - Shell-1 E π|P| ratios decay geometrically, with limit ≈ 2.06 (Gaussian 2).
  - The class-averaged δ ratio is 1.000.
  - (P) is the uniform piece; the LE₂-W obstruction is the phase/(T) part. VERIFIED. A K = 12 extension is running.
- 2026-12-21, **(P) at K = 12 (e324 GPU 313 s; e329, e325).** The class max of π̄ is still falling (w = 3: 0.3485; w = 8: 0.338), and the E π|P| ratio is 1.009. LE₂-W at w = 6, k = 11 gives 0.488. The (T) median is stable at 0.11–0.15. VERIFIED.
- 2026-12-21, **Z3 review (fresh agent).**
  - Code CORRECT (independent mpmath, ≤ 5e−15).
  - CORRECTIONS:
    - poles at z = 1 − m;
    - the s < 0 divergence is proved only for z > 1;
    - the rate is log b(s) ≈ 0.144s (linear), not log cosh, so the D(s) claim is withdrawn.
  - Reviewer proof: Z_k/b^k → 0 for z > 2 − log₂(1+3^{−s}).
  - Without normalization, the strip z > 1+s (width |s|, closing at 0) appears, but only CONDITIONAL on all n reaching the 1–2 cycle, and trivially.
  - Recommend parking Z3.
- 2026-12-21, **Lemma CE (e330).** The class average over g₀(1+3^h t) (2h ≥ n−1) of the layer energy Σ_{3∤u}\|κ̂\|⁴ equals the 2-D energy of the joint law of (L, ζ) at g₀ alone, where ζ comes from the derivative variable Z = −g∂Y/∂g, with (Y,Z) = g^{−a}(1+3Y′, a(1+3Y′)+3Z′).
  - PROVED (paper); VERIFIED exact (≤ 7e−16). The wrong variant fails (6–94 %), and the hypothesis-violated control fails (2–5e−3).
  - Turns the class-wise (P) into a phase-free single-g L⁴ statement. Not a proof of (P).
  - Review pending. Lean candidate for the next session.
- 2026-12-21, **Orders 28 P(1)/P(2).**
  - CE review: the identity is CORRECT and 2h ≥ n−1 is sharp. CORRECTION: it is a Fourier-slice relabelling (μ̂(u,v) = κ̂_{g_t}(u)); it covers the unnormalized energy only, not π̄, and needs w ≤ k/2+1. "What it buys" is withdrawn.
  - P(2): the 4th moment has no small closed recursion. §7.4 non-closure; Prony on exact K = 12 means finds no recurrence of order ≤ 4 (residual ≥ 3e−4). The rate is 0.336 ≈ (1/3)(1.009), but there is no eigenvalue problem to solve. P(2) as posed is not available.
  - P(3): Postnikov is already in use (log coordinates), and stationary phase handles complete sums only.
  - T-vs-w: the GPU run at K = 13 with w ≤ 8 is in progress.
- 2026-12-21, **Orders 28 T/LS (e324 K = 13 GPU 3210 s with w ≤ 8; e332, e325; §7.8f).**
  - The (T) median vs w is U-shaped (k = 12: 0.157, 0.152, 0.115, 0.092, 0.109, 0.178, 0.284 for w = 2…8). It saturates and grows, so the split is lossy.
  - Merged (LS) two-sided is FALSE: C₁/c₁ = 82, 229, 994 at w = 6 (k = 10…12). The one-sided max growth of 1.17–1.22 per level is LE₂-W restated (kill).
  - LE₂-W at k = 12: w = 6 gives 0.601 (rising from 0.49); w = 8 gives 0.394 (flat). This suggests a window w ≈ k/2.
- 2026-12-21, **LE₂ half window + independent-phase null (e333, e334; §7.8g).**
  - With w = ⌈k/2⌉+2 the class max of V_{w,k}/V_{w−1,k−1} is 0.36–0.41 (k = 7…12), flat.
  - The Gaussian independent-phase null (per residue, the data's own π) gives 0.365–0.378. The data track it (×0.96–1.09).
  - Fixed w = 4 crosses 1 under the null too (1.06–1.18 at k = 10–12; data 1.20–1.58). The fixed-window failure is an extreme-value effect, not structure.
  - The w = 6, k = 12 excess (0.60 vs null 0.48) is a single outlier.
  - New CONJ LE₂-H (half window). VERIFIED numerics; review pending. K = 14 GPU run in progress.
- 2026-12-21, **Review of §7.8g (fresh agent).**
  - Computation CORRECT.
  - CORRECTIONS:
    - the null was unfair (the rotation null has 2 dof per residue; the data at w = 4 are at or below it);
    - "independent phases" is withdrawn (residue energies are heavy-tailed, var grows 2.4× per level, inheritance corr 0.94);
    - LE₂-H implies LE₂, so it is not easier.
  - The c = +2 flatness stays below a joint-permutation null (0.48), i.e. the arrangement is favourable.
  - New lead: heavy residues have local ratio ≈ ½ or 0. Next: e335, testing it.
- 2026-12-21, **Persistent branches (e335; §7.8h).**
  - The z-weighted law of the local ratio ρ = y/z is stationary for k = 9…12 (23 % at ρ ≈ ½, 28 % at ρ < 0.05; mean 0.365).
  - The heaviest residues are 3-adic branches with Φ → ¼ and lifts (¼, −⅛, −⅛), hence ρ = ½ exactly (PROVED mechanism); λ → 1.1287 along branch A (supercritical, known from §6.6).
  - Prediction: at the half window the branch dominates its class, so the class max tends to ½ (the sharp LE₂-H constant). Test at K = 14.
- 2026-12-21, **Branches = overlap roots (e336).**
  - The persistent branches A, B, C are E1 (g²+g+3, matching mod 3^17), D2 and R1b: the heavy LE₂ classes are CONJ-R's overlap points.
  - Single-point recursion to depth 16 along E1: Φ ≈ 0.2504 (CORRECTION: not exactly ¼); ρ = 0.5005.
  - λ₁₆ = 1.1298 (½), 1.1089 (0.51), 1.0060 (0.56), 0.9854 (0.57): numerical θ_c(E1) ≈ 0.563, consistent with the certified ≥ 0.534. VERIFIED / INFERENCE.
- 2026-12-21, **Review of §7.8h (fresh agent).**
  - e336 CONFIRMED (independent brute force to 6 digits; product law per g). Identification E1/D2/R1b CONFIRMED (6 independent greedy digits).
  - CORRECTIONS:
    - ρ = ½ is a restatement of persistence. The real lemma: persistence needs a geometric-mean ρ ≥ ½ (a lower bound).
    - The class-max → ½ prediction is WITHDRAWN: the siblings share the class, so the family limit is ⅓. The observed 0.39–0.41 maxima come from regrowing older-sibling lineages.
  - θ_c(E1) ≈ 0.563–0.565 (Aitken on λ₁₇). The certified F_L may saturate near 0.546.
- 2026-12-21, **E1 lineage regrowth (e337).** In E1's ball the branch has ratio ½ (share 0.41) and the siblings die (ratio 0, share 0.2). Their descendants regrow over ages 2–4 (ratio 0.8–66, share ≈ 5 %), then join the bulk (≈ 0.36). This mixture is stable for k = 10–12 and sets the half-window max (E1's class is the argmax, 0.394). VERIFIED; mechanism unproved.
- 2026-12-21, **Sibling path (e336).** Off E1 at level 13 (Φ = −⅛, λ = 0.936): at level 14 Φ ≈ 2e−4 (600× cancellation), then it regrows to 0.0074 by level 16 (≈ 20× the bulk scale). The cancellation mechanism is unexplained. VERIFIED.
- 2026-12-21, CORRECTION (self): the sibling's 2e−4 is the bulk rms scale (≈ 3.5e−4 at k = 14), so it is loss of resonance, not special cancellation. Greedy regrowth is selection-biased; the fair statistic is e337's age table (ages 3–4 ≈ 10× bulk per residue).
- 2026-12-21, CORRECTION to the correction: the rms figures I quoted were wrong (true rms 3.8e−3 at k = 12; median 7.5e−4). The sibling's 2e−4 at k = 14 is ≈ the bulk median, so the conclusion stands. Lesson: no numbers in notes before the check prints.
- 2026-12-21, **θ_c of the overlap roots (e336, depth 16; overlap_locus, new section).**
  - Numerical θ_c: E1 ≈ 0.564, D2 ≈ 0.542, R1b ≈ 0.532 (greedy continuation matches each root mod 3^17).
  - The true order D2 > R1b reverses the L = 7 certificate order; the certificates stop short of the true θ_c. INFERENCE.
- 2026-12-22, **Overlap-root census (e336, depth 16, forced roots).** Numerical θ_c: E1 0.564, D2 0.542, R1b 0.532, shell-2 root 0.530, L5 0.521, D4 0.515, R5 0.512. All are persistent (λ stable ±3e−4 over k = 12–16) and all lie above their certified values. Larger Φ at the root goes with larger θ_c. INFERENCE.
- 2026-12-22, **Root excision (e338).**
  - At w = 6–7 the top LE₂ classes are not near overlap roots (1–3 matching digits, chance level), and excising root classes changes nothing (max 0.601 / 0.460).
  - At w = 8 (k = 12) E1's class is the max. At w = 4, E1's regrowing sibling lineages appear (1.41).
  - CORRECTION: "LE₂-H max = E1 tree" holds only at c = +2.
- 2026-12-22, e334 gains `--rot`, the fair rotation null (complex A₊ per residue mod 3^{k−1}). It reproduces the §7.8g review: at k = 12 the data are below the null at w = 4 (1.58 vs 1.97) and above its range at w = 6 (0.601 vs 0.48–0.57). Ready for the K = 14 rerun.
- 2026-12-22, **K = 14 (e267 GPU 20 918 s; §7.8i).**
  - LE at k = 14: 2.526e−4 (ratio 0.587).
  - (P) class max 0.347 → still falling.
  - LE₂-H at c = +2, k = 13: 0.382 (flat).
  - Fixed w = 6: 0.542 (the k = 12 outlier receded); fixed w = 4: 2.07 (null 2.20, dead).
  - Rotation null: data/null = 1.07–1.10 at the half window, the same as the bulk excess.
  - VERIFIED.
- 2026-12-22, **θ = 0.6 robustness (e267 K = 12, 216 s; §7.8j).**
  - LE ratio 0.60 per level; supercritical fraction decaying ≈ 0.7 per level.
  - (P) class max 0.3437 → ⅓.
  - δ ratio = A₂ = 0.75.
  - LE₂-H c = +2 max ≤ 0.43 (flat).
  - Rotation-null data/null 1.12 (c = +2), 1.20 (c = +1); fixed w = 4 data 2.31 vs null 1.40 (above, unlike θ = ½).
  - Bulk excess 1.12.
  - VERIFIED. Next: θ = 0.51.
- 2026-12-22, **θ = 0.51 robustness (e267 K = 12; §7.8k).**
  - LE ratio ≈ 0.59.
  - Supercritical fraction 0.070 at j = 12 (≈ 0.83 per level).
  - (P) class max 0.348 → ⅓.
  - LE₂-H c = +2 max ≤ 0.41.
  - Data/null 1.09; bulk excess 1.07; fixed w = 4 inside the null.
  - The structure is the same across θ ∈ {0.5, 0.51, 0.6}. VERIFIED.
- 2026-12-22, **BetOverlapFam: LEAN.**
  - `E1_exceptional_fam`: Q_n(E1) → ∞ for every θ ∈ (½, 511/1000] (was 101/200). It uses the shifted overlap family (1+j, 2, c+1) ~ (3+j, 1, c) and three exact interval certificates.
  - Replay PASSED. Prior-art grep: none.
  - Audit e339: 0 failures; wrong variants fail; Lean rejects a wrong certificate. Fresh agent: HOLDS.
  - The method's limit is 0.512; D2 gains almost nothing (limit 0.503).
  - Infrastructure: `run_capped.sh --nodata` for Lean, since RLIMIT_DATA broke Lean thread creation.
- 2026-12-22, **e340 (participation excess; §7.8l).**
  - The non-Gaussian excess E π|P| − 2 = 0.07 is bulk: the median is 2.060 and the top 1 % carries 3 %. It is not on the root balls.
  - The per-g ratio π_k/π_{k−1} concentrates at ⅓: sd 0.042 → 0.0013 over k = 5…14 (≈ 0.68 per level); the same at θ = 0.6.
  - The max decays slowly (0.39 → 0.35).
  - VERIFIED; pointwise (P) is CONJ. Review pending.
- 2026-12-22, **review of e340: CORRECTION.**
  - The per-g concentration of π_k/π_{k−1} at ⅓ is trivial: every null reproduces it, and the data are less concentrated than the phase nulls. "Not average-only" is withdrawn.
  - What survives (VERIFIED): X_k = π_k|P_k| converges at each g to a non-constant limit (sd 0.04; increments sd 0.008); the tail of R is heavy (max 30 null-sds above ⅓).
- 2026-12-22, **e341.**
  - X_∞ = lim π_k|P_k| is a 3-adically smooth function of g: 90 % of its variance is fixed by m mod 3^5 and 99 % by m mod 3^8 (θ = ½, K = 14).
  - The phase energy Φ² is top-digit (≤ 1.3 % explained by the low 8 digits).
  - So the two factors of the energy separate in scale. VERIFIED; the decoupling reading is INFERENCE.
- 2026-12-22, **e342: LE₂ class ratio = participation factor × phase factor (exact).**
  - The participation factor is uniform (max ≤ 0.346) and carries < 1 % of the class variance. The phase factor C = V/π̄ carries all of it, including every class max (half window rC ≤ 1.29; fixed w = 4 up to 6.2) and the bulk excess (median 1.07–1.12).
  - So (P) alone cannot give LE₂-H; the open part is the phase factor (CONJ PF).
  - VERIFIED; the program reading is INFERENCE, review pending.
- 2026-12-22, **review of e342: CORRECTION.**
  - The participation × phase split is definitional; a phase-shuffled null reproduces the variance share. The program reading is the 7.8e KILL restated, and CONJ PF ≡ LE₂-H given (P).
  - Kept: the data max rC is below the shuffled-null max (favourable arrangement).
  - Process note: grep §7.8e/f before framing a programme-level consequence.
- 2026-12-22, **e343.**
  - The LE₂ class maxima are lower than when the same (z, y) residues are assigned to classes at random: half window 0.382 vs 0.472 (k = 13); w = 4: 2.07 vs 9.6.
  - Keeping groups of 3^j residues intact (j ≤ 4) does not recover the data. The reading is the Fourier-slice (VF̄) structure of ball sums.
  - VERIFIED; the mechanism is INFERENCE.
- 2026-12-22, **BetPlancherel: LEAN** (`autocorr_plancherel`, `C_plancherel`). It is the per-lag Plancherel step of the Poisson identity, conditional on a discrete-log bijection ι.
  - Replay PASSED. Audit e344: 0 failures; wrong variants fail. Fresh agent: HOLDS (modest content; normalization matches the paper).
  - Next: Lean existence of ι (4 generates the units ≡ 1 mod 3).
- 2026-12-22, **e345 regrowth law (§7.8o).**
  - At E1, D2 and R1b: siblings E_1 = ½ exactly (the (2a, −a, −a) triple) and dying completely; old cohorts grow at G ≈ 1.10 = 3γ.
  - Young cohorts deplete with k (E1: E_3 ×0.75 per level), so the regrowth is pushed outward.
  - The branch-plus-siblings unit has ratio ⅓, so the root class tends to ≤ γ ≈ 0.37 (INFERENCE). Consistent with E1's class 0.394 → 0.382.
  - VERIFIED.
- 2026-12-22, **review of e345: OVERREACH (CORRECTION).**
  - E_1 = ½ is a tautology (the lifts sum to 0), G_1 → 0 is 7.8h, and G_old ≈ 3γ is the null.
  - The root-class prediction "→ ≤ γ" is withdrawn: the young-cohort y-excess does not deplete, and E1's class shows a parity sawtooth (0.394, 0.379), not a decline.
  - The k = 13 c = +2 max is a generic class, not E1's (correction of the 7.8h attribution).
  - Kept: a stable root-ball excess (E_5 ≈ 0.35–0.38 in branch units).
- 2026-12-22, **literature check (§7.8p).**
  - Bourgain–Chang (CRAS 2004) needs a bounded exponent and large primes; our 3^n is the excluded fixed-p case (the subrings 3^jℤ are the obstruction).
  - Orponen–de Saxcé–Shmerkin (2309.03068) is real-line multiplicative-convolution Fourier decay, with no p-adic analogue.
  - SOURCED negative: no off-the-shelf bound for the L⁴ factor at modulus 3^n.
- 2026-12-22, **BetDlog: LEAN.**
  - ord(4 mod 3^{n+1}) = 3^n, plus the discrete-log bijection ι(y) = log₄(1+3y) with ι∘T_c = ι + c·log₄g².
  - `C_plancherel_dlog` gives the per-lag Plancherel step of the Poisson identity unconditionally.
  - Replay PASSED. Audits e346, e344. Fresh agent: HOLDS (s pinned after a review fix).
  - Prior art: EJ's ord 2 = 2·3^q implies our order lemma.
- 2026-12-22, **BetPoisson: LEAN.** The full Poisson identity Q_{n+1} = Σ_k W_θ(e(kℓ/3^n))|κ̂(k)|² for infinite geometric letters, plus the finite-letter Fourier form.
  - Obtained from `QgInf_geom_resolvent` by a DFT of the resolvent recursion; no new limit argument.
  - Replay PASSED. Audit e347: error 2.4e−15, wrong variants fail. Fresh agent: HOLDS. Prior-art grep: none.
  - Formalizes a known paper identity; no new information on Lemma D. Next: its layer form (3∤k).
- 2026-12-22, **e348: certified closing to depth 9 inside the open window** (GPU port of e224; only open cosets refined; letters ≤ 40; control vs e224 dump 1.2e−14).
  - Certified-closing share of the minus half at depth 9: 98.90 % (θ = 0.5002; it was 88.89 % at depth 7), 96.52 % (0.5001), 95.84 % (0.50005). Certified given Theorem A_r (PROVED paper) and float64.
  - Haar(NC_r) at 0.5002: 0.111, 0.034, 0.011 for r = 7, 8, 9. Open cosets sit in shells s ≥ 4 (or s ≥ 3); closing depth ≈ s + C(θ), with C growing about one level per halving of θ − ½ (INFERENCE).
  - VERIFIED. This is numerical support for Lemma D′, not a proof; no new idea. Details: bet2prime_outline §5b.
  - Next: a closed form or bound for f_r on shell s at depth r > s + C. Lemma D′ needs it uniform in r, and the −1-coset pair chain (e235) is the template.
- 2026-12-22, **coarse Theorem A_r started (I36).**
  - e349: a polynomial charge (Y mod 3^r, Y′ mod 3^{r−1}) is valid (f′ ≥ f on every coset; brute force = recursion to 4e−16) and costs about one level. At θ = 0.502, depth 4, the cosets g ≡ 5 mod 9 close: f′ = 0.00294 < 1 − A₂ = 0.00533. VERIFIED.
  - e350: brute force on the three case claims, 0 failures; the wrong variants fail.
  - **BetArPoly: LEAN** (R1: derivative congruence on a coset, ≤ 3^k roots, constancy). Replay PASSED; fresh agent HOLDS.
  - Next: R2 (r-block Cauchy–Schwarz). Target: Lean boundedness on g ≡ 5 mod 9 at θ = 251/500, below θ*.
- 2026-12-22, **coarse Theorem A_r: LEAN** (`BetArBlock`, `BetArAvg.thmAr_finite`; finite letters, any depth, one coset).
  - If 3ΣP² + 3^{c+1}w_ch < 1, the coset average of Q_m is bounded. Replay PASSED. Audit e351: 0 failures; the wrong variant is violated. Fresh agent: HOLDS.
  - Remaining for the θ = 0.502 instance: the certificate (R6), K → ∞ (R5) and a.e. (R7).
- 2026-12-22, **coarse Theorem A_4 at θ = 251/500 on g ≡ 5 mod 9: LEAN** (plan R5–R7; `BetArTrunc`, `BetArCertK`, `BetArCert`, `BetArInf`).
  - `BetArInf.thmAr_502_inf`: for g₀ ∈ {5, 14, 23} and every m ≥ 3, the average of Q_m(g) (infinite geometric letters) over the 3^(m−3) residues g ≡ g₀ mod 27 is ≤ 3^6/δ, δ = 4/751 − 81(Tbd/10^120 + 8θ^20) = 1.7196e−3 (32 % of 1 − A₂). θ = 0.502 is below the Theorem A limit θ* = 0.503973.
  - `BetArInf.ae_502`: finite Markov form. At most (3^6/δ)·3^(N−3)/T of the 3^(N−3) coset residues have Q_n > T for some 3 ≤ n ≤ N. The Haar-a.e. step (monotone convergence) is still not in Lean.
  - The constant 3^6/δ ≈ 4.2e5 is large; the content is the uniformity in m.
  - Certificate: letters ≤ 20 with tail 8θ^20 (`wch_geo_trunc`); weights rounded up to pt/10^15; 152 `decide +kernel` checks over 243 states (`BetArCertK`, generated by e352_genlean.py); K3 split into 27 chunks because a single check went over 14 GB.
  - Replay PASSED for all four modules (the BetArCertK leanchecker pass re-checks the 152 kernel computations, 644 s). Audit e353: an independent grouping (no φ/cand) equals TOT exactly; the 9^8-pair brute force equals the bucket formula; wrong variants fail the margin (the other six cosets mod 27: F = 0.0066 and 0.0130; no derivative condition: 0.434; θ = 0.5005). Those failures show that the method cannot certify those cosets, not that Q is unbounded there.
  - Fresh agent: HOLDS (wording points taken). Prior-art grep: none (El Jaouhari: no coset certificates).
  - First LEAN boundedness result below θ*, but only on a third of the minus half. Neither g = 2 nor g = −1 is covered. Next: a closed-form or recursive certificate for deeper cosets (e348 shows depth 9 closes 98.9 % at θ = 0.5002), and the Haar-a.e. packaging.
- 2026-12-22, **RH Lean proof re-read for transferable tools** (lsernau/grh-lean @72fead1, cloned read-only to sources/grh-lean; not built or imported).
  - Size: 477k lines (readable edition), 113k (compact). The argument: a determinant of theta lifts on unitary groups, an upper bound from forced divisibility ("derivatives that count primes") against a lower bound from norms and L-values. This is the auxiliary-object/multiplicity template (Stepanov, Thue–Siegel, Baker).
  - Already assessed for cycles (cycles_stepanov.md: lands on Baker; Obs. 18, repetition gives no multiplicity tower). For Q_n, the multiplicity analogue is the jet hierarchy of outline §5d, whose proof (Lemma C) was killed by the 2026-12-21 review: the order conditions are not independent and the charged weight sits on near-tied pairs that are degenerate at every order (W_D).
  - Reusable pieces are generic library lemmas only: Combinatorial Nullstellensatz with multiplicity and Hensel (`Lib/General/Algebra/MultivariatePolynomials`). They are candidates for a higher-order coset charge (Newton-polygon root count), which could close more cosets but does not touch W_D. INFERENCE. Prior-art grep for the coarse charge: none.
- 2026-12-22, **e354: the open cosets are organized by the distance to −1, not by overlap roots.** e348 dumps, depth ≤ 9, θ = 0.5002, 0.5001, 0.50005.
  - Open cosets by shell s = v₃(g+1): at θ = 0.5002, depth 9, shells ≥ 6 all open, shell 5 11/18, shell 4 4/54, shells ≤ 3 closed. At a fixed offset j = r − s the open share falls with s (j = 4: shells 2, 3, 4, 5 give 1, 1, 0.89, 0.61). VERIFIED. This confirms closing depth ≈ s + C(θ) to depth 9, with C(0.5002) ≈ 5.
  - Agreement of the non-barrier open cosets with the 72 live overlap roots (θ_c^(4) > θ, e291) is no better than for random cosets. At this resolution the roots play no visible role. VERIFIED (control: random cosets).
- 2026-12-22, **e355: the blow-up at −1 (I37).** For g = −1 + 3^s u and s ≤ N ≤ 2s, Y_g ≡ A + 3^s u·B (mod 3^N), where (A, B) is one fixed random pair (the value at −1 and the g-derivative there). So μ_g near −1 is a projection of one fixed 2-D measure ν. PROVED (first-order expansion); VERIFIED exactly (6e−16, θ = 0.6 and 0.5002, s = 3, all u). The wrong variant without B fails (rel. 1.6–2.0).
  - The exact all-order form: Y_g = Σ_k (3^s u)^k C_k, with C_k = Σ_i 3^i (−1)^{S_i} binom(S_i+k−1, k) a fixed random vector. So near −1 the family is the projections of one measure along the moment curve (1, t, t², …), a 3-adic restricted-projection problem (the real case was solved by Pramanik–Yang–Zahl and Gan–Guo–Wang, 2022–23, via decoupling). SPECULATION that this transfers. The all-order identity still needs its own exact check.
  - Next: check the all-order identity (e356); compute the energy and dimension of law(C₀, C₁, …) and see where θ = ½ enters; literature on p-adic restricted projections and decoupling (SOURCED status unknown).
- 2026-12-22, **e356: symmetry test for the power maps σ_c(g) = −(−g)^c** (the unit-group action whose orbits are the shells). θ = 0.5002 and 0.6, n = 6, 7, 25 random g each, exact Q_n.
  - No exact symmetry. For c = 2, 4, 5, 7 the change |ΔQ|/Q (median 5–10 %) equals the random-in-shell control: no approximate symmetry either. VERIFIED.
  - Inversion g ↦ 1/g (c = −1): median 2.4–3.2 %, roughly flat from n = 6 to 7, while the control grows from 2.3–2.7 % to 7–10 %. A possible approximate symmetry. INFERENCE (25 samples); c = 8 ≈ −1 behaves the same.
  - So the shell structure of e354 is not explained by a symmetry of Q. In the I37 picture −1 is not a singular point of the object: ν = law(C₀, C₁, …) is an ordinary measure, and −1 is the one direction t = 0 where the projection keeps only C₀ (the degenerate direction of a projection family).
- 2026-12-22, **e357 + shell scaling law: the blow-up object has the right threshold; a route to Lemma D′ (I38).**
  - e357: the 2-D energy of ν = law(A, B) at g = −1 has growth ratio r_{n+1}/r_n → A₂ (n ≤ 6: 1.140, 1.004, 1.003, 0.879, 0.765, 0.590 at θ = 0.45, 0.5, 0.5002, 0.55, 0.6, 0.7). So the 3-adic Kaufman energy is finite iff θ > ½. Brute-force control 1e−14. VERIFIED. Reason: B recovers the first letter mod 6, so off-diagonal collisions become lower order.
  - Shell scaling (e348 dumps, θ = 0.5002, 0.5001, 0.50005): at fixed offset j = r − s, the closing statistic f_{s+j}(u) of the coset −1 + 3^s u has a fixed profile in u per parity of s (ratios s → s+2 uniform over u: 0.73–0.77). The u-mean decays per shell by 0.845, 0.862, 0.866, 0.873, 0.879 (j = 2, s = 2..7), θ-independent to 3 digits. Never increasing so far. VERIFIED (s ≤ 7, j ≤ 4).
  - Reduction (INFERENCE): if CONJ M holds (f_{s+2+j}(u) ≤ f_{s+j}(u) for s ≥ s₀, j ≤ C(θ)), then shells s₀ and s₀+1 closing at offset C closes every deeper shell. Lemma D′ at θ then needs M plus a finite certificate for the shells < s₀ + 2 (today's kernel machinery). In the window j ≤ s, M is a statement about the single object ν (e355).
  - Risk: the per-shell ratio creeps toward 1. If it converges to 1, M becomes a borderline statement about the limit profile.
  - Next: f_{s+j} for s up to 10 at small j (fresh GPU runs, j ≤ 3); derive the profile from ν; test M on all u.
- 2026-12-22, **e358: CORRECTION to the e357 entry (limit of the energy ratio of ν).** r_n = 3^n Σ ν(level-n ball)².
  - "r_{n+1}/r_n → A₂" is false for large θ. PROVED (paper): Cauchy–Schwarz over the 3^n values of B gives r_n ≥ Q_n(A)/3^n, so the growth rate is at least (1+θ²)/(1+θ)², which exceeds A₂ once θ > 1/√2. At θ = 0.8 the ratios fall to 0.5146 (n = 6), against A₂ = 0.333 and the lower bound 0.506. For θ near ½ the limit A₂ remains consistent with the data (not proved).
  - PROVED (paper), VERIFIED (n ≤ 6, nine θ, 0 violations; the mod-12 variant fails 54 times): A₂ ≤ r_n/r_{n−1} ≤ A₂(1+θ⁶)/(1−θ⁶). So the energy is infinite for θ ≤ ½ and finite for θ > 0.51365. "Finite iff θ > ½" is numerics in the gap (½, 0.51365], not a theorem.
  - The upper constant is the known one-step λ₁ (bet2prime_outline). So the crude energy bound for ν is not new information.
  - Also: `paper/topos_view.md`, a dictionary of the programme (language only, no result).
  - Next: unchanged, test and derive CONJ M (I38) from ν.
- 2026-12-22, **θ = ½ a.e.-lens programme and collision jets (I39; paper/half_ae_lq.md).**
  - Numerics (VERIFIED, n ≤ 11–12): at θ = ½, 400 random shell-1 lenses have flat mean δ_n ≈ 0.473 (linear averaged L² growth, same slope as g = 2). The overlap roots E1, D2 grow exponentially (δ-ratios 1.128, 1.10). Mean L¹ mixing ≈ 0.174 at n = 11.
  - Reduction (PROVED paper): a.e. L^q at θ = ½ follows from (I) polynomial averaged L² growth and (II) averaged L¹ mixing beating 1/n (Hölder and telescoping, El Jaouhari's step, with Fubini).
  - (I) route: BetArAvg.SBQ_rec at A₂ = 1 with depth c ≈ log m. It needs CONJ C½: the charge ε_c(½) decays geometrically. Data: mean 0.053, 0.017, 0.0043, 0.0015, 0.00048, 0.00016 and max ×0.4 per level (r ≤ 7, VERIFIED).
  - (II) is the obstacle. Tao's §§6–7 are archimedean: they need no primitive roots, but §7 is meaningless for non-integer g ∈ ℤ₃, and §6 works only for |g| = 2. El Jaouhari's E_n ≤ 8n² is special to (2, ½) (agent reads of the sources; SOURCED + INFERENCE).
  - Collision Newton-polygon theorem (PROVED paper via Weierstrass preparation, SOURCED; VERIFIED; fresh agent: no false statement, wording fixed). It covers the parity law v₃(D(−1)) = J, the shell valuation law φ(s) = min_k v₃(T_k) + ks, the Strassmann count N ≤ m ≤ J, and the near-collision measure ≤ N·3^{−⌈(n−m)/N⌉}. Every factor of a short-word collision polynomial with a lens root is ≡ ±g^j(g+1)(g²+1)^e mod 3 (VERIFIED, ~70 factors).
  - **BetJet: LEAN** (parity law, equal-length words, finite level, integer h, parity of the partial sums): `Dh_sub_Dh_neg_one`, `parity_val_exact`, `parity_law_neg_one`, `parity_law_shell`. Replay PASSED. Audit e359: 0 failures; the wrong variants fail 362 / 2754 / 6326 times. Fresh agent: HOLDS. The scope is narrower than paper claim 1: unequal lengths and 3-adic/infinite words are paper only. Prior-art grep: none (El Jaouhari hard-codes multiplier 2; Pratiher g = 2; BetT1.Z_parity / T1_card_le_one are the J = 0 and N ≤ 1 special cases).
  - Next: claim 2 (shell valuation law) for polynomials in Lean; test the N ∈ {0, 1, 3} regularity; look for an averaged-in-g L¹ mixing route.
- 2026-12-22, **e361: exact specialization of the family at −1 (sheaf-world session; topos_view.md §6).**
  - For 1 ≤ j ≤ s: Q_{s+j}(−1+3^s u) = (3π)^s·R_j(u), with R_j(u) = 3^j P[T ≡ uZ mod 3^j] independent of s. π = (1+θ²)/(1+θ)², T is the difference of two copies of Y_{−1}, and Z is the derivative difference of j parity-matched letter pairs.
  - PROVED (paper; e355 plus the parity law). VERIFIED to 1.2e−14 (θ = 0.5, 0.51, 0.6; j ≤ 4; all u). The wrong variants s = j−1 and unconditioned Z fail by ≥ 1.75 % and ≥ 9.9 %.
  - Averaged form (PROVED, VERIFIED to 2.4e−14): E_u R_j = (3/2)(1−π)Σ_{b<j}(r_b − r_{b+1}/(3π)) + r_j, with r_b the energy ratio of ν. So the shell mean at level 2s is exact in terms of ν's energy.
  - The next window (2s < N ≤ 3s) is not s-constant (VERIFIED, s ≤ 4).
  - Fresh agent: HOLDS (own code; θ = 0.7 and a non-geometric letter law; 3e−15). Its caveat: the law describes the approach to −1 (Q of order (3π)^s there) and gives nothing toward Lemma D or D′. The thresholds are e358's; the new part is the closed shell-mean formula (modest).
- 2026-12-22, **spatial truth value (topos_view.md §6.2).**
  - PROVED (Baire, elementary): the spatial truth value of "Q bounded" is empty ⟺ B is dense ⟺ B is comeagre.
  - VERIFIED (e267 tables, depth 12): at θ = 0.6 the coset maxima away from −1 have geometrically shrinking increments (consistent with saturation); at θ = 0.5 and 0.51 they still grow 13–15 % per level.
  - Root catalogue: the share of depth-m cosets with a root certified above 0.51 is 0.5, 0.125, 0.038, 0.013, 0.004 (m = 2…6).
  - INFERENCE: a topological threshold θ_top above ½ may exist (non-empty open truth value) while Lemma D holds a.e. Not computed. θ = 0.75 and 0.9 runs are under way.
- 2026-12-22, **BetJetShell: LEAN** (claim 2 of half_ae_lq.md §7, the shell valuation law; equal-length words, finite level, integer h).
  - `Dh_taylor` gives D(−1+x) = Σ (−1)^k T_k x^k. `shell_lower`: 3^s ∣ x ⇒ v₃(D) ≥ min_k v₃(T_k) + ks. `shell_exact`: equality when v₃(x) = s and the minimizer is unique.
  - Replay PASSED. Audit e370: 3,000 cases, 0 failures; the wrong variants fail 2947 / 598 / 463 times. Fresh agent: HOLDS (independent check on gap words at deep h). Prior-art grep: none.
  - Scope: the 3-adic, infinite-word and unequal-length versions remain paper only.
  - Next: the counting claims 3–4 (Strassmann) need Weierstrass preparation, which is not in Mathlib. Try an elementary polynomial root count mod 3^n, and look at the N ∈ {0, 1, 3} regularity.
- 2026-12-22, **CORRECTION to I38 (shell scaling law, "CONJ M"): mostly a restatement of bet2prime_outline §5b (2026-12-20, e229, e234–e237); the monotonicity is expected to fail on (½, θ_c).** The prior-art grep (outline §5b, LOG 2026-12-19/20) was skipped when I38 was written.
  - The shell law f_r(B ⊂ shell s) ≈ D_s·2^{−(r−s−1)}, with D_s = φ_{s+1} decaying ≈ 0.84 per shell, is already in §5b ("empirical shell law"). I38's per-shell factor is that D_s ratio.
  - The name "CONJ M" was already taken (e236: the −1 coset maximizes f_r). I38's shell-monotonicity conjecture is renamed **CONJ Ms**.
  - §5b's renewal: φ_r = f_r(B_r(−1)) eventually grows for θ ∈ (½, θ_c), θ_c = 0.500242 (ratio 1.0004 at r = 300, θ = 0.5001; φ_r → ∞ PROVED on (½, 0.50014917)). Since the shell statistic tracks D_s (e365 below), Ms should fail for large s on (½, θ_c). INFERENCE. So I38's route "Ms + finitely many base shells ⇒ Lemma D′" can at best work for θ > θ_c, where §5b already has the route "CONJ M + φ_r → 0".
- 2026-12-22, **e363/e364: off-diagonal energy of ν; f on the −1 coset equals it exactly.** Same content as e235's pair chain in other coordinates; recorded because the identities are exact and checked.
  - Exact split r_n = A₂·r_{n−1} + roff_n (the maps of ν are injective mod 3^n). So the ½ threshold of ν's energy (e357) is the diagonal rate. PROVED (one line).
  - f_r(B_r(−1)) = roff_r(ν) for every representative g₀ = −1 + 3^{r−1}w. PROVED (paper: (Y, D) ≡ (A + 3^{r−1}wB, −B + 3^{r−1}(−1)^{a₁}q_{a₁}) mod 3^r with q_a = T(a) − a²w, and q_a mod 3 depends only on a mod 3). VERIFIED against the e348 dumps, rel. 1e−11 (r = 3..8, θ = 0.5002); the neighbouring coset differs by 2×.
  - Off-diagonal collisions of ν need a ≡ a′ mod 6, and roff_n is a sheared collision of the inner pair. The sheared energies E_n(α, β) = 3^n P(A = A′, B′ − B = α + βA) obey a closed linear recursion: (α, β) ↦ ((εα + β − d)/3, β − d), weight 3P_aP_a′, constraint εα + β ≡ d mod 3, d = a′ − a. VERIFIED exactly (2e−15, n ≤ 6, θ = 0.5002). Wrong variants fail: shift k instead of k(1+3A) gives 2.56e−3 against 4.90e−3; dropping ε differs from n = 3. This is e235's (c̃, D) chain in shear coordinates.
  - E_6(α, β) is not a function of the valuation class (v(α), v(β)). The class means are exact constants depending only on min v, but the spread inside a class is 30–70×. So there is no finite valuation-class closure.
  - Exact roff ratios, n ≤ 8: 0.858 at θ = 0.5002, 0.758 at 0.55, 0.675 at 0.6, 0.560 at 0.7, 0.980 at 0.45 (last ratio shown, all still creeping). Same quantity as e235's φ table.
- 2026-12-22, **e365: deep-shell Monte Carlo of the closing statistic near −1** (θ = 0.5002, shells s = 2..13, offsets j = 2, 3, 4, every u, depth ≤ 15).
  - Method: f_r = 3^r·P((Y, D) collide mod 3^r with different outer letters) for two independent samples, counted by sorting 16 × 5·10⁷ samples on the GPU. Memory is O(N), not 9^r.
  - Control against the exact e348 dumps (12 cosets, r = 6..9): max |z| = 3.8, about 1 % accuracy. The wrong variant (D dropped) is off by a factor of 10³ or more.
  - In the blow-up window j ≤ s, every s → s+2 ratio, for all u, is < 1 (0.66–0.84). The 17 "violations" are all j = 4, s = 2 → 4, outside the window (j > s). VERIFIED to s = 13.
  - The u-mean per-shell ratio at j = 2 creeps steadily: 0.846, 0.863, 0.867, 0.871, 0.881, 0.887, 0.894, 0.906, 0.910, 0.923, 0.930 (s = 2..12). f_{s+2}/φ_{s+1} drifts up slowly as well (0.45 → 0.54, s = 2..8). This matches the growth of φ's ratio toward 1 in §5b. Data consistent with the CORRECTION above; no violation yet at these depths.
  - Next: the θ = 0.501 full-closure run (e348, depth 9).
- 2026-12-22, **The ⅓ decay of the charge at θ = ½: mechanism found, not proved** (half_ae_lq.md §8, e371).
  - Charged pairs need a ≡ b mod 6 (PROVED paper; VERIFIED: the rest is ≤ 8e−16).
  - The charge factorizes as 3^r Σ_{6|Δ} P_aP_b·C(Φ_ab), where C is a twisted correlation of the joint (value, derivative) law (PROVED paper).
  - The ⅓ is pair weight over joint state count: f'_r ≈ 27 W₆ R_r 3^{−r} with R ≈ 1.2 on average and max ≤ 3.7 (r ≤ 6, VERIFIED).
  - CONJ C½ ⟺ R grows slower than 3^r. Cauchy–Schwarz gives only boundedness (no decay).
  - Next: a jet (2D) Poisson identity for C(Φ).
- 2026-12-22, **e372: the charge max follows the R1b branch** (half_ae_lq.md §8.5).
  - At θ = ½, R_r = f'_r/(27W₆3^{−r}) has mean ≈ 1.2, stable for r = 4..7.
  - Its max (1.64, 3.23, 3.66, 4.35) sits on the residue branch of the overlap root R1b at every level (VERIFIED).
  - So the max decays ≈ 0.40 per level, not ⅓. Still geometric.
  - CORRECTION to §8.4: the Cauchy–Schwarz bound grows like 1.032^r and is not bounded.
  - Fresh-agent review of §8.1–4 is running.
- 2026-12-22, **Fresh-agent review of half_ae_lq §8.**
  - The factorization holds (exact brute force).
  - CORRECTION: the mod-6 rule is prior LEAN (`BetA10b.T3b_imp`).
  - CORRECTION: the Cauchy–Schwarz bound fails at r = 2. The correct form is 5W₆(65/63)^{r−2}, which is outline §5d's λ₁.
  - CORRECTION: "⅓ = W₆/state count" is numerology. The ⅓ is the S1 random model, and CONJ C½ ⟺ sup_shell1 R_r ≤ Cγ^r with γ < 3.
  - What survives: the exact twisted-correlation identity, and the R1b location of the max (e372).
  - Next: a Fourier form of C(Φ), handling the overlap-root balls separately.
- 2026-12-22, **e370–e372: the pole at −1 and the bad directions of the nearby fiber (topos_view.md §6.3).**
  - PROVED: Q_∞(g) ≥ (3π)^{v₃(g+1)} (parity law); Q_N(g) ≤ (3π)^s Q_{N−s}(g) for v₃(g+1) ≥ s (Cauchy–Schwarz, circular for uniformity).
  - Depth-12 tables (e267 at θ = 0.75 and 0.9, new; plus 0.6): the shell max of Q_12/(3π)^s is flat in s (1.83, 1.11, 1.008). This first suggested CONJ Pole_θ (W = Q_∞(3π)^{−s} bounded).
  - e370 (direct Q to level 14, θ = 0.6, shells 5–7; controls W_s = 1 and W_2s = R_s to 1e−14): W still rising at k = 14 (top u: ≈ 1.90–1.93).
  - e371/e372 (fiber recursion, GPU to j = 8): at θ = 0.6, R_j(4) increments 0.114, 0.113, 0.113, 0.115 (j = 5–8), not decaying; controls decay ×0.70–0.77. At θ = 0.75 and 0.9 the increments for u = ±2, ±4 shrink with ratios rising towards 1 (undecided).
  - Scan mod 3^7 at θ = 0.75: the slow directions are small rationals (±4, ±2, ±5, ±1, −1/2).
  - VERIFIED; independent check pending. INFERENCE: Pole_θ is false at 0.6 (log factor along rational rays). The fiber reproduces the a.e.-good / special-points-bad structure.
  - Next: decide θ = 0.75 at larger j (finite-state reduction of the T ≡ uZ recursion for rational u); compute a critical θ_c(u) per rational direction.
- 2026-12-22, **e373: rational directions of the nearby fiber to depth 40** (exact-weight importance sampling of the integer recursion; matches exact R_j within 1 SE for j ≤ 8).
  - θ = 0.6: R_j(4) 2.00 → 9.31 (j = 8 → 40), ≈ ×1.045 per level; other small rationals accelerate; u = 7, 10 roughly linear.
  - θ = 0.75: u = 4 linear (+0.0043 per level), u = 1, 2, 5, −1/2 slower, u = 7 flat. θ = 0.9: u = 2, 4 at +2e−5 per level.
  - Control: small integer g upstairs are not bad (depth 12).
  - VERIFIED. INFERENCE: Pole_θ false at 0.6 (stronger pole along u = 4); per-direction critical θ_c(u), the fiber analogue of θ_c(ρ). It puts no g ≠ −1 into B.
- 2026-12-22, **fresh-agent check of e371/e372 (rational directions): CONFIRMED.** Its own recursion matches brute force exactly.
  - C1 (s-independence) reproduced to 6 digits; C2 values reproduced to all digits; letter cut at 60 instead of 30 changes R_8(4) by 2e−6, so truncation is not the cause.
  - C3 full scan mod 3^7 reproduced. Caveat: the 9th–12th directions (725, 1462, 733, 1454) are near-copies of ±4 (they agree mod 3^6), not new directions.
  - Its warning: at j ≤ 8 divergence is only INFERENCE, and increment ratios climb at every θ, so θ = 0.6 vs 0.75 is partly a slower transient. e373 (j ≤ 40) settles θ = 0.6 for u = 4 (sustained ×1.045 per level). θ ≥ 0.72 stays undecided (slow regime).
- 2026-12-22, **θ = 0.501: the whole minus half closes (e348 to depth 9). Given Theorem A_r, a.e. g ≡ 2 mod 3 has an L² density at θ = 0.501, below θ\* = 0.503973.**
  - At θ = 501/1000 the minus half −1 + 3ℤ₃ is partitioned into 27 cosets (depths 4–9), each with A₂ + f_r^U(B) < 1. Open share by depth: 1, 1, 0.444, 0.074, 0.012, 0.0041, 0.0014, 0 (r = 2..9). The last open coset is always the one around −1, which closes at depth 9.
  - Minimum margin 5.4e−5 against 1 − A₂ = 2.665e−3 (cosets 5,71 and 5,53, and the −1 coset at depth 9 with 5.8e−5). The tail term fU − fT is ≤ 7e−7. Worst-case float64 summation bound ≈ 1.6e−5 (realistic ≈ 1e−15).
  - VERIFIED: float64 with the rigorous letter-tail bound. e348 matches e224 to 5.6e−16 at depth ≤ 6. A fresh agent recomputed independently: e235 pair chain for the −1 coset at depth 9, a brute force for 5,71 and 5,53, and e224 for the depth-7/8 cosets; all agree to ≤ 3e−14. It also re-derived the partition (27 cosets, Haar mass exactly 1).
  - Conclusion: PROVED (paper), computer-assisted (float64), given Theorem A_r (PROVED paper; DQ_r VERIFIED at r ≤ 6 in brute force, case (iii) untested at r ≥ 6). Not LEAN. Single value θ = 0.501 only: f_r is not known to be monotone in θ. Consistent with the LEAN exceptional points (D2, E1 are single points).
  - Fresh agent: HOLDS WITH CAVEATS (label, scope, wording; applied here). Prior art: §5b had "φ₉ < 1 − A₂" and "at θ = 0.501 it needs CONJ M only at depth 9"; LOG 2026-12-19 had 242/243. New content: the direct computation of the sibling cosets at depths 8 and 9, replacing CONJ M and taking the share to 1. Incremental.
  - Method limit: at depth 9 the −1 coset closes only for θ ≳ 0.50098 (φ₉ < (4θ−2)/(1+θ)). Below θ_c = 0.50024 no depth closes it (§5b).
  - Also: the summary-table row for DQ_r in bet2prime_outline (line 631) said "DRAFT sketch" although the proof was written on 2026-12-20; updated with a dated note.
- 2026-12-22, **fresh-agent review of I37/I38 (e355, e357, I38 reduction): CORRECTIONS; e366 banks the reviewer's exact window chain.**
  - I37 projection identity: HOLDS but is a RESTATEMENT. It is the Taylor series at −1 (Lemma CE at g₀ = −1; §5b shell-lemma Step 3). The moment-curve form needs about N/s coordinates at precision 3^N in shell s, so it is not a fixed-dimensional restricted-projection problem, and the transfer from real-case projection theorems is empty as posed.
  - **CORRECTION (e357, e358, e363):** the energy r_n of ν is the −1 pair chain with a = b pairs included. Run to n = 300–400 its growth ratio is 1.000642, 1.000111, 1.000032, 1.000005, 0.999979, 0.999846, 0.999316, 0.997992 at θ = 0.5, 0.5002, 0.50023, 0.50024, 0.50025, 0.5003, 0.5005, 0.501. So ν's energy is **infinite on (½, θ_c], θ_c = 0.500242**, the §5b renewal value. "Finite iff θ > ½" is wrong. e358's "limit A₂ consistent for θ near ½" is wrong too (0.997992 against A₂ = 0.997337 at 0.501). So is e363's "the ½ threshold is the diagonal rate" as a statement about the limit: the split r_n = A₂r_{n−1} + roff_n is exact, but roff feeds the renewal. Mechanism: exact overlaps at −1 (barrier lemma, g₃). VERIFIED (reviewer's chain, matches e357 to n ≤ 6).
  - **CONJ Ms (I38) is false at θ = 0.5002** (VERIFIED, exact window chain, truncation only drops paths). The u-mean f_{s+2}: 1.586e−3 (s = 7), 1.137e−3 (10), 6.52e−4 (20), 5.7506e−4 (40), 5.7605e−4 (80), 5.812e−4 (160), 5.903e−4 (300). j = 3 behaves the same. The per-shell ratio rises 0.845 … 0.93, 0.99 and settles at 1.000111, the renewal rate. So the monotone shell law is the transient of the §5b barrier renewal. Below θ_c every fixed offset reopens in deep shells. The I38 reduction is dead on (½, θ_c]. Lemma D′ itself only needs closing at some offset C(s) per shell, and that is not refuted.
  - What remains open: f_{s+j} ≤ K_jλ^s with K_j decaying geometrically in j, i.e. an offset C(s) growing linearly in s (slope ≈ 1e−4 at 0.5002). That would still give D′. CONJ, a different statement.
  - e366 control (j ≤ 3, complete): all 36 window cosets of the e348 dump (θ = 0.5002, r ≤ 9) match to ≤ 2.1e−12; the no-twist variant is off by ≥ 58 %.
  - e366: the reviewer's window formula. On g₀ = −1 + 3^s u, depth s + j, 2 ≤ j ≤ s, f is e235's −1 pair chain with one twist v·Γ at digit s, where Γ is the C₂-jet of the first j letters. Banked with a wrong variant (twist dropped).
- 2026-12-22, **consequence for e361 of the ν-energy CORRECTION above:** the unit-average identity makes E_u R_∞ = ∞ on (½, θ_c], θ_c = 0.500242, too. The averaged nearby fiber at −1 is finite exactly for θ > θ_c (VERIFIED via the n = 300–400 chain; PROVED only for θ > 0.51365). topos_view.md §6.1 updated.
- 2026-12-22, **R7(a), e367: does the −1 barrier bind at g = 2?** Exact layer ratios λ_k = δ_{k+1}/δ_k (e283 recursion), K = 16, θ ∈ {0.5, 0.5001, 0.5002, 0.5005, 0.501, 0.51}. Points: g = 2; E1, D2 (LEAN exceptional); B; two random shell-1 units. Control: Q₁₆(2) at θ = ½ is 8.684948, equal to Pratiher's c₁₆.
  - **Region side: the barrier does not reach 2.** The e348 coset containing 2 is certified closing at depth 6 for θ = 0.5001 and 0.5002 (margin 4.7e−6 and 2.7e−4). So the region method covers a neighbourhood of 2 inside the window; only the neighbourhoods of −1 fail (consistent with e354). The pointwise question at 2 is a separate, measure-zero question that no region method can answer at any θ.
  - **Pointwise side, λ₁₅(2):** 1.001113 (½), 1.000844 (0.5001), 1.000575 (0.5002), 0.999768 (0.5005), 0.998424 (0.501), 0.974394 (0.51). The excess over 1 at ½ falls by about ×0.92 per level (1.67e−3 → 1.11e−3, k = 10..15). E1, D2: 1.10–1.13, flat (supercritical). Random units: below 1 already. B: just above 1 at ≤ 0.5005, falling. VERIFIED.
  - **Scaling rule (VERIFIED, INFERENCE as a rule):** near ½, λ_k(g, θ) ≈ A₂(θ)·λ_k(g, ½). At g = 2 it holds to 5e−6 (0.5002) and 2e−5 (0.501). The −1 renewal obeys it too: 1.000642·A₂ = 1.000108, 1.000375, 0.997975 against the exact 1.000111, 1.000376, 0.997992 (θ = 0.5002, 0.5001, 0.501). Hence θ_c(g) − ½ ≈ (λ_∞(g, ½) − 1)·(1+θ)²/6, which gives θ_c(−1) = 0.500241 against the renewal's 0.500242.
  - **Reading (INFERENCE):** the pointwise threshold at g is set by the growth of Q_n(g) at θ = ½ itself. At −1, Q grows exponentially at ½ (λ_∞ = 1.000642), so θ_c(−1) > ½. At g = 2, Q_n(2) grows linearly at ½ (δ_k → ≈ 0.47; Pratiher; LEAN unbounded), so λ_∞(2, ½) = 1 and the rule predicts θ_c(2) = ½. That is CONJ-R's conclusion, reached from a different side. **The −1 barrier does not bind at g = 2 on present evidence.**
  - Not decided by the data: at K = 16, λ_k(2) is still > 1 for θ ≤ 0.5002. Extrapolating the ×0.92 decay, λ_k(2) crosses 1 at k ≈ 24 for θ = 0.5002 (≈ 33 for 0.5001), beyond the exact recursion (K ≤ 18). Q_∞(2) would then be finite but large.
  - Next: R7(b), the scoping of Track V (Varjú / Kittle–Kogler at g = 2; fresh agent running). The scaling rule suggests a sharper target: prove λ_∞(2, ½) ≤ 1, i.e. Q_n(2) at θ = ½ grows subexponentially, and a perturbation lemma in θ.
- 2026-12-22, **R7(b) Track V (Varjú / Kittle–Kogler port at g = 2): KILLED at scoping** (fresh agent, paper only; read arXiv 1602.00261 and 2409.18936 in part, and the abstract of 2611.17277).
  - Fatal 1, wrong conclusion class: these methods conclude a.c., L log L, or L^p for some unspecified p > 1 (SOURCED). That conclusion already holds where L² fails. At g = 2, θ = ½ the density is in L^q for every q < 2 (El Jaouhari, SOURCED), yet Q_n → ∞ (LEAN, EHead/ELink). Shannon-entropy methods give only bounded KL, i.e. L log L (C6). They cannot see the L² threshold at ½.
  - Fatal 2, threshold: they need entropy/contraction ≫ log² of the splitting rate. Here h/|χ| = H(θ)/log 3 (1.26 at ½), and the splitting rate is infinite, since single letters already give |2^{−a} − 2^{−a′}|₃ = 3^{−1−v₃(a−a′)} (the same "M = ∞" as QUEUE item 13). After truncation it is ≳ 1/(1−θ), so the condition fails for every θ (INFERENCE). Even a hypothetical typical-word version would give a.c. only for θ within e^{−C} of 1 (SPECULATION).
  - Also: `root_sep_eq` (H) is a parameter-space statement (distance from 2 to overlap roots), which a fixed-parameter entropy method never uses.
  - Repairable side items, not pursued: an effective 3-adic inverse theorem near full entropy (Fourier coefficients multiply); block-total conditional independence of the block offsets (exact, Lean-small, would repair one item-13 gap).
  - The pointwise question at g = 2 stays on CONJ-R / OL and on the e367 reading (θ_c(2) = ½ ⇐ subexponential growth of Q_n(2) at θ = ½ plus a perturbation lemma in θ).
- 2026-12-22, **R7 follow-up: the two pieces of the g = 2 route, made precise (e367 data; lq_3adic.md prior work).**
  - Pratiher citation (for the record): S. Pratiher, *Residue Automata Modulo 3^k, Syracuse Random Variables, and Terminal-Branch Bias in Collatz Trajectories*, arXiv:1608.03600 (v9, 17 Dec 2026). His c_k = our Q_k at θ = ½, and his Thm 5.6(i) is our recursion. Conj 5.7 is the growth c_k ≈ 0.47k (QUEUE 52–53, lq_3adic §11.5, §14). A separate external DP (level 13, units) gives 0.469 for the increment, which agrees.
  - **Piece (i)** = dim₂ μ_{2,½} = 1, i.e. Q_n(2) grows subexponentially at θ = ½. This is the q = 2 case of the existing L^q conjecture (lq_3adic.md, "Shmerkin track").
    - Exponential separation there is already handled for typical words: B17, 1a LEAN + Chernoff truncation, which is the "close pairs are improbable" point.
    - The live gaps: A4 (Bourgain multiscale; 3-adic bypass sketched in §4–5), and for q = 2 at g = 2, the spectral radius of the relation-state operator on the feed-closure (§11.5 GAP; item 46: no certified bound on ρ_off).
    - Best certified bound dim₂ ≥ 0.9355 (QUEUE 55).
    - Shmerkin's route is not killed by the close-letters problem; it stalls at those two gaps (INFERENCE, from the existing table).
  - **Piece (ii), sanity check at E1/D2 (VERIFIED, K = 16).** Write λ_k(g, θ) = A₂·λ_k(g, ½)·(1 + ε_k). The normalized deviation c_k(g) = −ε_k/(1−A₂) is θ-independent to 1e−2 on [0.5002, 0.51] and clearly depends on g:
    - E1: −0.30, stable in k; D2: −0.20, stable (raising θ removes only 70–80 % of the A₂ factor);
    - random units and B: |c| ≤ 0.01;
    - g = 2: +0.032 → +0.008 (k = 10..15), decaying.
    - So "×A₂" is not g-uniform. It fails exactly at the overlap roots and holds asymptotically at 2. This is the free sanity check, and it passes.
  - **Correct form of the route (INFERENCE):** Q_∞(2, θ) < ∞ for all θ > ½ follows from (i) δ_k(2, ½) subexponential and (ii′) ε_k(2, θ) = o(1−A₂) uniformly near ½. Both are statements that the off-diagonal (relation-state) excess dies out at g = 2.
    - At overlap roots, lq_3adic Lemma B (no exact return of a feed state to the diagonal; free semigroup) fails, since φ_w(g) = φ_{w′}(g). The exact returns feed a renewal, giving λ(½) > 1 and c ≠ 0.
    - At g = 2, Lemma B holds and H (`root_sep_eq`) bounds near-returns. That is where separation should enter both (i) and (ii′). Unproved.
  - Next candidate unit: the item-46 off-diagonal certificate (upper bound on ρ_off for the relation-state operator at g = 2, θ = ½), the common core of (i) and (ii′).
- 2026-12-22, **R9 (e367 mode R): the off-diagonal (relation-state) mass at g = 2 is marginal, not contracting; the A₂ scaling is uniform as θ ↓ ½.**
  - Correction to the R9 framing (PROVED, one line): at θ = ½ the exact split Q_m = Q_{m−1} + R_m and Q_n(2) → ∞ (LEAN, EHead/ELink) force Σ R_m = ∞. So ρ_off(T_2) < 1 at θ = ½ is impossible. In fact min_g δ_k ≥ 0.36 at ½ (l2_geometry §8.1), so ρ_off ≥ 1 for every g. The distinction is marginal versus supercritical.
  - (a) R_m at θ = ½ (m = 11..16): g = 2: 0.46817 → 0.47135, ratio 1.0011 with shrinking increments (×≈0.92), R_∞ ≈ 0.477 (QUEUE 56: 0.476). B and the random units: flat (0.568, 0.630, 0.444). E1: 1.25 → 2.29 (ratio 1.130); D2: 1.26 → 2.01 (1.096). Exact returns to the diagonal make E1/D2 strictly supercritical, not marginal. VERIFIED.
  - (b) ε_k/(1−A₂) at g = 2 is the same to 3–4 digits at θ = 0.505, 0.502, 0.5005, 0.5001: −0.0319, −0.0237, −0.0185, −0.0138, −0.0105, −0.0079 (k = 10..15). E1 (+0.30) and D2 (+0.20) are θ-independent too. So the deviation is a first-order derivative in θ and does not blow up relative to 1 − A₂. Its sign at 2 helps. VERIFIED (K = 16). Open: that it tends to 0 in k (trend only).
  - Target restated: (T) sup_m R_m(2, θ) < ∞ for θ ≥ ½ (the upper half of Pratiher Conj 5.7 at θ = ½). Since Q_m = Σ_j A₂^{m−j}R_j, (T) at a fixed θ > ½ gives Q_∞(2, θ) ≤ sup R/(1 − A₂).
  - Lean certificate shape (sketch, INFERENCE): at a fixed θ > ½ (e.g. 251/500, below θ\*), a finite truncation of the relation states at g = 2 (ψ = αx + β mod 3^J, plus a lumped near-identity class), a rational weight vector h with T h ≤ h + c on the truncation, letter tail as in `wch_geo_trunc`, kernel-checked as in BetArCertK, plus a general lemma "sub-invariant h ⇒ R_m ≤ C". Known obstruction (lq_3adic item 46): near-identity successors of far states mimic the diagonal (rate A₂), so h must treat them by comparison with the diagonal. The naive profile was falsified there. That design problem is the next unit, not a computation.
- 2026-12-22, **OpenAI's December manuscripts / arithmetic tensor geometry: read and assessed (paper/openai_atg_review.md).**
  - Sparse clone of openai/math @ 25d68c07 (787 preprints) into sources/openai_math (git-ignored, nothing built or run).
  - Three fresh-agent reads of the LaTeX: ATG core, ERH, and two self-similar-measure preprints.
  - Findings (INFERENCE; the claims themselves are SOURCED, unrefereed):
    - ATG's load-bearing step is a ≈3000-line induction resting on OpenAI's own November tensor-spectrum preprint, not in Lean.
    - The ERH paper is a Stepanov–Bombieri scheme with tensor functionals that exist only by compactness.
    - The Lean sources are absent from the checkout, so axioms cannot be audited here.
  - Transfer to Lemma D: none. ATG's divisibility sits on tensor values rather than our index map, gives lower (wrong-direction) L² bounds, and has no parameter averaging. The self-similar preprints have no a.e.-parameter or exceptional-set control. No preprint mentions Collatz/Syracuse/3-adic measures.
  - Prior-art grep: none applicable.

## 2026-12-22: e374, archimedean structure of the layer spectrum (ATG / Weyl-sum question)
- Question: could a mixed archimedean/3-adic Diophantine input (ATG's two-error principle; Baker/Yu-type bounds) act
  on the Poisson phase map ξ ↦ ξℓ? It could only if, on each layer, |κ̂_g|² sat at archimedean-small u.
- e374 (n = 11, θ = 0.6 and 0.51, g ∈ {2, 5, 2^{-1}, −1+3⁴, 6 random}), layers k = 4..11:
  - the small-|u| mass share is the uniform share times 0.1–2.3, with no trend;
  - the smooth control gives ×1.6 → 4218;
  - g = 2 (ℓ = 1) has the layer quotient of a random g (±0.005 for k ≥ 7).
  VERIFIED (numerics, with control).
- Consequence (INFERENCE): the phase map sees only 3-adic structure of ℓ (the −1 pole), not small-height rational
  approximations, so transcendence-type input has nothing to act on. Details in openai_atg_review.md, addendum.
- Next: back to the Lean next lemma (layer form of the Poisson identity), per CLAUDE.md.

## 2026-12-22: LEAN, layer form of the Poisson identity (BetLayerFourier, BetLayerPoisson)
- `layer_parseval`: Σ_{3∤k}|𝓕κ_{n+1}|² = Q_{n+1} − Q_n (`low_parseval`: 3∣k gives Q_n). It is coordinate-generic.
- `layer_poisson`: δ_{n+2} = Σ_{3∤k} W_θ(e(kℓ/3^{n+1}))|𝓕κ_{n+1}|². `layer_quotient`: λ_{n+1} is the W_θ-average
  over the new layer (when δ_{n+1} ≠ 0). This makes the Fourier form of the layer product law (l2_geometry §6) LEAN;
  before, it was VERIFIED (e282).
- Checks: replay passed; audit e375 (exact 4e−39, wrong variants fail); two fresh agents HOLDS WITH CAVEATS
  (wording fixed).
- Prior-art grep: none (EJ ConductorFrequency is a 3-power frequency factorization only).
- Next: Lemma CE.
- 2026-12-23, **e380: Fourier split of the θ = ½ charge, R = 1 + V + J** (half_ae_lq.md §8.7).
  - The ξ = 0 term is exactly CONJ S1's uniform model (PROVED paper, Parseval).
  - The value part satisfies −1 ≤ V ≤ Q_{r−1} − 1 (PROVED paper). Observed 0.28–0.73, flat in r.
  - The jet part J carries all the growth of the max (R1b branch: +1.9, +2.3, +3.0 at r = 5..7; VERIFIED). Its layers are O(1) with mixed signs, with no mechanism found.
  - Given polynomial Q, CONJ C½ ⟺ J_r ≤ Cγ^r with γ < 3 (INFERENCE).
  - Time-boxed attempt parked. Next: the Lean line (Lemma CE, per workstream0).
- 2026-12-23, **R10 "design it": pointwise L² certificate at g = 2 via relation states (e368). Design v1 (positive truncation) is structurally impossible; the design splits into untied (certifiable) and near-tied (exact) parts, which lands on W_D.**
  - Operator: relation states ψ = αx + β, K_m(ψ) = 3^m P(Y = ψ(Y′) mod 3^m), K_m(id) = Q_m(2) (lq_3adic §11.5). Truncated upper operator T_J on (α, β) mod 3^J (α = 2^e), with the unknown top digit of β′ taken as the max over 3 lifts, letters ≤ 20 and a rigorous tail. By positivity, T_J^m 1(id) ≥ Q_m(2).
    - Validity check: h_m(id) ≥ Q_m exact (m ≤ 14) holds in all runs.
    - Wrong variant: pair weights ×0.97, violated from m = 1. Note: "one lift instead of the max" is NOT a valid control (it passes, and also grows).
  - Result (VERIFIED): at θ = 0.6, where Q_n(2) is bounded, the iterates grow at 1.0176, 1.0074, 1.0033, 1.0017 for J = 4, 5, 6, 7. The excess falls about ×0.45 per J but stays > 0. So no bounded sub-invariant h exists on any truncation tried (Collatz–Wielandt).
    - Controls diverge as they must: θ = ½ at 1.071 (J = 5); E1 at θ = 0.505 at 1.1289, equal to E1's true layer rate (1.1286).
  - Why (INFERENCE, two mechanisms):
    - (i) The true operator is marginal on far states (K_m(ψ) → 1 when Y and ψ(Y′) decorrelate), so its Perron root is exactly 1 at every θ. Any upward truncation bias tips it above 1. Theorem A_r escapes this because averaging over g makes the generic pairs cancel exactly. A single point has no such average.
    - (ii) Truncation manufactures persistent tied states. A translation relation (α ≡ 1, β ≠ 0) truly dies after v₃(β) steps (β′ = g^bβ/3 needs 3 | β), but the lift adversary keeps it alive.
  - Design v2 (INFERENCE): split by tiedness. (1) Untied pairs (D = B − A ≢ 0): a positive window certificate works. e255/e258 already give a rigorous per-level 0.940 at k = 2 with N₂ forbidden (outline §5d); certifiable like A_r. (2) Tied and near-tied pairs: must be tracked exactly, never truncated. At g = 2, H (`root_sep_eq`) caps the tied depth of a pair of length k and total A at k + A log₃2 digits. So the near-tied part is a renewal with defective returns, and the closing condition at θ is A₂ + G_def(1) < 1.
    - That is the outline §5d gap W_D (near-tied pairs), now with the specific input that separation at g = 2 should provide. Same wall, reached from the pointwise side; no new bypass.
  - Next: the near-tied renewal at g = 2 made computable. Enumerate near-tied excursions (pairs tied to depth j), compute G_def(1) at θ = 0.502 and its j-tail using the H depth cap, and compare with 1 − A₂. Controls: E1/D2 (exact returns, G must exceed 1 − A₂) and −1 (G(1) = 6.4e−4, outline §5b).
- 2026-12-23, **Fresh-agent review of e380.**
  - The identity HOLDS (exact Fraction audit).
  - CORRECTION: "given polynomial Q, C½ ⟺ J bound" is a tautology, since V ≤ (5/3)^{r−1} trivially. The J-form is C½ restated.
  - CORRECTION: V and J depend on g mod 3^{r−1}; the V range at r = 6 is [0.242, 0.714] (half_ae_lq §8.8).
- 2026-12-24, **ATG encoding question (advisor): can the Collatz cycle equation or ||(3/2)^n|| be fed to ATG Thm 1.1 / 16.4 / 16.7 at p = 2? Answer: no direct encoding (INFERENCE; two independent reads agree, ≈ 90 %).** Details: openai_atg_review.md, addendum 2.
  - Obstructions:
    - K = Q collapse: 16.4 void (one archimedean place); 16.7 reduces to Thm 1.1.
    - No generic 2-adic point in either problem.
    - Precision regime: ATG needs Q/H superpolynomial; the problems supply a bounded ratio.
    - The sum rule makes a single solution move the price by ≤ Δ ≤ 3 bits (PROVED (paper), from ATG's stated rule).
    - Certificates hold at every complex assignment, so a global formula (transfer matrices, character sums over Q(ζ_D)) cannot be cheap off ι while close to X at ι (fresh agent).
  - Via the unrefereed effective-abc manuscript (CONDITIONAL):
    - ||(3/2)^n|| ≥ 3^{−εn}/6 beyond a tower-of-height-6 threshold: the effective form of Mahler 1957, which is ineffective; 0.58^n (Zudilin) is the best *effective* bound.
    - Equal-digit blocks of 2^n in base 3 have length ≤ ε n log₃2 + O(1).
    - Nothing for Collatz cycles: abc's |2^m − 3^k| ≥ 3^{k(1−ε)} is weaker than Baker–Wüstholz 3^k k^{−C}.
  - e369 (VERIFIED, exact; controls trip):
    - c_eff ∈ [0.84, 1.36] for k ≤ 2·10^5; the cycle bound n_min ≤ 2^{39.8};
    - ||(3/2)^n|| ≥ 0.8945^n for 20 ≤ n ≤ 20000;
    - longest equal-digit run in 2^n base 3 is 17 for n ≤ 4000.
  - Lemma D: no transfer (unchanged). Next: back to the W_D near-tied renewal at g = 2 (I41 v2).
- 2026-12-24, **e384: the θ = 0.501 full closure is now rigorously verified, with no float64 caveat.** At θ = 501/1000 exactly, all 27 leaf cosets of the e348 tree satisfy A₂ + fU < 1, with A₂ = 1497/1501 and fU = e224's rigorous truncation bound (letters ≤ 30, tail E = 1 − (1 − θ³⁰)^r).
  - Depth ≤ 7 (22 leaves): EXACT integer arithmetic (an independent CPU code path); margins are exact Fractions. Worst margin 5.411199e−5 (coset 5,71); next 6.36e−5 (5,53) and 1.39e−4 (6,161).
  - Depth 8–9 (5 leaves, up to 3^18 states): float64 with a proven a-priori rounding bound (recursive summation γ_n for nonnegative terms in any order, N_p = A·3^{2p} terms per class; every quantity bounded in the unfavourable direction, evaluated in Fractions). Worst rigorous margin 5.77e−5 (9,6560) against a proven slack of 4.3e−7.
  - Bound validated: at depth ≤ 7 the float path's actual error (≤ 4e−16) is below the proven slack (7e−12 to 5e−9) on every leaf. The values match the e348 dump to ≤ 4e−16.
  - Partition re-checked exactly: the 27 leaves are pairwise disjoint and have Haar mass 1 in g ≡ 2 mod 3.
  - Wrong variants rejected: the open cosets 4,2, 5,26, 5,80 (A₂ + fU = 1.000129, 1.000306, 1.002252) and leaf 5,71 at θ = 0.5005 (1.001268).
  - Label: the computational half is now a rigorous computer-assisted verification. "a.e. L² density at θ = 0.501" remains PROVED (paper), resting on Theorem A_r (PROVED paper, fresh-agent refereed, not LEAN). It is no longer "float64". Not LEAN: the depth-9 tables (3^18 states) are far beyond `decide +kernel`.
  - Next: extend the brute-force DQ_r audit, case (iii) (charged pairs), to the actual 0.501 leaves at r = 7, 8, 9. It was untested at r ≥ 6 (outline §5b DQ_r row).
- 2026-12-24, **e385: Lemma DQ_r case (iii) (charged pairs) audited at r = 6..9 on the 12 θ = 0.501 leaves with r ≥ 6. This closes the "case (iii) untested at r ≥ 6" caveat of outline §5b.**
  - Setup: the charged pairs are found as e224 signature collisions with a ≠ b, among 2·10⁵ geometric(0.501) blocks (letters ≤ 12). Each tested pair gets random tails, and every g ∈ B mod 3^{2r} is checked (3^{r+1} residues).
  - Result (VERIFIED): 480 of 480 tested pairs (40 per leaf) satisfy both claims:
    - (C1) a collision at level r on all of B;
    - (C2) min(v₃(Y − Y′), 2r − 1) constant on B, i.e. Ψ is constant mod 3^{2r−1}.
  - Wrong variant: near-miss pairs (Y equal mod 3^r, D different) must violate (C2) whenever v₃(D − D′) ≤ 1 (≥ 8/9 of them). Observed: 478 of 480 violate.
  - Status: Theorem A_r stays PROVED (paper); its classification lemma is now brute-force checked at every depth the 0.501 closure uses. Together with e384: "a.e. L² density at θ = 0.501" is PROVED (paper) + rigorous computation, and the only unformalized input is the paper proof of A_r/DQ_r.
- 2026-12-24, **Fresh-agent review of e384: HOLDS WITH CAVEATS.** The reviewer's independent code reproduces every checked value (scratch scripts, not committed):
  - Exact brute force over all r-blocks from the definition (counting pairs with different first letters directly; no recursion, no injectivity claim): margins +5.411199e−5 (5,71) and +6.363405e−5 (5,53), the same digits as e384.
  - Its own GPU recursion with long-double accumulation: 9,6560 fT = 0.002606044089, identical. The signature agrees with the log-free charged criterion on 1394 pairs with 0 mismatches.
  - The r-indexing matches Lean: 9w₃(½) = 0.010084. The partition holds residue by residue (2187 residues mod 3^8).
  - Caveats: (medium) the result feeds a PROVED (paper) theorem, not LEAN; (low) e384's internal float-vs-exact check shares the recursion code, a gap the brute force fills; (low) it assumes IEEE round-to-nearest in the GPU double atomicAdd/dot, with no FP64 emulation. Not an issue: −1 lies in leaf 9,6560, and Theorem A_r gives a.e. g, not every g.
  - Status line: "a.e. L² density at θ = 0.501" is PROVED (paper), given Theorem A_r, with a rigorous computer-assisted certificate (e384, independently reproduced) and the DQ_r classification audited at every depth used (e385). Not LEAN.

- 2026-12-24, **e386 probe: CONJ M is not a set inclusion.** The question was whether the 27-coset certificate at θ = 0.501 could be replaced by a structural domination "every coset's charged pairs are charged at −1", which would give f_r(B) ≤ φ_r with no tables. At r = 4 (letters ≤ 9, θ = 0.501), the share of B's charged weight that is also charged on B_r(−1) is 0.000 on all six shell-1 cosets and 0.21–0.26 on the two shell-2 cosets (VERIFIED, small exhaustive). So CONJ M, if true, compares disjoint pair families: no coupling proof by identical pairs. Abstraction ladder recorded in the reply: (1) θ-interval certificates (f_r(B) is a rational function of θ, since signatures depend on letters mod a period); (2) [CONJ M + −1 renewal] ⇒ a.e. for θ > θ_c, which replaces the tree by two lemmas; (3) Lemma D (W_D) for ½. Next: a weight-level (not set-level) comparison for CONJ M, starting from the shell structure (torsion lemma).

- 2026-12-24, **e387: carry chain of the Collatz step along orbits (advisor test).** Terras map; carries of n + (2n+1) at each odd step; second eigenvalue λ₂ = P(1|1) − P(1|0) pooled over windows of 400 odd steps, 8 orbits of 20000-bit n, checkpoints k = 0..4·log₂ n.
  - The random-input value for this addition is **2/3, not Holte's ½** (PROVED by hand, Fractions-checked): the two column inputs n_j, n_{j−1} are correlated, the carry alone is not Markov, and the (carry, previous bit) chain has spectrum {1, ½, −½, 0} with P(1|1) = 5/6, P(1|0) = 1/6. Carry density exactly ½ (the advisor's 0.47 per bit must count something else).
  - Controls: Holte a+b gives λ₂ = 0.50016 ± 0.00043; iid model 0.66658 ± 0.00026; the frozen input 2^20000 − 1 gives P(1|1) = 0.9986 (detected as frozen).
  - Orbits: λ₂ = 0.66657–0.66674 at every checkpoint up to k = 4 log₂ n (numbers then at 16% of their bit length), |z| ≤ 0.56 against the model. **The carries do not freeze** (VERIFIED).
  - Reading (INFERENCE): past k = log₂ n this measures pseudo-randomness of orbit digits, which every heuristic predicts. A pooled first-order statistic over ~10⁷ columns cannot detect the structure a proof has to exclude, and frozen orbits exist (control F), so it gives no proof handle. Provable randomness stops at Terras's k ≤ log₂ n, the same wall; our 3-adic programme works on the averaged side of that wall.

- 2026-12-24, **e388: the untied decay at −1 is the "odd-locked" mode (I42 piece P1).**
  - Mechanism (PROVED, elementary): in the −1 pair chain, a state with frozen difference D (4 | D) and normalized carry c = −D/4 is invariant under equal odd letter pairs, since c ↦ −(c + D)/3 fixes −D/4 and 3 | c + D = 3D/4. At g = −1 these are pairs whose letter sums differ by D and whose later letters are equal and odd: the derivative sum has the alternating tail D·Σ(−3)^i = D/4, cancelled exactly by the prefix. Per-digit weight κ₀ = 3(1−θ)²/(1−θ⁴) (0.8 at ½). So the untied survival rate is ≥ κ₀ (PROVED, given reachability, which the chain shows).
  - VERIFIED (e237's chain, J = 80, letters ≤ 30, |D| ≤ 300): the untied per-digit ratio is 0.8216 (½), 0.8191 (0.501), 0.7070 (0.55), 0.6181 (0.6), 1.1147 (0.4), i.e. 1.027·κ₀ near ½ (1.006 at 0.4, 1.12 at 0.6). The dominant states are (c, D) = (±2, ∓8), (±4, ∓16), i.e. c = −D/4. The even-locked predictor (κ₀θ²) is off by a factor of 3–6 (wrong variant fails).
  - Reading: the untied premise of the −1 renewal ("rate < 1", INFERENCE in outline §5b) has an explicit leading mode with margin (0.82 vs 1). With the tied plateau (G ≈ 6.5e−4 ≪ 1 − A₂ = 2.7e−3 at θ = 0.501) it explains the depth-9 closure: 0.0102·0.82^r must fall below ≈ 2e−3. The correction 2.7 % comes from near-locked transitions (D ≡ 0 mod 3^k states), the same N_k hierarchy as §5d.
  - e388b: exact check of a frequency formula for φ_r at −1 (sum over ξ mod 3^r and parity sequences of products |F_π(ξW_k/3^r)|², F_π a geometric series): matches brute force to ≤ 1e−15 at r = 2, 3, 4.
  - Next: a rigorous upper bound κ ≤ κ' < 1 by a Lyapunov test function h(c, D) depending on the locked defect c + D/4 and on v₃(D) (margin: κ ≈ 0.82, any κ' < 1 suffices for "the −1 coset closes at a finite depth for θ > θ_c"). Then a fresh-agent attack.

- 2026-12-25, **e389–e390: the −1 untied chain in defect coordinates; a Lyapunov attempt and its exact obstruction (I42 P1).**
  - Defect coordinates (PROVED, algebra; e389 reproduces the (c, D) chain with relative difference 0): n = 4c + D, test 3 | n; odd pair n′ = −n/3 + d, even pair n′ = n/3 + 2D + d. In passing coordinates k = n/3 the odd branch is k ↦ (d − k)/3 and ignores D. Locks: k = 0 (odd, rate κ₀) and k = D (even, rate 3Σ_{x even}p², 0.2 at ½).
  - Sector (PROVED): the chain lives on V = {D even, 3k ≡ D mod 4}, which is invariant. A box without this constraint shows a spurious mode of 0.854 at ½. On V the box rate is 0.8242 (½) and 0.8218 (0.501) at 120×120, matching the forward rate.
  - Depth m = min(v₃k, v₃(k − D)). Three lemmas, PROVED (ultrametric, two lines each) and checked exhaustively on boxes (0 violations; the wrong variant "an even equal pair always decrements" has 22588 counterexamples):
    - **decrement**: equal letters never deepen, and one parity strictly decrements;
    - **depth**: m ≥ j forces max(|k|, |D|) ≥ 3^j;
    - **landing depth**: every transition satisfies m(s′) ≤ v₃(k + D).
  - Lyapunov ω = β^m (e390, θ = 0.501): sup row 0.964 (β = 1.4) on the 300-box. **Obstruction (PROVED):** the valid states s_u = (2, −2 + 4·3^u) have depth 0 and v₃(k + D) = u, and the pair d = 2 sends them to the lock (0, 4·3^u) of depth u. So row(s_u) ≥ κ₀θ²β^u, which is unbounded (1.34 at u = 5, 13.4 at u = 12). No potential depending only on depth can certify the rate on the infinite chain.
  - Reading (INFERENCE): these states need |D| ~ 3^u together with the 3-adic coincidence k + D ≡ 0 mod 3^u. Their mass should be superexponentially small, but proving that is an equidistribution statement for D mod 3^u under the conditioned chain: W_D in miniature, now one-dimensional and explicit. The untied rate at −1 stays VERIFIED (0.82), not PROVED.

- 2026-12-25, **e391: excess law near −1 (VERIFIED pattern), and its naive mechanism refuted.**
  - All depth-r cosets to r = 7 (e224 dumps): f_r(B)/φ_r depends mainly on the excess e = r − v₃(g₀+1), stable in r.
    - θ = ½: e = 2 gives 0.49–0.63 (alternating with the first digit of (g₀+1)/3^s and the parity of r); e = 3 gives 0.16–0.40; e = 4 gives 0.07–0.24; e = 5 gives 0.02–0.05; e = 6 gives 0.01–0.02.
    - θ = 0.6: e = 2 gives 0.75–0.84; e = 3 gives 0.6–0.67.
  - The e = 2 values continue to depth 9 at θ = 0.501 (e348: 0.55–0.64). So the tree near −1 is "φ_r times a profile F(e)": the closing depth of a shell-s coset is set by φ_r and the excess.
  - **Mechanism refuted (e391b, r = 4, 5, θ = ½):** the neighbour cosets (e = 2) share only 21–26% of their charged weight with the −1 coset, and they carry only 12.8% of φ's own charged pairs. The guess "neighbours inherit −1's locked pairs through v₃(Ψ″(−1)) ≥ e" explains about a quarter. CONJ M stays a coincidence of weights between mostly different pair families.

- 2026-12-25, **e392: the e390 obstruction states carry almost no weight (VERIFIED).**
  - Real start, θ = 0.501, box 1000, 60 digits: the share of untied mass on states with v₃(k + D) ≥ 1 is 0.3–5% (uniform reference: 33%). At ≥ 2 it is below 1e−3. The rate is 0.8193 at j = 60, and the box loss is 1e−253.
  - The Perron vector on V (box 240, λ = 0.8235) gives shares 0.26, 3.9e−2, 6.4e−4, 2.3e−7, 0 for v₃(k + D) ≥ 1, …, 5. 3^u × share is 0.78, 0.35, 0.017, 1.8e−5: **superexponential decay** in u, as the depth lemma predicts (|k + D| ≥ 3^u needs |D| ~ 3^u, and every change of D costs a non-equal pair, weight ≤ ≈ 0.34).
  - CONJ (P1-core, "pre-tied starvation"): the untied −1 chain has rate < 1 for θ ≥ ½. The leading mode is the odd lock (≈ 1.03·κ₀), and pre-tied mass decays superexponentially in v₃(k + D).
  - Why this is still not a proof (INFERENCE, e390): a pointwise potential must be ≥ (A₂/κ′)^u on deep locks and ≈ 0.2 times that on the states one cheap step away, recursively. So it must anticipate chains of 3-adic coincidences: W_D in miniature. The obstruction is now explicit and one-dimensional.

- 2026-12-25, **Fresh-agent hostile review of e388–e390: all five claims HOLD or HOLD WITH CAVEATS; corrections below.**
  - **CORRECTION (e388):** "the untied rate is κ₀" overstated it. κ₀ = 3(1−θ)²/(1−θ⁴) is a strict *lower* bound (one locked state with a self-loop). The exact reachable rate is **0.821918** at θ = ½ (stable for D-boxes 120–2000 and letter caps 16–60) and 0.61844 at 0.6, i.e. 1.027·κ₀ (½), 1.058·κ₀ (0.55), 1.121·κ₀ (0.6). e388's j = 80 value is a transient, and its "dominant states (±2, ∓8)" are too: the true Perron vector peaks at (c, D) = (±20, ∓80). Lock states carry 65% of the Perron mass at ½, 53% at 0.55 and 41% at 0.6.
  - **CORRECTION (e389):** a parity invariant was missed. c′ = ±(c + D)/3 has the parity of c, and the start has c = 0, so the reachable chain is {c even} = {3k − D ≡ 0 mod 8}. The c-odd sector is unreachable and faster (0.826425 at ½). e389's box rates were unconverged (300 iterations); the docstring is corrected. The algebra (defect coordinates, decrement, depth and landing-depth lemmas) was re-derived by the reviewer by hand: no counterexample. Note v₃(k + D) = v₃(c₁), since k + D = 4c₁.
  - **CORRECTION (e390):** the family (2, −2 + 4·3^u) has c odd, so it is unreachable. The reachable family (2, −2 + 8·3^u) has the same rows (re-run: 1.337 at u = 5, 1.845 at u = 6, β = 1.4) and is reachable (reviewer's BFS for u ≤ 3). The obstruction stands, but it only excludes unbounded potentials of m. The reviewer found numerically that bounded β^min(m,M) also fails (rows 1.01–1.03 at k = D = −4·3^M). "W_D in miniature" is INFERENCE; the rate itself is stable, so this is a failure of the certificate method, not evidence against rate < 1.
  - **CORRECTION (e392b):** the first run used all of V, so its Perron vector sat in the unreachable c-odd sector. On the reachable sector (θ = 0.501, box 150, 1500 iterations; λ = 0.8193) the shares for v₃(k + D) ≥ 1, …, 5 are 0.30, 0.20, 7.9e−6, 0, 0. Decay is superexponential only from u = 3 on, not from u = 1 as written in the e392 entry above.
  - **Note (e388b, outline §5b):** the T-twist is vacuous for r ≥ 2. Digit 0 forces a ≡ b (mod 6), hence T(a) ≡ T(b) (mod 3). So the "T(1) ≡ T(7)" condition in §5b is redundant, and dropping the twist is not a usable wrong variant. e388b is not circular (the brute force is e224's exact f_r), but its coverage is r ≤ 4 only.

- 2026-12-25, **e393: the −1 barrier made rigorous up to θ = 0.50024 (it was 0.50015).**
  - Barrier lemma (outline §5b, extended from the single g₃ family to all first-return lengths by the last-excursion decomposition): τ_r ≥ A₂τ_{r−1} + Σ_l g_l τ_{r−l}. If A₂ + Σ g_l > 1, then τ_r ≥ mρ^r with ρ > 1 (renewal root; m > 0 from the positive initial window), and φ_{r+1} ≥ 3τ_r → ∞. Any sub-family of excursions gives a valid lower bound.
  - G_low = excursions with letters ≤ 16 and length ≤ 60, computed in float64 with a proven relative-error bound (nonnegative sums, γ_N = 5.3e−13, applied ×10) and then exact Fractions. At ½: G_low = 6.430651e−4 (e237, all letters, J = 120: 6.43e−4). The length-3 term is 3.968230e−4 ≤ the e238 closed form 3.968240e−4. The D-range is never left (asserted).
  - Interval certificate: an adaptive grid on [½, 0.50024] with 3 steps. On [t, t + h], A₂ decreases and each path weight keeps a factor ≥ (1 − h/(1−t))^{120}; the interval lower bounds of F = A₂ + G_low − 1 are +3.9e−5, +4.4e−6, +5.1e−6. Exact sign tests put the pointwise crossing of A₂ + G_low = 1 in (0.500241978, 0.500241983).
  - **PROVED (paper, given the −1 chain formula and the renewal lemma; rigorous computation): φ_r → ∞ for every θ ∈ (½, 0.50024].** So no single-depth coset certificate covers the minus half eventually there, and the coset method's limit θ_c = 0.500242 is now proved to within 2e−6. Wrong variant: the length-3 family alone gives F(0.5002) = −1.35e−4 < 0 (stops at θ₃).
  - Side note: e237's printed renewal root uses one power of λ too few. This shifts λ by O(1e−7); A₂ + G(1) and θ_c are unaffected.
  - Not covered: "never closes at ANY depth" also needs inf_r φ_r ≥ 1 − A₂ at small r (VERIFIED float only, §5b).

- 2026-12-25, **e395: equal-run lemma (PROVED, short; VERIFIED sharp).** With D fixed (equal letter pairs only), a passing state survives t digits with weight ≤ (t+1)^{v₃(D)}·κ₀^t.
  - Proof: both parities pass only if 3 | D, with m ≤ v₃(D); one branch strictly lowers m, and every branch weighs ≤ κ₀.
  - Check (θ = ½, t = 12, |D| ≤ 486, |k| ≤ 300, reachable sector): the max ratio is 1.0000, attained at a lock with 3 ∤ D, so the bound is sharp. The wrong variant without (t+1)^c reaches 1.95.
  - Consequence (reduction, DRAFT): the untied rate can exceed κ₀ only through letter changes and 3-divisibility of D. "Untied rate < 1" reduces to a moment bound on (t+1)^{v₃(D)} along the conditioned D-walk. The open part is exactly how cheaply the walk reaches multiples of high powers of 3 (the pre-tied family of e390).

- 2026-12-25, **e394: the −1 coset never closes at any depth on (½, 0.50024] (PROVED, computer-assisted; fresh review pending).** The claim: A₂ + φ_r ≥ 1 for every r ≥ 2 and every θ in (½, 0.50024].
  - r ≤ 150: truncated-chain lower bounds (letters ≤ 30, |D| ≤ 300). They are float sums of nonnegative terms, with rounding factor 1 − 1e−9 against γ_N ≈ 1e−11.
  - r > 150: φ_r ≥ T_r (tied mass, since the T-twist is vacuous). The e393 renewal inequality with A₂ + Σg > 1 gives T_r ≥ min over (90, 150] of T.
  - θ-intervals use the factor (1 − h/(1−t))^{2r} and are checked in Fractions.
  - Run 1 (h = 2e−5) is OK on [½, 0.50022]. The last interval failed its tail by −8e−7, a width loss. Run 2 (h = 5e−6) is OK on [0.50022, 0.50024]; the worst tail margin is +2.9e−6.
  - Wrong variant [0.5003, 0.50032] fails (−2.3e−4), as it must.
  - Consequence: on this range no coset method of the A_r type reaches g = −1 at any depth, not just asymptotically. The 0.500242 hard limit of outline §5b is now a theorem (paper, computer-assisted) up to the last 2e−6.
  - Script: bisection added; data in e394_out_run1.txt and e394_out_run2.txt.

- 2026-12-25, **e396: shape of the optimal potential of the untied −1 chain (VERIFIED, box-dependent; θ = 0.501, ρ = 0.9).** Object: ω = Σ_t ρ^{−t}E_t, computed by value iteration on |k| ≤ 600, |D| ≤ 1800, with the outside set to 0 (so every value is a lower bound); control box 300 × 1200.
  - Odd locks (0, D): max ω by u = v₃(D) is 14.7, 15.8, 18.0, 20.7, 23.5 (u = 0..4), stable between boxes for u ≤ 3.
  - Even locks: 3.5, 4.5, 5.9, 7.5.
  - So the growth is about ×1.1–1.2 per 3-adic level, i.e. polynomial in |D| (exponent ≈ 0.1–0.17). Far below the equal-run worst case u!/(1−κ₀/ρ)^{u+1}: e395's (t+1)^u factor almost never materialises at depth.
  - Obstruction family (2, −2+8·3^u): ω = 4.20, 4.84, 5.51, 6.19, 6.92. It grows with u at depth m = 0, so the optimal potential itself is not a function of the depth (confirms e390).
  - Wrong variant ρ = 0.8 < rate 0.8193: max ω reaches 9e3 at 200 iterations and keeps growing.
  - Caveat: lock means move ~10% between boxes, so these are lower bounds.
  - INFERENCE: any finite-lookahead closed-form potential fails on a j-step version of the family. A certificate must use the global count of 3-adic near-coincidences of D, consistent with the "W_D in miniature" reading (I42). Untied rate < 1 stays CONJ.

- 2026-12-25, **Fresh review of e393 (barrier): HOLDS WITH CAVEATS.**
  - The reviewer re-derived the renewal: indexing, disjointness via the last tied time, positive start τ₂ ≥ g₃/3, and φ_{r+1} ≥ 3τ_r. A brute force and an independent dict DP match e393 exactly at small size and to 1e−15 at l ≤ 9.
  - Independent G(½) = 6.4306512616e−4; F(0.500241978) = +8.644e−9 (e393: +8.645e−9). An independent adaptive grid also certifies [½, 0.50024].
  - **CORRECTION** (LOG 2026-12-25, e393 and e394 entries): "θ_c = 0.500242 is now proved to within 2e−6" and "the 0.500242 hard limit … is now a theorem up to the last 2e−6" are **one-sided**. Only the barrier side is proved: φ_r → ∞ (e393) and A₂ + φ_r ≥ 1 at every depth (e394), for θ ≤ 0.50024.
    - That the −1 coset closes above θ_c still needs the untied rate < 1, which is CONJ (e392, e396).
    - Also, the full G > G_low, so the true crossing may lie slightly above 0.5002420.
  - **CORRECTION** (e393 docstring): it described a monotonicity certificate that the code does not use; it now describes the adaptive grid. The committed output header wrongly said "exact rationals"; annotated.
  - Float caveats noted: weights computed at float(θ) with libm pow (≤ 3e−13, inside the slack); underflow negligible.

- 2026-12-25, **Fresh review of e394 and e395: both HOLD WITH CAVEATS.**
  - e394: lower-bound property, indexing (φ_r and T_r both at 2r letters; g_l links T_r to T_{r−l}), window (R−60, R], θ-factor, rounding and coverage all confirmed. The reviewer's rerun of the current script from 0.5002 reproduces run 1 and closes [0.50022, 0.50024] by bisection (+1.66e−6).
  - **CORRECTION** (e394 LOG entry, docstring): "no coset method of the A_r type reaches g = −1 at any depth" is overreach. What is proved: −1 is in NC_r at every depth on this range, so no finite (uniform-depth) partition of the minus half into closing cosets exists. Lemma D′ needs only Haar(NC_r) → 0, and B_r(−1) has measure ~3^{−r}, so infinite coset trees and the per-shell route are not obstructed. The CLAUDE.md phrase "hard limit of any coset method" is narrowed accordingly.
  - Run 1's output is from the pre-bisection script; annotated.
  - **CORRECTION** (e395 LOG entry, docstring): "sharp" holds only at c = 0, where the bound is trivial (odd lock). For c ≥ 1 the worst ratio is 0.096 (c = 1, t = 12) down to 1.9e−5 (c = 4, t = 18). The reviewer's exact (c, D)-coordinate recheck found 0 violations.
  - The data suggest E_t ≈ 1.25^c·κ₀^t (CONJ). This is consistent with e396's ×1.1–1.2 per 3-adic level of the optimal potential. The (t+1)^{v₃D} moment reduction is weaker than needed: DRAFT/INFERENCE.
  - Next (CONJ to attack): E_t ≤ C^{v₃D}·κ₀^t with C < 3^{something small}. This would make the needed moment a geometric one, E[C^{v₃D}], finite whenever C < 3.

- 2026-12-25, **e397: exact equal-run law (PROVED (paper); VERIFIED exactly; fresh review HOLDS WITH CAVEATS).** This sharpens e395 and replaces its (t+1)^c bound. Setting: D ≠ 0 fixed, c = v₃D, j = min(t, c).
  - Statement: E_t(k, D) = 0 or κ₀^t·(1+θ²)^j·θ^{2e} for a single e. Hence **E_t ≤ (1+θ²)^{v₃D}·κ₀^t = (A₂/κ₀)^{v₃D}·κ₀^t**, with equality at the odd lock for t ≥ c. The factor is 1.25^c at ½, and κ₀(1+θ²) = A₂.
  - Proof: with z = k/D, the backward steps are the 3-adic IFS {z ↦ −3z, z ↦ 3z − 2} on 3^{−c}ℤ₃. Its images coincide for the last c letters (all free) and are disjoint (3ℤ₃ vs 1+3ℤ₃) for the earlier ones (one prefix at most).
  - Check: exact Fractions, θ = ½ and 3/5, 1.6M (k, D, t) in the reachable sector, 0 violations. The reviewer's brute force, all sectors and θ ∈ {1/3, ½, 2/7, 9/10}, matched the exact predicted e in 1.43M cases.
  - This explains the reviewer's 1.25^c observation (e395 review) and is consistent with e396's ×1.1–1.2 per level.
  - INFERENCE (review): chaining run bounds across letter changes forgets k, so a D-walk valuation bound is a lossy sufficient condition for untied rate < 1, not an equivalence.

- 2026-12-25, **e398: the −1 coset closes for every θ ∈ [0.50025, 0.9] (PROVED, computer-assisted, float64 with inflation, given the −1 chain formula; not LEAN; fresh review HOLDS WITH CAVEATS).**
  - Idea: drop the untied/tied split and certify the FULL −1 chain (tied state included) by a **robust residue operator** at resolution 3³. For each residue, T ω takes the max over its 9 lifts of the one-step sum with θ-interval envelope weights, plus a closed-form tail.
  - T is monotone and homogeneous with E_t(s) ≤ (T^t 1)(s mod 27) for every integer state, so T ω ≤ Rω with R < 1 gives sup_s E_t ≤ (max ω/min ω)·R^t, hence φ_r → 0 geometrically.
  - Result: 34 adaptive intervals cover [0.50025, 0.9]; worst R = 0.99998146 at the left end. Wrong variant [0.50020, 0.50021]: R = 1.000125 > 1. Control (exact true sup of E_t over all integer states, t ≤ 5, θ ∈ {0.6, 0.50025, 0.9}): never exceeded, tight (ratio 1).
  - The robust rate (h → 0) equals the renewal's Perron rate λ to 9 digits (reviewer: crosses 1 between 0.500241 and 0.500242). So the residue chain at N = 3 loses nothing.
  - **With e393/e394: the −1 coset's closing threshold on θ ≤ 0.9 is two-sided, in (0.50024, 0.50025).** It closes at a finite depth for θ ≥ 0.50025 and never closes for θ ≤ 0.50024.
  - Also settles the outline's "untied survival rate < 1" premise on [0.50025, 0.9] (untied ≤ full ≤ R). It does this by a residue potential, which the e390 obstruction (depth potentials) does not cover.
  - Caveats (review): the closing depth is not uniform (bound ~1.1e6 at 0.50025, ~1e4 at 0.501 where the actual depth is 9, ~37 at 0.6). Not an a.e. result on the minus half: that still needs CONJ M and Theorem A_r. The wrong variant is weak (forced by the tied loop); the exact control is the strong check.
  - Untied rate at θ ≤ θ_c (e.g. ½): still CONJ, and this method cannot see it (the residue class of (0,0) contains the tied state).

- 2026-12-25, **e399: the layer operator H_k (external collaborator's merged note; PROVED (paper), short proofs there; VERIFIED here independently).**
  - Statement: δ_k = ⟨v_{k−1}, H_k v_{k−1}⟩ exactly, with H_k = 3(A*A + B*B) from the parity split of the iterated Fourier identity. Also 0 ≤ H_k ≤ M·I with M = 3(1+θ²)/(1+θ)² (5/3 at ½), H_k = M·I at g = −1, and mean eigenvalue A₂.
  - Check: θ = ½ and 0.51, g ∈ {2, E1, D2, −1}, k = 4..6. The identity holds to ≤ 2e−15; the spectrum lies in [0.57, 1.66] ≤ M; the mean equals A₂ to 1e−5. Wrong variants (H ≤ A₂·I; mean = M) fail.
  - λ_k at θ = 0.51, k = 6: 0.9714 (g = 2, below 1), 1.0967 (E1), 1.0845 (D2), 1.6580 = M (−1). This is the clean good/bad separation the note reports.
  - Meaning: every history-uniform bound stops exactly at the −1 rate M > 1. That turns the e255 numerics and the barrier into one theorem, and gives CONJ LE an exact reference value A₂ as the spectral mean of an explicit operator ("spectral balance", the note's Conjecture B; same content as LE).
  - CORRECTION of my first reading (chat): I called this a restatement. It is a new exact formulation with a proof. The hard step, proving balance, is unchanged.

- 2026-12-25, **book/: a readable account of the programme (13 chapters + generated appendices; no new mathematics).**
  - Chapters 00, 01, 06, 09, 10, 12 written directly; 02/11, 03/04, 05, 07, 08 drafted by agents from the notes. Labels copied from the sources, never upgraded. Appendices regenerated by `book/tools/build_indexes.py`.
  - Two fresh adversarial reviews (one on 00/01/06/09/10/12, one on 03/04/05/07): 22 + ~22 findings, all applied. Main ones: H_k ≤ M·I with equality only at g = −1 (the norm is not "exactly M" for g ≠ −1; top eigenvalue 1.6662 < 5/3 at k = 6); Theorem A is LEAN *given* ρ < 1, the 0.503973 threshold is VERIFIED (e250); the Lean A_r instance is depth 4, not r = 2; overlap roots are countable (CONJ OL is a different, stronger statement); Solomyak's convolution trick moves results away from the L² edge, so it is no 3-adic route to ½ (INFERENCE, from memory).
  - **CORRECTIONS found in the sources (lines added, history kept):** overlap_locus §6 "equal total ⇒ equal centre mod 3^s at −1" is false ((1,2) vs (2,1): 5 vs 7 mod 9; the right condition is equal partial-sum parities, `BetTorsion.torsion_collide`); l2_geometry §6.4 "X_k route gives θ > 0.512" is an arithmetic slip (A₂ + 2A₂θ⁶/(1−θ⁶) = λ₁, same threshold 0.5136486); l2_geometry §7.10 T(y) needs "− 1" (as in `BetTwistPerm`); ideas I44 "mean eigenvalue exactly A₂" and "norm exactly M" overstated (A₂ + O(θ^P), and M only at −1, as e399's docstring says). CLAUDE.md's stale "dimension ≈ 0.82" replaced by the withdrawal. The external-collaborator Claude Doc got the same 0.82, correlation and convolution-trick fixes.
  - Next: the averaged spectral balance (Haar average of (λ_k − A₂)δ_{k−1}) via the Poisson identity, book P2.

- 2026-12-25, **compute box decommissioned.** Everything committed; local non-mandatory material deleted (sources/, Lean .lake build and toolchain, venv, Mathlib/pip caches, git-ignored npz/npy/log data). `REPULL.md` lists how to re-fetch each piece; `experiments/env/` now holds the venv requirements and the memory-guard sitecustomize.py. Next research step unchanged: the all-cosets robust certificate on [0.50025, 0.9] (book ch. 12, P3).

- 2026-12-25, **e400: check of the external draft "Top-digit averaging and the sharp averaged L² threshold" (Claude Doc). Its missing tail argument in k has a short proof; its θ-range is not new.**
  - **Depth-free block bound (PROVED (paper); VERIFIED; fresh review HOLDS).** For k ≥ 2m, the average of δ_k over the 3^m lifts of r mod 3^{k−m} is ≤ R_m(r)·δ_{k−m}(r), and the draft's Λ_m(k, r) ≤ R_m(r). Here R_m(r) = 3^m·Σ_c P((X_w(r), X_w′(r)) mod 3^m = c)² over m-letter words, X_w = Σ_{i<m} 3^i g^{−S_{i+1}}, ′ = d/dg. It depends only on r mod 3^m, not on k.
    - Proof: iterate the Fourier identity m times. X_w(r + T·3^{k−m}) ≡ X_w(r) + T·3^{k−m}X_w′(r) mod 3^k when k ≥ 2m. Summing over the m top digits of ξ and averaging over T keeps only pairs with X and X′ equal mod 3^m. Triangle inequality per class. m = 1 is the draft's Theorem 3 (R₁ = M₆).
    - Check: 55 (m, k, r) cases at each of θ = ½, 0.503, including E1 and D2 at k = 8: 0 violations. Wrong variants (c_m ≤ 1; classes split by S) fail in 28 and 34 cases.
  - **At θ = 0.503, max R₇ = 0.995769 over all 486 shell-1 residues** (R₆: 1.003649, not enough). So the shell-1 average of Q_n is bounded: PROVED (paper), computer-assisted (float64, margin 4.2e−3), not LEAN. This settles steps 1–3 of the draft's "Making θ = 0.503 a theorem".
  - **Not a new range.** R_m = A₂R_{m−1} + f′_m exactly, with f′_m the fine charge of Theorem A_r (e224; e349 has the weaker modulus 3^{r−1}). R_m < 1 forces A₂ + f′_j < 1 for some j ≤ m, so the A_r test is never worse. Given A_r, at θ = 0.503 every depth-3 coset of the minus half closes, the −1 one included: max f = 0.007475 < 1 − A₂ = 0.007984 (VERIFIED, reviewer's e224 copy and e400 agree). The repo already has θ = 0.501 on the whole minus half (e348/e384) and 0.502 in LEAN on g ≡ 5 mod 9.
  - The draft's Conjecture D follows if Σ_j f′_j(r)A₂^{−j} is bounded uniformly over shell 1 (INFERENCE: Lemma-D-type content, not a bypass). R_m/(M₆A₂^{m−1}) is 1.01972 at m = 8, r = 326, with shrinking increments. The draft's c_m ≈ 1.0025 holds at all shell-1 residues tested, E1 and D2 included (m = 2, 3; k = 8).
  - Prior-art grep (repo): the averaging mechanism is Lemma CE / I-CE and §5b; M₆ is λ₁ there. Next: uniform summability of f′_j on shell 1.
  - *Addendum (e400b, same day): is the exact Λ_m a lever beyond A_r?* At θ = 0.503, r = 2, m = 2: c₂ = 1.00276, 1.00336, 1.00356, 1.00428 at k = 8..11, and the gap R₂ − Λ₂ is 0.00764, 0.00703, 0.00683, 0.00609. At m = 3: c₃ = 1.00310, 1.00400 (k = 9, 10). VERIFIED. The draft's "limit near 1.0033" extrapolation fails at m = 2. Whether Λ_m(∞) < R_m is open.
    - INFERENCE: on the minus half the lever is blocked at −1 (Λ_m = R_m to 1e−15 at r ≡ −1 mod 81, review). On shell 1, A_r has no known barrier, so both methods face the same depth blow-up as θ → ½. Uniformity in m is Lemma D content. Kept: the homogeneous R_m form, as a possible Lean route. Decisive cheap test: m = 2, k = 12, 13 on several residues (needs the compute box).
  - *e400c (same day, matrix-free Lanczos, J = 40 letters, reproduces e400b at k = 9, 10):* θ = 0.503, m = 2, gap R₂ − Λ₂ for r = 2 / 5 / 11: k = 11: 0.00609 / 0.00660 / 0.00652; k = 12: 0.00609 / 0.00679 / 0.00661; k = 13: 0.00583 / 0.00612 / 0.00579 (R₂ = 1.026944; c₂ up to 1.00458). VERIFIED. The creep slows (r = 2: −7.4e−4, 0, −2.6e−4 per level) and is not monotone per residue; the gap is still ≈ 80 % of its k = 8 value. Inconclusive: neither Λ₂(∞) < R₂ nor Λ₂ → R₂ is supported. Only 3 of 3^{k−2} residues tested, so the sup over r is likely higher. Top eigenvector localizes at k = 9 (participation 7 %), but the top eigenvalue is nearly degenerate.

- 2026-12-25, **e401: CONJ M against its runner-up family (book ch.12 P3); window form of CONJ M = "the twist never raises the charge".**
  - Runner-up shell s = r − 2 (e366 window chain, j = 2, u = 1, 2) against φ_r (e235). Max ratio f/φ_r: θ = 0.6: 0.818–0.838 (r = 4..9); θ = 0.8: 0.994, 0.992, 0.991 (r = 4..6); θ = 0.5003: 0.757 → 0.806 (r = 20..28), increments shrinking by ≈ 0.87 per level (INFERENCE: limit ≈ 0.83). No violation. θ = 0.9: ratio 0.9998, but letters ≤ 60 lose more mass than φ itself, so this row is untrusted (the L = 180 rerun timed out). VERIFIED (truncated chains, lower bounds both sides).
  - **Exact observation:** the window chain with the twist v·Γ removed equals φ_r (0.6 and 0.5003, r = 6, 8, agreement 1e−15). So CONJ M on the window cosets (−1 + 3^s u, depth s + j, 2 ≤ j ≤ s) is exactly f(v) ≤ f(0) for all twists v ∈ (ℤ/3^j)^×: switching on the twist never raises the charge. VERIFIED; the identity f(0) = φ_r is PROVED (paper) by inspection of the e366 recursion (v = 0 removes the only g-dependent step).
  - At fixed parity pattern the charged condition is a collision F_v(w) ≡ F_v(w′), F_v = Σ 3^i ε_i S_i + 3^s v Σ_{i<j} 3^i ε_i B(S_i). So f(v) is a collision sum minus the a = b part. A proof would need "adding v·K never raises the collision sum" with K not independent of F_0. Open (CONJ); this is the target for a proof of CONJ M in the window.
  - Not covered: cosets outside the window (j > s), and the large-θ end where the margin is ~2e−4.

- 2026-12-26, **paper/wall.md: the wall in one language (synthesis), e402 (root clusters), literature pass.**
  - Synthesis: every route is a functional of the random collision function D_{ww′} on the lens. Common coordinate: Taylor order at −1. Order 0 = parity = M (never closes); order 1 = the e235 −1 chain (θ_c, PROVED two-sided); order 2 = e366's twist (Γ = order-2 + order-1 terms, B(S) = C(S,2) + S: PROVED one line; the window identification is INFERENCE). Tied stretches (A₂ per letter) are invisible to every order ≥ 1; the wall is the uniform summability of excursion weights in a shell-twisted renewal (= outline §5d W_D). Label: INFERENCE / restatement, with new vocabulary; not a result.
  - e402: Weierstrass degree N of D(−1+3t) on 15,000 random gap-word pairs. My Frobenius prediction (N = 3^{v₃Δ+1} for 6 | Δ) is **FALSIFIED**: N ∈ {0, 1, 3} always, no N = 9 at 9 | Δ or 27 | Δ. VERIFIED: Δ odd ⇒ N = 0; Δ ≡ 2, 4 (6) ⇒ N = 1; N = 3 ⇒ 6 | Δ, then ~35 % / 10 % / 2 % of tied pairs (J ≥ 3) at v₃Δ = 1 / 2 / 3. CONJ: N ≤ 3 always.
  - Literature (agent; pages or abstracts opened, cited in wall.md §5): no uniform-in-n bound and no a.e.-parameter absolute continuity over ℚ_p found. Wright (arXiv:1202.2686) gives an exact p-adic sublevel formula by root clusters: the right language for the parameter side, no mechanism. Igusa/Denef/Cluckers break (growing dimension, weights θ^S not 3-adically continuous). Peres–Schlag degree-β transversality fails at −1.
  - Next: (ii) of wall.md §6, prove N ≤ 3 (a finite statement about Taylor valuations); then (iii) a shell-twisted renewal certificate at one θ.
  - *e402b/e402c (same day):* power-moment coordinate (u = −log(1−3t)/3, PROVED one line; control = Taylor version, 0 mismatches in 1,800). Exhaustive closed excursions E = 2, 3, 4 (462,790) + 50,000 random 6 | Δ pairs: **no N ≥ 4** (CONJ N ≤ 3 survives). **CORRECTION** of the "never N = 2" lead: 496 length-3 excursions have N = 2, all with T₀ = T₁ = 0 exactly (a double root at −1 itself) and Δ ≡ 0 mod 18, e.g. (1,13,7) vs (19,1,1). VERIFIED by both codes.
- 2026-12-26, **e402d/e402e: CONJ N ≤ 3 FALSE; Kummer cluster bound PROVED (paper, elementary; fresh review HOLDS).**
  - The Kummer valuation v₃C(D,l) ≥ v₃D − v₃l predicted N ≥ 4 when Δ and the next D_i carry high powers of 3 (letters > 27, outside e402c). e402d: 16/20,000 constructed excursions have N = 4, e.g. (55,56,61,52) vs (1,56,91,76); all have T₁ = 0. VERIFIED by both codes.
  - Lemma (wall.md §4b): N − ⌊log₃N⌋ ≤ E = m − μ, μ = min(J, min_{i<J}(i + v₃D_i)). Corollary with the order-1 excess κ = v₃T₁ − μ: N ≤ max{k : k − ⌊log₃k⌋ ≤ κ+1}. Checks: 0 violations (e402e, ~56k pairs incl. all T₁ = 0 closed 3-excursions; reviewer ~148k, own code); wrong variants without the log term fail (2,128 and 1,280). Sharp at N = 1, 2, 3. Label: PROVED (paper), elementary Newton-polygon estimate; not LEAN.
  - Prior-art grep: half_ae_lq §7 has N ≤ m (Strassmann) and the parity law; the Kummer floor μ and the E-bound are not there.
  - Next: the joint law of (μ, E) under the geometric pair measure; does E[3^μ] stay finite for θ > ½ off the −1 ball (an explicit excursion statement)?
  - *Follow-up (same day, PROVED (paper), one line):* μ ≤ v₃(D₀) = v₃Δ (the i = 0 term, Δ ≠ 0 for distinct first letters). Pairs with 3^c | Δ have weight ≤ C·θ^{2·3^c}, so E_pairs[3^μ] < ∞ for every θ < 1. The Kummer floor is harmless; all the danger in 3^m = 3^{μ+E} sits in the excess E. Next: the law of E under the pair measure (order-1 part = the e235 chain).
- 2026-12-26, **e403/e404/e404b: amplifier search (I49). No new result; one verified decomposition.**
  - e403: per-g Q_n by a dlog-FFT recursion (matches brute force to 1e−6 at θ = 0.25, n = 3, 4). At θ = 0.5002, n ≤ 13, Haar over the minus half (30 g per shell, shells ≤ 12): E Q^q for q = 1, ½, ¼, 0.1 are all about 9–10 and grow linearly. That is the A₂ ≈ 1 transient; it says nothing about q-moments. Inconclusive.
  - e404: E_shell f_r = E_pairs X_r, VERIFIED. Shell 1, θ = 0.5002: MC 3.75e−3, 1.35e−3, 6.0e−4 against the exact 4.06e−3, 1.48e−3, 4.98e−4 (r = 3, 4, 5), within MC error. The charge sits on rare pairs (P(X_r > 0) ≈ 1e−3·3^{−(r−3)}), each contributing a small integer.
  - Fractional moments and DCT are already in the outline as Lemma D′ and "D′ ⟸ per-shell D". What would be new is a pair-level envelope, and that is unproved.
  - e404b: the one-root Newton prediction for an excursion's last charged depth fails 2/18 (multi-root shells). Not claimed.
  - Next: replace the one-root model by the full shell Newton data (all roots with v(z) = s, from the Weierstrass part), then retest e404b at RMAX = 10 on excursions of length 4.
- 2026-12-26, **e405: resonant multiplicity of the layer spectrum (I50). Negative in the bulk.** Shell 1, θ = 0.51, k ≤ 10: own-rotation alignment M_j equals the independent-g control within noise (≈ 1.00), and the spectrum is flat (|P|π_k ≈ 2). Shell 4: excess alignment 1.6 only in the window k ≈ 2s, fading after. VERIFIED numerics. Consequence: no structured "multiplicity" for a large sieve to exploit; what remains is a generic-fluctuation (sum-product) bound. Next: none on this line; return to the shell Newton data (e404b refinement).
- 2026-12-26, **e406/e407/e407b: excursion envelope and shell Newton energy (I51).**
  - e406: last charged depth = φ(s) + {0, 1} for root-free shells; near-double roots give flat plateaus (X = 13.5); simple roots are never charged. VERIFIED on small exhaustive sets (shells 1–2, θ = 0.5002); no 3-root shells seen.
  - Reduction to the shell Newton energy E_τ(s) = Σ w·3^{φ(s)}: INFERENCE. It recovers θ > θ_c through order 1 alone; below θ_c, higher orders must help.
  - e407b ratios ≈ 0.4 per letter are letter-cap artefacts (inconclusive).
  - Next: a DP for E_τ(s) over states (T_k mod 3^c, k ≤ c/s), at θ = 0.5002, s = 1, 2.
- 2026-12-26, **e408/e408b/e404c: Newton budget, θ-free shell decay, and a DCT route to per-shell Lemma D (I52; under review).**
  - e408 (MC, no letter cap, τ ≤ 12, θ = 0.5002): E[3^{φ(s)−s} | closed tied excursion] ≈ 1.1–1.2, flat in τ. The energy tracks the bare weight, about q = (1+θ²)/(1+θ)² per letter.
  - e408b (pairs of words, distinct first letters, 1e5 samples): 3^j·P(φ(s) ≥ j) decays past j ≈ s + 1 at θ = 0.5002 and at 0.6. No exact-tie A₂^j tail, since a tie after distinct first letters keeps D_i = Δ ≠ 0.
  - e224 dumps (re-read): E_shell f_r falls ×≈⅓ per level at every θ ∈ {0.3, 0.45, 0.501, 0.55, 0.7, 0.9}, shells 1–2, r ≤ 6. So the per-shell decay is θ-free (VERIFIED small r). θ > ½ enters only through 1 − A₂.
  - e404c: on 51 charged random pairs, sup_r X_r ≤ max(3^{φ+1}, 3^{s+2}N_s) with 0 violations; shells with 3 roots occur (last charged depth ≤ φ + 2).
  - Proposed route (CONJ steps, INFERENCE logic): envelope (A) + moments (B) + a.s. simple roots (C) give E_shell f_r → 0 by dominated convergence, with no rate needed. A fresh adversarial review is running.
- 2026-12-26, **I52 review: envelope (A) REFUTED.** CORRECTION to the e404c entry above: the envelope max(3^{φ+1}, 3^{s+2}N_s) fails on near-triple clusters (reviewer's pair, reproduced exactly: X_r ≈ 3^{r/2} up to r = 10 with envelope 81). The DCT logic holds given a correct envelope. The open content is now one moment on near-multiple-root clusters (CONJ B′: E Σ 3^{(k−2)δ_k} < ∞), i.e. W_D made explicit. Not a result. Next: measure the joint law of (cluster order k, tightness δ) under the pair measure by a cluster-biased search with exact reweighting.
- 2026-12-26, **e409: digit counting along clusters (I53).** Worst-case per-digit costs: P₁ = 0.5556, P₂ = P₃ = 0.3439, P_{≥4} = 1/3 at θ = ½ (tied state, zero target). k-fold clusters: ρ_k ≈ 0.59 per tightness step at θ = ½ for all k ≤ 9, so multiplicity is summable (counting step PROVED (paper), weight model INFERENCE). The non-closing direction is near-double roots with a divisible quadratic coefficient, per-digit 3P(a ≡ b mod 6) > 1 iff θ < 0.513649 = the known elementary threshold. So worst-case digit counting reproduces exactly 0.51365, and the wall is the sustained mod-6 near-tie. Next: average (not worst-case) control of mod-6 near-tie stretches; how often does the walk difference stay ≡ 0 mod 6 but ≠ 0, under Haar-averaged carries?
- 2026-12-26, **e410: real cluster law in shell 1 is generic (I54).** 2-clusters: P(tightness ≥ d) ≈ 1.5e−4·(0.12)^{d−2} (θ = 0.5002, 1.3M pairs). 3-clusters rare (3.7e−6). Leading-coefficient valuation α = 1 in 196/196 clusters. So the e409 worst-case direction (sustained mod-6 near-tie, threshold 0.51365) does not occur in the data. VERIFIED (MC, length-18 words, shell 1). Mechanism (INFERENCE): tied stretches pass only within the frozen excursion's jet budget; Haar averaging over the centre turns that into 3^{−a}. Next: re-read the Lemma C refutation (outline 5d / LOG) and test whether the two-phase bound avoids it.
- 2026-12-26, **e411 + wall.md §4c: Lemma S (PROVED paper) and per-shell Lemma D for balls with ≤ 1 root (PROVED paper) / 2 roots (DRAFT).**
  - E[3^{φ_B}] ≤ Σ_j 3^j Π c_{⌈(j−i)/(s+1)⌉} < ∞ iff θ > ½ (c_n → A₂/3).
  - Bounds 3.8e3 / 81 / 10.4 at θ = 0.5002 / 0.51 / 0.6, s = 1.
  - Root-free and one-root balls contribute ≤ 2·3^r P(φ_B ≥ r) → 0. Two-root balls are dominated by 3^{φ′_B} (needs no exact double roots).
  - Remaining: N_B ≥ 3. Not reviewed (the user asked to skip reviews for now); labels kept at paper level.
- 2026-12-26, **e404d/e412.**
  - All observed shell-1 charge (θ = 0.5002) sits in residue balls with ≤ 2 roots: 4.55e−3 / 5.0e−4 / 1.5e−3 for N_B = 0/1/2, nothing at N_B ≥ 3 (60k pairs). VERIFIED.
  - Worst-case D′ digit costs are larger (c′₁ = 0.61, c′₂ = 0.41 at ½). The worst-case leaf envelope for N_B ≥ 3 closes only for θ > 0.7499. So the ≥ 3-root tail needs average-case control.
  - Next: a g-averaged transfer operator for the tied state (frozen-excursion carries randomized by coset digits, Lemma G style), computed numerically at θ = 0.5002.
- 2026-12-26, **refactor, wall.md §5 / I56 / e413: the resolution ladder.**
  - e409–e412 are one method, with cost 3·coll(a mod ord⟨g⟩) per digit.
  - Thresholds by resolution: θ_6 = 0.51365, θ_18 = 0.5000029, L = 2 gives 5/3 (barrier recovered). Amortization θ(m) − ½ ≈ 0.99/m, m* ≈ log 5.3/(1−A₂). VERIFIED (exact series).
  - Consequence (INFERENCE): the ≥ 3-root tail has m = O(1), so worst-case counting fails for all θ. It needs a θ-free fixed-word Haar lemma.
  - No fit for θ* or θ_c (recorded). Next: state and test the fixed-word Haar lemma (charged Haar mass vs cluster data k, σ, α).
- 2026-12-27, **e414, wall.md §6: Lemma H (PROVED paper, not reviewed).**
  - sup_r X_r ≤ C·E_H, with E_H = Σ_{D′-tree leaves} 3^{φ′_b−ℓ_b+s+1} (θ-free).
  - Charged MC ratio max 0.5 (116 + 212 pairs). Near-triple constructions: ratio ≤ 0.38 while the wrong variant grows to 39×.
  - E[E_H] ≈ 5.46 / 5.03 at θ = 0.5002 / 0.6 (300k pairs), with a decaying tail.
  - Per-shell Lemma D ⟸ CONJ H (E[E_H] < ∞) + a measure-zero no-double-root statement.
  - Next: bound E[E_H] by sequential conditioning on D′'s jets, splitting root-ball (Lemma S type) and deep-leaf terms. Then measure the deep-leaf term's θ-dependence near ½.
- 2026-12-27, **e415: E_H is local in mean.**
  - Deep-leaf part 0.010 / 0.026 / 0.059 of E[E_H] ≈ 5.4 at θ = 0.5002 / 0.50005 / 0.6.
  - Truncation to K = 6 letters (K = 8 at 0.6) is exact in all 40k samples. Near ½ the deep part comes only from pairs with no walk return (not tie-renewal).
  - VERIFIED with caveat (MC blind below ~2.5e−5).
  - Next: a tail bound for deep leaves born after letter K, to turn prefix enumeration into a computer-assisted bound on E[E_H].
  - Also published a private explainer page (physics picture: nucleation-barrier view of the resolution ladder, phase line, cluster wall).
- 2026-12-27, **loop it. 1, e416: Lemma L (PROVED paper, VERIFIED).**
  - D′-tree nodes with φ′_b(D_K) < K are untouched by the tail. 0 violations, the wrong variant fails.
  - P(F_K) ≈ ×0.3 per letter (2.4e−3 at K = 3, 0 by K = 7, 20k pairs, θ = 0.5002).
  - Tail inequality written. Subtree multiplier ≈ 3^{σ} (DRAFT).
  - Next: the joint (flatness, separation) moment, and the root-ball worst-case bound.
- 2026-12-27, **loop it. 2, e417: worst-case root-ball tail.**
  - Finite at θ = 0.6/0.55/0.52 (≤ 37/115/376). It converges at 0.5002 only through resolution mod 18 (very slowly), and is 60× loose versus MC.
  - Root-ball part of CONJ H: finite for all θ > ½ (paper). The quantitative prefix route is impractical.
  - CONJ H = the deg ≥ 2 subtree energy (near-double roots of D′).
  - Next (it. 3, step back): is that exactly W_D / I52's B′ again?
- 2026-12-27, **loop it. 3 (step back), wall.md §7.**
  - CORRECTION: the bar is θ* = 0.503973 (Theorem A ⇒ per-shell D for ρ < 1), not 0.51365. The open window is (½, θ*].
  - CONJ H = W_D's near-double-root content, decoupled from g by Lemma H (the Lemma C failure mode is gone, the content is not).
  - New: CONJ HU (θ-uniformity). E[E_H] ≈ 5.6/6.0/6.2/6.9 at θ = 0.5/0.45/0.4/0.35. The ½ threshold sits only in the common-prefix renewal Σ A₂^k.
  - 300k runs at 0.5 and 0.45 in progress (e418).
- 2026-12-27, **loop it. 4, e419: Lemma H′ and Theorem R (PROVED paper).**
  - Common prefixes cost exactly 3^k (max ratio 0.500, wrong variant 13.5×).
  - Per-shell Lemma D at θ > ½ ⟸ CONJ H at θ + a measure-zero condition, with constant C·E[E_H]/(1−A₂).
  - Combined with CONJ HU (§7), the open window (½, θ*] reduces to E_θ[E_H] < ∞ near ½.
- 2026-12-27, **loop it. 5: E_H tail anatomy.**
  - The big-E_H pairs at θ = ½ have no high folds. The walk lingers on multiples of 6 (mod-6 resonance, W_D's near-tied direction).
  - Z = 0 ties are exactly harmless (the terms vanish).
  - Next: does lingering at Z = 6 renew E_H (×3 per tie letter)? If yes, CONJ HU fails, though CONJ H at each θ > ½ may survive.
- 2026-12-27, **loop it. 6 (step back), e418/e420/e421.**
  - E_H is a cascade with deterministic exits. E_H = 2 unless D′(c) ≡ 0 mod 3, i.e. (a ≡ b mod 6) or (a + b ≡ 3 mod 6). Lingering at resonant Z ≠ 0 does not renew.
  - Splitting at θ = ½: 3^K P(root flat to K) = 2.45 → 0.0003 by K = 7, decaying in cliffs.
  - e418 θ = ½ (300k): E[E_H] = 5.505, tail decaying ×0.5 per 3-adic step.
  - Principle CONJ F: only exact ties renew; they are sterile inside a pair and become the A₂ common-prefix renewal (Theorem R). Folds are superexponential. CONJ F is the common core of CONJ H and (T_G).
  - Next: prove CONJ F in its first instance (the K = 3 and K = 6 cliffs, exact residue enumeration).
- 2026-12-27, **loop it. 7, e421b: frozen excess among flat survivors is 0 or 1** (one 2 in about 1700, θ = ½). Tie runs extend flatness by at most about one digit; the worst-case DP's free passes come from carry truncation. CONJ E (excess ⇒ fold) formulated. Next: test it on rare excess ≥ 2 cases.
- 2026-12-27, **loop it. 8, e422: CONJ E refuted (CORRECTION).** Excess 2–3 occurs without folds.
  - The excess law is super-geometric: P(≥ 1, ≥ 2, ≥ 3 | flat) ≈ 0.3, 0.007, 5e−6 at K = 2, 3 (exact weights, θ = ½).
  - CONJ E′ (uniform super-geometric excess) ⇒ tie runs sterile at every θ.
  - Next (it. 9, step back): what proof structure turns E′ + a carry-tracked DP into a bound, and is E′ itself provable from the structure D = Σ 3^i h^{S′_i}(h^{Z_i} − 1)?
- 2026-12-27, **loop it. 9 (step back): fewnomial view.**
  - D_K is a 2K-nomial; Lemma L makes the cluster tree a fewnomial object.
  - Lenstra's degree-free root bound over Q_p is SOURCED (constants unverified). It fails over C₃ only through roots of unity, which in D are exactly the folds.
  - Three views (resolution ladder, CONJ F, fewnomial obstruction) name the same enemy. CONJ F′ (cyclotomic fewnomial degree bound) formulated.
  - Next: test F′.
- 2026-12-27, **loop it. 10, e423.**
  - CORRECTION: cyclotomic roots never enter shell balls (Lemma Cy, PROVED), so folds shift valuations, not degrees.
  - Root D′-degree ≤ 1 in all 9000 random pairs (θ = ½, K ≤ 10); pure folds give degree 0.
  - The live core of CONJ H is the flatness decay (e421/e422), not multiplicity.
- 2026-12-27, **loop it. 11, e424: two-state bound (DRAFT).**
  - Excluding tied states, per-digit costs at θ = ½ drop below 1 (0.80–0.96 at mod 18, → 0.5 at full resolution, θ-free ≤ 0.515). Tie exits ≈ 0.4–0.5.
  - With sterile ties (excess law, B ≈ 1.31), the renewal rate is λ ≈ 0.875 < 1 at θ = ½.
  - Root part of CONJ H ⟸ CONJ E′, with caveats (fold states at L = 6, conditioning of E′ on the full past).
  - The A₂ ≈ 1 obstruction is gone from this route; what remains is the arithmetic of frozen carries.
- 2026-12-27, **loop its. 12–13.**
  - Step back: T2 = outline §5d's "tied state needs a vanishing excursion sum" lemma, on the letter side (not a bypass of W_D).
  - e421c: conditional on a tie in progress, the frozen excess is 0 in 74/75 survivors (K = 2..6, θ = ½). Ties are strongly sterile, B ≈ 1, λ ≈ 0.81.
  - e418 at θ = 0.45: E[E_H] = 5.89.
  - Next: caveat (1), fold states at L = 6 (mod-6 lingering). Measure their excess and whether they pass digits beyond the low-resolution band.
- 2026-12-27, **loop it. 14, e421d: fold states.**
  - Excess ≥ 1 up to 47% (mod-6 fold, K = 4), excess ≥ 2 rare.
  - Folds are frequent only in an O(√j)-digit low-resolution band, so their factor e^{O(√j)} is absorbed by λ^j.
  - T2 caveats now: E′ uniformity (conditional on the past) and a fold analogue. Both are letter-side statements about frozen 3-adic sums.
- 2026-12-27, **loop it. 15 (step back), e425.**
  - Untied amortization m* = 11 at θ = ½ (all-state: never).
  - The residue is exactly the near-double roots of D′: per-σ cost 9c*₁c*₂ ≈ 1.90 > 1 with point features (mod 6) and a union bound over the cluster position.
  - Proposed: a centre-free discriminant route, needing a per-digit discriminant cost < 0.577.
- 2026-12-27, **loop it. 16, e426: crude discriminant route FAILS.**
  - δ's law is concentrated (top-9 atoms 0.97), so adversarial targets pass almost surely.
  - The near-double-root residue needs non-adversarial (frozen, random) carries: an infinite-state transversality statement (E′ one derivative up). No finite DP closes it.
- 2026-12-27, **loop it. 17, e427: D′ root repulsion.**
  - θ = ½, 10⁶ untied pairs: P(deg ≥ 2 at the root ball) = 8.1e−5; per-level ratios 0.17, 0.14 (critical: 1/3; worst-case 0.63).
  - Controls: the constructions reach d = 3..5; D itself has ratio 0.12.
  - Near-double roots are repelled like a generic analytic function; their deep-part contribution is ≈ 2e−4.
  - So the measured deep part (0.01) is degree-1 large-φ′ leaves (the E′ species).
  - Framing: deep part ≤ an untied 2-jet collision probability (derivative-lifted Q_n). VERIFIED numerics; INFERENCE reading.
- 2026-12-27, **loop it. 18 (step back).**
  - T2 + E′ = I41 v2 made g-free. A tie in progress is I41's translation state, and E′ is its death law (excess = v₃(β) − K).
  - B = the defective-return weight. So this is W_D in its cleanest form.
  - New: g-free; θ-free untied part; double roots excluded (I63).
  - Next: exact small-K excess law at ties, by enumeration.
- 2026-12-27, **loop it. 19, e428: exact tie excess at θ = ½.**
  - P(excess ≥ 1 | tie_K, flat_K) = 0, 0.47, 0.025, 0.0095 (K = 2..5). K = 3 is mod-6 folds at Z₁ = ±6.
  - Not super-geometric at K = 5. E′ is weakened to "Σ_{t≥1} η_t small, uniformly".
  - **CORRECTION:** T2's λ ≈ 0.875/0.81 used an unsupported untied cost of 0.5. With measured mod-18/54 costs (0.753) the separate-sup renewal is marginal (λ ≈ 0.97–1.08).
  - Next: joint residue-state DP (adversary on the carry target only, ties weighted by η).
- 2026-12-27, **loop it. 20, e429: CORRECTION to the it.19 correction.**
  - The proper Bellman two-state bound gives λ = U_tot (0.75–0.96) at θ = ½ for any tie sterility η ≤ 0.47. Threshold η* = 0.68–0.81.
  - Controls: no sterility gives 1.16–1.24; the separate-sup variant gives 1.32–1.68.
  - Needed: E′_unif, an average-over-pasts sterility used through the chain rule.
  - Data: η ≤ 0.47 (worst K = 3), ≤ 0.03 for K ≥ 4. T2′ (DRAFT, conditional).
- 2026-12-27, **loop it. 21 (step back).**
  - Intermittency picture: untied digits are "chaotic" (contract at 0.75), tied/folded digits are "laminar" with weight A₂, neutral at θ = ½. Lemma D near ½ means laminar phases are leaky, and s is the distance to −1.
  - Calibration: pointwise sterility from the entry letter gives η ≤ 1 − θ², which closes T2′ only for θ > 0.524. That is worse than the known 0.51365, so going below needs carry equidistribution (E′_unif). INFERENCE.
- 2026-12-27, **loop it. 22.**
  - e428b: pattern-conditional tie sterility at θ = ½ is ≤ 0.15 for K = 4, 5 in all four patterns. The K = 3 prior-fold pattern reaches 0.637, in the low-resolution band.
  - A prior tie lowers continuation. E′_unif is consistent for K ≤ 5.
  - e427 at θ = 0.6: repulsion ratios 0.13, 0.10.
  - Next: pattern-conditional η at K = 6..9 via splitting.
- 2026-12-27, **loop it. 23.**
  - e421e: 3^K P(flat_K) to K = 7 (0.0031, 0.0002 at K = 6, 7); tie excess 0/49 at K = 6, 7.
  - e428 at s = 2: tie excess larger (P(t ≥ 2) = 0.041 at K = 4 vs 2e−5 at s = 1), confirming longer laminar phases near −1. Pattern maxima ≤ 0.48 < η*.
  - Next (it. 24, step back): the s-dependence of sterility, i.e. what the per-shell constant looks like.
- 2026-12-27, **loop it. 24 (step back).**
  - e428 at s = 3: sterility reaches 0.65–0.75 at K = 3–5 (the laminar band ≈ s).
  - e418 per shell at θ = ½: E_s[E_H] = 5.51, 6.98, 8.28 (s = 1, 2, 3). Linear (+1.4 per shell, one plateau level each).
  - T2′ at s = ∞ is §5b's −1 renewal; its excursion part is lossy (0.2 vs exact ~1e−4).
  - Flag: C_s = O(s) uniformly would give a Haar average below θ_c. Check against §5b before claiming anything.
  - Next: exact near-tie chain for shell s (I41 v2 design).
- 2026-12-27, **loop it. 25, e418 s = 4, 5.**
  - E_s[E_H] = 5.5, 7.0, 8.3, 10.0, 11.9 (s = 1..5, θ = ½): a plateau 3^j P ≈ 1.2 for j ≤ s, the same pairs in every shell. So E_H ≈ 3^{min(m, s+1)}, with m a pair statistic critical at ½ (θ = 0.51: plateau ratio 0.95).
  - Tension with the §5b barrier (φ_r → ∞ on (½, 0.50024]) if the plateau were subcritical for every θ > ½. Three candidate resolutions recorded; settle on paper next.
- 2026-12-27, **loop it. 26 (paper).** Tension resolved.
  - Theorem R bounds charge. The per-shell Q constant comes from closing at r₀(s) ≥ s+2, so it is exponential in s although E_s[E_H] is linear.
  - φ_r is a diagonal (s ≈ r) quantity fed by the bump at j = s+1, so it is compatible with fixed-shell f_r → 0.
  - CORRECTION: withdrew §7.12's "Haar average below θ_c" consequence (it conflated the charge and Q constants).
- 2026-12-27, **loop it. 27 (step back).**
  - θ-ledger: with no sterility at all, the E_H root part closes for θ ≳ 0.561 (λ = 1.0038 at 0.56, 0.978 at 0.57).
  - CORRECTION: pointwise sterility is a one-time factor (1 − θ²) per excursion, not per digit. That route closes for θ ≳ 0.545 (not 0.524). Both are above the known 0.51365 / 0.504; below them, E′_unif carries everything.
  - Next: mixing of frozen carries given letter residues.
- 2026-12-27, **loop it. 28, e431: carry mixing at ties (exact).**
  - Control matches e428.
  - Carries are not uniform (I(w; class) = 0.2–0.85 bits), but the heaviest tie classes (smallest sums) are exactly sterile from K = 4 on (P(w = 0) = 0). Other classes are ≤ 3.3× uniform.
  - E′_unif splits into a structural-zero lemma plus a crude bound. Next: the mechanism of the zeros.
- 2026-12-27, **loop it. 29, e431b.**
  - The heavy-class structural zeros are a small-numbers fact: 4 / 24 / 54 entries for S_K = 10 / 11 / 12, mostly ±6/±3 first-letter folds, each with a deterministic nonzero carry. No mechanism to prove.
  - E′_unif = finite enumeration at low K + the pure large-K mixing question.
- 2026-12-27, **loop it. 30 (step back).**
  - Per-shell Lemma D is already known for θ > 0.504 (Theorem A), so the E_H route is new only below that. Adversarial-carry versions are floored by the A₂ tie loop and won't get there.
  - The one averaging mechanism with a proof shape: equidistribution of the Lucas digits of the partial sums S_i above the low-resolution band, conditioned on flatness (a conditioned local limit theorem).
  - Next: test it on splitting survivors.
- 2026-12-27, **loop it. 31, e432.**
  - REFUTED the Lucas-digit equidistribution mechanism: S_K mod 3^{e+1} stays far from uniform (TV 0.35–0.75, K ≤ 80), because the modulus ~K exceeds the spread ~√K.
  - The remaining randomness is the arithmetic of h^S on the ball. E′_unif reads as L²-smoothness of the pair structure in the tied state: a reformulation of W_D, which localizes the difficulty but does not lower it.
- 2026-12-27, **loop it. 32, e433: state-aware Bellman.**
  - λ([1..6]) = A₂ exactly (θ = 0.5..0.56), so the D′ root part closes for every θ > ½ with no conjecture (DRAFT; residue-model relaxation, float λ). Wrong variant: λ = 3.
  - CORRECTIONS: the "0.561 unconditional floor" and "adversarial routes can't be new" (crude sups) are withdrawn; tie sterility (T2′/E′) is only for uniformity at ½, not for fixed θ.
  - The obstacle is the deep part (near-double roots, components [1,2] then [1] at mod 6). State-aware adversarial cost 1.46 (½), 1.07 (0.6), 0.94 (0.65), against an averaged ≈ 0.45 (e427).
  - Open input: CONJ Rep (averaged D′ repulsion).
- 2026-12-27, **loop it. 33 (step back).**
  - CONJ Rep = §5d's transversality lemma (the near-double roots are the near-tied pairs, the union over centres replaces the g-average).
  - The adversarial deep floor is structural: d′₀'s fresh digit reads S mod 6 at any resolution.
  - Net product of the E_H route: per-shell Lemma D ⟸ CONJ Rep alone, g-free, data margin 2–3 at ½. Review overdue (user suspended reviews).
- 2026-12-27, **loop it. 34, e434: exact Collatz–Wielandt certificate for the D′ root part.**
  - λ ≤ 0.99734475 at θ = 0.501, 0.9735229 at 0.51, 0.7501862 at 0.6 (A₂ + ~1e−5).
  - Wrong variants fail: the guessed (1, θ) vector, V ≡ 1, 0.99A₂.
  - The root part of CONJ H is certified below 0.504 in the residue model (DRAFT). The deep part (CONJ Rep) is open, so per-shell Lemma D is not claimed.
  - e427 s = 2: no degree-≥2 nodes in 400k pairs.
- 2026-12-27, **loop it. 35, e435: carry-window (W = 1) deep-part Bellman.**
  - The adversary must commit the old carry digit before the next letters are drawn.
  - Deep product λ[1]·λ[1,2] = 1.231 (½), 1.212 (0.504), 1.015 (0.55), 0.843 (0.6), against 1.46 / 1.24 / 1.07 at W = 0. The control reproduces e433 exactly.
  - Adversarial chain threshold ≈ 0.555 (from 0.62). Next: W = 2.
- 2026-12-27, **loop it. 36, e436: window W = 2 for [1].**
  - λ[1] at ½ is 1.133–1.137 over the six centres mod 27 (W = 0, 1, 2: 1.384, 1.223, 1.137; the check reproduces W = 1).
  - The single-component rate is ≥ 1 in truth (density at 0), so the closing must come from [1,2].
  - Extrapolated product limit ≈ 0.99 at ½ (INFERENCE). [1,2] at W = 2 is about 6e9 operations per iteration, out of reach here.
- 2026-12-27, **loop it. 37 (step back), e437: true jet rates.**
  - Untied [1]: per-digit ratio ≈ 1, R plateau 1.6. Untied [1,2]: ≈ 0.33, against the adversarial 1.007.
  - The carry relaxation hands the adversary one trit per component, which cancels the codimension. It is useless for the deep part.
  - By Parseval, the deep part is the L² mass of the jet law (I63); CONJ Rep is a jet version of the layer/Poisson problem with true rate 1/3.
  - Decision: drop windows, go to a transfer-operator bound on φ_ξ^jet.
- 2026-12-27, **loop it. 38, e438: exact jet L² masses** (backward DP; matches e437).
  - θ = ½, c = 2: untied [1] plateau 1.61 (K = 8); untied [0] 0.60 and creeping; [0,1] "all" converges to 1.04656.
  - Untied [1,2] ratios 0.49, 0.30, 0.23, 0.34, 0.36 (K ≤ 6).
  - Deep-part true cost ≈ 0.35 per level against the adversarial 1.2–1.46. Next: c = 5, θ = 0.504, re-tie decomposition.
- 2026-12-27, **loop it. 39, e438/e437.**
  - Untied [1,2] ratio 0.33–0.37 at c = 2, 5 and θ = ½, 0.504, 0.6: nearly θ-free.
  - [0] creeps even without re-ties, so folds, not ties, feed it.
  - CORRECTION of the I71 mechanism: the fresh digit is S mod 6, which maps to 5 points of (ℤ/3)², so it is effectively 1-dimensional. The second dimension is the carry, which the adversary sets. The deep part needs carry equidistribution (a conditional, averaged, single-trit statement, weaker than the refuted e432).
- 2026-12-27, **loop it. 40 (step back): the E_H line meets §5d.**
  - Root/untied windows ↔ 5d updates 3–5. Deep part / CONJ Rep / I72 ↔ Lemma C + W_D ("ζ pinned", FATAL in the 12-21 review).
  - Control: at c ≡ −1 (mod 3⁹) the fixed-centre [1,2] rate still decays (0.30/0.34/0.285), so e437/e438 measure the unpinned quantity. CORRECTION: "deep cost ≈ 0.35" is withdrawn.
  - Genuinely new and unreviewed: the root part with ties closes for every θ > ½ via the A₂ loop, with no Lemma R → T renewal. Next: check (a) that the A₂ loop survives the R → T fatality.
- 2026-12-27, **loop it. 41.**
  - (a) Root part: a direct sup-over-states certificate, so no R → T reduction; it is uniform in the centre, so the −1 barrier must sit in the deep part.
  - (b) The pinned deep event is the critical value of D′; convergence ⟺ local dimension of the CV law > 1/2 at 0.
  - (c) e427b, 2e6 pairs: deep ratio 0.119 (19 events, ≈ 1/9). Deep pairs are mod-6 near-tied (mean 3.6 vs 1.8 hits) and *less* often exactly tied (78.6% vs 54.8% tie-free). Next: CV digit law on the near-tied layer.
- 2026-12-27, **loop it. 42, e427c (importance sampling, a ≡ b mod 6).**
  - Pinned deep ratios at θ = ½, s = 1: 0.150, 0.152, then 0.028 (6 events). That is two "forced" levels above 1/9 but far below 1/3, then a sharp drop.
  - The control matches the plain runs. Next: s = 2, θ = 0.504, and a dump of the depth-2 survivors.
- 2026-12-27, **loop it. 43 (step back).**
  - s = 2 IS: P(d ≥ 0) = 9.4e−7 (80× below s = 1), ratio 0.064 (few events; a ≡ b mod 6 restriction not verified at s = 2, so this is a lower bound).
  - Verdict: every bound route meets W_D. Next: the survivor DUMP, then consolidate the conditional theorem for review.
- 2026-12-27, **loop it. 44, e427 DUMP.** Depth-2 survivors: first-letter difference exactly 6, then mostly a parallel run with constant offset Z = −6 (an offset-tie lock, A₂-type loop). Not mod-18 near ties (REFUTED). Loop paused at the user's request to try a completely different attack.
- 2026-12-27, **change of approach (user request): pointwise door I74.** e440: a 13-rule string rewriting system simulating Syracuse (binary + carry head). Verified n ≤ 3000, the wrong variant fails, random strategies terminate (n ≤ 1000). Next: literature (Yolcu–Aaronson–Heule), then SAT interpretations.
- 2026-12-27, **plain-language overview written** (as a private doc for the user, not in the repo): what the weeks taught about why the problem is hard (critical point A₂ = 1, pointwise obstacles, the five-direction wall W_D, sibling problems, method lessons, open doors). No new mathematical claims.
- 2026-12-28, **pointwise programme started** (paper/pointwise_plan.md).
  - e441: 3n + d control bench; the cycle census for d = ±1..±17 matches known lists, with the cycle equation and product identity exact.
  - The ±1 cycle asymmetry is classical (Steiner/Eliahou: the approximation side of log₂3), and the size–digit budget is the stopping-time conjecture. Both are restatements.
  - Live: rewriting with the d = −1 control; sum-product.
- 2026-12-28, **rewriting door, prior art read** (pointwise_plan.md §5): Yolcu–Aaronson–Heule's 11-rule system T supersedes our e440/e442 encoding. They prove every one-rule-removed subsystem; the full system is open. New here: the d = −1 twin T₋₁ (t⊳→1⊳), with exact semantics (strings of length ≤ 6) and a genuine loop from 5 (e443). Necessary condition (PROVED, one line): a matrix proof of full T must have [2⊳] ≱ [1⊳]. The remove-one table for T₊₁/T₋₁ is running.
- 2026-12-28, **e443 table**: T₋₁∖{r} loops for r ∈ {f0→0f, f2→1f, t0→1t, t2→2t, ⊲1→⊲ff} and terminates (proved) for the other five except ⊲2→⊲ft (unknown). Necessary condition [2⊳] ≱ [1⊳] in some round (PROVED, one line). The hypothesis that sign-sensitive subsystems need larger matrices is KILLED by YAH Table 5. Rewriting door parked: what is missing is an obstruction theorem for full T. Details in pointwise_plan.md §6.
- 2026-12-29, **conditional theorem consolidated** (paper/conditional_theorem.md, DRAFT).
  - Statement: per-shell Lemma D at a certified θ on (½ + 3.5e−6, 0.50024] ⟸ CONJ Rep (deep part = W_D) + Z (no exact critical zero). Chain: Lemma H, Theorem R, root certificate.
  - e434 run at θ = 0.5002, 0.5001, 0.50005, 0.50001 (all pass) and at 0.5000025, 0.500001 (both fail).
  - **CORRECTION**: the root part does not close for every θ > ½. λ − A₂ ≈ 9.4e−6 is a constant floor of the mod-18 model (wall §7.30, I69).
  - Reviews back on: the note goes to a fresh hostile reviewer.
- 2026-12-29, **audit of two old notes** (paper/old_notes_audit.md, e444, e445).
  - "Theorem XI" (inverse-graph determinant): VERIFIED for n ≤ 300 and PROVED (elementary: Zolotarev plus det(I + partial injection)). But it depends on the residue representative (the wrong variant changes it for 11 of the n < 120), so it has no arithmetic meaning.
  - "Exact spectrum 5/6": the numbers are right but the proof is wrong for r ≥ 2 (m/2 is even). Correct proof: lump to ℤ/2^r, where every column sums to w_e + w_o. So ρ is the sum of the weights, with no Collatz content.
  - Lesson: mod 2^r·3^s the primes decouple.
- 2026-12-29, **hostile review of conditional_theorem.md: GAP** (fresh agent).
  - The chain proves the a.e. L² density version (given Theorem A_r), not sup E_shell Q_n.
  - Z is an independent hypothesis, mis-justified via CV.
  - "Margin 2" is withdrawn: the offset-6 lock weight is unmeasured.
  - Lemma H needed a fix for cosets containing leaves (C ≲ 4.5). Theorem R is superfluous.
  - The root floor is the known θ₁₈.
  - Six CORRECTIONs are in the note's §7. Next: the offset-6 lock loop weight.
- 2026-12-29, **old ideas corrected** (old_notes_audit.md §C, e447).
  - Full inverse Collatz matrix mod n: det formula via the orders of 6 (PROVED, elementary; VERIFIED n ≤ 160). Singular iff ord_n(6) is even (gcd(n, 30) = 1), so it is invertible for density 1/3 of primes (VERIFIED to 10⁶).
  - Inverse Collatz random walk mod p: t_mix ≈ 1.2·log₂ p, Mersenne primes included. Without the shift it never mixes, and the −1 twin is identical. Probably in the Hildebrand / Breuillard–Varjú family: not claimed new.
  - Next: equidistribution mod p of the true constrained predecessor tree.
- 2026-12-29, **e446 lock-weight test, first runs.**
  - The freeze-from-letter-2 shape gives 0 deep events (it is the wrong shape: 0 of the 37 real survivors have Z₂ = −6).
  - The real shape (Z = −6, −5, −6, then frozen) gives P(deep) = 3.6% at t = 0 and 6.3% at t = 1, so the growth is 1.72 per lock letter. At θ = ½ the lock channel costs about 0.57 per letter. Running to t = 8.
- 2026-12-29, **inverse Collatz walk mod p, spectrum** (old_notes_audit.md §C3): |λ₂| = 0.66–0.72 for p ≤ 1499, flat, near the random-digraph value 1/√2. σ₂ = 1 (non-normal). No shift gives no gap. Uniform gap: CONJ. Mod p cannot see the sign of d or the size of n, so this is an averaging tool.
- 2026-12-29, **e446 lock weight (real shape)**: W_t grows ×1.77, ×1.67, then ≈ ×1 per lock letter (t ≤ 8). The lock channel converges at ≈ 1/3 per letter at θ = ½, so the reviewer's A₂κ worry does not materialize for it. The odd-offset control gives 0 deep events.
- 2026-12-29, **e448 cycle sieve** (I76): one divisibility D | c_v gives the cycles of both signs (exact for L ≤ 16). c_v equidistributes mod p | D exactly (ratio 1.0000, L ≥ 48). The sieve bounds are 10²–10²⁴ while the truth is 0: the finite field gives the expected number, never zero.
- 2026-12-29, **duality grind, iteration 1** (paper/duality.md, e449).
  - Bridge lemma B1: cycle ⟺ Syracuse residue = real value (PROVED; 0 violations on 16.8M words; the wrong variant fails 53/53).
  - B3: small residues are depleted on 3n + 1 shapes and enriched on 3n − 1 shapes. Explained by B2: they are the actual 3n − 1 cycle elements (1, 5, 7, 10, 17, …, 136), even on shapes with no exact cycle.
  - The near-cycle count equals the shuffled null.
- 2026-12-29, **duality grind, iteration 2** (duality.md §2, e450, e450b, e450c).
  - Mean-letter axis: μ_c = 1.64179 is where #words = 3^k.
  - Below μ_c the residues are random throws (Q/Q_null = 1.05).
  - Above μ_c the coverage saturates at 2/3, because of the mod-3 obstruction.
  - At μ = 2 the fixed-shape Q grows linearly (+0.057 per level), like Q_n at θ = ½ (+0.467 per level).
  - Four-regime table: cycles and divergence sit below μ_c by 0.057 (0.08 bits per odd step), where no equidistribution method can reach zero.
  - Caught a bug: c ↦ 3c + 2^j is 3-to-1 mod 3^k, which needs add.at.
- 2026-12-29, **duality grind, iteration 3: step back** (duality.md §3, e451).
  - The 2-adic non-descending classes mod 2^L grow like 2^{0.9405 L} at L = 1280, tending to H₂(1/log₂3) = 0.94996 with a ballot correction.
  - The same η = 0.05004 appears on the 3-adic and the D-adic faces (PROVED, one line).
  - Dictionary table of the three lenses: an identity of charts, not a deep duality. The missing input is the sign or tail in every chart.
  - Next: a joint two-chart statistic. The hostile review of §1–2 is pending.
- 2026-12-29, **duality grind, iteration 4** (duality.md §4, e452).
  - Cycle ⟺ the 2-adic chart r_v equals the 3-adic chart m_v. The 2-adic chart reads the prefix, the 3-adic chart the suffix.
  - Their joint χ²/dof falls from 87 at (2, 1) to 4.3 at (8, 4), with φ ≈ 0.02 from the shape. The wrong variant gives 440–630.
  - Transversality bounds (Shmerkin/Wu) give 0.90 > 0, so the naive two-chart statistic is KILLED. Only full-scale Diophantine tools see the wrap-around.
- 2026-12-29: e450d extends μ = 2 fixed-shape Q′ to k = 14. Increments rise to 0.0624 while the ratios fall from 1.032 to 1.028. This favours linear over exponential growth; the "linear" claim stays INFERENCE.
- 2026-12-29, **hostile review of duality.md §1–§2**: HOLDS WITH CAVEATS / WRONG / KNOWN. duality.md §6 has CORRECTIONs 1–8.
  - "Random throws below μ_c" is false: the suffix-tied pair excess grows like 1.38^k near μ = log₂3.
  - "Linear at μ = 2" is unsupported (concave off-diagonal), and "bounded at 2.25" is a rounding sawtooth.
  - B1 needs Ellison/Baker. μ_c, θ_S and η are known (Lagarias–Weiss, θ₁, Terras–Lagarias). The pre-claim grep was not done.
  - Gain: B3′, the backward-tree identity for #{m_v < X}.
  - e449b committed (the shuffled null).
- 2026-12-29, **duality grind, iteration 5** (duality.md §5, e453, e453b).
  - Trace formula N = |D|⁻¹[z^k]Tr((P0 + zP1)^L), exact on 7 shapes (11 for the 17-cycle). The trivial eigenvalue gives the heuristic.
  - The spectrum mod 1631 and 6487 matches random permutations (rms 1.106 / 1.108). The trivial bound fails by 19×, then 47× (L = 13, 16).
  - Negation conjugates the d = ±1 pairs, so the lens is exactly sign-blind. The spectral sieve route is KILLED for cycles.
- 2026-12-29, **duality grind, iteration 6: step back** (duality.md §7).
  - Exact equivalence chain: cycle words ⟷ trace formula mod |D|; small Syracuse residues ⟷ backward tree ⟷ KL ⟷ Tao's law.
  - Blind-spot table for five charts. No chart has both the sign and equidistribution.
  - The finite-field lens is closed as a route to new theorems.
  - Next: does the A₂ tie singularity appear mod p ≠ 3 on fixed shapes?
- 2026-12-29, **duality grind, iteration 7** (duality.md §8, e454).
  - Collision excess: mod 3^k 1.14 → 5.68 (it reproduces the reviewer's numbers); mod prime p ≈ 3^k 0.28–0.80, a deficit.
  - The control mod 2·3^k equals mod 3^k (after fixing the odd-c normalization).
  - The tie singularity is 3-adic only (VERIFIED, k ≤ 13). Next: the mod-p deficit.
- 2026-12-29, **duality grind, iteration 8** (duality.md §9, e455, e455b, e455c). The graph on ℤ/p^m, p ≥ 5.
  - Layers = twisted Cayley graphs.
  - Directed spectrum: the free Brown measure (rms 0.554).
  - Symmetric gap ≈ 1/log₂q (Klawe).
  - The slow mode lives on low-height rationals near −1 and 0. It is sign-sensitive in its eigenvectors only.
- 2026-12-29, **duality grind, iteration 9** (duality.md §10, e456–e457).
  - The slow expansion eigenspace mod q is exactly double, height-localized and q-independent on small rationals (cosines 0.993 / 0.980). It lives on ℤ[1/6] (density 17.3 vs 2.3).
  - The directed-edge eigenvectors are delocalized.
  - CORRECTION to §9: the sign localization was a basis artefact; the density bias is ×1.2.
  - Residue coverage from 1 holds for 3n + 1 (175/175 moduli, depth ≤ 31) and also for 3n − 1 (depth ≤ 32), whose tree misses 5, 7, 17. So it is necessary, not separating.
- 2026-12-29, **duality grind, iteration 10** (duality.md §11, e458–e459b).
  - Mirror symmetry: Fourier character χ(2) = −1, χ(3) = 1 (PROVED mechanism; 45/54 primes).
  - The top-pair degeneracy is not a symmetry (low-height well plus rim copy; unexplained).
  - The ℤ[1/6] box reproduces the mod-q slow modes (cos 0.998) and the eigenvalue. The gap is 0.59/log₂H, which explains the Klawe rate.
  - The sign bias decays with H (1.45 → 1.08).
  - Review pending.
- 2026-12-29, **duality grind, iteration 11** (duality.md §12, e460).
  - Cone-restricted ℤ[1/6] boxes: C− (= 3n − 1) has a higher top eigenvalue, by a shrinking difference (0.019 → 0.009).
  - The 3-cycle is enriched, decaying; the 11-cycle matches the fake control.
  - Short-loop effect only. Provisional KILL.
- 2026-12-29, **hostile review of duality.md §9–§11**: the qualitative picture survives; three quantitative laws break. CORRECTIONs 9–15:
  - The gap is ~1/(log q)^{1+}, not 1/log q (data to q = 2e7, box to H = 2^17).
  - H_eff ≈ 2.3√q is a one-point fit.
  - There is no second mirror mechanism (that is local bipartiteness, error 10^{−0.25 L_odd}).
  - The doublet is explained by −1 ∉ ⟨2,3⟩ (exact) or tunnelling.
  - The cosine test is generic across affine systems.
  - The box sign bias is shape-dependent; mod q it decays as ~29/(log₂q)².
  - Prior art: Cilleruelo / Fiz Pontiveros (Helfgott survey).
  - The finite-field lens is closed.
- 2026-12-30, **holomorphic lens, first unit** (holomorphic.md, e461).
  - Multiplier 3^k/2^L: positive 3n + 1 cycles are attracting, positive 3n − 1 cycles repelling (PROVED, one line).
  - The real critical point beside each integer m sits at distance ≈ 0.101/m for even m.
  - It shadows m's orbit for d = +1 (394/400) and never for d = −1 (0/400).
  - So the Fatou critical-point cost is vacuous: KILL as a lever.
- 2026-12-30, **external PR #1 merged** (contributor aaddbda, merge commit d4de020 on main). It adds sharper Theorem A constants in BetA10c: C = 132635 at θ = 63/125 (was 150000) and C = 3470 at θ = 101/200 (was 3500), plus the neighbour statements (the criterion fails at 132634 and 3469).
  - Audit: e462, exact rationals. C* = 9/(1 − ρ) = 132634.57 and 3469.35, so both new constants are optimal for the criterion.
  - The contributor reports `lake build` plus an axiom audit (standard three axioms).
  - **Our leanchecker replay is pending** (no Lean toolchain in this container). The new theorems stay LEAN-pending until it is run.
- 2026-12-30: **archived the remaining scratch work for the duality / reverse-graph line.**
  - Scripts: e449c (small residues, B3), e449d (B3 edges), e458d (mirror criterion), with data/e458c_1000_1400.txt.
  - Both reviewers' scripts and outputs: experiments/reviews/, behind CORRECTIONs 1–15.
  - Downloads were excluded.
- 2026-12-30, **counting rung** (counting_rung.md, e463, I88).
  - The per-generation inequality Σ_{y ∈ Pred_n(R)} R/y ≥ 3^n P(Syrac_n ≡ R) is VERIFIED for R = 5, n ≤ 12. The atom at 5 is 0.55 → 0.46 for n = 10..12; the least unit atom is 0.053 at n = 12.
  - With El Jaouhari's floor (F), it gives P1: a positive lower logarithmic density for Pred(R), hence a positive upper density. DRAFT; hostile review and prior-art check launched.
  - Prior-art grep of his Lean release: no log-density statement.
- 2026-12-30, **hostile review of P1 (I88).**
  - The deduction holds (exact checks; μ* corrected to 5.28).
  - It is **KNOWN**: El Jaouhari's Zenodo 24143728 (already in our notes: syracuse_tilt.md line 188, ROADMAP.md line 48) claims positive lower natural density, uniformly in a, and contains P1's harmonic argument. CORRECTION written in counting_rung.md.
  - My own failure: I skipped the ROADMAP / LOG grep before calling it new.
  - The real gap he identifies is the fixed-total (microcanonical) atom floor.
- 2026-12-30, **e464, least atom to n = 16** (0.0429). It matches the review's exact values to n = 15.
  - The fits cannot separate a power-law decay from a floor ℓ ∈ [0, 0.036]: the numerics are uninformative for (F) at this depth.
  - Next: the Lean audit of El Jaouhari's conditioned-residue-laws (Zenodo 24143728 Thm C). User OK'd the elan install (done: elan 4.5.0).
- 2026-12-30, **El Jaouhari's uniform linear count built and audited here.**
  - Build: 4112 jobs, PASSED. Only the memory threshold was raised (−M3072 → −M8192, environment).
  - Axioms standard. Our own restatement `OurAudit.positive_density_reach_one` (our own Collatz map, our own count) is derived from it: ∃ c > 0 ∀ X ≥ 1, cX ≤ #{x ≤ X : orbit hits 1}.
  - Module leanchecker passed; `--fresh` replay running.
  - Label: VERIFIED-by-replay, third party, unrefereed.
- 2026-12-30: **statement-weakness review of El Jaouhari's uniform count: FAITHFUL.**
  - Our restatement means what it says. The conditioned floor and the mixing input are proved inside the closure. Only the standard axioms appear (meta-walk of 54,612 constants).
  - `--fresh` leanchecker is still running.
- 2026-12-30: **`leanchecker --fresh` on PaperUniformCountMain PASSED** (787 s).
  - El Jaouhari's positive lower density of integers reaching 1 is now VERIFIED-by-replay in our container: build, axioms, our restatement, FAITHFUL statement review, fresh kernel replay.
  - Third party, unrefereed, c non-effective.
  - Next: a mathematical reading of his Thm B (the conditioned floor), and what it implies for our θ-programme (Lemma D, the per-shell bounds).
- 2026-12-31: **MF(μ) line opened** (counting_rung.md, e466, I89).
  - Integer enumeration gives exact fixed-total atoms at small R at depth ~100+. R = 5: flat along μ = 1.75, 1.85, 2.0, zero at μ = 1.6 (control).
  - Conditional (DRAFT): MF ⟹ high-stopping exponent e(Γ), with Γ up to the Lagarias–Weiss 41.68.
  - Running: Y = 2^27, six targets, μ down to 1.68.
- 2026-12-31, **MF(μ) closed as a known wall.**
  - El Jaouhari's Thm B is central-only because its analytic input is Tao's fine-scale mixing. Off center that becomes Tao at θ = q ≠ ½, which ac_tao_route.md showed fails at the §6 gate collision count. The fixed-total version has the same deficit 3^{n(1 − H₂(1/μ))}.
  - So off-center floors, Tao off ½ and sharp high-stopping exponents are one wall (INFERENCE).
  - Data side kept: e466/e467, small-R exact atoms, no exponential decay at the tested sizes, with a dynamical edge.
  - Next: our own Lean lemma (workstream0: Lemma CE), now that Lean runs in this container.
- 2026-12-31, **PR #1 (BetA10c tightened constants): REPLAY PASSED** (merged into this branch from main).
  - lean_replay with 4 cores: compile 36 s; axioms standard on all 10 theorems; no sorry; leanchecker passed. Theorems: rho_num_504_132635, rho_num_504_gt_132634, thmA_504_132635, thmA_504_inf_132635, ae_504_132635, rho_num_505_3470, rho_num_505_gt_3469, thmA_505_3470, thmA_505_inf_3470, ae_505_3470.
  - Combined with the e462 exact audit (C* = 132634.57, 3469.35), the constants 132635 (θ = 63/125) and 3470 (θ = 101/200) are LEAN.
- 2026-12-31, **BetCEJet: Lemma CE step 1 (offset jet).** Replay PASSED, axioms ⊆ standard; fresh audit pending, so not yet labelled LEAN.
  - `off_jet`: in any commutative ring with ε² = 0, off(c(1−ε), w) = off(c, w) − ε·dZ(c, w).
  - `off_jet_three`: the ZMod 3^m instance with ε = 3^h t, 2h ≥ m, g·c = 1. It also gives c(1 − 3^h t) as the inverse of g(1 + 3^h t).
  - e468 exact audit: 0/2400 failures. Wrong variants fail: 2h = m − 1 (61–160/300), no a-term (132–294/300), sign + (130–292/300).
  - Prior-art grep: EJ repo (slice / derivative / DualNumber / ε²): none. Pratiher: not applicable.
  - Steps 2 (log linearization) and 3 (slice relabelling) are not yet formalized.
- 2026-12-31, **e466 at Y = 2^27, six targets** (data/e466_rays_Y27.txt, 420 s).
  - R = 5, μ = 1.72: A ≈ 0.09–0.11, flat over n = 130–175. μ = 1.68: 0.00–0.04 (noisy, near the dynamical edge). μ = 1.6: 0.
  - R = 23 is much larger (A ≈ 1.0–1.7 at μ = 1.75–1.85). R = 7 is smallest (0.01–0.06).
  - Same finite-size caveat as the CORRECTION in counting_rung.md: VERIFIED (data), with no limit claim.
- 2026-12-31, **BetCELog: Lemma CE step 2 (discrete-log linearity).** Replay PASSED, axioms ⊆ standard; fresh audit pending.
  - `four_pow_lin`: 4^{3^h j} = 1 + 3^{h+1}u j in ZMod 3^n for n ≤ 2h + 2.
  - `dlog_lin`: if v u ≡ 1 mod 3^{n−h−1}, then 4^{3^h v y} = 1 + 3^{h+1}y.
  - e469: exact for h ≤ 4. n = 2h + 3 fails at every h (the bound is sharp). The v = 1 variant fails whenever u ≢ 1 mod 3^{n−h−1}.
  - Prior-art grep: none (EJ has no dual-number / log-linearization lemma).
  - Remaining for full Lemma CE in Lean: the assembly L_t = L_0 − 3^h t ζ through the law (`syrg` / `kap`), and the slice relabelling.
  - Reminder (review 2026-12-21): CE restates the unnormalized class energy; it does not reduce (P).
- 2026-12-31, **BetCEJet audit: HOLDS WITH CAVEATS** (fresh agent; independent sympy and Lean scratch checks; `decide` instances: a true one, plus failing wrong variants m = 2h+1 and sign +).
  - Caveats: finite words only; the closed forms were comments; step 1 only, not "Lemma CE".
  - Addressed by **BetCESerg** (replay PASSED, standard axioms):
    - `inv_shift`: (g(1+3^h t))⁻¹ = g⁻¹(1 − 3^h t) in ZMod 3^m, m ≤ 2h, 3 ∤ g;
    - `serg_jet`: serg(g(1+3^h t)) = serg g − 3^h t·zerg g, with zerg = Σ 3^i S_i g^{−S_i}, on the law's own offset `BetWords.serg` (the one `lawInf` uses).
  - e468 addendum: 0/2400 failures. The wrong variant a_i in place of S_i fails 118–267/300 for m ≥ 4; it passes for m ≤ 3 because there only i = 0 survives mod 3^m.
  - Label: BetCEJet is **LEAN**. BetCELog and BetCESerg await one fresh audit.
- 2026-12-31, **e470 control:** exact fixed-total DP = e466 enumeration, 42/42 entries at n = 8. The dynamical edge is 3-adic: a uniform-in-r MF(μ) fails for small r near the edge (counting_rung.md).
- 2026-12-31, **Review of "MF(μ) = Tao off ½ = sharp counts, one wall": HOLDS WITH CAVEATS.**
  - CORRECTION: the input is total-retaining joint mixing (his packing (34) and block counting; the Lean release uses a §6-style gate), not Prop 1.14 itself. Every route carries the deficit 3^{n(1−h₂(q))}.
  - It is a method barrier, not an impossibility. The rates are tiny at the tested slopes. μ_c ↔ q = θ₁ (repair (R-b)).
  - Line stays closed. Details in counting_rung.md.
- 2026-12-31, **BetCELog + BetCESerg audit: HOLDS WITH CAVEATS** (fresh agent, own exact checks and Lean `decide` instances).
  - Wrong variants fail, and both moduli are sharp: m = 2h+1; zerg without S_i; sign +; n = 2h+3; v inverse only mod 3^{n−h−2}.
  - The chain step 1 + step 2 ⇒ L_t ≡ L₀ − 3^h tζ was re-derived exactly. 0 failures where 2h ≥ n−1, failures where 2h < n−1.
  - Caveats:
    - (a) The assembled CE statement (lift to 1+3Y, dlog additivity, ζ, the link to `iota`) and step 3 are not in Lean.
    - (b) The docstring pointed at off_jet_three; it now points at serg_jet.
    - (c) Pointwise statements only; the measure-level corollary is not stated.
  - Labels: **BetCEJet, BetCESerg, BetCELog are LEAN** (steps 1 and 2). Lemma CE as a whole stays PROVED (paper).
- 2026-12-31, **Prop T (PROVED paper, review pending): gated/fixed-total L² energy grows exponentially for every μ < 2.**
  - Shared-prefix tie bound Q^fix ≥ 3^j Σ_prefix w². Exponent slope ln A₂(1 − 1/μ) > 0 iff μ < 2.
  - e472: +0.036/letter at μ = 1.75; 0 at μ = 2. e471: exact Q^fix for n ≤ 11, with LB ≤ Q^fix checked.
  - So repair (R-b) of Tao's route is impossible off ½ on the high-stopping side, even at the gate. CORRECTS the review's "(R-b) works by counting for q > θ₁". Off-center floors need non-L² methods.
  - New idea I90.
- 2026-12-31, **CORRECTION to the Prop T entry above: REDISCOVERY + consequence withdrawn.**
  - Prop T = gc_attack_A Lemma 1.1 (2026-12-19).
  - The prefix-gated repair GC_G evades it (dominant prefixes are large deviations, letter mean 4/3). The obstruction is again the open OD bound.
  - Withdrawn: "L² route dead for μ < 2" and "(R-b) impossible".
  - Process failure: I skipped the LOG grep before calling the result new, for the third time today. From now on, grep LOG/ideas for the key objects (here: "prefix Cauchy", "GC(", "gate") **before** writing any claim of newness.
- 2026-12-31, **OD at off-center slopes ρ = 1.65–1.85** (needed by the MF(μ) line, which reduces to GC_G/OD).
  - E_OD = 0.42–0.54 at n = 12–14: below the random model and rising slowly, like ρ ≥ 1.9. VERIFIED (exact).
  - But N/3^n < 1 at every feasible n, so this is the injective regime, not OD's relevant one. Untestable by exact DP (gc_attack_A addendum).
  - Next: no further numerics on this line. Look for a Lean target among the banked paper results (CLAUDE: Haar packaging, sup Q_n < ∞ ⇒ L² density).
- 2026-12-31, **Haar packaging, in progress.**
  - `BetDigitAE` compiles (Mathlib only): uniform digit measure μ3 = infinitePi of uniform on Fin 3; cylinder mass 3^{−k}; generic lemma `ae_bddAbove_of_markov` (prefix-dependent, monotone, uniform Markov count ⇒ a.e. bounded).
  - `BetHaar502` (WIP, not yet compiled, not in lakefile roots) instantiates it with BetArInf.ae_502, QgInf_mono and QgInf_mod. Target: for Haar-a.e. g ≡ 5, 14, 23 mod 27, sup_n Q_n(g) < ∞ at θ = 251/500. Waiting on the BetArInf certificate build.
- 2026-12-31, **BetHaar502: Haar-a.e. packaging of Theorem A_r at θ = 251/500.** Replay PASSED (BetDigitAE and BetHaar502, standard axioms, leanchecker); fresh audit pending.
  - `haar_ae_502`: for μ3-a.e. digit sequence ω (uniform digit measure = Haar on the coset g ≡ g₀ mod 27, g₀ ∈ {5, 14, 23}), N ↦ Q_{N+3}(g₀ + 27·Σ ω_i 3^i) is bounded. With QgInf_mono, sup_n Q_n(g) < ∞ for Haar-a.e. g in those cosets.
  - Proof: ae_502 (finite Markov bound) + injective digit parametrization + monotone union + T → ∞.
  - e473: the parametrization is a bijection onto C(N+3, g₀), and Gr_succ_mod holds exactly; the wrong base-2 variant fails.
  - Not formalized: ℤ₃ ≅ digit space, and sup Q_n < ∞ ⇒ L² density.
  - Prior-art grep (EJ repo: infinitePi, Haar, digit measure): to do before labelling.
- 2026-12-31, **BetHaar502 audit: HOLDS WITH CAVEATS.**
  - Faithful and not vacuous.
  - Caveats: (i) the digit-space ↔ ℤ₃ Haar identification is not formalized; (ii) levels below 3 are not in the statement; (iii) it is stated per coset mod 27.
- 2026-12-31, **BetHaarZ3: all three caveats removed. Replay PASSED, standard axioms.**
  - `haar3` = normalized additive Haar on ℤ₃ (Mathlib `addHaarMeasure ⊤`, Borel). `haar3_cyl`: each residue class mod 3^n (a closed ball) has mass 3^{−n}.
  - `Qx n x := QgInf (x mod 3^n) (Pgeo 251/500) n`; `Qx_succ`: monotone for x ≡ 2 mod 3.
  - **`haar_ae_502_Z3`**: for haar3-a.e. x ∈ ℤ₃ with x ≡ g₀ mod 27 (g₀ ∈ {5, 14, 23}), n ↦ Q_n(x) is bounded above, at all levels.
  - **`haar_ae_502_mod9`**: the same for the whole coset x ≡ 5 mod 9.
  - Label: LEAN once the fresh audit is in.
  - Prior art: El Jaouhari's repo has the same Haar construction (HaarReference.lean, additiveHaar + cylinders). Ours is written independently on our Mathlib, and his repo has no Theorem A_r analogue.
  - Remaining for the a.e. L² density statement:
    - the law of Y_g as a measure on ℤ₃;
    - lawInf total mass 1 at θ = 251/500 (proved only at 3/5);
    - sup Q_n < ∞ ⇒ L² density (an L²-bounded martingale).
  - Mathematically, only one third of the minus half is covered at 251/500. The θ = 0.501 whole-minus-half result is not in Lean.
- 2026-12-31, **BetMassGeo**: `lawInf_mass_geo`, the infinite-letter law has mass 1 mod 3^n for every 0 ≤ θ < 1 and 3 ∤ g. It generalizes `BetKinf.lawInf_mass` (θ = 3/5 only); the instance `lawInf_mass_502` gives non-vacuity for the 251/500 statements. Replay PASSED. A direct port of an audited proof with θ generalized; the statement is the obvious mass identity. LEAN.
- 2026-12-31, **BetHaarZ3 audit: HOLDS WITH CAVEATS (minor). Label: LEAN.**
  - Checked:
    - Mathlib has no competing MeasurableSpace instance on ℤ_[3], and a.e. depends only on the measure. Scratch proof: every invariant Borel probability on ℤ₃ equals haar3.
    - Qx is Q_n at g = x for units, with an exact fractions check.
    - The coset has mass 1/27 (Lean scratch).
    - Wrong variant "bounded for every x" is false at x = −1: Q_n(−1) = (3(1+θ²)/(1+θ)²)^n, matched exactly for n ≤ 7. So "a.e." carries content.
  - Docstring name fixed (Qx_mono → Qx_succ).
  - Caveats:
    - The law of Y_x is not constructed as a measure on ℤ₃; Q_n is residue-wise via QgInf.
    - Coverage is x ≡ 5 mod 9 only (1/9 of ℤ₃, a third of the minus half) at the single θ = 251/500.
    - CLAUDE.md's EJ path `sources/eljaouhari_audit/repo` is absent on this box; the clone is at `sources/eljaouhari_repo/repo`.
  - **Status change:** CLAUDE.md §5's "Not in Lean: Haar packaging" is now done for Theorem A_r at 251/500 (BetHaarZ3). Still open: sup Q_n < ∞ ⇒ L² density.
- 2026-12-31, **BetLawZ3: step 1a of the L²-density plan.** Replay PASSED, standard axioms.
  - Φ_c(ω) = Σ 3^i c^{S_i(ω)} on letter space ℕ^ℕ.
  - `summable_term`: non-archimedean summability in ℤ₃.
  - `toZModPow_Phi`: Φ_c mod 3^n is the finite level-n offset.
  - `measurable_Phi`: product σ-algebra to Borel, as a pointwise limit of finite-coordinate maps.
  - e474: 0/2000 failures; the wrong variant (partial sums off by one) fails 1756/2000.
  - Prior-art grep: EJ builds his g = 2 limit law by compactness (SyracuseLimit.lean), not by push-forward. No overlap.
  - Next, step 1b: geometric product measure on ℕ^ℕ; μ_x := map Φ_{x⁻¹}; cylinder masses = BetKinf.lawInf (via serg with the ZMod inverse).
- 2026-12-31, **BetLawMeas: step 1b of the L²-density plan. The law of Y_g is now a probability measure on ℤ₃.** Replay PASSED, standard axioms.
  - Construction: ν = geometric letters on ℕ (`nu_univ`: mass 1 for 0 ≤ θ < 1); M = `Measure.infinitePi` (i.i.d.); `law θ c = map Φ_c M` (`law_isProb`).
  - `law_cyl`: if c ≡ g⁻¹ mod 3^n, then law θ c {y ≡ x mod 3^n} = lawInf g (Pgeo θ) n x.
  - `inv3`, `toZModPow_inv3`: the 3-adic inverse of g with 3 ∤ g. `law_inv3_cyl`: the same identity for law θ (inv3 g).
  - So Q_n(g) (`QgInf`) is the level-n L² energy of an actual measure on ℤ₃.
  - Audit e475 (n = 3, g = 5, θ = 251/500): exact mass 1.000000000. Monte Carlo of the 3-adic series vs lawInf: max 6e−4 (noise 2e−3). Wrong variant c = g: 0.17.
  - Fresh-agent audit: pending.
  - Next: step 3, level densities f_n in L²(haar3) with ‖f_m − f_n‖² = Q_m − Q_n.
- 2026-12-31, **BetLawMeas audit: HOLDS WITH CAVEATS.**
  - Verified: exponents match Y_g; the product measure is i.i.d. with letters ≥ 1 a.s.; the Fact pattern is not vacuous (instantiated at θ = ½, g = 2); inv3's junk value never enters a claim; the borel instance agrees with BetHaarZ3's.
  - Caveats:
    - (a) "Q_n is the energy of an actual measure" was not a stated lemma. It is now `BetACZ3.E_law`, for 3-adic units x.
    - (b) e475 was floats plus Monte Carlo, not exact. Replaced by e476 (exact `fractions`): mass 1 exactly for g ∈ {2, 5, 8, 11}, n ≤ 3; Q_1 = 3(1+θ²)/(1+θ)² exactly; at g = 8 ≡ −1 mod 9, Q_2 = Q_1² (the −1 barrier).
    - (c) Stale docstring in BetLawZ3: fixed.
  - Label: LEAN.
- 2026-12-31, **BetACZ3: Haar-a.e. absolute continuity of the law of Y_x at θ = 251/500 on x ≡ 5 mod 9.** Replay PASSED, standard axioms.
  - Definition: E_n(μ) = 3^n Σ_r μ(class r)², for any finite Borel μ on ℤ₃.
  - `sq_le_of_cyl_union`: μ(U)² ≤ E_n(μ)·haar(U) for a union U of level-n classes (Cauchy–Schwarz).
  - `sq_le_open`: if sup E_n ≤ C, then μ(O)² ≤ C·haar(O) for every open O (increasing union of the classes inside O).
  - `ac_of_E_bdd`: sup_n E_n(μ) < ∞ ⇒ μ ≪ haar3 (outer regularity). In fact μ(A)² ≤ C·haar(A) for every A.
  - `E_law`: E_n(law θ x⁻¹) = Q_n(x) for units x.
  - **`ae_ac_502`**: for haar3-a.e. x ≡ 5 mod 9, law(251/500, x⁻¹) ≪ haar3. The input is BetHaarZ3.haar_ae_502_mod9, i.e. Theorem A_r's certificate.
  - e476 (exact): sq_le_of_cyl_union fails 0/3280; the wrong variant without the energy factor fails 492/3280.
  - Scope:
    - Absolute continuity, not yet L² of the density. The bound μ(A)² ≤ C·haar(A) is weaker than ‖f‖₂² ≤ C; L² needs the martingale or duality step.
    - Only x ≡ 5 mod 9 (1/9 of ℤ₃) at one θ.
    - Nothing here bears on Lemma D's θ → ½ regime.
  - Fresh-agent audit: pending.
- 2026-12-31, **BetACZ3 audit: HOLDS WITH CAVEATS. Label: LEAN.**
  - Checked:
    - `≪` is Mathlib's AbsolutelyContinuous, with the same borel σ-algebra on both sides. Not trivial: δ₀ is not ≪ haar3, and haar3(cyl 2 5) = 1/9.
    - c = x⁻¹ is right.
    - E_law's reindexing is faithful.
    - The certificate is the only source of the bound.
    - "For every x" is false. At x = −1 the law is supported on 2^n of the 3^n classes, exactly, for n ≤ 8: a singular Cantor law. At x = 1 it is a Dirac mass, and on the non-units it is a Dirac mass.
  - **CORRECTION** (to the BetACZ3 entry above): "In fact μ(A)² ≤ C·haar(A) for every A" is a paper remark (same outer-regularity argument), not a Lean lemma. Also, E_law is stated at θ = 251/500 only, because `Qx` fixes θ; the docstring is fixed.
- 2026-12-31, **BetL2Z3: the L² density theorem. Steps 3–5 of the plan are done; replay PASSED, standard axioms.**
  - `F n`, `filt`, `iSup_F`: the residue filtration on ℤ₃ generates the Borel σ-algebra.
  - `avg μ n x = 3^n μ(class of x)`; `condExp_rnDeriv`: avg μ n = E[dμ/dhaar | F n] a.e.
  - `lintegral_avg_sq`: ∫ avg² = E_n(μ).
  - `memLp_two_of_E_bdd`: μ ≪ haar3 finite and sup E_n ≤ C ⇒ dμ/dhaar ∈ L² (Mathlib's Lévy upward theorem, then Fatou).
  - **`ae_L2_502`**: for haar3-a.e. x ≡ 5 mod 9, the law of Y_x at θ = 251/500 equals haar3.withDensity ρ with ρ ∈ L²(haar3).
  - This closes the CLAUDE.md §5 gap "Not in Lean: sup Q_n < ∞ ⇒ L² density", for this coset and θ. It is the first Lean statement of the form "Y_x has an L² density for a.e. x" at some θ > ½. Scope: 1/9 of ℤ₃, single θ = 251/500, input = Theorem A_r's certificate. It says nothing about θ → ½ or about Lemma D in general.
  - Prior-art grep: EJ's HaarDensityLimit proves an L¹ Cauchy density limit for the g = 2 law under his mixing hypothesis. That is a different statement and a different route; nothing is imported.
  - Fresh-agent audit: pending.
- 2026-12-31, **BetHaar35: θ = 3/5, L² density for Haar-a.e. x on the whole minus half x ≡ 2 mod 3.** Replay PASSED, standard axioms.
  - `Qt θ n x` = Q_n at a 3-adic parameter; `Qt_succ` gives monotonicity.
  - `E_law_gen`: E_n(law θ x⁻¹) = Q_n(x) for every θ ∈ [0, 1) and every unit x. This generalizes BetACZ3.E_law.
  - `haar_ae_35`: for a.e. x ≡ 2 mod 3, sup_n Q_n(x) < ∞. Input: BetAE.ae_finite (Theorem A at 3/5, constant 310).
  - **`ae_L2_35`**: for haar3-a.e. x ≡ 2 mod 3, the law of Y_x at θ = 3/5 is haar3.withDensity ρ with ρ ∈ L².
  - Scope: θ = 3/5 is far from the threshold ½ (it is above the elementary bound 0.51365 too). This packages the old Theorem A (2026-12) into its measure-theoretic meaning; it is not new mathematics. The new content in Lean is the chain law → energy → L² density. Nothing on θ → ½.
  - Fresh-agent audit: not separately run. The chain is a copy of the audited BetHaarZ3/BetACZ3/BetL2Z3 chain with θ generalized; the BetL2Z3 audit is pending and covers the shared lemmas. Label: LEAN, pending that audit.
- 2026-12-31, **BetL2Z3 audit: HOLDS WITH CAVEATS. Label: LEAN.**
  - Checked:
    - Headline semantics: withDensity(rnDeriv) = law, with no ⊤ loophole (scratch, `rnDeriv_lt_top`). The withDensity conjunct is essential, since MemLp alone holds trivially for δ₀.
    - F n = σ(x mod 3^n) (⊤ passed explicitly), and condExp is taken under haar3 onto F n.
    - Non-vacuity: δ₀ has E_n = 3^n. At x = −1 the law is a singular Cantor law with E_n = 1.665^n, exactly. The theorem's hypothesis separates L² from L¹: f = c·3^{k/2} on {v₃ = k} is in L¹ but not L², and has E_n → ∞.
  - **CORRECTION** (to the BetL2Z3 entry above), three points:
    - (a) EJ's L¹ density limit (`exists_densityL1_limit`) is unconditional, using his formalized mixing estimate (no axioms). It is not "under his mixing hypothesis".
    - (b) Omitted prior art: EJ proves, at g = 2, θ = ½, that the density is in L^q iff q < 2 (`unitDensityFunction_memLp_iff`, `model_not_memLp_two`). That is the opposite regime, consistent with our EHead. EJ has no θ-family and no positive L² result.
    - (c) "First Lean statement … for a.e. x" should read "for a.e. x ≡ 5 mod 9". It holds as checked against this repo and EJ's repo only. Also, `memLp_two_of_E_bdd` is general: every finite μ on ℤ₃ with sup E_n < ∞ has an L² density (its ≪ hypothesis is redundant).
- 2026-12-31, **BetHaar35 generalized: `haar_ae_gen`, `ae_L2_gen`.** For any θ ∈ [0, 1) at which Theorem A holds (coset average of Q_n ≤ B), for haar3-a.e. x ≡ 2 mod 3 the law of Y_x has an L² density.
  - Instances: **`ae_L2_35`** (θ = 3/5) and **`ae_L2_101`** (θ = 101/200 = 0.505, input BetA10bInf, constant 3500). Replay PASSED, standard axioms.
  - So at θ = 0.505 the whole minus half x ≡ 2 mod 3 is LEAN. That is below the elementary 0.51365 and above the method limit θ* = 0.503973; it was PROVED (paper) via monotone convergence before.
  - The θ = 0.501 whole-minus-half result remains PROVED (paper, computer-assisted, e384), not LEAN.
  - Nothing on θ → ½; the −1 barrier stays.
- 2026-12-31, **Scoping: θ = 0.501 in Lean is out of reach of kernel decide.** e384's certificate needs exact rationals at depth 7 (3^14 states, denominators 1000^30) and depth-9 leaves (3^18 states); BetArCertK at depth 6 already takes 11 min. Stays PROVED (paper, computer-assisted).
- 2026-12-31, **BetSingM1: the −1 barrier at the level of measures.** Replay PASSED, standard axioms.
  - **`law_m1_singular`**: for every θ ∈ [0, 1), law θ (−1) ⟂ₘ haar3.
  - Why: Y_{−1} = Σ 3^i (−1)^{S_i} uses only ±1 digits, so it is carried by K = ⋂_n {y mod 3^n ∈ D_n}, where #D_n ≤ 2^n (`card_D`, `res_Phi_mem`) and haar(K) ≤ (2/3)^n → 0 (`haar_K`). Also `invZ_neg_one`.
  - So the a.e. qualifier in ae_L2_gen / ae_L2_502 cannot be dropped: x = −1 is an exception at every θ.
  - e477 (exact):
    - #D_n = 2^n for n ≤ 10, and supp(Y_{−1} mod 3^n) = D_n for n ≤ 6.
    - Wrong variant x = 2: the support has 2·3^{n−1} > 2^n classes for n ≥ 2.
  - Prior-art grep: EJ has only the pure-type dichotomy at g = 2 (PaperStatements); nothing at −1. The paper statement "Q_n(−1) = (5/3)Q_{n−1}" (CLAUDE.md §5 barrier) is about energies; this is the singular-law form, which is stronger than energy blow-up.
  - Fresh-agent audit: pending.
- 2026-12-31, **BetSingM1 audit: HOLDS WITH CAVEATS. Label: LEAN.**
  - Checked: ⟂ₘ is Mathlib's notion, with matching borel σ-algebras; it is not trivial (both measures are probabilities, so μ ⟂ₘ μ fails); law θ (−1) = law of Y at x = −1 (invZ_neg_one).
  - Added: **`no_density`**: law θ (invZ (−1)) ≠ haar3.withDensity f for every f. Replay PASSED.
  - **CORRECTION** (to the BetSingM1 entry above), three points:
    - (a) "The a.e. qualifier in ae_L2_gen / ae_L2_502 cannot be dropped" holds for ae_L2_gen / ae_L2_35 / ae_L2_101 (domain x ≡ 2 mod 3) only. ae_L2_502's domain x ≡ 5 mod 9 excludes −1 ≡ 8 mod 9. Whether ae_L2_502 has exceptions inside its coset is not established (at most INFERENCE). Docstring fixed.
    - (b) The energy barrier is LEAN, not only paper: `BetBarrier.QgInf_barrier` gives the one-step identity Q_{n+1} = 3ρ₀·Q_n on g ≡ −1 mod 3^{n+1}, for all θ.
    - (c) Prior art in our own repo: BetBarrier and `BetJet.parity_law_neg_one` (the ±1 parity fact). The new content is the measure-level packaging; the mathematics is elementary.
  - Singular ⇒ unbounded E_n holds on paper via the contrapositive of memLp_two_of_E_bdd.
- 2026-12-31, **BetBarrierIter: the −1 barrier iterated.** BetBarrier's docstring had this as INFERENCE; it is now LEAN. Replay PASSED, standard axioms.
  - `Q_zero`: Q_0 = 1.
  - **`Q_iter`**: if g ≡ 2 mod 3 and g² ≡ 1 mod 3^s, then Q_n(g) = (3ρ₀)^n exactly for every n ≤ s, at every θ ∈ [0, 1).
  - `three_rho_ge`: 3ρ₀ ≥ 3/2.
  - `Q_unbounded_in_g`: for every n ≥ 1, g = 3^n − 1 has Q_n(g) ≥ (3/2)^n. So no g-uniform bound on Q_n exists at any θ; this is the formal form of "no argument uniform in g reaches ½" (CLAUDE.md §5).
  - e478 (exact fractions, θ ∈ {251/500, ½}): Q_n = λ^n for g = 8 (n ≤ 2) and g = 26 (n ≤ 3). Wrong variant g = 8, n = 3 = s+1: Q_3 = 3.5557 ≠ λ³ = 4.6149.
  - Prior-art grep: no iterate elsewhere in our Lean; EJ has nothing at −1.
  - Scope: elementary given BetBarrier. Fresh-agent audit: skipped as low risk (an induction on an audited one-step identity, with exact checks); flagged here.
- 2026-12-31, **Lean scoping at θ = 251/500 beyond g ≡ 5 mod 9 (e479, e480). VERIFIED (float64; e479 matches the GPU dump to 7e−16).**
  - **Fine charge f_r (e348 statistic, CPU port e479):**
    - The whole minus half closes by depth 5, with 7 leaves: 2 and 5 mod 9; 8 and 17 mod 27; 26, 53 and 80 mod 81.
    - Worst margin 3.9e−4, at 80 mod 81 (the −1 class). Consistent with e348 at 0.501 (depth 9).
  - **Coarse charge f′_r (the one the Lean chain BetArAvg/BetArCertK uses, e349's fprime):** f′ is constant on each triple of children.
    - 5 mod 9 closes at depth 4 (the existing Lean certificate).
    - **2 mod 9 closes at depth 5**: three classes mod 27, margins 1.46e−3, 4.03e−3, 4.28e−3.
    - **8 mod 9 does not close cheaply.**
      - Leaves at depth 5 (8 mod 27, margin 4.2e−4) and depth 6.
      - The −1 chain (80, 242, 728, …) stays open: f′ = 0.01233, 0.00986, 0.00822, 0.00692 at r = 4..7, about ×0.84 per level against 0.00533 needed.
      - It is projected to close at r ≈ 9 (INFERENCE).
    - So near −1 the coarse charge costs about 4 levels, not 1 (e349's "about one level" holds away from −1 only).
  - **Consequences for Lean:**
    - (a) 2 mod 9 at 251/500 is feasible in principle: an A_5 copy of BetArCertK, with K1 over [0,20]^5 ≈ 4.1M kernel evaluations (A_4 had 0.19M and took about 11 min). That would cover 2/9 of ℤ₃.
    - (b) The −1 chain needs coarse depth ≈ 9 (21^9 blocks), which is infeasible. Covering the whole minus half at θ < θ* in Lean needs the fine charge, i.e. 3-adic log coordinates in Lean (outline §5b's DQ_r). That is a different, bigger project.
- 2026-12-31, **Coarse A_5 kernel certificate for g ≡ 2 mod 9 at 251/500: prohibitive as designed (timing, not attempted).**
  - Measured on BetArCertK (A_4), net of import: K1 chunk (9261 sig evaluations) ≈ 5 s; K3 chunk (9 states × 21³) ≈ 5 s; K4 (TOTN) ≈ 54 s.
  - A_5 needs:
    - 9 cosets mod 81;
    - ≥ 22 letters (tail 243·10·θ^K ≲ 7e−4 against margin 1.46e−3);
    - K1 ≈ 5M sig evaluations per coset, about 45 min each, about 7 h total;
    - K3 naive ≈ 2187 · 22⁴ ≈ 5e8 per coset, which is days;
    - K4 ≈ 8 min per coset.
  - Feasible only after a redesign: bucket tables built recursively from the 3-block table (L₄(ψ(x, s)) += pt x · L₃(s)), with a new real-side fibring lemma in BetArCert. Parked; recorded in workstream0.
  - Fallback this session: Lemma CE assembly.
- 2026-12-31, **BetCEAff: Lemma CE steps 1+2 assembled.** Replay PASSED, standard axioms.
  - **`ce_log_affine`**: in ZMod 3^n with n ≤ 2h, if 4^{e₀} = W(g) = 1 + 3Y_g, then 4^{e₀ + 3^h·v·y} = W(g(1+3^h t)), where y = −tZW(g)⁻¹ and v·u ≡ 1 with 4^{3^h} = 1 + 3^{h+1}u. So the discrete log moves by a linear amount along the class.
  - Also `unit_one_add_three` and `W_shift` (W_t = W₀(1 + 3^{h+1}y)).
  - e481 (exact integers, 300 random cases per (n, h)): 0 failures for n ≤ 2h, n ≤ 8.
  - Paper boundary n = 2h+1: also 0 failures. Lean is one level short of the sharp 2h ≥ n−1, as the docstring states.
  - Wrong variant n = 2h+2: fails 64/300 and 70/300.
  - Prior-art grep: our own BetCEJet/BetCELog/BetCESerg are the steps; nothing in EJ.
  - Step 3 (Fourier-slice relabelling) is not done. Per the 2026-12-21 review, CE is a relabelling that does not reduce (P), so step 3 is deprioritized.
  - Fresh-agent audit: skipped (an assembly of audited steps, with an exact check and a failing variant); flagged.
- 2026-12-31, **e366/e482: closing offset per shell below θ_c, first data (θ = 0.5002, 1 − A₂ = 5.333e−4).** This tests the open CONJ of 2026-12-22, f_{s+j} ≤ K_j λ^s with K_j geometric in j, i.e. a closing offset C(s) linear in s. That would give a.e. L² density on the minus half below θ_c, given Theorem A_r, via a countable union of closing cosets (finite depth per shell, unbounded overall).
  - Method: e366 exact window chain, u-mean over the units u mod 3^{j−1}.
  - j = 2: f = 1.1366e−3, 6.519e−4, 5.7506e−4 at s = 10, 20, 40. This reproduces LOG 2026-12-22 exactly (control).
  - j = 3: f = 5.815e−4, 3.125e−4, 2.698e−4. The ratio to j = 2 is 0.512, 0.479, 0.469, falling slowly in s. So the u-mean at j = 3 closes at s = 20 and 40.
  - The per-shell growth at fixed j is the renewal rate 1.000111 (LOG 2026-12-22). If the ratio per extra digit stays ≈ ½, then C(s) ≈ 3 + 1.6e−4·s (INFERENCE from two j values).
  - VERIFIED (lower bounds: the truncation only drops paths, so f may be slightly larger).
  - Caveats:
    - The closing test is per coset (u-max), not the mean; the per-u run is in flight.
    - Two j values do not establish geometric decay; j = 4 is in flight.
    - The window formula needs j ≤ s, so shallow shells need e348 tables.
    - The renewal rate ×1.000111 per shell is an n = 300–400 number. A per-shell offset growth that is truly linear is still a CONJ needing proof: the uniformity of K_j decay in s is exactly W_D-type content (outline §5d). Not a claim.
  - *Update (e482):* the per-coset values at j = 3, s = 20 are 3.312, 3.062, 2.943, 2.998, 3.068, 3.369 (e−4) for u = 1, 2, 4, 5, 7, 8. The max is 3.369e−4 (1.08 × the mean), so **every coset of shell 20 closes at depth 23**. The truncation check Dm = 60 → 30 changes f by < 1e−4 relative (j = 2, 3). j = 4 (Dm = 30) is in flight.
  - **Prior-art grep (outline §5b, the shell table): the ×½ per digit is the known shell law, not new.**
    - outline §5b (2026-12-20) states f_r(B ⊂ shell s) ≈ D_s·2^{−(r−s−1)} for s+1 ≤ r ≤ 2s+1 and ×⅓ beyond, plus the consequence "Lemma D′ with closing depth s + C(θ)". Its two named gaps are (i) a proof of the shell decay and (ii) cosets above the mean.
    - Line 520 already says the a.e. theorem on (½, θ_c] must come from per-shell D′ with growing depth.
    - So today's content is narrower:
      - (a) the shell law persists in deep shells below θ_c (s = 20, 40 at θ = 0.5002), where D_s no longer decreases (×0.84 per shell in the §5b table) but turns into the renewal growth ×1.000111. The window 2s+1 leaves s halvings, so this growth costs only C(s) ≈ 1.6e−4·s extra (INFERENCE);
      - (b) gap (ii) numerically at one deep shell (u-max = 1.08 × mean at s = 20, j = 3);
      - (c) e348 at 0.5002: shells 1–3 close by depth 9; shells 4–7 leave 23 open cosets at depth 9 (offsets 3–5).
    - The proof gap (i) is untouched. Label: VERIFIED data, restatement of §5b's route.
  - *Update (e482, j = 4, Dm = 30; u ∈ {1, 2, 4} of the 18 units):*
    - s = 10: 2.263, 1.773, 2.077 (e−4).
    - s = 20: 0.864, 1.400, 1.202 (e−4).
    - s = 40 (u = 1 only): 6.35e−5.
    - All close.
    - Ratio j = 4 / j = 3: ≈ 0.35 (s = 10, sample mean against full mean), 0.37 (s = 20), and 0.26 for u = 1 at s = 20. That is faster than §5b's ×0.53 regime (which runs to r ≈ 2s+1).
    - Possible truncation loss at Dm = 30 for j = 4: a Dm = 40 control is in flight. Do not read the faster decay as real until it returns.
  - **CORRECTION (truncation control, same day).**
    - At j = 4, s = 10, u = 1: f = 2.263e−4 at Dm = 30 but **3.418e−4 at Dm = 40** (×1.51). The j = 4 values above are truncation-dominated, and "decay faster than §5b" is WITHDRAWN.
    - All "closes" verdicts in these e482 entries come from LOWER bounds: the truncation drops paths, so f_true ≥ f_computed. A lower bound below 1 − A₂ proves nothing about closing. The verdicts are withdrawn as closure claims, including "every coset of shell 20 closes at depth 23" (j = 3, Dm = 60, where the Dm = 30 → 60 change was < 1e−4 relative, so likely converged there, but no upper bound has been computed).
    - A rigorous verdict needs an upper bound on the dropped mass (|D| or |carry| > Dm), e.g. e348's fU-style tail term.
    - Dm = 60 at j = 4 is in flight to see convergence.
  - **Root cause and corrected j = 4 (same day).**
    - e366 sets the carry range Cm = Dm, but the twist at digit s shifts the carry by up to 3^j/2. At j = 4 the shift reaches 40, so with Dm ≤ 40 mass fell off the array. At j ≤ 3 the shift is ≤ 13, so the j ≤ 3 numbers (and e366's banked j ≤ 3 control) are unaffected.
    - Fix in e482: Cm = Dm + 3^j//2, plus slice-wise FFT for memory. Control: j = 3, s = 20, u = 1 unchanged (3.3118e−4).
    - Corrected j = 4, s = 10, u = 1: 3.531e−4 (Dm = 20), 3.549e−4 (Dm = 30), converged to 0.5 %. The earlier j = 4 values (all s) were clipped and are withdrawn.
    - Same coset (s = 10, u = 1) across j: 1.1007e−3, 6.554e−4, 3.549e−4 (j = 2, 3, 4), ratios 0.595 and 0.541. This is §5b's ×0.53 regime exactly; nothing faster.
    - Shell 10 at j = 3: u = 1, 2, 4 give 6.55, 5.35, 4.91 (e−4). The first two are ≥ 1 − A₂ = 5.333e−4 even as lower bounds, so those cosets provably do not close at depth 13. Lower bounds can certify non-closing.
    - Net: the data at θ = 0.5002 fits §5b's shell law (D_s·2^{−(r−s−1)}) with D_s turning into renewal growth in deep shells. Closing verdicts still need an upper tail bound. No new mechanism. VERIFIED (lower bounds, converged in Dm).
- 2027-01-01, **zoo course (paper/zoo_course.md, I91).** A self-contained course on unit-twisted self-similar measures on ℤ₃ and their degenerate points, written without reference to the application.
  - Content:
    - the resolved measure ν on ℤ₃[[z]] is non-overlapping (PROVED, one line);
    - the zoo is a weighted PTE problem: order-k contact ⟺ (x+1)^{k+1} | D over ℤ;
    - renewal lower bound and the tower θ^{(k)} ↓ ½ (lower bound PROVED paper; tower values CONJ).
  - Nine open problems.
  - Example (1,5,3)/(7,1,1): order exactly 2 (moment sums 0, 0, −18; checked).
  - Kill test in flight: enumerate G₁ at θ_c.

## 2027-01-01 — e483: the I91 kill test (G₁ at θ_c) passes, within extrapolation
- e483_zoo_excursions.py: partial sums of G₁(θ = 0.500242), weight cut eps:
  - eps 1e-6: 4.986e-4 (62 excursions); 1e-7: 5.646e-4 (294); 1e-8: 6.026e-4 (1678); 1e-9: 6.211e-4 (8506); 1e-10: 6.316e-4 (45218, 141 s).
  - increments per decade 6.60, 3.80, 1.85, 1.05 (e−5), ratios 0.58, 0.49, 0.57.
  - Geometric tail with ratio 0.49–0.58: G₁ ≈ 6.42e−4 to 6.46e−4. Target 1 − A = 6.452e−4.
- Label: partial sums VERIFIED (floats, lower bounds); the limit is INFERENCE (extrapolation of five points, no tail bound).
- Reading: consistent with θ^{(1)} = the −1 crossing (Problem 2 of the course at k = 1). The kill test would have fired if the extrapolated limit were far from 6.45e−4; it didn't. Not a proof, and not independent of the assumption that unfinished excursions don't shift the threshold.
- Order k = 2: no closed excursion of weight ≥ 1e−8 (consistent with the fewnomial bound; the (1,5,3)/(7,1,1) animal has contact order 2 = excursion order k = 1).
- Next (parked, grind stopped): a rigorous tail bound for the excursion sum; compute θ^{(2)}.

## 2027-01-01 — e484: θ^{(2)} computed: θ^{(2)} − ½ ≈ 8.26e−12
- e484_zoo_order2.py (faster DFS; control reproduces e483's G₁ = 6.026364e−4 at cut 1e−8, θ = 0.500242, exactly).
- G₂(½) partial sums by weight cut: 1e−14: 2.146133e−11 (102); 1e−16: 2.199413e−11 (656); 1e−18: 2.203069e−11 (3670); 1e−20: 2.203266e−11 (18298; 10.7M nodes, letters ≤ 80). Per-decade increments shrink ×0.2–0.4.
- Independent recomputation (fresh agent, own code from the definition, brute-force cross-check for L ≤ 4): identical partial sums and counts at 1e−16..1e−19; a family-summed route gives 2.20327e−11 at core cut 1e−19; extrapolated G₂(½) = 2.20328e−11 ± ~1e−16.
- θ-sensitivity: G₂(0.49) = 1.206e−11, G₂(0.51) = 3.957e−11 (cut 1e−18), d log G₂/dθ ≈ 59, negligible over a 1e−11 window.
- Threshold: A + G₂ = 1 ⇔ θ − ½ = (1+θ)G₂/4 ⇒ **θ^{(2)} = ½ + 8.262e−12** (VERIFIED partial sums; limit INFERENCE, tail ~1e−16 extrapolated, no proof).
- Lightest order-2 animal: (7,13,1,1) vs (1,11,7,3), D = −x + x⁷ − 3x¹² − 9x¹⁹ + 3x²⁰ + 9x²¹ = x(x−1)(x+1)³R(x), R(−1) = 524: contact order exactly 3; weight 81·2⁻⁴⁴ ≈ 4.60e−12 (pair + mirror ≈ 42% of G₂). Wrong variant (1,5,3)/(7,1,1) fails (x+1)³ (order 2).
- Structure (from the audit): the last step of every closed excursion is a free equalizer (S_L = S′_L adds 0 to D), and a common shift of all S is harmless; so G_k = Σ over cores with min(a₁,b₁) = 1 of (4/3)·3^{L−1}·2^{−S−S′}·2^{−|d|} at θ = ½. Faster route for θ^{(3)}.
- Ladder so far: θ^{(1)} − ½ ≈ 2.42e−4, θ^{(2)} − ½ ≈ 8.26e−12. Consistent with the super-exponential guess (course Problem 3), but two points fix no rate.
- Reading for the program: finite-order truncations stop being distinguishable from ½ already at k = 2; the −1 barrier at 0.50024 is order 1 only.

## 2027-01-01 — e485: θ^{(3)} via the core formula: θ^{(3)} − ½ ≈ 1.41e−35
- experiments/c/e485_zoo_core.c (C, __int128): G_k = 1/(1−θ²) Σ_cores 3^{Lc} Π p(a)p(b) · 3(1−θ)θ^{|S−S′|}/(1+θ); cores have min(a₁,b₁) = 1, exact T = 0, S ≠ S′; step condition mod 3 depends on S mod 18 (Lucas; periodicity checked in code), so b runs over admissible residues only.
- Controls vs the independent audit code (e484 review): G₁(½) = 6.393658e−4 at core cut 1e−11 (audit 6.39366e−4); G₂(½) = 2.203185 / 2.203259 / 2.203274 e−11 at core cuts 1e−17/18/19 (audit 2.20319 / 2.20326 / 2.20327).
- **G₃(½)**: first cores at weight ~1e−35; partial sums 3.752782e−35 (1e−40), 3.752828e−35 (1e−42), 3.752830e−35 (1e−43 … 1e−46, 1242 cores, 104 s). **θ^{(3)} = ½ + (1+θ)G₃/4 = ½ + 1.407e−35** (partial sums VERIFIED; limit INFERENCE, converged to 7 digits at the cut; G₃ not recomputed by independent code, the C code is controlled by k = 1, 2).
- Dominant order-3 animal (91% of G₃): core (1,15,2,13,21,9) | (19,3,32,1,7,1), equalizer e.g. (3,1). D has 12 terms, exact order at −1 = 4 (cofactor value 206712); two one-letter wrong variants have order 0.
- Sharper k = 1 kill test: G₁(0.500242) core partial sums 6.3869 / 6.4149 / 6.4311 / 6.4402 e−4 at 1e−10..1e−13 (13.2M cores), increments ratio 0.56–0.58 per decade, extrapolated 6.451–6.453e−4 vs 1 − A = 6.4523e−4 (INFERENCE). θ^{(1)} = 0.500242 to about ±4e−8, inside the two-sided (0.50024, 0.50025) window of e393/e398.
- Ladder: log₁₀(θ^{(k)} − ½) = −3.62, −11.08, −34.85 for k = 1, 2, 3; ratios 3.06, 3.15. SPECULATION (three points): the exponent roughly triples per order.

## 2027-01-01 — θ^{(4)}: out of reach by enumeration; three algorithms tried; first-gap lemma; information-cost view
- **Exhaustive order 4** (c/e486_zoo_core_omp.c, OpenMP, parallel over level-2 subtrees; reproduces G₃ = 3.752830e−35): no order-4 core of weight ≥ 1e−82 with core length ≤ 40 (16.1e9 nodes, 1389 s on 16 cores; 396 paths hit the length cap and were dropped). VERIFIED (negative).
  - Tree growth ×1.31 per decade (6.5e8 nodes at 1e−70, 1.6e10 at 1e−82). The ×3.25 pattern puts the lightest order-4 core near 1e−112, about 5e13 nodes (~50 days on 16 cores). θ^{(4)} not computed.
- Algorithms tried for a better exponent:
  - MITM with backward magnitude filter (e487_zoo_mitm.py): backward step G = c(δ′+b′) − c(b′) + 3(−1)^{b′}V(b′)G′ depends on b′ only (a′ only shifts δ), but tie-like steps keep |G| bounded, so the filter does not prune; MemoryError at level ~3. DEAD.
  - Mass-pushing DP over normalized states (δ, F) (c/e488_zoo_dp.cpp): correct (G₂ = 2.203278e−11, G₃ = 3.752830e−35), states merge (27M states vs 240M tree nodes at 1e−44), but pushes grow ×1.37/decade vs ×1.6: a constant, not enough. PARKED.
- **First-gap lemma** (PROVED, paper, short): if (x+1)^{k+1} | D over ℤ then, reducing mod 3, (x+1)^{k+1} | x^m(x^d − 1) in 𝔽₃[x] with d = |a₁ − b₁|; writing d = 3^v d′ (3 ∤ d′), x^d − 1 = (x^{d′} − 1)^{3^v} and x^{d′} − 1 is separable, so −1 has multiplicity 3^v if d is even and 0 otherwise. Hence d even and 3^v ≥ k + 1: |a₁ − b₁| ≥ 2·3^{⌈log₃(k+1)⌉}. Matches the data: gap 6 at k = 1, 2; gaps 18, 36 for every k = 3 core listed (e486 dump).
- **Information cost of the lightest animal.** bits = log₂(1/w) = 2N̄ − L log₂3 with N̄ = mean letter total: N̄ = 7, 20, 62 and bits = 10.8, 35.2, 114.5 for k = 1, 2, 3 (ratios 3.26, 3.25). The ×3 law is the span tripling (VERIFIED on 3 points; trend SPECULATION).
  - First-moment entropy-vs-constraint models: the random-integer model (I = L log 2 + Σ_j log(3^L C(N,j))) predicts −2.7, −15.8, −65.6 (too pessimistic); the "nearby words" variant is far too optimistic. Both fail; structure matters. Not pursued further (3 points, overfitting risk).
  - Rigorous lower bounds are only linear in k: the first-gap lemma (bits ≥ 2·3^{⌈log₃(k+1)⌉} + O(1)), and a Borwein–Erdélyi–Kós-type multiplicity bound (m ≤ c√(n(1 + log M)) for |a₀| = 1, |a_j| ≤ M; here M = 3^{L−1}; SOURCED from memory, citation to verify) giving span ≳ k²/L.
  - Open question (I92): is the minimal information cost of order-k contact polynomial in k (as the classical PTE problem suggests, ideal spans ~k²) or exponential (a Prouhet-type product ∏_{m≤k}(1 − x^{2·3^m}) has multiplicity k+1 at −1 and span ~3^{k+1})?

## 2027-01-01 — terminology: "tangent pairs"
- At the user's request the informal names used earlier today are retired. The objects are now **tangent pairs of order k at −1**: pairs of words whose difference polynomial D vanishes to order k+1 at x = −1 (equivalently, whose resolved series agree mod z^{k+1}). "Lightest tangent pair" replaces the old informal name for the minimal-weight example.
- Files renamed (earlier LOG entries keep the old paths): paper/zoo_course.{md,html} → paper/tangent_pairs_course.{md,html}; e483/e484/e487 *_zoo_* → *_tangent_*; c/e485_zoo_core.c, e486_zoo_core_omp.c, e488_zoo_dp.cpp → *_tangent_*.
- Course title is now "Tangent pairs at minus one" (artifact renamed too).

## 2027-01-01 — span of tangent pairs: pigeonhole upper bound, exact M_q(1), family for M_q(2), base-q data (I92)
- Setting generalized to weights q^i: D = Σ q^i (x^{S_i} − x^{S′_i}); M_q(k) = minimal span max(S_L, S′_L) of an order-k core (first letters differ, min = 1).
- **Pigeonhole upper bound** (PROVED, paper): words of length L with letter total ≤ N number C(N,L); the jet J_j(u) = Σ_i q^i ε_i C(S_i, j), j ≤ k, takes ≤ 2q^L C(N,j)+1 values; J(u) = J(v) ⇔ (x+1)^{k+1} | D_{u,v}; common prefixes strip (b_u = (−1)^a(1+z)^a(1 + q b_{σu})), D ≠ 0 (lowest monomial has coefficient ≢ 0 mod q). If C(N,L) > Π_j (2q^L C(N,j)+1) a tangent pair with span ≤ N exists. Choosing L ≍ k³ log q, N = e·L·q^{k+1}: **M_q(k) = O(k³ q^{k+1} log q)**. Consequence at q = 3, θ = ½: −log₂ G_k ≤ 2M_3(k) + O(1) = O(k³ 3^k).
- **Exact data** (c/e489_min_span.c, exhaustive DFS by span): M_q(1) = 6, 8, 10, 12 (q = 2..5); M_q(2) = 13, 21, 31, 43 (q = 2..5); M_3(3) = 63 (same pair as e485's dominant core), M_2(3) = 30. q = 2 at k = 4 did not finish in 600 s (span > ~?).
- **M_q(1) = 2q + 2 for all q ≥ 2** (PROVED, paper): parity makes all δ_i even, Σ q^i ε_iδ_i/2 = 0 forces q | δ_0/2, so |δ_0| ≥ 2q; L ≥ 2; the word with first letter ≥ 2q+1 has second sum ≥ 2q+2. Witness (1, 2q−1) | (2q+1, 1), symbolic check T_0 = T_1 = 0, T_2 = −2q².
- **M_q(2) ≤ q² + 3q + 3 for all q** (PROVED, symbolic identity in q): (1, q²+q−1, 2q+1) | (2q+1, q²+q+1, 1); parities (odd, even, odd) for all q; T_0 = T_1 = T_2 = 0, T_3 = q(q+1)(3q³+5q²+2q−1)/3 ≠ 0. Equality VERIFIED for q = 2..5.
- Lower bound Θ(q^k): OPEN. Mechanism seen in the L = 3, k = 2 analysis (carry cascade: T₁ forces δ₁ ≈ q δ₂, the jump forces a₃+b₃ ≳ 2q, T₂ forces a₂+b₂ ≈ q(a₃+b₃)), but my rigorous L = 3 bound only reaches ~2q^{1.5} (AM–GM over the free carry F), and general L is not handled. CONJ: M_q(k) = Θ_k(q^k) ("one base-q digit of exponent per order of tangency").
- Addendum: **M_4(3) = 77** (L = 5, witness (1,1,29,29,15) | (65,1,9,1,1), first gap 64 = 4³; 4.8e7 nodes). k = 3 data: M_q(3) = 30, 63, 77 for q = 2, 3, 4; magnitudes ≈ q³ (77 vs 64) but per-order ratios M_q(3)/M_q(2) = 2.3, 3.0, 2.5 are noisy, so "×q per order" is NOT clean at small q (q = 4 composite may be special). CONJ Θ_k(q^k) stands, weakly supported. M_2(4) run still going (timeout 3000 s).

## 2027-01-01 — Stepanov attack on the span lower bound: local costs are linear (I93)
- e490 (closed point, b_u ≡ b_v mod (3,z)^{k+1}): minimal span 7, 8, 20, 22 (k = 1..4; p = 5: 11, 12, 12; p = 7: 15, 16; p = 2: 3, 5, 6, 10). VERIFIED (exhaustive), linear in k (the first-gap lemma plus O(1)).
- e491 (precision ladder mod (3^m, z^{k+1})): k = 1: 7, then 8 = M_3(1) for m ≥ 2; k = 2: 2m+4 (m = 2..7); k = 3 (m = 1..12): 19, 20, 22, 30, 32, 36, 38, 41, 46, 47, 49, 54; k = 4 (m = 1..6): 19, 22, 22, 32, 39, 44. Consistency: closed-point values ≤ ladder values at m = k+1.
- Infinite order-2 tangent pair (1,4,2,2,…) | (7,2,2,…): b_u − b_v = −z³(1+z)(2+z)³/(2+6z+3z²), a 3-adic unit denominator (PROVED, sympy identity; partial sums checked to m = 10).
- Reading (INFERENCE): the exponential cost lives at the archimedean place (finite closure), not in 3-adic multiplicity; a char-p Stepanov argument cannot see it. The lower bound stays OPEN. Next: infinite pairs for k ≥ 3 via state-graph cycles; a size/height argument for the closing step.

## 2027-01-01 — fresh-agent review of I93: CORRECTIONS; infinite order-3 pair
- **CORRECTION (I93 Finding 1):** "closed-point cost = first-gap lemma + O(1), linear in k" is false. e490 at k = 5..8 gives 22, 31, 40, 67 (excess over the first-gap floor: 0, 1, 1, 3, 3, 12, 21, 48 for k = 1..8; k = 8 witness (1,1,11,1,22,17) | (55,1,5,1,4,1)). The growth is undetermined. The closed point also has precision k+1, so it is not a bounded-precision regime.
- **CORRECTION (I93 Finding 2):** "linear in m, well below M_3(3)" was the pre-saturation regime. The ladder saturates at M_3(k) (it must): k = 2 reaches 21 at m = 9; k = 3 gives 59, 61, 63 at m = 13, 14, 15, then 63. Correct description: ladder(m) = min(M_3(k), 2m + c_k) with c_2 ≈ 4, c_3 = 33 (truncations of infinite pairs with tail letter 2).
- **CORRECTION (I93 inference):** at bounded modulus the cap is elementary, (1) | (1 + 2·3^v) with v = m + ⌊log₃ k⌋ works mod (3^m, z^{k+1}) (Kummer). So "bounded-precision methods cannot see the exponential" is close to a tautology. The honest content: a 3-adic method needs precision m of the order of the span (m* = 9, 15 for k = 2, 3). The "archimedean place" framing is withdrawn: exactness can also be seen at one large prime ℓ ≠ 3 (ℓ > max|T_j|), where infinite words do not converge. A char-ℓ Stepanov/Hasse-derivative argument at large ℓ is NOT obstructed. Label stays INFERENCE.
- **New (PROVED, sympy identity, found by the reviewer and rechecked):** infinite order-3 tangent pair u = (1,12,9,2,11,7,5,2,2,2,…), v = (19,6,3,2,1,3,5,6,2,2,…): b_u − b_v = z⁴(1+z)(2+z)P(z)/(3z²+6z+2) = −44334z⁴ − 978264z⁵ + …. Infinite pairs now known for k = 1, 2, 3.
- e492 (carry state graph, experiments/e492_state_graph.py): control k = 1 min core span 8 = M_3(1); one nontrivial cycle component (infinite order-1 pairs), weighted spectral radius 0.820 at θ = ½ with letters ≤ 20 (near-closing runs decay geometrically). k = 2 run pending.
- e492 k = 2 (letters ≤ 30, |δ| ≤ 60, |F| ≤ 5000): control min core span 21 = M_3(2) (VERIFIED); 56459 reachable states, one nontrivial cycle component (infinite order-2 pairs, consistent with the closed-form pair). The spectral-radius step timed out at 900 s in pure Python; needs a sparse-matrix rewrite. Next: spectral radius per k (does the near-closing rate stay < 1 up to θ^{(k)}?), and a large-prime (ℓ ≫ 3^L) Stepanov/Hasse-derivative formulation of the span bound, which the review showed is not obstructed.

## 2027-01-01 — "large-prime Stepanov" pre-test: real relaxation (e493) and M_q(2) for q ≤ 13; CORRECTION of the ×q law
- Rationale: a large-prime/Stepanov argument is an integrality argument, so first test whether integrality carries the cost. e493 relaxes the span problem to REAL letters ≥ 1 (exact moment equations with real binomials, free signs ε_i, final gap ≥ 2, b_0 ≥ 3); multistart SLSQP, feasible points give rigorous-up-to-1e−9 UPPER bounds R_q(k).
- Real spans: k = 1: 7.5, 21.2, 61.1, 201.0 (q = 3, 10, 30, 100; ≈ 2q+1). k = 2: 19.6, 86.4, 391.8, 2203 (≈ 2.2 q^{1.5}). k = 3: 39.6, 233.6, 1416.7 (q = 3, 10, 30; local exponent 1.47, 1.64). VERIFIED (numerical feasible points).
- Hand analysis (PROVED, paper, L = 3 only): T_2 is exactly affine in the midpoints m_i, giving |δ_0|Δm_10 = q²|δ_2|Δm_21; with Δm ≥ 1 + |Δδ|/2 this gives span ≳ q^{1.5} at L = 3, and an explicit real family of span ≈ 2q^{1.5} exists (E ≈ q^{1.5}, D ≈ q).
- **Exact integer M_q(2) (e489, witnesses rechecked exactly): 63, 68, 77, 91, 103, 131 for q = 7, 8, 9, 10, 11, 13** (e.g. q = 7: (1,39,21) | (43,17,3); q = 11 needs L = 5). M_q(2)/q^{1.5} = 3.4, 3.0, 2.85, 2.88, 2.82, 2.79.
- **CORRECTION:** M_q(2) = q²+3q+3 holds only for q ≤ 5; the family is not optimal from q = 7 (63 < 73). M_q(2) ≈ 2.8 q^{1.5}, not q². The "×q per order" reading and CONJ M_q(k) = Θ_k(q^k) (LOG and I92, same date) are withdrawn for the q-dependence.
- Reading (INFERENCE): at k = 2 integrality costs only a constant factor (2.8 vs 2.2 times q^{1.5}), so the q-scaling is an inequality phenomenon; a large-prime integrality argument is not what is needed there. At q = 3 the gap grows with k (integer 8, 21, 63 vs real ≤ 7.5, 19.6, 39.6). Real relaxation at k = 4, 5 (q = 3) running.
- e493 at q = 3: real span upper bounds R_3(k) = 7.5, 19.6, 39.6, 69.2, 109.8 (k = 1..5), ratios 2.6, 2.0, 1.75, 1.59: polynomial (≈ 4–5 k²), VERIFIED (numerical feasible points; local optimizer, so only upper bounds). Integer M_3(k) = 8, 21, 63 and, from the e485 order-4 null result (no core of weight ≥ 1e−82, L ≤ 40), M_3(4) ≳ 130 (INFERENCE, modulo the L ≤ 40 truncation). Gap M/R = 1.07, 1.07, 1.6, ≳ 1.9.
- Consequence (PROVED as a logical statement, given the numerical feasible points): any proof of a lower bound M_3(k) ≥ c^k must use integrality (the level-by-level 3-adic carry condition T_j(l) ≡ 0 mod 3^l), since the real relaxation satisfies every inequality and exact moment identity with span ≤ 110 at k = 5. Combined with I93 (3-adic congruences alone need precision ~ span), the exponential, if real, needs BOTH the size bounds and the carry integrality at every level. No auxiliary-polynomial (Stepanov) construction was attempted beyond this pre-test.

## 2027-01-01 — integrality attack, part 1: Theorem P2 (M_q(2) ≳ √2 q^{3/2}), free-sign control, M_3(4) ≥ 141 (L ≤ 40)
- **Theorem P2 (PROVED, paper; fresh review pending):** every order-2 tangent pair with weights q^i (q ≥ 2, any length) has span N > q(√(8q−7) − 1)/2 ~ √2 q^{3/2}. Proof: T_0 = 0 forces parity coupling at every level (|δ_t| ≥ 2); with c_i = q^i ε_i δ_i and midpoints m_i, T_1, T_2 ⇔ Σc_i = 0, Σc_i m_i = 0 (exact identity); centering at m_{t−1} gives |δ_t|Δm_{t−1} < N²/(q(q−1)); T_1 gives |δ_{t−1}| > q|δ_t| − N/(q−1); letters ≥ 1 give Δm ≥ 1 + |Δδ|/2; a quadratic in N closes. Inequality-only plus parity; it holds for real letters too.
  - Audit (e495): identity checked on 2000 random words (fractions); B(q) < M_q(2) for q = 2..13 and < the real relaxation (q = 3..100); wrong variants "N ≥ 3q^{1.5}" and "N ≥ q²" fail (q = 9..13).
  - With e489 data (M_q(2)/q^{1.5} → ≈ 2.8) the exponent 3/2 is sharp up to the constant (upper side: data only, no integer family proof).
- e494 (c/e494_free_sign.c): integer letters, exact equations, signs ε_i free instead of (−1)^{S_i}: q = 3 spans 5, 12, 30 (k = 1..3; parity-tied control reproduces 8, 21, 63); k = 4 not finished in 600 s at span ≤ 90. Parity costs a factor ≈ 2 but the free-sign integers still grow ≈ ×2.4–2.5 per order, faster than the real relaxation.
- M_3(4) via e492 Dijkstra: MemoryError (edge storage); not computed. From the e486 null result (weight 3^L 2^{−(S+S′)} < 1e−82 for every order-4 core with L ≤ 40, θ = ½): S+S′ > 272.4 + 1.585L and S+S′ ≤ 2N − 2, L ≥ 3 ⇒ **M_3(4) ≥ 141 for cores of length ≤ 40** (VERIFIED negative, conditional on the length cap).

## 2027-01-01 — theory turn: two places, two dominations (paper/tangent_span_theory.md, I95)
- Stopped numerics at the user's request (last data point: forcing the first-gap lemma into the real relaxation moves k = 3 only to 40.8, not 63).
- Reformulation: (T) ⇔ the signed measure ν = Σ q^i ε_i (𝟙_{x_i} − 𝟙_{y_i}) annihilates ℝ[x]_{≤k}; a geometric-weight PTE problem. ν is dominated at ∞ by its TOP level and at p by its BOTTOM level.
- **Theorem C (PROVED, paper; review pending):** M_q(k) > 1 + 4/(1 − cos(φ_q/k)), φ_q = arccos(1 − 2/(q−1)); q = 3: ~ (32/π²)k² ≈ 3.24k² (6, 15, 31, 54, 83 for k = 1..5). Corollary C′: the last gap is < (N−1)(1 − cos(φ_q/k))/2. Chebyshev T_k at the top level. First super-linear bound in k (the first-gap lemma is ~ linear). Within ≈ 1.4 of the real-relaxation cap (INFERENCE).
- Theorem F = first-gap lemma recast as the p-adic analogue (Mahler: Int_k is the p-adic unit ball; binomials are the p-adic Chebyshev polynomials).
- **Splitting Lemma (PROVED, paper; review pending):** for P ∈ Int_k, if P is archimedean-small on the prefix (max_{i≤r}|d_i| ≤ (p−1)p^m) and p-adically small on the suffix (p^m | d_i, i > r), the carry G_r(P) vanishes: prefix and suffix are separately P-balanced. First tool using both places at one cut.
- Framing: real points have height Θ(k²), p-adic points (infinite pairs) have bounded letters, global points have M_3 = 8, 21, 63, ≥ 141: CONJ E (exponential) = a quantitative local–global gap. Program toward E via Lucas digit polynomials: SPECULATION; its obstacle (C(x,p^s) is large at ∞ on the prefix) is stated.
- Fresh review of Theorem P2: HOLDS WITH CAVEATS. All steps re-derived; per-pair assertion of every intermediate inequality on 41k pairs (q = 2, 3, 7, 10), no violation; independent Python brute force reproduces M_q(2) = 13, 21, 31, 43. **CORRECTION** (wording of the earlier P2 entry, "sharp up to the constant"): P2 is nontrivial only for q ≥ 4 (T_1 alone gives N ≥ 2q). Lower exponent 3/2 PROVED, upper exponent open. Also, e489 caps q^i at 2^100 (i ≥ 28 for q = 13), so M_13(2) = 131 is certified only for words of length ≤ 27.
- Fresh review of tangent_span_theory.md: Theorem C, Corollary C′ and the Splitting Lemma HOLD; Lemma 0.1 HOLDS (proof now uses the topmost nonzero level). **CORRECTIONS:** (1) Theorem F false as written at p = 2; restated as δ_0 ≡ 0 mod lcm(2, p^s), with the Lucas step via j = p^i written out. (2) The Theorem P2 sketch had a gap ("minimize the quadratic"); the explicit case split N ≤ 2(q−1)² / N > 2(q−1)² is now in the note. (3) The Splitting Lemma's minimality remark needed trimming to the last level with δ_i ≠ 0. Its "special cases" are an analogy (C) and a first step (F). (4) Framing: real minimal height Ω(k²) PROVED, O(k²) only VERIFIED k ≤ 5; "Hasse principle" dropped (global points exist, it is a height gap); the B∞ class is narrowed; "product formula" replaced by the elementary statement. **New (PROVED, from the review):** Markov ceiling: top-level two-point archimedean arguments cannot prove more than N ≤ 1 + 2(q−1)k², so Theorem C is within a factor 1.235 at q = 3 and asymptotically exact for large q.

## 2027-01-01 — E1 gap, theory (paper/e1_theory.md, I96)
- Prior-art grep: pair walk/carries in wall.md; finite-type methods (Feng, Lau–Ngai, Ngai–Wang; SOURCED via QUEUE 52); nothing in the notes on the number field of E1.
- Arithmetic (PROVED): K = ℚ(√−11), O_K = ℤ[E1], 3 = 𝔭𝔭̄, E1 a unit at 𝔭 (our ℤ₃), (E1) = 𝔭̄, |E1|_∞ = √3; all carries lie in O_K[1/3], so only 𝔭, 𝔭̄, ∞ matter.
- Lemma 2.2 (PROVED; restatement of the parity/digit structure): the one-step survival weight depends only on (F mod 3, δ mod 2), with table 3ρ, 6oe / 3oe, 3o² / 3oe, 3e²; both columns average to exactly 1. So Q_n is a Feynman–Kac functional of the carry-residue process: equidistributed carry residues give rate 1; growth = residues stuck at F̄ = 0. Recovers Q_n(−1) = (3ρ)ⁿ.
- Lemma 2.3 (PROVED): three-place bounds on surviving carries at E1 (𝔭̄-size ≤ 3^{1+max δ⁺}; ∞-size drifts by b/2 − 1 per letter, neutral exactly at mean letter 2 ⇔ θ = ½). Lemma 2.4 (PROVED): states with |δ| ≤ D, |F|_∞ ≤ R are finite (lattice points of O_K).
- Prop 3.1–3.2 (PROVED): finite Perron roots ρ_0(M_V) give θ_c(E1) ≥ θ_V; renewal identity ΣQ_n xⁿ = (1 + O(x))/(1 − Ax − G(x)). Reading (INFERENCE): the 0.546 saturation of closed-excursion certificates is a length-truncation of G; finite V sums long cycles. CONJ E1-a: λ(E1) = max(1, 1/R) (the open part is neutral iff its carry residues equidistribute).
- Net: the E1 gap is a finite Perron problem from below (computation deferred, numerics paused) and a carry-equidistribution problem from above (same species as LE / CONJ E′). Fresh review pending.
- Fresh review of e1_theory.md: math HOLDS WITH CAVEATS. **CORRECTIONS:** Lemma 2.2's state is (δ_{l−1}, F_l), the pre-step gap; the table is wrong with the post-step gap. θ_V must be a sup (ρ_0 is not known to be monotone in θ). "Certificates are truncations of G" was FALSE: e291's F_L = z_L = (M^L)_{00}. The heavy residue states include (0, odd) and (1, odd), not only (0, even). The ∞ bound is missing a factor 1/3. **New (PROVED by the reviewer):** the renewal certificate A + Σ_{k≤L} g_k > 1 is at least as strong as F_L > 1 from the same enumeration (free improvement). INFERENCE: the 0.546 saturation reflects z_L ~ ρ^L/μ converging like 1/L (μ ≈ 1.4), so the geometric extrapolation was invalid; this is equivalent to CONJ E1-a given e336, not independent evidence. Novelty: mostly restatement; new but elementary = S-integer packaging (Lemmas 2.3–2.4).
- 2027-01-01 (later), **E1 through Bernoulli-convolution proofs (e1_theory.md §6, I97).** Dictionary table: most BC ports already done or killed in the repo (transversality = Theorem A, λ^k trick = convolution GAP, Hochman/Shmerkin stalls, Varjú KILLED, Feng = §3). New (PROVED, paper):
  - (§6.1) β = Ē1 = 3/E1 is a uniformizer of ℤ₃; Y_n(E1) = Σ β^i E1^{−(S_{i+1}−i)} ∈ O_K[1/E1], so collisions at E1 compare expansions in the complex base β ((β,{0,1,2}) is a CNS: SOURCED from memory). The 𝔭̄ bound of Lemma 2.3 sharpens to the current gap: |F_l|_𝔭̄ ≤ 3^{1+δ⁺_{l−1}}.
  - (§6.2) Garsia's separation argument is exactly critical at E1 (the product formula is an equality on the leading term), so it gives nothing.
  - (§6.3) Theorem 6.3: the complex shadow Z = Σ 3^i E1^{−S_{i+1}} ∈ ℂ converges a.s. iff θ > ½; its law is atomless (barycenter argument); |F_l|_∞ = 3^{S′/2−l}|ΔZ^{(l)}| exactly; under the product measure, carries escape to ∞ at ∞ exponentially a.s. Caveat: says nothing about the survival-weighted measure.
  - **CORRECTION (self-break):** the "∞ neutral exactly at the L² threshold" SPECULATION is withdrawn as an explanation: the shadow threshold E a = 2 and the diagonal threshold 3Σp² = 1 differ for general letter laws (uniform on {1,3}); they coincide only in the geometric family.
  - CONJ E1-b: lattice-residue equidistribution of escaping carries mod 𝔭 (E1 form of LE/E′). Fresh review pending.
- Fresh review of e1_theory.md §6: every PROVED identity and inequality HOLDS. **CORRECTIONS folded in:**
  - Indexing clash (S_i vs S_{i+1}): §6 now uses T_l = a_1+…+a_l. 6.3(iii) needs it.
  - 'Garsia empty' relabelled INFERENCE. Its basic reason is exact collisions at E1.
  - 6.3(i)–(ii) are restatements of standard perpetuity results (Vervaat, Goldie–Maller, Grincevičius). (iv)'s return clause is a tautology.
  - The threshold-differ example was replaced by two-sided ones ({2,3}; (0.4+ε, 0.3, 0.2, 0.1−ε)), plus the decisive point: E1's own threshold ≈ 0.564 ≠ ½ = its shadow threshold.
  - CONJ E1-b: measure pinned down (horizon-n survival weights, uniform in n, mass floor η). 'Carries grow exponentially' is restricted to the product measure.
  - The sharpened 𝔭̄ bound is tight (reviewer exact check, min slack 0).
  - Net: §6 is mostly a clean reformulation (base β, shadow). The new content is the sharpened bound and the precise form of CONJ E1-b. No progress on θ_c(E1) itself.
- 2027-01-01 (later), **{1,2} toy case of CONJ E1-b (e1_theory.md §7).**
  - Self-break: the toy is supercritical, A = 3(p₁² + p₂²) ≥ 3/2, so Q_n ≥ (3/2)^n at every g. Only the open part is a meaningful toy question. CORRECTION of my own proposal.
  - Lemma 7.1 (PROVED, any letters): one step is a 3-adic similarity of ratio 3, so digit j of F_{l+1} is a bijective function of digit j+1 of F_l, with the lower digits fixed.
  - Cor 7.2 (closed form): F_l = Σ_m 3^{m−1−l} g^{T′_l−T′_m}(g^{−δ_m} − 1). Residues are deep digits of explicit algebraic numbers.
  - §7.3: E1^m = (−1)^m exp(mL), with L = log(−E1), v(L) = 1, and ℓ(E1) = 2L/log 4.
  - Verdict (INFERENCE, a restatement of l2_geometry §2): E1-b = LE at the single point E1, i.e. equidistribution of the phases built from ℓ(E1). A.e. g avoids long digit runs by Borel–Cantelli; at E1 this is a normality-type problem (SPECULATION).
  - Net: the upper half of the E1 gap is not easier than the main line. The realistic E1 targets are lower bounds (§3 Perron) and the open-part rate. Fresh review pending.
- Fresh review of e1_theory.md §7. 7.1, Lemma 7.1, Cor 7.2 and the 7.3 identities HOLD (elementary restatements; Cor 7.2 exact-checked).
  - **CORRECTION:** the §7.3 verdict FAILS.
    - Pointwise LE at E1 is false on (½, θ_c(E1)); it would contradict `BetOverlapFam`.
    - E1-b is open-part only, so "E1-b = LE at E1" is type-mismatched.
    - ℓ is a unit, so its phases carry no Diophantine content by themselves.
    - The linearization fails: a sign error for d odd, and digit J of (−E1)^e is not governed by the linear term (exact agreement ≈ chance from J = 2).
    - The "normality of log(−E1)" hardness claim is downgraded to SPECULATION.
  - What survives: E1-b is LE/E′-type for the open part. The §6.4 archimedean lattice-smoothing route is not ruled out: coset equidistribution follows from smoothness of the survival-weighted law at lattice scale.
- 2027-01-01 (later), **archimedean smoothing at E1 (e1_theory.md §8).**
  - Prop 8.1 (PROVED): Q_n(E1) = Σ_{t,t′} P_tP_{t′} Σ_{w ∈ β^{−n}Λ^*/Λ^*} φ_{n,t}(w)·conj φ_{n,t′}(w), with φ the archimedean characteristic function of the partial shadow, on the lattice Λ = E1^{−k}O_K. It is a reformulation, not a bound.
  - §8.2 (PROVED): the collision lattice β^nΛ has spacing ≍ the size of the shadow tail, so no statement about full shadows at the tail scale can see collisions. **CORRECTION:** the "archimedean smoothing route" reopened after the §7 review is the original problem in another coordinate.
  - Lemma 8.2 (PROVED): low archimedean height ⇒ deep 𝔭-adic level. Most frequencies have large height, so the archimedean side sees a vanishing fraction of each layer.
  - Open sub-question R: is the complex shadow law ν_∞ Rajchman? INFERENCE: the Cantor/integer-base non-decay construction fails, because the 𝔭̄-valuation and the ∞-size of the terms grow at different rates.
  - Net: the upper half of the E1 gap is not opened by this route. Fresh review pending.
- Fresh review of e1_theory.md §8: Prop 8.1 HOLDS (exact check, n ≤ 4, letters {1,2,3}, error ≤ 5e−15; sharp in k; it is the additive product formula). Lemma 8.2 and the ratio identity HOLD. **CORRECTIONS:**
  - Question R (Rajchman property of ν_∞) has no established link to Q_n: the ratio identity divides by ν̂_∞, so decay points the wrong way.
  - §8.2 sharpened: blindness already at the Λ spacing. The §8.2 and §8.3 readings are relabelled INFERENCE; "strong approximation" → coset equidistribution.
  - The Pisot mechanism is absent altogether (one complex place).
  - Net for the E1 line: the upper half is a restatement of the main-line equidistribution problem in every coordinate tried (𝔭-adic digits, ℓ-phases, archimedean lattice). The lower half (finite Perron, §3) is the only route that moves a number.
- 2027-01-01 (later), **e496: renewal certificate for θ_c(E1), exact in ℤ[E1]** (numerics pause lifted by the user for this computation).
  - Method: W(u) = E1^T·Y_L(u) satisfies W(a·u′) = E1^{T(u′)} + 3W(u′). A DP over (L, excess E, W) counts closed pairs c_{L,E} (exact merges in K). The first-return series F = 1 − 1/Z is exact in the (L, E) grading.
  - Certificate: A + Σ_{L≥2} f_{L,E}(3(1−θ)²)^L θ^{2E} > 1 ⇒ Q_n(E1) → ∞. Interval cover with monotone bounds, exact rationals.
  - Checks: f ≥ 0 integral; f_1 = 1; f_2 = 0; f_{3,E} = 2(E−1) = exactly the known family (1+j,2,c+1)~(3+j,1,c); the wrong variant (base 2) gives no overlaps.
  - **Results (VERIFIED, computer-assisted, exact):**

    | window | certified exceptional range |
    |---|---|
    | L ≤ 7, E ≤ 6 | [½, 0.5519] |
    | L ≤ 12, E ≤ 10 | [½, 0.5599] |
    | L ≤ 15, E ≤ 12 | [½, 0.5613] |

    Previous best: 0.5344 (block F_7, overlap_locus §2); LEAN 0.511. The numerical θ_c(E1) ≈ 0.564 (e336) is consistent.
  - This supports the reviewer's reading that the 0.546 "saturation" was the single-coefficient block certificate. Fresh review pending.
- e496 audit (fresh agent): HOLDS WITH CAVEATS (hygiene). Its independent brute force (exact in ℚ(√−11), cross-checked mod 3^60) reproduced f for L ≤ 10, E ≤ 9 and all thresholds. f ≥ 0 is now asserted. New window L ≤ 17, E ≤ 14: **Q_n(E1) → ∞ certified on [½, 0.5621]** (36 s). (L ≤ 19, E ≤ 15 hit the RSS watchdog at L = 19; capped as designed.) Label upgraded to PROVED (computer-assisted), per the audit; not LEAN.
- **Path-sum duality (e1_theory §9.2–9.3, I98; the audit spotted c_{L,E} = c_{E+1,L−1}).**
  - Lemma 9.1 (PROVED, any unit g ≠ 1): exact merge ⟺ equal vertex sums Σ x^N y^Z of the two renewal lattice paths, at x = 3/g, y = 1/g (telescoping).
  - Theorem 9.2 (PROVED): at quadratic g of norm 3 (σ(g) = 3/g), reflecting the path maps merges to merges, so c_{L,E} = c_{E+1,L−1}. Exhaustive check T ≤ 14: 0 mismatches for reverse+complement; plain complement fails (20048 mismatches). f is not symmetric.
- Fresh review of §9.2–9.3: Lemma 9.1 and Theorem 9.2 HOLD (exact checks to T ≤ 15). **CORRECTIONS:**
  - The identity is formal, giving c_{L,E}(g) = c_{E+1,L−1}(3/g) for all g ∉ {0, 1, 3}. The symmetric form needs 3/g conjugate to g (sufficient, not necessary; any even degree). It fails at −1 (c_{2,2} = 5 ≠ c_{3,1} = 3) and at the cubic roots t³ + t² ± 3.
  - W(u) − W(v) = g^{T−1}(g−1)/2·(Π(u) − Π(v)), not 'up to a monomial'.
  - "Galois acting on words" withdrawn. The novelty INFERENCE is withdrawn (elementary; literature not searched). The proof sentence of Lemma 9.1 is fixed.

## 2027-01-01 (c): E1 renewal Lean port, step R4 LEAN; R5 block list VERIFIED
- Plan in `paper/e1_renewal_lean_plan.md` (R1 to R6). Target: Q_n(E1) → ∞ on (½, 0.55] in Lean, up from 0.511.
  - Prior-art grep (El Jaouhari's repo, Pratiher): none. EJ's renewal files are Tao §7 mixing.
- **LEAN:** `BetRenew.renewal_tendsto`. A finite list of nonnegative weights with lengths in [1, m], Σw > 1, q > 0 and q_n ≥ Σ w_b q_{n−ℓ_b} for n ≥ m gives q → ∞.
  - Proof: window minimum; no characteristic root needed.
  - Replay passed: standard axioms, leanchecker.
  - Audit `BetRenewAudit`: the Σw = 1 and no-positivity variants fail; a non-vacuous instance is given. Fractions check of the internal inequalities: 0 violations for Σw > 1, and the Σw = 2/3 control breaks monotonicity.
  - Fresh review: HOLDS WITH CAVEATS. All caveats bind later steps: same-g tail, q > 0 from n = 0, rate not exported.
- **VERIFIED** (e497, exact in ℤ[E1]):
  - 368 ordered first-return blocks at window (7, 6). The counts equal the graded-inversion f, and every block has distinct first letters.
  - lbI-style lower weights cover [½, 0.55] with 8 rational cells, min margin 2.45e−3.
  - Wrong variant (x² + x + 5): 0 blocks, fails at ½.
- Next: R1 `serg_append` (affine split of serg over a prefix word), then R3 (W-equality ⇒ ZMod equality under G² + G + 3 = 0) and R2 (the injection on word pairs).

## 2027-01-01 (d): E1 renewal port, R1 to R3 LEAN
- **R1 LEAN** (`BetRenewSerg`): `serg_split`, and `serg_cat_eq`: a prefix pair with equal totals and equal prefix parts, followed by tails colliding at level r, collides at level ℓ + r. Also `serg_cat_eq_n` and `wext_append`, the bridges found by the review.
  - Audit: `BetRenewSergAudit` (dropping hA fails, g = 2, mod 27) and e498.
    - e498: split identity 0 violations. At the Hensel root of x²+x+3, 120 e497 blocks × r ≤ 6 give hA always and 0 collision failures in 7976 cases.
    - Dropping hA fails 2176/2176; dropping hT fails 1285/2511.
  - Review: HOLDS WITH CAVEATS (R2 engineering only).
- **R3 LEAN** (`BetRenewE1`): computable `wE` (W in the basis 1, E1) and `pre_eq_of_wE`, which turns an exact merge in ℤ[E1] into hA in ZMod 3^N whenever g² + g + 3 = 0 there.
  - Audit: `BetRenewE1Audit`: (1,2,2)~(3,1,1) passes by decide; the near miss (2,1,2) fails; a g = 11 instance mod 27; the x²+x+5 recursion does not merge.
  - Review: HOLDS WITH CAVEATS. Lean's wE equals e497's W on 40 random words. **Gap found:** `appr_relE` is the cubic, so R6 needs `appr_relQ` (the quadratic); proved in scratch by the reviewer.
- **R2 LEAN** (`BetRenewIneq`):
  - `Cs_eq`: the collision-sum form of Σ syrg².
  - `block_le`: injection (t, t') ↦ (U·t, V·t').
  - `renewal_ineq` / `renewal_Qgm`: Σ_b 3^{ℓ_b} P(U_b)P(V_b) Q_{n−ℓ_b} ≤ Q_n for a finite prefix-free list of merging blocks.
  - Audit e499 (exact Fractions):
    - Cs_eq holds at n = 3.
    - The inequality holds for n ≤ 6 with 34 blocks.
    - The non-prefix-free variant violates at 5/5 levels; the non-merging pair violates at 4/5.
  - Fresh review running.
- Next: R5 table plus R6 assembly ⇒ `E1_exceptional_renew` on (½, 0.55].

## 2027-01-01 (e): **LEAN: Q_n(E1) → ∞ on (½, 11/20]** (E1 renewal port complete)
- `BetRenewE1Inf.E1_exceptional_renew`: ∃ z ∈ ℤ₃, z² + z + 3 = 0, ‖z − 2‖ < 1, and Q_n(z) → ∞ for every θ ∈ (½, 11/20]. Same statement form as `BetOverlapFam.E1_exceptional_fam`; the Lean range moves from 0.511 to 0.55.
- Replay passed (standard axioms, leanchecker) for `BetRenewE1Inf` and `BetRenewTab`.
- **R5** `BetRenewTab` (generated by e500): 40 diagonal blocks plus the 368 e497 first-return pairs.
  - Kernel `decide` checks: lengths in [1, 7], totals, `wE` equality, letters < 41.
  - Prefix-freeness and Nodup come from one chunked pairwise Bool check (45 declarations). The monolithic `Nodup` decide hit the memory watchdog.
  - 8 rational cell certificates.
- **R6**: `appr_relQ` (the quadratic relation, from the R3 review); K → ∞ via `tendsto_Qgm`; the z.appr compatibility; `renewal_tendsto` with m = 7.
- Audit:
  - `BetRenewE1InfAudit`: the same table gives a sum < 1 at θ = 0.553 (tight above the window's pointwise threshold 0.55204); the top cell sum is < 1.003; the diagonal alone is < 1.
  - Fractions: the exact weight sum at 11/20 is 1.0062526, against e496's 1.00625.
  - Fresh review: **HOLDS**. It checked the statement meaning, Pgeo 0 = 0, no native_decide, and the uniqueness of the root ≡ 2 mod 3, and independently re-parsed the table.
- Status of θ_c(E1):
  - LEAN ≥ 0.55.
  - Computer-assisted (e496, exact) ≥ 0.5621.
  - Numerical ≈ 0.564.
- Next candidates: a bigger window in Lean (e.g. (12, 10) gives 0.5599; the table grows, so chunk it further), or back to the math.

## 2027-01-01 — tangent pairs course, Chapter II (spans and exact twins)
- `paper/tangent_pairs_course.md` (appended Chapter II, lectures II.1 to II.10 plus Homework II) and `paper/tangent_pairs_course.html` (same content, chalkboard style; artifact updated, private). Part A: span of tangent pairs (parity coupling, Theorem C with a live "Chebyshev squeeze", Theorem F, M_q(1) = 2q+2, pigeonhole, CONJ E, barriers, splitting lemma). Part B: E1 (first exact merge (1,2,c+1)|(3,1,c) with difference g^c(g−1)(g²+g+3), path-sum lemma, mirror theorem, first-return asymmetry f_{3,3} = 4 vs f_{4,2} = 0 on the pair (2,2,2)|(4,1,1) ↔ (1,2,2,1)|(3,1,1,1), LEAN renewal theorem on (½, 11/20] with a live renewal-budget plot from the e496 f-table).
- Exposition only; labels copied from the source notes. New small checks (exact, scratch scripts): first nonzero T_{k+1} of the minimal pairs (−18, 524, 206712); the mirror Laurent identity on 300 random words (0 failures); truncations of (1,4,2,2,…)|(7,2,2,…): T_1, T_2 ≡ 0 mod 3^m, span 2m+5 (m = 4..10).
- **CORRECTION (Chapter I, open problem 8):** x² + x + 3 and x³ + x² + 3 are satisfied by g = 1/h, not by h (Chapter I writes Y_h = Σ 3^i h^{S_{i+1}}). Marked visibly in both chapters.
- HEURISTIC made explicit: θ^{(k)} − ½ ≈ (3/8)G_k(½), so the ladder question is a least-total question (spans 8, 21, 63 ≈ ×3).
- Fresh hostile review of the chapter: running.
- 2027-01-01 (later): fresh hostile review of Chapter II: **HOLDS WITH CAVEATS**. It independently recomputed every example (minimal pairs and T_{k+1}, E1 merges, vertex sums, mirror, c and f counts, S(11/20) = 1.0062526, threshold 0.552040, cell margins 2.45e−3) and confirmed the Chapter I CORRECTION. Fixed in md and HTML (artifact updated):
  - **CORRECTION:** Prop II.10.2 (Garsia bound) had the source's 0-indexed S*_{n−1}; with the chapter's indexing it must be S*_n (reviewer counterexample u = (3,2,5,5,3), v = (5,1,4,5,5), n = 5), and the bound is √3 times the last term.
  - **CORRECTION:** Prop II.4.2 proof said (T_0), should be (T_1). P2 is nontrivial only from q = 6 (also corrected in tangent_span_theory.md).
  - **CORRECTION (Chapter I, Fact 7.8):** R(−1) = 262, not 524 (524 = |T_3| = 2|R(−1)|).
  - Labels narrowed: barrier (B3) (O_k(3^m) proved for all k, O_k(m) only for k ≤ 3); CONJ E's height-gap reading made conditional on the relaxations staying polynomial; (Bint) conclusion is heuristic; "no L² density at E1" uses the Known L² criterion, not Lean; literature results labelled as such; M_3(4) ≥ 141 only for words of length ≤ 40; cross-references to Chapter I md numbering fixed.

## 2027-01-01 — tangent pairs course restructured into three chapters (pedagogy pass)
- User request: three chapters, more intros and "mental preparation", less dense. Old Chapter II Part A is now **Chapter II (How long must a tangent pair be?, lectures II.1 to II.6)**; Part B is now **Chapter III (Exact twins at E1, lectures III.1 to III.4)**; results renumbered II.7.x to II.10.x → III.1.x to III.4.x (the split is noted in the md preamble).
- Added: a "How to read this course" guide; "Before you start" boxes opening every harder lecture (Chapter I lectures 5 to 8, all of II and III); "In plain words" boxes after the main results; by-hand computations (the T_j table for (1,5)|(7,1); E1 ≡ 2, 2, 11, 65, 227 mod 3..243 and the (1,2,2)|(3,1,1) collision mod 27/81/243: 1, 55, 217 on both sides; Lucas check C(7,3) = 35 ≡ 2; weight 27/262144); seesaw and coin analogies; the Pell analogy for the height gap (labelled analogy); chapter recaps; a kiss-versus-weld figure for Chapter III (−1: flat contact; E1: simple root, special as a point, not a neighbourhood).
- No mathematical claim changed; all review corrections kept visible. New numbers checked exactly in scratch scripts. HTML and md both updated; artifact updated (private).

## 2027-01-01 — tangent pairs course, pedagogy pass on Chapter I lectures 1 to 4
- Same format as the previous pass, in HTML and md: "Before you start" boxes (3-adic digits from scratch with ½ = …1112₃; the loaded-die picture of collision energy; ties vs accidental collisions; why −1 is the extreme case), "In plain words" boxes (what an L² density means; Q_n as an account with payback A; why no bound holds for all h), by-hand items (a mod-9 collision at h = ½: (1,2,…) and (3,1,…) both ≡ 2; Q₁ = 5/3 for h ≡ 2 mod 3 at θ = ½; Σ P(a)² = (1−θ)/(1+θ); the four boxes mod 9 at h = −1). All numbers checked exactly. No claim changed. Artifact updated.

## 2027-01-02 — norm-3 family g² + bg + 3 (course Homework III.4); small-conjugate no-merge lemma (e501, e502; e1_theory §10)
- Prior-art grep: x² − 2x + 3 in the e302 collision class (θ_c^(4) ≥ 0.5017); no no-merge criterion in the notes.
- **Lemma 10.1** (PROVED, paper): for algebraic g ≠ 0 with a conjugate s, |s| < 3/5 or 0 < s < 3/4 ⇒ no exact merges (equal L, T). Domination read from the end of the word. **Cor 10.2:** the real norm-3 points (b = 7, −5, 10, −8, …) have no exact merges at all; the only imaginary members are b = 1 (E1) and b = −2, so those are the family's only renewal points.
- e501 (generalizes e496, hash mod two primes, exact cross-check now asserted): b = 1 reproduces 0.562259 at (17,14); b = −2 pointwise renewal thresholds 0.51017 / 0.51307 / 0.51396 at (8,6) / (12,10) / (15,12) (VERIFIED; up from 0.5017). Its first merge family (1+j, 3, 1, c+1) | (3+j, 2, 1, c), D = x^c(x−1)(x²−2x+3)(x²+3x+3) (exact).
- e502 sharpness test: no violation for T ≤ 11 (floors 0.7508, 0.812 among Hensel-admissible factors).
- Fresh review: HOLDS WITH CAVEATS. **CORRECTIONS:** g ≠ 0 needed (g = 0 counterexample); bound (ii) is sharp (family → 3/4, exact sign change); bound (i) cannot exceed 3/4 (family → −3/4); the e502 floors are truncation artefacts; table values had been rounded up; mirror control trivial at real b. The reviewer also sketched that twisted (unequal-total) coincidences are excluded under the same hypotheses (DRAFT). New **CONJ 10.3**: |s| < 3/4 suffices (sharp).
- Course: Homework III.4 partly answered (which b have merges; threshold at b = −2). Next: attack CONJ 10.3.

## 2027-01-02 (b) — CONJ 10.3 attacked: real axis PROVED, full radius 3/4 computer-assisted (e503); reviews pending
- Prop 10.4 (PROVED, paper): a real conjugate with |s| < 3/4 excludes merges; sharp both sides (sign/parity refinement: the extremes of 1 + G meet exactly at s = ±3/4, via (4s+3)(s−1)).
- e503: support-function separation of Ω(s) = {1+G} from s^dΩ(s) (exact DP, tail and Lipschitz budgets), d ≥ 3 analytic. Covers 0.6 ≤ |s| ≤ 0.7499 (0 uncovered; worst slack 3.3e−7 at the positive axis). Self-caught bugs: ρ(3/4) is 1/3 not 1/5 (so d = 2 needs the DP near 3/4); disk/DP switchover artefact (1677 spurious cells), fixed by taking the larger valid margin.
- Lemma 10.6 (corners, PROVED paper + finite inequality check): |arg s| ≤ π/34 and |arg s − π| ≤ π/30 with |s| ≤ 3/4. Remaining angles at 0.7499 ≤ |s| ≤ 0.75 covered by e503 (slack 0.032).
- **Theorem 10.7 (computer-assisted, floats; review pending):** an algebraic g ≠ 0 with a conjugate of modulus < 3/4 has no exact merges of equal-length, equal-total words; 3/4 sharp.
- Lab started (user request): three parallel workers (Lean: splitting lemma; PhD: splitting program on minimal pairs, Homework II.4; PhD: M_q(2) growth, Homework II.5), plus referees for §10.4, §10.5, §10.6.

## 2027-01-02 (c) — LEAN: splitting lemma (TangentSplit) and Theorem C (TangentCheb); statement audits pending
- `TangentSplit.splitting` (Lemma II.6.1, any p ≥ 2, r ≤ t; halves `carry_dvd`, `carry_abs_lt`; `splitting_trim` for the trimming step of Cor II.6.2). Replay passed (re-run by me). Audit: e504 (exhaustive + random exact checks), Lean wrong variants `wrong_variant_pow_fails`, `wrong_variant_no_padic_fails`. Prior-art grep: none (repo, El Jaouhari).
- `TangentCheb.thmC` (Theorem C in base q ≥ 2 real, polynomial-annihilation form), `thmC3`, `thmC3_max`, `thmC3_two` (base 3, δ ≥ 2: N > 1 + 4/(1 − cos(π/2k))); coin lemma `coin_lt`; Chebyshev wrappers. Replay passed (re-run by me) for TangentCheb and TangentChebAudit. Non-vacuity in Lean on the three minimal pairs; wrong variants `wrong_degree`, `wrong_coin`. Not formalized: the link (T_0..T_k) + parity ⇒ annihilation of ℝ[x]_{≤k}. CORRECTION (my brief): the suggested wrong variant cos(π/k) is weaker than Theorem C, hence true; not used.
- Both modules import only the needed Mathlib files (the full import exceeds the 6–7 GB cap on this 15 GB container). Fresh statement audits running; labels stay "LEAN, audit pending" until they report.
- Lab: geometry worker mapping the collision locus Z (roots of all difference polynomials; Theorem 10.7 says Z avoids |s| ≤ 3/4) with a pre-registered test (does Z's local structure track θ_c?).
- (c, later) Statement audits: TangentSplit HOLDS WITH CAVEATS (Lean version stronger than the paper; the audit witness dA is trivial at the prefix, a better witness is d = (2, −1, 4, −2), p = 2; sharp wrong variant (p−1)p^m + 1 fails at p = 3, d = (6, 7, −3); on genuine tangent pairs 9894 instances satisfy the hypotheses, e.g. x = (1,6,7,20), y = (7,8,25,26), P = x, r = 1, m = 1, prefix = the minimal order-1 pair; splitting_trim is bookkeeping only, Cor II.6.2 stays paper). TangentCheb HOLDS WITH CAVEATS (stronger than the paper; bridge from (T_j) + parity is paper; translation shows the lower bound 1 on the points is essential). The referee's Corollary II.3.2 proof added as `TangentChebCor.corC` (replay passed). CORRECTION in tangent_span_theory.md (Markov ceiling direction of inequality). Course Homework II.6 marked solved in abstract form; artifact updated.
- (c, later) **LEAN: Theorem C for integer tangent pairs** (`TangentPair`): `IsTangentPair q k t x y` (Definition II.1.1), `parity_coupling` (Lemma II.1.2 for every q ≥ 2; false at q = 1, `parity_fails_q1`), `annihilate` (binomial conditions + parity ⇒ ν kills ℝ[x]_{≤k}, via descPochhammer), `span_bound` / `span_bound_all` (every base-3 tangent pair of order k ≥ 1 has span > 1 + 4/(1 − cos(π/2k))), `span_bound_q` (integer base q ≥ 2). Replay passed (re-run by me) for TangentPair and TangentPairAudit; non-vacuity on the three minimal pairs by decide. Statement audit running. Prior-art grep: BetJetShell.T is the same T quantity; no parity/binomial-span lemma in the repo or El Jaouhari.
- (c, later) TangentPair statement audit: **HOLDS** (definition faithful; values past t irrelevant; t = 0 allowed; q = 2 correct, arccos(−1) = π, base-2 pair (1,4)|(5,6) of span 6 = 2q+2; converse of II.1.3 not needed anywhere in Lean; caveat: the stronger display N > 1 + 2|δ_t|/(1 − cos(φ_q/k)) is internal only). Course Homework II.6: fully solved except Cor II.6.2's minimal-span step; artifact updated.
- (d) b = −2 interval certificate (e501 CERT=1, window (15,12)): first returns all ≥ 0 (now asserted), S(θ) > 1 on [½, 0.51395] in 141 exact-rational intervals, min margin 1.45e−5. Candidate: Q_n(g_{−2}) → ∞ on (½, 0.51395], computer-assisted; label stays VERIFIED until the fresh referee (running) checks that the E1 renewal argument transfers to b = −2.
- (e) **LEAN: Theorem F and Proposition II.4.2** (`TangentLucas`): `level0_choose` (C(x_0, j) ≡ C(y_0, j) mod q for j ≤ k, q ≥ 2), `choose_pow_modEq_digit` (from Mathlib's Lucas), `digit_eq`, `thmF` (p prime: lcm(2, p^s) | δ_0, s = Nat.clog p (k+1)), `thmF_odd`, `order1_gap` (2q | δ_0 for k ≥ 1, any q ≥ 2), `thmF_sharp` (lcm(2p, p^s) | δ_0), `Mq1` (M_q(1) = 2q + 2 for every q ≥ 2, with witness (1, 2q) | (2q+1, 2q+2)). Replay passed (re-run by me) for TangentLucas and TangentLucasAudit. Audit e510: exhaustive over entries ≤ 21 in bases 2, 3, 4, 5, 6, all checks pass; minimal first gaps 6, 6, 18 attain the bound. Finding: Theorem F as stated is not sharp at p = 2, k = 1 (it gives 2, truth 4; fixed by thmF_sharp). Wrong variants: p^(s+1), Lucas at q = 4, 4q | δ_0, span 2q + 3. Prior-art grep: none. Statement audit running.
- (d, later) b = −2 certificate review: HOLDS WITH CAVEATS (transfer of the renewal bound is generic; independent brute-force recount matches; wrong variants fail). Label: PROVED computer-assisted, not LEAN. e1_theory §10.2, course III.4 updated; artifact updated.
- (e, later) TangentLucas statement audit: **HOLDS** (s = Nat.clog checked at powers; k ≥ 1 needed for thmF_sharp: the order-0 pair (1)|(3) has δ_0 = −2; bound 4 attained at p = 2; Mq1 both halves for all q ≥ 2; wrong variants genuine). CORRECTION to my entry (e): e510 default is NMAX = 20 (entries ≤ 20); the '≤ 21' run used the argument 21. Course Lecture II.4 updated with the p = 2, k = 1 sharpening; artifact updated.
- (f) e503 / §10.5 review: HOLDS WITH CAVEATS (reduction, DP, separation, perturbation, d ≥ 3 all check; float64 only; worst slack at the −3/4 corner 2.95e−7, not the +3/4 side; grids not recorded; tail constant 10 → 25 fixed). CORRECTIONs folded into e1_theory §10.5. Theorem 10.7 still waits on the §10.6 referee.
- (g) PhD 2, Homework II.5 (M_q(2) growth): drafts_mq2.md + e506. Claims: exact all-length Dijkstra search (M_q(2) for q = 2..300 and up to 2000; e.g. M_6(2) = 46, M_12(2) = 113, M_13(2) = 131 now without length cap); upper family of span 2 + q(a+b) + ab (sympy-checked) ⇒ M_q(2) ≤ 2q^{3/2} + 4q + 4√q + 7; lower bound N > 2(q−1)√(q+1) + 2q − 1/q for q ≥ 8 by a top-two-carries case split + AM–GM (beats Theorem P2's √2 q^{3/2}). So M_q(2) ~ 2q^{3/2}. Labels DRAFT / VERIFIED until the fresh referee (running) reports. The lower bound is archimedean only (it also bounds the real relaxation), no bearing on CONJ E.
- (h) PhD 1, Homework II.4 (splitting program): drafts_split_program.md + e505. Claims: II.6.1 has no nontrivial split on the three minimal pairs (room / unit-minor Prop U / exact distance 144975/9029 > 2); level-wise Lemma II.6.1′ (min(R_pre, R_suf) < 3^{max(v_pre, v_suf)} ⇒ G_r = 0) makes one real step work on the minimal order-3 pair (r = 1, P = x: it contains the order-1 pairs (1,16)|(19,22) and, shifted, (1,14,35,44)|(37,38,45,46)); Proposition D (balanced prefix ⇒ N ≥ 2M(j) − |δ_r|); forced splits refuted as a recursion (minimal order-2 pair has none). INFERENCE: the program as stated in II.6 cannot give M(k) ≥ 3M(k − O(1)); the cost sits at the bottom (Theorem F staircase). DRAFT until the fresh referee (running) reports.
- (i) **LEAN: b = −2 renewal** (`BetRenewM2Inf.M2_exceptional_renew`): ∃ z ∈ ℤ₃, z² − 2z + 3 = 0, ‖z − 2‖ < 1, Q_n(z) → ∞ for every θ ∈ (½, 5119/10000]. Generic chain `BetRenewQuad` / `BetRenewQuadInf.tendsto_of_table` (relation g² = −bg − 3 as a parameter; E1 is b = 1, `wE_eq_wQ`), kernel tables `BetRenewM2Tab` (window (10, 8), 1952 first-return blocks, 9 rational cells, min margin 5.5e−6; generator e530, independent audit e531). Replay passed (BetRenewM2Inf and BetRenewM2Audit re-run by me; BetRenewM2Tab/Quad/QuadInf by the worker). Wrong variants: E1 relation on the b = −2 table fails, θ = 0.512 fails, wrong lift gives 0 merges; root_unique pins the point. Prior-art grep: none. Note: BetRenewQuadInf holds local copies of BetRenew.renewal_tendsto (BetRenew imports all of Mathlib, over the memory cap here). Statement audit running.
- (j) §10.6 review: HOLDS WITH CAVEATS (two wording fixes folded in: (B) d = 1 bound, the r* > 5000 tail). With §10.5 also holding: **CONJ 10.3 is now Theorem 10.7** (no exact merge when some conjugate has |s| < 3/4; sharp), computer-assisted in float64, not LEAN. Course III.4 updated; artifact updated.
- (k) Referees: splitting program (II.4) no errors found (II.6.1′ HOLDS; minimal-pair table HOLDS, r = 3 distance 144975/9029 recomputed; Prop D HOLDS, refutation only for c = 1; k = 1 criterion and least split span 26 HOLDS; e505 exact_split_decision no logic errors; M_3(3) = 63 exhaustive in span, two searches). BetRenewM2 statement audit HOLDS (QgInf = paper's Q_n; local copies character-identical; okB cannot accept a non-merge; cells contiguous; LEAN range 0.5119 < computer-assisted 0.51395, do not conflate). Course II.4 and III.4 updated; artifact updated.
- (l) **LEAN: Corollary II.6.2** (`TangentSplitCor`): `prefix_tangent`, `prefix_tangent_trim` (trim past equal levels), `span_lt`, `IsMinimal` (minimal span over all lengths, same q, k), `minimal_no_split` (every cut r < t of a minimal pair has some prefix T_j ≠ 0, j ≤ k), `minimal_not_split` (some binomial C(x, j) fails the splitting hypotheses for every m, any base p ≥ 2), `annihilate_converse` (converse of Reformulation II.1.3). Replay passed (re-run by me). Audit e532: minimal pairs have no balanced prefix; 4426 balanced prefixes among 27082 non-minimal pairs all trim to strictly smaller tangent pairs; wrong variant (1,6,7,20)|(7,8,25,26) has a balanced prefix (Lean, decide); non-vacuity: IsMinimal 3 1 1 for (1,6)|(7,8) from TangentLucas.Mq1 (thin: t = 1). Prior-art grep: none. Statement audit running.
- (m) M_q(2) review: **HOLDS WITH CAVEATS** (all steps rechecked; independent exhaustive search q ≤ 40 matches every value; 107,551 family triples pass the raw definition; CORRECTION: case (b) also uses integrality of B, repaired, real relaxation only for q ≥ 8). Homework II.5 marked solved: M_q(2) ~ 2q^{3/2}. Novelty plausible but unchecked (Borwein–Erdélyi–Kós-type multiple zeros at −1; no literature search yet). Course + artifact updated.
- (n) TangentSplitCor statement audit: HOLDS WITH CAVEATS (stronger than the paper; j ≥ 1 automatic; non-vacuity was thin). Referee's existence lemmas added as `TangentSplitCorExist` (exists_minimal by Nat.find, minimal_q1 for all q ≥ 2, min2/min3 in base 3, t_pos); replay passed. Homework II.6 fully done in Lean, except existence of order-k pairs for all k (Prop II.5.1, paper). Course + artifact updated.
- (o) **Literature check (SOURCED):** Theorem C's order is not new. Erdélyi, Acta Arith. 172 (2016) 271–284 (arXiv:1406.2560), Lemmas 3.5 (duality), 3.6, 3.10 (shifted Chebyshev), applied to D(−z) reversed, give M_q(k) ≥ 1 + (q − 1)k² (derivation by the scout; INFERENCE, not re-derived in Lean). Theorem C's contribution is the constant (top-level dipole). **CORRECTION to the entry at LOG line ~4046** ("m ≤ c√(n(1 + log M)) … SOURCED from memory, citation to verify"): the bound is BEK 1999's κ_∞ estimate, min{(1/6)√(n(1 − log L)) − 1, n} ≤ κ_∞(n, L) ≤ c₃√(n(1 − log L)) with L = 1/M (Borwein–Erdélyi–Kós, Proc. LMS 79 (1999) 22–46; theorem number to verify in the original), and for tangent pairs the L¹ version (κ_1, Erdélyi 2016) is the stronger tool. Theorem F analogue: Boyd, Math. Comp. 66 (1997) (2-adic length divisibility; lemma numbers to verify). No prior art found for M_q(1) = 2q + 2, M_q(2) ~ 2q^{3/2}, or rank-weighted PTE (non-exhaustive search). Course Lecture II.3 and tangent_span_theory updated with the citations; artifact updated.
- (p) **LEAN: existence of tangent pairs of every order** (`TangentExist.exists_pair`: ∀ q ≥ 2, ∀ k, ∃ t x y, IsTangentPair q k t x y). Pigeonhole on odd candidate sequences x_i = 2(Mi + c_i) + 1 (signs all −1, so T_0 is automatic), jets bounded by L q^L (2ML)^k, then `trim` to the window between the first and last differing levels. `exists_pair_span` gives an explicit but huge span bound (the paper's O(k³q^{k+1} log q) stays paper). `TangentExistAudit.exists_minimal_all`: minimal pairs exist for all (q, k), so Corollary II.6.2 is non-vacuous everywhere. Wrong variants: no order-1 pair in base 0; trimming needed (157/161 raw collisions are not pairs). Replay passed (re-run by me). Prior-art grep: none. Statement audit running. Remark: the shift-and-subtract doubling route provably cannot work (top coin wins).
- (p, later) TangentExist statement audit: **HOLDS** (no degenerate witness: ¬IsTangentPair q 1 0 for q ≥ 2; trim indices kernel-checked; caveats: not II.5.1's bound; wrong variants weak, q = 1 also has pairs). Course II.6 + artifact updated.
- (q) Geometry worker: the collision locus Z_T (roots of all normalized difference polynomials, T ≤ 15, 62.35 M roots; paper/drafts_collision_locus.md, e508, figures in paper/figs/). Claims: exact symmetry s ↦ 3/s (PROVED paper, from the §9.2 identity; exception s = 3 ↔ 1), so Z sits in 3/4 ≤ |s| ≤ 4, both radii sharp (inner radius computer-assisted via Theorem 10.7); product of root moduli of each normalized D is 3^{L−2} (PROVED), so the mass concentrates near |s| = √3; the radius 3/4 is reached only along the two real spikes (non-real roots have |s| ≥ 0.863 at T = 15; CONJ: off-axis no-merge radius ≈ 0.86); exact family equations A, B (δ_m = (117/1024)(3/16)^m); closure plausibly connected (INFERENCE). **Pre-registered test (complex density around a polynomial's conjugates predicts θ_c):** formal PASS (Spearman +0.61, p = 0.019) but it does not survive confound control (degree and real-conjugate count; partial ρ ≈ 0). Honest reading: conjugate position in Z adds nothing beyond merge counts. DRAFT until the fresh referee (running) reports.
- (q, later) Z referee: Prop 2.1 / Cor 2.2 / product identity HOLD WITH CAVEATS, families HOLD; corrections folded into the draft (multiplicity level VERIFIED only; mean log|s| forced by duality; 'always family B' false at even T; test bottom line softened). Key structural point: dual points s, 3/s have different θ_c, so no duality-invariant feature of Z predicts θ_c. I100 added.
- (r) e535 (paper/drafts_e503_rigorous.md): Theorem 10.7's cover made rigorous by a proven a-priori float64 error bound (E_1 = 1.84e−14, E_2 = 1.66e−14, selftest: observed errors ≤ 0.011·E_d) plus exact-rational disk/direction tests, exact d ≥ 3 exclusion, mpmath.iv for δ. All five §10.5 covers and the 10.7 band: 0 uncovered; worst slack 2.9509e−7 (same cell as the §10.5 referee). Wrong variant [0.7499, 0.7502]: 5120 uncovered cells, all within 6.2e−4 of the real axis. Trusts IEEE round-to-nearest, CPython int division, mpmath.iv outward rounding. DRAFT until the fresh referee (running) reports.
- (s) **M_3(4) = 149** (Homework II.2: not 141). PhD worker (paper/drafts_m34.md, e534 C DFS, all lengths, no stored states): minimal pair x = (1,16,c,26,29,39,64,82,105,145,147), y = (19,22,c,32,67,87,96,102,125,135,149), c ∈ {23,24,25} free tie level; T_0..T_4 = 0, T_5 = 7370411238 (rechecked exactly by me); δ_0 = −18 (Theorem F sharp at k = 4), δ_t = −2; first order-4 pair known. Exhaustive: none at span ≤ 148; 9 pairs up to span 160 (149×3, 154×4, 156, 160). Pruning: normalization, carry integrality per level (contains parity coupling and Theorem F), stop at closure; new state-Chebyshev rule used as cross-check only. Controls: reproduces k = 1, 2, 3 counts and M_3(3) = 63 unique; node counts match e505's independent generator and a second Python DFS; wrong variant δ_0 ≡ 0 mod 54 misses the pairs. Growth 8, 21, 63, 149 (ratios 2.63, 3.00, 2.37) does not separate CONJ E from polynomial. Upper bound exact; lower bound VERIFIED pending the fresh referee (independent search running).
- (r, later) e535 review: HOLDS WITH CAVEATS; CORRECTION (underflow justification) fixed with an additive 2^−1000 budget, soundness asserts made -O-proof; all covers rerun: 0 uncovered, same slacks. **Theorem 10.7: rigorous computer-assisted** (not LEAN). e1_theory, course III.4, artifact updated.
- (t) LEAN: `TangentM34.M34_le` (M_3(4) ≤ 149; the c = 24 pair is IsTangentPair 3 4 10 by decide; `pair4_not_order5`: T_5 = 7370411238). Replay passed. Lower bound stays VERIFIED (e534), referee running.
- (s, later) M_3(4) referee: **HOLDS** (all pruning rules proved; independent search with exact carries, no Lucas shortcut: 0 pairs at S = 148, exactly the 3 at S = 149, node count at S = 150 identical to e534 (2,937,404,762); unpruned brute force matches on small cases; TangentM34 faithful). **Homework II.2 solved: M_3(4) = 149** (VERIFIED lower bound, LEAN upper bound). Course Fact II.1.4, figures (truth table) and Homework II.2 updated; artifact updated.
- (u) PhD, Homework III.3 (mirror-respecting renewal; paper/drafts_mirror_renewal.md, e537). Claims: the asymmetry of f is concatenation (common R step) vs gluing (common U step), not prefix vs suffix; merged path pairs form a free submonoid on irreducibles B = {RR, UU} ∪ B₀ with K = 1/(1 − x − y − B₀), F = x/(1 − y − B₀); B₀(x, y) = B₀(y, x) at E1 and b = −2 (PROVED paper; 0 asymmetric grades up to (17,14)); wrong variants (reversal, rotation) fail. Symmetric truncation X + Y + B₀^W > 1 dominates the e496 certificate; candidate new ranges Q_n(E1) → ∞ on (½, 0.56294] (was 0.5621) and Q_n(g_{−2}) → ∞ on (½, 0.51458] (was 0.51395). DRAFT until the fresh referee (running) checks that the path-grading certificate is a valid lower bound for Q_n.
- (u, later) III.3 referee: **HOLDS WITH CAVEATS** (chain derived independently: weight multiplicative over B-factorization, first return iff no RR letter, truncated family prefix-free genuine merges = input of tendsto_of_table; mirror symmetry PROVED in all degrees via Galois; own code reproduces B₀, all thresholds and both endpoints). Fixes: e537 CERT refuses hash counts; F* wording; endpoint notation. **Homework III.3 solved.** New computer-assisted ranges: Q_n(E1) → ∞ on (½, 0.56294], Q_n(g₋₂) → ∞ on (½, 0.51458]. e1_theory table, course md/html (III.3 + θ_c figure marker), artifact updated; ideas I101.
- (v) PhD, Homework II.3 (paper/drafts_parity_bound.md, e536). Mostly negative: parity as inequalities cannot beat the real relaxation R_3 for k ≥ 2 (LP ceiling with parity-signed masses is exactly 4k² + 3, exact certificates k = 2..5; parity-inequality relaxation adds O(1) per k). New: **Theorem C⁺** N ≥ 4k² + 3 (base q: > 2(q−1)k² + 2), by a Chebyshev test bounded on [1, N−1] when |δ_t| = 2 (PROVED paper, rechecked by me; review pending); it exceeds the course's 'Markov ceiling' 1 + 4k² (Prop II.3.3), whose scope must be restated (P bounded on [1, N]). Parity beats R_3 in a proof only at k = 1 (Prop 2.2) and k = 2 (Prop 4.2, integer carries, N ≥ 20, computer-assisted). Exhaustive tied DFS: **M_3(5) ≥ 136** (> R_3(5) = 109.8; VERIFIED, review pending). Reading (INFERENCE): a bound Ck² with C > 4.4 must use carry congruences at many levels.
- (w) PhD, CONJ E1-a test (paper/drafts_E1a_B0.md, e538, data/e538_*.json). Full-series threshold θ_B of X + Y + B₀ = 1: extrapolations 0.5634–0.5643 (shells rigorous to N = 18, N ≤ 25 under an unproved support cone); root is a pole of K strictly inside B₀'s domain (INFERENCE; g = −1 control is exactly critical and is detected as such). Rate test: direct λ_k (e336, k ≤ 15) vs closed-part Λ_k from exact merges: λ_k < Λ_k at every tested (θ, k), gap shrinking to −2.6e−4 at k = 15; same extrapolation gives direct 0.5640 vs closed 0.5633. E1-a supported to ~5e−4, undecided (VERIFIED numerics + INFERENCE). b = −2 consistent, ±1e−3. Diagonal growth of B₀ not identified. Review pending.
- (w, later) E1-a referee: rigorous θ_c ≥ θ_B, λ ≥ Λ HOLDS; **CORRECTION:** 'λ_k < Λ_k, gap shrinking' is not evidence for E1-a (even the pure closed ratio ζ_k exceeds Λ_k; renewal ratios approach from above); the support cone is **false** (irreducible (20,10) pair, rechecked by me exactly; slope-1/3 pumpable family); 'agreement to 5e−4' withdrawn (direct extrapolation still rising). Corrected headline: E1-a stays CONJ, consistent at ~1e−3 (INFERENCE); θ_B ∈ [0.5633, 0.5643] INFERENCE, rigorous ≥ 0.562955. Open weights o_j look neutral (ratio → 1) to depth 16. Draft corrected in place with a visible CORRECTION block; ideas I102 (min cycle mean of the interior merge graph). Course unchanged (E1-a was CONJ).
- (v, later) II.3 referee: **Theorem C⁺ HOLDS WITH CAVEATS** (N > 2 + 2(q−1)k², M_3(k) ≥ 4k² + 3; citation and wording CORRECTIONs; standard BEK device, low novelty); **CORRECTION to course Prop II.3.3 and (B∞)**: mis-scoped (only for P bounded on [1, N]), the enlarged one-polynomial class stops exactly at 4k² + 3 (LP certificates rechecked); Prop 4.2 (k = 2, N ≥ 20) HOLDS; **M_3(5) ≥ 201** (independent exact-carry DFS to S = 200, VERIFIED). Homework II.3 answered mostly negative. Course md/html (II.3.3 correction, (B∞), walls figure, Homework II.3) and artifact updated.
- (x) LEAN: **Theorem C⁺** `TangentCPlus.M3_cplus` (IsTangentPair 3 k t x y, 1 ≤ k ⇒ 4k² + 3 ≤ max(x_t, y_t)), `cplus_q` (q ≥ 3: 2 + 2(q−1)k² < N), `cplus_abstract`, `cheb_gap` (T_k(1+s) − T_k(1−s) ≥ 2k²s for all s ≥ 0, joint induction on the recurrence). Replay passed (rerun by me). Audit TangentCPlusAudit: instances at the minimal pairs k = 1..3 and a base-4 pair; wrong variants proved false (4k²+5 at k = 1; (2k²+1)s; lower points allowed up to N gives a counterexample, so the gain is exactly the letter gap); e539 fractions check passes. Prior-art grep: El Jaouhari repo not on this machine; method is the standard BEK stretched-T_k device (low novelty). Fresh-agent weakness check running.
- (x, later) TangentCPlus fresh statement audit: **HOLDS** (faithful IsTangentPair, non-vacuous via exists_pair, no hidden hypotheses, no ℕ-subtraction traps; k = 1 abstract constant sharp). Added its wrong variants `cplusq_plus4_fails`, `abstract_2q_fails` to TangentCPlusAudit (replay passed). **Theorem C⁺: LEAN.** Course md/html and draft labels upgraded; artifact updated. Open: +3 vs +4 sharpness.
- (y) e542 / drafts_parity_bound §C⁺⁺ (by me, prompted by user pushback on idle ticks): sharp form of C⁺. A top-gap-2 pair needs J_k(2/(N−2)) < 1 with the exact jump J_k(s) = T_k(1+s) − T_k(1−s), so M_3(k) ≥ N*(k); N*(k) = 4k² + 3 for k ≤ 9, exceeds it from k = 10 (404, 580, …, 160445 at k = 200); asymptotically (4/v*²)k² = 4.01105k², cosh v* − cos v* = 1 (PROVED paper sketch; numbers VERIFIED). Settles +4 for k ≥ 10. Small gain; far from 4.4. Review pending.
- (y, later) LP ceiling of the whole one-polynomial class at large k (e542 lp, Chebyshev basis; VERIFIED float): 404, 906, 1608, 3613–3616 at k = 10, 15, 20, 30, vs N* = 404, 905, 1607, 3612, so stretched T_k is optimal up to O(1) and 4.01105 is plausibly the method's asymptotic constant (INFERENCE). **CORRECTION:** e536's binomial-basis LP is numerically wrong for k ≥ 15 (feasible at N = 880 < Lean bound 903 at k = 15); earlier claims (k ≤ 5, exact certificates) unaffected.
- (y, later) C⁺⁺ referee: C⁺⁺ HOLDS WITH CAVEATS (now rigorous asymptotics via J_k ≤ cosh v − cos v; +4 PROVED for all k ≥ 10, not uniform). **CORRECTION:** my LP reading was wrong: exact L_1 ceilings 404, 906, 1608, 3616 (k = 10, 15, 20, 30; computer-assisted exact) beat C⁺⁺, excess ≈ 0.004k² from parity + box together; 'parity inert beyond k ≤ 5' and '4.01105 is the method's constant' retracted. New exact bounds: M_3(15) ≥ 906, M_3(20) ≥ 1608, M_3(30) ≥ 3616. Course md/html II.3 update corrected; artifact updated.
- (z) Chapter IV draft 'The geometry of collisions' (paper/drafts_chapter4.md, 518 lines; writer agent): IV.1 paths, IV.2 mirror as reflection, IV.3 atoms (irreducible collisions), IV.4 the locus Z, IV.5 the state machine (I102 kept OPEN; unreviewed e540 note in a 'stop press' box), IV.6 two worlds (archimedean ceilings vs carries, with today's CORRECTIONs), IV.7 what the geometry might be (SPECULATION), Homework IV, source map. Label-audit referee pending; not yet merged into the course.
- (z, later) Chapter IV referee: **READY AFTER FIXES**; all 14 fixes applied. Worked examples recomputed exactly. Downgrades: 'mirror-invariant features cannot predict θ_c' → INFERENCE ('unlikely'); B3 O(m) ladder only k ≤ 3. Missing hypotheses added (|δ| ≤ D in Lemma 2.4; pruned pairs for the ±3^{L−2} constant term); index S′_l fixed; Prop IV.6.2(1) self-contradiction fixed, and the same reconciled in drafts_parity_bound with a CORRECTION line. R5/shell-2 settled: not 3/s-images, but graded tables transposed via the path complement (VERIFIED T ≤ 17, unexplained). Next: merge into the course md + html.
- (aa) e543: R5 / shell-2 graded merge tables are exact transposes for all T ≤ 21 (3,027,728 merges each at T = 21, 0 violations; VERIFIED), extending the Chapter IV referee's T ≤ 17. Not from the roots: different cubic fields (disc −3·109 vs −3⁴·31, no isomorphism), not 3/s-images. Reversal acts as (x, t) ↦ (1/x, 1/t) on D(x, t) with t = 3 as a variable: I103 (two-variable collision variety). Worker launched to find the identity.
- (bb) Devil's-advocate review of my "root-tree bookkeeping" framing (Lemma D via Σ over collision roots of ball measure × per-root atom-series gain): **RESTATEMENT + DEAD.** (1) is CONJ OL / overlap_locus §6, §12; (2) is the §13 bump law; (3) is the §14 ledger, which diverges for every θ > ½ and contradicts Theorem A at 3/5. The rigorous version is wall.md §1/§4c/§6–§7, ending at CONJ Rep = W_D. About 70 % of the relevant charge sits in root-free balls (e404d). **CORRECTION** (to my message): θ_c(−1) ≈ 0.50024 is the coset-charge threshold; pointwise Q_n(−1) → ∞ for every θ < 1. Only new minimal claim: CONJ SF (finitely many strong roots ≠ −1 at fixed θ > ½), which adds nothing toward Lemma D. Not pursued.
- (cc) I102 worker (paper/drafts_merge_graph.md, e540; DRAFT, review pending): merge state graph at E1 is **infinite** (Thm 3.1, computer-assisted exact: interior set = admissible lattice for |d| ≤ 1; CONJ A for all d). So no finite transfer matrix / exact θ_B. Correct state is step-synchronous (d, G), not (δ, F). Box transfer matrices give candidate certified θ_B ≥ 0.56361 (E1; was 0.56294) and ≥ 0.51621 (b = −2; this is above e538's direct θ_c estimates 0.5145–0.5153, so those extrapolations are biased low). Pure RR/UU loops forbidden (PROVED paper); slopes b/a ∈ [1/3, 3] on boxes (VERIFIED). −1 control: finite per d, critical 1-D walk.
- (dd) Critical-line worker, Chapter I open problem 7 (paper/drafts_critical_line.md, e541, data/e541_*; DRAFT, review pending): the model slope at θ = ½ in closed form, c₁ = ½∏_{j≥0}(1 − 16^{−3^j}) = 0.4686356 (shell 1), c_s = (5/3)^{s−1}c₁. Exact shell means over all g mod 3¹²: 0.470046 (shell 1), ratio to the model 1.003–1.014 rising with s. Per-g slopes σ(g) converge but are **g-dependent** (sd 0.082; a low-digit function: g mod 3⁶ explains 97 %). "≈ 0.47" is the shell-1 mean, not universal. A.e. linear growth PROVED (paper) conditional on LE at θ = ½; mean convergence CONJ.
- (ee) Chapter IV 'The geometry of collisions' merged into the course (md verbatim from the refereed draft, minus its review footer; html in the course voice with 3 new JS figures and 3 downscaled e508 images, paper/figs/ch4_*.png). Label audit of the html paraphrase against the md: all 17 theorem tags match. shot.js: scrollWidth@400 400, errors []. Artifact updated.
- (ff) Critical-line referee: model closed form, lag decomposition, exact shell means HOLD (independent exact code mod 3⁸); Prop 3.1 and g-dependence of σ HOLD WITH CAVEATS; the 'covariance/feedback' reading of the 0.3 % excess FAILS (mean-bias E_sλ_k − M̄_k dominates at every k ≤ 10): CORRECTION lines added, review appended to drafts_critical_line.md. Course open problem 7 can be updated: linear growth with a g-dependent slope (VERIFIED, n ≤ 16), shell-1 model slope ½∏(1 − 16^{−3^j}) (PROVED paper), a.e. statement conditional on Σ E|λ_k − 1| < ∞.
- (gg) Lean: experiments/lean/TangentMirror.lean (course Theorem IV.2.2, Homework IV.4(a)): vsum_tau (two-variable mirror identity Π_{τp}(x,y) = x^{#U}y^{#R}Π_p(1/y,1/x)), vsum_tau_t (course form with x = 3/t, y = 1/t), merge_iff_tau (equal-content merges at t ↔ mirrored merges at 3/t), tau_tau, tau_append_R/U (concatenation ↔ gluing), example_E1. Audit file TangentMirrorAudit: wrong_noswap, wrong_reverse_only, merge_nontrivial. Replay PASSED for both (standard axioms, leanchecker). e545 fractions audit: identity on 2047 paths, both wrong variants fail on 2046. Prior-art grep: none (El Jaouhari AffineReverse is list reversal of affine weights, not the grid reflection). Fresh statement audit pending. Scope: the Π-level identity only; Lemma IV.1.2 (W ↔ Π) is not ported.
- (hh) R5 / shell-2 worker (paper/drafts_two_variable.md, e544; DRAFT, review pending): the transposition comes from the curve F₁ = x³ + (1+t)x² + tx + t (R5 at t = 3), whose path-complement image t³F₁(x/t, 1/t) = x³ + (1+t)x² + tx + t² is shell-2 at t = 3. Complement, reversal and mirror form a Klein group of monomial maps on (x, t); only the mirror preserves t = 3. Transfer theorem (PROVED paper): saturated points on image curves have related tables. Saturation VERIFIED T ≤ 20 at all four points of the R5 group. Three cubic groups of four found; no admissible equal-table pair. CORRECTION to the Chapter IV referee: the complement maps R5 classes onto shell-2 classes (not onto x³+x²+4x+3, which is reached by reversal).
- (ii) TangentMirror statement audit: **HOLDS WITH CAVEATS.** vsum = course Π, tau = τ, vsum_tau_t is exactly the display (hypotheses t ≠ 0, 3 ≠ 0 necessary, not vacuous). merge_iff_tau is the pair-level (vertex-sum) part only; the count form c_{L,E}(g) = c_{E+1,L−1}(3/g) needs the word↔path encoding, Lemma IV.1.2 and counting, not in Lean. Header wording fixed; audit gains merge_positive (RUU/UUR at t = −1, mirrors at −3); replay PASSED again. Course Theorem IV.2.2 now labelled LEAN for the path-level identity with the audit's scope sentence; count form stays PROVED (paper). Homework IV.4(a) partly done. Artifact updated.
- (jj) Two-variable draft referee: Klein group and identities HOLD; transfer theorem HOLDS WITH CAVEATS (correct, nearly tautological; curve merge set = divisibility in Q[X^±,Y^±]); saturation computations HOLD (independent lift check T ≤ 16); scans HOLD WITH CAVEATS (24 matches = 3 Klein orbits; empty-table pairs skipped). **CORRECTION** to (hh): the 'new prediction' R5 = f₃ equal tables is not new (f₃ is the 3/s image of shell-2; follows from e543 + Thm IV.2.2); and the 'CORRECTION to the Chapter IV referee' was against a relayed summary, the repo already said 'path complement'. Principle softened to a working hypothesis (one admissible instance). Label for the mechanism: PROVED (paper) given CONJ S-R5 (saturation for all T), VERIFIED to T = 20.
- (kk) I102 referee: certified ranges HOLD WITH CAVEATS (b = −2 (½, 0.51621] reproduced exactly; E1 (4,1024) box gives (½, 0.56352]; the 0.56361 box not rerun by the referee, rerun by me in progress); Theorem 3.1 HOLDS WITH CAVEATS (merge language not regular; rationality of B₀ open); pure-loop exclusion and Φ HOLD. e538's direct θ_c estimates at b = −2 are biased low by ≈ 0.9e−3. Five CORRECTION lines and the review added to drafts_merge_graph.md.
- (ll) Rerun of the E1 headline box (sym D = 4, R² = 4096) by me: CERT OK on [½, 0.56361], 16 cells, min margin 9.696e−6, 356 s (same code as the worker; the referee validated the code path at smaller boxes). Course Fact IV.3.8 updated with both box ranges: Q_n(E1) → ∞ on (½, 0.56361], Q_n(g₋₂) → ∞ on (½, 0.51621] (computer-assisted, reviewed; not LEAN). Artifact updated.
- (mm) Course split into four artifacts, one per chapter, in the folder 'Tangent pairs course' (user request: the single artifact was too big). Source of truth stays paper/tangent_pairs_course.html; paper/split_course.py generates paper/course/ch1..ch4.html (shared head, per-chapter title and search meta, a chapter bar, only that chapter's figure scripts, cross-chapter anchors rewritten to the other artifact's URL#anchor; URLs and slugs in paper/course/urls.json, slugs.json). All four pass the browser check (scrollWidth@400 400, errors [], no empty figures, no raw math). Chapter I lives in the old artifact d27cb1c2 (renamed 'Chapter I. Tangent pairs at minus one'; its Chapter IV images removed); II 9fdfaa33, III aecdcc8a, IV b53e6381 (with the three figs). Workflow from now on: edit the combined html, run split_course.py, check, update the changed chapter artifacts.
- (nn) Pure math, Homework IV.6 (no-merge radius off the real axis; paper/drafts_imaginary_radius.md, e546; DRAFT, review running). Prop A: a purely imaginary conjugate with |s| ≤ √3/2 excludes merges (residue classes mod 4; class bound S_c = R^c/(3 − R⁴); the d ≡ 0 mod 4 case gives (4R² − 3)(R² + 1) ≤ 0). Sharp via letter scaling W_{mu}(x) = W_u(x^m) applied to the −3/4 family (exact sign change). Prop B: |arg s ∓ π/2| ≤ 0.08, |s| ≤ 0.8 ⇒ no merge (perturbation with explicit Lipschitz constants; tightest margin +0.0075 at d = 4; fails at α = 0.1). Corollary C: r(2πj/m), r(π(2j+1)/m) ≤ (3/4)^{1/m}. Brute force T ≤ 12 (307,586 pairs) consistent. Prior-art grep: none.
- (nn+1) Homework IV.6 review (fresh referee): no claim FAILS. Fixes applied to drafts_imaginary_radius (r_k ≥ k IS used: CORRECTION; r(φ) definition: CORRECTION; 'first direction-dependent result' → first radius > 3/4 off the real axis: CORRECTION; mechanism upgraded to PROVED (Prop 10.4 at t = −R²); non-constancy of r is VERIFIED only). New from review: admissible non-vacuity (x⁴ + 5x² + 3, conjugates ±0.835i, root ≡ 2 mod 3); doubled family B gives no admissible point for m ≤ 7, so admissible sharpness is open. Labels: Prop A, letter scaling, Prop B PROVED (paper); sharpness PROVED (paper) given family B. Course IV.4 + Homework IV.6 updated, Chapter IV artifact updated. e546 wrong variant made real. Also started drafts_ring.md (Homework IV.7, Jensen count; review pending) and dispatched three PhD students (IV.3 test case M_3(3) ≥ 40 by carries; IV.1 d unbounded + B₀ slopes; radius at roots-of-unity angles).
- (nn+2) Abelian-variety question (user): does F_3 arithmetic hide in the collision locus? Test e548: irreducible factors of D = W_u − W_v (pruned pairs, T ≤ 9) that are 3-Weil (Frobenius of abelian varieties over F_3, Honda–Tate), against the same construction with 3 → 5 (5-Weil). Result VERIFIED: q = 3 gives 27 Weil factors of 1610 (8.1 % of incidences), q = 5 gives 24 of 1611 (6.0 %). The big ones are q-uniform: x² + q (125 vs 123 pairs), x² + x + q (30 vs 30; E1 is its q = 3 member), x⁴ + q² (23 vs 23), x⁴ + qx² + q² (20 vs 20), x⁶ + x⁵ + q²x + q³ (2 vs 2). So E1's 'elliptic curve over F_3' reading is the q = 3 specialization of a two-variable identity true for every q: DEAD as arithmetic. A q-Weil factor is just a mirror-invariant factor (x ↦ t/x) with no real roots. The q = 3 excess: families crossing the Hasse bound only for small q (x² + 3x + 3 in 84 pairs = x² + qx + q, Weil iff q < 4; x² ± 2x + 3, x² − x + 3, x² − 3x + 3). Possible thread (INFERENCE): the special role of 3 is q < 4, the same inequality behind A₂ < 1 ⟺ θ > ½ (Σ4^{−a} = 1/3)? Unchecked. Prior-art grep: none.
- (nn+3) Homework IV.7 first half: ring concentration PROVED (paper) for the pair-weighted root measure μ_T (drafts_ring, e547, e549). Fresh referee: HOLDS WITH CAVEATS, no step fails; it is a routine corollary of Hughes–Nikeghbali 2008 (two-sided Jensen count, SOURCED) + Erdős–Turán; new input only that the √3-rescaled log-coefficient profile is a random-walk bridge (J = O(√T)). CORRECTIONs: μ_T and class now defined; off-centre radius is 3^α (was garbled); course IV.4 data (e508, distinct polynomials) are NOT evidence for it; e547 checks at T ≤ 14 do not test the theorem (Jensen bound vacuous there). Pre-registered non-overlapping controls 3^{1/4}, 3^{3/4} FAIL 'must not grow' at T ≤ 13 (0.132 → 0.138; pre-asymptotic). Large-T Monte Carlo e549 (150 pairs/T): √3 band 0.46, 0.62, 0.75, 0.85 at T = 30, 60, 120, 240; controls all decrease; pre-registered test PASS. Course IV.4 + Homework IV.7 updated, Chapter IV artifact updated. Open: distinct-root measure, connectedness.
- (nn+4) Homework IV.3 test case (lab worker A; drafts_m33_carries.md, e550): claimed PROVED (paper) M_3(3) ≥ 41 > 39.57 without exhaustive search: no order-3 pair of span 39 (exact deficit budget from the C⁺ test polynomial + parity tie + orientation lemma + Theorem F + two-sided linear carry bound) or 40 (~15 cases, 3 ∤ g_0). Uses no carry congruence at L ≥ 1. e550: 125 exact checks PASS (rerun by me); pruned tree cross-check finds nothing at N = 39..43 (check only). Matches, not beats, the parity-shadow / Theorem-F relaxations (≈ 40.3, 40.8). Fails at N = 41. DRAFT; fresh review launched.
- (nn+5) I106 rationality test of B₀ (drafts_B0_rationality, e551; the 'Frobenius' question). Exact mod-p linear algebra on the E1 window (377 coefficients): no rational relation with deg P ≤ 8 (deg Q ≤ 12), no algebraic relation of degree 2–4 (coefficient degree ≤ 5) or 6 (≤ 3). Nullity 0 mod p ⇒ no relation over ℚ: computer-assisted exact exclusion for those sizes. Controls pass: g = −1 not rational but algebraic of degree 2 at d = 3; synthetic rational found at d = 3. b = −2: same exclusions for degree ≤ 3; its degree-4/6 nullities are window artifacts (B₀⁴ has 2 window entries). INFERENCE: no small finite transfer operator at E1; D-finiteness untested. Review launched.
- (nn+6) Homework IV.1 (lab worker B; drafts_merge_slopes.md, experiments/e552_merge_slopes/; DRAFT, review launched). Claimed: (a) d is unbounded on merges, PROVED (paper): ladder atoms A_k = (RU·UU·RR)^k (UR·UU·RR)^{k−1} UR (block UU·RR returns (d, G = 0) because g² + g + 3 = 0); (b) the conjectured extreme slopes 1/3, 3 are FALSE (computer-assisted exact, pumpable cycles at gaps −9, 14, −83, 73 with slopes → 1/4, 1/5, 1/6, 1/8, mirrors 4..8); Theorem 2 (PROVED paper): a ≤ 4b² − b − 3 and mirror, so rows/columns of B₀ are finite; Theorem 3: rows a = 2, 3, 4 exactly (Fact IV.1.4, f_{3,E} → PROVED computer-assisted). CONJ C1: extreme slopes 0 and ∞. Reruns by me: check_all, check_families PASS; check_bound 14: 342 atoms, 0 violations, wrong variant fails on 24; rows 3 PASS. FLAG: e538's N ≤ 25 extrapolation assumed the support cone a + 1 ≤ 2b, b + 1 ≤ 2a, which the slope-1/3 family violates at (85, 33); whether it fails already at a + b ≤ 25 is for the referee. No CORRECTION applied to drafts_merge_graph or the course until review.
- (nn+7) I106 review (fresh referee): core HOLDS, reproduced exactly over ℚ with independent code; mirror-free and strip-free; one dependency (e537 DP, brute-force-confirmed to total degree 17). CORRECTIONs: 'over-determination ≥ 150' inflated (effective 78–107); D-finite test IS feasible (run: E1 and b = −2 have no x-annihilator up to order 4 / small degree; −1 control found at (2, 4)); univariate-slice 'next test' is weaker than what was done; Frobenius reading relabelled SPECULATION. Extended exclusion (mirror needed): no rational relation up to (14, 16) at E1. b = −2 degree-4/6 nullities = zero-column count exactly. Reviewer scripts brought in as e551b, e551c. e551 printout fixed. Label: PROVED, computer-assisted exact, not LEAN.
- (nn+8) Homework IV.6, admissible sharpness of √3/2 on the imaginary axis (e553; drafts_imaginary_radius §5). Reduction PROVED: an irreducible factor with an imaginary root is even, so an admissible g forces merges at both g and −g. Data VERIFIED: T ≤ 12: 44 even factors with imaginary roots, 1 admissible (|s| = 1.180); T ≤ 14: 203, 2 admissible, least admissible 0.9468 (pair (1,6,2,5)|(7,4,2,1)). Near-extremal factors have h ≡ y^j(y − 1)² mod 3 and fail Hensel. Control: doubled family-B factor non-admissible. Rare but falling: no evidence of a gap above √3/2. Open.
- (nn+9) Homework IV.3 test case SOLVED after review (drafts_m33_carries): fresh referee, the proof HOLDS (Theorem 1 no span 39, Theorem 2 no span 40, M_3(3) ≥ 41; PROVED (paper), finite case tables exact-checked twice). Fixes applied: mechanism line heuristic; 3^t ≥ 1/κ; script names (e550, e550_numbers40/41); level t−2 table printed in the note; (L4) is PROVED from LEAN ingredients, not one Lean theorem. Independent exhaustive C search (e550b, no structural assumptions): 0 pairs for N ≤ 62, the unique known pair at 63; rerun by me at N = 39, 40: 0 pairs. Lemma-only tree e550c. Course Homework IV.3 + Chapter IV updated.
- (nn+10) Homework IV.6 follow-up (lab worker C; drafts_ray_radius.md, experiments/e554_ray_radius/; DRAFT, review launched). Claimed: Prop A₃ PROVED (paper), r(π/3) = (3/4)^{1/3} = 0.908560 sharp (functional w = 1, d = 6 gap exactly 0, sharp by letter scaling m = 3); exact linear certificates and an exact branch-and-bound give r(φ) ≥ 0.905 (2π/3), 0.9302 (π/4), 0.9305 (3π/4), 0.917 (π/6), 0.9025 (5π/6), all > √3/2; Lemma O: no linear functional reaches (3/4)^{1/3} at 2π/3; near-merges (mpmath 60 digits) 1e−8 off the rays π/4, π/6, 5π/6 below the scaling bound, so Cor C is not the robust radius there (INFERENCE on the closures). Rerun by me: check.py 12 ALL CHECKS PASSED.
- (nn+11) Homework IV.1 after review (drafts_merge_slopes): every main claim HOLDS. d unbounded on merges PROVED (paper); slopes 1/3, 3 REFUTED (computer-assisted exact; explicit atoms (499, 166), (3672, 873)); bound a ≤ 4b² − b − 3 PROVED (paper); rows 2–4 PROVED (computer-assisted, independent enumerator). Referee's exhaustive cone check: 0 atoms outside the strict cone for a + b ≤ 25 (so e538's shells ≤ 25 are complete: CORRECTION in drafts_E1a_B0, reversing its 'not complete' line); first violation at a + b = 27, 160 atoms of content (18, 9): CORRECTION to course Fact IV.5.1 ('only at a + b ≥ 30'). CORRECTIONs also in drafts_merge_graph §5 (slope CONJ refuted). Course Fact IV.1.4 (row a = 2 PROVED), f_{3,E}, Homework IV.1, Fact IV.5.1 updated; Chapter IV updated. Reviewer scripts review_cone_check.py, review_explicit.py in e552_merge_slopes/.
- (nn+12) Ray radius after review (drafts_ray_radius, e554): no claim FAILS. Prop A₃ r(π/3) = (3/4)^{1/3} sharp PROVED (paper); Props C, D computer-assisted exact (top 2π/3 cell not independently rerun); robust-radius statements INFERENCE. Label fixes applied. Course Homework IV.6 Update 2 + Chapter IV updated.
- (nn+13) CORRECTION (chat claim, 2027-01-02): I suggested the steep-cycle gap progressions −3 + 11ℤ, −9 + 44ℤ (drafts_merge_slopes) reflect disc(ℚ(√−11)) = −11. They don't: 11 = ord₂₃(3) (norm-23 modulus) and 44 = lcm(ord₅ 3, ord₂₃ 3). Dead.
- (nn+14) I107 SPECULATION (horocyclic product). Merges at g = relations F_u = F_v in the 2-generator affine semigroup ⟨z ↦ z/g, z ↦ (1 + 3z)/g⟩ (PROVED one line: Horner + equal linear parts). At E1 this sits in O_K[1/3] ⋊ ⟨g, 3⟩, K = ℚ(√−11), 3 split; natural geometry = horocyclic product of hyperbolic space (complex place: g = √3·irrational rotation, cos α = −1/(2√3)) and two 3-adic trees, product formula = height-zero condition. Consistent: θ = ½ = zero archimedean drift; Garsia criticality = product formula. Kill test: predict θ_c(E1) ≈ 0.564 from drift/entropy of the walk. Prior-art grep (horocyclic, Baumslag, lamplighter): none; affine groups over ℤ₃ and the solenoid are in the repo.
- (nn+15) I107 kill test (paper): the natural balance 'collision entropy of the group walk = 𝔭-adic contraction log 3' is, since exact group coincidences are exactly merges, C_n = Σ_E c_{n,E}(1−θ)^{2n}θ^{2E} ≈ 3^{−n}, i.e. divergence of K(X, Y), X = 3(1−θ)², Y = θ²: the renewal threshold θ_B (PROVED, one line). So the horocyclic picture reproduces CONJ E1-a's θ_B and predicts nothing new: RESTATEMENT at this level. What it does give (INFERENCE, reformulation only): Q_n counts walk pairs that land 3^{−n}-close in the 𝔭-tree factor, merges are pairs equal in all three factors, and E1-a asks whether tree-close-but-unequal pairs matter. Not killed, not predictive. Next: pictures of the three shadows for the user.
- (nn+16) e555 / e555b (pictures, for the user; no new claim). Merge share among all words of total T, exact in Z[g]: E1 310/512, 3137/4096, 13717/16384 (T = 10, 13, 15); twin x² − 2x + 3: 80, 1196, 6209; controls x² + x + 5, x² + x + 7, x² + 2: 0 at every T (VERIFIED). So at E1 merging is the typical behaviour of a word. e555b draws merging pairs as two walks z_k = Σ_{i<k} 3^i g^{−S_{i+1}} in C: each pair meets in the plane mid-word while carrying an exponent debt (e.g. 12 vs 31: g⁻¹ + 3g⁻³ = g⁻³ + 3g⁻⁴ ⟺ (g − 1)(g² + g + 3) = 0), then repays it: this is the (d, G) step machine of drafts_merge_slopes drawn geometrically, not new. The tree-panel rendering of e555 is uninformative (values at the ḡ place are highly 3-divisible). Figures paper/figs/e555_shadows_T15.png, e555b_merge_walks.png.
- (nn+17) Admissible sharpness of √3/2 on the imaginary axis (drafts_imaginary_radius §6, e556, e556b; DRAFT, referee running). Splice via the concatenation identity W_{uu'} = x^{T'}W_u + 3^L W_{u'}: ingredient (4,1,2)|(1,5,1) (cubic y³ + 2y² + 3y + 3 with a Hensel root ≡ 1 mod 3), middle 1^k, family B tail, all letters doubled. Existence of the imaginary root → i√3/2 and of the Hensel root ≡ 2 mod 3 for all m: PROVED (paper, sketch for the complex side). Same irreducible factor: VERIFIED exact for m = 2..10 (k = 12), |s| − √3/2 = 2.4e−3 … 3.5e−9; wrong variant k = 0 not admissible. So the admissible radius ∈ [√3/2, √3/2 + 3.6e−9] (computer-assisted exact); = √3/2 under CONJ irreducibility of P_m/(y(y−1)^j). Trap noted: y = 1 is a root of every equal-L pair polynomial.
- (nn+18) Admissible splice after review (drafts_imaginary_radius §6): no substantive claim fails. Typo y^{k+2m+7} → y^{k+2m+5}; c = v₃(D₁′(α)) = 4, k ≥ 6 suffices, α′ ≠ 1 line added; complex side written out (PROVED (paper)). Referee certified h_m = P_m/(y(y−1)) irreducible by mod-p degree sets for m = 2..48 (e556_review/r4.py, I reran m = 44..48): admissible radius ∈ [√3/2, √3/2 + 8.4e−37], computer-assisted exact; = √3/2 under CONJ (same factor for infinitely many m). CORRECTION: the previous entry's 'm = 2..10 at k = 12' overstated what e556 ran (P level m = 2..8; x level m = 2, 4, 6, 8, 10). 'Long words are needed' relabelled INFERENCE (m = 3, k = 2 works at length 11). Stale §2/§4/§5 lines given forward pointers and a CORRECTION.
- (nn+19) Block lemma (PROVED, one line from the concatenation identity): if (b, b′) merge with equal (L, T) then (abc, ab′c) merge. Corollary (PROVED (paper)): at E1 the share of words of total T with a twin → 1 (every word containing 122 or 311 has one; a random composition contains 122 with probability → 1 exponentially). Data: containing one of the three smallest blocks (122|311, 123|312, 222|411) explains 0.393 / 0.492 / 0.551 / 0.627 / 0.709 at T = 10 / 13 / 15 / 18 / 22, against the observed 0.605 / 0.766 / 0.837 at T = 10 / 13 / 15. Teaching point: word share is not the L² question (pairs weighted by X^L Y^E). Dispatched: student A (step machine as transfer operator vs θ_c(E1)), student B (admissible π/3 via splicing, root ≡ 8 mod 9), student C (irreducibility of splices), course writer (new Chapter IV lecture on gluing words + Homework V).
- (nn+20) Students B and C reported; course writer delivered Lecture IV.8 draft + Homework V. B: admissible π/3 radius in [(3/4)^{1/3}, +1.2e−45] (front pair (1,3)|(3,1), root −1, tripling; m ≤ 60), 2π/3 upper bound admissible via tripled family A. C: Newton polygon (coprime long segment for m ≡ 3, 5 mod 6) + height bound ⇒ same factor for m ≥ 118, so the admissible imaginary-axis radius is exactly √3/2 (DRAFT). I checked C's closed form (m ≤ 24) and polygon (m = 3, 5, 9, 11). All three sent to fresh referees. CORRECTION (I108, course Update 3 html): the 3^L term dominates only in the plane; 3-adically the front term dominates.
