# The critical line θ = ½: linear growth of Q_n and its slope (course Chapter I, open problem 7)

Draft, 2027-01-02. Open problem 7 of `tangent_pairs_course.md`: "For a.e. h, does Q_n(h) grow linearly in n?
(Numerically the increments look constant, ≈ 0.47.)" Script `experiments/e541_critical_line.py`; data
`experiments/data/e541_exhaust_th0.5_K12.txt`, `e541_analyze_th0.5_K12.txt`, `e541_sample_th0.5_K16.txt`.
Labels as in `QUEUE.md`. Nothing here is LEAN. This note does not touch the Collatz conjecture.

Notation (g-side, as in CLAUDE.md; the course writes h = 1/g): g ≡ 2 mod 3, shell s = v₃(g+1), θ = ½ unless said
otherwise, δ_n(g) = Q_n(g) − Q_{n−1}(g), λ_k = δ_{k+1}/δ_k (product law, l2_geometry §6.1), r = θ², A₂ = 3(1−θ)/(1+θ)
(= 1 at ½), W(1) = 3(1+θ²)/(1+θ)² (= 5/3 at ½).

**Prior-art grep** (ROADMAP, phase_diagram, LOG, l2_geometry, sigma_status, half_ae_lq):
- the model slope 0.468636 is in l2_geometry §3 (numerically; no closed form); the shell-s model and its
  exactness through level s+2 are in §8.3–8.4 (n ≤ 7);
- σ(2) ≈ 0.475 ± 0.002 for g = 2 (sigma_status; Pratiher's Conj 5.7 c_k ≈ 0.47k; El Jaouhari's Lean repo proves
  linear growth at g = 2 via Tao's mixing; our dichotomy gives c_k ≥ ck − C given Tao);
- 400 random shell-1 g: mean δ_n ≈ 0.473 at n ≤ 11 (LOG 2026-12-22, half_ae_lq §1; sampled, not exact);
- the first-moment criterion for θ > ½ (l2_geometry §6.3); nothing stated at θ = ½.
- New here: the closed form of the model slope and its lag decomposition; Haar-exact per-shell means to n = 12; the
  distribution of δ_n(g) across g; the conditional a.e.-linear-growth statement at θ = ½ (§3).

---

## 0. Answers in short

1. **Model (PROVED for the model, exact-rational checks).** The shell-1 random-phase model has δ_n → c₁ with

   **c₁ = ½ · Π_{j≥0} (1 − 16^{−3^j}) = 0.46863555907521170507…**

   The shell-s model slope is c_s = (5/3)^{s−1}c₁ and the Haar mean over g ≡ 2 mod 3 has model slope
   (3/2)c₁ = 0.70295333861… (§1).
2. **Exact shell means (VERIFIED, exhaustive over all g mod 3¹², Haar-exact up to float64 rounding).** The mean
   increment converges in every settled shell, to a value slightly *above* the model:

   | shell s | E_s δ_n, n = 9 / 10 / 11 / 12 | model c_s | ratio |
   |---|---|---|---|
   | 1 | 0.470047 / 0.470046 / 0.470046 / 0.470046 | 0.468636 | 1.00301 |
   | 2 | 0.782594 / 0.782581 / 0.782585 / 0.782586 | 0.781059 | 1.00195 |
   | 3 | 1.310021 / 1.310065 / 1.310050 / 1.310044 | 1.301765 | 1.00636 |
   | 4 | 2.193330 / 2.191765 / 2.191735 / 2.191697 | 2.169609 | 1.01018 |
   | 5 | 3.642805 / 3.655550 / 3.666569 / 3.664723 | 3.616015 | ≥ 1.0135 (unsettled) |

   The global Haar mean increment is 0.706130 at n = 12 (model 0.702911 at n = 12, limit 0.702953), still creeping up
   through the deep shells.
3. **Per g (VERIFIED, numerically consistent for n ≤ 16; see the §5 CORRECTION): linear growth with a g-dependent slope.** δ_n(g) settles per g (in shell 1,
   E|δ_n − δ_{n−1}| = 4.19e−4 at n = 12 exhaustively and 4.7e−5 at n = 16 on 207 samples, falling ×0.58–0.60 per
   level), but to a limit σ(g) that depends on g. It is
   neither a universal constant nor slowly growing for typical g. Shell 1 at n = 12: sd 0.0822 (stable since n ≈ 7),
   quantiles 1/10/50/90/99 % = 0.366 / 0.384 / 0.450 / 0.585 / 0.688, min 0.359, max 1.41 (the max grows: exceptional
   branches such as E1). σ is a low-digit function of g: g mod 27 explains 53 % of the variance of δ₁₂, g mod 3⁶
   97 %, g mod 3⁹ 99.8 %. g = 2 (σ ≈ 0.4747) sits at the 57th percentile: it is a typical slope.
4. **Theory.** At A₂ = 1 the ties carry exactly Q_{n−1}, so δ_n = U_n is pure untied mass. Its model value splits
   by lag class (§2): Haar baseline W(1) − A₂ = 2/3, minus 40/189 from the layer-1 (mod 3) structure at lags 3 ∤ c,
   plus 0.0136 from lags 3 ‖ c, plus 7e−6 beyond. Conditional on LE at θ = ½, a.e. g has Q_n(g) = σ(g)n + C(g) + o(1)
   with 0 < σ(g) < ∞ (PROVED (paper), §3). Mean convergence E_s δ_n → c_s^true is equivalent to Σ_k c_k converging
   (exact identity, §4); a sufficient L² condition holds numerically (geometric decay 0.60/level, n ≤ 12). Mean
   convergence remains **CONJ**; it is VERIFIED to n = 12.

---

## 1. The random-phase model at θ = ½ in closed form (PROVED, paper; exact-rational checks in e541 `check`)

The model (l2_geometry §3, §8.4): δ₁ = W(1) − 1, δ_{k+1} = M̄^{(s)}_k δ_k, with M̄^{(s)}_k = W(1) for k < s and
M̄_{k−s+1} for k ≥ s. Here M̄_j = (3m_j − m_{j−1})/2 is the mean of W_θ over the primitive 3^j-th roots of unity, and
m_j = A₂(1 + r^{3^j})/(1 − r^{3^j}).

**Proposition 1.1.** Put y_j = r^{3^{j−1}}. Then
- M̄_j = A₂ (1 − y_j²)/(1 + y_j + y_j²);
- Π_{j=1}^{J} M̄_j = A₂^J · (1 − r) · Π_{j=1}^{J} (1 − r^{2·3^{j−1}}) / (1 − r^{3^J});
- for n ≥ s, δ_n^{(s)} = (W(1) − 1) W(1)^{s−1} Π_{j=1}^{n−s} M̄_j.

*Proof.* With y = y_j, m_j = A₂(1+y³)/(1−y³) and m_{j−1} = A₂(1+y)/(1−y). The numerator of 3m_j − m_{j−1} over the
common denominator (1−y)(1−y³) is 3(1+y³)(1−y) − (1+y)(1−y³) = 2 − 4y + 4y³ − 2y⁴ = 2(1−y)³(1+y). Dividing,
M̄_j = A₂(1−y)²(1+y)/(1−y³) = A₂(1−y)(1+y)/(1+y+y²). Since y_j³ = y_{j+1}, write
(1−y_j)²(1+y_j)/(1−y_j³) = (1−y_j²)·(1−y_j)/(1−y_{j+1}); the second factor telescopes to (1−y₁)/(1−y_{J+1}), and
y₁ = r. The last item is the recursion. ∎

**Corollary 1.2 (θ = ½).** A₂ = 1, r = ¼, r² = 1/16, W(1) = 5/3, so
- c₁ = lim δ_n^{(1)} = (2/3)(3/4) Π_{j≥0}(1 − 16^{−3^j}) = ½ Π_{j≥0}(1 − 16^{−3^j}) = 0.468635559075211705071239975950…;
- c_s = (5/3)^{s−1} c₁ (the first s levels are −1-like: ratio 5/3);
- the Haar mean over g ≡ 2 mod 3 (shell weights (2/3)3^{−(s−1)}) has model slope (2/3)c₁ Σ_s (5/9)^{s−1} = (3/2)c₁
  = 0.702953338612817… (dominated convergence; the class s ≥ n contributes (2/3)(5/9)^{n−1} → 0).
- Exact first values, shell 1: δ = 2/3, 10/21, 650/1387, 10734837750/22906579627; E_{shell 1} Q₃ = 25355/9709.
- For θ > ½ the same formula gives δ_n^{(s)} ≍ A₂^n → 0 and for θ < ½ exponential growth: the model's sharp
  threshold ½ (l2_geometry §3) is visible in the factor A₂^{n−s}.

**Checks (e541 `check`, all passed).**
- The closed form equals the defining recursion exactly (Fractions) for θ ∈ {½, 3/5, ⅓}, s ∈ {1, 2, 3}, n ≤ 7.
- Exact rational Q_n(g) for all 81 g ≡ 2 mod 3 mod 3⁵ (letter law folded with period 2·3^{n−1}): the float
  recursion agrees to 1.2e−14; the wrong variant (conjugate multiplier) is off by 0.46.
- Per shell, the model equals the exact shell mean **exactly** for n ≤ s+2 (shells 1, 2, 3; n ≤ 5) and differs at
  n = s+3 (shell 1: +1.08e−3 at n = 4; shell 2: +2.78e−3 at n = 5). This re-verifies l2_geometry §8.3 ("c_k = 0 for
  k ≤ s+1") in exact arithmetic.
- Wrong variant: M̄_j replaced by m_j (mean over all 3^j-th roots) fails the exact check at every n ≥ s+1.
- Controls: g = −1 (g = 3¹² − 1) gives δ_n = (2/3)(5/3)^{n−1} to 9.5e−15 (n ≤ 12). θ = 0.6 (exhaustive mod 3⁹,
  shell 1): E δ_n ratios 0.7572, 0.7526, 0.7496, 0.7499, 0.7501, 0.7500 → A₂ = 0.75, geometric decay as required.
  The exceptional point E1 (root of x² + x + 3, ≡ 2 mod 9) has δ-ratios 1.124 → 1.1296 (n ≤ 16): exponential.
- Independent cross-checks: the global Haar means E Q_k (k ≤ 12) agree with the e267 GPU run (data/e267_K13.txt,
  a different code path) to all 5 printed decimals; E_{shell 1} Q₇ = 4.491426 matches l2_geometry §3 (4.4914);
  Q₁₆(2) = 8.684947 matches Pratiher's c₁₆ = 8.684948.
- Outputs: data/e541_check.txt, data/e541_exhaust_th0.5_K12.txt (3709 s, one core), data/e541_analyze_th0.5_K12.txt,
  data/e541_exhaust_th0.6_K9.txt, data/e541_sample_th0.5_K16.txt.

## 2. Where the constant comes from: the untied mass and its lag classes (PROVED, paper; model terms exact)

**Ties.** Q_n = A₂Q_{n−1} + U_n (course Prop 3.2), U_n = untied collisions (a₁ ≠ a′₁). At θ = ½, A₂ = 1, so
**δ_n = U_n exactly**: the diagonal carries the previous level forward and contributes nothing to the increment.
The slope is entirely off-diagonal.

**Lag expansion.** Write W_θ(z) = A₂ Σ_{c∈ℤ} r^{|c|} z^c. The c = 0 term of the Poisson identity (LEAN,
`BetPoisson.QgInf_poisson`) is the tie term A₂Q_{n−1}, so

  U_n(g) = A₂ Σ_{c≠0} r^{|c|} R_{n−1}(c; g),  R_{n−1}(c; g) = Σ_ξ e(cξℓ/N)|κ̂(ξ)|²,

the lag-cℓ autocorrelation of κ (pairs whose first letters differ by 2c). In the model (ℓ an independent unit),
a frequency of exact order 3^k contributes its layer mass δ_k times the Ramanujan ratio c_{3^k}(c)/φ(3^k), which is
1 if k ≤ v₃(c), −½ if k = v₃(c)+1 and 0 otherwise. So, with v = v₃(c),

  E R(c) = 1 + Σ_{k≤v} δ_k − ½ δ_{v+1},

and at θ = ½, with w_v = 2[f(3^v) − f(3^{v+1})], f(m) = 4^{−m}/(1 − 4^{−m}):

| lag class | weight w_v | E R(c) | contribution to c₁ |
|---|---|---|---|
| Haar baseline (R ≡ 1, all c ≠ 0) | W(1) − A₂ = 2/3 | 1 | 0.666667 |
| v = 0 (3 ∤ c) | 40/63 | 1 − δ₁/2 = 2/3 | 80/189 = 0.423280 (i.e. baseline − 40/189) |
| v = 1 | 0.0317384 | 1 + δ₁ − δ₂/2 = 10/7 | 0.045341 |
| v = 2 | 7.6e−6 | ≈ 1.9 | 1.46e−5 |
| total of the v rows (the baseline row is their R ≡ 1 part) | | | 0.468636 = c₁ |

(Checked exactly in Fractions: the lag expansion, with δ_n = U_n − (1−A₂)Q_{n−1}, reproduces the model recursion for
n = 2..6 at θ = ½ and θ = 3/5.)

**Reading (INFERENCE, an interpretation of PROVED identities).** If the tail law κ were uniform, untied pairs would
collide at the Haar rate W(1) − A₂ = 2/3, the same 2/3 as δ₁ and as the −1 barrier increment. The constant c₁ is
this baseline corrected by the layer tower: the mod-3 structure of κ (layer 1, mass δ₁ = 2/3) *repels* the lags
3 ∤ c (Ramanujan weight −½, cost 40/189), and the lags divisible by 3 are resonant with lower layers and gain back
0.0136. So, in the model, c = "diagonal 0 + off-diagonal 2/3 − 40/189 + resonant 0.0136 + …", computable to any
precision. In the true system the same expansion holds with R(c; g) in place of E R(c). The 0.3 % excess of the
true shell-1 slope over c₁ is the covariance of R with the past mass (l2_geometry §4, §8.2). **CORRECTION (review, same day):** wrong. Splitting c_k = Cov_s(δ_k, λ_k) + E_sδ_k·(E_sλ_k − M̄_k), exhaustively mod 3¹² in shell 1, the mean-bias term dominates at every k ≤ 10 (k = 3: E λ − M̄ = +2.59e−3 against Cov = −1.38e−4; k = 4: +8.3e−4 against +1.1e−5). The excess is mainly an unweighted first-moment bias E_s λ_k > M̄_k (from the 3 | c lags), with a smaller feedback correction of changing sign.

## 3. A.e. linear growth, conditional on LE at θ = ½ (PROVED, paper)

**Proposition 3.1.** Fix θ = ½ and a shell s. Suppose Σ_k E_s|λ_k − M̄^{(s)}_k| < ∞ (the summable form of CONJ LE,
restricted to shell s). Then for m-a.e. g in shell s:
- (a) δ_n(g) → σ(g) with 0 < σ(g) < ∞, hence Q_n(g)/n → σ(g);
- (b) if moreover Σ_k k·E_s|λ_k − M̄^{(s)}_k| < ∞ (true if E_s|λ_k − M̄_k| ≤ Cβ^k), then Q_n(g) − σ(g)·n → C(g), finite;
- (c) E_s σ ≤ liminf_n E_s δ_n (Fatou).

*Proof.* The Harnack band (l2_geometry §6.2) puts λ_k and M̄_k in [0.6, 5/3], so |log λ_k − log M̄_k| ≤ |λ_k − M̄_k|/0.6.
By monotone convergence, Σ_k |λ_k − M̄_k| < ∞ a.e. At θ = ½, |log M̄_j| ≤ 2y_j for j ≥ 2 (Prop 1.1), so Σ|log M̄^{(s)}_k|
< ∞ (finitely many factors W(1) = 5/3). Hence log δ_n = log δ₁ + Σ_{k<n} log λ_k converges to a finite limit: (a), and
Cesàro gives Q_n/n → σ. For (b), put T_n = Σ_{k≥n}|log λ_k|. Then |δ_n − σ| = σ|exp(−Σ_{k≥n} log λ_k) − 1| ≤ σe^{T₁}T_n.
Also Σ_n T_n = Σ_k k|log λ_k|, which is a.e. finite because Σ_k k E|log λ_k − log M̄_k| < ∞ and Σ_k k|log M̄_k| < ∞.
So Σ_n |δ_n − σ| < ∞, and Q_n − nσ = 1 + Σ_{k≤n}(δ_k − σ) converges. (c) is Fatou, since δ_n ≥ 0. ∎

- This is §6.3's argument read at A₂ = 1, where it gives linear growth instead of boundedness. The hypothesis is CONJ;
  its data at θ = ½ are geometric: E|λ_k − M̄_k| decays ≈ 0.58–0.59 per level to k = 14 (e267, l2_geometry §7.5, §7.8i,
  all g ≡ 2 mod 3). So open problem 7 has a **conditional yes**: LE ⇒ a.e. linear growth.
- It does **not** say that σ is universal, and it is not: §5.
- The exceptional points with exponential growth at ½ (E1, D2; the −1 neighbourhood for s levels) are consistent
  with it: LE is an a.e. statement, and E1's ball at depth k has mass 3^{−k}.

## 4. The per-shell mean slope (exact identity PROVED; convergence VERIFIED; CONJ in general)

**Identity.** With c_k := E_s δ_{k+1} − M̄^{(s)}_k E_s δ_k = E_s[δ_k(λ_k − M̄^{(s)}_k)] (l2_geometry §8.3),

  E_s δ_n = δ_n^{model,(s)} + Σ_{k=1}^{n−1} c_k Π_{k<j<n} M̄^{(s)}_j    (induction on n).

At θ = ½ the products are bounded above and below, so **E_s δ_n converges iff Σ_k c_k converges**, (**CORRECTION (review):** bounded products are not enough for the iff with a conditionally convergent Σ c_k; it holds by Abel summation because the products Π_{j>k} M̄_j are eventually monotone and converge) and then
c_s^true = c_s + Σ_k c_k Π_{j>k} M̄_j. Cauchy–Schwarz gives |c_k| ≤ ‖δ_k‖_{L²(s)} ‖λ_k − M̄_k‖_{L²(s)}, so
**Σ_k ‖δ_k‖₂‖λ_k − M̄_k‖₂ < ∞ ⇒ mean convergence** (PROVED, paper; elementary).

**Data (VERIFIED, exhaustive mod 3¹², e541 `analyze`), shell 1:**
- c_k/E δ_k for k = 3..11: +2.30e−3, +8.57e−4, −8.85e−5, −8.69e−5, +2.52e−5, +5.71e−6, −1.45e−6, +8.42e−7, +7.10e−8.
  Alternating and collapsing; Σ c_k is numerically settled at +1.410e−3 (= 0.470046 − 0.468636).
- ‖δ_k‖₂² = 0.22770 for k = 9..12 (stable from k ≈ 7), and the Cauchy–Schwarz bound is 3.14e−3, 1.88e−3, 1.14e−3,
  6.85e−4 at k = 8..11 (ratio ≈ 0.60/level, the LE rate). So the sufficient condition holds as far as computed.
- Uniform integrability diagnostic: the share of E δ_k carried by the top 0.1 % of residues is 0.0018, 0.0019,
  0.0020, 0.0020, 0.0020, 0.0020 (k = 7..12), the top 1 % share 0.0161. No visible mass escape, so the Fatou inequality
  of Prop 3.1(c) is plausibly an equality (INFERENCE).
- Shells 2, 3 behave the same way (c_k/Eδ_k ≤ 5e−6 in modulus at k = 11). Shells 4, 5 are still moving at n = 12.

**Deep shells (SPECULATION, pre-asymptotic; the four-term sequence itself is VERIFIED and reproduced across shells).** The first nonzero defects c_k/E δ_k, starting at k = s+2, follow a
common sequence in every shell s ≥ 2: +3.555e−3, +3.840e−3, +3.499e−3, +3.014e−3 (s − 1 terms in shell s: 1 in
shell 2, 2 in shell 3, 3 in shell 4, 4 in shell 5), then one negative correction and near-zero values. That is why the true/model
ratio of the slope *grows* with s (1.0020, 1.0064, 1.0102, ≥ 1.0135 for s = 2..5). A natural reading: a point of shell
s sees the resolved object near −1 (course Lectures 5 and 8) for about s levels after the first s, and at θ = ½ the
energy of the resolved measure ν grows by ≈ 1.000642 per level (LOG 2026-12-22, e357/e358/e363: the −1 renewal). If the common
sequence tends to 6.4e−4 rather than to 0 (not verified; four terms), the normalized slope c_s^true/((5/3)^{s−1}c₁)
grows geometrically in s with ratio ≈ 1.0006. That is still summable against the shell weights (5/9)^{s−1}, so the
Haar-global mean slope would be finite. It is ≈ 0.706 numerically and not yet settled.

## 5. The distribution of δ_n across g (VERIFIED)

**Exhaustive, n ≤ 12 (exact per residue, since δ_n depends on g mod 3^n only).**

| shell | n | sd δ_n | min | 1 % | 10 % | 50 % | 90 % | 99 % | max |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 6 | 0.0811 | 0.3646 | 0.3658 | 0.3846 | 0.4511 | 0.5823 | 0.6948 | 0.758 |
| 1 | 9 | 0.0821 | 0.3592 | 0.3658 | 0.3844 | 0.4502 | 0.5855 | 0.6875 | 1.034 |
| 1 | 12 | 0.0822 | 0.3589 | 0.3658 | 0.3844 | 0.4502 | 0.5847 | 0.6878 | 1.409 |
| 2 | 12 | 0.1106 | 0.6227 | 0.6367 | 0.6632 | 0.7620 | 0.9362 | 1.1210 | 1.602 |
| 3 | 12 | 0.1782 | 1.0598 | 1.0738 | 1.1175 | 1.2997 | 1.5389 | 1.9056 | 2.274 |

- The bulk quantiles are frozen from n ≈ 6; only the maximum moves. The maximum is carried by exceptional branches
  (E1 at n = 16 has δ = 2.29, ratio 1.13/level).
- Per-g settling: E|δ_n − δ_{n−1}| in shell 1 is 3.50e−3, 2.08e−3, 1.21e−3, 7.16e−4, 4.19e−4 (n = 8..12), and
  corr(δ₁₂, δ₈) = 0.998. The slope is fixed early and by low digits: R² of δ₁₂ on g mod 3^j is 0.0001, 0.526, 0.832,
  0.931, 0.972, 0.989, 0.996, 0.998 (j = 2..9); the unexplained share falls ≈ 0.4 per digit.
- Shell-1 class means by g mod 27: 0.389 (g ≡ 23) … 0.547 (g ≡ 11). Mean above median (skewed right).
- Normalized by (5/3)^{s−1}, the shell-2 and shell-3 slope distributions are *not* the shell-1 distribution (sd
  0.066 and 0.064 against 0.082): the −1-like first levels compress the spread.


## 5a. Depth-16 samples (VERIFIED; e541 `sample 0.5 16 300 541`, 1171 s; data/e541_sample_th0.5_K16.txt)

300 g uniform on g ≡ 2 mod 3 mod 3¹⁶ (207 in shell 1, 67 in shell 2, 17 in shell 3, 7 in shell 4).
- **Shell 1.** Mean δ₁₆ = 0.4645 ± 0.0054 (s.e.), consistent with the exact Haar mean 0.470046. Quantiles
  5/25/50/75/95 % = 0.376 / 0.399 / 0.448 / 0.520 / 0.602 at n = 16, the same as at n = 12 to 1e−3.
  Per g: mean |δ₁₆ − δ₁₅| = 4.7e−5 (max 5.8e−4), mean |δ₁₆ − δ₁₂| = 3.0e−4, corr(δ₁₆, δ₁₀) = 0.99984.
  E|λ_k − 1| = 4.3e−3, 2.6e−3, 1.2e−3, 8.3e−4, 4.8e−4, 2.4e−4, 1.9e−4, 9.6e−5 (k = 8..15): LE-type decay
  ≈ 0.6/level continues to k = 15 on this sample.
- **Shell 2.** Mean δ₁₆ = 0.788 ± 0.014 (exact 0.782586); sd 0.116; mean |δ₁₆ − δ₁₅| = 1.1e−4.
- **Shell 3.** Mean δ₁₆ = 1.302 ± 0.030 (exact 1.310044); sd 0.124.
- Reading (VERIFIED on the sample; a.e. statement is the CONJ of §3): for typical g the increments converge
  geometrically to a g-dependent slope σ(g); no sampled g shows slow growth of δ_n (the largest shell-1 value,
  0.803, is settled to 6e−4 over the last four levels). **CORRECTION (review):** mildly overstated. Settling is geometric in mean, not pathwise: 53 of 207 shell-1 samples have same-sign increments over n = 14..16 and 15 of those do not shrink (amplitudes ~1e−4). g = 2 is a slow-mode outlier (δ₁₂(2) = 0.46894 against σ(2) ≈ 0.4747; its n = 16 increment ≈ 5e−4 is above the sample's 99 % quantile). Read "linear growth per g" as numerically consistent for n ≤ 16.

## 6. What this does not give, and next steps

- No proof that E_s δ_n converges: it is equivalent to Σ c_k converging, which is a covariance (feedback) statement (**CORRECTION (review):** mainly a first-moment statement, see §2)
  of LE type. No proof of LE.
- No universal slope: σ(g) is a genuine function of g (VERIFIED). Whether σ is a.e. finite and positive is the
  conditional statement of §3. Whether E_s σ equals lim E_s δ_n (uniform integrability) is INFERENCE.
- g = 2 (Pratiher's c_k) is not addressed beyond noting it is a typical slope (57th percentile) with an unusually
  slow approach (δ_n(2) still rises ×1.0011/level at n = 16, l2_geometry §7.13).
- Next: (i) a Lean statement of Prop 1.1 (pure algebra over ℚ, a good small target) and of the mean identity of §4;
  (ii) test the deep-shell common sequence at s = 6..8 on a shell-restricted exhaustive run (cost 3^{2K−s}); (iii) try
  to bound |c_k| by the top-digit martingale (l2_geometry §6.4): |X_k| ≤ 2/63 gives only E_sδ_n ≤ C·1.032^n, useless
  as it stands.
- Fresh-agent adversarial review of §1–§4: **pending** (not done in this session).


---

**Review (2027-01-02, fresh referee, independent exact code: discrete logs mod 3⁸, all 2187 residues).** (1) model closed form, c₁ = 0.468635559075211705…: HOLDS (hand algebra 3(1+y³)(1−y) − (1+y)(1−y³) = 2(1−y)³(1+y); exact rationals δ = 2/3, 10/21, 650/1387, …). (2) lag decomposition: HOLDS (w₁ deviation exactly 8320/611667; note "−40/189" is relative to the v = 0 class baseline 40/63). (3) Prop 3.1: HOLDS WITH CAVEATS: at θ = ½, Σ|M̄_k − 1| < ∞ superexponentially, so the hypothesis is just Σ E_s|λ_k − 1| < ∞ and the "conditional yes" carries little content beyond it; uniform integrability is better argued from sup E δ² = 0.22770 (stable). (4) exact shell means: HOLDS (per-residue |ΔQ| ≤ 1.9e−13, n ≤ 8). (5) σ(g) g-dependent: HOLDS WITH CAVEATS (var δ₁₆ / var(δ₁₆ − δ₁₂) ≈ 1.6e4; caveats above; "σ is a low-digit function" is a statement about δ₁₂). (6) labels: "≈ 0.47 is the shell-1 mean, not universal" is fair. (7) covariance reading: FAILS, corrected above. Suggestion: E_s X_k, a no-feedback quantity, may be directly computable.
