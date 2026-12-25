# 6. The exceptional point g = −1

Every route toward the sharp threshold θ > ½ has run into the point g = −1, the torsion point of the parameter group. This chapter explains why, and records what is now known about −1 exactly: a threshold θ_c pinned two-sided to (0.50024, 0.50025).

Sources: `paper/bet2prime_outline.md` §5b, `paper/ideas.md` I42–I44, experiments e222–e238, e348, e384, e388–e399.

## 6.1 The point itself: Q_n grows by exactly M per level

**Torsion lemma (PROVED (paper); injectivity step LEAN as `BetTorsion.signed_inj`).**
- Let s = v₃(g + 1). For n ≤ s, Y mod 3^n = Σ_{i<n} 3^i ε_i with signs ε_i = (−1)^{S_{i+1}}.
- The map from sign vectors to residues is injective: the first differing digit contributes ±2·3^i.
- The signs form a Markov chain that flips with probability P(letter odd) = 1/(1+θ). Hence

```latex
Q_n(g) = M^n \quad (n \le v_3(g+1)), \qquad M = 3\,\frac{1+\theta^2}{(1+\theta)^2} \;\; (=5/3 \text{ at } \theta=\tfrac12).
```

- At g = −1 itself (s = ∞) this holds for every n, so −1 never has an L² density, for any θ < 1.
- Near −1, wherever the density exists (a.e. for θ > θ*, by Theorem A), its norm is at least M^s on the shell v₃(g+1) = s. That shell has Haar mass 2·3^{−s}, so Σ_s 3^{−s}M^s = Σ ρ₀^s is finite. This is consistent with Theorem A.
- **Consequence (PROVED).** No bound uniform over a neighbourhood of −1 can reach θ = ½. Any proof of Lemma D must let its constants depend on v₃(g + 1).

**Spectral form (e399, from an external collaborator's note; PROVED (paper), VERIFIED).** The layer operator H_k of Chapter 5 satisfies 0 ≤ H_k ≤ M·I for every g, with H_k = M·I exactly at g = −1. For g ≠ −1 its top eigenvalue is below M and approaches it numerically (1.6662 against 1.6667 at θ = ½, k = 6; VERIFIED e399, k ≤ 6). So M is the sharp history-uniform bound: any argument that bounds δ_k/δ_{k−1} by the operator norm alone cannot beat M > 1, because −1 attains it. The barrier becomes a statement about one explicit quadratic form.

## 6.2 The −1 coset and its pair chain

The depth-r method (Theorem A_r, Chapter 4) cuts the minus half into cosets B and asks whether the charged weight f_r(B) of colliding r-blocks is below 1 − A₂ (the coset **closes**). The coset containing −1, B_r(−1) = {g ≡ −1 mod 3^{r−1}}, is the hardest one tested:

- **CONJ M (VERIFIED 34/34, e236):** B_r(−1) maximizes f_r among depth-r cosets. The runner-up is always the neighbouring shell. The margin is thin at large θ (ratio 1.000 at θ = 0.9).

**Exact pair chain (PROVED, short derivation; e235 reproduces the brute force e224 to every printed digit).**
- At −1 a collision forces equal sign vectors (torsion lemma). What remains is a digit-by-digit carry condition on the difference of letter sums.
- In defect coordinates (k, D), with D the difference of partial sums and k the normalized carry:
  - **odd branch:** passes iff d ≡ k (mod 3), then k′ = (d − k)/3;
  - **even branch:** passes iff d ≡ −(k + 2D) (mod 3), then k′ = (k + 2D + d)/3;
  - in both, D′ = D + d with d = y − x, and the weight is 3p_x p_y.
- φ_r := f_r(B_r(−1)) is 3^r times the surviving weight after r digits.

**The tied state and the renewal.**
- The state (k, D) = (0, 0), equal letters, is a self-loop of weight 3Σp² = A₂.
- Untied excursions return to it. An explicit example is the pair u = (1, 10, x, w), v = (7, 2, x+2, w): it is charged on B_r(−1) for every r (PROVED, direct check).
- With g_j the first-return weights, the tied mass grows at the Perron rate λ solving

```latex
1 = \frac{A_2}{\lambda} + \sum_j g_j \lambda^{-j}.
```

- So the −1 coset closes iff A₂ + G(1) < 1, where G(1) = Σ_j g_j ≈ 6.4·10⁻⁴ at θ = ½. The renewal step is standard; it needs one premise, that the untied survival rate is < 1 (INFERENCE in the outline; now settled on [0.50025, 0.9] by e398, §6.3).
- The length-3 returns have a closed form (PROVED, e238):

```latex
g_3(\theta) = \frac{54(1-\theta)^4}{(1+\theta)^2(1-\theta^4)}\left[\frac{\theta^{18}}{1-\theta^{16}} + \frac{\theta^{12}}{1-\theta^{12}}\right].
```

## 6.3 The threshold θ_c, two-sided

| side | statement | label | evidence |
|---|---|---|---|
| barrier | φ_r → ∞ for every θ ∈ (½, 0.50024] | PROVED, computer-assisted | e393: A₂ + G_low > 1 with proven float bounds on an exact-rational interval grid |
| barrier | A₂ + φ_r ≥ 1 at **every** depth r ≥ 2 on that range: the −1 coset never closes | PROVED, computer-assisted | e394: truncated chain r ≤ 150 plus renewal-window tail |
| closing | φ_r → 0 geometrically for every θ ∈ [0.50025, 0.9] | PROVED, computer-assisted | e398: robust residue certificate, worst rate R = 0.99998146; wrong variant at [0.50020, 0.50021] gives R = 1.000125 |

So **θ_c ∈ (0.50024, 0.50025)** for the −1 coset, about 2.4·10⁻⁴ above ½. All three rows were attacked by fresh reviewers (HOLDS WITH CAVEATS). All are "given the −1 chain formula", and none is LEAN.

**What this does and does not say (CORRECTIONS from review, kept visible).**
- It rules out only *finite, uniform-depth coset certificates* on (½, θ_c]. Lemma D needs only that the Haar measure of non-closing cosets tends to 0. A single bad coset of measure ~3^{−r} does not block it.
- On the closing side the depth is not uniform. The proven bound is ~1.1·10⁶ at θ = 0.50025, ~10⁴ at 0.501 (actual depth 9), and ~37 at 0.6.
- It is not an a.e. result on the minus half. That still needs CONJ M (or a full coset partition) and Theorem A_r.

**Single-θ a.e. result (PROVED (paper), computer-assisted, rigorous arithmetic; not LEAN).** At θ = 0.501 the whole minus half is partitioned into 27 certified-closing cosets of depths 4–9, with worst margin 5.41·10⁻⁵ (e348; exact rationals and proven rounding bounds in e384; audit e385). Given Theorem A_r, almost every g ≡ 2 (mod 3) then has an L² density at θ = 0.501. This is the closest the programme has come to ½ on a full half.

## 6.4 Inside the untied chain

At θ ≤ θ_c the −1 coset provably never closes (§6.3), so the untied rate is not needed for closing there. It is still the natural model problem: at θ = ½ it is 0.821918 (VERIFIED, exact spectral radius on the reachable sector), and "untied rate < 1" is CONJ.

- **Locks (PROVED).** Two families of states are fixed by equal letters:
  - k = 0: equal odd letters, rate κ₀ = 3(1−θ)²/(1−θ⁴) (0.8 at ½);
  - k = D: equal even letters (0.2 at ½).
- **Depth lemmas (PROVED).** With m = min(v₃k, v₃(k − D)):
  - equal letters never increase m;
  - m ≥ j forces max(|k|, |D|) ≥ 3^j.
- **Obstruction (PROVED).** The states (2, −2 + 8·3^u) have depth 0, yet reach a depth-u lock with weight κ₀θ². So no growing (unbounded) potential that depends only on the depth certifies the untied rate (PROVED, e390). Bounded potentials of the depth also fail numerically (VERIFIED, e390 review; LOG CORRECTION).
- **Equal-run law (PROVED (paper), e397; exact Fractions check on 1.6M cases plus an independent 1.43M-case brute force).** With D fixed,

```latex
E_t(k,D) \le (1+\theta^2)^{v_3 D}\,\kappa_0^{\,t} = \left(\frac{A_2}{\kappa_0}\right)^{v_3 D}\kappa_0^{\,t},
```

  with equality at the odd lock for t ≥ v₃D. The proof reads the backward steps as the 3-adic iterated function system {z ↦ −3z, z ↦ 3z − 2} on z = k/D. It has exactly v₃D levels of complete overlap and is disjoint below them.
- **The IFS view (I43).** In general, E_t(k, D) is the weight of the words whose 3-adic address is k. The untied rate is the sup-density (L^∞) exponent of a random affine measure on ℤ₃: an L^∞ cousin, in miniature, of the L² problem of the whole book. Reading (INFERENCE): the −1 chain is W_D in miniature, a small model of the wall of Chapter 7.
- **Robust residue certificates (e398).** The closing side avoids the untied rate entirely. It takes, for each residue mod 27, the maximum of the one-step sum over its 9 lifts mod 81, and closes the full chain with no loss against the renewal rate. At θ ≤ θ_c the method cannot certify the untied rate, because the residue class of (0, 0) contains the tied loop.

## 6.5 Why −1 matters for the whole problem

- −1 is the identity of the 3-adic parameter group modulo torsion and the unique point where every Fourier phase is resonant. The other minus-half obstructions (E1, D2, …) are weaker versions of the same kind of exact coincidence (Chapter 7). On the plus half, g = 1 is a stronger degeneracy: μ₁ is an atom and the depth-2 argument cannot close there at any θ (Wall W+, outline §0, §6).
- Below θ_c the bad coset is supercritical, so (Barrier, INFERENCE, outline §5b) Lemma D on (½, θ_c] must come from *shell-by-shell* arguments whose constants grow with v₃(g + 1) (Lemma D′, Chapter 7). No uniform-depth argument can do it.
- The size of the gap, θ_c − ½ ≈ 2.4·10⁻⁴, is set by the tiny return mass G ≈ 6·10⁻⁴ of exact first-order overlaps at −1.
