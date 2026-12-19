# GC attack B: entropy / inverse-theorem route (2026-12-19)

Labels: PROVED (complete argument, checked here), DRAFT, CONJ, INFERENCE (numerics), SPECULATION.
Nothing here is LEAN. Nothing here concerns the Collatz conjecture itself.
Scripts: `experiments/e204_gcB_*.py`. Data: `experiments/data/e204_gcB_*.txt`. All runs used the 0.4 GB / 6 % CPU cap.

**Coordinator correction, taken into account.** GC(ρ) as stated is false for ρ ∈ (ρ₁, 2) (attack A, `gc_attack_A.md` §1):
F ≥ IP_m ≈ A₂^m with A₂ = 3/(2ρ−1) > 1. This is the Rényi-2 entropy of the prefix law falling below log 3, i.e.
H₂(θ_ρ) = log((1+θ)/(1−θ)) < log 3 for θ < ½. **The entropy route of this note never squares the prefix law, so this
obstruction does not touch it** (§3.3, checked on A's own example).

## 0. Verdict

1. **What entropy arguments can give.**
   - Shannon-entropy (Hochman-type) statements do not control F at all, not even F ≤ e^{εn} (§1).
   - With only Tao's polynomial Fourier decay, they cannot be used through A3 at any rate (§1.3).
   - **With exponential Fourier decay they suffice, even without any l-gate**, provided the Shannon deficit of the head
     has a mild rate: n log 3 − H(O_k mod 3^n | A_k) ≤ n(log n)^{−1−ε} (Theorem B1, PROVED as a reduction).
2. **Exponential Fourier decay (E1) is numerically clear but unproved** (§2).
   - δ_j is super-polynomial. For j ≤ 400 its local rate settles near an explicit large-deviation constant
     I(θ) = KL(Geom(θ_dyn) ‖ Geom(θ)) (INFERENCE).
   - The extremal characters are identified. Exhaustively for j ≤ 13, the argmax is always the "wedge" ξ = 2^r with
     2^r ≈ 3^j/2^D, D ≈ 3–6.
   - The obstruction to a proof is a cross-triangle "black budget". That is a Diophantine statement about the field
     (2^e mod 3^m)/3^m (§2.4).
3. **New sufficient pair: E1 + H\*.** It replaces GC_G / OD. Both members are open.
   - H\* is a Shannon (not L²) statement about the ungated Geom(θ) head, and it is immune to the prefix obstruction.
   - Numerics: deficits are O(1) to slowly growing, n ≤ 14 (§3.3, §4).
   - Proving H\* with a rate needs an *effective* Claim 2′. The effectivity gap is in the uniform-entropy-dimension
     step, not in the inverse theorem (§4).

## 1. The sharp point: entropy vs collisions

### 1.1 Shannon does not control F (PROVED, trivial)
- Take ν = (1−η)·Unif(Z/3^n) + η·δ₀. Then H(ν) ≥ (1−η) n log 3, but F = 3^n‖ν‖₂² ≥ η² 3^n.
- So H ≥ n log 3 − εn is compatible with F = e^{cn}, and no Hochman/Claim 2′ output can give GC in any form,
  polynomial or exponential.
- Only L^q-type (Shmerkin) flattening gives F-bounds, and at the dimension level that means F ≤ e^{o(n)}.
- Moreover, ungated L² is *false* below ½. Attack A's IP_m shows this, and so does our head data (§3.3: the Rényi-2
  deficit of the head grows ≈ 0.1–0.2 per digit at θ = 0.42–0.48).

### 1.2 Spiky-mass lemma (PROVED)
**Statement.** Let ν be a probability on a set U with |U| ≤ 3^n·(2/3), here the units mod 3^n. Put
S := {x : ν(x) > e^{βn}3^{−n}}, σ := ν(S) and Δ^× := log|U| − H(ν). Then

  σ·(βn − log(3/2) − 1) ≤ Δ^×.

**Proof.**
- Write H(ν) = h(σ) + σH(ν|S) + (1−σ)H(ν|S^c).
- H(ν|S) ≤ log|S| ≤ log(σ3^n e^{−βn}), and H(ν|S^c) ≤ log|U|.
- So H(ν) ≤ log|U| − σ(βn − log(3/2)) − (1−σ)log(1−σ), and the last term is ≤ σ. ∎

Note that O_k ≡ 2^{−a₁} (mod 3), so every head law lives on the units, |U| = 2·3^{n−1}.

**Flat part.** The flat part ν^F := ν|_{S^c} has 3^n Σ(ν^F)² ≤ e^{βn}.

### 1.3 Why polynomial decay kills the Shannon route (PROVED for this route; INFERENCE that it is intrinsic)
- With δ_j ≤ C_A j^{−A}, the flat threshold must be e^{βn} = n^{O(1)}, i.e. βn ≍ log n. Then σ ≲ Δ^×/log n.
- The A2 chain sums σ over n_j = κ′^{j}n, and Σ 1/log n_j diverges. It would need Δ^× → 0.
- But Δ^× is bounded below by a positive constant. The coarse digits of the head are not uniform: O mod 9 given A_k has
  the law of 2^{−a₁} + 3·2^{−a₁−a₂}, which is non-uniform on the 6 units for every θ.
- So with Tao's Prop 1.17 alone, entropy is useless through A3.
- A relative-to-coarse-scale refinement would need the deficit of the finest O(log n) digits to → 0, which is an
  L log L-type input essentially as strong as GC (INFERENCE).

## 2. Exponential Fourier decay of μ_θ (E1)

δ_j := max over 3 ∤ ξ of |E e(ξY/3^j)|. Every primitive ξ is 2^r, since 2 is a primitive root mod 3^j.

### 2.1 Exact tools (VERIFIED)
- `e204_gcB_fourier.py`: the exact recursion
  χ_j(ξ) = Σ_a p_a e(η_a/3^j) χ_{j−1}(η_a mod 3^{j−1}) with η_a = ξ2^{−a}, run for all ξ.
  It matches the FFT of the exact law to 1e−6 (complex64). Its j = 13 values match e92.
- `e204_gcB_family.py`: a single-character path DP,
  χ_j(ξ) = E Π_{i<j} e(Φ(r − A_{i+1}, j − i)) with Φ(e,m) := (2^e mod 3^m)/3^m.
  This uses exact big integers and float64 amplitudes. It matches the recursion to 3e−9. The truncation mass is ≤ 1e−14.

### 2.2 Results (INFERENCE)

**Exhaustive, j ≤ 13** (`data/e204_gcB_fourier_J13.txt`).
- For θ ∈ {0.45, 0.5, 0.55, 0.6, 0.7} the argmax is *always* ξ = ±2^r with r − j log₂3 ∈ [−5.6, −1]. These are the
  "wedge" characters, with ξ/3^j ≈ 2^{−D} as a real number.
- δ₁₃ = 4.6e−2, 2.2e−2, 9.5e−3, 3.4e−3, 2.4e−4 respectively.

**Wedge family to j = 400** (`data/e204_gcB_family_s1.txt`, `data/e204_gcB_family2.txt`).
- The family maximum equals δ_j exactly at j = 5, 8, 10, 13. Beyond j = 13 it is a **lower bound** for δ_j.
- At θ = ½: δ ≥ 1.6e−5 (j = 100), 2.7e−8 (200), 7.4e−11 (300), 2.3e−13 (400).
  - −log δ/log j = 2.4 → 3.3 (100 → 200), and still rising: not polynomial.
  - The local rate −Δlog δ/Δj is 0.064, 0.059, 0.058, against I(½) = 0.0550.
- Local rates on 200→300→400, against I(θ):

  | θ | 0.42 | 0.45 | 0.5 | 0.6 |
  |---|---|---|---|---|
  | local rates | 0.0142, 0.0126 | 0.0269, 0.0252 | 0.0591, 0.0578 | 0.1642, 0.1575 |
  | I(θ) | 0.0086 | 0.0213 | 0.0550 | 0.1715 |

  At 0.42 the polynomial exponent fitted on 100/200/300/400 rises 2.6 → 3.5 → 4.4.
- Multipliers s ∈ {5, 7, …, 41} (ξ = s·2^r) lose to s = 1 by 2–10× at j = 20, 40, 60.
- Single-digit perturbations of the argmax (j = 20 at ½, j = 30 at 0.45) do not improve it.
- Random hill-climbs reach only 10^{−2}–10^{−4} of the wedge value.

**Reading (INFERENCE).**
- δ_j decays exponentially, with rate c(θ) ≈ I(θ) := log((1−θ_dyn)/(1−θ)) + (log₂3 − 1)·log(θ_dyn/θ). This is the
  Cramér cost of the walk's mean slope equalling log₂3; θ_dyn = 1 − 1/log₂3.
- At θ = 0.6 the rate sits slightly below I. That fits the heuristic optimum min_{ρ′}[I(ρ′) + c_gen(1 − log₂3/ρ′)],
  which has an interior minimizer when log(θ/θ_dyn) > c_gen/log₂3.
- **Tao's n^{−A} is far from sharp for θ > θ_dyn.** This is consistent with Tao's remark (end of §1.4, quoted via
  ar5iv): "it is possible that the bound in Proposition 1.17 could be improved, perhaps to as far as O(exp(−cn))".

### 2.3 Mechanism: the wedge (DRAFT heuristic, matches numerics)
- The phase field Φ(e,m) = (2^e mod 3^m)/3^m is universal. The walk starts at (r, j) and steps (e,m) → (e−a, m−1).
- On W := {0 ≤ e < m log₂3 − O(1)}, Φ = 2^e/3^m is archimedean-small (black: no cancellation).
- A path stays in W only while its slope stays ≤ log₂3. The best start, r ≈ j log₂3, keeps typical paths black for
  λj steps, with λ = log₂3·(1−θ).
- Paths tilted to slope log₂3 stay black all the way, at probability cost e^{−I(θ)j}.
- This gives the conjectured lower bound δ_j ≥ e^{−(I(θ)+o(1))j}.
  - It is not proved: the coherent wedge contribution has not been shown to survive the cancellation of the other paths.
  - Hence c(θ) ≤ I(θ) → 0 as θ ↓ θ_dyn (INFERENCE).

### 2.4 The wall for a proof of E1 (DRAFT analysis)
**Per-run ceiling (PROVED, elementary).**
- Along the walk let p_i = Φ at step i and ℓ_i := −log₂|p_i|.
- Inside one black triangle, p_{i+1} = 3p_i/2^{a}, so ℓ_{i+1} = ℓ_i + a_{i+1} − log₂3.
- Leaving a triangle forces |p| ≥ (1 − 3|p|)2^{−a}: the next 3(p+c)/2^a with c ≠ 0 is ≥ 2^{−a} from Z, since
  3c ≢ 0 mod 2^a. So ℓ resets to ≤ a.
- ℓ_i ≤ (j−i) log₂3 always, because p_i ∈ 3^{−(j−i)}Z∖Z.
- Hence a black run starting at step s rises by at most (j−s)log₂3. At slope ρ it covers at most a fraction λ of the
  remaining time.

**Consequence (INFERENCE).**
- With only this ceiling, runs can chain geometrically: λj, λ(1−λ)j, ….
- Only ≍ log j white points are then forced, giving polynomial decay. I believe this is the structural source of the
  n^{−A} in Tao's Prop 7.3, E exp(−ε³·#white) ≪ n^{−A}. That belief is not checked against his §7 text, which the
  fetch did not return.

**What exponential decay needs: a cross-run black budget.**
- Two black triangles with apexes (i₁,A₁), (i₂,A₂), i₂ in the span of the first, give vectors (σ₁, σ₂) in the
  lattice Λ = {(x,y) : x ≡ 2^Δ y mod 3^{m₂}}, where Δ = A₂ − A₁.
- The box has area 3^{j−i₁}2^{−V₁−V₂} relative to covol(Λ).
- So V₁ + V₂ > (j−i₁)log₂3 + t requires a partial quotient ≳ 2^t in the continued fraction of 2^Δ/3^{m₂}, unless
  σ₁ = 2^Δσ₂ exactly. That case is the same triangle, excluded by maximality.
- Longer chains need simultaneous versions of this.
- **Precise wall:** control of exceptionally good rational approximations (large partial quotients, on average along
  paths) of the S-unit ratios 2^Δ/3^m in the walk's range.
  - Baker's bounds are too weak: the heights are ≍ m.
  - The Subspace theorem does not apply directly: the coefficients are not bounded.
  - Gauss–Kuzmin heuristics give O(1) average excess, hence exponential decay.
  - Worst-case partial quotients ≤ j^{O(1)} alone would give only exp(−cj/log j).

## 3. Theorem B1: E1 + H\* ⇒ μ_θ ≪ m (PROVED, as a reduction)

**Hypotheses.** Fix θ ∈ (θ_dyn, 1).
- **(E1)** δ_j ≤ C₀e^{−cj} for all j.
- **(H\*)** There is κ ∈ (0,1) such that, with k = ⌊κn⌋ and iid Geom(θ) letters,
  Δ_n := n log 3 − H(O_k mod 3^n | A_k) ≤ n ψ(n), where ψ(n) = C(log n)^{−1−ε}.

**Conclusion.** μ_θ ≪ Haar.

**Proof.**
1. **Setup.** Fix κ′ ∈ (κ,1), m = ⌊κ′n⌋, β := c(κ′−κ).
   - Exactly, μ mod 3^n = Σ_l P_l (ν_l ∗ τ_l), where ν_l is the law of O_k mod 3^n given A_k = l, and τ_l is the law of
     3^k2^{−l}Y. Here Y^{(k)} ~ μ is independent of the head.
2. **Split each class.** Split ν_l into a spiky and a flat part, ν_l^S + ν_l^F, at threshold e^{βn}3^{−n}.
   - **Spiky part.** E_m is an L¹ contraction, so the spiky part costs ≤ 2ν_l(S_l) in ‖f_n − E_m f_n‖₁.
   - **Flat part.** The density d = 3^n(ν^F ∗ τ_l) has d − E_m d supported on ξ ≢ 0 mod 3^{n−m}.
     - There τ̂_l(ξ) is a primitive coefficient of Y of conductor j = n − k − v₃(ξ) > m − k, because 2^{−l} is a unit.
     - Hence ‖d − E_m d‖₁ ≤ ‖·‖₂ ≤ max_{j>m−k} δ_j·(3^nΣ(ν^F)²)^{1/2} ≤ C₀e^{−c(m−k)}e^{βn/2} ≤ C e^{−c(κ′−κ)n/2}.
3. **Sum over l, using §1.2.**
   - Σ_l P_l ν_l(S_l) ≤ Σ_l P_l Δ^×_l/(βn − 1.41).
   - Here Σ_l P_l Δ^×_l = Δ_n − log(3/2), because H(O_k|A_k) = Σ_l P_l H(ν_l).
   - So ‖f_n − E[f_n|𝓕_{⌊κ′n⌋}]‖₁ ≤ 2Δ_n/(βn − 1.41) + Ce^{−c(κ′−κ)n/2} ≤ C′ψ(n) + C′/n + Ce^{−c″n}.
4. **Chain (A2 with a summable rate).** Along n_{i+1} = ⌊κ′n_i⌋ the sum of the errors from n down to n′ is
   ≤ C″Σ_i (log n′ + i log(1/κ′))^{−1−ε} + O(1/n′) ≤ C‴(log n′)^{−ε}. This is uniform in n.
   - The last-step bound 2‖f_{n_J} − f_{n_{J+1}}‖₁ is as in A2.
   - So (f_n) is L¹-Cauchy, and A1 gives μ ≪ m. ∎

### 3.1 Remarks (attempts to break it)
**What it does not use.**
- No l-window gate, no N ≥ 3^n, no GC/GC_G/OD.
- The class decomposition is used only to freeze the rotation 2^{−l} (A3's reason), and the l-average of Shannon deficits
  is exactly the conditional deficit.
- H(A_k) = O(log k), so H\* is equivalent, up to O(log n), to the same statement for H(O_k mod 3^n), the ungated,
  unconditioned head.

**Order of constants.**
- θ fixes c (E1); κ comes from H\*; then κ′ ∈ (κ,1) and β = c(κ′−κ).
- Only ψ needs a rate. The exponential room e^{−c(κ′−κ)n/2} absorbs any e^{o(n)} flat-part loss.
- A rate weaker than (log n)^{−1−ε}, e.g. ψ = 1/log n, makes the chain sum diverge. A2 is then not enough, and
  uniform-integrability variants fail in the same way.

**Where κH(θ) > log 3 enters.** Only through the plausibility of H\*: if κH < log 3 then Δ_n ≥ n(log 3 − κH) − O(1).

### 3.2 Variant B1′ (PROVED, same proof)
- E1 plus any word-space gate G with Σ_chain P(G^c) < ∞ and gated collision 3^nΣ(c_G/N)² ≤ e^{βn}, with
  β < 2c(κ′−κ), implies μ ≪ m.
- So **with E1, attack A's GC_G and OD may be weakened from n^C to e^{βn}**.
- The room is small: β_max(θ) ≤ 2I(θ)(1 − log 3/H(θ)), which is 1.1e−3, 5.2e−3, 2.3e−2 and 0.119 at
  θ = 0.42, 0.45, 0.5, 0.6, and → 0 at θ₁. Near θ₁ this is still a dimension-level, Shmerkin-type L² statement.

### 3.3 Immunity to the prefix obstruction (VERIFIED)
**Attack A's example** (n = k = 300, l = 510: N = 3^n n^{2.118}, IP_135 = 7.96e6).
- The prefix Shannon entropy satisfies H(prefix_m) − m log 3 = +0.53, +2.65, +5.28, +7.10, +10.41, +12.80, +13.18 nats
  at m = 10, 50, 100, 135, 200, 250, 299, i.e. positive at every scale.
- There is no Shannon obstruction where the Rényi-2 obstruction is 7.96e6.
- Reason: the Shannon per-letter entropy H(θ_ρ) = g(ρ) exceeds log 3 for ρ > ρ₁, while Rényi-2 needs ρ ≥ 2.

**Ungated heads, exact law** (`e204_gcB_headH.py`, n ≤ 14).
- θ = 0.42 (k = n): the Shannon deficit D1 rises 1.10 → 2.03 with increments falling 0.14 → 0.065, while the Rényi-2
  deficit D2 = log F_head rises linearly, ≈ 0.22 per digit.
- θ = 0.45, κ = 0.9: D1 = 1.18 → 1.63 (increments 0.08 → 0.039), D2 = 1.80 → 3.19 (≈ 0.15 per digit).
- θ = 0.55, κ = 0.8: D1 is bounded and decreasing (0.95 → 0.88), and D2 is bounded.
- Class laws (`e204_gcB_entropy.py`, k = n, ρ ≥ 2): Δ = min(n log 3, log N) − H ≈ 0.6–0.9, flat in n ≤ 13.

**Caveat.** Near ½, n ≤ 14 is pre-asymptotic (lq_3adic §8: n\* ≈ 41 at 0.45). There D1 increments look like A/√n.
Even a √n total deficit would satisfy H\* comfortably.

## 4. Status of H\* and what our inverse theorem gives (DRAFT / SPECULATION)

**(a) The o(n) form.**
- Statement: H(O_{κn} mod 3^n) ≥ n log 3 − o(n) for κH > log 3. This is the discrete-approximation form of (D).
- It does **not** follow from (D) itself. Adding the tail gives only H(O_k) ≥ k log 3 − o(n).
- **DRAFT route:** Step 5's mechanism. Split the head into its first k₁ ≤ n/q letters (separated mod 3^n, entropy
  Λ ≥ k₁(H − log 3)) and a rotated inner head of ratio κ′ = (κ − 1/q)/(1 − 1/q). Use monotonicity in κ
  (H(O_k) ≥ H(O_{k′}) − O(log), proved by conditioning on A_{k′}), (U) for inner heads, and Claim 2′.
- The κ-family replaces Fekete. I expect this to close, as in Hochman's treatment of ν^{(k)} at other scales, but it is
  not written.

**(b) The rate ψ = (log n)^{−1−ε}.**
- This needs an effective Claim 2′.
- B2 can be made effective. f(p,q) = I(U+V; V) ≥ ½‖·‖₁² (Pinsker), so p is ℓ¹-almost invariant under supp q − supp q.
  Iterating a single difference of valuation i up to the order 3^{m−i} gives η ≳ ε′²3^{−O(m)} (DRAFT).
- The non-effective input left is m₀(ε) in (U), the rate of H_m/m → α. A bootstrap (a deficit rate at m feeds (U) at
  the next scale) might give ψ = n^{−c} or (log n)^{−c} (SPECULATION).
  - Only exponents c > 1 in the log form suffice.

## 5. The wall, precisely
Attack B delivers a PROVED reduction: **μ_θ ≪ m ⟸ (E1) ∧ (H\*)**, plus B1′. Both inputs are open.

- **(E1) wall.** Tao's per-run ceiling (§2.4) forces only ≍ log j white points, hence n^{−A}. Exponential decay needs
  a cross-run black budget. That reduces to excluding chains of black triangles, i.e. to controlling large partial
  quotients of 2^Δ/3^m along the walk, a Diophantine input beyond Baker and beyond the direct Subspace theorem.
  Numerically, E1 holds with rate ≈ I(θ) (j ≤ 400 lower-bound family; exhaustive j ≤ 13).
- **(H\*) wall.** A Shannon flattening theorem for discrete approximations of μ_θ, with deficit ≤ n(log n)^{−1−ε}.
  Our Claim 2′ is qualitative because (U) is non-effective (B2 can be made effective). The o(n) version is a DRAFT-level
  extension of Step 5; the rate is the real gap.
- **No GC-type L² bound is needed on this route.** Conversely, without E1 the entropy route is dead (§1.3).

## 6. Reusable lemmas
| Lemma | Content | Label |
|---|---|---|
| Spiky-mass | σ(βn − log(3/2) − 1) ≤ log\|U\| − H(ν) | PROVED |
| B1 | E1 + H\* ⇒ μ_θ ≪ m (no gate) | PROVED (reduction) |
| B1′ | E1 + gated collision ≤ e^{βn}, β < 2c(κ′−κ) ⇒ a.c. | PROVED (reduction) |
| Shannon ≠ L² | Shannon flattening cannot give any F bound; with polynomial decay the entropy route cannot close | PROVED (trivial / for this route) |
| Per-run ceiling | ℓ_{i+1} = ℓ_i + a − log₂3 in black, ℓ ≤ (j−i)log₂3, reset ≤ a on exit | PROVED |
| Wedge extremality | argmax_ξ \|χ_j\| = 2^r, r ≈ j log₂3 − D, for j ≤ 13 and 5 θ | INFERENCE (exhaustive) |
| E1 rate | δ_j ≈ e^{−c(θ)j}, c(θ) ≈ I(θ) = KL(Geom(θ_dyn)‖Geom(θ)) | CONJ (INFERENCE j ≤ 400) |
| Prefix immunity | H(prefix_m) > m log 3 at every m in A's counterexample | VERIFIED |
| Two-triangle lattice | two big black triangles ⇒ a large partial quotient of 2^Δ/3^m | DRAFT |

## 7. Files
- `experiments/e204_gcB_fourier.py`: exhaustive χ_j and argmax. Data: `data/e204_gcB_fourier_J13.txt`.
- `experiments/e204_gcB_family.py` and `e204_gcB_family2.py`: path DP, wedge family to j = 400, multipliers,
  perturbation. Data: `data/e204_gcB_family_s1.txt`, `e204_gcB_family2.txt`, `e204_gcB_perturb.txt`.
- `experiments/e204_gcB_entropy.py`: class laws, Shannon vs F, IP. Data: `data/e204_gcB_entropy.txt`.
- `experiments/e204_gcB_headH.py`: ungated head, Shannon vs Rényi-2 deficits. Data: `data/e204_gcB_headH*.txt`.
