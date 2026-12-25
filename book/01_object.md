# 1. The object

One random series, two parameters, and one quantity to control.

## 1.1 The family

Fix θ ∈ (0, 1). Let a₁, a₂, … be independent letters with P(a = k) = p_k = (1 − θ)θ^{k−1} for k ≥ 1, and S_j = a₁ + … + a_j. Fix a 3-adic unit g ≡ 2 (mod 3). Define

```latex
Y_g = \sum_{i \ge 0} 3^{i}\, g^{-S_{i+1}} \in \mathbb{Z}_3 .
```

- At (g, θ) = (2, ½) this is Tao's Syracuse random variable: the letters are the numbers of halvings between odd Collatz steps for a random odd starting point (CLAUDE.md §5).
- The series converges 3-adically for every g, because |3^i|₃ = 3^{−i}. For generic g there is no real-number version.
- At g = 2 the same series also converges in ℝ when θ > 1 − log 2/log 3 ≈ 0.369. That real side is Chapter 9.

## 1.2 Collatz with a coin

The law of Y_g is the unique stationary law of the Collatz map with its parity test replaced by an independent coin (PROVED (paper); at θ = ½ this is the Collatz-branch form of adelic.md §4, and IFS stationarity is SOURCED to Tao, Remark 1.13, see adelic_view.md §1; restated in an external merged note. e399 uses this chain to compute the law mod 3^n but does not test the equality itself):

```latex
X \longmapsto \begin{cases} X/g & \text{with probability } \theta,\\ (3X+1)/g & \text{with probability } 1-\theta. \end{cases}
```

- *Proof.* Write Y = g^{−a}(1 + 3Y′). On a = 1 the image is (3Y′ + 1)/g. On a ≥ 2 the variable a − 1 is again geometric (memorylessness), so Y = (Y″)/g with Y″ distributed as Y.
- Uniqueness: the coupled chain contracts the 3-adic Wasserstein distance by θ + (1 − θ)/3 < 1.
- Mod 3^n this is a 3^n-state chain with two transitions per state, and its stationary vector is the law of Y_g mod 3^n.
- The stationarity is standard (Tao, Remark 1.13). Only the "Collatz with a coin" phrasing for general (g, θ) is new here, and it is a rewording.

## 1.3 The collision energy

Let π_n be the law of Y_g mod 3^n. The normalized L² mass is

```latex
Q_n(g) = 3^{n}\sum_{x \bmod 3^n} \pi_n(x)^2 = \sum_{k=0}^{n} \delta_k ,\qquad \delta_k = \sum_{\operatorname{ord}(\xi) = 3^k} |\hat\nu(\xi)|^2 .
```

- Q_n is nondecreasing in n. sup_n Q_n < ∞ is exactly the statement that the law has an L² density with respect to Haar measure.
- Expanding the square, Q_n counts pairs of independent words whose 3-adic sums agree to n digits, normalized by what equidistribution predicts. All difficulty is about such **collisions**.
- δ_k is the energy added at level k (layer k of the Fourier dual).

Sample values at (g, θ) = (2, ½): Q₁ = 5/3, Q₂ = 15/7, Q₄ = 3.0687, Q₆ = 4.0003, so the growth is about 0.47 per level (exact recursion, recomputed for this book; increments as in e260, l2_geometry §1).

## 1.4 Three constants

| Constant | Formula | Meaning | Equals 1 when |
|---|---|---|---|
| A₂ | 3Σ_a p_a² = 3(1−θ)/(1+θ) | weight with which two words share a letter and move together for one more digit; mean eigenvalue of the layer operator (up to O(θ^P), g ≠ −1) | θ = ½ |
| M | 3[P(a even)² + P(a odd)²] = 3(1+θ²)/(1+θ)² | the same rate when g sees only the parity of a (g = −1); norm of the layer operator | never (M > 1 for θ < 1) |
| ρ₀ | (1+θ²)/(1+θ)² = M/3 | per-level contraction of "good" colliding pairs on every coset | — |

At θ = ½: A₂ = 1, M = 5/3, ρ₀ = 5/9.

## 1.5 The questions

1. **Tao's point.** Q_n(2) → ∞ at θ = ½: no L² density (LEAN, Chapter 3).
2. **Averaged.** For which θ is the Haar average of Q_n over g bounded? Theorem A: bounded whenever ρ(θ) < 1 (LEAN, with unconditional instances at θ = 101/200 and 3/5); ρ(θ) < 1 exactly for θ > 0.503973 is VERIFIED (exact Sturm count, e250) (Chapter 4).
3. **Almost everywhere, Lemma D (CONJ).** For every θ > ½, sup_n Q_n(g) < ∞ for almost every g. This would make θ = ½ a sharp threshold (Chapters 5 to 7).
4. **Exceptional points.** At g = −1, Q_n grows by exactly M per level for every θ, so −1 is never an L² point (PROVED (paper), Chapter 6). Other algebraic g with exact word coincidences (E1, D2, …) have their own thresholds (Chapter 7).
