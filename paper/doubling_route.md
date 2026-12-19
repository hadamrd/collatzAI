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

## 8. Item 208: measuring ML, and the shift-Harnack lemma

**Measurement (VERIFIED; `e195_ml_weight.py`).**
- Cross-checks: R_k from Push_k(f_k) matches e193 to every printed digit; Push_k(1) = f_k(x̄) to 1e−14.
- min_x W_ε by q and ε:

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|---|
| q=0.6, ε=0.25 | 0.329 | 0.377 | 0.397 | 0.413 | 0.422 | 0.430 | 0.436 |
| q=0.6, ε=0.5 | 0.329 | 0.172 | 0.199 | 0.218 | 0.219 | 0.217 | 0.221 |
| q=½, ε=0.25 | 0.238 | 0.264 | 0.094 | 0.099 | 0.092 | 0.085 | 0.078 |
| q=½, ε=0.5 | 0.238 | 0.085 | 0.079 | 0.071 | 0.031 | 0.031 | 0.031 |

- The pre-registered test (q = 0.6, ε = 0.25: ≥ 0.15 and W₇/W₄ ≥ 0.8) **PASSED**, but **degenerately**. No unit has f_k < 0.25 at q = 0.6, k ≤ 7, so the "thin set" is just the non-units. W is then the weight of compatible words whose inner image is a unit, U_k.
- The non-degenerate case at 0.6 is ε = 0.5, where 11–12% of units are thin. There min W is flat at ≈ 0.22 (k = 4..7). At ½, fixed-ε ML drifts down slowly, consistent with R_k ≈ k^{−0.45}.

**Shift-Harnack lemma (PROVED; VERIFIED, `e196_shift_harnack.py`).**
- *Statement.* Let y, y′ be residues mod 3^j and Push_s(y) the s-step push-forward of the uniform measure on the class y mod 3^j. Write 1 + 3y = 2^{d(y)} mod 3^{j+1}; this is possible because 1 + 3y ≡ 1 mod 3 lies in ⟨4⟩, and d is even, 0 ≤ d < L = 2·3^j. Then for every s ≥ 1 and every x:
  Push_s(y′)(x) ≥ q^{e}·Push_s(y)(x),  e = (d(y′) − d(y)) mod L.
- *Proof.*
  - The first step sends class y to 2^{−a}·2^{d(y)}·(uniform on 1 + 3^{j+1}ℤ), so in log coordinates the letter a acts as a shift by d − a.
  - The folded geometric law P_L(r) ∝ q^{r−1} (r = 1..L) satisfies P_L(r + e mod L) ≥ q^e·P_L(r): equality when there is no wrap-around, and a ratio q^{e−L} ≥ q^e otherwise.
  - So the level-(j+1) measures obey Push₁(y′) ≥ q^e·Push₁(y). All later steps apply the same positive linear operator, which preserves pointwise inequalities. ∎
- *LEAN (`ShiftHarnack.lean`, item 210; axioms propext, Classical.choice, Quot.sound).*
  - `fold_shift`: n^e·P(r) ≤ d^e·P((r+e) mod L) for P(r) = n^r d^{L−1−r}, q = n/d ≤ 1.
  - `pushIter_preserves`: pointwise inequalities survive any finite sequence of nonnegative kernels.
  - `shift_harnack`: the two combined.
  - GAP (translation, checked by hand): the Syracuse step itself and the discrete-log encoding are not formalized. The kernels are abstract nonnegative matrices, and the start classes enter as the folded law and its e-shift in log coordinates.
- *Check.* The minimum ratio is ≥ 1 for s ≤ 9 at q = ½, 0.6, 0.8 (j = 1) and for s ≤ 7 at q = ½ (j = 2). It is exactly 1 at s = 1 (sharp).

**Corollary U (PROVED).** Take j = 1, so d = (0, 2, 4).
- Push(0) ≤ Push(1)/q² and Push(0) ≤ Push(2)/q⁴. Hence the conditional probability that the inner digit is 0 is at most 1/(1 + q² + q⁴), and
  U_k(x) ≥ u(q) := (q² + q⁴)/(1 + q² + q⁴)  for all k and x.
- This equals 0.238 at ½ and 0.329 at 0.6. It is sharp at k = 1 and VERIFIED equal to min W there.
- The data show U_k increasing in k: 0.283 at ½, 0.446 at 0.6, 0.665 at 0.8 by k = 9.
- In words: **the backward words compatible with any x can never put more than 1/(1+q²+q⁴) of their weight on non-units.** This is the one-digit, quenched non-conspiracy statement, proved uniformly in k.

**Decomposition R_k = U·C (VERIFIED at the argmin).** Let C be the p̃-mean of f_k over the unit inner images.
- q = 0.6: R₇ = 0.4385 and U = 0.4362 at the same x, so C ≈ 1.005. The R-minimizer *is* the U-minimizer. Up to k = 7 the doubling minimum at 0.6 is a mod-3 effect, with no thin-point conspiracy.
- q = ½: C ≈ 0.139/0.281 ≈ 0.49 at the argmin. Here thin units contribute.
- **What remains of DI:** C ≥ c, i.e. the conditional law of the full inner residue Y mod 3^k, restricted to units, is not concentrated on the thin set.
  - Shift-Harnack with j > 1 compares only classes, with constants q^{e}, where e can be as large as 2·3^j. It cannot reach depth k by itself.

## 9. Item 209: scale-induction attempt (PROOF ATTEMPT; outcome: two dead ends, one structural fact)

Notation: ρ(n, n+b) := min_x f_{n+b}(x)/f_n(x mod 3^n), so R_k = ρ(k, 2k).
Probabilistic form (PROVED, as in (S1)): with Y uniform and a outer letters,
  f_{a+b}(x)/f_a(x̄) = E_unif[f_b(Y mod 3^b) | F_w(Y) ≡ x mod 3^{a+b}].

**(i) Window-shift inequality (PROVED; VERIFIED).**
- *Statement.* ρ(a, a+b₁+b₂) ≥ ρ(a, a+b₁)·ρ(b₁, b₁+b₂).
- *Proof.* Use f_{b₁+b₂}(y) ≥ ρ(b₁, b₁+b₂)·f_{b₁}(y mod 3^{b₁}). The digits of Z beyond a+b₁ are uniform and independent of (w, Y mod 3^{b₁}). ∎
- *Check (`e197_window.py`).* Over all triples the minimum of lhs/rhs is 1.46 (q = 0.6) and 2.02 (q = ½).
- **No gain.** It never beats the trivial chain ρ(a, a+b₁)·ρ(a+b₁, a+b₁+b₂): 0/455 and 0/364 triples. The reason is (iii). DEAD END.

**(ii) Bounds uniform in the outer length are capped (PROVED, trivial; important).**
- *Statement.* Any lower bound G_b ≤ ρ(a, a+b) that holds for all a ≥ 1 satisfies G_b ≤ ρ(1, 1+b) ≤ m_{b+1}/min f₁.
- So such a bound can never beat supermultiplicativity.
- The posterior log-Harnack (the general form of the shift-Harnack lemma) is of exactly this kind.
  - The posterior density g of the inner log-coordinate satisfies g(d+1) ≥ q·g(d).
  - Hence it is a mixture of odometer tails (y ↦ 4y + 1) with Geom(q²) weights.
  - Minimizing over the mixture throws away the outer letters, and the bound collapses to the one-step identity.
- **A proof of DI must use outer length a ≳ inner window b.** This rules out every "single-step Harnack" argument, including the obvious extensions of item 208.

**(iii) Structure of ρ (VERIFIED, law16 at 0.6 for levels ≤ 15; law14 at ½).**
- ρ(n, n+b) is **non-increasing in b** (PROVED: the minimum over lifts is at most the parent value).
- It is **non-decreasing in n** for fixed b, in every cell (VERIFIED; conjecture MC, not proved). Example at ½, b = 1: 0.286, 0.343, …, 0.380, apparently converging.
- **Scaling at q = 0.6 (INFERENCE):** ρ(n, n+b) ≈ Φ(b/n), with Φ(½) ≈ 0.50, Φ(1) ≈ 0.43, Φ(2) ≈ 0.37. These are flat along the rays b/n = const (for example ρ(2k, 3k) = 0.538, 0.496, 0.481, 0.496, 0.499).
  - A slowly decaying Φ(s) ~ s^{−γ} as s → ∞ matches the observed m_n ~ n^{−γ} (Exp 41: γ ≈ 0.18 at q = 0.625).
- At q = ½ the rays drift down (ρ(2k, 3k) = 0.343, 0.242, 0.202, 0.191), consistent with ½ being critical.

**Precise missing lemma after 209 (SL(q), "scaling lemma").**
- *Statement.* For each s > 0 there is Φ_q(s) > 0 with ρ(n, n + ⌈sn⌉) ≥ Φ_q(s) for all n.
- s = 1 is DI(q); by monotonicity in b, DI(q) gives SL for s ≤ 1. SL for any single s > 0 already gives a polynomial floor m_{(1+s)n} ≥ Φ m_n.
- By (ii), a proof must exploit at least ≈ n/s outer letters to control the inner n digits. That is quenched mixing over a *proportional* number of steps. Tao's annealed decay is of this proportional type, which is the natural starting point.

## 10. Item 211: where R_k is attained, and the thin-parent ratio (VERIFIED, `e198_argmin.py`)

**The R_k minimizer is at the HEAVY points, not the thin ones.**

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|
| x̄ at argmin, q = ½ | 2 | 22 | 222 | 2222 | 2⁵ | 2⁶ | 2⁷ | 1⁸ |
| x̄ at argmin, q = 0.6 | 1 | 22 | 222 | 1111 | 2⁵ | 1⁶ | 2⁷ | 1⁸ |
| rank of f_k(x̄), q = ½ | 0.50 | 0.83 | 0.94 | 0.98 | 0.994 | 0.998 | 0.999 | 0.998 |

(Digits are written lowest first.)
- x̄ ≡ −1 (all digits 2) or x̄ ≡ −1/2 (all digits 1) at **every** k and both q. These are the heaviest atoms: −1 is the (3/2)^n spike.
- Pre-registered (a), "near −1 or −2": half right. It is −1 or −1/2, never −2 beyond the first digit.
- Pre-registered (b), "t is thin": **FALSIFIED.** f_k(t) ranks 0.44–0.70 when t is a unit, and t is a non-unit at every even k.
- *Reading.* R_k is small because the denominator f_k(x̄) is huge: the spike passes its mass very unevenly to its lifts. It is not small because the backward trees of thin points conspire. **R_k is a pessimistic proxy for (MIN)**, which only needs the ratio over thin parents.

**Thin-parent doubling ratio.** R♭_k(θ) := min_{x : f_k(x̄) ≤ θ} f_{2k}(x)/f_k(x̄). Then m_{2k} ≥ min(R♭_k(θ)·m_k, θ·R_k).

| k | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|
| R♭(1.0), q = ½ | 0.507 | 0.396 | 0.339 | 0.328 | 0.304 | 0.302 | 0.278 |
| R♭(0.75), q = ½ | 0.507 | 0.396 | 0.339 | 0.328 | 0.325 | 0.302 | 0.313 |
| R♭(1.0), q = 0.6 | 0.694 | 0.641 | 0.620 | 0.643 | 0.637 | 0.648 | 0.651 |
| m_{2k}/m_k, q = ½ | 0.507 | 0.549 | 0.518 | 0.564 | 0.585 | 0.609 | 0.572 |

- Pre-registered: R♭₈/R♭₄ ≥ 0.9 at ½ with θ = 1. Observed **0.82, FALSIFIED.**
  - R♭ is about 2× R_k and decays more slowly (local exponent ≈ −0.29 against −0.45 for R_k).
  - With θ = 0.75 the ratio is 0.92, but that threshold was not pre-registered.
- At q = 0.6, R♭ is flat at ≈ 0.64 for k ≥ 3, against R_k ≈ 0.44.
- So the spike accounts for part of R_k's decay at ½, but not all of it. The doubling minimum among thin parents also drifts slowly at the critical point.
- For q ∈ (½, 1), which is all T21 needs, both R and R♭ look bounded.

## 11. Checkpoint 212 (consolidation of items 208–211)

**Proved in this stretch.**
- Shift-Harnack lemma and Corollary U: every x puts at most 1/(1+q²+q⁴) of its compatible-word weight on non-units, uniformly in k. LEAN core in `ShiftHarnack.lean`.
- Window-shift inequality (dominated by the chain rule; a dead end).
- Meta-lemma: lower bounds uniform in the outer length are capped by m_{b+1}.

**Learned (VERIFIED).**
- R_k = U·C. At 0.6, C ≈ 1.
- ρ(n, n+b) is monotone in both arguments, and ≈ Φ(b/n) at 0.6.
- R_k is attained at the spike −1 / −1/2. The thin-parent ratio R♭ is ≈ 2× R_k: flat at 0.6, slow drift at ½.

**New reduction (PROVED here; item 213 verifies and stress-tests it).**
- Statement: m_{2k} ≥ min(R♭_k(θ), θ·u(q))·m_k for all θ > 0.
- Proof. Take x = x̄ + 3^k t with x̄ a unit.
  - If f_k(x̄) ≤ θ, then f_{2k}(x) ≥ R♭_k(θ)·f_k(x̄) ≥ R♭_k(θ)·m_k.
  - If f_k(x̄) > θ, then by (S1), f_{2k}(x) = f_k(x̄)·Σ_w p̃_w f_k(y_w) ≥ f_k(x̄)·U(x)·m_k > θ·u(q)·m_k. Here only unit images count, each unit has f_k ≥ m_k, and U(x) ≥ u(q) by Corollary U. ∎
- **So the spike, which is where R_k is attained, is harmless for (MIN).** Only thin parents matter: DI♭(q) ⇒ polynomial floor ⇒ δ_q = 0.
- Status of DI♭ (data, k ≤ 8): flat at q = 0.6 (≈ 0.64); slow drift at ½ (critical); q = 0.55 and 0.7 are in item 215.
- Nothing here proves (MIN). The open statement is now DI♭(q) for q ∈ (½, 1).

**Item 213 verification (VERIFIED, `e199_thin_reduction.py`; law17 at ½, law16 at 0.6, k ≤ 8).**
- m_{2k} ≥ min(R♭_k(θ), θu)·m_k holds at every k and every θ ∈ {0.5, 1, 1.5, 3, 1/u}, with assertions in the script.
- The heavy-branch inequality min_{f_k(x̄)>θ} f_{2k} ≥ θ·u·m_k holds too, with a large slack of 5–18× for k ≥ 3. Heavy parents' lifts are far above the bound, because C ≈ 1 ≫ m_k.
- Best bound over θ, against the actual ratio:
  - q = ½, k = 8: 0.278 (θ = 1.5) against the actual m₁₆/m₈ = 0.572.
  - q = 0.6, k = 8: 0.616 (θ = 3) against the actual 0.831.
- Break attempt: the theorem is checked at every parent, including those where U(x) is minimal. No counterexample, as expected for a proved statement. The numerical check guards against an error in the translation from math to code.

**LEAN (item 214, `ThinParent.lean`; axioms propext, Classical.choice, Quot.sound).**
- `heavy_branch`, `thin_branch`, `thin_parent_reduction`: the per-lift statement, Nat-scaled, with positive denominators.
- `thin_parent_floor`: with uniform constants, m non-increasing, and m(2k) attained at some unit lift, it gives κ^j·m(1) ≤ m(n) for n ≤ 2^j. That is **DI♭ ⇒ polynomial floor**, checked end to end. A non-vacuity instance is included.
- GAP (translation, checked by hand): the hypotheses hS1 (= (S1)), hU (= Corollary U), hunit and hm are supplied by the paper proofs. They are not derived from the Syracuse map inside Lean.


## 12. Item 215: R♭ across q and θ (VERIFIED, `e200_rflat_scan.py`, k ≤ 8)

| k | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|
| q = 0.55, θ = 1 | 0.518 | 0.475 | 0.482 | 0.463 | 0.472 | 0.460 |
| q = 0.6, θ = 1 | 0.641 | 0.620 | 0.643 | 0.637 | 0.648 | 0.651 |
| q = 0.7, θ = 1 | 0.849 | 0.850 | 0.874 | 0.888 | 0.904 | 0.924 |
| q = ½, θ = 0.25 | 0.429 | 0.398 | 0.391 | 0.380 | 0.367 | 0.384 |
| q = ½, θ = 0.5 | 0.396 | 0.380 | 0.356 | 0.325 | 0.324 | 0.313 |
| q = ½, θ = 1 | 0.396 | 0.339 | 0.328 | 0.304 | 0.302 | 0.278 |

- Pre-registered: at q = 0.55, R♭₈(1)/R♭₄(1) ≥ 0.9. Observed **0.968: PASSED.** At 0.55, R♭ ≈ 0.46, against R_k ≈ 0.26.
- At q = ½ and θ = 0.25 (the thinnest ≈ 14% of parents), R♭₈/R♭₅ = 0.98, so the second question ("some θ with R♭₈/R♭₅ ≥ 0.95") is answered yes. θ = 0.4 gives 0.953 (borderline); θ = 0.5 gives 0.88.
- Reading (INFERENCE):
  - **DI♭ looks true at every q tested, including the critical q = ½ once θ is small.**
  - The decay of R_k at ½ came from the spike, plus a milder drift among medium-weight parents.
  - Via the reduction with θ = 0.25 at ½, R♭ ≥ 0.37 would give m_{2k} ≥ min(0.37, 0.06)·m_k. That is a polynomial floor with a poor exponent but still δ = 0. This is consistent with Exp 41's n^{−0.7}.
- Caveat: k ≤ 8 only, with sawtooth noise of ±0.02. The ½ rows are the least settled.

## 13. Item 216 (last queue item before the rule change): effective word counts (numerics; `e201_neff.py`)

N_eff(x̄) = ν_k(x̄)²/ν⁽²⁾_k(x̄), where ν⁽²⁾ is the same recursion with squared letter weights. It is exact, with no enumeration.
- The geometric mean over units grows by a factor per level: 1.22 (q = ½, k = 12, still falling), 1.44 (0.6), 1.91 (0.7). The heuristic ((1+q)/(3(1−q)))^k predicts 1, 1.33 and 1.89. **q = ½ is exactly the collision-critical point** (consistent with A₂ = 1, T35).
- Thin parents are fed by *more* effective words than typical ones: corr(log f, log N_eff) is between −0.36 and −0.65.
- The minimum of N_eff over thin parents is bounded (≈ 4.5–5) at ½ and grows (≈ 34 by k = 12) at 0.6. At the spike −1, N_eff → 2 at ½.
- Missing lemma, recorded as **CONJ HMD (high-moment decorrelation)**:
  - E_t[(P_{x̄}f_k(t) − 1)^{2r}] ≤ (C·r/N_eff(x̄))^r for r up to ≈ c·k.
  - With N_eff growing exponentially (q > ½), a union bound over the 3^k values of t would give DI♭.
  - It must use the multipliers 2^{A_w}: the linear toy, which has translations only, must fail it.
- No proof. Status: DRAFT/CONJ. The item queue ends here (rule change, 2026-12-19).
