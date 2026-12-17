# TL;DR for the reviewer — status as of 2026-12-17

Labels: VERIFIED / SOURCED / INFERENCE / SPECULATION / LEAN (compiled, standard axioms, no sorry).
Nothing here proves Collatz. Full detail: `paper/LOG.md` entries dated 2026-12-17 (cont., cont. 2, cont. 3);
ideas I21–I24 in `paper/ideas.md`; ROADMAP rows T33–T35.

## Your earlier review: done
- Item 1 rephrased as a reachability bound ("thin" kept for density). Item 5 → "no single finite KL level reaches
  exponent 1". 1.414 → 1.406 (rounding error). 1.532 explained (m = 10 Lean certificate).
- 27/13 is NOT a record: Applegate–Lagarias 2003 have 29/14 (SOURCED). Our contribution is the formal verification.
- arXiv outline drafted (`paper/arxiv_outline.md`), no record claim.

## New since then (in order; each one corrected the one before)
1. **Adaptive certificates (Exp 61, VERIFIED).** Potential + adaptive partition: rate 20/9 with 1,180 cells vs
   AL03's 282,326 for comparable ρ (×239). 29/14 still needs ~10^7 cells — beyond Lean `decide`.
2. **Shared-digit lemma (PROVED, VERIFIED 7983 cases).** Backward tree = branching system in an environment given by
   x's 3-adic digits. One dictionary: Lagarias–Weiss = fresh randomness, covering = adversarial environment,
   MIN = every environment, Tao = averaged.
3. **CONJ U (SPECULATION):** arithmetic tree ≥ as uniform as the independent BRW at the extremes (Exp 62b/63/64
   support it; Exp 65/66 show linear toys fail it).
4. **Sibling ladder (LEAN `LadderCycle.lean`).** c ↦ 4c+1 is a full cycle mod every 3^n (LTE);
   v₃(m²−1) ≥ 2 ⇒ empty fibres (Exp 67).
5. **Finite traps (Exp 68/69 VERIFIED; LEAN `NoTrap.lean`).** Every thin toy is thin at a small rational with a
   finite backward closure; the finite-matrix rate equals the observed rate exactly (0.4940, 0.5845, 0.3524).
   LEAN: Collatz has no finite closed set of unit rationals. Earlier "multiplicative ladder is the key" — RETRACTED.
6. **Temperature family (Exp 70).** Weights θ^a (θ = 1/2 Collatz, θ → 0 covering game). θ = 0.15 is exponentially
   thin with no trap ⇒ "thinness needs a finite trap" (Q-TRAP) REFUTED (INFERENCE, strong).
7. **L² criticality (Exp 71 VERIFIED; LEAN `DiagL2.lean`).** S_n = mean D_n² satisfies S_n = A S_{n−1} + OFF_n,
   OFF_n ≥ 0, A = 3(1−θ)/(1+θ). A = 1 exactly at θ = 1/2: Collatz's S_n grows linearly (+0.31/level);
   exponential for θ < 1/2, bounded for θ > 1/2. LEAN proves diagonal domination + A(1/2) = 1, A > 1 ↔ θ < 1/2.
   Hypothesis `hbij` (branch maps bijective mod 3^n) checked numerically (240/240), not proved in Lean.

## Please attack
- **(7) novelty:** is L² criticality of Tao's Syracuse variable at θ = 1/2 already in Tao 2019 or elsewhere? A
  quick search found nothing; the full paper is unchecked.
- **(7) the "+0.31 per level" linear growth:** it rests on numerics to n = 13 (increments 0.3103 → 0.3131, slowly
  rising). Is it really linear?
- **(6) θ = 0.15 "exponential":** it rests on n ≤ 13 fits. A polynomial with exponent about −9 is not excluded.
- **(5) Lean statements:** do `no_finite_trap`'s hypotheses (fixed denominator q, live = 3 ∤ c) faithfully capture
  "finite backward closure"?
- Whether any of 4–7 belongs in the arXiv note, or stays in the notes.

## Next planned
- Locate the θ threshold for the *minimum*; if it is strictly below 1/2, Collatz is in the thick phase with margin.
- Prove OFF_n → constant (ladder-correlation mixing = an L² shadow of Tao's fine-scale mixing).

All runs were capped: Python at 25% CPU and 1.5 GB; Lean at 4 GB (peak 3.3–3.5 GB).
