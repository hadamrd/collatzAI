# Audit of two old notes (from an earlier, pre-repo conversation), 2026-12-29

The user recalled them. Both were written outside this repo. Code: e444, e445 (the copies keep the original sympy imports; the audit run used exact Bareiss and Jacobi substitutes).

## A. "Theorem XI: the real inverse determinant"

Graph on ℤ/n with gcd(n, 6) = 1: edges i → 2i always, and i → (i − 1)/3 when i ≡ 1 (mod 3). The claim is det A_n = (2/n)·Π_{cycles γ of U} (1 − (−1)^{|γ|}), with U(x) = (x − 1)/6 on the "valid" residues.

- **VERIFIED.** Exact integer determinants agree with the formula for every n ≤ 300 with gcd(n, 6) = 1. The singular cases are n = 49, 119, 259.
- **PROVED (paper, elementary).** Write A = P + B, with P the permutation x ↦ 2x. Then det A = det P · det(I + P⁻¹B).
  - det P = (2/n) by Zolotarev–Frobenius.
  - P⁻¹B is the partial injection U. For a partial injection N, det(I + N) = Π_cycles (1 − (−1)^L), and paths contribute 1.
  - So the theorem is correct, and it is linear algebra.
- **Caveat that kills the arithmetic reading.** "i ≡ 1 (mod 3)" is not a condition on ℤ/n. It depends on the representative chosen in {0, …, n−1}. With representatives in (−n/2, n/2] instead, the determinant changes for 11 of the n < 120 coprime to 6 (wrong-variant control). So "resonance holes where information is destroyed" is a property of the coordinate choice, not of Collatz.
- **Why the singular n are multiples of 7.** 6 ≡ −1 (mod 7), so mod 7 the map U(x) = 1 − x is an involution, and 2-cycles (even) appear easily. Which multiples of 7 actually go singular is decided by the representative condition.

## B. "Exact spectrum of the modular Collatz transfer operator" (m = 2^r·3^s, weights ½ and ⅓)

- **The numbers are right.** ρ = 5/6 and |λ₂| = ½ for every m tested (r ≤ 5, s ≤ 2).
- **The proof is wrong for r ≥ 2.** Lemma 3.2 claims m/2 = 2^{r−1}3^s is odd, which holds only for r = 1. For r ≥ 2 the two halving preimages have the same parity, and the operator does not preserve parity-constant vectors (checked). The 5 : 2 Perron vector is the r = 1 case only. For m = 12 it is (1, 2/5, 2/5, 4/25) by i mod 4.
- **Correct proof (PROVED, elementary; VERIFIED).**
  - L_m preserves the functions of i mod 2^r. The halving preimages mod 2^r are the two lifts of y/2 mod 2^{r−1}, and 3y + 1 mod 2^r depends only on y mod 2^r. The Perron vector depends only on i mod 2^r (checked for m = 24, 48, 72, 96).
  - On ℤ/2^r every column of the lumped operator sums to w_e + w_o, since x is hit once by halving and once by y ↦ 3y + 1 (3 is invertible mod 2^r). So 𝟙 is a positive left eigenvector, ρ = w_e + w_o = 5/6, and the positive Perron vector lifts back to L_m.
  - Control: weights (1, 1) give ρ = 2 and weights (0.3, 0.6) give ρ = 0.9 at m = 24.
- **Reading.** "Spectral universality" means the spectral radius equals the sum of the weights, and the 3^s factor never enters. The operator carries no Collatz information. The branch "x = 3y + 1" is also the forward map, not an inverse, and the mod-3 constraint is not enforced (the note concedes this in §7.3).

## What is worth keeping (INFERENCE)

- **Both notes fail for one reason: modulo 2^r·3^s the two primes decouple.** 3 is a unit mod 2^r and 2 is a unit mod 3^s, so a modular operator sees each prime alone and returns trivial data. The interaction lives only where one prime's dynamics is read in the other prime's digits. That is exactly what Q_n does: the 3-adic law of the 2-adic word. A finite model that keeps the coupling has to be built that way, not by reducing mod 2^r·3^s.
- **The determinant idea, done right, is the cycle side.** A determinant or zeta function that detects periodic points is meaningful mod D = 2^L − 3^k, where integer cycles of shape (L, k) are exactly the solutions of n·D = c_v (cycles_stepanov.md §1). The Z-track (collatz_zeta.md) is the place for it.

## C. The old ideas, corrected and owned (e447, 2026-12-29)

**C1. Full inverse Collatz matrix mod n (PROVED, elementary; VERIFIED n ≤ 160).**
- Setup: gcd(n, 6) = 1, and A_n has edges i → 2i and i → (i − 1)/3 for every i. 3 is a unit, so no representative condition is needed and both edges are permutations.
- **The formula.**
  - det A_n = (2/n)·Π_{cycles of U} (1 − (−1)^{len}), with U(x) = (x − 1)/6 affine.
  - For 5 ∤ n, U is conjugate to x ↦ x/6 (fixed point −1/5). Hence
    det A_n = (2/n)·Π_{d | n} (1 − (−1)^{ord_d 6})^{φ(d)/ord_d 6}.
- **Corollary.** For gcd(n, 30) = 1, A_n is singular iff ord_n(6) is even, because ord_d(6) divides ord_n(6) for d | n. Otherwise det A_n = ±2^{#orbits}.
- Checks: 0 mismatches for the cycle formula, the order formula and the corollary. The wrong variants "iff ord_n(2) even" and "iff ord_n(3) even" each disagree on 14 values of n.
- **Density.** The fraction of primes with ord_p(6) odd is 0.3312, 0.3333, 0.3333 at 10⁴, 10⁵, 10⁶. Control: ord_p(2) odd gives 0.2923 at 10⁶, against Hasse's 7/24 = 0.2917.
  - The value 1/3 is the generic Hasse-type density (SOURCED from memory, not re-checked).
  - **So A_p is invertible for only a third of primes.** The old note's "information is preserved for most primes" came from the representative artefact.

**C2. The inverse Collatz random walk mod p mixes in about 1.2·log₂ p steps (VERIFIED).**
- The walk: X → 2X or X → (X − 1)/3, probability ½ each. t_mix is TV < ¼, worst over 12 starts.
- **Generic primes.** For 26 primes between 11 and 29819, t_mix/log₂ p = 1.15–1.23, flat. The entropy floor is log₂ p, since there is one bit per step.
- **Mersenne primes.** These are the slow case for x → 2x + b (Chung–Diaconis–Graham, from memory). Here they mix just as fast: 8191, 131071 and 524287 give 1.15, 1.18, 1.16. The ×3 branch rescues them.
- **Controls.**
  - Without the shift (X → X/3) the walk never mixes, since 0 is fixed and the walk lives on multiplicative cosets. So the "+1" is what scrambles.
  - The d = −1 twin X → (X + 1)/3 is conjugate by X → −X, and it gives identical t_mix up to the choice of starts.
- **Prior art (SOURCED from memory, to be checked before any claim).**
  - Random affine walks X_{n+1} = a_n X_n + b_n mod p: Hildebrand (1990s).
  - Cut-off for ax + b walks: Breuillard–Varjú.
  - An O(log p) bound for this walk may well be known or easy. Not claimed as new.
- **What it means (INFERENCE).**
  - The backward Collatz tree has positive entropy, one bit per level, so pointwise statements are possible there. That is why Krasikov–Lagarias can prove lower bounds on predecessor counts for *every* n.
  - The forward orbit is a single path, so it has zero entropy, and the "+1" mixing has to come from the arithmetic alone.
  - This is the forward/backward asymmetry in one line. The natural next object is equidistribution mod p of the true (constrained) depth-k predecessor set of a fixed n. There the branch (m·2^a − 1)/3 is allowed only for m ≢ 0 mod 3, with a in a parity class fixed by m mod 3. It is a joint chain on ℤ/9 × ℤ/p.

**C3. Spectrum of the inverse Collatz walk mod p (VERIFIED, dense eigvals, 16 primes 7–1499).**
- **Second eigenvalue.** M = (P₂ + Q)/2 with Q: x ↦ (x − 1)/3. Then |λ₂(M)| = 0.66–0.72, with no trend in p: 0.6769 at 1499, 0.6957 at 1009, 0.6732 at 127.
  - That is the size of the optimal bound for random 2-regular digraphs, 1/√2 = 0.7071 (SOURCED from memory: random-permutation digraph results, Coste / Bordenave). So spectrally the graph looks like a random digraph.
- **Second singular value.** σ₂ = 1 always. M is non-normal: f with f(2x) = f((x − 1)/3) is not contracted in one step. So only the eigenvalues and the multi-step mixing (C2) carry the gap.
- **Control.** Without the shift, |λ₂| = 1 (no mixing).
- **Status and caveats.** A uniform gap is a CONJ from these data. The group ⟨x ↦ 2x, x ↦ (x − 1)/3⟩ is solvable. Lubotzky–Weiss rules out expander *Cayley* graphs of quotients of an amenable group, but these are *Schreier* graphs on 𝔽_p, where I do not remember the status. To check in the literature before any claim.
- **What spectral theory and sieves can and cannot buy here (INFERENCE).**
  - Over 𝔽_p, genuinely strong tools apply: Weil bounds, Bourgain's sum-product, Bourgain–Gamburd. That is what the old note sensed.
  - But mod p the map cannot see the sign of d (x ↦ −x conjugates 3n + 1 to 3n − 1), and it cannot see the size of n. So any sieve built from the 𝔽_p graphs gives distributional statements: residues of predecessor trees and of orbits. It fails filters 2 and 3 of pointwise_plan.md and lands back in "almost all".

**C4. What transfers from 𝔽_p to all of ℕ: the cycle sieve (e448). VERIFIED + INFERENCE**
- **One divisibility for both signs (PROVED, classical).** A word v (length L, k odd steps, first step odd) gives an integer cycle of T_d iff D = 2^L − 3^k divides c_v. It is a cycle of 3n + 1 if D > 0 and of 3n − 1 if D < 0, with n = d·c_v/D.
  - Exact check for L ≤ 16: the divisibility finds exactly the known cycles. For d = +1 that is {1}; for d = −1 it is 1, 5, 7, 17, 25, 37, 41, 55, 61, 91, the odd points of the cycles {1}, {5, 7}, {17, …}. All are verified periodic.
  - So on the cycle side the ±1 filter is the *archimedean* side of log₂3 that the shape lies on, i.e. a size condition.
- **Equidistribution is exact (VERIFIED).** c_v mod p is the endpoint of the mod-p inverse graph walk along the word.
  - For every shape near the line with L = 20..100 (both sides) and every prime p | D up to 2·10⁵, the count N₀(p) = #{v : p | c_v} satisfies N₀·p/W = 1.0000 once L ≳ 48, where W = C(L−1, k−1). It deviates only when p is comparable to W (for example 3.48 at L = 20, p = 1753).
  - This is what the mod-p spectral gap predicts. A proof of the gap would make it a theorem.
- **The sieve bound never gets near zero.** The best single-prime bound min_p N₀(p) on the number of cycle words is 10² at L = 20, 10¹⁰ at L = 54 and 10²⁴ at L = 100. The heuristic expected number W/|D| is 2^{−3} to 2^{−8} (log₂(W/|D|) is −0.3 to −8.4 in the table).
- **The barrier (INFERENCE, the classical sieve one).** Since W < |D|, the words cannot equidistribute modulo D itself (more bins than words). Combining the small primes of D gives N₀ ≈ W/P only for P ≤ W. Concluding "zero cycles" needs the full D, where the count is a single conspiracy question: is a set of expected size W/|D| < 1 empty?
  - That is the parity-problem shape of sieve theory: a sieve can bound counts that are large, never prove that a count is exactly zero.
  - The finite-field lens transfers to ℕ as *upper bounds on numbers of cycle words*, astronomically above 1, and as nothing for divergence.
  - Near convergents (L = 46, k = 29: log₂(W/|D|) = −0.7; L = 38, k = 24 on the −1 side: −0.3) the expected count approaches 1. Those are the "deep convergent" shapes already known to be the wall.
