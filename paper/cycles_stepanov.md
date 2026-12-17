# Cycles as divisibility in ℤ[2^{1/k}]: the Stepanov/RH template applied to cycles

**Branch.** This is the *cycle* side. It is independent of the counting side (Theorem 13 and (MIN) in
`kl_limit_theory.md`), which concerns divergent orbits and the counting function. Nothing here concerns them.

**Origin.** The user's doc "A Stepanov Dictionary for Collatz Cycles" (`external/stepanov_dictionary.md`), and the
question: can cycles be treated the way Stepanov treats curves over F_q, and the way theta lifts carried that over ℤ
in the RH proof?

Labels as in `ROADMAP.md`. Nothing here is a proof of the Collatz conjecture.

## 1. Setup

- Map: T(x) = (3x+d)/2 for odd x, x/2 for even x (d = 1 is Collatz).
- A cycle through an odd x₀ = n has length L and k odd steps, at positions j₀ < … < j_{k−1}.
- Write x_j = T^j(n), D = 2^L − 3^k and c_v = Σ_i 3^{k−1−i} 2^{j_i}. The cycle equation is n·D = d·c_v.
- α = 2^{1/k}, β = α^L. Then β^k = 2^L exactly, and at the real place β ≈ 3, because 2^L ≈ 3^k.

## 2. What the doc gets right, and what it gets wrong

**The coset bias is explained (VERIFIED, Exp 33).**
- The doc reports a strong deviation from randomness: χ²/dof = 20.5 at p = 67,033. I reproduce it exactly: shape
  (20, 11), index 72, χ²/dof = 20.45 over words.
- Over rotation orbits instead, χ²/dof = 1.02.
- Reason: a rotation orbit of L words lies in one coset (the doc's own Lemma A; also I7 in `ideas.md`). So
  χ²_words = L·χ²_orbits, exactly.
- The deviation is the rotation lumps, not new arithmetic.

**The Frobenius entry of the dictionary does not work (INFERENCE).**
- Every periodic parity word is fixed by the shift, so being shift-fixed does not single out the integer cycles.
- What does single them out is a divisibility condition at the primes of D.
- Stepanov needs the opposite: the points being counted must be *exactly* the Frobenius-fixed ones, so that x^q = x
  can be fed into the auxiliary polynomial.

## 3. Proposition 17 (the cycle as a factorisation). PROVED + VERIFIED

Put P(X) = Σ_i 2^{j_i} X^{k−1−i} and Q(X) = Σ_i 2^{j_i} x_{j_i} X^{k−1−i}. Then, as integer polynomials,

    d·P(X) + n·X^k − n·2^L = (X − 3)·Q(X).

Hence, in ℤ[α]:

    d·P(β) = (β − 3)·Q(β),

so the element β − 3, of norm ±D, divides d·P(β). The quotient Q(β) is the orbit: its coefficients are the odd
elements of the cycle, times powers of 2.

**Proof.**
1. At X = 3 the left side is d·c_v + n·3^k − n·2^L = d·c_v − n·D, which is 0. So X − 3 divides it.
2. Synthetic division at 3 gives the quotient. Its coefficients are the Horner partial sums
   3^i·n + d·Σ_{l<i} 3^{i−1−l}·2^{j_l}.
3. Each partial sum equals 2^{j_i}·x_{j_i}. This is the standard formula for T^j(n) after i odd steps.
4. Substitute X = β and use β^k = 2^L. ∎

**Converse (PROVED).** For gcd(L, k) = 1:
- Res(Z^k − 2, Z^L − 3) = ±D, so ℤ[Z]/(Z^k − 2, Z^L − 3) ≅ ℤ/D, with Z ↦ u.
- Hence D | c_v (d = 1) iff P_v(Z) lies in that ideal, iff (β − 3) | P(β) in ℤ[α].
- This is the doc's single-generator construction, lifted from ℤ/D to an integral object.

**VERIFIED.**
- Exp 34: on all 330 words of shape (11, 7), D = −139, the ideal-membership and divisibility criteria agree 330/330.
  The 11 members are the rotations of the cycle through −17.
- Exp 35: the polynomial identity holds exactly on all 44 cycles of 3x+d found for d ∈ {1, 5, 7, 11, 13, 17}, with
  shapes up to (31, 18).

**Lean.** Not formalized. The content is Horner's rule plus the closed form of T^j; formalizing it would add little.

## 4. Observation 18 (repetition gives no tower). PROVED

The RH proof's substitute for Stepanov's multiplicity is a tower: the gain is collected m times. The natural Collatz
candidate is to run the cycle m times. It gives nothing.

- The word v^m has shape (mL, mk).
- Its polynomial factors as P_{v^m}(X) = P_v(X)·Σ_{t<m} 2^{tL} X^{(m−1−t)k}.
- At X = β the second factor equals m·2^{(m−1)L}.
- So P_{v^m}(β) = m·2^{(m−1)L}·P_v(β): still exactly one factor of β − 3.
- Multiplicity 2 would need (β − 3)² | P(β). That is D | Q(3) = Σ_i 2^{j_i} x_{j_i} 3^{k−1−i}, an extra coincidence
  that nothing forces.

## 5. Assessment: the "Stepanov over ℤ" for 2^L against 3^k already exists

**The three methods are one family (SOURCED from memory, standard history).**
- Stepanov's method, Thue–Siegel–Gelfond and Baker's theory of linear forms in logarithms are all
  auxiliary-polynomial arguments.
- Over ℤ, the archimedean descendant for the quantity β − 3 is Baker's lower bound for |L·log 2 − k·log 3|.
- That is exactly the tool behind the known cycle exclusions (LOG 2026-11-30, SOURCED):
  - Steiner: 1-cycles;
  - Simons–de Weger: m-cycles with m ≤ 68;
  - Hercher: m-cycles with m ≤ 91, combined with continued fractions and verification.

**So the bold transfer lands on known ground (INFERENCE).** What the field picture adds is bookkeeping: one integral
element P(β) with k computable conjugates, and a single prime ideal (β − 3) of norm D.

**What a genuinely new argument would need (INFERENCE).**
- Stepanov wins by forcing one auxiliary polynomial of controlled degree to vanish at many points, or to high order.
- Here a cycle gives one point (the ideal β − 3) with multiplicity one (Observation 18).
- The L rotations of the cycle do not help: by Proposition 17 they are all divisible by the same ideal, not by
  different ones.
- The RH proof's points were many different primes. A Collatz cycle has one shape, hence one field and one ideal.

**Status.** WOUNDED as a proof route. It needs a new source of multiplicity or of many points; I have no candidate.

## 6. Open, cheap, and worth one test

The one structural object not covered by Baker theory is the cofactor Q(β) itself, the whole orbit as one algebraic
integer.

**Question.** Is there an inequality between its conjugate sizes |Q(β_r)| and the cycle's minimum element that
sharpens the Eliahou/Hercher squeeze (I6, I10)? The real embedding gives back the usual size relation. The k − 1
complex embeddings are random-phase sums of the orbit, and whether they carry usable information is untested.

## Addendum (2026-12-15): local obstructions mod p | D (Exp 44, e44_local_obstruction.py)

**Lemma 26 (PROVED; probably folklore).** Let x = c_v/D be the rational periodic point with word v. Then
T(x) = c_{rot v}/D, so c_{rot v} = (3c_v + D)/2 (first step odd) or c_v/2. Hence for every prime p | D, the set
{v : c_v ≡ 0 mod p} is a union of rotation orbits.
- If gcd(L,k) = 1, every orbit has exactly k odd-first words, so k | N_p.
- Consequently (Hasse-type criterion): N_p < k for a single prime p | D ⇒ no integer cycle of shape (L,k). In general
  #cycles(L,k) ≤ min_{p|D} N_p / k.
- If gcd(L,k) = g > 1, repeated words w^m contribute automatically: c_{w^m} = c_w · D_v/D_w (Obs 18). Subtract them
  first.

**Exp 44 (VERIFIED, exact DP over (rank, c mod p), near-critical shapes L = 14..29, primes p ≤ 2·10^6).**
- k | N_p holds in every case with gcd(L,k) = 1.
- Every excess at residue 0 in the gcd > 1 cases is exactly the repeated words:
  - (16,10), p = 499: 35 = all (8,5) words;
  - (15,9), p = 2617 and (25,15), p = 768221: N_p = 6 = the (5,3) words, so there are 0 primitive orbits;
  - (20,12), p = 1753: 150 = 126 (10,6)-words + 2 orbits of 12;
  - (24,15): 50 = 35 + 15;
  - (26,16): 984 = 792 + 12·16.
- Primitive orbit counts are consistent with Poisson(C/(pk)). The full residue histograms have χ²/dof ≈ 1 for
  large p. The only biases are mild ones at p = 5 (a few %, decaying with L).
- Single-prime obstructions: (17,10), (18,11), (19,11), (21,13), and (25,15) after removing repeats.

**INFERENCE (the honest outcome).** Modulo primes p | D, staircase vectors carry **no detectable structure** beyond
two exact facts: the rotation orbits (k | N_p) and the repeated words. So local (Hasse) obstructions behave
randomly.
- A single prime excludes a shape only when D has a prime factor larger than about C(L−1,k−1)/k ≈ 2^{0.95L}/L, i.e.
  when D is nearly prime. That is roughly 5% of shapes (Dickman ρ near u = 1/0.95).
- Combining primes by CRT up to all of D is exhaustive search.
- So local information gives certificates, not an asymptotic theorem. The extra structure that can squeeze cycles is
  archimedean (size: Λ = L log 2 − k log 3 ≈ Σ 1/(3x_i)). That is exactly the Baker / Simons–de Weger route.
