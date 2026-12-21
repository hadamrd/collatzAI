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

**Infinitely many letters** (`BetKinf.thmA_three_fifths_inf`). The Lean law
with infinitely many letters is the series over all words in ℕ^n. The
K-truncated law is its partial sum over the box [0,K)^n, so the truncations
converge to it (`tendsto_syrg`). Passing to the limit gives, at θ = 3/5, that
the average of Q_n(g) over g ≡ 2 (mod 3) is ≤ 310 for every n ≥ 1, for Tao's
type of law with infinitely many geometric letters. `lawInf_mass` proves the
limit law has total mass exactly 1, so it is not degenerate. An independent
exact computation (`experiments/e247_Kinf_audit.py`) gives the true averages
1.594, 2.083 and 2.466 for n = 1, 2, 3.

**The "almost every g" step, in finite form** (`BetAE.ae_finite`, θ = 3/5).
Lean proves that n ↦ Q_n(g) is nondecreasing (`QgInf_mono`): the law at level
n+1, summed over each 3-element fibre mod 3^n, gives the law at level n, and
then Cauchy–Schwarz applies. Lean also proves that Q_n(g) depends only on
g mod 3^n (`QgInf_mod`). With Markov's inequality this gives:

> among the 3^(N−1) residues g ≡ 2 (mod 3) mod 3^N, at most 310·3^(N−1)/T
> have Q_n(g) > T for some n ≤ N.

In Haar measure: the set {g : max_{n≤N} Q_n(g) > T} has measure ≤ 310/T,
for every N. Two steps remain on paper only:
- letting N → ∞ and then T → ∞, which gives sup_n Q_n(g) < ∞ for Haar-almost
  every g ≡ 2 (mod 3);
- the standard fact that a bounded sup_n Q_n means the law has an L² density.

A fresh-agent statement audit rated `BetKinf` and `BetAE` FAITHFUL. Caveats:
- "Infinitely many letters" means the letter values are not truncated; the
  law mod 3^n only ever sees n letters.
- Lean has no Haar measure. The phrase "measure ≤ 310/T" is the reading of a
  count of residues.
- With the constant 310 the bound only says something for T > 310. The
  paper's B(0.6) is about 3.87.

**Down to θ = 101/200 = 0.505** (`BetA10b.thmA_101_200`,
`BetA10bInf.thmA_101_200_inf`, `BetA10bInf.ae_101_200`). The charged-pair
condition reduces to residues (`T3b_imp`):
- the first letters satisfy a ≡ b (mod 6); write a − b = 6t;
- the second letters satisfy u ≡ v (mod 2) and u − v ≡ (−1)^u t (mod 3).

So w₃ is bounded by exact geometric class sums. The bound equals the true
infinite-letter w₃: the ratio to the truncated w₃ is 1.0000 at K = 26 in
`experiments/e249_A10b_audit.py`. At θ = 101/200 it gives ρ ≤ 0.99741 < 1,
which norm_num checks exactly. The consequences:
- avg Q_n ≤ 3500 for every truncation and for the untruncated law;
- the finite-form a.e. statement holds with 3500 in place of 310.

This is proved at the single point θ = 0.505, within 0.0011 of the method's
threshold θ* = 0.503973. At θ = ½ the same bound gives 1.0101 > 1, as it must.

**θ = 63/125 = 0.504** (`BetA10c`). `thmA_of_num` turns any numerical
certificate ρ ≤ 1 − 9/C into avg Q_n ≤ C, for the truncated law, the
untruncated law and the finite a.e. form. The certificate at θ = 0.504 with
C = 150000 is checked by norm_num. So Lean proves Theorem A (finite averaged
form, g ≡ 2 mod 3 half) at θ = 0.504, which is 2.7·10⁻⁵ above θ*. At
θ = 0.5039, below θ*, the bound is 1.000185 > 1 and no certificate exists
(`experiments/e251_A10c_audit.py`).

Facts about θ* itself are checked outside Lean
(`experiments/e250_rho_symbolic.py`, exact Sturm sequences): the closed form
ρ(θ) is strictly decreasing on (0,1), and it crosses 1 exactly once, at θ*.

A fresh-agent statement audit rated `BetA10b` and `BetA10bInf` FAITHFUL. Its
caveats:
- Lean proves only the inequality w₃ ≤ bound. That the bound equals the true
  w₃ is a numerical check.
- The constant 3500 is far above the true averages.

Not yet in Lean:
- a single Lean statement for every θ > θ*. Each rational θ > θ* needs its own
  numeric certificate;
- the two measure-theoretic packaging steps just listed.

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

## Open problem: the Collatz Rauzy fractal (paper results, not Lean)

Read Tao's variable at θ = ½ through two lenses at once, its real size and its
3-adic digits. It is then the stationary law μ of the two Collatz branches

  ψ₀(y) = y/2,   ψ₁(y) = (3y+1)/2,   chosen by a fair coin, acting on ℝ × Q₃.

Each branch has Haar Jacobian exactly ½ there. Proved on paper (`paper/adelic.md` §3–§9):
- for every letter law other than Tao's, i.e. every θ ≠ ½, the joint law is
  singular (entropy is below volume contraction);
- at θ = ½: μ has a density ⟺ there is a set K ⊂ ℝ × Q₃ of finite positive
  Haar measure with K = ψ₀K ⊔ ψ₁K (a.e. disjoint) ⟺ the 2-adic Syracuse map
  has a measure-preserving geometric natural extension on Z₂ × K. The density
  is then constant on K. We call K the **Collatz Rauzy fractal**;
- no such K can contain a box around the trivial-cycle point (1, 1),
  because ψ₀₀₁₁₀(1) = ψ₁₀₀₀₀(1) = 19/32.

**Open problem.** Does the Collatz Rauzy fractal exist, i.e. is the joint
(real, 3-adic) law of Tao's variable absolutely continuous? Existence would
imply Tao's 3-adic absolute continuity by projection. Numerics so far (exact
cylinder L² up to depth 23) do not decide it. This is a question about the
variable, not about the Collatz conjecture.

## Prior art

- Collatz Rauzy fractal: we found no prior statement of the tile / natural-extension
  equivalence for {y/2, (3y+1)/2} on ℝ × Q₃. The abstract equivalence is standard
  (Lagarias–Wang style). Rational self-affine tiles (Steiner–Thuswaldner, arXiv:1203.0758)
  use a single base, and base 3/2 lives in ℝ × Q₂. Petojević–Tamura (arXiv:2611.39424)
  study a log-real × Z₃ Collatz chain (nonsingularity, ergodicity) with no tile or
  stationary law. Details in `paper/adelic.md` §11.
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
