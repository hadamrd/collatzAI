# Summary: what transfers, what doesn't, and the missing ingredient

**No claim about Collatz is made beyond the small Lean lemmas listed.** Details are in `proof_map.md`,
`template.md`, `collatz_translation.md`, `attacks.md` and `../experiments/README.md`.

## The RH proof, in one sentence
Chebyshev's principle, "a nonzero integer is ≥ 1", applied to a covolume built from m ≈ √x composed theta lifts
over a CM field:
- divisibility at inert primes reproduces the prime sum, prime by prime;
- the archimedean size is computed independently, with the same constants;
- the main terms cancel, the gain is collected m times, and the cost is paid once;
- Landau's positivity turns the resulting one-sided bound into RH (`star_inequality`, `New.grh`; VERIFIED by
  reading; build in progress, see `build_report.md`).

## What transfers to Collatz
1. **The positivity/Landau slot, cleanly.** Collatz ⇔ the exceptional count E(x) is small.
   - One bad orbit forces E(x) ≥ x^{0.84} (Krasikov–Lagarias, SOURCED).
   - An elementary version (E(2^j a) ≥ j+1, plus the equivalence) is **formalized in Lean** with only the
     standard axioms.
   - Planted bad cycles in 3x+d produce loud, positive-density basins (41/41, VERIFIED).
2. **The role of sign as the "critical line."** 3x+1 on ℤ is conjugate to 3x−1 (Lean `Tz_neg`), and 1-heavy
   periodic orbits are negative (Lean `neg_of_heavy_cycle_eq`). So any proof must use n > 0, just as RH uses
   one-sided positivity.
3. **The cycle squeeze pipeline** reproduces the literature (Eliahou's 17,087,915 at 2^40).

## What doesn't transfer
- **Integral object whose local valuations are the statistic (slot 2/3):** E(x) has no Euler product. The
  natural integers (2^L·T^L(n₀), c_v) see one orbit and one prime.
- **Independent size (slot 4):** for divergence the integer's size *is* the orbit value, so the squeeze is
  tautological. The 2-adic constraint leaks at ≈ 0.05 bits/step (entropic, VERIFIED numerically).
- **Amplification (slot 5):** cycle rotations and repetitions give equivalent constraints (VERIFIED algebra), and
  average statistics are cycle-blind (VERIFIED).

## The single most important missing ingredient
**An integral object built from all orbits up to x whose archimedean size can be computed — to within its
linear term — without running the dynamics, and whose local divisibility encodes E(x).**

In the F₂[x] dictionary this is the replacement for the one property that fails over ℤ: worst-case
non-expansion (|x+1| = |x| but |3| ≠ |2|). In the RH proof, period formulas (Chowla–Selberg) did this job.
Collatz has no known analogue.
