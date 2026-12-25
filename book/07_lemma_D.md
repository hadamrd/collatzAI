# 7. Near-tied pairs and Lemma D

This chapter is about the one open lemma between Theorem A and the sharp almost-every theorem. It covers four things: how the lemma is stated, the named gap W_D, the exact overlap points that are exceptional just above ½, and what a proof would have to supply.

**Nothing here proves the Collatz conjecture.** Every statement is about the family μ_{θ,g}. The point g = 2 is one parameter among all units, so an almost-every-g statement says nothing about g = 2 (outline §0).

Labels are copied from the sources (see the legend in [README](README.md)). The −1 coset is the exact-resonance limit case of everything below. It has its own chapter ([chapter 6](06_minus_one.md)) and is only referenced here.

---

## 7.1 Where the lemma sits

**Setting.** Write g = −e^z with z ∈ 3Z₃ on the minus half (g ≡ 2 mod 3). The shell of g is s = v₃(g+1) = v₃(z). A depth-r coset B is a class g ≡ g₀ mod 3^{r−1}; there are 3^{r−2} of them in the minus half (outline §1, §5b).

**Theorem A (PROVED (paper); fresh adversarial audit found no error).** If ρ₋(θ) = A₂ + 9w₃⁻ < 1, then sup_n E_{−} Q_n < ∞. The crossing is θ\*₋ = 0.503973 (outline §5, §9). The Lean instances and the limit of the method are in [chapter 4](04_theorem_A.md).

**Theorem A_r (PROVED (paper), given DQ_r).** For each depth-r coset B and m ≥ r (outline §5b):

```latex
E_B Q_m \;\le\; A_2\, E_B Q_{m-1} \;+\; f_r(B)\, E_B Q_{m-r} \;+\; c_B ,
\qquad f_r(B) := 3^r\, w_r(B).
```

Here w_r(B) is the weight of **charged** pairs of r-blocks on B. A pair is charged when both the value and the difference quotient of the pair difference vanish mod 3^r on B (outline §5b, case (iii)). If A₂ + f_r(B) < 1, a.e. g ∈ B has an L² density (outline §5b).

So everything reduces to one quantity: how fast the charged weight f_r(B) shrinks as the depth r grows, for θ just above ½ (outline §5b).

---

## 7.2 The statement of Lemma D

### Three forms

| Name | Statement | Label | Source |
|---|---|---|---|
| Lemma D (coset average) | For every θ > ½, E_B f_r(B) = 3^{−(r−2)} Σ_B f_r(B) → 0 as r → ∞ | **CONJ** | outline §5b |
| Lemma D′ (non-closing mass) | For each θ > ½, Haar(NC_r) → 0, where NC_r is the union of depth-r cosets with A₂ + f_r(B) ≥ 1 | **CONJ** | outline §5b |
| Per-shell form | For θ > ½ and every s ≥ 1, sup_n E_{shell s} Q_n < ∞ | **CONJ** | l2_geometry §8.1 |

**Implications (PROVED, given Theorem A_r).**
- Lemma D ⇒ Lemma D′, by Markov: P_B(f_r ≥ 1 − A₂) ≤ E_B f_r/(1 − A₂) (outline §5b).
- Lemma D′ ⇒ a.e. g ≡ 2 mod 3 has an L² density. Countably many closing cosets cover all bad points outside ⋂_r NC_r (outline §5b).
- Together with Q_n ≥ A₂^n → ∞ for θ < ½, this would give: for a.e. g ≡ 2 mod 3, L² density ⟺ θ > ½. The exact point θ = ½ needs the DRAFT E7g transfer (outline §5b).

**The per-shell form.** Q_n(g) is nondecreasing in n, so by monotone convergence E_shell Q_∞ = sup_n E_shell Q_n. If this is finite for every shell, then Q_∞ < ∞ a.e. on each shell. The shells are countable and cover every g ≠ −1 (l2_geometry §8.1).

**Which shells matter (PROVED, 2026-12-20).** By dominated convergence on Σ_s 3^{−s} min(1, E_s f_r/(1 − A₂)), Lemma D′ follows if, for every fixed shell s, E_{shell s} f_r → 0 as r → ∞. So the regime that matters is r > 2s. The bulk shell s = 1 carries the real difficulty (outline §5b, "Correction to Step 5's scope").

### Known parts of the range

| Range of θ | What is known | Label | Source |
|---|---|---|---|
| θ > 0.503973 | Theorem A on the whole minus half; it gives the per-shell form there | PROVED (paper); the per-shell consequence is INFERENCE | outline §5; l2_geometry §8.1 |
| θ > 0.51365 | The uniform one-step bound λ₁ = A₂(1+θ⁶)/(1−θ⁶) < 1 | see source (the one-step bound is checked exactly by enumerating all states) | outline §5b "Mechanism for D"; LOG 2026-12-22 (e358) |
| θ = 0.501 | a.e. L² density on the minus half, via 27 certified cosets | PROVED (paper), computer-assisted, single θ, not LEAN | outline §5b; [chapter 4](04_theorem_A.md) |
| (½, θ\*₋] in general | Open | **CONJ** | outline §9 |

The first-moment criterion of the layer picture is a different sufficient condition for the same conclusion: Σ_k E_g|λ_k − M̄_k| < ∞ ⇒ a.e. boundedness (PROVED, paper). Its conjectural input is **CONJ LE** (l2_geometry §6.3; [chapter 5](05_l2_geometry.md)).

---

## 7.3 The numerical case for Lemma D

**Coset means decay (VERIFIED, e222, letters ≤ 10, θ = ½)** (outline §5b):

| r | 2 | 3 | 4 | 5 |
|---|---|---|---|---|
| mean_B f_r | 0.00984 | 0.00498 | 0.00229 | 0.00107 |
| ratio | — | 0.506 | 0.461 | 0.467 |
| max_B f_r (coset of −1) | 0.00984 | 0.00713 | 0.00574 | 0.00482 |

The mean decays at about 0.47 per level. The maximum sits on the coset shrinking to −1 (outline §5b).

**Faster than the degenerate rate (VERIFIED, e239).** At g = −1 the per-level collision probability is ρ₀ = π² + (1−π)² with π = 1/(1+θ), so λ_deg/3 = ρ₀ = 0.556 at ½. The averaged loss decays at 0.40–0.51 at ½ (0.508 at r = 3, outline §5c table; the source text says 0.40–0.47), strictly faster, at every θ tested. The ratios sit near √(ρ₀/3) (INFERENCE) (outline §5c).

**Per-shell law (VERIFIED, e229, letters ≤ 30, depth ≤ 7; reading INFERENCE).** In shell s the mean f_r falls by about ×0.53 per level until r ≈ 2s+1, then by about ×⅓ per level. The fitted law is f_r ≈ D_s·2^{−(r−s−1)} in the window and ·3^{−(r−2s−1)} beyond (outline §5b, "Per-shell decay").

**CONJ S1 (VERIFIED r ≤ 7, θ = ½ and 0.6; e224 dump).** The shell-1 mean satisfies E_{shell 1} f_r ≍ c(θ)·3^{−r} (outline §5d):

| θ | 3^r·E f_r, r = 3..7 | random 2-D image model |
|---|---|---|
| 0.5 | 0.109, 0.119, 0.121, 0.116, 0.113 | 0.095 |
| 0.6 | 0.353, 0.363, 0.347, 0.346, 0.346 | 0.220 |

So the bulk shell behaves like a random 2-D image up to a constant factor. Lemma D needs only o(1) (outline §5d).

**Closing depth grows with the shell (VERIFIED, e224, e348; reading INFERENCE).** Near ½ the non-closing cosets sit near −1, and the closing depth is about s + C(θ) with C(θ) → ∞ as θ → ½ (outline §5b, "Certified closing depths"). At θ = 0.5002, Haar(NC_r) = 0.111, 0.034, 0.011 at depth 7, 8, 9 (outline §5b). This is support for Lemma D′ at three fixed θ, not a proof (outline §5b).

---

## 7.4 Pair-difference notation

**The pair difference.** For first letters a ≠ b with a ≡ b (mod 2), put (outline §5d):

```latex
\Delta(z) = Y_{a\omega}(z) - Y_{b\omega'}(z), \qquad g = -e^{z}.
```

Δ′, Δ″, Δ‴ are its z-derivatives. Pairs with a ≢ b (mod 2) never collide (outline §5b).

| Term | Definition | Source |
|---|---|---|
| charged at depth r on B | Δ ≡ 0 and Δ′ ≡ 0 (mod 3^r) on B | outline §5d |
| nesting | an r-pair charged on B has its (r−1)-prefix pair charged on the parent coset B′ (PROVED, one line) | outline §5d |
| W_D fact | v(Δ″) ≥ 1 for every charged pair | outline §5d |
| class j | v(Δ″(z₀)) = 1 + j; class 0 is "good" | outline §5d |
| second derivative | Y″_w = Σ 3^i A_i² g^{−A_i} | outline §5d |
| walk difference | D_i = B_i − A_i, the difference of partial letter sums | outline §5b |
| tied | the two walks have re-merged (D = 0) | outline §5d update 2 |
| near-tied set | N = {D ≡ 0 mod 6}; nested sets N_k = {D ≡ 0 mod 2·3^k} | outline §5d updates 4–5 |

**The jet expansion.** With ε_i = (−1)^{A_i}, ε′_i = (−1)^{B_i} (outline §5b, "Shell lemma attempt"):

```latex
\Delta(z) = \sum_{k\ge 0} \frac{(-z)^k}{k!}\, M_k,
\qquad
M_k := \sum_i 3^i\bigl(\varepsilon_i A_i^k - \varepsilon'_i B_i^k\bigr).
```

M₀ is the g = −1 collision function (outline §5b).

### Where W_D was first named

The shell-lemma attempt (DRAFT) proves three steps (outline §5b):
- Step 1 (PROVED): charged forces agreement of the degenerate structure on the first s digits. It costs at most λ₁^s.
- Step 2 (PROVED when v(M₂) = 0): the coset digits pin ζ = z/3^s, so Δ′ is a 3^{−s}-similarity in ζ.
- Step 3 (PROVED for r ≤ 2s, given Steps 1–2): in the window s < r ≤ 2s the per-level ratio is ρ₀. Observed: 0.53–0.55.

**The gap W_D.** Step 2 needs v(M₂) = 0. But M₂ ≡ −ε₀d(a+b) (mod 3), and every pair charged at depth 2 has 3 ∣ d. So v(M₂) ≥ 1 for all of them. For μ = v(M₂) ≥ 1, ζ is pinned only mod 3^{r−s−μ}. The crude repair costs λ₁^μ, which is > 1 at θ = ½ (outline §5b).

The missing lemma, as first stated: the M₂ digit conditions are not independent of the M₁ and M₀ conditions already paid for, since they share the same D-walk (outline §5b).

---

## 7.5 Lemma G, delay classes, and Gap W_D′

**Lemma G (DRAFT, checked by review; VERIFIED e253).** Let r ≥ 4, B′ a depth-(r−1) coset and B₀, B₁, B₂ its children. Then (outline §5d):

```latex
\frac13 \sum_{d=0}^{2} f_r^{(0)}(B_d) \;\le\; \rho_0\, f_{r-1}^{(0)}(B'),
\qquad \rho_0 = \frac{1+\theta^2}{(1+\theta)^2} \quad (=5/9 \text{ at } \theta=\tfrac12).
```

- Mechanism: the shift between children leaves the Δ digit alone and hits the Δ′ digit with a unit exactly when v(Δ″) = 1. So for each new letter pair exactly one child passes (outline §5d).
- e253 (letters ≤ 30, r ≤ 6, θ = ½): 39 parents, 0 violations, maximum ratio 0.5556 = ρ₀, attained. The wrong variant with ⅓ in place of ρ₀ fails 20 times (outline §5d).
- Consequence: good pairs contract at ≤ ρ₀ per level on every coset, not only on average (outline §5d).

**Lemma G_j (DRAFT, checked by review).** For class j, the shell average contracts (outline §5d):

```latex
E_{\text{shell}}\, f_{m+1}^{(j)} \;\le\; \rho_0\, E_{\text{shell}}\, f_m^{(j)},
\qquad m \ge \max(2j+2,\; j+s+2).
```

The range m ≥ max(2j+2, j+s+2) is the review's correction (outline §5d, hostile review). Per-parent contraction fails for j ≥ 1: e253 finds a maximum per-parent bad ratio of 0.937 (outline §5d).

**Reduction (PROVED given G_j)** (outline §5d):

```latex
E f_r \;\le\; \sum_{j\le (r-2)/2} \rho_0^{\,r-2j-2}\, E f^{(j)}_{2j+2}
\;+\; \sum_{j>(r-2)/2} E f_r^{(j)} .
```

**Gap W_D′, as first stated.** Lemma D per shell would follow from (outline §5d):

```latex
\sum_j \rho_0^{-2j}\, E f^{(\ge j)}_{2j+2} \;<\; \infty .
```

**CORRECTION (2026-12-21): W_D′ was too strong.** For each r the j-range is finite, so summability is not needed. If E f_m^{(j)} ≤ C c^j λ^m for m ≤ 2j+2, both terms tend to 0 if √c·λ < 1 (outline §5d). The review notes that "iff" should read "if" (outline §5d, hostile review).

**Delay classes in data (VERIFIED, e252, e254).**
- e252: the class ≥ 1 share in shell 1 falls 0.30 → 0.21 → 0.12 → 0.13 (r = 3..6). Its mean decays at 0.25, 0.20, 0.33 per level (outline §5d).
- e254 (θ = ½, shell 1): all classes decay at about ⅓ per level in the bulk shell. In shell 2 the class-1 ratio is 0.556 = ρ₀ at r = 6 (outline §5d).
- So "the obstruction is in the bound, not in the weights" (outline §5d).

---

## 7.6 Why crude and history-uniform bounds fail

**Crude bounds (outline §5d).** During the first j levels, the Δ, Δ′ and Δ″ digit conditions on one letter pair are all met by x = y with zero targets. Their max-target probability is about Σp². The per-level factor is then 3Σp² = A₂, which equals 1 at ½, and λ₁ = 1.032 after. Against ρ₀^{−2} = 3.24 this fails for every θ near ½ (A₂λ₁/ρ₀² ≈ 3.3 at 0.501).

**The single bad target (ideas I27 update).** The crude λ₁ = 3κ = 1.032 at ½ comes entirely from the target "x ≡ y (mod 6)", of weight Σq_j² = 0.344. Every other target has weight ≤ 0.180.

**History-uniform bounds cannot work near ½ (e255).** The worst case over all carry states, letters only, gives (outline §5d update):

| window k | 3^k·max V_k (letters ≤ 16) | 3^k·max V_k (letters ≤ 8) |
|---|---|---|
| 1 | 1.032 | 1.029 |
| 2 | 1.042 | 1.038 |
| 3 | — | 1.042 |

- The per-level factor tends to about 1 at θ = ½. That is the renewal rate of the tied state: carry 0, walks merged, identical tails, weight 3Σp² = A₂ per level (outline §5d).
- **Conclusion (outline §5d): no history-uniform letter bound can give W_D′ near ½.** This matches the barrier at −1: any bound uniform over cosets must fail on (½, θ_c) (outline §5d; [chapter 6](06_minus_one.md)).

**Tied against untied (e256, θ = ½, letters ≤ 16)** (outline §5d update 2):

| shell | r = 3 | 4 | 5 |
|---|---|---|---|
| s = 1, merged share | 0.096 | 0.007 | 0.010 |
| s = 2 | 0.055\* | 0.141 | 0.060 |
| s = 3 | | 0.085\* | 0.172 |

(\* = the capped top shell, which contains −1.) In the bulk shell the tied family is about 1%. Near −1 it carries 6–17% (outline §5d).

**Tied part, per excursion (PROVED, elementary).** A tied pair with excursion length K has Δ(z) = E(z) exactly, with (outline §5d update 2)

```latex
E(z) = \sum_{k<K} 3^k\bigl(g^{-A_k} - g^{-B_k}\bigr) \;\not\equiv\; 0 .
```

A nonzero analytic function on 3Z₃ has finitely many zeros (Strassmann). So each fixed excursion's contribution tends to 0. Missing: summability over excursions, and the tie/untie/retie structure (outline §5d).

**The near-tied nesting is shallow (e257, θ = ½, letters ≤ 16).** Share of shell-1 E f_r with D ≡ 0 (mod M) (outline §5d update 5):

| r | mod 2 | mod 6 | mod 18 | mod 54 | mod 162 | D = 0 (tied) |
|---|---|---|---|---|---|---|
| 4 | 0.610 | 0.124 | 0.009 | 0.007 | 0.007 | 0.007 |
| 5 | 0.543 | 0.132 | 0.014 | 0.010 | 0.010 | 0.010 |

Beyond mod 18 nearly everything left is exactly tied. So there is one real intermediate layer, D ≡ 0 mod 6 but ≢ 0 mod 18, of about 12% (outline §5d).

**Paths avoiding N₂ = {D ≡ 0 mod 18} contract uniformly (VERIFIED, float with a proved tail; DP reproduced exactly by e258).** Worst case per level, all g ≡ 2 mod 3, letters ≤ 16 plus tail (outline §5d, Lemma T table and hostile review):

| θ | k = 1 | k = 2 (per level) | k = 3 (per level) |
|---|---|---|---|
| 0.5 | 1.0160 | 0.9401 | 0.9024 (shell 1 only) |
| 0.501 | 1.0135 | 0.9377 | 0.9090 |
| 0.51 | 0.9911 | 0.9162 | (timeout) |
| 0.6 | 0.7883 | 0.7311 | (timeout) |

The −1 blow-up is carried entirely by paths that enter N₂ (outline §5d update 5). The k = 3 value 0.9024 holds for shell 1 only; the all-g value is 0.9401 at k = 2 (outline §5d, hostile review).

---

## 7.7 The attempted closures, and the walls

Three further steps were drafted on 2026-12-20/21. A fresh-agent hostile review then reset the status (outline §5d).

| Step | Claim | Verdict of the review | Source |
|---|---|---|---|
| Lemma R | E_B f_r ≤ C Σ_τ κ^{r−1−τ} h_τ, with h_τ the N₂-charged weight | algebra correct, but **FATAL as a reduction**: h_m ≥ (N₂ share)·E f_m, so Lemma T is equivalent to Lemma D | outline §5d |
| Lemma T | E_B f^{N₂}_m(B) → 0 for θ > ½ | CONJ; equivalent to Lemma D given the above | outline §5d |
| Lemma C | class cost c ≤ ⅓ per class step, from free coset digits | **FATAL**: the digits z_k move both the class condition and the Δ′ conditions; the class pins z ≈ z\*(L) | outline §5d |
| e259 jet hierarchy | survival η ≈ 0.02 per precision step | unconditioned; the charged weight sits on near-tied pairs, degenerate at every order | outline §5d |
| "Lemma G applies inside N₂" | — | not shown; the class route and the N₂ route are not joined | outline §5d |

The renewal form of Lemma R is:

```latex
E_B f_r(B) \;\le\; C \sum_{\tau=-1}^{r-1} \kappa^{\,r-1-\tau}\, h_\tau .
```

It reduces nothing because h_m already contains the pairs that just entered N₂ from outside (outline §5d, hostile review).

**What survives, as labelled by the review (outline §5d):**
- Lemma G: DRAFT, checked.
- Lemma G_j: DRAFT, checked.
- The N₂-avoiding uniform window bound: VERIFIED (float, proved tail, DP reproduced exactly).
- CONJ S1.
- Measured facts: tied share ≈ 1%, a shallow near-tied nesting, all delay classes decaying at about ⅓ in the bulk.
- **Open: W_D.** This is the joint control of the class condition and the charged conditions. Equivalently, a genuine renewal for entering and staying in N₂ (outline §5d).

**The walls recorded.**

| Wall | Content | Source |
|---|---|---|
| 5c wall (orders 13) | the degenerate-rate route fails; Lemma D / D′ remain CONJ; the theorem stays Theorem A | outline §5c |
| W_D (shell lemma) | v(M₂) ≥ 1 for every charged pair; ζ pinned only mod 3^{r−s−μ} | outline §5b |
| W_D′ → W_D (hostile review) | Lemma C and Lemma R→T both FATAL; the gap is W_D, unchanged in substance | outline §5d |
| W_D in miniature at −1 | "untied rate < 1" on the −1 chain is CONJ for θ ≤ θ_c: an equidistribution statement | outline §5b; ideas I42 |

A structural, table-free proof of even the θ = 0.501 result would have to control tied pairs under the coset average. That is W_D itself (INFERENCE) (ideas I42).

---

## 7.8 Exact overlap points

### Definition and the positivity bound

An **overlap pair** is two distinct words u ≠ v of equal length L and equal total A whose centres agree at g (overlap_locus, intro):

```latex
c_u(g) = \sum_{i<L} 3^i\, g^{-(u_1+\dots+u_{i+1})} = c_v(g).
```

Then u and v are the same affine map, at every position of every word. An **overlap root** is a g ≡ 2 mod 3 with at least one overlap pair. Equal totals are required (overlap_locus, intro).

**Positivity bound (PROVED paper; Lean form below).** Q_{n+L} ≥ F_L·Q_n, with (overlap_locus, intro)

```latex
F_L = 3^L \sum_{\text{classes of }(A,c)} (\text{class weight})^2 .
```

**Every overlap root is exceptional just above ½ (PROVED, paper).** At θ = ½ the diagonal alone gives F_L = 1, and one merged pair adds 2·3^L p_u p_v > 0. So Q_n → ∞ on (½, ½ + ε) at every overlap root (overlap_locus §2).

These points are Haar-null and do not contradict Lemma D. They are the generic-g analogue of the exact resonance at −1. The −1 barrier is itself an exact overlap root, for example (1,3)~(3,1) (overlap_locus §6).

### Root counts (e291)

Primitive pairs with letters ≤ 6, roots in g ≡ 2 mod 3, lifted mod 3^60, barrier roots dropped (overlap_locus §2):

| word length | L ≤ 3 | L ≤ 4 | L ≤ 5 |
|---|---|---|---|
| distinct roots | 31 | 1309 | 48005 |

No degenerate (multiple) roots occur. For letters ≤ 6 this is a theorem: each pair has at most one root in the class, and it is simple; a root exists only when m = |u₁ − v₁| is even (PROVED paper, by the reviewer) (overlap_locus §2).

Distribution of the certified θ_c^(4) over all 48005 roots (CORRECTED after review) (overlap_locus §2):

| θ_c^(4) above | 0.5 | 0.5001 | 0.501 | 0.505 | 0.51 | 0.52 |
|---|---|---|---|---|---|---|
| roots | 843 | 171 | 23 | 5 | 1 (E1) | 0 |

Roots of a fixed length accumulate: a length-3 family has roots converging to the root of g² + g − 3 (overlap_locus §6).

### The strongest roots

| Root | Polynomial / pair | Shell | Certified θ_c^(L) (L = 4 → 7) | Numerical θ_c (depth 16) | Lean |
|---|---|---|---|---|---|
| **E1** = (−1+√−11)/2 | g² + g + 3; (1,2,2)~(3,1,1) | 1 | 0.51989 → 0.53442 | ≈ 0.564 | exceptional on (½, 511/1000] |
| **D2** | x³ + x² + 3; (1,3,2)~(3,2,1) | 1 | 0.50634 → 0.51512 | ≈ 0.542 | exceptional on (½, 0.501] |
| **R1b** | (1,2,1,2)~(3,1,1,1) | 1 | 0.50656 → 0.51576 | ≈ 0.532 | — |
| 1009181960 | (1,1,2,2)~(3,1,1,1) | 2 | 0.50656 → 0.51537 | ≈ 0.530 | — |
| 911060057 | (1,2,1,1,2)~(3,1,1,1,1) | see source | θ_c^(7) ≥ 0.50805 | ≈ 0.521 | — |
| D4 | (1,4,1)~(3,1,2) | 1 | 0.50506 (L = 4) | ≈ 0.515 | — |
| R5 | (1,1,4)~(3,2,1) | 1 | 0.50451 (L = 4) | ≈ 0.512 | — |

Sources: overlap_locus §2 (certified columns); overlap_locus "Numerical θ_c" section (e336); overlap_locus §1, §1b (Lean).

Labels for this table:
- Certified θ_c^(L): VERIFIED (independent reviewer F_L code) (overlap_locus §2). For E1 these window values are computer-assisted, not LEAN (overlap_locus §1b).
- D2's θ_c^(7) ≥ 0.51512 is a computer-assisted certificate: exact classes in Q(α), with an independent Sturm count (overlap_locus §1).
- Numerical θ_c: INFERENCE, depth 16 (overlap_locus, numerical θ_c section). E1's value is 0.563–0.565 by Aitken on λ₁₇ (LOG 2026-12-21).
- The certificates stop short of the true θ_c. Their ranking is not a reliable guide: D2 > R1b numerically, against the L = 7 certificate order (INFERENCE) (overlap_locus, numerical θ_c section). The certified F_L for E1 may saturate near 0.546 (LOG 2026-12-21).

### The Lean results

| Theorem | Statement | Range of θ | Source |
|---|---|---|---|
| `BetOverlap.D2_exceptional` | ∃ z ∈ Z₃, z³ + z² + 3 = 0, ‖z − 2‖ < 1, Q_n(z) → ∞ | (½, 501/1000] | overlap_locus §1 |
| `BetOverlap.E1_exceptional` | ∃ z ∈ Z₃, z² + z + 3 = 0, ‖z − 2‖ < 1, Q_n(z) → ∞ | (½, 101/200] | overlap_locus §1b |
| `BetOverlapFam.E1_exceptional_fam` | same, via the shifted family (1+j, 2, c+1) ~ (3+j, 1, c), j < 6, c < 9, and three interval certificates | (½, 511/1000] | overlap_locus §1b; LOG 2026-12-22 |

- All three are LEAN: replay passed, standard axioms, no sorry. Prior-art grep: none (overlap_locus §1, §1b; LOG 2026-12-22).
- Audits: e292 (D2), e300 (E1), e339 (family); fresh-agent statement attacks HOLD (overlap_locus §1, §1b).
- The family method's limit is 0.51197 for E1 (overlap_locus §1b). D2 gains almost nothing from it (limit 0.503) (LOG 2026-12-22).
- Novelty is narrow. D2 adds a shell-1 point, an exact coincidence rather than a resonance (overlap_locus §1).

### Persistent branches are overlap roots

**Identification (VERIFIED by congruence, e336).** The heaviest residues of the layer analysis are 3-adic branches with Φ → about ¼ and lifts (¼, −⅛, −⅛). Branch A is E1, matching mod 3^17; branches B and C are D2 and R1b (l2_geometry §7.8h; LOG 2026-12-21). Along E1, λ₁₆ = 1.1298 at θ = ½ (overlap_locus, numerical θ_c section).

**The late-sum statistic (VERIFIED at K = 12, INFERENCE beyond).** At θ = 0.51 the late sum Σ_{k=7}^{11} log λ_k ≥ 0 selects 78 residues mod 3^12. Almost all are close neighbours of overlap roots, ranked by certified θ_c (overlap_locus §3, reviewer's correction). The earlier cumulative "bad tree" was dominated by early-level noise (overlap_locus §3).

**Excess is flat at roots (VERIFIED, e295, K = 18).** At strong overlap roots λ_k converges to a supercritical rate. At g = 2 and at the half-spin point B the excess decays instead (overlap_locus §5b).

**Regrowth around roots (§7.8o, e345): mostly a restatement.** The review found no bug but called the reading an overreach (l2_geometry §7.8o):
- E_1 = ½ is a tautology, since the three lifts sum to 0. G_1 → 0 is the sibling death of §7.8h. "Old cohorts at 3γ" is the null.
- The root-class prediction "→ ≤ γ ≈ 0.37" is **WITHDRAWN**. The young-cohort y-excess does not deplete, and E1's class shows a parity sawtooth (0.358 … 0.394, 0.379).
- The k = 13 half-window maximum 0.3821 is a generic class (65 mod 3^4), not E1's class (CORRECTION).
- Kept (VERIFIED, small): a stable root-ball excess, E_5 ≈ 0.34–0.38 in branch units. CONJ: the root-ball class ratio stays near 0.38–0.39 (E1's class).

**Overlap roots do not organise the open cosets (VERIFIED, e354).** At θ = 0.5002–0.50005, depth ≤ 9, the open cosets are organised by distance to −1. Their agreement with the 72 live overlap roots is no better than for random cosets (LOG 2026-12-22).

### CONJ OL

**CONJ OL (overlap_locus §6).** Index overlap pairs by total A. For θ ∈ (½, 1), the set B_θ = {sup_n Q_n = ∞} lies in the set of g that are super-exponentially well approximated by overlap roots r_A of total A:

```latex
B_\theta \subseteq \{-1\} \cup \bigl\{ g : v_3(g - r_A) \ge \omega(A) \text{ for infinitely many } A \bigr\},
\qquad \omega(A)/A \to \infty .
```

- OL ⇒ dim B_θ = 0 ⇒ Lemma D. It is strictly stronger than Lemma D, so it is not a route to Lemma D by itself (overlap_locus §6).
- With `BetHeight.root_sep_eq` (LEAN), OL would give θ_c(2) = ½. This is conditional on OL and is not a result about Q_n(2) (overlap_locus §7).
- A centred, non-additive interaction bound between bumps of distinct roots is needed. That is the LE wall again in root coordinates (overlap_locus §14, with its correction).

---

## 7.9 The −1 coset as the exact-resonance limit

At g = −1 every phase is resonant, and every pair whose partial-sum parities agree on the first s letters collides mod 3^s, s = v₃(g+1) (torsion lemma, `BetTorsion.torsion_collide`). CORRECTION: overlap_locus §6 said "every pair with equal total has equal centre", which is false: (1,2) and (2,1) have centres 5, 7 mod 9 at g ≡ −1 (book review 2026-12-25). The torsion lemma gives Q_n = (3ρ₀)^n for n ≤ s on shell s (PROVED) (outline §5b). The −1 coset is the case where W_D cannot be beaten pointwise: tied excursions vanish identically (outline §5d, Lemma T).

What chapter 6 establishes, in one line each:
- The −1 threshold is two-sided in (0.50024, 0.50025) on θ ≤ 0.9 (PROVED, computer-assisted, given the −1 chain formula) (outline §5b, 2026-12-25 update).
- This rules out only finite, uniform-depth coset certificates. One never-closing coset of measure about 3^{−r} does not block Lemma D′ (outline §5b, scope CORRECTION).
- So on (½, θ_c] any a.e. theorem must come from the per-shell form, not from a uniform closing depth (INFERENCE) (outline §5b, "Consequences").

---

## 7.10 What a proof would need

The pieces below come from the sources. None is claimed; each is a requirement.

1. **A joint bound on class and charge (W_D).** Bound the weight of charged pairs with v(Δ″) ≥ 1 + j by a fraction of the weight without that condition, accounting for shared coset digits. The factored Lemma C argument fails here (outline §5d, hostile review).
2. **A genuine renewal for N₂.** Entry flux into N₂ times the cost of staying there must give loop gain < 1. Excursion summability lives there (outline §5d, hostile review).
3. **Averaged transversality of excursion sums.** The shell-averaged weight of tied returns at depth r must be o(A₂^{−r}) relative to its −1 value (INFERENCE) (outline §5d). Each fixed excursion vanishes on average by Strassmann; the open part is summability (outline §5d update 2).
4. **Use of the average over g.** No history-uniform letter bound can work near ½ (e255). No coset-uniform bound can reach ½ (barrier) (outline §5d; outline §5b).
5. **A certificate that counts 3-adic near-coincidences globally.** At −1 a potential that is a function of the depth alone is ruled out (PROVED obstruction). Its natural generalisation is an equidistribution statement (outline §5b, "Structure of the −1 chain"; ideas I42).
6. **Uniformity in θ.** The window certificates exist only on a grid of θ. A proof for all θ > ½ needs monotonicity of the bound in θ, or a grid with a Lipschitz bound (outline §5d, Lemma T).

Equivalent reformulations exist but are not bypasses. LE is likely a layer-normalized cousin of Lemma D (CLAUDE.md summary; l2_geometry §6.3). The per-shell moment hierarchy restates Lemma D (ideas I30; l2_geometry §8.7).

---

## 7.11 Status at a glance

| Item | Label | Source |
|---|---|---|
| Theorem A_r per coset | PROVED (paper, given DQ_r) | outline §5b |
| Reduction Lemma D′ ⇒ a.e. | PROVED (given A_r) | outline §5b |
| Lemma D, Lemma D′, per-shell form | **CONJ** | outline §5b; l2_geometry §8.1 |
| Lemma G (good class, ρ₀ per coset) | DRAFT, checked; VERIFIED e253 | outline §5d |
| Lemma G_j (delayed classes, shell average) | DRAFT, checked | outline §5d |
| Reduction under G_j | PROVED (given G_j) | outline §5d |
| N₂-avoiding window bound | VERIFIED (float, proved tail) | outline §5d |
| Lemma C, Lemma R → T | refuted (FATAL) | outline §5d |
| CONJ S1 | CONJ; VERIFIED r ≤ 7 | outline §5d |
| Every overlap root has θ_c > ½ | PROVED (paper) | overlap_locus §2 |
| Q_n → ∞ at D2 on (½, 0.501] and at E1 on (½, 0.511] | LEAN | overlap_locus §1, §1b |
| Numerical θ_c(E1) ≈ 0.564 | INFERENCE (depth 16) | overlap_locus, numerical θ_c section |
| CONJ OL | CONJ; strictly stronger than Lemma D | overlap_locus §6 |
| Named gap | **W_D** | outline §5d |

**Source notes.**
- The name "Lemma D" covers two statements. The outline uses it for the coset-average decay E_B f_r → 0 (outline §5b). The project summary and l2_geometry use it for a.e. boundedness and its per-shell form (CLAUDE.md; l2_geometry §8.1). The per-shell form is a sufficient condition for a.e. boundedness, by monotone convergence (l2_geometry §8.1).
- The bound θ > 0.51365 is labelled "PROVED (paper)" for the energy of ν in LOG 2026-12-22 (e358). It is called the "elementary mean bound" in the project summary. The outline places the same one-step constant under a section labelled "INFERENCE, partly DRAFT" (outline §5b). See source.
