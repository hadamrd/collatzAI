# One abstract picture of the programme (2026-12-22)

Purpose: say in one language what all the pieces are about. This is a dictionary, not a result: the 2026-12-21 deep dive
already warned that "sheaf" can be a pure restatement. §5 lists what the language does and does not buy.
Nothing here bears on the truth of the Collatz conjecture.

## 1. The object: one measure that varies over a space
- Base space G = {g ∈ ℤ₃ : g ≡ 2 mod 3}, a tree of cosets. Over each g sits the measure μ_g, the unique solution of
  Y = g^{−a}(1 + 3Y′).
- Resolution n: we only see Y mod 3^n. Q_n(g) is the normalized number of pairs of histories that level n cannot tell apart.
- So there are two directions: where we stand (g) and how finely we look (n). A tile is a coset of g together with a layer of n.

## 2. The threshold is an information balance
- One step uses one 3-adic digit (log 3) and brings in one random letter, of collision entropy log((1+θ)/(1−θ)).
- The two balance exactly at θ = ½. This is A₂ = 3(1−θ)/(1+θ) < 1 ⟺ θ > ½ (known).
- Above ½ there is enough randomness to fill the space. The remaining question is whether arithmetic coincidences waste it.

## 3. "True" depends on the topos
Take the sentence S(g): "there is M with Q_n(g) ≤ M for all n".
- **Sheaves on the space G.** The truth value of S is the largest open set on which Q is locally uniformly bounded
  (Kripke–Joyal). It misses g = −1 (barrier, PROVED) and, for ½ < θ ≤ 0.511, the overlap root E1 (LEAN).
  If the unbounded set is dense, the truth value is empty.
- **Sheaves on the Haar measure algebra of G.** Null sets vanish and there is one generic parameter **g**. The truth value of S
  is the class of {g : sup_n Q_n(g) < ∞}. So **Lemma D ⟺ S(g) is true for the generic g** (PROVED, a standard unwinding).
- Reading: Lemma D is one sentence about one random point. Methods that need uniformity in g work in the first topos,
  where the sentence is false. Averaging methods (Theorem A, A_r) work in the second.

## 4. Local to global
- Each shell s = v₃(g+1) is compact. If every point of it lies in a coset that closes, finitely many cosets suffice.
- The shells accumulate at −1, where g² = 1: the letters collapse to their parity, so histories merge. The cover of all of
  G∖{−1} is therefore infinite, and that is the global difficulty for this method.
- Blow-up: replace the point −1 by its directions. The nearby measures are, to first order (levels N ≤ 2s), projections of one
  measure ν (e355). This is the germ of the family at −1.
- CONJ M (I38) says that going deeper towards −1 never makes the closing statistic worse. Then finitely many shells control
  the germ, and the infinite cover becomes a finite check.

## 5. What the language buys
- It buys a sorting rule: ask of each method which topos it lives in, and drop the uniform ones.
- It isolates two inputs, both open: CONJ M near −1, and a certificate for the base shells.
- It does not bound any collision sum. Near-tied pairs (W_D) are the content, and no change of language removes them.
- Test of usefulness: M is proved or refuted from ν. If M fails, this picture gives no route.

## 6. Working in the sheaf world (session of 2026-12-22, director's request: "stay in sheaves and topoi")

### 6.1 The specialization at −1 is a constant object (PROVED paper; VERIFIED; fresh agent HOLDS)
- Picture: the punctured neighbourhood of −1 is the disjoint union of the annuli (shells) s = v₃(g+1), and each
  annulus is a copy of the unit circle ℤ₃^× via g = −1 + 3^s u. A level-N quantity is a locally constant function on G.
- **Law (e361).** For 1 ≤ j ≤ s: Q_{s+j}(−1 + 3^s u) = (3π)^s·R_j(u), with π = Σ_{a≡a′ mod 2} p_a p_a′
  (= (1+θ²)/(1+θ)²), R_j(u) = 3^j·P[T ≡ uZ mod 3^j]. Here T = A − A′ is a difference of two independent barrier
  variables A = Y_{−1}, and Z = Σ_{i<j} 3^i ε_i (S_{i+1} − S′_{i+1}) comes from j letter pairs conditioned on equal parity.
  - Proof: Y ≡ A + tB mod 3^{2s} (e355). A ≡ A′ mod 3^s iff the first s parities agree (parity law, BetJet); this costs π^s
    and leaves an independent fresh tail (T, symmetric) and the matched prefix (Z).
  - Check: max error 1.2e−14 (θ = 0.5, 0.51, 0.6; j ≤ 4; every u mod 3^j; s = j, j+1, j+2). Wrong variants fail: s = j−1 by
    ≥ 1.75 %, unconditioned Z by ≥ 9.9 %. The fresh agent's own code also covered θ = 0.7 and a non-geometric letter law
    (error 3e−15).
  - In sheaf words: the restriction of the level-(s+j) family to the annulus s is the pull-back of one function R_j on the
    circle, twisted by the scalar (3π)^s. The scaling t ↦ 3t carries the annulus s to s+1 and acts on this part with
    eigenvalue 3π (the barrier rate). R_∞ = lim_j R_j (nondecreasing) is the nearby fiber.
  - The window j ≤ s is sharp: in the next window (2s < N ≤ 3s) the renormalized family is not constant in s
    (Q_{2s+1}/Q_{2s} at u = 1: 1.203, 1.162, 1.143 for s = 2, 3, 4; θ = ½; VERIFIED). So the clean specialization is the
    first graded piece of the jet filtration only.
- **Averaged form (PROVED paper; VERIFIED to 2.4e−14).** Let r_b = 3^b·P((A,B) ≡ (A′,B′) mod 3^b) be the energy ratio of
  ν = law(A, B) (e357). Then E_{u unit} R_j(u) = (3/2)(1−π)·Σ_{b<j} (r_b − r_{b+1}/(3π)) + r_j.
  - So E_u R_∞ < ∞ iff Σ_b r_b < ∞ (for π < 1). With e358 this holds for θ > 0.51365 and fails for θ ≤ ½. The thresholds
    are e358's; nothing new about ½.
  - Update (2026-12-22, from the parallel session's −1 pair chain to n = 300–400, LOG CORRECTION to e357/e358): ν's energy
    ratio settles above 1 on (½, θ_c], θ_c = 0.500242 (1.000111 at θ = 0.5002). Through the identity above, E_u R_∞ = ∞
    there as well (each r_b has a positive coefficient). So the averaged nearby fiber is finite exactly for θ > θ_c
    (VERIFIED by that chain, not proved), the same 0.500242 as the §5b renewal threshold of the −1 coset.
  - Consequence: the shell mean at level 2s is exact, E_{shell s} Q_{2s} = (3π)^s·E_u R_s (e355 printed these numbers;
    the closed form is new).
- **What it does not give (fresh-agent review).** Inside the window, Q on shell s is of order (3π)^s, which is large.
  "R_∞ < ∞ a.e." is a statement about the renormalized limit along g → −1. It bounds no Q_n(g) and gives nothing toward
  Lemma D or D′. The law itself is a short corollary of e355 and the parity law.
- Side remark: Q itself is exactly s-independent after the twist. So any decay or parity-of-s dependence of the e348
  closing statistic f near −1 comes from f's definition (off-diagonal, derivative charge), not from Q.

### 6.2 Truth value in the spatial topos, and a second threshold (PROVED pieces; INFERENCE)
- PROVED (elementary): Q_N is locally constant and Q_∞ = sup_N Q_N is lower semicontinuous. So {Q_∞ > M} is open, and by
  Baire the following are equivalent: (i) the spatial truth value of "Q is bounded" is empty; (ii) every coset contains g
  with arbitrarily large Q; (iii) B = {Q_∞ = ∞} is dense; (iv) B is a dense G_δ (comeagre).
- θ < ½: Q_N(g) ≥ A₂^N for every g (diagonal term), so B = G (PROVED). θ > ½: every coset that contains −1, or an overlap
  root ρ with θ_c(ρ) > θ, lies outside the truth value (known: −1 for all θ; every root has θ_c > ½, e291).
- Data (VERIFIED, depth ≤ 12, e267 tables):
  - At θ = 0.6, the max of Q_k over each coset mod 81 (excluding −1) grows more and more slowly: its increments shrink
    geometrically (coset 65: +0.110, 0.102, 0.093, 0.085), consistent with saturation. The −1 coset grows by 3π = 1.594
    per level.
  - At θ = 0.51 and 0.5 the max away from −1 still grows by 13–15 % per level at k = 12.
  - Root catalogue (e291, certified lower bounds θ_c^(4) ≤ 0.52): the share of depth-m cosets containing a root with
    θ_c^(4) > 0.51 is 0.5, 0.125, 0.038, 0.013, 0.004 for m = 2…6.
- INFERENCE: for fixed θ > ½ the bad roots thin out with depth, so the spatial truth value could be a non-empty open set
  for θ well above ½, while Lemma D (the measure-topos statement) is expected for every θ > ½. That defines a
  topological threshold θ_top(C) ≥ sup_{ρ∈C} θ_c(ρ) per coset C. It is not computed; depth 12 cannot separate saturation
  from slow growth, and the catalogue's θ_c are weak lower bounds (E1: 0.52 certified against 0.564 numerical).
- Runs at θ = 0.75 and 0.9 (e267, K = 12) are under way to see whether the coset maxima settle faster.

### 6.3 The pole at −1 and the bad directions of the nearby fiber (e370–e372; 2026-12-22)
- **Lower bound (PROVED, parity law).** On the shell v₃(g+1) = s, Q_s(g) = (3π)^s exactly. Hence
  Q_∞(g) ≥ |g+1|_3^{−α}, α = log₃(3π) ∈ (0.37, 0.47) for θ ∈ [½, 1). Since α < 1, this pole is integrable.
- **Splitting (PROVED, Cauchy–Schwarz on the fresh tails):** Q_N(g) ≤ (3π)^s·Q_{N−s}(g) for v₃(g+1) ≥ s. The pole factor
  splits off exactly, but the remainder is bounded by Q at the same g, so this gives no uniformity.
- **CONJ Pole_θ (stated, then put in doubt):** W(g) := Q_∞(g)·(3π)^{−v₃(g+1)} is bounded.
  - Depth-12 tables (e267, all g mod 3^12) support it at first sight. The shell max of Q_12/(3π)^s is 1.83 (θ = 0.6,
    shells 2–5), 1.105–1.115 (θ = 0.75, shells 1–7) and 1.008 (θ = 0.9, all shells); the means are 1.58, 1.087 and 1.008.
  - It fails at θ ≤ 0.511 (E1 ∈ B, LEAN).
- **The nearby fiber has bad directions (VERIFIED, e371/e372, j ≤ 8; independent check pending).** W(−1 + 3^s u) ≥ R_s(u)
  (PROVED: window law plus monotonicity), so the sup of R_j over directions decides Pole_θ near −1.
  - θ = 0.6: R_j(4), j = 5…8 = 1.6594, 1.7722, 1.8855, 2.0005. The increments do not decay (0.114, 0.113, 0.113, 0.115).
    Control directions (u = 7, random) have increments shrinking by ×0.70–0.77 per level.
  - θ = 0.75 and 0.9: the increments for u = ±2, ±4 shrink with ratios rising towards 1 (θ = 0.75, u = 4: 0.875, 0.92,
    0.94). Random directions: ratio ≈ 0.5, or increments already 0. Undecided at this depth.
  - Scan of all units mod 3^7 at θ = 0.75: the slow directions are small 3-adic rationals, u = ±4, ±2, ±5, ±1 and −1/2
    (= 1093 mod 3^7), with increment ratios 0.86–0.92 against a median of 0.46.
- Reading (INFERENCE):
  - At θ = 0.6, Pole_θ is very likely false as stated. Along rational rays g = −1 + 3^s u the regular part grows at least
    linearly in s, i.e. Q_∞ ≳ |g+1|^{−α}·log(1/|g+1|) there.
  - In sheaf words: the nearby fiber is again a problem of the original type. Almost every direction is fine
    (E_u R_∞ < ∞, §6.1), while a sparse set of special (rational) directions is not, just as overlap roots and −1 are
    upstairs. Specialization at −1 maps the pair (measure truth value, spatial truth value) to the same pair one level
    down. The log factor is the shape that a unipotent Jordan block of the scaling operator would produce (analogy only).
  - None of this touches local boundedness of Q_∞ on G∖{−1}: the growth is along sequences tending to −1.
  - Mechanism candidate (unproved): in the self-affine recursion for the event T ≡ uZ, one coefficient performs a
    mean-zero random walk (the matched letter differences). The carried constants stay bounded only for small rational u.

### 6.4 Rational directions to depth 40 (e373; 2026-12-22)
- Method (exact in expectation): for u = p/q, the event q(A₁−A₂) ≡ pZ mod 3^j unrolls into an integer Markov chain
  (signs, b, k) with b′ = e(b + cd), k′ = (a₁′ + a₂′ + b′ + k)/3, which must pass a mod-3 test at each step (PROVED,
  unrolling). Sampling each step conditioned on passing, with weight 3·P(pass | state), gives an unbiased estimator
  of R_j(u). Check: it agrees with the exact R_j (e372) within one standard error for j ≤ 8.
- Results (10⁵ paths; R_8 → R_40):
  - θ = 0.6: u = 4: 2.001 → 9.307 (≈ ×1.045 per level, exponential). u = 1, 2, 5, −1/2: 1.66–1.73 → 3.22–4.38,
    accelerating. u = 7, 10: ≈ linear, +0.008 to +0.014 per level.
  - θ = 0.75: u = 4: 1.127 → 1.277 (linear, +0.0043 per level, steady). u = 1, 2, 5, −1/2: +0.0012 to +0.002 per level.
    u = 7: flat within noise. u = 10: +0.0002 per level.
  - θ = 0.9: u = 4: +2e−5 per level (6.4e−4 over 32 levels, 9 standard errors); u = 2 similar; u = 1, 5, −1/2 at most
    1e−5 per level; u = 7, 10 flat.
- Upstairs control (e267 tables, depth 12): small integers g = 2, 5, −4, −7, 8, 11, 14, −10 and g = 1/2 are not bad.
  Their increments are around or below the median over all g (θ = 0.75: 2e−6 to 5e−5 against a median of 1.9e−5).
  So the rational directions belong to the fiber (the limit s → ∞ along −1 + 3^s u), not to the rational points.
- Consequences:
  - Pole_θ is false at θ = 0.6 (INFERENCE from VERIFIED data to j = 40). Along u = 4,
    Q_∞(−1 + 4·3^s) ≥ (3π)^s R_s(4) ≈ (3π·1.045)^s, a strictly stronger pole in that direction.
  - At 0.75 and 0.9 the growth along rational rays looks linear, a log factor (INFERENCE; slow, not proved).
  - Each rational direction seems to carry its own critical θ_c(u) (u = 7: between 0.6 and 0.75; u = 4: above 0.9 if the
    θ = 0.9 trend is real). This is the fiber analogue of θ_c(ρ) for overlap roots. If small-height rationals are the
    only bad directions at fixed θ, the fiber's bad set at that θ is sparse, as upstairs.
  - None of this puts any g ≠ −1 into B. The spatial truth value upstairs is unaffected; what fails is the uniform shape
    of the pole.
- Bracketing (e373, 10⁵ paths, j ≤ 40). Increments of R_j(4) per 8 levels: θ = 0.64: 0.46, 0.52, 0.61, 0.73
  (exponential); θ = 0.68: 0.197, 0.200, 0.209, 0.224; θ = 0.72: 0.084, 0.078, 0.077, 0.076; θ = 0.75: ≈ 0.035 (flat).
  For u = 7: θ = 0.64: 0.041, 0.024, 0.016, 0.014 (decelerating); θ = 0.68: ≈ 0.005 per 8; θ = 0.72: at the noise level.
  Reading: an exponential regime below θ_e(u) (θ_e(4) ≈ 0.70; θ_e(7) < 0.64), then a slow regime that j ≤ 40 cannot
  classify as linear or convergent. Candidate mechanism for the slow regime (INFERENCE): for rational u the collision
  event is a divisibility event for integer sums whose digits grow (random-walk coefficients). This is archimedean
  structure entering the 3-adic fiber, as in the adelic picture (I34).
