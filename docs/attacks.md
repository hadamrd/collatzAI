# Three concrete attack attempts, ranked

Each attack states what would have to be proved, the template slot it fills, the evidence, and the **first
point where it fails or is unknown**. No attack succeeds. Labels as elsewhere.

---

## Attack 1 (most promising): power-saving bound for the exceptional set — the Landau slot

**Statement to prove.** There is δ > 0 with

  E(x) := #{n ≤ x : the orbit of n does not reach 1} ≤ x^{0.84 − δ}  for all large x.

**Why it suffices.**
- *SOURCED:* Krasikov–Lagarias 2003: π_a(x) ≥ x^{0.84} for every a ≢ 0 (mod 3).
- *INFERENCE:* a bad orbit contains such an a, so E(x) ≥ x^{0.84}, which contradicts the bound.
- *VERIFIED (Lean, `experiments/lean/BasinDeficit.lean`), weak form:*
  - `le_E_of_bad`: one bad a ⇒ E(2^j a) ≥ j + 1.
  - `collatz_of_E_small`: if every a ≥ 1 has a j with E(2^j a) ≤ j, then Collatz holds.
  - `E_eq_zero_of_collatz`: the converse.
  - Axioms: propext, Classical.choice, Quot.sound only.
- So "Collatz ⇔ E is small" is an equivalence with a *positive* statistic. Any improvement of the provable
  tree-growth exponent lowers the needed saving.

**Template slot.** Slot 1 (positivity → one-sided bound). This is the one slot that transfers cleanly:
- E has nonnegative "coefficients";
- one bad object produces a power-size signal;
- Exp. 3 suggests the true signal is linear in x with amplitude ~ c/size (a·density ∈ [1.3, 14.4] for 3x+1
  trees), mirroring x^β/|ρ|.

**Evidence for.**
- E(x) = 0 for x < 2^34 (my verification; ≥ 2^68–2^71 in the literature, SOURCED).
- Planted bad cycles in 3x+d always produce positive-density basins (41 cycles, growth exponents 0.98–1.01;
  Exp. 3), so the signal is real and loud in every generalized map where bad orbits exist.

**Evidence against / first failure point.**
- **Slot 2 is empty.** No integral object is known whose divisibility encodes E(x), or the basins, prime by
  prime. In RH, Λ(n) *is* log p, and the statistic is literally a sum of local valuations. E(x) is defined
  through eventual dynamics, with no multiplicative structure and no Euler product.
- **Even the weakest nontrivial version is open.** Proving E(x) = o(x) — that is, the set of n reaching 1 has
  density 1 — appears to be open (INFERENCE from Tao 2019's "almost bounded values" being the state of the art;
  not re-checked against a survey). The template needs E(x) ≤ x^{0.84−δ}, which is much stronger.
- **Unknown:** whether the Krasikov–Lagarias difference inequalities (a linear-programming system over residue
  classes mod 3^k) can be "dualized" into an *upper* bound on the non-basin part. That would be the Collatz
  analogue of a zero-density estimate.

---

## Attack 2: divergence as 2-adic rationality, squeezed by an archimedean evaluation

**Statement to prove.** For every non-periodic parity sequence v that is 1-heavy (all partial products
3^{k_j}/2^j ≥ c > 0 and liminf k_j/j ≥ θ), the 2-adic integer Φ^{−1}(v) = −Σ_i 2^{d_i}/3^{i+1} is not a
positive integer.

**Template slots.**
- Slot 2: N_L = 3^k n₀ + c_v.
- Slot 3: 2^L ∥ N_L (the local gain at the single prime 2).
- Slot 4: needed. An *independent* upper bound N_L ≤ 2^L·(something) contradicting T^L(n₀) → ∞.

**Evidence.**
- *VERIFIED (Exp. 1):* random and critical 1-heavy sequences have slack L − log₂ r_L ≈ 1.44 = 1/ln 2,
  non-growing, i.e. their 2-adic values look random. Exact periodic 1-heavy patterns give **negative**
  rationals (−1, −5, −19/11); Lean `neg_of_heavy_cycle_eq` proves this in general.
- *VERIFIED (Exp. 1, data to 2^34):* the smallest start with a 1-heavy prefix of length L is ≈ 2^{L/16.3} at
  L = 546, trending toward the entropy prediction 2^{0.05L}. A single integer would need slope 1 in slack;
  counting gives 0.95. So the leak is **0.05 bits per step, entropic**.

**First failure point.**
- **Slot 4, immediately.** The squeeze "2^L | N_L ⇒ N_L ≥ 2^L" is equivalent to T^L(n₀) ≥ 1: the divisibility
  and the size are the same number (`collatz_translation.md` §3). No independent archimedean evaluation of N_L
  exists.
- A p-adic linear forms bound (Yu) adds nothing, because v₂(N_L) = L is exact.
- The periodicity conjecture (Φ preserves ℚ) would not suffice either. Divergence needs v to be
  *non*-periodic, and then n₀ ∈ ℤ is a statement about an irrational-looking 2-adic series hitting ℤ — a
  Mahler-type transcendence problem with no known method.

---

## Attack 3: the cycle squeeze with an amplification parameter

**Statement to prove.** For all k ≥ 2 and L with 2^L > 3^k, and every parity vector with k odd steps other
than the trivial cycle, (2^L − 3^k) ∤ c_v. Quantitatively: n₀ = c_v/(2^L − 3^k) < M(k) for an explicit
M(k) below the verification bound, with an amplification to make M(k) *decrease* relative to verification.

**Template slots.**
- Slot 2: c_v.
- Slot 3: D = 2^L − 3^k divides c_v.
- Slot 4: 0 < L ln 2 − k ln 3 ≤ k/(3m).
- Slot 5: needed.

**Evidence.**
- *VERIFIED (Exp. 2):* the pipeline reproduces the literature:
  - the exhaustive cycle equation finds exactly the known cycles of 3x±1, 3x+5 and 5x+1;
  - M = 2^40 gives L ≥ 17,087,915 (Eliahou);
  - M = 2^68 gives L ≥ 114,208,327,604;
  - 1-cycles: none for 2 ≤ k ≤ 3000 (Steiner's theorem covers all k, SOURCED).
- *SOURCED:* m-block cycles are excluded for m ≤ 91 (Hercher 2023), with Baker-type losses growing with m.

**First failure point.**
- **Slot 5: no amplification exists.**
  - Rotating the cycle gives equivalent divisibilities (2^{a_i}c_{i+1} = 3c_i + D with D odd; VERIFIED algebra).
  - Repeating the cycle scales (L, k, Λ) together.
  - So the squeeze is used once, with error k/(3m) vs Λ_k ≥ k^{−C}. This only gives k ≥ (3M)^{1/(C+1)}: a
    lower bound that grows with M and never closes.
- **Slot 4 is also only an inequality.** The size side is not computed to the linear term (there is no
  "main term" to cancel). The m-block analysis shows the losses accumulating per block: exactly the leak
  expected in the prompt, here VERIFIED to be structural rather than technical.
- **Unknown:** whether *different* cycles (or different parity vectors with the same (L, k)) could be combined,
  e.g. via the product ∏_v c_v over all necklaces, so that divisibilities add while sizes are computable. I
  found no identity making this work.

---

## Ranking rationale

1. **Attack 1** is the only one where a template slot (slot 1) transfers fully, with a formal proof of the
   reduction. Its failure is at slot 2, "no integral object", which is also where the RH proof's novelty lay.
2. **Attack 2** has slots 2–3 for free but fails at slot 4 *by construction*: the object's size is the unknown.
3. **Attack 3** has slots 2–4, but slot 4 is weak and slot 5 is provably absent for the natural candidates. It
   is the best understood attack, and therefore the one least likely to yield something new.
