# Bet 2′: almost every generator (outline, first deliverable, 2026-12-19)

Labels:
- **PROVED**: paper proof written here. Written this session; *not yet audited by a fresh agent*; not Lean.
- **VERIFIED**: exact or float64 numerics (`experiments/e220_bet2p_collisions.py`, raw output `experiments/data/e220_bet2p.txt`).
- **DRAFT**: derivation written, not checked line by line.
- **CONJ**: conjecture.
- **SOURCED**: read this session (§10). **from memory**: not read this session.

Nothing here is LEAN, and nothing here is a statement about Collatz. g = 2 is one point of the parameter space, so every a.e.-g statement below says nothing about g = 2 (Bet 1′).

## 0. Headline

1. **Theorem A, the g ≡ 2 (mod 3) half (PROVED, unaudited).** Put
   - ρ₋(θ) := A₂(θ) + 9·w₃⁻(θ), where A₂ = 3(1−θ)/(1+θ);
   - w₃⁻ is an explicit two-letter block weight (§5).

   If ρ₋(θ) < 1, then sup_n E_{g ∈ −1+3Z₃} Q_n(g) ≤ B(θ) < ∞. Hence for Haar-a.e. g ≡ 2 (mod 3), μ_{θ,g} has an L² density.

   ρ₋ crosses 1 at **θ\*₋ ≈ 0.50397** (numerical root of an explicit equation; ρ₋ decreases on the grid we computed). The method itself costs only 0.004 against the conjectured threshold ½.
2. **The g ≡ 1 (mod 3) half: OPEN.**
   - The same depth-2 argument **provably cannot close** there, at any θ (barrier B+, §6).
   - The depth-3 version on the cosets g ≡ 4, 7 (mod 9) is DRAFT, with its key formula VERIFIED. It fails the same way: A₂ + 27w₄⁺ ≈ A₂ + 9w₃⁺ > 1.
   - The first named wall is **W+**: second-order (double-zero) transversality on the g ≡ 1 half. The g → 1 limit is the additive IFS y ↦ a + 3y, whose exact overlaps (e.g. 1 + 3·2 = 4 + 3·1) make the first-order g-derivative vanish at every depth.
3. **Localization is necessary (PROVED).** Averaged over all units, E_g Q_n ≥ n + 1 for every θ. Near g = 1 the support of μ_g shrinks to a ball of radius 3^{−v(g−1)}. On the g ≡ 2 half no localization is needed.
4. **Numerics (VERIFIED, exact averages over all units g mod 3^9).**
   - On G₁ and G₂ (and on the minus half), the localized averages E_{G_K} R_n settle by n ≈ 4–5 to 4–6 digits for θ ≥ 0.6. At θ ≤ 0.55 they still drift (audit: E_{G₁}R goes 0.59235 → 0.59436 at θ = ½).
   - On G₃ they still creep up at θ ≤ 0.55, by about 1% per level at n = 9, because of class C(+,3).
   - Numerical evidence only (n ≤ 9 cannot verify convergence): E_{G_K} Q_n looks bounded for θ ∈ {0.55, 0.6, 0.7, 0.8} and grows linearly at θ = ½ (slope ≈ 0.594 on G₁). On G₃ at θ = 0.55, R is still rising (1.4164 → 1.4238).
   - The averages over all units grow without bound (§8).

## 1. Setting and target

**The measures.**
- Fix θ ∈ (0,1) and take letters iid with p_a = (1−θ)θ^{a−1}, a ≥ 1.
- For a unit g ∈ Z₃^× and an infinite word ω, put Y_ω(g) := Σ_{i≥0} 3^i g^{−(ω₁+…+ω_{i+1})} and W_ω := 1 + 3Y_ω. Then Y_{aω} = g^{−a}W_ω.
- μ_{θ,g} is the law of Y_ω(g) for a random word ω.
- For a finite word w, φ_w(y) − φ_w(y′) = 3^{|w|}g^{−S(w)}(y − y′), where S(w) is the letter sum of w.

**The L² quantities.**
- Q_n(g) := 3^n Σ_{x mod 3^n} μ_{θ,g}(x + 3^nZ₃)². It depends only on g mod 3^n and on the first n letters.
- A₂ := 3Σp_a² = 3(1−θ)/(1+θ).

**Coordinates on the parameter.**
- Write g = ε·e^z with ε ∈ {±1} and z ∈ 3Z₃.
- For p = 3, exp: 3Z₃ → 1+3Z₃ is an isometric group isomorphism with inverse log. So normalized Haar on Z₃^× is (uniform ε) × (Haar on 3Z₃).
- Call ε = +1 the **plus half** (g ≡ 1 mod 3) and ε = −1 the **minus half** (g ≡ 2 mod 3).

**Classes.**
- C(+,k) := {v₃(g−1) = k} and C(−,k) := {v₃(g+1) = k}, for k ≥ 1. On the plus half v₃(g−1) = v₃(z); on the minus half v₃(g+1) = v₃(z).
- Haar(C(±,k)) = 3^{−k}.
- Localized sets: G_K := {g : v₃(g−1) ≤ K and v₃(g+1) ≤ K}. Their union over K is Z₃^× ∖ {±1}.

**Supports and exceptional points.**
- Y ≡ g^{−a₁} (mod 3).
- On C(+,k): Y ≡ Σ_{i<k} 3^i ≡ −½ (mod 3^k), so μ_g lives in a ball of radius 3^{−k}, and Q_n ≥ 3^{min(n,k)} (VERIFIED: the class averages at n = k are exactly 3^k).
- g = 1: μ₁ = δ_{−1/2}, an atom.
- On C(−,k): Y mod 3^k ∈ {Σ_{i<k} ±3^i}, which is 2^k residues, so Q_n ≥ (3/2)^{min(n,k)}.
- g = −1: a Cantor measure with ±1 digits (parity Markov chain), which is singular.
- The only roots of unity in Z₃ are ±1. Both are Haar-null.

**Target theorem (Bet 2′).** For every θ ∈ (½,1) and Haar-a.e. g ∈ Z₃^×, μ_{θ,g} = f_g·m with f_g ∈ L²(m).
- For θ < ½ this fails for **every** g: Q_n(g) ≥ A₂^n, the diagonal term in L4.
- At θ = ½ it should also fail for every g ≠ ±1. **DRAFT:** E7g (workstream0) transfers to general g. On the minus half the odd letters land in x ≡ 2 (mod 3). On C(+,k), the letters in one class a mod 3 land in one sub-ball of radius 3^{−k−1}.
- So the a.e. L² threshold should be exactly ½.
- **Stretch:** a.e. g gives μ_{θ,g} ≪ m for θ > θ₁ = 0.3909.

## 2. The reduction chain (all PROVED, elementary)

**L0 (monotone, and L² ⟺ bounded).**
- Q_n = ‖f_n‖², where f_n := 3^n μ(cell). Since f_n = E[f_{n+1}|𝓕_n], Q_n ≤ Q_{n+1}.
- If sup_n Q_n < ∞ then μ has an L² density: the martingale argument of bet1prime R0 step 3, which uses nothing about g.
- Conversely, if μ = f·m with f ∈ L², then Q_n ≤ ‖f‖².

**L1 (a.e. from averages).** Let G be a Borel set of units with Haar(G) > 0. If sup_n E_G Q_n < ∞, then a.e. g ∈ G gives an L² density.
- Proof: Q_n(g) increases in n, so by monotone convergence E_G sup_n Q_n = sup_n E_G Q_n < ∞. Hence sup_n Q_n(g) < ∞ for a.e. g ∈ G. Apply L0.
- Applying L1 to every G_K gives the target.

**L2 (first-difference decomposition).** Fix g. Split pairs of words by their longest common prefix w. Then

  Y_{wx} − Y_{wy} = 3^{|w|} g^{−S(w)}(Y_x − Y_y),

and the factor g^{−S(w)} is a unit. Hence

  Q_n(g) = A₂^n + Σ_{m=1}^{n} A₂^{n−m} R_m(g),  where  R_m(g) := 3^m Σ_{a≠b} Σ_{u,v} p_a p_b p_u p_v 1[Y_{au}(g) ≡ Y_{bv}(g) mod 3^m]

(u, v run over words of length m−1, or infinite words, which is equivalent). Equivalently Q_m = A₂Q_{m−1} + R_m, the per-g form of E4g.

Consequence. For θ > ½ (A₂ < 1): sup_n E_G Q_n < ∞ ⟺ sup_m E_G R_m < ∞.
- ⇐ is the geometric sum.
- ⇒ because R_m ≤ Q_m.

**L3 (the plain average diverges).** For every θ and n ≥ 1, E_{Z₃^×} Q_n ≥ n + 1.
- The classes C(+,k) with k < n contribute Σ_k 3^{−k}·3^k = n − 1.
- {g ≡ 1 mod 3^n} has Haar (3/2)3^{−n} and Q_n = 3^n there, contributing 3/2.
- The minus half contributes at least ½.
- VERIFIED: E_all Q₉ = 10.88 at θ = 0.8, against the bound 10.
- Numerically E_all R_n grows by ≈ 0.3 to 0.7 per level. The class-k terms satisfy R ≈ 3^{k−1}·R(C(+,1)), so the rescaled measure on C(+,k) behaves like class 1 (§8).
- **So any transversality statement must be localized near g = 1.** Near g = −1 the loss is summable: 3^{−k}(3/2)^k.

## 3. The transversality condition, in Z₃ terms

**The collision function.** Take first letters a ≠ b and d := b − a.
- F := Y_{au} − Y_{bv} = g^{−b}W_v·(Φ − 1), where Φ := g^d W_u/W_v. So v₃(F) = v₃(Φ − 1).
- If ε = −1 and d is odd, then Φ ≡ −1 (mod 3) and the pair never collides.
- Otherwise Φ ∈ 1+3Z₃. Put Ψ(z) := log Φ = dz + log W_u(z) − log W_v(z), a map 3Z₃ → 3Z₃. Then

  **collision at level m ⟺ v₃(Ψ(z)) ≥ m.**

**(T_G), the averaged condition, which is what L1 + L2 need.**

  sup_m 3^m Σ_{a≠b} Σ_{u,v} p_{au} p_{bv} · Haar_G{g : |Y_{au}(g) − Y_{bv}(g)|₃ ≤ 3^{−m}} < ∞.

**(T^pair), the Solomyak-type sufficient form.** For all m, all a ≠ b and all u, v:

  Haar_G{g : |Y_{au}(g) − Y_{bv}(g)|₃ ≤ 3^{−m}} ≤ C·3^{−m}.

It gives sup E_G Q_n ≤ 1 + C(1−Σp²)/(1−A₂). So it would give **θ\* = ½ exactly**, with no loss.
- This is the 3-adic copy of the real criterion "P(|ΣX_jλ^j − ΣX′_jλ^j| < r) ≤ Cr ⇒ L² density" (SOURCED, Varjú survey §2.3). The contraction λ is replaced by |3|₃ = 1/3, and the threshold λ > Σp² becomes A₂ < 1.

**(T^pair) is false as stated (PROVED). It must be weighted.**
- Take d with v₃(d) = t and u = v.
- Then F = (g^{−a} − g^{−b})W_u. The 3-adic lifting-the-exponent lemma (LTE: v₃(g^d − 1) = v₃(g − 1) + v₃(d) for g ≡ 1 mod 3) gives v₃(F) = v₃(z) + t on both halves (on the minus half, d is even).
- So the pair collides at level m for **every** g with v₃(z) ≥ m − t. That set includes all of G₁ when t ≥ m − 1.
- Such pairs have weight ≈ θ^{3^t}, which is superexponentially small, so (T_G) survives. This is the fold (letters a ≡ a′ mod ord(g mod 3^m)).
- §4 shows the generic obstruction is milder: a "locking" by whole 3-adic digits when 3 | d.

## 4. Exact transversality lemmas (PROVED; VERIFIED in e220)

**E (exp/log facts, p = 3).**
- For x ∈ 3Z₃ ∖ 0: (e^x − 1)/x ∈ 1+3Z₃, because v(x^j/j!) − v(x) ≥ (j−1) − (j−1)/2 > 0.
- log(1+x)/x ∈ 1+3Z₃, because (j−1) − v₃(j) > 0 for j ≥ 2.
- Hence |log y| = |y − 1| on 1+3Z₃.

**DQ (difference quotients).** For every word ω, every ε, and z ≠ z′ in 3Z₃:
- (Y_ω(z) − Y_ω(z′))/(z − z′) ≡ −ω₁ε^{ω₁} (mod 3);
- (log W_ω(z) − log W_ω(z′))/(z − z′) ≡ −3ω₁ε^{ω₁} (mod 9).

*Proof.*
1. Term i of Y is 3^iε^T e^{−Tz′}(e^{−T(z−z′)} − 1), with T the partial sum.
2. By E, |e^{−TΔ} − 1| = |TΔ|. So the terms with i ≥ 1 are ≡ 0 mod 3Δ.
3. The i = 0 term is ε^{ω₁}·(unit ≡ 1)·(−ω₁Δ)(1+3Z₃).
4. For log W, set W(z)/W(z′) = 1 + x with x = 3ΔY/W(z′), so |x| ≤ |Δ|/3. Then log(1+x) = x(1+3Z₃), and W^{−1} ≡ 1 (mod 3). ∎

From DQ: **(Ψ(z) − Ψ(z′))/(z − z′) ≡ d − 3(u₁ε^{u₁} − v₁ε^{v₁}) (mod 9).** (★)

**T1 (3 ∤ d).**
- On the plus half, and on the minus half with d even: Ψ is an isometry of 3Z₃ onto itself. It is injective on every quotient 3Z₃/3^jZ₃, hence bijective there, hence Haar-preserving.
- So Haar_{half}{collision at level m} = 3^{−(m−1)} exactly, and the collision set is **one ball** of radius 3^{−m} in z.
- Plus half: Ψ(0) = 0, because at g = 1 every Y equals −½. The ball is {g ≡ 1 mod 3^m}, which lies outside G_K once m > K.
- Corollary: E_{Z₃^×}R^{(3∤d)}_m = (3/2)[P(3∤d) + P(3∤d, 2|d)] for every m ≥ 1.
- VERIFIED to 6 digits at all n ≤ 9 and all 5 values of θ.

**T2 (3 | d ≠ 0; on the minus half d even and u₁ ≡ v₁ mod 2).** Write σ := d/3 − u₁ε^{u₁} + v₁ε^{v₁} (mod 3).
- If σ ≢ 0: Ψ is a 1/3-similarity of 3Z₃ onto Ψ(0) + 9Z₃. For m ≥ 2 the collision set is one z-ball of relative measure 3^{−(m−2)} if v(Ψ(0)) ≥ 2, and empty otherwise.
- Plus half: Ψ(0) = 0, and the set is {g ≡ 1 mod 3^{m−1}}.
- Minus half: v(Ψ(0)) = 1 + v(Y_u(−1) − Y_v(−1)), and Y(−1) ≡ (−1)^{ω₁} (mod 3). So the set is non-empty iff u₁ ≡ v₁ (mod 2).

**Z (zero types on the minus half).** No collision at any level m ≥ 2 when:
- d is odd; or
- 6 | d and u₁ ≢ v₁ (mod 2). Here (★) is ≡ 0 mod 3, so Ψ ≡ Ψ(0) (mod 9), and v(Ψ(0)) = 1.

**T3 (the rest, σ ≡ 0).** The quotient is ≡ 0 mod 9, and depth 2 gives no information.

**VERIFIED** (`e220 types 7`: exact per-g split of R_m(g) over the 108×108 classes (a mod 18, u₁ mod 6), all 1458 units mod 3⁷, m = 3..7, 5 values of θ):
- the types sum to R_m to 1.5e−14;
- R^Z ≡ 0 (≤ 1e−15);
- on the plus half, R^{T1} + R^{T2} ≡ 0 for m ≥ v(g−1) + 2 (≤ 5e−13);
- on the minus half, E R^{T1} = 3P(T1⁻) and E R^{T2} = 9P(T2⁻) exactly (m ≥ 4; at m = 3 there is a fold deficit of order θ^{18});
- the single-pair check (`e220 check`, m = 7): T1 pairs collide in exactly one g per side, and never at g ≢ 1 on the plus half.

## 5. Theorem A and its threshold (PROVED, unaudited)

**Block weights.** Two-letter blocks (a,u₁) vs (b,v₁) on the minus half, with a ≠ b and s := (−1)^{u₁}. All three are explicit rational functions of θ: pairs with d = 6t carry weight Σp²·θ^{6|t|}.
- P(T1⁻) = P(3∤d, 2|d).
- P(T2⁻) = weight of {6|d, u₁ ≡ v₁ mod 2, d/3 ≢ s(u₁−v₁) mod 3}.
- w₃⁻ = weight of {6|d, u₁ ≡ v₁ mod 2, d/3 ≡ s(u₁−v₁) mod 3}.

**CS (Cauchy–Schwarz on blocks).** For a block w, the law of φ_w(Y) mod 3^m is the image of ν_{m−2} under an injective map. So 3^m⟨ν_w, ν_{w′}⟩ ≤ 9Q_{m−2}(g), and R^{T3}_m(g) ≤ 9w₃⁻Q_{m−2}(g) for every g.
- VERIFIED: the ratio is ≤ 1 to 1e−12. Equality is reached at g ≡ ±1 mod 3⁷.

**Proof of Theorem A.**
1. Let x_m := E_{−}Q_m (normalized Haar on −1+3Z₃).
2. For m ≥ 2, L2 + T1 + T2 + Z + CS give x_m ≤ A₂x_{m−1} + 9w₃⁻x_{m−2} + c, with c := 3P(T1⁻) + 9P(T2⁻).
3. If ρ₋ = A₂ + 9w₃⁻ < 1, induction gives x_m ≤ B := max(1, Q₁, c/(1−ρ₋)), where Q₁ = 3(1+θ²)/(1+θ)².
4. L1 applied to G = −1+3Z₃ (no localization needed) finishes the proof. ∎

**Values** (`e220 thresh`):

| θ | 0.50 | 0.55 | 0.60 | 0.70 | 0.80 | 0.90 |
|---|---|---|---|---|---|---|
| ρ₋ = A₂ + 9w₃⁻ | 1.0101 | 0.8885 | 0.7783 | 0.5917 | 0.4468 | 0.3361 |
| bound B | — | 6.90 | 3.87 | 2.53 | 2.16 | |
| E₋Q₇ (exact) | 5.86, linear | 4.23 | 3.30 | 2.44 (→ ≈ 2.48) | 2.13 (→ ≈ 2.14) | |

- θ\*₋ = 0.503973 by bisection.
- **Break test passed:** at θ = 0.7 and 0.8 the bound B sits only 2% above the extrapolated true limit, so the inequality is nearly sharp and is not violated.
- E R^{T3} is 60–96% of its CS bound: type-3 pairs are strongly correlated.

**Where the loss sits.** CS is applied to the type-3 blocks. It ignores the g-average for them, so θ\* > ½ is forced: at θ = ½ the A₂ term alone is 1. A depth-3 refinement on the minus half would push θ\*₋ further toward ½ (DRAFT).

**Caveats for the auditor.**
1. Monotonicity of ρ₋ in θ is checked only on the table grid; the closed form should be checked symbolically.
   - **Resolved 2026-12-20 (VERIFIED, exact)** by `experiments/e250_rho_symbolic.py`.
   - Closed form: ρ₋ = 3σ + 9σ(H₋ + H₊) with σ = (1−θ)/(1+θ), the residue-class form of w₃ (`BetA10b`). Its limit equality with the truncated w₃ is checked in e249.
   - Sturm sequences in exact rationals show ρ₋ − 1 = N/D with D > 0 on (0,1).
   - N − D, after removing the factors (1−θ), has degree 28 and exactly one root in (0,1), at 0.503973.
   - The derivative numerator has no root in (0,1), and ρ₋′(½) < 0. So ρ₋ is strictly decreasing on (0,1), and θ\*₋ is the unique crossing.
2. The decomposition must treat the fold letters a ≡ b mod L as genuine a ≠ b pairs. It does, because the proof uses infinite letters.
3. The DQ congruences are used for *all* z ≠ z′ in 3Z₃, not only nearby ones. That is the point that makes T1 and T2 global.

**Audit (orders (8) 1a, 2026-12-19).** A fresh adversarial agent found no error in E, DQ, T1, T2, Z, CS, the recursion, or the monotone/Fatou step. It used an independent script, sharing no code with e220.
- T1/T2/Z collision counts: brute force at m = 6, zero violations.
- Recursion: holds with the true E₋Q_n at every m = 2..6.
- θ\*₋ = 0.503973: reproduced by independent bisection.
- Corrections it found were cosmetic or labelling only (§0 item 4, §6.3, §8); they are fixed in place.

## 5b. Depth r: Theorem A_r per coset, and the sharp theorem reduced to one decay lemma (orders (8) 1c, 2026-12-19)

**Status.** Theorem A_r: PROVED (paper; full proof written 2026-12-20 below, fresh-agent referee check: correct with minor fixes, applied); its key classification is VERIFIED by brute force. Reduction: PROVED, given A_r. Lemma D: **CONJ**, with VERIFIED numerics. The gap 0.50397 → ½ is **not** closed. What remains is exactly one lemma.

**Setup.**
- Fix r ≥ 2. A depth-r coset is B = {g ≡ g₀ mod 3^{r−1}} inside the minus half. There are 3^{r−2} of them; for r = 2, B is the whole half. Put z₀ = log(−g₀).
- For an r-block w = (a, u₁, …, u_{r−1}), let ℓ_w(z) = −az + log W_u(z), where W_u = 1 + 3Y_u is built from the r−1 letters.
- The signature of w on B is σ_B(w) = (a mod 2, ℓ_w(z₀) mod 3^r, q_w mod 3^r). Here q_w = (ℓ_w(z₁) − ℓ_w(z₀))/3^{r−1} and z₁ = z₀ + log(1+3^{r−1}); this differs from the true difference quotient by a fixed unit.

**Lemma DQ_r** (sketch; full proof below). Take full words extending r-blocks w, w′, and z, z′ ∈ B. Then:
- (Ψ(z) − Ψ(z′))/(z − z′) ≡ unit·(q_w − q_{w′}) (mod 3^r);
- Ψ(z) ≡ ℓ_w(z) − ℓ_{w′}(z) (mod 3^r).

Why: (e^h − 1)/h ≡ 1 (mod 3^{r−1}) when v(h) ≥ r−1; the log W term carries a factor 3; letters beyond the block enter only at 3^r. Every pair with a ≠ b, a ≡ b (mod 2) then falls into one of three cases. (Pairs with a ≢ b mod 2 never collide.)
- (i) k := v(q_w − q_{w′}) < r. Then Ψ is a 3^{−k}-similarity on B, and at most 3^k residues g mod 3^m in B collide at level m. The contribution to E_B R_m is bounded in m.
- (ii) q ≡ 0 but ℓ_w(z₀) ≢ ℓ_{w′}(z₀) (mod 3^r). No collision at any level ≥ r.
- (iii) Both congruent: the pair is **charged**. Cauchy–Schwarz on r-blocks gives 3^m⟨ν_w, ν_{w′}⟩ ≤ 3^r Q_{m−r}(g), pointwise in g.

VERIFIED (`experiments/e223_depthr_classify_check.py`):
- r = 3, m = 7: 2398 random biased pairs, including 199 charged; r = 4, m = 8: 245 pairs. BAD = 0 in both.
- (i) is sharp: the wrong variant "≤ 3^{k−1}" is violated by 426 pairs.
- (ii)/(iii): "collides at level min(m, 2r−1)" is constant on B in every tested case.

**Proof of Lemma DQ_r and of the three cases (PROVED, written 2026-12-20, night-loop D4).**

*Notation.*
- g = −e^z with z ∈ 3Z₃. On 1+3Z₃, log is an isometry onto 3Z₃, and g ↦ z is an isometry.
- For a word ω put S_i = ω₁ + … + ω_{i+1}, Y_ω = Σ_i 3^i g^{−S_i} and W_ω = 1 + 3Y_ω ∈ 1+3Z₃. Then Y_{aω} = g^{−a}W_ω.
- For first letters a ≠ b: if a ≢ b (mod 2), then Y_{aω} ≡ (−1)^a and Y_{bω′} ≡ (−1)^b (mod 3) differ, so there is never a collision.
- If a ≡ b (mod 2), the collision condition Y_{aω} ≡ Y_{bω′} (mod 3^m) becomes v(Ψ(z)) ≥ m, where Ψ(z) := (b−a)z + log W_ω(z) − log W_{ω′}(z).

*(A) Ψ mod 3^r depends only on the r-blocks.* W_ω mod 3^r needs Y_ω mod 3^{r−1}, i.e. the letters ω₁..ω_{r−1}. Then log preserves congruences mod 3^r.

*(B) The difference quotient.* Let z, z′ ∈ B (so z ≡ z′ ≡ z₀ mod 3^{r−1}) and h = z − z′, with v(h) ≥ r−1.
1. If v(y) ≥ r−1 and r ≥ 2, then (e^y − 1)/y ∈ 1 + 3^{r−1}Z₃.
   - The k = 1 term y/2 has valuation ≥ r−1.
   - For k ≥ 2, the term y^k/(k+1)! has valuation ≥ k(r−1) − k/2 ≥ 2r−3 ≥ r−1, using v₃((k+1)!) ≤ k/2.
2. Hence W(z) − W(z′) = −3h·(Σ_i 3^i(−1)^{S_i} S_i e^{−S_i z′} + O(3^{r−1})), the error being per term.
3. Put t = (W(z) − W(z′))/W(z′). Then v(t) ≥ r and log(1+t) = t(1 + O(3^r)).
4. Because of the leading factor 3, the bracket is needed only mod 3^{r−1}. There, e^{−Sz′} ≡ e^{−Sz₀} (mod 3^{r−1}) and W(z′) ≡ W(z₀) (mod 3^r), and only the indices i < r−1 matter.
5. So (log W_ω(z) − log W_ω(z′))/h ≡ q_ω := −3Σ_{i<r−1} 3^i(−1)^{S_i}S_i e^{−S_i z₀}/W_ω(z₀) (mod 3^r), and
   **(Ψ(z) − Ψ(z′))/h ≡ q := (b−a) + q_ω − q_{ω′} (mod 3^r)**,
   where q depends only on the two r-blocks and on B. ∎(DQ_r)

*(C) The three cases.* Put ψ₀ = Ψ(z₀) mod 3^r, which is block data by (A).
- (i) k = v(q) < r. Then |Ψ(z) − Ψ(z′)| = 3^{−k}|z − z′| on B, for every extension of the blocks. The preimage of 3^mZ₃ lies in a ball of radius 3^{−(m−k)}, so its relative Haar measure in B is ≤ 3^{r−1+k−m}. Hence 3^m·P_B(collision) ≤ 3^{r−1+k} ≤ 3^{2r−2}.
- (ii) v(q) ≥ r and v(ψ₀) < r. Then Ψ(z) = ψ₀ + hQ with v(hQ) ≥ 2r−1, so v(Ψ) = v(ψ₀) < r on all of B: no collision at any level ≥ r.
- (iii) v(q) ≥ r and v(ψ₀) ≥ r: the pair is **charged**, a property of (blocks, B) only.
  - Use Y_{wτ} = Y_w + 3^r g^{−S(w)}Y_τ, where S(w) is the letter sum of w. Here Y_w := Σ_{i<r} 3^i g^{−S_i} for the finite block. So Y_{wτ} mod 3^m is an injective image of Y_τ mod 3^{m−r}.
  - By Cauchy–Schwarz, 3^m P(Y_{wτ} ≡ Y_{w′τ′}) ≤ 3^m Σ_c ν_{m−r}(c)² = 3^r Q_{m−r}(g), pointwise in g.

*(D) Theorem A_r.*
- Q_m = A₂Q_{m−1} + R_m pointwise: for equal first letters, g^{−a}W ≡ g^{−a}W′ (mod 3^m) iff Y ≡ Y′ (mod 3^{m−1}).
- Summing (i)–(iii) over block pairs gives E_B R_m ≤ f_r(B)·E_B Q_{m−r} + c_B, with c_B ≤ 3^{2r−2}.
- If A₂ + f_r(B) < 1, then M_m := max_{j≤m} E_B Q_j satisfies M_m ≤ max(M_{m−1}, (A₂+f)M_{m−1} + c_B), so M is bounded.
- Q_m is nondecreasing in m (Cauchy–Schwarz over children), so by monotone convergence E_B sup_m Q_m < ∞, and a.e. g ∈ B has sup_m Q_m < ∞, i.e. an L² density. ∎
- *Link to e224.* ψ₀ ≡ 0 (mod 3^r) ⟺ Y_w(g₀) ≡ Y_{w′}(g₀) (mod 3^r). With h = log(1+3^{r−1}) (v = r−1), q ≡ 0 ⟺ Ψ(z₁) ≡ Ψ(z₀) (mod 3^{2r−1}) ⟺ D_w ≡ D_{w′} (mod 3^r), given the first condition. So e224's signature criterion is exactly "charged".

**Status update (2026-12-20):** Theorem A_r is **PROVED (paper, full proof above)**. The DRAFT label on DQ_r is lifted. Fresh-agent referee: correct, minor fixes applied (an independent exact 3-adic check found 0 failures in 1500 pairs, r = 2..4). No Lean yet.

**Theorem A_r.** Let w_r(B) be the weight of charged pairs, and f_r(B) := 3^r w_r(B). For m ≥ r,

  E_B Q_m ≤ A₂ E_B Q_{m−1} + f_r(B) E_B Q_{m−r} + c_B.

All three terms live on **the same coset B**: L2 is exact per g, and CS holds pointwise. So if A₂ + f_r(B) < 1, then sup_m E_B Q_m < ∞, and by L1 a.e. g ∈ B has an L² density. For r = 2 this is Theorem A; e222 reproduces f₂ = 9w₃⁻ = 0.010084.

**Reduction (PROVED, given A_r).** Let θ > ½. Suppose that for a.e. g, liminf_r f_r(B_r(g)) < 1 − A₂(θ). Then a.e. g ≡ 2 (mod 3) has an L² density, because each such g lies in a good coset, and there are countably many cosets.

It suffices to prove:

> **Lemma D (CONJ).** For every θ > ½, the coset average E_B f_r(B) = 3^{−(r−2)} Σ_B f_r(B) tends to 0 as r → ∞.

**Weaker sufficient form (orders (9) item 1, PROVED given A_r).**

> **Lemma D′ (CONJ).** For each θ > ½, Haar(NC_r) → 0, where NC_r is the union of the non-closing depth-r cosets (A₂ + f_r(B) ≥ 1).

*Lemma D′ ⇒ a.e. theorem.*
- Let Bad = {g ≡ 2 (3): μ_g has no L² density}.
- For every closing coset B, at any depth, Bad ∩ B is null (A_r + L1).
- There are countably many cosets, so N₀ := ⋃_{B closing}(Bad ∩ B) is null.
- At each depth r, every g lies in exactly one coset, which either closes or is part of NC_r. Hence Bad \ N₀ ⊂ ⋂_r NC_r, and Haar(Bad) ≤ inf_r Haar(NC_r) = 0.
- No nesting of cosets is needed. ∎

*Lemma D ⇒ Lemma D′* by Markov: Haar(NC_r)/Haar(half) = P_B(f_r ≥ 1 − A₂) ≤ E_B f_r/(1 − A₂). D′ is weaker, since it tolerates a few cosets with large f.

By Fatou, Lemma D gives liminf_r f_r = 0 a.e. Together with θ < ½ ⇒ A₂ > 1 ⇒ Q_n → ∞ for every g, Lemma D would give the target: **for a.e. g ≡ 2 mod 3, L² density ⟺ θ > ½**. The exact point θ = ½ needs the DRAFT E7g transfer.

**Numerics** (VERIFIED, `experiments/e222_thmA_depth.py`, letters ≤ 10). The truncation undercounts slightly: at r = 4, letters ≤ 14 give a 2.5% larger mean.

| θ = ½ | r = 2 | 3 | 4 | 5 |
|---|---|---|---|---|
| mean_B f_r | 0.00984 | 0.00498 | 0.00229 | 0.00107 |
| ratio | — | 0.506 | 0.461 | 0.467 |
| max_B f_r (coset g ≡ −1) | 0.00984 | 0.00713 | 0.00574 | 0.00482 |

- The mean decays geometrically, at about 0.47 per level.
- The maximum sits on the coset shrinking to g = −1. There Y = Σ 3^i(±1) is singular, so no uniform version can reach ½. The a.e. version does not need one.
- At θ = 0.501 (1 − A₂ = 0.0027), the share of cosets with A₂ + f_r < 1 is 0%, 0%, 55.6%, 92.6% for r = 2..5. At θ = 0.505 it is 100% from r = 2.
- Not yet a theorem: a positive-measure result below 0.50397 would need a rigorous bound on the letter truncation.

**Torsion lemma at g = −1 (PROVED; orders (9) item 2).** Let s := v₃(g+1) ≥ 1, i.e. h = g⁻¹ ≡ −1 (mod 3^s).
- For n ≤ s, Y mod 3^n = Σ_{i<n} 3^i ε_i, with ε_i = (−1)^{A_i}.
- The map ε ↦ Σ 3^i ε_i is injective on {±1}^n mod 3^n: the first differing digit contributes ±2·3^i.
- ε is a Markov chain that flips with probability π = P(letter odd) = 1/(1+θ).
- Hence **Q_n(g) = (3ρ₀)^n for n ≤ s**, with ρ₀ = π² + (1−π)². At θ = ½ this is (5/3)^n.

Since 3ρ₀ ≥ 3/2 > 1, every μ_g in the shell v(g+1) = s has ‖f_g‖₂² ≥ (3ρ₀)^s. The density exists there, but its norm is unbounded as g → −1. That is why no bound uniform in the coset can reach ½. The shell has relative Haar mass 2·3^{−s}, so the average Σ_s 3^{−s}(3ρ₀)^s = Σ ρ₀^s stays finite, consistent with Theorem A.

**Certified closing depths (orders (9) items 2 and 4; `experiments/e224_closing_depth.py`).**

Method:
- Signatures are log-free: (Y_w(g₀), D_w) mod 3^r, propagated by an exact letter recursion over 3^{2(r−1)} states.
- It reproduces e222 exactly: 0.009841, 0.004979, 0.002294.
- Letters ≤ 30, with the rigorous tail bound f ≤ f^T + 3^r E(2M^T + E), where E = 1 − (1−θ^30)^r ≈ 7·10⁻⁹.
- "Certified" means certified given Theorem A_r (i.e. given DQ_r) and float64 rounding.
  - *Update 2026-12-24:* for the θ = 0.501 tree the float64 caveat is removed. e384 verifies all 27 leaves in exact rationals (depth ≤ 7) or with proven rounding bounds (depth 8–9); worst margin 5.41e−5; fresh review HOLDS WITH CAVEATS. e385 brute-force audits DQ_r case (iii) at r = 6..9 on those leaves.

Closing depth of each depth-7 coset (g mod 3⁶), tabulated by s = v₃(g+1):

| θ = 0.501 (1 − A₂ = 0.00266) | s = 1 | 2 | 3 | 4 | 5 | ≥ 6 |
|---|---|---|---|---|---|---|
| # cosets | 162 | 54 | 18 | 6 | 2 | 1 |
| closing depth | 4 (135), 5 (27) | 5 | 5 (9), 6 (9) | 6 | 7 | **certified fail** at depth 7 |

- Closer to ½ (same run type, letters ≤ 30, depth 7):

  | s = v₃(g+1) | 1 | 2 | 3 | 4 | 5 | ≥ 6 |
  |---|---|---|---|---|---|---|
  | θ = 0.5005 | 4 (81), 5 (63), 6 (18) | 5 (9), 6 (45) | 6 (6), 7 (12) | 7 (4), fail (2) | fail | fail |
  | θ = 0.5002 | 5 (126), 6 (33), 7 (3) | 6 (36), 7 (18) | fail | fail | fail | fail |

  Certified-closing share at depth 7: 99.59% at θ = 0.501, 97.94% at 0.5005, 88.89% at 0.5002.
  - C(θ) grows as θ → ½: the closing depth for s = 1 moves 4 → 4–6 → 5–7.
  - The failures are confined to shells near −1: s ≥ 6, then s ≥ 4, then s ≥ 3.
  - Within a shell the closing depth is not a function of s alone (s = 4 at 0.5005: 4 close, 2 fail).
  - Every observation so far fits the director's "closing depth ≈ s + C(θ), C(θ) → ∞" (VERIFIED for depth ≤ 7, three θ values).
- **Depth 8–9, only the open cosets refined (e348, GPU port of e224; letters ≤ 40, same rigorous tail bound; 2026-12-22).**
  - Control: reproduces the e224 depth-7 dump at θ = 0.5002 to 1.2e−14 (letters ≤ 30).
  - Certified-closing share of the minus half (VERIFIED; certified given Theorem A_r and float64). Every coset left open is certified-fail at its depth; none is undecided.

    | θ | 1 − A₂ | depth 7 | depth 8 | depth 9 | open cosets at depth 9, by s = v₃(g₀+1) |
    |---|---|---|---|---|---|
    | 0.5002 | 5.3e−4 | 88.89 % | 96.57 % | **98.90 %** | s = 4: 4/54, 5: 11/18, 6–8: all |
    | 0.5001 | 2.7e−4 | 88.48 % | 94.92 % | **96.52 %** | s = 4: 49/54, 5–8: all |
    | 0.50005 | 1.3e−4 | 68.31 % | 88.75 % | **95.84 %** | s = 3: 10/162, 4–8: all |

  - Consequence (certified given A_r): at θ = 0.5002, a.e. g in a set of relative Haar measure ≥ 0.989 of the minus half has an L² density. Previously the figure was 0.889 at depth 7.
  - Haar(NC_r) at θ = 0.5002: 0.111, 0.034, 0.011, i.e. about ×⅓ per level once the delay is passed, as Lemma D′ needs. At 0.5001 the 8 → 9 ratio is only 0.68, because shell 4 is still closing.
  - INFERENCE: the closing depth is ≈ s + C(θ), and C(θ) gains about one level each time θ − ½ halves. This fits 1 − A₂ ∝ θ − ½ together with f_r(B) falling by about half per level.
  - This is numerical support for Lemma D′ at three fixed θ, not a proof. No result here is uniform in r.
- At θ = 0.51 and 0.52 every coset closes at depth 2. Theorem A already covers these, so they say nothing about C(θ).
- **The prediction holds at θ = 0.501.**
  - The closing depth grows with s, roughly s + 2 to s + 3.
  - The only non-closing coset at depth 7 is the one containing −1.
  - No non-closing coset appears far from −1.
- Mean f_r at θ = 0.501, r = 2..7: 0.0102, 0.0052, 0.0024, 0.0011, 0.00044, 0.00020. The ratio is about 0.45 per level.
- **Consequence (certified given A_r).** At θ = 0.501, which is below θ\*₋ = 0.50397, a.e. g in a set of relative Haar measure 242/243 of the minus half has an L² density. This is the first result below the Theorem A threshold, but it is only positive-measure, not a.e.
- **LEAN instance (2026-12-22).** At θ = 251/500, on the cosets g ≡ 5 mod 9, the coset average of Q_m is bounded by 3^6/δ for all m (`BetArInf.thmAr_502_inf`; coarse charge, depth 4, kernel certificate). This is the Lean counterpart of the depth-4 closings, on a third of the minus half.

**Per-shell decay** (VERIFIED, `e224` dump + `e229_shell_decay.py`, letters ≤ 30, depth ≤ 7; night loop N1, 2026-12-20).

Entries are the mean of f_r over the depth-r cosets in shell s = v₃(g₀+1). A star marks the coset that contains −1 (s = r−1).

| θ = ½ | r = 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|
| s = 1 | 0.01008\* | 0.00405 | 0.00147 | 0.000497 | 0.000159 | 0.000052 |
| s = 2 | | 0.00727\* | 0.00327 | 0.00173 | 0.000508 | 0.000161 |
| s = 3 | | | 0.00584\* | 0.00276 | 0.00148 | 0.000809 |
| s = 4 | | | | 0.00490\* | 0.00238 | 0.00127 |
| s = 5 | | | | | 0.00415\* | 0.00207 |
| s = 6 | | | | | | 0.00354\* |

Reading:
- **Degenerate value.** D_s = f on the −1 coset, i.e. the starred diagonal. It decreases slowly in s, by a factor of about 0.84 per shell.
- **After the shell.** The next step costs about ×0.40–0.50. Then come about ×0.53 steps until roughly r ≈ 2s+1, then about ×⅓ per level (shell 1: 0.36, 0.34, 0.32, 0.33; shell 2: 0.53, 0.29, 0.32).
- **Empirical shell law (INFERENCE):** f_r(B ⊂ shell s) ≈ D_s · 2^{−(r−s−1)} for s+1 ≤ r ≤ 2s+1, and · 3^{−(r−2s−1)} beyond. It fits the expansion Δ = M₀ + 3^sζM₁ + O(3^{2s}): the degenerate parity structure survives until the 3^{2s} term, and after that the decay is generic, ⅓ per level.
- **θ = 0.6:** same pattern. Shell 1 ratios 0.34, 0.32, 0.33, 0.33; shell 2 ratios 0.52, 0.33, 0.33; shell 3 ratios 0.52, 0.53. The starred values are 0.0283, 0.0168, 0.0106, 0.0069, 0.0046, 0.0031.
- **Consequence if the law holds as a bound.**
  - It would read f_r(B) ≤ D·λ^{r−s−1} with λ ≈ 0.55 and D = sup_s D_s ≤ f₂ = 9w₃⁻. This is a bound on the mean per shell; a bound for most cosets would be needed.
  - Then NC_r ⊂ {s ≥ r − 1 − C(θ)}, with C(θ) = log(D/(1−A₂))/log(1/λ), up to the cosets above the mean.
  - Hence Haar(NC_r) ≲ 3^{−(r−C(θ))} → 0. **That is Lemma D′, with closing depth ≈ s + C(θ) and C(θ) → ∞ as θ → ½, the director's prediction.**
- What is missing:
  - (i) a proof of the shell decay;
  - (ii) control of cosets above the mean, e.g. via the max per shell or a Markov bound inside each shell.

**Shell lemma attempt (night loop N2, DRAFT; the gap is named at the end).**

*Setup.*
- On the minus half write g = −e^z. Shell s means v(z) = s; write z = 3^s ζ with ζ a unit.
- For a pair with exponent sequences A_i, B_i, put ε_i = (−1)^{A_i}, ε′_i = (−1)^{B_i} and D_i = B_i − A_i. Then
  Δ(z) = Σ_i 3^i[ε_i e^{−A_i z} − ε′_i e^{−B_i z}] = Σ_k (−z)^k M_k / k!,  with M_k := Σ_i 3^i(ε_i A_i^k − ε′_i B_i^k).
- M₀ = Σ 3^i(ε_i − ε′_i) is the degenerate (g = −1) collision function, and v(M₀) is the first index where ε ≠ ε′.
- *Averaging (PROVED, by definition):* E_{B ⊂ shell s} f_r(B) = 3^r Σ_{pairs} p p′ · μ_shell{z : pair charged on B_r(z)}, where charged means |Δ| ≤ 3^{−r} and |Δ′| ≤ 3^{−r} on the coset.

*Step 1 (PROVED). Charged ⇒ degenerate agreement on the first s digits.*
- If v(M₀) < s, then v(Δ) = v(M₀) < r, since every k ≥ 1 term has v ≥ s.
- From Δ′ = −M₁ + zM₂ − …, charged also forces M₁ ≡ 0 (mod 3^s), i.e. Σ_{i<s} 3^i ε_i D_i ≡ 0 (mod 3^s).
- These are 2 digit conditions per digit, one on parity agreement and one on D_i mod 3. Each costs ≤ κ = Σ_j q_j² (letters mod 6), so the weight is ≤ κ^s and 3^s κ^s = λ₁^s. This is the "Λ^s" factor, with Λ = λ₁ = A₂(1+θ⁶)/(1−θ⁶).

*Step 2 (PROVED when v(M₂) = 0). The coset digits pin ζ.*
- As a function of ζ, Δ′(3^sζ) = −M₁ + 3^sζM₂ − 3^{2s}ζ²M₃/2 + … has difference quotient 3^s(M₂ + O(3^s)), using v(3^{sk}/k!) ≥ s+1 for k ≥ 2.
- If M₂ is a unit, Δ′ is a 3^{−s}-similarity in ζ. Then {ζ : v(Δ′) ≥ r} is one ball, of relative measure ≤ (3/2)·3^{−(r−s)}.

*Step 3 (PROVED for r ≤ 2s, given Steps 1–2). The window s < r ≤ 2s.*
- The ζ-dependence of Δ enters only through 3^sζM₁, which has v ≥ 2s ≥ r.
- So Δ ≡ 0 (mod 3^r) forces M₀ ≡ 0 (mod 3^r): ε agrees on r digits. The r − s extra digits cost ρ₀ = π² + (1−π)² each.
- Combining: E_shell f_r ≲ 3^r · κ^s ρ₀^{r−s} · 3^{−(r−s)} = λ₁^s ρ₀^{r−s}. **The predicted per-level ratio in the window is ρ₀**: 5/9 = 0.556 at θ = ½ and 0.531 at θ = 0.6. Observed: 0.53–0.55 and 0.52 (VERIFIED table above). The mechanism matches.

*Step 4 (INFERENCE). Beyond r = 2s.* The Δ digit becomes ζ-dependent and generic. Each level costs one digit condition, observed at ⅓ per level.

*Step 5 (PROVED given Steps 1–3 for all pairs). Lemma D′ follows from a shell bound E_shell f_r ≤ C λ₁^s ρ₀^{r−s}.*
- By Markov inside each shell, Haar(NC_r) ≤ Σ_s 3^{−s} min(1, Cλ₁^sρ₀^{r−s}/(1−A₂)).
- The summand is ≤ (λ₁/(3ρ₀))^s ρ₀^r. Since λ₁/(3ρ₀) ≤ 1.032/1.667 < 1 for θ ≥ ½, the sum is O(ρ₀^r + 3^{−r/2}) → 0.
- So the crude λ₁ > 1 does not matter.

*Where it fails: the named gap (W_D).*
- Step 2 needs v(M₂) = 0. But M₂ ≡ −ε₀ d(a+b) (mod 3), and every pair charged at depth 2 has 3 ∣ d, so **v(M₂) ≥ 1 for all of them**.
- For μ := v(M₂) ≥ 1, ζ is pinned only mod 3^{r−s−μ}. Gaining back the 3^μ needs μ further digit conditions, each ≤ κ. The crude product is (3κ)^μ = λ₁^μ, which is > 1 at θ = ½, so it does not close.
- What is needed: the M₂ digit conditions are not independent of the M₁ and M₀ conditions already paid for, since they share the same D-walk. **Missing lemma: weight{pairs : v(M₂) ≥ μ, Step 1 and window conditions} ≤ C c^μ (weight without the M₂ condition), with 3c < 1/ρ₀** (or any bound that sums).
- Numerically the full decay is clean (×0.53 per level), so the gap looks like bookkeeping. It is still open. Next: tabulate the distribution of v(M₂) on charged pairs.

**Correction to Step 5's scope (PROVED, 2026-12-20).**
- For D′ the window r ≤ 2s is never needed: the shells with s ≥ r/2 have total Haar mass O(3^{−r/2}) anyway.
- By dominated convergence on Σ_s 3^{−s} min(1, E_s f_r/(1−A₂)), **D′ ⟸ for every fixed shell s, E_{shell s} f_r → 0 as r → ∞.**
- So the regime that matters is r > 2s (Step 4, still INFERENCE), and the bulk shell s = 1 carries the real difficulty.

**The −1 coset: exact pair chain, CONJ M, and a critical θ_c = 0.50024 (2026-12-20; e234–e237).**

*Exact formula at −1 (PROVED, short derivation; VERIFIED).*
- Take g₀ = −1 as the representative of B_r(−1), with g₁ = g₀(1+3^{r−1}). Then c_x = (−1)^x[−x + 3^{r−1}T(x)] mod 3^r, where T(x) = x(x+1)/2. So
  Y_w ≡ Σ_{i<r} 3^i ε_i and D_w ≡ −Σ_{i<r} 3^i ε_i A_i + 3^{r−1} ε₀ T(A₀) (mod 3^r).
- By `BetTorsion.signed_inj` (LEAN), a collision forces ε_u = ε_v on r digits. What remains is a digit-by-digit carry condition on the difference walk D_i = B_i − A_i (even steps).
- Normalized carry c̃ = ε_i c_i. At digit i < r−1 the chain requires 3 ∣ c̃ + D and then moves c̃′ = (−1)^x(c̃ + D)/3, D′ = D + (y − x). At digit r−1 it requires c̃ + D + ε_{r−1}ε₀(T(a) − T(b)) ≡ 0.
- So φ_r := f_r(B_r(−1)) = 3^r × (survival weight of this chain). The states are (c̃, D, sign), about 10⁵–10⁶ of them, against the 3^{2r} states of e224.
- e235 reproduces e224 **to every printed digit** at r = 2..7 and θ = 0.3, ½, 0.6 (for example φ₇(½) = 0.003540, φ₇(0.6) = 0.003060).

*CONJ M (VERIFIED in 34/34 cases, e236): the −1 coset maximizes f_r over all depth-r cosets of the minus half.*
- Tested at θ ∈ {0.3, 0.45, 0.5, 0.501, 0.55, 0.6, 0.7, 0.9} and r = 3..6 (r = 7 at ½ and 0.6). No violation.
- The runner-up is always the neighbouring shell s = r−2. The ratio runner-up/φ_r is ≈ 0.6 at θ ≈ ½, 0.82 at 0.6, 0.94 at 0.7, and 1.000 at 0.9, so the margin is thin at large θ.
- Heuristic: z = 0 (g = −1) is the identity of the parameter group and the torsion point, where collisions are most degenerate.

*φ_r to depth 25 (e235, letters ≤ 30, |D| ≤ 300, dropped mass ≤ 10⁻⁷²).*

| θ | per-level ratio at r = 5, 10, 15, 20, 25 | A₂ | ρ₀ |
|---|---|---|---|
| 0.5 | 0.838, 0.870, 0.910, 0.950, 0.978 | 1 | 0.556 |
| 0.501 | 0.836, 0.868, 0.908, 0.948, 0.976 | 0.9973 | 0.555 |
| 0.51 | 0.815, 0.849, 0.890, 0.930, 0.955 | 0.9735 | 0.553 |
| 0.6 | 0.652, 0.689, 0.721, 0.740, 0.749 | 0.75 | 0.531 |
| 0.8 | 0.510, 0.510, 0.510, 0.509, 0.509 | 0.333 | 0.506 |

- The empirical rate is ≈ max(λ(θ), ρ₀), with λ from the renewal below.
- At θ = 0.501, φ₉ = 0.002606 < 1 − A₂ = 0.002665, so **the −1 coset closes at depth 9**. Depth 7 is certified-fail, as found before.
- **2026-12-22 (e348 at θ = 0.501, depth 9): the whole minus half closes.** It is partitioned into 27 certified-closing cosets (depths 4–9; min margin 5.4e−5; independent recomputations agree to ≤ 3e−14). So at θ = 0.501, given Theorem A_r, a.e. g ≡ 2 mod 3 has an L² density: PROVED (paper), computer-assisted (float64), single θ, not LEAN. This replaces CONJ M at depth 9 by computation (LOG 2026-12-22).

*Exact first-order overlaps at −1 (PROVED, by direct check), and the renewal.*
- Example: u = (1, 10, x, w), v = (7, 2, x+2, w). The parities agree, D = (6, −2, 0, 0, …), Σ3^iε_iD_i = −6 + 6 = 0, and T(1) ≡ T(7) (mod 3). So the pair is charged on B_r(−1) for **every** r, and its identical tails contribute 3^r(Σp²)^{r−3} ∝ A₂^r.
- In general, the "tied" state (c̃, D) = (0, 0) has self-loop weight 3Σp² = A₂. Untied excursions return to it with weights g_j, where g_j = 3^j × the weight of first returns after j digits.
- Hence the tied mass grows at rate λ solving 1 = A₂/λ + Σ_j g_j λ^{−j}. **φ_r → 0 geometrically iff A₂ + G(1) < 1**, where G(1) = Σ g_j, given that the untied survival rate is < 1 (observed: the excursion mass·3^J at J = 120 is ~10⁻¹²). The renewal step is standard; the untied-rate premise is INFERENCE.
- e237 (J = 120): G(1) = 0.000643 (½), 0.000652 (0.501), 0.000736 (0.51), 0.00217 (0.6), 0.0064 (0.8). Most of it comes from returns at j = 3, e.g. the example above.
- **Critical value θ_c = 0.500242 (VERIFIED, bisection):** A₂ + G(1) = 1.000005 at 0.50024 and 0.999979 at 0.50025.
  - For θ ∈ (½, θ_c), λ > 1 and φ_r → ∞ (INFERENCE from the renewal): the −1 coset never closes.
  - For θ > θ_c, λ < 1.

*Long-depth confirmation (VERIFIED, e235 to r = 300).*
- The per-level ratio settles at 1.0006 (θ = ½), 1.0004 (0.5001) and 0.9996 (0.5004). The renewal predicts 1.00064, 1.00038 and 0.99958.
- At θ = ½, φ_r turns up: 7.13·10⁻⁴ (r = 50), 7.36·10⁻⁴ (100), 8.36·10⁻⁴ (300).
- The computed φ_r is a lower bound, since truncation only drops paths. So the growth below θ_c is robust even where the truncation-error column is useless (r > 160).

*Barrier lemma (asymptotic part PROVED on paper, given the −1 chain; e238 Fractions check; fresh-agent audit: holds with fixes, applied).*
- Let τ_r be 3^r times the weight of first-letter pairs with T(a) ≡ T(b) (mod 3) that are tied at digit r. Two disjoint path families end tied: an x = y step from tied, and a length-3 excursion. Hence τ_r ≥ A₂τ_{r−1} + g₃τ_{r−3}, and φ_{r+1} ≥ 3τ_r.
- Closed form, from the excursion δ₁ = 6k, δ₂ = −6k ∓ 2k, δ₃ = ±2k, with the sign set by the parity of x₂:
  **g₃(θ) = 54(1−θ)⁴ / ((1+θ)²(1−θ⁴)) · [θ¹⁸/(1−θ¹⁶) + θ¹²/(1−θ¹²)].**
  It agrees with the chain: 3.968·10⁻⁴ (½), 1.416·10⁻³ (0.6), 4.170·10⁻³ (0.8). The wrong variant without the x₂-odd branch gives 6·10⁻⁶ and fails.
- If A₂ + g₃ > 1, the Perron root of λ³ = A₂λ² + g₃ exceeds 1. Since τ₂, τ₃, τ₄ > 0, φ_r → ∞.
- With exact rational sign tests: **for every θ ∈ (½, θ₃), θ₃ = 0.50014917, φ_r → ∞ (PROVED), hence sup_B f_r(B) → ∞.** ("Tied at digit r" means the state after letter r, having passed digit conditions 0..r−1.)
- "The −1 coset never closes at any depth" needs inf_r φ_r ≥ 1 − A₂, not just φ_r → ∞. This part is **VERIFIED (float, r ≤ 300)**: min φ_r ≈ 7.05·10⁻⁴ at θ = 0.5001 (around r = 46), against 1 − A₂ ≤ 4.0·10⁻⁴ on (½, θ₃]. The audit's independent chain gave the same. A certified version would bound φ_r directly for r ≤ R and use the renewal beyond R; not done.
- Consequence (PROVED part): on (½, θ₃) no single depth can certify the whole minus half eventually, since f_r(B_r(−1)) is unbounded.
- The full renewal (all g_j, certified lower bound, float standard) pushes this to 0.500242.
- **Upgrade (2026-12-25; e393, e394; two fresh reviews HOLD WITH CAVEATS; LOG 2026-12-25).**
  - **φ_r → ∞ for every θ ∈ (½, 0.50024] (PROVED, computer-assisted, given the −1 chain formula).** e393 shows A₂ + G_low > 1 there. G_low uses letters ≤ 16 and excursions ≤ 60, float64 with a proven Higham bound, and an adaptive interval grid in exact Fractions. The crossing is in (0.500241978, 0.500241983).
  - **A₂ + φ_r ≥ 1 for every r ≥ 2 on the same range (PROVED, computer-assisted).** This is e394: a truncated chain for r ≤ 150, then the renewal-window tail T_r ≥ min_{(R−60, R]} T. So the VERIFIED "never closes" bullet above is now certified, on (½, 0.50024] rather than (½, θ₃].
  - **Scope (CORRECTION from review).** This rules out only finite, uniform-depth coset certificates on the minus half. Lemma D′ needs only Haar(NC_r) → 0, and one never-closing coset of measure ~3^{−r} does not block it.
  - The other side, that the −1 coset closes for θ > θ_c, still needs untied rate < 1 (CONJ below). So θ_c is proved **one-sided** only.
  - **Closing side (2026-12-25, e398; fresh review HOLDS WITH CAVEATS): for every θ ∈ [0.50025, 0.9], φ_r → 0 geometrically (PROVED, computer-assisted, given the −1 chain formula).**
    - Method: a robust residue certificate for the full chain, tied state included: max over lifts mod 3⁴ of the one-step sum on residues mod 3³, with θ-interval envelope weights and a closed-form tail. The robust rate equals the renewal Perron rate λ to 9 digits.
    - So the −1 coset closes at a finite (non-uniform) depth for θ ≥ 0.50025 and never closes for θ ≤ 0.50024: **the −1 threshold is two-sided in (0.50024, 0.50025)** on θ ≤ 0.9. This supersedes the one-sided line above (CORRECTION of status, not of content).
    - It also proves the "untied survival rate < 1" premise of the renewal bullet on [0.50025, 0.9]. At θ ≤ θ_c that rate remains CONJ.

*Structure of the −1 chain (2026-12-25; e388–e392; fresh review HOLDS WITH CAVEATS, corrections applied; LOG 2026-12-25).*
- **Note:** the T-twist is vacuous for r ≥ 2. Digit 0 forces a ≡ b (mod 6), hence T(a) ≡ T(b) (mod 3). So the condition "T(1) ≡ T(7) (mod 3)" in the example above is automatic.
- **Defect coordinates (PROVED, algebra).** Put n = 4c + D and k = n/3 at passing states. The odd branch is k ↦ (d − k)/3; the even branch is k ↦ (k + 2D + d)/3; and D ↦ D + d. The reachable chain lives on {D even, c even}, an invariant set; the c-odd sector is unreachable and faster.
- **Locks (PROVED).** k = 0 (c = −D/4) is fixed by equal odd pairs, with rate κ₀ = 3(1−θ)²/(1−θ⁴) (0.8 at ½). k = D (c = D/2) is fixed by equal even pairs, with rate 3Σ_{x even}p_x² (0.2 at ½). At g = −1 the odd lock is a pair whose letter sums differ by D and whose later letters are equal and odd: the alternating tail D·Σ(−3)^i = D/4 is cancelled by the prefix.
- **Untied rate.** It is 0.821918 at ½ (exact spectral radius on the reachable sector, stable in the box and the letter cap) and 0.618 at 0.6. That is 1.027·κ₀ at ½, so κ₀ is a strict lower bound (VERIFIED; PROVED as a lower bound).
- **Depth lemmas (PROVED).** Let m = min(v₃k, v₃(k − D)). Equal letters never increase m, and one parity strictly decreases it; m ≥ j forces max(|k|, |D|) ≥ 3^j; and every transition satisfies m(s′) ≤ v₃(k + D).
- **Obstruction to a certificate (PROVED).** The reachable states (2, −2 + 8·3^u) have depth 0 and reach the depth-u lock with weight κ₀θ². So no potential that is a function of m certifies a rate < 1 on the infinite chain. These states carry superexponentially small Perron weight from v₃(k + D) ≥ 3 on (VERIFIED, e392b). So "untied rate < 1" stays **CONJ** (VERIFIED 0.82): an equidistribution/localization statement, W_D in miniature.
- **Equal-run lemma (PROVED, e395; review HOLDS WITH CAVEATS).** With D fixed, E_t ≤ (t+1)^{v₃D}·κ₀^t. This is tight only at v₃D = 0. The data suggest E_t ≈ 1.25^{v₃D}·κ₀^t (CONJ).
- **Optimal potential (VERIFIED, box lower bounds, e396).** ω = Σρ^{−t}E_t at θ = 0.501, ρ = 0.9. It grows about ×1.1–1.2 per 3-adic level on locks (polynomial in |D|) and grows along the obstruction family at depth 0. So the certificate must count 3-adic near-coincidences of D globally; it cannot be a function of the depth.

*Consequences.*
- (Conditional, PROVED given the premises.) **CONJ M + (φ_r → 0) ⇒ for each θ > θ_c, every coset closes at one finite depth, so (given Theorem A_r) a.e. g on the minus half has an L² density.** This would move Theorem A's threshold from 0.503973 to 0.50024.
  - At θ = 0.501 it needs CONJ M only at depth 9.
- (Barrier, INFERENCE.) The route "−1 is the worst coset" **cannot reach ½**. On (½, θ_c) the exact first-order overlaps at −1 make the worst coset supercritical. For θ ∈ (½, θ_c] the a.e. theorem must come from per-shell D′ (the closing depth in shell s grows with s), not from a uniform closing depth.
- The obstruction is the minus-half analogue of Wall W+ (exact additive overlaps at g = 1), but its weight is tiny (G ≈ 6·10⁻⁴), which is why θ_c − ½ is only 2.4·10⁻⁴.

**Mechanism for D (INFERENCE, partly DRAFT).**
- *Nesting.* If an (r+1)-pair is charged on a child coset B′ ⊂ B, then its r-truncation is charged on B.
- *Two conditions per level.* The new letters x, y, appended after partial sums T and S, enter only at digit r. They must satisfy:
  - D1: c₁ + (−1)^{T+x} − (−1)^{S+y} ≡ 0;
  - D2: c₂ + [−(T+x)(−1)^{T+x} + (S+y)(−1)^{S+y}] ≡ 0 (mod 3).
  This is one parity condition and one mod-3 condition. Heuristically it costs 1/6, so the ratio is 3/6 = ½; the observed ratios are 0.46–0.51.
- *The uniform one-step bound fails.* The worst state (T ≡ S mod 6, c₁ = c₂ = 0) passes with probability Σ_j q_j², where q_j = P(x ≡ j mod 6). This gives E f_{r+1} ≤ λ₁ E f_r with λ₁ = A₂(1+θ⁶)/(1−θ⁶), checked exactly by enumerating all states. λ₁ < 1 only for θ > 0.51365, which is worse than Theorem A.
  - The excess over A₂ comes from letters x ≠ y with x ≡ y (mod 6). Their difference shows up only at digit r + 1 + v((x−y)/6) + …, where it meets a coset digit.
  - **Attack line:** a k-step window with letters taken mod 2·3^k should give λ_k → A₂ < 1 for every θ > ½. That would prove D.

## 6. The plus half (g ≡ 1 mod 3): barrier, DRAFT depth 3, wall

### 6.1 B+ (barrier, PROVED)

**Statement.** For g ∈ C(+,k) and m ≥ k+2, T1 and T2 force R_m(g) = R^{T3}_m(g) ≤ 9w₃⁺Q_{m−2}(g). Here w₃⁺ is the weight of {3|d ≠ 0, d/3 ≡ u₁ − v₁ mod 3}.

**Consequence.** L0 gives R_m ≥ (1−A₂)Q_{m−1} ≥ (1−A₂)Q_{m−2}. Hence **A₂ + 9w₃⁺ ≥ 1 for every θ**, so the depth-2 closure cannot work on the plus half.
- Table: 1.247 at θ = ½, 1.026 at 0.8, 1.0003 at 0.98.
- The reason is structural. On the plus half every transversal collision ball sits at g = 1, so after localization T1 and T2 contribute nothing, and all of R_m is CS-bounded mass. The 2-digit additive coincidences a + 3u₁ ≡ b + 3v₁ (mod 9) carry it all.

### 6.2 T3+ (DRAFT derivation; the formula is VERIFIED numerically)

**Statement.** On the class-1 cosets z ≡ 3w₀ (mod 9), i.e. g ≡ 4 (w₀ = 1) or 7 (w₀ = 2) mod 9, the quotient of Ψ is constant mod 27 and equals

  κ = d + 24(u₁−v₁) − 18w₀(u₁² − v₁²) + 18(u₂ − v₂) (mod 27).

- Derivation: DQ carried one digit further. Within a coset of 9Z₃ the factors (e^x − 1)/x and log(1+x)/x are ≡ 1 mod 9, e^{−u₁z′} ≡ 1 − 3u₁w₀ (mod 9), and W ≡ 4 (mod 9).

**Consequences.**
- If κ ≡ 9·unit: Ψ is a 1/9-similarity on the coset, and each pair contributes ≤ 81·3^{−m} relative to the coset.
- If κ ≡ 0: CS with 27Q_{m−3}.
- The class-1 closure needs A₂ + 27w₄⁺(w₀) < 1 on both cosets.

**Check** (`e220 t3`: 300 random pairs, m = 7, both class-1 cosets, 243 residues each):

| predicted type | (pair, coset) cases | colliding residues per case | prediction |
|---|---|---|---|
| T1 / T2 | 174 | always 0 | 0 |
| T3 | 295 | 0 or 9 | 0 or 9 |
| T4 (κ ≡ 0) | 131 | 0, 27, 54, 81 | unconstrained |

No violations.

**The depth-3 closure FAILS.** A₂ + 27w₄⁺ is 1.258 / 1.277 (the two cosets) at θ = ½, 1.136 / 1.148 at 0.6, 1.026 / 1.027 at 0.8, and 1.0016 at 0.95. That is essentially the depth-2 value, so the extra digit gains nothing.

Deeper classes C(+,k), k ≥ 2, need their own expansion. Their low digits are governed by the "additive" law Σ3^{l−1}a_l (g → 1 limit: (Y_g + ½)/log g → −Σ_i 3^i S_{i+1}).

### 6.3 Wall W+ (first named wall of Bet 2′)

**Mechanism (INFERENCE, consistent with the r = 2, 3 numbers).** At g → 1 the family degenerates to the *additive* IFS y ↦ a + 3y. In the z-expansion F ≈ z·D, with D ∝ Σ_l 3^{l−1}(a^u_l − a^v_l).
- The additive IFS has **exact overlaps**. Example: (1,2,…) and (4,1,…), since 1 + 3·2 = 4 + 3·1. Others: (1,6)/(4,5) and (2,3)/(5,2). (Audit 2026-12-19: the earlier example (1,6)/(2,3) was wrong under the convention a₁ + 3a₂.)
- For a pair with D = 0 in Z, the first-order coset quotient vanishes **at every depth r**. So the CS-bounded weight 3^r w_{r+1}⁺ never falls below the weight of these exact additive coincidences, and every depth-r closure of this kind fails, as at r = 2 (proved, B+) and r = 3 (numerics).
- On the minus half the sign ε^{S} breaks these coincidences. That is why 9w₃⁻ is tiny there (0.010 at θ = ½).

**Wall W+.** A **second-order transversality** in g on the plus half is needed: control of Ψ ≈ z²·M₂ + … (M₂ = Σ3^i((S^u)² − (S^v)²)) for pairs whose additive first difference vanishes. This is a "double zero at g = 1" problem, the 3-adic analogue of the double-zero condition defining Solomyak's transversality constant α(𝓑_Γ) (SOURCED via Baker, Thm 2.1).
- Equivalently, some genuinely averaged input beyond CS is needed for those pairs, in the spirit of Peres–Solomyak, where the λ-integral is used for every pair.
- **CONJ** (supported by the numerics): sup_m E_{C(+,1)} R_m < ∞ for every θ > ½. Exact class averages: 0.7187 at θ = ½, 0.923 at 0.55, 1.142 at 0.6, 1.6045 at 0.7, 2.0787 at 0.8. Flat to 4 digits for n = 5..9 only at θ ≥ 0.7; at θ = ½ it goes 0.7146 → 0.7187 and at 0.55 0.9205 → 0.9231 (audit correction).

## 7. Z₃ against R: what is easier, what is harder

**Easier.**
- **Exactness.** Transversality is an *isometry or similarity statement*, not an inequality with constants. Collision sets are single balls, and their Haar measures are exact (T1, T2).
- **No transversality interval.** T1 holds for *all* g in a half. On R, δ-transversality is restricted to intervals such as Solomyak's [½, 2^{−2/3}] (SOURCED, Varjú §2.3).
- **Exact factorization.** Y_{wx} − Y_{wy} = 3^{|w|}g^{−S(w)}(Y_x − Y_y), with a unit factor (L2). The first-difference structure costs nothing.
- **Compact, discrete parameter space.** Haar on the compact group Z₃^× with the log isometry, and Q_n depends only on g mod 3^n. So E_g Q_n is an exact finite average over 2·3^{n−1} units, and can be computed exactly.

**Harder.**
- **No fixed class of power series.** g enters through g^{−S} with unbounded exponents S. The z-derivative of Y is 1-Lipschitz, but its leading term is −ω₁ε^{ω₁}. When 3 | d, transversality is *locked* by whole digits.
  - The degeneracy is digit arithmetic (classes of letters mod 3^r, additive coincidences Σ3^{l−1}d_l ≡ 0), not an analytic double zero.
  - The required depth grows, and beyond depth 2 the quotient depends on g (§6.2).
- **The atom at g = 1.** All pairs collide at g = 1, and every transversal collision ball on the plus half sits there. So averaging over g buys nothing at depth ≤ 2 on that half (B+). The support also shrinks near 1 (L3).
- **The order of g mod 3^n.** ord(g mod 3^m) = 3^{max(m−k,0)} on C(+,k), and twice that on C(−,k) (for g ≠ ±1).
  - Letters a ≡ a′ mod ord give the same map mod 3^m. The cost is θ^{ord}, negligible for fixed k.
  - Deep classes have small ord and many fold coincidences, which is the same as the support shrinking.
  - LTE (v₃(g^d − 1) = v₃(z) + v₃(d)) is what makes the obstruction depend on letter residues mod 3^r.
- **No real-analytic tools.** The Erdős–Kahane and Fourier-decay parts of Shmerkin–Solomyak have no analogue yet. Here they would only be needed for the stretch goal (a.c. for θ > θ₁).

## 8. Numerics (e220; raw output in experiments/data/e220_bet2p.txt)

**Validation.** The FFT/discrete-log push-forward with exact letter folding agrees with brute force to 2e−15 (n ≤ 4, 12 values of g, 5 values of θ). Q₁(2) = 5/3 and Q₂(2) = 15/7 at θ = ½ (Pratiher's c₁, c₂).

**Exact averages over all 13122 units mod 3^9.** R_n is shown at n = 9.

| θ | A₂ | E_all R₉ (growing) | E_{G₁}R_n, n = 5..9 | E_{G₁}Q₉ | E_{G₃}R₉ | Q₉(2) |
|---|---|---|---|---|---|---|
| 0.50 | 1 | 3.70 (+0.38/level) | 0.5924 → 0.5944 | 7.17 (linear) | 1.209 (slowly rising) | 5.398 (linear, +0.466) |
| 0.55 | 0.871 | 4.25 | 0.7394 → 0.7407 | 4.632 | 1.424 | 3.251 |
| 0.60 | 0.750 | 4.85 | 0.8956 → 0.8963 | 3.464 | 1.664 | 2.343 |
| 0.70 | 0.529 | 6.17 | 1.22586 → 1.22596 | 2.6035 | 2.2086 | 1.7426 |
| 0.80 | 0.333 | 7.60 | 1.56802 → 1.56803 | 2.3520 | 2.8063 | 1.57576 |

**Class averages at n = 9.**
- R(C(+,k)) ≈ 3^{k−1}·R(C(+,1)). At θ = 0.8: 2.079, 6.243, 18.755, 56.33. At θ = ½ the deeper classes are still rising.
- R(C(−,k)) grows ≈ ×1.6 per k. At θ = ½: 0.470, 0.783, 1.310, 2.193. Summable against 3^{−k}.

**Monte Carlo at N = 11** (500 random units mod 3^11).
- E_{G₁}R_n at n = 9, 10, 11:
  - θ = ½: 0.5941, 0.5940, 0.5941 (standard error 0.008);
  - θ = 0.55: 0.7392 (s.e. 0.010);
  - θ = 0.8: 1.5635 (s.e. 0.028).
- Flat through n = 11. On G₁ it agrees with the exact mod-3^9 values within the standard error.
- The sample never hits g ≡ 1 mod 3^n, so its E_all columns miss the T1 mass that sits there. That is expected.

**Verdict (VERIFIED, n ≤ 9 exact, n ≤ 11 MC).** As (T_G) predicts:
- the localized averages look **bounded in n for every θ > ½ tested** (numerical evidence, not VERIFIED convergence), with R flat to 4–6 digits from n ≈ 5 for θ ≥ 0.6 and still drifting slowly at θ ≤ 0.55;
- at θ = ½ they **grow linearly**.

The unlocalized averages grow, as L3 says they must.

**Caveats.**
- n ≤ 9 is small.
- At θ = ½ the deeper classes (k ≥ 3) are still drifting, but they carry weight 3^{−k}.
- The transversality *prediction* is proved only for the 3 ∤ d part (exact match) and for the minus half (Theorem A bound, satisfied with a 2% margin at θ ≥ 0.7).

## 9. Lemma ledger

| id | statement | status |
|---|---|---|
| L0 | Q_n increases; sup Q_n < ∞ ⟺ L² density | PROVED (standard) |
| L1 | sup_n E_G Q_n < ∞ ⇒ L² for a.e. g ∈ G | PROVED |
| L2 | Q_n = A₂^n + ΣA₂^{n−m}R_m, per g; first-difference factorization | PROVED (= generic E4g, per g) |
| L3 | E_all Q_n ≥ n+1; localization necessary | PROVED; VERIFIED |
| (T^pair) unweighted | false (LTE locking) | PROVED |
| E, DQ, (★) | exp/log facts; difference quotients mod 3, mod 9 | PROVED |
| T1 | 3 ∤ d: Ψ isometry; collision set = one ball; plus-half ball at g = 1 | PROVED; VERIFIED (exact) |
| T2 | 3 \| d, σ ≢ 0: 1/3-similarity; collision measure 3^{−(m−2)} or 0 | PROVED; VERIFIED (exact) |
| Z | minus-half non-colliding types | PROVED; VERIFIED |
| CS | R^{T3} ≤ 9w₃Q_{m−2} | PROVED; VERIFIED |
| **Thm A** | ρ₋(θ) < 1 (θ > 0.50397) ⇒ a.e. g ≡ 2 (3) has an L² density, E‖f_g‖² ≤ B(θ) | **PROVED (paper)**; fresh adversarial audit 2026-12-19 found no error (independent script, T1/T2/Z brute force at m = 6, recursion checked m = 2..6). The threshold is a numerical root; monotonicity of ρ₋ only on a grid |
| DQ_r | depth-r classification on cosets mod 3^{r−1} (similarity / never / charged) | PROVED (paper, 2026-12-20, see the status update after the proof; this row said "DRAFT sketch" until 2026-12-22); VERIFIED (e223: r = 3, 4; 0 BAD; wrong variant fails 426×; 2026-12-22 audit extension r = 5: 0 BAD of 6384 pairs, r = 6: 0 BAD of 2357, case (iii) untested at r ≥ 6) |
| Thm A_r | per coset: E_B Q_m ≤ A₂E_BQ_{m−1} + f_r(B)E_BQ_{m−r} + c_B; A₂ + f_r(B) < 1 ⇒ L² a.e. on B | PROVED (paper, given DQ_r) |
| Reduction | Lemma D ⇒ for a.e. g ≡ 2 (3), L² density for every θ > ½ | PROVED (given A_r) |
| **Lemma D** | coset average E_B f_r → 0 for θ > ½ | **CONJ**; VERIFIED r ≤ 5 (ratio ≈ 0.47/level at θ = ½); the uniform one-step bound gives θ > 0.51365 only |
| B+ | depth-2 closure impossible on the plus half: A₂ + 9w₃⁺ ≥ 1 | PROVED |
| T3+ | class-1 cosets: quotient ≡ κ (mod 27) | DRAFT derivation; VERIFIED (300 pairs, 0 violations) |
| depth-3 closure on the plus half | A₂ + 27w₄⁺ ≥ 1.0016 for θ ≤ 0.95: fails | VERIFIED (numbers); mechanism (exact additive overlaps) INFERENCE |
| θ = ½, all g ≠ ±1 | no L² density (E7g transfer) | DRAFT |
| W+ | plus-half averaged transversality at depth ≥ 3 | **first named wall**; CONJ (numerics support) |
| stretch | a.e. g gives a.c. for θ > θ₁ | CONJ, untouched |

## 10. Literature

- **SOURCED** (this session, via web fetch of the ar5iv HTML). P. Varjú, *Recent progress on Bernoulli convolutions*, arXiv:1608.04210. As read:
  - Thm 2.6 (Solomyak): L² density for a.e. λ ∈ (½,1);
  - §2.3: the transversality interval [½, 2^{−2/3}], "no more than a single zero" is essential, and the criterion P(|ΣX_jλ^j − ΣX′_jλ^j| < r) ≤ Cr ⇒ L² density, with Peres–Solomyak cited for details;
  - Thm 4.10 (Shmerkin): the exceptional set has Hausdorff dimension 0;
  - no λ > Σp² threshold is stated there.
- **SOURCED** (this session, partial HTML). S. Baker, arXiv:1901.07875, Thm 2.1 as quoted: L² density for a.e. λ ∈ (1/l, α(𝓑_Γ)), where α is defined via double zeros g(λ) = g′(λ) = 0. The rest of the paper was not read.
- **from memory / bibliographic only:**
  - Solomyak, Ann. Math. 1995;
  - Peres–Solomyak, Math. Res. Lett. 3 (1996) 231–239. The citation was confirmed by search; the text was not read.
  - The biased Bernoulli threshold λ > p² + (1−p)² for a.e.-λ L² density.
  - Shmerkin–Solomyak 2016. Project-SOURCED in gc_attack_C.md, not re-read this session.

## 11. Next steps (no queue; one item at a time per workstream rules)

0. (2026-12-19) Prove Lemma D (§5b): a k-step window, letters mod 2·3^k, aiming at λ_k → A₂. This is the only step left for the sharp minus-half theorem.
1. ~~Fresh-agent audit of DQ, T1, T2, CS and Theorem A~~: done 2026-12-19, clean. Still open: a symbolic closed form of ρ₋(θ), with an exact rational check of the root bracket [0.5039, 0.5040].
2. W+: write the second-order (z²) expansion of Ψ for exact-additive-overlap pairs on the class-1 cosets, and test whether the averaged collision mass of those pairs is O(3^{−m}).
3. ~~Depth-3 refinement on the minus half~~: done for every depth r (§5b). Uniform in the coset it gives only θ\*_5 ≈ 0.503; per coset it reduces the sharp result to Lemma D.
4. Wall W+.

## 5c. Orders (13) item 2: the sharp gap, time-boxed; result NO, so the wall is recorded (2026-12-20)

**2a (PROVED).** At g = −1 the pair recursion is pure parity agreement. By `BetTorsion.torsion_collide` (LEAN), together with the elementary step of increments plus independence, the per-level collision probability is ρ₀ = π² + (1−π)², with π = 1/(1+θ). Hence
  **λ_deg(θ) = 3ρ₀ = 3(1+θ²)/(1+θ)²**, so λ_deg(½) = 5/3 and λ_deg(½)/3 = 5/9 = 0.5556.

**2b (VERIFIED, e239; e224 dumps, letters ≤ 30).** Per-level ratio of E_B f_r:

| θ | ratios at r = 3..7 | λ_deg/3 | √(ρ₀/3) |
|---|---|---|---|
| 0.5 | 0.508, 0.460, 0.468, 0.398, 0.441 | 0.556 | 0.430 |
| 0.501 | 0.508, 0.460, 0.467, 0.398 | 0.555 | 0.430 |
| 0.6 | 0.505, 0.422, 0.429, 0.384, 0.405 | 0.531 | 0.421 |
| 0.9 | 0.460, 0.370, 0.368, 0.342 | 0.501 | 0.409 |

- **Answer: NO.** The averaged loss decays strictly faster than λ_deg/3, at every θ tested; at ½ the measured rate is 0.40–0.47 against 0.556.
- The ratios sit near √(ρ₀/3) (INFERENCE). That is the two-phase value: ×ρ₀ per level in the window s < r ≤ 2s, ×⅓ per level beyond, and shell weight 3^{−s}. The largest term has s ≈ r/2.
- So the averaged decay is *not* governed by the degenerate rate alone.

**2c not attempted (2d applies).** The proposed bound loss(s, r) ≤ C λ_deg^s A₂^{r−s} is *consistent* with all data, because it is weaker than what is observed. Proving it requires the same two missing pieces as before:
- the per-level decay beyond the window, r > 2s (Step 4 of the shell-lemma attempt), and
- the v(M₂) bookkeeping (gap W_D).

**Wall recorded (orders 13, 2d).** Lemma D / D′ remains CONJ. **The theorem stays Theorem A, θ* = 0.503973.** Dropped, per item 3: the worst-coset route and CONJ M (the §5b material is kept as a record).

## 5d. Lemma D reopened with a new mechanism: per-level jet randomization (2026-12-20, self-directed; e252, e253)

Why reopen: Lemma D is the single step between Theorem A (θ* = 0.503973) and the sharp statement "for a.e. g ≡ 2 (mod 3),
L² density ⟺ θ > ½". The 5c wall was about the degenerate-rate route; this is a different mechanism.

**Notation.** Pair difference Δ(z) = Y_{aω}(z) − Y_{bω′}(z) on the minus half (g = −e^z), first letters a ≠ b, a ≡ b (2).
Charged at depth r on B ⇔ Δ ≡ 0 and Δ′ ≡ 0 (mod 3^r) on B (the e224 signature (Y, D); D ≡ unit·Δ′ given the first condition).
Nesting (PROVED, one line): an r-pair charged on B has its (r−1)-prefix pair charged on the parent coset B′.
W_D fact: v(Δ″) ≥ 1 for every charged pair. Class j of a pair: v(Δ″(z₀)) = 1 + j. Y″_w = Σ 3^i A_i² g^{−A_i}.

**Lemma G (DRAFT proof; VERIFIED e253).** Let r ≥ 4, B′ a depth-(r−1) coset, B_d (d = 0,1,2) its children. Then
  (1/3) Σ_d f_r^{(0)}(B_d) ≤ ρ₀ · f_{r−1}^{(0)}(B′),  ρ₀ = (1+θ²)/(1+θ)²   (5/9 at θ = ½),
where f^{(0)} is f restricted to class-0 ("good") pairs.
- *Proof sketch.* Children differ by a shift t = 3^{r−2}d·(unit) of z₀. Two new digit conditions appear (digit r−1 of Δ and of Δ′).
  (i) Δ digit r−1: the shift contributes tΔ′ + O(t²Δ″), of valuation ≥ r, so it does not depend on d. The new deepest letters
  contribute (−1)^{A+x} − (−1)^{B+y} plus a carry fixed by the parent: pass probability ≤ max(ρ₀, π(1−π)) = ρ₀, π = 1/(1+θ).
  (ii) Δ′ digit r−1: the shift contributes tΔ″ = d·(unit)·3^{r−1} (class 0), plus O(t²Δ‴) of valuation ≥ r. So for every new
  letter pair exactly one d passes. Class is inherited (Δ″ mod 9 depends on two letters and z mod 9).
  Bookkeeping: mean_d f_r = 3^{r−1} Σ_{parent pairs} pp′ Σ_{x,y} p_x p_y Σ_d 1{pass} ≤ ρ₀ f_{r−1}. ∎
- *VERIFIED* (e253, letters ≤ 30, r ≤ 6, θ = ½): 39 parents, 0 violations, max ratio = 0.5556 = ρ₀ (tight, attained).
  W1 (⅓ in place of ρ₀) violated 20 times.
- Consequence: the good part decays at ≤ ρ₀ per level **on every coset**, not only on average. It is exactly the window rate
  of 5b Step 3, now explained for every r, not only r ≤ 2s.

**Lemma G_j (DRAFT, global form).** For class j and m ≥ 2j + 2 (+ shell offset s), E_shell f_{m+1}^{(j)} ≤ ρ₀ E_shell f_m^{(j)}.
- The coset digit z_{m−1−j} enters digit m of Δ′ with a unit coefficient (Δ″/3^{1+j}), does not enter any earlier condition
  (its contributions land at digits ≥ m), and does not change the class once m − 1 − j > j. So averaged over the shell it passes
  exactly ⅓ of the time, independently of the letters. Per-parent contraction fails for j ≥ 1 (the randomizing digit is already
  fixed in the parent), which is why only the shell average contracts. e253: max per-parent bad ratio 0.937 (θ = ½, r ≤ 6).

**Reduction (PROVED given G_j).** E f_r ≤ Σ_{j ≤ (r−2)/2} ρ₀^{r−2j−2} E f_{2j+2}^{(j)} + Σ_{j > (r−2)/2} E f_r^{(j)}.
So Lemma D (per shell) ⟸ **Gap W_D′:** Σ_j ρ₀^{−2j} E f_{2j+2}^{(≥ j)} < ∞ (then dominated convergence gives E f_r → 0).
- Crude bounds do not close W_D′. During the first j levels the three conditions (Δ, Δ′, Δ″ digits) on one letter pair have
  max-target probability ≈ Σp² (they are all met by x = y with zero targets), so the per-level factor is 3Σp² = A₂ (= 1 at ½),
  and λ₁ = 1.032 after; against ρ₀^{−2} = 3.24 this fails for every θ near ½ (A₂λ₁/ρ₀² ≈ 3.3 at 0.501).
- What the data say (e252): the class ≥ 1 share in shell 1 falls 0.30 → 0.21 → 0.12 → 0.13 (r = 3..6) and its mean decays at
  0.25, 0.20, 0.33 per level. So the obstruction is in the bound, not in the weights.

**CONJ S1 (VERIFIED r ≤ 7, θ = ½, 0.6; e224 dump).** E_{shell 1} f_r ≍ c(θ) 3^{−r}:
3^r·E f_r = 0.109, 0.119, 0.121, 0.116, 0.113 (θ = ½, r = 3..7) and 0.353, 0.363, 0.347, 0.346, 0.346 (θ = 0.6).
The random model (both words' (Y, D) uniform on 3^{2(r−1)} cells, a ≡ b mod 6 forced) predicts 9·w₆ = 0.095 and 0.220.
So the bulk shell behaves like a random 2D image, up to a constant factor; Lemma D needs only o(1). The max over shell-1
cosets satisfies 3^r·max f_r = 0.12, 0.22, 0.35, 0.42, 0.46 (growth slowing). The worst shell-1 coset for r ≤ 5 is the coset of g = 2.

**5d update: delay classes and the worst-case window (e254, e255).**
- e254 (brute-checked, 1.6e-11), θ = ½, shell 1, ratios r = 4→5 and 5→6: f⁽⁰⁾ 0.375, 0.319; f⁽¹⁾ 0.222, 0.326; f⁽≥²⁾ 0.137, 0.364.
  All classes decay at ≈ ⅓ in the bulk shell. In shell 2 the class-1 ratio is 0.556 = ρ₀ at r = 6 (G_1 with the shell offset, tight).
- e255: worst case over carry states, letters only. 3^k·max V_k = 1.032, 1.042 (k = 1, 2; letters ≤ 16) and 1.029, 1.038, 1.042
  (k = 1..3; letters ≤ 8). The per-level factor tends to ≈ 1 at θ = ½, i.e. to the renewal rate of the tied state ((c̃, D) = (0,0):
  carry 0, walks merged, identical tails with weight 3Σp² = A₂ per level). **So no history-uniform letter bound can give W_D′ near ½.**
  This is consistent with the barrier lemma (5b: φ_r → ∞ on (½, θ₃)): any bound uniform over cosets must fail on (½, θ_c).
- **Reformulation of what averaging must do (INFERENCE).** A pair reaches the tied state only after an excursion whose 3-adic sum
  Σ_k 3^k(g^{−A_k} − g^{−B_k}) vanishes to the current precision. At g = −1 these sums are integer identities and vanish exactly
  (the g₃ excursions). At a generic g a fixed excursion vanishes mod 3^r only on cosets of relative measure → 0. So Lemma D in the
  bulk shell is equivalent in spirit to: **the shell-averaged weight of tied returns at depth r is o(A₂^{−r}) relative to its −1 value**.
  This is the next lemma to attack, and it is a transversality statement about excursion sums as functions of g.

**5d update 2: tied vs untied (e256).** Split of f_r by whether the walks have re-merged (total letter sums equal) at the deepest letter.
θ = ½, letters ≤ 16, f agrees with the e224 dump to truncation (≤ 0.4%).

| shell | r = 3 | 4 | 5 |
|---|---|---|---|
| s = 1 merged share | 0.096 | 0.007 | 0.010 |
| s = 2 | 0.055* | 0.141 | 0.060 |
| s = 3 | | 0.085* | 0.172 |
(* = the capped top shell, containing −1.)

- **In the bulk shell the tied family is negligible (≈ 1%)**; the charged weight there is carried by untied pairs (walk difference D ≠ 0).
  Near −1 the tied family carries 6–17%, consistent with the −1 renewal (5b).
- **Tied part, per excursion (PROVED, elementary).** A tied pair at depth r with excursion length K has Δ(z) = E(z) exactly, where
  E(z) = Σ_{k<K} 3^k(g^{−A_k} − g^{−B_k}) is a finite exponential sum in z that is **not identically 0** (the exponent sets differ at
  k = 0 since a ≠ b, and coefficients of equal exponents can only cancel at equal indices). Hence for each fixed excursion,
  μ_shell{z : v(E(z)) ≥ r} → μ{E = 0} = 0 as r → ∞ (a nonzero analytic function on 3Z₃ has finitely many zeros, Strassmann).
  So each fixed excursion's contribution 3^K w A₂^{r−K} μ{v(E) ≥ r, v(E′) ≥ r} tends to 0. Missing: summability over excursions and
  the multi-excursion (tie/untie/retie) structure.
- **Untied part (open, the bulk of the problem).** For D ≠ 0 the level contribution g^{−A}(1 − g^{−D}) injects a nonzero term into the
  digits (a unit if D is odd; valuation 1 + v(D) if D is even), so survival needs carries to cancel it level after level. Next: measure the
  untied survival split by v(D) (D ≡ 0 mod 3^k behaves like "tied for k levels"), aiming at a delay-class bound of Lemma G type for D.

**5d update 3: the untied window contracts uniformly (e255 `untied`, VERIFIED at letters ≤ 8; LEAD).**
Worst case over all carry states, over g mod 3^(k+1) in shell 1, restricted to paths with D = B − A ≢ 0 (mod 2·3^t) at every step:
3^k·max V_k = 0.886, 0.745, 0.590 (k = 1, 2, 3), i.e. per-level factor 0.886, 0.863, 0.839, **below the needed ρ₀√3 = 0.962 and
decreasing in k**. Unrestricted: 1.029, 1.038, 1.042 (the excess is entirely the tied/near-tied states).
- Because the max is over every start state, k-windows chain: an untied path over m levels has letter-only growth ≤ (0.839)^m·const,
  uniformly in history and coset. This is the history-uniform bound that the delayed classes need, restricted to untied paths.
- Remaining for a proof: (i) letters > 8 (rigorous tail term; the k = 1 unrestricted value 1.029 vs 1.032 at 16 letters shows
  the truncation is small but must be bounded); (ii) "near-tied" paths, D ≡ 0 (mod 2·3^t) but D ≠ 0, excluded here and needing
  their own treatment (they behave like tied for about v₃(D) levels: delay-class structure again); (iii) gluing with the exactly-tied
  part (per-excursion transversality) and the summability over excursions.
- Plan: Lemma D (bulk) = [untied windows contract, uniform] + [tied excursions vanish on average, transversality] + [near-tied: delay bound].

**5d update 4: rigorous tail, and a scope correction for update 3.**
- With all letters (letters ≤ 16 computed, letters > 16 bounded as always-pass, err_t = m²err_{t−1} + (1−m²)U_{t−1}), the untied
  worst case is ≤ 0.8890 (k = 1) and ≤ 0.8654 per level (k = 2), θ = ½, shell 1. Float arithmetic with a proved tail; not yet exact rationals.
- **Scope correction.** The restriction actually imposed is D ≢ 0 (mod 2·3^t) at the step with t levels left in the window. So at
  window ends it excludes D ≡ 0 (mod 6), which real paths hit often (≈ ⅓ of steps). Update 3's "untied paths contract uniformly"
  therefore holds for paths that avoid the **near-tied set** N = {D ≡ 0 mod 6} at window ends, not for all untied paths.
- **Correct decomposition (to do).** A renewal over visits to the nested sets N_k = {D ≡ 0 (mod 2·3^k)}, with N_∞ = tied. Outside N_1
  the factor is ≤ 0.889. Inside N_k \ N_{k+1} a path behaves like a tied path for about k levels (delay structure), and the exactly tied
  part is handled by per-excursion transversality. What must be shown is that time spent in N_k costs enough: a stay in N_k should
  require D's base-3 digits to keep cancelling, and averaging over g should charge each such cancellation (INFERENCE).

**5d update 5: the near-tied nesting is shallow, and the mod-6 layer is absorbed by 2–3-level windows (e257, e255 mod18).**
- e257 (θ = ½, letters ≤ 16): share of shell-1 E f_r with D ≡ 0 (mod M):

  | r | mod 2 | mod 6 | mod 18 | mod 54 | mod 162 | D = 0 (tied) |
  |---|---|---|---|---|---|---|
  | 4 | 0.610 | 0.124 | 0.009 | 0.007 | 0.007 | 0.007 |
  | 5 | 0.543 | 0.132 | 0.014 | 0.010 | 0.010 | 0.010 |

  Beyond mod 18 essentially everything left is exactly tied. So the hierarchy has one real intermediate layer, N₁ \ N₂ (D ≡ 0 mod 6, ≢ 0 mod 18, ≈ 12%).
- e255 with only D ≡ 0 (mod 18) forbidden (paths may visit N₁): per-level worst case 1.016 (k = 1), **0.940 (k = 2, rigorous tail,
  letters ≤ 16)**, 0.901 (k = 3, letters ≤ 8, truncated). So windows of length ≥ 2 absorb the mod-6 layer below the needed 0.962.
- Revised plan for bulk Lemma D: [paths avoiding N₂ contract uniformly, ≤ 0.940/level, window 2] + [N₂ = tied + deep near-tied:
  per-excursion transversality, plus summability] . The N₂ share is ≈ 1–1.4% of the weight in the bulk shell.
- **Certified (float + proved tail, letters ≤ 16 exact, θ = ½):** with D ≡ 0 (mod 18) forbidden, worst case per level ≤ 1.0160 (k = 1),
  ≤ 0.9401 (k = 2), **≤ 0.9024 (k = 3)**. The k = 2 value is identical with no shell restriction (all g ≡ 2 mod 3, including near −1).
  So **every pair path that avoids N₂ = {D ≡ 0 mod 18} has letter-only growth ≤ C·0.9024^m over m levels, uniformly in g and in history**.
  The −1 blow-up (barrier lemma) is carried entirely by paths that enter N₂.
- **What is left for Lemma D:** the N₂ part (≈ 1–1.4% of bulk weight; essentially exact ties). Needed: averaged over g, each extra level
  spent tied costs a factor < 1 (transversality of the excursion sum E and its derivative), and a renewal gluing N₂ visits with the uniform
  contraction between visits. Then the statement to prove reads: E_shell f_r → 0 for every θ > ½.
- Not yet: exact-rational version of the window certificate; the dependence on θ (only θ = ½ computed; θ > ½ expected smaller).

**Lemma R (renewal reduction; DRAFT proof, given the window certificate).** Fix θ and a window length k such that the certified
N₂-avoiding worst case satisfies 3^k·max_{s ∉ N₂} V_k(s) ≤ C₀κ^k with κ < 1 (θ = ½: k = 3, κ ≤ 0.9024). Let
  h_τ := E_B[ f^{N₂}_{τ+1}(B) ]  (charged weight at depth τ+1 of pairs with D_τ = B_τ − A_τ ≡ 0 mod 18), with h_{−1} := 1,
where E_B is the average over depth cosets of any fixed shell (or of the whole half). Then for every r,
  E_B f_r(B) ≤ C Σ_{τ=−1}^{r−1} κ^{r−1−τ} h_τ.
- *Proof.* Write the charged pair as a path of the pair chain (state: carries of Δ and Δ′, A, B), started at A = B = 0 (which lies in
  N₂: that is τ = −1). Charged at depth r means the digit conditions 0..r−1 all pass at z₀ (D-collision ⇔ Δ′ ≡ 0 mod 3^r given the
  Y-collision, since D_w − D_w′ = (h/3^{r−1})Δ′(z₀) + O(3^r)). Split by τ, the last level ≤ r−1 at which D ∈ N₂. After τ the path stays outside
  N₂, so the letter-sum over the remaining r−1−τ levels is bounded by the certified window bound applied to its state at τ+1 (the bound is a
  max over all states outside N₂ and all g, so it holds pointwise in g and can be pulled out of E_B). The one transition out of N₂ costs at
  most a factor 3, and partial windows cost at most C₀·max(1, 1.016)^k. ∎
- **Consequence.** E_B f_r → 0 ⟸ h_m → 0 (a geometric kernel convolved with a null sequence). So **bulk Lemma D reduces to Lemma T.**

**Lemma T (CONJ; the transversality core).** For θ > ½ and each fixed shell, E_B f^{N₂}_m(B) → 0.
- At g = −1 the analogue fails (barrier lemma: tied excursions vanish identically), so Lemma T genuinely needs the average over g.
- Data (θ = ½, shell 1): h ≈ 1.3·10⁻⁵ (m = 4), 6.9·10⁻⁶ (m = 5), from e257.
- Mechanism (INFERENCE): while exactly tied (D = 0), letters contribute nothing and Δ = E, Δ′ = E′ for the fixed excursion sum E(z).
  Each tied level costs A₂ in letters and requires one more digit of E and of E′ to vanish. A new coset digit randomizes the E′ digit (⅓) when
  v(E″) = 1 (Lemma G for the excursion); higher classes are delayed (G_j). So tied stretches should decay like (A₂/3) per level after a delay
  depending on the excursion's class, and Lemma T reduces again to summability of excursions by class.
- **θ-dependence of the certified N₂-avoiding window bound (all g ≡ 2 mod 3; letters ≤ 16 + proved tail; float):**

  | θ | k = 1 | k = 2 (per level) | k = 3 (per level) |
  |---|---|---|---|
  | 0.5 | 1.0160 | 0.9401 | 0.9024 (shell 1) |
  | 0.501 | 1.0135 | 0.9377 | 0.9090 |
  | 0.51 | 0.9911 | 0.9162 | (timeout) |
  | 0.6 | 0.7883 | 0.7311 | (timeout) |

  Monotone in θ on these points. Lemma R needs only κ < 1, so the k = 2 bound suffices at every tested θ. A proof for all θ > ½ still
  needs either monotonicity of the bound in θ (the weights p_x are monotone per letter only in the tail; to be argued) or a certificate on a grid plus a Lipschitz bound.

**Correction to the Reduction under Lemma G_j (2026-12-21): W_D′ was stated too strongly.**
- The reduction reads E f_r ≤ Σ_{j ≤ (r−2)/2} ρ₀^{r−2j−2} E f^{(j)}_{2j+2} + Σ_{j > (r−2)/2} E f_r^{(j)}. The j-range is *finite for each r*, so
  summability over j is not needed. If E f^{(j)}_{m} ≤ C c^j λ^m for m ≤ 2j+2 (class cost c, worst-case letter growth λ per level), then
  the first sum is ≤ C′ρ₀^r Σ_{j ≤ r/2}(cλ²/ρ₀²)^j ≤ C″·max(ρ₀, √c·λ)^r·r, and the tail is ≤ C c^{r/2}λ^r. **Both → 0 iff √c·λ < 1.**
- With the crude λ₁ = 1.032 (θ = ½) this needs c < 0.939; with the certified chained unrestricted window bound (1.042)^{1/3} = 1.0138
  per level (k = 3, letters ≤ 8, to be redone with the tail) it needs c < 0.973. The earlier "miss by 1.15" came from asking for summability.
- **Lemma C (class cost; DRAFT).** For class ≥ j the derivative conditions Δ″ ≡ 0 (mod 3^{1+j}) are digit conditions on Δ″(z₀). The coset
  digit z_k enters Δ″ at digit k+1 through Δ‴ (v(Δ‴) ≥ 1 always, since a ≡ b mod 6). These digits z_1..z_j are disjoint from the digits
  z_{m−1−j} (m ≥ 2j+2) that G_j uses, and the Δ, Δ′ conditions at levels < 2j+2 are bounded letter-only (worst case). So when v(Δ‴) = 1
  the shell average gives c ≤ ⅓ (one free ternary digit per class step; z_1 has 2 values on shell 1, so the first step is ≤ ½).
- **What remains: the jet hierarchy.** Pairs with v(Δ‴) ≥ 2 need Δ⁗ for the same argument, and so on. Each order's degenerate set is a
  digit condition on the first letters, so its weight should be a fixed fraction < 1. The requirement is only √c·λ < 1 with c up to 0.97, which
  leaves a lot of room. Δ is a nonzero exponential sum, so some derivative order has bounded valuation on the shell; a Strassmann-type
  argument should bound the hierarchy. This replaces W_D′ as the named gap.
- **Exact cross-check of the window DP (e258, Fractions, independent forward enumeration with memoized level 2):** 9·max W =
  472856175/536870912 = 0.880763 at letters ≤ 8, θ = ½, mod-18 variant, equal to the DP's 0.88076. Worst state g = 2, (R, R′) = (0, 3),
  (A, B) = (0, 12): D = 12, i.e. the mod-6 near-tied layer.
- **Jet hierarchy measured (exact, θ = ½, shell 1, first letters a ≡ b mod 6, a ≠ b, all second letters ≤ 12).** Weight of pairs with
  v(Δ⁽ⁿ⁾(z₀)) ≥ 2 for every 3 ≤ n ≤ N: 0.418 (N = 3), 0.035 (N = 4), 0.0167 (N = 5, 6, 7, 8). Δ⁽ⁿ⁾ mod 9 is periodic in n with period 6, so
  the 1.67% residue is degenerate at every order mod 9 and needs the same analysis at precision 27 (where a further fixed fraction < 1 is
  expected to survive). If each precision step keeps a fraction η < 1, Lemma C holds with c ≤ max(⅓, η)^{1/O(1)}, far inside √c·λ < 1.
- **Status of bulk Lemma D, after this run (all DRAFT unless stated):** (1) N₂-avoiding paths contract uniformly, ≤ 0.902–0.94/level at
  θ = ½, monotone improving in θ (VERIFIED, float + proved tail, DP independently confirmed exactly); (2) renewal Lemma R reduces the rest
  to the N₂ part; (3) Lemma G (good class contracts by ρ₀ on every coset) applies inside N₂ too; (4) delayed classes: reduction needs only
  √c·λ < 1 (corrected); (5) open: the precision hierarchy of jet degeneracy (Lemma C), which is now a counting problem on the first few letters.
- **Jet hierarchy, precision 27 (e259, θ = ½, shell 1, letters ≤ 39/12/12):** degenerate at every order mod 9: 1.665% of pairs; of those,
  degenerate at every order mod 27 (period 18 in n, third letters added): 2.28%, i.e. **0.038% overall**. Per-precision survival η ≈ 0.017,
  then 0.023. Lemma C needs only √c·λ < 1 (c up to ≈ 0.97), so the hierarchy has an enormous margin numerically. A proof needs: each
  precision step is a congruence condition on one more letter pair whose weight is < 1 uniformly (the next letter enters Δ⁽ⁿ⁾ at the new
  digit through 3^t A_t^n g^{−A_t}, and n ranges over a full period, so degeneracy at all orders forces a congruence on (x_t, y_t)).

**5d: fresh-agent hostile review (2026-12-21). Status reset; Lemma D stays CONJ, gap = W_D (unchanged in substance).**
- **FATAL, Lemma C.** The class-cost argument multiplies a per-z window bound (Δ, Δ′ below level 2j+2) by a per-letter class cost (Δ″
  digits via z_k). The two are not independent: z_k (k ≤ j) moves both Δ″ digit k+1 (via Δ‴) and Δ′ digit k+1+j < 2j+2 (via Δ″). The class
  condition pins z ≈ z*(L), and Σ_L w·1{E1(L, z*(L))} is not controlled by a per-z bound. This is W_D from 5b again ("ζ pinned").
  The correction "only √c·λ < 1 needed" is algebraically right (and should read "if", not "iff"), but nothing supplies its hypothesis.
- **FATAL as a reduction, Lemma R → Lemma T.** h_m includes pairs that just entered N₂ from outside, so h_m ≥ (N₂ share)·E f_m, about 0.01·E f_m.
  Lemma T is then equivalent to Lemma D, and Lemma R reduces nothing. A real reduction needs a renewal (entry flux × cost of staying in N₂,
  loop gain < 1); the excursion summability lives there.
- FIXABLE / MINOR:
  - "Lemma G applies inside N₂" is not shown, since f^{N₂} is not closed under G. The class route (G/G_j/C) and the N₂ route (R/T) are
    not joined by any argument.
  - Lemma C off by one: class ≥ 1 does not depend on z (checked: 0 changes in 5832 pairs). Only z_1..z_{j−1} are free.
  - e259 is unconditioned (all a ≡ b mod 6 pairs). Charged weight concentrates on tied or near-tied pairs, where every jet is degenerate,
    so η ≈ 0.02 is not the quantity Lemma C needs.
  - G_j needs m ≥ max(2j+2, j+s+2), and the reduction tail should use f^{(≥J)}.
  - "1.0138 certified" had no tail term, so it is not certified.
  - 0.9024 (k = 3) holds for shell 1 only; the all-g value is 0.9401 (k = 2).
  - Lemma G (i) should also list π² and (1−π)². The maximum is still ρ₀.
- **Verified correct by the review.**
  - Lemma G, per parent: the shift t = 3^{r−2}d·unit leaves the Δ digit alone, hits the Δ′ digit with a unit exactly when v(Δ″) = 1, and
    the class and nesting are inherited.
  - Lemma G_j independence for m ≥ 2j+2, given the shell condition above.
  - The reduction algebra.
  - The e255 DP itself: transitions, precision, start-state exclusion, the tail recursion, and submultiplicativity.
  - Pulling the max out of E_B in Lemma R.
  - Consistency with the barrier lemma: the blow-up sits in class ≥ 1 / N₂.
- **What survives, honestly labelled.**
  - Lemma G: DRAFT, checked.
  - Lemma G_j: DRAFT, checked.
  - The N₂-avoiding uniform window bound: VERIFIED float with a proved tail, the DP independently reproduced exactly. All g:
    ≤ 0.9401 per level (k = 2, θ = ½), 0.938 (0.501), 0.916 (0.51), 0.731 (0.6).
  - CONJ S1.
  - The measured facts: tied share ≈ 1%, a shallow near-tied nesting, all delay classes decaying at ≈ ⅓ in the bulk.
  - **Open:** W_D, i.e. the joint control of class and charged conditions; equivalently, a genuine renewal for N₂ entry and stay.
