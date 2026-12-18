# A 3-adic Hochman argument for (D): dim μ_θ = min(1, H(θ)/log 3)

Labels: LEAN, PROVED (paper; "sketch" = argument written but not yet checked line by line), SOURCED, INFERENCE,
SPECULATION, GAP. Started 2026-12-18. Mission: paper/adelic_view.md. The Tao route for (A) is NOT started (checkpoint).

**Notation.**
- X = F(W) + 3^k 2^{−S(W)} Y, where W is the first k letters, Y ~ μ is independent of W, and S = Σ a_j.
- H_n(ρ) is the entropy of ρ mod 3^n.
- H(ρ, [k, N)) := H_N(ρ) − H_k(ρ), the entropy of digits k..N−1 given digits < k. Digits are 3-adic, low = coarse.
- (D) is meant for the **entropy dimension** α = lim H_n(μ)/(n log 3). Exact dimensionality (local dimensions) is a separate, standard upgrade, not addressed here.

## Step 1: two elementary lemmas — LEAN

- **1a, separation** (`experiments/lean/Separation.lean`; core Lean, standard axioms):
  - No exact overlaps (`offset_inj`).
  - If F(w) ≢ F(w') mod 3^e, then 3^e < 3^k 2^{S+S'} (`separation`), i.e. |F(w) − F(w')|₃ > 3^{−k}2^{−(S+S')}.
- **1b, rotation invariance** (`experiments/lean/RotationInvariance.lean`; Mathlib, standard axioms, 3.4 GB):
  - For every N, every ν on Z/3^N, every unit u and **every n ≤ N**: Σ_z φ(ν_n(z)) is unchanged by ν ↦ u_*ν, for **every** φ : ℝ → ℝ (`Hn_unit_mul`).
  - This includes Shannon (φ = −x log x) and all Rényi entropies. It was stated for general φ because importing `Real.negMulLog` alone exceeded the 4 GB cap.
  - `Hn_coprime_mul` covers any natural u with 3 ∤ u, e.g. 2^a.
  - **Non-vacuity:** ×3 sends the uniform law on Z/3 (collision 1/3) to δ₀ (collision 1) (`times_three_not_invariant`).
  - Numerical cross-check with Shannon entropy on Z/3^6: |ΔH_n| ≤ 2·10⁻¹⁵ for units; ×3 changes some H_n by ≥ 0.98 for every one of 200 random ν (VERIFIED).
- **Used together with:**
  - digit shift: H(3^k_*ρ, [k, k+n)) = H_n(ρ), exact since x ↦ 3^k x is a bijection Z/3^n → 3^kZ/3^{k+n};
  - component form of 1b: multiplication by a unit maps cells to cells, so all conditional (component) entropies are preserved, by the same proof.
  - Both are PROVED and routine.

## Step 2: the inverse theorem — verdict (ii), with a caveat on what "routine" covers

**What Lindenstrauss–Meiri–Peres provide** (SOURCED: arXiv math/9905213, read via agent with exact quotes):
- Thm 1.1: convolutions of ×p-invariant measures tend to full entropy.
- Lemma 5.1: Fourier, qualitative.
- Lemmas 5.2–5.4: subgroups of Z/p^k.
- Prop 6.1 and Cor 6.2: entropy *monotonicity* under convolution, conditioned on the other digits.
- Lemmas 7.1–7.3.
- **None is a quantitative multi-scale inverse theorem.** So the verdict is **not (i)**. Their mechanism (condition on the other digits so that the sum determines the summand mod G) is the one used below.

**What Hochman needs** (SOURCED: arXiv 1212.1873):
- Thm 2.7 (inverse theorem);
- Thm 2.8 / Cor 5.5: if μ is not (ε,m)-uniform at most scales and H_n(ν) > ε, then H_n(μ*ν) ≥ H_n(μ) + δ;
- Prop 5.2 (uniform entropy dimension);
- Thm 1.3 and Thm 1.1 / Cor 1.2.
- His R-specific parts are Berry–Esseen (§4.1–4.2), discretisation (Lemma 4.8) and dyadic-boundary effects (Lemma 5.3, the one non-effective step).

**Claim 2 (3-adic analogue of Thm 2.8 / Cor 5.5). PROVED (sketch).** Fix α < 1 and ε > 0, and let m be large. Suppose that for all but an ε-fraction of scales k in [k₀, N), the components of τ at scale k (its conditional laws on cosets of 3^k Z₃) have entropy over the window [k, k+m) at most (α+ε)m log 3, except on a set of mass ε. Then for every ν:
  H(ν*τ, [k₀,N)) ≥ H(τ, [k₀,N)) + δ·H(ν, [k₀,N)) − o(N),
with δ = δ(α, ε, m) > 0.

**Proof sketch.**
1. **No carries upward.** In Z₃, carries go from coarse to fine. Conditional on the prefixes (X mod 3^k, Y mod 3^k), the window [k, k+m) of X+Y equals (window of X) + (window of Y) + c in Z/3^m, where the carry c is determined by the prefixes. So
   H(Z_win | Z_{<k}) ≥ H(Z_win | X_{<k}, Y_{<k}) = E[H(p_k * q_k)],
   where p_k and q_k are the conditional window laws of τ and ν. They are independent given the prefixes.
2. **Exact equality case in Z/3^m.**
   - H(p*q) ≥ H(p), with equality iff X+Y is independent of Y. That happens iff p is invariant under translation by supp q − supp q.
   - Every subgroup of Z/3^m is K_i = 3^i Z/3^m. So equality holds iff, for some i: **p is K_i-invariant** (its digits ≥ i are uniform given its digits < i) and **q lies in one K_i-coset** (its digits < i are deterministic).
3. **Quantitative form by compactness** (m fixed). f(p,q) = H(p*q) − H(p) is continuous on the compact set Δ×Δ. So for every ε' there is η > 0 such that f < η implies (p,q) is ε'-close to the equality set. By continuity of entropy on Z/3^m:
   - H(digits ≥ i of p | digits < i) ≥ (m−i) log 3 − ε'';
   - the first window digit of q has entropy ≤ ε'' whenever i ≥ 1.
4. **Averaging over window offsets.** Chain rule over windows aligned at offset r, then average over r = 0..m−1. Every scale k is a window start exactly once, so
   H(ν*τ,[k₀,N)) − H(τ,[k₀,N)) ≥ (1/m) Σ_k E[f(p_k,q_k)] − O(m).
   If the left side is ≤ δ·(N − k₀), then by Markov, f(p_k, q_k) < η for most (k, prefixes).
5. **Combining.** For most (k, prefixes), the τ-window entropy is ≤ (α+ε)m log 3, which caps its uniform part: (m − i_k)(log 3 − ε'') ≤ (α+ε)m log 3. Hence i_k ≥ (1−α−2ε)m ≥ 1, so ν's digit k is ε''-deterministic for most (k, prefixes). By the chain rule, H(ν,[k₀,N)) ≤ ε''·(N−k₀) + o(N). Contradiction if H(ν,[k₀,N)) is a positive fraction of N.

**Verdict: (ii)**, "follows with a stated modification".
- The modification **replaces** Hochman's §4 (Berry–Esseen, Kaimanovich–Vershik). It uses the carry-free conditioning of step 1, the exact subgroup classification of step 2, and compactness at fixed m.
- This is shorter than the real case because Z₃ has no boundary effects and its subgroups form a chain.
- **Caveat:** steps 1–5 are a sketch. Step 5's combination of two "most" conditions and the constants dependence δ(α,ε,m) must be written out before this can be called PROVED. That is the main remaining risk for (D).
- We found **no literature statement** of this 3-adic inverse theorem (two searches, see adelic_view.md §5). Expert confirmation is requested below.

## Step 3: truncation of the infinite IFS — PROVED (paper)

- **Choice.** Fix C > E[a] = 1/(1−θ). Letters are iid Geom(θ) and E e^{λa} < ∞ for e^λ < 1/θ. By Cramér–Chernoff, ε_k := P(S > Ck) ≤ e^{−I(C)k} with I(C) > 0. Call words with S ≤ Ck "good".
- **(a) Separation scale.** By 1a, good words of length k have offsets distinct mod 3^{N_k}, with N_k = ⌈k(1 + 2C log₃2)⌉ + 1. Since N_k/k → q(θ,C) < ∞, this is Hochman's "q".
- **(b) Word entropy survives.**
  - H(W) = kH(θ) = h(ε_k) + (1−ε_k)H(W|good) + ε_k H(W|bad).
  - Also ε_k H(W|bad) ≤ E[−log P(W); bad] = E[k log(θ/(1−θ)) − S log θ; S > Ck], which is ≤ poly(k)·e^{−I(C)k}.
  - So H(W | good) ≥ kH(θ) − O(1).
  - Conditioning further on S costs H(S | good) ≤ log(Ck) = O(log k).
- **(c) The tail changes H_n by o(n) when n ≍ k.**
  - Write μ = (1−ε_k)μ_g + ε_k μ_b. Concavity and the mixture bound give |H_n(μ) − H_n(μ_g)| ≤ 2ε_k n log 3 + log 2.
  - For n ≤ q k this is ≤ 2q k e^{−I(C)k} log 3 + log 2 = O(1).
- Lean: not attempted. It needs Real.log mixture inequalities, which are too heavy under the cap.

## Step 4: ingredient table (Hochman 2014 / Rapaport–Varjú route → 3-adic)

| # | Ingredient (Hochman ref) | Needs | Here | Status |
|---|---|---|---|---|
| 1 | Exponential separation of level-k maps (Thm 1.1 hypothesis) | Δ_k ≥ c^k | 1a + Step 3(a), uniform in θ | **LEAN** (1a) + PROVED (3a) |
| 2 | Decomposition μ = ν^{(k)} * τ^{(k)}, τ a scaled copy (eq. 36) | contraction, plus handling of rotations | μ = Σ_s q_s ν_s * τ_s with τ_s = (3^k 2^{−s})_*μ, exact by conditioning on S. Each φ_w maps Z₃ onto a ball, so there are no partial overlaps. Uses 1b + digit shift; cost H(S) = O(log k) | PROVED (routine) |
| 3 | Entropy dimension exists (Hochman uses Feng–Hu) | superadditivity / exact dimensionality | μ on a ball of radius 3^{−j} is an exact mixture of rotated, scaled copies of μ. Concavity + 1b give H_{j+m} ≥ H_j + H_m, so α = lim H_n/n = sup by Fekete. Entropy dimension only; local dimensions not addressed | PROVED (routine) |
| 4 | Uniform entropy dimension (Prop 5.2; Lemma 5.3 boundary) | components ≈ α at most scales | every component has H_m ≥ H_m(μ) (row 3), and the average is ≈ αm by the chain rule, so Markov applies. Lemma 5.3 is **exact** here (nested balls) | PROVED (routine) |
| 5 | Chain rule, concavity, multiscale formulas (Lemmas 3.1, 3.4) | — | exact on Z/3^N, no boundary terms | routine |
| 6 | H(ν*τ) ≥ H(τ) (Cor 4.10, eq. 39) | group convolution | exact on Z/3^N | routine |
| 7 | Inverse theorem / Thm 2.8 / Cor 5.5 (needs §4: Berry–Esseen, Kaimanovich–Vershik) | quantitative entropy growth | Claim 2: carry-free conditioning + subgroup chain + compactness; replaces §4 | **PROVED (sketch) — needs full write-up** |
| 8 | Infinite alphabet | truncation | Step 3 | PROVED |
| 9 | Conclusion (Thm 1.3 ⇒ Cor 1.2) | combine 2–7 | If α < min(1, H/log3): rows 2–6 make almost every ν_{s,B} * τ_s have entropy ≈ H(τ_s) on [k, N_k) (Hochman (38)–(40)). Row 7 then gives H(ν, [k, N_k)) = o(k). But row 1 + Step 3 give H(ν, [k, N_k)) = H(W|S) − H_k(μ) ≥ kH − αk log 3 − O(log k): **contradiction** | PROVED (sketch, conditional on row 7) |
| 10 | Rapaport–Varjú function-field extras (char 0, not locally compact) | — | not needed: Z₃ is locally compact, and its carries go coarse→fine and are removed by conditioning | n/a |

## Checkpoint estimate

**(D) is "one gap":** the Z₃ inverse theorem (row 7). It has a complete-looking short sketch that must be written out and checked. Everything else is assembly of routine adaptations, and rows 1 and 1b are in Lean.

Honest risk factors:
- The step-5 bookkeeping in Claim 2.
- Stating (D) for entropy dimension rather than Hausdorff/exact dimension.
- No expert has seen this.

## Draft for an expert (half page) — see `paper/expert_question_draft.md`
