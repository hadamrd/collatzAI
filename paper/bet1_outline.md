# Bet 1 outline: μ_θ ≪ Haar ⟺ θ > θ₁ (proof outline; no Lean, no numerics yet)

Written 2026-12-19 as a deliberate session (director's order 3). Each lemma is marked:
- **PROVED**: a complete proof is written here or in a cited note, or the statement is a classical theorem with a citation;
- **ROUTINE**: known to go through by a standard argument or a checked transfer, but not yet written in full;
- **OPEN**: no proof known.

Nothing here is LEAN. Under the standard of truth, all of it is DRAFT.

## 0. Setting and statement

- Letters a ≥ 1 are iid with p_a = (1−θ)θ^{a−1}, 0 < θ < 1. Let φ_a(y) = 2^{−a}(3y+1) on Z₃.
- μ_θ is the law of Y = Σ_{i≥0} 3^i 2^{−(a₁+…+a_{i+1})}, the unique stationary law of the IFS {φ_a, p_a}. θ = ½ is Tao's Syracuse law.
- m is Haar measure on Z₃, 𝓕_n is the σ-algebra of cells mod 3^n, and f_n := 3^n μ(cell) = dμ/dm restricted to 𝓕_n.
- H(θ) := −Σ p_a log p_a = [−(1−θ)log(1−θ) − θ log θ]/(1−θ) (nats), which is strictly increasing in θ.
- θ₁ ≈ 0.3909 is the unique solution of H(θ₁) = log 3.
- σ²(θ) := Var(log p_a) = θ(log θ)²/(1−θ)², which is > 0 for 0 < θ < 1.

**Theorem (target).** μ_θ ≪ m if and only if θ > θ₁.

**Architecture.**
- Part I (singular side, θ ≤ θ₁) is complete modulo classical facts. It includes the boundary θ = θ₁, which was not covered before.
- Part II (a.c. side, θ > θ₁) follows Tao's head/tail scheme (arXiv 1909.03562, §§5–7) with free constants. Tao's archimedean injectivity step is replaced by one θ-free L²-equidistribution lemma for uniform compositions, **GC(ρ)**. GC(ρ) is the single hardest OPEN lemma (§3).

## 1. Part I: singular for θ ≤ θ₁

**S1 (ball images). PROVED** (l2_endpoint_note §1; pre-LEAN `Carry.lean: ball_image`).
- Statement: for a word w = (a₁,…,a_k), φ_w := φ_{a₁}∘…∘φ_{a_k} maps Z₃ onto a ball of radius 3^{−k}, i.e. one cell of 𝓕_k.
- Reason: |φ_a(y) − φ_a(y′)|₃ = |y − y′|₃/3, and φ_a(Z₃) = 2^{−a}(1 + 3Z₃).

**S2 (cylinder lower bound). PROVED.**
- Statement: for every infinite letter sequence ω, with Y(ω) its point, f_k(Y(ω)) ≥ 3^k·P(a₁…a_k = ω₁…ω_k).
- Proof.
  - Y = φ_{ω|k}(Y^{(k)}) with Y^{(k)} ∈ Z₃, so Y lies in the cell B = φ_{ω|k}(Z₃) of 𝓕_k (S1).
  - Iterating stationarity, μ = Σ_{|v|=k} P(v)·(φ_v)_*μ ≥ P(ω|k)·(φ_{ω|k})_*μ.
  - The last measure gives B mass 1. Hence μ(B) ≥ P(ω|k). ∎

**S3 (log-likelihood walk). ROUTINE.**
- log(3^k P(ω|k)) = Σ_{i≤k} X_i with X_i := log 3 + log p_{ω_i} iid.
- E X_i = log 3 − H(θ) and Var X_i = σ²(θ) > 0. Only a finite variance is used.
  - *Audit fix:* not all exponential moments are finite; E e^{tX} = 3^t Σ p_a^{1+t} diverges for t ≤ −1.

**S4 (walk escapes upward). PROVED** (classical; cite).
- θ < θ₁: E X > 0, so Σ X_i → +∞ a.s. (strong law of large numbers).
- θ = θ₁: E X = 0 and σ² > 0, so lim sup_k Σ_{i≤k} X_i = +∞ a.s.
  - The CLT gives P(S_k > M√k) → P(Z > M/σ) > 0.
  - {S_k > M√k infinitely often} is a tail event, so by Kolmogorov's 0–1 law (or Hewitt–Savage) it has probability 0 or 1. By reverse Fatou it is ≥ P(Z > M/σ) > 0, hence it is 1. (Alternatively, Chung–Fuchs or the law of the iterated logarithm.)

**S5 (differentiation). PROVED** (classical; cite).
- If μ = f·m with f ∈ L¹(m), then f_k = E_m[f | 𝓕_k] → f m-a.e. (Lévy's upward theorem on the 3-adic filtration).
- Hence the limit is finite m-a.e., and so μ-a.e. because μ ≪ m.

**S6 (assembly: μ_θ ⊥ m). PROVED** (fixed after the fresh-agent audit).
- For θ ≤ θ₁, S2 and S4 give lim sup_k f_k(Y) = +∞ for P-a.e. ω.
- The set E = {y : lim sup f_k(y) = ∞} is Borel, since the f_k are simple, and Y^{−1}(E) has P-measure 1. So μ(E) = 1. No injectivity of the coding map is needed.
- For *any* finite μ, f_k = 3^k μ(cell) is a nonnegative martingale under m. So it converges m-a.e. to a finite limit (Doob), and m(E) = 0.
- Hence μ ⊥ m: μ is **singular**, not merely "not absolutely continuous".
  - The first version of S6 used S5 and proved only "not ≪ m". That gap is fixed, and S5 is no longer needed for Part I. ∎

**Remarks.**
- σ² > 0 is essential. The Bernoulli convolution at λ = ½ with fair coins has entropy = log 2 and is Lebesgue, and there X_i ≡ 0.
- The phase diagram had θ < θ₁ via Kakutani or the Rényi bound. S1–S6 cover θ = θ₁ as well.
- **Fresh-agent audit (2026-12-19):** S1–S5 OK. S6 had a statement gap (it proved only "not ≪"), now fixed. Two wording slips (S3 moments, S4 normalization) are fixed. θ₁ = 0.390910…, σ²(θ₁) ≈ 0.930. The boundary case stands.
- After the E-chain headline, Part I becomes Workstream 0 item 2 (Lean). Lean needs: a nonnegative martingale converges a.e. (Mathlib has submartingale convergence), and lim sup = +∞ for a mean-zero, positive-variance iid walk.
  - If Mathlib lacks the latter, first find a finite-level reformulation, e.g. via a quantitative anti-concentration bound P(max_{k≤N} S_k ≤ M) → 0.

## 2. Part II: absolutely continuous for θ > θ₁

**Notation.**
- Head offset O_k(w) := Σ_{m=1}^{k} 3^{m−1}·2^{−(a₁+…+a_m)} and A_k(w) := a₁ + … + a_k.
- Then Y = O_k(w) + 3^k·2^{−A_k(w)}·Y^{(k)}, where Y^{(k)} ~ μ is independent of the head w = (a₁..a_k).

**A1 (L¹ martingale limit ⇒ a.c.). PROVED.**
- Statement: if (f_n) is Cauchy in L¹(m), then μ = f·m with f = lim f_n.
- Proof: μ(B) = ∫_B f_n dm for every cell B ∈ 𝓕_j and n ≥ j. Pass to the L¹ limit; cells generate the Borel σ-algebra. ∎

**A2 (chain lemma). PROVED.**
- Statement: suppose there are κ′ ∈ (0,1), C and c > 0 with ‖f_n − E[f_n | 𝓕_{⌊κ′n⌋}]‖₁ ≤ C·n^{−c} for all n. Then (f_n) is L¹-Cauchy.
- Proof. For n > n′, take the chain n₀ = n, n_{j+1} = ⌊κ′n_j⌋ and stop at the last n_J ≥ n′.
  - Since f_{n_{j+1}} = E[f_{n_j} | 𝓕_{n_{j+1}}], the steps of the chain cost at most C·Σ_j n_j^{−c}.
  - The last step costs at most 2‖f_{n_J} − f_{n_{J+1}}‖₁, because conditional expectation is an L¹ contraction and f_{n_{J+1}} is 𝓕_{n′}-measurable.
  - The total is ≤ C′·n′^{−c} → 0. ∎

**A3 (head/tail inequality). ROUTINE** (Tao §6 algebra; independent of θ).
- Setup:
  - Let G be a set of heads of length k.
  - For each l, let h_l(x) := P(w ∈ G, A_k(w) = l, O_k(w) ≡ x mod 3^n).
  - Let m with k < m < n, and let δ_j := max over primitive ξ mod 3^j of |E e(ξ·Y/3^j)|.
- Statement:
  ‖f_n − E[f_n | 𝓕_m]‖₁ ≤ 2·P(G^c) + max_{j ≥ m−k} δ_j · Σ_l (3^n Σ_x h_l(x)²)^{1/2}.
- Proof sketch.
  - On {A_k = l} the tail is 3^k·u·Y^{(k)} with the *fixed* unit u = 2^{−l}. So the law restricted to that event is the convolution h_l ∗ (law of 3^k u Y^{(k)}).
  - Its deviation from the 𝓕_m-conditional lives on frequencies ξ ≢ 0 mod 3^{n−m}. There the tail factor is a primitive Fourier coefficient of Y mod 3^j with j ≥ m − k, and multiplying by u keeps it primitive.
  - Plancherel plus Cauchy–Schwarz over the 3^n points gives (3^n Σ h_l²)^{1/2}·δ.
  - Sum over l, then add the mass of G^c twice. ∎ (to be written in full)
- *Why l is fixed per class.* Without fixing A_k the rotation 2^{−A_k} varies with the word, the law is not a convolution, and the Cauchy–Schwarz step does not factor. Tao's gate fixes l for the same reason.

**A4 (polynomial Fourier decay for Geom(θ)). ROUTINE** (SOURCED constant ledger, ac_tao_route.md).
- Statement: for θ > θ_dyn = 1 − 1/log₂3 ≈ 0.369 and every A, δ_j ≤ C_{A,θ}·j^{−A}.
- This is Tao's Prop 1.17 transferred: §7 with biased-binomial local limits and retuned constants. Each step needs only E[a] = 1/(1−θ) > log₂3, which holds on (θ₁, 1) since θ₁ > θ_dyn.
- Caveats:
  - the transfer has been ledger-checked, not re-derived;
  - one constant, (7.56), has an unresolved extraction question;
  - near θ₁ the free split in Prop 7.8 case 3 must be retuned to exceed log₂3·(1−θ) ≈ 0.965.

**A5 (the gate is an l-window). ⚠ The sufficiency claim is FALSE for θ < ½ (attack A, 2026-12-19; see §3 correction). The class identities below remain correct.**
- Let ρ_θ := E[a] = 1/(1−θ), and take G_n := {heads w of length k = ⌊κn⌋ : |A_k(w) − kρ_θ| ≤ k^{1/2} log k}.
- Then P(G_n^c) ≤ C e^{−c log² k} (Bernstein; Geom has exponential moments near 0).
- **Within a class {A_k = l} the weights are constant**: P(w) = (1−θ)^k θ^{l−k}, so P(w | A_k = l) = 1/N(k,l) with N(k,l) := C(l−1, k−1).
  - Hence h_{n,l} = P(A_k = l)·c_{k,l}/N(k,l), where c_{k,l}(x) := #{compositions w of l into k parts : O_k(w) ≡ x mod 3^n}.
  - And 3^n Σ_x h_{n,l}(x)² = P(A_k = l)²·F(n,k,l), with **F(n,k,l) := 3^n Σ_x (c_{k,l}(x)/N(k,l))²**. F ≥ 1, the diagonal alone gives 3^n/N, and random placement gives ≈ 1 + 3^n/N.
- On the window, (1/k) log N(k,l) = g(l/k) + O(log k / k), where **g(ρ) := ρ·h(1/ρ)** (h is the binary entropy in nats) and g(ρ_θ) = H(θ).
  - So κH(θ) > log 3 gives N(k,l) ≥ 3^n n^{C} on the whole window, for any fixed C and large n.

**A6 (GC(ρ)). OPEN.** Stated in §3. θ-free: an equidistribution statement for Syracuse offsets of *uniform compositions*.

**A7 (assembly). PROVED** given A3–A6.
- Choose κ < κ′ < 1 with κH(θ) > log 3 and set m = ⌊κ′n⌋, so m − k ≍ n.
- A3 + A4 + A5 + GC(ρ) give ‖f_n − E[f_n|𝓕_m]‖₁ ≤ 2P(G_n^c) + C_A n^{−A}·Σ_l P(A_k = l)·F^{1/2} ≤ C e^{−c log² n} + C_A n^{−A}·C n^{C/2}. Take A > C/2.
- A2 gives L¹-Cauchy, and A1 gives μ ≪ m. ∎

**Status by θ.**
- θ = ½: GC holds in Tao's form. His gate fixes l ≤ n·log₂3, and then O_k is injective mod 3^n by archimedean size (SOURCED, Tao §6). So the theorem at ½ is SOURCED (Tao Prop 1.14).
- θ ∈ (θ₁, 1), θ ≠ ½: reduces exactly to GC(ρ) on a window around ρ_θ, plus A4(θ). **A single θ-free lemma GC(ρ) covers every θ > θ₁ at once.**

## 3. The hardest OPEN lemma

**⚠ CORRECTION (attack A, 2026-12-19; PROVED, and checked independently by the coordinator): GC(ρ) below is FALSE for ρ ∈ (ρ₁, 2), i.e. θ ∈ (θ₁, ½).**
- Prefix bound: F ≥ IP_m := 3^m Σ_{v of length m} (N(k−m, l−|v|)/N)². This holds because O_k mod 3^m depends only on the first m letters, plus Cauchy–Schwarz.
- Within the class, the first εk letters are nearly iid Geom(1 − 1/ρ). So IP_{εn} ≈ A₂^{εn}, with A₂ = 3/(2ρ−1) > 1 when ρ < 2.
- Exact case: n = k = 300, l = 510 has N = 3^n·n^{2.118}, yet IP_135 = 7.96·10⁶ ≫ C n^C = 3.7·10⁵.
- So the l-window gate does not suffice. The original letter-typicality gate also does not suffice at prefix scales.
- **Repaired lemma GC_G.**
  - Gate G := {w : 3^m·N(k−m, l−A_m) ≤ n^{C₀}·N for all m ≤ k}, i.e. P(prefix | class) ≤ n^{C₀} 3^{−m} at every scale. P(G^c | class) ≤ n^{−c} by Ville's inequality.
  - Claim: 3^n Σ_x (c_G(x)/N)² ≤ C n^C.
  - Then A3/A7 go through for every θ > θ₁ (gc_attack_A §2).
- **Reduction (PROVED, gc_attack_A §3).** Split pairs by the length of their common prefix. The shared-prefix part is ≤ (k+1)n^{C₀}. What is left is the dilation correlation:
  - **OD:** #{(u,u′) ∈ S₁×S₂ : Z(u) ≡ 2^d Z(u′) mod 3^{n′}} ≤ n^C(|S₁||S₂|/3^{n′−1} + |S₁| + |S₂|), where Z = 1 + 3O, d is even and nonzero, and S_i are (gated) suffix classes.
  - For θ > ½, bounded correlations are equivalent to μ_θ having an L² density (l2_endpoint_note §6, Open 1).
  - Cauchy–Schwarz alone fails (rate 3(1+θ²)/(1+θ)² > 1), so OD needs genuine cancellation.
- For ρ ≥ 2: F ≤ ρ²(l+1)²·Q^head(1 − k/l) (tilt inequality, PROVED in gc_attack_A).

**Lemma GC(ρ) (L²-equidistribution of Syracuse offsets of uniform compositions).** (Rewritten 2026-12-19 per the director's idea (4); supersedes GC(θ).)
- *Objects.*
  - A composition w = (a₁..a_k) of l into k parts (a_i ≥ 1, Σa_i = l), chosen uniformly from the N(k,l) = C(l−1, k−1) of them.
  - Its offset is O_k(w) = Σ_{m=1}^{k} 3^{m−1} 2^{−(a₁+…+a_m)} mod 3^n.
  - c_{k,l}(x) is the number of compositions with O_k ≡ x, and F(n,k,l) := 3^n Σ_x (c_{k,l}(x)/N(k,l))².
- *Statement.* There is C < ∞ such that for all n, all **k ≤ n**, and all l with N(k,l) ≥ 3^n·n^{C}:
  **F(n,k,l) ≤ C·n^{C}.**
- *No ρ range is needed.*
  - With k ≤ n, the condition N ≥ 3^n forces g(l/k) ≳ log 3 (up to O(log k/k)), i.e. ρ = l/k > ρ₁ := 1/(1−θ₁) ≈ 1.6416, where g(ρ₁) = H(θ₁) = log 3.
  - θ only selects where to apply it: ρ ≈ ρ_θ = 1/(1−θ).
- *GC(ρ) ⇒ GC(θ) for every θ > θ₁ (PROVED, A5).* The per-class form of §3's old (ii) becomes P(A_k=l)²·F ≤ Cn^C·P(A_k=l). So (ii) holds with Σ_l P(A_k = l)·F^{1/2} ≤ C n^{C/2}.
- *Why k ≤ n (PROVED, §5.2).* O_k mod 3^n depends only on the first min(k, n) letters. For k > n the extra letters add multiplicity but no spread, and F really does grow. The power check at θ = 0.35 and 0.38 shows exactly this.
- *Known part (ROUTINE; Tao §6; LEAN core `offset_inj`).* The numerators 2^l·O_k(w) = Σ_{m≤k} 3^{m−1} 2^{l−A_m} are distinct integers for distinct compositions (`offset_inj`), and each is ≤ k·max(2^{l−1}, 3^{k−1}). If k ≤ n and l ≤ n·log₂3 − log₂k − 1, they are < 3^n, so c ≤ 1 and F = 3^n/N ≤ 1.
  - The **open content of GC(ρ) is l > n·log₂3**. That is exactly the region the h(θ) observation below shows every θ ≠ ½ must use.
- *Numerical status (k ≤ n only).* F at θ = 0.55 and 0.6, n ≤ 14, is ≈ 2–3 and flat-ish (§5.1). There is no data with k ≤ n near ρ₁ at feasible n.
- *Superseded form, kept for reference:* Lemma GC(θ) was the gated L² collision of heads, with a letter-typicality gate G_n, (i) P(G_n) ≥ 1 − Cn^{−c} and (ii) Σ_l (3^n Σ_x h_{n,l}(x)²)^{1/2} ≤ Cn^C.
- **Observation (PROVED; director's order 2 of 2026-12-19; also checked numerically).** Tao's archimedean route is closed at every θ ≠ ½.
  - Archimedean injectivity of O_k mod 3^n needs the typical total l ≈ κn·E[a] to satisfy l ≤ n·log₂3, i.e. **κ·E[a] ≤ log₂3**.
  - The entropy condition of A5 needs **κ·H > log 3**.
  - Both hold only if H/E[a] > log 3/log₂3 = ln 2.
  - For Geom(θ), H = h(θ)/(1−θ) and E[a] = 1/(1−θ), so **H/E[a] = h(θ)**, the binary entropy, and h(θ) ≤ ln 2 with equality only at θ = ½. So the two windows are disjoint for every θ ≠ ½:

    | θ | 0.42 | 0.45 | 0.48 | 0.5 | 0.55 | 0.6 |
    |---|---|---|---|---|---|---|
    | entropy: κ > | 0.9366 | 0.8781 | 0.8251 | 0.7925 | 0.7184 | 0.6530 |
    | injectivity: κ ≤ | 0.9193 | 0.8717 | 0.8242 | 0.7925 | 0.7132 | 0.6340 |

  - At θ = ½ the windows meet at κ = log₂3/2. Tao's polynomial slack, the n^{O(C²)} in the gate, is exactly what lets the proof through there.
  - **Consequence:** off ½, GC cannot come from archimedean size. It must be a **purely 3-adic** equidistribution/collision statement. This is the reason Part II reduces to GC.
- *Why it is the crux.*
  - **Archimedean injectivity is gone.** For θ ≠ ½ the typical head needs e^{kH} ≥ 3^n words. Then its total l ≈ k/(1−θ) exceeds n·log₂3, so the integer numerators of O_k are no longer < 3^n, and injectivity mod 3^n by size fails. (At θ = ½ the two thresholds coincide exactly.)
  - **A gate is necessary, and an l-window suffices.** For θ < ½ the ungated L²-dimension of μ_θ is < 1, because atypical words (the 3p₁² self-loop, lq_3adic §11) create excess collisions. These live in atypical-l classes, such as all-ones with l = k. The l-window of A5 removes them, and within a class the law is uniform.
  - **3-adic separation is too weak.** `Separation.lean` gives |O(w) − O(w′)|₃ > 3^{−k}2^{−(S+S′)}, which allows coincidences mod 3^n.
  - **GC is a pair-operator statement.** Coincidences O_k(w) ≡ O_k(w′) mod 3^n are exactly the relation states of the pair-transfer operator 𝓛 (l2_endpoint_note §4). So GC says: the pair operator restricted to typical, equal-total pairs has growth at most n^{O(1)}·(diagonal).
  - It is the Z₃ analogue of the step that Bernoulli-convolution proofs near the entropy threshold need (Hochman/Varjú-type inverse theorems). Here the rotation 2^{−a}, with 2 a primitive root mod 3^n, is the extra structure that might make it accessible.
- *First attack (planned, not started).*
  - A gated, tilted pair operator: weight pairs by their typicality deficit, and show its spectral radius on the off-diagonal sector is < e^{2H}/3, which is the random-coincidence rate.
  - Known off-diagonal modes come from the Syracuse identity φ_{a+2}(4y+1) = φ_a(y) (low-height relations Z′ = 2^kZ + c). Each is a local letter rearrangement, and must be shown to cost typicality or to be counted within n^{O(1)}.
- *Kill criterion for this architecture.*
  - If the gated, equal-total pair collision grows exponentially faster than random at some θ ∈ (θ₁, 1), GC is false there, and Part II needs a different route. The theorem itself might still be true.
  - The test is allowed only once numerics are allowed for this bet. The CAP at θ = 21/50 (the ungated off-diagonal rate exceeds the self-loop) is a warning sign to check first.

## 4. Summary table

| Lemma | Content | Status |
|---|---|---|
| S1 | φ_w(Z₃) is a level-k cell | PROVED (pre-LEAN `ball_image`) |
| S2 | f_k(Y) ≥ 3^k P(ω\|k) | PROVED |
| S3 | log-likelihood is an iid walk, σ² > 0 | ROUTINE |
| S4 | SLLN / lim sup = +∞ at zero drift | PROVED (classical) |
| S5 | Lévy upward: f_k → f a.e. | PROVED (classical) |
| S6 | singular (μ ⊥ m) for θ ≤ θ₁, boundary included | PROVED (new at θ = θ₁). Fresh-agent audit 2026-12-19: correct after the S6 martingale fix |
| A1 | L¹-Cauchy ⇒ a.c. | PROVED |
| A2 | polynomial chain ⇒ L¹-Cauchy | PROVED |
| A3 | head/tail L¹ inequality, per l-class | ROUTINE |
| A4 | Fourier decay n^{−A}, θ > θ_dyn | ROUTINE (ledger-checked, not re-derived) |
| A5 | class law uniform (PROVED); an l-window alone does NOT suffice for θ < ½; a prefix gate is needed | PROVED (identities) / repaired |
| **A6 = GC_G** | **prefix-gated uniform compositions: 3^n Σ(c_G/N)² ≤ Cn^C; reduces to the dilation correlation OD** | **OPEN (hardest). Ungated GC(ρ) is FALSE for ρ < 2** |
| A7 | assembly | PROVED given A3–A6 |

Net: **singular for θ ≤ θ₁** is outline-complete (DRAFT). **a.c. for θ > θ₁** ⟸ GC(ρ) + A4(θ); GC(ρ) is the only OPEN lemma, and it is θ-free.

## 5. GC kill test (director's order 2; numerics test the named step GC). PRE-REGISTRATION, written before any computation

**Statistic.** Fix θ and n. Within a class (k, l), every head has probability (1−θ)^k θ^{l−k}, so the weights are uniform and θ only selects the typical class.
- l = l*(k) is the most probable total, the mode of A_k.
- k = the smallest integer with N := C(l−1, k−1) ≥ 3^n. This is the entropy condition of A5, met at the threshold; then 1 ≤ N/3^n is bounded.
- c(x) = #{heads in the class with O_k ≡ x mod 3^n}.

Reported per (θ, n):
- **R = Σ_x c(x)²/N**: the collision ratio against the diagonal (the order's statistic);
- the random baseline R₀ = 1 + (N−1)/3^n;
- **E = (R − 1)·3^n/(N − 1)**: off-diagonal coincidences relative to random placement.
- GC's per-class condition is equivalent to F := 3^n Σ(c/N)² ≈ 3^n/N + E ≤ n^{O(1)}. With k at the threshold, R ≈ 1 + E·N/3^n, so R and E agree up to a bounded factor.

**Prediction (GC).** R ≤ n^C and E ≤ n^C, with C fixed.

**Kill rule.**
- GC is killed at θ if E (equivalently R) grows exponentially in n. Operationally: the successive ratios E_{n+1}/E_n stay ≥ 1.10 over the last 5 values of n with no downward trend, and E ≥ 5 at the largest n.
- Anything bounded, or with ratios trending to 1, is consistent with GC (not a proof).
- θ ∈ {0.42, 0.45, 0.48, 0.55, 0.6}, with n as large as fits the caps (≈ 14).

**Code.** `experiments/e202_gc_test.py`.
- Exact integer counts by a DP over the head recursion O_k(a₁…a_k) = φ_{a₁}(O_{k−1}(a₂…a_k)), with O₀ = 0 mod 3^{n−k}.
- Validated against brute-force enumeration for small n.

### 5.1 Results (run 2026-12-19, after the pre-registration above was committed in 50a4c9e)

**Validation.** The DP matches brute-force enumeration on 9 cases, including 3 with k > n. Each run was capped at 1.5 GB and 25% CPU, with a peak of 1.46 GB. All n ≤ 14.

**A note on implementation (not a change to the rule).** §5 does not bound k by n. The first version of the code did impose k ≤ n, and under that bound θ = 0.42, 0.45 and 0.48 have *no* admissible k for any n ≤ 14.
- Near ½, κ_min = ln3/H is close to 1, and the polynomial correction in C(l−1, k−1) ≈ e^{kH}/poly(k) pushes the threshold k above n.
- At θ = 0.42, k ≤ n first becomes feasible only at n ≳ 35.
- The code now allows k > n. The innermost k − n letters carry 3^m with m ≥ n, so they are invisible mod 3^n and only add composition multiplicity C(s−1, k−n−1). This is the literal §5 rule ("kgt").
- As a labelled DEVIATION, I also report k = n with l = mode of A_n ("keqn"). There N < 3^n, so the entropy condition fails and GC makes no claim. It is a diagnostic only.

**Pre-registered rule (kgt).** E per n:

| θ | n = 6 … 14 | last-5 ratios | E at n = 14 | kill? |
|---|---|---|---|---|
| 0.42 | 5.22, 8.15, 8.25, 12.91, 12.66, 12.42, 12.19, 12.21, 17.79 | 0.98, 0.98, 0.98, 1.00, 1.46 | 17.8 | no |
| 0.45 | 5.22, 5.38, 5.55, 5.71, 5.84, 8.35, 8.35, 8.36, 8.37 | 1.02, 1.43, 1.00, 1.00, 1.00 | 8.37 | no |
| 0.48 | 3.70, 3.92, 4.11, 3.76, 4.00, 4.22, 4.41, 5.79, 5.95 | 1.07, 1.05, 1.05, 1.31, 1.03 | 5.95 | no |
| 0.55 | 2.11, 2.33, 2.52 (k = n+1), 2.13, 2.39, 2.43, 2.27, 2.45, 2.62 | 1.12, 1.02, 0.93, 1.08, 1.07 | 2.62 | no |
| 0.6 | 1.32, 1.61, 1.84, 1.94, 1.84, 1.98, 2.02, 1.93, 2.04 | 1.05, 0.95, 1.07, 1.02, 0.95 | 2.04 | no |

At 0.55, n = 6–8 need k = n + 1. At n ≥ 9 the chosen k is ≤ n, matching the k ≤ n run. At 0.6, every chosen k is ≤ n.

**Verdict: GC is NOT KILLED at any of the five θ.** By the pre-registered criterion, the result is consistent with GC. That is not evidence of a proof.

**What the data show (INFERENCE).**
- In the kgt runs, E is a step function. It is flat in n (ratios 1.00–1.03) while j₀ = k − n and the class shape stay fixed, and it jumps when j₀ or l − k jumps.
- The jumps come from the invisible-letter multiplicity, a small-n artifact of the k > n regime. Within a stratum there is no growth at all.
- At 0.55 and 0.6, where k ≤ n holds genuinely, E ≈ 2–2.6 with ratios → 1. Collisions run about 2× random placement, slowly growing at 0.55 (fits n^{0.5} over n = 9..14).

**Deviation keqn (k = n; out of GC's regime).**
- θ = 0.45: E = 0.37, 0.50, 1.21, 2.07, 2.85, 3.52, 4.09, 5.53, 6.12. The ratios are 2.44, 1.70, 1.38, 1.24, 1.16, 1.35, 1.11.
- θ = 0.48: E = 0.37 … 4.97. The ratios fall from 2.50 to 1.09, then jump to 1.28 at an l-jump.
- In both cases the ratios decrease steadily apart from the l-jumps. That shape is subexponential (polynomial or saturating), not geometric.
- At 0.45 the last five ratios are all ≥ 1.10 (E ≥ 5), but they trend downward, so even the kill rule would not fire. Out-of-regime anyway.

**Caveats (things that could break this).**
1. n ≤ 14 is small. Near ½ the asymptotic regime (k = κn < n) is unreachable below n ≈ 35, so the test near ½ is in the k > n surrogate regime.
2. The statistic depends on θ only through (k, l). It is a statement about compositions of l into k parts mod 3^n, so "GC at θ" is really "GC at the typical (k, l) of θ".
3. I ran no power check, i.e. no case where exponential collision growth is known and the statistic is shown to detect it.

**Next (per order 2):** report before any proof attempt on GC.

### 5.2 Power check (director's orders (4)): FLAG, and GC is RESTATED

At θ = 0.35 and 0.38, below θ₁ where the a.c. claim is false, the kgt surrogate also "passes": the kill rule does not fire.
- θ = 0.35, n = 6..13: E = 14.4, 19.0, 26.9, 27.2, 32.0, 44.9, 77.5, 72.2.
- θ = 0.38: E = 11.0, 11.6, 13.1, 19.1, 32.0, 30.5, 29.0, 47.9.
- E is larger there and grows about 1.2–1.26× per n on average. It rises in steps, so "5 consecutive ratios ≥ 1.10" never holds.
- θ = 0.42 grows at a similar average rate (1.17× per n). So the surrogate does **not** separate the two sides of θ₁.

**Cause (PROVED, trivial).** O_k mod 3^n depends only on the first min(k, n) letters. Every letter beyond n adds multiplicity, never spread. Hence a class with k > n is not a head class of the law mod 3^n, and the growth of E with j₀ = k − n is just the multiplicity of invisible letters.
- Below θ₁, j₀ grows linearly in n, so E grows exponentially.
- At 0.42, j₀ grows only through the polynomial correction.

**Restated GC (GC′, now folded into GC(ρ) of §3).** Same as §3, but with κ ∈ (log3/H(θ), 1]: heads of length k ≤ n only.
- For θ ≤ θ₁ the hypothesis is empty, since H ≤ log 3 forces κ > 1. That is the correct shape: GC′ cannot "pass" below θ₁.
- Numerically, GC′ is testable at n ≤ 14 only at θ ≥ 0.55. It passes there (§5.1, where every k is ≤ n for n ≥ 9).
- Near θ₁ and ½ there is **no** numerical evidence for GC′ at feasible n. The only data are the out-of-regime k = n runs, whose growth is subexponential.
- The attacks A/B/C (orders (4)) target GC′.

## 6. Status after the four GC attacks (director's orders (4), 2026-12-19)

All four attacks ended at named walls; none produced a full argument. Lemmas below were proved by the attacking agent and are **not yet independently audited**.

| Attack | Best reduction | Wall |
|---|---|---|
| A, pair operator | GC(ρ) FALSE for ρ < 2. Repaired to prefix-gated GC_G ⇐ OD | **OD**: polynomial bound on dilation correlations Z(u) ≡ 2^d Z(u′); needs cancellation |
| D, contour | ρ ≥ 2: GC ⇐ W_D. The contour adds only polynomial factors | **W_D** = OD (off-diagonal transient of the pair operator 𝓛) |
| B, entropy | **B1: E1 (exponential Fourier decay) + H\* (head Shannon deficit ≤ n/(log n)^{1+ε}) ⇒ μ_θ ≪ m.** No GC needed | E1: Diophantine (partial quotients of 2^Δ/3^m). H\*: effective rate |
| C, borrowed from the real line | **GC_p** (L^p, p < q*(θ_ρ)) suffices, via 3-adic Littlewood–Paley. A's obstruction is a p = 2 effect. **C6: μ_θ ≪ m ⟺ sup_n KL(μ_θ mod 3^n ‖ unif) < ∞ ⟺ Σ d_j < ∞** (via Kittle–Kogler 2026 + pure type) | Varjú-type engines need λ → 1, whereas \|3\|₃ is fixed. Shmerkin–Solomyak needs power decay, and there is no parameter to average over |

**Convergence.**
- The L² formulations (A, D) all hit the same off-diagonal wall OD.
- The non-L² formulations (B, C) reduce the a.c. side to entropy statements:
  - B: a deficit rate for the heads, plus exponential decay;
  - C: bounded total KL, with non-increasing digit deficits d_j.
- Independent numerics in B and C agree that Fourier decay looks exponential (B: wedge family to j = 400; C: beam search to n = 50 at θ ≥ 0.55). That is CONJ E1.

**Next lemma (one at a time).** Fresh-agent audit of the two reductions that bypass GC, B1 and C6. Then pick the entropy target (C6: Σ d_j < ∞) as the Part II crux, replacing GC.
