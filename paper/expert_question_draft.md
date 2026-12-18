# Question: a 3-adic inverse theorem for entropy, and dimension of a 3-adic self-similar family (DRAFT, not sent)

Labels: LEAN = machine-checked (Lean 4, standard axioms); PROVED = paper proof; sketch = written but unchecked;
VERIFIED = numerics; CONJ = conjecture.

**Setup.** On Z₃ consider the maps φ_a(y) = 2^{−a}(3y+1), a = 1, 2, …, chosen with probability (1−θ)θ^{a−1}, 0 < θ < 1.
- Each map is a contraction by |3|₃ = 1/3 composed with multiplication by the unit 2^{−a}: a 3-adic "rotation".
- The stationary measure μ_θ is, at θ = ½, the law of Tao's Syrac random variable from his 2019 Collatz paper (Remark 1.13 there).
- The letter entropy is H(θ). The threshold H(θ₁) = log 3 gives θ₁ ≈ 0.3909.

**What we have.**
- *Separation* (LEAN): distinct words of equal length k give distinct offsets F(w), and |F(w) − F(w')|₃ > 3^{−k}2^{−(S+S')}, where S is the letter sum.
  - This holds for every word, by the product formula. Since the maps do not depend on θ, it excludes Pisot-type coincidences for all θ at once.
- *Rotation invariance* (LEAN): multiplication by a unit preserves Σ_z φ(ν mod 3^n (z)) at every scale n, for every φ. In particular it preserves Shannon entropy.
- *Upper bound* (PROVED, core in LEAN): H(μ_θ mod 3^n) ≤ nH(θ). Hence μ_θ is singular for θ < θ₁.
- *Numerics* (VERIFIED, n ≤ 13): the entropy increments of μ_θ mod 3^n approach min(H, log 3). For example 0.626 vs H = 0.6255 at θ = 0.2, and 0.868 vs 0.873 at θ = 0.3 (Aitken limits).

**Conjectures.**
- (D) dim μ_θ = min(1, H(θ)/log 3), as entropy dimension.
- (A) μ_θ ≪ Haar ⇔ θ > θ₁. At θ = ½ this is a corollary of Tao's fine-scale mixing (Prop 1.14).

**Proposed route to (D)** (sketch): Hochman's argument (Annals 2014, Thm 1.3 ⇒ Cor 1.2), with:
- the decomposition μ = Σ_s q_s ν_s * (3^k 2^{−s})_*μ, obtained by conditioning on the letter sum to freeze the rotation;
- exact ball nesting, which makes uniform entropy dimension and the boundary lemma exact;
- the inverse theorem replaced by the following.

**Precise question.** Is the following known, or routine?

> For measures τ, ν on Z₃ (equivalently on Z/3^N, uniformly in N): fix α < 1 and m. Suppose that at most scales k, most components of τ on cosets of 3^k Z₃ have entropy ≤ (α+ε)m log 3 over the next m digits. Then H(ν*τ, [k₀,N)) ≥ H(τ, [k₀,N)) + δ·H(ν, [k₀,N)) − o(N), with δ = δ(α, ε, m) > 0.

Our sketch of a proof:
- Carries in Z₃ run from coarse to fine. So conditioning on both summands' prefixes reduces each m-digit window to an exact convolution in Z/3^m.
- The equality case of H(p*q) = H(p) in Z/3^m is "p invariant under 3^i Z/3^m and q in one coset".
- A compactness argument at fixed m gives the quantitative version.
- Averaging over window offsets finishes the proof.

This would replace Hochman's §4 (Berry–Esseen) entirely. We found no statement of this in the literature: Lindenstrauss–Meiri–Peres 1999 give only qualitative and monotonicity results, Hare–Vávra treat only multipliers ±p^k, and Rapaport–Varjú work in function fields.

We would be grateful to know whether this is standard, and whether (D) for this family is already known.
