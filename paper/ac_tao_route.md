# R4: Tao's §6–7 with free constants — for which θ does the a.c. proof go through? (research notes)

Source: SOURCED constant ledger of arXiv 1909.03562v7, built by an agent with exact quotes, plus our own algebra (INFERENCE unless labelled).

Notation:
- μ_a := E[a] = 1/(1−θ).
- h(θ) = −(1−θ) log(1−θ) − θ log θ (nats), and h₂ = h/log 2 (bits).
- θ_dyn = 1 − 1/log₂3 ≈ 0.369, θ₁ ≈ 0.391.

## Verdict

**As written, Tao's proof of Prop 1.14 closes only at θ = ½ exactly.** It fails on both sides of ½.

The obstruction is the single step at the end of §6, the closing collision count. Every other step needs only μ_a > log₂3 (θ > θ_dyn), after retuning free constants.

So the "largest explicit interval containing ½ where the proof goes through" is **{½}**. Endpoints set by:
- **Both endpoints:** §6, final collision count, Q "such a value is attained with probability 2^{−a[1,m]} = 2^{−l}, which by (6.8) is equal to n^{O((C_A)²)} 3^{−n}".
- **With §6 repaired:** θ_dyn, set by Prop 7.8 case 3 / Lemma 7.6, via μ_a > log₂3.

**This corrects** adelic_view.md §4 and the LOG entries of 2026-12-18 (evening), which claimed that §6 needs only head fraction log 3/H(θ) < 1 (θ > θ₁). That claim silently assumed a collision bound beyond the injectivity range (see (R-b) below).

## The obstruction

1. **Gate.** The head is k+1 letters with total exactly l, where n log₂3 − C² log n ≤ l ≤ n log₂3 − 0.99 C² log n.
   - Its 3-adic offset is injective mod 3^n because the integer numerators Σ 3^{j−1}2^{l−a[1,j]} are < 3^n, which needs 2^l ≲ 3^n.
   - So **l ≤ n log₂3 is forced by archimedean size**, not by the law.
   - Our 3-adic separation lemma gives injectivity only mod 3^{k + 2l log₃2}, which is weaker. So it does not lift the cap.
2. **Collision.** On the gate every word has probability P = (1−θ)^{k+1}θ^{l−k−1}. Then Σ h² ≤ P(gate)·P ≤ P.
   - For the gate to carry most of the mass, k ≈ l(1−θ), and P ≈ e^{−l h(θ)}.
3. **Cauchy–Schwarz.** Osc² ≲ δ²·3^n·Σh², with δ the tail's Fourier bound. Here 3^n Σh² ≈ exp(n log 3 − n log₂3·h(θ)) = **3^{n(1 − h₂(θ))}**.
   - h₂(½) = 1, so this is zero at exponential order (Tao's n^{O(C²)}), and > 0 for every θ ≠ ½.
   - Tao's δ = O(n^{−A}) is polynomial, so it cannot absorb an exponential deficit.

## Everything else (ledger summary; after retuning, needs only μ_a > log₂3)

| Step | θ-dependence | Tightest margin at ½ | General condition |
|---|---|---|---|
| (6.1) m ≥ 0.9n | 0.9 ∈ (log₂3/μ_a, 1) | 0.9 vs 0.7925 | μ_a > log₂3 |
| Event E | 2 → μ_a | — | all θ |
| Cor 6.3 head bound | 4/3 = 2^{μ_a}/3 | 0.4175 vs 0.6862 | μ_a > log₂3 (window enlargeable) |
| Lemma 6.2 | algebraic | — | all θ |
| Lemma 7.2 (white points) | 1/2 split given the pair-sum is θ-free | — | all θ |
| Lemma 7.4 (triangles) | deterministic | — | all θ |
| (7.25) holding time | P(b=3) = 2(1−θ)²θ | — | all θ |
| Lemma 7.6 slope | 4 → 2μ_a vs log₂9 | 4 vs 3.17 | μ_a > log₂3 |
| Prop 7.8 case 2 | (1/4) log 9 < log 2 → log 9/(2μ_a) < log 2 | 0.549 vs 0.693 | μ_a > log₂3 |
| Prop 7.8 case 3 | 0.8 > log₂3/μ_a | **0.8 vs 0.7925 (<1%)** | split 0.8/0.1/0.9 is free: μ_a > log₂3 |
| Lemmas 7.9, 7.10 | inherit (7.51) | — | μ_a > log₂3 |

INFERENCE: Prop 1.17, polynomial Fourier decay n^{−A} for Geom(θ), should hold for all θ > θ_dyn, by Tao's §7 with biased-binomial local limits. VERIFIED consistent: e85 shows decay at every θ tested.

Side note: (7.56) as extracted needs ≥ 10^{−A−2} but gets A²4^{−A}. This may be an extraction artefact or a θ-independent slip, fixable with 100^A. Not ours to judge without the PDF.

## Two possible repairs of §6 for θ ≠ ½

**(R-a) Exponential tail decay.**
- Suppose max_{3∤ξ} |E e(ξ X/3^t)| ≤ e^{−c(θ) t}. The tail has t ≈ n(1 − (1−θ) log₂3) digits.
- The closing condition becomes
  **2 c(θ) (1 − (1−θ) log₂3) > (1 − h₂(θ)) log 3.**
- This is testable: e92 measures c(θ) from the exact law (results below).
- Proving exponential decay is a new input: Tao proves only n^{−A}. It is a "3-adic power Fourier decay" (Rajchman with a rate) for this self-similar measure with rotations.

**(R-b) Collision beyond injectivity.**
- Let the head run past 2^l ≈ 3^n and bound the gated head's collision mod 3^n by n^{O(1)}·3^{−n} directly.
- With e^{k H(θ)} ≥ 3^n typical words, this needs head fraction log 3/H(θ) < 1, i.e. **θ > θ₁** (the earlier, mistaken, reading).
- But this is an L² flattening statement for the typical part of the measure. It does *not* follow from the separation lemma, and it is where an L^q / Shmerkin-type theorem (lq_3adic.md) would have to enter.
- Note: the *global* L² dimension of μ_θ is < 1 for θ < ½ (g(2) > 0, from atypical words), so (R-b) must use the gate essentially.

## e92 numerics: c(θ) vs c_req(θ)

VERIFIED: exact law mod 3^n, n ≤ 14, numpy FFT, float32 law (noise floor ≈ 1e−10). Data in `experiments/data/e92_fourier_rate.txt`. Here c_n = −log(M_n/M_{n−1}).

| θ | M_14 | c_n, last 4 | c_n·n trend | c_req (R-a) | reading |
|---|---|---|---|---|---|
| 0.42 | 6.0e−2 | 0.107 0.115 0.123 | ≈ 1.4–1.7 | 0.126 | ambiguous |
| 0.45 | 4.0e−2 | 0.135 0.144 0.131 | ≈ 1.8 | 0.031 | ambiguous |
| 0.50 | 1.9e−2 | 0.188 0.182 0.142 | **≈ 2.0, flat over n = 9..14** | 0 | polynomial-looking, M_n ≈ n^{−2} |
| 0.60 | 2.7e−3 | 0.279 0.246 0.234 | ≈ 3.3, rising | 0.044 | c_n still falling |
| 0.70 | 1.7e−4 | 0.378 0.358 0.359 | — | 0.124 | possibly levelling at ≈ 0.36 |
| 0.80 | 2.7e−6 | 0.599 0.598 0.605 | — | 0.224 | exponential-looking, c ≈ 0.60 > c_req |
| 0.90 | 4.3e−9 | 1.068 1.091 1.050 | — | 0.347 | exponential-looking, c ≈ 1.05 > c_req |
| 0.95 | 3.3e−11 | (near the float floor) | — | 0.426 | unreliable |

**Reading (INFERENCE).**
- For θ ≤ 0.6 the effective per-digit rate is still falling at n = 14. At θ = ½, c_n·n ≈ 2 holds over n = 9..14, which is what polynomial decay n^{−2} would give (Tao proves O_A(n^{−A}) for every A, so the true decay is super-polynomial, but the asymptotic regime is not visible here).
- **There is no numerical support for exponential decay near ½.** (R-a) needs exponential decay with *some* rate > c_req(θ), and c_req → 0 as θ → ½. So if the decay is sub-exponential, (R-a) repairs nothing near ½.
- For θ ≥ 0.8, the decay looks exponential with c(θ) > c_req(θ). If that is real, (R-a) would give a.c. on an interval like [0.8, 1). That is SPECULATION: the n ≤ 14 window, and whether θ = 0.7 levels off, both decide it.
- The θ = 0.37 / 0.39 / 0.41 rows (c_req ≥ 0.2) are irrelevant: there the tail is too short, (1 − (1−θ)log₂3) → 0 as θ ↓ θ_dyn.

**Net R4 status:**
- Tao as written gives exactly {½}.
- Plausible extensions: (R-a) only where exponential Fourier decay holds, which looks like θ ≳ 0.8 numerically; (R-b) via L² flattening of the gated head (θ > θ₁, a hard new input).
- Neither is proved.
- See also lq_3adic.md §9:
  - the exact L² recursion Q_n = A₂Q_{n−1} + R_n shows that μ_{1/2} has *no* L² density (Q_n ≈ 0.466n);
  - a pair-transfer-operator certificate gives rigorous lower bounds on dim₂.

## Kittle "detail" method (queue item 13) — SOURCED (agent read arXiv 2103.12684v3, 2409.18936v4) + INFERENCE

**Sources (SOURCED, quotes checked by the agent):**
- **Detail** is s_r(μ) = r²·‖μ ∗ ∂_yη_y|_{y=r²}‖₁, where η_y is a Gaussian.
- Detail does not increase under convolution (Prop 2.2).
- A product bound s_r(μ₁ ∗ ⋯ ∗ μ_n) ≤ C^{n−1}α₁⋯α_n holds over windows of scales (Thm 1.19).
- s_r(μ) < (log r^{−1})^{−β} with β > 1 implies a.c. (Lemma 1.18).
- **Kittle Thm 1.13** (uniform contraction and rotation): a.c. if (d log M − h)(log M)² < (1/27)(log M − log λ^{−1})³λ². Here M is the *splitting rate*, the lim sup of Δ_k^{−1/k}.
- **Kittle–Kogler Thm 1.4:** a.c. if h/|χ| > C·max(1, log(S/h))², where C is large and not explicit.

**Z₃ transfer table (INFERENCE):**

| ingredient | Z₃ status |
|---|---|
| detail s_n(μ) := ‖μ ∗ (m_n − m_{n−1})‖₁ (m_n = Haar on 3ⁿZ₃) | exact. D_n ∗ D_n = D_n and D_n ∗ D_k = 0 for n ≠ k; s_n = E[TV(children law, uniform)] |
| no increase under convolution | exact |
| Σ s_n < ∞ ⇒ a.c. | exact (μ ∗ m_n is L¹-Cauchy) |
| product bound | exact and *stronger*: same level, no window, no constant |
| detail from entropy (Pinsker) | routine |
| scaling | exact (×3 shifts levels, units preserve balls, no λ² loss) |
| pieces as *independent* convolution factors | **GAP**: the rotations 2^{−a} are random, so μ_θ is not a convolution of independent block pieces (same gap as lq_3adic.md §9.1 (M1)) |
| well-mixing / spectral gap | **GAP**: on the shell of conductor 3ⁿ, the coefficient (1−θ)ω̄/(1−θω̄) → 1 in modulus, so there is no uniform gap |
| finite splitting rate M | **GAP**: \|2^{−a} − 2^{−a′}\|₃ = 3^{−1−v₃(a−a′)}, so Δ₁ = 0 and M = ∞. Truncation gives only a height bound, log M ≲ A log 2 |

**Verdict (INFERENCE):**
- The detail *calculus* transfers to Z₃ cleanly, and in places better than on ℝ.
- But the Kittle-type threshold has the form "h within a cubic margin of log M", not "h > log 3".
- With M infinite, or of height size after truncation, the condition fails for **every** θ.
- To compete it would need a 3-adic Garsia-type input (k-step separation ≈ e^{−hk}) and a mixing fix.
- **Not a route to (A) as it stands.**
- Useful by-product: a numerical a.c. diagnostic, the summability of s_n(μ_θ) (queue item 20).
