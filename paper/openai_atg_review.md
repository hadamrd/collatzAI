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
