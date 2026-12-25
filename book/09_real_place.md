# 9. The real place, the solenoid, and the joint law

At g = 2 the Syracuse series lives in ℤ[1/2] ⊂ ℚ. So it has a completion at every place, and the natural ambient space is ℝ × ℚ₂ × ℚ₃ with ℤ[1/6] as a lattice. This chapter collects what the programme found on that side.

Sources: `paper/adelic.md` (§1–15), `paper/adelic_view.md`, two external collaborator notes (a spectral note on the dilation identity, and a merged note "Collatz in law"), and the Claude Doc written for that collaborator (§7). Generic 3-adic g has no real side, so the main problem of Chapters 4–7 does not live here. This chapter is about g = 2.

## 9.1 Fourier identity across places

**PROVED (elementary; VERIFIED exactly, e307).** With Y_n = Σ_{i<n} 3^i 2^{−S_{i+1}} ∈ ℤ[1/2], the product formula for additive characters gives

```latex
\hat f_n(x) = \mathbb{E}\Big[e_{\mathbb R}\big(xY_n/3^n\big)\cdot\overline{e_2\big(xY_n/3^n\big)}\Big].
```

Tao's 3-adic Fourier coefficient is a real oscillatory sum twisted by a 2-adic phase. The review's verdict was "HOLDS, trivial" (Tate: the adelic character is trivial on ℚ). By itself the identity carries no cancellation.

## 9.2 Three thresholds on the real line

The real series Y_ℝ = Σ 3^i 2^{−S_{i+1}} converges a.s. iff θ > θ_dyn = 1 − log 2/log 3 ≈ 0.369. Its law is a self-similar measure with ratios r_a = 3·2^{−a}. These ratios are non-uniform and non-arithmetic, and r₁ = 3/2 > 1, so the maps contract only on average (CORRECTION 1 in adelic §4).

| threshold | value | meaning | source |
|---|---|---|---|
| θ_dyn | 0.3691 | real Lyapunov exponent 0: orbits shrink on average above it | adelic_view §0 |
| θ₁ | 0.3909 | Shannon entropy = log 3: the 3-adic law is singular below it | adelic_view §0 (LEAN core) |
| θ₂ = ½ | 0.5 | A₂ = 1 (3-adic L²); also the real Kesten exponent equals 1 | adelic_view §0; adelic §4 CORRECTION 3 |

At θ = ½ the real Kesten equation E[r_a^t] = 1 has root t = 1. Equivalently

```latex
E_\theta(t) = 2^t - \theta - (1-\theta)3^t = 0 \quad\text{at } t=1 \iff \theta = \tfrac12,
```

(adelic §4, CORRECTION 3; also in the external spectral note; checked by direct substitution). So E Y_ℝ = ∞ exactly for θ ≤ ½.

## 9.3 The joint law on ℝ × ℚ₃

**Setting.** μ_θ is the law of (Y_ℝ, Y₃), stationary under φ_a(y) = 2^{−a}(1 + 3y). The Haar Jacobian of φ_a on ℝ × ℚ₃ is |3·2^{−a}|_ℝ·|3·2^{−a}|₃ = 2^{−a}.

**Proposition (PROVED (paper), reviewed; folklore in substance).** For every θ ∈ (0.369, 1) other than ½, μ_θ is singular with respect to Lebesgue × Haar.
- The letter entropy is strictly smaller than the log-Jacobian unless P(a) = 2^{−a}, i.e. θ = ½.
- The gap is λ − H = D(P ‖ Geom(½)) ≥ 0.
- The same holds for every i.i.d. letter law with finite entropy other than Geom(½) (review, adelic §4).

**Collatz-branch form (PROVED, elementary).** At θ = ½, φ_a = ψ₀^{a−1}∘ψ₁ with ψ₀(y) = y/2 and ψ₁(y) = (3y+1)/2: the two branches of the Collatz map. Each has Haar Jacobian ½ on ℝ × ℚ₃. So μ_{1/2} is the stationary law of the Collatz branches, run with a fair coin, on ℝ × ℚ₃.

**The Collatz Rauzy fractal (CONJ, the tile conjecture).**
- *Theorem (PROVED (paper), adelic §4, §7, §9, §10).* μ_{1/2} ≪ Haar ⟺ there is a set K of finite positive measure with K = ψ₀K ⊔ ψ₁K up to null sets ⟺ the 2-adic Syracuse map has a geometric natural extension on ℤ₂ × K.
- The abstract equivalence is standard (Lagarias–Wang style). The specific object appears unnamed in the literature we found (adelic §11, prior-art search).
- *Obstructions found (PROVED, elementary).* No tile contains a box around (1, 1). More generally, every positive integer in the backward Collatz tree of 1 is a coincidence point and not a density point of K (Lemma KT1).
- *Covering kill (KT2).* Near-coincidences at bounded scale ratio have vanishing measure, so a covering argument cannot reach a.e. point without a quantitative boundary-regularity statement for K.
- *Numerics: undecided.* The exact joint L² mass J₂(n) grows like n^{0.72} to n = 23 (e310, e311). Monte Carlo cannot separate ½ from nearby provably singular θ (e308).
- *Parity route T1 (PROVED (paper)), parked.* Given a.c., if both parity lifts carry mass a.e., then g_S > 0 a.e. The probe e326 cannot support the hypothesis; it can only refute it.

## 9.4 Tao's decay proof with a real frequency (JT)

Tao's §7 argument was transcribed step by step with a joint character e_ℝ(s y_ℝ)e₃(x y₃) (adelic §12):
- Step 1 survives; steps 2–4 survive exactly.
- The confinement step breaks with loss.
- The renewal step breaks structurally at **global rationals** (r, r), r ∈ ℤ[1/3]. There the joint character is a 2-adic character of the reversed Collatz numerator, which has no letter randomness below its height.

**Resonant decay (VERIFIED, exact DP, k ≤ 2048).** At θ = ½, |μ̂(r_k, r_k)| ≈ 0.72·k^{−3/2}.
- The leading term cancels by a real-place telescoping (C* = −lim φ_ℝ(3^s/2), equal to 0 to 3·10⁻¹⁵).
- So a Tao-strength k^{−A}-for-every-A joint bound is false on the resonant set, at the level of numerics.
- At θ = 0.6 the decay is only k^{−1/2}.
- The reading "critical-point detector" was downgraded to INFERENCE as close to circular (review).

## 9.5 The solenoid: one half-lattice sum

**PROVED (paper), reviewer proof, VERIFIED (adelic §14).** Let S = (ℝ × ℚ₃)/ℤ[1/3] and μ(ξ) = E χ_ξ(Y) for ξ ∈ ½ℤ[1/3]. Then:
- 2μ(2ξ) = μ(ξ) + μ(3ξ) on ℤ[1/3]. This is the **dilation identity** with constant coefficients: on the solenoid the 3-adic fractional-part phase is integrated away.
- ‖g_S‖² = 1 + Σ_{u,b} |μ(3^b u/2)|². So the L² question on the solenoid is exactly one half-lattice sum per u.
  - The proof uses Σ_a cos^{2a}(πt) sin²(πt) = 1.
  - θ = ½ is essential: with 0.6/0.4 weights the identity fails numerically.

Two finer statements, the exact k^{−3/2} limit and Σ_b c_u(b) = 0, are **conditional** on

```latex
\sum_{b>0} b\,\big|\varphi_{\mathbb R}(3^b/2)\big| < \infty,
```

a real Fourier-decay statement for the real Syracuse variable along ξ = 3^b/2. Numerically |φ_ℝ(3^b/2)| falls by a factor 0.3–0.43 per step. There is no proof. Fourier-decay theorems for stationary measures with non-arithmetic contractions (Li–Sahlsten and successors; cited from memory, not yet SOURCED: the exact hypotheses must be checked, since r₁ = 3/2 > 1) are the natural input.

## 9.6 The carry is the difference between the places

In ℚ₃ alone the dilation identity keeps a phase:

```latex
\hat\nu(g\xi) = \theta\,\hat\nu(\xi) + (1-\theta)\,e\big(-\{\xi\}_3\big)\,\hat\nu(3\xi).
```

That phase is exactly the carry. The carry generates the pair chain, the locks and the near-tied pairs of Chapters 6–7. On the solenoid the real coordinate cancels it, and the recursion becomes the binomial law of §9.5. One reading (INFERENCE): **the solenoid is where the carry is integrated away, and the 3-adic wall is what the carry does when nothing absorbs it.**

## 9.7 One pressure for all places

The external collaborator proposed a pressure surface that contains all the critical equations as slices:

```latex
\Pi_\theta(q,s,u) = \sum_a p_a^{\,q}\, r_a^{\,s}\, |r_a|_3^{-u} = \frac{(1-\theta)^q\, 3^{s+u}}{2^s - \theta^q}, \qquad r_a = 3\cdot 2^{-a}.
```

| slice | value | critical equation |
|---|---|---|
| (q, s, u) = (2, 0, 1) | 3(1−θ)/(1+θ) = A₂ | 3-adic L² threshold |
| (1, t, 0) | (1−θ)3^t/(2^t − θ) | real Kesten equation; = 1 at t = 1 iff θ = ½ |
| (q, 1−q, q−1) | Σ_a p_a^q 2^{−a(1−q)} | joint Rényi-q sum against the Haar Jacobian of ℝ × ℚ₃ |

**On the joint line (PROVED, elementary).** At θ = ½, p_a = 2^{−a} and Π ≡ 1 for every q: entropy equals the volume contraction in every Rényi order. For θ ≠ ½ and q = 2 (and θ < 1/√2, where the sum converges), Cauchy–Schwarz gives

```latex
\Pi_\theta(2,-1,1) = \sum_a \frac{p_a^2}{2^{-a}} > \Big(\sum_a p_a\Big)^2 = 1 .
```

So the joint diagonal rate is supercritical off ½, consistent with the singularity proposition. The joint L² question can only be open at θ = ½, where it is exactly critical.

Reading (INFERENCE, consistent with CORRECTION 3 of adelic §4). Every criticality at ½ has the same root cause, P(a) = joint Jacobian. A₂ = 1 is a crossing of a different function, which happens at the same θ. The surface organizes the coincidences; it does not by itself bound any collision count.

## 9.8 What the real side can and cannot do for Lemma D

- **Can.** Make the solenoid step of §9.5 unconditional, via real Fourier decay (Bridge 1, Chapter 12 P7).
- **Can, speculatively.** Couple the places for *rational* g by the product formula. A depth-r 3-adic collision of two words forces |P|_∞·|P|₂ ≥ 3^r for their difference P (Bridge 3, SPECULATION). The typical size (3/2)^n of random differences swamps this, and no bound came out.
- **Cannot.** Reach generic 3-adic g: there is no real series there. Lemma D is a purely non-archimedean statement (Chapter 10).
