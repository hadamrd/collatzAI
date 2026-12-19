# L^q track for μ_θ on Z₃ (research notes, not a write-up)

**Target (CONJ):** dim_q μ_θ = min(1, τ(q,θ)/(q−1)) for q > 1, with τ(q,θ) = −log₃ Σ_a p_a^q.
- This is Shmerkin's τ, the solution of Σ p_i^q |λ_i|^{−τ} = 1, because every |λ_a|₃ = 1/3.
- So in |·|₃ the IFS is homogeneous; only the unit factors ("rotations") differ.

**Notation.**
- S_n(q) = Σ_y μ(y mod 3^n)^q and D_n = n(q−1) log 3 + log S_n, the log of the L^q norm^q of the density at level n.
- g(q) = max(0, (q−1) log 3 + log Σ p_a^q).
- The conjecture is equivalent to g∞ := lim D_n/n = g.

## 0. Two exact facts (PROVED, paper, short)

**(L) Lower bound g∞ ≥ g, so dim_q ≤ min(1, τ/(q−1)).**
- μ mod 3^n is the law of F(W) mod 3^n with |W| = n. This holds because each φ_w with |w| = n maps Z₃ onto a ball of radius 3^{−n}.
- By superadditivity of x^q, S_n ≥ Σ_w P(w)^q = (Σ p^q)^n. Also S_n ≥ 3^{−n(q−1)} by Hölder.

**(U) Subadditivity D_{j+m} ≤ D_j + D_m, so g∞ = inf_n D_n/n exists.**
- On a scale-j ball B, μ_B is a mixture of (φ_w)_*μ (rows 3–4 of hochman_3adic.md).
- The window law of each term is a translate of a unit multiple of μ mod 3^m. By 1b, which is LEAN with φ = x^q, it has the same L^q norm.
- Convexity of ‖·‖_q^q gives S_{j+m} ≤ S_j S_m.

**Consequence:** rigorous brackets g ≤ g∞ ≤ D_n/n for every computed n.

## 1. Shmerkin (Annals 2019) ingredient table → Z₃

SOURCED: arXiv 1609.07802, read via agent with quotes. Shmerkin, after Thm 2.1: "elementary, in particular avoiding any use of the Fourier transform or … Berry-Esseen". The inverse theorem does **not** use Hochman's theorem as a black box.

| # | Ingredient | R-structure used | Z₃ | Status |
|---|---|---|---|---|
| A1 | Lemma 3.3: Young + pigeonholing on mass level sets | 2^{−m} grid | cosets of 3^m | transfers routinely |
| A2 | Lemma 3.4: Hölder L^q → L² | none | same | routine |
| A3 | Thm 3.2: asymmetric BSG (Tao–Vu Thm 2.35) | stated on [0,1], R/Z | Tao–Vu is (we believe) for general abelian groups | routine; **check the Tao–Vu statement** |
| A4 | Thm 3.1: Bourgain's multiscale structure of small-doubling sets (Plünnecke–Ruzsa + dyadic tree) | dyadic intervals, carries | candidate replacement below | **GAP (candidate fix, INFERENCE)** |
| A5 | Cor 3.10, Lemmas 3.6–3.7: regularization to uniform trees | tree combinatorics | the 3-adic tree *is* the tree | transfers exactly |
| A6 | Lemma 3.8: translate away from boundaries | real boundaries | nested balls | not needed (exact) |
| A7 | Lemma 3.9: non-adjacent intervals | real carries (fine → coarse) | carries coarse → fine, removed by conditioning (Claim 2′ step I) | not needed (exact) |
| A8 | Convolution on the circle | — | Z/3^N is a group | exact |
| B10 | Self-similarity μ = μ_n ∗ S μ (single convolution) | homogeneity | mixture Σ_s q_s ν_s ∗ τ_s over ≤ Ck values of s, exactly Shmerkin (6.4)/Prop 6.8 (Hölder loss \|Λ\|^{q−1}, sub-exponential) | routine |
| B10′ | Rotations | — (R has ±1 only) | ‖ν ∗ u_*μ‖_q = ‖(u^{−1})_*ν ∗ μ‖_q at every scale, since u is an automorphism of Z/3^m; Thm 5.1 holds for arbitrary ν | **LEAN** (1b) + routine |
| B11 | Lemmas 4.1–4.3: discretization commutes with ∗ up to O(1) | R/Z boundary | reduction mod 3^m is a ring homomorphism | exact |
| B12 | Prop 4.6: existence of T(q) (subadditive ergodic theorem) | — | Fact (U) above | **PROVED (paper)** |
| B13 | Concavity, Legendre, differentiability a.e. ⇒ all q by continuity | — | same | routine |
| B14 | Prop 4.13: multiscale regularity, uses μ(2I) | neighbouring intervals | no neighbours; needs a check for non-homogeneous rotated maps | routine (INFERENCE, unchecked) |
| B15 | Thm 5.1: flattening (needs A, T′(q)) | — | follows if A4 holds | conditional on A4 |
| B16 | Prop 6.8: mixture | — | same | routine |
| B17 | Exponential separation | — | 1a LEAN + truncation. L^q tail: ε_k ≤ e^{−I(C)k} with I(C) → ∞ as C → ∞, against ‖μ_N‖_q^q ≥ ‖μ_{N−k}‖_q^q 3^{−k(q−1)}, a C-independent rate. So take C large | PROVED (sketch) |
| B18 | Lemma 1.7: Frostman, ball covering | balls vs intervals | balls are cosets | exact |
| B19 | Fourier | only in §9 (a.c.) | — | not used |

### Candidate replacement for A4 (INFERENCE, not written in full)

1. After A1–A3 and A5 we have regular sets A, B ⊂ Z/3^N with |A+B| ≤ K|A|, where log K = δ·N.
2. Take uniform measures μ_A, μ_B. Then H(μ_A ∗ μ_B) ≤ log|A+B| ≤ H(μ_A) + δN.
3. Claim 2′ step (I) gives Σ_k E f(p_{k,a}, q_{k,b}) ≤ m δ N.
4. Markov then gives f < η for most windows.
5. Windows of a regular set carry uniform laws on subtrees with integer branching numbers in {1, 2, 3}.
6. So "ε′-close to E_i" forces, for ε′ small: B has branching **exactly** 1 on digits [k, k+i), and A has branching **exactly** 3 on digits [k+i, k+m).
7. This is Shmerkin's "A full branching or B no branching" dichotomy at every digit of the good windows. Pick a good offset by averaging over offsets.

If this holds, Thm 2.1 transfers with Bourgain's theorem replaced by the equality case plus compactness. The constants are non-effective in m, which is harmless for dimension.

**Main risk:** Shmerkin needs the inverse theorem in the regime ℓ → ∞ with m fixed, and with δ small *relative to* the per-scale branching. Whether step 6 gives the dichotomy in the form Thm 5.1 consumes is the part to check.

## 2. Numerics (VERIFIED; exact law, C code `experiments/c/e90_lq.c`)

**Method.**
- Discrete-log coordinates (2 is a primitive root mod p^n). The geometric kernel becomes a backward recurrence, O(units) per level, with float storage.
- p = 3 goes to N = 17 at 564 MB peak; p = 5 to N = 12 at 1.0 GB. All runs under run_capped.
- Matches a brute-force Python reference to 1e−6 (n ≤ 6).
- Data in `experiments/data/e90_*.txt`; analysis in `e90_analyze.py` and `e90_trend.py`.

**(a) Table recheck, q > q*.**
- d_17 − g is positive and decreasing in N for every case.
  - Range [+0.010, +0.065] for θ ∈ {0.42, 0.45, 0.5, 0.55}.
  - Range [+0.0005, +0.015] in the singular regime θ ∈ {0.2, 0.3}, which was added as a control.
- Largest gaps are just above q*. Example: θ = 0.55, q = 3.5 has d_17 = 0.148 vs g = 0.083.
- Deep in the singular regime the agreement is good: p = 3, θ = 0.2, q = 5 gives d_17 − g = +0.0005.
- Fits d = g + b/n + c/n² land *below* g in several cases. That is impossible by (L), so convergence at n ≤ 17 is not of power-series form. These fits are not evidence against the conjecture.
- Rigorous brackets from §0: g ≤ g∞ ≤ D_17/17. Example: θ = ½, q = 5 gives [0.9605, 1.1518].

**At q*, θ = ½, q = 2** (the L² line).
- 3^N‖μ_N‖₂² grows **linearly**: increments 0.466 → 0.472, nearly constant over n = 2..17.
- So D_N ≈ log(cN) and N·d_N → 1, a log divergence of the L² density. Consistent with the marginal second-moment recursion (A₂ = 1).

**(b) Decay below q* (g = 0).** n·d_n and the local exponent β_n = −Δlog d/Δlog n over n = 9..17. β → 1 means C/n (log growth); β ↗ above 1 means faster decay (bounded L^q density).

| case | q* | n·d_n trend | β_17 | reading |
|---|---|---|---|---|
| θ = ½, q = 1.5 | 2 | 0.248 ↘ 0.206 | 1.47, rising | faster than 1/N (bounded L^q, INFERENCE) |
| θ = ½, q = 1.8 | 2 | peak 0.549 at n = 12, then ↘ 0.537 | 1.11, rising | just turned: leaning bounded |
| θ = ½, q = 2 = q* | 2 | ↗ 0.90 → 1 | 0.88, rising | C/N with C = 1 |
| θ = 0.55, q = 2 | 3.09 | ↘ 0.163 | 2.45 | bounded |
| θ = 0.55, q ≈ q* | 3.09 | peak 1.446 at n = 13, ↘ | 1.06 | ambiguous |
| θ = 0.42, q = 1.05 | 1.178 | ↗ 0.044 → 0.053 | 0.73, rising slowly | **unresolved at N = 17** |
| θ = 0.42, q = 1.10 | 1.178 | ↗ 0.094 → 0.116 | 0.68 | **unresolved** |

INFERENCE: the crossover scale grows as θ ↓ θ₁ (0.42 is close to θ₁ = 0.391). N = 18 needs about 1.6 GB (over the local cap; possible on the server cap), but one more level would not settle θ = 0.42.

## 3. Falsification (R5) — VERIFIED

**(2,5) family**, φ_a(y) = 2^{−a}(5y+1) on Z₅, N ≤ 12:
- θ = ½ (H = log 4 < log 5, so singular for all q) agrees with g to 4 digits for q ≥ 2. Example: q = 3 gives d = 1.27302 vs g = 1.27297.
- θ = 0.6, 0.65 and 0.7 show the same pattern as p = 3: overshoot near q*, faster-than-1/N decay below q* away from θ₁(5) ≈ 0.57, and slow behaviour near it (θ = 0.6, β ≈ 0.6).
- No disagreement with the log 5 formula.

**Overlap control:** digits {0, 1, 3} base 3, y ↦ 3y + d, uniform weights. Words (0,1) and (3,0) give the same map.
- The no-overlap formula predicts g = 0 for all q (three letters, H = log 3).
- Measured d_n: q = 2 gives 0.21835 and q = 3 gives 0.49483, constant in n.
- These equal **exactly** the independent transfer-matrix rates (q−1) log 3 + log ρ(Σ_e M_e^{⊗q}), from the carry automaton, to 5 digits.
- So the code measures real L^q growth and detects overlaps by exactly the predicted amount.

## 4. Update: A4 can be bypassed in Z₃ — no Bourgain needed (INFERENCE, sketch; needs write-up)

SOURCED (Shmerkin, quoted via agent):
- Thm 3.1 (Bourgain) is applied only to the **symmetric** small-doubling set H that comes out of asymmetric BSG (3.4)–(3.6).
- Thm 5.1 uses only (A-i)–(A-iv) and the **aggregate** count (vi), log‖ν‖_q^{−q′} − δm ≤ D|S| ≤ log‖μ‖_q^{−q′} + δm. The B-side sets and the dichotomy at every scale in (v) are used only through (vi).

**Proposed Z₃ route to Thm 2.1, items (A-i)–(A-iv) and (vi).**
1. **Lemma 3.3** (level sets A₁, B₁) and **Lemma 3.4** (Hölder: L^q → L² energy). Unchanged.
2. **Asymmetric BSG** (Tao–Vu 2.35; general abelian groups, INFERENCE, to be checked) gives H, X with (3.4)–(3.6).
   - Put A′ = A₁ ∩ (X+H) and B′ = B₁ ∩ H.
   - Then |A′+B′| ≤ |X||H+H| ≤ 2^{O(τm)}|A′|.
3. **Regularize** A′ and B′ (Lemmas 3.6–3.7; exact on the 3-adic tree), losing 2^{−o(m)} in size. Sub-sets keep the small sumset.
4. **Entropy step.** For uniform measures U_A, U_B we have H(U_A ∗ U_B) ≤ log|A+B| ≤ H(U_A) + O(τm).
   - Claim 2′ step (I) gives Σ_k E f ≤ m·O(τm), and Markov gives f < η for all but O(mτ/η)·m windows.
5. **Integrality makes it exact.**
   - Windows of a regular set carry uniform laws on subtrees with branching in {1, 2, 3}. There are finitely many configurations, so there is a uniform gap c_m > 0 to every E_i that the configuration does not belong to.
   - With ε′ < c_m, every good window has **R_j(B) = 1 on [k, k+i) and R_j(A) = 3 on [k+i, k+m)**.
6. **Counting.** Cover the digits by the good windows of one offset (choose the best offset). For all but δN digits: R_j(A) = 3 or R_j(B) = 1. Hence

   #{j : R_j(A) = 3} ≥ log₃|B| − δN and #{j : R_j(A) = 3} ≤ log₃|A|.

   Using near-constancy of μ on A and of ν on B, this is (vi).

**What this removes:** Bourgain's Thm 3.1, Cor 3.10, Lemma 3.8 (boundary) and Lemma 3.9 (non-adjacency).

**What remains:**
- (a) check Tao–Vu asymmetric BSG in general groups, including the polynomial dependence K^C, which matters because K = 2^{τm};
- (b) check that the normalisations in Lemma 3.3 and (vi) match;
- (c) Thm 5.1 / Lemma 4.10 / Prop 4.13 transfer (multifractal regularity of μ itself; no neighbours in Z₃);
- (d) write it out in full.

**Order of quantifiers:**
- τ (from ε) must be small relative to 1/m, so that the O(mτ/η)·m bad digits are ≤ δN.
- η = η(m) is non-effective. So choose m (= D) first, then τ and ε.
- This matches Shmerkin's order: D first, ε last.

## 5. Correction to §4 step 5, and the repaired bypass (INFERENCE, sketch; self-checked)

**Flaw found while reading Shmerkin's proof of Thm 2.1** (SOURCED text, §3.5):
- §4 step 5 assumed sets regular **digit by digit**, so that window laws are uniform on subtrees with integer branching per digit.
- Regularizing digit by digit loses a constant factor per digit (3^{−cN}), which is useless.
- Block regularity (blocks of D digits, Lemmas 3.6/3.7) costs about (log D)/D per digit. If done *before* the entropy step, this loss enters Δ, and the bad-block count Δ/η(D) ≤ δℓ would need log D ≲ δ·η(D). That fails, since η is non-effective and tiny.
- **So §4 step 5 is wrong as written.**

**Repaired order** (D first, then κ ≤ δη(D)/(3D), then τ = τ(κ) by BSG, then ε ≤ τ — Shmerkin's order):
1. Lemma 3.3 gives the level sets A₁, B₁. Lemma 3.4 passes to L² energy. Shmerkin's Thm 3.2 (BSG, exponential regime, any abelian group) gives A′ = A₁ ∩ (X+H) and B′ = B₁ ∩ H with |A′+B′| ≤ 2^{3κm}|A′|.
2. **Entropy step on the unregularized sets.** U_{A′}, U_{B′} satisfy Δ := H(U_{A′} ∗ U_{B′}) − H(U_{A′}) ≤ 3κm log 2.
   - Use aligned blocks [sD, (s+1)D) as windows; the chain rule is exact, so no offset averaging is needed. Step (I), with Carry.lean `window_add_congr`, gives Σ_s E_{a,b} f(p_{s,a}, q_{s,b}) ≤ Δ.
   - So the mass-weighted number of bad (block, a, b) is ≤ Δ/η(D) ≤ δℓ.
3. **Near-structure.** For a good (s, a, b) there is an i = i(a,b) with:
   - p_{s,a} (A′'s children of node a, uniform) ε′-close to K_i-invariant;
   - q_{s,b} ε′-close to one K_i-coset (B2–B3; ShiftChain.lean for the chain K_i).
4. **One split per block (median argument).**
   - Let i_a := min and i_b := max of i over the good pairs. Good pairs have i_a ≤ i(a,b) ≤ i_b, and K_i-invariance for a smaller i implies it for larger i (bigger group).
   - X = i_a and Y = i_b are independent with P(X > Y) ≤ β. Put i_s := the median of X. Then P(Y < i_s) ≤ 2β.
   - So at least half of A′'s nodes are near K_{i_s}-invariant, and all but a 2β fraction of B′'s nodes are near one K_{i_s}-coset.
5. **Prune and regularize afterwards.** These losses do not feed back into Δ.
   - Keep good nodes at each block: a factor ≥ 1/2 per block, i.e. 2^{−m/D}.
   - Prune B's children to the main coset: B then has **exactly** one value on digits [sD, sD+i_s). The factor is (1−ε′).
   - Prune A to nearly full cosets: each coarse prefix keeps ≥ (1−√ε′)·3^{D−i_s} fine completions. When D − i_s is small, √ε′ < 1/3 makes this exactly full.
   - Collapse B at the ≤ 2δℓ bad blocks (Lemma 3.7), at cost 3^{2δm}.
   - Re-regularize both sets (Lemmas 3.6/3.7), at cost (log D)/D per digit.
6. **Output:** split points n_s = sD + i_s such that **B has no branching on [sD, n_s)** and **A is almost fully branching on [n_s, (s+1)D)**.
   - This is Bourgain's Thm 3.1(b) structure with the coarse/fine order reversed. In Z₃, subgroups are the *fine* digits.
   - It holds for the pair (A, B) directly, so Lemma 3.9 is not needed.
   - With S := ∪_s [n_s, (s+1)D): log₃|B| ≤ |S| + O(δm) and log₃|A| ≥ |S| − O(√ε′ ℓ). With near-constancy of μ on A and ν on B, this gives (vi), as in the last paragraph of Shmerkin's §3.5.
   - Fixed-block form of (v), if Thm 5.1 needs it: coarse-grain to outer blocks D₂ = L·D, as in Cor 3.10.

**Status:** INFERENCE, sketch.
- It removes Bourgain's Thm 3.1 and Lemmas 3.8–3.9.
- It uses BSG (SOURCED, general groups), our Claim 2′ ingredients (PROVED paper; LEAN for the carry and chain lemmas), and Shmerkin's Lemmas 3.3, 3.4, 3.6, 3.7.
- Remaining checks:
  - the median step when (a, b) ↦ i(a,b) is not monotone (handled by taking i_a, i_b as above, but needs a careful write-up);
  - what Thm 5.1 and Prop 4.13 need — variable split points vs fixed blocks (queue item 4).

## 6. Thm 5.1 / Lemma 4.10 / Prop 4.13 / §6.4 transfer (SOURCED via agent + INFERENCE) — queue item 4

**SOURCED.**
- Q (§6.4): "the proof of Theorem 5.1 relies only on Corollary 4.8, Lemmas 4.9 and 4.10, and Proposition 4.13".
- Q (§4.3): Lemmas 4.9–4.12 "only use the concavity of T together with Corollary 4.8".
- In §6.4 there is no pleasant model: a single measure μ is used, with μ_I built from atoms of μ_{s+2}.
- Q (Prop 6.8): grouping by ratio, μ = Σ_{λ∈Λ_m} μ_{m,λ} ∗ S_λ μ with |Λ_m| ≤ O(m^{|I|}), then pigeonholing one λ* at sub-exponential cost.

**Z₃ status per ingredient (INFERENCE):**

| Ingredient | Z₃ |
|---|---|
| Cor 4.8 (uniformity) | trivial: there is one measure, and each u·μ + c has the same L^q norms at every scale (1b, LEAN) |
| Lemmas 4.9–4.12 | concavity of τ plus Cor 4.8: transfer verbatim |
| Prop 4.13 (i), (ii) | the mixture is handled component-wise, exactly as in Shmerkin. The per-atom rescaling J ↦ (3^n u_j)^{−1}(J − c_j) is an **exact bijection** D_{s+m}(B) → D_m, so μ(B) replaces μ(2I) with equality and no covering lemma is needed |
| Prop 6.8 grouping | grouping by s (the unit part of the ratio) is his grouping by λ. There are ≤ Ck values of s: sub-exponential |
| Countable alphabet | truncation; the tail must be ≤ 3^{−(τ(q)/q + ε)m} in ‖·‖_q ≤ ‖·‖_1. Choose C large so that the large-deviation rate I(C) beats it, as in B17 |
| Prop 6.7: distinct atoms with the same s | **LEAN** `offset_inj` (no exact coincidences) plus `separation` (distinct mod 3^{Rm} once R ≥ 1 + 2C log₃2) |
| Thm 2.1 (inverse theorem) | the **only** genuinely new argument: our bypass, §5 (sketch) |

**R2 net status:**
- Every ingredient of Shmerkin's L^q-dimension theorem transfers, exactly or routinely, **except** the Z/3^m inverse theorem.
- For that we have a repaired bypass sketch (§5): BSG, then the Claim 2′ entropy dichotomy, then a median split, then pruning.
- So **dim_q μ_θ = min(1, τ(q)/(q−1)) for all q > 1 is reduced to writing out and checking §5** (INFERENCE).

## 7. q < 1 side (queue item 9) — VERIFIED numerics, N ≤ 17, data `experiments/data/e93_*.txt`

**Prediction.** For q < 1 the superadditivity reverses: S_n ≤ (Σp^q)^n, i.e. D_n ≤ min(0, n g_raw(q)) — rigorous, with g_raw(q) = (q−1) log 3 + log Σp^q. The conjecture is lim D_n/n = min(0, g_raw), i.e. again dim_q = min(1, τ/(q−1)).
- For θ < θ₁ there is a q₀ ∈ (0,1) with dim_q = 1 for q ≤ q₀ (q₀ = 0.396 at θ = 0.2, 0.632 at θ = 0.3), because Σp^q → ∞ as q → 0⁺ (infinite alphabet).
- For θ > θ₁, dim_q = 1 for all q < 1.

**Data.**
- θ = 0.2: d_17 vs prediction is −0.0435 vs −0.0429 at q = 0.9, −0.0772 vs −0.0753 at 0.8, and −0.1096 vs −0.0941 at 0.6. At q = 0.2 it is −0.054 vs 0.
- θ = 0.3: the same pattern.
- θ = ½: all q < 1 give d_17 ≈ −0.001, heading to 0.
- The increments approach the predictions from below, monotonically. They are slowest near q₀ (the phase transition) and at small q. No disagreement.

## 8. Crossover near θ₁ (queue item 11) — VERIFIED numerics + INFERENCE

Data: `experiments/data/e95_cross_t040.txt`, `e95_cross_t041.txt` (N = 17); θ = 0.42, 0.45, 0.5 from e90.

**Decay exponents.** β_n is the local exponent of d_n(q = 1.1) ~ n^{−β_n}.

| θ | H − log 3 | n* := σ²/(H−log 3)² | β_n, n = 9 → 17 |
|---|---|---|---|
| 0.40 | 0.023 | ≈ 1750 | 0.56 → 0.51 (falling) |
| 0.41 | 0.049 | ≈ 400 | 0.61 → 0.59 (flat) |
| 0.42 | 0.074 | ≈ 170 | 0.67 → 0.68 (flat) |
| 0.45 | 0.153 | ≈ 41 | 0.88 → 1.02 (rising) |
| 0.50 | 0.288 | ≈ 12 | 1.36 → 1.87 (rising fast) |

Here σ² = Var(−log p_a) = (log θ)² θ/(1−θ)².

**Caveat.** At θ = 0.40, q = 1.1 already lies above q* (g = 0.0020 > 0). So there d_n tends to 0.0020, not 0. But d_17 = 0.0093 is still far from that limit.

**Reading (INFERENCE):**
- d_n(q)/(q−1) ≈ the entropy-increment deficit log 3 − (H_n − H_{n−1}). The q = 1.05 and 1.1 values agree to within 10%.
- Near θ₁ this deficit decays like A/√n, with A ≈ 0.36σ fairly stable over n ≤ 17. At θ = 0.40, d·√n gives 0.39, 0.37, 0.35.
- The CLT picture fits this: the information I_n fluctuates on the scale σ√n, while the excess over n log 3 is n(H − log 3). The per-scale overflow therefore stays visible until n ≳ n*, and the √n law should give way to fast decay only after that.
- n* is about 12 at θ = ½, 41 at 0.45, 170 at 0.42 and 1750 at 0.40. The β trends switch over in that order: rising fast, rising, flat, falling.
- A naive Gaussian-truncation model (Γ_n = E min(I_n, n log 3), with I_n Gaussian) gets the √n shape when z = (H−log 3)√n/σ ≪ 1, but it is off by a factor of 2.3.
- That model fails for z ≳ 1, where it even predicts increments above log 3. It is a global model, not a per-cell one, so it is only a heuristic.

**Consequence (INFERENCE):** "θ = 0.42 unresolved" is now explained. At N = 17 ≪ n*, numerics cannot test the L^q conjecture for θ ∈ (θ₁, ≈ 0.44): every quantity there is still in the pre-asymptotic √n regime. This is a limit on falsifiability, not evidence either way.

## 9. The L² route to absolute continuity (queue item 12)

### 9.1 What dim_q = 1 does and does not give

- dim_q μ = 1 for q > 1 only gives D_n = o(n), not a bounded D_n, so it does not give an L^q density. For example, θ = ½ has dim₂ = 1 but D_n ~ log n (§9.3).
- Shmerkin's a.c. results (Annals 2019, §9) use a convolution factorization μ = ν₁ ∗ ν₂, with one factor of full L^q-dimension and the other with power Fourier decay.
- μ_θ has no such factorization. Y = Σ 3^i 2^{−S_i} is a sum of block pieces multiplied by the random unit 2^{−S_{kb}}, which couples the blocks. The Kittle agent finds the same gap (ac_tao_route.md, Kittle section).
- **Missing ingredient (M1):** a "random-rotation convolution" version of Shmerkin §9.

### 9.2 Plancherel criterion (PROVED, trivial)

3^N‖μ_N‖₂² = Σ_{ξ mod 3^N} |μ̂(ξ)|² = 1 + Σ_{n≤N} E_n, where E_n is the energy on the 2·3^{n−1} characters of conductor 3^n.

- So μ ∈ L² ⟺ Σ E_n < ∞.
- If the maximum on shell n decays like e^{−cn} with c > (log 3)/2 ≈ 0.549, this holds.
- The max criterion is far from necessary. At θ = 0.7 the e92 max rate is only c ≈ 0.36, yet the L² norm converges (e94: d_n halves per level). There the *average* character decays like ((1−θ)/(1+θ))^{n/2}, a rate of 0.87.

### 9.3 Exact L² recursion (PROVED, paper; VERIFIED e97 to 1e−9)

Let Q_n = 3^n Σ_x μ_n(x)². Write Y = φ_a(Z) and Y′ = φ_{a′}(Z′). By the ball identity, when a = a′ we have Y ≡ Y′ mod 3^n ⟺ Z ≡ Z′ mod 3^{n−1}. Hence

  **Q_n = A₂ Q_{n−1} + R_n**, with A₂ = 3Σp_a² = 3(1−θ)/(1+θ),

  R_n = 3^n Σ_{a≠a′, a≡a′ (2)} p_a p_{a′} P(Z ≡ uZ′ + (u−1)/3 mod 3^{n−1}), where u = 2^{a−a′}.

Pairs with a − a′ odd never collide, since 2 ≡ −1 mod 3. Script: `experiments/e97_l2_recursion.py`.

- **For θ > ½ (A₂ < 1):** μ has an L² density ⟺ sup_n R_n < ∞, because Q_n = Σ_k A₂^{n−k} R_k + A₂^n with R_k ≥ 0.
  - When R converges faster than A₂^n, the approach to the limit is geometric at rate A₂. VERIFIED (e96, N = 15): the ratio d_n/d_{n−1} at q = 2 tends to A₂. At θ = 0.6 it is 0.7473 vs 0.75; at 0.7, 0.5245 vs 0.5294; at 0.8, ≈ 0.33 vs 0.3333.
  - At θ = 0.7 the limit R_∞ = 0.8202 gives Q_∞ = R_∞/(1−A₂) = 1.743, which matches e^{D_∞} = 1.7429.
  - For q = 3 and 4 at θ = 0.6 the rate is slower than A₂ (0.781 and 0.835). This is unexplained: possibly multi-point near-diagonal terms.
- **At θ = ½ (A₂ = 1):** Q_n = Q_{n−1} + R_n with R_n → 0.466 (e97, n ≤ 9). So Q_n grows linearly and **μ_{1/2} has no L² density**. This explains the "+0.47 per level" of §2 exactly.
  - **Superseded by §9.5:** Q_n → ∞ at θ = ½ is now PROVED. *Linear* growth (≈ 0.466n) remains numerics only.
  - Tao-type a.c. at θ = ½, if true, would therefore come with a density outside L², with log-divergent energy (INFERENCE).
- **For θ < ½:** Q_n ≥ A₂^n → ∞, consistent with (L).

### 9.4 Pair transfer operator and a rigorous dim₂ certificate (PROVED reduction; VERIFIED float64)

Let K_m(α, β) = 3^m P(Z − αZ′ ≡ β mod 3^m) for α ∈ Z₃^× and β ∈ Z₃. The same division-by-3 argument gives a closed positive recursion K_m = 𝓛K_{m−1}, K_0 ≡ 1, with

  (𝓛K)(α,β) = 3 Σ_{b,b′} p_b p_{b′} 1[3 | β − 2^{−b} + α2^{−b′}] · K(α2^{b−b′}, 2^b(β − 2^{−b} + α2^{−b′})/3),

and Q_m = K_m(1, 0).

- (1, 0) is a fixed point of every diagonal branch b = b′, with local weight A₂.
- The dual 𝓛* is a Markov operator: every branch is full, and the weights /3 sum to 1. So Haar measure is 𝓛*-invariant.

**Certificate.**
- Suppose h > 0 depends only on (α, β) mod 3^j and 𝓛h ≤ ρh pointwise. This is a finite check: 𝓛h(y) depends only on y mod 3^{j+1}, and the letters group *exactly* by b mod 2·3^j, so the infinite alphabet needs no truncation.
- Then K_m ≤ ρ^m h / min h, hence **dim₂ μ_θ ≥ 1 − log ρ / log 3**.
- Script: `experiments/e98_supersol.py`. It runs the monotone iteration h ← max(1, max_children 𝓛h), then ρ̂ = max over cells of (max_children 𝓛h)/h.

At j = 3, with 250 iterations, each run taking seconds:

| θ | ρ̂ (j = 3) | dim₂ ≥ (certificate) | dim₂ ≥ from (U), N = 17 | conjectured dim₂ |
|---|---|---|---|---|
| 0.4 | 1.33359 | 0.7380 | — | 0.7712 (= rigorous upper bound from (L)) |
| 0.5 | 1.10199 | 0.9116 | ≈ 0.88 | 1 |
| 0.6 | 1.02041 | 0.9816 | ≈ 0.95 | 1 |
| 0.8 | 1.000189 | **0.99983** | 0.976 | 1 |

At j = 2, θ = 0.8 gives ρ̂ = 1.0018, so ρ_j − 1 shrinks about 10× per digit there.

**Status:**
- The certificate is a proof modulo float64 rounding. It is not interval arithmetic yet, but the margins are about 10⁶× the rounding error.
- It already beats brute force at N = 17.
- **Limit:** ρ_j ≥ 1 for every j. Haar invariance of 𝓛* gives ∫ max_child 𝓛h ≥ ∫ 𝓛h = ∫ h. So a finite-digit *positive* certificate can never prove a bounded L² density. That needs cancellation, i.e. a spectral gap.
- **Open theory question:** does ρ_j → 1 for θ > ½, and ρ_j → A₂ for θ < ½? Either would prove the L^q conjecture at q = 2 (dim₂ = min(1, τ(2))) for that range.
- **Try to break it:** at θ = 0.4 the certificate (0.738) sits below the rigorous upper bound 0.771. So it does not contradict (L). This is a sanity check that passed.

### 9.4b When does ρ_j → 1? (queue item 23)

**Lemma (PROVED, paper, short).** Suppose h* is a bounded, continuous function on Z₃^× × Z₃ with h* ≥ c > 0 and 𝓛h* ≤ h*. Let ω_j be its oscillation on depth-j cells and W_max = 3 max P(a ≡ a′ mod 2) = 3(1+θ²)/(1+θ)². Then

  ρ_j ≤ 1 + W_max ω_j / c.

*Proof.* Let h̄ be the cell-sup of h* at depth j. For a child y of a cell C, 𝓛h̄(y) ≤ 𝓛h*(y) + ω_j W(y) ≤ h*(y) + ω_j W_max ≤ h̄(C)(1 + ω_j W_max / c). ∎

**Corollary.** If the pair densities K_m converge *uniformly*, then h* := sup_m K_m qualifies (it is continuous and ≥ K_0 = 1), so ρ_j → 1. In the other direction, ρ_j → 1 gives dim₂ = 1. So

  {K_m → K_∞ uniformly} ⟹ {ρ_j → 1} ⟹ {dim₂ μ_θ = 1}.

- The first condition implies an L² density, since Q_m = K_m(1,0) is bounded.
- So ρ_j → 1 sits between "L² density with continuous pair density" and "dim₂ = 1".
- For θ < ½, ρ_j ≥ A₂ > 1 for every j, because K_m(1,0) ≥ A₂^m.

**Numerics (VERIFIED float64; data from `bin/e101b_supersol.exe`, j = 2, 3; j = 4 from e101).**

| θ | ρ₂ − 1 | ρ₃ − 1 | ρ₄ − 1 | per-digit factor | 1/A₂² |
|---|---|---|---|---|---|
| 0.5 | 0.1606 | 0.1020 | 0.0774 | 1.57, then 1.32 (slowing) | 1 |
| 0.6 | 0.0542 | 0.0204 | 0.00819 | 2.66, then 2.49 | 1.78 |
| 0.7 | 0.01282 | 0.00288 | — | 4.45 | 3.57 |
| 0.8 | 1.814e−3 | 1.890e−4 | 2.04e−5 | 9.6, then 9.26 | 9.00 |
| 0.9 | 7.85e−5 | 1.86e−6 | — | 42.3 | 40.1 |

**Conjecture (INFERENCE from 5 θ-values, at most 3 depths each):** for θ > ½, ρ_j − 1 ≍ A₂^{2j}.
- This would mean the pair density's oscillation on depth-j cells decays like A₂^{2j}, i.e. Hölder exponent 2 log(1/A₂)/log 3 in the 3-adic metric. Why the exponent is squared is not understood.
- It would give rigorous dim₂ ≥ 1 − O(A₂^{2j}) from a depth-j certificate.

**Falsification test, recorded before the result:** at θ = 0.6, j = 4 the prediction is ρ₄ − 1 ∈ [0.0077, 0.0115]. The low end assumes the factor stays at 2.66; the high end assumes it is already 1/A₂² = 1.78.

**Result:** ρ₄ − 1 = 0.00819, inside the interval, so the test **passed**. The interval was wide, so this is weak support.

**j = 4 results (e101, 40 normalized iterations; the best ρ̂ was still improving at the last iteration, so these are conservative):**
- θ = 0.8: ρ̂ = 1.0000204, **dim₂ ≥ 0.9999814**.
- θ = 0.6: 1.0081883, dim₂ ≥ 0.99258.
- θ = 0.5: 1.0773893, dim₂ ≥ 0.93215. The factor is slowing, consistent with ρ_j → 1 sub-geometrically at θ = ½. There dim₂ = 1 is conjectured but there is no L² density (§9.5).
- θ = 0.4: 1.3235734, so dim₂ ≥ 0.74483, against the rigorous upper bound 0.77124. ρ_j decreases 1.3336 → 1.3236 toward A₂ = 1.2857, as the conjecture predicts.

**Heuristic tension (unexplained):** the shell energies decay like A₂^n (§9.3). That suggests oscillation ~A₂^j near the diagonal point, i.e. ρ_j − 1 ~ A₂^j, not A₂^{2j}. The certificate's worst cell may not sit at the diagonal.

### 9.5 Endpoint theorem: no L^q density at or beyond q* (PROVED, paper; queue item 21)

**Theorem.** Let q > 1 and A_q := 3^{q−1} Σ_a p_a^q (so A_q = e^{g_raw(q)}). If A_q ≥ 1, then μ_θ has no density in L^q(Haar).

- log A_q is convex in q with log A_1 = 0, so A_q ≥ 1 ⟺ q ≥ q*(θ). Conventions: q* = ∞ when A_q < 1 for all q > 1, which happens for θ ≥ 2/3 since p_max = 1−θ ≤ 1/3; and q* = 1 when H ≤ log 3 (audit fix).
- In particular **μ_{1/2} has no L² density** (A₂ = 3(1−θ)/(1+θ) = 1 at θ = ½), and μ_θ ∉ L^{q*(θ)} at the endpoint itself.

**Proof.**
1. **Notation.** Let f_n be the scale-n density of μ (so f_n = 3^n μ(cell)) and f_{a,n} the scale-n density of (φ_a)_*μ.
   - Linearity gives f_n = Σ_a p_a f_{a,n}.
   - The ball identity φ_a(B_{n−1}(y)) = B_n(φ_a y) gives f_{a,n} = 3·f_{n−1}∘φ_a^{−1} on the ball φ_a(Z₃), of Haar measure 1/3, and 0 elsewhere.
   - Hence ∫ f_{a,n}^q = 3^{q−1} ∫ f_{n−1}^q.
2. **The recursion.** With Q_n := ∫ f_n^q, this gives

   Q_n = A_q Q_{n−1} + E_n,  E_n := ∫ [(Σ_a p_a f_{a,n})^q − Σ_a (p_a f_{a,n})^q] ≥ 0,

   by superadditivity of x^q for real q > 1 (x^q is convex with 0^q = 0; countable sums follow as a limit of finite ones). LEAN `add_pow_ge` covers integer q only.
3. **The case A_q > 1.** Then Q_n ≥ A_q^n → ∞, so there is no L^q density.
4. **The case A_q = 1.** Suppose μ = f·Haar with f ∈ L^q.
   - f_n = E[f | level n], so Q_n ↑ and Q_n ≤ ‖f‖_q^q by conditional Jensen. Therefore Σ_n E_n < ∞, so E_n → 0.
   - F_a := 3 f∘φ_a^{−1}·1_{φ_a(Z₃)} ∈ L^q is the density of (φ_a)_*μ, and f_{a,n} = E[F_a | level n] → F_a a.e. (martingale convergence).
5. **Disjoint supports.** Fix a finite set of letters A and put G_n := (Σ_{a∈A} p_a f_{a,n})^q − Σ_{a∈A} (p_a f_{a,n})^q.
   - Then 0 ≤ G_n ≤ the integrand of E_n pointwise, since (X+Y)^q ≥ X^q + Y^q and Y^q ≥ Σ_{a∉A} (p_a f_{a,n})^q.
   - Fatou gives ∫ G_∞ ≤ lim inf E_n = 0, so G_∞ = 0 a.e.
   - The equality case of strict superadditivity (q > 1) says at most one p_a F_a(y) is nonzero. Hence F_a F_{a′} = 0 a.e. for all a ≠ a′.
6. **Contradiction.** For every odd a, φ_a(Z₃) = 2^{−a}(1+3Z₃) = 2 + 3Z₃, one fixed ball of Haar measure 1/3.
   - The sets {F_a > 0} = φ_a({f > 0}) are pairwise a.e.-disjoint subsets of that ball.
   - Each has Haar measure Haar({f > 0})/3, since φ_a scales Haar by |3|₃ = 1/3.
   - There are infinitely many odd a (all p_a > 0), so Haar({f > 0}) = 0. This contradicts ∫ f = 1. ∎

**Remarks:**
- **What the proof uses.** The supports {F_a > 0} are a.e.-disjoint across *all* a, since different parity classes land in different balls. So m = k·m/3 with m = Haar({f > 0}), which forces m = 0 for any alphabet of size k ≠ 3 (e.g. ours, which is infinite). Exactly three letters is the only consistent case, like a self-similar tiling (audit fix). For the Bernoulli-convolution analogue at the endpoint λ = ½ the images are disjoint and the density *is* in L², so the infinitely-many-maps-per-ball structure is essential.
- **Consistency with numerics.** At θ = ½ the theorem matches Q_n ≈ 0.466n (§9.3) and the dim₂ certificate (0.9116 < 1 is not contradicted, since dim₂ = 1 is still conjectured there).
- **Consequence for (A).** Tao's Prop 1.14 gives μ_{1/2} ≪ Haar (LOG.md, "Tao's Prop 1.14 already implies μ ≪ Haar at θ = ½"; SOURCED + PROVED short). Combined with this theorem, **the density of μ_{1/2} is in L¹ but not in L²**, and the energy diverges like 0.466n (numerics). More generally, an L^q density for θ ∈ (θ₁, 1) can only exist for q < q*(θ). The conjecture says it does: "dim_q = 1 for q < q*" is the dimension-level shadow of that.
- **Try to break it.** For θ > ½ and q = 2 we have A₂ < 1, the theorem says nothing, and the numerics show a bounded L² norm. For θ = 0.7 and q = 3 we have A₃ = 9Σp³ = 0.37 < 1, and the norm is again bounded numerically. No conflict found.

## 10. Multifractal spectrum (queue item 8) — VERIFIED numerics, low information

Script: `experiments/e99_multifractal.py`. Exact law mod 3^14 for θ = 0.2, 0.3, 0.5.

- **μ-typical α.** Mean α is 0.525 at θ = 0.2, 0.709 at 0.3 and 0.927 at 0.5. The limits should be 0.569, 0.794 and 1, i.e. min(1, H/log 3). This is the known slow entropy convergence (the H_m excess of exact_dim_3adic.md).
- **Left tail (α < typical).** The count spectrum f_N(α) is close to the Legendre transform of the conjectured τ_μ: 0.167 vs 0.180 at θ = 0.2, α = 0.275.
  - At θ = ½, f_N lies slightly *above* the asymptotic curve: 0.475 vs 0.404 at α = 0.725.
  - That is allowed. The rigorous Chebyshev bound uses the finite-n τ_n(q) < τ_∞(q), because D_n/n > g.
- **Lattice artefact.** At θ = 0.2 and 0.3, bins alternate in height. Cell masses sit near the lattice ∏(1−θ)θ^{a−1}, with spacing log(1/θ)/(N log 3) ≈ 0.105 > bin width 0.05.
- **Right tail (α > 1, the saturated part).** Not visible at N = 14.
- **Verdict:** no contradiction. The test is not independent of the L^q increments (§2): τ is the Legendre dual of the spectrum, so this adds little.

## 11. Universality in the rotation generator (queue item 10, overlap control 2) — VERIFIED numerics

**Setup.**
- New e90 mode `geomg p θ N g`: φ_a(y) = g^{−a}(3y+1) with the same geometric weights.
- It uses a cycle recurrence in discrete-log coordinates. For g = 2 it reproduces `geom` to 10 digits.
- **The conjecture predicts the same dim_q for every unit g:** only the weights enter τ, and there are no exact word coincidences.
- Data: `experiments/data/e100_gen_*.txt`, N = 14.

**θ = 0.3** (singular regime, predicted g(2) = 0.479501, g(3) = 1.154568). Excess d_n − g at q = 2:

| g | n = 6 | n = 10 | n = 14 | decay per level |
|---|---|---|---|---|
| **2 (Collatz)** | 0.0303 | 0.0190 | **0.0123** | ≈ 0.90 |
| 8 = 2³ | 0.0123 | 0.0022 | 0.0004 | ≈ 0.7 |
| 5 (another generator of Z₃^×) | 0.0057 | 0.0011 | 0.0003 | ≈ 0.7 |
| 7, 4, −2, 1/2 | ≤ 0.007 | ≤ 0.0008 | ≤ 0.0002 | ≈ 0.6–0.7 |
| 10 = 1+9, 28 = 1+27 | coarse-scale lag (rotations ≡ 1 mod 3^k) | | → g | |

- At q = 3 every g ≠ 2 gives d_14 = 1.15457–1.15470, i.e. g to about 1e−4. Gen 2 gives 1.1714.
- **θ = 0.5, above q*:** at q = 4 the n = 14 excess is 0.043 for gen 2, against 0.007 for gen 5 and 0.008 for gen 1/2.
- **θ = 0.7:** all generators give L² increments → 0, at rate ≈ A₂.

**Reading:**
- **Universality: consistent (VERIFIED, N = 14).** Every generator converges toward the same g.
- **The Collatz generator 2 is uniquely slow**, everywhere we looked.
- Hypotheses tried and **falsified**:
  - (i) archimedean height of the Collatz numerators: −2 and 1/2 have the same height but are fast;
  - (ii) the mod-3 sign structure: 5, 8 and 1/2 share 2 ≡ −1 mod 3 and are fast;
  - (iii) "3y*+1 is a power of g at the fixed point of φ₁": gen 4 has this (y* = 1) and is fast.
- **Open (queue item 24):** decompose the off-diagonal collision term R_n (§9.3) by letter pairs (a, a′) for gen 2 vs gen 5, to locate the excess.
- **Relevance:** the excess decays (≈ 0.9 per level at θ = 0.3), so this is a finite-N effect, not a counterexample. But it is a Collatz-specific arithmetic feature of μ_θ, and it is worth understanding.

### 9.4c Exact certificates (queue item 18) — rigorous

- **Exact rational arithmetic.** `experiments/e103_exact_cert.py` checks 𝓛h ≤ ρh in exact arithmetic: big integers, with the exact residue-class letter weights. It takes h from the C iteration; any positive h is admissible.
  - **dim₂ μ_{4/5} ≥ 0.999827963** (j = 3), and ≥ 0.998349969 (j = 2).
  - **dim₂ μ_{3/5} ≥ 0.981611562** (j = 3).
  - The exact ρ agrees with the float64 ρ̂ to 12 digits.
- **Code validation (e104, VERIFIED).** The same transition rule, iterated without the max from K_0 = 1, reproduces Q_m from the e90 law at θ = 0.7: 1.67383988, 1.71367188, 1.72972750 for m = 2..4, the e97 values to 7 digits. The β-average of K_m is exactly 1, i.e. Haar-invariant.
- **Status:** these dim₂ lower bounds are **PROVED** (computer-assisted: exact arithmetic plus a reduction proved on paper). The j = 4 values in §9.4b rest on float64 with positive sums only, so a relative error below 1e−11; that is rigorous in principle, but there is no exact rerun.

## 12. 3-adic detail sequence (queue item 20) — VERIFIED numerics + a trivial bound

The detail is s_n := ‖μ ∗ (m_n − m_{n−1})‖₁ = ‖f_n − f_{n−1}‖₁, and Σ s_n < ∞ ⟹ μ ≪ Haar (Kittle-type criterion, exact in Z₃).

**Bound (PROVED, trivial).** Martingale differences are orthogonal and ‖·‖₁ ≤ ‖·‖₂ on a probability space, so s_n ≤ ‖f_n − f_{n−1}‖₂ = √(Q_n − Q_{n−1}).

**Data:** `experiments/e105_detail.py`, exact law mod 3^14.

| θ | s_14 | last ratio s_n/s_{n−1} | √A₂ | reading |
|---|---|---|---|---|
| 0.2 | 0.910 | 0.9989 | — | s_n → const > 0 (singular, consistent) |
| 0.3 | 0.645 | 0.9933 | — | → const (singular) |
| 0.42 | 0.302 | 0.9666 (rising) | — | unresolved (pre-asymptotic, cf. §8) |
| 0.5 | 0.130 | 0.926 (rising) | 1 | s_n·n ≈ 1.6–1.8, i.e. s_n ~ 1.8/n and Σ s_n diverges logarithmically |
| 0.6 | 0.0256 | 0.8423 (rising) | 0.866 | approaching √A₂ |
| 0.7 | 0.0021 | 0.7201 | 0.7276 | ≈ √A₂ |
| 0.8 | 4e−5 | 0.5730 | 0.5774 | ≈ √A₂ |

**Reading (INFERENCE):**
- For θ > ½ the detail decays at the L² rate √A₂: the Cauchy–Schwarz bound is tight in rate. So the detail route gives nothing beyond L² here.
- At θ = ½, μ is a.c. (Tao), but s_n ~ 1/n is *not* summable. This fits "L¹ but not L²" (§9.5).
- For the a.c. question at θ ∈ (θ₁, ½], neither Σ s_n nor L² can work. A proof there must control ‖f_n − f_m‖₁ without summing increments, which is how Tao's Prop 1.14 works.

## 13. q = 3, 4 rate anomaly at θ = 0.6 (queue item 22) — INFERENCE, not decisive

**Hypothesis.** For integer q, the correction ∫f_n^q − ∫f^q is controlled by the multiscale regularity of f^{q−1}, not of f. Its rate should then be the shell-energy decay of f^{q−1}.

**Test.** `experiments/e106_power_shells.py` computes the shell energies of g = d^p, with d the density mod 3^14.

| | g = d | g = d² | g = d³ |
|---|---|---|---|
| θ = 0.7, ratios at k = 11 | 0.518 | 0.522 | 0.527 |
| θ = 0.6, ratios at k = 11 | 0.745 | 0.869, still falling | 1.10, still falling |

- At θ = 0.7 all three → A₂ = 0.529. This matches the observed q = 3, 4 increment rates there (0.5246, 0.5250).
- At θ = 0.6 the d² and d³ ratios are pre-asymptotic at k ≤ 11. They are compatible with limits 0.781 and 0.835, but do not confirm them.

**Status:** the hypothesis is consistent, not decisive. To decide it, rerun at N = 17 with k ≤ 14 (memory ~0.5 GB).

### 11.1 Where the generator-2 excess comes from (queue item 24) — VERIFIED decomposition + INFERENCE

**Data.** `experiments/e102_pair_decomp.py`, exact law mod 3^9, θ = 0.3. The recursion check Q_n − A₂Q_{n−1} − R_n holds to ≤ 3e−6.

| n | R_n, gen 2 | (1,3)+(3,1) share, gen 2 | R_n, gen 5 | (1,3)+(3,1) share, gen 5 |
|---|---|---|---|---|
| 3 | 0.243 | 0.214 | 0.172 | 0.133 |
| 6 | 0.776 | 0.702 | 0.135 | 0.097 |
| 9 | **2.475** | **2.249** | 0.173 | 0.131 |

- For gen 2, R_n grows about 1.47× per level, roughly ∝ Q_{n−1} (A₂ = 1.615 at θ = 0.3). The share coming from pairs with a − a′ = ±2 is above 90%: (1,3), then (2,4), then (3,5).
- For gen 5, R_n stays bounded at ≈ 0.17.
- Equivalently, the pair density K_8 at the (1,3) relation is 8.5 for gen 2 against Q_8 = 71.5, a ratio of 0.12. For gen 5 the ratio is 0.008.

**Mechanism (PROVED identity + INFERENCE).**
- The exact Syracuse identity is **φ_{a+2}(4y+1) = φ_a(y)**: x and 4x+1 have the same Syracuse successor. So a collision between letters a and a+2 happens exactly when Z′ ≡ 4Z+1, and its weight is the pair density of (Z, Z′) along the relation Z′ = 4Z+1.
- Every generator has the analogous identity, φ_{a+2}(g²y + (g²−1)/3) = φ_a(y); for g = 5 the relation is Z′ = 25Z+8.
- So the difference is **how much the stationary measure loads that relation**: the density of Z′ − 4Z at 1 is ≈ 12% of the diagonal density for g = 2, and ≈ 1% for g = 5.
- **Open:** why μ_{g=2} correlates so strongly with its image under y ↦ 4y+1. No exact identity of compositions can force it: a short search, k ≤ 2, finds none, consistent with LEAN offset_inj.
- **Next:** follow the orbit of the state (α, β) = (1/4, −1/4) under the pair dynamics (§9.4) and look for near-returns to the diagonal (1, 0) along high-weight branches.

**Relevance.** This is a genuinely Collatz-specific (2-and-3) arithmetic feature of μ_θ: the classic x ~ 4x+1 equivalence of the 3x+1 map shows up as near-overlaps of the IFS. It slows convergence, but it does not change the dimension asymptotics (§11).

### 11.2 The competing mode (queue item 25) — VERIFIED exploration + INFERENCE

**Method.** `experiments/e107_pair_orbit.py` follows exact rationals under the pair dynamics (letters ≤ 7, pruning at weight 1e−7, at most 4000 states). It starts from the relation state of §11.1: (1/4, −1/4) for g = 2 and (1/25, −8/25) for g = 5. The total admissible path weight after k steps is K_k(start), since K_k = 𝓛^k 1.

| k | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| g = 2: K_k(1/4, −1/4) | 0.532 | 0.809 | 1.208 | 1.792 | **2.650** (×1.48 per step) |
| g = 5: K_k(1/25, −8/25) | 0.532 | 0.502 | 0.340 | 0.411 | 0.364 (bounded) |

- **No near-returns to the diagonal (1, 0).** All closeness depths are ≤ 2 for g = 2, with weight below 3e−4.
- Instead, the g = 2 orbit stays inside a family of **low-height rational relations** Z′ = 2^k Z + c with small c: (1/2, −1/2), (1/8, −5/8), (1/64, −117/64), …. Admissibility mod 3 is frequent there, so the local weight is supercritical.
- For g = 5 the numerators blow up immediately (e.g. −4692708/15625), and the states behave generically.

**Quantitative match (INFERENCE).**
- A second exponential mode with rate r ≈ 1.475 (the last three step ratios are 1.493, 1.483, 1.479) competes with the diagonal mode A₂ = 1.615 at θ = 0.3.
- That predicts the L² increment excess decays like (r/A₂)^n ≈ 0.913^n.
- **Observed for g = 2: 0.888 → 0.898 per level (n = 6..14). For g = 5: ≈ 0.7.**
- So the Collatz slowdown is explained, to about 2%, by a *subdominant mode* of the pair operator, carried by low-height 2-power relations between Z and Z′. It is subdominant (r < A₂), so the dimension is unchanged, as observed in §11.

**Refined mechanism: the relation offsets follow a 3x+1-type map (INFERENCE; the algebra is exact).**
- Write a relation state as Z′ = 2^k Z + c, i.e. (α, β) = (2^{−k}, −c·2^{−k}).
- A branch (b, b′) is admissible iff 3 ∣ 2^{b′}c + 2^{k′} − 1, and it sends (k, c) to

  k′ = k − b + b′,  **c′ = (2^{b′} c + 2^{k′} − 1)/3**.

- On the offset c this is a Syracuse-like map (multiply by 2^{b′}, add, divide by 3). Heights shrink by about 2^{b′}/3 per step. On average that is a contraction when E[b′] log 2 < log 3, i.e. **θ < θ_dyn = 1 − 1/log₂3**, the archimedean drift threshold of Tao §6 again. Admissibility mod 3 is easy because 2 ≡ −1: (−1)^{b′}c + (−1)^{k′} − 1 ≡ 0 can be met by a choice of parities.
- **Why the other generators are fast.** Each one lacks one of the two ingredients:
  - g = −2 and g = 4 (≡ 1 mod 3) need 3 ∣ c, a rare condition that kills the weight;
  - g = 5 and g = 8 have c′ ≈ g^{b′}c/3, which grows;
  - g = 1/2: the division by 3 acts on numerators while the denominators grow like 2^{b′}, so the height grows.

  So among the tested generators only g = 2 has a *contracting integer* relation dynamics with frequent admissibility. This is consistent with every row of §11, but it is post hoc.
- **Testable predictions (item 29):**
  - (i) the mode is strongest for θ well below θ_dyn: r/A₂ should be closer to 1 at θ = 0.2 than at 0.3;
  - (ii) it weakens above θ_dyn but persists, because of fluctuations, which fits the slower but present excess at θ = ½;
  - (iii) a generator with both ingredients would be slow. None exists among the small integers other than 2: |g| < 3 together with g ≡ 2 mod 3 forces g = 2, and −1 has finite order.

**Sharpened criterion (PROVED lemma + exact reformulation).**
- **Lemma.** K_m(α, β) ≤ Q_m for every (α, β). By Cauchy–Schwarz, P(Z − αZ′ ≡ β mod 3^m) = Σ_x μ_m(x) μ_m(α^{−1}(x − β)) ≤ Σ_x μ_m(x)², since x ↦ α^{−1}(x − β) permutes the cells. So no relation mode can grow faster than Q_m itself.
- **Consequence.** Let γ := lim Q_m^{1/m} (it exists by subadditivity, §0). Then dim₂ = 1 − log γ / log 3. From Q_m = A₂Q_{m−1} + R_m, with R_m = 3 Σ_{pairs} p_a p_{a′} K_{m−1}(y_{aa′}),

  **the q = 2 conjecture (γ = max(1, A₂)) for θ < ½ ⟺ Σ_{pairs} p_a p_{a′} K_{m−1}(y_{aa′}) / Q_{m−1} → 0**, i.e. every off-diagonal relation state is asymptotically negligible against the diagonal.

  If some relation family had K_m(y)/Q_m ↛ 0, then γ > A₂, and the weights-only conjecture would be **false** for that generator.
- **g = 2 data, θ = 0.3** (e102): the (1,3)+(3,1) share of R_n divided by Q_{n−1} is 0.0325 at n = 3, 0.0254 at n = 5, 0.0157 at n = 9. It is decreasing, consistent with (r/A₂)^n ≈ 0.913^n. So the conjecture survives at θ = 0.3 so far. Item 29 runs the same test across θ.

**Falsification angle (recorded as SPECULATION).** If the Collatz relation family ever had r ≥ A₂ for some θ < ½, or r ≥ 1 for some θ > ½, then dim₂, or L²-boundedness, would *differ* from the weights-only conjecture for g = 2. The numerics at θ = 0.6, 0.7 (bounded L² norms) already rule out r ≥ 1 there. Queued as item 29: map r(θ) against A₂(θ).

### 9.4d Falsification test of ρ_j − 1 ≍ A₂^{2j} (queue item 26)

Predictions were recorded in QUEUE.md before the runs (e101, j = 4, 40 iterations).

| θ | ρ₃ − 1 | ρ₄ − 1 | prediction | factor j = 3→4 | earlier factor j = 2→3 | 1/A₂² | verdict |
|---|---|---|---|---|---|---|---|
| 0.7 | 2.881e−3 | **6.665e−4** | [6.5e−4, 8.1e−4] | 4.32 | 4.45 | 3.57 | **pass** |
| 0.9 | 1.857e−6 | **5.5e−8** | ≈ 4.6e−8 | 33.8 | 42.3 | 40.1 | **partial miss** (20% off; the factor fell) |

- Rigorous (float64, positive sums): **dim₂ μ_{0.7} ≥ 0.99939** and **dim₂ μ_{0.9} ≥ 1 − 5.0e−8**.
- **Reading (INFERENCE).** The per-digit factors are not converging cleanly to 1/A₂².
  - At θ = 0.7 they drift down toward it (4.45 → 4.32 vs 3.57). At θ = 0.6 they also drift down (2.66 → 2.49 vs 1.78). At θ = 0.8 they are close (9.6 → 9.26 vs 9.0). At θ = 0.9 the factor moved from 42.3 to 33.8, below 40.1.
  - **Downgraded:** "ρ_j − 1 ≍ A₂^{2j}" is now only a rough description, correct to within about 20% in the factor for j ≤ 4. The geometric decay of ρ_j − 1 itself (factor ≫ 1 for θ > ½) is robust.
  - The 40-iteration runs may not be fully converged: the best ρ̂ came at the last iteration for θ = 0.7. That would bias ρ₄ *upward*, i.e. factors downward. So the θ = 0.9 miss could partly be an artefact. A rerun with 80 iterations would decide (queued as item 30).

### 9.4e Rigorous j = 4 certificates and convergence check (queue items 27, 30)

- **Directed rounding.** `e101` with `E101_RIG=num/den` (`bin/e101r_supersol.exe`, gcc `-frounding-math`) recomputes 𝓛h with upward rounding:
  - upper bounds on θ, 1 − θ and θ^L, and a downward-rounded lower bound on 1 − θ^L;
  - all terms positive, so upward rounding of products and sums gives an upper bound on 𝓛h.
  - At j = 3 it reproduces the exact big-integer ρ for 4/5 (1.000189019154).
- **Results (CAP, computer-assisted proof):**
  - **dim₂ μ_{4/5} ≥ 0.99998141** (ρ_up = 1.000020418128);
  - **dim₂ μ_{9/10} ≥ 0.99999995** (ρ_up = 1.000000054546).
- **Convergence (item 30).** ρ̂ is identical at 40 and at 80 iterations for θ = 0.8 and 0.9. So the θ = 0.9 factor 33.8 (§9.4d) is **not** an under-iteration artefact. The partial miss of the A₂^{2j} description stands.

### 11.3 Map of the Collatz relation mode across θ (queue item 29) — VERIFIED, no falsification

**Test.** The quantity is κ_m := K_m(rel)/Q_m, with K_m(rel) = 3^m Σ_x μ_m(x) μ_m(4x+1) (the relation Z′ = 4Z+1). By the §11.2 criterion, the q = 2 conjecture for g = 2, θ < ½ needs κ_m → 0. Script: `experiments/e108_relation_ratio.py`, exact laws mod 3^14.

| θ | κ_14 | κ_m/κ_{m−1}, last levels (≈ r/A₂) | 1 − ratio | 1.1 θ² |
|---|---|---|---|---|
| 0.05 | 0.0481 | 0.9973 (stable to 4 digits) | 0.0027 | 0.0028 |
| 0.1 | 0.0848 | 0.9883 (stable) | 0.0117 | 0.011 |
| 0.2 | 0.0983 | 0.9505 → 0.9522 (slowly rising) | 0.048 | 0.044 |
| 0.3 | 0.0617 | 0.8943 → 0.9000 | 0.100 | 0.099 |
| 0.42 | 0.0384 | 0.855 | 0.145 | 0.19 |
| 0.5 | 0.0940 | 0.94 (rising) | — | — (g = 5 gives the same 0.936: K bounded while Q_m ∼ m) |
| 0.6 | 0.2689 → const | 0.998 | — | — (both converge: L² regime, κ_∞ ≈ 0.27) |

g = 5 at θ = 0.3 (relation 25x + 8) gives κ_14 = 0.0006, decaying at ≈ 0.6–0.75.

**Reading:**
- **No falsification (VERIFIED, N = 14).** For every θ < ½ tested, κ_m decays geometrically with ratio < 1, so the Collatz mode stays subdominant.
- The θ = 0.3 ratio, 0.900, matches the directly observed L² excess decay of 0.898 (§11). That is a cleaner match than the path-count estimate 0.913.
- **Prediction (i) of §11.2 confirmed:** the mode strengthens as θ decreases.
- **New (INFERENCE):** 1 − r/A₂ ≈ 1.1θ² for θ ≤ 0.3. The mode becomes *nearly degenerate* with the diagonal as θ → 0.
- **Consequences:**
  - (a) At small θ, finite-N numerics converge to the conjectured dim₂ only like (1 − θ²)^N, so they cannot test the conjecture there.
  - (b) Any proof of the q = 2 conjecture for small θ must beat a gap of order θ², with no uniform spectral gap.
  - (c) The ratio at θ = 0.2 is still drifting up in the 4th digit (0.9505 → 0.9522). That is the most fragile point; queued as item 31 to check at N = 17.
- **Item 31 (N = 17 check of the fragile point θ = 0.2, VERIFIED).** κ_m runs 0.0936, 0.0892, 0.0850 for m = 15..17, with ratios 0.9526, 0.9529, 0.9532.
  - The increments in the ratio are shrinking (0.0004, 0.0003, 0.0003).
  - Extrapolated limit ≈ 0.955 (INFERENCE), against 1 − 1.1θ² = 0.956. So it converges **below 1**: no falsification at N = 17.
  - θ = 0.1 is already stable to 4 digits at N = 14 (0.9883), so it was not rerun.
  - Peak memory was 1509 MB of the 1536 MB cap; future N = 17 passes should use smaller chunks.

### 11.4 Exact mechanism: a commuting relation and a self-loop (queue item 32) — PROVED identities + VERIFIED

**Identity 1 (PROVED).** φ₁(2x+1) = 2φ₁(x) + 1. Both φ₁(x) = −1 + (3/2)(x+1) and ψ(x) := 2x+1 = −1 + 2(x+1) are affine maps fixing −1, so they commute.
- Hence the relation **Z′ = ψ(Z)**, i.e. the pair state (½, −½), is mapped to itself by the letter pair (1, 1).
- That branch is admissible: −½ − ½ + ¼ = −¾, divisible by 3.
- So it is a **self-loop of 𝓛 with weight 3p₁²**, which gives K_m(½, −½) ≥ (3p₁²)^m.
- Relative to the diagonal: 3p₁²/A₂ = p₁²/Σp² = (1−θ)(1+θ) = **1 − θ²**.

**Identity 2 (PROVED; the feeding path).**
- The (a, a+2) collisions live on Z′ = 4Z+1, by the Syracuse identity φ_{a+2}(4y+1) = φ_a(y).
- Writing Z = φ₂(X) and Z′ = φ₁(X′), the relation Z′ = 4Z+1 becomes exactly X′ = 2X+1, through branch (2, 1) with weight 3p₂p₁.
- So R_m ≥ 3p₁p₃ · 3p₂p₁ · K_{m−2}(½, −½) ≥ c (3p₁²)^m.
- **PROVED consequence:** for g = 2 the L² excess Q_m − A₂Q_{m−1} is at least c(3p₁²)^m. So the slowness is real, with relative rate ≥ (1−θ²)^m. It is always subdominant, since p₁² < Σp².

**Generic vs Collatz-specific (VERIFIED, e108 with an explicit relation).**
- Every generator has the commuting relation ψ_g(x) = x* + g(x − x*), where x* = 1/(g−3) is the fixed point of φ₁. For g = 5 this is Z′ = 5Z − 2, and its self-loop is also admissible.

| | θ = 0.1 | θ = 0.2 | θ = 0.3 | 1 − θ² at 0.3 |
|---|---|---|---|---|
| g = 2, relation 2Z+1 | 0.9883 | 0.9522 | 0.9000 | 0.91 |
| g = 2, relation 4Z+1 | 0.9883 | 0.9522 | 0.9000 | (identical: same mode) |
| g = 5, relation 5Z − 2 | — | — | **0.9101** (κ_14 = 0.30) | 0.91 |

- So the **self-loop mode exists for g = 5 too**, at rate ≈ 1 − θ². What is Collatz-specific is the **short, heavy feeding path** from the diagonal collisions (a, a+2) into the self-loop, through the Syracuse identity.
  - For g = 5, the analogous step from (1/25, −8/25) by branch (2, 1) is inadmissible (v₃(−44/5) = 0), and no feeding was found (e107).
  - Hence only g = 2's L² norm is slowed.
- The g = 2 ratio (0.900) sits slightly below 1 − θ² (0.91), while g = 5 sits at 0.910. That fits the feedback: for g = 2 the mode raises Q's effective growth above A₂.
- This also explains the earlier fit 1 − r/A₂ ≈ 1.1θ²: it is 1 − θ² at leading order plus the feedback correction.

**Status of the q = 2 conjecture for g = 2.** The obstruction mode is now explicit, with rate 3p₁² < A₂, so it is not a counterexample. A proof would have to show that every off-diagonal relation state has growth < A₂. Self-loops come from affine maps commuting with words; the largest weight 3p₁² is bounded by A₂. A systematic version is queued as item 34.

### 11.5 Systematic self-loop bound and the exact rate of R_m (queue item 34) — PROVED lemmas + VERIFIED + a falsified naive claim

**Setting.** A relation state is an affine map ψ: Z = ψ(Z′), ψ(x) = αx + β. Letter pair (b, b′) sends ψ to ψ′ = φ_b⁻¹∘ψ∘φ_{b′} with weight 3p_b p_{b′} (admissible iff ψ′ has 3-adically integral β′). The diagonal is ψ = id; the feed states of R_m are y_{aa′} = φ_a⁻¹φ_{a′}.

**Lemma A (self-loop classification, PROVED).** Suppose ψ ≠ id and φ_b⁻¹ψφ_{b′} = ψ, i.e. ψφ_{b′} = φ_bψ.
- Comparing linear parts gives α·3/2^{b′} = (3/2^b)·α, so b = b′.
- An affine ψ ≠ id commuting with φ_b (whose linear part 3/2^b ≠ 1) must fix the fixed point x_b = 1/(2^b − 3). So ψ(x) = x_b + α(x − x_b).
- Distinct b have distinct x_b, so ψ commutes with at most one letter.
- **Hence every non-diagonal state has total self-loop weight ≤ max_b 3p_b² = 3p₁²**, versus A₂ = Σ_b 3p_b² at the diagonal. The b = 1 family {Z + 1 = α(Z′ + 1)} contains the 2Z+1 state of §11.4.
- Corollary: every simple cycle of letter pairs has geometric-mean weight ≤ 3p₁² (since p_b p_{b′} ≤ p₁²), with equality iff all pairs are (1, 1).

**Lemma B (no exact return to the diagonal, PROVED, standard).** The φ_a generate a free semigroup.
- φ_w has linear part 3^L/2^S, which fixes L and S.
- Its constant is c_w/2^S with c_w = Σ_i 3^{L−1−i}2^{s_i} and 0 = s_0 < s_1 < … The s_i are recovered one by one from 2-adic valuations of c_w − 3^{L−1} − ….
- VERIFIED: 9330 words (L ≤ 5, letters ≤ 6) give 0 collisions.
- Hence φ_u⁻¹ y_{aa′} φ_{u′} = id is impossible for a ≠ a′: **no feed state has the diagonal as a successor**.

**Naive claim FALSIFIED: "every off-diagonal state grows at most like 3p₁²."** Script `experiments/e109_state_scan.py` scans the states Z′ = AZ + C.
- The states Z′ = 2^k Z grow like Q_m: at θ = 0.2, growth is 2.0075 for k = 1 and 1.946 (rising) for k = 2, 3, 4, against 3p₁² = 1.92.
- Reason: ψ = 2^{−k}x = φ_bφ_{b−k}⁻¹, so the diagonal is one of their successors.
- They are *predecessors* of the diagonal, not states it feeds, so they do not enter R_m (Lemma B). All other scanned states (7Z+1, 5Z+1, 4Z+3, −2Z−3, …) grow at 3p₁² to 3–4 digits.
- So a proof cannot use a uniform bound over all states. It must use the feed-closure of the y_{aa′}.

**Exact rate of R_m (VERIFIED, `experiments/e110_R_rate.py`, N = 14).** Prediction: R_m/R_{m−1} → max(3p₁², 1).

| θ | A₂ | 3p₁² | R_m/R_{m−1} (m = 14) |
|---|---|---|---|
| 0.05 | 2.7143 | 2.7075 | 2.7073 (stable 2.7075) |
| 0.1 | 2.4545 | 2.4300 | 2.4300 (stable from m = 5) |
| 0.2 | 2.0000 | 1.9200 | 1.9201 |
| 0.3 | 1.6154 | 1.4700 | 1.4716 (↓) |
| 0.42 | 1.2254 | 1.0092 | 1.0635 (↓ slowly; pre-asymptotic) |
| 0.5 | 1.0000 | 0.75 | 1.0014 (R_m ≈ 0.47, constant) |

e108 with the extra output gives the same at the 2Z+1 state: K_m/K_{m−1} = 2.4300 / 1.9201 / 1.4717 at θ = 0.1 / 0.2 / 0.3, which is exactly 3p₁².

**Reading:**
- (i) For θ ≤ 0.2 the whole L² excess is the single self-loop mode of Lemma A: the residual D_m = R_m − 3p₁²R_{m−1} is at float32 noise level. **Item 36 qualifies this near the crossing (below).**
- (ii) The earlier fit "1 − 1.1θ²" (§11.3) is pre-asymptotic: Q_m/Q_{m−1} still exceeds A₂ by R_m/Q_{m−1} (0.2–1.7%). The asymptotic κ ratio should be exactly 3p₁²/A₂ = 1 − θ².
- (iii) **Sharp conjecture (INFERENCE):** R_m ≍ max(3p₁², 1)^m for θ < ½.
  - Then, for θ < 1 − 1/√3 ≈ 0.4226, Q_m/A₂^m converges, since R_m/A₂^m ~ (1 − θ²)^m is summable.
  - For θ ∈ [0.4226, ½), R_m is bounded while A₂ > 1, so the same conclusion holds.
  - Either way **dim₂ μ_θ = log₃((1+θ)/(1−θ))** for θ < ½, with Q_m ~ C A₂^m (no polynomial correction).
  - **Correction (item 40, self-caught circularity).** log₃((1+θ)/(1−θ)) = 1 − log₃A₂ is exactly the *trivial upper bound* (L): R_n ≥ 0 gives Q_n ≥ A₂^n Q₀. So the dimension formula is just the q = 2 conjecture restated, and its "match" with the upper bound 0.77124 at θ = 0.4 was circular. The genuinely new content of (iii) is the **stronger asymptotic Q_m ~ C·A₂^m with no sub-exponential correction**, which follows from ρ_off < A₂.
- **GAP:** prove that the spectral radius of 𝓛 on the feed-closure of {y_{aa′}} equals the max self-loop weight, i.e. that path entropy never beats 3p₁². The max row sum 3(1+θ²)/(1+θ)² > A₂ shows that crude L^∞ bounds fail.

**Item 36: falsification near the crossing θ = 1 − 1/√3 (VERIFIED numerics, N = 14–16; reading INFERENCE).**
New laws: θ = 0.35 and 0.45 at N = 14, θ = 0.42 at N = 16. Two columns are tracked:
- R ratio = R_m/R_{m−1};
- D ratio = D_m/D_{m−1}, where D_m = R_m − r₁R_{m−1} and r₁ = max(3p₁², 1). Under R_m ≈ (a + bm)r^m, the D ratio estimates r directly.

| θ | r₁ | R ratio (last) | D ratio (last levels) |
|---|---|---|---|
| 0.3 | 1.47 | 1.4716 ↓ | 1.40–1.45 |
| 0.35 | 1.2675 | 1.2741 ↓ | 1.17–1.21 |
| 0.42 (N = 16) | 1.0092 | 1.0616, 1.0601 ↓ (0.0016/step) | **1.024–1.031, stable** |
| 0.45 | 1.0 | 1.0209 ↓ | 0.94–0.96 (R → const) |

- Pre-registered criterion: a plateau above 1.02 at θ = 0.42 would force revision.
  - The R ratio has not plateaued, but it is still falling *from above*. A positive combination of pure exponentials cannot do that, so there is a polynomial factor.
  - The D ratio, which is the rate estimate under that polynomial form, is stable at ≈ 1.03 > 1.0092.
  - **Verdict (softened by item 44): the refinement "R_m ≍ max(3p₁², 1)^m" is IN DOUBT near the crossing, not established as false.**
  - At θ = 0.45 the subleading decay 0.95 also exceeds 3p₁² = 0.9075.
- **Reading (INFERENCE).**
  - The 2Z+1 loop is not isolated. e109 found the generic states 7Z+1, 5Z+1, 4Z+3, … growing at the same rate as the loop, which suggests they share one strongly connected off-diagonal component.
  - The true rate is that component's spectral radius ρ_off(θ) ≥ 3p₁² (by Lemma A's loop). It equals 3p₁² to 4 digits for θ ≤ 0.2, then 3p₁² + 0.0016 at 0.3, + 0.007 at 0.35, and ≈ +0.02 at 0.42.
  - That pattern fits level repulsion between the loop (3p₁²) and the generic "1" mode, which become degenerate at θ = 0.4226.
- **What survives.** The q = 2 conjecture, and the sharp formula dim₂ = log₃((1+θ)/(1−θ)) for θ < ½, need only ρ_off(θ) < A₂. The margin is large (≈ 1.03 vs 1.2254 at θ = 0.42), so the formula is **not** falsified.
- The correct target statement is: **ρ_off(θ) < A₂ for θ < ½**, where ρ_off is the spectral radius of 𝓛 on the feed-closure of {y_{aa′}}.

**Items 37–38 (VERIFIED, `experiments/e111_states.py`, N = 14).**

Growth K_m/K_{m−1}, last four levels:

| state | θ = 0.2 (3p₁² = 1.92) | θ = 0.3 (3p₁² = 1.47) |
|---|---|---|
| b = 1 loops 2Z+1, 4Z+3, 8Z+7 | 1.9200–1.9201 | 1.4704–1.4717 |
| b = 2 family 2Z−1, 4Z−3, 16Z−15 (own loop weight 3p₂² = 0.077 / 0.132) | 1.87 → 1.916, 1.913 → 1.918, 1.84 → 1.913 (rising) | 1.37 → 1.446, 1.445 → 1.460, … |
| b = 3 family 16Z−3 | 1.9198 | 1.4681 |
| other 2Z ± 3 | rising toward 1.92 | rising toward 1.47 |

- **The b = 2 loop is fed and sits in the same component.** Its growth approaches 3p₁² from below instead of 3p₂². This is consistent with one off-diagonal component dominated by the b = 1 loop.
- **Caveat (a self-caught error in the e109 reading).** A state Z′ = AZ + C with A not a power of 2 (7Z+1, 5Z+1) is *not* a fixed state across levels. Since 2 is a primitive root mod 3^m, A ≡ 2^{k_m} mod 3^m with k_m changing with m. Their "growth" (7Z+1: 1.9224, rising above 3p₁²) is therefore not the growth of a single state and must be disregarded.
  - The item-36 statement "generic states grow at the same rate" holds for the genuine 2^k states listed here.
- **Item 37 (second mode).** At θ ≤ 0.2 the residual is at float32 noise, so it cannot be resolved. At θ = 0.3 and 0.35 the subleading rate is about 0.97 r₁ and 0.94 r₁. That is far from the naive candidates 3p₂² = 3p₁p₃ ≈ 0.13–0.16: the approach is a near-r₁ polynomial or cluster, not a separate loop. Resolving it needs float64 or exact laws.

**Items 41–42: strong connectivity and a restricted lower bound on ρ_off (VERIFIED exact BFS + float64).**
- **Connectivity (`experiments/e112_bfs.py`).** Exact rational BFS: letters ≤ 8, |k| ≤ 24, height ≤ 2²⁴, 2·10⁵ states.
  - The b = 1 loop 2Z+1 reaches 2Z−1 (depth 3) and 4Z−3 (depth 4). Both reach back to the loop (depth 3), and the feed state 4Z+1 reaches the loop at depth 1.
  - **The diagonal is never reached** (consistent with Lemma B).
  - **Rate lemma (PROVED, elementary).** K_m(s) = the weighted number of admissible length-m paths from s, since K₀ ≡ 1. So a path s → s′ of length d and weight w gives K_m(s) ≥ w K_{m−d}(s′). Mutually reachable states therefore share lim sup and lim inf growth rates, and rate(feed) ≥ rate(loop) ≥ 3p₁².
- **Restricted Perron root (`experiments/e113_rho_off.py`).** BFS set from the loop: 2·10⁵ states, 6.1·10⁵ edges. Since restricting paths lowers K, this is a lower bound on the class's rate (float64 power iteration, not a certified bound).

| θ | 3p₁² | restricted rate (it 100 / 200 / 400) | A₂ |
|---|---|---|---|
| 0.2 | 1.9200 | 1.92008 (stable) | 2.0 |
| 0.3 | 1.4700 | 1.47142 / 1.47130 / 1.47110 ↓ | 1.6154 |
| 0.35 | 1.2675 | 1.27118 / 1.27037 / 1.26951 ↓ | 1.4444 |
| 0.42 | 1.0092 | 1.01636 / 1.01374 / 1.01224 ↓ | 1.2254 |
| 0.45 | 0.9075 | 0.91540 / 0.91308 / 0.91227 ↓ | 1.1379 |

- **Reading:**
  - At θ = 0.2 the restricted root, 1.92008, is above 3p₁² and matches e110's R ratio of 1.9201, so path entropy adds about 1e−4. This is not yet certified; a Collatz–Wielandt sub-solution is queued as item 43.
  - Near the crossing, the restricted set does **not** reproduce the ≈ 1.03 rate. That is consistent with the level-repulsion reading: the competing "1" mode lives on generic, high-height states that the truncation removes. Consistent, but not a confirmation.
  - **No falsification:** every lower bound is far below A₂.

**Item 43: θ = ½ at N = 16 (VERIFIED numerics; verdict UNDECIDED).**
- R_m for m = 10..16: 0.4674, 0.4682, 0.4689, 0.4696, 0.4703, 0.4708, 0.4714.
- Increments D_m (m = 11..16): 7.81, 7.73, 6.74, 6.39, 5.73, 5.24 (×10⁻⁴).
- Two fits:
  - geometric (ratio ≈ 0.91) ⇒ R_m → R_∞ ≈ 0.477;
  - harmonic (m·D_m = 0.0086, 0.0093, 0.0088, 0.0089, 0.0086, 0.0084, roughly flat) ⇒ R_m ≈ 0.009·log m + const.
- The 5-step decay factor is 0.671, between the two models' predictions (0.62 geometric, 0.69 harmonic). **N = 16 cannot decide.**
- **Amendment to §9.3.** "Q_n ≈ 0.466n" becomes: Q_n = (0.47 ± 0.01)·n + o(n), possibly with an n log n term of coefficient ≲ 0.009. The endpoint theorem (Q_n → ∞) is unaffected.
- Mechanism note (INFERENCE): at θ = ½, 3p₁² = 0.75 < 1, so the slow approach is the generic "1" mode. A c/m approach would indicate spectrum accumulating at 1 (no gap), as expected for a Haar-invariant Markov dual.

**Item 44: level-repulsion peak test (VERIFIED numerics, `experiments/e114_prony.py`; verdict: peak confirmed, cause undecided).**
Method: a 2-mode Prony fit of R_m on 4-level windows, with no assumed rate. New laws at θ = 0.40, 0.4226, 0.44 (N = 14).
- **Windows m = 12, 13.** For every θ ∈ [0.40, 0.45] the roots are **complex pairs** (|Im| ≈ 0.02–0.05). That signals a near-double root, i.e. two nearly degenerate modes across a band around the crossing. At θ = 0.3, 0.35, 0.5 the roots are real.
- **Window m = 14 (real roots).** Excess of the top root over max(3p₁², 1):

| θ | 0.3 | 0.35 | 0.40 | 0.42 | 0.4226 | 0.44 | 0.45 | 0.5 |
|---|---|---|---|---|---|---|---|---|
| excess | 0.0016 | 0.006 | 0.026 | 0.048 | **0.052** | 0.026 | 0.017 | 0.0013 |

- **The excess peaks at θ* = 1 − 1/√3, as predicted.** The falsification condition (an excess monotone in θ) is not met.
- **Breaking it.** A near-degenerate pair with *no* true repulsion also gives finite-m apparent excess that peaks at the crossing (R ≈ (a + bm)r^m gives an apparent ratio r(1 + b/(a + bm))).
  - The estimators disagree at θ = 0.42: Prony at m = 14 gives 1.057, D ratios give 1.03, and the restricted Perron root (item 42) gives about 1.01.
  - So the data cannot separate true level repulsion (ρ_off > max(3p₁², 1)) from a transient of a near-degenerate cluster (ρ_off = max). Hence the softened item-36 verdict.
- Unaffected: all estimates are ≪ A₂, so the q = 2 conjecture is untouched.

**Item 45: certified ρ_off(1/5) > 3p₁² (CAP, `experiments/e115_cw_cert.py`).**
- **Claim.** At θ = 1/5, K_m(½, −½) ≥ c·λ^m with λ = 1.920004 > 3p₁² = 1.92. Through the feeding path (§11.4), R_m ≥ c′λ^m too.
- **Proof chain:**
  1. K_m = 𝓛^m 1 is the weighted count of admissible paths (PROVED; operator validated in e104).
  2. M is 𝓛 restricted to the BFS set of 2·10⁵ exact states, with letters ≤ 8, |k| ≤ 24 and height ≤ 2²⁴. Dropping paths only lowers counts, so M^m 1 ≤ K_m entrywise.
  3. Take h ≥ 0 integer (Perron vector of the loop's strongly connected component, 9115 states, scaled by 2²⁰⁰) with **M h ≥ λ h checked exactly** in integers. The weights 3p_b p_{b′} = 48·5^{−(b+b′)} are exact at θ = 1/5.
  4. Then M^m 1 ≥ λ^m h/max h, and h(loop) > 0.
- 0 violations. Float Perron root of the SCC: 1.920007435.
- **Meaning.** The max-cycle bound (Lemma A) is **not** the spectral radius: path entropy raises the off-diagonal rate strictly above the single self-loop, by about 4e−6 relative at θ = 1/5. Any proof of ρ_off < A₂ must therefore control path entropy and cannot stop at cycle weights.
- The margin to A₂ = 2 is large, but no upper bound on ρ_off is certified (GAP, item 46).

**Item 46: off-diagonal certificate design (theory = PROVED algebra + GAP; numerical test FALSIFIED the naive profile).**
- **Level structure (PROVED).** Suppose ψ ≡ id mod 3^v (v ≥ 1).
  - The pairs (b, b) are all admissible. They send ψ to level v − 1, since φ_b⁻¹ expands 3-adic distance by 3, with total weight A₂.
  - The other admissible pairs (b ≠ b′, same parity) have total weight W = 6θ²/(1+θ)². Using Σ_odd p = 1/(1+θ), Σ_even p = θ/(1+θ) and Σp² = (1−θ)/(1+θ): W = 3[(1+θ²)/(1+θ)² − (1−θ)/(1+θ)].
- **Ansatz.** Take h = g(v) on near-identity states and h ≤ 1 on their non-(b, b) successors. Then g(v) = G(A₂/λ)^v − D′ satisfies A₂g(v−1) + W ≤ λg(v) **iff D′ ≥ W/(A₂ − λ)**. So the near-identity part of a certificate with λ < A₂ is solvable.
  - Caveat: when b − b′ ∈ 6ℤ the successors can land at level ≥ 1, with weight O(θ⁶). That needs a correction term.
- **Obstruction (GAP).** Far states must satisfy 𝓛h ≤ λh even though some of their successors are near-identity states with large g. Successors at level v come from far states 3-adically near the predecessor set P = {φ_uφ_{u′}⁻¹}, i.e. near the Z′ = 2^kZ-type states.
  - So h must be large on neighbourhoods of P, and the condition becomes a **weighted count of near-relations φ_aφ_u ≡ φ_{a′}φ_{u′} mod 3^v** in the free semigroup. That is the original pair-collision problem: the reduction is circular.
- **Numerical test (`experiments/e116_level_profile.py`, N = 14).** Take ψ_v: Z′ = Z + 3^v. The two-scale prediction was κ(v) = K_N(ψ_v)/Q_N ∝ (ρ_off/A₂)^{N−v}, i.e. a constant slope A₂/ρ_off ≈ 1.04 at θ = 0.2 and 1.10 at θ = 0.3.
  - **FALSIFIED.** κ(v+1)/κ(v) is erratic: from 0.025 to 12.2 at θ = 0.2, and from 0.26 to 4.8 at θ = 0.3.
  - The mean slope over 13 levels is 1.82 / 1.62 / 1.42 at θ = 0.2 / 0.3 / 0.42, against A₂ = 2 / 1.615 / 1.225.
  - Reading: after v diagonal steps, ψ_v lands on a translation state Z′ = Z + (unit)·2^S. Those states are *not* in the loop's class; they behave generically (rate ≈ 1), with arithmetically fluctuating O(1) values. Hence κ(v) ≈ A₂^{v−N} × an erratic factor.
  - At θ = 0.6 (L² regime) the profile is smooth: κ(v) ↑ 1, with ratios 1.21, 1.11, … → 1.003.
- **Consequence.** A level-only profile g(v) is inadequate. A certificate must let h depend on the landing state, i.e. on the 2-adic data of β, not only on the 3-adic distance to the identity.

**Item 48: translation states Z′ = Z + c (VERIFIED e111 growth + exact BFS `experiments/e117_reach.py`).**
- **Inversion symmetry (PROVED).** Z and Z′ are iid, so K(ψ) = K(ψ⁻¹). The state graph is equivariant: (φ_b⁻¹ψφ_{b′})⁻¹ = φ_{b′}⁻¹ψ⁻¹φ_b. So reaching ψ⁻¹ is as good as reaching ψ.
  - This caught a target-set bug: the first BFS searched only for the loop itself, not its inverse.

| c | growth K₁₄/K₁₃ at θ = 0.2 / 0.3 | exact BFS (letters ≤ 8, ≤ 10⁶ states) |
|---|---|---|
| ±1 | 1.916 / 1.446 (rising) | reaches the **inverse loop** (2, 1) at depth 3 (path weight 6.9e−4) |
| ±4 | 1.911 / 1.429 | reaches the b = 2 member (k = 2, β = −3), the inverse of 4Z−3, which reaches the loop (e112) |
| ±2 | 1.891 / 1.343 | reaches the b = 2 member (k = 3, β = −7); its link to the loop is not shown |
| 5 | 1.52 / 1.10 (rising) | no loop family reached |
| 8 | 0.92 / 0.99 | no loop family reached |
| 16 | 0.97 / 1.00 | no loop family reached |

- **Rates.** By the rate lemma (RateLemma.lean), c = ±1, ±4 have asymptotic rate ≥ 3p₁² (PROVED via the exact paths); for c = ±2 this is INFERENCE.
- c = 5, 8, 16 look generic (rate ≈ 1) at m ≤ 14. Whether they eventually connect, with a tiny coefficient, is open.
- **This explains item 46's erratic κ(v).** The landing translation state either connects to the loop class at small depth (large coefficient) or does not within reach (rate ≈ 1). Which one happens depends arithmetically on c.
- The falsification target "generic ⇒ rate 1" is **not falsified**: every state with rate > 1.05 has an identified exact connection.

**Item 49: exact validation of the float32 pipeline (VERIFIED, `experiments/e118_exact_R.py`).**
- **Method.** Exact rational μ_m at θ = 1/5 via μ_m = Σ_a p_a (φ_a)_*μ_{m−1}, with letters grouped mod 2·3^{m−1} and exact geometric class weights.
- **Exact values, m = 1..7:**
  - Q_m = 13/6, 4.403225806452, 8.935805635778, 18.119492979482, 36.714763146239, 74.342672310686, 150.438450460073;
  - R_m = 1/6, 0.069892473118, 0.129354022875, 0.247881707926, 0.475777187276, 0.913146018207, 1.753105838701.
- **Comparison.** The float32 law (law14_0.2.bin) agrees to ≤ 1e−8 relative in Q_m and ≤ 1e−6 absolute in R_m. Propagated to m = 14, R ratios are good to about 1e−5, which supports the 4-digit claims in §11.5.
- Exact R ratios: 1.8508, 1.9163, 1.9194, 1.9193, 1.9198 → (float: 1.92008 by m = 14, the CAP-certified > 1.92 regime).

## 14. Prior art found by the item-52 literature survey (SOURCED via agent; key numbers cross-checked VERIFIED)

- **Pratiher, "Residue Automata Modulo 3^k, Syracuse Random Variables, and Terminal-Branch Bias…", arXiv:1608.03600** (unrefereed preprint, v9 dated 2026-12-17; SOURCED via agent from the HTML).
  - Its c_k = 3^k Σπ_k(x)² **is our Q_m at θ = ½**.
  - Thm 5.6 (proved): c_k is non-decreasing and submultiplicative, with c_k ≤ 2^k.
  - Cor 5.9 (computer-assisted): γ = lim c_k^{1/k} ≤ 1.1447.
  - Conj 5.7: c_k ≈ 0.47k, hence γ = 1 and no L² density.
  - **Cross-check (VERIFIED).** Our exact Q₁ = 5/3 and Q₂ = 15/7 match their c₁ and c₂. Our float Q₁₆ = e^{2.1615914776} = 8.6849486 matches their c₁₆ ≈ 8.684948.
  - **Consequences for our claims:**
    - The observation "Q_n ≈ 0.47n at θ = ½" (§9.3, §11.5 item 43) is **not new**; it is their Conjecture 5.7. Item 43 adds that N = 16 cannot decide between convergence of R_m and slow log growth.
    - Our **endpoint theorem** (§9.5) *proves* no L² density at θ = ½ unconditionally (A₂ = 1), which they state only as a consequence of the conjecture. This needs re-checking against the full text: they may prove it elsewhere.
    - Our float64 j = 4 certificate dim₂ μ_{1/2} ≥ 0.93215 corresponds to γ ≤ 3^{0.06785} ≈ 1.077, sharper than their 1.1447. It is not an exact CAP at θ = ½; exact CAPs exist only at 3/5, 4/5, 9/10.
- **Kleptsyn–Pollicott–Vytnova, "Uniform lower bounds on the dimension of Bernoulli convolutions", Adv. Math. (2022), arXiv:2102.07714, Thm 1.17** (SOURCED via agent).
  - The operator D^{(2)}_α on the *difference of two independent copies*: if ψ > 0 with D^{(2)}_α ψ < ψ on an admissible interval, then D₂ ≥ α.
  - **This is prior art for our pair-operator certificate method (§9.4) on ℝ.** Our 3-adic version, with cell-constant h and exact arithmetic, is an adaptation and should cite it.
- **Hare–Vávra, arXiv:2307.07375** (p-adic self-similar sets and measures, finite type, maps ±p^k x + d). No L^q results, and our multipliers 3·2^{−a} are outside their class.
- **Rutar (ETDS 2022, arXiv:2008.00197).** Countable transition graphs for self-similar measures on ℝ; an essential class need not exist in the infinite case. This is the closest framework to our infinite state graph. No D₂ spectral formula there.
- **Shmerkin (Annals 2019).** D(μ, q) for all q under exponential separation on ℝ, partly SOURCED. **No non-archimedean analogue was found.**
- **Not found:** any transfer-operator treatment of the Syracuse measure's dimension besides Pratiher. Feng 2005, Lau–Ngai and Feng–Wang are UNVERIFIED (PDFs not readable).

**Items 50–51: growing caps and a certified near-crossing excess (VERIFIED `experiments/e119_cap_growth.py`; CAP `e115_cw_cert.py`).**
- **Item 50 (falsification of ρ_off < A₂ by climbing lower bounds): none.** The Perron root of the loop's SCC saturates with the state cap.
  - Going from 5·10⁴ states (height 2²⁰; SCC 2354 states) to 2·10⁵ (height 2²⁴; SCC 9115):
    - θ = 0.2 bracket [1.920000001, 1.920036] and θ = 0.3 bracket [1.470016, 1.470172] are unchanged to 1e−9;
    - θ = 0.42: 1.0115767 → 1.0115863.
  - No drift toward A₂. A cap of 10⁶ was not run: the 2·10⁵ run already peaks at about 1 GB.
- **Item 51 (CAP).** At θ = 21/50, the exact Collatz–Wielandt check gives **K_m(½, −½) ≥ c·1.0115^m > (3p₁²)^m = (2523/2500)^m**. So the excess over the self-loop near the crossing is **real**, with ρ_off − 3p₁² ≥ 0.0023.
  - The pre-registered level was ≥ 1.02, so the bulk of the apparent rate (1.03–1.057 from item 44) is **not** certified. Whether it is a transient, or comes from states outside the restricted set, stays undecided. Item 44's verdict therefore narrows to "the excess is real and ≥ 0.0023; its size is undecided".
- Regression check: the θ = 1/5 certificate (1.920004) still passes with the generalized script.

**Item 53: Pratiher §5 read verbatim (SOURCED, web-fetch agent; HTML v9, 17 Dec 2026).**
- **Model.** Two maps φ₀(r) = r/2 and φ₁(r) = (3r+1)/2 with probability ½ each. π_k is the law of X_k = Σ 3^{i−1}2^{−(g₁+…+g_i)} with P(g) = 2^{−g}, which is our θ = ½ law. c_k = 3^k Σπ_k².
- **Thm 5.6(i):** "c_k = c_{k−1} + s_k, where s_k = Σ_{u∈(ℤ/3^kℤ)^×}|π̂_k(u)|² ≥ 0", by Parseval. This is **the θ = ½ case of our recursion Q_n = A₂Q_{n−1} + R_n**, so it is prior art at θ = ½. Our version holds for general θ, with A₂ = 3(1−θ)/(1+θ) and R_n as an explicit pair-collision sum.
  - Their s₁₆ = 0.47135 matches our R₁₆ = 0.4714 (VERIFIED).
- **Other results:** Thm 5.6(ii) c_{a+b} ≤ c_a c_b; Thm 5.6(iii) γ = inf c_k^{1/k} (Fekete); Thm 5.3 c_k ≤ 2^k; Cor 5.9 γ ≤ 1.1447 from c₁₆.
- **Conjecture 5.7:** "s_k → σ ≈ 0.47 … no square-integrable density." They also write that Thm 5.6 "alone does not decide whether c_k is bounded".
- **Novelty check.** They do **not** prove c_k → ∞ or the absence of an L² density. Our endpoint theorem (§9.5) does, unconditionally at θ = ½ (A₂ = 1). So it remains our contribution, to be stated as resolving the boundedness question they leave open. INFERENCE about novelty, limited to this paper.

**Item 57: can the endpoint theorem be made quantitative (Q_n ≥ cn at θ = ½)? (sketch; NEGATIVE for the natural route)**
- **What the qualitative proof uses.** For odd a, φ_a(ℤ₃) = 2^{−a}(1 + 3ℤ₃) is the *whole* ball B = 2 + 3ℤ₃. So the pieces F_a = 3f∘φ_a⁻¹ (a odd) all live on B. If f ∈ L² and A₂ = 1, the cross terms vanish, the supports are pairwise disjoint, and infinitely many disjoint sets of measure |supp f|/3 cannot fit in B.
- **Natural quantitative route: reverse Cauchy–Schwarz on B at level n.** With unit-mass pieces g_a:
  - ‖Σ_{a odd} p_a g_a‖² ≥ (P_odd)²/|B| = 3P_odd², where P_odd = 1/(1+θ);
  - the diagonal part is Σ_odd p_a²‖g_a‖² = 3Q_{n−1}Σ_odd p_a²;
  - so the cross part is ≥ 3P_odd² − 3Q_{n−1}Σ_odd p_a².
  - This is positive only while Q_{n−1} < P_odd²/Σ_odd p_a². At θ = ½ that threshold is (4/9)/(1/3) = 4/3, and Q₁ = 5/3 already exceeds it. **No lower bound on R_n survives for n ≥ 2: FAILS.**
- **Ruled out:**
  - finite-truncation sub-solutions (a finite SCC root ≥ 1 at θ = ½ would make R_n grow exponentially, contrary to the data, which sit at 0.47);
  - Fourier Cauchy–Schwarz;
  - the reverse Cauchy–Schwarz above.
- **What a proof needs (INFERENCE).** A lower bound on the *local* overlap ⟨g_a, g_{a′}⟩ for a ≠ a′ that does not degrade as ‖g_a‖ grows. Equivalently, the difference laws ν_α = law(Z − αZ′) must have densities bounded below at the feed points: K_m(y_{aa′}) ≥ c uniformly in m.
  - A natural target is the Syracuse pair (a, a+2), where y = 4Z+1 (§11.4). We need K_m(¼, −¼) ≥ c > 0 for all m. Numerically K_m(4Z+1) at θ = ½ is bounded and does not decay (κ_m·Q_m ≈ 0.94-ratio data, §11.3); a proof is open.
- Status: OPEN; this is the precise missing lemma for Pratiher's Conj 5.7 (lower half).

**Item 55: rigorous certificate at θ = ½ (CAP, `bin/e101r_supersol.exe 0.5 4 80`, E101_RIG = 1/2, data `experiments/data/e101_j4rig_t05.txt`).**
- Directed-rounding pass: ρ_up = 1.073409634664, so **dim₂ μ_{1/2} ≥ 0.935518511**.
- Since Q_m ≤ C ρ^m (§9.4 reduction), **γ = lim c_k^{1/k} ≤ 1.0734097**. This improves Pratiher's computer-assisted γ ≤ 1.1447 (Cor 5.9).
- Pre-registered check ρ < 1.08: passed.
- Not converged: ρ̂ was still falling at iteration 79 (1.07447 → 1.07345 over the last 20 iterations), so more iterations or j = 5 would sharpen it.
- The true γ is conjecturally 1 (Pratiher Conj 5.7; and Q_n ≈ 0.47n implies γ = 1). No finite-j certificate can reach 1 (ρ_j ≥ 1, §9.4).

**Item 56: θ = ½ at N = 17 (VERIFIED, `experiments/e110c_R_chunked.py`, memmap/chunked; peak 0.9 GB).**
- R_m for m = 14..17: 0.470254, 0.470828, **0.471352**, 0.471820. R₁₆ matches Pratiher's s₁₆ = 0.47135 to all printed digits, an independent cross-check.
- D_m for m = 13..17: 6.735, 6.394, 5.734, 5.238, **4.686** (×10⁻⁴). Step ratios: 0.949, 0.897, 0.913, 0.895.
- Pre-registered D₁₇:
  - harmonic model (D₁₆·16/17): 4.93e−4;
  - geometric model (0.91·D₁₆): 4.77e−4;
  - **observed: 4.686e−4**, below both and closest to geometric.
- m·D_m = 0.0086, 0.0084, 0.0080 is *falling*, so **the harmonic (log-growth) model is disfavoured** (INFERENCE, a one-level gain).
- The geometric extrapolation gives R_∞ ≈ 0.4718 + 4.686e−4·0.9/0.1 ≈ **0.476**. So the data now favour s_k → σ ≈ 0.476 and Q_n ≈ 0.476n, matching Pratiher's Conj 5.7 (σ ≈ 0.47). This is not decisive: one more level, and float32 accuracy of about 1e−6 in R.

**Item 59: feed states at θ = ½ are bounded below (VERIFIED, `experiments/e120_feed_K.py`), and a new exact identity (PROVED).**
- **Raw K_m at θ = ½, m = 1..14:**
  - 4Z+1: 0.667, 0.694, 0.703, …, 0.7269, 0.7281. Increments shrink about 0.9× per step, so K_∞ ≈ 0.74.
  - 16Z+5 (pairs a, a+4): settles at **0.4733**.
  - 64Z+21 (pairs a, a+6): settles at **1.2370**.
  - **Pre-registration passed:** bounded away from 0 and convergent. This numerically supports item 57's missing lemma; a proof is open.
- **New identity (PROVED): K_m(4Z+1) = θ·K_m(2Z+1) for all m and θ.**
  - *Two-map form.* φ_{a+1} = h∘φ_a with h(z) = z/2, so μ = (1−θ)(φ₁)_*μ + θ h_*μ. (At θ = ½ this is Pratiher's two-map chain.)
  - Decompose Z in the event {Z′ ≡ 4Z+1 mod 3^m}:
    - if Z = h(Y), then 4Z+1 = 2Y+1, and since h is a bijection mod 3^m this is exactly the 2Z+1 event at the *same* level (weight θ);
    - if Z = φ₁(Y), then 4Z+1 = 6Y+3 ∈ 3ℤ₃, impossible since Z′ ∈ ℤ₃^× (weight 0).
  - VERIFIED to 4 digits at every m: K(2Z+1)/K(4Z+1) = 3.3333 (θ = 0.3), 2.0000 (θ = ½), 1.4286 (θ = 0.7), i.e. 1/θ.
  - It also explains why the 4Z+1 and 2Z+1 relation ratios were identical in §11.4.
- **General rule (PROVED, same argument).** For an affine χ(z) = αz + β, K_m(χ) = θ·K_m(χ∘h) + (1−θ)·[the φ₁-branch], and the φ₁-branch vanishes whenever α/2 + β ≡ 0 (mod 3). Applying the same split on the Z′ side gives a **system of same-level linear identities** among pair states, with no level shift. Its consequences are untested (item 60).

**Item 60: same-level halving identities (VERIFIED, `experiments/e121_halving.py`).**
- **Rule (PROVED, item 59).** If χ(z) = αz + β with α/2 + β ≡ 0 (mod 3), then K_m(χ) = θ·K_m(χ∘h). Inversion symmetry K(χ) = K(χ⁻¹) also holds.
- **Six predictions tested at θ = 0.3 and 0.7, m = 10..14:**
  - 8Z+5 / 4Z+5;
  - 2Z+2 / Z+2;
  - 4Z−2 / 2Z−2;
  - 2Z−1 / Z+1 (via inversion; this explains the factor 5 = 1/θ seen at θ = 0.2 in item 48);
  - Z+1 / 2Z−2 (via inversion);
  - 16Z+1 / 8Z+1.
  - **All equal θ to 6 digits** at every level.
  - Negative control 16Z+5 / 8Z+5 (condition fails, 8 + 5 ≢ 0): 1.56 → 1.29 at θ = 0.3 and 1.298 at θ = 0.7, not θ, as expected.
- **Structure (PROVED).** The condition cannot hold for both χ and χ∘h: α/2 + β ≡ α/4 + β would force α ≡ 0 (mod 3). So halving applies at most once per side, and chains must alternate with inversion (item 61).
- **Not done.** I did not derive the full two-sided split, in which the mixed branches create states with slope 3·unit. It is deferred to item 61.

**Item 61: the two-letter split gives a closed form for R_m (PROVED; VERIFIED `experiments/e122_overlap.py`).**
- Use the two-map form μ = (1−θ)(φ₁)_*μ + θh_*μ with h(z) = z/2 (item 59), and split both Z and Z′ in the diagonal Q_m:
  - (h, h): θ²Q_m, the same level and state, since h is a bijection mod 3^m;
  - (φ₁, φ₁): 3(1−θ)²Q_{m−1}, by the ball identity;
  - each mixed branch gives θ(1−θ)L_m, with L_m := 3^m P(Y ≡ 3Y′+1 mod 3^m) = 3^m P(hY ≡ φ₁Y′).
- Solving, (1−θ²)Q_m = 3(1−θ)²Q_{m−1} + 2θ(1−θ)L_m, i.e.

  **R_m = Q_m − A₂Q_{m−1} = (2θ/(1+θ))·L_m,  L_m = 3^m Σ_{y mod 3^{m−1}} μ_m(1+3y)·μ_{m−1}(y).**

- In densities (f = d μ/d Haar), L = 3∫_{ℤ₃} f(1+3y) f(y) dy. **The entire L² excess is the overlap of the two branches h_*μ and (φ₁)_*μ**, i.e. a correlation of μ with its own rescaled restriction to the ball 1 + 3ℤ₃.
- VERIFIED at θ = 0.3, 0.5, 0.7 for m = 2..14: agreement to about 1e−9 at small m, and to about 1e−6 relative at m = 14 for θ = 0.3 (float32 cancellation in R).
- Values:
  - θ = ½: L₂ = 5/7 (0.714286), and L_m → ≈ 0.714 (L₁₄ = 0.705382, rising);
  - θ = 0.7: L_m → 0.995992.
- **Consequences:**
  - (a) Item 57's missing lemma becomes *one* inequality, **L_m ≥ c > 0 at θ = ½**. That is a self-correlation of a single measure, with no pair-state space.
  - (b) The q = 2 conjecture for θ < ½ ⇔ L_m/Q_{m−1} → 0.
  - (c) This answers item 61's question differently than planned. The 2-letter operator does not shrink the state space in general, since halving applies at most once per side (item 60). But for the diagonal it collapses everything into one overlap.
  - Relation to Pratiher: their s_k is a Fourier sum over unit frequencies at θ = ½. Ours is the physical-space form for all θ; they are presumably equal via Parseval (not checked).

**Item 63: unfolding L_m, and the missing lemma moved to the loop state (PROVED; VERIFIED `experiments/e123_L_decomp.py`).**
- Points ≡ 1 (mod 3) come only from even letters. φ_a(Y) ≡ 1 + 3y (mod 3^m) ⇔ Y ≡ 2^a y + (2^a−1)/3 (mod 3^{m−1}). Hence

  **L_m = 3 Σ_{j≥1} p_{2j}·K_{m−1}(4^j Z + (4^j−1)/3)**

  i.e. exactly the feed states 4Z+1, 16Z+5, 64Z+21, …
  - VERIFIED: θ = 0.3 to about 1e−8 at m = 6, 10, 14. At θ = ½ the residual is 2.6e−5, which is the j > 8 tail.
- **Lower bound (PROVED).** Keep j = 1 and use item 59's identity K(4Z+1) = θK(2Z+1):

  **L_m ≥ 3θ²(1−θ)·K_{m−1}(2Z+1)**, so **R_m ≥ (6θ³(1−θ)/(1+θ))·K_{m−1}(2Z+1)**.

  - At θ = ½ this captures 77% of L_m (0.545 of 0.705); at θ = 0.3 it captures 99.98%.
- **Reduction chain (PROVED).** At θ = ½: inf_m K_m(2Z+1) > 0 ⇒ R_m ≥ c > 0 ⇒ Q_n ≥ cn, the lower half of Pratiher's Conj 5.7.
  - Numerically K_m(2Z+1) rises 1.333 → 1.456 (m ≤ 14, θ = ½), so the hypothesis is plausible.
- **Dilation form (PROVED, direct).** With U = Z + 1:
  - φ₁ becomes the pure dilation u ↦ (3/2)u, since −1 is φ₁'s fixed point;
  - h becomes u ↦ (u+1)/2;
  - so law(U) is stationary for {(3/2)·, (·+1)/2} with weights {1−θ, θ};
  - and **K_m(2Z+1) = 3^m P(U′ ≡ 2U mod 3^m)**, the L²-overlap of law(U) with its dilate by 2.
  - The missing lemma is therefore "law(U) and 2_*law(U) have non-vanishing L² overlap at every scale". GAP; no proof yet.

**Item 64: exact L_m and the Parseval link (PROVED; VERIFIED exactly, `experiments/e124_exact_L.py`).**
- **Parseval (PROVED, trivial).** On ℤ/3^m, the non-unit frequencies ξ = 3ξ′ have μ̂_m(3ξ′) = μ̂_{m−1}(ξ′). So Σ_{ξ unit}|μ̂_m(ξ)|² = Q_m − Q_{m−1} for *every* θ, and

  **Σ_{ξ ∈ (ℤ/3^m)^×} |μ̂_m(ξ)|² = R_m + (A₂ − 1)Q_{m−1} = (2θ/(1+θ))·L_m + (A₂ − 1)Q_{m−1}.**

  At θ = ½ (A₂ = 1) this is Pratiher's s_m = (2/3)L_m.
- **Exact rational check.** R_m = (2θ/(1+θ))L_m holds as an exact equality of rationals for m ≤ 7 at θ = ½ and for m ≤ 5 at θ = 3/10.
  - θ = ½: L₁ = 1, L₂ = 5/7, L₃ = 47055/67963, L₄..₇ = 0.696322, 0.698272, 0.699253, 0.698237.
  - θ = 3/10: L₁ = 9/13, L₂ = 8829/23491, …
- **Cross-checks with Pratiher (VERIFIED):**
  - s₂ = 10/21 = c₂ − c₁;
  - exact s₇ = 0.465491 < s₆ = 0.466169, matching their remark "s₇ < s₆";
  - with item 56, s₁₆ matches as well.

**CORRECTION (self-caught, 2026-12-19): items 57, 61, 63 and 66 partly rediscover phase_diagram.md §1c (ROADMAP T38, 2026-12-18).**
- **Ladder identity = our closed form.** §1c proved S_n − S_{n−1} = 3Σ_{d≥1}4^{−d}Γ_{n−1}(d) at θ = ½, and S_n = A₂[S_{n−1} + 3Σθ^{2d}Γ_{n−1}(d)] in general, with Γ_m(d) = E_Haar[D_m·D_m∘T_d] and T_d y = 4^d y + (4^d−1)/3 (LEAN core `LadderL2.lean`).
  - Item 63's unfolding L_m = 3Σ_j p_{2j}K_{m−1}(4^jZ + (4^j−1)/3) is **the same identity** in another normalization: the states 4^jZ + (4^j−1)/3 are exactly T_j.
  - Item 61's two-branch form R_m = (2θ/(1+θ))L_m is an equivalent repackaging. It adds the interpretation as the overlap of the h- and φ₁-branches of the two-map form.
- **The "missing lemma" was not missing.** §1c's dichotomy theorem already proves, at θ = ½: S_n → ∞ unconditionally, and **if μ is not singular then lim inf OFF_n > 0, so S_n ≥ cn − C**. The proof uses martingale convergence plus Fatou on ∫f·f∘T_d.
  - With Tao's Prop 1.14 (μ_{1/2} ≪ Haar, SOURCED) this gives **Q_n ≥ cn − C at θ = ½. PROVED given Tao.**
  - So item 57's "OPEN; the precise missing lemma for Pratiher's Conj 5.7 (lower half)" and item 63's "missing lemma … GAP" are **wrong**. The lower half of Pratiher's Conj 5.7 (c_k ≥ ck − C) is proved in our notes, given Tao.
  - Item 66's planned route (Fatou on ∫g(u)g(2u)du plus a support/ergodicity argument for U = Z+1) is an **alternative proof sketch** of the same fact: τ(u) = (u+1)/2 preserves supp g, ×2 is ergodic on 3-adic spheres, and supp g ⊇ 3ℤ₃. It is not needed.
- **What remains genuinely new from items 59–66:**
  - the same-level halving identities K(χ) = θK(χ∘h) for α/2 + β ≡ 0 (mod 3), including K(4Z+1) = θK(2Z+1) (PROVED, VERIFIED to 6 digits);
  - the two-branch (h vs φ₁) interpretation of the excess;
  - the exact rational checks;
  - the dilation-split bookkeeping (VERIFIED);
  - the numerical K values at feed states.
- **Pratiher comparison, updated.** Our results settle **both halves of the qualitative content of their Conj 5.7**, given Tao's Prop 1.14: c_k → ∞ (endpoint theorem / dichotomy part 1, unconditional) and c_k ≥ ck − C (dichotomy part 2). What stays open is the precise asymptotic s_k → σ ≈ 0.476 (item 56 favours convergence numerically).
- **Process lesson.** Check ROADMAP.md and phase_diagram.md before labelling a lemma "missing" or a result "new".

**Item 68: halving identities are independent of the ladder (PROVED, short).**
- The §1c ladder is the h² version of the two-map form: μ = (1−θ)φ₁_*μ + (1−θ)θ φ₂_*μ + θ²(h²)_*μ, using φ_{a+2} = h²∘φ_a.
- A pure same-level ladder identity K(χ) = θ²K(χ∘h²) would require *both* the φ₁ branch and the φ₂ branch to land in 3ℤ₃: α/2 + β ≡ 0 and α/4 + β ≡ 0 (mod 3). Subtracting gives α/4 ≡ 0, impossible for a unit α.
- **So the ladder never yields an exact pair identity. The halving identities K(χ) = θK(χ∘h) need the finer one-step form**, and they are independent consequences.
- Example the ladder cannot give: K(2Z+2) = θK(Z+2), VERIFIED to 6 digits (item 60).

**Item 71: L² convergence for θ > ½ (numerics, e110c on law14; float32 pipeline validated to ≤ 1e−8 in item 62).**
- Since Q_n = A₂Q_{n−1} + R_n with A₂ < 1 for θ > ½, convergence R_n → R_∞ gives Q_∞ = R_∞/(1 − A₂), with Q_n − Q_∞ decaying at rate A₂ (plus the slower of R's own decay). PROVED (algebra).
- θ = 0.6 (A₂ = 0.75): R₈…₁₄ = 0.602148 … 0.601459, D_n < 0 and halving each step, so R_∞ ≈ 0.60145. Q₈…₁₄ = 2.32211 … 2.39113, increments shrinking by ≈ 0.75 per step. Q_∞ ≈ 0.60145/0.25 ≈ 2.4058. VERIFIED (data); INFERENCE (extrapolation).
- θ = 0.7 (A₂ = 9/17): R_n → 0.820229 to 6 digits, Q₁₄ = 1.742969 vs Q_∞ = 0.820229/(8/17) = 1.742987. Agreement to 5 digits.
- Self-check: Q₁₄ = A₂Q₁₃ + R₁₄ reproduces 2.391132 (θ = 0.6) to 6 digits.
- **The pre-registered target "Q₁₄(0.6) ≈ Q_∞ to 4 digits" FAILS.** The residual is ≈ 0.015 (0.6%), as expected from 0.75¹⁴ decay. Convergence itself is clean and geometric at rate A₂, which is consistent with an L² density at θ = 0.6 (numerical evidence only, not a proof).
- The queue text's "R_n → 0.82" was the θ = 0.7 value; at θ = 0.6, R_∞ ≈ 0.601.
- Contrast: at θ > ½, D_n < 0 (R decreasing to its limit from above). At θ = ½, D_n > 0 (R increasing towards σ ≈ 0.476, item 56). The sign flips at the endpoint. INFERENCE from two sides; whether D_n changes sign at exactly θ = ½ is untested.

**Item 69: halving constraints cannot sharpen the pair-operator certificate (PROVED, short; LEAN core: HalvingOp.lean).**
- e126_halving_cert.py takes the e98/e101 certificate (cell-constant h, depth j) and replaces L by M = min(L, θ·L∘right-halving, θ·L∘left-halving, L∘inversion), each only where it is valid.
  - The identities are valid on K_m for m ≥ 1, so K_m = M K_{m−1}. M is monotone and homogeneous, so a supersolution of M is still a certificate.
  - θ = ½, j = 3, 120 iterations: ρ̂ = 1.101991939 for **every** mode (none / halve / inv / all), i.e. dim₂ ≥ 0.9115981 in all four cases. VERIFIED (float64).
- **Reason: the halving identities hold for the operator, not just for its iterates.** For every input k, (Lk)(α,β) = θ·(Lk)(α/2,β) whenever α/2 + β ≡ 0 (mod 3), and (Lk)(α,β) = θ·(Lk)(2α,2β) whenever β ≡ 2 (mod 3).
  - Proof: term (b,b′) of (α/2,β) equals term (b,b′+1) of (α,β), with p_{b′+1} = θp_{b′}. The b′ = 1 terms of (α,β) have indicator 3 ∣ β − 2^{−b} + α/2 ≡ −2^{−b}, which is false.
  - In the truncated letter model (letters mod 2·3^j), the wrap term r = L ↦ r′ = 1 also vanishes, so the identity is exact there as well.
  - Numerically the residual is exactly 0.0 for random h at j = 2. VERIFIED.
  - LEAN: `shift_sum` (the reindexing) and `branch_vanish` (3 ∣ 2β + α ⟹ ¬ 3 ∣ t(2β + α) − 2), core Lean, standard axioms.
- At cell level, the map (A,B) ↦ (A/2,B) on refinements mod 3^{j+1} is a bijection from the children of cell (α,β) onto the children of (α/2,β). So (Ch)(χ) = θ(Ch)(χ∘h) for every h: the power-iteration optimum already satisfies the constraint, and imposing it changes nothing. PROVED.
- The inversion min also gave no change. INFERENCE: the iterates from h = 1 stay inversion-symmetric; not checked separately.
- **Consequence.** The halving identities are a symmetry (redundancy) of L. They could shrink the state space (about half the states are determined by partners) but cannot lower ρ_j.
  - Improving γ ≤ 1.07341 still needs larger j or non-cell-constant h.
  - The queue item's "falsification: constrained ρ larger" could not occur: with the min form M ≤ L, so ρ_M ≤ ρ_L always. The real outcome is ρ_M = ρ_L.

**Item 70: σ through the overlap formula; the slow mode is the single dilation state (VERIFIED numerics, `experiments/e127_sigma_overlap.py`, law14, θ = ½).**
- Identity check: R₁₄ = (2/3)L₁₄ = 2Σ_{j≤10}4^{−j}K₁₃(T_j) = 0.470254, equal to the direct value to 6 digits. VERIFIED.
- Per-j limits (Aitken on m = 11..13):
  - K(T₁ = 4Z+1) ≈ 0.7399;
  - K(T₂) = 0.47327, K(T₃) = 1.23703 (both converged to 4–5 digits);
  - j = 4..10 converged to about 3 digits, with weights ≤ 8e−3.
- **σ ≈ 0.47671 ± 0.00144** (heuristic error bar from triple-to-triple Aitken drift), consistent with item 56's 0.476. The pre-registered inconsistency did not occur.
- **Break-test of the error bar.** Almost all of the uncertainty is in j = 1.
  - K_m(4Z+1), m = 2..14: 0.6939 … 0.7281. The increments d_m shrink with ratio ≈ 0.90.
  - For m ≥ 8 a power law d_m ∝ m^{−1.09} fits better (residual 1.75e−3) than a geometric one (3.87e−3).
  - m·d_m = 0.0165, 0.0167, 0.0165, 0.0161 for m = 11..14: flat to slightly falling, so harmonic (log) growth is not excluded at this depth.
  - The power-law extrapolation would give K_∞(4Z+1) ≈ 0.91 and σ ≈ 0.56; that extrapolation is fragile.
  - Conclusion: **the overlap route adds no precision over item 56**, whose m ≤ 17 data show m·D_m falling.
- **Structural finding (INFERENCE from data; the decomposition itself is PROVED).** At m = 14, the j = 1 term contributes ½·d₁₄ ≈ 5.7e−4 of D₁₄ = 6.39e−4, about 90%. The j ≥ 2 terms are already converged.
  - With K(4Z+1) = θK(2Z+1) (item 59), **whether σ is finite is, numerically, the question whether the dilation pair density K_m(2Z+1) = 3^m P(U′ ≡ 2U) converges.**
  - Pratiher's Conj 5.7 (s_k → 0.47) thus concentrates on one pair state.

**Item 72: the sign of D_n is a transient, not a phase marker; the slow mode is smooth across θ = ½ (VERIFIED numerics; INFERENCE in the reading). [Partly CORRECTED by item 74: the 0.52 leg of the rate claim is withdrawn.]**
- New law dumps from e90 (θ = 0.48, 0.52, 0.55; N = 14, plus N = 16 for 0.52 and 0.55), each under run_capped. R, D from e110c.
- θ = 0.52: D_m = −4.3e−4, −2.0e−4, −4.8e−6, then **+9.1e−5, +1.0e−4, +1.31e−4, +1.32e−4, +1.30e−4** (m = 9..16). The sign changes at m ≈ 12.
- θ = 0.55: D is negative through m = 15 (−4.4e−6) and **+5.4e−6 at m = 16**.
- θ = 0.6: still negative at m = 14 (ratio ≈ 0.5).
- θ = 0.48: positive throughout, ratio ≈ 0.91.
- **So item 72's hypothesis "D_n changes sign at exactly θ = ½" is FALSIFIED.** Above ½, D_n is a fast negative mode (ratio ≈ 0.5) plus a slow positive mode. The crossing level grows with θ (m ≈ 12 at 0.52, 16 at 0.55, > 14 at 0.6). The heuristic "R increasing ⟺ no L² density" is wrong at finite depth.
- **The slow mode lives in the dilation state at every θ tested.** Increments of K_m(4Z+1):
  - θ = 0.48: ratio ≈ 0.90 (m = 10..14);
  - θ = 0.5: ≈ 0.91;
  - θ = 0.52: rises to a peak of +2.55e−4 at m = 14, then falls with ratio ≈ 0.91–0.96;
  - θ = 0.55: turns positive at m = 15;
  - 16Z+5 instead shows a period-2 oscillation with |ratio| ≈ 0.4–0.5 (a negative-eigenvalue mode).
- **Reading (INFERENCE).** The slow decay ≈ 0.9 at θ = ½ is not specific to the critical point: it has the same rate at θ = 0.48 and 0.52, where nothing critical is expected. This weakens item 70's harmonic (log-growth) alternative at ½ and supports a geometric slow mode of rate ≈ 0.9 near ½, hence σ finite.
  - Not a proof: a mode can turn marginal at exactly ½.
  - The L² density at 0.52 is itself unproved.

**Item 73: where the slow drift enters the dilation state (VERIFIED numerics, `experiments/e128_inflow_drift.py`, θ = ½, law14; PARTIAL).**
- The split D_m(2,0) = (3/4)D_{m−1}(2,0) + [hh + E + F]_m holds to ≤ 4e−9 for m = 6..14. VERIFIED.
  - hh = θ²·D_m(2,1).
  - E = θ(1−θ)·3^m P(3U′ ≡ 2U+2): the mixed φ₁/h branch, a slope-3 relation.
  - F = θ(1−θ)·3^m P(U′ ≡ 6U−1).
- At m = 14 the values are D = 1.45614, self = 1.09038, hh = 0.09233, E = 0.13245, F = 0.14097.
- **Increments at m = 10..14:**
  - dD = 3.37, 3.01, 2.78, 2.53, 2.30 (×10⁻³), ratio ≈ 0.91;
  - inflow dI = 6.4, 4.8, 5.2, 4.5, 4.0 (×10⁻⁴), ratio ≈ 0.88;
  - E carries most of it: dE = 8.1, 5.2, 4.5, 3.7, 3.0 (×10⁻⁴; about 75% of dI at m = 14);
  - hh about +9e−5;
  - F's drift has died out (|dF| < 1e−5 for m ≥ 13).
- **Mechanism (PROVED algebra plus data).** dD_m = (3/4)dD_{m−1} + dI_m. A slow ratio r ≈ 0.91 needs dI_m ≈ (r − 3/4)·dD_{m−1} ≈ 0.16·dD_{m−1}, which is what is observed (4.0e−4 vs 0.16·2.53e−3 = 4.0e−4).
  - The 3/4 self-loop only amplifies the inflow drift, by 1/(1 − 0.75/r) ≈ 5.7. It does not create it.
  - The pre-registered criterion ("dI ≤ ¼ dD ⟹ spurious") was mis-specified: what matters is whether dI decays slower than 3/4, and it does (≈ 0.88).
- **Obstruction to closing the system.** The drift carrier E is a slope-3 pair relation (3U′ ≡ 2U+2). The two-map form sends slopes to 3^{±1}·slope on mixed branches, so the "slope-class" system is an unbounded random walk in the 3-adic valuation of the slope.
  - There is no finite closed sub-system around 2Z+1. INFERENCE from the branch structure; a truncated-valuation version would need a tail bound.
  - So the 0.9 rate cannot be read off a finite set of named states. It is a spectral quantity of the full pair operator (item 74).
- θ = 0.52 at N = 16 exceeded the 1.5 GB cap and was killed cleanly; it was not rerun, since θ = ½ suffices here.

**Item 74: the slow rate is stable below and at ½ but unresolved above (VERIFIED numerics, `experiments/e129_prony_slow.py`; CORRECTS part of item 72's reading).**
- 2-mode Prony on the increments of K_m(4Z+1), sliding windows of 4:
  - θ = 0.48 (m ≤ 14): slow root 0.890, 0.903, 0.904;
  - θ = ½ (m ≤ 14): 0.909, 0.915, 0.904.
  - Least-squares 2- and 3-mode fits at ½ (m ≥ 6, 7, 8) give 0.926, 0.919, 0.911, 0.918, 0.914, 0.914.
  - **A stable real slow eigenvalue ≈ 0.91 at θ = ½ and ≈ 0.90 at θ = 0.48.** VERIFIED (data); INFERENCE that it is a spectral quantity.
- θ = 0.52 (m ≤ 16): the window roots drift (0.937 & 0.514, then 0.850 ± 0.192i, then 0.773 ± 0.070i). Least-squares fits collapse to a **near-double root ≈ 0.77–0.81** (2-mode m ≥ 10: double 0.791, rms 5e−6 against a signal of about 2.4e−4).
  - The data fit an (a + bm)·r^m bump with r ≈ 0.79 (sign change at m ≈ 10, peak at m ≈ 14) or a slowly rotating complex pair.
  - The m = 15, 16 ratios 0.955, 0.915 are the falling side of that bump, **not** the ½-mode.
- θ = 0.55: the increments are too small (≤ 1.4e−5) and the fits are unstable (complex, drifting). No rate is extractable; float32 effects are possible at this size.
- **Correction to item 72.** "The slow mode has the same rate ≈ 0.9 at θ = 0.48, 0.5, 0.52" is withdrawn for 0.52: the pre-registered falsification ("Prony rate drifts with m") fired there.
  - What stands: the D_n sign flip above ½ is a transient (data unchanged), and the rate is stable at 0.48 and ½.
  - So the argument "the ½-mode is not critical, hence geometric, hence σ finite" loses its 0.52 leg. It now rests on stability at ½ and 0.48 only, i.e. one side of the transition. Downgraded to weak INFERENCE.
- **Open.** Whether the slow eigenvalue r(θ) is continuous through ½. A jump from ≈ 0.91 at ½ to a double ≈ 0.79 at 0.52 would itself be a signature of criticality. Settling it needs m ≥ 18 at θ ∈ (0.5, 0.52] or an operator-spectral computation, not fits.

**Item 75: finite-depth coarse-grainings cannot see the slow mode (PROVED, short; VERIFIED `experiments/e130_cell_spectrum.py`).**
- T_j is the cell-averaged pair operator at depth j: L on the refinements mod 3^{j+1}, then the average over the 9 refinements of each cell.
- Check at θ = ½, j = 3. T_j^m 1 at 4Z+1 and at the diagonal reproduces the law values for m ≤ 3: 0.666667, 0.693878, 0.703030 and 1.666667, 2.142857, 2.604432. VERIFIED.
- For m = 4, 5 it **stays at** 0.703030 / 2.604432 = K₃, Q₃.
- **Reason (PROVED).** The average of K_m(ψ) over ψ in a cell mod 3^j equals K_j(cell). Indeed Z′ − αZ mod 3^j depends only on α mod 3^j, and summing 3^m P(Z′ − αZ ≡ β′ mod 3^m) over the β′ ≡ β (mod 3^j) gives 3^j P(Z′ − αZ ≡ β mod 3^j).
  - So the averaged dynamics are stationary after j steps. Its non-trivial spectrum (top: 1; then 0.8057 (double); 0.5166 (double); 1/3; …) only describes the levels m ≤ j.
- **Pre-registered falsification fired, for a structural reason.** At j = 3 there is no eigenvalue within 0.02 of 0.91; the nearest real one is 0.8057. Going to j = 4 would not change this, so it was not run.
- The slow mode is a statement about the **increments**. By linearity they obey d_m = K_m − K_{m−1} = L d_{m−1}, and d_m has resolution exactly 3^m.
  - On the diagonal, R_m (θ = ½) is the Fourier shell energy Σ_{|ξ| = 3^m}|μ̂(ξ)|².
  - The 0.91 rate is therefore the asymptotic decay of D_m = shell(m) − shell(m−1). That is a property of L on functions of increasing resolution, not an eigenvalue of any fixed finite truncation.
- **Consequence for item 74's open question.** Continuity of r(θ) through ½ can only be tested by deeper exact laws (item 76), not by finite-depth spectra.

**Item 76: θ = 0.51 at N = 17; the "bump" form also fits θ = ½, and r(θ) looks continuous (VERIFIED numerics; INFERENCE in the reading).**
- law17 at θ = 0.51 (e90, peak 0.89 GB under cap). e110c gives R, D; e129 in f32 mode (float32 storage, float64 accumulation) gives the K increments.
  - f32 mode validated on law16 at 0.52: it reproduces the float64 increments to 3–4 digits.
- θ = 0.51:
  - D_m = +4.2e−6, 1.37e−4, 2.76e−4, 3.34e−4 (peak at m = 12), 3.02, 3.10, 2.86, 2.67, 2.41 (×10⁻⁴), for m = 9..17.
  - K(4Z+1) increments plateau at about 6.3e−4 (m = 10–12), then fall with ratios **0.956, 0.935, 0.912, 0.893, 0.883**, steadily decreasing.
- **Model fits** (rms relative to the maximum increment):

| data | geometric r (rms) | (a+bm)r^m: r (rms) | a/(m+c) (rms) |
|---|---|---|---|
| 0.51 K(4Z+1), m ≥ 11 (7 pts) | 0.933 (0.037) | **0.794 (0.001)** | (0.044) |
| 0.51 R, m ≥ 11 | 0.970 (0.066) | **0.795 (0.032)** | (0.067) |
| ½ K(4Z+1), m ≥ 9 (6 pts) | 0.912 (0.006) | 0.905 (0.006) | (0.010) |
| ½ R, m = 13..17 (5 pts) | 0.913 (0.013) | **0.803 (0.007)** | (0.018) |

- **Pre-registered outcome.** 0.51 shows the bump with r ≈ 0.79, which was the "jump" branch. But the re-fit shows that **the θ = ½ data are equally or better described by the same (a+bm)·r^m form with r ≈ 0.80**.
  - The "stable 0.91 ratio" at ½ is then the slow approach r·(m+1+c)/(m+c) of a Jordan-type mode.
  - So the jump reading is not forced. The simplest consistent picture is **one slow mode with r(θ) ≈ 0.80 (½), 0.795 (0.51), 0.79 (0.52), continuous through ½**. INFERENCE: 5–7 data points per fit, 3 parameters.
- **Coincidence to test.** The depth-3 cell operator T₃ has a (semisimple) double eigenvalue **0.8057 (½), 0.7961 (0.51), 0.7860 (0.52), 0.7532 (0.55)**, tracking the fitted r closely.
  - Caveats: the cell spectra are nested and not stable in j (the top sub-unit eigenvalue is 1/3 at j = 2 and 0.806 at j = 3). A semisimple double eigenvalue gives no (a+bm) bump in a single coordinate. Item 75 showed finite-depth T_j cannot carry the shell dynamics.
  - So this may be a coincidence (item 78).
- **σ.** Both readings are finite: R₁₇ plus the Jordan tail (r = 0.803) gives σ ≈ 0.4747; the geometric tail (0.913) gives 0.4768. Range **σ ∈ [0.474, 0.477]**, consistent with Pratiher's 0.47. The log-growth model has the worst rms in every row.
- law17 was deleted afterwards, as pre-registered.

**Item 77: independent cross-check against Pratiher's Table 4 (SOURCED: arXiv:1608.03600 v9, HTML, read via a fetch agent; VERIFIED comparison).**
- Their numerics:
  - c_k = 3^kΣπ_k², s_k = c_k − c_{k−1}, for k = 1..16;
  - exact rationals for k ≤ 5;
  - beyond that, iteration of π_k = ½R(μ_k + π_k) "to absolute accuracy 10⁻²³ per atom", an independent and higher-precision pipeline than our float32 e90 law.
- Comparison for k = 6..14:
  - our c_k matches all 6 printed decimals (|Δc| ≤ 4.8e−7, within print rounding);
  - our s_k = R_k matches all 5 printed decimals (|Δs| ≤ 4.9e−6, within rounding);
  - k = 15, 16 match from item 56 (0.470828 / 0.47083, 0.471352 / 0.47135).
  - **The pre-registered falsification (disagreement > 1e−5) did not fire.** Our float32 pipeline is validated against an independent one to the printed precision.
- Their table stops at k = 16 with s to 5 decimals. The increments (about 5e−4) have only 2 significant digits there, so their data cannot independently resolve the slow rate (items 74/76). No new information on σ.
- Other details (SOURCED): Corollary 5.9(c) gets γ ≤ 1.1447 from c₁₆ ≤ 8.6850 by submultiplicativity. Their prose fit is c_k ≈ 0.47k + 1.2. Conj 5.7 states s_k → σ ≈ 0.47. Our CAP γ ≤ 1.07341 (item 55) stands as the sharper bound in our notes.

**Item 78: the T₃ match was a coincidence of depth; cell spectra close their gap at every θ (VERIFIED, `experiments/c/e131_cellop.c` + `e131_cell_arpack.py`, matrix-free C matvec + ARPACK).**
- Validation:
  - at j = 3 the DLL reproduces e130's dense spectrum exactly;
  - at j = 4 (4374 cells), T^m 1 reproduces K₄(4Z+1) = 0.707042 and Q₄ = 3.068646, then stays fixed (item 75).
- **Top eigenvalues at j = 4** (each sub-unit one is double):
  - θ = ½: 1, **0.97367**, 0.90267, 0.80565, 0.70152, 0.60312, 0.51658, 0.44345, 0.38294, 1/3, 0.29277;
  - θ = 0.52: 1, **0.97038**, 0.89153, 0.78603, 0.67562, 0.57386, 0.48637;
  - θ = 0.55: 1, **0.96457**, 0.87228, 0.75324, 0.63379, 0.52808, 0.44036.
- The spectra are nested: Spec T_{j−1} ⊂ Spec T_j (0.80565 and 0.51658 recur from j = 3).
- **Pre-registered falsification fired.** A new, larger eigenvalue appears at j = 4: the top sub-unit value is 1/3 → 0.806 → 0.974 for j = 2, 3, 4. So item 76's "T₃ double eigenvalue ≈ fitted slow rate" was a coincidence of depth.
- **My follow-up hypothesis is also FALSIFIED.** I guessed that the cell spectra accumulate at A₂ = 3Σp², which would make the spectral gap close only at θ = ½. In fact the top sub-unit eigenvalue at j = 4 exceeds A₂ at θ = 0.52 (0.970 > 0.947) and at 0.55 (0.965 > 0.871). It is nearly θ-independent.
- **Reading (INFERENCE).** The cell-averaged operator has Perron eigenvalue 1 (its fixed point is K_j). Its gap 1 − λ₂ = 0.667, 0.194, 0.026 shrinks with j at all θ.
  - This is the "slow mixing on finer cells" phenomenon, akin to Pratiher's linear-in-k mixing times (Cor. 5.9, SOURCED). It has nothing to do with the critical point or with the shell rate of item 76.
  - Finite-depth spectra are a dead end for σ; the route closes here.

**Item 79: R₁₈ at θ = ½, pre-registered test: the Jordan reading wins (VERIFIED, `experiments/e132_R18.py`, law17, f32 storage with float64 accumulation).**
- Route: the even-letter branch gives μ₁₈ on 1 + 3ℤ from μ₁₇, so R₁₈ = (2/3)·3Σ_j p_{2j}K₁₇(T_j) needs only law17 (PROVED, item 63's identity). Truncation at j ≤ 15 leaves a last term of 2.7e−9.
- Validation:
  - the same route at n = 17 gives R₁₇ = 0.4718202 (item 56: 0.471820);
  - Q₁₆ = 8.6849485 (Pratiher's c₁₆ = 8.684948);
  - Q₁₇ = 9.1567688 (new; c₁₇).
- **Result: R₁₈ = 0.4722335, so D₁₈ = 4.133e−4** (ratio 0.882).
- **Scoring against the predictions committed in 8518e7c:**
  - Jordan (a+bm)r^m, r = 0.8028: R₁₈ = 0.472232, a miss of **1.5e−6** (inside the 3e−6 tolerance). **Passes.**
  - Geometric, r = 0.9134: 0.472255, a miss of **2.2e−5**. **Rejected.**
  - Harmonic (D₁₇·17/18): D₁₈ = 4.43e−4, a miss of 3e−5. **Rejected, the worst of the three.**
- Refit on m = 13..18:
  - Jordan r = 0.8041 (rms 0.006) vs geometric 0.908 (rms 0.016);
  - **σ ≈ 0.4747** (m ≥ 13 fit) to 0.4751 (m ≥ 14);
  - new prediction under the Jordan fit: D₁₉ = 3.62e−4.
- **Status.** This is a genuine out-of-sample confirmation of the Jordan-type slow mode with r ≈ 0.80, continuous with θ = 0.51/0.52 (item 76). It supports s_k → σ ≈ 0.475 (Pratiher's Conj 5.7: 0.47).
  - Still INFERENCE, not proof: one out-of-sample point, a 3-parameter model, and no mechanism yet for the double root.
  - The (a+bm) form needs a Jordan block or two nearly equal rates in the shell dynamics. Its origin is open.

**Item 81: LEAN Marginal.lean (core Lean; axioms propext, Classical.choice, Quot.sound).**
- `lift_count`: for b < n and k > 0, #{t < k : x mod nk = b + nt} = [x mod n = b]. This is the finite core of item 75's "averaging K_m over a depth-j cell gives K_j" (n = 3^j, k = 3^{m−j}).
- Helpers `cnt_zero` and `cnt_one`; two decide-checked examples.

**Item 83: LEAN EvenLetter.lean (core Lean; axioms propext, Quot.sound). This is the arithmetic of item 79's route.**
- `two_pow_mod_three`: 2^a mod 3 = 1 if a is even, else 2. `two_pow_one_iff`: 2^a ≡ 1 (mod 3) ⟺ a is even.
  - So 2^{−a}(3y+1) ≡ 1 (mod 3) exactly for even letters a, which is how μ_n restricted to 1 + 3ℤ comes from μ_{n−1}.
- `three_dvd_four_pow_sub`: 4^j ≡ 1 (mod 3).
- `even_preimage`: 2^{2j}(1+3y) − 1 = 3(4^j y + (4^j − 1)/3). This is the affine map T_j in the overlap formula.
- Together with LadderL2/TwoBranch, the integer and modular steps of R_n = (2θ/(1+θ))·3Σ_j p_{2j}K_{n−1}(T_j) are now machine-checked. The measure-theoretic bookkeeping stays in prose.

**Item 80: R₁₉ at θ = ½, second pre-registered test (VERIFIED, `experiments/e133_R19.py`: one exact pair-operator step on law17 plus the overlap formula).**
- Route: K₁₈(αz+β) = 3Σ_{b,b′}p_b p_b′·1[3 ∣ c]·K₁₇(α2^{b′−b}, c/3), with c = α2^{b′−b} + 2^{b′}β − 1 (PROVED, from Z = 2^{−b}(3Y+1)).
  - Letters are truncated per j so the dropped weight × 3w_j × Q₁₇ < 2e−8; the total truncation error is ≤ 3e−7 (it uses K ≤ Q, `pair_le_diag`).
  - 1129 correlations of 3¹⁷ arrays, 83 min capped, peak 1.43 GB.
  - Validation of the route one level down: R₁₅ = 0.4708278 (item 56: 0.470828); K₁₄(4Z+1) = 0.7280688 (direct: 0.728069).
- **Result: R₁₉ = 0.4725926, so D₁₉ = 3.591e−4.** Per-j values: K₁₈(4Z+1) = 0.7315248, K₁₈(T₂) = 0.4735143, K₁₈(T₃) = 1.2371585.
- **Scoring against the predictions committed in 4f6d834** (tolerance 3e−6, as in item 79):
  - Jordan 3.620e−4: miss 2.9e−6, **pass (barely)**;
  - two-rate (3p₁² ⊗ 0.840) 3.625e−4: miss 3.4e−6, a marginal fail;
  - geometric 3.75e−4: miss 1.6e−5, **rejected again**;
  - harmonic (D₁₈·18/19 = 3.92e−4): miss 3.3e−5, **rejected again**.
- The observed D decays slightly faster than both surviving fits. The ratios D_m/D_{m−1} for m = 15..19 are 0.897, 0.914, 0.895, 0.882, **0.869**, steadily decreasing: the falling side of an (a+bm)r^m bump, not a fixed geometric ratio.
- Refit on m = 13..19 (or ≥ 14, ≥ 15):
  - Jordan r = 0.80 / 0.81 / 0.78, σ = 0.47466 / 0.47480 / 0.47449;
  - two-rate r₂ = 0.84 / 0.85 / 0.81, σ = 0.47473 / 0.47488 / 0.47451;
  - geometric r = 0.90, σ ≈ 0.4757–0.4761, rms 2–25× worse.
- **σ ≈ 0.4747 ± 0.0002** (spread of the surviving models; INFERENCE). Next-level predictions: D₂₀ ≈ 3.10–3.17e−4.
- New exact data at θ = ½: c₁₈ = 9.6290023, c₁₉ = 10.1015949 (c₁₇ + R₁₈, + R₁₉).

**Item 82: the two-rate mechanism survives its falsification test (VERIFIED, `experiments/e134_inflow_rate.py`; INFERENCE in the reading).**
- Exact split (item 73): dD_m = 3p₁²·dD_{m−1} + dI_m with D_m = K_m(2Z+1). So the inflow increments dI_m are determined by D alone.
  - At θ = ½ I used D₉..D₁₇ from law17 (f32, chunked) and **D₁₈ = K₁₈(4Z+1)/θ = 1.4630496** from item 80 (halving identity).
  - Consistency: K₁₄(2Z+1) = 1.4561377 matches item 73. D₁₈ continues the dD trend, an independent check of e133.
- **θ = ½** (r₁ = 3p₁² = 0.75):
  - dI_m (m = 13..18) = 4.48, 3.96, 3.38, 2.83, 2.43, 2.00 (×10⁻⁴);
  - **ratios 0.854, 0.885, 0.852, 0.839, 0.856, 0.827**, about constant at 0.85 ± 0.02, with a possible mild downward drift;
  - dD ratios 0.911, 0.907, 0.897, 0.888, 0.883, 0.874, falling towards the inflow rate, as a 0.75 ⊗ 0.85 convolution predicts.
- **θ = 0.52** (r₁ = 0.6912, law16): dI ratios 0.818, 0.862, 0.819, 0.811, about 0.82. dD shows the bump, positive since m ≈ 10 and peaking at m = 14.
- **Pre-registered falsification ("dI ratios drift or far from 0.84") did not fire** at the ±0.02 noise level (dI error about 2e−6 from float32). The possible slow drift (0.885 → 0.827) is the remaining risk: it could signal a further nested convolution inside the inflow.
- **Reading (INFERENCE).** The slow mode of s_k is the dilation self-loop 3p₁² convolved with an inflow of rate r₂(θ) ≈ 0.85 (½), 0.82 (0.52).
  - Because r₂ > 3p₁², the true asymptotic rate of D_n is **r₂ ≈ 0.85 at θ = ½, geometric**. Items 76/79/80's "(a+bm)r^m with r ≈ 0.80" is the near-coincident-rate proxy of this two-rate sum (0.75 and 0.85).
  - Both give σ ≈ 0.4747 ± 0.0002. r₂(θ) looks continuous through ½, so nothing critical shows up in the slow mode.
  - The j = 1 term ¼·dD₁₈ = 3.53e−4 carries 98% of D₁₉ = 3.59e−4.
- Open: what fixes r₂? The inflow is mostly the slope-3 mixed branch E (item 73). Its own decay presumably comes from a further self-loop or convolution: one more level of the same localization.

**Item 84: σ and the intercept with tail control (INFERENCE; data VERIFIED). [Error bar CORRECTED by item 88: ±0.0002 → ±0.002.]**
- Data: c₁₂..c₁₆ (Pratiher = ours, item 77), c₁₇ = 9.1567688 (ours), c₁₈ = 9.6290023, c₁₉ = 10.1015949 (items 79/80).
- Tails Σ_{m>19}D_m come from the surviving models (Jordan, two-rate with r₁ = 3/4), fitted on m ≥ 13/14/15:
  - **σ ∈ [0.47449, 0.47488]**, i.e. **σ = 0.4747 ± 0.0002** (model spread);
  - **intercept C = lim(c_k − kσ) ∈ [1.065, 1.077]**, so asymptotically **c_k ≈ 0.4747k + 1.07**.
- Model-free check: c_k − 0.4747k = 1.1065, 1.0970, 1.0897, 1.0823 at k = 12, 14, 16, 19. It decreases with shrinking steps towards about 1.07, consistent.
- **Self-correction of the pre-registered criterion.** "Drift of c_k − kσ < 1e−3 over k = 12..19" was mis-specified. That drift equals Σ(R_k − σ) ≈ 0.024 for any σ, because R_k < σ there. The consistent test is the extrapolated-intercept agreement across models, which holds to ±0.006.
- **Pratiher's prose fit c_k ≈ 0.47k + 1.2 (SOURCED)** is a coarser fit with a lower slope (their c₁₆ − 0.47·16 = 1.165). Not a contradiction.
- **Conservative bounds (weak INFERENCE).**
  - Lower: σ ≥ R₁₉ = 0.47259 if D_m stays positive; it has been positive for every m ≥ 8 at ½.
  - Upper: about 0.4761 (the geometric tail with the slowest observed ratio, already rejected out-of-sample).
  - So σ ∈ [0.4726, 0.4761] conservatively, and 0.4747 ± 0.0002 model-best.

**Item 85: the inflow chain into the dilation state; no self-loop fixes r₂ (PROVED identities, VERIFIED to ≤ 2e−9, `experiments/e135_inflow_chain.py`, law17, θ = ½).**
- **Derivation** (two-map form, Z at level m, Z′ at level m−1). Let E_raw = 3^m P(Z ≡ (3Z′−1)/2), so that E = θ(1−θ)E_raw.
  - **E_raw = θ·G_m**, with G_m = 3^m P(Y ≡ 3Z′ − 1). The φ₁ branch of Z would need 3(Y − Z′) ≡ −2 (mod 3), which is impossible.
  - **G_m = 3(1−θ)·K_{m−1}(2Z−1) + θ·H_m**, with H_m = 3^m P(W ≡ 6Z′ − 2). Here Y = (3W+1)/2 gives W ≡ 2Z′ − 1 at level m−1, and Y = W/2 gives H.
  - **K(2Z−1) = θ·K(Z−1)** (halving, β ≡ α mod 3), the translation state.
  - All three residuals are ≤ 2.3e−9 for m = 10..17. VERIFIED.
- So the drift reaches 2Z+1 along translation (Z−1) → 2Z−1 → G → E → dilation (2Z+1), plus side inflows (H, hh, F).
- **E has no self-loop.** Pre-registered falsification: "if r₂ comes from an E self-loop, c_E is within 0.02 of 0.85". It fires. There is no such loop, and E simply inherits its rate from upstream.
- Increment ratios (m = 12..17):
  - E and G: 0.824, 0.806, 0.815, 0.826, 0.821, i.e. **0.82 ± 0.01**;
  - K(Z−1): **0.805, 0.872, 0.810, 0.858, 0.822**, a period-2 alternation (a negative-eigenvalue component) around about 0.84;
  - K(2Z+1): 0.911 → 0.883, still falling (item 82).
  - The total inflow dI's ratio of about 0.85 (item 82) is a mix of E's ≈ 0.82 with slower hh/F parts.
- **Reading (INFERENCE).** Each link of the chain inherits its rate from the next. The states do not close (item 73: the slope-valuation walk). So r₂ is a collective spectral quantity of the shell dynamics d_m = L d_{m−1} (item 75), not attributable to a single loop. The next tool is a multi-state mode decomposition (item 86), not further hand localization.

**Item 86: multi-state DMD of the shell increments (VERIFIED numerics, `experiments/e136_dmd.py`, law17, θ = ½, 41 states, m = 9..17; PARTIAL).**
- **A robust eigenvalue 1.000 appeared, from my state-set error.** The pure dilations K(2z), K(4z), K(8z) have non-decaying increments 0.2363, 0.1188, 0.0594 ≈ θ^k R_m.
  - Reason: Z = Y/2 with probability θ, so K(2^k z) contains θ^k Q_m plus decaying parts. That is the diagonal's linear growth leaking into its h-images (INFERENCE from the branch structure; the numbers match θ^k R₁₇ to 0.2%).
  - These states should have been excluded along with the diagonal.
- **Without them (38 states):**
  - amplitude-weighted DMD: leading eigenvalue **0.797–0.812**, stable across all windows (m₀ = 9..12) and ranks 2–6;
  - row-normalized DMD (each state scaled to unit maximum): **0.84–0.86** at rank ≥ 3 (ranks 1–2 unstable, 0.80/0.91);
  - single-state ratios at m = 17 range over 0.73–0.95.
  - So **several modes with rates 0.78–0.9 coexist and m ≤ 17 is pre-asymptotic.** The leading decaying shell eigenvalue lies in about [0.80, 0.86], with the value depending on weighting.
- **Scoring:**
  - leading eigenvalue 0.84 ± 0.03: amplitude DMD at the lower edge (0.81), normalized DMD inside. **Borderline pass.**
  - negative mode near −0.4 to −0.5: it appears only at high rank and wanders (−0.40 to −0.77). **Not robustly identified.**
  - falsification clause (instability or leading > 0.9): the leading eigenvalue is stable within each weighting but differs between weightings, and the subleading spectrum is unstable. **The finite-state linear picture is adequate only for the leading rate, to ±0.03.**
- Consequence: consistent with E ≈ 0.82 and dI ≈ 0.85 (items 82/85). Nothing in the DMD suggests a decaying mode with rate > 0.9, so the σ extrapolations (validated out-of-sample, items 79/80) stand.

**Item 87: LEAN EChain.lean (core Lean; axioms propext, Quot.sound).**
- `e_phi1_empty`: 3y + 1 ≠ 3z′ − 1 + 3k (E's φ₁ branch is empty).
- `g_phi1_branch_mod`: 3w + 1 = 6z′ − 2 + 2(3t)k ⟹ w = 2z′ − 1 + 2tk (the slope-2 state one level down).
- `g_h_branch`: the H state.
- These are the integer cores of item 85's chain identities.

**Item 88: a backtest of the σ protocol at θ = ½ FALSIFIES the ±0.0002 error bar (CORRECTION to items 80/84).**
- Change of plan, recorded: instead of the θ = 0.6 proxy, I backtested at θ = ½ itself. That is stronger and needs no compute.
  - Fit each model on m = M−5..M only, extrapolate σ, and compare its D predictions for M+1..19 with the known values.
  - R₉..R₁₆ come from law14/17 (they agree with Pratiher to 6 digits); R₁₇..R₁₉ from items 56/79/80.

| cutoff M | σ Jordan | σ two-rate | σ geometric | max |D_pred − D_obs| over M+1..19 (J / T / G) |
|---|---|---|---|---|
| 14 | 0.47334 | 0.47341 | 0.48727 | 9.2e−5 / 8.6e−5 / 1.9e−4 |
| 15 | 0.47375 | 0.47377 | 0.48240 | 6.0e−5 / 5.9e−5 / 1.4e−4 |
| 16 | 0.47489 | 0.47510 | 0.47756 | 5.3e−6 / 5.7e−6 / 5.7e−5 |
| 17 | 0.47650 | 0.47688 | 0.47650 | 3.1e−5 / 3.5e−5 / 3.1e−5 |
| 18 | 0.47470 | 0.47479 | 0.47645 | 2.7e−6 / 3.3e−6 / 2.7e−5 |
| 19 | 0.47479 | 0.47487 | 0.47573 | — |

- **The pre-registered falsification fired.** The surviving-model σ moves by up to 0.0035 between cutoffs, and by 0.0019 among M = 16..19.
  - At M = 17 the Jordan fit degenerates to the geometric one (b → 0).
  - Items 80/84's "σ = 0.4747 ± 0.0002" was the spread *between models at one cutoff*. That understates the extrapolation uncertainty about 10×.
- What survives:
  - the Jordan/two-rate models beat geometric out-of-sample at most cutoffs (M = 14, 15, 16, 18);
  - the σ estimates are not monotone in M, so no trend towards divergence;
  - all are finite.
- **Corrected statement (INFERENCE): σ ≈ 0.475 ± 0.002** (range of surviving-model estimates for M = 16..19: [0.4747, 0.4769]). Conservatively σ ∈ [0.4726, 0.477]. The intercept is correspondingly C ≈ 1.07 ± 0.04.
- **Lesson:** an error bar for an extrapolation needs a backtest across cutoffs, not only a spread across models.

**Item 90: positivity of D_k at θ = ½ has no structural reason; it is quantitative with a small margin (VERIFIED numerics, e128 on law14 at θ = 0.5/0.52/0.55; early levels from law14 marginals).**
- **Where the negative transient above ½ comes from.** The branch-resolved inflow (dhh, dE, dF) has the same shape at θ = 0.5, 0.52 and 0.55: dE > 0, dF < 0 early and decaying, total dI > 0 from m ≈ 8–10.
  - The sign of dD is decided by the **initial increments** of the dilation state, which then decay through the 3p₁² self-loop until the positive inflow wins.
  - dD₇ = +5.4e−3 (½), −8.0e−4 (0.52), −2.8e−3 (0.55).
- **Early levels of K_m(2Z+1):**
  - θ = ½: 4/3, 68/49 = 1.38776, 1.40606, …; dD_m > 0 for all m = 2..8 (+5.4e−2, +1.8e−2, +8.0e−3, …);
  - θ = 0.52: dD₂ = +2.4e−2, then **dD₃..dD₉ < 0**, positive again from m = 10;
  - θ = 0.48: positive throughout, larger.
  - So the sign of dD₃ flips at some θ₊ ∈ (0.50, 0.52). **θ = ½ is inside the positivity interval, not at its edge.**
- **Pre-registered outcome.** A positivity proof would have to be a quantitative inequality valid on an interval [·, θ₊), not a mechanism tied to criticality. The margin at ½ is small (dD₃ = 0.018 against a jump of about 0.022 between ½ and 0.52).
- **Caution.** The R-level increment D₇ at ½ is negative (s₇ < s₆, Pratiher; our e129). So "s_k monotone" is false and only eventual positivity (k ≥ 8, observed to k = 19) is on the table. Dilation-state positivity does not transfer to R directly: R also sums the j ≥ 2 states, whose early oscillations (period 2, item 72) cause the k = 7 dip.
- **Conclusion (INFERENCE).** A soft monotonicity route to s_k → σ is unpromising. The eventual positivity of the inflow (dI > 0 from m ≈ 8 at every θ tested) is collective, like its rate (item 85). Recorded as a dead end for a proof; useful as an empirical regularity.

**Item 91: no O(1) bound on s_k is known (to us); a precise sufficient condition, with supporting data.**
- **Literature check (SOURCED and our notes).**
  - Pratiher Thm 5.6 gives only submultiplicativity c_{a+b} ≤ c_a c_b (exponential bounds).
  - El Jaouhari's E_n ≤ 8n² (phase_diagram refs) corresponds to s_k = O(k) at best.
  - phase_diagram §1c lists "S_n ≤ C·n (OFF_n bounded)" as **open**.
  - No uniform O(1) upper bound on s_k exists in our sources. A wider search was not done (no new downloads this item).
- **Reduction (PROVED, short).** s_n = 2Σ_j 4^{−j}K_{n−1}(T_j), and T_j(z) − z = (4^j − 1)(3z+1)/3 with v₃(4^j − 1) = 1 + v₃(j) (lifting the exponent). So T_j is at 3-adic distance 3^{−v₃(j)} from the identity.
  - **If sup_m K_m(T_j) ≤ C·(1 + v₃(j)) for all j, then sup_n s_n ≤ 2C·Σ_j 4^{−j}(1 + v₃(j)) = 0.6984·C < ∞.**
  - This is the "uniform decorrelation" Γ_m(d) ≤ C(1 + v₃(d)) of phase_diagram §1c, in ladder-state form.
  - Any subexponential growth (≤ a^j with a < 4) would also do.
- **Data (VERIFIED, K₁₈(T_j) from item 80; j ≥ 11 accurate to about 1–2% because of the letter truncation there):**
  - v₃(j) = 0 (j = 1, 2, 4, 5, 7, 8, 10, 11): K ∈ [0.43, 0.86];
  - v₃(j) = 1 (j = 3, 6, 12): K ∈ [1.24, 1.52];
  - v₃(j) = 2 (j = 9): K = 2.11.
  - **Clean stratification by v₃(j), about 0.65 + 0.7·v₃(j)**, exactly the shape the condition needs. The near-diagonal ladder states inherit the diagonal's linear growth at the coarse scale 3^{−v₃(j)}: K(T_{3^v}) tracks Q at depth about v (cf. §1c, Γ(3^v) ≈ (2/3)S_v + const).
- **Caution.** Boundedness of s_k would not by itself give convergence. And proving the decorrelation bound is the hard part: it is a uniform-in-m mixing statement for pair densities, the same difficulty as before.

**Item 92: the linear-slope prediction FAILS, but a sharper pattern appears: the ladder comparison K(T_j) < Q_{v₃(j)} (VERIFIED on 17 values of j; CONJECTURE).**
- **Pre-registered (committed in eac38aa), computed from law17:**
  - K₁₇(T₁₈) (v₃ = 2): predicted 2.05 ± 0.3, observed **1.962**. Pass.
  - K₁₇(T₂₇) (v₃ = 3): predicted 2.75 ± 0.3, observed **2.361**. **Fail** (0.39).
  - K₁₇(T₈₁) (v₃ = 4): predicted 3.45 ± 0.4, observed **2.783**. **Fail** (0.67).
  - Also K₁₇(T₂₄₃) (v₃ = 5) = 3.269, K₁₇(T₅₄) = 2.312, K₁₇(T₉) = 2.112 (K₁₈(T₉) = 2.112), K₁₇(T₃) = 1.237.
  - The slope 0.7 per unit of v₃ is falsified. The growth flattens to about 0.4–0.5 per unit, comparable to σ.
- **New pattern.** K(T_j) − Q_{v₃(j)} for all 17 tested j (j = 1..12 at m = 18; j = 3, 9, 18, 27, 54, 81, 243 at m = 17):
  - v₃ = 0: −0.14 to −0.57;
  - v₃ = 1: −0.15 to −0.43;
  - v₃ = 2: −0.031 (j = 9), −0.181 (j = 18);
  - v₃ = 3, 4, 5: −0.24 to −0.29.
  - **All negative**, so K_m(T_j) < Q_{v₃(j)} throughout. Heuristic: T_j ≡ id (mod 3^{v₃(j)}) exactly, so the Fourier shells of depth ≤ v₃(j) contribute Q_{v₃(j)}, and the finer cross-shells contribute a bounded negative remainder (INFERENCE).
- **Ladder comparison conjecture.** sup_m K_m(T_j) ≤ Q_{v₃(j)} for all j ≥ 1 (θ = ½).
  - **Consequence (PROVED).** s_n = 2Σ_j 4^{−j}K_{n−1}(T_j) ≤ 2Σ_j 4^{−j}Q_{v₃(j)}. Using the table values and Q_v ≤ (5/3)^v (submultiplicativity) beyond, this is **≤ 0.6878**, since the weights Σ_{j: v₃(j) = v} 4^{−j} ≤ 2·4^{−3^v} kill any exponential growth of Q_v.
  - So the conjecture would give **S_n ≤ 0.688n + C, hence S_n = Θ(n) together with the proved lower bound (given Tao)**. It would not by itself give convergence of s_n.
- **Break-tests:**
  - (a) The analogous inequality is **false for general near-diagonal states**: K(4z) = 3.17 > Q₁ (the diagonal leak, item 86) and K(4z+3) = 2.77 > Q₁, where the distance to the identity varies with z. So it is specific to the exact-distance ladder states T_j, for which T_j(z) − z = (4^j−1)(3z+1)/3 has exact valuation v₃(j) for every z.
  - (b) j = 9 has margin 0.031 only. The values at m = 17 and 18 (2.11175, 2.11163) suggest convergence below Q₂ = 15/7.
  - (c) For m ≤ v₃(j), K_m(T_j) = Q_m ≤ Q_{v₃(j)} with equality at m = v₃(j) (exact, since T_j ≡ id mod 3^m), so the conjecture is tight there.

**Item 93: LEAN LTEStep.lean (core Lean; axioms propext, Quot.sound).**
- `four_pow_mod_nine`: 4^j mod 9 cycles 1, 4, 7.
- `nine_dvd_four_pow_sub_one_iff`: 9 ∣ 4^j − 1 ⟺ 3 ∣ j.
- `v3_exact_one`: v₃(4^j − 1) = 1 exactly when 3 ∤ j. Decide-checked: 4⁹ ≡ 1 (mod 27), 4³ ≢ 1 (mod 27).
- The full lifting-the-exponent statement v₃(4^j − 1) = 1 + v₃(j) for all j is a **GAP in Lean** (standard, PROVED on paper). The v₃(j) = 0 case, which covers 2/3 of the ladder weight, is machine-checked.

**Item 94: stress test of the ladder comparison conjecture. It survives at θ = ½ but FAILS at θ = 0.48 (VERIFIED, `experiments/e137_ladder_cmp.py`).**
- Tested: K_m(T_j) ≤ Q_{v₃(j)} for every m > v₃(j) (for m ≤ v₃(j) it holds with equality at m = v₃(j), item 92(c)). j = 1..40 plus j = c·3^v (c ∈ {1, 2, 4}, v ≤ 6), about 55 values.
- **θ = ½ (law17, m ≤ 17): no violation.**
  - Worst margin **+0.0202 at j = 9, m = 8**; asymptotic margin for j = 9 is +0.031.
  - All other j have margin ≥ 0.085 (minimum over m). Large-v₃ states (j = 81..2916) settle at margins of 0.24–0.29, i.e. K ≈ Q_v − 0.27 (item 92's pattern, now to v₃ = 6).
- **θ = 0.52 / 0.55 / 0.6 (law14): no violation.** Worst margins +0.046 / +0.060 (j = 9, m = 8) and +0.018 (j = 2916, m = 8).
- **θ = 0.48: VIOLATION.** K₈(T₉) exceeds Q₂ by **0.0272**, at the same binding spot (j = 9, m = 8).
  - float32 accuracy (about 1e−6) is far below these margins. The exact-rational check (c) was skipped as unnecessary at this size.
- **Reading.**
  - The conjecture is θ-dependent and holds on an interval of θ containing ½ (validity edge somewhere in (0.48, 0.5)). At ½ the margin is only 0.020, at one finite level (m = 8) of one state (T₉).
  - Like D-positivity (item 90), it is a **quantitative inequality with a small margin, not a structural one**.
  - It is still useful as a target: at θ = ½ it would give sup s_n ≤ 0.688. But a proof must be quantitative and θ-sensitive near ½; no soft argument can work, since the inequality fails at 0.48.
- **Possible repair (SPECULATION).** For θ < ½, Q_v grows like A₂^v, so a θ-uniform version should compare against a θ-adapted quantity. Not pursued.

**Item 95: the ladder comparison (binding state T₉) fails below θ_c ≈ 0.490 (VERIFIED, law10 at five θ).**
- min_{3 ≤ m ≤ 10}[Q₂ − K_m(T₉)] = −0.0272 (θ = 0.48), −0.0129 (0.485), **−0.0004 (0.49)**, **+0.0106 (0.495)**, +0.0202 (0.5). The minimum is always attained at m = 8.
- Linear interpolation gives **θ_c ≈ 0.4902**, inside the pre-registered (0.485, 0.495). Pass.
- So at θ = ½ the inequality has a finite margin: Δθ ≈ 0.01 and Δ ≈ 0.020 at the binding level.
- The margin profile in m is not monotone: 0.231, 0.199, 0.173, 0.099, 0.054, **0.020**, 0.037, 0.034 for m = 3..10 at ½. A bump at m = 8, then it rises to its asymptote of 0.031 (item 94).
- Consequence: any proof at ½ must resolve level m = 8 essentially exactly. A finite (CAP-type) computation for m ≤ m₀ would have to be combined with a tail argument for m > m₀ (item 96).

**Item 96: what a CAP route to sup s_n < ∞ at θ = ½ would need (note only; falsification first).**
- Needed, given the ladder comparison as the target:
  - (i) **Finite part.** Rigorous values of K_m(T_j) for m ≤ m₀, j ≤ j₀. Exact rationals are feasible to m₀ ≈ 10–12 (e118 machinery; 3^{12} states); directed rounding further. This would certify the conjecture on that finite box. Margins ≥ 0.020 make it robust.
  - (ii) **j-tail.** For j > j₀, K_m(T_j) ≤ Q_m (`pair_le_diag`) is useless for large m, since Q_m ~ σm. But the weights 4^{−j} with j > j₀ multiply it: 2Σ_{j>j₀}4^{−j}Q_m ≤ (2/3)4^{−j₀}·Q_m. This is still unbounded in m, so it does not close by itself.
  - (iii) **m-tail.** For m > m₀ one needs a uniform-in-m bound on K_m(T_j). This is the decorrelation statement; no tool in our notes supplies it.
- **Falsification of the hope that (iii) has a finite certificate.**
  - Item 75: any finite-depth (cell-averaged) linear operator is stationary after j steps, so it encodes only K_j, never K_m for m > j.
  - The sup-type certificates (e98/e101) bound growth *rates* (ρ_j ≥ 1 at ½; item 55 gives γ ≤ 1.0734), not O(1) bounds on increments.
  - So **(iii) cannot come from the existing finite-depth certificate technology**. A genuinely new ingredient is required, e.g. a quantitative mixing estimate in m (Tao-type decay of μ̂ on shells) strong enough to give uniform bounds on the fine-shell cross-correlations.
  - Status: OPEN, with no route in hand. INFERENCE: this is where the difficulty of Pratiher's Conj 5.7 lives.
- What *is* within reach: certify the inequality on a finite box (i), and the conditional theorem "ladder comparison ⟹ sup s_n ≤ 0.688" (PROVED, item 92).

**Item 97: exact-rational certification of the ladder comparison on the box m ≤ 9, j ≤ 30 at θ = ½ (CAP, finite box; `experiments/e138_exact_ladder.py`).**
- Exact laws μ_m for m ≤ 9 via e90's log-coordinate recursion in rationals. The closure G[T−1] = Σ_{a≤T}p_aν[…]/(1 − θ^T) is exact for geometric letters, and each level asserts Σμ_m = 1 exactly.
  - Exact Q_m = 1, 5/3, 15/7, 2.604431823, 3.068646232, 3.534161151, 4.000329912, 4.465821342, 4.931742463, 5.398401609, matching Pratiher's c_k to all printed digits.
- **Result: K_m(T_j) < Q_{v₃(j)} holds exactly for all j ≤ 30 and v₃(j) < m ≤ 9.**
  - Worst exact margin **+0.020149857881 at (j, m) = (9, 8)**, which agrees with the float32 pipeline (item 94: +0.02015) to better than 1e−6. The pre-registered float/exact disagreement did not occur.
  - Exact j = 9 profile, m = 3..9: +0.2308, +0.1994, +0.1725, +0.0994, +0.0535, **+0.0201**, +0.0374.
- Scope: this certifies the binding level m = 8 exactly. Beyond m = 9 the float pipeline (m ≤ 17, items 94/92) shows margins ≥ 0.020 everywhere tested, and the j = 9 asymptotic margin is 0.031.
- The conjecture for all m remains OPEN. The conditional theorem (conjecture ⟹ sup s_n ≤ 0.688) is PROVED, item 92.
- Runtime: level 9 in 6 s and the whole box in minutes, so extending to m = 11–12 is cheap (item 99).

**Item 98: a θ-uniform form exists, the "A₂-adapted ladder comparison", which unifies both regimes (VERIFIED for m ≤ 10, j ≤ 30 at 12 values of θ; CONJECTURE).**
- **Raw form K_m(T_j) ≤ Q_{v₃(j)}:**
  - fails below θ_c ≈ 0.490 (max K/Q_v = 1.012 at 0.48, 1.067 at 0.45, 2.15 at 0.4, … 733 at 0.1);
  - holds for θ ≥ ½: max ratio 0.9906 (½), 0.970 (0.55), 0.973 (0.6), 0.9953 (0.7), 0.9997 (0.8). As θ → 1, μ → Haar and both sides tend to 1, a natural degeneracy.
- **Adapted form: K_m(T_j) ≤ Q_{v₃(j)}·max(A₂, 1)^{m − v₃(j)}.**
  - Max ratio: 0.110 (θ = 0.1), 0.243 (0.2), 0.409 (0.3), 0.509 (0.35), 0.625 (0.4), 0.676 (0.42), 0.758 (0.45), 0.847 (0.48), 0.991 (½), and the raw values above for θ > ½.
  - **It holds at every θ tested.** The binding state is (j, m) = (27, 4) for θ ≤ 0.48 and θ ≥ 0.7, and (9, 8) in between.
- **Consequences, if it holds for all m (PROVED implications via the overlap formula, R_n = (2θ/(1+θ))·3Σ_j p_{2j}K_{n−1}(T_j)):**
  - θ ≥ ½: sup R_n < ∞. At ½ this gives S_n = Θ(n) (given Tao). For θ > ½ it gives an L² density, since sup R_n < ∞ ⟺ L² density there (phase_diagram).
  - θ < ½: R_n ≤ C·A₂^n·Σ_j p_{2j}A₂^{−v₃(j)}Q_{v₃(j)} = O(A₂^n), hence Q_n = O(n·A₂^n) and γ = A₂, i.e. **dim₂ μ_θ = 1 − log₃A₂, the conjectured L² dimension formula** (equivalently, ρ_off ≤ A₂ restricted to the ladder states).
  - So the one inequality would give the q = 2 column of the phase diagram at every θ.
- **Caveats (break-test):**
  - For θ ≪ ½ the test at m ≤ 10 is weak, because A₂^{m−v} is large. There the content is exactly the earlier open conjecture ρ_off < A₂ (CAP lower bounds ρ_off ≥ 1.920 at θ = 1/5 vs A₂ = 2, and ≥ 1.0115 at 21/50 vs 1.225, items 47/53, are consistent). Nothing new is gained there; it is a unified formulation.
  - Margins near ½ are small (0.0094 in ratio).
  - It is false for general near-diagonal states (item 92), so it is ladder-specific.

**Item 102: LEAN CondBound.lean (core Lean; `wsum_mono` uses no axioms).**
- `wsum_mono`: K_j ≤ B_j for all j ⟹ Σ_j w_j K_j ≤ Σ_j w_j B_j (nonnegative weights, Nat). This is the comparison step of item 92's implication.
- Decide-checked ladder weights, scaled by 4^J: Σ_{j=1}^{J} 4^{−j}(1 + v₃(j)) ≤ 0.35 for J = 1, 4, 8 (the limit is 0.34921…, item 91). Also v₃ spot values.
- Together with EvenLetter.lean (the overlap formula's arithmetic), this machine-checks the finite arithmetic of "ladder comparison (or uniform decorrelation) ⟹ sup s_n ≤ C".
  - The infinite tail Σ_{j>J} and the measure-theoretic identity stay in prose (PROVED).

**Item 99: the exact box stays at m ≤ 9 (engineering limit; job stopped).**
- The m = 10 exact run (e138, pure-Python Fractions) used more than 2 CPU-hours at 547 MB without finishing. The cost is gcd-heavy sums over 59049 rationals with numerators of about 50k bits, per (j, m).
- I stopped it (my own job) rather than run it to its timeout. The certified exact box remains **m ≤ 9, j ≤ 30** (item 97), which includes the binding level m = 8.
- A rewrite with integer numerators over a common denominator D_m (no gcds) would make m = 10–11 feasible (item 104). The float32 pipeline already covers m ≤ 17 with margins ≥ 0.020, so this is a rigor upgrade, not new information.

**Item 100: the comparison does NOT extend to exact-distance states. It is specific to states that are multiplicative in u = 3z + 1 (VERIFIED, `experiments/e139_exact_distance.py`, law14, m ≤ 12).**
- Classification (PROVED, elementary): v₃((α−1)z + β) = v for every unit z ⟺ α = 1 + 3^v a′, β = 3^v b′ with exactly one of a′, b′ divisible by 3.
  - **Dilation type**: 3 ∤ a′, 3 ∣ b′, e.g. 4z.
  - **Translation type**: 3 ∣ a′, 3 ∤ b′, e.g. T_j and z + 3^v u.
- **Conjecture E as queued was already false at 4z**, which has exact distance 1 and K = 3.17 > Q₁ (item 92). My premise that 4z had z-dependent distance was wrong; only 4z ± 3 do.
- **Refined E′ (translation type only, K ≤ Q_v) is FALSIFIED**: 8 violations among 252 states (v ≤ 2, |a′|, |b′| ≤ 9). The worst are −26z + 3 (v = 1, margin −0.151), 10z + 2 (v = 0, −0.082) and −8z + 12 (v = 1, −0.073).
  - Dilation type: 46/210 violations, worst 2z at −2.75 (the diagonal h-leak).
- **What singles out T_j.** 3T_j(z) + 1 = 4^j(3z + 1). In the coordinate u = 3z + 1 (the "1 + 3Z" class of the overlap formula), T_j is multiplication by 4^j, the image of the diagonal under the even-letter correspondence. The violators are not multiplicative in u.
- **Next conjecture (U):** for c ≡ 1 (mod 3) a unit, let ψ_c(z) = (c(3z+1) − 1)/3. Then K_m(ψ_c) ≤ Q_{v₃(c−1)−1}. This covers T_j (c = 4^j) and new states such as 7z + 2 (c = 7) and 10z + 3 (c = 10). Item 103 tests it.

**Item 101: the A₂-adapted comparison holds in its meaningful regime θ < ½ (A₂ > 1). The pre-registered test passes at θ = 0.4226, 0.45, 0.48 (VERIFIED numerically, float32 law14, m ≤ 14, `experiments/e140_adapted_ratio.py`).**
- Quantity: ratio_m(j) = K_m(T_j)/(Q_{v₃(j)}·A₂^{m−v₃(j)}).
- States tested: j ∈ {1..10, 12, 18, 27, 54, 81} and j = 3^v·{1, 2} up to v = 9.
- **No ratio increases at any m ≥ 10** (pre-registration: non-increasing for m ≥ 9). Not falsified.
- **Mechanism (VERIFIED, same data).** Below ½ the off-diagonal overlaps are flat in m: K_m(T_j)/K_{m−1}(T_j) = 1.000 ± 0.005 at m = 11–14 for every j ≠ 1, at all three θ.
  - T₁ = 4z+1, the dilation slow mode, grows slowly: 1.027 → 1.022 at θ = 0.45, and 1.007 → 1.005 at 0.48.
  - Meanwhile Q_m grows at the rate A₂ = 1.138 (0.45) and 1.054 (0.48).
  - So below ½ the adapted bound is not tight in m. The ratios fall geometrically at about 1/A₂ (0.88 per level at 0.45, 0.95 at 0.48).
- **Binding point.** The bound binds only at the first off-diagonal level, m = v₃(j)+1. The peak ratio there grows slowly with v.
  - θ = 0.48: 0.859, 0.869, 0.876, 0.882, 0.887, 0.891 for v = 4..9.
  - θ = 0.45: 0.768 … 0.797.
  - θ = 0.4226: 0.691 … 0.716.
  - The increments shrink by about ×0.8 per level (0.0095, 0.0075, 0.0058, 0.0048, 0.0039 at 0.48).
- INFERENCE (geometric-tail extrapolation): the peak ratio converges to about 0.91 at θ = 0.48 and about 0.81 at θ = 0.45, both below 1. That the ×0.8 increment ratio matches the r ≈ 0.80 Jordan mode of item 74 is SPECULATION.
- **What this does and does not give.** At θ < ½ the comparison is consistent with the known dim₂ formula, γ = A₂ (since Q_m ~ A₂^m dominates). It is the same structure as the ladder at ½ (item 92): the worst case is the first level after the state separates from the identity.
  - GAP: a proof needs a uniform bound on that first-separation ratio K_{v+1}(T_{3^v})/Q_v ≤ A₂·(1−ε), uniform in v. At ½ this is the margin-0.020 statement at (9,8) etc.
  - Next falsification target (queued as item 105): does the first-separation ratio ρ_v := K_{v+1}(T_{3^v})/Q_v have a θ-uniform limit as v → ∞, and does it stay below max(A₂, 1) across θ ∈ [θ_c, 0.6]?

**Item 103: Conjecture U is EQUIVALENT to the ladder comparison over all j. Both are FALSE at θ = ½. Exact counterexample: K₆(T₁₂₀) > Q₁ (VERIFIED, exact rationals; `experiments/e141_conjU.py`, `experiments/e142_ladder_exhaustive.py`).**
- **Equivalence (PROVED, elementary).**
  - 4 is a topological generator of 1+3Z₃, since v₃(4−1) = 1 and 1+3Z₃ ≅ Z₃ via log. So every c ≡ 1 (mod 3) is 4^λ with λ ∈ Z₃, ψ_c = T_λ, and v₃(c−1) − 1 = v₃(λ).
  - At level m the state T_j depends only on j mod 3^m: α = 4^j mod 3^m needs j mod 3^{m−1}, and β = (4^j−1)/3 mod 3^m needs j mod 3^m. Also v₃(j) is constant on nonzero residues.
  - Hence "K_m(T_j) ≤ Q_{v₃(j)}·g^{m−v₃(j)} for all integers j ≥ 1" (g = max(A₂,1)) ⟺ U for all c ⟺ a **finite scan of the 3^m − 1 residues** at each level m.
  - My earlier tests (items 92, 94, 97: j ≤ 40, j = c·3^v, and the exact box j ≤ 30) never left small j, so they could not see this.
- **U test (|c| ≤ 200, m ≤ 12).**
  - θ = ½: 2/133 violations, c = −8 (v = 1, margin −0.060 at m = 12) and c = 91 (v = 1, −0.011 at m = 6). Also c = −2 has +0.004 at m = 12, still falling.
  - θ = 0.55 and 0.6: 0/133 violations (worst +0.072 and +0.043).
- **Exhaustive scan over all j mod 3^m (float64 on the float32 law14, m ≤ 10).**

  | θ | violations / residues at m = 6, 7, 8, 9, 10 | smallest violating j |
  |---|---|---|
  | ½ | 2/728, 8/2186, 28/6560, 92/19682, 262/59048 (about ×3 per level, about 0.4%) | 120 (m = 6 only), 609 (m = 7), 366 (m = 8, 9, 10) |
  | 0.45, 0.48 (adapted, g = A₂) | 0 at every m | none |
  | 0.55, 0.6 (g = 1) | 0 at every m | none |

  - Worst margin per v at θ = ½, m = 10: v₀ −0.0513 (j = 5311), v₁ −0.0823 (j = 3036), v₂ −0.0383, v₃ +0.0036, v ≥ 4 ≥ +0.008.
  - The v₀ worst margin goes +0.022, −0.008, −0.025, −0.039, −0.051 over m = 6..10. Its decrements shrink (0.017, 0.014, 0.012), so whether sup_j K_m(T_j) stays bounded is OPEN.
  - Off ½, all margins are positive. At 0.6 the high-v margins at m = v+1 shrink about ×0.74 per level (0.020, 0.014, 0.011, 0.008), about A₂ = 0.75. That is item 105's question.
- **Exact certificates (θ = ½, Fractions via the e138 recursion, exhaustive over residues).**
  - m = 6: the only negative per-v minimum is v₁ = −0.011148265381 at j = 120 (exact rational, 3 s).
  - m = 7: v₀ −0.007634 at j = 937 and v₁ −0.030400 at j = 609 (exact, 98 s).
  - Float agrees with exact to all printed digits at m ≤ 7.
- **What survives: a truncated comparison suffices (PROVED, elementary).**
  - At θ = ½, R_n = 2Σ_j 4^{−j}K_{n−1}(T_j) (overlap formula; (2θ/(1+θ))·3·p_{2j} = 2·4^{−j}).
  - Every K ≤ Q_{n−1} (`pair_le_diag`), and Q_{n−1} = 3^{n−1}Σμ² ≤ 3^{n−1}.
  - So if **K_{n−1}(T_j) ≤ Q_{v₃(j)} for all j ≤ n** then R_n ≤ 2Σ_{j≤n}4^{−j}Q_{v₃(j)} + (2/3)·4^{−n}·3^{n−1} ≤ 0.688 + 1/6 < 0.86, for every n.
  - This truncated hypothesis H_trunc (j ≤ m+1 at level m) is VERIFIED (float) for m ≤ 17 by item 94, which tested all j ≤ 40, and exactly for m ≤ 9 by item 97 (j ≤ 30).
  - The smallest violator at every m ≤ 10 is j ≥ 120 ≫ m+1.
  - So the item-92 implication must be restated with H_trunc. The "all j" form claimed in items 92 and 98 and in phase_diagram §1d is FALSE at θ = ½.
- **Correction to earlier claims.** Items 92, 94, 97 and 98 stated the conjecture for all j. The implication arithmetic stands, but the all-j hypothesis is now known false at ½, and only H_trunc remains a live conjecture.
  - At θ ≠ ½ (0.45, 0.48, 0.55, 0.6) the all-j form survives the exhaustive m ≤ 10 scan.
  - SPECULATION: θ = ½ alone failing fits the picture that there g = A₂ = 1, so the bound has no geometric slack in m on either side.

**Item 107: LEAN, the truncated implication (`experiments/lean/CondBound.lean`, core Lean 4, no Mathlib).**
- `trunc_bound`: for Nat-valued w, K, B, if K_j ≤ B_j for j < J and K_j ≤ Qm for every j, then Σ_{j<n} w_j K_j ≤ Σ_{j<n} w_j·[j<J]B_j + Qm·Σ_{j<n} w_j·[j≥J]. Axioms: propext only.
- `tail_check`: 12·3^k ≤ 3·4^{k+1}, i.e. (2/3)·3^k/4^{k+1} ≤ 1/6, the tail constant of item 103. Axioms: propext, Quot.sound.
- Non-vacuity: a concrete instance where both sides are decided equal (3 = 3, tight).
- **Translation, checked by hand.**
  - Take w_j = 4^{N−j} (scaled weights, as in `ladderW`), K_j = K_{n−1}(T_j) and B_j = Q_{v₃(j)}, cut off at J = n.
  - Qm = Q_{n−1} ≤ 3^{n−1} comes from `pair_le_diag` and Σμ² ≤ max μ ≤ 1.
  - Combined with item 92's weight sum, this gives the corrected statement: H_trunc ⟹ sup_n R_n ≤ 0.688 + 1/6.
  - The Lean file proves the inequality algebra only. The overlap formula and `pair_le_diag` are proved elsewhere (paper and the earlier Lean files), and H_trunc itself is a CONJECTURE, VERIFIED to m ≤ 17.

**Item 105: the first-separation ratio has a CLOSED FORM. ρ_v = (3 − Q_{v+1}/Q_v)/(2·max(A₂,1)) exactly, so the first separation never violates the comparison (PROVED, elementary; LEAN `experiments/lean/FirstSep.lean`; VERIFIED `experiments/e144_first_sep.py`).**
- **Top-digit shift.** For v₃(j) = v, lifting the exponent gives 4^j − 1 = 3^{v+1}·ε with 3 ∤ ε. Then T_j(z) − z = (4^j−1)(3z+1)/3 = 3^v·ε·(3z+1) ≡ ±3^v (mod 3^{v+1}) for every z. So at level v+1, T_j is a cyclic shift of the top 3-adic digit.
  - LEAN: `shiftOK` is decided for v ≤ 2, all j < 3^{v+1}.
- **Identity, valid for ANY probability measure on Z₃.** Write a_d(y) = μ_{v+1}(y + d·3^v) for y mod 3^v and d ∈ Z/3. A cyclic shift on three digits meets every unordered pair once, so
  - K_{v+1}(T_j) = 3^{v+1}Σ_y(a₀a₁ + a₁a₂ + a₂a₀);
  - Q_v = 3^vΣ_y(a₀ + a₁ + a₂)²;
  - Q_{v+1} = 3^{v+1}Σ_y(a₀² + a₁² + a₂²).
  - Hence **2·K_{v+1}(T_j) = 3Q_v − Q_{v+1}**. LEAN: `sum_sq3`, the summed form of (a+b+c)² = Σa² + 2e₂.
- **Consequences.**
  1. K_{v+1}(T_j) ≤ Q_v ⟺ Q_{v+1} ≥ Q_v, which is Cauchy–Schwarz. LEAN: `first_sep_le`, from 2ab ≤ a² + b².
     - So the raw comparison never fails at the first-separation level, for any θ.
     - At θ = ½ (A₂ = 1) the first-separation margin is exactly (Q_{v+1} − Q_v)/2 = R_{v+1}/2. That explains the ≈ 0.233 = s/2 seen at m = v+1 in items 103 and 94.
  2. For θ < ½ (g = A₂ > 1), Q_{v+1} = A₂Q_v + R_{v+1} ≥ A₂Q_v gives ρ_v ≤ (3 − A₂)/(2A₂) < 1, for every v (PROVED).
     - This bound is attained in the limit iff R_{v+1}/Q_v → 0. That is INFERENCE from γ = A₂ below ½, which is itself not proved here.
     - Item 101's "peak ratio creeping up to about 0.91 at 0.48" is this: (3 − 1.05405)/(2·1.05405) = 0.9231. At 0.45 the limit is 0.8182 (item 101 extrapolated about 0.81).
  3. For θ ≥ ½, ρ_v → 1 iff Q_{v+1}/Q_v → 1, i.e. iff Q_v grows subexponentially. At ½ the first-separation margin R_{v+1}/2 does not shrink.
     - At θ > ½ the margin (Q_{v+1} − Q_v)/2 → 0 as Q converges. That is the ×0.74 ≈ A₂ decay of item 103's high-v margins at 0.6.
- **So item 105's falsification target (ρ_∞ ≥ 1 for θ < ½) is impossible.** The content of the ladder comparison sits entirely at levels m ≥ v+2, beyond first separation.
  - This matches item 103: every all-j violation at ½ occurs at m ≥ v+5 (for example j = 120, v = 1, m = 6).
- **Numerical check (e144, law14, v ≤ 12, 8 values of θ).**
  - The identity holds to float32 rounding: max |error| ≤ 1.3e−5 at θ = 0.3 (where Q is large), ≤ 4e−7 elsewhere.
  - Both residues j = 3^v and 2·3^v agree, as inversion symmetry T_{−j} = T_j⁻¹ requires.
  - Data vs predicted ρ_∞ = (3−A₂)/(2A₂), using a geometric-tail extrapolation of the data:

    | θ | data (extrapolated) | predicted |
    |---|---|---|
    | 0.3 | 0.4276 | 0.4286 |
    | 0.4226 | 0.7312 | 0.7319 |
    | 0.45 | 0.8161 | 0.8182 |
    | 0.48 | 0.9149 | 0.9231 (slower) |

  - At θ ≥ ½ the predicted limit is 1. The data reach 0.9655 (½), 0.9787 (0.52), 0.9986 (0.6) and 1.0000 (0.8).
  - At ½ the deficit 1 − ρ_v = R_{v+1}/(2Q_v) ≈ 0.47/(2(0.47v + 1.2)) decays like 1/v, not geometrically. The "geometric-tail limit 0.98" printed by e144 at ½ is a mis-specified fit; I discard it.
- LEAN OK: `sum_sq3`, `first_sep_le` (axioms propext, Quot.sound), `shiftOK` decided for v = 0, 1, 2.

**Item 109: clean-regime decomposition. For v₃(j) = v and m ≤ 2v+1, K_m(T_j) = (3Q_v − Q_{v+1})/2 + C_j^{(m)}, where C_j^{(m)} is a low-digit/top-block correlation (PROVED, elementary Fourier; VERIFIED to ≤ 6e−14, `experiments/e145_second_sep.py`, `experiments/e146_clean_regime.py`). The comparison is never violated in this regime (VERIFIED, exhaustive m ≤ 10). The bound C ≤ (Q_{v+1}−Q_v)/2 is OPEN.**
- **Setup.**
  - Write z = y + 3^v·t with y ∈ Z/3^v and t ∈ Z/3^L, L = m − v.
  - T_j(z) − z = 3^v·ε(3z+1) with ε = (4^j−1)/3^{v+1} a unit.
  - When L ≤ v+1 (i.e. m ≤ 2v+1), the term 3^{v+1}ε·3^v·t vanishes mod 3^m. Then 3z+1 mod 3^L depends only on y mod 3^{L−1}.
  - So T_j acts as y ↦ y, t ↦ t + s(y), with s(y) = ε(1+3y) mod 3^L: a y-dependent translation of the top block.
- **Fourier form.** Let b_t(y) = μ_m(y + 3^v t) and b̂ its DFT on Z/3^L. Then K_m(T_j) = 3^v Σ_y Σ_k |b̂_k(y)|² cos(2πk s(y)/3^L).
  - The k = 0 mode gives Q_v.
  - The modes with v₃(k) = L−1 have cos = −½ (s is a unit), and their sum is Q_{v+1} − Q_v. Together these give the first-separation value (3Q_v − Q_{v+1})/2 of item 105.
  - Every mode with v₃(k) = r < L−1 has character e^{2πi k′s/3^{L−r}}. As y runs over a residue class mod 3^{L−r−1}, s runs over the coset ε(1+3Z/3^{L−r}), on which the character sums to 0.
  - **Hence C_j^{(m)} := the sum over those modes vanishes identically whenever each |b̂_k(y)|² is independent of the low digits y mod 3^{L−r−1}.** C measures how much the conditional top-block law depends on the lowest digits.
  - Check: a control with a y-averaged spectrum gives C ≈ 1e−16.
- **Comparison criterion.** K_m(T_j) ≤ Q_v ⟺ C_j^{(m)} ≤ (Q_{v+1} − Q_v)/2. At θ = ½ the right side is R_{v+1}/2.
- **Data (law14, v ≤ 6, all m ≤ 2v+1 with m ≤ 13; j = 3^v·{1, 2, 4, 5, 7}).** Max C/threshold:

  | θ | max C/threshold | where |
  |---|---|---|
  | ½ | 0.666 | v = 4, m = 8, j = 567 |
  | 0.48 (raw threshold) | 0.752 | same state |
  | 0.6 | 0.325 | — |

  - At fixed v, C/threshold stabilizes in L (v = 6: j = 3645 gives 0.151 ± 0.003 for L = 4..7). It is typically larger at small v: the lowest digits correlate more with nearby digits.
  - The e142 exhaustive scan (all residues j, m ≤ 10, five θ) has no violation with m ≤ 2v+1. Every all-j violation at ½ has m > 2v+1: (v, m) = (1, 6), (0, 7), (2, 9). That is where the multiplicative twist 3^{2v+1}εt mixes the top block with itself.
- **Reading.** INFERENCE: inside the clean regime, the ladder comparison is a quantitative decorrelation (mixing) statement for the 3-adic digit process of μ_θ. The relevant pair is the low digits versus the digit block v..m−1, which are separated by v−L+1 ≥ 0 digits.
  - A proof would need a decay bound for that correlation strong enough to beat R_{v+1}/2. That is plausible from the contraction of the self-similar operator, but nothing here proves it (GAP).
  - Outside the clean regime the comparison is genuinely false at ½ (item 103). So any proof of H_trunc must use j ≤ m+1, which forces v₃(j) ≤ log₃(m+1) and hence mostly m > 2v+1. **The clean regime does not cover H_trunc.** H_trunc lives almost entirely outside it, in the twisted regime.

**Items 110 + 106: multiplicative-Fourier form of the ladder comparison (PROVED, exact). One FFT gives all 3^m values K_m(T_j), so the exhaustive scan reaches m = 14. Correction: the all-j form also FAILS at θ = 0.52 (VERIFIED; `experiments/e147_fft_ladder.py`, `experiments/e148_shells.py`).**
- **Group structure (PROVED).**
  - u = 3z+1 identifies Z/3^m with the cyclic group 1+3Z/3^{m+1} = ⟨4⟩, and T_j is u ↦ 4^j u. With ν(i) = μ_m((4^i−1)/3 mod 3^m):
    **K_m(T_j) = 3^m Σ_i ν(i)ν(i+j) = Σ_k |ν̂_k|² cos(2πkj/3^m)**.
  - This is an autocorrelation on Z/3^m, hence positive-definite. Also T_j∘T_{j′} = T_{j+j′}.
  - **Q_v = mean of K_m(T_j) over the subgroup j ∈ 3^v Z/3^m**: the coset sums are the coarse law. Equivalently Q_v = Σ_{cond(k) ≤ v}|ν̂_k|², where cond(k) = m − v₃(k).
  - So the ladder comparison reads "the autocorrelation at j is at most its average over the subgroup ⟨j⟩".
- **Shell decomposition (PROVED; all regimes).** Let S_c(j) be the contribution of the shell cond(k) = c. Then S_c(j) depends only on j mod 3^c and is even in j. For v₃(j) = v:
  - Σ_{c≤v} S_c = Q_v;
  - S_{v+1} = −(Q_{v+1} − Q_v)/2 exactly (order-3 characters);
  - hence **K_m(T_j) = (3Q_v − Q_{v+1})/2 + Σ_{c=v+2}^{m} S_c(j)**.
  - This generalizes item 105 (m = v+1) and item 109 (where C = Σ_{c≥v+2} S_c). The comparison ⟺ Σ_{c≥v+2} S_c(j) ≤ (Q_{v+1} − Q_v)/2.
- **Exhaustive scan to m = 14 (law14; FFT, seconds per level; reproduces e142 exactly at m ≤ 10).**
  - **θ = ½.** #violations at m = 11..14 is 800, 2398, 7264, 21720 (×3.0 per level, a stable ≈ 0.45% of residues). **The smallest violating j is 366 at every m = 8..14.**
    - Worst margins at m = 14: v₀ −0.0771, v₁ −0.1103, v₂ −0.0920, …, v₇ −0.0096; v ≥ 8 positive.
    - Item 106: the v₀ worst margin over m = 10..14 is −0.0513, −0.0609, −0.0676, −0.0731, −0.0771. The decrements 0.0096, 0.0067, 0.0055, 0.0040 shrink about ×0.75.
    - INFERENCE: sup_j K_m(T_j) for v = 0 saturates near Q₀ + 0.09 rather than growing linearly. The v₁ decrements shrink more slowly (0.0072, 0.0078, 0.0070, 0.0059), so I can't call it for v₁.
  - **θ = 0.52 (correction to item 103, which said only ½ fails).** Violations appear from m = 11: 8, 26, 70, 212 at m = 11..14, with smallest j = 3036, 42402, 50910, 22719 and worst margin −0.0104 (v₁, m = 14). So the all-j failure region is at least [½, 0.52].
  - **θ = 0.45 and 0.48 (adapted) and 0.55 and 0.6: no violations at any m ≤ 14.** At 0.55 the high-v margins plateau near 0.027–0.03 and decline slowly; at 0.6 they shrink about ×0.75 per v (v₁₃: +0.0025).
  - **H_trunc (j ≤ m+1) is VERIFIED exhaustively for m ≤ 14 at all six θ.** The smallest violators (≥ 366 at ½, ≥ 3036 at 0.52) are far above m+1.
- **Mechanism of the violations (VERIFIED, m = 14, θ = ½).** Deep-shell contributions S_c(j) for c ≥ v+2:
  - j = 1: +0.027, +0.009, +0.004, … (all small and positive, decaying; total +0.061 against a threshold of 0.333).
  - j = 9 (the binding small state): total +0.200 against 0.231.
  - The violators j = 366, 3036 (v = 1) and 5311 (v = 0) **share their first residues with large positive shells** (for example S₃..S₅ = +0.101, +0.034, +0.061 for 120, 366 and 3036, which agree up to sign mod 3^c), and then keep finding positive S_c in each deeper shell. For 5311 that is 9 consecutive positive shells, total +0.396 against 0.333.
  - INFERENCE: the sup over all j is a sup over 3-adic paths that greedily stay aligned with positive shell phases, and its value grows with depth. A fixed small j cannot follow such a path, because its residues are frozen (j mod 3^c = j for c > log₃ j), so its deep shells are evaluated at a tiny phase.
  - That reduces H_trunc to: **for fixed small j, Σ_{c ≥ log₃ j + O(1)} S_c(j) stays below R_{v+1}/2 minus the shallow-shell part.** Since S_c(j) ≈ (mass of shell c, which is R_c) × (average of cos(2πk′j/3^c) over the shell spectrum), this is a statement about the low-k′ angular profile of each conductor shell of μ in multiplicative coordinates. GAP: no proof.

**Items 104 + 108: exact integer law (no gcds) and an exact certificate of H_trunc through m = 10 (VERIFIED exactly; `experiments/e143_exact_int.py`).**
- **Method.** μ_n = N_n/D_n with D_n = D_{n−1}·2^T(2^T−1), T = 2·3^{n−1}. The backward recursion H[L] = 2^{T−1}(2^T−1)N_{n−1}[·] + H[L+1]/2 stays integral (H[L] is divisible by 2^{L+1}; asserted). The mass check ΣN_n = D_n is exact at every level.
- **Validation.** The integer law equals the e138 Fraction law entry by entry at levels 1–6. The m = 7 and m = 9 margins agree with e138 and e142.
- **Cost.** Levels ≤ 10 take 7 s, versus more than 2 CPU-h for Fractions at m = 10 (item 99). D₁₀ has 118 096 bits; peak memory 804 MB.
- **Certificate (exact integer comparison, θ = ½).**
  - m = 9, j ≤ 30: all margins positive, worst +0.037362929587 at j = 9.
  - m = 10, j ≤ 12: all positive, worst +0.034194224420 at j = 9. Q₁₀ = 5.865789026498 (exact rational; float shown).
  - With item 97 (m ≤ 9, j ≤ 30), **H_trunc (K_m(T_j) ≤ Q_{v₃(j)} for j ≤ m+1) is exactly certified for every m ≤ 10.** So the corrected implication of item 103/107 gives R_n ≤ 0.688 + 1/6 exactly for n ≤ 11. That is a finite statement; the bound for all n remains CONJECTURE.
  - The binding state is j = 9 at every m ≥ 8, with margins 0.0202 (m = 8, item 97), 0.0374 (9) and 0.0342 (10). Item 94's float values to m = 17 stay ≥ 0.020.

**Item 111: exhaustive ladder scan at m = 15, 16 (VERIFIED, float32; `experiments/e149_fft_ladder_lean.py`).**
- **Method.** A radix-9 split autocorrelation: nine length-3^{m−2} FFTs plus twiddles and the matching inverse. A full-length FFT plan at 3^16 needed more than 1.2 GB in both numpy and scipy, so it is not used.
  - Validated against e147 at m = 13, 14: identical margins; violation counts 7264/7264 and 21718/21720 (two float32 near-ties).
  - Peak 1485 MB at m = 16, near the 1.5 GB cap. m = 16 is the ceiling for this machine.
- **θ = ½ (law17).**
  - #violations: 65196 (m = 15), 195524 (m = 16). Still ×3.0 per level, about 0.45% of residues.
  - **The smallest violating j is 366 at every m = 8..16, so H_trunc (j ≤ m+1) is exhaustively VERIFIED for m ≤ 16.**
  - Worst margins at m = 16: v₀ −0.0826, v₁ −0.1174, v₂ −0.1033, v₃ −0.0746, v₄ −0.0889, v₅ −0.0832, v₆ −0.0658, v₇ −0.0409, v₈ −0.0090; v ≥ 9 positive.
  - Item 106 update: the v₀ sequence over m = 14, 15, 16 is −0.0771, −0.0802, −0.0826 (decrements 0.0031, 0.0024). The v₁ sequence is −0.1103, −0.1143, −0.1174 (decrements 0.0040, 0.0031).
    - INFERENCE: both decrements now shrink about ×0.78 per level, extrapolating to v₀ ≈ −0.09 and v₁ ≈ −0.13. So sup_j K_m(T_j) − Q_{v₃(j)} stays bounded for each fixed v.
    - But the violating range in v grows by about one per level: v ≤ 8 at m = 16 versus v ≤ 7 at m = 14. So violations also creep up to larger v.
- **θ = 0.52 (law16).**
  - #violations: 634 and 1906 (×3.0), smallest j = 3036 at both m.
  - v₀ stays positive (+0.023); the worst is v₁ at −0.0126 (m = 16).
  - H_trunc VERIFIED to m ≤ 16 at 0.52 as well.

**Item 112: fixed-j tails converge, which forces a correction. H_trunc is (INFERENCE) eventually FALSE; the right hypothesis is the uniform relaxation H_δ (`experiments/e150_fixed_j_tail.py`).**
- **Shells are level-independent (PROVED).** Coarse-graining z mod 3^{m−1} is coarse-graining i mod 3^{m−1} in the log coordinate u = 4^i. So shells c ≤ m−1 of ν_m coincide with those of ν_{m−1}, and **S_m(j) = K_m(T_j) − K_{m−1}(T_j)**: the deep-shell sum is the m-increment.
  - If the spectrum inside shell c were uniform over the units k′, the Ramanujan sum would make S_c(j) = 0 exactly for c ≥ v₃(j)+2. So a_c(j) := S_c(j)/(Q_c − Q_{c−1}) measures shell non-uniformity.
- **Data (law17 at ½ and law16 at 0.52 to m = 16; law14 at 0.45, 0.48, 0.6 to m = 14).**

  | θ | j = 1 tail | j = 1 increment ratio | j = 9 |
  |---|---|---|---|
  | ½ | S_m = +0.00150 … +0.00091 (m = 11..16) | 0.924 → 0.888, falling | K₁₆ ≈ 2.11174 ± 2e−4 vs Q₂ = 2.14286 (margin ≈ 0.031) |
  | 0.52 | — | falling to 0.915 | K = 2.0213 ± 1e−4 |
  | 0.48 | — | ≈ 0.90 | — |
  | 0.6 | — | 0.54 | — |
  | 0.45 | S_m ≈ 0.024 | 0.946 → 0.955, creeping up | — |

  - At ½, j = 1: a 1/m tail would push the ratios up toward 1 (0.917 → 0.938), so the tail is not log-divergent. INFERENCE: it fits a Jordan-type (a+bm)·r^m with r ≈ 0.80 (item 74) and K_∞(T₁) ≈ 0.736 against Q₀ = 1.
  - At ½, j = 2, 4, 12: |S_m| ≲ 2e−4 with alternating signs, so K_m is stable to the 4th digit.
  - At 0.45 the j = 1 tail may not be summable (K(T₁) grows). That is allowed by the adapted bound, since Q grows at A₂ = 1.138.
- **Correction (INFERENCE, logically important).** For fixed j the overlaps converge (θ ∈ [0.48, 0.6]). The all-j violator j = 366 has K_m(T_366) − Q₁ ≈ +0.013 stable for m = 8..16. So at m ≥ 365, j = 366 lies inside the range j ≤ m+1 and **violates H_trunc**.
  - The same holds for any truncation J(m) → ∞, which a proof of sup_n R_n < ∞ needs. So H_trunc is only a finite-range statement (exhaustively VERIFIED m ≤ 16, exact m ≤ 10). It cannot be the hypothesis of the theorem.
- **The right hypothesis: H_δ, a uniform relaxation with no truncation.** K_m(T_j) ≤ Q_{v₃(j)} + δ for all j ≥ 1 and all m.
  - Then R_n = 2Σ_j 4^{−j}K_{n−1}(T_j) ≤ 2Σ_j 4^{−j}Q_{v₃(j)} + (2/3)δ = 0.688 + (2/3)δ, for every n. This is PROVED from the overlap formula; `wsum_mono` is the Lean core. No tail estimate is needed.
  - The data are consistent with δ = 0.12: the exhaustive worst excess over all j at m ≤ 16 is 0.1174 (v₁, m = 16), and the per-v excesses look saturating (item 111). That would give sup R ≤ 0.77 (CONJECTURE).
  - Falsification target (item 114): is the excess sup over all v also bounded? New v-classes start violating about one level later each (v₈ at m = 16), and each grows toward its own saturation value. If those values grow with v, H_δ fails for every δ.

**Item 113: θ-window of all-j failure at m ≤ 14 (VERIFIED, float32 law14 generated with e90; e147 FFT scan).**
- **Violations at m = 14 (all residues):**

  | θ | 0.49 | 0.495 | 0.5 | 0.505 | 0.51 | 0.515 | 0.52 | 0.53 | 0.54 |
  |---|---|---|---|---|---|---|---|---|---|
  | # | 0 | 0 | 21720 | 11532 | 5320 | 1620 | 212 | 0 | 0 |

  - Earlier results: 0 at 0.45 and 0.48 (adapted), 0 at 0.55 and 0.6.
  - Smallest violators: 366 (½); 1092 (0.505); 1092/1578 (0.51); 3036 (0.515, 0.52). All are v = 1 or v = 0 classes, and all are ≫ m.
  - Counts grow ×3.0 per level inside the window. At the right edge they start later: 0.515 violates from m = 10, 0.52 from m = 11.
- **Reading.**
  - **Left edge = ½ at this depth (INFERENCE).** For θ < ½ the adapted bound gains slack Q_v(A₂^{m−v} − 1). At 0.495 (A₂ = 1.0134) that is 0.32 at v = 1, m = 14, which absorbs an excess of about 0.1. The slack → 0 as θ → ½⁻, so a thin violating sliver just below ½ is expected at finite m, shrinking as m grows. Not tested at 0.499.
  - **Right edge θ₂(14) ∈ (0.52, 0.53).** The onset level grows toward the edge (m = 10 at 0.515, 11 at 0.52), so θ₂(m) may still move right at larger m. OPEN.
  - This is not the raw-form threshold θ_c ≈ 0.4902 of item 95; that threshold belongs to the raw comparison without the A₂ factor, below ½.
- **Consequence for H_δ.** Throughout the window the worst excess is ≤ 0.12 (largest at ½), so one δ = 0.12 covers it at m ≤ 14–16.

**Item 114: H_δ is NOT falsified. Per-class excesses follow an age profile that is roughly independent of v. Correction to item 109: clean-regime violations do exist for v ≥ 5 (VERIFIED from the item-110/111 exhaustive tables, θ = ½, m ≤ 16).**
- Excess δ_v(m) = max_{v₃(j)=v} K_m(T_j) − Q_v by age k = m − m₀(v), with m₀(v) the first violating level:

  | v | m₀ (m₀ − v) | δ at k = 0, 1, 2, … |
  |---|---|---|
  | 0 | 7 (7) | .008 .025 .039 .051 .061 .068 .073 .077 .080 .083 |
  | 1 | 6 (5) | .011 .030 .054 .069 .082 .090 .097 .104 .110 .114 .117 |
  | 2 | 9 (7) | .014 .038 .057 .072 .083 .092 .098 .103 |
  | 3 | 11 (8) | .019 .036 .049 .061 .069 .075 |
  | 4 | 11 (7) | .014 .037 .056 .070 .081 .089 |
  | 5 | 11 (6) | .004 .021 .039 .057 .072 .083 |
  | 6 | 13 (7) | .026 .039 .053 .066 |
  | 7 | 14 (7) | .010 .032 .041 |
  | 8 | 16 (8) | .009 |

- **Reading.**
  - The onset depth m₀ − v is ≈ 7 (range 5–8) for every class.
  - The profile by age is comparable across v: k = 4 gives 0.061, 0.082, 0.083, 0.069, 0.081, 0.072 for v = 0..5. There is no growth with v.
  - INFERENCE: this is the signature of asymptotically stationary digit statistics at depth. Class v at age k sees the law's digits v..v+7+k, and shells are level-independent (item 112), so δ_v(v + 7 + k) → f(k) for large v.
  - Then sup_{v,m} δ_v(m) = sup_k f(k). Within each class the increments shrink (v₁: 0.0070, 0.0059, 0.0040, 0.0031; v₂: 0.0062, 0.0051), which suggests sup f ≈ 0.12–0.15. So **H_δ with δ ≈ 0.15 is consistent, giving sup R ≤ 0.79 (CONJECTURE)**.
  - Falsification of H_δ would need f(k) to keep growing (decrements not shrinking) or the onset depth to shrink with v. Neither is seen to m = 16.
- **Correction to item 109.** Its claim "no violation in the clean regime m ≤ 2v+1" rested on the m ≤ 10 scan. With onset at m₀ ≈ v+7, violations enter the clean regime once v+7 ≲ 2v+1, i.e. v ≳ 6. They occur at (v, m) = (5, 11), (6, 13), (7, 14), (7, 15), (8, 16), all with m ≤ 2v+1. The decomposition K = (3Q_v − Q_{v+1})/2 + C stands; C can exceed (Q_{v+1} − Q_v)/2 there.

**Item 115: LEAN, the H_δ implication (`experiments/lean/CondBound.lean`).**
- `wsum_add_const`: if K_j ≤ B_j + δ for every j, then Σ w K ≤ Σ w B + δ·Σ w. It depends on **no axioms**.
- `onesW`: 3·Σ_{j=1}^{J} 4^{J−j} + 1 = 4^J, decided for J = 1, 4, 8. So the δ coefficient at θ = ½ is 2·Σ_j 4^{−j} = 2/3.
- Translation: B_j = Q_{v₃(j)}, w_j = 4^{−j} (scaled), K_j = K_{n−1}(T_j) for all j ≥ 1. With item 92's weight sum this gives H_δ ⟹ R_n ≤ 0.688 + 2δ/3 for every n.
- `trunc_bound`/`tail_check` (item 107) are kept for the finite-range H_trunc statements, but H_δ is now the conjectural hypothesis (item 112).

**Item 116: the stationarity picture survives. The excess at fixed depth beyond v does not grow with v (VERIFIED; per-v worst margins from e149 at ½ and 0.505, 0.515 with law14, m ≤ 14; 0.52 with law16, m ≤ 16).**
- **θ = ½: δ_v(v+d) for v = 0..7.**

  | d | v = 0 | v = 1 | v = 2..7 |
  |---|---|---|---|
  | 7 | +.008 | +.054 | +.014 −.004 +.014 +.021 +.026 +.010 |
  | 8 | +.025 | +.069 | +.038 +.019 +.037 +.039 +.039 |
  | 10 | +.051 | +.090 | +.072 +.049 +.070 |

  - Flat in v for v ≥ 2, with a persistent dip at v = 3. Class v = 1 is elevated (its first-separation threshold is the smallest relative to its deep-shell weights) and v = 0 is low.
  - At the shallow depths d = 4–6 the excess *decreases* for large v (d = 4: −0.078 at v = 4 → −0.137 at v = 10). These are clean-regime levels, where the first-separation term dominates.
  - So nothing grows with v at fixed d: the falsification target of item 116 is not met.
- **Toward the window edge the profile shifts down smoothly.** At d = 8, v = 2..6: ½ gives +0.019..+0.039; 0.505 gives +0.004..+0.022; 0.515 gives −0.017..−0.003; 0.52 gives −0.025..−0.012. That is a near-uniform downward shift of about 0.017 per 0.005 in θ, which explains the right edge θ₂ ≈ 0.52–0.53 at m ≤ 16. At 0.52 only v = 1 (+0.003 at d = 9, +0.005 at d = 10) and v = 2, 4, 5 at d = 10 (≈ 0) are positive.
  - INFERENCE: as d grows the profile still rises slowly (v = 1 at 0.52: −0.004, +0.003, +0.005 at d = 8, 9, 10), so θ₂(m) may drift right a little with m. That is item 117.
- **Status of H_δ.** Consistent with δ ≈ 0.12–0.15 across the window, with the maximum at θ = ½ and class v = 1 (CONJECTURE).

**Item 117: right-edge drift. The pre-registered onset prediction FAILED: 0.53 is still clean at m = 16. The drift is real but slow, and the asymptotic edge is θ₂(∞) ≈ 0.525 (VERIFIED to m = 16; law16 at 0.525 and 0.53 generated with e90; e149 scan).**
- **θ = 0.53, m = 13..16: no violations.**
  - Worst margins: v₀ +0.0497 → +0.0487, v₁ +0.0227 → +0.0213, v₂ +0.0180 → +0.0139.
  - The v₂ decrements shrink about ×0.7 (0.0019, 0.0013, 0.0009), extrapolating to ≈ +0.011.
  - The v₁ decrements are about 0.0005 per level and not yet shrinking; linear continuation would cross 0 only around m ≈ 60. INFERENCE: probably saturates positive.
- **θ = 0.525, m = 13..16: no violations.**
  - v₂: +0.0077, +0.0052, +0.0035, +0.0023 (decrements 0.0025, 0.0017, 0.0012, ×0.7), extrapolating to ≈ −0.0005, i.e. borderline.
  - v₁: +0.0086 → +0.0056 (decrements ×0.7), extrapolating to ≈ +0.004.
- **Conclusion.** The all-j failure window at m → ∞ is [½, θ₂) with θ₂ ≈ 0.525 ± 0.003 (INFERENCE from geometric extrapolation of the per-class margins). The finite-m edge θ₂(16) ∈ (0.52, 0.525).
  - The pre-registered "0.53 violates by m = 16" was wrong: I extrapolated the v₁ profile rise at 0.52 (about 0.005 per level) to 0.53, but at 0.53 the rise is about 10× smaller.

**Item 118: angular profile of the conductor shells. Shell spectra equidistribute in angle, but the shell-by-shell route to H_δ FAILS: cross-shell phase cancellation is necessary (PROVED identity; VERIFIED, `experiments/e151_shell_angles.py`, law14, θ = ½).**
- **Identity (PROVED; reorganization of the overlap formula with item 112).** At θ = ½,
  **R_{c+1} − R_c = ρ_c := 2Σ_{k′ ∈ shell c} P^{(c)}_{k′}·h(2πk′/3^c)**, with h(φ) = (4cos φ − 1)/(17 − 8cos φ) = Re Σ_{j≥1} 4^{−j}e^{ijφ}, and R₁ = ρ₀ = 2/3 (the k = 0 shell).
  - Verified to float precision for c = 1..13. Examples: ρ₁ = −0.190476, ρ₂ = −0.014616, ρ₃ = +0.002640, ρ₄ = +0.001301.
  - So σ = lim R_n = 2/3 + Σ_{c≥1} ρ_c. Since h has zero mean over the circle, every ρ_c with c ≥ 3 is an angular non-uniformity of shell c.
- **Angular equidistribution (VERIFIED).** The density f_c of shell c's spectral mass on φ ∈ [0, π] (12 bins, uniform = 1) has a maximal deviation of factor 7 at c = 2, 2.7 at c = 3, 1.54 at c = 6, 1.15 at c = 8, ≤ 1.02 at c = 10, and ≤ 1.01 at c ≥ 12.
  - Shell masses tend to σ ≈ 0.47 while ρ_c ≈ 6–8e−4, so ⟨h⟩_c ≈ 7e−4.
  - The first moment ⟨cos φ⟩_c = 0.0036, 0.0032, 0.0030, 0.0027, 0.0024 (c = 10..14) decays at ×0.9 per shell. It equals S_c(1)/mass_c, the j = 1 slow mode of item 112.
- **Shell-by-shell sufficient condition fails.** For v₃(j) = v the comparison excess is Σ_{c≥v+2} mass_c⟨cos(jφ)⟩_c − ½(Q_{v+1} − Q_v). So Σ_c mass_c·D_c^+ < ∞, with D_c := sup_{v₃(j) ≤ c−2}⟨cos(jφ)⟩_c, would imply H_δ.
  - Data: D_c = 0.314, 0.249, 0.176, 0.170, 0.157, 0.134, 0.132, 0.142, 0.142, 0.134, 0.123, 0.119 for c = 2..13. It plateaus near 0.12–0.14 with only slow decay, so Σ mass_c D_c grows about linearly (already ≈ 0.86 by c = 13).
  - The true worst excess (sup over j of the sum) saturates near 0.12 (items 111, 114). That is far below the sum of the per-shell sups.
  - **So H_δ is a cross-shell statement.** The phases cos(2πk′j/3^c) of one j cannot be near-maximal in many shells simultaneously, because the near-maximizers j_c of different shells are incompatible 3-adically. Any proof must use this phase incoherence between conductor shells (GAP). The aligned-path violators of item 110 are j that manage partial alignment over about 9 shells.

**Item 119: the ladder excess is a martingale on the 3-adic tree with zero-sum children and geometrically decaying spread. An independent branching-random-walk model predicts the observed saturation to about 10% (PROVED structure; VERIFIED numerics, `experiments/e152_brw.py`, law14, θ = ½, m = 13, unit class j).**
- **Exact structure (PROVED).**
  - (a) S_c(j) depends on j mod 3^c: a node at depth c of the ternary tree.
  - (b) **Zero-sum children:** Σ_{t=0}^{2} S_c(j + t·3^{c−1}) = 0 for every j, since Σ_t e^{2πik′t/3} = 0 for a unit k′. The empirical sibling correlation is exactly −0.500 at every c.
  - (c) **Orthogonality:** Σ_j S_c(j)S_{c′}(j) = 0 for c ≠ c′ (characters of distinct conductors). The empirical cross-shell correlation is 0.000.
  - Hence E(j) := Σ_{c=2}^{m} S_c(j) is a martingale along the tree (filtration j mod 3^c), and the comparison excess for v₃(j) = 0 is E(j) − 1/3.
- **Spread (VERIFIED).** s_c := sd over units j of S_c(j) = 0.1347, 0.0709, 0.0386, 0.0224, 0.0146, 0.0086, 0.0050, 0.0030, 0.0017, 0.0010, 0.0006, 0.00035 for c = 2..13.
  - The ratio is ≈ 0.58 ≈ 1/√3: s_c ≈ C·3^{−c/2}. This is the Parseval signature of a shell spectrum spread evenly over about 3^c frequencies.
- **Maximum.** The actual max_j E(j) is 0.4065 (j = 526130), i.e. excess +0.0731, equal to item 114's δ₀(13).
  - An independent Gaussian BRW with these spreads and zero drift predicts max ≈ Σ_c s_c√(2 ln 3) = 0.447, which is finite because s_c is geometric.
  - The per-shell values are **heavy-tailed**: max/sd ≈ 60 at c = 13 (max 0.0212). That is the plateau of D_c (item 118).
  - The path maximum is nonetheless close to the BRW prediction. INFERENCE: heavy-tail events at different depths do not stack along one path; the zero-sum children make a big positive value at a node force negative siblings.
- **Reformulation of H_δ (CONJECTURE).** The tree martingale E with zero-sum children and increments of size ≲ 3^{−c/2} (in L²) has a uniformly bounded maximum over paths. A deterministic proof would need a sub-Gaussian / Chernoff-type control of the increments along paths, i.e. exponential moments over the children, not just L² (GAP).
  - The heavy tails are the obstacle. The next falsification target is to locate them (item 121): are the per-shell maximizers at j near small integers (slow modes) or at "random" j?

**Item 120: the shell identity holds for all θ, and angular equidistribution of the shells is universal (PROVED identity; VERIFIED at θ = 0.45, ½, 0.6, law14, c ≤ 13; `experiments/e151_shell_angles.py`, generalized).**
- **General identity (PROVED).** The overlap weights are w_j = (2θ/(1+θ))·3p_{2j} = 6(1−θ)θ^{2j}/(1+θ). So h_θ(φ) = Σ_j w_j cos(jφ) = (6(1−θ)/(1+θ))·Re[θ²e^{iφ}/(1 − θ²e^{iφ})], and
  **R_{c+1} − R_c = ρ_c = Σ_{k′ ∈ shell c} P^{(c)}_{k′}·h_θ(2πk′/3^c)**, with ρ₀ = 6θ²/(1+θ)² = R₁ = Q₁ − A₂.
  - R₁ checked by hand from μ₁(1) = θ/(1+θ), μ₁(2) = 1/(1+θ).
  - Verified to ≤ 1e−6 at every c ≤ 12 for θ = 0.45, ½, 0.6.
- **Universal equidistribution (VERIFIED).** The 12-bin angular density of each shell satisfies max|f_c − 1| = 0.04/0.04/0.02/0.02 (θ = 0.45) and 0.03/0.03/0.02/0.01 (θ = 0.6) at c = 10..13. That is the same as at ½ (0.02, 0.03, 0.01, 0.01).
- **What depends on θ is the shell mass Q_c − Q_{c−1}.**
  - θ = 0.45: grows ×1.14 = A₂ per shell (2.96 at c = 13). ρ_c = 0.0154 → 0.0117 (c = 7..13), so R_n keeps growing slowly: ⟨h⟩_c decays ×0.83 while the mass grows ×1.14.
  - θ = ½: flat at about 0.47; ρ_c ≈ 6–8e−4.
  - θ = 0.6: decays ×0.75 = A₂ (0.0066 at c = 13). ρ_c < 0 for c ≥ 1, decaying geometrically. σ(0.6) = 0.84375 − 0.1851 − 0.0359 − 0.0100 − 0.0057 − … ≈ 0.598.
  - The first moment ⟨cos φ⟩_c decays at every θ: 0.0085 (0.45), 0.0027 (½), −0.0037 (0.6) at c = 13.
- **Reading.** The multiplicative spectrum of μ_θ equidistributes inside every conductor shell at every θ tested, and the L² dimension enters only through the shell masses (∝ A₂^c below ½). So the ½ transition is a mass effect, not an angular effect. INFERENCE: a proof of σ(½) < ∞ (equivalently, convergence of Σρ_c) needs a summable rate for ⟨h_θ⟩_c, i.e. quantitative equidistribution of the shells. At ½ the observed ⟨h⟩_c ≈ 1.4e−3 is not yet decaying clearly at c ≤ 13 (ρ_c ≈ 6–8e−4 with masses 0.47). So sup R < ∞ needs ρ_c summable, which the data cannot yet distinguish from ρ_c → const > 0 (that would give R_n ~ linear, contradicting Pratiher's s_k → 0.47).
  - D_n-type increments (item 80: D₁₉ = R₂₀ − R₁₉ ≈ 3.6e−4) are exactly ρ₁₉. They decay (Jordan form, items 74–80), which is the evidence that Σρ_c converges.

**Item 121: the heavy tails are the coarse angular profile of each shell. A uniform Chernoff bound on the tree martingale FAILS (VERIFIED, `experiments/e153_heavy_tails.py`, law14, θ = ½, c = 7..13).**
- **Location.** Apart from the trivial j = 0 (S = mass ≈ 0.47), the top-10 values of S_c(j) sit at j with high 3-adic valuation, v₃(j) ≈ c − 4 or c − 5:

  | c | v₃ of the top j | top S |
  |---|---|---|
  | 13 | 9, 9, 9, 8, 8 | 0.056 |
  | 12 | 8, 8, 7, 7 | — |
  | 11 | 7, 7, 6, 8 | — |
  | 10 | 6, 5, 7, 6 | — |
  | 9 | 5, 6, 4, 5 | — |

  Each value appears twice (j and −j). The magnitudes are 0.05–0.066 at every c, which is the D_c plateau.
  - For such j, cos(2πk′j/3^c) depends only on k′ mod 3^{c−v₃(j)}, with 3^{c−v₃(j)} = 81–243. **So the heavy tails are the non-uniformity of the shell's angular profile at a fixed coarse resolution of about 3^4–3^5 bins, about 10–14% of the mass, stationary in c.** The 12-bin profile is uniform to ≤ 1% (item 118); this structure is finer.
- **Consequence for the ladder excess.** For class v the dominant contributions come from shells c = v + d with small d (2 ≲ d ≲ 6), seen at angular resolution 3^d.
  - This explains the stationarity of the per-class profile (item 116): it is the stationary coarse angular profile of the shells.
  - It also explains the onset depth d ≈ 7 (item 114): enough coarse-profile terms have to align.
  - The fine-resolution part (d large) is the generic sub-Gaussian part with spread s_c ≈ C·3^{−c/2}.
- **Exponential moments.** The sibling log-mgf A_c(λ) at λ = λ₀·3^{c/2}:
  - Its **mean over parents is constant in c**: 0.019, 0.15, 0.84 for λ₀ = 0.3, 1, 3 at every c = 7..13. That is sub-Gaussian at the natural scale.
  - Its **maximum over parents grows like 3^{c/2}** (λ₀ = 1: 20.7, 36.6, 64.4, 112, 196, 341, 592), driven by the about 0.35% of parents whose max child exceeds 10 sd.
  - So the falsification criterion of item 121 is met for the maximum: no uniform Chernoff bound exists.
- **Proof strategy implied (SPECULATION).** Split each shell into a coarse part (resolution 3^d, d ≤ d₀) and a fine part.
  - (a) The coarse part is a stationary, finite-dimensional profile, so the class-v excess from shells v+2..v+d₀ is a fixed finite computation in the limit. The current data suggest it stays below the first-separation slack R_{v+1}/2 plus δ.
  - (b) The fine part is a sub-Gaussian tree martingale with summable scale 3^{−c/2}. Its path maximum is bounded via Chernoff with mean-type (not max-type) mgf.
  - Both need proofs about μ_θ in multiplicative coordinates (GAP).

**Item 122: the coarse angular profile of the shells is stationary in a frame rotating by ×2 per level, g_c(r) ≈ g_{c−1}(−r/2) (VERIFIED, `experiments/e154_coarse_profile.py`, law14, m = 14).**
- Let g_c^{(d)} be shell c's spectral mass pushed to the units r mod 3^d and normalized.
  - **The distance to uniform converges to a nonzero value.** At ½: TV(g_c, uniform) is 0.123 at d = 4 (c = 11..14: 0.1239, 0.1227, 0.1230, 0.1230) and 0.153 at d = 5. At 0.6 it is 0.090 (d = 4), still slowly decreasing.
  - **The plain shell-to-shell distance stays large:** TV(g_c, g_{c−1}) = 0.110, 0.100, 0.093, 0.085 (d = 4, ½), shrinking only about ×0.92 per shell.
  - **With the best unit rotation applied it is small:** min_a TV(g_c, g_{c−1}(a·)) = 0.042, 0.035, 0.030, 0.026, 0.022, 0.021, 0.019 (c = 8..14, d = 4).
  - The best a is the same at every c: **a = 40 mod 81** (d = 4) and **a = 121 mod 243** (d = 5, from c = 10). Both satisfy 2a ≡ −1 (mod 3^d), so a = −1/2.
  - With the reflection symmetry r ↔ −r (real law), g_c(r) ≈ g_{c−1}(r/2): consecutive shells' coarse spectra are related by multiplying the frequency by 2.
- **Reading.**
  - INFERENCE: the limit profile g_∞^{(d)} exists in the rotating frame, with the residual distance shrinking about ×0.92 per level. The 12–15% non-uniformity at resolution 3^4–3^5 (item 121's heavy tails) is a fixed profile rotated by ×2 each level.
  - SPECULATION: the ×2 rotation is the spectral trace of the IFS step X = 2^{−a}(3X′+1), a multiplication by powers of 2, under which one level of depth corresponds to one factor of 2 in frequency. Compare the operator-level halving identity K(χ) = θK(χ∘h) of items 59/69. Deriving it exactly is item 124.
- **Consequence for H_δ.** In the rotating frame the class-v excess at depth d is a Fourier coefficient of a fixed profile, ĝ_∞^{(d)} at a frequency multiplied by (−2)^{±c}.
  - A j that stays aligned over many shells must hit peaks of ĝ_∞ along the orbit j′·(−2)^c in (Z/3^d)^×. Since −2 has large multiplicative order mod 3^d (2·3^{d−1}), such alignment is only partial. That is a concrete mechanism for the bounded path maximum (CONJECTURE).

**Item 123: level-independence of the shells is exact (PROVED, two lines; this replaces the queued rational check).**
- The map i ↦ z_i = (4^i − 1)/3 mod 3^m is a bijection Z/3^m → Z/3^m, and z_i mod 3^{m−1} depends only on i mod 3^{m−1}, since 4^i mod 3^m depends on i mod 3^{m−1} (4 has order 3^{m−1}).
- So ν_{m−1} is the push-forward of ν_m under i ↦ i mod 3^{m−1}, and the unnormalized DFTs satisfy F_{m−1}(k) = F_m(3k).
- Hence P_m(3^{m−c}k′) = P_c(k′) for every shell c ≤ m: an exact identity, not approximate.
- Consequences: K_m(T_j) = Σ_{c ≤ m} S_c(j) with S_c independent of m (used in items 112–122), shell mass = Q_c − Q_{c−1}, and S_m(j) = K_m(T_j) − K_{m−1}(T_j).
- Float check: the e151 shell masses equal Q_c − Q_{c−1} to all printed digits at every c ≤ 13.

**Item 124: the ×2 rotation is COARSE-SCALE ONLY. It fails at fine resolution, so there is no exact renormalization identity between shells (VERIFIED, `experiments/e155_renorm.py`, law14, θ = ½, c = 6..14).**
- Test: TV(A∘(a·), B), where A and B are the pushes of P^{(c)} and P^{(c−1)} to k′ mod 3^d. In this convention a = ±2 is item 122's a = −1/2.

  | resolution d | a = 2 | a = 1 (no rotation) |
  |---|---|---|
  | 4 (coarse) | 0.042 → 0.019 (c = 8..14) | 0.19 → 0.085 |
  | c−3 | 0.27–0.30 | 0.30–0.31 |
  | c−2 | 0.34–0.36 | 0.37–0.38 |
  | c−1 | 0.43–0.45 | 0.45–0.46 |

  - At fine resolution the rotated and unrotated distances are nearly equal: the fine structure of consecutive shells is essentially unrelated. That is the generic sub-Gaussian part of item 119.
  - The falsification criterion of item 124 is met: no exact operator relation, only an asymptotic coarse profile.
- **Duality (PROVED, Fourier).** The coarse profile of shell c at resolution 3^d is determined by the values S_c(j) for v₃(j) ≥ c − d, and conversely. These are near-identity ladder states, which lie in the clean regime of item 109 when d ≤ v₃(j)+1.
  - So the rotating stationary profile is a statement about the low-digit/top-block correlations C of item 109 at a fixed number d of top digits. INFERENCE: those correlations, as functions of the low-digit class, are stationary in depth up to the relabelling by 2. The derivation from the IFS remains OPEN (GAP).

#### Item 125 — clean-regime correlations, digit side (e156)

Setup: z = y + 3^v t, with top block t ∈ Z/3^L. W_v(u₀, k) is the sum over y with 1+3y ≡ u₀ (mod 3^L) of |b̂_k(y)|², where b̂ is the DFT in t of μ_{v+L}(y + 3^v t). It is normalised over k ≠ 0. Runs: L = 3, v = 3..11, law14 at θ = ½ and θ = 0.6 (peak 651 MB, capped).

- **VERIFIED (both θ).** W_v converges as v → ∞. TV(W_v, W_{v−1}) falls geometrically, by ≈ ×0.82 per level:
  - θ = ½: 0.181 → 0.040;
  - θ = 0.6: 0.154 → 0.019.
- **VERIFIED.** The limit depends on k only through v₃(k): it is constant on unit orbits in Z/3^L. Evidence:
  - The TV to the per-v₃-class average tends to 0 (θ = 0.6: 0.085 → 0.015).
  - The self-distance TV(W_v∘(k ↦ 2k), W_v) tends to 0 (θ = ½: 0.103 → 0.032; θ = 0.6: 0.115 → 0.013).
  - 2 generates (Z/27)^×, so 2-invariance is the same thing as orbit-constancy.
  - The limit is still far from uniform in k: the TV to k-uniform stays at 0.3585 (½) and 0.450 (0.6). That residual is the valuation-class mass (k = 0 removed) together with the u₀ dependence.
- **VERIFIED.** The approach to the limit rotates. The best relabel matching W_v to W_{v−1} is always a = 1 (low-digit class unchanged) and b = 2 (top-block frequency k ↦ 2k), at every v and both θ. With it the TV drops to 0.008 (½) and 0.006 (0.6), 4–5× below the plain TV.
  - So the deviation W_v − W_∞ is, to leading order, transported by k ↦ 2k per level. This is the digit-side form of item 122's ×(−1/2) shell rotation; the sign and inverse depend on the convention for the dual variable.
- **Correction to the item-125 hypothesis.** The relabelling acts on the *top-block frequency*, not on the low-digit class (a = 1 throughout).
- **Reading (INFERENCE).** The "stationary coarse profile" splits into two parts:
  - (i) an orbit-constant limit, which is the angular-equidistribution statement of item 120 at coarse resolution plus fixed v₃-class weights;
  - (ii) a transient deviation that contracts by ≈ 0.8 per level and is carried by ×2.
  
  This suggests a linear transfer operator on the digit-side spectrum with a leading non-trivial eigenvalue ≈ 0.8 whose eigenvector is twisted by k ↦ 2k. That operator has not been derived (GAP).
- **Break attempt.** Both θ values agree, so the effect is not a ½ artefact. L = 4 was not run (cost 3× per v); it is queued as part of item 127.

#### Item 127 — the exact digit-side transfer operator (e158)

**Branch decomposition (PROVED; VERIFIED to 2e−16).** Write μ = Σ_a β_a, with β_a(z) = p_a μ(y_a(z))·1[2^a z ≡ 1 (3)] and y_a(z) = (2^a z − 1)/3. Then, exactly,

  W_v = D W_{v−1} + X_v,  (DW)(u₀,k) = Σ_a p_a² Σ_{y mod 3^L : 1+3y ≡ u₀, 2^a y ≡ 1 (3)} W(2^a y mod 3^L, 2^{−a}k).

- The proof is short. Within one branch, z′ − z = 3^v d corresponds to Y′ − Y = 3^{v−1}·2^a d, so the top block is multiplied by 2^a. A carry c(y) only changes the phase.
- X_v collects the cross-branch terms (a ≠ a′ of equal parity). These are dilation pair states.
- Numerical check at v = 7, θ = ½: the stationarity residual is 1.7e−10; the identity holds to 2e−16 relative.

**u₀-marginal closes (PROVED).** Summing over u₀ gives F_v^diag(k) = Σ_a p_a² F_{v−1}(2^{−a}k). On each valuation class k = 3^e·unit, the units mod 3^{L−e} are cyclic and generated by 2. So the characters χ_r are eigenvectors, with

  λ_r = Σ_a p_a² e^{−2πi r a/ord} = (Σp_a²)·ĝ(−2πr/ord),  ĝ(φ) = (1−θ²)e^{iφ}/(1−θ²e^{iφ}),  Σp_a² = (1−θ)/(1+θ) = A₂/3.

- Here ĝ is the characteristic function of a under the weights ω_a = p_a²/Σp² = (1−θ²)θ^{2(a−1)}. Note ω₁ = 1 − θ² = 3/4 at ½, the same weight as the self-loop of sigma_status.
- **VERIFIED.** The full 243- or 2187-dimensional D (including u₀) has exactly this top non-constant relative eigenvalue:

  | θ | L | numerical | \|ĝ(2π/ord)\| |
  |---|---|---|---|
  | ½ | 3 | 0.9742 | 0.974 |
  | 0.6 | 3 | 0.951 | 0.951 |
  | ½ | 4 | 0.9970 | 0.99701 |

- Consequence (PROVED from the formula): the relative spectral gap at resolution 3^L is 1 − |ĝ(2π/(2·3^{L−1}))| ~ c_θ·9^{−L}. It closes at fine resolution.
- The phase of ĝ is the "×2 rotation": transport by 2^{−a}, dominated by a = 1. This explains item 125's b = 2.

**Item 125's 0.82 is pre-asymptotic (FALSIFIED as a rate).**
- The prediction "leading eigenvalue ≈ 0.82" is wrong: the slowest relative mode is 0.974 at ½, L = 3.
- Pre-registered check (law17, ½, L = 3): the normalised L2 decay of the orbit-non-constant part kept *rising* (VERIFIED):

  | v | 9 | 10 | 11 | 12 | 13 | 14 |
  |---|---|---|---|---|---|---|
  | rate | 0.865 | 0.869 | 0.874 | 0.881 | 0.887 | 0.892 |

  law14 and law17 agree to four digits on the overlap.
- The same rising pattern appears at θ = 0.6 (0.768 → 0.833 vs asymptote 0.951) and at L = 4 (0.905 → 0.923 vs 0.997).
- The single 0.910 mode is transported coherently: its amplitude ratio is 0.93–0.95 and its phase +0.137/level, against the eigenvalue phase of +0.142 (VERIFIED).

**Cross-branch inflow X (VERIFIED, θ = ½).**
- X carries only 0.1–0.16% of the k ≠ 0 mass; the near-identity sector is almost closed under D.
- X's share of the non-constant part shrinks about ×0.84 per level (0.122 → 0.055 over v = 9..14). It is weakly anti-aligned with DW (cos ≈ −0.08 to −0.10).
- INFERENCE: the 0.84 is numerically close to the inflow rate of the slow mode in sigma_status (≈ 0.85 at ½). Not tested; queued as item 130.

**Reading (INFERENCE).**
- The digit-side "stationary rotating profile" is, to leading order, a deviation transported by a random multiplication 2^{−a} on the top-block frequency.
- It contracts only through phase mixing over the geometric law of a. That mixing is slow (gap ~9^{−L}) and vanishes at fine resolution.
- So there is no uniform-in-resolution spectral gap on this side. Any bound must use the inflow X or the mass bookkeeping instead.
- Open consistency question: item 122 found a stationary 12–15% coarse shell non-uniformity, while W tends to an orbit-constant limit (item 129).
- **LEAN (`DigitOp.lean`, core Lean 4, compiles).**
  - Theorems:
    - `branch_top`: the in-branch top-block identity;
    - `gen27`, `gen81`: 2 generates the units mod 27 and 81, with order 18 and 54;
    - `lift_bij27`: for each a mod 18, y ↦ 2^a y is a bijection onto the u₀-classes mod 27, which is the fact behind the closed marginal recursion;
    - `geom_weight`: (1+θ)Σ_{a<n}(1−θ)²θ^{2a} = (1−θ)(1−θ^{2n}).
  - Axioms: the decide facts use none; `branch_top` uses propext and Quot.sound; `geom_weight` uses propext, Classical.choice and Quot.sound (via grind).
  - Translation: `geom_weight` is a polynomial identity stated over Int; it therefore holds in Z[θ], in particular at θ = ½.
  - The eigenvalue statement itself (characters of ⟨2⟩ are eigenvectors of the marginal operator) is one-line multiplicativity and is not formalised.


#### Item 129 — coarse shell profile = u₀-twisted digit spectrum; the "stationary" profile decays (e159, e154)

**Correction to item 127 (PROVED).** The spectrum is real, so W(u₀,k) = W(u₀,−k). Since −1 = 2^{ord/2}, only *even* characters r are excited.
- The relevant slowest mode is r = 2, with relative eigenvalue |ĝ(2π·2/ord)|:

  | θ | L | r = 2 eigenvalue |
  |---|---|---|
  | ½ | 3 | 0.910 |
  | ½ | 4 | 0.988 |
  | 0.6 | 3 | 0.842 |

  The r = 1 values listed in item 127 (0.974, 0.997, 0.951) have zero amplitude.
- This explains why the 0.974 mode amplitudes were noise, and why the 0.910 mode was the coherent one.
- The law17 rate 0.892 at v = 14, still rising, is now close to its asymptote 0.910 (VERIFIED trend).

**Twisted duality (PROVED in the clean regime v = c − d ≥ d − 1; VERIFIED to ≤ 6e−15, d = 2, 3, θ = ½, 0.6, all v).**
- For j = 3^v j′, T_j acts as the translation z ↦ z + 3^v·u₀(z)·j′·ε mod 3^c, where ε = (4^{3^v} − 1)/3^{v+1} mod 3^d. This uses (1 + 3^{v+1}ε)^{j′} ≡ 1 + 3^{v+1}j′ε mod 3^{v+1+d} when v+1 ≥ d.
- Hence the coarse profile of shell c at resolution 3^d is

  g_c(r) ∝ Σ_{u₀} W_{c−d}(u₀, C·r·u₀^{−1}),  C = ±ε^{−1}.

  The sign is the k ↦ −k symmetry. Observed: ε = 7 (d = 2) and 16 (d = 3); the best C is 4/5 and 22/5.
- **Consequence (PROVED).** If W(u₀,·) is k-orbit-constant, g_c is uniform. So the limit found in items 125/127 forces the coarse profile to become uniform.

**Item 122's "stationary nonzero limit" is FALSIFIED as asymptotic (VERIFIED, law14).** TV(g_c, uniform) decays geometrically:

| θ | d = 2 (c = 2..14) | rate | d = 3 | rate |
|---|---|---|---|---|
| ½ | 0.2665 → 0.0101 | ≈ 0.78 | 0.2774 → 0.0642 | ≈ 0.94 |
| 0.6 | 0.2712 → 0.0026 | ≈ 0.645 | 0.2695 → 0.0386 | ≈ 0.89 |

- At d = 4 the per-level decay is ≥ 0.985: ½ is flat at 0.123 for c = 11..14, and 0.6 goes 0.0924 → 0.0898. This is unresolved at c ≤ 14 (INFERENCE: it also decays, slowly).
- Item 122's plateau was the d = 4–5 slow decay seen over too few levels.

**Who sets the rate (VERIFIED).** I iterated D alone (no inflow) from the true W_{v₀} and computed the twisted profile.
- D-only decays at ≈ 0.64 (½) and ≈ 0.52 (0.6) at d = 2, matching the r = 2 predictions 0.655 and 0.524.
- The truth decays more slowly: ≈ 0.78 and ≈ 0.645. The same holds at d = 3.
- So the coarse profile is **sustained by the cross-branch inflow X**, even though X carries only ~0.15% of the mass.

**Reading for the gap (INFERENCE).**
- The heavy tails of item 121 are a *transient* coarse profile. At each resolution d it decays geometrically, at a rate set by X, and that rate → 1 as d grows.
- So a bound on sup_j of the coarse part must control the X-driven profile uniformly in d. Neither D's gap (which closes like 9^{−L}) nor stationarity can supply it.
- Item 130 (X's rate vs the sigma slow mode) is now the sharper question.

#### Item 130 — X's decay rate is not the sigma slow mode; it tracks 1 − θ² (e158)

The mass-normalised decay rate of |N X_v| (the orbit-non-constant part of the cross-branch inflow, L = 3, v = 6..11, law14) is VERIFIED to be:

| θ | rate | 1 − θ² | sigma slow mode |
|---|---|---|---|
| ½ | 0.744–0.758 (mean 0.751) | 0.750 | ≈ 0.85 |
| 0.52 | 0.724–0.743 (mean 0.733) | 0.730 | ≈ 0.82 |
| 0.6 | 0.62–0.70, oscillating (mean 0.66) | 0.64 | — |

- **FALSIFIED: "X's rate = the sigma slow mode".** It misses by ≈ 0.09–0.10 at both ½ and 0.52, beyond the pre-set 0.03 threshold. The ×0.84 of item 127 was the share |N X|/|N W|, a ratio of two rates, not X's own rate.
- **INFERENCE (3 θ values; the 0.6 value is noisy): X's non-constant part decays at ω₁ = 1 − θ² per level.** That is the relative weight of the a = 1 branch. The candidate 3p₁² is excluded, since it gives 0.691 at 0.52.
- **No mechanism yet.** A natural guess is that the dominant cross pair state is carried along by one more a = 1 step, but this has not been derived.
- The X mass share itself is erratic: at 0.52 it changes sign, so X's k ≠ 0 mass crosses zero. Only the non-constant norm has a clean rate.
- **Consistency with item 129 at d = 2.** If the true rate is max(D rate, X rate), it should be 0.75 at ½ and 0.64 at 0.6. Observed: 0.78 and 0.645 (consistent).
- **Not explained at d = 3.** The truth (0.94 at ½, 0.89 at 0.6) is slower than both D (0.910, 0.842) and X (0.75, 0.66). Either the projection of X on the twisted r = 2 mode decays more slowly than |N X|, or the regime is pre-asymptotic. Queued in item 132.

#### Item 131 (scoped) — anatomy of the inflow X: an exact θ²-tower over the (1, 1+2s) cross terms (e160)

**Tower identity (PROVED).** y_{a+1}(z) = y_a(2z), so β_{a+1}(z) = θ·β_a(2z) and the parity conditions agree.
- The map z ↦ 2z sends the low class to u₀ ↦ 2u₀ − 1 and the top block to t ↦ 2t + c(y). The carry phase cancels in a cross term, because both branches are evaluated at the same z.
- Hence X^{(a+1,a′+1)}(2u₀−1, 2^{−1}k) = θ²·X^{(a,a′)}(u₀,k). This map is a permutation, so it preserves norms and commutes with the orbit projector. So

  X_v = Σ_{s≥1} Σ_{a≥1} θ^{2(a−1)} Π^{a−1} X_v^{(1,1+2s)}.

**VERIFIED (law14, L = 3, v = 4..9, θ = 0.4, ½, 0.6).**
- Within each tower the share ratios are exactly θ²: 0.160, 0.250, 0.360. The decay rates are identical at every v.
- (1,3), i.e. s = 1, dominates: it accounts for 93–99% of |N X|. The (1,5) family is small and erratic, with sign changes.
- The mass-normalised rate of (1,3) against 1 − θ²:

  | θ | rate of (1,3) | 1 − θ² |
  |---|---|---|
  | 0.4 | 0.822 → 0.832 (rising) | 0.84 |
  | ½ | 0.747–0.760 | 0.750 |
  | 0.6 | 0.63–0.70, oscillating (mean 0.662) | 0.64 |

  The INFERENCE "rate ≈ 1 − θ²" holds to ≈ 0.02 but is not exact.
- **Meaning.** The (1,3) term is the cross-spectrum between the Y-branches a = 1 and a = 3. Since u_{Y₃} = 4u_{Y₁}, these are pairs at the ladder state T₁ refined by digits. So the inflow into the identity sector is fed by the near-T₁ sector.
- The closed (identity + near-T₁ + …) system is not built; it is queued as item 133.

#### Item 132 — the d = 3 twisted rate is D's r = 2 mode; D is nilpotent off the marginal (e159, e161)

**Spectrum of D on k-even, non-constant functions (VERIFIED, e161; exact matrices).** D commutes with k ↦ −k, so the even subspace is invariant.
- The nonzero spectrum there is exactly the marginal |ĝ| set:
  - ½: 0.9099, 0.7593, 0.6547;
  - 0.6: 0.8418, 0.6385, 0.5244.
- On the u₀-dependent complement every eigenvalue is 0, so D is nilpotent there. D does not leave the marginal subspace invariant (|DM − MD| ≈ 0.05), so the u₀-dependent part feeds the marginal part with a lag. That coupling is non-normal.
- **INFERENCE:** this lag is why short-v rates can exceed |λ| transiently.

**Linear (L2) twisted analysis at d = 3 (VERIFIED).** The earlier TV ratios (≈ 0.94) were a nonlinearity artefact.
- **θ = ½.** The non-uniform twisted norm decays at 0.9168 (v = 8), 0.9163, 0.9157 (law14).
  - **Pre-registered:** "declines toward 0.910 on law17". Observed: 0.9150, 0.9136, 0.9124 at v = 12, 13, 14. CONFIRMED.
  - X's twisted share is 4.3% → 2.3%, anti-aligned (cos ≈ −0.3), with its own rate 0.740–0.758 ≈ 1 − θ².
- **θ = 0.6.** The rate rises 0.79 → 0.885 (v ≤ 11), above ρ = 0.842, while X decays faster (≈ 0.70).
  - INFERENCE: this is a non-normal transient, which must turn over to 0.842. It is untested because there is no law > 14 at 0.6.

**1 − θ² test (item 130/131 inference).**
- θ = 0.4: (1,3) rate 0.822–0.832 vs 0.84. Passes the 0.02 criterion marginally, and is drifting toward 0.84.
- θ = 0.7: rates 0.456, 0.731, 0.487 vs 0.51. **Inconclusive**: the oscillation is too large, and the (1,5) family carries up to 0.19 of |N W|, so a single-rate description fails.
- Status stays INFERENCE for θ ≤ 0.6.

**Net picture (items 125–132).** The coarse shell profile at resolution 3^d equals the u₀-twisted digit spectrum. It is driven by:
- (i) the exact diagonal operator D, whose relevant rates are the even-character values |ĝ(2πr/ord)| and which is nilpotent off the marginal;
- (ii) the inflow X, a θ²-tower dominated by the near-T₁ sector and decaying at ≈ 1 − θ².

The asymptotic rate at resolution 3^d is max(|ĝ(2π·2/ord_d)|, rate of X). That gives X at d = 2 and D at d ≥ 3. It tends to 1 as d grows, so there is no resolution-uniform decay. This is the precise form of the obstruction to a uniform δ in H_δ from this side (INFERENCE).

#### Item 133 — the near-T₁ sector (source of X) has no self-loop (algebra, brute force, LEAN)

**PROVED.** Suppose (Y, Y′ = 4Y+1) is a T₁ pair with Y = 2^{−b}(3W+1) and Y′ = 2^{−b′}(3W′+1). Then

  3W′ + 1 = 2^{b′−b+2}(3W+1) + 2^{b′}.

- Reading this mod 3 with 2^n ≡ (−1)^n gives (−1)^{b′−b} + (−1)^{b′} ≡ 1. This holds iff b′ − b and b′ are both odd, i.e. **b even and b′ odd**.
- The predecessor state is then W′ = 2^{b′−b+2}W + (2^{b′−b+2} + 2^{b′} − 1)/3: an affine state with an odd power-of-2 dilation.
- It is never a ladder state 4^s, never the identity, and never T₁ itself.
- So the T₁ sector has **no self-loop**, and it is fed only by odd-dilation affine states.
- VERIFIED by brute force (mod 3⁶, b, b′ ≤ 10): the only admissible parity pattern is (b even, b′ − b odd).
- LEAN: `t1_pred_parity` in `DigitOp.lean`, decided for b, b′ < 20, no axioms.

**Pre-set falsification met.** Item 133 asked whether the 1 − θ² rate of X comes from a near-T₁ self-loop. There is none, so that explanation is FALSIFIED.
- Status of "X rate ≈ 1 − θ²": it stays an empirical INFERENCE, approximate to ±0.02 (0.4, ½, 0.6) and inconclusive at 0.7.
- If it is real, it must be a property of a longer cycle in the affine pair-state graph of item 80 (identity ← T₁ ← (2^{odd}, β) ← …). That graph is the same object whose DMD gave the sigma slow mode (items 80, 86). The two rates differ (item 130), so they are different cycles or modes of that graph.
- No further derivation this round.

#### Item 134 — pre-registered turnover of the θ = 0.6, d = 3 transient (law16_0.6, e159)

- **Data.** law16 at θ = 0.6 was generated under caps (peak 344 MB; D₁₆ = 0.87445). It agrees with law14 to four digits for v ≤ 11.
- **Twisted L2 rate (VERIFIED):** 0.8748, 0.8793, 0.8847, 0.8841, 0.8818 for v = 9..13.
- **Prediction "peaks, then decreases toward 0.842; falsified if it keeps rising past 0.90": CONFIRMED.** The rate peaks at v = 11 and turns over.
  - The asymptote 0.842 itself is not yet reached. The approach is slow; INFERENCE: non-normal coupling plus rotation of the r = 2 pair.
  - Meanwhile |nonu DW|/|nonu W| → 1.0007, X's twisted share falls to 3.1%, and cos(DW, X) → −0.04.

#### Item 135 — pre-registered cross-θ test of the X rate via TV of the d = 2 shell profile: FALSIFIED; linear diagnosis

**Pre-registered test (TV, e154, law14, fit over c = 8..14): FALSIFIED.**

| θ | fitted decay | 1 − θ² | miss |
|---|---|---|---|
| 0.3 | 0.855 | 0.910 | −0.055 |
| 0.4 | 0.878 | 0.840 | +0.038 |
| 0.45 | 0.846 | 0.797 | +0.049 |
| ½ | 0.797 | 0.750 | +0.047 |
| 0.55 | 0.728 | 0.698 | +0.030 |
| 0.6 | 0.650 | 0.640 | +0.010 |

The test misses by more than 0.03 at four θ values; the criterion was two or more. At θ = 0.3 the latest TV ratio (0.834) is even faster than D's mode |ĝ(2π/3)| = 0.868, so these TV ratios are not asymptotic.

**Diagnosis, not a rescue (linear L2 twisted observable, e159, d = 2, v = 8..12).**
- X's **own** rate matches 1 − θ² to ≈ 0.01:
  - θ = 0.3: 0.896–0.901 vs 0.910;
  - θ = 0.4: 0.831–0.837 vs 0.840;
  - θ = 0.45: 0.789–0.803 vs 0.798;
  - θ = ½: 0.735–0.769 vs 0.750.
- The **total** rate is still converging toward it from either side:
  - θ = 0.3: 0.835 → 0.873, rising;
  - θ = 0.45: 0.873 → 0.827, falling;
  - θ = ½: 0.812 → 0.762, falling.
- At θ = 0.4–0.5, cos(DW, X) is near +1: X and the D-transported part are aligned. At θ = 0.3 they are not.

**Status.**
- "X's non-constant part decays at 1 − θ²" is strengthened on the linear observable, to ±0.01 at θ = 0.3–0.5 and ±0.02 at 0.52–0.6. It stays an INFERENCE without a mechanism (item 133 excluded a T₁ self-loop).
- "The shell profile's TV decays at 1 − θ² for c ≤ 14" is FALSIFIED. The window is pre-asymptotic.
- **New pre-registration, item 136, committed before running:** on law17 at ½, the total d = 2 linear twisted rate at v = 13, 14 lies in [0.745, 0.762].

#### Item 136 — pre-registered law17 d = 2 test: CONFIRMED, with a caveat

- **Run.** law17, θ = ½, d = 2, linear twisted observable (e159).
- **Total rate (VERIFIED):**

  | v | 10 | 11 | 12 | 13 | 14 | 15 |
  |---|---|---|---|---|---|---|
  | rate | 0.7800 | 0.7683 | 0.7622 | **0.7545** | **0.7492** | 0.7437 |

  The registered interval was [0.745, 0.762] at v = 13, 14, so the prediction is **CONFIRMED**.
- **X's own rate:** 0.7693, 0.7503, 0.7670, 0.7459, 0.7511, 0.7520 (≈ 0.75 = 1 − θ²).
- **Caveat (outside the registered scope).** v = 15 gives 0.7437, below 1 − θ² and still falling. Meanwhile cos(DW, X) falls steadily (0.86 → 0.61) and X's share stays at ≈ 0.18.
- So the total may overshoot and return, or its asymptote may lie below 1 − θ²; the latter would happen if the D part partly cancels X. Undecided; no law beyond 17 is available at ½.

#### Item 137 — mechanism for X's 1 − θ² rate: the single-branch self-loop of 2Z+1 (e162, LEAN)

**Chain (PROVED; LEAN `loop_2z1`, `link_2z1_t1`, `link_t1_id` in `DigitOp.lean`, omega).** Denominators are cleared over Int; the 3-adic statements are the same linear identities, with 2 cancellable.
- **Self-loop.** 2Z+1 → 2Z+1 through branches (1,1): 2Y = 3W+1, 2Y′ = 3W′+1 and W′ = 2W+1 give Y′ = 2Y+1.
  - It is the only self-loop. For b = b′ ≥ 2 the offset becomes 2^{1−b} ≠ 1; for b ≠ b′ the dilation changes.
- **Link to T₁.** 2Z+1 → T₁ through (2,1): 4Y = 3W+1, 2Y′ = 3W′+1 and W′ = 2W+1 give Y′ = 4Y+1.
- **Link to identity.** T₁ → identity through (1,3): 2Z = 3Y+1, 8Z′ = 3Y′+1 and Y′ = 4Y+1 give Z′ = Z.
- So the cross-branch inflow X into the identity sector runs through **2Z+1 → T₁ → identity**. The 2Z+1 self-loop has weight 3p₁²; relative to the identity-sector growth A₂ = 3Σp_a² that is ω₁ = p₁²/Σp² = 1 − θ².
- A single-branch loop moves the refined digit structure by a permutation, with no averaging over a. INFERENCE: so its non-constant part decays at exactly that weight ratio, unlike D, whose averaging over a produces |ĝ|.

**Pre-registered test (item 137): CONFIRMED.**
- Quantity: the refined spectrum V_w(u₀,k) of the 2Z+1 state, its orbit-non-constant L2 part, normalized by W's mass ratio (e162, law14, L = 3).

  | θ | 1 − θ² | rate, w = 8..11 | max miss |
  |---|---|---|---|
  | ½ | 0.75 | 0.7499, 0.7469, 0.7453, 0.7483 | 0.005 |
  | 0.6 | 0.64 | 0.6515, 0.6448, 0.6245, 0.6592 | 0.019 |

  Both are within the registered ±0.02. At 0.6 the non-constant part is only 1e−4 of |V|, so float32 noise is plausible in the oscillation.
- The 2Z+1 pair mass relative to W's mass is ≈ constant at ½ (rate 1.0006) and grows at 0.6 (1.34). So the mass and the non-constant structure of 2Z+1 behave differently. This is the item-138 question.

**Reading (INFERENCE).** The coarse shell profile, i.e. the heavy tails of item 121, is fed through the identity sector by the 2Z+1 dilation state. That is the same state that carries about 98% of D_k (sigma_status).
- Its digit-level non-uniformity is transported by a single branch, so it decays only at ω₁ = 1 − θ² per level relative to mass.
- The D-transported part has rate |ĝ| → 1 at fine resolution; the X part has rate ω₁.
- This links the H_δ obstruction (shell coarse profile) and the s_k slow mode to the same pair state.

#### Item 138 — the 2Z+1 inflow is orbit-constant at the refined level (e163)

**Exact split.** On both members, branch a = 1 maps Z′ = 2Z+1+3^wδ to Y′ = 2Y+1+3^{w−1}·2δ, with top block t ↦ 2t + c. Hence

  V_w = p₁²·D₁V_{w−1} + I_w,  (D₁V)(u₀,k) = Σ_{y: 1+3y ≡ u₀, y ≡ 2 (3)} V(2y, 2^{−1}k).

D₁ is the a = 1 part of D.

**VERIFIED (law14, L = 3, w = 5..11).**

| quantity | θ = ½ | θ = 0.6 |
|---|---|---|
| inflow non-constant share \|N I\|/\|I\| | 0.012 → 0.0011 | ≤ 0.002 → 0.0000 |
| share of N V carried by self-loop transport | 98.5% | 89–94% |
| inflow mass share | 0.2516 | 0.5199 |
| implied self-loop mass share | 0.748 | 0.480 |
| 3p₁² | 0.75 | 0.48 |

- The registered prediction was "the inflow is mostly orbit-constant; falsified if its non-constant share is ≥ 50%". **CONFIRMED** by a wide margin.
- The self-loop mass shares match 3p₁² at both θ. This is consistent with sigma_status's self-loop weight 3/4.
- The inflow mass, normalized by W's mass ratio, is constant to 1e−3 (rate 0.9986–1.0041). The sigma slow mode (≈ 0.85) concerns the *increments* of this mass, which are below this run's resolution, so it is not tested here.

**Reading (INFERENCE).** The 2Z+1 state carries two separate things:
- (i) a mass part, fed by an orbit-constant inflow, whose increments carry the s_k slow mode;
- (ii) a digit-level non-uniform part, transported almost purely by its single-branch self-loop, which therefore decays at ω₁ = 1 − θ².

Only (ii) reaches the coarse shell profile, through the chain T₁ → identity. That is why X's non-constant part shows 1 − θ² while D_k shows ≈ 0.85.

#### Item 139 — closed three-sector model (identity, T₁, 2Z+1) reproduces the coarse-profile dynamics (e164–e166)

**Exact maps at the pair-sum level (PROVED; (B) VERIFIED to 5e−16).** Here G^S_w(y,δ) = Σ_t μ(y+3^w t)·μ(ψ_S(y+3^w t) + 3^wδ).
- **Loop:** G^{2Z+1}_w(2^{−1}(3Y+1), δ) ⊇ p₁²·G^{2Z+1}_{w−1}(Y, 2δ).
- **(A):** G^{T₁}_w(4^{−1}(3W+1), δ) ⊇ p₂p₁·G^{2Z+1}_{w−1}(W, 2δ).
- **(B):** G^{id}_v(2^{−1}(3Y+1), δ) ⊇ p₁p₃·[G^{T₁}_{v−1}(Y, 8δ) + G^{T₁}_{v−1}(Y, −8δ)].
- **Tower:** G^{(a)}(y,δ) = θ^{2(a−1)}·G^{(1)}(2^{a−1}y, 2^{a−1}δ).
- Every map has the form G_out(f(y), δ) += c·G_in(y, sδ). Since f is compatible with u₀-classes, each one factors through class-level spectra: S_out(u_out,k) += c·Σ_{u_in → u_out} S_in(u_in, s^{−1}k).

**Explanatory power (VERIFIED, ½, L = 3, v = 5..9).**
- (A) applied to the true 2Z+1 sector reproduces the true T₁ sector's non-constant part: norm ratio 0.99–1.01, cos ≥ 0.999. The other T₁ predecessors, (4,3), (2,3) and (4,1), add only orbit-constant structure.
- The model X = Tower∘B∘A(V^{2Z+1}) reproduces the true X's non-constant part: norm ratio 0.98–1.00, cos ≥ 0.996.

**LOOP spectrum (PROVED; VERIFIED e166).**
- LOOP = p₁² × (a 3-to-1 class map) × (k ↦ 2^{−1}k). After one step its image is a permutation action, so every non-nilpotent eigenvalue has modulus p₁².
- Relative to λ₀ = Σp_a² this is exactly **ω₁ = 1 − θ²**. Numerically: 0.7500 at ½ (L = 2, 3) and 0.6400 at 0.6, with phases ±1/3 (L = 2) and ±1/9, 2/9, 3/9 (L = 3).
- This is the exact origin of X's 1 − θ² rate. It closes items 130–137.

**Closed model iterated from truth at v₀ = 6 only (no data afterwards), L = d = 2, ½.**

| v | 8 | 9 | 10 | 11 | 12 |
|---|---|---|---|---|---|
| model | 0.8099 | 0.7926 | 0.7790 | 0.7681 | 0.7593 |
| truth (law14) | 0.8122 | 0.7917 | 0.7800 | 0.7683 | 0.7622 |

- The model's X stays at cos +1.000 with the true X, and the twisted non-uniformity ratio model/truth is 0.992–0.998 after six free levels.
- **Pre-registered item 139** ("miss ≤ 0.01 at v ≥ 12 against law17"): model 0.7522, 0.7464, 0.7418 vs law17 truth 0.7545, 0.7492, 0.7437 at v = 13, 14, 15. Maximum miss 0.0029: **CONFIRMED**.
- The model also reproduces the v = 15 dip below 1 − θ² (item 136's caveat).
- **Model prediction beyond the data:**
  - the rate falls to a minimum of 0.7322 at v = 20;
  - it overshoots to 0.7523 at v ≈ 36;
  - it then settles to 0.750 (0.7504 at v = 45).
  
  This is a damped transient. D's homogeneous modes (0.655) decay relative to the ω₁-forced response by (0.655/0.75)^n, and its phases interfere. The asymptote is 1 − θ²; this is untestable without a law of depth ≥ 22.

**Status.** At resolution 3², the coarse shell profile at θ = ½ is now *explained*: a closed linear model built from exact maps (PROVED), driven by the digit non-uniformity of the 2Z+1 state, with only an initial condition taken from data. The remaining approximation, VERIFIED small, is dropping the orbit-constant inflows (≤ 1.5%).

#### Item 140 — the closed three-sector model at L = d = 3: FALSIFIED (pre-registered); diagnosis

**Pre-registered predictions (e165, L = 3, iterated from truth at v₀ = 6).**
- **(i) θ = ½, v = 12–14 within 0.005 of law17: FAILED.** Model 0.9074, 0.9063, 0.9054 vs truth 0.9150, 0.9136, 0.9124. The miss is ≈ 0.007 and systematically low. X stays at cos 0.991–0.999.
- **(ii) θ = 0.6, peak at v = 11 ± 1 of height 0.8847 ± 0.01: FAILED.** The model has no peak (≈ 0.83–0.84 throughout), and its X drifts from the truth (cos 0.988 → 0.855 by v = 11).

**Diagnosis (VERIFIED).** I replaced the closed 2Z+1 evolution (LOOP only) by the *true* 2Z+1 sector at each level, which includes its inflow.
- θ = ½: d = 3 rates 0.9135, 0.9140, 0.9144, 0.9140, 0.9134, 0.9127 (v = 8..13) vs truth 0.9168, 0.9168, 0.9163, 0.9157, 0.9150, 0.9136.
  - The miss is ≤ 0.0017 at v ≥ 11, so at ½ **the whole d = 3 error is the dropped 2Z+1 inflow**.
  - Its non-constant part is only ~1.5% per level (item 138), but it accumulates in D's slow r = 2 mode at L = 3.
- θ = 0.6: still 0.8620 vs 0.8847 at v = 11, a miss of 0.02. One step from the true 2Z+1 sector, the model X has cos 0.98–0.996 and norm ratio 0.92–1.02 (e164). The missing ~5% of X lands in D's slow mode.
  - INFERENCE: the missing pieces are the s = 2 tower ((1,5), the T₂ sector, with share ≈ 0.02–0.036 of |N W| at 0.6, item 131) and the other T₁ predecessors (4,3), (2,3), (4,1).

**Status.**
- The three-sector model is quantitatively valid at d = 2, θ = ½ (item 139).
- At d = 3, θ = ½ it needs the 2Z+1 inflow. That is the sigma slow-mode chain translation → 2Z−1 → G → E → 2Z+1 (item 85), now at the refined level.
- At θ = 0.6 it also needs the T₂ sector.
- This links the two phenomena more tightly. The same inflow that carries the s_k slow mode supplies the residual of the coarse profile at finer resolution (INFERENCE).

#### Item 141 — resolvent form of the forced regime (e167): CONFIRMED (consistency)

- **Formula.** LOOP's non-nilpotent eigenpairs (λᵢ, eᵢ), with |λᵢ| = ω₁λ₀, give the forced solution W_v = Σᵢ cᵢλᵢ^{v−6}(I − D/λᵢ)^{−1} M eᵢ, where M = Tower∘B∘A.
- **Check.** Its twisted non-uniformity matches the iterated closed model (L = 2, ½, v₀ = 6) to within 0.3% at v = 40..45: ratios 0.99695, 0.99867, 1.00005, 1.00110, 1.00184, 1.00232.
  - The registered criterion was ≤ 1%.
  - The ±0.25% residual is D's homogeneous part, still decaying as (0.655/0.75)^n ≈ 0.005 at n = 39.
- **Meaning.** Asymptotically, the coarse profile at resolution 3² is a fixed resolvent image of the 2Z+1 digit non-uniformity, rotating with LOOP's phase (±1/3 per level) and decaying exactly as ω₁ = 1 − θ² relative to mass. This is a statement about the model; its validity at ½, d = 2 is item 139.

#### Item 144 — what is missing at θ = 0.6, d = 3: other T₁ predecessors, not T₂ (e165 diagnostics)

All runs: law14_0.6, L = 3, iterated from v₀ = 6. The table lists the d = 3 twisted rate at v = 8, 9, 10, 11.

| variant | v = 8 | 9 | 10 | 11 | miss at v = 11 |
|---|---|---|---|---|---|
| truth | 0.8635 | 0.8748 | 0.8793 | 0.8847 | — |
| true 2Z+1 + A (item 140) | 0.8455 | 0.8538 | 0.8594 | 0.8620 | 0.023 |
| + true T₂ tower ((a, a+4) cross terms) | 0.8461 | 0.8540 | 0.8631 | — | change ≤ 0.004 (OOM at v = 11) |
| **true T₁ sector (bypass A)** | 0.8623 | 0.8714 | 0.8751 | 0.8778 | **0.007** |

Findings (VERIFIED):
- T₂ is not the main missing piece; adding it changes the rates by at most 0.004.
- The main error at 0.6 is in map A, i.e. in keeping only the 2Z+1 predecessor of T₁. The other T₁ predecessors (item 133: b even, b′ odd) are:
  - (4,3) → 2W+3, weight p₄p₃;
  - (2,3) → 8W+5, weight p₂p₃;
  - (4,1) → (W+1)/2, weight p₄p₁.
  
  At 0.6 their weights relative to p₂p₁ are θ⁴ = 0.13 and θ² = 0.36, so they are not negligible, and they carry non-constant digit structure. The one-step cos of 0.994–0.999 hid norm errors of 4–8% that accumulate in D's slow mode.
- With the true T₁ sector the residual is 0.001–0.007, growing with v. INFERENCE: the residual is s ≥ 2 towers plus the model's approximations.

**Pre-registered falsification of 144** ("the θ = 0.6 d = 3 peak still missed by > 0.01 after adding T₂"): **fired**. T₂ does not fix it. The correct fix is the other T₁ predecessors (item 145).

#### Item 142 (rescoped) — which resolutions carry the clean-regime excess? Simultaneous alignment at every d (e168)

**Rescoping (stated honestly).** The queued version wanted model operators at d up to 5, i.e. dense matrices of size 19683², ≈ 3 GB. Item 140 had also shown the model is inaccurate at d ≥ 3. So I first asked the decision-relevant question: at the worst j, which resolutions d = c − v carry the excess K_m(T_j) − Q_v = (Q_v − Q_{v+1})/2 + Σ_{c=v+2}^{m} S_c(j)? The model-based bound is re-queued as item 146.

**VERIFIED (law14; the identity holds to ≤ 9e−8).** Worst-j shell contributions S by resolution d:

| θ | (v, m) | worst excess | j | d2 | d3 | d4 | d5 | d6 | d7 |
|---|---|---|---|---|---|---|---|---|---|
| ½ | (5,11) | +0.0035 | 107406 | 0.032 | 0.056 | 0.066 | 0.047 | 0.036 | |
| ½ | (6,13) | +0.0264 | 901773 | 0.025 | 0.053 | 0.066 | 0.048 | 0.038 | 0.029 |
| ½ | (7,14) | +0.0096 | 1038825 | 0.018 | 0.046 | 0.063 | 0.047 | 0.039 | 0.030 |
| ½ | (4,9) | −0.0355 | | 0.039 | 0.055 | 0.062 | 0.042 | | |
| ½ | (3,7) | −0.0943 | | 0.041 | 0.046 | 0.051 | | | |
| 0.52 | (5,11)–(7,14) | −0.018 to −0.028 (no violation) | | | | | | | |

- **Simultaneous maxima (all 8 cases, both θ).** The worst j attains the *all-j maximum of S_c at every resolution d at once*. The coarse profiles at all resolutions peak along one nested 3-adic direction j′; the profiles are related by the ×2 transport (items 122, 127). The same j = 1038825 is worst at (7,14) for both θ.
- **Per-d maxima.** For d ≥ 4 they are ≈ stationary in v at ½: d4 0.061–0.066, d5 0.042–0.048, d6 0.036–0.039, d7 0.029–0.030. For d = 2, 3 they decay with v (d2: 0.041 → 0.018), consistent with the shell-c profile rates at fixed d (0.78 at d = 2, ≈ 0.92 at d = 3; item 129).
- **Peak at d = 4.** Beyond it the maxima fall ≈ ×0.73–0.80 per unit of d.
- **Violation mechanism.** A violation occurs when Σ_d max_d S exceeds the base (Q_{v+1} − Q_v)/2 ≈ 0.233 (½). At ½ the margin is ≤ +0.026. At 0.52 the base is smaller (0.141–0.158) and so are the shells (Σ ≈ 0.11–0.13), so there is no violation at these (v, m).

**Inferences.**
- INFERENCE: the clean-regime excess is a *coherent sum over resolutions*, dominated by d ≈ 3–6, which is beyond the d = 2 range where the closed model is accurate.
- INFERENCE (extrapolation): with per-d maxima ≈ 0.06·0.78^{d−4} for d ≥ 4, the clean-regime sum at ½ is about 0.24 + 0.11 ≈ 0.35. That gives a sup excess ≈ +0.1 over Q_v at large v, consistent with the δ ≈ 0.12–0.15 allowed by data (item 112).
- SPECULATION: each fixed-d term eventually decays, at max(|ĝ_d|, ω₁) per level with |ĝ_d| → 1 as d grows. The undecayed terms are those with d ≳ log₉ v, so the sup excess might shrink slowly, like a small power of v. Untested; it would need v ≫ 10.

#### Item 145 — the T₁ sector is exactly θ × the halved 2Z+1 sector (refined halving); items 144–145 reduce to 143 (e169)

**Refined halving identity (PROVED; VERIFIED to ≤ 1.4e−8 at θ = ½, 0.6 and w = 6, 8, 10, the float32 stationarity floor).**

  G^{T₁}_w(Y/2 mod 3^w, δ) = θ·G^{2Z+1}_w(Y, δ).

- **Proof.** T₁(Y/2) = 2Y+1, so the second members coincide. By the tower identity, μ(z/2) = θμ(z) + p₁μ((z−1)/3)·1[z ≡ 1 (3)].
- On the support of 2Z+1 pairs Y ≡ 2 (mod 3), because Y ≡ 1 forces 2Y+1 ≡ 0. So the extra term vanishes.
- The top block maps t ↦ t/2 with a carry, which is a bijection.
- LEAN: the integer cores `halve_t1` and `pair_support` (omega). This is the refined form of the operator-level halving of items 59 and 69.

**Exact predecessor decomposition (PROVED; e169).** For a target ψ_T(Y) = m_T·Y + a_T:

  G^T_w(2^{−b}(3W+1), δ) = Σ_{valid (b,b′)} p_b p_b′·G^{P}_{w−1}(W, 2^{b′}δ),  ψ_P(W) = 2^{b′−b}m_T·W + (2^{b′−b}m_T + 2^{b′}a_T − 1)/3.

- The valid pairs are those where the constant is a 3-adic integer:
  - for 2Z+1, b and b′ both odd: (1,1) loop, (3,1) → (W+1)/2, (1,3) → 8W+5, (3,3) → 2W+3, …
  - for T₁, b even and b′ odd: the same predecessor states with b ↦ b+1, weight × θ. The e169 output sequences are identical term by term, as the halving identity requires.
- **VERIFIED (θ = 0.6, L = 3, w = 9).** The eight heaviest predecessors reproduce the target's non-constant part with norm ratio 0.9966 and cos +0.9999.
  - The loop or (2,1) term alone gives 1.0064 / +0.9972, i.e. ≈ 7.5% of the direction is missing.
  - That is the non-constant inflow of item 138.
- Item 145's criterion was "norm 1 ± 0.01 with the true predecessors": **CONFIRMED**.

**Consequences.**
- The three-sector model is really two sectors: identity and 2Z+1, with T₁ = θ·halved 2Z+1 at the same depth.
- Item 144's "true T₁ fixes θ = 0.6" means "using the true 2Z+1 one level later fixes it". Map A was effectively h∘LOOP and dropped exactly one step of inflow.
- So at both θ the **only** missing piece is the non-constant inflow into 2Z+1 from (W+1)/2, 8W+5, 2W+3, …
- **Self-loops among these predecessors (PROVED).** For a b = b′ loop, a_T(3 − 2^b) = m_T − 1. Of the states above, only 2Z+1 (b = 1) and (Z+1)/2 (b = 2, relative weight θ²(1−θ²)) have self-loops; 8W+5 and 2W+3 do not.
- Item 143 is now: close the inflow using the (Z+1)/2 loop and the loop-free links.

#### Item 143 — closing the 2Z+1 inflow: scalar slaving FALSIFIED; no finite closure yet (e163)

- **Hypothesis tested.** Item 138 found |N I|/|N V| ≈ 1.5% at every w (½), which suggested that the inflow's non-constant part is slaved to V. If so, N I_w ≈ c·N(p₁²D₁V_{w−1}), and the closure would be a rescaled loop.
- **Result (VERIFIED, law14, L = 3, w = 7..11): FALSIFIED.**

  | θ | cos(N I_w, N loop V_{w−1}) | best scalar c | residual |
  |---|---|---|---|
  | ½ | −0.24 to +0.03 | −0.0038 to +0.0005 | 0.970–0.999 |
  | 0.6 | −0.23 to +0.26 | −0.024 to +0.015 | 0.965–0.998 |

  The inflow's digit structure is nearly orthogonal to the loop image. It is independent structure, coming from the other predecessor states of item 145: (Z+1)/2 via (3,1), 8Z+5 via (1,3), 2Z+3 via (3,3), (5,1), (1,5), …
- **Status of the pre-registered item 143** ("½, d = 3 model within 0.003 at v = 12–14 with the refined E → 2Z+1 link"). **NOT ACHIEVED.** No finite closure has been built.
  - The predecessor states form the infinite affine graph (items 73, 85). Of these, only (Z+1)/2 has its own self-loop (b = 2, relative weight θ²(1−θ²)).
  - (Z+1)/2 is the transpose of 2Z−1, the state in item 85's chain, which is itself related to the translation state Z−1 by halving.
  - So the residual of the coarse-profile model at d = 3 is fed by the **same translation → 2Z−1 → … → 2Z+1 chain that carries the s_k slow mode**. That connection is now concrete at the digit level (INFERENCE from the exact predecessor structure; the rates are not yet matched).
- Follow-up queued as item 148: a multi-state closure with an explicit truncation.

#### Item 147 — pre-registered per-d maxima at v = 8 (law17, coset method e170): FALSIFIED on 2 of 4 counts

**Method (VERIFIED).** For j = 3^v j′, K_c(T_j) is a sum over 3^v coset autocorrelations of length 3^{c−v}, so there is no 3^c FFT; peak memory was 1.43 GB at c = 17.
- On law14 at (7,14) it reproduces e168 exactly (worst +0.00962 at j = 1038825, identical per-d values).
- The first-separation check K_{v+1} = (3Q_v − Q_{v+1})/2 holds to 6 digits, and the identity residual is ≤ 3.8e−8.

**Results (½, v = 8; base (Q_v − Q_{v+1})/2 = −0.2333).**

| m | #j | #violations | worst excess | at j |
|---|---|---|---|---|
| 15 | 1458 | 0 | −0.0138 | 5616216 |
| 16 | 4374 | 2 | +0.0090 | 19965123 |
| 17 | 13122 | 4 | **+0.0262** | 66128319 |

- Per-d all-j maxima: d2 0.0126, d3 0.0431, d4 0.0575, d5 0.0440, d6 0.0378, d7 0.0297, d8 0.0228, d9 0.0172.
- The worst j has d3 = 0.0378, *below* the d3 maximum. All its other d values equal the maxima.

**Pre-registered scoring.**

| prediction | observed | verdict |
|---|---|---|
| d4 ∈ [0.058, 0.068] | 0.0575 | **MISS** (by 0.0005) |
| d5 ∈ [0.042, 0.050] | 0.0440 | pass |
| d2 < 0.018 | 0.0126 | pass |
| simultaneous maxima at every d | fails at d3 | **MISS** |

Verdict: **FALSIFIED.**

**What the data say instead (VERIFIED, v = 3..8 at ½).**
- The decay front moves to larger d as v grows.
  - d4 maxima are 0.051, 0.062, 0.066, 0.066, 0.063, 0.058 for v = 3..8. They rise to a peak at v ≈ 5–6, then decay (≈ ×0.92 per v at v = 8).
  - d2 and d3 already decay, and d ≥ 5 is still ≈ flat: d5 0.047 → 0.044, d6 0.039 → 0.038, d7 0.030.
  - This is consistent with the INFERENCE of item 142 that each fixed-d term eventually decays and the large-d terms decay later.
- New resolutions continue the geometric tail: d8/d7 = 0.77 and d9/d8 = 0.75, matching the ×0.78 extrapolation.
- Simultaneous alignment is approximate, not exact. At v = 8 one resolution (d3) peaks elsewhere, costing 0.0053.
- Violations persist and are not shrinking yet: the worst excess is +0.026 at (8,17), comparable to +0.0264 at (6,13).
  - The upper bound from the per-d maxima is Σ = 0.2647, i.e. a margin of +0.031 over the base.
  - **H_δ at δ ≈ 0.03–0.04 is consistent with v ≤ 8 (CONJECTURE). It is not falsified.**

#### Item 148 — multi-state digit-level closure: FALSIFIED; the predecessor graph is an open tree (e171)

**Construction.** A BFS from 2Z+1 over exact predecessors (b, b′ ≤ 7, path weight ≥ 0.01 relative to the loop) found 6 states: 2Z+1, 8Z+5, 32Z+21, 128Z+85, (Z+1)/2 and 2Z+3.

**One-step closure (VERIFIED, ½, L = 3, w = 7).**
- 2Z+1 is reproduced to norm 0.9985 and cos +1.0000.
- **Every other state has zero predecessors inside the set**: the restricted sum is 0.
- Their predecessors are further out:
  - the (1,3)-type chain 2Z+1 ← 8Z+5 ← 32Z+21 ← 128Z+85 ← …, i.e. 2^{2k+1}Z + c_k, each step a further factor θ²;
  - the (Z+1)/2 branch, which has its own b = 2 loop.
- The graph is an **open tree with only two loops**: 2Z+1 at b = 1 and (Z+1)/2 at b = 2 (PROVED for the states listed, item 145). No finite set of states is closed. This confirms item 73 at the digit level.

**Closed iteration** (truth at v₀ = 7 only; non-root states die after one step).
- The model rate is 0.895, 0.947, 0.950 at v = 9..11, against truth 0.917, 0.916, 0.916.
- That is worse than the 2-state model (item 140: ≈ 0.909).
- Pre-registered criterion "within 0.003 at v = 12–14": **FALSIFIED.**

**Reading (INFERENCE).** The non-constant inflow into 2Z+1 at depth w is a sum over tree paths, each carrying the *initial* digit non-uniformity of a far-out dilation state transported inward with weight ∏ p_b p_b′.
- So it is not generated by any finite recurrence. Each path is a permutation-type transport with weight θ^{(b+b′)}, so the inflow's rate is governed by the tree's growth versus its weights.
- The best finite description remains the 2-state model (identity + 2Z+1). Its d = 3 residual (≈ 0.007 at ½) is this tree inflow.
- Item 146 (a model-based bound at d ≤ 6) is therefore not pursued with this approach.

#### Items 149–150 — the decay front at v = 9 (FALSIFIED, small misses) and the Σ-max bound (e170, law17)

**Item 149: pre-registered predictions at v = 9.**

| prediction | observed | verdict |
|---|---|---|
| M₅ < 0.0440 | 0.0444 (flat) | **MISS** |
| M₆ ∈ [0.0361, 0.0399] | 0.0356 | **MISS** (just low) |
| M₂ < 0.010 | 0.0085 | pass |

Verdict: **FALSIFIED.** The decay front is not sharp: d5 is still flat at v = 9 while d6 slips.
- v = 9 per-d maxima (m ≤ 17, so d ≤ 8): 0.0085, 0.0404, 0.0560, 0.0444, 0.0356, 0.0282, 0.0222.
- The worst j now misses the per-d maxima at d2, d6, d7 and d8, so alignment is degrading with v.
- No violations at v = 9 for m ≤ 17: the worst excess is −0.0083 at m = 17. The clean regime extends to m = 19, which is beyond the data.

**Item 150: the Σ-max bound, Σ_d M_d(v) − (Q_{v+1} − Q_v)/2, over the complete clean regime.**

| v | d range | Σ − base | actual worst excess |
|---|---|---|---|
| 3 | d ≤ 4 | −0.076 | |
| 4 | d ≤ 5 | −0.032 | |
| 5 | d ≤ 6 | +0.003 | +0.0035 |
| 6 | d ≤ 7 | +0.027 | +0.0264 |
| 7 | d ≤ 7 of 8 | +0.010 | |
| 8 | d ≤ 9, complete | +0.031 | +0.0262 |
| 9 | d ≤ 8 of 10 | +0.002 | |

- For v = 7, adding d8 ≈ 0.023 gives ≈ +0.033. For v = 9, adding d9, d10 ≈ 0.017, 0.013 gives ≈ +0.032.
- So **inside the clean regime, Σ − base plateaus at ≈ +0.03 for v = 6..9** (VERIFIED where complete, INFERENCE with one or two extrapolated shells). Because alignment is near-simultaneous, the actual excess is close to this bound.
- **Falsification clause as written** ("Σ − base > 0.05 at any v, *including* the geometric tail"): the infinite tail Σ_{d > 2v+1−v} (≈ 0.017·0.78/(1−0.78) ≈ +0.06) puts the tail-inclusive bound at ≈ +0.09 > 0.05. So it **FIRES**: the Σ-max bound cannot certify sup excess ≤ 0.05.
  - Those tail shells, however, lie in the non-clean regime m > 2v+1, where this per-d table is not the right object.
  - The overall sup over (j, m) was ≈ 0.12, with δ coming from small v (item 112), so it is consistent.

**Net (INFERENCE).**
- The clean-regime excess is bounded by ≈ 0.03 for v ≤ 9 and is not growing.
- The large excesses behind δ ≈ 0.12 come from the non-clean regime and small v.
- A proof of H_δ would need (a) a clean-regime bound of this coherent-sum type and (b) a separate argument for the non-clean regime (GAP).

#### Item 151 — small-v excess lives in low conductor shells, not coherent sums (e168); the relative hypothesis H_Ψ

**Data (VERIFIED, ½, law14).**

| (v, m) | worst excess | base | worst j attains per-d max at | dominant contributions |
|---|---|---|---|---|
| (2, 14) | +0.0920 | −0.2308 | 7/11 (d4, d7–d12) | spread |
| (1, 14) | +0.1103 | −0.2381 | 2/12 (d2, d4) | **d2 = 0.101 (shell c = 3)** |
| (0, 13) | +0.0731 | −0.3333 | 2/12 (d3, d5) | **d3 = 0.115 (c = 3)**, d5 = 0.079 (c = 5) |

- At (1, 14), 16452 of 1062882 j values (1.5%) violate.
- **Pre-registered "same coherent-sum structure"** (falsified if the worst j attains the per-d maxima at fewer than half the d values): **FALSIFIED at v = 0 and 1**, holds at v = 2.
- At small v the excess is carried by **low conductor shells c = 3..6**. By item 123 these are level-independent, fixed finite objects, which is why the δ of item 112 is a stable constant.

**Relative hypothesis H_Ψ and reduction (PROVED, from earlier PROVED steps; θ = ½).**
- At ½, Q_c − Q_{c−1} = s_c, which is the shell mass. Define S_m := max_{c ≤ m} s_c. Note S_m ≥ s₁ = 2/3.
- **Step 1 (items 105, 118).** K_m(T_j) − Q_v = −s_{v+1}/2 + Σ_{c=v+2}^{m} S_c(j).
- **Step 2.** H_Ψ: Σ_{c=v₃(j)+2}^{m} S_c(j) ≤ Ψ·S_m for all j and m. Under it, the excess is at most Ψ·S_m, using −s_{v+1}/2 ≤ 0 since Q is nondecreasing.
- **Step 3 (overlap formula with `wsum_add_const`).** s_{n} ≤ 0.688 + (2/3)·Ψ·S_{n−1}. Here 0.688 = Σ_j 2·4^{−j} Q_{v₃(j)}, and Q_{min(v₃(j), n−1)} ≤ Q_{v₃(j)} because Q is nondecreasing.
- **Step 4 (induction).** If b := 2Ψ/3 < 1, then S_n ≤ max(S_{n₀}, 0.688/(1 − b)) for all n.
- **Conclusion:** H_Ψ with Ψ < 3/2 implies sup_k s_k < ∞.
- Unlike the absolute H_δ, this version is scale-consistent: each S_c(j) is a fraction of its shell mass s_c, so the hypothesis states that **the j-aligned part of the shell sum is bounded by a fixed multiple of the largest shell mass, uniformly in m**.
- From the tables above (INFERENCE, to be checked exhaustively in item 153): (Σ S_c)/S_m ≈ (0.073 + 0.333)/(2/3) ≈ 0.61 at (0, 13) and ≈ 0.52 at (1, 14), well below 3/2.
- **Caveat.** This is a reformulation. H_Ψ is equivalent in content to a uniform excess bound, and it is a CONJECTURE (GAP). It proves nothing about Collatz or about s_k → σ.

#### Item 153 — exhaustive scan of the relative shell ratio Ψ (e172): sup Ψ = 0.620 at m = 15; not falsified

**Definition.** Ψ(j, m) = (K_m(T_j) − Q_v + s_{v+1}/2)/S_m, where v = v₃(j) and S_m = max_{c ≤ m} s_c. Here S_m = s₁ = 2/3 for every m ≤ 15. The scan covers all j mod 3^m with v ≤ m − 2 (v ≥ m − 1 contributes ≤ 0 by first separation).

**Data (VERIFIED, ½; law14 for m ≤ 14, law17 for m ≤ 15; the two laws agree to all printed digits at m ≤ 14).**
- sup Ψ by m:

  | m | 2 | 4 | 6 | 8 | 10 | 11 | 12 | 13 | 14 | 15 |
  |---|---|---|---|---|---|---|---|---|---|---|
  | sup Ψ | 0.224 | 0.375 | 0.466 | 0.537 | 0.577 | 0.591 | 0.601 | 0.610 | 0.616 | **0.620** |

- The argmax is always at v = 0, on low conductor shells as in item 151. The spot values of item 151 are reproduced: (0,13) 0.6097 and (1,14) 0.5226.
- Increments for m = 9..15: 0.0211, 0.0184, 0.0144, 0.0101, 0.0083, 0.0059, 0.0047. The ratios are ≈ 0.71–0.82 (mean ≈ 0.78). m × increment falls (0.108, 0.083, 0.070), so the growth is faster-than-1/m decaying and the sup is not growing logarithmically.
- Per-v sup at m = 15: v0 0.620, v1 0.529, v2 0.494, v3 0.451, v4 0.470, v5 0.458, v6 0.428, v7 0.398, v8 0.329, …. The higher-v series still rise by ≈ 0.015 per level, with shrinking increments. INFERENCE: clean regime ≈ (0.03 + 0.233)/0.667 ≈ 0.40, plus the non-clean tail (≈ 0.06/0.667), gives ≈ 0.49, below the v0 series.

**Pre-registered falsification** ("sup Ψ > 1.2, or growth extrapolating past 1.5 by m ≈ 30"): **NOT FIRED.**
- Geometric extrapolation (×0.78) gives sup Ψ → ≈ 0.64.
- Even constant increments of 0.0047 give ≈ 0.69 at m = 30.
- The margin to the threshold 3/2 is a factor ≈ 2.3 (INFERENCE beyond m = 15).

**Reading.** *(Item 159 challenged this: a near-T₁ path looked non-decaying. Items 161/164 bounded that path, since its plateau ends at c = 2k+1 and heights fall ×0.745/k. So '→ ≈ 0.64' stands as INFERENCE, resting on the 2k+1 rule beyond the data.)* H_Ψ with Ψ ≈ 0.64 is consistent with all data. It is a CONJECTURE, and by item 151 it would imply sup s_k < ∞. Since S_m = 2/3 is attained at c = 1, the relative form here coincides numerically with an absolute bound: excess ≤ (2/3)·0.64 − s_{v+1}/2.

The open content is unchanged: a uniform-in-m bound on the v = 0 shell sums, a finite family of low conductor shells plus the aligned fine tail (GAP). Nothing here proves anything about Collatz.

#### Item 154 — LEAN: the H_Ψ ⇒ bounded induction (`experiments/lean/PsiBound.lean`, core Lean 4)

**What is proved.** The file is integer-scaled: b = p/(p+r) with r > 0, and all quantities are Nat. Every theorem below depends only on [propext, Quot.sound]; there is no sorry.

| theorem | statement |
|---|---|
| `runMax` (definition) | the running maximum S_n = max_{c ≤ n} s_c |
| `le_runMax` | s_c ≤ S_n for c ≤ n |
| `step` | r·X ≤ M, (p+r)·a ≤ M and (p+r)·y ≤ (p+r)·a + p·X together give r·y ≤ M |
| `psi_bound` | if ∀n, (p+r)·s_{n+1} ≤ (p+r)·a + p·S_n, then ∀n, r·S_n ≤ max(r·s₀, (p+r)·a) |
| `psi_bound_each` | the same bound for each term s_n |

- **Non-vacuity.** The tight instance p = 2, r = 3, a = 3 with s ≡ 5 = a/(1−b) satisfies both hypothesis and conclusion with equality. A violating step is refuted by `decide`.

**Translation, checked by hand.**
- Dividing the hypothesis by p + r gives s_{n+1} ≤ a + b·S_n.
- Dividing the conclusion by r gives S_n ≤ max(s₀, a/(1−b)), using (p+r)/r = 1/(1−b). This is exactly Step 4 of item 151, with n₀ = 0.
- Nat stands in for reals on a common rational grid. The inequality algebra is homogeneous and order-only, so the real-valued version is the same proof over an ordered field (not formalized; no Mathlib).

**Numerical validation (VERIFIED, scratchpad v154.py, seed 154).**
- 20000 random real sequences, 60 steps each, including extremal steps s = a + b·S: **0 violations**.
- Negative control: b = 1 escapes (S₁₀₀ = 69.5).
- Item-151 instance: Ψ = 0.64 gives b = 0.427 and sup s ≤ max(2/3, 0.688/0.573) = **1.20**, conditional on H_Ψ (true s ≈ 0.47).

**Not formalized.** Steps 1–3 of item 151 are not formalized here: the overlap formula and shell decomposition are proved in the paper and in earlier Lean files, and `wsum_add_const` is in CondBound-family files. H_Ψ itself is a CONJECTURE (item 153: consistent, sup Ψ = 0.620 at m ≤ 15). Nothing about Collatz is proved.

#### Items 155–156 — the v = 0 sup runs along one 3-adic integer j*; its shell series decays ×0.76 (e173, law17)

**Item 155: 3-adic convergence of the argmax (VERIFIED, ½, m ≤ 15).**
- Classes are taken mod ±, since K_c(T_{−j}) = K_c(T_j).
- From m = 8 on, the argmax at level m is a lift of the argmax at level m − 1. Agreement depths with the previous argmax are 7, 8, ∞, ∞, ∞, 12, 13, ∞ (m = 8..15), i.e. at least m − 1.
- The representatives are 1250, 5311 (m = 9–12), 526130, 1068193 (m = 14–15).
- Before m = 8 the argmax switches lineage (m = 4–7, depths 1–5).
- The top-2 gap is 2.6e−2 → 6.8e−3 (m = 10 → 15). For m ≥ 10 the runner-up is a *sibling*: it agrees with the argmax mod 3^{m−1}.
- **Pre-registered falsification** (depth not growing / top-2 gap < 1e−4 at distinct residues mod 3⁶): **NOT FIRED.**
- So for 8 ≤ m ≤ 15, sup Ψ is the partial sum of one fixed series: sup_j Ψ(j, m) = (3/2)·Σ_{c=2}^{m} S_c(j*), with j* ∈ Z₃ a single 3-adic integer.

**Item 156: shell profile along j* (VERIFIED).**
- S_c(j*) for c = 2..15: 0.0272, **0.1149**, 0.0430, **0.0792**, 0.0449, 0.0317, 0.0173, 0.0141, 0.0123, 0.0095, 0.0068, 0.0055, 0.0040, 0.0031.
- The sum is 0.4135, so Ψ = 0.6203, consistent with item 153.
- Shells c = 3 and 5 carry 47% of the sum, which is the low-conductor dominance of item 151.
- S_c decreases monotonically from c = 5.
- Ratios for c = 9..15 are 0.813, 0.876, 0.775, 0.710, 0.812, 0.718, 0.793. They oscillate with period ≈ 2 (cf. the even-r / k ↦ 2k structure of items 125–127; INFERENCE).
- **Pre-registered** (ratio over c = 10..15 in [0.70, 0.85]; falsified if ≥ 0.9 or S_c not monotone): **CONFIRMED**. Observed 0.710–0.812, mean 0.762.

**Reading.**
- INFERENCE: along j* the tail beyond c = 15 is ≈ 0.0031·0.762/0.238 ≈ 0.010, giving Ψ_∞(j*) ≈ 0.635. *(This is along j* only. Item 159's near-T₁ challenger is bounded by items 161/164.)*
- The remaining risk to H_Ψ is a *lineage switch*: another 3-adic direction with a slower tail overtaking j* at larger m. Before m = 8 switches did happen, so this is not hypothetical. Queued as item 159.
- SPECULATION: if the sup is attained along finitely many directions with geometric tails, H_Ψ reduces to (i) finitely many low shells (item 157) plus (ii) a uniform geometric tail bound ≈ 0.78 per shell. (ii) would be the D-transport rate at d ≥ 4 (items 142, 147). Not proved.

#### Item 157 — exact low-conductor certificate (e174, exact rationals, θ = ½)

**Method.** Shells are level-independent (item 123), so for v₃(j) = v, Σ_{c=v+2}^{m} S_c(j) = K_m(T_j) − K_{v+1}(T_j). Its max over j is an exact rational computed from the exact law mod 3^m (the e138 recursion), using integer arithmetic over a common denominator. It runs in 3 s for m ≤ 7 and 220 s at m = 8 (denominators up to 8725 bits, 86 MB).

**Exact maxima (PROVED by exact computation; floats of the exact rationals).**

| m | v = 0: max Σ_{c=2..m} S_c | argmax j | Ψ | v = 1: max Σ_{c=3..m} S_c | argmax j | Ψ |
|---|---|---|---|---|---|---|
| 5 | 0.285878533158 | 112 | 0.42882 | 0.195835488782 | 120 | 0.29375 |
| 6 | 0.310881079112 | 131 | 0.46632 | 0.249243503477 | 120 | 0.37387 |
| 7 | 0.340966879137 | 937 | 0.51145 | 0.268494790567 | 609 | 0.40274 |
| 8 | **0.358256846122** | 1250 | 0.53739 | **0.292471538049** | 3036 | 0.43871 |

- Floats of the exact Q₀..Q₇ are 1, 1.666666666667, 2.142857142857, 2.604431823198, 3.068646231616, 3.534161151368, 4.000329912369, 4.465821342206.
- s₁ = 2/3 is asserted exactly in the script. Q₂'s float is consistent with 15/7, i.e. s₂ = 10/21, but the fraction itself was not printed.

**Pre-registered falsification** (exact vs float disagreement > 1e−9): **NOT FIRED.**
- The float pipeline (law14, float32 stored, float64 sums) differs from exact by +1.5e−10, +2.8e−10, +4.6e−10 and +5.6e−10 at the four m ≤ 7 certificate points. At m = 8 it agrees to all 5 printed digits (Ψ 0.53739 / 0.439).
- This is at the float32 storage floor, and all differences are positive, i.e. systematic.
- Control: a different law file (law14g5) differs by 0.15–0.43, so the comparison discriminates.

**Reduction this gives (PROVED arithmetic, conditional).**
- For every j with v₃(j) = 0 and every m ≥ 8: Σ_{c=2}^{m} S_c(j) ≤ 0.358256846122 + Σ_{c=9}^{m} S_c(j). For v = 1 the constant is 0.292471538049.
- So H_Ψ (Ψ < 3/2, i.e. shell sum < 1) at v = 0 and v = 1 follows from a **fine-tail bound**: Σ_{c≥9} S_c(j) ≤ 0.641 (v = 0) or ≤ 0.707 (v = 1), uniformly in j and m.
- Observed tail along j* (item 156): Σ_{c=9}^{15} = 0.055, plus ≈ 0.010 extrapolated. That is a factor ≈ 10 margin (INFERENCE beyond m = 15).
- This bound is not attained at j*, since the low part and the tail peak at different j. Using the max of each separately is a valid upper bound, not a tight one.
- The remaining GAP for v ≤ 1 is now purely the fine tail c ≥ 9 (and the clean-regime coherent sum for v ≥ 2).

#### Item 158 (rescoped) — θ-robustness: the comparison survives at 0.45 / 0.55 / 0.6 to m = 14; sup Ψ saturates off ½ (e172, law14)

**Rescoping.** Item 103 already showed the all-j comparison surviving the exhaustive m ≤ 10 scan at θ ≠ ½:
- for θ < ½ in the *adapted* form K_m(T_j) ≤ Q_v·A₂^{m−v};
- for θ > ½ in the absolute form.

The new part here is m = 11..14.

**Correction of my own pre-registration.**
- The rescoped criterion was written as "max K_m(T_j) − Q_v > 0", which is the absolute form. At θ = 0.45 that form fails from m = 5 on (+0.123 at j = 120; +0.888 at m = 14).
- That failure is **uninformative**: Q_v grows like A₂^v with A₂ = 1.138, so the absolute form is the wrong object below ½. This is item 94's "possible repair" point.
- I re-scored θ = 0.45 with item 103's adapted form, as that item defined it.

**Results (VERIFIED, exhaustive over all j mod 3^m, m ≤ 14).**

| θ | comparison | max margin over j at m = 10, 12, 14 | violations | sup Ψ at m = 10, 12, 14 |
|---|---|---|---|---|
| 0.45 | adapted (g = A₂ = 1.138) | −2.10, −3.00, −4.22 (v = 0) | **none**, m = 2..14 | 0.453, 0.414, 0.425 (relative to the growing S_m) |
| 0.55 | absolute | −0.0390, −0.0318, −0.0282 (v = 5–6) | **none** | 0.3570, 0.3587, 0.3594 |
| 0.6 | absolute | −0.0104, −0.0058, −0.0033 (v = m − 2) | **none** | 0.2537, 0.2537, 0.2538 |

- At 0.6 the margin → 0 is the first-separation term at v = m − 2, shrinking ×0.75 = A₂ per level. Item 105 showed this closed form never violates.
- At 0.55 the worst margin is shrinking slowly (≈ −0.003 per 2 levels), from the v = 5–6 clean regime. It is not violated at m = 14.

**Pre-registered** ("falsified if the comparison is violated at any of these θ"): **NOT FIRED**, once 0.45 is scored with the correct adapted form as stated above.

**New observation (VERIFIED for m ≤ 14; reading is INFERENCE).** sup Ψ saturates fast off ½ and slowly at ½:
- 0.6: constant to 4 digits from m ≈ 9 (0.2538);
- 0.55: increments 0.0016 → 0.0002 over m = 10..14 (≈ ×0.6), limit ≈ 0.360;
- ½: increments ×0.78 at m = 15, limit ≈ 0.64 (item 153).

So sup Ψ_∞(θ) ≈ 0.25, 0.36, 0.64 at θ = 0.6, 0.55, 0.5. INFERENCE: the slow ×0.78 at ½ is the critical-point slowdown; off ½ the fine-tail geometric rate is faster (≈ 0.6 at 0.55). This is consistent with the coarse-profile rates (0.645 at 0.6, item 129) and with ½ being the only θ where the ladder comparison is tight (item 103). No claim about Collatz.

#### Item 159 — lineage-switch risk: FALSIFIED. A near-T₁ path has non-decaying shells; the all-j forms of H_δ / H_Ψ are at risk (e175, e176, e177; law17, ½)

**Pre-registered (as written).** Top-20 v = 0 lineages (classes mod ±3⁸, best descendant per m ≤ 15). Falsified if any lineage's extrapolated limit exceeds j*'s, or any lineage's tail ratio is ≥ 0.9.

**Top-20 result (VERIFIED).**
- The leader is class 1250 (= j*). Its fitted ratio is 0.757 and its limit is 0.42333 in Σ S (matching item 156).
- The next limits are 0.388, 0.384 and 0.370. Ratios lie in 0.64–0.84.
- Within the top 20 nothing fires.

**Breaking it: the all-class scan (2187 classes).**
- Assuming ratio 0.9 for every class, no class overtakes.
- But the classes with the *largest last increments* are all 3-adically close to ±1:
  - r = 1 and 2188 (≡ 1 mod 3⁷);
  - 1459 (≡ 1 mod 3⁶);
  - 3160 (≡ 1 mod 3⁴);
  - 2267 (≡ −1 mod 3³).
- Class r = 1's best-descendant increments for m = 12..15 are **0.0124, 0.0130, 0.0131, 0.0126: flat**.

**The near-T₁ path (VERIFIED).**
- The best descendant of class 1 is a single 3-adic path (up to sign): j*₁ = 1 + 2·3⁸ + 3⁹ + 2·3¹¹ + 2·3¹² + 3¹⁴ + …. Each m extends the previous.
- I extended it greedily beyond the FFT range with direct dot products (e177; zero-sum check ≤ 1.1e−9):

| c | 11 | 12 | 13 | 14 | 15 | 16 | 17 |
|---|---|---|---|---|---|---|---|
| S_c(j*₁) | 0.0124 | 0.0130 | 0.0131 | 0.0126 | 0.0118* | **0.0118** | **0.0118** |
| S_c(j*) | 0.0095 | 0.0068 | 0.0055 | 0.0040 | 0.0031 | 0.0023 | 0.0018 |

  (*c = 15 from the FFT increment.) Cumulative at m = 17: j*₁ 0.1708, j* 0.4177.
- The literal j = 1 path is *not* the issue: K_m(T₁) − K₁ = 0.0642 at m = 17, with increments ≈ ×0.9 per level. Single separations j = 1 + 3^k jump by ±0.026, 0.022, 0.016, 0.012 at c = k+1 (k = 7..10, ×0.77) and then settle.
- The non-decaying gain comes from the *greedy path through the near-T₁ subtree*. Sibling spreads there are ≈ 0.018 per level (c = 16, 17), against 0.003 along j*.

**Verdict: FALSIFIED.** *(Consequences below partly withdrawn by items 161/164: the plateau ends at c = 2k+1 and heights fall ×0.745 per k, so the near-T₁ contribution is bounded.)*
- j*₁'s tail ratio over c = 13..17 is ≈ 0.97–1.0, which is ≥ 0.9.
- At ×0.974 per level, j*₁ would reach Σ S ≈ 0.61 and overtake j* (≈ 0.42).
- At a constant 0.012 per level, Σ S reaches 1 (i.e. Ψ = 3/2) near m ≈ 86, and sup_j K_m(T_j) − Q₀ would be unbounded.
- The data (c ≤ 17) cannot distinguish these cases. Item 153's extrapolation "sup Ψ → 0.64" assumed the leader and is **withdrawn**.

**Consequences.**
- **The all-j forms are at risk.** H_δ ("K_m(T_j) ≤ Q_{v₃(j)} + δ for all j, m") and H_Ψ (all j) may both be FALSE at ½ (CONJECTURE: they fail if the near-T₁ plateau persists). This is not proved either way.
- **Why this does not touch s_k (PROVED, from item 103's truncation).** The overlap weights are w_j = 2·4^{−j} for *integer* j. The tail j > n contributes ≤ (2/3)·4^{−n}·Q_{n−1}.
  - Under H_Ψ truncated to j ≤ n, the induction of item 151 still closes: Q_{n−1} ≤ 1 + (n−1)S_{n−1}, so b = 2Ψ/3 + O(n·4^{−n}). LEAN `psi_bound` applies with slightly larger b.
  - The near-T₁ path consists of residues of integers j ≈ 3^m with weight ≈ 4^{−3^m}, so it is invisible to the truncated form.
- So **the proof-relevant hypothesis is H_Ψ,trunc (j ≤ n)**, as for H_trunc in item 103. Its data are H_trunc VERIFIED to m ≤ 17 (item 94), and every small-j margin is large.
- The sup over *all residues* is the wrong target for a proof. It also mixes in the near-T₁ subtree's structure, the same T₁ sector that carries 93–99% of the inflow X (item 131). INFERENCE: the non-decaying spreads near T₁ are the digit-level D-transport slow phase (|ĝ| → 1 at fine resolution, item 127) seen through the T₁ sector.

#### Item 160 — fine-tail rate vs θ: CONFIRMED for the leader; the near-T₁ increments track the shell mass, κ(θ)·s_c (e175, law14)

**Pre-registered (leader path).**
- Claim: the tail ratio increases monotonically toward ½ and none exceeds 0.78.
- Observed (VERIFIED, m ≤ 14, last 5 increments): 0.455 (θ = 0.6), 0.62 (0.55), 0.70 (0.52), 0.753 (½).
- **CONFIRMED.**

**Near-T₁ lineage (class ≡ ±1 mod 3⁷), for comparison.**

| θ | A₂ | increments m = 11..14 | ratio | s_c ratio | increment / s_c |
|---|---|---|---|---|---|
| ½ | 1.000 | 0.0161, 0.0173, 0.0174, 0.0164 | ≈ 1.0 | 1.001 | 0.034–0.037 |
| 0.52 | 0.947 | 0.0074, 0.0074, 0.0071, 0.0063 | ≈ 0.95 | 0.948 | 0.031–0.033 |
| 0.55 | 0.871 | 0.0021, 0.0019, 0.0017, 0.0014 | ≈ 0.87 | 0.871 | 0.026–0.027 |
| 0.6 | 0.750 | 0.0002, 0.0001, 0.0001, 0.0001 | (rounding) | 0.748 | ≈ 0.015 (noisy) |

- Data are VERIFIED. The reading is INFERENCE.
- The near-T₁ best-descendant gain per level is ≈ κ(θ)·s_c, a nearly fixed fraction of the shell mass. So it decays at the shell-mass rate s_c/s_{c−1} → A₂ = 3(1−θ)/(1+θ), the L² growth multiplier.
- At ½, A₂ = 1 and s_c → σ ≈ 0.47, so the gain does not decay. This explains item 159.
- On law17 (class mod 3⁸, c = 15–17) the fraction is ≈ 0.025, so κ may drift down slowly at ½. Whether Σ_c κ_c·s_c diverges (κ ↛ 0) or converges is not decidable from c ≤ 17.
- Off ½ (θ > ½) the near-T₁ lineage is harmless: its gain sums geometrically and it stays far below the leader (at 0.55 its B is even negative).

**Reading (INFERENCE).**
- If κ stays bounded below at ½, then sup_j (K_m(T_j) − Q₀) ≳ κ·(Q_m − Q_{m₀}), which grows linearly in m. The all-j H_δ and H_Ψ would then be FALSE at ½, and the critical point would be precisely where the all-j uniform forms break.
- The ½-specific feature (A₂ = 1) is the same one that makes Q_m → ∞ (no L² density) and the ladder comparison tight (items 94–103).
- None of this affects the truncated forms (item 159). Nothing about Collatz is proved.

#### Items 161 + 164 — near-T₁ plateaus end at c = 2k+1 with heights ×0.745 per k: the item-159 threat is bounded (e178, law17, ½)

**Method.** For each separation depth k, start at j = 1 + t·3^k (t = 1, 2; the better is kept), i.e. separated from 1 exactly at level k+1. Then extend greedily (best of 3 children) to c = 17 with direct dot products.

**Data (VERIFIED).** S_c along the path:
- a jump at c = k+1 (0.064, 0.047, 0.035, 0.026, 0.020, 0.015, 0.011 for k = 4..10, i.e. ×0.74);
- a dip at k+2;
- then a **plateau** from c ≈ k+3, followed by decay ≈ ×0.75.

| k | plateau (c) | plateau ends | h_k (mean) | h_k/h_{k−1} | Σ S at c = 17 |
|---|---|---|---|---|---|
| 4 | 7–9 | **9** | 0.0430 | | 0.337 |
| 5 | 8–11 | **11** | 0.0320 | 0.74 | 0.293 |
| 6 | 9–13 | **13** | 0.0236 | 0.74 | 0.250 |
| 7 | 10–15 | **15** | 0.0175 | 0.74 | 0.210 |
| 8 | 11–17 | ≥ 17 | 0.0127 | 0.73 | 0.171 |
| 9 | 12–17 | ≥ 17 | 0.0095 | 0.75 | 0.134 |
| 10 | 13–17 | ≥ 17 | 0.0071 | 0.75 | 0.109 |

- **The plateau ends at c = 2k+1 at all four k where the end is visible (k = 4–7).** This is the near-T₁ analogue of the clean regime m ≤ 2v+1 around the identity.
- The k = 8 path (j*₁ of item 159) looked flat only because its plateau ends exactly at c = 17, the data edge.

**Item 161 pre-registered** (h_{k+1}/h_k ≤ 0.85 with the stretch growing ~linearly in k): **CONFIRMED.**
- h_{k+1}/h_k = 0.73–0.75 for k = 4..10.
- The stretch length is k − 2, i.e. from k+3 to 2k+1.

**Item 164 pre-registered** (falsified 'κ bounded below' if κ_c falls by > 30% from c = 12 to 17 on *every* path): **NOT FIRED by its letter.**
- The k = 8, 9, 10 paths are still inside their plateaus at c ≤ 17.
- The k ≤ 7 paths fall 54–75%.
- The criterion was ill-posed: κ along a fixed path is bounded below only until c = 2k+1. The relevant question is the scaling of h_k, which is geometric. I count this as a defect of the pre-registration, not as support.

**Reading (INFERENCE).**
- The near-T₁ contribution of depth k is ≈ jump + (k−2)·h_k + tail, with h_k ≈ 0.043·0.745^{k−4}. That is bounded, and it decreases to 0 as k → ∞.
- So the all-residue sup is **not** driven to infinity by this mechanism. The largest near-T₁ value is at small k: k = 4 gives ≈ 0.337 + ≈ 0.009 tail ≈ 0.35, below the leader j* (≈ 0.42).
- Projected finals: k = 8 ≈ 0.21, k = 9 ≈ 0.18, k = 10 ≈ 0.16, assuming decay ×0.75 after 2k+1.
- **This partially withdraws item 159's consequence.** The pre-registered falsification of 159 fired legitimately (a tail ratio ≥ 0.9 at c ≤ 17), but the "all-j sup may be unbounded" reading is now unlikely. The item-153 extrapolation sup Ψ → ≈ 0.64 is *restored as INFERENCE*, with the caveat that it now rests on the 2k+1 rule holding beyond the data.
- SPECULATION: the ratio 0.745 ≈ 1 − θ² = 0.75 is the 2Z+1 loop modulus (item 139; T₁ = θ·halved 2Z+1, item 145). The heights would then be the T₁-sector inflow transported k times. This is testable off ½ (item 165).
- The truncated forms remain the proof target either way.

#### Item 162 — truncated H_Ψ,trunc scan: converged at Ψ ≈ 0.30 (J = m+1) and 0.338 (J = 3m) to m = 17; not falsified (e179, law17, ½)

**Data (VERIFIED).** FFT for m ≤ 14; direct dot products for m = 15–17, where J ≤ 3m.

| m | J = m+1 | J = 3m | J = 10m | H_trunc min margin Q_v − K (over the largest J) |
|---|---|---|---|---|
| 8 | 0.3160 (j = 9) | 0.3160 | 0.3402 (j = 31) | +0.020 (j = 9) |
| 12 | 0.2983 | 0.3385 (j = 31) | 0.4293 (j = 112) | +0.030 |
| 14 | 0.2993 | 0.3376 | **0.4933** (j = 131) | **+0.0045** (j = 131) |
| 15 | 0.2992 | 0.3377 | — | +0.031 (j = 9) |
| 16 | 0.2995 | 0.3376 | — | +0.031 |
| 17 | 0.2995 | 0.3376 | — | +0.031 |

- **Pre-registered** (falsified if any restricted Ψ > 1.2): **NOT FIRED.** The maximum is 0.493.
- For J = m+1 and J = 3m the values are converged to 4 digits from m ≈ 11. They are set by single small j (9, 31), whose shell series have finished.
- For J = 10m, new j enter as m grows (112 at m = 12, 131 at m = 14). This is the approach to the all-residue sup.

**Consequence (PROVED arithmetic, conditional).**
- Item 151's induction with J = n (tail term (2/3)·4^{−n}Q_{n−1} ≤ (2/3)·4^{−n}(1 + (n−1)S_{n−1})) runs with b = 2Ψ/3 + O(n·4^{−n}).
- At the observed Ψ_trunc ≈ 0.30 this gives b ≈ 0.20, so sup s ≤ max(2/3, ≈ 0.688/0.80) ≈ 0.86 (plus the tiny tail). This is **conditional on H_Ψ,trunc** (CONJECTURE, VERIFIED to m = 17). It sits next to the absolute H_trunc ⇒ sup s ≤ 0.688 + 1/6 (item 103).
- The relative form adds no numerical gain here. Its point is the inductive structure (LEAN `psi_bound`).

**Side observation (VERIFIED).**
- The δ = 0 comparison with J = 10m is nearly violated at (m, j) = (14, 131), margin +0.0045. That is consistent with item 103's violators at j ≥ 120 (j = 120 at m = 6).
- So "J = 10m" is already too generous for the δ = 0 form, while the relative form has ample room.
- H_trunc in item 103's sense (J = m+1) keeps margin ≥ 0.020 (minimum at m = 8, j = 9).

#### Item 163 — pre-registered near-T₁ law at θ = 0.53: CONFIRMED on all three counts (e175, law16_0.53, m ≤ 14)

| prediction | band | observed | verdict |
|---|---|---|---|
| near-T₁ class (±1 mod 3⁷) increment ratio, m = 11..14 | [0.89, 0.95] (A₂ = 0.922) | 0.919 (increments 0.0049, 0.0047, 0.0044, 0.0038) | pass |
| increment / s_c | [0.026, 0.034] | 0.029–0.031 (s_c = 0.1684 … 0.1318, ratio 0.922 = A₂) | pass |
| leader tail ratio | [0.62, 0.72] | 0.676 (class 131, limit 0.2726) | pass |

- **CONFIRMED.**
- κ(θ) now reads 0.035 (½), 0.032 (0.52), 0.030 (0.53), 0.026 (0.55), ≈ 0.015 (0.6), smooth in θ.
- The leader tail ratio reads 0.753, 0.70, 0.676, 0.62, 0.455.
- The near-T₁ gain inside its plateau (c ≤ 2k+1) is κ·s_c, transported at the shell-mass rate A₂ (VERIFIED at 5 θ; mechanism INFERENCE).

#### Item 165 — near-T₁ plateau laws off ½: the 2k+1 end CONFIRMED; the height law holds only after shell-mass normalization (e178; law14_0.55, law16_0.53)

**Data (VERIFIED, c ≤ 14).** κ_c = S_c/s_c along greedy paths separated from 1 at depth k:

| θ | k | plateau κ values | plateau ends | mean κ height | raw mean S height |
|---|---|---|---|---|---|
| 0.55 | 4 | c7–9: 0.113, 0.062, 0.077 | **9** | 0.084 | 0.0109 |
| 0.55 | 5 | c8–11: 0.077, 0.049, 0.054, 0.055 | **11** | 0.0588 | 0.00615 |
| 0.55 | 6 | c9–13: 0.056, 0.034, 0.037, 0.038, 0.034 | **13** | 0.0398 | 0.00342 |
| 0.53 | 4 | c7–9: 0.115, 0.067, 0.081 | **9** | 0.0877 | 0.0193 |
| 0.53 | 5 | c8–11: 0.081, 0.053, 0.059, 0.059 | **11** | 0.0630 | 0.01218 |
| 0.53 | 6 | c9–13: 0.060, 0.038, 0.042, 0.042, 0.039 | **13** | 0.0442 | 0.0076 |

- k = 3 decays gradually from c = 6–7 (2k+1 = 7, within ±1).

**Scoring against the pre-registration.**
- **(a) Transition at c = 2k+1 (±1): CONFIRMED** (k = 3..6, both θ).
- **(b) As written** (h_{k+1}/h_k within ±0.04 of 1 − θ²): on *raw* heights the ratios are 0.564, 0.556 (0.55) and 0.631, 0.624 (0.53). That is a **MISS** by 0.09–0.14.
  - The falsification clause "(b) closer to A₂ than to 1 − θ²" does **not** fire: the distances are 0.14 versus 0.31.

**Normalized reading.** This is post hoc. I flagged the normalization issue in the session before seeing the data, but not in QUEUE.md, so it counts as post hoc.
- κ-height ratios are **0.700, 0.677 at 0.55** (1 − θ² = 0.6975) and **0.718, 0.702 at 0.53** (0.719). At ½ the ratio is 0.745 (0.75); there s_c is constant, so raw = normalized.
- The raw ratios match the separable prediction (1 − θ²)·A₂^{1.5} (plateaus shift 1.5 levels per k): 0.567 vs observed 0.56 (0.55), 0.637 vs 0.63 (0.53).
- The separation jumps S_{k+1} likewise scale as ((1 − θ²)·A₂)^k raw: observed 0.65, 0.59, 0.61 against 0.607 (0.55), and 0.70, 0.64, 0.67 against 0.663 (0.53). Normalized, that is (1 − θ²)^k.

**Empirical law (INFERENCE; VERIFIED at θ = ½, 0.53, 0.55 for k ≤ 10 / 6 / 6).**
- Near T₁, for j separated from 1 at depth k and k+1 ≤ c ≤ 2k+1: S_c(j) ≈ g(c − k)·(1 − θ²)^k·s_c, with g independent of θ to ≈ 10%.
- Beyond 2k+1 the path decays.
- 1 − θ² is the modulus of the 2Z+1 loop (item 139, PROVED), and T₁ = θ·halved 2Z+1 (item 145). SPECULATION: each unit of separation depth costs one traversal of the 2Z+1 loop.
- Consequence at ½: the depth-k near-T₁ contribution is ≲ (k − 1)·0.75^k·const, so it is bounded (items 161/164). Off ½ it is smaller still.

#### Item 166 — pre-registered separable near-T₁ law at θ = 0.52: CONFIRMED on all three counts (e178, law16_0.52, c ≤ 14)

| prediction (fixed in QUEUE before the run) | band | observed | verdict |
|---|---|---|---|
| normalized κ-height ratio h_{k+1}/h_k (k = 4→5→6) | [0.70, 0.76] (1 − θ² = 0.7296) | 0.725, 0.714 (heights 0.0893, 0.0648, 0.0462) | pass |
| raw height ratio | [0.64, 0.70] ((1−θ²)·A₂^{1.5} = 0.673) | 0.666, 0.662 | pass |
| plateau ends at 2k+1 | c = 9, 11, 13 | κ drops after c = 9 (0.083 → 0.043), 11 (0.061 → 0.034), 13 (0.041 → 0.027) | pass |

- **CONFIRMED.** The separable law S_c ≈ g(c − k)·(1 − θ²)^k·s_c, for k+1 ≤ c ≤ 2k+1, now has one out-of-sample pre-registered confirmation (θ = 0.52) on top of the post-hoc fit at ½, 0.53 and 0.55 (item 165).
- g is θ-independent to ≈ 5%. The normalized profile for k = 5 at θ = 0.52, 0.53, 0.55 is (0.102, 0.034, 0.082, 0.055, 0.061, 0.061), (0.102, 0.033, 0.081, 0.053, 0.059, 0.059), (0.101, 0.031, 0.077, 0.049, 0.054, 0.055).
- Status: empirical law (VERIFIED on data, INFERENCE as a law). Its explanation is item 167.

#### Item 167 — why the near-T₁ clean regime ends at c = 2k+1, and what the separation jump is (e180, LEAN `CrossSep.lean`)

**(1) Ladder group law (PROVED; LEAN `ladder_group`, Int, scaled by 3; axioms propext, Classical.choice, Quot.sound).**
- T_a∘T_b = T_{a+b}; also checked mod 3¹² on samples.
- Hence K_c(T_{1+3^k u}) = 3^c Σ_x μ(x)·μ(T_{3^k u}(T₁x)) is the **cross-correlation** of ν := T₁*μ with μ at the near-identity shift T_{3^k u}. The near-T₁ analysis is the identity-neighbourhood analysis with the pair (μ, μ) replaced by (ν, μ).

**(2) Where the clean regime ends (PROVED; LEAN `eps_mul`, `eps_add_mod`; axioms propext, Quot.sound).**
- Write 4^{3^k u} = 1 + 3^{k+1}ε(u). Then (1 + pa)(1 + pb) = 1 + p(a + b + p·ab) with p = 3^{k+1}, so ε(u₁+u₂) = ε(u₁) + ε(u₂) + 3^{k+1}ε(u₁)ε(u₂).
- So u ↦ ε(u) is a homomorphism mod 3^{k+1} and *not* mod 3^{k+2}. VERIFIED for k = 1..6, u ≤ 29.
- At level c the shift T_{3^k u} acts through ε mod 3^{c−k}. So "the shift parameter is linear in u" holds exactly for c ≤ 2k+1.
- The same holds around the identity with k = v, which is the clean regime m ≤ 2v+1 of items 142–150.
- This **explains the observed plateau end at c = 2k+1** (items 161, 165, 166) as an arithmetic fact about the shift parameter, independent of μ and θ.
- INFERENCE: the plateau/decay transition itself is the dynamical consequence. Beyond 2k+1 the ε-map is nonlinear in u, and the coherent alignment of shells (item 142) is lost. I have not proved that step.

**(3) The separation jump (PROVED, any pair of measures; VERIFIED ≤ 9e−16 at ½ and 0.55, k = 2..9).**
- Sibling zero-sum for the cross pair: K_{k+1}(T_{1+3^k}) + K_{k+1}(T_{1+2·3^k}) = 3K_k(T₁) − K_{k+1}(T₁).
- So the *symmetric part* of the two jumps is exactly −S_{k+1}(T₁)/2. It is small: −0.0019 at k = 4, ½.
- Unlike the autocorrelation (item 105, which needs a = b), there is **no closed form for each sibling**. The jump is carried by the *antisymmetric part* J_k = (K(T_{1+3^k}) − K(T_{1+2·3^k}))/2, which is the odd (imaginary) part of the top-digit cross spectrum of (ν, μ).
- |J_k| (VERIFIED):
  - ½: 0.1195, 0.0836, 0.0661, 0.0487, 0.0367, 0.0274, 0.0206, 0.0154 (k = 2..9), ratios → **0.75 = 1 − θ²**.
  - 0.55: ratios → 0.60 ≈ (1 − θ²)·A₂ = 0.607.
- The **sign of J_k alternates in k** at both θ. INFERENCE: this is the ×(−1/2) rotation of the coarse profile (item 122) seen in the cross pair.
- The greedy jump equals sym + |J_k| (k = 4, ½: −0.0019 + 0.0661 = 0.0642, matching e178's 0.0643).

**Pre-registered** (falsified if the cross-pair first-separation identity fails): the *zero-sum* identity holds (**not fired**). The *closed-form* per-sibling identity of item 105 does not transfer, because it needs symmetry. That is the predicted alternative, and the jump lives exactly in the antisymmetric part.

**Status.** Items 161–167 give the near-T₁ structure.
- The 2k+1 boundary is PROVED (arithmetic).
- The jump decomposition is PROVED. The (1 − θ²)^k scaling of |J_k| is VERIFIED; its mechanism (the 2Z+1 loop modulus) is INFERENCE.
- The plateau dynamics are INFERENCE.
- Nothing about Collatz is proved.

#### Item 168 — the J_k recursion ratio: −(1 − θ²) per unit depth after shell-mass normalization (e180; ½, 0.53, 0.55)

**Scoring.**
- **The original test** ("J_{k+1}/J_k → −(1 − θ²) within 0.02"): **FIRES at 0.55**. The raw ratio there is −0.60, against −0.6975. That raw value was already visible in item 167's output when I wrote the test, so it was a defective pre-registration and is reported, not used.
- **The genuine test**, amended in QUEUE.md and pushed (commit aab8f78) *before* the 0.53 run, is at θ = 0.53 (law16) for k = 5..8:

| ratio | band | observed (k → k+1 = 5→6, 6→7, 7→8, 8→9) | verdict |
|---|---|---|---|
| normalized (J_{k+1}/s_{k+2}) / (J_k/s_{k+1}) | [−0.739, −0.699] | −0.7311, −0.7182, −0.7271, −0.7123 | pass |
| raw J_{k+1}/J_k | [−0.683, −0.643] | −0.6658, −0.6580, −0.6679, −0.6552 | pass |

- **CONFIRMED.** The zero-sum residual is ≤ 6.7e−16, and the symmetric part equals −S_{k+1}(T₁)/2 exactly, as in item 167.

**Law (VERIFIED at ½, 0.53, 0.55; mechanism INFERENCE).**
- J_k/s_{k+1} ≈ C·(−(1 − θ²))^k. The normalized ratios average −0.747 (½), −0.722 (0.53) and −0.691 (0.55), against −(1 − θ²) = −0.75, −0.719, −0.6975.
- The sign alternation is part of the law: the factor is −(1 − θ²), not (1 − θ²).
- SPECULATION: the −1 is the k ↦ 2k / ×(−1/2) phase of item 122, and (1 − θ²) is the 2Z+1 loop modulus (item 139).
- **The exact recursion J_{k+1} = −(1 − θ²)·(s_{k+2}/s_{k+1})·J_k + (inflow) has not been derived (GAP).** It is re-queued as item 170.

#### Item 170 — the J_k recursion derived: J_k = −3(1 − θ)²·J_{k−1} + R_k, exact, with |R_k| ≤ 1.5% (e181, LEAN `pow2_odd_mod3`)

**Exact identity (PROVED, corollary of item 80; VERIFIED ≤ 4e−10 at ½ and 0.55, k = 3..9, ~200 predecessor terms with b, b′ ≤ 30).**
- Define J^ψ_k := (K_{k+1}(α, β + 3^k) − K_{k+1}(α, β − 3^k))/2. Then
  J^ψ_k = 3·Σ_{valid (b,b′)} p_b p_b′·sgn(2^{b′})·J^{P_{bb′}}_{k−1}.
- Here P_{bb′} is item 145's predecessor state and sgn(2^{b′}) = ±1 according as 2^{b′} ≡ ±1 (mod 3).
- *Proof.* Apply item 80's pair-operator step to ψ with constant β ± 3^k. The offset is carried to the predecessor's constant as 2^{b′}·(±3^{k−1}), and 2^{b′}·3^{k−1} ≡ sgn(2^{b′})·3^{k−1} (mod 3^k). LEAN: `pow2_odd_mod3`, `pow2_even_mod3`.
- For ψ = 2Z+1 (b, b′ both odd) and ψ = T₁ (b even, b′ odd), **every term has b′ odd, so every predecessor flips the sign**. This is the source of the alternation found in items 167–168.

**Halving (PROVED from item 145; VERIFIED to 6 digits at both θ).** J^{T₁}_k = θ·J^{2Z+1}_k.

**The recursion.**
- J^{2Z+1}_k = −3p₁²·J^{2Z+1}_{k−1} + R_k, where 3p₁² = 3(1 − θ)² = (1 − θ²)·A₂ exactly.
- R_k = −3Σ_{(b,b′)≠(1,1)} p_b p_b′·J^{P_{bb′}}_{k−1} is the inflow from the other predecessors: (W+1)/2, 8W+5, 2W+3, ….
- Observed |R_k|/|J_k| (VERIFIED):

| k | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---|---|---|---|---|---|---|
| ½ | 0.073 | 0.052 | 0.018 | 0.004 | 0.004 | 0.004 | 0.007 |
| 0.55 | 0.117 | 0.086 | 0.031 | 0.005 | 0.010 | 0.011 | 0.015 |

- **Pre-registered** (target ≤ 0.05 at k ≥ 5; falsified if > 0.15): **CONFIRMED.**

**What this explains, and what it does not.**
- The raw near-T₁ jump ratio is −3(1 − θ)². That is −0.75 at ½, −0.663 at 0.53 and −0.6075 at 0.55, against observed −0.75, −0.66 and −0.60 (items 167–168).
- Items 165/166's normalized law "(1 − θ²)^k" is the same statement divided by the shell-mass rate A₂, via 3(1 − θ)² = (1 − θ²)·A₂.
- So the sign comes from the parity of b′, the modulus is p₁² × 3 (the 2Z+1 single-branch loop, item 139), and T₁ inherits it via halving.
- **Not proved: a bound |R_k| ≤ ε|J_k|.** R_k is the antisymmetric inflow through the open predecessor tree (item 148). It is ≤ 1.5% numerically, but its control is the same GAP as the tree inflow. The plateau dynamics after the jump (c > k+1) are also not derived here.

#### Item 171 — the antisymmetric inflow R_k is controlled by tree weights in the data; not falsified (e182, law14)

**Method.** BFS over exact predecessor states of 2Z+1: b, b′ ≤ 6, depth ≤ 3, path weight ≥ 0.002 relative to the loop. That gives 89 states at ½ and 202 at 0.55.
- States are compared modulo 3^{k+1}, the resolution J_k sees, and identified under ψ ↔ ψ⁻¹ (K(ψ⁻¹) = K(ψ)).
- *Self-correction during the run.* The first version deduplicated modulo 3¹² and reported a spurious sup of 1.000. That state was ≡ (Z−1)/2 = (2Z+1)⁻¹ modulo 3^{10}.

**Data (VERIFIED).**

| k | 5 | 6 | 7 | 8 | 9 |
|---|---|---|---|---|---|
| ½: sup_P \|J^P_k\|/\|J^{2Z+1}_k\| | 0.489 | 0.516 | 0.517 | 0.439 | 0.466 |
| ½: median | 0.088 | 0.087 | 0.080 | 0.048 | 0.047 |
| ½: one-step tree bound B_k/\|J_k\| | 0.046 | 0.063 | 0.029 | 0.016 | 0.013 |
| 0.55: sup | 0.846 | 0.774 | 0.783 | 0.460 | 0.514 |
| 0.55: B_k/\|J_k\| | 0.094 | 0.126 | 0.072 | 0.048 | 0.032 |

- Here B_k = Σ_{P ≠ loop} 3p_b p_b′ |J^P_{k−1}|, an absolute bound with no cancellation.
- The actual |R_k|/|J_k| is 0.4–1.5% (item 170), so the signs cancel about 3–10× further.
- The sup-ratio states carry small weights (0.003–0.008). The heavy predecessors ((3,1), (1,3)) have small |J|.

**Pre-registered** (falsified if the sup ratio grows by more than ×1.2 from k = 5 to k = 9): **NOT FIRED.** The ratio is 0.95× at ½ and 0.61× at 0.55.

**Reading.**
- INFERENCE: the self-consistent bound |J^P_k| ≤ C·|J^{2Z+1}_k| over the tree holds with C ≈ 0.5 (½), uniformly in k ≤ 9.
- With it, the crude estimate |R_k| ≤ C·(3/(1+θ)² − 3(1−θ)²)·|J_{k−1}| gives ≈ 0.29|J_{k−1}| at ½, so |J_k| ≤ (0.75 + 0.29)|J_{k−1}|. That does **not** close: the factor exceeds 1.
- A proof would have to use either the decay of B_k (weights times small J) or the sign cancellation, not the worst-case C. This is the same open-tree difficulty as item 148 (GAP).

#### Item 172 — plateau heights are NOT a loop recursion along the path: FALSIFIED, with diagnosis (e183, law14, ½, k = 6 path)

**Data (VERIFIED).** Greedy path from 1 + 2·3⁶, at c = 8..14.
- At each level the three children of the current state T_j are u = 0 (stay) and u = 1, 2 (top-digit shifts ±3^{c−1}). Relative to the parent they give:
  - u = 0: S₀ = S_c(T_j), the path state's own next shell;
  - u = 1, 2: −S₀/2 ± J^{T_j}_{c−1} (zero-sum, item 167).
- So the plateau value is max(S₀, −S₀/2 + |J|).
- Best children, c = 8..14: u = 0, 2, 2, 1, **0**, 2, **0**. The plateau mixes S₀ and J.
- The exact identity J^{T_j}_{c−1} = 3Σ p p′ sgn·J^P_{c−2} holds at every level (residual ≤ 1.3e−9), and a **single predecessor term carries 97–99%** of J (72–76% at c = 8, 12).
- But the path ratio J_c/J_{c−1} is +4.18, +0.755, −1.116, +0.046, −18.6, +0.100, nothing like the loop's −0.75.

**Pre-registered** (the sign-flip recursion with factor 3(1 − θ)² reproduces plateau heights to ≤ 5%; falsified if > 15% off): **FIRED.**

**Diagnosis.**
- The loop recursion links J of a state to J of its *predecessor* one level down. It does not link the *greedy path's successive states*, because the path changes state at every level.
- The plateau is a max over three children whose values come from S₀ and from J of different states. It is not transported by a single operator.
- INFERENCE: flatness requires the dominant predecessor chains of successive path states to stay near the 2Z+1 fixed point for ≈ k levels, since the perturbation 3^k·u in the multiplier is invisible below depth k. That would also explain why the plateau ends at 2k+1 (item 167). Not shown.
- The jump law (items 167–170) stands. The plateau mechanism remains open: GAP (i) of item 169.

#### Item 173 — the dominant predecessor chain on the plateau: (2,1)·(1,1)^≈(k−1), with β unwinding one digit per step (e184, LEAN `loop_unwind`)

**Data (VERIFIED, ½, law14, k = 6 path, plateau levels c = 10..13).** Starting from ψ = T_j (J-level c − 1), I followed the largest predecessor term at each step (share 0.83–1.00 while near 2Z+1):
- Step 1 is always (2,1): T₁-type to near-2Z+1.
- Then come (1,1) loop steps. Throughout, **v₃(α − 2) = 7 = k + 1**: the multiplier's distance to 2 is fixed by the separation depth.
- Meanwhile **v₃(β − 1) = 5, 4, 3, 2, 1, 0**, one digit lost per loop step.
- When v₃(β − 1) reaches 0 the chain leaves the 2Z+1 neighbourhood. It switches to (2,1)/(1,2) steps among generic states, and the dominant share drops to 0.6–0.7.
- **The number of loop steps is ≈ 5 = k − 1 at every c = 10..13.** The exit depth moves with c (3, 4, 5, 6), but the number of 2Z+1-loop steps does not.

**β-unwinding (PROVED; LEAN `loop_unwind`, omega).**
- The (1,1) loop maps (α, β) to (α, β_P) with 3β_P = α + 2β − 1. Its fixed point is β* = α − 1, and 3(β_P − β*) = 2(β − β*).
- Since 2 is a 3-adic unit, each loop step lowers v₃(β − β*) by exactly 1. With v₃(α − 2) = 7 > 5, the measured v₃(β − 1) equals v₃(β − β*).

**Mechanism.** Data VERIFIED; the assembly is INFERENCE.
- J^{T_j}_{c−1} ≈ θ·(−3p₁²)^{n_loop}·(J of the exit state at depth c − 2 − n_loop), with n_loop ≈ k − 1 set by the path's β-offset.
- **The (1 − θ²)^k height law (items 161, 165, 166) is the factor (3p₁²)^{k−1} = ((1 − θ²)A₂)^{k−1}**, because deeper separation means a longer β-unwinding.
- **Plateau flatness in c** holds because n_loop does not grow with c. The plateau height then tracks J of generic exit states at depth ≈ c − k − 1, and those scale with the shell mass: constant at ½, ×A₂ off ½. That last statement is INFERENCE, consistent with κ·s_c in item 160.

**Pre-registered** ("chain within 3-adic distance 3^{−k} of the 2Z+1 fixed point for all steps until depth k; falsified if it leaves before depth k"):
- **The distance clause FIRES.** β starts at distance 3^{−5}, not ≤ 3^{−6}, and unwinds.
- **The "leaves before depth k" clause does not fire.** Exit depths are 3, 4, 5, 6 ≤ k = 6.
- As written, the prediction is therefore falsified on the distance clause. The refined picture is the one stated above.

**Open (GAP).** Why the entry offset is v₃(β − β*) ≈ k − 1. It presumably comes from the T₁-type → near-2Z+1 step (2,1) applied to j = 1 + t·3^k: β of T_j differs from 1 at digit ≈ k − 1. I have not checked that. The exit-state J scaling also remains unexplained, as does the plateau end at 2k+1.

#### Item 174 — entry offset PROVED (v₃ = k − 1); exit-state scaling as pre-registered FIRES (e184; LEAN `entry_offset`)

**(a) Entry offset (PROVED).**
- For j with v₃(j − 1) = k, write 4^j = 4λ with λ = 4^{j−1}. Then T_j = (4λ, β) with 3β = 4λ − 1.
- Its (2,1) predecessor is (2λ, β_P) with 3β_P = 2λ + 2β − 1. The loop fixed point is β* = 2λ − 1, and **9(β_P − β*) = −4(λ − 1)** (LEAN `entry_offset`, omega).
- By lifting the exponent, v₃(λ − 1) = v₃(j − 1) + 1 = k + 1. So **v₃(β_P − β*) = k − 1 exactly**, and by `loop_unwind` the chain makes exactly k − 1 loop steps before β leaves the fixed point's residue class.
- VERIFIED for k ≤ 12, units t ∈ {1, 2, 4, 5, 7}, and higher digits.
- This proves the "n_loop ≈ k − 1" of item 173 as **n_loop = k − 1**, for as long as the (1,1) term stays dominant. Dominance itself is VERIFIED (share ≥ 0.83), not proved.

**(b) Exit-state J (VERIFIED; k = 6 path, c = 10..13).**

| c | exit depth | ½: \|J_exit\|/s_{d+1} | 0.55: \|J_exit\|/s_{d+1} |
|---|---|---|---|
| 10 | 3 | 0.338 | 0.355 |
| 11 | 4 | 0.343 | 0.365 |
| 12 | 5 | **0.053** | **0.054** |
| 13 | 6 | 0.394 | 0.422 |

- **Pre-registered** (exit-J ratio across d within 10% of s_d/s_{d−1}): **FIRES.**
  - c = 12 is an outlier. That is the level where the path's best child is u = 0 and J^{T_j} ≈ 0.0008, so the chain does not carry the plateau value there (item 172).
  - Excluding it, the normalized exit values still drift ≈ 15% from c = 10 to 13.
- **Post hoc (INFERENCE).** The normalized exit values are **θ-independent to ≤ 7%** (½ vs 0.55, at every c, including the outlier). So the shell-mass scaling holds *across θ* at fixed geometry. Across depth d, the exit states are different generic states, not one transported object.

**Net for the near-T₁ mechanism (items 167–174).**
- *PROVED:* the jump decomposition, the parity sign flip, the 2k+1 additivity boundary, β-unwinding, and the entry offset k − 1.
- *VERIFIED:* (1,1) dominance along the chain, J^{T₁} = θJ^{2Z+1}, the |R|/|J| ≤ 1.5% inflow, and exit values ∝ s_d across θ.
- *Open:* a bound on the inflow (item 171), the plateau as a max over children (item 172), and generic exit-state J.

#### Item 176 — the identity neighbourhood: the loops explain the v-stationarity, not the ×0.77 decay in d (e168; LEAN `loop_unwind_b`)

**Algebra (PROVED).**
- Near the identity every (b, b) is a self-loop. The map is 3β_P = α + 2^b·β − 1 with fixed point β*_b = (α − 1)/(3 − 2^b), and 3(β_P − β*_b) = 2^b(β − β*_b) (LEAN `loop_unwind_b`, grind).
- So *every* loop unwinds the offset by exactly one 3-adic digit.
- The total loop weight is Σ_b 3p_b² = 3(1−θ)²/(1−θ²) = A₂, which is exactly 1 at ½.
- Contrast with T₁, where only the single branch (1,1) loops, with weight 3p₁² = (1−θ²)A₂.
- INFERENCE: this explains why the identity-neighbourhood per-d maxima are ≈ stationary in v at ½ (item 142: d ≥ 4 flat in v): v unwinding steps cost A₂^v = 1. By contrast, the near-T₁ heights decay ×(3p₁²) per depth.

**Decay in d (VERIFIED, law14).** Per-d all-j maxima S at (v, m) = (6,13) and (7,14):

| θ | v | d4 | d5 | d6 | d7 | ratios d4→7 | mean |
|---|---|---|---|---|---|---|---|
| 0.55 | 6 | 0.0121 | 0.0073 | 0.0049 | 0.0031 | 0.603, 0.671, 0.633 | 0.636 |
| 0.55 | 7 | 0.0096 | 0.0060 | 0.0042 | 0.0027 | 0.625, 0.700, 0.643 | 0.656 |
| ½ | 6 | 0.0663 | 0.0480 | 0.0384 | 0.0293 | 0.724, 0.800, 0.763 | 0.762 |
| ½ | 7 | 0.0627 | 0.0467 | 0.0390 | 0.0303 | 0.745, 0.835, 0.777 | 0.786 |

**Pre-registered** (sharpened and pushed before the run, commit 8bf9623). At 0.55 the mean raw ratio is 0.646.
- "Single-loop explained" would need 0.6075 ± 0.03; the miss is by 0.039.
- "A₂ explained" would need 0.871 ± 0.03; the miss is by 0.225.
- The claim "the d-decay is not explained by loop factors" is **NOT falsified**, narrowly on the single-loop side.

**Normalized reading (INFERENCE).**
- Dividing by the shell-mass rate per d (A₂ = 1 at ½, 0.871 at 0.55), the d-decay is **0.774 (½) and 0.742 (0.55)**: nearly θ-independent. It does not track 1 − θ² (0.75 vs 0.6975).
- So the d-direction rate ≈ 0.75–0.78 is a different mechanism from the near-T₁ depth rate (which tracks 1 − θ² across θ, items 165–168).
- SPECULATION: it is the D-transport phase mixing across resolutions (items 127–129, |ĝ| modes), which is geometric in d and weakly θ-dependent.
- Open: identify that rate. Queued as item 177.

#### Item 177 — the identity-neighbourhood d-rate: θ-flat hypothesis FALSIFIED by its second clause; no single candidate fits (e168, law14)

**Data (VERIFIED; per-d all-j maxima printed to 6 digits; raw ratios d = 4→7 at (6,13) and (7,14)).**

| θ | raw mean | A₂ | normalized (raw/A₂) | 1 − θ² | \|ĝ\| (r = 2, L = 3) | \|ĝ\|² |
|---|---|---|---|---|---|---|
| ½ | 0.774 | 1.000 | **0.774** | 0.750 | 0.910 | 0.828 |
| 0.55 | 0.646 | 0.871 | **0.742** | 0.698 | 0.880 | 0.775 |
| 0.6 | 0.534 (0.522, 0.545) | 0.750 | **0.712** | 0.640 | 0.842 | 0.709 |

- θ = 0.6 per-d maxima: d4 0.001667, d5 0.000821, d6 0.000453, d7 0.000236 at v = 6, and 0.001070, 0.000551, 0.000335, 0.000172 at v = 7.
- |ĝ| values are computed from ĝ(φ) = (1 − θ²)e^{iφ}/(1 − θ²e^{iφ}) at φ = 2π·2/18, reproducing item 127's 0.910 and 0.842.

**Pre-registered** (in QUEUE.md with commit 672f3c0, before the run). The θ-flat hypothesis predicted 0.74 ± 0.04 at 0.6.
- Observed 0.712, which is **inside the band**.
- But it **matches |ĝ|²(0.6) = 0.709 better** than the flat value: 0.003 vs 0.028.
- **FALSIFIED** by the second clause, as written.

**Honest reading.**
- Neither candidate fits all three θ. |ĝ|² misses by −0.054 (½) and −0.033 (0.55). The flat value misses by +0.034 (½) and −0.028 (0.6). 1 − θ² is off by +0.02 to +0.07.
- The normalized d-rate is **mildly θ-dependent: 0.774 → 0.742 → 0.712**.
- SPECULATION: it fits 0.774·A₂^{0.3} to ≤ 0.003 at all three θ. That is a post-hoc one-parameter fit to 3 points, so it is numerology until tested.
- What the data do establish is that the identity-neighbourhood d-rate is a different mechanism from the near-T₁ depth rate (1 − θ², items 165–168) and from the v-direction (A₂, item 176).

#### Item 178 — out-of-sample test of the post-hoc d-rate fit: passes at 0.52, FAILS at 0.7 (e168, law14)

**Pre-registration.** Predictions from 0.774·A₂^{0.3}: 0.762 (θ = 0.52) and 0.640 (θ = 0.7). An arithmetic slip in the first text (0.656) was corrected and pushed (commit f3006b4) before any data existed.

**Data (VERIFIED; per-d maxima to 9 digits, d = 4→7).**

| θ | v = 6 ratios | v = 7 ratios | raw mean | local s-ratio (c = 9..14) | normalized | prediction | \|ĝ\|² |
|---|---|---|---|---|---|---|---|
| 0.52 | 0.673, 0.748, 0.710 | 0.694, 0.785, 0.722 | 0.722 | 0.946–0.948 (A₂ = 0.947) | **0.762** | 0.762 | 0.808 |
| 0.7 | 0.438, 0.284, 0.344 | 0.469, 0.395, 0.272 | 0.367 | 0.507–0.523 (A₂ = 0.529) | **0.69–0.71** | 0.640 | 0.532 |

- At 0.7 the identity residuals are ≤ 5.3e−9 at v = 6, 7, which is ≪ S (≥ 1.6e−7), so the values are measurable. But the d-ratios are irregular (0.27–0.47), so the geometric regime is not clean there.

**Verdict: FALSIFIED** (0.7 misses by 0.05–0.07 > 0.02). The A₂^{0.3} fit is withdrawn.

**What remains (INFERENCE).**
- Normalized identity-neighbourhood d-rates are 0.774 (½), 0.762 (0.52), 0.742 (0.55), 0.712 (0.6) and ≈ 0.70 (0.7, noisy).
- The rate decreases from ½ and levels off near 0.70–0.71 for θ ≥ 0.6.
- It is not |ĝ|², which falls to 0.53 at 0.7. It is not 1 − θ² (0.51 at 0.7). It is not flat.
- The mechanism of this rate is unidentified (GAP). It sets the clean-regime coherent sum of items 142–150, so it matters for any proof of H_Ψ,trunc beyond small j.

#### Item 179 — the identity d-rate is NOT a single-shell property: pre-registration FALSIFIED at both θ; the fixed-v rate splits exactly into a resolution rate × a level drift (e185, law14)

**Exact reduction (PROVED; LEAN `phase_reduction`, `phase_reduction_mod` in CrossSep.lean, axioms: propext).**
- For j = 3^v j′ with v = c − d, the phase k·j mod 3^c depends on k only through k mod 3^d.
- Hence S_c(3^{c−d}j′) = Σ_{r unit mod 3^d} G_c^{(d)}(r)·cos(2πrj′/3^d), where G_c^{(d)} is the shell-c power binned by k mod 3^d.
- So A(c,d) := max_{j′} S_c(3^{c−d}j′)/s_c is the largest character value of the normalized coarse profile g_c^{(d)}.
- VERIFIED numerically: A matches the direct K-difference computation to all printed digits at every (c,d).
- Side validation (VERIFIED): the item-129 twisted duality, with W_{c−d} and C = ±ε⁻¹, holds to ≤ 2.7e−15 at d = 4..7 for every clean (c,d) with c ≤ 14 at both θ. Item 129 had checked only d = 2, 3.
- Elementary bound (PROVED): for d ≥ 2 the Ramanujan sum Σ_{r unit} e^{2πirj′/3^d} vanishes when 3 ∤ j′, so A(c,d) ≤ 2·TV(g, unif). This bound does not give decay in d, because TV *rises* with d (½, c = 13: 0.123 → 0.155 → 0.167 → 0.178). **The d-decay of A is a cancellation effect, not an amplitude effect.**

**Data (VERIFIED; A(c,d), clean regime v = c − d ≥ d − 1).**

| θ | c | d=4 | d=5 | d=6 | d=7 |
|---|---|---|---|---|---|
| ½ | 10 | 0.1418 | 0.0997 | — | — |
| ½ | 11 | 0.1340 | 0.1024 | 0.0762 | — |
| ½ | 12 | 0.1227 | 0.0995 | 0.0820 | — |
| ½ | 13 | 0.1193 | 0.0938 | 0.0830 | 0.0623 |
| ½ | 14 | 0.1159 | 0.0944 | 0.0805 | 0.0643 |
| 0.6 | 10 | 0.1056 | 0.0725 | — | — |
| 0.6 | 11 | 0.0910 | 0.0698 | 0.0502 | — |
| 0.6 | 12 | 0.0843 | 0.0629 | 0.0516 | — |
| 0.6 | 13 | 0.0764 | 0.0636 | 0.0512 | 0.0360 |
| 0.6 | 14 | 0.0742 | 0.0613 | 0.0479 | 0.0351 |

**Pre-registered score** (QUEUE.md, commit 4345bbf, before the run): the mean of A(c,d+1)/A(c,d) at fixed c ∈ {13, 14}, d = 4→7.

| θ | score | individual ratios | target (normalized fixed-v rate) | miss |
|---|---|---|---|---|
| ½ | **0.815** | 0.751..0.885 | 0.774 | 0.041 |
| 0.6 | **0.780** | 0.704..0.833 | 0.712 | 0.068 |

- **FALSIFIED.** The 0.6 miss is decisive. The ½ miss is borderline (0.041 against a threshold of 0.04).
- Taken alone, the ½ miss would not be convincing: single ratios scatter by ±0.07, so a mean of 6 carries roughly ±0.03 of noise (INFERENCE).

**Why it misses — exact bookkeeping (VERIFIED).**
- Since A(c+1,d+1)/A(c,d) = [A(c+1,d+1)/A(c+1,d)]·[A(c+1,d)/A(c,d)], the fixed-v rate = (fixed-c resolution rate) × (fixed-d level drift).
- The table reproduces item 177's fixed-v rates: geometric means 0.760 (v = 6) and 0.783 (v = 7) at ½, mean 0.772 against e168's 0.774. At 0.6 the values are 0.699 and 0.728, mean 0.713 against 0.712.
- The fixed-d drift A(c+1,d)/A(c,d) averages **0.987 at ½** (range 0.92–1.08) and **0.953 at 0.6** (range 0.86–1.03). It is ≤ 1 on average, which is item 129's slow decay of the coarse profile at d ≥ 4.
- So the θ-dependence of the identity d-rate is carried mostly by the drift factor. The θ-gap is 0.035 in the resolution rate (0.815 vs 0.780) and 0.034 in the drift (0.987 vs 0.953) (INFERENCE: two θ values, noisy ratios).

**Other observations (VERIFIED from the printed argmaxes).**
- The maximizing character j′ is the same at ½ and 0.6 in 11 of 16 (c,d) pairs, for example 1237 at (13,7) and 1712 at (14,7).
- The argmax at d+1 is not a refinement of the argmax at d: it does not reduce mod 3^d to ±(the argmax at d) in any of the 6 checked c = 13, 14 steps at ½.

**Reading for the gap (INFERENCE).**
- What H_Ψ needs is a uniform-in-c bound Σ_d sup_c A(c,d) < ∞, not a rate at one c.
- The fixed-d drift is < 1 on average but exceeds 1 in places (1.075 at d = 6, c = 11→12, ½). So it is an open question whether sup_c A(c,d) sits at the clean boundary c = 2d−1. Queued as item 180.
- The resolution ratios at fixed c were all ≤ 0.885 for d ≥ 4. At d = 3→4 they were > 1 (1.09 and 1.25 at law10, c = 8, 9). A "monotone resolution decay for d ≥ 4" lemma candidate is queued as item 181, on unseen θ.

#### Item 180 — uniform-in-c envelope of the identity amplitude: clause (a) FALSIFIED marginally at ½; clause (b) holds; the decoupled envelope sum is ≈ 1.0 < 3/2 (e185, law14)

**Data (VERIFIED).** A(c,d) was computed for every clean (c,d) with c ≤ 14 and d = 2..7; the full printout is in the run log. Each entry below is the envelope E(d) = max_c A(c,d) with its argmax c. Entries marked "c = 14" sit at the edge of the computed range, so they are censored (lower bounds).

| d | 2d+1 | ½: E(d) at c | 0.6: E(d) at c |
|---|---|---|---|
| 2 | 5 | 0.2189 at c = 3 | 0.1213 at c = 3 |
| 3 | 7 | 0.1506 at c = 5 | 0.1313 at c = 5 |
| 4 | 9 | **0.1418 at c = 10** (c = 9: 0.1415) | 0.1108 at c = 9 |
| 5 | 11 | 0.1024 at c = 11 | 0.0725 at c = 10 |
| 6 | 13 | 0.0830 at c = 13 | 0.0516 at c = 12 |
| 7 | 15 | 0.0643 at c = 14 (censored) | 0.0360 at c = 13 |

**Pre-registered clauses** (QUEUE.md, commit 0a2cbb8, before the run). Partial overlap: the c = 10..14, d ≥ 4 values had been seen in item 179; the d = 2, 3 and c ≤ 9 values had not.

- **(a) The sup over c is attained at c ≤ 2d+1: FALSIFIED at ½, d = 4.** The argmax is c = 10 = 2d+2, but only by 0.19% over c = 9.
  - It holds at every d at 0.6, and at every other d at ½.
  - Honest reading: at ½ the sup sits at c ≈ 2d+1 to 2d+2, i.e. just inside the clean regime past its boundary c = 2d−1. It does not sit at the boundary itself.
- **(b) The envelope decays (mean ratio ≤ 0.85, every ratio ≤ 0.97, d = 3→7, ½): NOT falsified.**
  - Ratios at ½: 0.942, 0.722, 0.811, 0.775; mean **0.812**.
  - Ratios at 0.6: 0.844, 0.654, 0.712, 0.698.

**Decoupled envelope sum (INFERENCE; the tail beyond d = 7 is extrapolated geometrically).**
- Bound S_c(3^v j′) ≤ E(c−v)·max s separately for each d, i.e. allow a different worst character at each resolution.
- Then the clean-regime identity-neighbourhood part of Σ_{c≥v+2} S_c is at most Σ_{d≥2} E(d)·max s.
- Σ_{d=2..7} E = 0.761 at ½. The geometric tail at 0.79 adds ≈ 0.24, so the total is **≈ 1.0 < 3/2**. At 0.6 the sum is 0.52 + 0.08 ≈ 0.61.
- So even a decoupled, pessimistic bound fits inside the H_Ψ budget in this regime. It is ≈ 3× the true identity-neighbourhood Ψ_trunc, because the worst characters differ across d and do not add coherently.
- Caveats:
  - E(7) at ½ is censored at c = 14, so (a) predicts its true sup lies at c ≈ 15–16, outside the computed range. *(Forward note, item 183: wrong — law17 shows E(7) is attained at c = 14 and is final for c ≤ 17.)*
  - This covers only the clean regime m ≤ 2v+1 around the identity.
  - The extrapolated tail is the weakest step. Item 183 extends to d = 8, 9 via the twisted duality on law17.

#### Item 181 — monotone resolution decay for d ≥ 4: NOT falsified at 0.52 / 0.55, but the self-check shows it is not uniform in c, so it is the wrong lemma form (e185, law14)

**Pre-registered test** (QUEUE.md, commit 0a2cbb8; θ = 0.52 and 0.55 had not been looked at): every clean c = 9..14, d = 4→7 has A(c,d+1)/A(c,d) ≤ 0.92.
- Max ratio 0.869 at 0.52 (c = 13, d5→6); range 0.676–0.869; mean 0.780.
- Max ratio 0.845 at 0.55 (c = 14, d4→5); range 0.651–0.845; mean 0.769.
- **NOT falsified.** Twisted duality again holds to ≤ 2.6e−15 at all 36 (c,d) pairs.

**Self-check — the ratio drifts up with c (VERIFIED).** The d4→5 ratio at c = 9..14:

| θ | c = 9 | 10 | 11 | 12 | 13 | 14 |
|---|---|---|---|---|---|---|
| ½ | 0.694 | 0.703 | 0.765 | 0.811 | 0.786 | 0.814 |
| 0.52 | 0.676 | 0.699 | 0.763 | 0.814 | 0.784 | 0.825 |
| 0.55 | 0.651 | 0.692 | 0.763 | 0.783 | 0.796 | 0.845 |

- The next-lower step is already > 1 and still growing. The d3→4 ratio at ½ is 1.06 (c = 7), 1.09 (8), 1.25 (9), then 1.44 / 1.46 / 1.42 / 1.55 / 1.76 for c = 10..14. The d2→3 ratio reaches 6.6 at c = 14.
- Mechanism (consistent with item 129): at fixed d the profile flattens as c grows, and it flattens faster at small d. So the d at which A starts decaying drifts up with c.

**Verdict (INFERENCE).** "A(c,d+1) ≤ ρ·A(c,d) for d ≥ d₀ with fixed d₀" is not uniform in c, and should fail for d₀ = 4 at larger c. It passes here only because c ≤ 14.
- This does not harm the uniform bound. The cells where the ratio exceeds 1 are deep in the clean regime (v ≫ d), where A itself is small: A(14,2) = 0.010, A(14,3) = 0.066, against E(2) = 0.219 and E(3) = 0.151.
- The lemma form that matters is the envelope decay E(d+1) ≤ ρE(d) (items 180, 183), not monotonicity at fixed c.

#### Item 183 — the envelope uncensored to d = 9 on law17 (½): location clause FALSIFIED (E(7) is final at c = 14); decay clause holds (0.753, 0.752) (e186)

**Method (VERIFIED).** A(c,d) is computed from the twisted duality alone, with no level-c FFT (e186; chunked; peak 1.39 GB).
- Validation on law14 reproduced e185 to all printed digits.
- law17 at c = 13, 14 matches law14 to ≈ 1e−7 relative, well inside the pre-set 1e−3.

**Data at ½ (VERIFIED).**

| d | c = 13 | 14 | 15 | 16 | 17 | E(d) (c ≤ 17) | at c |
|---|---|---|---|---|---|---|---|
| 4 | 0.1193 | 0.1159 | 0.1095 | 0.1060 | 0.1033 | 0.1418 | 10 |
| 5 | 0.0938 | 0.0944 | 0.0930 | 0.0889 | 0.0890 | 0.1024 | 11 |
| 6 | 0.0830 | 0.0805 | 0.0756 | 0.0756 | 0.0739 | 0.0830 | 13 |
| 7 | 0.0623 | **0.0643** | 0.0631 | 0.0598 | 0.0550 | 0.0643 | 14 |
| 8 | — | — | 0.0477 | **0.0484** | 0.0470 | 0.0484 | 16 |
| 9 | — | — | — | — | 0.0364 | ≥ 0.0364 (censored) | 17 |

**Pre-registered** (QUEUE.md, commit 76a5143).
- **(a) E(7) attained at c ∈ {15, 16}: FALSIFIED.** It is attained at c = 14 = 2d, so item 180's "censored" caveat for E(7) was wrong.
  - Across d, the sup sits at c = 10, 11, 13, 14, 16 for d = 4..8, i.e. c − 2d = +2, +1, +1, 0, 0.
  - So the sup moves towards the boundary c = 2d−1 relative to 2d. It does not move away from it.
- **(b) E(8)/E(7) ≤ 0.85 and E(9)/E(8) ≤ 0.85: NOT falsified.** The ratios are 0.753 and 0.752.
  - E(9) is a lower bound: only the boundary c = 17 is computable.
  - At d = 7 and 8 the boundary value is 3.1% and 1.6% below the sup, so E(9)/E(8) ≲ 0.77 (INFERENCE).

**Envelope at ½, d = 2..9:** 0.2189, 0.1506, 0.1418, 0.1024, 0.0830, 0.0643, 0.0484, ≥ 0.0364.
- Ratios: 0.688, 0.942, 0.722, 0.811, 0.775, **0.753, 0.752**.
- Decoupled sum: Σ_{d≤9} = 0.846. A geometric tail at 0.75 adds ≈ 0.11, so the total is **≈ 0.96 < 3/2** (INFERENCE: tail extrapolated).

**Observation (SPECULATION until tested).** The last two ratios equal 1 − θ² = 0.75 to 0.003.
- That is the near-T₁ depth rate (items 165–168) and the X-inflow rate (item 130).
- If it holds, the identity envelope and the near-T₁ heights decay by the same per-digit factor, the a = 1 branch weight.
- This is two data points at one θ, read after seeing the data. Item 184 tests it out of sample at 0.52 and 0.6.

#### Item 184 — out-of-sample: the identity envelope ratio E(8)/E(7) = 1 − θ²: CONFIRMED at 0.6 (uncensored), consistent at 0.52 (censored) (e186, law16)

**Pre-registered** (QUEUE.md, commit 3863ebe, before the run): E(8)/E(7) = 1 − θ² ± 0.03 at θ = 0.52 (0.7296) and θ = 0.6 (0.640). An argmax at c = 16, the edge of the computed range, is to be reported as censored.

**Data (VERIFIED; E(d) = max over clean c ≤ 16 of A(c,d); argmax c in parentheses).**

| θ | E(4) | E(5) | E(6) | E(7) | E(8) | E(7)/E(6) | **E(8)/E(7)** | 1 − θ² |
|---|---|---|---|---|---|---|---|---|
| ½ (law17, item 183) | 0.1418 (10) | 0.1024 (11) | 0.0830 (13) | 0.0643 (14) | 0.0484 (16) | 0.775 | 0.753 | 0.750 |
| 0.52 | 0.1384 (9) | 0.0977 (11) | 0.0776 (13) | 0.0591 (14) | 0.0433 (**16**, censored) | 0.762 | **0.732** | 0.7296 |
| 0.6 | 0.1108 (9) | 0.0725 (10) | 0.0516 (12) | 0.0360 (13) | 0.0231 (15) | 0.697 | **0.641** | 0.640 |

**Verdict.**
- **CONFIRMED at 0.6**, and uncensored: the argmax is c = 15 < 16. The ratio is 0.6411 against 0.640, a miss of 0.001.
- **Consistent at 0.52** (0.732 vs 0.7296), but censored by the pre-set rule. At ½ the d = 8 sup was also at c = 16, and c = 17 was lower, which suggests the 0.52 sup is genuine; that is INFERENCE.
- The warning recorded before the run was confirmed as pre-asymptotic, not as a failure. E(7)/E(6) sits 0.025–0.057 above 1 − θ² at all three θ, and the d = 7→8 step lands on it.

**Status: INFERENCE (one pre-registered uncensored θ, one censored, one post hoc).** The s-normalized identity envelope decays per digit at **1 − θ²**, asymptotically.
- That is the same factor as:
  - the near-T₁ depth law (h_k ∝ (1 − θ²)^k, items 165–168);
  - the X-inflow rate (item 130);
  - the relative a = 1 branch weight.
- So the two "neighbourhood" rates of the side branch now look like one number. The fixed-v d-rate of items 177–178 (0.774/0.712, not 1 − θ²) was a pre-asymptotic composite (item 179).
- No mechanism is derived. Item 185 tests far from ½ (θ = 0.4, 0.7) before any mechanism work.

#### Item 185 — far-θ test of the envelope rate 1 − θ²: CONFIRMED at 0.7 (uncensored); INCONCLUSIVE at 0.4 (censored: the sup over c is still rising at c = 16) (e186, law16)

**Laws.** law16 at θ = 0.4 and 0.7 were generated with e90 (`geom 3 θ 16 2`), peak 344 MB each, under the cap.

**Pre-registered** (QUEUE.md, commit 72805d1):
- E(8)/E(7) = 1 − θ² ± 0.04;
- falsified also if E(8)/E(7) is further from 1 − θ² than E(7)/E(6) is;
- an argmax at c = 16 is reported as censored.

**Data (VERIFIED; argmax c in parentheses).**

| θ | E(4) | E(5) | E(6) | E(7) | E(8) | E(7)/E(6) | E(8)/E(7) | 1 − θ² | \|ĝ\|² | 3p₁² |
|---|---|---|---|---|---|---|---|---|---|---|
| 0.7 | 0.0572 (7) | 0.0427 (9) | 0.0207 (11) | 0.0126 (13) | 0.00656 (15) | 0.610 | **0.520** | 0.510 | 0.532 | 0.27 |
| 0.4 | 0.1532 (7) | 0.1125 (12) | 0.0980 (14) | 0.0815 (**16**) | 0.0665 (**16**) | 0.831 | 0.816 | 0.840 | — | 1.08 |

**θ = 0.7: CONFIRMED (uncensored).**
- The miss is 0.010, and E(8)/E(7) has moved towards the prediction (0.610 → 0.520).
- The rival |ĝ|² = 0.532 is also within 0.04 here. It was excluded at ½ (0.828 vs 0.753) and at 0.6 (0.709 vs 0.641), so 1 − θ² is the only candidate consistent at all four θ.

**θ = 0.4: INCONCLUSIVE (censored).**
- E(7) and E(8) both peak at the range edge c = 16. A(c,7) is still rising (0.0790, 0.0812, 0.0815 for c = 14–16) and so is A(c,8) (0.0632 → 0.0665).
- As written, the convergence clause would fire (|0.816 − 0.84| = 0.024 > |0.831 − 0.84| = 0.009), but on censored values. By the pre-set rule this is not scored.
- The miss itself (0.024) is inside the ±0.04 band.
- Reading (INFERENCE): for θ < ½ (A₂ > 1) the fixed-d drift exceeds 1, so the sup over c moves outward with d. The envelope at d ≥ 7 needs c > 16 there.

**Running record of E(8)/E(7) vs 1 − θ².**

| θ | E(8)/E(7) | 1 − θ² | status |
|---|---|---|---|
| ½ | 0.753 | 0.750 | post hoc |
| 0.52 | 0.732 | 0.730 | censored |
| 0.6 | 0.641 | 0.640 | pre-registered, uncensored |
| 0.7 | 0.520 | 0.510 | pre-registered, uncensored |
| 0.4 | 0.816 | 0.840 | censored |

**Status: INFERENCE (two uncensored pre-registered confirmations).** For θ ≥ ½ the s-normalized identity envelope decays asymptotically by 1 − θ² per 3-adic digit. No mechanism is derived (item 187).

#### Item 187 — which "1 − θ²"? Non-geometric weights select the (1,1)-loop share p₁²/Σp_a² (e187 new generator, e186, law16)

**Generator (VERIFIED).** e187 (`experiments/c/e187_w2law.c`) uses the weights p₁, p₂, and q·t^{a−3} for a ≥ 3, with the same log-coordinate method as e90.
- With geometric parameters it reproduces law14_0.5 and law14_0.6 **bit-for-bit** (0 of 4.78M entries differ).
- On the new law, e185 (level-c FFT) and e186 (duality) agree to 7 digits at (14,6) and (14,7).

**Pre-registered** (QUEUE.md, commit e168c6e, before any code or data). The weights are p₁ = 0.5, p₂ = 0.1, p_a = 0.2·0.5^{a−3} for a ≥ 3; A₂ = 0.940. The three readings of 1 − θ² separate as:
- p₁²/Σp² = **0.798**;
- P(a ≤ 2) = 0.600;
- p₁/P(odd) = 0.652.
The prediction was E(8)/E(7) = 0.798 ± 0.04.

**Data (VERIFIED; every argmax is at the clean boundary c = 2d − 1, so nothing is censored).**

| | E(4) | E(5) | E(6) | E(7) | E(8) |
|---|---|---|---|---|---|
| value | 0.1765 | 0.1026 | 0.0893 | 0.0734 | 0.0573 |
| at c | 7 | 9 | 11 | 13 | 15 |

- Successive ratios: 0.581, 0.870, 0.822, **0.781**.
- **CONFIRMED.** The miss is 0.017; the rivals miss by 0.18 and 0.13 and are excluded.
- Caveat: the ratios 0.870 → 0.822 → 0.781 are still falling. They could undershoot 0.798 at d = 9, which is not computable on law16.

**Near-T₁ on the same law (e178; greedy lower bound; INFERENCE — the height definition was chosen after seeing the data).**
- Plateau-mean κ over c ∈ [k+2, 2k+1]: 0.0327, 0.0265, 0.0222, 0.0175 for k = 3..6, ratios 0.81, 0.84, 0.79.
- Jump κ at c = k+1: ratios 0.89, 0.72, 0.77.
- Both are consistent with 0.798, and neither fits 0.60 or 0.65.

*(Forward note, item 189: this reading is FALSIFIED as a general law. With p₂ > p₁ the ratio is 0.820, not p₁²/Σp² = 0.330.)* **Reading (INFERENCE).** The common per-digit factor of both neighbourhoods is the share of the (1,1) self-loop in the total collision weight: 3p₁²/A₂ = p₁²/Σ_a p_a².
- That is the near-T₁ chain step (2,1)·(1,1)^{k−1} of item 173. For geometric weights it equals 1 − θ².
- It is not yet excluded that the factor is instead the *heaviest* loop's share, max_b p_b²/Σp², since here p₁ is the largest weight. Item 189 separates the two.

#### Item 188 — θ = 0.4 envelope on law17: the sup over c is finite (peaks at c = 2d+2); E(8)/E(7) ≥ 0.830 (censored) vs 1 − θ² = 0.84 (e90 law17_0.4, e186)

**Run.** law17_0.4 was generated with e90 (peak 892 MB) and run through e186 (peak 1.39 GB). law17 reproduces law16 at c = 16 to all printed digits (A(16,6) = 0.09459140).

**Data (VERIFIED).**

| d | c = 13 | 14 | 15 | 16 | 17 |
|---|---|---|---|---|---|
| 6 | 0.0966 | **0.0980** | 0.0971 | 0.0946 | 0.0910 |
| 7 | 0.0739 | 0.0790 | 0.0812 | **0.0815** | 0.0800 |
| 8 | — | — | 0.0632 | 0.0665 | **0.0676** (range edge) |
| 9 | — | — | — | — | 0.0539 (boundary only) |

**Pre-registered** (QUEUE.md, commit 24db5a9, after generating the law and before running e186).
- **(a) A(c,7) peaks at c ≤ 16: NOT falsified.** A(17,7) < A(16,7), so E(7) = 0.0815 at c = 16 = 2d+2.
- **(b) is censored.** E(8)'s argmax is c = 17, so E(8)/E(7) ≥ **0.830**, within 0.01 of 0.84. The value E(7)/E(6) = 0.831 is consistent with it.

**Reading (INFERENCE).**
- For θ < ½ (A₂ > 1) the sup over c sits at a fixed offset c ≈ 2d+2 (d = 6, 7). So sup_c A(c,d) is finite at each d. This is not a growth with c.
- The per-digit rate is consistent with 1 − θ² from below (0.831, ≥ 0.830). At θ ≥ ½ the approach was from above.

#### Item 189 — (1,1) loop or heaviest loop? BOTH FALSIFIED: with p₂ > p₁ the envelope ratio is 0.820 at d = 8 and still rising (e187, e186, law16)

**Law.** e187 weights p₁ = 0.3, p₂ = 0.4, p_a = 0.12·0.6^{a−3} for a ≥ 3 (Σp² = 0.2725, A₂ = 0.8175). Mass is 1 to 1e−9.

**Data (VERIFIED; each envelope value is at the clean boundary c = 2d − 1, so nothing is censored).**

| | E(4) | E(5) | E(6) | E(7) | E(8) |
|---|---|---|---|---|---|
| value | 0.0940 | 0.0485 | 0.0213 | 0.0131 | 0.0107 |
| at c | 7 | 9 | 11 | 13 | 15 |

- Successive ratios: 0.516, 0.438, 0.616, **0.820**.
- E(8) = 0.0107 > 1e−3, so float32 noise is not an issue.
- Oddity: at c = 15, A(15,8) = 0.0107 > A(15,7) = 0.0079.

**Pre-registered** (QUEUE.md, commit 535c453): E(8)/E(7) = p₁²/Σp² = 0.330 ± 0.05, with the heaviest-loop rival p₂²/Σp² = 0.587 ± 0.05.
- **Both FALSIFIED.** 0.820 misses 0.330 by 0.49 and 0.587 by 0.23.
- The ratios are not settled. They rise through 0.438 → 0.616 → 0.820, moving away from 0.33.

**Consequences (honest).**
- Item 187's reading, "the per-digit factor is the (1,1)-loop share p₁²/Σp²", is **refuted as a general law**. It held for geometric weights (where it equals 1 − θ²) and for one family with p₁ dominant. It fails when p₂ > p₁.
- The geometric-weight statement E(d+1)/E(d) → 1 − θ² (items 183–185) is unaffected. Its mechanistic reading is now unknown again.
- Post-hoc candidates for weights b are *not* adopted:
  - p₂/P(even) = 0.78;
  - (p₁² + p₂²)/Σp² = 0.917.
- The asymptote needs d ≥ 9 (item 191).
- INFERENCE: with p₂ dominant, a different (even-a) structure may control the identity envelope, and convergence is slower. The near-T₁ (1,1)-chain picture of item 173 depends on p₁ being the largest weight, which has not been checked in general.

#### Item 190 — is the identity envelope the v-fold loop image of unit translations? FALSIFIED: loop-only paths carry 0.70–0.75 of it (d = 5..7), so the X inflow carries ≈ 25–30% (e188, law14, ½)

**Method.** e188 combines two pieces:
- the exact linear recursion S_m(ψ) = 3Σ_{b,b′} p_b p_b′ S_{m−1}(P_{b,b′}ψ), verified at one step to ≤ 3e−4 with BMAX = 10;
- loop-only paths of length v from the envelope argmax state ψ = T_{3^v j′}, at (c,d) = (2d−1, d).
The argmax is found by FFT, and S_c(ψ)/s_c reproduces A(c,d) to all digits.

**Data (VERIFIED).**

| (c,d) | j′ | first-step loop share | #loop endpoints | L/S_c |
|---|---|---|---|---|
| (7,4) | 53 | 0.962 | 54 | **0.358** |
| (9,5) | 23 | 0.969 | 162 | **0.697** |
| (11,6) | 287 | 0.926 | 486 | **0.751** |
| (13,7) | 950 | 0.929 | 1458 | **0.717** |

- Total loop weight Σ_paths Π 3p_b² = 1.0000 (A₂ = 1 at ½).

**Structure (PROVED + VERIFIED).**
- After exactly v loop steps the state at level d is a translation z ↦ z + u by a 3-adic unit u. The multiplier 4^j ≡ 1 mod 3^{v+1} and v₃(β) drops by one per loop step.
- The endpoints are **all** φ(3^d) units mod 3^d (54, 162, 486, 1458). So the loop image is L = Σ_u w_d(u)·S_d(z + u), with w_d the law of β·Π(3 + 2^{b_i})/3^v.
- A uniform w_d would give L = 0, by the Ramanujan-sum cancellation of item 179. So L measures the non-uniformity of a (d−1)-step multiplicative walk on the units mod 3^d.

**Pre-registered H_unwind** (QUEUE.md, commit dab44a6, before code or data): |L/S_c − 1| ≤ 0.10 for d = 4..7.
- **FALSIFIED** at every d. The misses are 0.64, 0.30, 0.25 and 0.28.

**Reading (INFERENCE).**
- The first-step loop share is high (≈ 0.93–0.97). But the cross terms (b ≡ b′ mod 2, b ≠ b′: the X inflow of item 129) accumulate over the v steps and carry ≈ 25–30% of the envelope at d = 5–7.
- The loop fraction looks stable at ≈ 0.72 for d ≥ 5. If it stays stable, the envelope's d-rate equals the rate of the loop image L(d). That would make the d-rate a mixing property of the multiplicative unit walk w_d. Item 192 tests the stability.

#### Item 191 — weights b (p₂ > p₁): the envelope ratio does NOT settle by d = 9 (0.820 → 0.556), and near-T₁ shows no clean plateau law (e187 law17/law14, e186, e178)

**Envelope (VERIFIED, w2law17_b; peak 1.39 GB; the law was deleted afterwards).**
- E(8) over c ≤ 17 is 0.01074, attained at c = 15. The values at c = 16 and 17 are 0.00702 and 0.00685.
- E(9) = 0.00597 at c = 17. That is the boundary c = 2d − 1, which for these weights has always been the argmax.
- Ratio sequence for d = 4→9: 0.516, 0.438, 0.616, 0.820, **0.556**. It oscillates and is not monotone.
- **Pre-registered settling clause** (|E(9)/E(8) − E(8)/E(7)| < 0.05; QUEUE.md commit c6b35df): **FALSIFIED** (0.26). So no asymptotic rate can be claimed for weights b at d ≤ 9.
- The two-step ratios E(d+2)/E(d) are 0.226, 0.270, 0.505, 0.456, which are also not settled. INFERENCE: with p₂ dominant, a period-2 structure is present (2² ≡ 1 mod 3).

**Near-T₁ on weights b (e178 greedy, law14; the height definition is item 187's).**
- κ plateau means for k = 3..6: 0.036, 0.011, 0.012, 0.003. The ratios (0.30, 1.15, 0.27) are erratic, and the jump heights (0.134, 0.032, 0.007, 0.015) are erratic too.
- The cumulative K − K₁ along these paths is negative (−0.10 to −0.15): there is no near-T₁ threat for these weights.
- The clean plateau-height law of items 161–168 does **not** carry over when p₁ is not dominant (VERIFIED as "no clean law", for k ≤ 6).

**Consequence (INFERENCE).**
- The clean per-digit picture holds for geometric weights and for one p₁-dominant family:
  - identity envelope E(d+1)/E(d) → 1 − θ² (geometric), or ≈ p₁²/Σp² (p₁-dominant);
  - near-T₁ heights scale the same way.
- With p₂ > p₁ neither neighbourhood has a settled rate by d = 9.
- So the geometric 1 − θ² law is a property of the Collatz-type weights, not a universal loop-share law. No mechanism is identified.

#### Item 192 — the loop share is stable (≈ 0.70–0.75, d = 5..8); the unit walk's non-uniformity does NOT set the rate (e188, law17_0.5)

**Run.** e188 was made memory-safe: it keeps only levels ≤ max c, and E188_JP skips the level-c FFT. The first attempt at c = 15 hit the 1.5 GB cap in that FFT. I reran it with j′ = 475 taken from e186; S_c/s_c = 0.047665 reproduces e186's A(15,8). Peak 1.18 GB.

**Data (VERIFIED).**

| d | (c) | L/S_c | first-step loop share | F(d) = max nontrivial \|ŵ_d\|/mass | F(d)/F(d−1) | E(d)/E(d−1) |
|---|---|---|---|---|---|---|
| 5 | 9 | 0.697 | 0.969 | 0.5894 | — | 0.722 |
| 6 | 11 | 0.751 | 0.926 | 0.5600 | 0.950 | 0.811 |
| 7 | 13 | 0.717 | 0.929 | 0.5303 | 0.947 | 0.775 |
| 8 | 15 | **0.701** | 0.940 | 0.5035 | 0.949 | 0.753 |

**Pre-registered** (QUEUE.md, commit 38872de):
- **(a) L/S_c at (15,8) within 0.05 of 0.72: NOT falsified (0.701).** The loop-only image carries a stable ≈ 70–75% of the identity envelope for d = 5..8.
- **(b) F(d+1)/F(d) tracks E(d+1)/E(d) within 0.05: FALSIFIED.** The walk's largest nontrivial Fourier coefficient decays at ≈ 0.95 per digit, against the envelope's 0.81 → 0.75.

**Reading (INFERENCE).**
- L = Σ_u w_d(u)·S_d(z + u) decays like the envelope. Its walk weights w_d stay strongly non-uniform (F ≈ 0.5).
- So the decay is carried by the unit-translation shells S_d(z + u) themselves, i.e. by how their Fourier mass at level d is spread. It is not carried by mixing of the walk.
- That moves the question to the level-d shell profile of pure translations. This is the "v = 0" object, whose maxima over u are the first-separation / near-T₁ family. That is consistent with both neighbourhoods sharing the rate, but it is not yet a mechanism.

#### Item 194 — the unit-translation shells do NOT decay: T(d) → 0.189 (½), 0.229 (0.6), attained at u → ±1/4 3-adically. Both pre-registered rates FALSIFIED (e189, law14)

**Object.** T(d) = max over units u mod 3^d of S_d(z + u)/s_d, computed exactly from the natural-coordinate autocorrelation.

**Data (VERIFIED).**

| d | ½: T(d) | ratio | 0.6: T(d) | ratio |
|---|---|---|---|---|
| 9 | 0.1885 | 0.971 | 0.2171 | 0.973 |
| 10 | 0.1911 | 1.014 | 0.2238 | 1.031 |
| 11 | 0.1904 | 0.996 | 0.2257 | 1.008 |
| 12 | 0.1900 | 0.998 | 0.2277 | 1.009 |
| 13 | 0.1895 | **0.998** | 0.2281 | **1.002** |
| 14 | 0.1893 | **0.999** | 0.2290 | **1.004** |

- At small d the ratios fluctuate: 0.79, 0.96, 0.82, 1.03, … at ½.
- The maximizing u from d ≥ 10 is 14762, 132860, 398581, 1195742, …. These satisfy 4u ≡ ±1 mod 3^d. I checked d = 12, 13 and 14 directly; the sign is irrelevant because S(u) = S(−u). **So u → ±1/4 in Z₃.**

**Pre-registered** (QUEUE.md, commit 28e8b70): T(d+1)/T(d) at d = 12→14 within 0.04 of 1 − θ² (0.75 / 0.64), with rival √(1 − θ²) (0.866 / 0.80).
- **Both FALSIFIED** at both θ. The ratio is 1.00: T is stationary.

**Reading.**
- *VERIFIED:* the sup over unit translations of the s-normalized shells does not decay. The translation z ↦ z ± 1/4 keeps a persistent correlation ≈ 0.19·s_d per level at ½ and ≈ 0.23·s_d at 0.6.
- *INFERENCE:* so the identity envelope's decay (≈ 72% of which is the loop image Σ_u w_d(u)S_d(z + u), item 192) does not come from the size of the translation shells. It comes from how the walk weights w_d overlap the S_d profile: the walk puts little mass near the ±1/4 direction, relative to β₀.
- *INFERENCE:* this does not threaten H_Ψ. A translation by a unit is not a ladder state T_j, because T_j has multiplier 4^j. It enters only as an endpoint of the loop recursion. But any proof of GAP (i) has to use the walk-profile overlap. A bound via max_u S_d cannot work.
- *SPECULATION:* 1/4 is the translation part of T_{−1}(z) = z/4 − 1/4. That a ladder-related constant appears here may not be a coincidence. Not tested.
