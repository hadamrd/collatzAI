# 12. Open problems

The problems are ordered from the main target down to concrete side questions. Each one states what is known, which label it carries, and what would count as a solution. None of them, if solved, proves the Collatz conjecture.

## 12.1 The main target

**P1. Lemma D, the sharp a.e. theorem (CONJ).** For every θ > ½, sup_n Q_n(g) < ∞ for Haar-a.e. g ≡ 2 (mod 3).
- *Known.*
  - The coset average is bounded whenever ρ(θ) < 1 (Theorem A, LEAN; unconditional instances at 101/200 and 3/5). ρ(θ) < 1 holds exactly for θ > 0.503973 (VERIFIED, e250).
  - The minus half is a.e. good at θ = 0.501 (PROVED (paper), computer-assisted).
  - An elementary one-step mean bound works for θ > 0.51365 (PROVED (paper) in LOG; the outline files it under INFERENCE; see Chapter 7). It is weaker than Theorem A, which already bounds shell averages for θ > θ* (l2_geometry §4 remark).
- *Barrier.* Nothing uniform in g reaches ½ (Chapter 6).
- *Forms.* There are three equivalent or sufficient forms: per-shell, the non-closing-mass form D′, and the near-tied-pair gap (W_D, in the corrected √c·λ < 1 form of outline §5d; Chapter 7). The spectral form is P2.

**P2. Spectral balance = Layer Equidistribution (CONJ B = CONJ LE).** For a.e. g, λ_k(g) = A₂ + ε_k with Σ_k |ε_k| < ∞, where λ_k is the Rayleigh quotient of the layer operator H_k (I44). The weaker form Σ_k |ε_k|·δ_{k−1} < ∞ would already suffice for bounded Q_n.
- *Known.*
  - 0 ≤ H_k ≤ M·I with M = 3(1+θ²)/(1+θ)², equality only at g = −1, and mean eigenvalue A₂ up to O(θ^P), P the order of g mod 3^{k−1} (PROVED (paper), external note; VERIFIED e399).
  - Data (external note, k ≤ 8): g = 2 and random g lie within ~1 % of A₂; E1 and D2 lie 0.11–0.13 above. Reproduced here (e399) for k ≤ 6 and g ∈ {2, E1, D2} only. The 0.11–0.13 excess is the k = 6 value; at θ = ½, k = 4, E1 is only 0.04 above.
- *Next attack (from the note).* The **averaged balance**: the Haar average over g of (λ_k − A₂)δ_{k−1} is summable, via the Poisson identity. It is weaker than P2 but may be provable. It would recover Theorem A in spectral language and show where θ* = 0.503973 comes from.
- *Also open.* A constrained SDP lemma for H_k that beats M on vectors with a non-resonant history; the lower spectral edge 3(1−θ)²/(1+θ²) (numerical only).

## 12.2 The exceptional point and the overlap roots

**P3. CONJ M.** The −1 coset maximizes the charged weight f_r over all depth-r cosets of the minus half.
- VERIFIED 34/34 (e236). The margin is thin at large θ.
- With e398, and given Theorem A_r (PROVED (paper)), it would give a.e. L² density on the minus half for every θ ∈ [0.50025, 0.9]. That would move Theorem A's threshold from 0.503973 to 0.50025.

**P4. The untied rate at θ ≤ θ_c.** The −1 pair chain with the tied state removed has survival rate < 1 (CONJ; VERIFIED 0.821918 at ½).
- Growing potentials of the depth provably fail (e390); bounded ones fail numerically.
- The robust residue method of e398 cannot see it, because the residue class of (0, 0) contains the tied loop.
- I43 recasts it as the sup-density exponent of a random affine measure on ℤ₃.
- One speculative route: depth-restricted rates plus the depth lemma.
- Why it matters: it is W_D in miniature, an L^∞ toy for the L² wall.

**P5. Count the overlap roots by shell.** There are infinitely many roots per word length, so index overlap pairs by their total A (overlap_locus §6, CORRECTION). For pairs of total A, describe the 3-adic Newton polygon of Y_w(g) − Y_{w′}(g) near g = −1. How many roots lie in each shell v₃(g + 1) = s, weighted by word probability? A bound exponential in A with a small enough rate would control the root form of the gap (SPECULATION as to the rate needed). Note that CONJ OL itself is strictly stronger than Lemma D (overlap_locus §6).

**P6. Exact thresholds of E1, D2, R1b.** Q_n(E1) → ∞ is certified for θ ≤ 0.534 and LEAN for θ ≤ 0.511; the numerical θ_c(E1) ≈ 0.564. A robust residue certificate in the style of e398 for the E1 overlap chain could make it two-sided (I43 update, SPECULATION).

## 12.3 The real side and the joint law (g = 2)

**P7. Real Fourier decay along 3^b/2.** Prove Σ_{b>0} b·|φ_ℝ(3^b/2)| < ∞ for the real Syracuse variable at θ = ½. A bound |φ_ℝ(ξ)| ≤ C(log|ξ|)^{−A} with A > 2 suffices. It would make the solenoid half-lattice reduction and the k^{−3/2} resonance law unconditional (Chapter 9 §9.5). First check: do the Li–Sahlsten-type theorems allow a contraction ratio above 1 (r₁ = 3/2)?

**P8. The Collatz Rauzy fractal (CONJ).** Is μ_{1/2} absolutely continuous on ℝ × ℚ₃? Equivalently, is there a tile K = K/2 ⊔ (3K+1)/2 of finite positive measure, i.e. a geometric natural extension of the 2-adic Syracuse map? The numerics are undecided. Known obstructions: a tile has density < 1 at every coincidence point y*(u, v) (adelic §5, KT1), in particular on the backward Collatz tree of 1 (Chapter 9).

**P9. One pressure for all places.** Is there an L^q-spectrum of the joint law whose zero set explains every criticality at ½? The pressure surface Π_θ(q, s, u) of Chapter 9 §9.7 holds the slices. The question is whether it controls collisions or only coincidences of exponents.

## 12.4 Method questions

**P10. A 3-adic convolution trick.** Solomyak reaches all of (½, 1) by combining transversality near the L² edge with a convolution trick that carries results away from it (recalled from memory). Here transversality fails at the edge itself, so a direct analogue would not help near ½ (INFERENCE, Chapter 10 §10.1). The open question is whether some other structure, for example the dependence of the Poisson identity on g only through g², gives a reduction *toward* the edge.

**P11. Self-referential averages.** λ_k(g) is a Poisson average whose phase ℓ(g) and whose weights κ_g both depend on g. Do spectral methods for dilation operators handle such averages? A uniform-in-g Fourier-dimension bound for the family {κ_g} would suffice for P2.

**P12. Uniformity of e398.** The closing depth at θ = 0.50025 is bounded only by ~1.1·10⁶. Can a sharper certificate give a closing depth polynomial in 1/(θ − θ_c)?

## 12.5 Lean targets (to turn paper results into results)

Per the standard of truth (Chapter 3), the following are proved on paper or by computer but are not yet results:

| target | current label | note |
|---|---|---|
| Lemma CE (finite Fourier-slice identity) | PROVED (paper) | next scheduled Lean lemma (workstream0) |
| H_k identity δ_k = ⟨v, H_k v⟩, 0 ≤ H_k ≤ M | PROVED (paper) | natural after `BetLayerPoisson` |
| Theorem A_r (full, all r) | PROVED (paper) | a coarse depth-4 instance at θ = 251/500 on g ≡ 5 (mod 9) is LEAN (`BetArInf.thmAr_502_inf`) |
| θ = 0.501 minus-half certificate | PROVED (computer-assisted) | 27 leaves; `decide +kernel` chunks as in `BetArCertK` |
| −1 equal-run law (e397) | PROVED (paper) | IFS argument, finite combinatorics |
| −1 two-sided threshold (e393, e394, e398) | PROVED (computer-assisted) | float certificates would need interval arithmetic in Lean |
| Haar a.e. packaging of Theorem A | PROVED (paper) | measure-theory boilerplate |
| sup Q_n < ∞ ⇒ L² density | PROVED (paper) | measure-theory boilerplate |

## 12.6 What would *not* follow

- A proof of P1 would make θ = ½ a sharp threshold for a.e. g. It would say nothing new at g = 2 itself, where L² fails (LEAN). It would say nothing about Collatz orbits.
- A proof of P8 would give a geometric model of 2-adic Syracuse dynamics. It is unrelated to the existence of divergent or cyclic orbits.
