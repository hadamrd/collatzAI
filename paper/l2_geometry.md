# L² geometry of μ_g: Poisson-kernel identity and the random-phase model (2026-12-21)

Prompted by the user: "maybe L2 could give us some sort of scalar product and a geometry".
Scripts: experiments/e260_poisson_identity.py and experiments/e261_coupling.py, all runs capped at 10 % CPU.

## 1. Identity (PROVED, paper; VERIFIED to machine precision)

Setting:
- Y = g^{−a}(1+3Y′), with letters P(a) = (1−θ)θ^{a−1}.
- Write W = 1+3Y ∈ 1+3Z₃ (multiplicative coordinates).
- Branches a and b differ by multiplication by g^{b−a}. They are disjoint unless b−a is even.
- K(2c) := Σ_a P_a P_{a+2|c|} = (1−θ)/(1+θ)·θ^{2|c|}.
- κ = law of the discrete log (base 4) of 1+3Y′ mod 3^n, a measure on Z/N with N = 3^{n−1}.
- ℓ = log₄(g²) mod N.

Then:

  **Q_n(g) = Σ_{ξ mod N} W_θ(e(ξℓ/N)) · |κ̂(ξ)|²**, with **W_θ(z) = A₂ · (1−θ⁴)/|1−θ²z|²**

Here W_θ is A₂ times the Poisson kernel of radius θ², A₂ = 3(1−θ)/(1+θ), and Σ_ξ|κ̂(ξ)|² = Q_{n−1}.

Proof: expand Q_n = Σ_{a,b} P_aP_b⟨φ_aν, φ_bν⟩. The cross term is the lag-(b−a)/2·ℓ autocorrelation of κ. Then apply Plancherel and sum the geometric series over c ∈ Z.

Check (e260): |error| ≤ 2e−14.
- Cases: g = 2, 8, 26, 531440 (shells 1, 2, 3, 12) and g = 5, at θ = ½ and 0.6, n ≤ 8.
- Wrong variant (radius θ instead of θ²) fails: 5.95 vs 4.93.
- Cross-check: Q_n(2) increments at ½ are 0.466, matching Pratiher's c_k ≈ 0.47k.

Prior art inside the repo: this generalizes the g = 2 ladder identity (`ladder_sq`, phase_diagram §1c) and item 110 (the lag-j autocorrelation on ⟨4⟩) to all g. It also sums every lag into one closed form. External prior-art grep not yet done; it is not a Lean target yet.

## 2. What the geometry explains (PROVED readings of the identity)

- **Haar mean of W_θ equals A₂.** It is < 1 iff θ > ½. That is the diagonal of the Gram matrix.
- **W_θ(1) = 3ρ₀ = 3(1+θ²)/(1+θ)²**, which is 5/3 at ½. This is Lemma G's constant times 3.
- **Barrier at g = −1.** Here ℓ = 0, so every phase is trivial and Q_n = 3ρ₀·Q_{n−1} exactly. This is (5/3)^n growth at ½, VERIFIED at g = 3¹²−1.
- **Shell s.** v₃(ℓ) = s−1, so frequencies of order ≤ 3^{s−1} are resonant. The first s−1 levels grow by 5/3 (VERIFIED for s = 2, 3, 12).
- **Where the difficulty sits.** All of it is in how the spectral measure of κ_g places its mass against the archimedean position of the phases ξℓ(g)/N.

## 3. Random-phase model (PROVED algebra; VERIFIED against exact shell-1 means)

Replace ℓ by an independent uniform unit. Two facts make the recursion close:
- Mass at frequency order exactly k equals Q_k − Q_{k−1} (subgroup means).
- Let M̄_k be the mean of W_θ over primitive 3^k-th roots of unity: M̄_k = (3m_k − m_{k−1})/2, m_k = A₂(1+r^{3^k})/(1−r^{3^k}), r = θ².

The recursion is then δ_{n+1} = M̄_n·δ_n, with δ_n = D_n − D_{n−1}, δ₁ = 3ρ₀ − 1 and M̄_k → A₂ superexponentially.

**So the model's Q is bounded iff θ > ½: it has the sharp threshold.**

At θ = ½ it gives linear growth with slope (2/3)·Π M̄_k = **0.468636**:
- D₈ = 4.955 vs Q₈(2) = 4.932;
- D₁₆ = 8.704 vs Pratiher's c₁₆ = 8.684948.

Exact shell-1 averages (all g mod 3^n, e261 exhaustive):

| θ | n | E_shell1 Q_n | model D_n | gap |
|---|---|---|---|---|
| ½ | 5 / 6 / 7 | 3.5513 / 4.0214 / 4.4914 | 3.5488 / 4.0174 / 4.4860 | +0.0025 / +0.0040 / +0.0054 |
| 0.6 | 5 / 6 / 7 | 2.2860 / 2.3653 / 2.4248 | 2.2833 / 2.3616 / 2.4203 | +0.0027 / +0.0037 / +0.0045 |

At 0.6 the gap increments (0.0010, 0.0008) are shrinking.

## 4. The coupling, which is the obstruction (VERIFIED data; INFERENCE reading)

Define coupling_n(g) := ⟨W⟩_actual − ⟨W⟩_decoupled, the spectral average with the true ℓ(g) minus the uniform-phase average.

Data:
- The mean over shell 1 is ≈ 0: |mean| ≤ 0.001 for n = 5..7 and θ = ½, 0.51, 0.6.
- Per g it ranges over roughly −0.03..+0.08.
- **Correlation with Q_{n−1}(g) is 0.97–1.00.**

Reading (INFERENCE): positive feedback. Cosets that already have large Q get positive coupling. The exact mean gap above is that covariance.

Lemma D, the sharp a.e. statement, is equivalent to the feedback not winning on a set of positive measure. The top cosets form nested chains (68 → 311 → 1769) whose coupling grows: 0.044 → 0.050 → 0.055 at θ = 0.6. No small rational or simple algebraic point matches. Open question: is this a second barrier point, or only extreme-value growth of a maximum over 3^n cosets?

## 5. Status and next step

- Identity: PROVED (paper) + VERIFIED. Lean candidate: finite Plancherel plus a geometric series. Grep El Jaouhari and Pratiher first.
- Random-phase closed form: PROVED for the model. Its agreement with the true shell mean is VERIFIED to n = 7 (within 0.15 %).
- Next: bound the covariance term.
  - Coupling at order k is Σ_{c≠0} A₂ r^{|c|}·[autocorrelation of κ at lag cℓ, order-k part, minus its unit-average].
  - The c = ±1 term dominates, since r = ¼ at ½.
  - Target: E_shell[coupling_k · Q] ≤ C·λ^k with λ < 1 for θ > ½. That would give the sharp averaged threshold, improving Theorem A from θ* = 0.504 to ½.
  - Note: this is a mean statement, not yet a.e.
  - Caveat: deep shells need the shell-s version of the model. The model's shell-s contribution ~ (5/9)^s converges. Whether the true deep-shell coupling stays controlled for θ slightly above ½ is exactly the barrier question (§4.1 of the note), so the sharp averaged threshold is not claimed.
