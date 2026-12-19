# Audit of Theorem B1 (gc_attack_B §3) and Theorem C6 (gc_attack_C §3), plus C1/C2 (2026-12-19)

Referee-style fresh audit. I read the proofs line by line, re-derived each step, and tested the checkable identities and
inequalities on exact small laws with my own code. I did not reuse e204/e205.
Labels: CONFIRMED / GAP (fixable) / WRONG. Nothing here is LEAN. Nothing here concerns the Collatz conjecture itself.

Scripts, all run under `run_capped.ps1 --mem=0.5 --cpu=10`:
- `experiments/e207_audit_dj.py`: exact law of Y mod 3^n, with letters a ≤ 80. The output is the exact law of the
  truncated IFS, which has the same form, so C7 must hold for it exactly.
- `experiments/e207_audit_B1.py`: exact joint law of (O_k mod 3^n, A_k). Every class l ≤ LMAX is exact; the mass of the
  classes l > LMAX goes into G^c.

Data: `experiments/data/e207_audit_dj.txt`, `e207_audit_B1_0.6.txt`, `e207_audit_B1_0.5.txt`.

## Verdict table

| Item | Verdict | One line |
|---|---|---|
| Spiky-mass lemma (B §1.2) | CONFIRMED | re-derived; holds in every exact class tested |
| B1 steps 1–2 (split, flat part) | CONFIRMED | flat L² ≤ e^{βn}; conductor > m−k; exponent −c(κ′−κ)n/2 is right |
| B1 step 3 (sum over l) | CONFIRMED | identity Σ P_l Δ^×_l = Δ_n − log(3/2) verified exactly; the C′/n term is harmless |
| B1 step 4 (chain) | CONFIRMED | Σ_s (log n′ + s log(1/κ′))^{−1−ε} ≍ (log n′)^{−ε}/ε, uniform in n; last step as in A2 |
| B1 as a reduction | **CONFIRMED** | not circular; both hypotheses open; H\* is neither trivially true nor trivially false (§1.4) |
| B §3.1 "weaker rate ⇒ UI variants fail too" | GAP (label) | an unproved remark; it should be INFERENCE, not part of the PROVED block |
| C4 pure type | CONFIRMED | Lebesgue decomposition + W₁ contraction by 1/3 (countable alphabet fine on compact Z₃) |
| C5 | CONFIRMED | ball identity + Haar scaling 3^{−j} |
| C6 (a)⇔(b) | CONFIRMED | uses C4 |
| C6 (a)⇒(c) | CONFIRMED (own proof) | self-contained 3-adic Calderón–Zygmund argument, re-checked step by step |
| C6: the KK citation | **GAP (attribution)** | KK Thm 1.1 is for *finitely many* similarities of **ℝ^d**. It does not cover our countable Z₃ IFS. C's table entry "yes, exactly" is wrong as a citation, but C's own proof does not need it |
| C6 (c)⇒(d)⇒(a), (d)⇔(e) | CONFIRMED | conditional Jensen; de la Vallée-Poussin; chain rule |
| C7 (d_j non-increasing) | CONFIRMED | proof correct; exact numerics: monotone at θ = 0.35, 0.42, 0.45, 0.5, 0.6, j ≤ 11 |
| "p in (c) satisfies p < q*" | CONFIRMED | ‖f_n‖_p^p ≥ A_p^n verified exactly; lq_3adic §9.5 covers p = q* too |
| C1 (Z₃ SS L^p lemma) | CONFIRMED | Riesz–Thorin exponent t = 2(1−1/p) is correct |
| C2 = A3_p | CONFIRMED | holds exactly in all 11 test cases, p = 1.25, 1.5, 2 |
| "GC_p suffices" | CONFIRMED *conditional on A4* | A4 (Tao decay for Geom(θ)) is still ROUTINE / ledger-checked only |
| "GC_p survives A's obstruction for p < q*" | not audited beyond C's own label | INFERENCE (C3 concavity unchecked), as C says |
| Adopt "Part II ⟺ Σd_j < ∞" as crux | **true, but a restatement** | see §3 |

No step was found WRONG.

## 1. Theorem B1 (E1 + H\* ⇒ μ_θ ≪ m)

### 1.1 Spiky-mass lemma: CONFIRMED
- H(ν) = h(σ) + σH(ν|S) + (1−σ)H(ν|S^c), with |S| < σ3^n e^{−βn} and |U| = 2·3^{n−1}.
- This gives H ≤ log|U| − σ(βn − log(3/2)) − (1−σ)log(1−σ), and −(1−σ)log(1−σ) ≤ σ.
- O_k ≡ 2^{−a₁} (mod 3), so every class law lives on U. The script asserts this.
- `e207_audit_B1`: the lemma holds in every class at every n tested (θ = 0.6 with β = 0.05, n = 4..9; θ = 0.5, n = 5..9).

### 1.2 Steps 1–3: CONFIRMED
- **Class decomposition.** μ_n = Σ_l P_l ν_l ∗ τ_l is exact. Numerically the reconstruction error equals P(G^c) to every
  printed digit, i.e. it is exactly the truncated mass.
- **Flat part.** d − E_m d = (ν^F∗m_n) ∗ (τ_l ∗ (m_n − m_m)). Its L² norm is ≤ (3^nΣ(ν^F)²)^{1/2} · sup|τ̂_l| over levels
  (m, n].
  - The level-j characters of τ_l = law(3^k 2^{−l}Y) are primitive characters of μ at level j − k ∈ (m−k, n−k].
  - 3^nΣ(ν^F)² ≤ 3^n·max ν^F ≤ e^{βn}.
  - m − k ≥ (κ′−κ)n − 1, so the flat error is ≤ C₀e^{c}e^{−c(κ′−κ)n/2}.
- **Sum over l.** The identity Σ_l P_l Δ^×_l = Δ_n − log(3/2) is exact (verified to 6 digits in every case). The step-3
  inequality LHS ≤ 2P(G^c) + Σ_l P_l[2σ_l + δ*·(3^nΣ(ν_l^F)²)^{1/2}] holds with the exact δ*, for example:

| θ, n, k, m | exact ‖f_n − E_m f_n‖₁ | B1 RHS | C2 RHS (p = 1.25 / 1.5 / 2) |
|---|---|---|---|
| 0.6, 9, 6, 8 | 0.0616 | 1.925 | 1.339 / 1.128 / 1.037 |
| 0.5, 9, 8, 8 | 0.194 | 1.902 | 2.045 / 2.311 / 3.159 |

  These are sanity checks at pre-asymptotic n, where the bounds are not sharp. They would catch a sign or normalisation
  error; they are not evidence for the asymptotics.
- **Constants.** θ fixes (C₀, c). H\* fixes κ (it needs κH(θ) > log 3, and κ < 1). Then κ′ ∈ (κ, 1) and β = c(κ′−κ).
  - Nothing depends on n.
  - The requirement βn > 1.41 only discards finitely many n.
  - β is small in practice (≈ 10⁻²), so the constant 2/β is large. That is harmless.

### 1.3 Step 4 (chain): CONFIRMED
- Per step the error is ≤ (2/β)ψ(n_i) + O(1/n_i) + Ce^{−c″n_i}.
- Index from the bottom: log n_i ≥ log n′ + s·log(1/κ′) − O(1). So Σ_i ψ(n_i) ≲ Σ_{s≥0}(log n′ + s log(1/κ′))^{−1−ε} ≲
  (log n′)^{−ε}/(ε log(1/κ′)) → 0, uniformly in n.
- The last step costs 2‖f_{n_J} − E[f_{n_J}|𝓕_{n_{J+1}}]‖₁, since E[f_{n_J}|𝓕_{n_{J+1}}] is 𝓕_{n′}-measurable.
- A1 then applies. The rate (log n)^{−1−ε} is exactly what this chain needs.
- The remark (§3.1) that ψ = 1/log n "makes uniform-integrability variants fail in the same way" is **not proved**.
  It is a GAP in labelling only: move it out of the PROVED block.

### 1.4 Is H\* trivially false, trivially true, or circular?
- **New lower bound (PROVED here).** Given A_k = l, the head O_k and the tail T = 3^k2^{−l}Y′ are independent. So
  H(O_k|A_k) ≤ H(O_k + T|A_k) = H(Y mod 3^n) − I(Y mod 3^n; A_k), and hence

  **Δ_n ≥ KL_n + I(Y mod 3^n; A_k) ≥ d₀ = log 3 − H(Y mod 3) > 0.**

  The exact decomposition is Δ_n = KL_n + I_n + [H(Y_n|A_k) − H(O_k|A_k)], and all three terms are tabulated in the data.
- **Consequences of the bound.**
  - H\* ⇒ KL_n ≤ nψ(n), i.e. entropy dimension 1 with a rate. That is a genuine part of the conclusion, but much weaker
    than C6(d) (bounded KL). So H\* is **not equivalent** to the conclusion. With E1 independent, **B1 is not circular**.
  - H\* is not trivially true: the deficit is ≥ a positive constant (B's own mod-9 remark gives the same).
  - H\* is not trivially false either:
    - the only easy upper obstruction is Δ_n ≥ n(log 3 − κH) + O(log n), harmless once κH > log 3;
    - a constant deficit is far below the allowed n(log n)^{−1−ε}.
- **Exact values.**
  - θ = 0.6, κ = 0.75: Δ_n/n = 0.48, 0.59, 0.44, 0.33, 0.26, 0.32 at n = 4..9.
  - θ = 0.5, κ = 0.9: Δ_n/n = 0.48, 0.39, 0.33, 0.28, 0.25 at n = 5..9. Here Δ_n itself decreases slowly
    (2.41 → 2.21), and I_n ≈ 0.8–1.0.

  Consistent with H\*, but n ≤ 9 says nothing about the rate.
- **Not shown: H\* is necessary.** It is not known that a.c. implies H\*. If the theorem is true but H\* fails at some θ,
  B1 is a dead end there. This is a strategic risk, not an error.
- **E1 is open.** Tao proves only j^{−A}. B's and C's numerics (j ≤ 400 lower-bound family; beam to n = 50) suggest
  exponential decay, but near θ₁ the local rate is still falling (C §6.1). Note that E1 alone does not give a.c. (Rajchman
  measures can be singular), so E1 + H\* is a genuine conjunction.

**Verdict on B1:** CONFIRMED as a proved reduction. Both inputs are open. Neither input is equivalent to the conclusion.

## 2. Theorem C6 and lemmas C4, C5, C7

### 2.1 The Kittle–Kogler citation (web-checked, arXiv 2611.17277v1 HTML, 12 Nov 2026)
- The paper exists: Kittle–Kogler, "On L^p density of self-similar measures and Bernoulli convolutions".
- **Thm 1.1:** for d ≥ 1, a self-similar measure on **ℝ^d**, generated by a probability measure supported on **finitely
  many** contracting similarities x ↦ ρUx + b, has an L^p density (p > 1) if it is absolutely continuous.
- **Lemma 2.1** is a weak reverse-Hölder criterion with C = 18^d and η < C^{−1}. **(2.3)** is ν(E) ≤ ω(c|E|/|B|)ν(2B),
  proved by a stopping time τ_r.
- **Do the hypotheses apply to μ_θ? No, not as stated.** Our IFS has **countably many** maps and lives on **Z₃**, not
  ℝ^d. So C's table row "(3) does Y supply it? **yes, exactly**" is false as a citation. Label: GAP (attribution).
- **Fix:** relabel C6 (a)⇒(c) as "PROVED here, by the KK method adapted". **The mathematics does not depend on KK.**
  C's §3.3 proof is self-contained, and I checked it:
  - **C5** replaces (2.3). There is no stopping time, because every depth-j map has ratio 3^{−j} and its image is
    exactly a level-j cell. There is no 2B, because the space is ultrametric.
  - **Stopping cells B_i.** Parent average ≤ t, so avg_{B_i} f ≤ 3t.
  - **Sub-cells.** The sub-cells with average > λt, λ = 3/ε, are strictly inside B_i, since 3t < λt. They have total
    Haar measure < ε·m(B_i), so C5 gives mass ≤ ημ(B_i).
  - **Level set.** μ(B_i) ≤ 2∫_{B_i∩{f>t/2}} f.
  - **Iteration.** Φ(2λs) ≤ 2ηΦ(s) with 2η < 1, and the layer-cake formula then gives f ∈ L^p for p < 1 + β.

  All steps are correct.

### 2.2 The other links
- **C4: CONFIRMED.**
  - Push-forwards under φ_a preserve "a.c." and "carried by a null set", since φ_a is a bijection onto a ball and scales
    Haar by exactly 1/3.
  - So μ_s is itself stationary.
  - The stationary law is unique because T ν = Σp_a(φ_a)_*ν is a 1/3-contraction in W₁ on the compact space Z₃. Countable
    alphabets are fine.
- **C5: CONFIRMED.** μ|_B = Σ_{φ_w(Z₃)=B} P(w)(φ_w)_*μ, and m(φ_w^{−1}E) = 3^j m(E).
- **(a)⇔(b): CONFIRMED** (uses C4).
- **(c)⇒(d): CONFIRMED.** f ∈ L^p ⇒ ∫ f log f < ∞, and KL_n = ∫ f_n log f_n ≤ ∫ f log f by conditional Jensen.
- **(d)⇒(a): CONFIRMED.** Bounded ∫ f_n log f_n makes the m-martingale (f_n) uniformly integrable, so it converges in L¹,
  and A1 applies.
- **(d)⇔(e): CONFIRMED.** The chain rule gives KL_n = Σ_{j<n} d_j with every d_j ≥ 0.
- **"(e) ⇒ j·d_j → 0": CONFIRMED.** A monotone summable sequence has j·d_j → 0.
- **C7: CONFIRMED.**
  - Under φ_a, the reductions Z/3^{j+1} → Z/3^{j+2} and Z/3^j → Z/3^{j+1} are compatible bijections onto the images. So
    the digit-(j+1) conditional entropy of component a equals H_μ(Y_j | Y mod 3^j).
  - Conditional entropy is concave in the joint law: condition additionally on the component index.
  - Exact numerics show d_j non-increasing at all five θ, j ≤ 11, *including θ = 0.35*, where μ is singular. That is
    expected, since C7 uses no hypothesis on θ.
  - The values reproduce C's table (KL₁₂ = 1.8940 at 0.42, 1.1008 at 0.5).
- **"p in (c) satisfies p < q*": CONFIRMED** (lq_3adic §9.5; p = q* is excluded there as well). Independent exact check:
  ‖f_n‖_p^p ≥ A_p^n at every n, θ and p tested.

**Circularity.** C6 is an *equivalence*, so (e) is, by design, equivalent to its conclusion. That is not a logical error.
It does mean C6 is a **reformulation, not a reduction** (see §3).

## 3. Is "Part II ⟺ Σ_j d_j(θ) < ∞ for all θ > θ₁" safe to adopt as the crux?

**Mathematically safe: yes.** The equivalence is correct link by link. Its only blemish is the KK attribution, which C's
own proof does not need.

**What adopting it actually buys.**
- It is the target theorem restated, not a smaller lemma. Nothing is reduced.
- The useful structure is monotonicity (C7). It suffices to prove a *single-scale* bound d_j ≤ ψ(j)/j with Σψ(j)/j < ∞,
  e.g. d_j ≤ C/(j(log j)^{1+ε}). Necessarily j·d_j → 0. That is a well-posed per-scale entropy-gain statement.
- It should be recorded as "Part II, in equivalent form", not as progress.

**Numerical warning (new).** At n ≤ 12 the d_j sequences do not separate the two sides of θ₁:

| θ | d_j ratios, j = 8..11 | j·d_j, j = 8..11 | status |
|---|---|---|---|
| 0.35 | 0.954, 0.961, 0.966, 0.970 | 1.49, 1.61, 1.72, 1.84 | **singular** (Part I): Σd_j = ∞ |
| 0.42 | 0.917, 0.926, 0.933, 0.938 | 0.72, 0.75, 0.78, 0.80 | claimed a.c. |
| 0.45 | 0.895, 0.905, 0.911, 0.917 | 0.490, 0.499, 0.506, 0.510 | claimed a.c. |
| 0.5 | 0.847, 0.858, 0.864, 0.870 | 0.227, 0.219, 0.211, 0.202 | a.c. (Tao) |

- At 0.42 and 0.45 the data look qualitatively like the singular case 0.35: ratios creeping to 1 and j·d_j rising. Only
  θ ≥ ½ shows j·d_j decreasing.
- So there is **no numerical evidence** at feasible n for the crux in (θ₁, ½), which is exactly where it is needed.
  Any future "numerical support" claim near θ₁ from n ≤ 12 data should be rejected.

**Relation to B1.** B1 is a genuine (one-sided) reduction to E1 + H\*. The bound Δ_n ≥ KL_n + I_n shows H\* already
contains the entropy-dimension-1-with-rate part of C6(d). The two routes are compatible. A natural next object is the
*head* analogue of d_j, for which no monotonicity is known.

## 4. C1 / C2 (L^p transfer)
- **C1: CONFIRMED.**
  - D_j∗D_j = D_j and D_j∗m_i = D_j for i ≥ j, which gives (ν∗τ)∗D_j = (ν∗m_j)∗(τ∗D_j).
  - ‖T‖_{1→1} ≤ 2 and ‖T‖_{2→2} = ‖ĝ‖_∞, so Riesz–Thorin gives the bound with t = 2(1−1/p).
  - The partial sums are the densities of (ν∗τ)∗m_J.
- **C2: CONFIRMED.**
  - Same algebra on each class: τ_l's levels (m, n] are μ's levels (m−k, n−k].
  - Then ‖·‖₁ ≤ ‖·‖_p on a probability space, and ‖h_l∗m_n‖_p = P_l·F_p^{1/p}.
  - It holds exactly in all 11 test cases (table in §1.2).
- **Hölder F_p ≤ F₂^{p−1}: CONFIRMED** (log-convexity of L^p norms with ‖h‖₁ = 1).
- **"GC_p suffices": CONFIRMED, but only given A4,** which is ROUTINE (ledger-checked, not re-derived; one constant
  unresolved, bet1 §2).
- **C3:** Φ_p′(0) = log A_p(θ_ρ) re-derived (using g(x) − xg′(x) = log(x−1) and τ = 1/(1−θ^p)). So "GC_p false for
  p > q*" stands. "Harmless for p < q*" remains INFERENCE, as C labels it.
- GC_p itself is open.

## 5. Most serious problems, ranked
1. **A strategic risk, not an error.** "Σd_j < ∞" is Part II itself, and numerics at n ≤ 12 cannot tell θ = 0.42 from
   the singular θ = 0.35. Adopting it as the crux is safe only if it is labelled as an equivalent restatement.
2. **C6 citation: GAP (attribution).** KK Thm 1.1 covers finite IFS on ℝ^d only. Relabel C6 (a)⇒(c) as proved here.
   The 3-adic proof stands on its own.
3. **B1: no gap in the proof.** Its risks are hypothesis risks:
   - E1 is open and Diophantine-hard;
   - H\* is open and not known to be necessary;
   - the §3.1 "UI variants fail" remark is unproved and should be relabelled INFERENCE.
4. **"GC_p suffices" inherits A4's ROUTINE status.**
