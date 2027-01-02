# The complex collision locus Z (draft, e508; 2027-01-02)

Internal draft. Nothing here is LEAN. Labels on every claim. Experiment: `experiments/e508_collision_locus.py`
(docstring lists the subcommands and the run log); summaries in `experiments/data/e508_*.json`; figures in
`paper/figs/e508_*.png`. Root caches (62 M roots, about 0.5 GB) were kept in a scratch directory, not in the repo.

**Object.** For words u, v of equal length L and equal total T, W_u(x) = Σ_{i<L} 3^i x^{T−T_{i+1}} and
D = W_u − W_v. Z_T is the set of complex roots (≠ 0, 1) of all such D with total ≤ T, Z = ∪_T Z_T. A root s of D is
exactly a point where u and v merge at g = s (e1_theory §10), so Z is the archimedean picture of all possible exact
merge points.

## 0. Computation (VERIFIED)

- Pairs: a₁ ≠ b₁, a_L ≠ b_L, and moreover min(a₁, b₁) = 1 and min(a_L, b_L) = 1. Adding 1 to both first letters leaves
  D unchanged, and adding 1 to both last letters multiplies D by x, so these pairs already give every polynomial
  (PROVED, one line each; it explained the exact 2-to-1 duplication seen in the first run).
- Normal form: strip x^{min(a_L, b_L)}, divide by (x − 1) as often as exact, leading coefficient +1. Dedupe by a 64-bit
  double hash over all T. Roots by batched companion-matrix eigenvalues.
- Sizes. T = 13: 310,726 pairs, 271,110 new polynomials. T = 14: 1,202,852 pairs, 1,033,804 new. T = 15: about 4.6 M
  pairs, 47.4 M new roots. |Z_15| = 62,353,037 roots with multiplicity (one per distinct polynomial).
- Accuracy: max relative residual |D(s)|/Σ|c_j||s|^j ≤ 1.8e−14 on samples (T ≤ 14). Multiple roots are less accurate
  (about 1e−4); atom counts use a 1e−5 grid.
- Controls. The min modulus reproduces the §10.4 reviewer's independent values exactly: 0.750142 (T = 13), 0.750035
  (T = 14). T = 15 gives 0.7500265. Every min-modulus root is real and negative.
  The min positive real root is 0.778423 (T = 13; the reviewer's 0.7784), 0.770684 (T = 14), 0.765422 (T = 15).
  These are exactly the family roots of §3.

## 1. Pictures

| figure | content |
|---|---|
| `e508_Z15_full.png` | Z_15, log-density; circles \|s\| = 3/4, 1, √3, 4 |
| `e508_Z15_inner.png` | inner part, \|Re\| ≤ 1.9 |
| `e508_Z15_zoom_p34.png` | near +3/4 and +1 (real spike), points dilated 1 px |
| `e508_Z15_zoom_m34.png` | near −3/4 (real spike) |
| `e508_Z15_zoom_m1.png` | near −1 (arc texture) |
| `e508_Z15_zoom_m4.png` | near −4 (outer spike, image of the −3/4 spike under s ↦ 3/s) |
| `e508_Z15_zoom_boundary.png` | inner boundary at arg 60–75° ("cauliflower" clusters) |
| `e508_Z15_zoom_hole.png` | the empty disc around the root of x² + 3x + 3 |
| `e508_admissible_T12_adm.png`, `_nonadm.png` | roots of irreducible factors (T ≤ 12) with / without a ℤ₃ root ≡ 2 mod 3 |

Rendered with PIL (matplotlib is not installed on this box), single-hue log-density scale.

## 2. Geometry

### 2.1 Exact symmetry s ↦ 3/s (PROVED; VERIFIED)

**Proposition 2.1.** Z_T is invariant under s ↦ 3/s, for each T, with the single exception that s = 3 pairs with the
excluded point 1. Together with conjugation, Z_T is also invariant under inversion in the circle |s| = √3
(s ↦ 3/s̄).
*Proof.* By e1_theory §9.2, W(u) − W(v) = g^{T−1}(g − 1)/2·(Π_u − Π_v). The formal identity
Π_{u*}(t) = (3/t)^E t^{1−L} Π_u(3/t) (§9.2 CORRECTION) gives (Π_{u*} − Π_{v*})(3/s) = s^E (3/s)^{1−L}(Π_u − Π_v)(s).
The pair u*, v* has the same total T (with L* = E + 1). Non-primitive dual pairs contribute roots of primitive pairs
of total ≤ T, so the union Z_T is mapped onto itself, multiplicities included, away from s ∈ {1, 3}. A double root
of D at 1 becomes a root at 3 of the dual; the factor x − 3 indeed occurs (81 times among the factors for T ≤ 12). ∎
- Numerical check (T = 13, 3,236,442 distinct points): 100 % of 3/s land within 1e−4 of Z_13, and all but one point
  (presumably s = 3) within 1e−5. Wrong variants at the same 1e−4 tolerance: 2/s 12 %, 4/s 13 %, −s 16 %,
  1/s 4 %, 3/s + 1e−3 16 %.
- Also at every T = 13, 14, 15: min|s|·max|s| = 3.000000 and r_in(φ)·r_out(−φ) = 3.0000 in all 36 sectors.
- So there is no s ↦ −s symmetry (the −1 barrier breaks it; see also §2.6).

**Corollary 2.2 (outer radius 4).** No root has |s| > 4 (computer-assisted, inherits Theorem 10.7's label, review
pending). No real root has |s| ≥ 4 (PROVED, paper: Prop 10.4 plus Prop 2.1).
So Z lies in the closed annulus 3/4 ≤ |s| ≤ 4. Both radii are sharp, approached along the real spikes of §2.3
(max|s| = 3.99925, 3.99981, 3.99986 at T = 13, 14, 15; all at −4).

### 2.2 Where the mass is: the ring |s| ≈ √3 (identity PROVED; concentration INFERENCE)

- **Identity (PROVED, elementary).** A normalized D (pruned pair) has leading coefficient 1 and constant term
  ±3^{L−2}: the two terms 3^{L−1} cancel, the next lowest term is 3^{L−2}x^{min(a_L, b_L)}, and dividing by
  (x − 1) keeps |constant|. So the product of root moduli is 3^{L−2}, and mean log|s| = (L − 2) log 3 / deg with
  deg ≤ T − 3.
- Pairs concentrate at L ≈ T/2 (their count is about C(T−1, L−1)²), so the mean log-modulus tends to ½ log 3. The
  circle |s| = √3 is also the fixed circle of the inversion s ↦ 3/s̄ (consistent: L − 2 ↦ E − 1 under duality).
- Data. The radial density in log|s| peaks in the bin containing √3. The fraction of roots with 1.65 < |s| < 1.82
  grows: 15.2 %, 15.8 %, 16.4 % (T = 13, 14, 15). The fraction with 0.95 < |s| < 1.05 falls: 4.5 %, 4.2 %, 3.9 %.
- INFERENCE (Erdős–Turán type, not proved): the normalized root-counting measure of Z_T concentrates on |s| = √3 as
  T → ∞. The visible band is still wide at T = 15.
- (The printed radial asymmetry max 0.195 → 0.10 is a binning artefact. √3 is a bin edge and the heavy atoms of
  modulus √3 fall on one side; the point-level test above is exact.)

### 2.3 The hole, and the two real spikes (VERIFIED, with families PROVED)

- **Non-real points stay well outside 3/4.** The min modulus of non-real roots (|Im s| > 1e−3) is 0.86523, 0.86368,
  0.86333 at T = 13, 14, 15, always near s ≈ −0.475 + 0.721i (arg ≈ 123°). The increments (1.6e−3, 3.5e−4) shrink
  by a factor ≈ 0.22 per T. VERIFIED to T = 15; INFERENCE: the limit is about 0.863.
- By 5° sector, the non-real inner radius is 0.86–0.93 for arg ∈ [15°, 180°] (T = 15). It is larger (0.99–1.03) in the
  5–15° sectors next to the positive axis, but there it decreases fastest with T (1.063 → 1.021 → 0.991 in 5–10°).
  So the corner behaviour near arg 0 and π is not settled at T = 15.
- **Inside |s − (±3/4)| < 0.18 every root is real**, at T = 13, 14, 15 (annulus census, all annuli ≥ 99 % real).
  The inner boundary reaches 3/4 only along two one-dimensional real spikes. The positive spike starts at the
  family-A tip (0.7654 at T = 15) and the negative spike at the family-B tip (−0.7500265). By Prop 2.1 the outer
  boundary has the mirror spikes at +4 and −4.
- **Consequence for Theorem 10.7 (INFERENCE / CONJ).** The radius 3/4 is sharp only along the real axis. For non-real
  conjugates the true no-merge radius looks like about 0.86 (away from the real directions). A sector-dependent
  radius r(φ) > 3/4 for φ ∉ {0, π} is a natural CONJ; no proof attempted.
- Spike profile at −3/4: the count in the annuli |s + 3/4| ∈ [(3/4)^{j+1}, (3/4)^j) decays like (3/4)^{1.44 j}
  (j = 8 … 20). It has the same shape at T = 13, 14, 15; each annulus grows by a factor 3.8–3.9 per T. On top sits a
  ladder modulation of period about 3 annuli ((3/4)³ ≈ 0.42 ≈ √(3/16) = 0.433, the per-unit-T rate of family B).
  VERIFIED (counts); the period reading is INFERENCE.

### 2.4 Self-similar boundary ("cauliflower"), holes at special points (VERIFIED pictures; INFERENCE readings)

- Both the inner boundary (|s| ≈ 0.86–1.0) and its image the outer boundary (|s| ≈ 3.0–3.5) are made of clusters
  with sub-clusters (zoom_boundary). They look like the pictures of the Barnsley–Harrington set (§4).
  SPECULATION: each cluster is a scaled copy of local structure around an atom (a low-height merge point). Not
  quantified.
- **Atoms.** The heaviest points of Z_14 (multiplicity = number of distinct D vanishing there):
  - −1 and its dual −3: 17,577 each (Z_13: 6,209; Z_15: 49,929);
  - ±i√3 (x² + 3): 11,409;
  - √3 e^{±5πi/6} (x² + 3x + 3): 8,033;
  - ±√3 (x² − 3): 3,566;
  - e^{±2πi/3} and its dual (x² + x + 1, x² + 3x + 9): 1,843;
  - 3^{1/3}-type points (x³ + 3, x³ + 9): about 1,540.
  - E1 is a modest atom: 283 at T = 14, 595 at T = 15.
  - 15.6 % of Z_14's roots sit on points of multiplicity ≥ 2.
- **Holes at some atoms (VERIFIED; not explained).** Around √3 e^{5πi/6} (x² + 3x + 3) the disc of radius 0.016
  holds no other root of Z_14. Its count in r = 0.03 is 0.17 of the background. At ±i√3 (x² + 3) the nearest other
  root is at 0.004 (ratio 0.60). The probe over 37 low-height quadratic points (T = 14) finds median ratios: Eisenstein
  0.83 (n = 6), admissible 0.94 (n = 9), other 0.97 (n = 22).
  - Only 2 of the 6 Eisenstein points are holes: x² − 3x + 3, the mirror of x² + 3x + 3 under s ↦ −s, has ratio 0.92.
  - So "holes sit at 3-adically ramified points" is **refuted as a general rule**. The two holes are unexplained.
- **Arcs around −1 (VERIFIED picture, weak statistics).** zoom_m1 shows concentric arcs around −1 on both sides of the
  real axis. The |s + 1| profile has only weak dips (0.054–0.058, 0.068–0.072, the same at T = 13 and 14). −1 is the
  densest neighbourhood measured (153,003 roots within 0.01 at T = 15, against 48,165 at e^{2πi/3} and 372 at
  e^{0.9πi}). The dual point −3 is the image picture.
- **Near +1 / +3.** The largest empty discs with centre in 1 < |s| < 3 sit next to s = 3 (the image of the
  neighbourhood of the excluded point 1): radius 0.17, 0.12, 0.09 at T = 13, 14, 15. They shrink, so INFERENCE: this
  is a truncation effect, not a true hole. No other hole of radius ≥ 0.04 was found at grid 0.01.

### 2.5 Connectedness (INFERENCE)

8-connected components of the occupied-pixel set:

| grid h | T = 13 | T = 14 | T = 15 |
|---|---|---|---|
| 0.02 | 93 comps, largest 99.7 % | 35, 99.9 % | 15, 99.8 % |
| 0.01 | 1,495, 98.3 % | 596, 99.5 % | 306, 99.8 % |
| 0.005 | 21,416, two halves 41.5 % + 41.4 % | 6,777, 98.0 % | 2,709, 99.4 % |

At h = 0.005 the upper and lower halves joined between T = 13 and T = 14, and satellites are absorbed as T grows.
INFERENCE: the closure of Z is plausibly connected (cf. Bousch's theorem for the Barnsley–Harrington set, §4). No
proof; pixel connectivity at finite T is only suggestive.

### 2.6 Admissible points (VERIFIED, T ≤ 12)

- All 92,935 distinct irreducible factors of all normalized D with total ≤ 12 were factored (sympy).
- 28,334 (30.5 %) have a ℤ₃ root ≡ 2 mod 3, certified by the generalized Hensel lemma v₃(f(r)) > 2v₃(f′(r)) at a
  residue mod 3^40. None undecided. x + 1 (the barrier) and x² + x + 3 (E1) are among them.
- The heavy atoms x² + 3, x² + 3x + 3, x² − 3, x² + x + 1 and x + 3 are **not** admissible.
- The admissible fraction is flat in |s| (0.30–0.33 on 0.75–2.0), dips on 2–3.3 (0.22–0.27) and rises on 3.34–4
  (0.46, the negative spike).
- Positive real admissible roots lie in [0.790, 2.773]; non-admissible ones reach 3.807 (T ≤ 12).
  INFERENCE / truncation caveat: whether the positive spike beyond ≈ 2.8 is never admissible is open.
- Admissibility is not duality-invariant (as it must be: 3/g is a non-unit when g is a unit). 33 % of the 3/s images
  of admissible roots are admissible, about the base rate. The inner boundary of the admissible subset equals that of
  all roots to within about 0.01 per 15° sector.
- The admissible min conjugate modulus is 0.750760 (T ≤ 12; family B's factor). That matches §10.3: the family-B
  factors are admissible.

## 3. The two families: exact equations and accumulation rates (PROVED, paper; VERIFIED)

Summing the geometric series (identities checked symbolically with sympy for (N, m) ∈ {2, 5, 7} × {1, 3, 4} and
m ∈ {1, 2, 5}; roots re-checked in mpmath at 60 digits, |D(root)|/|W_u(root)| ≤ 1.5e−61):

- **Family A**, u = (N, 1^m, 2), v = (1^m, N+1, 1) (T = N + m + 2):
  (3 − x)·D = 3^m·x·F_A(x), where F_A(x) = 4x − 3 − x^{N+1}(1 − (x/3)^m) − x²(x/3)^m.
  The root just above 3/4 is at 3/4 + δ with
  δ = ¼[(3/4)^{N+1}(1 − 4^{−m}) + (9/16)4^{−m}]·(1 + o(1)) (ratio → 1.000 as N, m grow; e.g. 1.001 at N = 30, m = 8).
  So the approach is geometric with ratio 3/4 in N and 1/4 in m, **two-parameter**. For fixed m, δ saturates at
  about (9/64)4^{−m} (m = 2: 9.23e−3, m = 4: 5.54e−4), so both parameters must grow.
  The best family-A approach at total T decays by about 0.78 per unit T (T = 20: 4.19e−3, T = 30: 3.73e−4, i.e. 0.785 per T on average).
  The optimal balance predicts exp(−log(4/3)·log 4/log(16/3)) = 0.788 asymptotically.
- **Family B**, u = (3, 2^m, 1, 1), v = (1, 1, 2^m, 3) (T = 2m + 5):
  (3 − x²)·D = −3^{m+1}·x(x − 1)·F_B(x), where F_B(x) = 4x + 3 − (x + 4)·x^{2m+3}/3^{m+1}.
  The root just below −3/4 is at −3/4 − δ_m with δ_m = (117/1024)(3/16)^m·(1 + O((3/16)^m))
  (δ_m/prediction = 1.0020, 1.00045, 1.00010, 1.000021 at m = 4 … 7; 1 to 8 digits at m = 12). Geometric with ratio
  3/16 per m, i.e. √(3/16) = 0.433 per unit T: faster than family A, which is why the min modulus of Z_T is always
  the negative root.
  The infinite-word limit −3s(s − 1)(4s + 3) of §10.3 is the m → ∞ form of F_B.
- **F_B is self-dual.** Substituting x = 3/y into F_B(x) = 0 gives F_B(y) = 0 (PROVED, one line). So family B's roots
  near −3/4 and near −4 come in pairs s, 3/s. Family A is not self-dual; its dual family supplies the spike at +4.
- **Self-similarity near ±3/4, precisely.** Near +3/4 the family roots are 3/4 + ¼(3/4)^{N+1}h + …, with the
  correction "h" a function of the rest of the word. Near −3/4 they are −3/4 − c(3/16)^m + …. So the local picture
  at ±3/4 is a union of geometric ladders (ratios 3/4, 1/4 at +3/4; 3/16 at −3/4), confined to the real line within
  distance 0.18 (§2.3). INFERENCE: apart from these ladders there is no 2-D self-similar structure at ±3/4 to see,
  because there are no non-real roots there.

## 4. Literature pointers (SOURCED-from-memory; not re-checked, no web search)

- Barnsley–Harrington (1985, "A Mandelbrot set for pairs of linear maps") studied M = {λ : the attractor of
  z ↦ λz ± 1 is connected}. Equivalently, M is the closure of the roots in the unit disc of power series with
  coefficients in {−1, 0, 1}.
- Bousch (1988/1992) proved M connected and locally connected.
- Bandt (2002) made the pictures, found the "antenna"/spike and interior structure, and conjectured that interior
  points are dense away from the real axis. Solomyak–Xu (2003) linked M to complex Bernoulli convolutions.
  Solomyak (2005) proved asymptotic self-similarity of M at certain boundary points. Calegari–Koch–Walker (2017)
  proved Bandt's conjecture.
- Odlyzko–Poonen (1993) treated the roots of 0–1 polynomials: an annulus-shaped closure with fractal boundary,
  connected. Beaucoup–Borwein–Boyd–Pinner (1998) found extremal real roots of restricted-coefficient power series,
  as in our real spikes. Shmerkin–Solomyak (2006) treated zeros of {−1, 0, 1} power series and connectedness loci of
  self-affine sets. Thurston's "master teapot" pictures of entropy/Galois conjugates are another relative.

What is structurally different here (PROVED for the reformulations; the rest INFERENCE):
- After reindexing from the end (e1_theory §10.4), D/3^{L−2}s^{a} = 1 + G_u − s^d(1 + G_v) with
  G = Σ_k 3^{−k}s^{r_k}, r strictly increasing. The **weights decay with the index k, not with the exponent**. The
  coefficient attached to s^r is ±3^{−(number of earlier terms)}, so the coefficient set depends on the sparsity
  pattern. In the Barnsley–Harrington setting the coefficient of s^n is a digit independent of the other digits.
- In path form (§9.2), Π is the vertex sum of a lattice path, i.e. a point of the (finite-level) attractor of the
  two-map IFS {z ↦ 1 + xz, z ↦ 1 + yz}, with x = 3/s and y = 1/s. So Z is the set of parameters where two codings
  *of the same type* (same numbers of each map, same endpoint (L − 1, E)) coincide, for a pair of similitudes with
  **fixed ratio 3 between their contractions** and a common fixed translation.
  - Barnsley–Harrington is the equal-ratio, opposite-translation case, with no type constraint.
  - The type constraint is why the collision matters for Tao's measure: the letter weights depend only on (L, E).
  - The unequal ratio is why s ↦ 3/s, not s ↦ 1/s, is the symmetry.
- The natural domain is an annulus 3/4 ≤ |s| ≤ 4 with two real spikes on each side, rather than a subset of the unit
  disc. The inner and outer radii are tied by the duality.

## 5. Pre-registered test (written before the test was computed)

Written 2027-01-02, before running `e508_collision_locus.py test`. Only the root computation (`roots`) had been run
at this point; no feature had been evaluated at any merge polynomial.

**Prediction.** Points whose conjugates sit in denser parts of Z have higher θ_c.

**Point sets.**
- P1 (primary): the 12 shell-1 collision-class polynomials of overlap_locus §12 with their certified θ_c^(4)
  (x² + x + 3 0.5199, x³ + x² + 3 0.5063, x³ + x² − 3 0.5051, x³ + 4x² + 3x + 3 0.5045, x² − 2x + 3 0.5017,
  x⁴ + x³ + 3 0.5013, x⁴ + x³ + 4x² + 4x + 3 0.5011, x⁴ + x³ + x² + x + 3 0.5011, x⁴ + x³ − 3 0.5012,
  x⁴ + x³ + 3x² + 3x + 3 0.5011, x⁴ − 2x³ + 3x² − 3x + 3 0.5001, x⁴ + x³ + 3x² + 3 0.5000).
- P2 (secondary, mixed methods): the best available values: E1 0.564, D2 0.542, R1b 0.532, shell-2 root 0.530,
  L5 root 0.521, D4 0.515, R5 0.512 (numerical, e336 depth 16), x² − 2x + 3 ≥ 0.51396 (pointwise renewal, e501);
  R1b, shell-2, L5 polynomials to be identified from their defining pairs by factoring and matching the mod 3^19
  residues.

**Primary feature F1 (background density).** For each conjugate s of the polynomial f: the number of roots of
Z_T (T = the largest total computed, multiplicity = number of distinct normalised D's) in the disc |z − s| < 0.05,
after removing every root within 1e-5 of a root of f (so the atom of f itself is not counted). F1(f) = mean over the
conjugates of log(1 + count).

**Decision rule.** Spearman ρ between F1 and θ_c^(4) over P1 (average ranks for ties), one-sided permutation p-value
(10⁵ permutations). PASS iff ρ > 0 and p < 0.05. Anything else is a FAIL of the prediction and is reported as such.
Also reported, with no prediction attached (exploratory): F1 on P2; F1 at radii 0.02 and 0.1; min conjugate modulus;
distance of the nearest conjugate to |s| = 3/4; atom weight (number of distinct normalised D's vanishing at f,
T ≤ Tmax); number of word pairs merging exactly at f (total ≤ 16) and the shortest merge length; degree.
With about 12 points this is exploratory whatever the outcome.

### 5.1 Result (computed after the text above; T = 15)

- Identification (sympy, f(r) ≡ 0 mod 3^19 at the catalogue residue):
  - R1b = x³ + x² + 3x + 9;
  - shell-2 root = x³ + 4x² + 3x + 9;
  - L5 root = x⁴ + x³ + 3x² + 9x + 27;
  - D4 = x³ + x² − 3 and R5 = x³ + 4x² + 3x + 3 (so D4 and R5 are in P1 too).
- Deviation from the text: merge counts use total ≤ 17 (not 16). Both are exploratory, not part of the decision.
- **Pre-registered outcome: PASS.** On P1, ρ(F1 at r = 0.05, θ_c^(4)) = +0.613, one-sided p = 0.019.
- **But it does not survive the obvious confounds (post hoc, labelled).**
  - Degree: ρ(degree, θ_c^(4)) = −0.83, and ρ(F1, degree) = −0.53.
  - Real conjugates: ρ(F1, number of real conjugates) = +0.78. Real conjugates sit on the dense real filament;
    D2's real root has 281,535 neighbours within 0.05, against about 50,000 for its complex pair.
  - Partial Spearman of F1 on θ_c^(4) given degree: +0.36. Restricted to non-real conjugates and given degree: −0.01.
  - Within the 7 quartics: ρ = −0.04 (F1) and −0.48 (non-real F1).
  - On P2 (true-θ_c proxies, 8 points) F1 has ρ = −0.05 (p = 0.56): no replication.
  - Reading: the PASS reflects "low degree, real conjugates" rather than any density effect. INFERENCE: the
    prediction is **not supported** once degree is controlled.
- Other features on P1 (exploratory):
  - exact merge pairs (T ≤ 17): ρ = +0.993;
  - atom weight in Z_15: +0.984;
  - degree: −0.83;
  - min conjugate modulus (= distance to the 3/4 circle): +0.48 (p = 0.06);
  - shortest merge length: −0.48.
  - The first two are nearly tautological: θ_c^(4) is computed from the length-≤ 4 merge pattern, and the atom weight
    counts D's vanishing at f.
- On P2: merges +0.53 (p = 0.09), atom weight +0.48, min modulus +0.43. Nothing significant with 8 points.
- Bottom line (INFERENCE): the archimedean position of the conjugates relative to Z carries no detectable
  information on θ_c beyond what the exact merge counts already give. The natural predictor of θ_c is the
  arithmetic count of merges (the renewal input), not the complex geometry of Z.

## 6. Self-audit (attempts to break the observations)

- *Truncation.* Every quantitative claim above was checked at T = 13, 14, 15: min/max modulus, non-real inner radius,
  real fraction near ±3/4, spike profile, connectivity, holes, radial fractions.
  - The holes near +3 shrink: demoted to truncation.
  - The non-real inner radius near arg 0 still moves: flagged unsettled.
  - The ±3/4 real-only zone (radius 0.18) is stable.
- *Numerics.* Companion eigenvalues: simple roots to ~1e−14 relative. Multiple roots (atoms with D divisible by f²)
  are about 1e−4 accurate. Atom counts use 1e−5 grid cells, so atom weights are lower bounds (INFERENCE, consistent
  with the atom of x² + 3 being spread in the probe: nearest other root 0.004).
- *Dedupe.* A 64-bit double hash. A collision would lose one polynomial's roots (negligible for pictures and counts).
- *Family formulas.* Symbolic identity checks for several parameters plus 60-digit root checks. A full symbolic
  proof is the geometric-series computation written above (PROVED, paper; not reviewed).
- *Not done.* No fresh-agent review (the subagent could not spawn one). Proposition 2.1 and Corollary 2.2 are the
  items most worth reviewing; Corollary 2.2 inherits Theorem 10.7's "computer-assisted, review pending" label.

## 7. Status

| claim | label |
|---|---|
| Prop 2.1: Z_T invariant under s ↦ 3/s (exception 3 ↔ 1) | PROVED (paper, from §9.2's formal identity); VERIFIED T = 13 |
| Cor 2.2: Z ⊂ {3/4 ≤ \|s\| ≤ 4}, both sharp; no real root with \|s\| ≥ 4 | annulus: computer-assisted (inherits Thm 10.7); real part PROVED (paper) |
| product of root moduli = 3^{L−2}; mean log\|s\| → ½ log 3 | PROVED (identity); concentration on \|s\| = √3 INFERENCE |
| family equations F_A, F_B; δ_A, δ_B asymptotics; F_B self-dual | PROVED (paper); VERIFIED (sympy, mpmath) |
| non-real inner radius ≈ 0.863 (T ≤ 15); sector radius r(φ) > 3/4 off the real axis | VERIFIED / CONJ |
| only real roots within 0.18 of ±3/4 | VERIFIED (T = 13–15) |
| closure of Z connected | INFERENCE (pixel components) |
| holes at x² + 3x + 3, x² + 3; "Eisenstein ⇒ hole" | VERIFIED; the rule is REFUTED (x² − 3x + 3) |
| admissible fraction ≈ 30 %, flat in \|s\|; positive admissible spike ends ≈ 2.77 (T ≤ 12) | VERIFIED (T ≤ 12) |
| pre-registered density ⇒ θ_c test | PASS as registered; does not survive degree control; not replicated on P2 (INFERENCE) |
| relation to Barnsley–Harrington / Bousch / Solomyak / Bandt | SOURCED-from-memory; structural differences PROVED (reformulation) / INFERENCE |

---

## Review (2027-01-02, fresh referee) and corrections

Verdicts: Prop 2.1 HOLDS WITH CAVEATS; Cor 2.2 HOLDS WITH CAVEATS; product identity HOLDS WITH CAVEATS; family equations HOLDS; pre-registered test HOLDS WITH CAVEATS. The referee used independent exact code, all pairs, no pruning, T ≤ 12.

- **Prop 2.1.** The map that realizes the symmetry is the path reflection u ↦ u* (conjugate composition, reversed): (L, E) ↦ (E + 1, L − 1), T unchanged. It gives D*(3/s) = c·s^k·(3 − s)/(s − 1)·D(s). Plain word reversal does *not* realize it. The exception 3 ↔ 1 follows the multiplicity rule mult₃(D*) = mult₁(D) − 1 (0 failures, T ≤ 12). The factor set is closed under f ↦ x^{deg f} f(3/x) at T ≤ 11 (24,093 factors). **CORRECTION (label):** PROVED (paper) at the set level and for each pair; the statement "multiplicities included, one root per distinct normalized polynomial" is VERIFIED only (T ≤ 12), because it needs the pair map to be well defined on normalized polynomials (it is, at T ≤ 12, after dividing out content).
- **Cor 2.2.** The logic is correct. "No real root with |s| ≥ 4" is PROVED (paper) from Prop 10.4 plus the identity. **CORRECTION:** Theorem 10.7 is no longer "review pending": both reviews HOLD WITH CAVEATS (float64, no directed rounding). Say *closed* annulus: the strict Theorem 10.7 does not exclude non-real points with |s| = 4 exactly.
- **Product of root moduli = 3^{L−2}.** Exact: 0 violations over 108,681 pairs. **CORRECTION:** "mean log|s| → ½ log 3" was labelled PROVED by a heuristic argument. The exact reason is duality: roots pair up as s, 3/s, so the mean of log|s| is ½ log 3·(1 + n₃/N). This is forced by the symmetry and says nothing about concentration near |s| = √3, which stays INFERENCE.
- **Families.** Identities A and B are exact (sympy); the family-B rate is confirmed to 1 + 7.7e−9 at m = 12. **CORRECTION:** at even T the minimum-modulus root does not come from family B. At T = 14 the extremal pair is (1,2⁵,3)|(4,2⁴,1,1), with root −0.7500353. "The minimum modulus is always a negative root" holds; "always family B" does not. The saturated δ at m = 4 is 5.517e−4, not 5.54e−4. Nit: F_A(1) = 0, so bisect, don't Newton near 0.76.
- **Pre-registered test.** The registered PASS is real. A within-degree permutation test gives p = 0.38, so the effect is not supported once degree is controlled. **CORRECTION (bottom line overreached):** "adds nothing beyond merge counts" was never tested, and with n = 12 and ρ(merges, θ_c) = 0.993 it cannot be. Read instead: *no detectable residual effect*. The natural predictor is the (L, E)-graded merge table, not the total count. Example: R5 = x³+4x²+3x+3 and shell-2 = x³+4x²+3x+9 have equal total merge counts but different θ_c (0.512 vs 0.530); shell-2's table is R5's table transposed.
- **Structural point (referee; PROVED by the identity).** Z is exactly 3/s-invariant, but dual points have *different* θ_c, because the renewal weight X^L Y^E treats L and E differently while duality swaps them. So no duality-invariant geometric feature of Z can predict θ_c. Any geometric predictor must break the symmetry, for example by weighting by (L, E).
