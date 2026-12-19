# L² structure of the 3-adic Syracuse measures μ_θ (internal note, not sent)

Status labels:
- **PROVED** means a paper proof, checked by a fresh-agent audit where noted. It has not been expert-checked.
- **LEAN** means checked by core Lean 4.
- **CAP** means computer-assisted: exact arithmetic plus a paper reduction.

This work was done with AI assistance. The Lean statements are checked; the paper proofs are not expert-checked.

## 0. Setting

- Z₃ carries normalized Haar measure m.
- For a ≥ 1, let φ_a(y) = 2^{−a}(3y + 1), with probability p_a = (1−θ)θ^{a−1}, 0 < θ < 1.
- μ = μ_θ is the stationary law, μ = Σ_a p_a (φ_a)_*μ.
- Equivalently, μ is the law of Y = Σ_{i≥0} 3^i 2^{−(a_1+…+a_{i+1})} with a_i iid. This is the 3-adic Syracuse random variable; θ = ½ is Tao's case.
- Write f_n for the density of μ at scale 3^{−n} (constant on cosets of 3^n Z₃, f_n = 3^n μ(cell)).
- For q > 1 put Q_n^{(q)} := ∫ f_n^q dm and A_q := 3^{q−1} Σ_a p_a^q. In particular A₂ = 3(1−θ)/(1+θ).
- q*(θ) := inf{q > 1 : A_q ≥ 1}, with q* = ∞ when no such q exists, which happens for θ ≥ 2/3.

## 1. Ball identity (LEAN `Carry.lean: ball_image`; `PairRec.lean: diagonal`)

φ_a(B_{n−1}(y)) = B_n(φ_a(y)). Hence the scale-n density of (φ_a)_*μ is f_{a,n} = 3 f_{n−1}∘φ_a^{−1} on the ball φ_a(Z₃) = 2^{−a} + 3Z₃, and 0 off it. Therefore ∫ f_{a,n}^q = 3^{q−1} Q_{n−1}^{(q)}.

## 2. Exact recursion (PROVED)

Q_n^{(q)} = A_q Q_{n−1}^{(q)} + E_n^{(q)}, where

  E_n^{(q)} = ∫ [(Σ_a p_a f_{a,n})^q − Σ_a (p_a f_{a,n})^q] ≥ 0.

For q = 2 the cross term is explicit:

  R_n := E_n^{(2)} = 3^n Σ_{a≠a′, a≡a′ (2)} p_a p_{a′} P(Z ≡ uZ′ + (u−1)/3 mod 3^{n−1}), with u = 2^{a−a′} and Z, Z′ iid μ.

- Pairs with a − a′ odd never collide, since 2 ≡ −1 mod 3.
- The division step is LEAN (`PairRec.lean: pair_collision`).
- Numerical check: the identity holds to 1e−9 (e97).

## 3. Endpoint theorem (PROVED; fresh-agent audit: correct)

**Theorem.** If q > 1 and A_q ≥ 1 (equivalently q ≥ q*(θ)), then μ_θ has no density in L^q(m).

**Proof.**
- **A_q > 1.** Q_n ≥ A_q^n → ∞.
- **A_q = 1.** Suppose μ = f·m with f ∈ L^q.
  1. By conditional Jensen, Q_n ≤ ‖f‖_q^q, and Q_n is nondecreasing. So Σ_n E_n < ∞.
  2. Let F_a := 3 f∘φ_a^{−1}·1_{φ_a(Z₃)}, the density of (φ_a)_*μ. Then f_{a,n} = E[F_a | 𝓕_n] → F_a a.e.
  3. Fix a finite letter set A. Then 0 ≤ (Σ_A p_a f_{a,n})^q − Σ_A (p_a f_{a,n})^q ≤ the integrand of E_n. Fatou plus strict superadditivity of x^q (q > 1) give F_a F_{a′} = 0 a.e. for all a ≠ a′.
  4. For odd a, φ_a(Z₃) = 2 + 3Z₃ (Haar measure 1/3), and m(φ_a S) = m(S)/3.
  5. Infinitely many a.e.-disjoint sets of measure m({f>0})/3 fit inside one ball of measure 1/3. So m({f > 0}) = 0, contradicting ∫ f = 1. ∎

**Remarks.**
- The same count gives m({f > 0}) = 0 for any alphabet of size k ≠ 3.
- The Bernoulli-convolution analogue at λ = ½ has disjoint images and a uniform density, so the infinitely-many-maps-per-ball structure is essential.

**Corollary.** Tao (Prop 1.14, *Forum Math. Pi* 2022) gives μ_{1/2} ≪ m. Hence **the density of μ_{1/2} lies in L¹ \ L²**. Numerically ∫ f_n² ≈ 0.466n.

## 4. Pair transfer operator and dim₂ certificates (PROVED reduction; CAP numbers)

Let K_m(α, β) := 3^m P(Z − αZ′ ≡ β mod 3^m) for α ∈ Z₃^× and β ∈ Z₃. Then K_m = 𝓛K_{m−1}, K_0 ≡ 1, and Q_m^{(2)} = K_m(1, 0), where

  (𝓛K)(α,β) = 3 Σ_{b,b′} p_b p_{b′} 1[3 ∣ β − 2^{−b} + α2^{−b′}] · K(α2^{b−b′}, 2^b(β − 2^{−b} + α2^{−b′})/3).

The admissibility condition and the image point are LEAN (`pair_collision`).

**Certificate lemma.** Let h > 0 depend only on (α, β) mod 3^j, and suppose 𝓛h ≤ ρh pointwise. This is a finite check: 𝓛h depends only on y mod 3^{j+1}, and the letters group exactly by b mod 2·3^j. Then Q_m ≤ ρ^m · max h / min h, hence **dim₂ μ_θ ≥ 1 − log ρ / log 3**.

**Results (CAP: exact big-integer arithmetic; e103):**
- dim₂ μ_{4/5} ≥ 0.999827963 (j = 3);
- dim₂ μ_{3/5} ≥ 0.981611562 (j = 3).
- The code was validated: it reproduces Q_m from the exact law to 7 digits (e104).

**Float64 results, j = 4** (positive sums, relative error < 1e−11):
- dim₂ ≥ 0.9999814 (θ = 0.8), 0.99258 (0.6), 0.93215 (0.5), 0.74483 (0.4).
- At θ = 0.4 the rigorous upper bound is 0.77124.

**Limits.**
- ρ_j ≥ 1 for every j, since 𝓛* preserves Haar. So these certificates cannot prove an L² density.
- Uniform convergence of K_m ⟹ ρ_j → 1 ⟹ dim₂ = 1 (PROVED).
- Conjecture: ρ_j − 1 ≍ A₂^{2j} for θ > ½ (numerics, 5 values of θ).

## 5. Other checked pieces

- **LEAN `LqLower.lean`:** S_n ≥ (Σ p^q)^n for integer weights and integer q.
- **LEAN `Subadd.lean`:** the per-ball mixture bound that drives subadditivity of the L^q spectrum.
- **VERIFIED:** universality of the L^q increments in the rotation generator g. The Collatz g = 2 is slowest, because of a subdominant mode of 𝓛 on low-height relations Z′ = 2^k Z + c. That mode comes from the Syracuse identity φ_{a+2}(4y+1) = φ_a(y). Predicted excess decay 0.913^n, observed 0.898^n (lq_3adic.md §11).

## 5b. Prior work (must be cited; found 2026-12-19, lq_3adic.md §14 and item 53)
- **Pratiher, arXiv:1608.03600 (v9, preprint).** Studies c_k = 3^k Σπ_k², which is our Q_k at θ = ½ (values cross-checked: 5/3, 15/7, c₁₆ = 8.684948).
  - Proves c_k = c_{k−1} + s_k (Parseval): the θ = ½ case of §2. Also proves submultiplicativity and γ ≤ 1.1447.
  - *Conjectures* s_k → 0.47 and no L² density (Conj 5.7), and leaves the boundedness of c_k open.
  - §3 proves that open point (no L² density at θ = ½), and the dichotomy (phase_diagram §1c, T38) with Tao gives c_k ≥ ck − C. §2 generalizes the recursion to all θ.
- **Kleptsyn–Pollicott–Vytnova, Adv. Math. 2022 (arXiv:2102.07714), Thm 1.17.** A pair-difference operator with a Collatz–Wielandt-type D₂ lower bound for Bernoulli convolutions. §4 is a 3-adic, cell-constant, exact-arithmetic adaptation of this idea.

## 6. Open

1. **L² density for θ > ½**, i.e. sup_n R_n < ∞. This needs cancellation, a spectral gap, not positivity.
2. **dim₂ = 1 for θ > ½**, e.g. via ρ_j → 1.
3. **Any L^q density for θ ∈ (θ₁, ½)** with 1 < q < q*(θ).
4. **Why** the Collatz relation mode has rate r < A₂, and whether r(θ) < A₂(θ) holds for all θ < ½ (queue item 29).
