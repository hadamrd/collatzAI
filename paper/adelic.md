# Adelic picture of the Syracuse variable (started 2026-12-21)

The motivation is to leave the "residues mod 3^n" viewpoint. Y and its partial sums live in Z[1/2] ⊂ Q, so the variable has a completion at every place: ℝ, Q₂ and Q₃. The natural ambient space is the {2,3}-adelic space ℝ × Q₂ × Q₃, with Z[1/6] as a lattice, or its quotient solenoid. That space is connected and has a one-parameter real flow, which the totally disconnected Z₃ lacks.

## 1. Fourier identity (PROVED, elementary; VERIFIED exactly, e307)
Let Y_n = Σ_{i<n} 3^i 2^{−A_{i+1}} ∈ Z[1/2]. Then Y ≡ Y_n mod 3^n in Z₃. Put r = xY_n/3^n. Its denominator is 2^{A_n}3^n, so the product formula for additive characters gives e(r) = e₂({r}₂)·e₃({r}₃). Hence

  f̂_n(x) = E[ e_ℝ(xY_n/3^n) · conj e₂(xY_n/3^n) ].

- Tao's 3-adic Fourier transform is therefore a **real oscillatory sum** twisted by a **2-adic phase**. The 2-adic phase depends on the low bits of the numerator, i.e. on the letters.
- e307 at θ = ½ (letters ≤ 6, n ≤ 4, every x) has error ≤ 8e−15. The wrong variant without the 2-adic twist fails by ≥ 1.0.
- Real marginal: Y_ℝ = Σ 3^i 2^{−A_{i+1}} converges a.s. iff E[a]·log 2 > log 3, i.e. θ > 1 − log 2/log 3 = 0.369. At θ = ½ it is a self-similar measure on ℝ with ratios 3·2^{−a}. These are not uniform and are non-arithmetic, the setting of real Fourier-decay results (Li–Sahlsten; Varjú–Yu; SOURCED from memory, to verify before use).
- Joint object: the law of (Y_ℝ, Y₃) is self-affine on ℝ × Q₃ under the maps y ↦ 2^{−a}(1 + 3y), which contract at both places.
- An L² density of the joint law on ℝ × Q₃ would imply Lemma-D-type statements for the 3-adic marginal at g = 2 (INFERENCE).

## 2. Status and next
- Prior art in the repo: LOG.md, about line 96 (cycle sums), gives the same factorization (archimedean size phase × local phase) for a different sum. Nothing for Tao's Fourier coefficients.
- Next (DRAFT plan):
  - (i) Measure how much of |f̂_n(x)|² is explained by the real phase alone: the real Fourier transform of Y_ℝ at frequency x/3^n, against the twist.
  - (ii) Write Q_n as a sum over x of |E[e_ℝ · ē₂]|². The near-collision pairs of overlap_locus are exactly the pairs where both the real and the 2-adic phases align. Check whether the Lean height theorem H is the real-place half of this.
