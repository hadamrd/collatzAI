# 11. Dead ends and corrections

This chapter collects what failed: refuted ideas, killed routes, retracted closures and visible CORRECTION lines.
Each entry says what was claimed, what killed it, the lesson, and where to read more.

**Nothing here proves the Collatz conjecture**, and nothing here was ever claimed to.

How to read the tables:
- "Claimed" gives the original claim with its original label, as far as the source states it.
- "Killed by" names the experiment, review or counterexample. "Review" means a fresh-agent review unless stated.
- Labels are copied from the sources. A "dead" route may still have left true lemmas behind; they are noted.
- Pointers: (LOG date) is `paper/LOG.md`; § numbers refer to the note named.

---

## 11.1 The counting side and cycles (2026-11-30 to 2026-12-17)

| Claimed | Killed by | Lesson | Source |
|---|---|---|---|
| I2: a 2-adic divergence squeeze | The integer's size *is* the orbit value; leak 0.05 bits/step (Exp 1) | Tautological size arguments | ideas.md I2 |
| I3: amplify a single cycle | Rotations and repetitions give equivalent constraints (VERIFIED algebra) | Repetition adds no information | ideas.md I3 |
| I5: one-sided majorant with spectrum on the resonances | LP bound ≈ 11·C/\|Ω\|, and a random Ω does as well (Exp 6, L ≤ 14) | The uncertainty floor wins | LOG 2026-11-30 (Exp 6); ideas.md I5 |
| I9: few defects ⇒ short S-unit equation ⇒ Baker/LLL | Exp 9: median B/k = 0.36; only 1.4 % of shapes have B/k < 0.01 | Survivors are not near-Sturmian | LOG 2026-11-30 (Exp 9); ideas.md I9 |
| Square-root cancellation can certify a zero cycle count | External critique, accepted in full | Exactness needs algebra or size | LOG 2026-11-30 (critique) |
| Wirsching (⋆1) false because classes are empty near k = ℓ | Classes are empty only for k < ℓ + 5, a constant offset | RETRACTED first reading | LOG 2026-11-30 (Exp 12) |
| d ∈ L^p for p < 2.7 at λ = 2 | Exp 17: energy per level stays ≈ 0.28, so d ∉ L² | It counted only the −1 spike | LOG 2026-11-30 (RETRACTION); ROADMAP §4 |
| The residue κ − p₁ is localized at −1 | Exp 20: the −1 ball carries ≤ 1 %, like a control ball | It follows the energy cloud | LOG 2026-11-30; ROADMAP §4 |
| Operator-norm contraction of the level map | Exp 21–22: norms grow; maximizers delocalized, true details sparse | Worst-case vectors are not the law | ROADMAP §4; LOG 2026-11-30 (Exp 22) |
| Local energy at the fixed point governs correlations (H) | Exp 26: Spearman ≈ 0 | (H) split into a spike part and a generic part | LOG 2026-11-30; ROADMAP §5b |
| Sup-norm or LP closure of the correlation transfer | Prop 8: Haar-mass conservation blocks any majorant certificate | Cancellation must be used | ROADMAP §2 P8, §4 |
| CONJ A "probably false" | Deep search to n = 31 showed very slow decay | Back to UNDECIDED; n ≤ 12 was too small | LOG 2026-12-01 (Retraction); ROADMAP §4 |
| Kesten heavy tail: χ vanishes like (½ − ρ) | Median of δ stays about 2 | refuted | LOG 2026-12-05 (cont.) |
| Stepanov/RH template for cycles | Applied honestly, it lands on Baker's method; repetition gives no tower (Obs 18) | WOUNDED, not dead | ideas.md I15 (Stepanov); ROADMAP §1 |
| Pasted "prime number theorem" note: B(n) has a limit | Exp 36: B(n) has a periodic sawtooth, no limit | Corrected after reproduction | LOG 2026-12-15 |
| Pasted analysis: distance of staircase vectors to Λ_u | Every vector is within distance 1 of Λ_u | REFUTED (naive form) | LOG 2026-12-15 |
| CONJ T: max Lmin_n = 2n + O(1) | Record orbits fall below 2n (−11 at n = 39) | RETRACTED the same day | LOG 2026-12-15 (tropical shadow) |
| Closed form b = σ\*√(2/ln 2) for the covering game | Predicts 3.047 at p = 5; data ≈ 3.8 | The p = 3 match was a coincidence | LOG 2026-12-15 (Exp 57) |
| T32 as a thinness bound; "27/13 a record" | External review: it is a reachability bound; AL03 have 29/14 | Wording corrected; contribution is the formal check | LOG 2026-12-16; TLDR_for_review.md |
| "Sign hedging" explains Collatz's uniformity | Signed toy without ×2 is still exponentially thin | Retracted as the whole story | LOG 2026-12-17 (cont.) |
| A multiplicative ladder separates Collatz from the toys | A translation ladder with random offsets looks Collatz-like (n ≤ 14) | RETRACTION of the INFERENCE | LOG 2026-12-17 (cont. 2); TLDR_for_review.md item 5 |
| Q-TRAP: thinness needs a finite trap | θ = 0.15 is exponentially thin, yet `NoTrap.lean` rules out traps | REFUTED (INFERENCE, strong) | LOG 2026-12-17 (cont. 3); ideas.md I24 |
| L² criticality at θ = ½ is "likely new" | Pratiher (slope 0.47) and El Jaouhari had the θ = ½ facts | Literature check before novelty | LOG 2026-12-18 (CORRECTION) |

## 11.2 The overnight queue and the σ side branch (2026-12-18 to 2026-12-19)

The queue (QUEUE.md items 1–217) produced many falsified pre-registrations. A selection, chosen for impact:

| Claimed | Killed by | Lesson | Source |
|---|---|---|---|
| Tao's §6 needs only head fraction log 3/H | It assumed a collision bound beyond injectivity | Tao as written closes only at θ = ½ | LOG 2026-12-18 (night, 3); QUEUE.md item 1 |
| Items 57/63: a "missing lemma" for linear growth at ½ | phase_diagram §1c already had the ladder identity and dichotomy | Self-caught CORRECTION: grep own notes first | LOG, queue item 66 |
| Item 72: D_n is a phase marker | D_n turns positive above ½ after a transient | FALSIFIED | LOG, queue item 72 |
| Conjecture U (ladder comparison) in its all-j form | Exact counterexample at θ = ½ (+0.011148, Fractions) | FALSIFIED, "the important correction of the night" | LOG, queue item 103 |
| H_trunc holds for all m | Eventually false (j = 366 at m ≥ 365, INFERENCE) | Replaced by H_δ with slack | LOG, queue item 112 |
| Item 159: the all-j sup may be unbounded | Item 161/164: near-T₁ plateaus end, heights ×0.745 per k | Withdrawn; 153's → 0.64 restored as INFERENCE | LOG, queue items 159, 161 |
| Items 187–194: candidate mechanisms for the 1 − θ² rate | Loop share, unwinding, walk mixing, translation shells each FALSIFIED | Any proof must use the walk–profile overlap | LOG, queue items 189–194; ROADMAP §5 (item 195) |
| The σ side branch advances the main goal | It is upper-tail only; would not advance (MIN), KL-conj or G | Diminishing returns; branch closed | ROADMAP §5 (item 195) |
| The queue can run unattended | The user flagged a loop: "append new items" fed the queue | Guardrails, then the standard of truth | LOG 2026-12-19 (loop fix) |
| Exp 32: η ≈ 0.15 on levels 7–11 | Exact evaluator: mean 0.096 | Approximate evaluator overestimated | LOG 2026-12-19 (item 198) |
| Doubling: positive infimum at q = 0.7 | 0.96 per doubling is consistent with n^−0.06 | Withdrawn | LOG 2026-12-19, item 207 |
| Doubling minimizer sits at a thin t | It sits at the heavy atoms −1 / −1/2 at every k | "t thin" FALSIFIED; R_k is a spike proxy | LOG 2026-12-19, item 211 |
| Several doubling pre-registrations (R₈/R₅ ≥ 0.8; R₈ ≥ 0.3 at 0.55) | Missed marginally (0.795; 0.259) | Kept as falsified, not re-tuned | LOG 2026-12-19, items 203, 206 |

## 11.3 Bet 1 and Bet 1′ (2026-12-19)

| Claimed | Killed by | Lesson | Source |
|---|---|---|---|
| GC kill test "NOT KILLED" supports GC | Power check: θ = 0.35, 0.38 (where a.c. is false) also pass | The k > n surrogate cannot separate θ₁; GC restated with k ≤ n | bet1_outline.md §5.2 |
| "An l-window suffices" as the gate (A5) | Attack A: GC(ρ) FALSE for ρ ∈ (ρ₁, 2); counterexample n = 300, l = 510 | Gate repaired to GC_G, which reduces to the wall OD | LOG 2026-12-19 (Attack A); gc_attack_A.md |
| Contour route to GC | Attack D: Q ≥ 3^{n−k}A₂^k is exponential; the t-integral is not concentrated | Same wall W_D = OD | LOG 2026-12-19 (Attack D) |
| Entropy can give the F bounds | Attack B: PROVED by example that it cannot (digits mod 9 never uniform) | Reduction B1 bypasses GC but needs CONJ E1 | LOG 2026-12-19 (Attack B) |
| C6 (Σ d_j < ∞) as progress | Audit: it is Part II restated | Restatements are not progress | LOG 2026-12-19 (Audit of B1 and C6); audit_B1_C6.md |
| Varjú / Shmerkin–Solomyak engines transfer | Need λ → 1 or parameter averaging, unavailable | Wall, recorded | bet1_outline.md §6 (Attack C) |
| Route K: Korobov-type bounds give θ₀ | W1, W2 (PROVED): no exponential decay at any fixed θ < 1 | NAMED WALL; needs Diophantine input BB | bet1prime.md; bet1prime_K.md |
| Route W: expand, then Cauchy–Schwarz | W4 (PROVED): R_j ≥ (1−A₂)Q_j, so it never closes | NAMED WALL (W) / CONJ SM | bet1prime.md; bet1prime_W.md |
| Lyapunov functions for route W | Worst-case growth exceeds 1 (INFERENCE) | Worst-case vectors again | bet1prime.md |
| Our headline "Q_n → ∞" is a new result | El Jaouhari's Lean repo already proves it via Tao's mixing | PRIOR-ART CORRECTION: ours is mixing-free | LOG 2026-12-19 |

## 11.4 Bet 2′, the −1 coset and Lemma D (2026-12-19 to 2026-12-21)

| Claimed | Killed by | Lesson | Source |
|---|---|---|---|
| Track R: μ_θ has a rigidity/invariance to exploit | Clear NO: not invariant under y ↦ uy or y ↦ y + t for θ < 2/3 (PROVED in the note) | Identities between maps are not invariances of μ | LOG 2026-12-20 (orders 10); trackR_rigidity.md |
| Track X conjecture on cycle scaling | FALSIFIED both ways (−1/2 anomalous; some cycles typical) | Amended CONJ; track closed with `BetCycles` | LOG 2026-12-20 (orders 10, 11) |
| Track Δ: g² = t + 1 is an overlap curve | It is not; it explains none of the extra curves | The lead's guess was wrong | LOG 2026-12-20 (orders 10, 12) |
| D′ needs the window r ≤ 2s | Correction (PROVED): D′ ⟸ per-shell D by dominated convergence | Wrong regime | LOG 2026-12-20 (main line) |
| CONJ M (−1 is the worst coset) + φ_r → 0 reach ½ | Barrier lemma: −1 never closes on (½, 0.5001492) | The worst-coset route cannot reach ½ | LOG 2026-12-20 (D5 summary) |
| The averaged loss decays at the degenerate rate λ_deg/3 | e239: measured 0.40–0.47 < 0.556 at ½ | Sharp gap closed as NO; CONJ M and worst-coset route dropped | outline §5c |
| W_D′ summability over j is needed | Correction: the j-range is finite; √c·λ < 1 suffices | Stated too strongly | outline §5d (Correction 2026-12-21) |
| Lemma C (class cost) closes the delayed classes | Review FATAL: class cost and window bound are not independent | It is W_D again ("ζ pinned") | outline §5d review |
| Lemma R reduces bulk Lemma D to Lemma T | Review FATAL: h_m counts N₂ entries, so Lemma T ⟺ Lemma D | A real reduction needs a renewal with loop gain < 1 | outline §5d review |
| "1.0138 certified" per level | It had no tail term | Not certified | outline §5d review |
| e259 jet survival η ≈ 0.02 bounds Lemma C | e259 is unconditioned; charged weight sits on tied pairs | Wrong quantity | outline §5d review |
| Commit messages "reduces to Lemma T", "Lemma C margin enormous" | Same review | Overstated; corrected in outline 5d | LOG 2026-12-21 |
| e252 delay-class split | Same-day bug: labels assumed injective | Fixed and cross-checked by brute force | LOG 2026-12-20 (Bug fix) |

What survived §5d: Lemma G and G_j (DRAFT, checked), the N₂-avoiding window bound (VERIFIED), CONJ S1 (outline §5d review).

## 11.5 L² geometry and the LE₂ programme (2026-12-21 to 2026-12-22)

| Claimed | Killed by | Lesson | Source |
|---|---|---|---|
| Exceptional tree has dimension ≈ 0.82 (θ = 0.51) | Fraction decays faster with depth; later shown to be a count decay | CORRECTION; not a dimension | LOG 2026-12-21; l2_geometry.md §7.5; overlap review (LOG 2026-12-21, orders 18) |
| §7.6: agreement with independent Gaussian phases at ½ | Model ingredients fail; agreement is coincidental | CORRECTION | l2_geometry.md §7.7 |
| Dilation hypothesis for lags in shell 1 | Lag correlation ≈ 0 | FALSIFIED | l2_geometry.md §7.7; LOG 2026-12-21 |
| §7.13: ℓ(2) = 1 puts low frequencies on the Poisson peak | Layer spectrum is Haar-flat (±1 %) for every g | CORRECTION of the mechanism | l2_geometry.md §7.14 |
| Height test: small-height generators (2^m, 2^{−1}, 2^{−5}) are slow like g = 2 | All six are typical by k = 15–17; only g = 2 stands out | FALSIFIED by the pre-registered criterion | l2_geometry.md §7.14 |
| Cross-level double resolvent | Overshoots by the CS factor ≈ 1.14 | REFUTED | LOG 2026-12-21 (orders 16) |
| LE₂ via pointwise two-digit averaging | e305: kill criterion met | Fixed-window artefact; a random-phase null shows the same | l2_geometry.md §7.8c |
| I33: LE₂ as an exponential moment of the log-growth walk | E e^{5S} flat at ½ while γ = 0.367; S is a mod-81 class function | Withdrawn | ideas.md I33; l2_geometry.md §7.8c |
| LE₂-W via a 3-adic large sieve (P)+(LS)+(T) | (LS) false per m; after (P), the bound is LE₂-W restated | KILL; large-sieve reduction dead | l2_geometry.md §7.8e; LOG 2026-12-21 (L test) |
| "Class-wise (LS) no easier than LE₂-W" | Rested on w = 4 only; at w = 5–6 the frozen ratio is easier | CORRECTION; obstruction localized to (T) | l2_geometry.md §7.8e (review) |
| (T) "slowly falling" | Median falls, max rises | Two statistics, two trends | l2_geometry.md §7.8e |
| The split (P)+(LS)+(T) is lossless | (T) is U-shaped in w and grows past w ≈ 5 | The split is lossy | l2_geometry.md §7.8f |
| Merged two-sided (LS) | C₁/c₁ = 82, 229, 994 at w = 6 (k = 10–12) | Dead; one-sided form is LE₂-W restated | l2_geometry.md §7.8f |
| Fixed-window LE₂-W is a target | Fails under random nulls too; extreme-value effect | Not viable, even if LE is true | l2_geometry.md §7.8g |
| Data "track independent phases" | The null was unfair; residue energies heavy-tailed, inherited | Withdrawn | l2_geometry.md §7.8g (review) |
| LE₂-H ≈ mean contraction + concentration | Residue variance grows ≈ 2.4× per level, faster than class size | WRONG; LE₂-H implies LE₂, so not easier | l2_geometry.md §7.8g; LOG 2026-12-21 |
| Lemma CE: "what it buys" | It is a Fourier-slice relabelling | Overstated, withdrawn | l2_geometry.md §7.8e; LOG 2026-12-21 (Orders 28 P(1)/P(2), CE review) |
| §7.8h: "ρ = ½ mechanism" along E1 PROVED | It restates "Φ is constant along the branch" | PROVED label withdrawn beyond the identity | l2_geometry.md §7.8h (review) |
| Φ → ¼ exactly along E1 | Crosses ¼ and creeps up (≈ 0.2505) | CORRECTION | l2_geometry.md §7.8h |
| Half-window class max → ½ | Siblings share the class; the family limit is ⅓ | WITHDRAWN | l2_geometry.md §7.8h (review) |
| A sibling shows "600× cancellation" | It is the bulk scale; then the rms figures themselves were wrong | Correction, then correction to the correction | l2_geometry.md §7.8h; LOG 2026-12-21 |
| "LE₂-H max = E1 tree" | Holds only at c = +2; at k = 13 the max is a generic class | Attribution corrected | LOG 2026-12-22; l2_geometry.md §7.8o |
| (P) is not average-only (e340) | Every null reproduces the ⅓ concentration | Withdrawn | l2_geometry.md §7.8l |
| e342: participation × phase is a new reduction | The split is definitional; it is the 7.8e KILL restated | Restatement; CONJ PF ≡ LE₂-H given (P) | l2_geometry.md §7.8m |
| e345: root-class prediction "→ ≤ γ" | No depletion; E1's class shows a parity sawtooth | OVERREACH; withdrawn | l2_geometry.md §7.8o |
| Two-moment / moment hierarchy bypasses Lemma D | Each closure defect is the same covariance | Reformulates, does not bypass | ideas.md I30 |
| k-digit martingale version of dephasing | No easier than Theorem A | Recorded so it is not retried | deep_dive_2026-12-21.md Part 2 |

## 11.6 Deep dive, overlap points, adelic and zeta tracks (2026-12-21)

| Claimed | Killed by | Lesson | Source |
|---|---|---|---|
| H\*: an integer fixed point makes g special | 11/4, 16/5, 25/8 are typical | FALSIFIED | deep_dive_2026-12-21.md Part 2 |
| H\*1 (pre-registered): \|m\| = 1 gives an outlier, \|m\| = 2 not | C1–C3 typical; five of seven D points outliers | FALSIFIED by its own criterion | deep_dive_2026-12-21.md Part 2 |
| β = ρ₀ (decoherence rate) | k = 8..12 ratios ≈ 0.582, not 5/9 | Already superseded | deep_dive_2026-12-21.md Part 2 |
| For g = 2, z\*₁/z\*₂ = −g | It is −g^{−1} | CORRECTION (orders 18) | deep_dive_2026-12-21.md Part 1 §6 |
| "E1 only above 0.51" | L_cert = 4 artefact; R1b certifies 0.5103 at L = 5 | CORRECTION before commit | LOG 2026-12-21 (orders 18) |
| overlap_locus §9: a "kill" by moving points | Logic error: a null set cannot be refuted by moving points | "No invariance mechanism found" | LOG 2026-12-21 (G/T/S re-review) |
| §10: fixed-point kill; supremum 3ρ₀ | Supremum is 1.349 at ½; the kill is invalid | CORRECTION | LOG 2026-12-21 (G/T/S re-review) |
| §14: negative-intercept remark | Registration delay | WRONG, withdrawn | LOG 2026-12-21 (P/B/B2 review) |
| Adelic: "contract at both places"; "independent criticality" | Only on average; same root cause (P = Jacobian) | CORRECTIONs | LOG 2026-12-21 (adelic review) |
| K1 "linear growth" kill | J₂ bound holds unconditionally | The kill was vacuous | LOG 2026-12-21 (tile review) |
| K3 chain refuted | The broken step is two multipliers, not the lattice | Ill-posed, not refuted | LOG 2026-12-21 (tile review) |
| e315: \|μ̂\| ≈ k^{−1/2}, "no L² ⇒ no tile" | e316 (k ≤ 256): \|μ̂\| ≈ k^{−1.3…−1.5} | CORRECTION; speculation unsupported | LOG 2026-12-21 (e316) |
| Tile track via (R) | (R) open and doubtful; probe can only refute | Parked | LOG 2026-12-21 (T; review of T1) |
| Z2: zeta edge in (0, 0.5), predicted −0.16 / −0.25 | Smoother estimator: edge σ₀ ≈ 0 | CORRECTION; INFERENCE pending review | LOG 2026-12-21 (Z2) |
| JT: "fits singularity" | Referee: exact resonant decay ≈ 0.72·k^{−3/2} to k = 2048 | Withdrawn; two readings downgraded to INFERENCE | LOG 2026-12-21 (referee of JT) |
| Z3: D(s) via a log cosh rate | Review: the rate is log b(s) ≈ 0.144s, linear | Withdrawn; Z3 parking recommended | LOG 2026-12-21 (Z3 review) |

## 11.7 The −1 coset after Theorem A_r (2026-12-22 to 2026-12-25)

| Claimed | Killed by | Lesson | Source |
|---|---|---|---|
| I37: near −1, a 3-adic restricted-projection problem | Review: a RESTATEMENT (Lemma CE at −1); not fixed-dimensional | Transfer empty as posed | ideas.md I37; LOG 2026-12-22 (review of I37/I38) |
| e357: ν's energy ratio → A₂ | e358: false for θ > 1/√2 | CORRECTION | LOG 2026-12-22 (e358) |
| ν's energy finite iff θ > ½ | Exact chain to n = 300–400: infinite on (½, θ_c], θ_c = 0.500242 | CORRECTION; the threshold is θ_c | LOG 2026-12-22 (review); ideas.md I37 |
| I38: shell law, CONJ M(s) monotone in s | Mostly a restatement of outline §5b; prior-art grep was skipped | CORRECTION; renamed CONJ Ms | ideas.md I38; LOG 2026-12-22 |
| CONJ Ms | e366 exact window chain: false at θ = 0.5002 | The I38 reduction is dead on (½, θ_c] | ideas.md I38 (CORRECTION 2); LOG 2026-12-22 |
| Averaged nearby fiber at −1 finite above ½ | Same chain: E_u R_∞ = ∞ on (½, θ_c] | Consequence of the ν correction | LOG 2026-12-22 (consequence for e361) |
| half_ae_lq §8: Cauchy–Schwarz bound bounded; mod-6 rule new; "⅓ = W₆/state count" | Bound grows like 1.032^r; rule is prior LEAN (`BetA10b.T3b_imp`); ⅓ is numerology | CORRECTIONs | LOG 2026-12-22 (e372; review of half_ae_lq §8) |
| e386: charged(B) ⊂ charged(−1) gives CONJ M by inclusion | 0 % overlap on shell 1 | CONJ M is not a set inclusion | ideas.md I42; LOG 2026-12-24 |
| e388: the untied rate is κ₀ | κ₀ is a strict lower bound; true 0.821918 at ½ | CORRECTION | LOG 2026-12-25 (review of e388–e390) |
| e389: chain on all c | Missed parity invariant: reachable chain is {c even} | CORRECTION | LOG 2026-12-25 |
| e390: obstruction family (2, −2 + 4·3^u) | It is unreachable; the reachable family is (2, −2 + 8·3^u) | Obstruction stands; scope narrowed | LOG 2026-12-25 |
| e392b: superexponential decay from u = 1 | First run used the unreachable sector; decay starts at u = 3 | CORRECTION | LOG 2026-12-25 |
| e391: neighbours inherit −1's locked pairs | They share only 21–26 % of charged weight | Mechanism refuted | LOG 2026-12-25 (e391) |
| e393/e394: θ_c "proved to within 2e−6" | Only the barrier side was proved | One-sided; later made two-sided by e398 | LOG 2026-12-25 (review of e393) |
| e394: "no coset method of the A_r type reaches −1 at any depth" | Lemma D′ needs only Haar(NC_r) → 0 | Overreach; scope is finite-depth certificates | LOG 2026-12-25 (review of e394/e395); outline §5b |
| e395: equal-run bound is sharp | Sharp only at c = 0, where it is trivial | CORRECTION; replaced by e397's exact law | LOG 2026-12-25 |
| e393 docstring: a monotonicity certificate; header "exact rationals" | Code uses an adaptive grid; header wrong | Annotated | LOG 2026-12-25 (review of e393) |
| e237's printed renewal root | One power of λ too few | Shifts λ by O(1e−7); θ_c unaffected | LOG 2026-12-25 (e393) |
| Untied-rate potentials of finite anticipation | Fail on j-step versions of the e390 family | INFERENCE (e396) | ideas.md I43 |

## 11.8 Pointwise at g = 2 and outside methods (2026-12-22 to 2026-12-24)

| Claimed | Killed by | Lesson | Source |
|---|---|---|---|
| Track V: port Varjú / Kittle–Kogler to g = 2 | Wrong conclusion class (a.c. or L^p, not L²); threshold condition fails | KILLED at scoping | LOG 2026-12-22 (R7(b)) |
| ρ_off(T₂) < 1 at θ = ½ | Q_n(2) → ∞ (LEAN) forces Σ R_m = ∞ | Marginal, not contracting | LOG 2026-12-22 (R9) |
| I41 v1: positive truncated certificate for Q_n(2) | At θ = 0.6 the iterates grow at > 1 for J = 4..7 | KILLED (VERIFIED, e368); v2 lands on W_D | ideas.md I41; LOG 2026-12-23 |
| "One lift instead of the max" as a control | It passes and also grows | Not a valid control | LOG 2026-12-23 (R10) |
| e380: "given polynomial Q, C½ ⟺ J bound" | V ≤ (5/3)^{r−1} trivially | Tautology; C½ restated | LOG 2026-12-23 (review of e380) |
| ATG theorems at p = 2 encode the cycle equation | No direct encoding (INFERENCE, two reads, ≈ 90 %) | Recorded, not pursued | LOG 2026-12-24; openai_atg_review.md |

---

## 11.9 Lessons, in one table

| Pattern | Typical case | Rule it produced | Source |
|---|---|---|---|
| A route reduces to itself | Lemma R→T; large sieve; participation × phase | Ask whether the "reduction" is the target restated | outline §5d review; l2_geometry.md §7.8e, §7.8m |
| The same wall under new names | OD = W_D; Lemma C = W_D; I41 v2 = W_D | Name the wall once; grep before framing | bet1_outline.md §6; outline §5d; ideas.md I41 |
| Old content rediscovered | I37/I38 vs outline §5b; items 57/63 vs §1c | Grep §5b, §7.8e/f/h before claiming | CLAUDE.md §5; LOG 2026-12-22 |
| Unfair or weak nulls | e334 Gaussian null; GC surrogate without power check | Run a power check; use a fair null | l2_geometry.md §7.8g; bet1_outline.md §5.2 |
| Small-n readings | CONJ A; CONJ T; dim ≈ 0.82 | Do not upgrade on n ≤ 12–14 data | LOG 2026-12-01, 2026-12-15, 2026-12-21 |
| Numbers before the check prints | Sibling rms figures | "No numbers in notes before the check prints" | LOG 2026-12-21 (correction to the correction) |
| Overreach in scope | e394 "any depth"; "θ_c proved" | State exactly what is proved, and on which side | LOG 2026-12-25 (reviews) |
| Novelty assumed | L² criticality; Q_n → ∞ headline | Literature and prior-art grep first | LOG 2026-12-18, 2026-12-19 |
| Unattended drift | Overnight queue items 175–194 | No item queues; one lemma per session | LOG 2026-12-19 (loop fix, rule change) |

Reading of this chapter: many of the kills above came from a fresh adversarial review or a pre-registered test, not from the author of the claim.
The repo rules make this deliberate: earlier "closures" (Lemma C, Lemma R→T) were refuted exactly this way (CLAUDE.md §1).
