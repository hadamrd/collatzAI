# Outline — short arXiv note (draft, 2026-12-16)

**Working title:** Machine-checked worst-case bounds for the 3x+1 backward tree, exact finite-memory game values,
and a reduction to a fine-scale 3-adic regularity question.

**Claims we will NOT make:** any rate record (Applegate–Lagarias 2003 have 29/14 < our 27/13); anything about
convergence of Collatz orbits; positive density or x^{1−ε}.

---

## 1. Introduction (1 page)
- Backward Syracuse tree; covering rate = worst-case cost per backward step.
- Known: Applegate–Lagarias 2003 certificates (rate 29/14, computer-checked, not formally verified); Lagarias–Weiss
  constant η* = 1.64179 as heuristic limit (AL03 §5); KL03 difference inequalities (λ_11 = 1.7922); Wirsching's
  density program, Tavares 2026 (arXiv 2608.27617: Conj. 1 and 3 proved, Conj. 2 open ⇒ residue-level (⋆3) needed).
- Contributions (each with its label):
  1. Formal verification, two kernels (Lean 4 + nanoda), explicit constant. [LEAN]
  2. Rigorous counting floor η* for the covering rate. [PROVED]
  3. Exact finite-memory game values v_m, m = 2..16, two independent programs; empirical √m law. [VERIFIED / INFERENCE]
  4. λ_k < 2 strictly at every finite KL level. [LEAN]
  5. Reduction: KL feasibility ⇔ no exponentially thin 3-adic backward tree (MIN); relation to Wirsching (⋆3). [PROVED]

## 2. Setup
- Letters, validity mod 3, liveness; Lmin_n(x) depends only on x mod 3ⁿ.
- Reachability vs. thinness: covering bounds give *one* small ancestor; they count nothing. (Scope note.)

## 3. The covering game
- Memory-m operator F; eigen-chain gives v_m = c/p exactly; Good.lift ⇒ v_{m+1} ≤ v_m.
- Table v_m (m = 2..16) and ancestor factors 2^{v_m}/3.
- Counting floor: no rate below η* (proof).
- Comparison with AL03's level-l game (adaptive prefix code ≠ fixed memory); translation ones-ratio = n/cost.
- Fit v_m ≈ η* + 1.743/√m, out-of-sample m = 16 prediction (error 5·10⁻⁴); refuted closed form via 5x+1.
- Negative results (e59/e60): certificates are not additive in digits; soft-min / density potentials give η*, not v_m.

## 4. Formal verification
- Statement: ∀x (3∤x) ∀n ∃ ancestor y, 3ⁿy ≤ 2^{21+11⌊n/5⌋}·x (`Cover10.main_anc`).
- Architecture: generic soundness `cover`, chunked tables, sliced `decide +kernel`.
- Trust chain: axioms (propext, Quot.sound, Classical.choice), nanoda re-check, tamper controls T0/T1/T2.
- Cost: m = 10 — Lean 2822 s / 2.1 GB, nanoda 4427 s / 1.3 GB. Why m = 16 is out of reach formally (state count).
- Discussion: formal verification of AL03's 29/14 certificate as natural follow-up.

## 5. Krasikov–Lagarias at finite level
- Theorem λ_k < 2 for all k ≥ 2 (proof + Lean `KLTwo.lean`); consistency with KL03 §6 and AL-II §4.
- Correct consequence: no single finite level gives exponent 1; exponents → 1 need λ_k → 2 (limit statement).

## 6. Reduction to MIN
- Thm 13: KL feasibility ⇔ no exponentially thin backward tree at any 3-adic point.
- Thm 21: Syracuse-tilt route to x^{1−ε} under the same condition.
- Evidence: depth-31 search, polynomial (not exponential) decay at minima; −1 singularity d_n(−1) ≥ (3/2)^{n−1} [LEAN].
- Arithmetic matters: linear toy model with the same self-similarity *has* a thin point.
- Relation to Wirsching (⋆3) / Tavares 2026: same residue-level uniformity is the remaining gap.

## 7. Outlook
- Covering ↔ density gap (1.64 vs ≈2.08) = worst-case vs average; MIN is the shared wall.

## Appendix
- Reproduction commands, certificate hashes, resource caps.

---

## Before writing (blocking)
- [ ] Read Lagarias–Weiss 1992 and Lagarias annotated bibliographies (math/0309224, math/0608208).
- [ ] Check Wirsching LNM 1681 Ch. III for the Thm 13 direction and for any fixed-memory game values.
- [ ] Verify the AL03 every-depth translation in writing (currently INFERENCE).
- [ ] Re-check Thm 13 proof text for the exact equivalence statement against Wirsching (⋆3).
- [ ] Confirm T3 is not in AL-II footnote / later Krasikov work.
