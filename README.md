# collatzAI

A research notebook on the 3-adic Syracuse random variable that appears in
Tao's work on the Collatz map. Notes are in `paper/`, experiments in
`experiments/`, and Lean 4 proofs in `experiments/lean/`.

**This repository does not prove the Collatz conjecture, and does not claim to.**

## The Lean headline, in plain words

Let a₁, a₂, … be independent random integers with P(a = k) = 2^−k for
k = 1, 2, … . Tao's Syracuse variable is the 3-adic series

    Syrac = Σ_{i≥0} 3^i · 2^−(a₁+…+a_{i+1}).

Write p_n(x) = P(Syrac ≡ x mod 3^n), and

    Q_n = 3^n · Σ_x p_n(x)²,

the normalized L² mass of the law of Syrac at resolution 3^n (Pratiher's c_n,
arXiv:1608.03600). The Lean development proves:

**Q_n → ∞.** So the law of Syrac cannot have a square-integrable density
with respect to 3-adic Haar measure; this resolution-by-resolution form is
what is proved.

| What | Lean theorem | File |
|---|---|---|
| Q_n is unbounded, nondecreasing, and → ∞ | `Q_unbounded`, `Q_mono`, `Q_tendsto_atTop` | `EHead.lean`, `ELink.lean` |
| Tao's recursion for the law mod 3^n is exactly the law of the series (any letter weights, letters below K) | `syr_eq_lawK` | `ETao.lean` |
| The same with all Geom(½) letters, as a convergent sum over letter words; total mass 1 | `tao_law_hasSum`, `tao_law_mass` | `ETaoLimit.lean` |
| Q_n written with p_n, and → ∞ | `Q_eq_tao`, `tao_L2_mass_tendsto` | `ETaoLimit.lean` |
| Q₁ = 5/3, Q₂ = 15/7 | `Q_one`, `Q_two` | `EHeadAudit.lean` |

All theorems use only Lean's standard axioms (`propext`, `Classical.choice`,
`Quot.sound`), contain no `sorry`, and were replayed with `leanchecker`.
Each statement was also audited:
- exact rational recomputation in Python;
- wrong variants that must fail, checked in the kernel;
- an independent reviewer trying to show the statement is weaker than claimed.

Audit records are in `paper/workstream0.md`.

The proof is elementary and does not use Tao's mixing estimate (Prop. 1.14):
- an exact expansion Q_{n+1} = A·Q_n + X_n with A ≥ 1 and X_n ≥ 0;
- a Cauchy–Schwarz bound on the odd letters, which forces X_n to stay
  positive if Q were bounded.

## What is *not* in Lean (the "syr ↔ Tao" gap)

- Lean has no probability space and no 3-adic random variable here. The law
  p_n(x) is defined as the sum, over the first n letters w, of
  Π 2^−w_i · [Σ_{i<n} 3^i (2⁻¹)^(w₁+…+w_{i+1}) = x in ℤ/3^nℤ].
  That this sum *is* P(Syrac ≡ x mod 3^n) is the definition of independent
  letters together with the fact that terms i ≥ n vanish mod 3^n. This modelling
  step is stated on paper, not in Lean. It is checked exactly for small n and by
  Monte Carlo.
- The measure-theoretic statement "no L² density on ℤ₃" is not proved in
  *this* repository.
- Q_n is Pratiher's c_n by his definition and by matching values (c₁, c₂ in
  Lean; c₁₆ numerically).

## Prior art

- N. El Jaouhari's Lean project `uniform-syracuse-atoms-lean`
  (github.com/neljaouh/uniform-syracuse-atoms-lean) already proves, using a
  Lean formalization of Tao's mixing estimate, two stronger results:
  - linear growth of the same quantity, as the collision energy (2/3)·Q_n;
  - that the Syracuse density on the 3-adic units is not in L².

  The relevant theorems are `collisionEnergy_linear` with `atom_floor`, and
  `model_not_memLp_two`. Our independent replay of that build at commit
  `e4a195f` (`paper/eljaouhari_replication_report.md`) kernel-checked the
  modules that contain them.
  Our contribution is a short, mixing-free proof of unboundedness and an
  explicit formalization of the series-to-recursion step.
- Pratiher (arXiv:1608.03600) studies c_n and conjectures c_n ≈ 0.47n.

## Building

The Lean project in `experiments/lean` uses Lean v4.35.0 and a pinned Mathlib;
build a module with `lake build EHead` (each build needs about 4 GB of memory).
