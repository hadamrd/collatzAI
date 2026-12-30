# The holomorphic lens (started 2026-12-30)

Nothing here proves Collatz. Labels as in ROADMAP.md.

**Prior art (SOURCED, abstracts only).**
- Chamberland, a real continuous extension (1996).
- Letherman–Schleicher–Wood, Experiment. Math. 8 (1999) 241–251: entire functions reproducing 3n + 1 on ℤ; all integers in the Fatou set; no integer in a Baker domain. Their construction may differ from the plain interpolation below; not read in full.
- Lakshminarayanan–Ramohan (2012).
- arXiv:2611.11641 (2026), unread.

**Object.** f_d(z) = (z/2)·cos²(πz/2) + ((3z + d)/2)·sin²(πz/2), which equals T_d on ℤ.

**Lemma H1 (PROVED, one line).** f_d′(n) = 1/2 for n even and 3/2 for n odd, because sin(πz/2)cos(πz/2) vanishes on ℤ. So an integer cycle of shape (L, k) has multiplier 3^k/2^L.
- A positive cycle of 3n + 1 needs D = 2^L − 3^k > 0, so it is **attracting**.
- A positive cycle of 3n − 1 needs D < 0, so it is **repelling**; for example {5, 7, 10} has multiplier 9/8.
- This is a genuine sign asymmetry, unlike everything in duality.md. The negative cycles of 3n + 1 (−1, −5, −17) are repelling.

**Lemma H2 (PROVED asymptotically, elementary).** Near each integer m there is one real critical point of f_d, at distance ≈ 2·f_d′(m)/(π²·m): 0.101/m for even m (VERIFIED: 0.101 at m = 100, 200, 400) and ≈ 0.30/m for odd m.

**Test: does Fatou's "every attracting cycle captures a critical point" constrain hypothetical 3n + 1 cycles? (e461)**
- d = +1: 394/400 real critical points near m = 1..400 converge to the same integer cycle as m. The other 6 are undecided after 3000 steps; they lie near 1, 3, 5, 62, 334, 338, plausibly Chamberland's non-integer attracting 2-cycle near 1.19 / 2.14.
- d = −1: **0/400**. The critical points abandon the repelling cycles and go to the attracting fixed point 0 or stay undecided.
- d = 5: 252/400 shadow; the rest are undecided (weakly attracting cycles, slow convergence).
- **KILL (INFERENCE, robust).** For 3n + 1 the cost is paid automatically. The critical point at distance ~1/(π²m) next to each cycle element follows that element. In the quadratic model of the return map F = f^L near a cycle point, x ↦ λx + ax² with a ~ π²n/2, F's critical point at λ/(2a) ~ 1/(π²n) is that same critical point, and it always lies in the immediate basin.
- So "attracting cycles cost critical points" gives no bound on 3n + 1 cycles. The sign asymmetry is real, but it is consumed locally.

**Divergence.** It would need "no wandering domain contains an integer". The critical values f(c_m) ≈ T(m) are unbounded, so f is not in the Eremenko–Lyubich class B, and the no-escaping-Fatou-components theorems do not apply. Not pursued (INFERENCE).
