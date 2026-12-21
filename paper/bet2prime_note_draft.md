# DRAFT — L² densities for a family of 3-adic Syracuse-type measures: an averaged threshold, a barrier, and partial results toward θ = ½

Status: internal draft (2026-12-21). Not for circulation. Labels: **LEAN** (Lean 4 + Mathlib, standard axioms, leanchecker replay, statement audit),
**PROVED** (paper proof, refereed internally), **DRAFT** (paper proof sketch, checked once), **VERIFIED** (computation, cross-checked), **CONJ**.
Sources: `bet2prime_outline.md` §§1–5d, `bet2prime_lean_plan.md`, Lean files in `experiments/lean/`.

## 1. Setting

For g ∈ Z₃ with g ≡ 2 (mod 3) and θ ∈ (0,1), let a₁, a₂, … be i.i.d. with P(a) = (1−θ)θ^{a−1} (a ≥ 1) and
  Y_g = Σ_{i≥0} 3^i g^{−(a₁+…+a_{i+1})} ∈ Z₃,   μ_{θ,g} = law of Y_g.
At g = 2, θ = ½ this is the 3-adic Syracuse random variable of Tao (2019, Remark 1.13). Put
  Q_n(g) = 3^n Σ_{x mod 3^n} P(Y_g ≡ x)²,
so sup_n Q_n(g) < ∞ iff μ_{θ,g} has an L² density with respect to Haar measure. Q_n is nondecreasing in n.

**Diagonal threshold (PROVED, elementary).** Q_{n+1} = A₂Q_n + R_n with R_n ≥ 0 and A₂(θ) = 3Σ_a P(a)² = 3(1−θ)/(1+θ).
A₂ > 1 for θ < ½, so Q_n → ∞ for every g; A₂(½) = 1 exactly (Σ 4^{−a} = 1/3). The L² question is therefore
interesting only for θ ≥ ½, and θ = ½ is critical.

**Prior art.** At g = 2, θ = ½, El Jaouhari (2026, Zenodo, with Lean) shows the density exists and lies in L^q exactly for q < 2.
We found no p-adic analogue of the a.e.-parameter theorems of Solomyak (1995), Peres–Solomyak, Shmerkin–Solomyak
(search limited; see `bet2prime_prior_art.md`). The method below is a 3-adic transplant of the L²/transversality method.

## 2. Main result: an averaged bound above θ* ≈ 0.50397

**Theorem A (LEAN at θ = 3/5, 101/200, 63/125; PROVED in general).** On the minus half g ≡ 2 (mod 3), for every θ with
ρ(θ) := 3σ + 9σ(H₋(θ) + H₊(θ)) < 1 (σ = (1−θ)/(1+θ); H± explicit rational functions of θ⁶, §5 of the outline),
the Haar average of Q_n(g) over g is bounded uniformly in n. Consequently μ_{θ,g} has an L² density for Haar-a.e. g on the minus half.
- ρ is strictly decreasing on (0,1) and crosses 1 exactly once, at θ* = 0.503973… (VERIFIED by exact Sturm sequences).
- Lean (`BetA10c.thmA_504`): avg_g Q_n ≤ 150000 at θ = 63/125 = 0.504, for the truncated and the untruncated letter laws, and the finite
  cylinder form of the a.e. step (Markov + monotonicity). Not in Lean: the Haar-measure packaging and "sup Q_n < ∞ ⇒ L² density".
- Key structural fact (LEAN for "⇒", `BetA10b.T3b_imp`; converse VERIFIED, e249): a pair of first letters (a, b) with second letters (u, v) produces a non-similarity collision exactly when
  a ≡ b (mod 6), u ≡ v (mod 2) and u − v ≡ (−1)^u (a−b)/6 (mod 3). This makes the off-diagonal weight explicit.

## 3. Depth-r refinement and what it reduces to

**Theorem A_r (PROVED).** For a depth-r coset B = {g ≡ g₀ mod 3^{r−1}} of the minus half,
  E_B Q_m ≤ A₂ E_B Q_{m−1} + f_r(B) E_B Q_{m−r} + c_B,
where f_r(B) = 3^r × (weight of "charged" block pairs on B). If A₂ + f_r(B) < 1 then a.e. g ∈ B has an L² density.
**Reduction (PROVED given A_r).** If for every θ > ½ the coset average of f_r tends to 0 on every fixed shell s = v₃(g+1)
("Lemma D", CONJ), then for a.e. g ≡ 2 (mod 3), μ_{θ,g} has an L² density **iff θ > ½**.

## 4. Partial results toward Lemma D

**4.1 Barrier at g = −1 (PROVED).** For θ ∈ (½, θ₃), θ₃ = 0.50014917…, the charged weight on the coset of −1 tends to infinity,
f_r(B_r(−1)) → ∞. So no bound uniform over cosets can reach ½: the a.e. statement must use the average over g. (Mechanism: at
g = −1, Y is a signed sum Σ3^iε_i, and exact integer coincidences between distinct letter sequences persist at every depth.)
A renewal computation places the critical value of the −1 coset at θ_c = 0.500242 (VERIFIED, not proved).

**4.2 Good pairs contract on every coset (Lemma G; DRAFT, internally checked).** Call a charged pair good if v₃(Δ″) = 1, where Δ is the
difference of the two block values as a function of z = log(−g). For every depth-(r−1) coset B′ (r ≥ 4),
  (1/3) Σ_{children B of B′} f_r^{good}(B) ≤ ρ₀ f_{r−1}^{good}(B′),  ρ₀ = (1+θ²)/(1+θ)²  (= 5/9 at θ = ½).
Mechanism: one new coset digit randomizes the derivative condition exactly (probability ⅓), and the new letters pass the value
condition with probability ≤ ρ₀. VERIFIED tight (ratio = ρ₀ attained; 0 violations in 39 parents at θ = ½ and 0.6).
Pairs with v₃(Δ″) = 1 + j ("class j") contract at ρ₀ on shell averages after a delay m ≥ max(2j+2, j+s+2) (Lemma G_j; DRAFT, checked).

**4.3 A uniform contraction away from near-ties (VERIFIED; computer-assisted, float with a proved tail).** Let D be the difference of the
running letter sums of the two words. For every g ≡ 2 (mod 3) and every history, pair continuations that never have D ≡ 0 (mod 18)
have charged weight growing by at most κ per level, with (two-level windows)
  κ ≤ 0.9401 (θ = ½), 0.9377 (0.501), 0.9162 (0.51), 0.7311 (0.6).
The window dynamic program was reproduced exactly by an independent rational enumeration. So the obstruction to Lemma D lives entirely
in pairs that visit D ≡ 0 (mod 18) — essentially re-merged ("tied") letter walks, consistent with the barrier mechanism of 4.1.

**4.4 Positive-measure results below θ\* (VERIFIED given Theorem A_r).** At θ = 0.501 (< θ\*), certified closing depths show that a set of
relative Haar measure 242/243 of the minus half has L² densities (float, rigorous letter-tail bound).

## 5. Numerics and the conjecture

**CONJ S1.** On the bulk shell s = 1, the coset average of f_r is ≍ c(θ)·3^{−r}: 3^r E f_r = 0.109, 0.119, 0.121, 0.116, 0.113 (θ = ½,
r = 3..7). This is the decay of a "random" two-dimensional image and leaves a large margin over what Lemma D needs.
Measured: re-merged pairs carry ≈ 1% of the bulk weight; all delay classes decay at ≈ ⅓ per level.

**What is missing (gap W_D).** Control of pairs whose derivative conditions are degenerate *jointly* with their charged conditions: the coset
digits that would randomize the class are the same digits that the charged conditions depend on. Equivalently, a renewal bound for entries
into and stays in the near-tied set {D ≡ 0 mod 18} with loop gain < 1. A fresh internal review (2026-12-21) refuted two attempted closures.

## 6. Relation to Collatz (honest scope)

The Collatz/Tao point is g = 2, θ = ½: a single parameter, at the critical value. Results "for a.e. g" say nothing about g = 2, and at
θ = ½ the L² density fails for g = 2 (El Jaouhari). This note maps the parameter family around the Collatz point; it proves nothing about
Collatz orbits.

## To do before any circulation
1. Exact-rational versions of the 4.3 and 4.4 certificates; θ-uniformity (grid + Lipschitz or monotonicity).
2. Lean: the measure-theoretic packaging of Theorem A; Theorem A_r's finite parts; Lemma G's per-parent inequality.
3. Full literature check (MathSciNet; Hare–Vávra full text; transversality in non-archimedean settings).
4. External expert read.
