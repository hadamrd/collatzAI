# Dimension of a 3-adic self-similar family with rotations (DRAFT, not sent)

**Question.** Is the following known, or is the argument below correct?

> Let μ_θ be the stationary measure on Z₃ of the IFS φ_a(y) = 2^{−a}(3y+1), a ≥ 1, with weights (1−θ)θ^{a−1}. Then for every θ ∈ (0,1),
> lim_n H(μ_θ mod 3^n)/(n log 3) = min(1, H(θ)/log 3),
> where H(θ) is the entropy of the letter distribution.

This is entropy dimension. Exact dimensionality and Hausdorff dimension are a separate question (cf. Feng–Hu in R), and we do not address them.

This work was done with AI assistance; the Lean statements are checked, the paper sketches are not.

**Context.**
- Each map contracts by |3|₃ = 1/3 and then rotates by the unit 2^{−a}.
- At θ = ½, μ_θ is the law of Tao's Syrac variable (Collatz paper 2019, Remark 1.13). There it is absolutely continuous: this follows from Tao's Prop 1.14 and is formalized in Lean by N. El Jaouhari (github.com/neljaouh/uniform-syracuse-atoms-lean), whose build we replayed with leanchecker.
- H(θ₁) = log 3 at θ₁ ≈ 0.391. Below θ₁, μ_θ is singular.

**Argument** (Hochman, Annals 2014, Thm 1.3 ⇒ Cor 1.2, adapted):
1. *Separation* (Lean). Distinct words w, w′ of length k satisfy |F(w) − F(w′)|₃ > 3^{−k}2^{−(S+S′)}, by the product formula. This holds for every θ, so there are no Pisot-type coincidences.
2. *Rotation invariance* (Lean). Multiplying by a unit preserves every multiscale entropy.
3. *Decomposition.* Condition on the letter sum S to freeze the rotation: μ = Σ_s q_s ν_s ∗ (3^k 2^{−s})_∗μ. Exact ball nesting gives superadditivity and uniform entropy dimension, with no boundary lemma.
4. *Inverse theorem*, replacing Hochman §4. In Z₃ carries run coarse → fine, so conditioning on both prefixes makes each m-digit window an exact convolution in Z/3^m. The equality case of H(p∗q) = H(p) in Z/3^m (the asymmetric form of Tao 2010, Thm 1.11(i)) is: p is invariant under some 3^i Z/3^m and q lies in one of its cosets. Compactness at fixed m then gives, for τ with window entropies ≤ (α+ε)m log 3 at most scales (α < 1):
   H(ν∗τ, [k₀,N)) − H(τ, [k₀,N)) ≥ c(α,ζ,m)·[H(ν, [k₀,N)) − ζ(N−k₀)/2 − m log 3].
5. Hochman's contradiction then goes through.

**Numerics.** Entropy increments of μ_θ mod 3^n (n ≤ 13) approach min(H, log 3).

**Literature.** We found nothing covering unit multipliers. Lindenstrauss–Meiri–Peres is qualitative; Hare–Vávra treat ±p^k; Rapaport–Varjú work in function fields; Tao 2010 has only symmetric-doubling inverse theorems.

**Details.** paper/hochman_3adic.md, Lean files in experiments/lean/ (Separation.lean, RotationInvariance.lean), at github.com/hadamrd/collatzAI.


**Prior-work note (added 2026-12-19, before any sending):** cite Pratiher arXiv:1608.03600 (same c_k = Q_k at θ = ½; recursion and conjectured 0.47k growth there) and Kleptsyn–Pollicott–Vytnova 2022 (pair-difference certificate method).
