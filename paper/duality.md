# Finite-field / cycle lens vs the 3-adic (Tao) lens: toward a dictionary (started 2026-12-29)

Grind programme: each iteration is one experiment or proof step, with a step back every third. Nothing here proves the Collatz conjecture. Labels as in ROADMAP.md.

## 1. The exact bridge (iteration 1, e449)

**Setting.** A parity word v of the map x ↦ x/2, (3x + d)/2 has length L, k odd steps, first step odd. Put c_v = Σ 3^{k−1−i} 2^{j_i}, D = 2^L − 3^k, and let x_v = c_v/D be the word's rational periodic point (Lagarias). Since D ≡ 2^L (mod 3) is a 3-adic unit, x_v ∈ ℤ₃.

**Lemma B1 (PROVED, elementary).** Let m_v = c_v·|D|⁻¹ mod 3^k ∈ [0, 3^k). Then v gives an integer cycle of T_d (d = sign D) iff m_v = c_v/|D| as rationals.
- *Proof.* If |D| divides c_v, then n = c_v/|D| is a positive integer below 3^k (n ≤ c_v/|D| ≪ 3^k), so n = m_v. Conversely, if m_v = c_v/|D|, then c_v/|D| is an integer.
- Checks: 16,777,214 words, L ≤ 24, 0 violations; 65 cycle words, all found. Wrong variant (D⁻¹ in place of |D|⁻¹): fails on 53/53 of the d = −1 cycle words.
- So the finite-field condition |D| divides c_v and the 3-adic condition "the Syracuse residue equals the real value" are one condition. Its three faces:
  - D-adic: D divides c_v;
  - 3-adic: the residue m_v;
  - archimedean: the real number c_v/|D|.

**Lemma B2 (PROVED, standard; Tao's mechanism).** If an integer n′ has parity word v under T_d, then T_d^L(n′) = (3^k n′ + d·c_v)/2^L ≡ m_v (mod 3^k), independently of n′. So m_v is the Syracuse residue of the word: the value mod 3^k of every endpoint of every integer orbit segment along v.

**Observation B3 (VERIFIED, then explained).**
- *The effect.* Over all words of a shape, the small values of m_v (m_v < 3^k·t) are depleted on 3n + 1 shapes and enriched on 3n − 1 shapes.
  - At t = 1/W: 0 words on every +1 shape with L = 15..24 (about 1 expected), against 4–12× on −1 shapes.
  - At t = W^{−0.8}: 0–0.2× on +1, 1.3–2.8× on −1.
- *Not a correlation with the target.* The near-cycle count |m_v − c_v/|D|| < X matches a shuffled null exactly, so the effect is entirely the small-m law.
- *The explanation (by B2).* On −1 shapes the small m_v are the elements of the actual 3n − 1 cycles {1}, {5, 7, 10} and {17, 25, 37, 55, 82, 41, 61, 91, 136, 68, 34}.
  - This holds even on shapes with no exact cycle word: (23, 15) has m_v ∈ {1, 5, 7, 10, 25, 34, …}. Any word whose letters run along a cycle segment ends at a cycle element.
  - On +1 shapes the only small integer orbits fall into 1–2–1, whose words (2r, r) are far from the critical line, so small m_v are rare.
- So the statistic is sign-sensitive because it sees real integer orbit segments. That is the size–digit link of pointwise_plan.md filter 3, appearing exactly where B1 says it must. It is not new information about 3n + 1: it is "3n − 1 has small cycles" seen through the Syracuse residue.

**Reading (INFERENCE).** The two lenses are not dual in a deep sense; they are the same count read at two primes. The finite field sees c_v mod p for p dividing D; Tao's lens sees c_v·2^{−L} mod 3^k; the cycle condition ties both to the real size. What can differ is which side's equidistribution theory is stronger at which scale.
