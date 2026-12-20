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

## Second Lean result: Theorem A (finite averaged form), in g⁻¹ coordinates

Generalize Tao's variable to a multiplier g ≡ 2 (mod 3) and letter weights P:
Y_g = Σ_{i≥0} 3^i · g^−(a₀+…+a_i). Let Q_n(g) be the collision energy of its law
mod 3^n, defined as for Syrac above. Let x_n be the average of Q_n over the
residues g ≡ 2 (mod 3) mod 3^n. Lean proves (`BetThmAg.thmA_g`, for the g-law
`syrg`/`lawKg`; proof in `BetT1`, `BetT1Count`, `BetT2`, `BetAvg`, `BetCS`,
`BetAvg2`, `BetThmA`, bridge `BetBridge`):

- **Recursion** (`S_rec`): x_{n+2} ≤ 3ΣP²·x_{n+1} + 9w₃·x_n + 9. Here w₃ is
  the weight of "charged" pairs of two-letter blocks.
- **Bound** (`thmA_finite`): if ρ = 3ΣP² + 9w₃ < 1, then x_n stays bounded.

These are stated for any nonnegative weights on finitely many letters with
total mass ≤ 1. The proof uses:
- an exact count of collision roots modulo 3^n (at most 1 or at most 3,
  depending on the pair type);
- a Cauchy–Schwarz bound for the charged pairs.

For geometric letters P(a) = (1−θ)θ^(a−1), the Lean definition of w₃ gives
9w₃ = 0.010084 at θ = ½, and ρ < 1 exactly when θ > 0.503973. That numerical
evaluation is done in Python (`experiments/e244_thmA_audit.py`), not in Lean.

**A concrete instance, with no hypotheses** (`BetA10.thmA_three_fifths`).
Take θ = 3/5 and truncate the letters at any K. Then x_n ≤ 310 for every
n ≥ 1. The bound 310 does not depend on K. The proof bounds ρ crudely:
- ΣP² ≤ (1−θ)/(1+θ) = 1/4;
- a charged pair needs a ≡ b (mod 6), so 9w₃ ≤ 18r·ΣP², with r = θ⁶/(1−θ⁶);
- so ρ ≤ 0.9703, against the true value of about 0.778.

This crude bound only works for θ in about [0.567, 0.764]
(`experiments/e246_A10_audit.py`). It does not reach θ* = 0.503973.

A fresh-agent statement audit rated this FAITHFUL. Its caveats:
- the result covers only the minus half g ≡ 2 (mod 3); on the plus half the
  average grows;
- it is a finite average over g mod 3^n, not a pointwise statement;
- the truncated letter law is not renormalised;
- the constant 310 is loose: observed values are about 3 for n ≤ 6.

The proof works in coordinates h = g⁻¹. `BetBridge` proves that the
collision energy of the g-law equals the h-pair sum (`Qgm_eq_QH`), and that
the two averages agree (`sum_Qgm_eq`).

Not yet in Lean:
- the limit to infinitely many letters. At θ = 3/5 this is only a monotone
  limit: all terms are ≥ 0 and the bound does not depend on K. It is still not
  written in Lean;
- ρ < 1 for θ between θ* and 0.567;
- the "almost every g" measure-theoretic step.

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
