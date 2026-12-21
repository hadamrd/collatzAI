# Collatz Dirichlet series (orders 23, side track)

T(n) = n/2 or (3n+1)/2; for r ∈ [1, 2^k], m_r = number of odd steps in the first k; β_r = T^k(r)/3^{m_r}.

## 1. Z1: the identity Z_k(0) = −½ (4/3)^k (PROVED paper; VERIFIED exact, e318; not LEAN)
- **Shift law.** T^k(r + 2^k t) = T^k(r) + 3^{m_r} t. This is standard (Terras/Everett parity-vector periodicity). VERIFIED for 5000 random cases with k ≤ 20.
- Hence, for Re s > 1, Z_k(s) := Σ_{n≥1} T^k(n)^{−s} = Σ_r 3^{−m_r s} ζ(s, β_r) (Hurwitz). This gives the meromorphic continuation. The only pole is at s = 1, with residue Σ_r 3^{−m_r} = (1 + 1/3)^k = (4/3)^k, because r ↦ parity vector is a bijection onto {0,1}^k.
- **Value at 0.** ζ(0, b) = ½ − b, so Z_k(0) = 2^{k−1} − S_k with S_k = Σ_r β_r.
- **Recursion** (our proof, via the last step):
  - Write r = x + 2^k ε, with x ∈ [1, 2^k] and ε ∈ {0, 1}.
  - Then y = T^k(r) = T^k(x) + 3^{m_x} ε, so y/3^{m_x} = β_x + ε. Exactly one ε makes y odd.
  - If y is even, β_{k+1} = (β_x + ε)/2. If y is odd, β_{k+1} = (β_x + ε)/2 + 1/(2·3^{m_x+1}).
  - Summing: S_{k+1} = S_k + 2^{k−1} + (1/6)(4/3)^k, with S_0 = 1.
  - So S_k = 2^{k−1} + ½(4/3)^k and **Z_k(0) = −½(4/3)^k**.
- This is equivalent to the director's form S_{k+1} = (4/3)S_k + 2^k/3, given the closed form.
- Checks (e318): exact Fractions for k ≤ 14 (identity, residue, recursion). The wrong variant ζ(0, b) = −b fails for every k ≥ 1.
- **Reading.** The normalised value Z_k(0)/Res_k = −½ for every k. This is the Hurwitz "½ − mean" law, inherited class by class. It is an elementary identity, not a deep one.
- **Lean.** Deferred: this session already used its one Lean lemma. It is a good small target (finite sums plus a closed-form Hurwitz value, which may be absent from Mathlib; the finite-sum core S_k is pure ℚ).

## 2. Z1 prior art (searched 2026-12-21)
- Applegate–Lagarias, *Density bounds for the 3x+1 problem I, II* (Math. Comp. 64 (1995)): tree search and Krasikov inequalities for counting predecessors. They contain no Dirichlet series.
- Krasikov–Lagarias (x^{0.84} predecessor bound) is a secondary report only, not re-read.
- An unreviewed preprint (preprints.org 202511.1440, versions 1–6) applies a "Dirichlet transform" of the backward transfer operator, with a "zeta-type pole at s = 1". It claims a spectral-gap proof of Collatz. We treat it as unreliable, and it does not state our identity.
- **Not found:** Σ T^k(n)^{−s} as a Hurwitz combination, or the value at 0, in the sources searched. Lagarias's annotated bibliography has not been grepped yet (next).
- **Link to θ** (for the record): weighting branches by 3^{−s} gives P(even) = θ(s) = 1/(1 + 3^{−s}). So s = 0 ↔ θ = ½ (Tao's point) and s = 1 ↔ θ = ¾. b(s) = (1 + 3^{−s})2^{s−1} has b(0) = 1. This is ordinary thermodynamic formalism (pressure), with no further content.
