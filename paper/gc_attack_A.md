# GC(ρ), attack A: gated pair-transfer operator

Written 2026-12-19 by attack A of four parallel attacks on Lemma GC(ρ) (bet1_outline §3).
Labels: PROVED means a complete argument written here and checked by me; it is not audited and not Lean. Other labels are DRAFT, CONJ and INFERENCE (numerics).
Scripts: `experiments/e203_gcA_prefix_lb.py`, `experiments/e203_gcA_od.py` (validated against brute force on 8 cases), and `experiments/e203_gcA_scan1.py`.

## Verdict

1. **GC(ρ) as stated is FALSE for every ρ ∈ (ρ₁, 2)**, i.e. at every θ ∈ (θ₁, ½) (PROVED, §1).
   - The obstruction is the identical-prefix (diagonal) sector. Within a fixed (k, l) class, the first εk letters are still close to iid Geom(θ). So pairs that share a prefix collide at the Rényi-2 rate A₂ = 3Σp_a² = 3/(2ρ−1), which is > 1 for ρ < 2.
   - The l-window gate of A5 does **not** remove this (contrary to bet1_outline §3, "an l-window suffices").
   - The failure is the class-level shadow of a known fact: μ_θ has no L² density for θ ≤ ½ (A₂ ≥ 1, l2_endpoint_note §3).
2. **Repair (PROVED, §2).** Add a prefix-likelihood gate. The diagonal sector then becomes polynomial, the gate costs only n^{−c} of probability, and A3/A7 go through unchanged. The repaired lemma is GC_G.
   - For ρ ≥ 2 the diagonal sector is already polynomial without the gate (PROVED, §2.3).
3. **What is left is the off-diagonal sector (OD), and it is the wall (§3–§4).**
   - The pairs that remain are those whose first differing letters are b ≠ b′. Exactly, they are the pairs with Z(u) ≡ 2^{b−b′} Z(u′) mod 3^{n′}, where Z = 1 + 3O: a **dilation self-correlation**.
   - Cauchy–Schwarz alone provably loses a factor 3(1+θ²)/(1+θ)² > 1 per level. Some genuine decorrelation is needed.
   - In the iid model I prove: for θ > ½, "these dilation correlations are bounded" ⟺ "μ_θ has an L² density" (§4.2). That is Open 1 of l2_endpoint_note §6.
   - So GC at ρ ≥ 2 is a per-class form of an open L²-density problem, and GC_G at ρ < 2 is its gated form.
   - Numerically (n ≤ 12), OD holds with constant < 1: off-diagonal collisions run at 0.2–0.8 of the random-model rate, flat or slowly saturating in n.

## 0. Notation

- C(k, l) is the set of compositions of l into k parts, and N = N(k,l) = C(l−1, k−1).
- For a prefix v of length m and total t, N_v := N(k−m, l−t) is the number of words in C(k, l) that begin with v.
- O(w) = Σ_{i≤k} 3^{i−1}2^{−A_i}. Then O(vu) = O_m(v) + 3^m 2^{−t} O(u) (direct from the formula).
- Z(u) := 1 + 3O(u) ∈ 1 + 3Z₃, and O(bu) = 2^{−b} Z(u).
- θ_ρ := 1 − 1/ρ, so that Geom(θ_ρ) has mean ρ. A₂(ρ) := 3Σ_a p_a² = 3(1−θ)/(1+θ) = 3/(2ρ−1).

## 1. GC(ρ) fails for ρ ∈ (ρ₁, 2)

**Lemma 1.1 (prefix Cauchy–Schwarz). PROVED.** For every k ≤ n, every l and every 0 ≤ m ≤ k:

  F(n,k,l) ≥ IP_m := 3^m Σ_{|v|=m} (N_v/N)² = 3^m Σ_t C(t−1,m−1)·C(l−t−1,k−m−1)² / C(l−1,k−1)².

*Proof.*
- Two words with the same prefix v collide mod 3^n iff their suffixes collide mod 3^{n−m}, because O(vu) − O(vu′) = 3^m 2^{−t}(O(u) − O(u′)) and 2 is a unit.
- Write c = Σ_v c_v. Then Σ_x c(x)² ≥ Σ_v Σ_x c_v(x)², since all terms are ≥ 0.
- Each Σ_x c_v(x)² is ≥ N_v²/3^{n−m}, by Cauchy–Schwarz over the 3^{n−m} suffix residues.
- Multiply by 3^n/N². ∎

**Proposition 1.2. PROVED.** Fix ρ ∈ (ρ₁, 2), and take k = n and l = ⌊ρn⌋. Then:
- N/3^n ≥ e^{(g(ρ)−log 3)n − O(log n)}. This is super-polynomial, so the GC hypothesis N ≥ 3^n n^C holds for every C once n is large.
- F(n,n,l) ≥ e^{c(ρ)n} for some c(ρ) > 0.

Hence no C satisfies GC(ρ) on this family.

*Proof.*
- Take m = ⌊εn⌋ and a single term t = ⌊τm⌋ of IP_m, with τ := 1/(1−θ²) and θ = θ_ρ.
- Use log C(a−1, b−1) = b·g(a/b) + O(log a), where g(ρ) = ρh(1/ρ) = ρ log ρ − (ρ−1)log(ρ−1). This follows from e^{a h(b/a)}/(a+1) ≤ C(a,b) ≤ e^{a h(b/a)} and C(a−1,b−1) = (b/a)C(a,b).
- g is Lipschitz on compacts of (1,∞), so the floors cost O(log n). This gives log IP_m ≥ nΦ(ε) − O(log n), where

  Φ(ε) = ε log 3 + ε g(τ) + 2(1−ε) g((ρ−ετ)/(1−ε)) − 2g(ρ).

- Φ(0) = 0. Using g′(ρ) = log(ρ/(ρ−1)) = −log θ, g(x) − x g′(x) = log(x−1), and g′(τ) = 2g′(ρ) (which is the choice of τ):

  Φ′(0) = log 3 + g(τ) − 2g(ρ) + 2g′(ρ)(ρ−τ) = log 3 + log(τ−1) − 2 log(ρ−1) = log(3(1−θ)/(1+θ)) = log A₂(ρ) > 0, since ρ < 2.

- So Φ(ε) > 0 for a small fixed ε > 0. Feasibility holds: (ρ−ετ)/(1−ε) > 1 for small ε. ∎

**Certificates.** Exact big-integer arithmetic, e203_gcA_prefix_lb.py. Here k = n and l is the smallest value with N ≥ 3^n n²:

| n | l | l/k | log(N/3^n)/log n | max_m IP_m (lower bound on F) | at m |
|---|---|---|---|---|---|
| 40 | 79 | 1.975 | 2.09 | 1.006 | 1 |
| 80 | 146 | 1.825 | 2.13 | 3.64 | 21 |
| 120 | 212 | 1.767 | 2.05 | 38.2 | 42 |
| 200 | 345 | 1.725 | 2.14 | 6.2·10³ | 82 |
| 300 | 510 | 1.700 | 2.12 | **7.96·10⁶** | 135 |

- At n = 300 the hypothesis holds with C = 2.118, and F ≥ 7.96·10⁶ > 2.118·300^{2.118} ≈ 3.7·10⁵.
- At fixed ρ, (1/n)·log max IP converges: 0.0530 at ρ = 1.7, 0.0221 at ρ = 1.8, 0.0052 at ρ = 1.9, and 0 at ρ ≥ 2.0 (maximum at m = 0).

**Consequences.**
- (a) A6 = GC(ρ) is false exactly on the range θ ∈ (θ₁, ½) where Tao's archimedean route is also closed.
- (b) In A7, P(A_k = l)·F^{1/2} ≥ P(A_k = l)·e^{c(ρ_θ)k/2} for typical l. Polynomial Fourier decay (A4) cannot absorb this, so **Part II as written fails for θ ∈ (θ₁, ½)**, independently of how GC would be proved.
- (c) INFERENCE: the e202 "kgt" growth at θ = 0.42 (about 1.17× per n) matches A₂(0.42) = 1.225 in size. It was attributed to invisible letters alone, but the prefix mechanism above also predicts it.

## 2. The repair: a prefix-likelihood gate

**Definition.** For C₀ > 0, let G = G_{C₀}(k, l) := {w ∈ C(k,l) : 3^m N(k−m, l−A_m(w)) ≤ n^{C₀} N for all m ≤ k}.
- This is a lower barrier on the partial-sum path, because N(k−m, l−t) decreases as the prefix total t increases.
- Let c_G count the words of G, and F_G := 3^n Σ_x (c_G(x)/N)². Note the normalization by the full N, as A3 requires.

**Lemma GC_G(ρ) (repaired target). OPEN.** There is C = C(C₀) such that for all n, all k ≤ n, and all l with N ≥ 3^n n^C: F_G ≤ C n^C.

### 2.1 The diagonal sector is polynomial on G. PROVED.
- Under the gate, Σ_{v ∈ G_m} 3^m (N_v/N)² ≤ max_{v∈G_m} (3^m N_v/N) · Σ_v N_v/N ≤ n^{C₀}.
- So Σ_{m≤k} IP_m^G ≤ (k+1) n^{C₀}.

### 2.2 The gate is cheap, and A3/A7 survive. PROVED (the window step is ROUTINE).
- *Geom form.* Let G_θ := {w : 3^m P_θ(w|_m) ≤ n^{C₀} for all m ≤ k}. Then S_m := log(3^m P_θ(w|_m)) = Σ_{i≤m} X_i, with X_i = log 3 + log p_{a_i} iid.
  - Λ(t) := E e^{tX} = 3^t Σ p_a^{1+t} is finite for t > −1, with Λ(0) = 1 and Λ′(0) = log 3 − H(θ) < 0 for θ > θ₁.
  - Pick t₀ > 0 with Λ(t₀) ≤ 1. Then e^{t₀S_m} is a nonnegative supermartingale, and Ville's inequality gives P(G_θ^c) ≤ n^{−t₀C₀}.
- *Class form.* Narrow the A5 window to |l − kρ_θ| ≤ (C k log k)^{1/2}.
  - Then P(window^c) ≤ k^{−c}, and P_θ(A_k = l) ≥ k^{−C′} on the window (moderate deviations / Stirling; ROUTINE).
  - Within the class, P(v | A_k = l) = P_θ(v)·P_θ(A_{k−m} = l−t)/P_θ(A_k = l) ≤ k^{C′} P_θ(v). Hence G_θ ∩ class ⊂ G_{C₀+C′}.
  - F_G is monotone in G, so GC_G for the class gate covers the Geom gate.
- *A3 holds for any head set G*, and the weights stay constant on G ∩ {A_k = l}. So A7 becomes: ‖f_n − E[f_n|𝓕_m]‖₁ ≤ 2P(G^c) + C_A n^{−A}·Σ_l P(A_k=l) F_G^{1/2}, with P(G^c) ≤ n^{−c}. A2 needs only n^{−c}.
- **So Part II for every θ > θ₁ reduces to GC_G(ρ) + A4.**

### 2.3 For ρ ≥ 2 the gate is unnecessary on the diagonal. PROVED.

**Tilt inequality.** For any θ, F(n,k,l) ≤ Q^{head}_{k,n}(θ)/P_θ(A_k = l)², where Q^{head}_{k,n}(θ) := 3^n P_θ(O_k(w) ≡ O_k(w′) mod 3^n) for iid Geom(θ) heads. The same holds with a gate on both sides.

*Proof.*
- Every class word has P_θ(w) = q := (1−θ)^kθ^{l−k}.
- So Σc² = q^{−2}·P_θ(w, w′ ∈ class, collide) ≤ q^{−2}·3^{−n}·Q^{head}.
- Also N = P_θ(A_k = l)/q. ∎

**Choice of θ.** Take θ = 1 − k/l. Then P_θ(A_k = l) = (k/l)·C(l,k)(k/l)^k(1−k/l)^{l−k} ≥ k/(l(l+1)), because the second factor is the largest term of a Bin(l, k/l) pmf. Hence **F ≤ ρ²(l+1)²·Q^{head}_{k,n}(θ_ρ)**.

**Diagonal sector at ρ ≥ 2.** The same tilt applied to one prefix class gives IP_m ≤ ρ²(l+1)²·A₂(ρ)^m ≤ ρ²(l+1)², since A₂ ≤ 1 when ρ ≥ 2.
- Numerically, max_m IP_m = 1, attained at m = 0, for every ρ ∈ {2, 2.2, 2.5} and n ≤ 300 tested.

## 3. Exact first-disagreement decomposition (the pair-transfer, made concrete)

**Identity. PROVED.** Every pair w ≠ w′ has a unique common-prefix length m < k. Colliding requires the next letters b ≠ b′ to have the same parity, since mod 3 we have 2^{−b} ≡ (−1)^b. So:

  Σ_x c(x)² = N + Σ_{m<k} X_m,  X_m = Σ_{|v|=m} Σ_{b≠b′, b≡b′ (2)} X_v(b,b′),

  X_v(b,b′) = #{(u,u′) ∈ C(k−m−1, l−t−b) × C(k−m−1, l−t−b′) : Z(u) ≡ 2^{b−b′} Z(u′) mod 3^{n−m}}.

The last step is O(bu) ≡ O(b′u′) ⟺ 2^{−b}Z(u) ≡ 2^{−b′}Z(u′). So the off-diagonal sector is a **dilation correlation in the multiplicative group 1 + 3Z₃**. The relation states (α, β) of l2_endpoint_note §4 enter after one more letter, since Z = 1 + 3·2^{−c}Z₂ produces an additive constant.

**Reduction. PROVED (bookkeeping).** Suppose OD(K) holds:

  X_v(b,b′) ≤ K·N_{vb}N_{vb′}/3^{n−m−1} + K(N_{vb} + N_{vb′}) for all v, b, b′.

Then:

  F ≤ (3^n/N)(1 + 2Kkl) + 3K Σ_m IP_m.

- Use Σ_{b≡b′} N_{vb}N_{vb′} ≤ N_v², and Σ_{b,b′} min-type terms ≤ 2l N_v.
- With §2.1 (gated) or §2.3 (ρ ≥ 2) this gives F ≤ K·n^{O(1)}.
- The gated version is identical, with c_G in place of c.
- **So GC_G(ρ) ⟸ OD(n^C) on gated suffix classes, and GC(ρ ≥ 2) ⟸ OD(n^C).**

**Numerics. INFERENCE, exact DP, n ≤ 12, k = n.** Here E_OD := ΣX_m / ΣXp_m, where Xp_m is the random model (common prefix plus parity, the remaining n−m−1 digits uniform).

| ρ \ n | 6 | 8 | 10 | 12 |
|---|---|---|---|---|
| 1.9 | 0.24 | 0.43 | 0.52 | 0.57 |
| 2.0 | 0.39 | 0.51 | 0.57 | 0.60 |
| 2.2 | 0.50 | 0.63 | 0.65 | 0.66 |
| 2.5 | 0.65 | 0.70 | 0.72 | 0.73 |
| 3.0 | 0.77 | 0.79 | 0.79 | 0.79 |

- Per depth m, X_m/Xp_m is ≈ 0.70–0.78, flat in m (n = 12, ρ = 2.5). It drops only at the last two depths, where short suffixes are archimedean-injective.
- The k = 0.75n runs show the same picture.
- A gate with G = n does not bite at n ≤ 12: NG = N, because IP is small there. So the gated statement **cannot be tested numerically at feasible n**.
- INFERENCE on why E_OD < 1: mod 9, Z(u) ∈ {4, 7} according to the parity of u's first letter. For d ≡ ±2 (mod 6) this forces one specific parity pair, which has weight p_op_e < 1/3. Small even differences d dominate.

## 4. The wall

### 4.1 Cauchy–Schwarz is provably not enough
- The only "free" bound on X_v(b,b′) is Cauchy–Schwarz against the suffix classes' own collision counts. Fourier on 1 + 3Z mod 3^{n′} has the same Plancherel identity, so the multiplicative transform gives the same thing.
- In the iid model this is R_n ≤ 3(p_o² + p_e² − Σp²)·Q_{n−1}. Combined with Q_n = A₂Q_{n−1} + R_n it gives Q_n ≤ r(θ)Q_{n−1}, where **r(θ) = 3(1+θ²)/(1+θ)² ∈ (1.5, 3)**. That is exponential: the bound sees only the parity constraint.
- The class version gives a renewal inequality F(n) ≤ a + Σ_m w_m F(n−m−1) with Σ w_m > 1.
- **Any proof of OD must use cancellation in**

  Σ_{χ≠1} T_{L−b}(χ)·\overline{T_{L−b′}(χ)}·χ(2^{b−b′}),  T_L(χ) := Σ_{u∈C(j,L)} χ(Z(u)),

  that is, no constructive alignment of the b-twisted multiplicative transforms. Equivalently: the law of Z on a suffix class is transverse to its own 2^d-dilates, d ≠ 0 even, uniformly over scales.

### 4.2 iid form of the wall. PROVED equivalence.

Let θ > ½, let Y, Y′ be iid μ_θ, Z = 1 + 3Y, and K_d(n) := 3^{n−1} P(Z ≡ 2^d Z′ mod 3^n). Then:

  **μ_θ has an L² density ⟺ sup_{n, d≠0 even} K_d(n) < ∞.**

Polynomially: K_d(n) ≤ n^C for all d implies Q_n ≤ C′n^C.

- (⇒) Z ≡ 2^dZ′ ⟺ Y ≡ ψ_d(Y′) mod 3^{n−1}, where ψ_d(y) = 2^d y + (2^d−1)/3 permutes cells. So by Cauchy–Schwarz, K_d(n) ≤ Q_{n−1} ≤ ‖f‖₂².
- (⇐) The note's recursion (l2_endpoint_note §2) reads R_n = 3Σ_{a≠a′, a≡a′} p_ap_{a′} K_{a−a′}(n). So Q_n ≤ A₂Q_{n−1} + 3K, with A₂ < 1.
  - Hence sup Q_n < ∞. The martingale (f_n) is then bounded in L², so it converges in L², and μ = f·m with f ∈ L². ∎

So, via the tilt inequality (§2.3), GC at ρ ≥ 2 is a per-class form of l2_endpoint_note §6 Open 1 (L² density for θ > ½). It is implied by polynomial head-law L² bounds. I did not prove the converse; the mixture over l spoils it.

### 4.3 Operator reading (why "spectral radius below the random rate" is the wrong target)
- On relation states, 𝓛* preserves Haar in β, so the normalized off-diagonal "random rate" is exactly 1, and ρ_j ≥ 1 (l2_endpoint_note §4).
- What is needed is not a spectral radius below 1. It is **pointwise boundedness, up to n^C, of the pair-chain density K_m(1,0)**: a local-limit / L²-mixing statement for the digit-consuming expanding map β ↦ (2^bβ + 2^{s′} − 1)/3 driven by the two letter streams.
- The entropy threshold ρ₁ enters only through the gate, which turns the Rényi-2 diagonal rate A₂ into the Shannon rate 3e^{−H} < 1. The off-diagonal sector does not see ρ₁ at all.

### 4.4 Precise wall statement

> **(OD)** For all n′ ≤ n, all suffix lengths j ≤ n′, all totals L₁ ≠ L₂ with d = L₂ − L₁ even, and in the gated version all gated suffix sets S_i ⊂ C(j, L_i):
> #{(u,u′) ∈ S₁×S₂ : Z(u) ≡ 2^d Z(u′) mod 3^{n′}} ≤ n^C·( |S₁||S₂|/3^{n′−1} + |S₁| + |S₂| ).

- Cauchy–Schwarz gives this only with n^C replaced by (F₁F₂)^{1/2}, which is circular and loses r(θ) > 1 per level (§4.1).
- At n ≤ 12 it holds with constant < 1.
- I could not prove any bound of the form K ≤ e^{o(n)}. Even that would not suffice for A7, which needs n^{O(1)} against polynomial Fourier decay.

### 4.5 Off-diagonal modes checked (DRAFT)
- **Exact overlaps exist.** For example φ_{a+2}∘φ_1(−1) = φ_a∘φ_2(−1) = −2^{−a−1}: the words (a+2, 1, 1^∞) and (a, 2, 1^∞) have the same Y. This comes from the Syracuse identity at the fixed point −1 of φ_1, with relation state (s, β) = (1, 1).
- **They are self-loop modes.** The relation y′+1 = 2^s(y+1) is fixed by the letter pair (1,1), at weight 3p₁² per step. More generally, (s, (2^s−1)/(3−2^b)) is fixed by (b,b).
- **The gate controls them.** A gadget w = v(a+2, 1^{r+1})x, w′ = v(a, 2, 1^r)x′ contributes ≲ Σ_v 3^{|v|}P(v)²·3^r p₁^{2r}. The gate on the prefix v·1^r of w bounds this by n^{C₀}·O(1).
- **Equal totals forbid the remaining loops.** A loop at s ≠ 0 cannot run to the end, because the final s must be 0.
- These are the known low-height modes. I have not shown that no other family of low-height modes exists.

## 5. Reusable lemmas

| Lemma | Statement | Label |
|---|---|---|
| 1.1 | F ≥ 3^m Σ_v (N_v/N)² for every m ≤ k | PROVED |
| 1.2 | GC(ρ) is false for ρ ∈ (ρ₁, 2) (k = n, l = ⌊ρn⌋, F ≥ e^{cn}, rate derivative log A₂) | PROVED |
| 2.1–2.2 | The prefix gate makes the diagonal ≤ (k+1)n^{C₀}; P(G^c) ≤ n^{−c}; A3/A7 hold with G | PROVED (window step ROUTINE) |
| 2.3 | Tilt: F ≤ ρ²(l+1)²·Q^{head}_{k,n}(1−k/l); for ρ ≥ 2, IP_m ≤ ρ²(l+1)² | PROVED |
| 3 | First-disagreement identity; GC_G ⟸ OD(n^C) | PROVED |
| 4.2 | θ > ½: L² density ⟺ bounded dilation self-correlations K_d(n) | PROVED |
| 4.1 | The Cauchy–Schwarz-only chain grows at rate r(θ) = 3(1+θ²)/(1+θ)² > 1 | PROVED (for that chain) |
| OD | dilation transversality, polynomial constant | OPEN (the wall); INFERENCE: holds with K < 1 at n ≤ 12 |

**Recommendation to the coordinator.**
- Restate A6 as GC_G (prefix gate), and fix the A5 text "an l-window suffices".
- The L² route to θ ∈ (θ₁, ½) now needs the gated version of an L²-flatness statement whose ungated iid form, at θ > ½, is already the project's open L²-density problem.
- An L¹/entropy route (attack B), which never squares the diagonal, may be the better vehicle near θ₁.

**Addendum (2026-12-31): OD off-center, ρ ∈ [1.65, 1.85] (e203_gcA_od.py scan, ungated, k = n).**
- E_OD at n = 6/8/10/12 (rounded l, so neighbouring ρ rows share values):
  - ρ = 1.85: 0.24 / 0.43 / 0.45 / 0.53;
  - ρ = 1.75: 0.11 / 0.32 / 0.45 / 0.48;
  - ρ = 1.65: 0.11 / 0.20 / 0.28 / 0.42.
- n = 14: E_OD = 0.540 (l = 25, ρ = 1.786) and 0.500 (l = 24, ρ = 1.714).
- So, below the random model, rising slowly with n, as at ρ ≥ 1.9. VERIFIED (exact DP; the ρ = 1.9 row reproduces the §3 table: 0.244, 0.425, 0.516, 0.569 against 0.24, 0.43, 0.52, 0.57).
- **Caveat: wrong regime.** At these slopes N/3^n < 1 for every feasible n (0.52 at ρ = 1.786, n = 14). The exponent ρH₂(1/ρ) − log₂3 is ≤ 0.03 per letter for ρ ≤ 1.85, so N ≫ 3^n needs n in the hundreds. Off-center OD in its relevant regime cannot be tested by exact residue DP. That is the same limitation as the gate.
