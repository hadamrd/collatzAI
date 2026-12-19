# The doubling route to (MIN) (items 203–205, 2026-12-19)

Goal: δ_q = 0 for q ∈ (½, 1). That is subexponential decay of the least atom of the Geom(q) Syracuse law, and by T21 it gives G (ROADMAP §1, §5).

## 1. Objects

ν_n is the law mod 3^n; f_n = 3^n ν_n has mean 1 and vanishes off the units. The least atom is m_n = min_units f_n.

For a word w = (a₁,…,a_k) let F_w = φ_{a_k}∘…∘φ_{a₁} with φ_a(y) = 2^{−a}(3y + 1). Then

  F_w(y) = (3^k y + c_w)/2^{A_w},  where c_{wa} = 3c_w + 2^{A_w} and A_{wa} = A_w + a.

## 2. Exact structure (PROVED; VERIFIED)

**(S1) Semigroup / affine-average representation.** Write x = x̄ + 3^k t with x̄ mod 3^k and t mod 3^k. Let W(x̄) be the set of words with 2^{A_w}x̄ ≡ c_w (mod 3^k), and set p̃_w = p(w)/Σ_{W(x̄)} p. Then

  f_{2k}(x) = f_k(x̄) · (P_{x̄} f_k)(t),  where (P_{x̄} g)(t) = Σ_{w∈W(x̄)} p̃_w · g(2^{A_w} t + τ_w),  τ_w = (2^{A_w}x̄ − c_w)/3^k.

- *Proof.* ν_{2k}(x) = Σ_y ν_k(y)·K(y, x), where K(y, x) = Σ_{w: F_w(y) ≡ x} p(w).
- F_w(y) ≡ x (mod 3^{2k}) has the unique solution y = 2^{A_w}t + τ_w (mod 3^k) iff w ∈ W(x̄).
- Σ_{w∈W(x̄)} p(w) = ν_k(x̄), because the high digits of F_w(Y) are uniform when Y is Haar. ∎
- VERIFIED (`e194_affine_avg.py`, θ = ½): the formula reproduces f_6 and f_8 of the exact law to 3.7e−8 and 8.4e−7 (word truncation 3.8e−7).

**(S2) Doubling ⇒ polynomial floor (LEAN `Doubling.lean`).**
- Define R_k = min_x f_{2k}(x)/f_k(x̄) = min_{x̄,t} (P_{x̄} f_k)(t).
- m_n is non-increasing (lifts average to the parent), and m_{2k} ≥ R_k·m_k.
- If R_k ≥ c for all k, then m_n ≥ m₁·n^{−log₂(1/c)}. If only R_k ≥ k^{−A}, then still m_n ≥ C·n^{−(A/2)log₂ n}, which is subexponential, so δ_q = 0.

## 3. Data (VERIFIED, exact laws; `e193_doubling.py`)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|
| R_k, q = ½ | 0.286 | 0.219 | 0.183 | 0.179 | 0.165 | 0.142 | 0.139 | 0.131 |
| R_k, q = 0.6 | 0.435 | 0.427 | 0.408 | 0.433 | 0.437 | 0.425 | 0.438 | 0.446 |
| m_{2k}/m_k, q = ½ | 0.286 | 0.507 | 0.549 | 0.518 | 0.563 | 0.585 | 0.609 | 0.572 |
| R_k, q = 0.55 | 0.358 | 0.315 | 0.283 | 0.291 | 0.283 | 0.259 | 0.262 | 0.259 |
| R_k, q = 0.7 | 0.595 | 0.667 | 0.690 | 0.747 | 0.775 | 0.804 | 0.832 | 0.858 |

- **R_k increases with q (item 206, VERIFIED).** At 0.7 it rises towards 1; m_{2k}/m_k ≈ 0.96 and m₁₆ = 0.3635. At 0.55 it flattens near 0.26.
  - *Correction (item 207, self-check):* m_{2k}/m_k ≈ 0.96 is also consistent with polynomial decay n^{−0.06}. It does NOT show a positive infimum at 0.7. Exp 41 measures n^{−0.18} at q = 0.625, so slow polynomial decay is the conservative reading. CONJ A stays UNDECIDED.
- q = ½ looks like a critical point, consistent with the exact L² criticality A₂ = 1 there (T35).
- At q = 0.6, R_k is flat. At ½ it decays slowly (≈ k^{−0.45}), which is still enough for δ = 0 by (S2).
- **Anti-correlation (VERIFIED):** m_{2k}/m_k is 3–4× larger than R_k. The x̄ where P_{x̄}f_k is smallest are not where f_k(x̄) is smallest.

## 4. Conjecture DI(q) and the missing lemma

**DI(q) (CONJECTURE; VERIFIED for k ≤ 8 at q = 0.6).** For every q ∈ (½, 1) there is c(q) > 0 with min_{x̄,t} (P_{x̄} f_k)(t) ≥ c(q) for all k.

**Missing lemma ML(q) ("no conspiracy").** There are ε, c > 0 such that for all k, x̄ and t, the p̃-weight of the words w ∈ W(x̄) with f_k(2^{A_w}t + τ_w) ≥ ε is at least c.
- ML ⇒ DI with constant cε (trivial).
- In words: the affine images of one point t, under all backward words compatible with x̄, cannot all fall into the thin set S_ε = {f_k < ε}.
- This is a **quenched, pointwise** equidistribution of the offsets τ_w and multipliers 2^{A_w}. Tao 2019 proves the annealed analogue, averaged over x̄.

## 5. Where the obvious arguments fail (do not repeat)

- **L² / second moment.**
  - The fraction φ(t) of words landing in S_ε has mean Haar(S_ε) over t.
  - Its variance is a sum of pair correlations Haar(S_ε ∩ ψ⁻¹S_ε) over the affine maps ψ = (word w′) ∘ (word w)⁻¹.
  - Small variance controls the *measure* of bad t, not *every* t. Going from L² to L^∞ loses a factor 3^k.
- **Lower bound by the heaviest word:** P_{x̄}f ≥ p̃_max·m_k is just supermultiplicativity again.
- **Fixed-depth sibling relations (Lemma 16):** they guarantee one live word out of two, but give no lower bound on f_k at the live image beyond m_k. Same failure as above.
- **Recursion on S_ε:** S_ε is itself a set of points whose own backward trees conspire, so ML is self-referential. A proof would need an induction in which ML at scale k controls the thin set at scale 2k. Not attempted yet; this is the next step (item 208).

## 6. Status

- Proved: (S1), (S2) (LEAN core).
- Verified: R_k for k ≤ 8 at q = ½, 0.55, 0.6, 0.7.
- Open: DI / ML. Nothing here proves (MIN) or anything about Collatz.

## 7. Consolidation (item 207)

**What items 203–206 established.**
1. The route m_{2k} ≥ R_k·m_k is exact. Its consequences are formal: Lean for the uniform case; (S2) for R_k ≥ k^{−A}.
2. R_k has an exact operator form (S1): it is the minimum of a quenched averaging operator P_{x̄} applied to f_k.
3. The data say R_k is bounded below for q ≥ 0.55. It increases with q. At q = ½ it decays slowly (≈ k^{−0.45}), which is still enough by (S2).
4. Strictly, T21 needs only q ∈ (½, 1). So the hard case is q → ½⁺, where c(q) must stay positive for each fixed q but may tend to 0.

**Reformulation used from item 208 on (PROVED, Markov property).**
- Let Push_k(h) be the level-2k density of the k-step push-forward of h·Haar_k.
- Then f_{2k} = Push_k(f_k), Push_k(1)(x) = f_k(x̄), and
  W_ε(x) := p̃-weight{w : f_k(y_w) ≥ ε} = Push_k(1_{f_k ≥ ε})(x) / f_k(x̄).
- So ML is a statement about pushing the *indicator* of the thick set, and it is exactly computable with the same level-by-level FFT as the law.

**Next.** Item 208 measures ML. Item 209 attempts the scale induction.
