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
  - For distinct words w ≠ w′ of length k: if F(w) ≡ F(w′) mod 3^e, then 3^e < 3^k 2^{S+S′} (`separation`), i.e. |F(w) − F(w′)|₃ > 3^{−k}2^{−(S+S′)}. *(Audit fix: the prose earlier said ≢. The Lean statement was always correct.)*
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

**Proof sketch.** *(SUPERSEDED by Step 2′; kept for history. In particular item 5's "i_k ≥ (1−α−2ε)m" is not the argument used.)*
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
- The sketch above is superseded by the full write-up in **Step 2′** below. Step 2′ settles the "most scales" bookkeeping and the order of constants.
- We found **no literature statement** of this 3-adic inverse theorem (two searches, see adelic_view.md §5). Expert confirmation is requested below.
- **Tao 2010 as precedent** (SOURCED: arXiv 0906.4387 v5, read via agent with quotes):
  - Thm 1.11(i) gives the *symmetric* equality case: σ[X] = 1 iff X is uniform on a coset of a finite subgroup. Its proof reads "H(X1+X2) = H(X1+X2|X2) … implies X1+X2 and X2 are independent … invariant under translations in range(X) − range(X)".
  - Our B1 below is the *asymmetric* version of that same argument, using (81): H(X|Y) = H(X) iff X ⊥ Y. Tao does not state it.
  - All of Tao's inverse theorems (Thm 1.11(ii)–(iii), Thm 3.1 entropic BSG) assume small *symmetric* doubling or small Ruzsa distance d(X,Y) = H(X−Y) − ½H(X) − ½H(Y). They do not cover H(X+Y) − H(X) small with H(Y) ≪ H(X), because then d(X,Y) ≈ ½(H(X) − H(Y)) is large.
  - So: cite Tao 2010 for the equality argument. The stability step (B2) is our own compactness argument, with non-explicit η(m).

## Step 2′: Claim 2′ in full — PROVED (paper; written out here, not independently checked)

**Notation.**
- Everything lives on Z/3^N (measures on Z₃ projected mod 3^N). Points are written x = Σ_j x_j 3^j. Digit 0 is the *coarsest* information.
- H(X, [a,b)) := H(X mod 3^b | X mod 3^a).
- For a law τ, a scale k and a prefix a ∈ Z/3^k, p_{k,a} ∈ Δ(Z/3^m) is the law of the window (X_k, …, X_{k+m−1}) given X mod 3^k = a.
- f(p,q) := H(p*q) − H(p) ≥ 0 on Z/3^m.

**Hypothesis (U)(α, ε, m) on [k₀, N).** For all k ∈ [k₀, N−m] except at most ε(N−k₀) of them,
P_a( H(p_{k,a}) > (α+ε) m log 3 ) ≤ ε.

**Claim 2′.** Let α < 1, ζ > 0 and m ≥ 1, and put ε₀ := min((1−α)/2, ζ/(8 log 3)). **ε₀ does not depend on m.** Then there is c₁ = c₁(α, ζ, m) > 0 such that for every τ satisfying (U)(α, ε, m) on [k₀, N) with ε ≤ ε₀, and every ν, with X ~ τ and Y ~ ν independent:

  H(X+Y, [k₀,N)) − H(X, [k₀,N)) ≥ c₁ · [ H(Y, [k₀,N)) − (ζ/2)(N−k₀) − m log 3 ].

The bound is explicit and affine in H(Y). There is no o(N) and no threshold on H(Y).

**(I) Alignment: carries go coarse → fine.**
- Fix k and condition on X mod 3^k = a and Y mod 3^k = b. Write a + b = (a+b mod 3^k) + 3^k c with c ∈ {0,1}.
- Then the window of Z = X+Y is U + V + c in Z/3^m, where U ~ p_{k,a} and V ~ q_{k,b} are independent.
- Z mod 3^k is a function of (a, b), so conditioning on (a, b) can only lower entropy:
  H(Z,[k,k+m)) ≥ E_{a,b} H(p_{k,a} * q_{k,b}).
- By independence, H(X,[k,k+m)) = E_{a,b} H(p_{k,a}).
- The same argument works for a window of any length, so every piece satisfies H(Z, piece) ≥ H(X, piece).
- Fix an offset r ∈ {0, …, m−1} and partition [k₀,N) into an initial piece, windows [k₀+r+jm, k₀+r+(j+1)m), and a final piece. The chain rule holds exactly for both Z and X on this partition. The edge pieces contribute ≥ 0.
- Every k ∈ [k₀, N−m] is a full-window start for exactly one r. Averaging over r gives

  Δ := H(Z,[k₀,N)) − H(X,[k₀,N)) ≥ (1/m) Σ_{k=k₀}^{N−m} E_{a,b} f(p_{k,a}, q_{k,b}).

  Check: VERIFIED in e89(I) on 200 random pairs with N = 6, m = 2. The smallest margin was +0.24.

**(B1) Equality case in Z/3^m.**
- H(U+V) ≥ H(U+V | V) = H(U | V) = H(U).
- Equality holds iff U+V ⊥ V (Tao (81)), i.e. iff p is invariant under translation by D = supp q − supp q, i.e. iff p is invariant under the subgroup ⟨D⟩.
- The subgroups of Z/3^m form the chain K_i = 3^i Z/3^m, i = 0, …, m. Also supp q ⊂ v₀ + ⟨D⟩.
- So the zero set of f is E = ∪_i E_i, where E_i = {p is K_i-invariant and q lies in one K_i-coset}. The converse is immediate.
- Check: VERIFIED in e89(B1), with 0 mismatches in 2000 random structured and unstructured pairs on Z/27.
- (Tao Thm 1.11(i) is the symmetric case of this argument.)

**(B2) Stability by compactness (m fixed).**
- f is continuous on the compact set Δ×Δ, and its zero set is E, a finite union of closed sets.
- So for every ε′ > 0 there is η(ε′, m) > 0 such that f(p,q) < η implies ℓ¹-dist((p,q), E_i) < ε′ for some i.
- η is not effective, just as Hochman's Lemma 5.3 is not.

**(B3) What closeness buys.** Let κ(ε′) → 0 be a modulus of continuity of H on Δ(Z/3^m) (Fannes-type, depending on m). Let κ′(ε′) be the same modulus for Δ(Z/3).
- If (p*, q*) ∈ E_i, then p* is a mixture of uniform laws on K_i-cosets, so H(p) ≥ (m−i) log 3 − κ.
- If i ≥ 1, then K_i ⊂ 3Z/3^m, so digit 0 of q* is deterministic. Total variation contracts under pushforward, so H(digit 0 of q) ≤ κ′.
- **Choice of ε′.** Pick ε′ = ε′(α, ζ, m) with κ(ε′) < ((1−α)/2) log 3 ≤ (1−α−ε) m log 3 and κ′(ε′) ≤ ζ/4. Then set η := η(ε′, m).
- **Consequence:** if f(p,q) < η and H(p) ≤ (α+ε) m log 3, then the case i = 0 is impossible. Hence i ≥ 1 and H(digit 0 of q) ≤ κ′.

**(C) The bookkeeping (the step the reviewer flagged).**
- Call a pair (k, a, b) *good* if f(p_{k,a}, q_{k,b}) < η and H(p_{k,a}) ≤ (α+ε) m log 3.
- On good pairs, (B3) gives H(Y_k | Y mod 3^k = b) ≤ κ′.
- H(Y,[k,k+1)) = E_b H(q_{k,b,0}) = E_{a,b} H(q_{k,b,0}), where q_{k,b,0} is the law of digit k given b. The quantity depends only on b.
- The point used: if (k, a, b) is good for **some** a, then H(q_{k,b,0}) ≤ κ′. The bound below then follows directly. *(Audit wording fix.)*
- For k ∈ [k₀, N−m] not exceptional for (U):
  H(Y,[k,k+1)) ≤ κ′ + log 3 · ( P_{a,b}(f ≥ η) + ε ).
- For the ≤ ε(N−k₀) exceptional k, and for the m−1 digits k > N−m, use the trivial bound ≤ log 3.
- Markov gives Σ_k P(f_k ≥ η) ≤ (1/η) Σ_k E f_k ≤ (m/η) Δ, by (I).
- Summing over k:

  H(Y,[k₀,N)) ≤ (κ′ + 2ε log 3)(N−k₀) + (m log 3/η) Δ + m log 3.

- Since κ′ + 2ε log 3 ≤ ζ/4 + ζ/4 = ζ/2, this is Claim 2′ with **c₁ = η/(m log 3)**. ∎

**Remarks (attempts to break it).**
- **Only two "most" conditions meet**: the (U) exceptions (scales, and mass within a scale) and the Markov exceptions for f. Both enter additively with the trivial bound log 3. Nothing is intersected over infinitely many scales.
- **Order of constants:** α, ζ → ε₀ (free of m) → m (from uniform entropy dimension at that ε) → ε′, η, c₁. There is no circularity.
- **Where α < 1 is used:** to exclude i = 0 in (B3), and so that ε₀ > 0. The case α = 1 needs no proof.
- **Why this fails over R** (consistency check): there, carries run fine → coarse. Conditioning on coarse digits does not decouple a window, and R has no non-trivial compact subgroups, so the equality case is only approximate. That is what Hochman's §4 (Berry–Esseen) pays for.

## Step 5: conclusion (rows 3, 4, 9) in full — PROVED (paper; not independently checked)

**Row 3: entropy dimension exists, and a pointwise component bound.**
- Every length-j word map φ_w sends Z₃ onto a ball of radius 3^{−j}. Equal-radius balls are equal or disjoint. Hence for every ball B of radius 3^{−j}:

  μ|_B = Σ_{|w|=j, φ_w(Z₃)=B} P(w) (φ_w)_*μ   (exact).

- On B, the window [j, j+m) of φ_w(y) = F(w) + 3^j 2^{−S} y equals a translate, in Z/3^m, of 2^{−S}·(y mod 3^m).
- By concavity and rotation invariance (1b), **every** component satisfies H(μ_B, [j,j+m)) ≥ H_m(μ).
- The chain rule then gives H_{j+m} ≥ H_j + H_m. By Fekete, α := lim H_n/(n log 3) = sup_n H_n/(n log 3). In particular **H_n(μ) ≤ α n log 3 for every n**.
- Also α ≤ min(1, H/log 3), from the upper bound H_n ≤ nH (core in LEAN) and H_n ≤ n log 3.

**Row 4: (U) holds for μ.**
- Put X_{j,B} := H(μ_B,[j,j+m)) − (α−ε₁) m log 3. For m ≥ m₀(ε₁) this is ≥ 0 *pointwise*, because H_m ≥ (α−ε₁) m log 3.
- Window averaging gives Σ_{j=0}^{n−m} E_B H(μ_B,[j,j+m)) ≤ m H_n ≤ m α n log 3.
- Hence the average of E X_j over j is ≤ ε₁ m log 3 + α m log 3·(m−1)/(n−m+1). The second term is negligible because n ≫ m.
- Two applications of Markov: the fraction of j with P_B(X_{j,B} > √ε₁ m log 3) > ε₁^{1/4} is ≤ ε₁^{1/4}(1 + o(1)).
- **Explicit choice (audit fix):** ε₁ := (ε/2)⁴. Then √ε₁ ≤ ε²/4 and ε₁^{1/4}(1+o(1)) ≤ ε, and m₀ = m₀(ε₁(ε)).
- With ε₁ small enough in terms of ε, this is (U)(α, ε, m) on [0, n) for n ≥ n₀(m, ε).
- (U) transfers to τ_s = (3^k 2^{−s})_*μ on [k, k+n). Components of τ_s at scale k+j′ are images of components of μ at scale j′ under the bijection "multiply by a unit, then translate" of Z/3^m (1b).
- This step needs no boundary lemma: Hochman's Lemma 5.3 has no analogue here.

**Row 9: the contradiction.**

*Setup.*
- Suppose α < min(1, H/log 3).
- Fix C > E[a] and set q := 1 + 2C log₃ 2.
- Fix ζ := (H − α log 3)/q, then ε := ε₀(α, ζ), then m ≥ m₀(ε), which gives c₁. Let k → ∞ with N := N_k ≈ qk.

*Decomposition.*
- Let W be a random word of length k with iid Geom(θ) letters and S = S(W), and Y ~ μ independent. Then Ξ := F(W) + 3^k 2^{−S} Y has law μ.
- The scale-k ball of Ξ is b = F(W) mod 3^k.
- Conditioning on (S, b) and dropping bad S (where S > Ck, mass ε_k) gives

  H(μ,[k,N)) ≥ Σ_{s ≤ Ck} Σ_b P(s,b) · H(ν_{s,b} * τ_s, [k,N)),

  where ν_{s,b} is the law of F(W) given (S = s, b).

*Lower bound.*
- Apply Claim 2′ with τ = τ_s, using H(τ_s,[k,N)) = H_{N−k}(μ), and sum:

  H(μ,[k,N)) ≥ (1−ε_k) H_{N−k}(μ) + c₁ [ Λ − (ζ/2)(N−k) − m log 3 ],

  with Λ := Σ_{s ≤ Ck, b} P(s,b) H(ν_{s,b},[k,N)).

*Audit notes:*
- Summing gives c₁[Λ − (1−ε_k)((ζ/2)(N−k) + m log 3)]. Dropping the factor (1−ε_k) only weakens the bound.
- (U) for τ_s on [k,N) needs N−k ≥ n₀(m,ε), i.e. k ≥ k₀(m,ε).
- Notation clashes: q (window law vs 1 + 2C log₃2) and ε (U-parameter vs tail mass ε_k) to be renamed in any write-up.
- B2's η(ε′,m) is non-effective, so there are no rates.

*Bounding Λ.*
- By the chain rule and separation (1a + Step 3(a): F is injective mod 3^N on good words), Λ = Σ_{good s} P(s) [H(W | S=s) − H(F(W) mod 3^k | S=s)].
- Since μ mod 3^k = Σ_s P(s) (ν_s mod 3^k), concavity gives Σ_s P(s) H(F mod 3^k | S=s) ≤ H_k(μ) ≤ α k log 3.
- By Step 3(b), Σ_{good s} P(s) H(W | S=s) ≥ kH − O(log k).
- So **Λ ≥ k(H − α log 3) − O(log k)**.

*Upper bound and comparison.*
- From row 3, H(μ,[k,N)) = H_N − H_k ≤ α N log 3 − (α − o(1)) k log 3.
- Also H_{N−k} ≥ (α − o(1))(N−k) log 3.
- So the lower bound minus the upper bound forces c₁[Λ − (ζ/2)(N−k)] ≤ o(N).
- Since c₁ is fixed as k → ∞, k(H − α log 3) ≤ (ζ/2)(q−1)k + o(k).
- Hence H − α log 3 ≤ (ζ/2)(q−1) < ζ q = H − α log 3. **Contradiction.**

*Conclusion.*
- Therefore α = min(1, H(θ)/log 3) for every θ ∈ (0,1). That is (D) in the **entropy-dimension** sense: lim_n H(μ_θ mod 3^n)/(n log 3) = min(1, H(θ)/log 3).

**Simplification versus Hochman.** Claim 2′ is affine in H(ν). So the "most components ν_{s,B} have small entropy" step (Hochman (38)–(40)) becomes a single weighted sum, and no second Markov step over components is needed.

**Status and caveats.**
- PROVED (paper). It was written by an AI-assisted process and has **not been checked by a human expert**.
- Numerics VERIFIED only for (I) and (B1).
- Not addressed: exact dimensionality or Hausdorff dimension of μ_θ. In R that is Feng–Hu's theorem; we know of no Z₃ analogue.
- Not addressed: absolute continuity (A).
- Nothing here concerns the Collatz conjecture itself.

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
| 3 | Entropy dimension exists (Hochman uses Feng–Hu) | superadditivity / exact dimensionality | μ on a ball of radius 3^{−j} is an exact mixture of rotated, scaled copies of μ. Concavity + 1b give H_{j+m} ≥ H_j + H_m, so α = lim H_n/n = sup by Fekete. Entropy dimension only; local dimensions not addressed | PROVED (paper, Step 5) |
| 4 | Uniform entropy dimension (Prop 5.2; Lemma 5.3 boundary) | components ≈ α at most scales | every component has H_m ≥ H_m(μ) pointwise (row 3), and the average is ≤ αm by the chain rule, so Markov applies twice. Lemma 5.3 is **not needed** (nested balls) | PROVED (paper, Step 5) |
| 5 | Chain rule, concavity, multiscale formulas (Lemmas 3.1, 3.4) | — | exact on Z/3^N, no boundary terms | routine |
| 6 | H(ν*τ) ≥ H(τ) (Cor 4.10, eq. 39) | group convolution | exact on Z/3^N | routine |
| 7 | Inverse theorem / Thm 2.8 / Cor 5.5 (needs §4: Berry–Esseen, Kaimanovich–Vershik) | quantitative entropy growth | Claim 2′: carry-free conditioning + subgroup chain + compactness; replaces §4. Affine form, explicit order of constants | **PROVED (paper, Step 2′)**, not expert-checked; (I) and (B1) VERIFIED numerically (e89) |
| 8 | Infinite alphabet | truncation | Step 3 | PROVED |
| 9 | Conclusion (Thm 1.3 ⇒ Cor 1.2) | combine 2–7 | If α < min(1, H/log3): rows 2–6 make almost every ν_{s,B} * τ_s have entropy ≈ H(τ_s) on [k, N_k) (Hochman (38)–(40)). *(Outdated summary of the Hochman-(38)–(40) route; the argument actually used is Step 5, where the affine Claim 2′ replaces the "almost every ν_{s,B}" step.)* Row 1 + Step 3 give Λ ≥ kH − αk log 3 − O(log k) against Λ ≤ (ζ/2)(N−k) + o(N): **contradiction** | PROVED (paper, Step 5), not expert-checked |
| 10 | Rapaport–Varjú function-field extras (char 0, not locally compact) | — | not needed: Z₃ is locally compact, and its carries go coarse→fine and are removed by conditioning | n/a |

## Checkpoint estimate

*(First checkpoint)* **(D) is "one gap":** the Z₃ inverse theorem (row 7).

*(Update, after Step 2′ / Step 5)* Row 7 and row 9 are now written out in full. **(D) in the entropy-dimension sense is PROVED (paper)**, conditional only on the correctness of a ~2-page argument that no human expert has checked. Rows 1 and 1b are in Lean.

Honest risk factors:
- No expert has seen this. The argument is short, which is exactly when a hidden error is plausible.
- It is entropy dimension, not Hausdorff or exact dimension (no Feng–Hu analogue in Z₃ known to us).
- B2's η is non-effective. That is harmless for (D), which is qualitative, but it means no rates.
- Candidate next formalization: B1, the finite-group equality case. It is small and checkable under the cap.

## Draft for an expert (half page) — see `paper/expert_question_draft.md`
