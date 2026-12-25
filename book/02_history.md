# 2. How the programme unfolded

This chapter tells the story in order: the phases, the bets, and why each turn happened.
It is a guide to the sources, not a substitute for them. When this chapter and a source disagree, the source wins.

**Nothing here proves the Collatz conjecture.** Every result below is about a probabilistic object
(Tao's Syracuse law and a family of 3-adic measures around it), or about finite computations.

Labels are copied from the sources, never upgraded. A pointer such as (LOG 2026-12-20) means the dated entries of
`paper/LOG.md`. Note that the early ROADMAP uses a bare **PROVED** for paper proofs; it is kept as written.

---

## 2.1 Milestones at a glance

| Date | Milestone | Label (as in source) | Source |
|---|---|---|---|
| before 2026-11-30 | Reading of an external Lean proof of RH as a template; small Lean lemmas on the exceptional count | VERIFIED (Lean lemmas) | docs/SUMMARY.md; LOG 2026-11-30 (start) |
| 2026-11-30 | Cycles as a Fourier point count mod D = 2^L − 3^k (Exp 5) | VERIFIED, L ≤ 24 | LOG 2026-11-30 |
| 2026-11-30 | T3: λ_k < 2 for every k (no single finite KL level reaches exponent 1) | LEAN (`KLTwo`) | ROADMAP §2 T3 |
| 2026-11-30 | P5: the −1 singularity d_n(−1) ≥ (3/2)^{n−1} | LEAN (`KLSingularity`) | ROADMAP §2 P5 |
| 2026-11-30 | T9: L² density below λ_sym = 1.9392, given (H) | COND | ROADMAP §2 T9 |
| 2026-11-30 | Theorem 13: KL without the min; new target (MIN) | PROVED; abstract core LEAN (`MinTree`) | ROADMAP §2 T13; LOG 2026-11-30 |
| 2026-12-05 | Parity bits as Boolean polynomials; degree exactly k | LEAN (`ParityDegree`) | ROADMAP §2b row A; LOG 2026-12-05 |
| 2026-12-15 | Syracuse-form tree argument T21 | PROVED; cut-set core LEAN | ROADMAP §2 T21; LOG 2026-12-15 |
| 2026-12-16 | Kernel-checked covering bound (Thm 32); rate already beaten by Applegate–Lagarias 29/14 | LEAN; SOURCED | ROADMAP §2 T32; LOG 2026-12-16 |
| 2026-12-17 | L² criticality: diagonal rate A = 3(1−θ)/(1+θ), A = 1 exactly at θ = ½ | LEAN (`DiagL2`) + VERIFIED | ROADMAP §3 T35; TLDR_for_review.md item 7 |
| 2026-12-18 | Entropy phase diagram; L^q blow-up on Tao's law | LEAN (`syr_moment_iter`) | phase_diagram.md Summary |
| 2026-12-18 | Independent replay of El Jaouhari's Lean repo: leanchecker 390/390 | VERIFIED | LOG 2026-12-18 (evening); phase_diagram.md |
| 2026-12-18 | Entropy dimension = min(1, H(θ)/log 3) (3-adic Hochman) | PROVED (paper); not expert-checked | phase_diagram.md Update 2026-12-18 |
| 2026-12-18 | Exact L² recursion Q_n = A₂Q_{n−1} + R_n | PROVED (paper); VERIFIED to 1e−9 | phase_diagram.md; LOG 2026-12-18 (night, cont.) |
| 2026-12-19 | Standard of truth installed: a result exists only as a Lean theorem | rule change | LOG 2026-12-19; QUEUE.md header |
| 2026-12-19 | E-chain headline: Q_n → ∞ at g = 2, θ = ½ (no L² density) | LEAN (`EHead`, `ELink`) | LOG 2026-12-19; workstream0.md |
| 2026-12-19 | Bet 1 outline (μ_θ ≪ Haar ⟺ θ > θ₁); GC attacks end at walls | DRAFT / walls | bet1_outline.md §4, §6 |
| 2026-12-19 | Bet 1′ (L² for θ > ½): routes K and W end at named walls | no theorem | bet1prime.md |
| 2026-12-19 | Bet 2′ outline: Theorem A on the minus half, θ\* ≈ 0.50397 | "PROVED, unaudited" (outline) / "DRAFT, paper proof, unaudited" (LOG); audit clean the same day | bet2prime_outline.md §0; LOG 2026-12-19 |
| 2026-12-19 | Lemma D stated as the single missing step | CONJ | LOG 2026-12-19, orders (8) |
| 2026-12-20 | −1 coset pair chain; θ_c = 0.500242 | INFERENCE | LOG 2026-12-20; outline §5b |
| 2026-12-20 | Theorem A_r: full written proof | PROVED (paper, refereed) | LOG 2026-12-20, D5 summary |
| 2026-12-20 | Theorem A, finite averaged form; instances θ = 3/5, 101/200, 63/125 | LEAN (`BetThmAg`, `BetA10`, `BetA10b`, `BetA10c`) | LOG 2026-12-20 |
| 2026-12-20 | θ\* = 0.503973 is the unique crossing of a strictly decreasing ρ₋(θ) | VERIFIED, exact (e250) | LOG 2026-12-20 |
| 2026-12-21 | Hostile review of outline §5d: Lemma C and Lemma R→T FATAL | review | outline §5d review; LOG 2026-12-21 |
| 2026-12-21 | Poisson identity Q_n(g) = Σ_ξ W_θ·\|κ̂(ξ)\|² | PROVED (paper) + VERIFIED ≤ 2e−14 | l2_geometry.md §1; LOG 2026-12-21 |
| 2026-12-21 | First explicit point of B = {Q unbounded} above ½ off the barrier (D2) | LEAN (`BetOverlap.D2_exceptional`) | workstream0.md; LOG 2026-12-21 |
| 2026-12-22 | Full Poisson identity for infinite geometric letters | LEAN (`BetPoisson`) | LOG 2026-12-22 |
| 2026-12-22 | Coarse Theorem A_4 at θ = 251/500 on g ≡ 5 mod 9 | LEAN (`BetArInf`) | LOG 2026-12-22; ideas.md I36 |
| 2026-12-22 | θ = 0.501: the whole minus half closes at depth 9 | PROVED (paper), computer-assisted, given Theorem A_r; not LEAN | LOG 2026-12-22 |
| 2026-12-22 | Layer Parseval and layer Poisson | LEAN (`BetLayerFourier`, `BetLayerPoisson`) | LOG 2026-12-22 (last entry) |
| 2026-12-24 | θ = 0.501 closure re-verified with exact rationals and proven float bounds | rigorous computation (e384); review HOLDS WITH CAVEATS | LOG 2026-12-24 |
| 2026-12-25 | −1 coset never closes on (½, 0.50024]; closes on [0.50025, 0.9] | PROVED (paper), computer-assisted, not LEAN (e393, e394, e398) | LOG 2026-12-25 |

---

## 2.2 Phase 0: a template from elsewhere (before 2026-11-30)

- The work began by reading an external Lean development that claims a proof of RH (docs/SUMMARY.md).
- The question was which parts of its method transfer to Collatz (docs/SUMMARY.md).
- What transferred cleanly was a positivity slot: one bad orbit forces a large exceptional count (docs/SUMMARY.md).
- An elementary version of that count was formalized in Lean (docs/SUMMARY.md; LOG 2026-11-30, start).
- That source is now quarantined: the repo rules forbid importing or building it (CLAUDE.md §3).

## 2.3 Phase 1: the counting side and the Krasikov–Lagarias system (2026-11-30 to 2026-12-01)

**Cycles first.** Cycles were written as a Fourier point count mod D = 2^L − 3^k (LOG 2026-11-30, Exp 5).
- An external critique, pasted by the user, was accepted in full (LOG 2026-11-30).
- Its key point: square-root cancellation can never certify a zero count (LOG 2026-11-30).
- Several cycle ideas died the same day (ideas.md I2, I3, I5, I9). See chapter 11.

**Then the KL system.** The focus moved to the Krasikov–Lagarias linear system for predecessor counts (ROADMAP §0).
- The target G is π_a(x) ≥ x^{1−ε}; KL-conj (λ_k → 2) would give it (ROADMAP §0).
- T3 (λ_k < 2 for every k) and P5 (the −1 singularity) became LEAN (ROADMAP §2).
- Prop 6 showed λ = 2 is the exact L²-critical point (ROADMAP §2 P6).
- Thm 9 gave L² below λ_sym, conditional on a decorrelation hypothesis (H) (ROADMAP §2 T9).

**Turn 1: Theorem 13.** The (H) line hit an equidistribution wall (LOG 2026-11-30, "Step back").
- Theorem 13 removed the min over lifts from the KL system (ROADMAP §2 T13).
- KL-conj is then governed by the lower tail of the stationary density only (ROADMAP §1, Reorientation).
- So the −1 spike, L² and (H) became a side branch; the new target was (MIN) (ROADMAP §1).
- On 2026-12-01 Lemmas 14–16 were proved and a deep search found no exponentially thin root (LOG 2026-12-01).

## 2.4 Phase 2: parity polynomials (2026-12-05)

- On the user's suggestion, parity bits were studied as Boolean polynomials in the bits of n (LOG 2026-12-05).
- The k-th parity bit has GF(2) degree exactly k: LEAN (ROADMAP §2b, row A).
- A sign-bias conjecture (CONJ C) was reduced to Tao-type 3-adic decay (ROADMAP §2b, row C).
- The line stayed parallel to the main path; its peak-decay question is listed as OPEN (ROADMAP §2b).

## 2.5 Phase 3: Stepanov, Syracuse form, covering, temperature (2026-12-15 to 2026-12-17)

- **Stepanov program.** The predecessor count is Weil-shaped; its hard factor is (MIN) again (ROADMAP §1, Stepanov).
- **Syracuse form.** (MIN) was restated through least atoms of Geom(q) Syracuse laws (T21) (ROADMAP §1; syracuse_tilt.md).
- **Literature.** El Jaouhari's Zenodo notes claim a uniform floor at q = ½ with a Lean development (ROADMAP §1).
- **Covering certificates.** A kernel-checked covering bound (T32) became LEAN (ROADMAP §2 T32).
  - An external review then forced wording fixes: T32 is a reachability bound, not a thinness bound (LOG 2026-12-16).
  - Applegate–Lagarias 2003 already have 29/14, so the rate is not a record (TLDR_for_review.md).
- **Turn 2: the temperature family.** Branch weights were tilted to θ^a, with θ = ½ the Collatz point (LOG 2026-12-17, cont. 3).
  - θ → 0 is the covering game; θ = ½ is Collatz/Tao (ideas.md I24).
  - The diagonal L² factor A = 3(1−θ)/(1+θ) equals 1 exactly at θ = ½ (ROADMAP §3 T35, LEAN `DiagL2`).
  - So Collatz's natural weights sit exactly on the L² phase line (ideas.md I24).
  - This reframing set the stage for everything after 2026-12-18.

## 2.6 Phase 4: the entropy phase diagram and the overnight queue (2026-12-18)

**Mission "entropy phase diagram"** (LOG 2026-12-18; phase_diagram.md).
- Stage 0 fixed one canonical object: Tao's Syrac(Z/3^n). A briefed recursion was shown not to be Tao's (LOG 2026-12-18).
- Stage 1 made the edges rigorous: L^q blow-up when H_q < log 3 is LEAN on Tao's law (phase_diagram.md Summary).
- A correction followed: "L² criticality likely new" was wrong, since Pratiher and El Jaouhari had the θ = ½ facts (LOG 2026-12-18).

**Audit of El Jaouhari's Lean repo.** Independent build passed; leanchecker replay 390/390 (LOG 2026-12-18, evening).
- A replication report was drafted and not sent (LOG 2026-12-18; ROADMAP §5 item (d)).

**New frame.** Syracuse laws were recast as 3-adic Bernoulli convolutions (LOG 2026-12-18, evening; adelic_view.md).
- No exact overlaps and exponential separation hold for free here (LOG 2026-12-18, evening).
- A 3-adic Hochman track gave the entropy dimension formula, PROVED (paper) (phase_diagram.md Update).

**The overnight queue** (QUEUE.md, items 1–217).
- An unattended queue ran from 2026-12-18 into 2026-12-19 (QUEUE.md header).
- Items 56–194 worked the upper-tail σ side branch, off the (MIN) path (ROADMAP §1 Note 2026-12-19; ROADMAP §5, item 195).
- The user flagged the commits as a loop on 2026-12-19 (LOG 2026-12-19, loop fix).
- Cause: the cron rule "append new items and continue" fed the queue, so items 175–194 drifted (LOG 2026-12-19, loop fix).
- The side branch was judged at diminishing returns, and it would not advance (MIN) even if proved (ROADMAP §5, item 195).

## 2.7 Phase 5: the bets and the new standard of truth (2026-12-19)

This one day holds the biggest turn of the programme.

**(MIN) doubling nights.** Nights 2 and 3 returned to the (MIN) path (QUEUE.md Night 2, Night 3).
- The doubling route reduced (MIN) to a missing lemma DI♭(q), VERIFIED flat at q = 0.6 for k ≤ 8 (ROADMAP §5).
- Reductions became LEAN (`Doubling`, `ShiftHarnack`, `ThinParent`) (LOG 2026-12-19, items 204–214).
- The user then objected to markdown-only output with no proofs (LOG 2026-12-19, scope flag).

**Turn 3: the standard of truth.** The user changed the rules the same day (LOG 2026-12-19, rule change).
- A result exists only as a Lean theorem with standard axioms and a leanchecker replay (QUEUE.md, Standard of truth).
- Each Lean statement gets a statement audit, including a wrong variant that must fail (QUEUE.md).
- Item queues were abolished; one lemma per session (QUEUE.md, Rules).

**The E-chain.** The first target under the new rule was the endpoint headline (workstream0.md).
- `Q_unbounded` and `Q_tendsto_atTop`: Q_n → ∞ at g = 2, θ = ½. LEAN (LOG 2026-12-19, E-chain HEADLINE).
- A prior-art correction followed: El Jaouhari's repo already proves this via Tao's mixing (LOG 2026-12-19).
- Ours is a mixing-free proof, not a new result (LOG 2026-12-19, PRIOR-ART CORRECTION).

**Bet 1, where turn 4 starts: absolute continuity ⟺ θ > θ₁** (bet1_outline.md, director's order 3).
- The singular side θ ≤ θ₁ was outline-complete, DRAFT (bet1_outline.md §4).
- The a.c. side reduced to one OPEN lemma GC (bet1_outline.md §3–4).
- Four parallel attacks (A–D) all ended at named walls (bet1_outline.md §6).
- The L² attacks met one wall, OD / W_D; the entropy attacks reduced Part II to B1 or C6 (bet1_outline.md §6).
- Near θ₁ was then parked as "as hard as the open real-line problems" (bet1prime.md).

**Bet 1′: L² density for θ > ½** (bet1prime.md, orders (5)).
- Why: near θ₁ was too hard, so the target moved above the L² line (bet1prime.md).
- Route K (Korobov) and route W (off-diagonal) both ended at named walls (bet1prime.md, Status).
- Both walls say the true law is far better than any worst-case vector or window (bet1prime.md, Status).

**Bet 2′: almost every generator** (bet2prime_outline.md, orders (7)).
- The sources record it as orders (7) item 3 and give no further motive (LOG 2026-12-19).
- Bet 1′ had just concluded that the missing input is a way to use that the law is typical (bet1prime.md, Status).
- Bet 2′ makes g a parameter: the target is L² for Haar-a.e. g, for every θ ∈ (½, 1) (bet2prime_outline.md §1).
- It is framed as the 3-adic analogue of Solomyak's theorem (ideas.md I27).
- g = 2 is one point of the parameter space, so a.e.-g results say nothing about it (bet2prime_outline.md, header).
- Theorem A: if ρ₋(θ) < 1, the average over g ≡ 2 mod 3 of Q_n is bounded (bet2prime_outline.md §0).
- ρ₋ crosses 1 at θ\*₋ ≈ 0.50397 (bet2prime_outline.md §0).
- The plus half g ≡ 1 mod 3 hit wall W+ (bet2prime_outline.md §6.3).
- A fresh adversarial audit of Theorem A came back clean (LOG 2026-12-19, orders (8) 1a).
- The gap to ½ was reduced to one conjecture, **Lemma D** (CONJ) (LOG 2026-12-19, orders (8) 1c).
- Lemma D′ (Haar(NC_r) → 0) implies the a.e. theorem, PROVED given A_r (LOG 2026-12-19, orders (9)).

There is no note titled "Bet 2" in the sources; the bets are Bet 1, Bet 1′ and Bet 2′.

## 2.8 Phase 6: banking Theorem A, finding the −1 wall (2026-12-20)

**Side tracks closed.** Track R (rigidity) ended with a clear NO (LOG 2026-12-20, orders (10); trackR_rigidity.md).
- Track X (cycles) was falsified as stated and closed with a LEAN lemma (`BetCycles`) (LOG 2026-12-20, orders (10)–(11)).
- Track Δ (discriminant) was closed (LOG 2026-12-20, orders (12); trackDelta_discriminant.md).

**The −1 coset.** An exact pair chain computed the worst coset to depth 300 (LOG 2026-12-20, D5 summary).
- The renewal gave θ_c = 0.500242, INFERENCE (LOG 2026-12-20).
- A barrier lemma was PROVED on paper: the −1 coset never closes for θ ∈ (½, 0.5001492) (LOG 2026-12-20).
- Lesson drawn then: the worst-coset route cannot reach ½; only per-shell D′ can (LOG 2026-12-20, D5 item 8).

**Theorem A_r.** A full written proof per coset (outline §5b) was completed (LOG 2026-12-20, D4).

**The sharp gap: NO.** Orders (13) asked whether the degenerate rate governs the averaged loss (outline §5c).
- The answer was NO; the wall was recorded and θ\* = 0.503973 stayed the theorem (outline §5c).
- CONJ M and the worst-coset route were dropped (outline §5c).

**Theorem A in Lean.** The A0–A11 chain was delivered (bet2prime_lean_plan.md; LOG 2026-12-20).
- `thmA_g` (finite averaged form) and unconditional instances at θ = 3/5 and 101/200 became LEAN (LOG 2026-12-20).
- θ = 63/125 = 0.504, 2.7·10⁻⁵ above θ\*, also became LEAN (`BetA10c`) (LOG 2026-12-20).
- The a.e. step became LEAN in finite cylinder form (`BetAE`); Haar packaging stayed on paper (LOG 2026-12-20).

**Turn 5: Lemma D reopened.** After the user said "pick the next frontier", Lemma D was reopened (LOG 2026-12-20; ideas.md I27).
- New mechanism: per-level jet randomization, with Lemma G (DRAFT, VERIFIED e253) (outline §5d).

## 2.9 Phase 7: review, geometry, overlap points (2026-12-21)

**The review.** A fresh hostile review of §5d found two FATAL steps (LOG 2026-12-21; outline §5d review).
- Status reset: Lemma D stays CONJ, gap W_D (outline §5d review). See chapter 11.

**Turn 6: L² geometry.** The user's idea "scalar product + geometry" opened `l2_geometry.md` (LOG 2026-12-21).
- Poisson identity: PROVED (paper) + VERIFIED ≤ 2e−14 (l2_geometry.md §1; LOG 2026-12-21).
- Random-phase model: exactly solvable, threshold ½, matching shell-1 means to 0.15 % for n ≤ 7 (LOG 2026-12-21).
- Layer product law and first-moment criterion: PROVED (paper) (l2_geometry.md §6.1, §6.3).
- CONJ LE (layer equidistribution) became the frontier statement (CLAUDE.md §5; l2_geometry.md).

**Compute box.** A shared Linux box with a GPU slice arrived (LOG 2026-12-21).
- The user asked to "spend more on theory and theorem proving" (LOG 2026-12-21).
- Lean modules followed: `BetParity`, `BetTwist`, `BetGeomRes`, `BetBarrier`, `BetLayer`, `BetLayerProduct` (LOG 2026-12-21).

**Deep dive and overlap points.** A deliberately unguarded dive was stepped back from the same day (deep_dive_2026-12-21.md).
- Several hypotheses were falsified (deep_dive_2026-12-21.md Part 2). See chapter 11.
- Exact overlaps at algebraic g gave explicit points with Q_n → ∞ above ½ (deep_dive_2026-12-21.md Part 2).
- `BetOverlap.D2_exceptional` and `BetOverlap.E1_exceptional` became LEAN (LOG 2026-12-21; workstream0.md).

**The LE₂ programme.** LE was attacked through window statements (l2_geometry.md §7.8b–g).
- Several reductions died: pointwise two-digit, large sieve, the (P)+(LS)+(T) split, fixed windows (l2_geometry.md §7.8c–g).
- What survived was a half-window CONJ LE₂-H and the participation contraction (P) (l2_geometry.md §7.8g, §7.8e).

**Other tracks opened.** The adelic picture and the Collatz tile (adelic.md; ideas.md I34–I35).
- The Collatz zeta track Z1 was PROVED (paper) (LOG 2026-12-21, orders (23); collatz_zeta.md).

## 2.10 Phase 8: Poisson in Lean, below θ\*, and the −1 restatements (2026-12-22)

- **Overlap roots.** A census gave numerical θ_c for seven roots, E1 highest at 0.564 (LOG 2026-12-22).
  - `BetOverlapFam` extended E1's LEAN range to θ ∈ (½, 511/1000] (LOG 2026-12-22).
- **Poisson in Lean.** `BetPlancherel`, `BetDlog` and `BetPoisson` (`QgInf_poisson`) became LEAN (LOG 2026-12-22).
- **Below θ\*.** Why: Theorem A's constant cannot pass 0.503973, so a depth-r charge was needed (ideas.md I36).
  - Coarse Theorem A_r became LEAN, with an instance at θ = 251/500 on g ≡ 5 mod 9 (LOG 2026-12-22).
  - It covers only a third of the minus half (CLAUDE.md §5; ideas.md I36).
- **θ = 0.501.** The whole minus half closes at depth 9 in 27 cosets (LOG 2026-12-22).
  - Label: PROVED (paper), computer-assisted, given Theorem A_r; single θ; not LEAN (LOG 2026-12-22).
- **The −1 restatements.** I37 (blow-up at −1) and I38 (shell scaling) were opened, then corrected (ideas.md I37, I38).
  - Both turned out to restate outline §5b, and CONJ Ms was false at 0.5002 (LOG 2026-12-22). See chapter 11.
- **Back to g = 2.** R7–R9 asked whether the −1 barrier binds at g = 2 (LOG 2026-12-22, R7).
  - Track V (Varjú / Kittle–Kogler port) was killed at scoping (LOG 2026-12-22, R7(b)).
  - At θ = ½ the relation-state mass at g = 2 is marginal, not contracting (LOG 2026-12-22, R9).
- **External manuscripts.** OpenAI's December manuscripts on arithmetic tensor geometry were read and assessed (openai_atg_review.md; LOG 2026-12-22).
- **Layer Lean.** `BetLayerFourier` and `BetLayerPoisson` closed the day (LOG 2026-12-22, last entry).

## 2.11 Phase 9: rigour at −1 (2026-12-23 to 2026-12-25)

- **2026-12-23.** A pointwise certificate at g = 2 was designed. Version 1 was killed; version 2 lands on W_D (LOG 2026-12-23, R10; ideas.md I41).
- **2026-12-24.** e384 re-verified the θ = 0.501 closure with exact rationals at depth ≤ 7 (LOG 2026-12-24).
  - Proven float64 error bounds cover depths 8–9; the worst margin is 5.41e−5 (LOG 2026-12-24).
  - e385 audited case (iii) of Lemma DQ_r at r = 6..9 (LOG 2026-12-24).
- **Turn 7: a structural proof?** I42 asked whether the 27-coset table can be replaced by closed-form pieces (ideas.md I42).
  - Its main INFERENCE: a structural argument would control tied pairs, i.e. W_D itself (ideas.md I42).
  - So work focused on piece P1, the −1 tower (ideas.md I42).
- **2026-12-25, the −1 threshold.**
  - e393: φ_r → ∞ for every θ ∈ (½, 0.50024], PROVED (paper), with a rigorous computation (LOG 2026-12-25).
  - e394: A₂ + φ_r ≥ 1 at every depth on that range, PROVED, computer-assisted (LOG 2026-12-25).
  - The review narrowed e394's scope to finite-depth certificates (LOG 2026-12-25, review of e394/e395).
  - e397: an exact equal-run law, PROVED (paper) (LOG 2026-12-25).
  - e398: the −1 coset closes for every θ ∈ [0.50025, 0.9], PROVED, computer-assisted, not LEAN (LOG 2026-12-25).
  - Together: the −1 closing threshold on θ ≤ 0.9 is two-sided, in (0.50024, 0.50025) (LOG 2026-12-25, e398).

---

## 2.12 The turns, side by side

| # | Turn | From → to | Why | Source |
|---|---|---|---|---|
| 1 | Theorem 13 | (H) and L² → (MIN), the lower tail | KL-conj needs only the lower tail; (H) hit an equidistribution wall | LOG 2026-11-30; ROADMAP §1 |
| 2 | Temperature family | fixed Collatz weights → a θ-family | θ = ½ sits exactly on the L² line (A = 1) | LOG 2026-12-17 (cont. 3); ideas.md I24 |
| 3 | Standard of truth | notes and queues → Lean theorems, one lemma at a time | the user objected to note-only output and a drifting queue | LOG 2026-12-19 |
| 4 | Bet 1 → Bet 1′ → Bet 2′ | a.c. at θ₁ → L² above ½ → a.e. generator g | Bet 1 and Bet 1′ ended at named walls; Bet 2′ produced Theorem A | bet1_outline.md §6; bet1prime.md; bet2prime_outline.md §0 |
| 5 | Lemma D reopened, then reset | 5d mechanism → back to CONJ, gap W_D | a hostile review found two FATAL steps | outline §5d review |
| 6 | L² geometry | coset bookkeeping → Fourier geometry of Q_n | the user's "scalar product + geometry" idea | LOG 2026-12-21; l2_geometry.md |
| 7 | Rigour at −1 | INFERENCE θ_c → two-sided computer-assisted threshold | I42: structure beyond −1 is W_D itself | ideas.md I42; LOG 2026-12-25 |

## 2.13 Where the story stands (2026-12-25)

- **LEAN:** no L² density at g = 2, θ = ½; Theorem A with instances; coarse A_r at θ = 251/500 on one third of the minus half; the Poisson identity and its layer form; explicit exceptional points D2 and E1 (CLAUDE.md §5; LOG 2026-12-19 to 2026-12-22).
- **PROVED (paper), computer-assisted:** a.e. L² density on the minus half at θ = 0.501 alone, given Theorem A_r (LOG 2026-12-22, 2026-12-24).
- **PROVED (paper), computer-assisted:** the −1 coset threshold lies in (0.50024, 0.50025) on θ ≤ 0.9 (LOG 2026-12-25).
- **CONJ:** Lemma D, i.e. for θ > ½, Q_n(g) is bounded for almost every g (CLAUDE.md §5).
- The named gap is still W_D, the near-tied pairs (outline §5d review; ideas.md I41, I42).
- None of this is a statement about Collatz itself (bet2prime_outline.md, header; CLAUDE.md).
