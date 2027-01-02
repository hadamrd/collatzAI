# The no-merge radius on the imaginary axis, and a sector beyond 3/4 (DRAFT, 2027-01-02)

Course Homework IV.6 ("prove a no-merge radius larger than 3/4 for conjugates away from the real axis; even r(φ) > 3/4
on one fixed sector would be new"). Script: `experiments/e546_imaginary_radius.py`. Prior-art grep (e1_theory §10,
ideas, LOG, drafts_collision_locus, drafts_e503_rigorous, course: "imaginary", "doubling", "x^m"): none.
This note does not bear on the Collatz conjecture.

**Summary.**
- **Prop A (PROVED, paper).** If g ≠ 0 is algebraic and has a purely imaginary conjugate s with |s| ≤ √3/2, then no two
  distinct words with equal length and equal total merge exactly at g.
- **Sharpness (PROVED, paper + one exact sign change; conditional on the family-B limit −3/4 of e1_theory §10.3, PROVED (paper), reviewed).** Letter scaling W_{mu}(x) = W_u(x^m) carries the negative-real
  family of e1_theory §10.3 to roots ±iy with y ↓ √3/2. So the radius on the imaginary axis is exactly √3/2 = 0.86603.
- **Prop B (PROVED, paper + explicit constants checked in exact rationals).** If |arg s ∓ π/2| ≤ 0.08 and |s| ≤ 0.8,
  no merge. So r(φ) ≥ 0.8 > 3/4 on a fixed sector, as the homework asks.
- **Corollary C (letter scaling, PROVED).** Upper bounds r(π(2j+1)/m) ≤ (3/4)^{1/m} and r(2πj/m) ≤ (3/4)^{1/m}
  for the no-merge radius function, from scaling the ±3/4 families.

## 0. Reduction (e1_theory Lemma 10.1, Prop 10.4)

Let u ≠ v have equal length L and equal total T, and let s ≠ 0 be a conjugate of g. As in Lemma 10.1, strip common last
letters (this uses s ≠ 0) and assume a_L < b_L. A merge W(u) = W(v) then reads

  1 + G_u = s^d (1 + G_v),  d = b_L − a_L ≥ 1,  G = Σ_{k≥1} 3^{−k} s^{r_k},  r_1 < r_2 < … (finite sums).   (★)

Used below: r_k ≥ k, i.e. positive and strictly increasing (r_1 = a_{L−1} ≥ 1 matters for the class c = 4 and for Prop B); the equal number of terms is not used. **CORRECTION (review):** the first version said r_k ≥ k was not used; it is.

**Class bound.** Fix a residue class c + 4ℤ with c ∈ {1, 2, 3, 4}, and 0 < R < 1. For any finite set of terms of G whose
exponents lie in that class, Σ 3^{−k}R^{r_k} < Σ_{j≥1} 3^{−j}R^{c+4(j−1)} = R^c/(3 − R⁴) =: S_c.
*Proof.* The j-th such term in increasing order has index k ≥ j and exponent ≥ c + 4(j − 1); the sum is finite, so the
inequality is strict. ∎

## 1. Prop A: the imaginary axis

Let s = iR with 0 < R ≤ √3/2 (the case s = −iR is its complex conjugate, which is also a conjugate of g). Then
Re(s^r) = R^r for r ≡ 0 (mod 4), −R^r for r ≡ 2, and 0 for r odd.

- Left side: Re(1 + G_u) ≥ 1 − (class-2 part) > 1 − S₂ = (3 − R⁴ − R²)/(3 − R⁴) =: ℓ(R) > 0.
- Right side: Re(s^d(1 + G_v)) = R^d cos(dπ/2) + Σ_k 3^{−k}R^{d+r_k}cos((d + r_k)π/2). Only exponents with
  d + r_k ≡ 0 (mod 4) contribute positively; they form the class c(d) ≡ −d (mod 4), c(d) ∈ {1, 2, 3, 4}. So
  Re(s^d(1 + G_v)) < R^d [cos(dπ/2) + S_{c(d)}].

Cases:
- d ≡ 2 (mod 4): R^d(−1 + S₂) < 0 < ℓ(R), since S₂ < 1.
- d ≡ 1: R^d S₃ ≤ R·R³/(3 − R⁴) = R⁴/(3 − R⁴). Need ℓ ≥ R⁴/(3 − R⁴), i.e. 2R⁴ + R² ≤ 3, i.e. R ≤ 1.
- d ≡ 3: R^d S₁ ≤ R³·R/(3 − R⁴), the same bound.
- d ≡ 0 (d ≥ 4): R^d(1 + S₄) = 3R^d/(3 − R⁴) ≤ 3R⁴/(3 − R⁴). Need ℓ ≥ 3R⁴/(3 − R⁴), i.e. 4R⁴ + R² − 3 ≤ 0, i.e.
  (4R² − 3)(R² + 1) ≤ 0, i.e. **R ≤ √3/2**.

In every case the real parts of the two sides of (★) differ (strict inequalities on both sides), a contradiction. ∎

*Checks (e546):* the four gaps in exact rationals on a grid of R² ∈ (0, 3/4] (the d ≡ 0 gap is exactly 0 at R² = 3/4 and
negative above); a DP over all exponent sets (≤ 8 terms, exponents ≤ 24, all d ≤ 8) at s = iR: min gap +0.739 (R = 0.6),
+0.279 (0.8), +1.9e−5 (√0.75, truncation), −0.020 (0.87), −0.185 (0.9).

## 2. Sharpness by letter scaling

**Lemma (letter scaling, PROVED).** For a word u = (a₁, …, a_L) and m ≥ 1 put mu = (ma₁, …, ma_L). Then
W_{mu}(x) = W_u(x^m). *Proof.* The total and all partial sums are multiplied by m: W_{mu}(x) = Σ 3^i x^{mT − mT_{i+1}}. ∎

So every root σ of D_{u,v} = W_u − W_v gives the m roots σ^{1/m}e^{2πij/m} of D_{mu,mv}, with the same equal-(L, T)
structure (totals scaled by m).

**Sharpness of Prop A.** The pair u = (3, 2⁵, 1, 1), v = (1, 1, 2⁵, 3) (e1_theory §10.3) has D_{u,v}(−0.7501)·
D_{u,v}(−3/4) < 0 (exact Fractions, e546), so D_{u,v} has a root σ ∈ (−0.7501, −3/4) and D_{2u,2v} has the roots ±i√|σ|,
of modulus in (√3/2, √0.7501] = (0.866025, 0.866083]. Along the family (3, 2^m, 1, 1) | (1, 1, 2^m, 3) the negative roots
tend to −3/4 (e1_theory §10.3, infinite-word limit), so the imaginary roots tend to ±i√3/2. Hence √3/2 is sharp for the
statement "no merges at any algebraic g ≠ 0 with a purely imaginary conjugate of modulus ≤ R".
*Caveat (sharpened by the review).* Sharpness is for algebraic g in general. (Forward pointer: §6 settles admissible sharpness up to 8.4e−37, and fully under a CONJ.) Whether it is sharp for **admissible** g (a root ≡ 2 mod 3 in ℤ₃) is
not settled here: square roots of units ≡ 2 mod 3 do not exist in ℤ₃, so admissible factors of D_{2u,2v} must come from
roots ≡ 1 mod 3 of the factors of D_{u,v}. The referee checked m = 1..7: the family-B factor carrying the root near −3/4 has roots mod 3 only at 0 (singular) and 2 (simple), never at 1, and f(x²) is irreducible. So the doubled family B gives **no admissible point** (VERIFIED, m ≤ 7), and sharpness for admissible g is open.
*Non-vacuity at admissible points (review):* x⁴ + 5x² + 3 is irreducible, has conjugates ±0.835i (and moduli 2.074), and a simple root ≡ 2 mod 3, so a Hensel root g ≡ 2 mod 3 exists; Prop A excludes merges there, and Theorem 10.7 does not reach it. Likewise 7x² + 5 (conjugates ±0.845i).

**Corollary C (upper bounds on the radius function).** Let r(φ) be the largest R such that no algebraic g ≠ 0 with a
conjugate s, arg s = φ and |s| < R, has merges. **CORRECTION (review):** the first wording was garbled. Scaling the positive family (conjugates ↓ 3/4, §10.3) and the negative family
(↑ −3/4) by m gives r(2πj/m) ≤ (3/4)^{1/m} and r(π(2j + 1)/m) ≤ (3/4)^{1/m}. On the imaginary axis (m = 2) this matches
Prop A. Elsewhere it is only an upper bound. (VERIFIED, floats, not part of the corollary:) the data (T ≤ 15) put the least non-real root modulus near 0.863 at
arg ≈ 2.15, below √3/2, so r is not constant off the axes.

## 3. Prop B: a sector

**Prop B.** Let s = Re^{iφ} with 0 < R ≤ 4/5 and |φ − π/2| ≤ 2/25 (or the conjugate sector). Then no merge.

*Proof.* Put α = φ − π/2 and s₀ = iR. For fixed exponent sets, the real-part gap Δ(s) = Re(1 + G_u(s)) − Re(s^d(1 + G_v(s)))
satisfies Δ(s₀) > γ_d(R) by §1 (γ₁ = γ₃ = ℓ − R⁴/(3 − R⁴), γ₂ = ℓ, γ₄ = ℓ − 3R⁴/(3 − R⁴); for d ≥ 4 the bound
R^d ≤ R⁴ was used, but below only d ≤ 4 is handled this way). Since |s^r − s₀^r| = R^r|e^{irα} − 1| ≤ rR^r|α|,

  |Δ(s) − Δ(s₀)| ≤ |α| [Σ_k 3^{−k} r_k R^{r_k} + dR^d + R^d Σ_k 3^{−k}(d + r_k)R^{r_k}] ≤ |α| Λ_d(R),
  Λ_d(R) = S′ + dR^d + R^d(dρ + S′),  ρ = R/(3 − R),  S′ = Σ_{k≥1} 3^{−k} max_{r≥k} rR^r.

For d ≥ 5 use the modulus instead: Re(1 + G_u(s)) ≥ ℓ(R) − |α|S′ and |s^d(1 + G_v)| ≤ R⁵·3/(3 − R).
All of γ_d, Λ_d, ℓ and the d ≥ 5 bound are monotone in R in the unfavourable direction, so it suffices to check R = 4/5.
There (e546, exact rationals, S′ ≤ 0.8190 with an explicit tail): margins γ_d − (2/25)Λ_d = +0.390, +0.506, +0.328, +0.0075
for d = 1, 2, 3, 4, and ℓ − (2/25)S′ − 3R⁵/(3 − R) = +0.241 for d ≥ 5. ∎
*Wrong variant:* at |α| = 1/10 the d = 4 margin is −0.060 (the method fails, as it must at some angle).
*Brute force (e546, T ≤ 12, 307,586 pairs with different last letters, numpy roots):* min root modulus in the sector
|arg ∓ π/2| ≤ 0.08 is 0.87337; on the axis 0.88037. Consistent with both propositions.

## 4. What this does and does not give

- The no-merge radius is **not** 3/4 in every direction: it is ≥ √3/2 on the imaginary axis (sharp) and ≥ 0.8 on an
  explicit sector. This is the first radius > 3/4 in a non-real direction (Lemma 10.1(ii) was already
  direction-dependent, on the positive axis). That Theorem 10.7's 3/4 is sharp only on the real axis is CONJ off the
  imaginary axis and the sector. **CORRECTION (review):** the first version said "first direction-dependent result" and
  stated the real-axis-only sharpness as fact.
- Mechanism (PROVED, review): the d ≡ 0 (mod 4) bounds of Prop A are exactly Prop 10.4's d-even bounds at t = s² = −R²,
  with threshold (4t + 3)(t − 1) > 0; letter doubling is the word-level version.
- Prop B is conservative (INFERENCE, review DP): the true real-part gap grows off the axis (at R = 0.85: +0.077 at α = 0,
  +0.130 at α = 0.08, +0.179 at α = 0.15). The method's own limits: α_max(4/5) = 0.08221, R_max(0.08) = 0.80142.
- Not addressed: the least non-real radius (data 0.863 near arg 2.15), admissible sharpness (later: §6), twisted coincidences
  (unequal totals).

## Review (fresh referee, 2027-01-02): no claim FAILS

(★) and the class bound HOLD (after the r_k ≥ k wording fix); Prop A HOLDS (independent exact exhaustive check on
exponent subsets of {1..14}, d ≤ 8; d = 4 binding: +0.00124 at t = 3/4, −0.00162 at t = 0.751); letter scaling HOLDS
(200 random exact cases); sharpness HOLDS WITH CAVEATS (σ = −0.7500264904, √|σ| = 0.8660407; conditional on the
family-B limit; not admissible for m ≤ 7); Prop B HOLDS (S′(4/5) = 0.818949250077 with a rigorous tail; margins
reproduced; monotonicity checked on R = 0.01..0.80); Corollary C HOLDS WITH CAVEATS (wording, non-constancy is
VERIFIED only). Independent root search T ≤ 13 (764,934 pairs): sector min 0.87154, axis min 0.88037. Novelty: no
earlier statement in the repo (only CONJ mentions in drafts_collision_locus §2.3, course IV.4/IV.6); literature not
checked. Labels: Prop A, letter scaling, Prop B PROVED (paper); sharpness PROVED (paper) given family B; none LEAN.

## 5. Admissible sharpness on the imaginary axis (2027-01-02, e553; not yet reviewed)

**Reduction (PROVED, one line).** An irreducible f ∈ ℚ[x] with a root iy (y > 0) also has the root −iy = conj(iy), so
f(x) and f(−x) share a root and f(−x) = ±f(x); irreducible ⇒ f = h(x²). An admissible g (root of f in ℤ₃, g ≡ 2 mod 3)
then makes −g ≡ 1 mod 3 a root too, so the same pair merges at g and at −g (both the even and odd parts of D vanish).
Admissibility is decided rigorously by Hensel (some a ≡ 2 mod 3 with v₃(f(a)) > 2v₃(f′(a))).

**Data (VERIFIED, all pruned pairs).**

| T ≤ | even irreducible factors with an imaginary root | admissible | least \|s\|, all | least \|s\|, admissible |
|---|---|---|---|---|
| 12 | 44 | 1 | 0.880372 | 1.180105 (x⁶ + 2x⁴ + 3x² + 3) |
| 14 | 203 | 2 | 0.869239 | 0.946807 (x¹⁰ + x⁸ + x⁶ + 3x⁴ + 12x² + 9, pair (1,6,2,5)\|(7,4,2,1)) |

Control: the doubled family-B pair (6,4,2,2)|(2,2,4,6) carries x⁸ + 4x⁶ + 3x⁴ + 12x² + 9 (root 0.880372), which is not
admissible; the naive "f(2) ≡ 0 mod 3" test disagrees with the Hensel test on 1 factor (T ≤ 10), so the lifting matters.
Pattern: the near-extremal factors have h(y) ≡ y^j(y − 1)² mod 3 (a double root at y ≡ 1), and the lift fails.

**Reading.** Admissible imaginary-axis merges are rare (2 of 203), but the least admissible modulus is falling
(1.180 → 0.947), so the data do **not** support a gap above √3/2 for admissible g. Open (CONJ neither way). **CORRECTION (later the same day):** superseded by §6, which gives admissible imaginary roots within 8.4e−37 of √3/2; the rarity at T ≤ 14 was a small-T effect.

## 6. Admissible sharpness by splicing (2027-01-02, e556, e556b, e556_review; reviewed, no substantive claim fails)

**Concatenation identity** (PROVED, one line from the definition W_u(x) = Σ_i 3^i x^{T−S_{i+1}}):
W_{uu'}(x) = x^{T'}·W_u(x) + 3^{L}·W_{u'}(x), with L = len u and T' = total of u'. Hence for pairs (u₁, v₁), (u₂, v₂) of
equal (L, T) and a common middle w, D_{u₁wu₂, v₁wv₂} = x^{T_w + T₂}·D₁ + 3^{L₁ + L_w}·D₂.

**Trap (recorded because the first search fell into it).** y = 1 is a root of every equal-length pair polynomial
(W_u(1) = Σ 3^i), in its own factor y − 1, so it must be stripped before testing for roots ≡ 1 mod 3.

**Construction.** Ingredient (u₁, v₁) = (4, 1, 2) | (1, 5, 1): D₁ = −y(y − 1)²(y³ + 2y² + 3y + 3), and the cubic has a
simple root α ≡ 1 mod 3 in ℤ₃ (Hensel). Family B (u₂, v₂) = (3, 2^m, 1, 1) | (1, 1, 2^m, 3), real roots σ_m → −3/4 from
below (e1_theory §10.3). Splice with w = 1^k:
  P_m(y) = y^{k + 2m + 5}·D₁(y) + 3^{3 + k}·D_B(y),
and double every letter: f_m(x) = P_m(x²) = D_{U,V}(x), U = 2·(u₁ 1^k u₂), V = 2·(v₁ 1^k v₂) (equal length and total; first
letters 8 ≠ 2, last letters 2 ≠ 6).

**(a) Complex side** (PROVED (paper) after review; the referee wrote out the normalisation: 3^{−(m+2)}D_B → F(y) = −y(4y + 3)(y − 1)/(3(3 − y²)) uniformly on compacts of |y| < √3, simple zero at −3/4; the splice term over 3^{m+5+k} is O((|y|/3)^k (y²/3)^m), the same order as the family-B tail error; IVT then gives σ′_m → −3/4, and Prop A gives σ′_m < −3/4; observed rate 3/16 per step of m; CORRECTION (review): the exponent is k + 2m + 5, since T(u₂) = 2m + 5, not k + 2m + 7 as first written): near −3/4 the first term is y^{2m+k+7}·O(1) while D_B, normalised as in the
family-B limit, converges to a function with a simple zero at −3/4; the extra term is smaller by |y|^{2m}/3^m → 0. So P_m
has a real root σ′_m → −3/4, and f_m has the roots ±i√|σ′_m|, of modulus → √3/2 (and > √3/2 by Prop A).

**(b) 3-adic side** (PROVED (paper)): P_m(α) = 3^{3+k}·D_B(α) and P′_m(α) = α^{k+2m+5}·D₁′(α) + O(3^{3+k}), with
c = v₃(D₁′(α)) finite and independent of m. So for 3 + k > 2c, Hensel gives a root α′_m ≡ α ≡ 1 mod 3 of P_m, uniformly in
m (review: α ≡ 19 mod 27, c = 4, so k ≥ 6 suffices; v₃(α′_m − α) ≥ 3 + k − c ≥ 11 > 2 = v₃(α − 1), so α′_m ≠ 1, 0 and α′_m is a root of P_m/(y(y − 1)); observed v₃(α′ − α) = 13); then ±√α′_m are roots of f_m in ℤ₃, one ≡ 2 mod 3.

**(c) Same factor** (computer-assisted, exact; CORRECTION (review): the committed e556 ran m = 2..8 at the P level and e556b m = 2, 4, 6, 8, 10 at the x level, not "m = 2..10" at both; the referee's e556_review/r4.py certifies h_m = P_m/(y(y − 1)) irreducible by mod-p factor-degree sets for every m = 2..48 at k = 12, j = 1 always, independently of sympy's factor_list; h(x²) is irreducible because h has a negative real root; minimal k = 2 at m = 3, and the k = 0, 1 failures are rigorous by a complete residue-tree search, r3.py): the irreducible factor of P_m carrying σ′_m
is P_m/(y(y − 1)^j), degree deg P_m − 2, and it carries a Hensel root ≡ 1 mod 3. On the doubled words directly (e556b, no
reduction used): the factor of f_m with the imaginary root is even and has a Hensel root ≡ 2 mod 3:

| m | len, T of U | factor degree | \|s\| − √3/2 |
|---|---|---|---|
| 2 | 20, 56 | 50 | 2.405e−3 |
| 4 | 22, 64 | 58 | 8.169e−5 |
| 6 | 24, 72 | 66 | 2.867e−6 |
| 8 | 26, 80 | 74 | 1.008e−7 |
| 10 | 28, 88 | 82 | 3.543e−9 |

(|s| from exact bisection of h(y) = f_m(√y) on rationals, 110 halvings.) Wrong variant: without padding (k = 0, and k = 1 at
m = 3) the factor is NOT admissible.

**Definition.** The admissible imaginary-axis radius is inf |s| over purely imaginary conjugates s of admissible g (a root
≡ 2 mod 3 in ℤ₃) at which two distinct equal-(L, T) words merge.

**Consequence.** The admissible imaginary-axis radius lies in [√3/2, √3/2 + 8.4·10⁻³⁷] (Prop A + m = 48, e556_review/r4.py;
computer-assisted, exact; the m = 10 value 3.6·10⁻⁹ from e556b was the first version). It equals √3/2 if (c) holds for infinitely many m (CONJ: h_m is irreducible for infinitely many m; only "σ′_m and α′_m in the same ℚ-factor" is needed. Review: mod 2, 5, 7 degree patterns look random, mod 5 always has a linear factor for m ≤ 40, and no 3-adic Newton-polygon argument can work since h has a root in ℚ₃). Reading:
admissibility is not an obstruction to sharpness; the e553 rarity (2 of 203) was a small-T effect, (INFERENCE; review: not shown that long words are needed, since m = 3, k = 2 already works at length 11, T = 40 after doubling).

## 7. Closing the §6 CONJ: same factor for infinitely many m (2027-01-02, student C, e558_splice_irreducible; DRAFT, referee running)

**Claim.** For k = 12 and every m ≡ 3, 5 (mod 6) with m ≥ 118, σ′_m and α′_m lie in the same irreducible factor of h_m; so
the admissible imaginary-axis radius is **exactly √3/2** (given §6(a), (b), Prop A, Capelli doubling). Bonus: h_m is
irreducible for every m ≡ 3, 5 (mod 6) (paper for m ≥ 118; exact mod-p certificates for 3 ≤ m ≤ 160 in these classes).

**Closed form** (exact check m = 1..24 by me, m = 1..40 and several k by the student):
(y² − 3)·D_B = y(y − 1)[3^{m+1}(4y + 3) − y^{2m+3}(y + 4)], so (y² − 3)h_m = y^{2m+3}B(y) + 3^m C(y) with B, C independent of m
(B = y¹⁴(y² − 3)E − 3¹⁵(y + 4), C = 3¹⁶(4y + 3), E = −(y − 1)(y³ + 2y² + 3y + 3)). h_m is monic up to sign, h_m(0) = −3^{m+16}.

**Step 1 (3-adic Newton polygon).** Segments (length, drop) = (1, 1), (2m + 16, m + 14), (2, 1), (2, 0) (checked by me at
m = 3, 5, 9, 11; student: m = 1..300 and by hand). gcd(2m + 16, m + 14) = gcd(m + 14, 12) = 1 iff m ≡ 3, 5 (mod 6); then the long
segment is one ℚ₃-irreducible factor (ramification divisible by 2m + 16), so one ℚ-factor F contains it and every other
ℚ-factor has degree ≤ 5.

**Step 2 (height).** If a factor g ≠ F (deg d ≤ 5) contains z ∈ {σ′, α′}: ζ = z²/3 satisfies ζ^m = −C(z)/(z³B(z)) (B(z) ≠ 0
since gcd(B, C) = 1 and z is integral). z is an algebraic integer, so m·h(ζ) ≤ H := log max_{|y| ≤ 3} max(|C|, |y³B|) = 25.85
(all roots |y| < 3, Sturm). Lower bounds: at α′ ∈ ℚ₃ (local degree 1), |ζ|₃ = 3, so h(ζ) ≥ log 3/d; at σ′ real,
h(ζ) ≥ log(3/σ′²)/d. Hence m ≤ 117.6 (or 78.4). For m ≥ 118 both lie in F. ∎ (paper; not yet refereed)

Wrong variants: (y − 4)h_m keeps the polygon shape but the unit root 4 sits in y − 4, and the proof breaks exactly at
B(z) ≠ 0 (gcd becomes y − 4); unstripped P_m: root 1 in y − 1 and Q_m(1) ≠ 0. m ≢ 3, 5 (mod 6): method does not certify
(limit, not counterexample).

## 8. The π/3 and 2π/3 rays at admissible points (2027-01-02, student B, e557_admissible_rays; DRAFT, referee running)

Front pair (1, 3) | (3, 1): D₁ = y³ − y, simple root −1 with D₁′(−1) = 2 a unit. Splice with family B and triple every letter:
U = (3, 9, 9, 6^m, 3, 3), V = (9, 3, 3, 3, 6^m, 9) (k = 0). D_B(−1) = 3^{m+1} − 3 (paper), so Hensel gives α′ with
v₃(α′ + 1) = 3 + k, i.e. α′ ≡ 8 mod 9, which is the cube of a unit ≡ 2 mod 3 (cubes of units are exactly ≡ ±1 mod 9).
Complex side as §6(a). Same factor and irreducibility of h(x³) (Capelli certificate: a prime p ≡ 1 mod 3 with a non-cube
root of h mod p): computer-assisted for m = 1..60 (k = 0); h splits off y² + 3y + 3 exactly when m ≡ 0 mod 6, which carries
neither root. |s| − (3/4)^{1/3} = 1.01e−2 (m = 1), 2.51e−9 (m = 10), 3.88e−31 (m = 40), **1.12e−45 (m = 60)**. So the admissible
π/3 radius is in [(3/4)^{1/3}, (3/4)^{1/3} + 1.2e−45]. Wrong variants (rigorous residue trees): tripled family B alone has
no root ≡ 8 mod 9 (although the naive test f(2) ≡ 0 mod 3 passes); front pairs with roots only ≡ 2, 5 mod 9 fail.
2π/3: tripled family A (N, 1^m, 2) | (1^m, N + 1, 1), odd N, is admissible with no splice once m ≥ v₃(N − 1) + 2; 14 exact
cases down to gap 5.74e−12 (so the upper bound (3/4)^{1/3} at 2π/3 holds at admissible points; sharpness there is open
since Prop D gives only 0.905). Side note: on the positive real axis, family A with even N has no ℤ₃ root on the carrying
factor (e1_theory §10.3's "Hensel-admissible" is true for odd N only). Bonus (VERIFIED): 5-scaling gives admissible points
on π/5, 3π/5 (m = 2, 3, 4).
