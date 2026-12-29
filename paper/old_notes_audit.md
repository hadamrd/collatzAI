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
