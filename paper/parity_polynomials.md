# Collatz parities as Boolean polynomials in the bits of n

Started 2026-12-05 at the user's suggestion: "analyze the parities of Collatz as polynomials, or as an arithmetic
machine, of the initial bits x0, x1, … of the number".

Labels: **LEAN** (machine-checked), **PROVED** (paper proof here), **VERIFIED** (computed, with a control),
**SOURCED**, **INFERENCE**, **CONJ**. Nothing here is a proof of the Collatz conjecture.

## 1. The objects

- **Bits and parities.** n = Σ_i x_i 2^i, and T is the Terras map. The parity bits are p_k(n) = T^k(n) mod 2.
- **Terras (SOURCED; LEAN in `Terras.lean`).** p_k depends only on x_0..x_k, and
  p_k = x_k ⊕ f_k(x_0, …, x_{k−1}) with f_k(r) := T^k(r) mod 2 for r < 2^k.
  The map n mod 2^k ↦ (p_0..p_{k−1}) is a bijection.
- **Arithmetic-machine form (SOURCED).** T^k(n) = (3^{S_k} n + c_k)/2^k, where S_k = Σ_{i<k} p_i and
  c_{k+1} = 3^{p_k} c_k + p_k 2^k. Hence f_k(r) = bit k of 3^{S_k(r)} r + c_k(r).
  - Affine shift (LEAN, `ParityDegree.iter_shift`): T^j(n + 2^j a) = T^j(n) + 3^e a for some e.
- **Carry machine for one step (VERIFIED by hand).** Let y = T(n). Then:
  - y_j = x_{j+1} ⊕ x_0·(x_j ⊕ c_j);
  - c_0 = 1, and c_{j+1} = maj(x_j, x_{j+1}, c_j).
  - So k steps form a cascade of k one-bit-carry transducers. Transducer i is set to "odd" or "even" by the first
    bit it receives, which is p_i.
  - The machine for n ↦ (p_0, p_1, …) has exactly 2^k distinct states after k input bits: the state is the affine
    map q ↦ 3^S q + T^k(r). No two states merge, because the parity map Q is injective on ℤ₂. So the machine is not
    finite-state.

## 2. Algebraic structure (GF(2) polynomials)

- **ANF coefficients (PROVED, trivial).** The coefficient of the monomial x^U in f_k is ⊕_{V⊆U} p_k(Σ_{i∈V} 2^i).
  So low-degree coefficients are orbits of numbers with few 1-bits. Example: the linear part is
  {x_i : i ≡ k mod 2, i ≤ k−2}, because T^k(2^i) ∈ {1, 2}.
- **Collatz in ANF language (PROVED, reformulation).** Fix K. Every n < 2^K reaches the cycle {1, 2} (or 0) iff
  f_k ⊕ f_{k+1}, restricted to x_j = 0 for j ≥ K, equals OR(x_0..x_{K−1}) for all large k. Equivalently, the ANF of
  f_k ⊕ f_{k+1} eventually contains every nonempty monomial in the first K variables.
- **Theorem A (LEAN: `experiments/lean/ParityDegree.lean`, `ParityDegree.w_odd`; axioms propext, Classical.choice,
  Quot.sound).**
  - Statement: for k ≥ 2, w_k := #{r < 2^k : T^k r odd} is odd.
  - Hence f_k contains x_0x_1⋯x_{k−1}: **the k-th parity bit has GF(2) degree exactly k.**
  - Proof:
    - The even half of r < 2^k contributes w_{k−1}.
    - The odd half r = 2s+1 gives T^{k−1}(3s+2). Write 3s+2 = u + qM with M = 2^{k−1}. Then
      p_{k−1}(u + qM) ≡ p_{k−1}(u) + q (mod 2), which is the affine shift.
    - s ↦ u is a permutation of [0, M), and Σ_s q(s) = M + 1 exactly.
    - So w_k ≡ 2w_{k−1} + M + 1 ≡ 1 (mod 2).
  - Holds for every qx+1 map with q odd.
- **Random-like statistics (VERIFIED, k ≤ 20).** About 2^{k−1} monomials. The degree profile is that of a random
  function.

## 3. Fourier structure

- **Prop B: an exact frequency recursion (PROVED; VERIFIED to 1.7e−14, Exp 34; control without the carry sign
  fails at 0.5).** Let Ẑ_K(θ) = Σ_{r<2^K} (−1)^{f_K(r)} e(θr/2^K) and M = 2^{K−1}. Then
  Ẑ_K(θ) = Ẑ_{K−1}(θ) + Σ_{b=0}^{2} C_b(θ) Ẑ_{K−1}((θ + bM)/3),
  with C_b(θ) = (1/3) Σ_{q=0}^{2} (−1)^q e(θ(qM − ½)/(3M)) e(b(qM − 2)/3).
  - In x = θ/2^K the even branch is x ↦ 2x, and the odd branch is x ↦ (2x + b)/3 (the three 3-adic lifts).
  - Parseval: Σ_b |C_b|² = 1.
  - The frequencies ℤ[1/3]/ℤ form a closed subsystem; these are the correlations of f_K with r mod 3^j.
- **3-adic frequencies (VERIFIED, Exp 36, K ≤ 22, j ≤ 5).** Square-root cancellation: |G_K(a/3^j)| = O(2^{−K/2}).
- **Archimedean peaks (VERIFIED, Exp 33b, Exp 37).** The largest |Ẑ_K(t)|/2^K over integer t ≠ 0 sit at
  t = ±(3^j ± 1)/2, with size ≈ 0.97/K for K ≤ 22, about 20× the random level at K = 22.
  - Mechanism (INFERENCE, Exp 37): in the class S_K = s, T^K(r) = 3^s(r/2^K) + δ_v. So f_K is a superposition of
    shifted square waves of frequency 3^s/2. Square waves whose frequencies differ by an odd factor correlate.
  - Asymptotics: 1/K versus a slow exponential e^{−0.034K}/√K is UNDECIDED.
- **Why the rate matters (INFERENCE).** For n ∈ [N, 2N) and k = log₂N + m, the bias of p_k is
  ≲ sup_t|Ẑ_k(t)|/2^k · 2^m · m. Terras covers m ≤ 0.
  - Rate 1/k would reach only m ≈ log₂ k.
  - Rate 2^{−ck} would give equidistribution of parities up to step (1 + c)log₂N, a linear extension past the bit
    length.
  - Measured directly (Exp 35), parities of n < 2^K stay at the √-noise level up to k ≈ 1.5K. After that, orbits
    merge into trunks and create large biases.

## 4. The sign of the bias (CONJ C)

- **The bias.** β_K = Σ_{r<2^K} (−1)^{T^K r}. It is positive for every 2 ≤ K ≤ 27 (VERIFIED, `c/parity_bias.c`), and
  β_K/2^{K/2} ∈ [0.44, 3.0].
- **Exact recursion (LEAN `ParityDegree.β_succ`; VERIFIED K ≤ 20).** β_K = 2 Σ_{u<2^{K−1}, u ≢ 2−2^{K−1} (mod 3)} (−1)^{f_{K−1}(u)}.
- **Where it comes from (VERIFIED).** The positive part comes from the classes with few odd steps
  (s ≲ K/3, about +1 sd each).
- **CONJ C.** β_K > 0 for all K ≥ 2, and β_K ≍ 2^{K/2}.

## 5. Assessment

- **What the bit-polynomial view gives.**
  1. A clean, machine-checked structural theorem (full degree).
  2. An exact 2-adic/3-adic frequency renormalization (Prop B). It shows that "parities beyond the bit length" are
     exactly a low-frequency Fourier problem for f_k.
  3. Two concrete open quantitative questions: the peak decay rate, and CONJ C.
- **What it does not give (INFERENCE).**
  - Algebraically, f_k looks random: full degree and about 2^{k−1} monomials. So no low-degree or sparse structure
    can be exploited.
  - The non-random structure is archimedean. It is the same 2-adic/3-adic/real interplay as Tao's Syracuse random
    variable and as the project's KL/3-adic work.
  - Prop B's 3-adic subsystem is the frequency-side dual of the backward-tree recursion behind (MIN).
- **Most promising next step.** Decide the peak decay rate. Model: random parity vectors with (S, δ) evolving as
  δ ↦ δ/2, δ ↦ (3δ + 1)/2. The peak size is then a large-deviation quantity: P(S = s) times the archimedean Fourier
  transform of the conditional law of δ at odd multiples of π. Computing it to K ≈ 60 needs no brute force.

## 6. Update (Exps 39–40, same day)

- **Fourier peaks are polynomial, and they are end-of-orbit effects.** In the (S, δ) model, E[e^{−iπδ} | S = K/2]
  → 0.10 ≠ 0 (Monte Carlo, K = 100 and 400). So sup_t|Ẑ_K(t)|/2^K decays only polynomially (between K^{−1/2} and
  K^{−1}).
  - A peak at t ≈ 3^j/2 only matters where T^k(n) = O(1), at the end of the orbit.
  - Bulk heuristic: parities of n ∈ [N, 2N) are balanced up to k ≈ 1.43 log₂N. This matches Exp 35, √-noise up
    to k ≈ 1.5K.
- **CONJ C mechanism.** In class S = s, y = T^K(r) is the unique unit mod 3 in a window [δ, δ + 3^s) with a
  prescribed residue mod 3^s. Windows starting at ⌈δ⌉ ≡ 2 (mod 6) have one extra even unit, and these carry most of
  β_K (Exp 40). The size is 13–27× larger than the uniform-residue model, which points to a δ–residue correlation.
- **Route to a theorem (INFERENCE).** |β_K| ≪_A 2^K K^{−A}, i.e. the K-th parity of K-bit numbers is
  equidistributed, would follow from Tao's polynomial decay of the Syracuse offset's characteristic function mod
  3^s, at the frequency ±2^{−1}, provided it survives conditioning on the total length.
  - Next: check Tao's exact statement (arXiv 1909.03562, Prop. 1.17 or nearby) and whether its proof allows that
    conditioning.
