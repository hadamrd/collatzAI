# Overnight queue (2026-12-18 → 19)

**Rules for every item:**
- Label every claim VERIFIED / SOURCED / INFERENCE / SPECULATION / LEAN / PROVED (paper).
- Try to break each result.
- Every heavy job goes through run_capped: Python 25% CPU / 1.5 GB, Lean ≤ 4 GB, one job at a time. Do not use the server.
- Downloads go into fresh directories.
- No emails, no posts, no outward actions.
- After each item: update LOG.md, commit, push. Mark the item [x] here with a one-line result.

**How to work the queue:** take the first unchecked item. If it is blocked (waiting on an agent), take the next one.

## A. Finish what is in flight

1. [x] **R4 ledger → interval.** RESULT: Tao as written closes only at θ = ½ (the §6 collision deficit is 3^{n(1−h₂)}). The rest needs only θ > θ_dyn. Repairs (R-a) exponential Fourier decay, which looks real only for θ ≳ 0.8 (e92), and (R-b) L² flattening. See ac_tao_route.md. Use the Tao §6–7 constant-ledger agent.
   - Generalize every step to Geom(θ).
   - Output [θ−, θ+] with Tao's constants as published, and again with retuned constants. Name the lemma that sets each endpoint.
   - Notes go in `paper/ac_tao_route.md`.
2. [x] **BSG check** (agent). RESULT: valid in any abelian group. Shmerkin's Thm 3.2 already handles the exponential regime (2^{κm} losses), so the A4 bypass gets |A′+B′| ≤ 2^{3κm}|A′|. Record whether Tao–Vu 2.35 holds in general abelian groups with K^C polynomial. Update lq_3adic.md §4(a).
3. [x] **Write the Z₃ Thm 2.1 in full** RESULT: found a flaw in the earlier step 5 (digit-wise regularity is unaffordable). Repaired: entropy step before regularizing, median split per block, giving Bourgain-type structure for (A, B) and (vi). lq_3adic.md §5, still a sketch. (lq_3adic.md §5), following §4 steps 1–6.
   - Check the Lemma 3.3 normalisations; the agent's reading may be garbled, so re-download Shmerkin if needed.
   - Try to break the integrality-gap step.
4. [x] RESULT: rotations need no new argument. 4.13 is exact via the ball bijection; 6.7 coincidences are excluded by LEAN offset_inj; the only gap is Thm 2.1 (§5 bypass). lq_3adic.md §6. **Shmerkin Thm 5.1 / Lemma 4.10 / Prop 4.13 transfer.** Agent read plus my own analysis, focused on multiscale regularity for maps with unit factors. Update the table.

## B. Lean (core Lean preferred; Mathlib only if needed, ≤ 4 GB)

5. [x] **B1 algebraic core.** RESULT: LEAN ShiftChain.lean (inv_gcd, dvd_pow_three, inv_chain; axioms propext + Quot.sound).
   - f : ℕ → α periodic mod 3^m and invariant under +d implies invariant under +gcd(d, 3^m).
   - Every gcd(d, 3^m) is a power of 3, hence of the form 3^i, so invariance groups form the chain K_i.
6. [x] **Lower bound (L) in finite form.** RESULT: LEAN LqLower.lean (`lower_bound_L`: for any bucketing of the length-n word weights, Σ (bucket)^q ≥ (Σ w_a^q)^n; axioms propext + Quot.sound). For q ∈ ℕ, q ≥ 1, and nonnegative naturals: (Σ x_i)^q ≥ Σ x_i^q. Then the counting form S_n ≥ (Σ p^q)^n with rational weights. Try Nat/ℚ-free versions first.
7. [x] RESULT: LEAN Subadd.lean (`mixture_pow_le`, `balls_sum`; axioms propext + Quot.sound). A mixture of sum-preserving index maps has (q+1)-power sum ≤ Λ^{q+1}·Σx^{q+1}, via Chebyshev and the weighted power mean. Non-vacuity 32 ≤ 40. **Subadditivity (U) skeleton.** Its combinatorial core: S_{j+m} ≤ S_j S_m for integer q, in the form "a mixture of permutations of a vector has q-norm ≤ that of the vector". Convexity in Nat form if feasible.

## C. Numerics (C, capped)

8. [x] RESULT: consistent, low information. Lattice artefacts and finite-N shift dominate; the saturated tail is invisible at N = 14 (lq_3adic.md §10). **Multifractal spectrum check.** From μ mod 3^17, histogram the local exponents −log μ(y)/(n log 3) and compare with the Legendre transform of τ(q) = −log₃ Σ p^q (conjectural f(α)). θ = 0.2, 0.3, 0.5.
9. [x] RESULT: consistent. The rigorous bound D_n ≤ min(0, n g) holds, and the increments approach the prediction from below, slowly near q₀ (lq_3adic.md §7). **q < 1 side.** Run the L^q increments for q ∈ {0.3, 0.5, 0.8}, where the formula predicts g = min(0, (q−1) log 3 + log Σ p^q) with the sign conventions flipped. Check whether the formula also holds there; it is not claimed.
10. [x] RESULT: universality is consistent; every generator g converges to the same g(q). The Collatz generator 2 is uniquely slow (excess 0.012 vs ≤ 0.0004 at θ = 0.3, q = 2). Three explanations were falsified (lq_3adic.md §11). **Overlap control 2.** A rotation-family control with an exact overlap, e.g. a duplicated letter or two letters with 2^{−a} ≡ 2^{−a′} mod 3^N periodically, compared with the predicted merged-alphabet τ.
11. [x] RESULT: near θ₁ the deficit decays like n^{−1/2}, and the crossover scale n* ≈ σ²/(H−log 3)² (12 at ½, 170 at 0.42, 1750 at 0.40) orders the β trends. So N = 17 cannot test θ ∈ (θ₁, 0.44). lq_3adic.md §8. **θ = 0.42 crossover.** Is the crossover scale ~ 1/(H − log 3)²? Fit across θ ∈ {0.40, 0.41, 0.42, 0.45} at q = 1.05 using β_n trends.

## D. Theory pushes

12. [x] RESULT: exact L² recursion Q_n = A₂Q_{n−1} + R_n (VERIFIED to 1e−9). μ_{1/2} has no L² density (Q_n ≈ 0.466n). Rate A₂ for θ > ½. Pair transfer operator plus a finite-digit certificate gives rigorous bounds dim₂ ≥ 0.99983 (θ = 0.8), 0.982 (0.6), 0.912 (0.5), 0.738 (0.4). lq_3adic.md §9. **(A) for θ < ½ via the L^q route.** If dim_q μ = 1 for all q < q*(θ) and some q > 1, does μ ∈ L^q follow? (No: dim_q = 1 does not imply L^q density.) Record exactly what is missing; compare with Shmerkin §9 (a.c. via Fourier) and Kittle's "detail".
13. [x] RESULT: the detail calculus transfers to Z₃ exactly, but the threshold is "h ≈ log M" with M = ∞, so it fails for every θ. Gaps: no independent pieces (random rotations), no mixing gap. ac_tao_route.md. **Kittle "detail" survey** (agent). Ingredient table for Z₃.
14. [x] RESULT: an update table was added to phase_diagram.md. **Phase diagram update.** Add (D), exact dimension, L^q status and the R4 interval to phase_diagram.md and adelic_view.md §0.
15. [x] RESULT: no fatal issue. Fixed the prose ≢→≡ in 1a, ε₁ := (ε/2)⁴, the (1−ε_k) and k ≥ k₀ notes, and marked stale text. **Self-audit of Step 2′ and Step 5 by a fresh agent.** Give it the file only, no conclusions, and ask it to find errors. Record its findings and fix or rebut each one.
16. [x] RESULT: no fatal issue. Added the indicator, the exact identity, the Hausdorff upper bound, the injectivity chain and the H_m diagnostic. **Self-audit of exact_dim_3adic.md** by a fresh agent, same protocol.

## E. New items (added 2026-12-18 night, from items 11–13)

17. [x] RESULT: j = 4 gives dim₂ ≥ 0.9999814 (θ = 0.8), 0.99258 (0.6), 0.93215 (0.5), 0.74483 (0.4; upper bound 0.77124). ρ_j − 1 shrinks by about 1/A₂² per digit for θ ≥ 0.7, more slowly at ½. The pre-registered θ = 0.6 test passed (lq_3adic.md §9.4b). **e98 in C at j = 4 (and j = 5 if feasible).** Trend of ρ_j − 1 vs j for θ ∈ {0.5, 0.6, 0.7, 0.8} and ρ_j vs A₂ for θ ∈ {0.3, 0.4}. Does ρ_j → 1 (θ > ½) or A₂ (θ < ½)? Capped; one job.
18. [x] RESULT: exact big-integer check gives dim₂ μ_{4/5} ≥ 0.999827963 and dim₂ μ_{3/5} ≥ 0.981611562, PROVED computer-assisted. Operator code validated against Q_m (e104). **Interval-arithmetic e98 certificate.** Rational or outward-rounded check of 𝓛h ≤ ρh for the j = 3 certificates, so that the dim₂ lower bounds become fully rigorous.
19. [x] RESULT: LEAN PairRec.lean (`div3_step`, `pair_collision`, `diagonal`; axioms propext + Quot.sound; non-vacuity examples, including a non-collision). **Lean: pair recursion core.** Core-Lean statement of the division step: 2^{−b}(3z+1) − α2^{−b′}(3z′+1) ≡ β (mod 3^m) ⟺ [3 ∣ β − 2^{−b} + α2^{−b′}] ∧ z − α2^{b−b′}z′ ≡ 2^b(β − 2^{−b} + α2^{−b′})/3 (mod 3^{m−1}), written in ℤ with explicit inverses.
20. [x] RESULT: s_n decays at the L² rate √A₂ for θ > ½ (Cauchy–Schwarz tight in rate), s_n ~ 1.8/n is not summable at θ = ½, and s_n → const for θ < θ₁. Nothing beyond L² (lq_3adic.md §12). **Detail sequence s_n(μ_θ) numerics.** s_n = E_C TV(children, uniform) from the exact law. Is it summable for θ ≥ ½? Compare with Q_n.
21. [x] RESULT: PROVED a stronger statement (lq_3adic.md §9.5). If A_q = 3^{q−1}Σp^q ≥ 1, μ_θ has no L^q density; the endpoint A_q = 1 uses martingale convergence, Fatou, and disjoint supports against infinitely many maps per ball. So the density of μ_{1/2} is in L¹ (Tao) but not in L². **θ = ½, R_n → 0.466: prove lim inf R_n > 0.** That would rigorously give "no L² density at θ = ½". R_n is an off-diagonal collision density. A lower bound might follow from the diagonal-like pairs (a, a+2) alone.
22. [x] RESULT (inconclusive): consistent with "rate = shell decay of f^{q−1}". At θ = 0.7 all → A₂ as observed; at θ = 0.6 still pre-asymptotic at k ≤ 11 (lq_3adic.md §13). **q = 3, 4 rate anomaly at θ = 0.6** (0.781 and 0.835 vs A₂ = 0.75). Identify the slow mode: test the candidate three-point patterns.
23. [x] (partial) RESULT: lemma "uniform K_m convergence ⟹ ρ_j → 1 ⟹ dim₂ = 1". Conjecture ρ_j − 1 ≍ A₂^{2j}; why it is squared is open (§9.4b). **Theory: ρ_j → 1?** Think about why the sup-coarse-graining loss shrinks about 10× per digit. A proof would give dim₂ = 1 for θ > ½, i.e. the L^q conjecture at q = 2.
24. [x] RESULT: the excess is the letter pairs (a, a+2), via the exact Syracuse identity φ_{a+2}(4y+1) = φ_a(y). The pair density along Z′ = 4Z+1 is ≈ 12% of the diagonal for g = 2 vs ≈ 1% for the g = 5 analogue. Why μ_2 loads it remains open (lq_3adic.md §11.1). **Why is generator 2 slow?** Decompose R_n by letter pairs (a, a′) and by level for gen 2 vs gen 5 at θ = 0.3 (exact law mod 3^10). Which pairs carry the excess collisions? Is it near-coincidence of high-mass rational points (−1, −1/2, −1/4, …)?
25. [x] RESULT: no near-returns. The g = 2 relation state carries a subdominant mode (K_k grows ×1.475 vs A₂ = 1.615 at θ = 0.3) on low-height relations Z′ = 2^k Z + c. Predicted excess decay 0.913^n vs observed 0.898 (lq_3adic.md §11.2). **Orbit of (1/4, −1/4) under the pair dynamics.** Using exact rationals, follow high-weight branches (b, b′ ≤ 6) to depth 8 and look for near-returns to (1, 0), i.e. agreement mod 3^k with large k. Compare with the g = 5 state (1/25, −8/25).
26. [x] RESULT: θ = 0.7 passed (6.67e−4 ∈ [6.5e−4, 8.1e−4]); θ = 0.9 a partial miss (5.5e−8 vs 4.6e−8, factor 33.8 vs 40). Conjecture downgraded to "rough, ±20%"; geometric decay of ρ_j − 1 is robust (lq_3adic.md §9.4d). **Falsification of the A₂^{2j} conjecture (§9.4b).** Run j = 4 at θ = 0.7 and 0.9 (one capped job each). Predictions: ρ₄ − 1 ≈ 0.00288/4.45–3.57 ∈ [6.5e−4, 8.1e−4] at θ = 0.7, and ≈ 1.86e−6/40 ≈ 4.6e−8 at 0.9 (float floor, may be unreliable).
27. [x] RESULT: done via a directed-rounding pass instead of big integers (validated at j = 3): dim₂ μ_{4/5} ≥ 0.99998141 and dim₂ μ_{9/10} ≥ 0.99999995, CAP (lq_3adic.md §9.4e). **Exact j = 4 certificate for θ = 4/5** (big-int pass on 39366 × 8748 terms; check feasibility under 1.5 GB first). This would give the rigorous dim₂ μ_{4/5} ≥ 0.99998.
28. [x] RESULT: paper/l2_endpoint_note.md, a self-contained internal note (setting, ball identity, recursion, endpoint theorem with full proof, pair operator, certificates, Lean pieces, open problems). Not sent. **Write-up skeleton (internal, not to be sent).** Collect the PROVED items of tonight (endpoint theorem, L² recursion, exact certificates, PairRec/Subadd Lean) into one self-contained note `paper/l2_endpoint_note.md` with full proofs, for a later expert check.
29. [x] RESULT: no falsification; κ_m → 0 geometrically for all θ < ½ tested (0.05–0.42). The ratio r/A₂ ≈ 1 − 1.1θ², nearly degenerate as θ → 0. At θ = 0.3 the ratio 0.900 matches the observed 0.898 (lq_3adic.md §11.3). **Map r(θ) vs A₂(θ) for the Collatz relation mode (falsification of weights-only universality for g = 2).** Run e107 at θ ∈ {0.2, 0.4, 0.5, 0.6} with k = 6. If r ≥ A₂ anywhere below ½, the conjecture fails for g = 2 at q = 2; if r ≥ 1 anywhere above ½, L² fails. Compare r/A₂ with the observed excess-decay ratios from e100-type runs at the same θ.
30. [x] RESULT: converged by 40 iterations (identical at 80), so the θ = 0.9 miss is real. **Convergence check of the j = 4 certificates.** Rerun θ = 0.9 and 0.7 with 80 iterations. Does ρ₄ drop, i.e. was the factor 33.8 an under-iteration artefact? One job, capped.
31. [x] RESULT: ratio 0.9526 → 0.9532 at m = 15..17 with shrinking increments; limit ≈ 0.955 < 1 (≈ 1 − 1.1θ²). No falsification. **Fragile point θ = 0.2 at N = 17.** Is κ_m/κ_{m−1} converging below 1, or creeping toward 1 (falsification)? Needs the e108 ratio from a law mod 3^17 (≈ 0.5 GB float32; check the cap). Also θ = 0.1.
32. [ ] **Perturbative explanation of 1 − r/A₂ ≈ 1.1θ².** Expand the pair operator for small θ (letters 1 and 3 dominate the relation family). Derive the leading coefficient and compare with 1.1.
33. [ ] **LEAN: K_m ≤ Q_m core.** Finite Cauchy–Schwarz in Nat form, Σ x_i y_{σ(i)} ≤ … with σ a sum-preserving index map: (Σ_i x_i x_{σ i})² ≤ (Σ x_i²)². Or the simpler 2·Σ x_i x_{σ i} ≤ Σ x_i² + Σ x_{σ i}² (AM-GM) plus the permutation hypothesis.

## Done
