# Ideas ledger

Status is one of ALIVE, WOUNDED, or DEAD. Each idea records the reason and the evidence. Update this file when anything changes.

| # | Idea | Status | Why / evidence |
|---|---|---|---|
| I1 | E(x) ≤ x^{0.84−δ} via a Chebyshev/Landau squeeze (attack A1) | WOUNDED | Slot 2 (an integral object whose valuations see E(x)) is missing. `../docs/attacks.md` |
| I2 | 2-adic divergence squeeze (A2) | DEAD | Tautological size: the integer's size *is* the orbit value. The leak is 0.05 bits/step (Exp 1) |
| I3 | Amplify a single cycle (A3) | DEAD | Rotations and repetitions give equivalent constraints (VERIFIED algebra) |
| I4 | Cycles = a Fourier point count mod D; circle method with major arcs ⟨2,3⟩·±1 | ALIVE as structure, WOUNDED as proof | Square-root noise cannot certify a count of 0 (critique point 1). The value is in an exact description of the resonances |
| I5 | One-sided majorant F ≥ δ₀ with spectrum on the resonances (Exp 6) | DEAD | LP bound ≈ 11·C/\|Ω\|, and a random Ω does as well (VERIFIED, L ≤ 14). The uncertainty floor C/(1+2\|Ω\|) wins. |
| I6 | Fold in size n₀ ≥ 2^68 | Partly DEAD | Without minimality it is vacuous for large L: P(n₀ ≥ 2^68) = 0.26, 0.86, 0.98 at L = 10⁴, 10⁵, 10⁶ (Exp 7a, VERIFIED MC), since log₂ n₀ ≈ 0.55√k. With n₀ = the cycle minimum it becomes the known Eliahou/Hercher squeeze n_min ≲ k/(3(2^δ−1)) (Exp 2), which leaves only the convergent shapes |
| I7 | Rotation transfer: c_{v'} ≡ 3·2^{−g}·c_v (mod D) gives a linear "renormalization" relation for S over the ⟨2,3⟩-orbit | EXPLAINED | The orbit of ±1 is special for an archimedean reason (I8), not because of this relation |
| I8 | Major arcs = archimedean size of n₀ (exact identity S(q⁻¹) = Σ e(c_v/(qD))·e(j_v/q)) | ALIVE (structure) | VERIFIED. It unifies the "Fourier" and "size" sides. Next: does the minimality constraint (n₀ = the cycle min) have a clean Fourier-side image? |
| I9 | Minimality + size ⇒ only near-Sturmian orderings survive at convergent shapes; count them and run Fourier on that small set | DEAD | Exp 9 (VERIFIED, exact three-gap enumeration): the frontier is reproduced (L = 217,976,794,617 is my 2nd shape), but the budget B/k has median 0.36, and only 1.4% of shapes have B/k < 0.01 (still ~10⁹ defects allowed). No short S-unit equations. |
| I10 | Deep-convergent shapes (B/k ≈ 0.72) are the true obstruction: the size condition is only a ballot constraint there | OPEN | Entropy 1.506 vs 1.585 bits per odd step. Any proof must use arithmetic of D = 3^k(2^δ − 1) at these shapes, not size |
| I11 | Spacing squeeze: elements near n₀ need distinct futures of length ≈ log₂ n₀, which forbids near-Sturmian words, while size forces near-Sturmian | WEAK | Rigorous gain 0.47%; heuristic optimum X_eff ≈ 0.61k (Exp 10), weaker than the 0.406k implied by Hercher Cor. 29 |
| I12 | Constant 1/(2 ln 2) = 0.7213 instead of Hercher Thm 27's 3/4 | DONE (small) | 3.8% sharper than Thm 27 (2727 vs 2836, ·2^60), far from Cor 29's 1536 |

## I13 — KL vector = truncated stationary density (ACTIVE, 2026-11-30)
- **Idea.** Prove λ_k → 2 by feeding the KL system the stationary density d_k(λ), truncated near −1.
- **Evidence.** The KL optimal c^{(k)} ≈ d_k (log-corr 0.996).
- **Obstacle.** Need quantitative control of the oscillation over lifts (Fourier energy at order 3^n) away from −1.
- **Killed side-target.** CONJ A (inf d > 0) is probably false: min d_n ≈ 0.6/n.

## I14 — KL-conj ⇔ no exponentially thin 3-adic backward tree (ACTIVE, 2026-11-30)
- **Idea.** Theorem 13 removes the min from KL: λ is (eventually) feasible iff the thinnest λ-weighted tree over all
  3-adic roots grows at rate ≥ 1. Target (MIN): the minimum of the level-n density decays subexponentially.
- **Evidence.** min d_n slower than 1/n (n ≤ 12, λ = 2). Supersedes I13 (CONJ B) and demotes the L² line.
- **Obstacle.** Needs a lower bound valid for *every* 3-adic root; finite-depth worst-case arguments just reproduce KL
  at finite level. Needs an argument across all scales (sibling anti-correlation A ↔ 2A+1 is the raw material).

## I15 — Parities as Boolean polynomials / carry machine in the bits of n (ACTIVE, 2026-12-05; user's suggestion)
- **Idea.** Study f_k(x_0..x_{k−1}) = T^k(r) mod 2 (p_k = x_k ⊕ f_k) through its ANF, Walsh and additive-character
  spectra, and the carry-machine cascade. Write-up: `parity_polynomials.md`.
- **Results.**
  - Theorem A (LEAN): degree exactly k.
  - Prop B (PROVED/VERIFIED): exact frequency recursion θ ↦ θ, (θ + b2^{K−1})/3.
  - 3-adic correlations are √-small.
  - Archimedean peaks at t = (3^j ± 1)/2, size ≈ 1/K for K ≤ 22.
  - CONJ C: Σ(−1)^{T^K r} > 0, ≍ 2^{K/2} (K ≤ 27).
- **Obstacle.** Algebraically random (full degree, 2^{k−1} monomials), so no low-degree handle. The structure is
  archimedean and leads back to the 2-adic/3-adic interplay.
- **Open.** The peak decay rate (polynomial vs exponential). Exponential would give parity equidistribution up to
  step (1 + c)log₂N.

## I15 — Stepanov dictionary for cycles (user doc, read 2026-12-15; NOT re-verified here)
- **Source.** Claude Doc 'A Stepanov Dictionary for Collatz Cycles' (https://claude.ai/artifact/EwWBUqY9r7zpKDrHHGQLPg). Its numbers are SOURCED from that doc, not reproduced in this repo.
- **Content.** With gcd(L,k)=1 and sk+tL=1, u = 2^s 3^t satisfies u^k = 2, u^L = 3 mod D (algebra VERIFIED by hand), so c_v = P_v(u) for a 0/1 staircase polynomial. Rotation multiplies c_v by an element of H = <2,3> (this is I7). New items: the coset c_v H as a rotation invariant; non-uniform coset counts when H is small (2 cases); single-prime reduction when a prime P | D exceeds C(L,k).
- **Assessment (INFERENCE).** Same wall as I4/I5: expected count 2^(-0.05 L), and square-root cancellation cannot certify a count of 0. Stepanov bounds many points of one curve; here it is one point u against many polynomials, so the analogy is loose. H is usually the whole unit group, so small-subgroup tools do not apply.
- **Status.** WOUNDED. The coset bias is explained by rotation lumps (Exp 33). The lifted form (Prop 17, `cycles_stepanov.md`) is exact, but the Stepanov transfer reduces to Baker's method, and repetition gives no multiplicity (Obs 18).

## I16 — Thin atoms are long-word atoms; λ = 2 is the worst case for (MIN) (ACTIVE, 2026-12-15)
- Obs 24 (VERIFIED n = 12): least atoms of Tao's law have E[L|x]/n ≈ 2.77; atoms with E[L|x]/n < log₂3 are heavy.
- Tilt (Prop 22b): λ < 2 multiplies words by (2q)^{L−αn}, which boosts long words. So the thin atoms gain.
- Target lemma: "3^n ν(x) ≤ e^{εn} ⇒ E[L|x] ≥ (α+ε′)n". Combined with any subexponential q = 1/2 floor (claimed
  uniform by El Jaouhari), it gives (MIN) near λ = 2 via Cor 21′.
- Attack: one-step death structure (exactly one letter class mod 6 dies per node) + supermultiplicativity in the
  joint (atom, length) variable. Tools: the joint law is computable exactly (FFT in q).

## I17 — Why no Weil picture for Collatz, and where the "Frobenius" actually lives (2026-12-15, user question)
- Weil needs: a ring with a Frobenius *endomorphism*, finite-dimensional cohomology (finitely many eigenvalues),
  duality + positivity. Collatz has each piece separately, never in one ring:
  - mod 2^k: Terras bijection, 2-adic shift (periodic points 2^n, zeta 1/(1−2t): trivial);
  - mod 3^k: odometer, Syracuse law, Fourier decay;
  - ℤ: cycles = ideal membership in ℤ[x]/(x^k−2, x^L−3) → Baker (Prop 17).
- The hard part is local-to-global (integers/ℚ-points, carries between 2 and 3), not finite-field points.
  Analogy: the F_2[x] analogue of 3n+1 (Hicks–Mullen–Yucas–Zavislak, Monthly 2008, from memory) is *proved*, because
  char 2 has no carries. Collatz = that problem + Witt-vector carries (ℤ_2 = W(F_2)). Like Weil: function field easy,
  ℤ hard.
- Candidate "RH" statement (Collatz-RH): exponential decay of primitive Syracuse characters,
  max_{3∤ξ} |E e(ξ Syrac_n/3^n)| ≤ Cρ^n. Tao proves only n^{−A}; exponential is suggested (his Rem 1.15).
  Exp 43 (inline, n ≤ 13, VERIFIED float): max = 0.0961 (n=6), 0.0383 (10), 0.0221 (13); per-level ratio
  0.66 → 0.83 and still rising. UNDECIDED between exponential (ρ ≈ 0.85–0.9) and super-polynomial.
- Program: (1) read the F_2[x] proof and find which step uses carry-freeness; (2) re-insert carries as Witt
  polynomials (our parity-polynomial line, ParityDegree.lean, is this carry machine); (3) test Collatz-RH further.

## I18. Collatz covering = tropical iteration of a 3-adic Zech logarithm (2026-12-15)
- T_n(e) = min_{k>e/2, 3∤k} (2k − e) + T_{n−1}(dlog₂ k + ψ(k)), with ψ 1-Lipschitz (Obs 31).
- Finite-field analogue: Zech logs Z(s) = log(1 + g^s), whose correlations are controlled by Weil / Jacobi sums.
- Here: the needed input is decorrelation of the bad sets {T_{n−1} ≥ t} along k ↦ (dlog k, dlog(k+1)) (the ladder
  τ in log coordinates).
- Next concrete steps:
  1. measure Σ χ(k)χ'(k+1) mod 3^n restricted to the bad sets (cheap);
  2. find which multi-level independence statement would give a squaring inequality N_n(t) ≲ N_{n−1}(t−c)²/3^n;
  3. test whether that inequality holds empirically (Exp 48 data).
- (I18 update, review) Replace "multi-level independence" by a variance bound on the counts across levels:
  expected counts are exponentially large, so √-size error terms could suffice.

## I19. Step back (2026-12-16): what the whole arc shows
1. **One wall, many costumes; difficulty is conserved.** The costumes:
   - MIN (Tao's law dominates c·Haar);
   - Wirsching's (⋆3);
   - KL loss per scale → 0;
   - Theorem 19 with ε = 0;
   - covering rate < 2.
   Each "new lens" (Stepanov fibres, tilts, tropical, Zech) rediscovered a known one (Wirsching 1998, KL 2003,
   Lagarias–Weiss 1992). A lens is worth something only if it brings a new *estimate*.
2. **The wall is "every point AND every scale" (L^∞).** The field advances by trading ∀ for averages:
   - Tao: almost all;
   - Lau/Mazur: every target, but averaged over depth;
   - amplification: predecessors of a counterexample have positive density, so Collatz ⇔ density-one convergence
     (their reduction).
   Our fixed-depth formulation is the most brittle form. Its thin spots wander, which is exactly what averaging over
   depth removes.
3. **Why no Weil world.** Weil is a one-place theory. Collatz couples three places (2, 3, ∞), and each one-place
   picture is easy:
   - 2-adic shift (Lagarias);
   - 3-adic analytic expanding map (even the Zech log is analytic);
   - archimedean drift walk.
   The difficulty lives in the coupling; the product formula / Baker is the only universal coupler. Better analogy
   classes:
   - self-similar measures with dense rotations (3-adic perpetuities; η* = the entropy = dimension threshold);
   - random affine walks / ×2×3 on the {2,3,∞}-solenoid (BFLM-type every-point equidistribution with exceptions near
     periodic points: −1 heavy, −2-type defects thin);
   - S-unit sums with bounded height (fixed-depth covering).
4. **Random models predict everything and prove nothing.** Our most valuable moves were refutations: CONJ T, the
   closed form killed by 5x+1, and overclaims caught by audit.
5. **2026 landscape.** AI systems now produce Lean proofs on this exact problem, so rediscovery is the norm. The
   scarce goods are trust and honest framing: statement-level audits and verification.

## I20. Verification ceiling and certificate compression (2026-12-16)

**Where verification stands.**
- Thm 32 (rate 11/5) is LEAN end to end. A second, independent kernel (nanoda) passes m = 6, 8 and 10, together with three
  tamper controls.
- So the trust chain for the fixed-depth covering bounds is now "two kernels + standard axioms" up to 11/5.

**Ceiling of brute-force Lean certificates (VERIFIED cost model, INFERENCE extrapolation).**
- The kernel spends about 1.5–3 ms per (phase, residue) pair: m = 8 alone 127 s; m = 6 + 8 + 10 2785 s.
- Pairs = k·3^{m+1}. Projections:
  - m = 11 (13/6 = 2.167): about 3 M pairs, ≈ 3 h (feasible on the server).
  - m = 13 (17/8): about 38 M pairs, ≈ 1–1.5 days.
  - m = 16 (27/13): about 1.7 G pairs, ≈ 2 months, with a 350 MB table.
- So kernel-checked rates stop around 13/6. `native_decide` would be about 100× faster, but it adds
  `Lean.trustCompiler`, so its results could only be labeled "compiled check", never LEAN.

**The way past the ceiling is the same as the way to theory: compress the certificate (SPECULATION).**
- A brute certificate is a table of 3^m numbers per phase.
- Rate < 2 needs m ≈ 24 by the √m fit, which no table reaches.
- A *parametric* certificate, V_j(s) = Φ_j(a few statistics of s), with the inequality F(V) ≤ V + c proved
  symbolically, would give:
  - a finite proof for every m at once (and so a route to v_m → η*);
  - a Lean proof of size O(1) instead of 3^m.
- Concrete low-compute first test: take the exact eigen-tables V for m = 8, 10 (`certs/cover_m*.npz`) and measure
  how much of V_j(s) is explained by:
  - (i) the lifted lower-memory table V^{(m−1)}(s mod 3^{m−1});
  - (ii) low-order digit statistics of s (trailing 2s and 0s, digit sums), or the Zech log of s.
  - If the residual has bounded support or small entropy, the compressed family is the object to prove things
    about.
- Honest prior: the tables encode the BRW minimum, whose thin spots wander (I19, point 2). So a small parametric
  family may not exist. The test is cheap, so run it before speculating further.
- **Result (Exp 59, same day).** It is not additive.
  - Windows of 4 adjacent digits give R² 0.71 at m = 10, and the fit worsens with m.
  - Zech coordinates are worse (R² 0.40).
  - The phase structure is rigid (increments in {2, 3}) but standard.
  - Remaining candidate: a *tropical* low-rank form, V = min_i max_k (additive pieces). It is non-convex to fit.
    Try it only with a concrete idea for the pieces, e.g. "cost of the cheapest live child at each of the next r
    levels".

## I21 (2026-12-17). Step back: one dictionary for covering, MIN and Tao; adaptive certificates

**Lemma (shared digit; PROVED, elementary; VERIFIED 7983 random cases, 0 violations).**
- If y = (2^a x − 1)/3 and x's digit k is shifted by d, then y mod 3^{k−1} is unchanged and y's digit k−1 shifts by
  2^a d ≡ (−1)^a d (mod 3).
- By induction: **every depth-j ancestor of x reads the same digit x_{j+1}… of x, shifted by (−1)^{A} d**, where A is
  the cost of its path. One trit of x per generation, broadcast to the whole generation with a parity sign.

**Dictionary (INFERENCE; framing, not a theorem).** The backward tree of x is a multi-type branching random walk in a
*time-inhomogeneous environment*: generation j's environment is x's digit j+1.
| Question | Environment | Statistic |
|---|---|---|
| Lagarias–Weiss / η* | fresh randomness per node (annealed) | minimal position |
| Covering rate (ours, AL03) | **adversarial** (worst x) | minimal position |
| MIN / Wirsching (⋆3) / El Jaouhari | **every** environment (quenched, uniform) | total mass |
| Tao 2019 | **averaged** over x | total mass, Fourier |
- Exp 60 (averaged operator has rank one) is the "averaged environment decouples" entry.
- The adversary has ONE trit per generation against exponentially many particles. Its only lever is the parity
  sign and the carries that set each particle's offset. Covering: the near-minimal frontier is small, so one trit can
  spoil it ⇒ gap 1.64 → 2.08. MIN: the adversary must thin the *whole mass*, which needs the mass-weighted type
  distribution mod 3 concentrated in a positive fraction of generations. This is our EQ target (ROADMAP) seen per
  generation.
- Literature to check (none read yet): branching random walk in time-inhomogeneous / random environment
  (Fang–Zeitouni 2012, Mallein 2015 variational formula, Huang–Liu). INFERENCE: not used in the Collatz literature
  we read (AL, KL, Wirsching, Tao, Tavares).

**Certificates in one frame.** All covering certificates are sub-solutions of one min-max Bellman inequality on a
partition of Z₃^×:
- AL03 = zero potential + adaptive prefix code (350,688,758 cells for 29/14);
- ours = potential + uniform depth (3^16 cells for 27/13);
- the limit object = an eigenfunction V: Z₃^× → ℝ of the infinite-memory game. CONJ M ⇔ its eigenvalue is η*.
- Natural rework: **potential + adaptive partition** (Exp 61). If both gains multiply, 29/14 or better may fit a
  Lean-checkable certificate. Running.
- **Exp 61 result (same day).** Potential + adaptive partition: 12/5 with 70 cells, 44/19 with 232 (AL03 ≈ 2,404 and
  ≈ 10,646 at those rates). Not enough to Lean-check 29/14 (~10^7 cells extrapolated). See LOG.

## I22 (2026-12-17). CONJ U: the arithmetic tree is at least as uniform as the random tree (at the extremes)

- **Statement (SPECULATION).** For every n, the extremes over x ∈ Z₃^× of the true backward tree are no worse than
  the extremes over 2·3^{n−1} *independent* Lagarias–Weiss trees with the same local rule: (a) max_x Lmin_n(x) ≤ the
  independent-roots quantile; (b) min_x 3^n ν_n(x) ≥ the independent-roots minimum mass.
- **Evidence.** (a) exact, n ≤ 14: true tail lighter by 2–3 orders at the top (Exp 62b). (b) Chernoff-level,
  n ≤ 14: true minimum 4–8× heavier, slower decay (Exp 63).
- **Why it matters.** In the independent model, every node has ≥ 2 live children (Böttcher regime): upper tails of
  Lmin are doubly exponential ⇒ max = η*n + O(log n) (CONJ M), and the minimal normalized mass over 3^n roots decays
  only polynomially ⇒ MIN. So **U (with explicit constants) ⇒ M and MIN**. MIN becomes a comparison statement:
  the 3-adic correlations are *hedging* (negative), not aggregating.
- **Candidate mechanism (INFERENCE).** The shared digit acts with sign (−1)^{cost} (I21): one digit cannot push even-
  and odd-cost branches the same way; siblings are tied by y'' = 4y' + 1 and cycle through residues.
- **Breaking it (to do).** Control: 5x+1 (divergent, thin trees), where U should FAIL. A linear toy with a thin
  point (Exp 31) should also violate U. If U survives where it should and fails where it should, it is a real
  structural principle, not an artifact.
- **Proof shape (SPECULATION).** A per-generation negative-dependence inequality (e.g. an FKG-reverse / negative
  association statement for the indicator "branch is cheap" given the digit), proved at one finite level and iterated.
- **Update (Exp 64, 65).** Min-cost U also holds for 5x+1 (weaker): generic to ladders. Mass U discriminates:
  the sign-free linear toy is exponentially thinner than its own independent model (ratio 0.0092 at n = 12), while
  3x+1 is 8× thicker (n = 14). **Sign hedging is the mechanism candidate.** Next: (i) a per-generation inequality:
  given the generation's mass split by cost parity (even/odd) and by offset class, show the worst digit removes at
  most a fraction < 1 − κ of the cheap mass with κ uniform; (ii) test a toy WITH an artificial ±1 sign (child =
  (y − a)/3 with digits pushed by (−1)^a) — if it becomes thick, the sign alone suffices; if not, the carries matter.
- **Update (Exp 66): sign hedging alone is refuted.** A signed linear toy (Collatz sign pattern, no ×2^a) is still
  exponentially thin. Mechanism candidate now: multiplicative scrambling by 2^{cost} (2 primitive mod 3^k) — the
  quenched version of Tao's mixing. Ladder of models: unsigned toy (thin) → signed toy (thin) → Collatz (thicker than
  random). The step that matters is the last one: ×2^a. Next test: a toy with ×2^a but WITHOUT the −1 (e.g. a
  different affine constant), to see whether any affine constant works or the −1 is special.
- **Update (item 197, 2026-12-19): that planned test is vacuous for unit constants (PROVED + VERIFIED + LEAN).**
  - For X = 2^{−a}(3X′ + c) with c ∈ Z₃^×, put Y = X/c. Then Y = 2^{−a}(3Y′ + 1). The IFS maps are 3-adic contractions (ratio 1/3), so the stationary law is unique, and μ_c = (x ↦ cx)_* μ_1.
  - The backward trees, densities and least atoms of every unit-c model are those of Collatz, relabelled by ×c. In particular min D_n is identical.
  - VERIFIED, `e190_affine_const.py`, n = 10, θ = ½: |μ_c(x) − μ_1(x/c)| ≤ 1.5e−16 relative for c = 5, 7, 2, −1. The c = 1 run reproduces the e90 law to 6e−8 (float32).
  - LEAN `AffineConst.lean`: `affine_scale` and `affine_unscale` carry mod-3^n transitions both ways. Axioms: propext, Classical.choice, Quot.sound.
  - Consequence: in the model ladder (unsigned toy → signed toy → Collatz) the −1 cannot be what matters. The only non-trivial change of constant is 3 | c, and that collapses the model: X ∈ 3Z₃, X ↦ 2^{−a}·3(X′ + c/3). So the operative ingredient is ×2^a acting on a unit constant (INFERENCE, consistent with Exp 66).

- **Item 200: precise form of I22(i), written before any computation (2026-12-19).**
  - Let D_n(x) = 2·3^{n−1}ν_n(x) on units, so the mean is 1 and the three lifts of x average to D_n(x) exactly. Define the per-level retention ρ_n(x) = D_{n+1}(x)/D_n(x mod 3^n), where x is taken mod 3^{n+1}. Then D_n(x) = D_1·Π_{j=1}^{n−1} ρ_j(x) (telescoping; definitional), and mean_t ρ_n(x + t3^n) = 1.
  - By the shared-digit lemma (I21), the new digit acts on the deepest generation of the backward tree. So ρ_n is the "worst digit vs average digit" factor of I22(i), and the cheap-mass fraction removed is 1 − ρ_n (INFERENCE: interpretation).
  - **κ_n := min over units x mod 3^n and t ∈ {0, 1, 2} of ρ_n(x + t3^n).** This is 1 − η_n of item 198, worst-cased over x.
  - **Observation (PROVED, trivial):** a uniform κ_n ≥ κ > 0 gives only D_n ≥ c·κ^n, an exponential lower bound of the same kind that sibling protection already gives. So I22(i) with uniform κ cannot yield (MIN).
  - **The (MIN)-relevant form** is Σ_{j<n} log(1/ρ_j(x)) ≤ A log n for all x, i.e. average loss ≲ A/n per level. Item 198 measured ≈ 0.8/n along the thinnest chain.
  - Test as pre-registered (unchanged): κ_n ≥ 0.05 with no downward trend over n = 9..12. Added (also before running): report κ_n to n = 15, and the min over x of Σ_{j=6}^{15} log(1/ρ_j(x)), i.e. log(D₆/D₁₆) minimized, against log(16/6) = 0.98 as a reference scale.

## I24 (2026-12-17). Collatz as a critical point of a temperature family (Exp 70/71, LEAN DiagL2)
- **Frame.** Tilt the branch weights to θ^a: θ → 0 is the covering game (ground state, exponentially thin, rate
  ≈ 3θ^{ρ−1}); θ = 1/2 is Collatz/Tao. Thinness is a low-temperature phase.
- **Q-TRAP refuted** (I23): θ = 0.15 is exponentially thin without finite traps. Thinness is not archimedean in
  general; the toys were thin by traps, the tilted Collatz maps by low temperature.
- **Exact L² boundary at θ = 1/2** (LEAN + VERIFIED): diagonal factor A = 3(1−θ)/(1+θ); Collatz has A = 1, S_n ~ 0.31 n.
  Collatz's natural weights sit exactly on the L² phase line. The polynomial (not bounded, not exponential) behaviour
  of the minimum (n^{−0.76}) is plausibly a critical phenomenon (SPECULATION).
- **Open.** (a) Prove OFF_n → constant (linear growth) — a ladder-correlation (mixing under ×4^j) statement, the L²
  shadow of Tao's fine-scale mixing. (b) Locate the threshold for the MINIMUM (θ_min ≥ 1/2? or < 1/2?); if θ_min < 1/2
  strictly, Collatz is in the "thick" phase with margin, a robust (non-critical) version of MIN.
  (c) Literature: does the L² criticality appear in Tao 2019 or the Kontorovich–Lagarias / Wirsching work?

## I25 (2026-12-20). After banking Theorem A: what Lean now holds, and the obvious next probes
- **State.** All of the following are LEAN (`bet2prime_lean_plan.md`):
  - Theorem A, finite averaged form, on the g ≡ 2 (mod 3) half;
  - instances at θ = 3/5, 0.505 and 0.504;
  - the untruncated letter law;
  - the a.e. step in finite cylinder form.
  The method threshold θ* = 0.503973 is now VERIFIED exactly to be the unique crossing of a strictly decreasing ρ(θ) (e250).
- **Structural fact used (worth remembering).** The charged condition T3b reduces exactly to residues:
  - a ≡ b (6), with a − b = 6t;
  - u ≡ v (2), and u − v ≡ (−1)^u t (3).
  So 9w₃ = 9ΣP²·Σ_{t≠0} θ^{6|t|}·Cinf(t mod 3) in closed form, with Cinf(1) = Cinf(2).
- **Probes (none started).** Check ROADMAP/phase_diagram before claiming anything new.
  1. g = 2 itself at θ ∈ (θ*, ½ + δ). Theorem A says nothing about g = 2. Compare the exact Q_n(2) with avg_g Q_n at θ = 0.504 and 0.55 (Bet 1′ / W_D territory).
  2. A depth-3 refinement on the minus half (outline §5, DRAFT) would push θ* toward ½. The same residue reduction may give its charged weight in closed form, and then Lean certificates as here.
  3. Interval form in Lean (one statement for every θ ≥ 0.505). This needs a polynomial sign certificate of degree about 30, for example via a Bernstein/Pólya substitution. Low value; parked.

## I26 (2026-12-20). Six-facet synthesis of the problem, reviewed (external synthesis; corrections and labels mine)
Source: a synthesis pasted by the user ("parts are unchecked"). Each facet with its review label.
1. **Critical point (arithmetic, PROVED).** At θ = ½: letter entropy log 4 > log 3 (thick), collision sum Σ4^{−a} = 1/3, so the
   diagonal L² term 3ΣP² = 1 exactly (4 − 1 = 3). Sharpenings: "thick" (log 4 > log 3) is the same inequality as the classical
   negative drift log 3 − 2 log 2 < 0, so it is a reframing, not new; the qx+1, q ≥ 5 remark is the same drift heuristic.
   "Exactly critical" holds for the diagonal only: off-diagonal collisions give ρ(½) = 1.010, and El Jaouhari shows f ∉ L² at
   g = 2, so θ = ½ is just past the L² edge. Theorem A's θ* = 0.503973 is this criticality plus the off-diagonal correction.
   "Tao's proof works only at the maximum of binary entropy": UNCHECKED, do not repeat.
2. **Coincidences (partly right).** −1 fixed point (2 = 3−1): PROVED. Gersonides covers EXACT differences ±1 only (1,2,3,4,8,9);
   approximate near-collisions of 2^s, 3^r are infinitely many (continued fraction of log3/log2), bounded by Baker. "Weil would say": rhetoric.
3. **Average vs worst case (diagnosis fine; one claim false).** "Every tool measures averages" is FALSE: Krasikov–Lagarias
   (≥ x^0.84 predecessors for every n ≢ 0 mod 3) is worst-case. Worst-case tools exist but are weak. "Tree more uniform than random": CONJ U (I22).
4. **No finite object.** Finite-depth blindness = LOG Item 75 (PROVED/VERIFIED). Links to Conway undecidability / no spectral gap: SPECULATION
   (Conway's theorem is about generalized Collatz maps, not this one).
5. **Places protect each other.** INFERENCE / organizing idea (cf. adelic_view.md, I23–I24: thinness came from traps in the toys but from
   low temperature in tilted Collatz, so "thin ⇔ archimedean trap" is already refuted in general).
6. **Measure blind to the conjecture.** Track X: cycle-word sign ⇔ 2^S vs 3^k and "cheap at ½ ⇔ negative" are LEAN (BetCycles);
   singular set upper bound PROVED, exact form CONJ (trackX_cycles.md). Strengthening: every word with 2^S < 3^k gives a rational
   singular point, integer or not, so the measure cannot distinguish integer cycles from rational periodic points at all.
- **Reading.** "We know where the problem lives (critical point, crossing in a family, difficulty in a null set) and lack the object":
  fair. Consequence for Bet 2′: Theorem A lives on the off-critical side and cannot reach θ = ½ or g = 2.

## I27 (2026-12-20). Next frontier: Lemma D via per-level jet randomization (outline §5d)
- **Choice and why.** Lemma D is the only step between Theorem A (θ* = 0.504) and the sharp a.e. statement "L² ⟺ θ > ½",
  the 3-adic analogue of Solomyak's theorem. That sharp statement is what would make the Bet 2′ note worth publishing.
- **Mechanism.** At each new depth, one new coset digit and one new deepest letter pair enter. The coset digit randomizes the
  Δ′ digit (exactly ⅓) when v(Δ″) = 1; the letters pay ≤ ρ₀ for the Δ digit. So good pairs contract by ρ₀ on every coset
  (Lemma G, tight). Class-j pairs (v(Δ″) = 1+j) are randomized with delay j (Lemma G_j, shell average only).
- **Gap W_D′ (named).** Control the delayed classes: Σ_j ρ₀^{−2j} E f_{2j+2}^{(≥j)} < ∞. Crude bounds miss; best crude
  variant (spend coset digits z_1..z_j on the Δ″ digits via Δ‴, which has v = 1 minimal) misses by the factor
  (λ₁/ρ₀)²/3 ≈ 1.15 at θ = ½. Closing needs a ≈ 7% better letter-only factor in the delay window (≤ ρ₀√3 = 0.962 instead
  of λ₁ = 1.032): the max-target bound is the loss, and the next letter's residue mod 3 spreads the targets (INFERENCE).
- **CONJ S1.** Shell-1 mean charged weight ≍ c(θ)·3^{−r} (random-2D-image law), VERIFIED r ≤ 7.
- **I27 update (W_D′ plan).** The crude λ₁ = 3κ = 1.032 (θ = ½) is entirely the single target "x ≡ y (mod 6)" (weight Σq_j² = 0.344).
  Every other target has weight ≤ 0.180, i.e. 3 × 0.18 = 0.54. The bad target cannot persist: if x = y repeats, the difference walk
  D = 6t is frozen and each level injects a unit (unit)·t·ζ·g^{−A_i} into digit i + 2 + v(t), so the target there is ≠ 0 (INFERENCE).
  The plan is a certified k-level worst-case transfer bound for the delay window, with states (carries, D mod 3^K) and the max taken
  over unknown higher digits. It generalizes the exact −1 chain (e235). Target: a factor ≤ ρ₀√3 = 0.962 per level (needed); the rough
  two-level estimate gives ≈ 0.75.

## I28 (2026-12-21). L² geometry: Poisson-kernel identity + random-phase model (paper/l2_geometry.md)
- Every g: Q_n = spectral average of A₂·Poisson_{θ²} at phases ξ·log₄(g²). The sharp threshold ½ is the Haar mean of the weight. The random-phase model is exactly solvable with threshold ½.
- Lemma D's difficulty is entirely the covariance between κ_g's spectrum and ℓ(g), measured ≈ 0.1–0.2 % of Q but correlated 0.99 with Q.
- Attack: bound E_shell[coupling_k·Q] geometrically, starting from the dominant lag c = ±1 (weight θ²).

## I29 (2026-12-21). σ_g and the L⁴ reading of LE (paper/l2_geometry.md §7)
- σ_g = Σ_k Σ_{3∤u} |κ̂_k(u)|² δ_{e(uℓ/3^k)}: an atomic measure on the archimedean circle. Q_n = A₂∫P_{θ²}dσ_n, so bounded Q ⟺ σ_g finite (PROVED, paper).
- The small divisors are a correlation between ℓ(g) and κ_g (dilation action), not a Diophantine property of ℓ.
- L² closes because physical ℓ² survives y ↦ log(1+3y). LE needs the layer participation Σp_u² (a multiplicative 4-energy), which does not close: a sum-product-type problem (INFERENCE).
- Tests:
  - E|λ−M̄|/E√π_k constant in k (e267 PI);
  - π_k·|P_k| bounded;
  - literature check (Bourgain, sum-product in Z/q, q arbitrary) before any claim.

## I30 (2026-12-21). Per-shell moment hierarchy (l2_geometry §8; e266, e273)
- Lemma D per-shell form + monotonicity (PROVED).
- Exact first-moment recursion with covariance c_k (PROVED + VERIFIED).
- Two-moment closure (VERIFIED as a model, n = 7).
- Outcome: each moment's closure defect is the same past-mass/next-layer covariance, so the hierarchy reformulates Lemma D and does not bypass it.
- Open range after Theorem A: (½, 0.503973].

## I31 (2026-12-21). Overlap points: explicit exceptional g above ½ (deep_dive_2026-12-21.md; e288, e290)
- Algebraic g where distinct letter words give the same affine map (3-adic Garsia/Pisot). D2 = root of x³ + x² + 3 in 2 + 3Z₃: rewrite (1,3,a+1) ~ (3,2,a).
- Elementary positivity bound Q_{n+L} ≥ 3^L Σ_class weight² · Q_n; exact classes in Q(α) certify Q_n(D2) → ∞ for θ ∈ (½, 0.51512).
- Complements the barrier g = −1: the exceptional set meets shell 1 through exact coincidences. g = 2 is protected by `offset_inj` (LEAN).
- Lean target: BetOverlap (block bound + explicit family; L = 3 pair family already gives growth at θ = ½ and slightly above).

## I32 (2026-12-21). The overlap locus as the exceptional set (overlap_locus.md; orders 18)
- CONJ OL: B_θ consists of the barrier tower and of points super-exponentially approximated (in word total) by exact overlap roots. It implies dim B_θ = 0 and Lemma D.
- Evidence (K = 12, θ = 0.51): every residue still growing at depth 7–11 sits near an overlap root, ranked by certified θ_c. The strongest root is E1 (g² + g + 3), at θ_c^(7) ≥ 0.534.
- Tools: catalogue e291; exact F_L certificates; sep_L = root_L (Hensel).

## I33 (2026-12-21). LE₂ as an exponential moment of the log-growth walk (l2_geometry §7.8c; e305)
- Two-digit averaging fails pointwise. The V2 tail sits on the supercritical branches: log V2 ≈ a + 5·S with R² ≈ 0.45, where S = Σ log λ_i.
- SPECULATION: E Φ_k² ≍ E e^{bS_{k−2}} with b ≈ 5. Then LE is a large-deviation (pressure) bound for S at exponent b, with the exceptional tree of §6.6 entering as a counted object rather than an error term.
- Kill: b_k drifts to 0, or R² → 0, at k ≥ 13.
- **CORRECTION (2026-12-21, fresh-agent review):** I33 is contradicted. E e^{5S} is constant at θ = ½ while γ = 0.367 at both θ; S is a coarse mod-81 class function, not a walk. Withdrawn. The surviving lead is the wide-window pointwise contraction (w ≥ 5) of l2_geometry §7.8c.

## I34 (2026-12-21). Adelic picture: Tao's 3-adic Fourier transform = real oscillatory sum × 2-adic twist (adelic.md; e307)
- The product formula gives f̂_n(x) = E[e_ℝ(xY_n/3^n)·ē₂(xY_n/3^n)] (PROVED, VERIFIED exactly).
- This moves the problem to ℝ × Q₂ × Q₃ (the {2,3}-solenoid), where the real place is smooth and has Fourier-decay tools, and the 2-adic place carries the letters (the Collatz dynamics).
- Next: split Q_n into the real-phase part and the twist part.

## I35 (2026-12-21). Collatz tile: the joint law of (Y_ℝ, Y₃) at θ = ½ (adelic.md §3; e308)
- PROVED (paper): for θ ≠ ½ the joint law is singular (Shannon entropy < log-Jacobian). θ = ½ is the unique a.c. candidate, since P(a) = Jacobian 2^{−a}.
- CONJ: μ_{1/2} is a.c. on ℝ × Q₃. This is a Rauzy-fractal / natural-extension analogue for Syracuse, and it implies Tao's μ₃ ≪ Haar.
- Monte Carlo is inconclusive (the controls behave alike).
- Next: an exact joint-L² recursion, and a literature check on rational-base (3/2) numeration and p-adic Rauzy fractals.
- **Update (2026-12-21, review):** the singularity half is folklore and holds for all letter laws except 2^{−a}. Sharpened CONJ: μ_{1/2} is the stationary law of the Collatz branches {y/2, (3y+1)/2} on ℝ × Q₃, and its a.c. would force a self-affine tile K = K/2 ⊔ (3K+1)/2 (adelic.md §4).
- **I-CE** (2026-12-21): class averaging over the top digits of g = adding the derivative coordinate ζ (from Z = −g∂Y/∂g) to the discrete-log law; turns class-wise L⁴ statements (P) into single-g 2-D energy statements (l2_geometry §7.8e, Lemma CE, e330).

## I36 (2026-12-22). Coarse Theorem A_r: a polynomial charge, Lean-able (bet2prime_Ar_lean_plan.md; e349, e350)
- Charge a pair of r-blocks when Y_w(h₀) ≡ Y_w′(h₀) mod 3^r **and** Y′_w(h₀) ≡ Y′_w′(h₀) mod 3^{r−1} (formal derivative, h = g⁻¹). This is coarser than the paper's log-coordinate charge by one power of 3.
- All three cases are then polynomial congruences (`BetArPoly`, LEAN).
- f′_r ≥ f_r costs about one level. At θ = 0.502, depth 4, the cosets g ≡ 5 mod 9 close (f′ = 0.00294 < 1 − A₂ = 0.00533).
- Target: the first Lean result below θ* = 0.503973, on a third of the minus half. Not a route to Lemma D′ for all r.
- 2026-12-22 update: **LEAN instance** at θ = 251/500 on g ≡ 5 mod 9 (`BetArInf.thmAr_502_inf`, `ae_502`; kernel certificate `BetArCertK`). The first Lean boundedness result below θ*, on a third of the minus half.

## I37 (2026-12-22). Blow-up at −1: the near-barrier measures are projections of one measure along the moment curve (e354, e355)
- Shells near −1 close at depth ≈ s + C(θ), and more cleanly as s grows (e354). This suggests a limiting object at −1.
- Object: the random coefficient vector C = (C_0, C_1, …) of Y_{−1+ε} = Σ ε^k C_k. Each μ_{−1+3^s u} is the law of ⟨C, (1, t, t², …)⟩ with t = 3^s u.
- Lemma D near −1 would become a 3-adic restricted projection theorem: almost every projection of law(C) along the moment curve has bounded L² mass. Real-case tools: Kaufman energy, Gan–Guo–Wang/Pramanik–Yang–Zahl, decoupling.
- Status: first-order identity VERIFIED exactly (e355). Transfer: SPECULATION. Kill test: if the energy of law(C) does not change behaviour at θ = ½, the reformulation carries no threshold information.
- 2026-12-22 refinement (Lie coordinate). With τ = log(−g), Y_g = Σ_k (τ^k/k!) M_k with M_k = Σ_i 3^i (−1)^{S_i}(−S_i)^k, the moments of the walk S. The projection directions are exp(τN)e₀, the orbit of a one-parameter unipotent group, whose nondegeneracy (Wronskian/Sym^k) is what restricted-projection theorems use. 3-adic caveat: 1/k! has positive valuation at p = 3. Limit: the maps x ↦ h^a(1+3x) generate a solvable affine group, so expansion and spectral-gap methods (Bourgain–Gamburd) do not apply (the subgroup chain 3^jℤ₃, `ShiftChain`). Hook: the approximate g ↦ 1/g symmetry (e356, INFERENCE) is the Weyl element of SL₂. SPECULATION throughout, apart from the identity (Taylor expansion; e355 checked first order).
- **CORRECTION (2026-12-22, fresh-agent review):** the identity is a RESTATEMENT (Lemma CE at g₀ = −1; §5b shell-lemma Step 3). The moment-curve form needs about N/s coordinates at precision 3^N in shell s, so it is not a fixed-dimensional projection problem, and the restricted-projection transfer is empty as posed. The kill test fires: the threshold of ν's energy is θ_c = 0.500242, not ½.

## I38 (2026-12-22). Shell scaling law near −1: one profile per parity, monotone in s (e357, e348 dumps)
- f_{s+j}(−1 + 3^s u) ≈ c_s·Φ_{j, s mod 2}(u), with c_s decreasing (×0.85–0.88 per shell, θ-independent). The blow-up measure ν has 3-adic Kaufman energy finite iff θ > ½ (growth ratio → A₂).
- Programme: CONJ M (monotonicity in s) + finitely many certified base shells ⇒ Lemma D′ at θ. M is a property of the renormalized object, uniform in s; the base case is a computation.
- Status: data VERIFIED (s ≤ 7, j ≤ 4, three θ near ½); the reduction is INFERENCE; M is CONJ. Kill test: a shell where f_{s+2+j}(u) > f_{s+j}(u) for some u at larger s.
- **CORRECTION (2026-12-22, later):** mostly a restatement of bet2prime_outline §5b (2026-12-20: shell law with D_s = φ_{s+1}, renewal, θ_c = 0.50024). "CONJ M" clashes with e236's CONJ M; renamed CONJ Ms. Since φ_r eventually grows on (½, θ_c), Ms is expected to fail there (INFERENCE). The "Kaufman energy finite iff θ > ½" threshold is just the diagonal rate A₂ (e363). e365: no violation to s = 13 in the window j ≤ s, but the per-shell ratio creeps 0.85 → 0.93, tracking φ.
- **CORRECTION 2 (2026-12-22, fresh-agent review, e366):** CONJ Ms is FALSE at θ = 0.5002. The exact window chain gives the u-mean f_{s+2} bottoming near s ≈ 40 (5.75e−4) and then growing at 1.000111 per shell, the −1 renewal rate (5.90e−4 at s = 300). ν's energy is infinite on (½, θ_c], θ_c = 0.500242, not just for θ ≤ ½. The I38 reduction is dead on (½, θ_c]. What survives is the open CONJ f_{s+j} ≤ K_jλ^s with K_j geometric in j (offset growing linearly in s), which would still give D′.

## I39 (2026-12-22). Collision jets at −1: Newton polygons of the collision functions (paper/half_ae_lq.md §6–7)
- Every collision function D_{w,w'} reduces mod 3 to h^{a₁}(1 − h^Δ); lens roots come only from the (1+h) factor (Δ even). Every bad lens is a 3-adic deformation of the barrier −1.
- The Taylor jets T_k at −1 decide the shell valuation law, the Strassmann count and the near-collision measure. The parity class J caps all of them. PROVED (paper); parity law LEAN (`BetJet`).
- Use: it locates the dangerous pairs exactly (long parity prefix, or 3 | Δ). A possible handle on CONJ C½ (geometric decay of the charge at θ = ½) and on an a.e.-lens L^q theorem at θ = ½ (CONJ).

## I40 (2026-12-22). Sheaf-world view: the specialization at −1 and the two truth values (topos_view.md §6; e361)
- The family restricted to the annulus v₃(g+1) = s, at levels s < N ≤ 2s, is one function R_{N−s} on ℤ₃^× twisted by (3π)^s (PROVED, VERIFIED). Its unit average is an exact function of ν's energy.
- The spatial truth value of "Q bounded" is empty iff B is comeagre (PROVED). A topological threshold θ_top > ½ next to the measure threshold ½ is INFERENCE.
- Limits: the exact specialization covers only the first window, and it bounds no Q_n(g) at a fixed g (review). Kill test for the θ_top line: coset maxima at θ = 0.75 or 0.9 still growing at depth 12, or a mechanism making bad points dense for every θ.
- 2026-12-22 addendum to I40 (e370–e372): the nearby fiber R(u) at −1 has slow-growing directions at small rationals u (±1, ±2, ±4, ±5, −1/2). At θ = 0.6, u = 4 looks unbounded, so the pole conjecture needs a log factor along rational rays. The specialization reproduces the original problem (a.e. good, special algebraic points bad), the sheaf-world self-similarity of the problem. VERIFIED (j ≤ 8); mechanism INFERENCE.

## I41 (2026-12-23). Pointwise relation-state certificate at g = 2: positive truncation is impossible; split untied ⊕ exact near-tied (e368; LOG 2026-12-23 R10)
- Idea: certify sup_n Q_n(2) < ∞ for θ > ½ through a sub-invariant vector h for the relation-state operator (ψ = αx + β, K_m(ψ) = 3^m P(Y = ψ(Y′) mod 3^m)), truncated mod 3^J.
- v1 (a positive upper truncation, max over unknown lifts): **KILLED** (VERIFIED, e368).
  - At θ = 0.6 the growth is 1.0176, 1.0074, 1.0033, 1.0017 for J = 4..7. It stays > 1 even though Q_n(2) is bounded there.
  - Cause (INFERENCE): the far-state mode is exactly marginal (Perron root 1), and the lift adversary keeps translation states (α ≡ 1, β ≠ 0) alive, although they truly die after v₃(β) steps.
- v2 (INFERENCE, the design): untied pairs go through the positive window certificate (e255/e258: 0.940 per level, rigorous tail). Tied and near-tied pairs are tracked exactly, as a renewal with defective returns; H (`root_sep_eq`) caps the tied depth at k + A log₃2.
  - Closing condition: A₂ + G_def(1) < 1. This is W_D (outline §5d). It is not a bypass; it is the same wall with a named pointwise input.
- Status: open. Next: compute G_def(1) at g = 2 with the H cap. Controls: E1/D2 must fail, and −1 must give 6.4e−4.

## I42 (2026-12-24). A structural (table-free) proof of the θ = 0.501 a.e. result: what it would take (e348 data, e386)
- Question: can the 27-coset certificate be replaced by an argument whose only computations are a few closed-form constants?
- Observed structure in the e348 table (θ = 0.501, VERIFIED): the −1 coset carries the maximum at every depth; the shell-(r−2) cosets sit at 0.5–0.64·φ_r; bulk cosets contract by ≈ 0.5–0.64 per child level (3,2 → 4,2 → 5,2: 0.00442 → 0.00279 → 0.00145).
- The proven structural mechanism (the elementary one-step bound, outline §5b) gives a per-level factor λ₁ = A₂(1+θ⁶)/(1−θ⁶) = 1.0294 at θ = 0.501: no contraction at all. The gap between 1.03 and the true ≈ 0.6 is carried entirely by tied/near-tied pairs (≈ 1% of the weight, e257).
- INFERENCE (the main point): any argument that is structural, i.e. works at every depth, controls tied pairs under the coset average, which is W_D; it would then prove Lemma D for all θ > θ_c, far more than the single-θ tree. A table-free proof of the 0.501 result is therefore not an easier reformulation: it is essentially the open lemma. Margin does not help the bulk: λ₁ is 1.032 at ½ and 1.029 at 0.501, so the needed tied-killing is ≈ 3% in both cases. Margin matters only at −1 (θ_c).
- e386: the cheapest structural shortcut (charged(B) ⊂ charged(−1), giving CONJ M by inclusion) is false (0% overlap on shell 1).
- Plan, structural pieces that are separable and closed-form: (P1) the −1 tower: φ_r ≤ explicit renewal bound from g₃ (PROVED closed form) plus a bound on the remaining excursions; (P2) a two-state (tied/untied) per-coset recursion whose constants are rational functions of θ; (P3) the tied-killing by the coset digit (Lemma G, DRAFT checked) for the first few classes only, with margin replacing the hierarchy. Status: SPECULATION; first target P1.
- 2026-12-25 status of I42 (e388–e393; fresh reviews 2026-12-25):
  - **P1, structure of the −1 piece (PROVED pieces):**
    - defect coordinates n = 4c + D;
    - reachable sector {D even, c even};
    - odd lock (rate κ₀ = 3(1−θ)²/(1−θ⁴), a strict lower bound; true rate 0.821918 at ½);
    - decrement, depth and landing-depth lemmas (m(s′) ≤ v₃(k + D)).
  - **P1, untied rate < 1:** still CONJ, VERIFIED at 0.8219. Every potential tried fails pointwise on the reachable pre-tied family (2, −2 + 8·3^u). Its weight is superexponentially small from v₃(k + D) ≥ 3 on (e392b), but proving that is an equidistribution statement: W_D in miniature.
  - **Barrier side, PROVED (e393):** φ_r → ∞ on (½, 0.50024], so θ_c is pinned to [0.50024, 0.500242].
  - **Near −1:** the excess law f_r(B) ≈ F(r − s)·φ_r is VERIFIED. Its inheritance mechanism is refuted (only 21–26% of the neighbours' charged weight is shared with −1).
  - Away from −1 there is no lock: a frozen offset pays (1 − g^{−D}) ≠ 0 at every digit, so the slow modes are special to −1.
  - Next: an equidistribution lemma for k + D mod 3^u along the conditioned chain (a twisted transfer operator), which would close P1 for θ > θ_c.

*I42 status, later on 2026-12-25 (after e394–e396 and two fresh reviews).*
- P1 barrier side: PROVED (computer-assisted) on (½, 0.50024]. Its scope is finite-depth certificates only.
- P1 closing side: untied rate < 1 remains CONJ. The best structural handle is the equal-run lemma, plus the observed ≈1.25^{v₃D} growth (CONJ). A proof needs a geometric moment E[C^{v₃D}] along the conditioned D-walk with C < 3.

**I43 (2026-12-25): the −1 pair chain as a 3-adic affine IFS; untied rate = a sup-density exponent.**
- Backwards, each letter pair is an affine map of slope ±3 on ℤ₃² (odd: (k′, D′) ↦ (d − 3k′, D′ − d); even: (k′, D′) ↦ (3k′ − 2D′ + d, D′ − d)). A word is admissible from (k, D) iff k lies in one residue class mod 3^t. So E_t(k, D) is the weight of the words whose 3-adic "address" is k: a random-affine measure on ℤ₃. The untied rate is its sup-density (L^∞-dimension) exponent, normalised by the total weight (5/3)^t at ½.
- This is the L^∞ cousin of the Q_n (L²) problem, in miniature. The average rate is (5/9)^t; the locks force ≥ κ₀^t.
- Banked instance: e397. At fixed D the IFS is {−3z, 3z − 2} with exactly v₃D levels of complete overlap, giving the exact law (A₂/κ₀)^{v₃D}κ₀^t (PROVED).
- Open (CONJ): the general case. The overlaps come from 3-adic near-coincidences of the D-walk. Finite-anticipation potentials fail on j-step versions of the e390 family (INFERENCE, e396).
- Possible route (SPECULATION): restrict to paths of 3-adic depth ≤ J and bound the high-depth paths by the depth lemma (they need max(|k|, |D|) ≥ 3^J, hence large Σ|d|, which is exponentially rare). That would need a depth-restricted rate ≤ 1 − c_J with c_J ≫ J·3^{−J}. Not yet tested.
- *Update (e398, same day):* the closing side at −1 does not need the untied rate. A robust residue operator on the FULL chain (max over 3-adic lifts) certifies φ_r → 0 on [0.50025, 0.9] with no loss against the renewal rate. The untied-rate CONJ is now relevant only at θ ≤ θ_c. Possible reuse (SPECULATION): robust residue certificates for other exact-overlap chains, e.g. the Wall W+ chain at g = 1, or the overlap roots E1/D2/R1b.

**I44 (2026-12-25; from an external collaborator's merged note, checked in e399): layer operator and spectral balance.**
- δ_k = ⟨v_{k−1}, H_k v_{k−1}⟩ with an explicit PSD operator H_k: norm exactly M(θ) = 3(1+θ²)/(1+θ)² (attained only at g = −1, where H_k = M·I), mean eigenvalue exactly A₂ (PROVED (paper) + VERIFIED).
  - CORRECTION (2026-12-25, book review): "exactly" is too strong. The mean eigenvalue is A₂ + O(θ^P), P = multiplicative order of g mod 3^{k−1}, as e399's docstring and test state; at g = −1 (P = 2) the mean is M, not A₂. Likewise "norm exactly M" holds only at g = −1: for g ≠ −1 the top eigenvalue is below M and approaches it numerically (1.6662 vs 1.6667, θ = ½, k = 6, e399). The proofs are in the external note (not held in the repo) and have not been refereed here.
- Target (CONJ, = LE with an exact reference): λ_k(g) = A₂ + ε_k with Σ|ε_k| < ∞ for a.e. g, which gives the sharp threshold θ > ½. Data (k ≤ 8): g = 2 and random g sit within ~1% of A₂; E1 and D2 sit 0.11–0.13 above.
- Next proof targets (from the note): the averaged balance, i.e. the Haar average of (λ_k − A₂)δ_{k−1} summable, via the Poisson identity; a constrained-SDP lemma beating M; the lower edge 3(1−θ)²/(1+θ²) (numerical only).

**I45 (2026-12-25, e400): homogeneous block form of Theorem A_r.** Avg δ_k ≤ R_m(r)·δ_{k−m}(r) for k ≥ 2m, with no additive constant and a half-page Fourier proof (LOG). R_m = A₂R_{m−1} + f′_m, so it closes later than A_r (θ = 0.503: depth 7 against 3) and gives no new θ. Possible use: a simpler Lean route or exposition. Open (CONJ): sup over shell 1 of Σ_j f′_j A₂^{−j} < ∞ for θ > ½; this implies the draft's Conjecture D.

**I46 (2026-12-26, paper/wall.md): Taylor-order filtration of the wall.** Order 0 (parity) ↔ M, order 1 ↔ −1 chain ↔ θ_c, order 2 ↔ window twist ↔ CONJ M, shell s level n ↔ orders ≤ n/s. Tied stretches are invisible to all orders ≥ 1, so the wall is the summability of excursion weights in a shell-twisted renewal (W_D). Root side: clusters of size N ∈ {0, 1, 3} only (e402, CONJ N ≤ 3), Wright's cluster sublevel formula as exact language. Restatement + vocabulary; the falsified Frobenius count is recorded in e402.

**I47 (2026-12-26, user question: "words as prime factorisation, tools from the randomness of primes").** Dictionary already in the repo: Dirichlet characters of conductor 3^k via the Poisson identity (book ch. 10.2), Postnikov linearisation and p-adic stationary phase (l2_geometry §7.8e: linearise only at high levels; random input, not complete sums), 3-adic large sieve (KILL, §7.8e/f), Collatz Dirichlet series Z1–Z3, the Weil/Frobenius picture (I17). New in this note:
- Grep: Mauduit–Rivat (digits of primes and squares, carry-propagation lemma, uniform L^∞ and L¹ bounds for Fourier transforms of digital functions) is not in the repo. Their carry lemma (f(n+m) − f(n) depends only on low digits except when a carry propagates far, which is rare) is the analogue of our tied stretches and excursions (wall.md §3). SPECULATION: their L^∞/L¹ Fourier pair, adapted to the excursion marks, is the most direct untried transfer. Prior-art check and a statement are needed before any experiment.
- Analogy of logical type (INFERENCE): g ↔ modulus q, the pointwise bound at g ↔ GRH for q, the averaged bound (Theorem A) ↔ Bombieri–Vinogradov / zero-density. Number theory proves the averaged statements and not the pointwise ones; the sharp a.e. statement sits between (like "GRH for almost all moduli", which is known only in density forms). **CORRECTION** (same day, user): out of date as stated. OpenAI's 2026-12-11 ERH manuscript (Dedekind zeta functions of all number fields, which contains GRH for every Dirichlet L-function, so every modulus, not only almost every one) is a claim with Lean checks reported passing (Sutherland). Per paper/openai_atg_review.md: unrefereed, load-bearing tensor-functional parts not in Lean, red flags noted. Together with the Alpöge claim, the pointwise statements have claimed proofs, by structure-specific methods (automorphic theta chains; tensor product formula over number-field places). openai_atg_review §4 found no transfer to Lemma D.
- ~~Correction for the record: RH is open (2026-12).~~ **CORRECTION** (same day, after the user's objection and a web check): a Lean proof of RH (and GRH) was claimed by L. Alpöge with Claude on 2026-11-20. It is a Stepanov-type argument with theta-correspondence chains supplying the multiplicity. It is reported as kernel-checked by independent checkers, but there is no accepted human-readable proof yet (Polymath and expository efforts under way). The repo read it on 2026-12-22 (LOG: "RH Lean proof re-read for transferable tools"). Status for our purposes: SOURCED as a claim with formal verification reported; the averaged-vs-pointwise reading above is unchanged.

**I48 (2026-12-26): the general Chebyshev engine (product formula + exact factorisation) applied to the wall.** Three auxiliary objects, each with exact 3-adic bookkeeping and a cheap size bound:
1. D_{ww′}(2) (a rational number): height cap v₃ ≤ L + S·log₃2. In the repo already (trackDelta §3, hochman_3adic Step 1a `Separation`); it explains the depletion of deep near-collisions at g = 2.
2. The product of D over a residue system of the lens mod 3^n: Legendre-type identity Σ_g min(v₃D(g), n) = Σ_{c≤n} 3^n·Haar{v₃D ≥ c}. All levels c get equal weight.
3. The discriminant of the pair polynomial: v₃(Disc) carries the cluster tightness (N(N−1)·v₃(diameter) for a cluster near −1), Mahler's bound caps its size by ~ d log₃d + 2dL. Too weak per pair (E ≲ L²).
Common limit (INFERENCE): each yields log-weighted (first-moment, dimension-level) control, like Chebyshev's θ(x) ≍ x. Q_n needs the 3^c-weighted count, an exponential moment (with §4b: a tail bound on the excess E faster than 3^{−e}). In the RH proofs the step from log-level to power saving is the multiplicity amplifier (Stepanov; theta chains). Open: an amplifier here. Candidates (SPECULATION): an auxiliary function of g vanishing to high order on all charged-pair roots in a ball (Stepanov in the parameter), or a tensor-power trick on q-tuples of words (L^q collision energies).

**I49 (2026-12-26): amplifier search, annealed → quenched.** Candidates and status:
1. Fractional moments E_g Q_n^q, q < 1 (Kahane/Aizenman–Molchanov). In measure form this is Lemma D′ (Haar(NC_r) → 0) together with the per-shell reduction, both already in the outline (§5b, LOG 2344: "D′ ⟸ per-shell D, dominated convergence"). Nothing new. e403 cannot test it near ½: A₂ ≈ 1 makes the time scale 1/(1−A₂) ≈ 1900 levels at θ = 0.5002, against n ≤ 13 computed.
2. Pair-level dominated convergence. E_shell f_r = E_pairs X_r, with X_r = 3^r·(share of charged depth-r cosets in the shell) (VERIFIED e404, matching the exact e224 shell means). Per pair, X_r → 0 once r passes the pair's near-double-root depth. So E_shell f_r → 0 would follow from an integrable envelope E sup_r X_r < ∞, with no rate needed. Data (θ = 0.5002, shell 1, 20k pairs): X_r ∈ {0, 3, 6}, P(X_r > 0) ≈ ⅓ per level, and only 9 pairs are charged at two or more depths. The envelope is numerically harmless. A proof needs a structural bound on sup_r X_r; the obvious one (Σ_r X_r) is circular.
3. Newton energy of excursions (INFERENCE). For a tied excursion with an identical tail, the shell-s charge should be governed by φ_E(s) = min_k(v₃T_k + ks), the Newton polygon at −1. As s → ∞ only order 1 survives, which gives the −1 chain and θ_c. At finite s the higher Taylor orders cap φ, which would explain why each shell closes while no uniform bound does. The crude one-root depth prediction r_max ≈ φ(s) − s was NOT confirmed: e404b gives 2 mismatches in 18, e.g. ψ = 2 but charged up to r = 5, so multi-root shells matter. Status: picture only.

**I50 (2026-12-26): resonant multiplicity / large-sieve reading of the layer law.** Symmetry = the cyclic group of units, decomposed by character order (layers, Poisson identity). The multiplicity of g = the layer-spectrum mass p_u on the Bohr set {u : |uℓ mod 3^k| small} of its own rotation. A large-sieve route needs the heavy set to align with ℓ_g beyond what an independent ℓ gives.
- e405 (θ = 0.51, N = 11):
  - Shell 1 (60 g): self ≈ control ≈ 1 at every k, j (k = 10: 1.001 vs 1.000 at j = 1, 1.003 vs 1.002 at j = 3); fluctuations shrink like a random set. |P|·π_k ≈ 2 = the flat value.
  - Shell 4 (40 g): self-alignment at j = 3 in the window k = 7, 8 (1.67, 1.57 against control 0.86, 0.92), fading by k = 9, 10 (1.08, 1.11).
- Reading (VERIFIED numerics, INFERENCE for meaning): in the bulk there is no structured multiplicity to sieve. The deviation λ_k − M̄_k is a generic fluctuation (sum-product type, l2_geometry §7.4), and the only alignment is the known shell window k ≲ 2s. A large-sieve amplifier on structured resonance is ruled out in this form.

**I51 (2026-12-26): per-excursion envelope and the shell Newton energy (Lemma T, tied part).**
- e406 (VERIFIED, exhaustive closed tied excursions τ = 3 letters ≤ 12 and τ = 4 letters ≤ 7, shells 1–2, θ = 0.5002; pruned search equals full enumeration for r ≤ 7, 0 mismatches). For an excursion followed by an identical tail:
  - shells with 0 roots of D are charged only up to depth φ(s) + 1 (offset ∈ {0, 1} in shell 1; 0 or −2 in shell 2);
  - shells with 1 root are never charged;
  - shells with 2 roots give a flat plateau (X_r = 13.5, constant) lasting about the cluster tightness, offsets up to 5.
  - In high-valuation constructions (e402d-type, scratch only, few cases) X_r = 3^r up to r ≈ φ(s).
  - So the envelope is X_r ≤ 3^r·1{r ≤ φ(s) + 1} + O(3^{s+2}) on plateaus. No 3-root shell was seen.
  - Correction: e404b's ψ = φ − s was the wrong normalization; φ(s) itself fits.
- INFERENCE (reduction, not a proof): the tied part of E_shell f_r is ≤ C Σ_{τ≤r} A₂^{r−τ}3^{τ−r+1}E_τ(s), with E_τ(s) = Σ w·3^{φ(s)} over closed tied pairs (last letters distinct, so each pair is counted once). Finiteness of the per-letter rate λ(s) < 1 would give the tied part of Lemma T on shell s. At g = −1, φ = ∞ (the barrier). Since φ(s) ≤ v₃T₁ + s, λ(s) ≤ the order-1 (e235) rate, which recovers only θ > θ_c. Below θ_c the higher orders must lower λ(s).
- e407/e407b: E_τ(s) ratios 0.41–0.46 at s = 1 (θ = 0.5002 and 0.6, τ ≤ 5), but the letter caps remove exactly the high-φ excursions (at τ = 5 the energy equals the bare weight). Inconclusive for λ. Needs a transfer-operator (DP) computation of E_τ(s) with all Taylor orders k ≤ cap/s, in the style of e235 and e366.

**I52 (2026-12-26): DCT route to per-shell Lemma D. Step (A) REFUTED.**
- Route: (0) E_shell f_r = E_pairs X_r; (A) envelope sup_r X_r ≤ max(3^{φ(s)+1}, 3^{s+2}N_s); (B) E[3^{φ(s)}], E[N_s] < ∞; (C) a.s. no exact multiple roots. Then dominated convergence.
- **CORRECTION (fresh review, reproduced by e406's exact counter):** (A) is false. w = (7,2,5,4,3,1,6,1,1,2,1), w′ = (1,4,7,9,9,2,5,7,4,6,2) has φ(1) = 3 and N₁ = 3 (envelope 81), but X_r = 27, 40.5, 121.5, 121.5, 364.5, 364.5, 1093.5, 1093.5 for r = 3..10: growth ≈ 3^{r/2}. Mechanism: a near-triple cluster D ≈ a·e³; sup X ≈ 3^{δ+φ−2s} for tightness 3^{−δ}, and ≈ 3^{(k−2)δ} for a k-fold cluster. e404c/e406 missed it because random samples rarely contain tight clusters.
- What survives:
  - the logic, given an envelope;
  - root-free shells (X_r = 0 for r > φ);
  - 2-root plateaus;
  - (B) plausible but unproved (and strictly stronger than Lemma D, not equivalent);
  - (C) plausible; the reviewer's count suggests it may need θ > ½.
- Repaired target (CONJ B′): E_pairs[Σ_{k-fold clusters in the shell} 3^{(k−2)δ_k}] < ∞. Heuristic cost per k-fold cluster ≈ 3^{−(k−1)δ}, so integrability would survive by one power of 3. This is the near-multiple-root (W_D) content, now as one explicit moment. Prior art: shell-level DCT is outline §5b/§5d; the pair-level envelope is new.

**I53 (2026-12-26): digit counting along root clusters (Chebyshev-type), e409.**
- Rigorous counting step (PROVED (paper), elementary; to be reviewed):
  - k roots of D in a ball of radius 3^{−δ} centred at c force v₃d_j(c) ≥ (k−j)δ for j < k (Newton polygon; d_j = Taylor coefficients at c).
  - Digit i of d_j depends only on letters at positions ≤ i. Sequential conditioning then gives P ≤ Π_levels P^max_{active}.
  - Hence E#{k-clusters of tightness δ in shell s} ≤ 2·3^{δ−s−1}·Π_{j=1}^{k} P_j^δ, where P_j is the worst case over states and targets of the one-letter-pair digit probability (e409, exact over residues mod 2·3^e).
- Numbers (VERIFIED, e409):
  - The worst case is always the tied state with zero target.
  - θ = ½: P₁ = 0.5556, P₂ = P₃ = 0.3439, P_{j≥4} = 0.33334. θ = 0.6: 0.531, 0.274, 0.250.
  - ρ_k = 3^{k−1}ΠP_j ≈ 0.59 for every k ≤ 9 at θ = ½ and 0.5002. At θ = 0.6 it decays geometrically (0.064 at k = 9), since 3P_j → A₂.
- So the multiplicity direction closes: weighted by 3^{(k−2)δ}, each k-cluster family is summable in δ even at θ = ½, and summable in k iff 3P_j → A₂ < 1, i.e. θ > ½ (INFERENCE: weight model from the I52 review).
- What does not close: the leading-coefficient direction of near-double roots. There α = v(d₂) grows with d₀, d₁, d₂ jointly small (a third root at moderate distance), with plateau weight 3^α. Its per-digit worst case is 3P₃ = 3P(a ≡ b mod 6), > 1 exactly for θ < 0.513649, which is the repo's elementary mean-bound threshold (0.51365). The excess over A₂ comes entirely from a ≠ b with a ≡ b mod 6; for mod 18 the excess is 7.6e−6.
- Reading: the wall, pinned. Multiplicity (tight clusters) is cheap. What is expensive is a sustained mod-6 tie (D_i ≡ 0 mod 6, D_i ≠ 0) keeping three jet components small. Worst-case-per-level counting cannot get below 0.51365. Average-case control of the mod-6 near-tied state is needed: the repo's N₂/W_D, now reduced to this one state.

**I54 (2026-12-26): the actual cluster law is generic; the 0.51365 direction is a worst-case artefact (e410).**
- e410 (exact cluster-tree search, shell 1, words of length 18, 1.3M and 1.7M same-parity pairs at θ = 0.5002 and 0.6):
  - P(2-cluster of tightness ≥ d) = 1.5e−4, 1.8e−5, 2.2e−6, 7.5e−7 (d = 2..5; θ = 0.5002), i.e. ≈ ×0.12 ≈ 3^{−2} per level. That is the generic 3^{−2δ}, not the worst-case 0.573^δ.
  - 3-clusters: 3.7e−6 at d = 2, none deeper.
  - Leading-coefficient valuation α = v₃d₂ at the cluster centre: always exactly 1 (196/196 at 0.5002; 536/537 at 0.6, one α = 2). So 3^a·P(α ≥ a) collapses after a = 1. The direction that gave 3P(a ≡ b mod 6) > 1 in e409 does not appear.
- Why (INFERENCE): the worst case of e409 is the tied, zero-carry state, which a = b passes deterministically. But in an exact tie the pair adds nothing, so "passing" means the frozen excursion's jets at the centre c have that digit 0. Per pair this is a fixed 3-adic number with a finite budget (the Newton budget of I51). Averaged over the centre c (Haar), the set {c : v(E″(c)) ≥ a} has measure ≈ 3^{−a} (simple roots of E″), which cancels the plateau weight 3^a. The tied stretch then contributes (A₂/3)^{len}, which is summable.
- Plan (two-phase bound, SPECULATION until written): excursion phase by e409 worst-case digit counting (ρ_k ≈ 0.59); tied phase by Haar averaging of the frozen excursion function over the centre (Weierstrass sublevel bound). The repo's Lemma G (order-1 coset randomization) and the refuted Lemma C (higher-order class cost) are the two halves. Each failed alone (C on the jet hierarchy); the cluster counting is meant to absorb that hierarchy. Must be checked against the Lemma C refutation before any claim.
- I54 addendum (Lemma C check, INFERENCE). The 2026-12-21 kill of Lemma C was a double use of the same coset digits (class cost and window bound). The two-phase plan avoids it only if the tied phase never uses a letter-only worst case. Write it as Σ_E P(E)·(tie weight)·3^a·Haar{c : jets of the frozen E vanish to depth a}, bounding the Haar factor by the Weierstrass sublevel estimate with E's own Newton data (m, N). Then no coset digit enters twice. But the cost moves to the excursion Newton energy E_E[3^{m(E)}] (I51; MC e408: ≈ 1.1 × weight, flat to τ = 12), plus a cluster term for N ≥ 2 (I53 counting). So the plan reduces to I51's energy, still CONJ.

**I55 (2026-12-26): Lemma S (sup-norm shell energy, PROVED (paper)) and the ≤ 2-root part of per-shell Lemma D (wall.md §4c).**
- Staircase digit counting on the Gauss valuation, rather than on charged points, converges iff θ > ½. Consequences:
  - N_B ≤ 1 balls: PROVED (paper), with a rate.
  - N_B = 2 balls: DRAFT, via D′ having degree 1, plus dominated convergence.
- Left: N_B ≥ 3 (near-triple clusters). This is the precise residue of W_D. Worst-case pointwise counting provably stalls at 0.51365 (3P(a ≡ a′ mod 6) = 1); the hierarchical count must use derivative structure.

**I56 (2026-12-26): resolution ladder (wall.md §5, e413).**
- Every digit-peeling count costs 3·coll(letter mod L) per digit, with L = ord of ⟨g⟩ at the precision read (Lucas; order SOURCED outline l.594).
- θ_L: none / 0.5807 / 0.51365 / 0.50150 / 0.50018 / 0.5000029 for L = 2/4/6/9/12/18. L = 2 recovers the −1 factor 5/3.
- Fresh balls pay an entry cost ≈ 5.3 (mostly the −1 parity factor) and amortize at A₂ per digit, so m* ≈ 2.6/(1−A₂) and θ(m) − ½ ≈ 0.99/m.
- Consequence: the ≥ 3-root tail (m = O(1)) is worst-case-hopeless at every θ and must be done θ-free (fixed words, Haar over g, then a full-resolution energy). INFERENCE.

**I57 (2026-12-27): Lemma H (fixed-word envelope, PROVED paper) ⇒ per-shell Lemma D ⟸ CONJ H: E_pairs[Σ_{D′-tree leaves} 3^{φ′_b−ℓ_b+s+1}] < ∞ (wall.md §6, e414).**
- Ratio tests ≤ 0.5. The wrong variant fails. MC mean ≈ 5 at θ = 0.5002 and 0.6.
- The residue is average-case control of near-double roots of D′ in the m = O(1) regime.
- Chaos angle (user, 2026-12-27): ×g is an isometry, so memory loss comes from the random letters (random dynamical systems, synchronization by noise), with L² Lyapunov rate log A₂. CONJ H is the quantitative "forgets fast enough". SPECULATION as a route.
- I58 (2026-12-27): CONJ H ⇐ exact prefix enumeration + Lemma L (tail stability, PROVED paper) + the joint moment E[3^{φ′_b+σ_b}; φ′_b(D_K) ≥ K] → 0. e415/e416: E_H is local in mean, and the flat-node event decays at about ×0.3 per letter at θ = 0.5002.
- I59 (2026-12-27): CONJ HU. The untied D′-tree energy E_θ[E_H] is θ-regular through ½. The L² threshold is purely the common-prefix renewal Σ A₂^k. So per-shell Lemma D on the open window (½, θ*] ⟸ CONJ H uniformly near ½, a statement that includes the Collatz law θ = ½. CORRECTION in wall §7: the bar is θ*, not 0.51365.
- I60 (2026-12-27): CONJ F, "only exact ties renew". E_H is a stopping-time cascade. Continuation comes from exact ties (sterile inside a pair, the renewal only as a common prefix), folds (θ^{ord}, superexponential) or fresh cancellation (generic). Evidence: deterministic exits (e420), root survival decaying in cliffs at θ = ½ (e421), E[E_H] = 5.5 at θ = ½ (e418). Common core with outline §3 (T_G).
- I61 (2026-12-27): fewnomial view. The D′-tree is the root geometry of the 2K-nomial D_K (Lemma L). Lenstra's degree-free Q_p root bound is SOURCED. Over C₃ the only obstruction is cyclotomic clustering = folds. CONJ F′: D′-degree ≤ poly(K) + fold terms 3^{v₃(Z_i)−c}.
- I62 (2026-12-27): two-state bound. Untied per-digit costs are θ-free < 1 (→ 3θ(1−θ)/(1+θ) ≤ 0.515). Ties are sterile (excess law), so the root part of CONJ H ⟸ CONJ E′ at every θ, including ½ (λ ≈ 0.875). DRAFT, with caveats in wall §7.6.
- I63 (2026-12-27): p-adic root repulsion for D′. Near-double roots have per-level ratio ≈ 0.15 < 1/3 at θ = ½ (e427), so double roots are not the deep-part mass. Deep part ≤ an untied 2-jet collision probability (the derivative-lifted Q_n with the tie channel removed). VERIFIED/INFERENCE.
- I64 (2026-12-27): T2′. With the tie entry counted inside the untied mass, the sup-over-carries Bellman bound is λ = U_tot ≤ 0.96 at θ = ½ whenever per-digit tie sterility η < η* ≈ 0.68 (e429). The precise input is E′_unif (sterility averaged over pasts, uniform in the excursion pattern). Data margin ≥ 1.45 at the worst level. DRAFT conditional.
- I65 (2026-12-27): shell index = length of the laminar band. Per-shell E[E_H] grows linearly in s at θ = ½ (5.5, 7.0, 8.3; e418). T2′ at s = ∞ is §5b's −1 renewal. Upgrade path: replace sup-bounded excursions by the exact near-tie chain (I41 v2). VERIFIED numerics / INFERENCE.
- I66 (2026-12-27): θ-ledger of the E_H route. Unconditional (sup carries) root part ≳ 0.561; + pointwise excursion sterility ≳ 0.545; + E′_unif → ½. Fresh-letter arguments stop above the known bounds, so carry equidistribution is the whole frontier. DRAFT/INFERENCE.
- I67 (2026-12-27): REFUTED. The candidate "high Lucas digits of partial sums equidistribute" fails on size (modulus ~K vs spread ~√K; e432). E′_unif = W_D localized: the tie state, one next-digit vector, no lowering of difficulty.
- I68 (2026-12-27): state-aware Bellman. λ = A₂ for the D′ root part (closes for every θ > ½, no conjecture; DRAFT). The open input for per-shell Lemma D at fixed θ is only CONJ Rep (averaged near-double-root repulsion of D′). The adversarial deep cost closes at θ ≳ 0.62; the data margin at ½ is about 2–3. Corrects I64–I66's scope.
- I69 (2026-12-27; CORRECTION 2026-12-29, wall §7.30: the root certificate floors at θ ≈ ½ + 3.5e−6, not every θ > ½): RootCert. An exact Collatz–Wielandt certificate for the state-aware D′-root operator gives λ ≤ A₂ + 1e−5 at θ = 0.501, 0.51, 0.6 (e434). The root part has no θ-floor. Per-shell Lemma D at fixed θ now waits only on CONJ Rep (the deep part). DRAFT, computer-assisted.
- I70 (2026-12-27): Carry-window certificates (e435/e436). The adversary must commit carry digit W before the next letters, which lets one more digit of fresh letter information through per window digit. Deep product 1.46 → 1.23 (W = 0 → 1) at ½; threshold 0.62 → 0.555. Single-component λ has a true floor of 1. Convergence is slow (excess about halves per digit). It looks borderline at ½ even in the limit (INFERENCE).
- I71 (2026-12-27; mechanism CORRECTED in wall 7.24: the fresh vector is 1-dimensional and the carry supplies the 2nd dimension): Codimension cancellation. Adversarial carries give one free trit per component, so a |A|-component event has adversarial rate ≈ 1 no matter what. True jet rates (e437, θ = ½, untied): [1] ≈ 1, [1,2] ≈ 1/3. The deep part = Σ_ξ |φ_ξ^jet|² (Parseval), a jet-version of the Poisson/layer problem with a factor-3 margin. VERIFIED (numerics) / INFERENCE.
- I72 (2026-12-27; = W_D, see wall 7.25; fixed-centre rates are the unpinned quantity): Carry equidistribution lemma, the target for the deep part. Given survival and the residue state, the next carry trit pair is close to uniform on (ℤ/3)² on average. True rates (e438) say it holds well enough (ratio 0.34 against a needed < 1). CONJ.
- I73 (2026-12-27): The deep part as a critical-value law. A degree-2 node persisting a level costs two digits of CV = D′(z*), z* the pinned critical point. Deep part finite ⟺ local dimension of law(CV) at 0 > 1/2 (generic value 1, data ≈ 0.8–1). Deep pairs are the mod-6 near-tied, exactly untied layer (§5d N₁ \ N₂). INFERENCE + VERIFIED (e427b).
- I74 (2026-12-27): **New door: pointwise termination instead of averages.** Every averaging method (Tao, KL, our L² programme) can at best give "almost all". A statement about *every* n needs a pointwise object, and the cleanest one is a termination proof of a string rewriting system that simulates the map: an explicit ordering that decreases at every rewrite (matrix/arctic interpretations found by SAT, as in Yolcu–Aaronson–Heule 2021, SOURCED from memory; to be read before claims). e440: a 13-rule SRS on {0,1,L,R,A,B,C} (binary digits + a carry-3 multiplier head) reproduces every Syracuse trajectory for n ≤ 3000. The wrong variant (carry-in 1) fails on 191/197, and random strategies all end at L1R (n ≤ 1000). VERIFIED. Next: read YAH, then try SAT-found interpretations on this system and on weakenings (one rule removed, bounded carries) to map which pieces terminate.
- I75 (2026-12-28): Pointwise programme, three filters (pointwise; fails for d = −1; links size and digits), with the 3n + d control bench e441. The ±1 cycle asymmetry is the classical approximation side of log₂3 (Steiner, Eliahou), and the "size–digit budget" is the stopping-time conjecture σ(n) = O(log n). Both are restatements. Live doors: rewriting with the d = −1 control (I74), sum-product cancellation. See paper/pointwise_plan.md.
- I76 (2026-12-29): **The finite-field lens on the inverse graph**, owned and corrected from old notes (old_notes_audit.md §C).
  - The inverse Collatz graph mod p: det A_p ≠ 0 iff ord_p(6) is odd (density 1/3 of primes); mixing in ≈ 1.2 log₂ p steps; |λ₂| ≈ 0.68, near the random-digraph value 1/√2.
  - The transfer to ℕ goes through cycles. A cycle word needs D | c_v, the same for both signs of d (the sign of d is the side of log₂3, a size condition). c_v equidistributes exactly mod every small prime of D (e448), but the sieve bounds stay at 10²⁴ while the truth is 0.
  - Barrier: W < |D|, so no sieve can reach "count = 0" (the parity-problem shape). VERIFIED + INFERENCE.
- I77 (2026-12-29): **Bridge lemma** (duality.md §1). A word is a cycle iff its 3-adic Syracuse residue m_v = c_v|D|⁻¹ mod 3^k equals the real number c_v/|D|. So the finite-field condition (D | c_v), Tao's 3-adic residue, and size are one condition (PROVED; 16.8M words). The small-m_v law is sign-sensitive (depleted on +1 shapes, enriched on −1), because by B2 it sees integer orbit segments: the −1 small residues are exactly the 3n − 1 cycle elements.
- I78 (2026-12-29) [CORRECTED, duality §6: thresholds KNOWN (Lagarias–Weiss, θ₁); "random throws" false in L²; "linear at μ = 2" withdrawn]: **The mean-letter axis** (duality.md §2). The finite-field lens and the 3-adic lens are the same variable: Syracuse residues of words of mean letter μ. There are three exact thresholds: log₂3 (drift), μ_c = 1.6418 (#words = #residues), and 2 (A₂ = 1, θ = ½). Cycles and divergence lie in the sparse regime μ ≤ log₂3 < μ_c, where residues are random-like throws (Q/Q_null = 1.05) and no equidistribution method can reach zero. Criticality matches at μ = 2 ⟺ θ = ½ (linear Q growth in both ensembles). INFERENCE for the picture, VERIFIED for the data.
- I79 (2026-12-29) [KNOWN: η is the Terras–Lagarias exponent; duality §6]: **One deficit at three primes** (duality.md §3). At the drift line, the words fill 2^{−ηL} of ℤ/2^L (Terras), 3^{−ηk} of ℤ/3^k (Tao's residues) and ≈ W/|D| of ℤ/D (cycle sieve), with the same η = 1 − H₂(1/log₂3) = 0.05004. The lenses are charts of one word set. What is missing in every chart is the archimedean sign, which appears as ±d (D-adic) or the digit tail 0̄/1̄ (2-adic). Target: a statement that uses two charts jointly.
- I80 (2026-12-29): **Prefix/suffix charts** (duality.md §4). r_v = x_v mod 2^L reads the prefix (Terras); m_v = x_v mod 3^k reads the suffix (Syracuse). Cycle ⟺ the charts coincide (PROVED). At every partial scale they are nearly independent (χ² decays; φ ≈ 0.02 from the shape constraint), so Furstenberg/Shmerkin–Wu transversality gives dim ≤ 0.90 > 0 and nothing. KILLS the naive two-chart statistic of I79.
- I81 (2026-12-29): **Cycle trace formula** (duality.md §5). N(L, k) = |D|⁻¹·[z^k] Tr((P0 + z·P1)^L) mod |D| (PROVED, elementary, likely folklore). The trivial eigenvalue is the heuristic C(L, k)/|D|. The nontrivial spectrum is random-like (rms 1.106 vs 1.108 for random permutations), so the trivial bound fails by ≈ 1.35^L. Negation conjugates the ±1 pairs, so the spectral lens is exactly sign-blind. KILL of "spectral sieve ⇒ no cycles"; the only sign-sensitive input is the Diophantine family |2^L − 3^k|.
- I82 (2026-12-29): **The tie singularity is coordinate-dependent** (duality.md §8, e454). Near μ = log₂3 the off-diagonal collision excess is 1.14 → 5.68 mod 3^k (k = 9..13), but 0.28–0.80 (a deficit) mod a prime p ≈ 3^k. The A₂ suffix-tie mechanism belongs to the 3-adic chart. Open: the source of the mod-p deficit (an archimedean leak?).
- I83 (2026-12-29): **The Collatz graph on ℤ/p^m** (duality.md §9). The layers are twisted Cayley graphs on the units (PROVED). The directed spectrum is the Brown measure of (u + v)/2: rms 0.554 = √(1 − ln 2), edge 1/√2 (VERIFIED, p ≤ 43, m ≤ 5). The undirected gap is ≈ 1/log₂q (Klawe: never expanders). The slow mode is height-localized on reductions of low-height rationals around the fixed points (−1, −1/2, −2/3, …), so the eigenvectors are sign-sensitive while the eigenvalues are not.
- I84 (2026-12-29): **The slow modes of the graph mod q are ℤ[1/6]** (duality.md §10).
  - The top expansion eigenspace is exactly 2-dimensional (the symmetry is unknown), height-localized, and q-independent on small rationals (principal cosines 0.993 / 0.980 between q = 1601 and 3203).
  - It concentrates on denominators 2^i·3^j (ρ 17.3 vs 2.3), i.e. on the invariant ring that contains the integers: the reduction of the solenoid ℝ × ℚ₂ × ℚ₃ dynamics.
  - The sign bias is mild (×1.2). CORRECTION to I83: "sits on negative rationals" was a basis artefact.
  - Residue coverage from 1 holds for both d = ±1 (e457), so it is not the separating property.
- I85 (2026-12-29) [CORRECTED, duality §13: gap ~1/(log q)^{1+}, H_eff fit withdrawn, doublet and mirror explained by ⟨2,3⟩ arithmetic, small-rational slow sets KNOWN-type (Cilleruelo–Fiz Pontiveros)]: **Mod-q slow modes = Dirichlet modes of a ℤ[1/6] ball** (duality.md §11, e459).
  - (1 − λ₁)·log₂H ≈ 0.59 for H = 16..512, which accounts for Klawe's 1/log q rate with an embedded ball of height ~√q.
  - The box and mod-q eigenspaces agree (cosines 0.998 / 0.991). The sign bias in the box decays from 1.45 to 1.08: a finite-size effect.
  - The exact mirror comes from a character with χ(2) = −1, χ(3) = 1 (45/54; 9 unexplained). The top-pair degeneracy is unexplained (low-height well plus rim copy).
  - Consequence: the finite-field lens reduces to the amenable ℤ[1/6] Collatz graph, which is sign-symmetric. Only the positive cone breaks the symmetry.
- I86 (2026-12-29): **Cone modes see only short loops** (duality.md §12, e460). The 3n − 1 cycle {5, 7, 10} is enriched 2.8 → 1.4 (decaying with H). The 11-cycle is invisible (fake control 1.2–1.9). This is the local trace-formula effect. Provisional KILL of the spectral cycle detection.
- I87 (2026-12-30): **The holomorphic lens** (holomorphic.md, e461). In the plain entire interpolation, multipliers are 3^k/2^L. So positive 3n + 1 cycles are attracting and positive 3n − 1 cycles repelling: a genuine sign asymmetry. But the Fatou cost (each attracting cycle captures a critical point) is paid by the critical point at distance ≈ 2f′(m)/(π²m) beside each cycle element (394/400 shadow for d = +1, 0/400 for d = −1). KILL as a cycle-counting lever. Prior art: Chamberland 1996, Letherman–Schleicher–Wood 1999.
- I88 (2026-12-30) [CORRECTED: KNOWN, subsumed by El Jaouhari Zenodo 24143728 Thm C and Mazur 2026]: **Atom floor ⇒ positive lower log-density of predecessors** (counting_rung.md P1, e463). Each generation's harmonic mass Σ_{Pred_n(R)} 1/y is ≥ 3^n P(Syrac_n ≡ R)/R. With El Jaouhari's floor and a trivial large-deviation cut, summing over disjoint generations gives Σ_{y ≤ x} 1/y ≥ c′ log x. DRAFT pending hostile review and prior-art check.
- I89 (2026-12-31) [e(Γ) KNOWN as the Lagarias–Weiss RRW prediction; data part stands]: **MF(μ), the fixed-total floor off center** (counting_rung.md).
  - El Jaouhari's Thm B covers only s = 2n ± δ√n. A floor at slope μ ∈ (μ_c, 2), even at a single small residue R, would give sharp high-stopping counts N_Γ(X) ≥ X^{e(Γ)−ε} up to the Lagarias–Weiss ratio 41.68. His certificate reaches Γ ≈ 7.66 with exponent 0.8968.
  - e466: at R = 5 the fixed-total atom is flat along rays (μ = 1.75: 0.20–0.23 for n = 80..125).
  - CONJ / DRAFT; prior-art check on Lagarias–Weiss 1992 and Wirsching pending.

- I90 (2026-12-31) [REDISCOVERY of gc_attack_A Lemma 1.1; consequence WITHDRAWN, GC_G evades it]: **Gated L² obstruction (Prop T).** Fixed-total/gated collision energy ≥ 3^j Σ_prefix w², growing like exp(c(μ)n) for every μ < 2 (slope ln A₂(q) at j = 0). So Tao-type L² head flattening (repair R-b) is impossible for every q < ½, even beyond the counting threshold θ₁. Off-center floors (MF(μ), sharp high-stopping counts) need L¹/L^{p<2} methods. PROVED (paper) + VERIFIED (e471/e472); review pending. counting_rung.md.

**I91 (2027-01-01, user request "isolate this object and teach it"): tangent pairs at −1 as a weighted Prouhet–Tarry–Escott problem at −1; a tower of thresholds (paper/tangent_pairs_course.md).**
- Binomial coordinate h = −(1+z). The resolved object b_ω ∈ ℤ₃[[z]] has self-similarity b = (−1)^a(1+z)^a(1+3b′), with no 1/k! (fixes I37's 3-adic caveat).
  - Its coding is injective mod 3ⁿ (PROVED, one line: (1+z)^a mod 3 has degree a). So the resolved energy is exactly Aⁿ.
  - Every overlap of μ_h comes from evaluation at z.
- Closed excursions of order k ⟺ (x+1)^{k+1} | D_{ww′}(x) over ℤ: a 3-adically weighted PTE system on running sums.
- PROVED (paper):
  - renewal lower bound for the order-k energy (A + G_k > 1 ⇒ growth);
  - G_k ↓ 0 if some G_{k₀} < ∞;
  - fewnomial bound ord ≤ 2L − 3.
- CONJ / Open: θ^{(k)} ↓ ½ with θ^{(1)} ≈ θ_c = 0.500242 (if the lower bound is sharp at k = 1); tower-of-shells conjecture (closing depth ≤ (k+1)s + C).
- Prior-art grep:
  - I37 (moment curve), I46 (Taylor filtration) and the wall.md synthesis have the order filtration.
  - New here: the PTE / exact-divisibility formulation, the injectivity of the resolved IFS, and the threshold tower with ½ as its limit.
- Kill test: enumerate G₁ at θ_c. It should equal 1 − A(θ_c) ≈ 6.45e−4 if closed excursions alone set θ_c. Enumeration in progress (now e483_tangent_excursions.py).
- 2027-01-01 update (e483): kill test passed within extrapolation: G₁(0.500242) partial sums 6.316e−4 at eps 1e−10, extrapolated 6.42–6.46e−4 vs 1 − A = 6.452e−4 (INFERENCE).
- 2027-01-01 update (e484): θ^{(2)} = ½ + 8.26e−12 (G₂(½) = 2.2033e−11, independently recomputed; limit INFERENCE). Lightest order-2 tangent pair (7,13,1,1)/(1,11,7,3).
- 2027-01-01 update (e485): θ^{(3)} = ½ + 1.41e−35 (core formula, C). log₁₀ gaps −3.62, −11.08, −34.85: exponent ×~3 per order (SPECULATION). k = 1 kill test sharpened to 6.452e−4 ± 1e−7 vs 6.4523e−4.

**I92 (2027-01-01): information cost of order-k contact: linear or exponential in k?**
- Lightest order-k tangent pair at θ = ½ costs 10.8, 35.2, 114.5 bits (k = 1, 2, 3), the letter total triples (7, 20, 62); θ^{(k)} − ½ ≈ (3/8)G_k tracks it.
- Rigorous lower bounds known here are linear: first-gap lemma |a₁ − b₁| ≥ 2·3^{⌈log₃(k+1)⌉} (PROVED, paper; LOG 2027-01-01) and a Littlewood-type multiplicity bound (SOURCED, to verify).
- Kill test: find an order-k tangent pair whose letter total grows polynomially in k (a weighted PTE construction), or prove a span lower bound ~c^k from the 3-adic structure (each digit level mod 3^n constrains the pair, cf. Lucas).
- θ^{(4)} itself is out of reach by enumeration (none ≥ 1e−82, ~5e13 nodes needed).
- 2027-01-01 update: pigeonhole gives M_q(k) = O(k³ q^{k+1} log q) (PROVED, paper), so the span is at most exponential with base q; exact M_q(1) = 2q+2 (PROVED), M_q(2) ≤ q²+3q+3 (PROVED family; equality for q ≤ 5). The ×3 law at q = 3 becomes ×q in base q (data q = 2..5). Lower bound Θ(q^k) is the open half; candidate route: carry cascade across levels (LOG 2027-01-01).

**I93 (2027-01-01): tangency is 3-adically cheap and globally expensive (local–global split of the span cost; Stepanov no-go for local methods)**
- Attempt: a Stepanov-style multiplicity argument for the span lower bound of I92 (auxiliary-polynomial / Frobenius multiplicity in characteristic p).
- Finding 1 (VERIFIED, e490): tangency at the closed point of Spec Z_3[[z]] (b_u ≡ b_v mod (3,z)^{k+1}) costs only span 7, 8, 20, 22 for k = 1..4, i.e. the first-gap lemma (6, 6, 18, 18) plus O(1): linear in k.
- Finding 2 (VERIFIED, e491): at fixed precision, b_u ≡ b_v mod (3^m, z^{k+1}) costs span 2m+4 for k = 2 (m = 2..7) and 19, 20, 22, 30, 32, 36, 38, 41, 46, 47, 49, 54 for k = 3 (m = 1..12): linear in m, well below M_3(3) = 63.
- Finding 3 (PROVED, symbolic identity): an infinite order-2 tangent pair exists, u = (1,4,2,2,2,…), v = (7,2,2,2,…), with b_u − b_v = −z³(1+z)(2+z)³/(2+6z+3z²) in Z_3[[z]] (the denominator is a 3-adic unit). Its partial sums diverge in R.
- INFERENCE: every argument that only uses congruences at bounded precision (in particular a char-p Stepanov/Frobenius argument) is capped by these linear local costs. The exponential span (8, 21, 63) is the price of making a 3-adically satisfied tangency close as a finite integer identity, i.e. of the archimedean place. A lower-bound proof must use sizes (carries of size ~S^j cancelled exactly by one final step), e.g. via a height or product-formula argument, not multiplicities mod p.
- Open: do infinite order-k pairs exist for every k (cycles in the normalized state graph of e488 with δ ≠ 0)? Does the G_k weight of near-closures (long 3-adically tangent runs) matter near θ^{(k)}? No fresh review yet.
- 2027-01-01 CORRECTION (fresh review, LOG same date): Findings 1 and 2 as worded ("linear in k", "linear in m") are withdrawn; the ladder saturates at M_3(k) (m* = 9, 15 for k = 2, 3). The inference shrinks to: a 3-adic method needs precision of the order of the span; the "archimedean" framing is withdrawn (a single large prime ℓ ≠ 3 sees exactness; large-ℓ Stepanov is not obstructed). Infinite tangent pairs exist for k = 1, 2, 3 (order-3 pair with tail letter 2, PROVED identity).

**I94 (2027-01-01): where the span cost lives: real relaxation vs integrality**
- In q at fixed k: M_q(2) ≈ 2.8 q^{1.5} (exact, q ≤ 13) vs real relaxation ≈ 2.2 q^{1.5}: integrality costs a constant factor. The ×q-per-order reading (I92) is withdrawn.
- In k at q = 3: real relaxation ≤ 7.5, 19.6, 39.6, 69.2, 109.8 (polynomial) vs integer 8, 21, 63, ≳ 130: the growth in k is carried by integrality.
- So an exponential lower bound for M_3(k) (still CONJ, with only three exact values) must combine size bounds with 3-adic carry integrality at every level. Candidate tools: a height/Liouville argument on the carry vector F ∈ Z^{k+1} (integral, |F_j| ≲ N^j, must be cancelled by a 2-parameter final step), or a large-prime ℓ ≫ 3^L Hasse-derivative argument where exactness is one congruence. Kill test: compute M_3(4) exactly (needs a span-bounded search to ~190), and R_3(k) for k ≤ 8 with a global method.

**I95 (2027-01-01): two places, two dominations; Chebyshev at the top, Mahler at the bottom** (paper/tangent_span_theory.md)
- ν annihilates degree ≤ k; top level dominates at ∞, bottom level at p. Theorem C (Chebyshev, ~3.24k² at q = 3) and Theorem F (first gap via Lucas) are the two single-place theorems; each place only resolves polynomially in k.
- Splitting Lemma couples the places at a cut (product formula for the carry G_r(P)). Open: iterate it with Lucas digit polynomials to get M(k) ≥ p·M(k − O(1)) (CONJ E). Kill test: a family of global pairs with polynomial span.

**I96 (2027-01-01): E1 via its number field** (paper/e1_theory.md). Carries at E1 live in O_K[1/3], K = ℚ(√−11), with three places 𝔭 (survival), 𝔭̄ (bounded by the gap), ∞ (drift b/2 − 1, neutral at θ = ½). Lower side of θ_c(E1): finite Perron roots on V_{D,R} (finite by Lemma 2.4). Upper side: carry-residue equidistribution for the open part (CONJ E1-a). Q_n = Feynman–Kac functional of F mod 3 with the weight table of Lemma 2.2.

**I97 (2027-01-01): E1 as a complex numeration base** (e1_theory.md §6). β = 3/E1 is a uniformizer of ℤ₃ and a CNS base of O_K; the prefix sums at E1 are base-β expansions with unit "digits". The same series converges in ℂ iff θ > ½ (complex shadow, atomless law); carries escape at ∞ away from exact merges. Garsia is exactly critical. Upper half of the E1 gap = lattice-residue equidistribution (CONJ E1-b); possible tiling route (SPECULATION).

**I98 (2027-01-01): merges as lattice-path identities; formal g ↔ 3/g self-duality** (CORRECTION after review: c_{L,E}(g) = c_{E+1,L−1}(3/g) for all g; symmetric only when 3/g is conjugate to g, e.g. E1; false at −1) (e1_theory.md §9.2–9.3). For any g, an exact merge is an equality of weighted vertex sums Σ x^N y^Z of two monotone lattice paths at (x, y) = (3/g, 1/g). At quadratic g with σ(g) = 3/g, reflection of paths (conjugate composition + reversal) is the Galois conjugation on words: c_{L,E} = c_{E+1,L−1}. Certified Q_n(E1) → ∞ on [½, 0.5621] (e496, renewal certificate, exact).

**I99 (2027-01-02): small-conjugate no-merge radius** (e1_theory §10). Exact merges at algebraic g need every conjugate s to satisfy |s| ≥ 3/5 and s ∉ (0, 3/4) (domination from the end of the word); 3/4 is sharp on the positive axis, and a −3/4 family shows no radius above 3/4. Consequence: on the norm-3 family only E1 and b = −2 carry renewal mass. CONJ 10.3: radius exactly 3/4.

**I100 (2027-01-02): the collision locus Z and its 3/s duality** (paper/drafts_collision_locus.md, e508). Z = roots of all normalized difference polynomials of equal-(L, T) word pairs. Exact symmetry s ↦ 3/s via path reflection (PROVED paper), so Z lies in the closed annulus 3/4 ≤ |s| ≤ 4, with both radii sharp (inner radius computer-assisted, Theorem 10.7). The radius is reached only along the real axis; off-axis roots have |s| ≳ 0.86 (CONJ). The closure is plausibly connected (INFERENCE). Negative lesson, reviewed: since dual points have different θ_c, no duality-invariant feature of Z predicts θ_c; the (L, E)-graded merge table is the right object.

**I101 (2027-01-02): irreducible merged pairs (bifix code) as the mirror-symmetric renewal object** (paper/drafts_mirror_renewal.md, e537). Merged path pairs form the equalizer of two homomorphisms into ℤ² ⋉ ℚ(g), hence a free monoid on a bifix code B = {RR, UU} ∪ B₀. This gives K = 1/(1−x−y−B₀) and F = x/(1−y−B₀). The mirror is an anti-automorphism sending B_g to B_{3/g}, so B₀ is symmetric at 3-reciprocal points (PROVED paper, reviewed). First-return asymmetry = concatenation (R) vs gluing (U). The certificate X + Y + B₀^W > 1 dominates e496: E1 (½, 0.56294], b = −2 (½, 0.51458] (computer-assisted, exact). Open: is the fixed point of the truncations the true θ_c (cf. CONJ E1-a)?

**I102 (2027-01-02): minimum cycle mean of the interior merge graph** (drafts_E1a_B0.md review). Merged path pairs at E1 are walks on states (δ, F), δ' = δ + a − b, F' = (g^b F + g^{−δ'} − 1)/3, from (0,0) back to (0,0). The support (which contents (a, b) occur among irreducibles) is governed by the min/max cycle mean of the interior graph (reachable and co-reachable, (0,0) removed). Known: cycles of mean letter 3/2 and 3; cycles of mean 4/3 exist, so the guessed cone a+1 ≤ 2b is false (explicit (20,10) irreducible); a pumpable slope-1/3 family exists. Pure (1,1) loops need δ ≡ 0 mod 4 (N(3−g) = 15); none found. Open: the exact extreme slopes, and whether the state graph is finite on the relevant region (that would make B₀ rational along rays and θ_B computable).

**I103 (2027-01-02): symmetries of collision tables beyond the Galois action** (e543; user prompt "roots are indicator of symmetries"). At E1 the mirror symmetry of the merge table comes from a root fact (3/E1 = conjugate). But R5 (x³+4x²+3x+3) and shell-2 (x³+4x²+3x+9) have transposed graded merge tables for all T ≤ 21 (3.0M merges, 0 violations; VERIFIED), although their cubic fields differ (discriminants −3·109 vs −3⁴·31, no field isomorphism) and they are not 3/s-images. The transposition is realized by the path complement = word reversal ∘ mirror; word reversal acts on difference polynomials as (x, t = 3) ↦ (1/x, 1/t), i.e. it inverts the base. Conjecture-level reading: the right space for "roots ↔ symmetries" is the two-variable collision variety {D_{u,v}(x, t) = 0} with t = 3 a coordinate, not the one-variable roots. Open: find the identity behind R5 ↔ shell-2 (note shell-2 = R5 + 6), and classify all pairs of points with transposed or equal tables.

**I104 (2027-01-02): letter scaling and the direction-dependent no-merge radius** (drafts_imaginary_radius). W_{mu}(x) = W_u(x^m) maps merge roots σ to σ^{1/m}·(m-th roots of unity). Consequences: the extremal configurations of the imaginary axis are doubled negative-axis extremals, radius √3/2 there (sharp); upper bounds (3/4)^{1/m} at angles πj/m. Open: the true radius function r(φ) (data min 0.863 near arg 2.15), and whether scaling explains all near-extremal roots.

**I105 (2027-01-02, DEAD as arithmetic): Weil factors / elliptic curves over F_3.** E1 = x² + x + 3 and x² − 2x + 3 are Frobenius polynomials of ordinary elliptic curves over F_3 (traces −1, 2), g = unit root, mirror = Verschiebung. Control e548 (3 → 5): the Weil factors are q-uniform two-variable identities (x² + x + q appears in the same 30 pairs at q = 3 and 5), i.e. mirror-invariant curves with non-real roots. No F_3 signal. Residual: the q = 3 excess from families Weil only for q < 4.

**I106 (2027-01-02): rationality of B₀ ("is there a Frobenius?").** The merge language is not regular, but is the counting series B₀(x, y) rational / algebraic / D-finite? At g = −1 it is algebraic of degree 2. e551: at E1, no rational or algebraic (deg ≤ 4) relation of small size (exact mod-p exclusion). Open: large relations, D-finiteness, one-variable slices with longer tables.

**I107 (2027-01-02, SPECULATION): the horocyclic product.** Merges are relations in the affine semigroup ⟨z ↦ z/g, z ↦ (1+3z)/g⟩; at E1 its natural space is hyperbolic space × two 3-adic trees (3 splits in ℚ(√−11)), cut to height zero by the product formula. θ = ½ is zero archimedean drift. Test: does a drift/entropy balance predict θ_c(E1) = 0.564 (and D2, R1b)? **Kill test (same day): the drift/entropy balance reproduces θ_B exactly (restatement of E1-a); no new number.**

**I108 (2027-01-02): splicing.** W_{uu′} = x^{T′}W_u + 3^L W_{u′}: a long common middle makes the 3^L term dominate at the 3-adic place (Hensel keeps a chosen 3-adic root of the front pair) and at the complex place inside |x| < 1 (Rouché keeps a chosen complex root of the back pair). So 3-adic and archimedean root constraints can be decoupled and met by one word pair, up to irreducibility. **CORRECTION (writer's check, same day):** the 3^L term dominates only at the complex place; at the 3-adic place 3^L is small, so the FRONT term x^{T′}W_u dominates and Hensel keeps its root. Also the reach is probably |s₀| < 3, not |s₀| < 1 (the terms differ by (x/3)^k for a middle 1^k; under review). First use: admissible sharpness of √3/2 (drafts_imaginary_radius §6). Likely reusable for admissible versions of every sharpness result (real axis 3/4, π/3 ray).
