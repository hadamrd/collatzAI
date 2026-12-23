# θ = ½, almost every lens: L^q density for q < 2? (first pass, 2026-12-22)

Target (CONJ): at θ = ½, for Haar-a.e. g ≡ 2 mod 3, Y_g has a Haar density f_g ∈ L^q(ℤ₃) for every q < 2
(not L²: at θ = ½, A₂ = 1 so δ_n = OFF_n ≥ 0; Q_n → ∞ is LEAN at g = 2 and VERIFIED for every sampled g,
not proved for all g).
Known only at the single point g = 2 (El Jaouhari, Zenodo 23377671, with Lean; SOURCED).

## 1. Numerics (VERIFIED, n ≤ 11–12, letters truncated at 60; scratch scripts lq_half.py, avg_half.py, roots.py)

- 400 random shell-1 lenses (g ≡ 2, 5 mod 9), N = 11: mean δ_n = Q_n − Q_{n−1} is flat, 0.476, 0.473, 0.470, 0.474,
  0.473, 0.473, 0.473, 0.472, 0.472, 0.472 (n = 2..11); max δ_11 = 0.727; no lens with last δ-ratio > 1.02.
  So the shell-averaged L² mass grows **linearly** at θ = ½, with the same slope ≈ 0.47 as g = 2 (Pratiher's c_k).
- Mean fine-scale L¹ mixing D_n = Σ_x |f_n(x) − f_{n−1}(x̄)/3| decays slowly: 0.281 (n = 6), 0.174 (n = 11),
  roughly n^{−0.8} in this range; g = 2 is similar (0.151 at n = 12).
- Exceptional lenses: at θ = ½ the overlap roots E1 (x²+x+3, ≡ 2 mod 9) and D2 (x³+x²+3, ≡ 5 mod 9) have
  **exponential** L² growth, δ-ratios 1.128 and 1.10 (n ≤ 12). So "every lens in shell 1" is false for the
  polynomial-growth route; a.e. is the right form. (D2 lies in the coset g ≡ 5 mod 9 on which BetArInf proves
  the coset average bounded at θ = 0.502: no contradiction, a single point has measure zero.)
- g = −1: Q_n = (5/3)Q_{n−1}, D_n ≡ 2/3. Shell s lenses track g = −1 for about s levels, then turn linear.

## 2. Reduction (PROVED paper, elementary; the Hölder/telescoping step is El Jaouhari's, generic)

V_n = f_n − f_{n−1} (martingale difference on ℤ₃ w.r.t. Haar), ‖V_n‖₁ = D_n, ‖V_n‖₂² = δ_n.
Hölder: ‖V_n‖_q ≤ D_n^{(2−q)/q} δ_n^{(q−1)/q} for 1 < q < 2. For a coset C with Haar probability E,
E[X^α Y^β] ≤ (EX)^α (EY)^β when α + β ≤ 1 (here α + β = 1/q). Hence

  Σ_n (E_C D_n)^{(2−q)/q} (E_C δ_n)^{(q−1)/q} < ∞  ⇒  for a.e. g ∈ C, Σ_n ‖V_n(g)‖_q < ∞  ⇒  f_g ∈ L^q.

With (I_B) E_C δ_n ≤ C n^B and (II_A) E_C D_n ≤ C n^{−A}, it suffices that A(2−q) > q + B(q−1).
In particular A > 1 gives some q > 1 (so absolute continuity for a.e. g), and "A arbitrary, B finite" gives all q < 2.

## 3. (I): polynomial averaged L² growth via depth-adaptive coarse Theorem A_r (route; CONJ input)

`BetArAvg.SBQ_rec` (LEAN) gives, for the coset average x_m of Q_m at depth c:
x_{c+t+1} ≤ A₂ x_{c+t} + ε_c x_t + 3^{2c}, ε_c = 3^{c+1} w_ch(c, h₀). At θ = ½, A₂ = 1, so
x_m ≤ (1 + m)·3^{2c}·(1 + ε_c)^m. If ε_c ≤ C β^c uniformly over shell-1 cosets, choose c ≈ log m / log(1/β):
x_m ≤ C' m^{1 + 2 log 3 / log(1/β)}. That is (I_B) with B ≈ 3.1 for β ≈ 0.35.

Data (e349 fprime at θ = ½, all shell-1 cosets mod 3^(r−1), r = c+1): mean ε = 0.0529, 0.0168, 0.0043, 0.0015,
0.00048, 0.00016 (r = 2..7); max 0.0529, 0.0168, 0.0058, 0.0038, 0.00143, 0.00057. Mean decays ≈ ×⅓ per level,
max ≈ ×0.4 (VERIFIED r ≤ 7; r = 8 needs ~50 GB with this code, not run). **CONJ C½:** sup over shell-1 cosets of ε_c(½) ≤ C β^c for some β < 1. Unproved: it is a statement
about joint (value, derivative) collisions at every depth.

## 4. (II): averaged L¹ mixing for generic g — the hard part

Tao's Prop 1.17 ⇒ 1.14 (arXiv 1909.03562, §§6–7) is archimedean (agent read of the source, SOURCED + INFERENCE):
- §7 (Fourier decay) lives on ℝ/ℤ and uses multiplication by 2 and 9 as real expanding maps, slopes log 9/log 2.
  It should port to integer g with |g| ≥ 2 (Gonçalves–Greenfeld–Madrid arXiv 2111.06170 did a coupled version);
  it has **no meaning for a non-integer g ∈ ℤ₃**, i.e. for almost every g.
- §6 (Fourier ⇒ L¹ mixing) lifts residues to integers < 3^n and needs weight 2^{−a} = real size of the multiplier:
  works only for |g| = 2; fails even for g = 5.
- Primitive-root structure of g mod 3^n is never used.
Numerically the Fourier coefficients do decay for every g ≠ −1 tested (max over 3∤ξ: 0.032 at n = 11 for g = 2,
0.016 for g = 5, 0.012 for a large s = 1 integer; shell-s lenses are delayed by ≈ s levels).

El Jaouhari's L² upper bound E_n ≤ 8n² is also special to (2, ½): it uses integer injectivity and the tilt identity
ϑ_n(w)·2^{A}/3^n = 2^{−A}; for g = 5 at θ = ½ the analogous bound is infinite.

So the a.e. theorem at θ = ½ reduces to CONJ C½ (for (I)) plus an L¹-mixing estimate (II_A, A > 1 at least) for
generic 3-adic g, for which no tool is known: averaging over g does not linearize an L¹ quantity, and L²-only
information cannot give a.c. (a singular measure can have Q_n = O(n)).

## 5. Status and next steps

- CONJ (target), with a PROVED reduction and VERIFIED numerical support for both inputs on shell 1.
- Next: (a) finish the ε_c table (r = 7, 8) and test whether the max decays geometrically; (b) look for an
  averaged-in-g route to L¹ mixing (e.g. via the Poisson identity's layer structure, or a KL / entropy route);
  (c) the integer-g sub-case (g = 5): §7 ports, §6 is the obstacle, the same L²-flattening gap as ac_tao_route.md.
- Prior-art grep: El Jaouhari (g = 2 only; no other g, θ or a.e.); Pratiher (g = 2); GGM (coupled integer p).

## 6. Structure of the collision lenses (2026-12-22, scratch collide.py)

Enumerated all pairs of gap words of equal length k ∈ {2,3,4} and equal total A ≤ 8, factored the collision
polynomial D_{w,w'}(h) = Σ_i 3^i (h^{S_i} − h^{S'_i}) (h = 1/g) over ℚ, kept factors with a root g ≡ 2 mod 3.
- g + 1 is by far the most frequent factor (217 pairs); then g² + g + 3 (E1, 34), g³ + g² + 3 (D2, 17), and
  ~70 further irreducible factors up to degree 5 (VERIFIED).
- Every such factor reduces mod 3 to ± g^j (g + 1)(g² + 1)^e, and its lens root lies in shell 1 (48 factors) or
  shell 2 (22) (VERIFIED, this range).
- Reason (PROVED, one line): mod 3 only the i = 0 term survives, D ≡ h^{a₁} − h^{a₁'} = h^{a₁}(1 − h^Δ),
  Δ = a₁' − a₁. Over 𝔽₃, 1 − h^Δ factors into cyclotomic pieces; the lens space is h ≡ −1 mod 3, and h = −1 is a
  root of 1 − h^Δ iff Δ is even. Consequences:
  - a collision of two words whose first letters differ by an odd number never produces a lens root;
  - if Δ = 2m with 3 ∤ m, the root at −1 is simple mod 3, so the pair produces exactly one lens (Hensel);
    if 3^k ‖ Δ, at most 3^k lenses (this is the "≤ 3^k roots per coset" count in BetArPoly);
  - the same holds for infinite words (power series D), so it covers non-algebraic exact collisions too.
- Reading: mod 3, every collision lens is indistinguishable from the barrier g = −1. Each bad lens is a 3-adic
  deformation of −1, and where it lands (shell, coset) is decided by the higher digits of D near h = −1
  (its Newton polygon at h = −1). This is the algebraic shadow of "the −1 barrier and its children".

## 7. Collision Newton-polygon theorem (PROVED paper, modulo SOURCED classical tools; VERIFIED)

**LEAN (`BetJet`, 2026-12-22):** claim 1 for equal-length words at finite level n, integer h, with parity stated on the
partial sums S_i: (h+1) ∣ D(h) − D(−1); v₃(D(−1)) = J; for 3^s ∣ h+1 and N ≤ min(n, s), 3^N ∣ D(h) ⟺ S_i ≡ S'_i mod 2
for i < N. PROVED (paper), not in Lean: 3-adic lenses and infinite words (by congruence and truncation), the
equivalence of partial-sum and letter parity prefixes, and the unequal-length case. Audit e359; fresh agent HOLDS.

**LEAN (`BetJetShell`, 2026-12-22):** claim 2 for equal-length words at finite level n and integer h:
D(−1+x) = Σ_k (−1)^k T_k x^k (`Dh_taylor`); 3^s ∣ x ⇒ v₃(D(−1+x)) ≥ φ(s) (`shell_lower`); v₃(x) = s exactly and a unique
minimizer ⇒ equality (`shell_exact`). Valid for every s ≥ 0, so it also covers h ≢ −1 mod 3 (off the lens space).
PROVED (paper), not in Lean: 3-adic h and infinite words (congruence, truncation at n ≥ φ(s)+1, s ≥ 1, using φ(s) < ∞
for distinct words), unequal lengths, concavity of φ, tie shells s ≤ J, distance ≥ 3^{−J}. Audit e370; independent
check on gap words at deep h (mod 3^40, 0 failures); fresh agent HOLDS.

Setting: gap words w ≠ w' (finite or infinite), partial sums S_i, S'_i, h = 1/g, lens space h ∈ −1 + 3ℤ₃,
D(h) = Σ_i 3^i (h^{S_i} − h^{S'_i}). Taylor coefficients at the barrier:
  T_k = Σ_i 3^i [(−1)^{S_i} C(S_i,k) − (−1)^{S'_i} C(S'_i,k)],   D(−1 + x) = Σ_k (−1)^k T_k x^k.
Indexing: S_i = a₁ + … + a_{i+1} (i ≥ 0). Parity class: J(w,w') = min(L, L', first 0-based i with S_i ≢ S'_i mod 2)
(L, L' the lengths; equivalently the number of leading letters with equal parity, capped by the shorter length);
J = ∞ iff T₀ = 0 (equal lengths, all parities equal). For unequal lengths the leading term is ±3^J, not ±2·3^J.

Theorem.
1. (Parity law) v₃(T₀) = v₃(D(−1)) = J. For every lens, D(h) ≡ D(−1) mod 3^{v₃(h+1)}. So Y_w ≡ Y_{w'} mod 3^n on
   every lens of shell ≥ n iff the first n letters have the same parities (the −1 barrier, exactly).
2. (Shell valuation law) For a lens with v₃(h+1) = s: v₃(D(h)) ≥ φ(s) := min_k (v₃(T_k) + k s), with equality
   whenever the minimum is attained at one k only. φ is concave piecewise linear (Legendre transform of the Newton
   polygon of k ↦ v₃(T_k)); exact collisions can only sit on shells s where the minimum is attained twice, and all
   such s are ≤ J (a tie at s = J is possible). If J < ∞, every collision lens lies at distance ≥ 3^{−J} from −1;
   if J = ∞, −1 itself is a root.
3. (Strassmann count) With m = min_k (v₃(T_k) + k) and N = the largest k attaining it: 0 ≤ N ≤ m ≤ J, and the
   pair has at most N collision lenses (with multiplicity). J = 0 (first letters of different parity) ⇒ D(h) is a
   unit on every lens: no collision at any level.
4. (Near-collision measure; Haar normalized on the lens coset, i.e. in the t-coordinate) For n > m: Haar_lens{h : D(h) ≡ 0 mod 3^n} ≤ N·3^{−⌈(n−m)/N⌉} (and = 0 if N = 0).

Proof sketch. (1): h^S − (−1)^S is divisible by h + 1, and Σ 3^i ε_i with ε_i = ±1 has valuation = first index of
disagreement (the difference is 2·3^J·(±1) + 3^{J+1}(…)). (2): ultrametric inequality on the Taylor series
(x = h+1, v(x) = s), strict when the minimum is unique. (3)–(4): F(t) = D(−1 + 3t) ∈ ℤ₃⟨t⟩ is nonzero (the formal
series Σ 3^i h^{S_i} determines the set of partial sums, hence the word), so by Weierstrass preparation in the Tate
algebra F = 3^m·P·U with P monic of degree N, U a unit (|U| ≡ 1 on ℤ₃); hence v(F(t)) = m + Σ_{i≤N} v(t − ρ_i), and
{v(F) ≥ n} lies in ≤ N balls of radius 3^{−⌈(n−m)/N⌉}. N ≤ m because 3^N divides the t^N coefficient. ∎
(Weierstrass preparation / Strassmann: SOURCED, standard; e.g. Koblitz, p-adic Numbers, ch. IV; Gouvêa §6.)

Checks (VERIFIED, scratch newton_check.py): 357 random pairs (length 2–5, letters ≤ 7, distinct first letters),
all lenses mod 3^7: 0 failures of (1)–(4); WRONG variant (bound 3^{−(n−m)}, no 1/N) violated (1 pair).
Examples: E1 pair ([1,2,2],[3,1,1]): J = 1, v₃(T_k) = 1,0,1,0,1 ⇒ m = 1, N = 1, the min ties at s = 1: one root,
on shell 1. Pair ([1,3],[3,1]): T₀ = 0 ⇒ the root is −1 itself.

Review (fresh agent, 2026-12-22): no false statement; fixes applied above (J definition, J = ∞ case, normalization,
proof gaps: D ∈ ℤ₃⟨h⟩ nonzero ⇒ F ≠ 0; P monic with roots in ℂ₃ integral over ℤ₃). Independent check: 400 + 500 +
3,916 pairs, 0 failures; wrong variants (1-based J, no 1/N, "#roots = N") fail. N is only an upper bound (18/500
targeted pairs have fewer ℤ₃ roots). Lead (VERIFIED only): N ∈ {0, 1, 3} in all 3,916 pairs, never 2.

What it does and does not give. It is a local description of every pair's collision set (where, at most how many,
how thick). Averaged over lenses it is sharp at the barrier: pairs with equal parities on n letters (probability
((1+θ²)/(1+θ)²)^n) collide on deep shells, giving the (3(1+θ²)/(1+θ)²)^n = (5/3)^n growth at g = −1. Pairs with
distinct first letters and 3 ∤ Δ (Δ = a₁ − a₁', even) have m ≤ 1, N ≤ 1: they contribute O(1) to the averaged Q_n
(Theorem A's case (i)). The danger is concentrated in pairs with long common parity prefix or 3 | Δ, i.e. the
charged pairs. It does not by itself prove Lemma D or CONJ C½.

## 8. Where the ⅓ comes from: the charge is a twisted joint correlation (2026-12-22, e371)

Notation of e349: an r-block word has the joint state Z = (Y mod 3^r, Y' mod 3^{r−1}), with Y' the formal
h-derivative, Y_{xw} = h^x A, Y'_{xw} = x h^{x−1} A + 3h^x Y'_w, A = 1 + 3Y_w. A pair with distinct first letters
(a, b) is charged when Z_{aw} = Z_{bw'}.

1. **Mod-6 rule (PROVED paper, r ≥ 2; VERIFIED).** Charged ⇒ a ≡ b mod 6.
   - Mod 3 the value condition reads h^a ≡ h^b, so Δ = a − b is even.
   - Then the derivative condition mod 3 reads Δ·h^{a−1} ≡ 0, so 3 | Δ.
   - e371 check: θ = ½, all shell-1 cosets, r = 2..6. The part of f'_r from Δ ≢ 0 mod 6 is ≤ 8e−16, i.e. zero.
2. **Factorization (PROVED paper).** For 6 | Δ the charge condition is equivalent to Z_{w'} = Φ_{a,b}(Z_w) for the r−1 tails.
   - Φ(Y, Y') = (T_Δ(Y), h^Δ Y' + (Δ/3) h^{Δ−1}(1 + 3Y)) is a bijection of the level-(r−1) joint state space.
   - Hence f'_r = 3^r Σ_{a≠b, 6|Δ} P_a P_b C_{r−1}(Φ_{a,b}), with C(Φ) = Σ_z ν(z) ν(Φz) the twisted correlation of the joint
     law ν of (Y, Y').
3. **The ⅓, explained.** The joint state space has 3^{2r−3} points.
   - If the twisted correlations were "uniform", C ≈ 3^{−(2r−3)}, then f'_r ≈ 27 W₆ 3^{−r}, with W₆ = Σ_{a≠b, 6|Δ} P_aP_b = 0.01058 at θ = ½.
   - The ratio R_r = f'_r / (27 W₆ 3^{−r}) over shell-1 cosets (VERIFIED):
     - mean 1.67, 1.59, 1.22, 1.28, 1.22 (r = 2..6);
     - median 0.97, 0.92 (r = 5, 6);
     - max 1.67, 1.59, 1.64, 3.23, 3.66.
   - So the per-level ×⅓ is the ratio of pair weight to joint state count. CONJ C½ ⟺ the normalized twisted joint correlations R grow
     slower than 3^r, uniformly over the cosets used.
4. **What is provable now, and why it is not enough.**
   - Cauchy–Schwarz gives C(Φ) ≤ ‖ν‖². The same mod-6 rule gives ‖ν_m‖² ≤ (ΣP² + W₆)‖ν_{m−1}‖², hence f'_r ≤ 3W₆(1 + 3W₆)^{r−1}: bounded, with no decay.
     **CORRECTION** (same day): not bounded. (1 + 3W₆)^{r−1} = 1.032^{r−1} grows slowly. Cauchy–Schwarz gives slow growth, not decay.
   - The joint law is far from uniform: its entropy is ≤ log 4 per letter, against log 9 of state growth, so ‖ν_m‖² ≥ 3^{−m} ≫ 3^{−(2m−1)}.
   - The decay must come from the twist moving mass off itself. That is a 2D (jet) analogue of the 1D twisted correlations C_n(c) behind the Poisson
     identity (BetTwist, BetPlancherel, BetPoisson in Lean).
   - Next: derive a jet Poisson identity, writing C(Φ) through the Fourier transform of ν, and look for the cancellation there.
5. **Where the max sits (VERIFIED, e372).** f'_r depends only on g mod 3^{r−2}.
   - Over shell-1 classes at r = 4..7, the mean R is 1.22, 1.28, 1.22, 1.19 (stable).
   - The max R is 1.64, 3.23, 3.66, 4.35. It sits on g ≡ 2 mod 9, 2 mod 27, 56 mod 81, 218 mod 243: every time the residue branch of the overlap root R1b (495407720; overlap_locus.md).
   - The max therefore decays per level by ≈ 1.19/3 ≈ 0.40, not ⅓ (r = 6→7). That is still geometric, which is all route (I) needs: ε_c ≤ 1/m with c ≈ log m.
   - INFERENCE: the charge max follows a persistent bad branch, as the LE₂-H max did (§7.8o of l2_geometry). A uniform-in-coset proof must handle overlap-root balls separately.
   - Open: why R1b, whose root word (1,2,1,2)~(3,1,1,1) has Δ = −2 and so is not itself a charged pair.
6. **Fresh-agent review of §8.1–4 (2026-12-22): CORRECTIONS.**
   - **CORRECTION (8.1, not new).** The mod-6 rule is already LEAN for the original charge (`BetA10b.T3b_imp`, "⇒ a ≡ b (6)"). It is also used in bet2prime_outline §5d and in LOG e357/e363. It only says that (Y mod 3, Y′ mod 3) encodes the first letter mod 6. It needs r ≥ 2. Brute force re-confirmed it (r ≤ 4, nine g, shells 1–4).
   - **8.2–8.3 HOLD.**
     - Exact `Fraction` brute force: difference 0. Pointwise iff over every pair with 6 | Δ: 0 failures.
     - Wrong variants fail: −Δ gives 6396 mismatches; dropping the Δ/3 term gives 4998.
     - Φ is triangular-affine with unit slopes, hence a bijection.
     - Addition: v₃(T_Δ(Y) − Y) = s + v₃(Δ) − 1, so Φ fixes the low Y-digits in deep shells.
   - **CORRECTION (8.4, bound false at r = 2).**
     - f′_2 = 5W₆ exactly, which exceeds 3W₆. At m = 1 only parity is forced, and ‖ν₁‖² = 5/9.
     - The correct bound is f′_r ≤ 5W₆(1+3W₆)^{r−2}.
     - 1 + 3W₆ = 65/63 is exactly the crude λ₁ = 1.032 of outline §5d. It is not new.
   - **CORRECTION (8.3, numerology).**
     - W₆ is the same at every level, so it cancels in f′_{r+1}/f′_r. The per-level ⅓ is the 3^r normalization (×3) over the state-count growth (×9). W₆ only fixes the prefactor 27W₆.
     - The "uniform twisted correlation" model is CONJ S1 of outline §5d (9w₆ there, 27W₆ here for the coarse charge).
     - "C½ ⟺ R = o(3^r)" is a tautology, and too weak. The precise form is CONJ C½ ⟺ sup over shell-1 cosets of R_r ≤ Cγ^r for some γ < 3. e372's max data (ratio ≈ 1.19 at r = 6→7) is consistent with γ ≈ 1.2.
   - The shell-1 restriction is essential: over all cosets the max sits at g ≡ −1 mod 3^{r−2} (the barrier).
   - **Net.** The new content of §8 is the exact twisted-correlation form (8.2–8.3 as identities) and the R1b location of the max (8.5). The ⅓ is not explained beyond the S1 random model.
7. **Fourier split of the charge, R = 1 + V + J (2026-12-23, e380).**
   - **Identity (PROVED paper; VERIFIED to 2.4e−15).** Φ_Δ is affine with linear part h^Δ[[1, 0], [Δh^{−1}, 1]], so Parseval on G = Z/3^{r−1} × Z/3^{r−2} gives C(Φ) = |G|^{−1}Σ_ξ conj(ν̂(ξ))·(ν∘Φ)^(ξ).
     - The ξ = 0 term is exactly the uniform model, R = 1. This is CONJ S1's prediction, now an exact first term.
     - The ξ_D = 0 terms (V) are the 1D lag-Δ twisted correlation of the value law at level r−1: the Poisson-identity quantity (BetPoisson), restricted to 6 | Δ.
     - The ξ_D ≠ 0 terms (J) are the genuinely new jet part.
     - Wrong variant (Φ without its Δ/3 term) is off by 2.2e−3.
   - **Value part (PROVED paper).** −1 ≤ V_r ≤ Q_{r−1} − 1. Proof: each lag term is 3^{r−1}C_Y(T_Δ) − 1 ≤ 3^{r−1}‖μ‖² − 1 by Cauchy–Schwarz, and the off-diagonal weights w(Δ) are ≥ 0.
     - Numerically V ∈ [0.28, 0.73], flat for r = 5..7, with V/(Q_{r−1}−1) ≤ 0.28 and falling (VERIFIED).
   - **Jet part (VERIFIED).** J carries all the growth of max R: +1.91, +2.33, +3.04 on the R1b branch at r = 5, 6, 7. It is −1.2 to −1.3 on the lowest classes (g ≡ 14, 68 mod 243).
     - Split by v₃ of the derivative frequency, the layers are O(1) with mixed signs. There is no single carrier and no visible cancellation mechanism.
   - **Reduction (INFERENCE).** Given a polynomial bound on Q_{r−1}, CONJ C½ ⟺ sup over shell-1 classes of J_r ≤ Cγ^r with γ < 3. The data fit γ ≈ 1.3.
     - Whether the bootstrap closes (route (I) needs ε_c at c ≈ log m, which needs Q at level ≈ log m) is unchecked.
   - **Status: time-boxed attempt parked.** No proof of the ⅓ decay. The open content is now isolated in J, the off-diagonal Fourier mass of the joint (value, derivative) law under the jet shear. The R1b-branch growth of J is the obstruction to a coset-uniform bound.
8. **Fresh-agent review of §8.7 (2026-12-23): CORRECTIONS.**
   - **The identity R = 1 + V + J HOLDS.** The exact `Fraction` audit at r = 4 matches, as does the marginal formula for V (2e−15). The folded Δ ≡ 0 mod L class is correct (Φ_{kL} = id).
   - **CORRECTION (bookkeeping).** R depends only on g mod 3^{r−2}, but V and J separately depend on g mod 3^{r−1}.
     - The quoted J values are for particular representatives. The sups over the lifts are 1.924 (r = 5) and 2.356 (r = 6).
     - Over all 54 classes at r = 6, V ∈ [0.242, 0.714] (not [0.28, 0.73]). Max V/(Q−1) is 0.375, 0.375, 0.328, 0.292 for r = 3..6.
   - **CORRECTION (the reduction was a tautology, mislabelled).**
     - J ≤ R needs no hypothesis (V ≥ −1).
     - V ≤ Q_{r−1} − 1 ≤ (5/3)^{r−1} − 1 by the trivial parity Cauchy–Schwarz bound (QUEUE item 96).
     - So "C½ ⟺ sup J ≤ Cγ^r (γ < 3)" is PROVED (paper) in two lines, without "polynomial Q". That hypothesis is false as a sup: E1 and D2 are shell-1 points with exponential Q.
     - The J-form is C½ restated, not a reduction.
   - **Novelty.** The ξ = 0 term is S1. V is the 6|Δ, a ≠ b slice of the ordinary first-letter collision sum. No earlier Parseval split of the charge was found. Closest relative: Lemma CE (§7.8e), whose derivative frequencies were Fourier-slice relabellings of neighbouring-lens spectra (INFERENCE, unchecked here).
