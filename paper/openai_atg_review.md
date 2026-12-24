# OpenAI's December 2026 manuscripts and "arithmetic tensor geometry": what they are, and transfer to our problem (2026-12-22)

Status of everything below: the claims are SOURCED as claims (OpenAI preprints, unrefereed, AI-generated); the readings
are INFERENCE from three fresh-agent reads of the LaTeX sources (text only, nothing run or built). Clone (read-only,
git-ignored): sources/openai_math/repo, openai/math @ 25d68c07 (sparse: preprints/, lean/docs/).

## 1. What was claimed
- 2026-12-11/12: manuscripts claiming Schanuel's conjecture (complex and p-adic), abc (effective), Vojta / strong
  Bombieri–Lang, algebraic independence of odd zeta values, and the extended Riemann hypothesis (ERH) for Dedekind zeta
  functions. BSD over ℚ was added on 2026-12-19. The repository holds 787 preprints in all, since September 2026.
- Lean: partial. The repository reports ≈ 42 % of top-line results formalized. Independent checks (A. Sutherland, MIT)
  confirm that the Lean code proves the stated Lean statements; whether those match the papers is a separate check.
  OpenAI's own docs say the general tensor bounds, the adelic comparison, monodromy and Mumford–Tate are not covered.
  In our checkout the Lean source folders (lean/OAI/…, ComparatorChallenges/) are absent, so axioms and sorry cannot be
  audited here.
- Expert view (Baez, 2026-12-13): "everyone is scratching their head about this". No public reader claims to
  understand the framework yet.

## 2. Arithmetic tensor geometry (ATG), as read from the source
- Objects: tensors whose factors sit at points of the plane. A shared index on a point set I costs
  Δ(I)·log₂ d, with Δ(I) half the perimeter of the convex hull (Gaussian mean width). The cost is monotone under local
  linear maps. It comes from spectral functionals in Strassen's asymptotic spectrum, constructed in OpenAI's own
  unrefereed November preprint (the same one claiming the matrix-multiplication bound ω ≥ 9/4 in a circuit model).
- Main theorem (Thm 1.1, a "tensor Liouville inequality"): writing Y = Z + G + L, with Z the approximation, G an error
  divisible by 2^q and L a small Euclidean error, both errors together still cannot lower the cost. The rank toy
  version (Thm 2.1) is standard: a nonzero minor is divisible by a power of 2, and Hadamard's inequality bounds it.
- Arithmetic step: choose a multiplier so that a field trace is divisible by 2^q and the other places are suppressed
  (Liouville/Siegel template). The adelic comparison paper turns this into a tensor product formula,
  Σ_v n_v(E P_v(T) − H(T)) ≥ 0. Schanuel uses it at one step, a mean jet-order bound against a linear lower bound.
- Load-bearing step: Thm 5.10 (Euclidean geometry survives both errors), a ≈ 3000-line induction resting on the
  November preprint. Neither is in Lean. If there is a gap, it is most likely there.

## 3. The ERH manuscript
- It follows the Stepanov–Bombieri template, and says so itself.
  - An off-line zero is turned into a one-sided prime excess in a Frobenius class (classical explicit formula).
  - 0/1 "label tensors" are placed in the plane.
  - Upper bound: Fermat at each counted prime, plus a compactness transfer.
  - Lower bound: a construction using b^m ≡ b mod q at an auxiliary prime, with "slope separation".
  - Contradiction: c·√(log m) ≤ e(T) ≤ o(1).
- Claimed fix for the missing global Frobenius: split its two uses (Fermat at each p; an auxiliary prime q for
  multiplicity), and absorb the archimedean place into the tensor product formula.
- The weight sits in about 9000 lines of tensor-functional theory and three AI companion preprints. The functional H
  exists only by compactness and is never computed.
- Red flags (INFERENCE):
  - Integer-auxiliary (Chebyshev/Nair-type) methods are known not to reach even PNT, and the outline does not say
    why tensors evade that obstruction.
  - The same machinery is claimed to give Schanuel, Leopoldt, Mumford–Tate and ω = 9/4 (proves-too-much risk).
- Same template as the theta-lift RH Lean proof we read on 2026-12-22 (LOG): auxiliary object with forced
  multiplicity against a size bound. The realisation differs: divisibility is a "tag pressure", not literal.

## 4. Transfer to Lemma D (our target): none found
- Search: no preprint mentions Collatz, Syracuse, 3x+1 or 3-adic measures (grep of all 787 LaTeX sources).
- ATG does not transfer:
  - its p-adic divisibility is on tensor values, while our 3-adic structure is in the index map of a probability
    measure;
  - a trace / product-formula argument on our layers gives only a lower bound on L² mass (the wrong direction, and
    trivial);
  - rank bounds control support, not collision entropy;
  - ATG has no average over parameters.
- Self-similar-measure preprints (Bernoulli-convolution classification; entropy-rate dimension formula):
  - neither proves an almost-every-parameter or exceptional-set statement; both cite Solomyak / Shmerkin for that;
  - their "singular iff crowded near-algebraic parameters" is our Q_n = 3^n P(Y ≡ Y′) plus the overlap-root locus
    (overlap_locus.md, I32), and they do not show the exceptional set is null;
  - the dimension formula concerns Hausdorff dimension, which already reaches 1 at θ ≈ 0.39, so it says nothing
    about L².
- Possible minor use: dimension of μ_g at the exceptional points (−1, E1, D2) via a 3-adic entropy-rate formula. Not
  needed for Lemma D; not pursued.
- Prior-art grep for Lemma D-type statements in openai/math: none.

## Addendum (2026-12-22): the novel ideas, and the Weyl-sum-over-powers-of-2 question

**What is new in the theory (read directly in the sources, no verdict on correctness).**
1. *Price of a tensor in the plane.* Put the legs of a tensor at points of ℝ². A shared index of size d on a point
   set I costs Δ(I)·log d, with Δ = half the perimeter of the convex hull (ATG Thm 1.1; OGeometry). Copying one bit
   to the three vertices of a unit triangle costs 3/2, not 1 and not 3. Cut ranks cannot see this: the little
   Coppersmith–Winograd tensor U has the same cut ranks as GHZ (checked exactly, d = 2..5), but its price is
   ≈ log(d−1) + 2.4 against 1.5·log d.
2. *Exact on group-code tensors.* For T_C = Σ_{c∈C} ⊗ e_{c_j}, with C a subgroup of a product of finite abelian groups,
   every spectral system gives the same value: the Gaussian average of log cut ranks, r(S) = |π_S C||π_{S^c} C|/|C|
   (ATG App. C). Character tables become code tensors after a Fourier change of basis.
3. *Price sees Fourier-ness.* On a width-1, height-L rectangle the character table of a group of order N costs
   (L + √(1+L²))·log N, and a permutation matrix costs (L+1)·log N. Both have full rank. This gives the Ω(N√log N)
   lower bound for the FFT ("logarithmic exponent of finite Fourier transforms").
4. *Two errors at once.* If Y = Z + G + L with Z dyadic (b bits), G ≡ 0 mod 2^q and L small in norm, the price
   cannot drop by more than (α+β)·diam·log D + Δ·log 3 (Thm 1.1). Scalar shadow: a nonzero integer divisible
   by 2^q has size ≥ 2^q. The core lemma is a minor that is at least 2^{q(s−R)−bR} by divisibility and at most
   (1+ε√(r/s))^s by singular values.
5. *Auxiliary tensor instead of an auxiliary polynomial.* Inside a field-trace argument (the
   Thue–Siegel–Schneider–Baker pattern) the Liouville step "nonzero integer ⇒ ≥ 1" is replaced by item 4. The
   conjugates may have huge entries as long as their price is small. This is the engine behind the Schanuel,
   p-adic Schanuel and abc manuscripts.

**Where it could meet Weyl sums over powers of 2 in our problem.** By the Poisson identity,
Q_n(g) = Σ_ξ W_θ(e(ξℓ/N))·|κ̂_g(ξ)|², ℓ = log₄ g². Here κ̂_g(ξ) = E χ_ξ(1+3Y) is a sum over discrete logs base 4
(a Weyl-type sum over powers of 2 mod 3^n). The only place a mixed archimedean/3-adic Diophantine input of ATG type
could act is the phase map. Write ξ = 3^{n−k}u on layer k. Then resonance means u·ℓ ≡ m mod 3^k with m small: the
scalar "small + divisible" decomposition. That input would matter only if the layer mass of |κ̂|² sat at
archimedean-small u.
- **e374 (VERIFIED, n = 11, θ ∈ {0.6, 0.51}, 10 values of g):** it does not.
  - Within each layer k = 4..11, the share of |κ̂|² at |u| ≤ 3^{k/4} is the uniform share times 0.1–2.3, with no
    growth in k. A synthetic archimedean-smooth control gives ×1.6, 3.2, 21, 98, 4218 at k = 7..11.
  - g = 2 has ℓ = 1, a height-1 approximation at every level, yet its layer quotients equal those of random g to
    ±0.005 for k ≥ 7 (θ = 0.6: 0.718–0.732 against 0.714–0.756).
  - Only the 3-adic structure of ℓ shows (ℓ ≡ 0 mod 3^j: the −1 pole, visible at g = −1+3⁴).
- **Consequence (INFERENCE):** small-height rational approximation of ℓ, the quantity transcendence methods
  (Baker/Yu, and ATG's p-adic Schanuel) control, is invisible to Q_n. The cancellation we need is inside κ̂_g itself:
  a short-sum, multiplicative-character problem mod 3^n with g-dependent weights. It is not a phase-alignment
  problem. ATG offers no upper bound on such sums: its outputs are lower bounds on prices and Diophantine
  separation.

## Addendum 2 (2026-12-24): can the Collatz cycle equation or "(3/2)^n far from integers" be fed to ATG Thm 1.1 / 16.4 / 16.7?

Question (outside advisor): encode n(2^m − 3^k) = Σ_{i<k} 3^{k−1−i}2^{a_i}, or a lower bound for ||(3/2)^n||, as an
algebraic tensor T approximating a product of diagonals X so that Theorem 16.7 (transfer through a finite prime)
applies at p = 2. Sources read: ATG main.tex lines 107–430 (Thm 1.1, Cor 1.2, field trace) and 5560–6447 (§16:
Def 16.1, Lemmas 16.2–16.3, Thm 16.4 at l. 5931, Thm 16.7 at l. 6207). An independent fresh-agent read, given only the
question and the source, reached the same verdict (≈ 90 % confidence) and contributed obstruction 5 and the Mahler correction.

**What 16.7 needs (SOURCED, l. 6138–6239).** A sequence (parameter J → ∞) of tensors T over number fields K ⊇ K₀, of size
H with P ≤ H ≤ P·poly(J), such that (i) at one complex embedding ι(T) is within 2^{−P^{1/5}} of X; (ii) at 2-adic places Σ of
weight ≥ 1/poly, T is within 2^{−Q} of F_v(θ_v), where θ is a *generic* point of a fixed variety over K₀ (evaluation at θ
injective on the coordinate ring, l. 6141–6143) and Q/P is superpolynomial; (iii) on half of every sheet, the complex
specializations of F_v have certified price ≤ w − g, g ≥ 1/poly. Conclusion: no such T. It is a p-adic transcendence
statement about θ, proved by a field trace whose multiplier is large at Σ and suppresses all other places.

**Verdict (INFERENCE): no direct encoding. Five obstructions; each one alone rules out the natural encodings.**
1. *K = Q collapse.* Both problems live over Q. With K = Q, Thm 16.4 is void: it needs archimedean places of weight ρ > 0
   other than ι's (l. 5941), and Q has one. In 16.7 the trace is the identity, and with a 0-dimensional parameter space the
   hypotheses read X = F + G + L (F of price ≤ w − g, G ≡ 0 mod 2^q, L small): exactly Thm 1.1 / Cor 1.2. The new
   power of ATG ("conjugates may have huge entries if their price is small", l. 109–113) needs a field with many
   embeddings; neither problem supplies one. Splitting 2 in a larger field gains nothing either, because the weights d_v of
   the places above 2 always sum to 1 (l. 5829–5830), and Q already meets "weight ≥ 1/poly".
2. *No generic 2-adic point.* A positive-dimensional parameter space needs a transcendental 2-adic θ (in the Leopoldt and
   p-adic Schanuel papers: p-adic logarithms). Every 2-adic quantity in both problems is rational and exactly known
   (3^n mod 2^n is an integer; 3 has order 2^{n−2} mod 2^n). The difficulty of ||(3/2)^n|| sits at the real place.
   Even if a 2-adic transcendental (e.g. log₂-adic 9) is inserted, genericity is used only to build the chart
   (l. 6138–6161); no approximation property of θ enters, and the scalar case collapses as in 1.
3. *Precision regime.* Cor 1.2 needs b_n/q_n → 0 (denominator bits negligible against congruence bits); 16.7 needs Q/H
   superpolynomial; 16.4 needs ρQ ≥ H/g⁴. A hypothetical ||(3/2)^n|| < c^n gives an integer 3^n − p·2^n of size (2c)^n:
   precision ~ n log(1/c) bits against height ~ n log 3: a bounded ratio. A Collatz cycle gives exact identities plus
   2^m/3^k − 1 ≤ k/(3 n_min): precision log n_min against height k. Classical proofs bridge bounded ratios with
   auxiliary polynomials (Thue–Siegel–Roth–Ridout; Beukers–Dubickas–Zudilin Padé approximants for (3/2)^n). In ATG's
   own applications that bridge is the problem-specific part (abc: Witt jets and integral probes; Schanuel: periods and
   monodromy), not §16.
4. *One solution is invisible to price.* By ATG's sum rule (eq. A-sum, l. 5635), adding or removing one simple tensor
   moves the price P of any tensor by at most Δ·log(1 + 2^{−P/Δ}) ≤ Δ ≤ 3 bits (PROVED (paper), from the stated rule). A
   cycle is a "count = 0?" question over ≈ C(m,k) configurations a. A tensor that sums over the configurations cannot
   see a single solution. A tensor built from the solution falls under obstruction 3. The 2026-12-22 no-go ("product-formula arguments see sizes,
   not counts") survives: ATG's price counts the shared bits of one tensor (a dimension), not solutions in a family.
5. *Certificates hold at every complex assignment* (Def 16.1, l. 5693–5706; found by the fresh agent). A tensor given by one
   global Z-polynomial formula, such as a transfer-matrix product of the maps x ↦ (3x + 2^{a_i})/2^{e_i} or a character sum
   Σ_a ζ_D^{jS(a)} over K = Q(ζ_D), D = 2^m − 3^k (which even has the field-trace shape), has the same certificate bound at
   every embedding, ι included. If that bound is below w, Thm 1.1 / Lemma 16.2 already forbid (i), and nothing is
   transferred between places. If it is not below w, (iii) fails. ATG needs "close to X at ι, cheap elsewhere", which a
   Galois-uniform formula cannot be. In addition, a cycle is a divisibility D | S(a) with D odd, its primes moving with (k, m),
   while ATG's arithmetic is divisibility by 2^q at a fixed prime.

**What ATG would buy through its downstream claims (CONDITIONAL on the unrefereed effective-abc manuscript, Main Thm:
c ≤ max{tow₆(10^15·N), rad(abc)^{1+ε}}, N = 1 + ⌈1/ε⌉; derivations elementary, INFERENCE):**
- ||(3/2)^n|| ≥ (1/6)·3^{−εn/(1+ε)} once 3^{n} exceeds the tower (triple r + p·2^n = 3^n after removing the common power of 3).
  Mahler (1957, via Ridout) already has ||(3/2)^n|| > e^{−εn} for large n, *ineffectively* (SOURCED from memory). So
  the advisor's "best known c ≈ 0.58" is the best *effective* bound (Zudilin 2007), and the gain would be making Mahler
  effective. But the threshold is a tower of height 6, so it does not touch the verified range
  (Kubina–Wunderlich: ||(3/2)^n|| > (3/4)^n for n ≤ 4.7·10^8, SOURCED from memory) and does not finish Waring's g(k) in practice.
- 2^n in base 3: an inner block of L equal digits 0 (or 2) gives 2^n = A·3^{j+L} + B, B < 3^j; abc gives
  L ≤ ε·n·log₃2 + log₃6. Ineffectively this is Ridout's o(n); the effective count of nonzero digits is Stewart (1980).
- Collatz cycles: nothing. abc gives |2^m − 3^k| ≥ 3^{k(1−ε)}, which is *weaker* than Baker–Wüstholz,
  |2^m − 3^k| ≥ 3^k·k^{−C}. The binding part of the cycle problem is combinatorial (does some admissible a give
  (2^m − 3^k) | S(a)?), and no Diophantine-approximation input addresses it.

**Checks (e369, VERIFIED, exact integers; data/e369_out.txt):**
- A. m = ⌈k log₂3⌉, k ≤ 2·10^5: |2^m − 3^k| = 3^k·k^{−c_eff} with c_eff ∈ [0.84, 1.36] at every record. The cycle bound
  n_min ≤ k/(3 log(2^m/3^k)) peaks at 9.8·10^11 ≈ 2^{39.8} (k = 190537). So Baker-quality separation holds in the data, and
  the abc form (δ ≤ ε) is far weaker than the truth (δ = 7.9·10^{−5} at k = 190537).
- B. ||(3/2)^n|| ≥ 0.8945^n for 20 ≤ n ≤ 20000 (worst n = 29); references 0.5803 (Zudilin, proved) and 3/4 (Waring).
  Control: φ^n (Pisot) gives slope −0.4812 = −log φ exactly, so an exponential approach would have been detected.
- C. 2^n base 3, n ≤ 4000: longest inner run of 0s or 2s is 17 (n = 3719), ≈ 1.17·log₃(positions), i.e. random-model size.
  Control: 4^50 in base 2 shows its run of 100 zeros.

**Caveat on obstruction 3 (from the fresh agent).** The abc manuscript itself does reach a problem below the Liouville
threshold, by building auxiliary integer matrices from one triple. So "sub-Liouville ⇒ inapplicable" is not a theorem
about auxiliary constructions in general. For these two problems, which are three-term S-unit questions, that machine
*is* the abc theorem, and the route is to cite abc (above).

**Transfer to Lemma D:** none (unchanged from §4 and addendum 1).
