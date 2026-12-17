# A Stepanov program for Collatz: dictionary, the one Weil-shaped count, and where the difficulty really sits

**Request (2026-12-15).** Find a genuinely new way to see Collatz objects (trajectories, cycles, amplitudes, counts) so that
Stepanov-type tooling applies. Find their factorization, residues, primes, symmetries and roots.

Labels as in `ROADMAP.md`. Nothing here is a proof of the Collatz conjecture.

## 0. What Stepanov's method needs (SOURCED, standard)

1. **Points as roots.** A finite field F_q, and points cut out by a polynomial identity of very high degree that is
   cheap to impose: x^q = x (Frobenius).
2. **Free multiplicity.** In characteristic p the high power has zero derivative, (x^q)' = 0. So an auxiliary
   polynomial built from x^q can be made to vanish to high order at every point at once.
3. **Degree counts roots.** Linear algebra gives a nonzero auxiliary polynomial Φ. Then
   (#points)·(multiplicity) ≤ deg Φ.

**What it produces.** Upper bounds with a square-root error: |N − q| ≪ √q. Lower bounds come only indirectly, through
a conservation law across twists: for a hyperelliptic curve, N + N_twist = 2q, so an upper bound on the twist is a
lower bound on N.

**Consequence for target selection (INFERENCE).** Stepanov-type tools help a counting problem only when:
- (a) the expected count is large;
- (b) a square-root (or any power-saving) error suffices;
- (c) the count is over a set with polynomial structure.

## 1. The dictionary

Each row is a statement, not a metaphor, unless marked otherwise.

| Notion | Function-field side (F_2[t], F_q) | Collatz object | Status |
|---|---|---|---|
| **Specialisation** | (2, 3) ↦ (t, 1+t), since 3 = 2 + 1 | Integer Collatz ↦ the polynomial Collatz map f ↦ ((1+t)f+1)/t or f/t on F_2[t] (the Hicks–Mullen–Yucas–Zavislak analogue). The cycle equation n(2^L − 3^k) = c_v specialises to n(t)(t^L + (1+t)^k) = c_v(t) | PROVED (substitution). The polynomial side is settled by degree (`collatz_translation.md` P1–P3); the obstruction over ℤ is \|3\| > \|2\| |
| **Trajectory** | power series a(t) ∈ F_2[[t]] | parity sequence Q(x) of x ∈ ℤ_2 (Lagarias's conjugacy; T ↔ shift) | SOURCED |
| **Factorization** | unique factorization in a free monoid | Every descending trajectory factors uniquely into descent primes (a prefix code). Its generating function is 1/(1 − Π(z)), with Π(1/2) = 1 | PROVED (prefix code); counts in `descent_primes.md` |
| **Primes (1): dynamical** | closed points = Frobenius orbits | primitive cycles = rotation classes of primitive periodic words. Over ℤ_2 there are 2^L/L of them (full shift, Artin–Mazur ζ = 1/(1−2z)); the integer cycles are a subset | PROVED (standard) |
| **Primes (2): arithmetic** | primes of F_2[t] dividing 1 + t^L | primes p \| D = 2^L − 3^k (the specialisation sends D to 1 + t^L under (2,3) ↦ (t,1)) | PROVED (substitution) |
| **Primes (3): descent primes** | irreducibles of degree n, ≈ q^n/n | descent words of length n, ≈ Φ({nθ})·((1−ρ)/ρ)·(2ρ)^n/n^{3/2}, zero on a Beatty set of lengths | VERIFIED (`descent_primes.md`) |
| **Frobenius** | x ↦ x^q, points = its fixed points | rotation of the parity word. It acts on c_v mod D by ×3/2 or ×1/2 (the doc's Lemma A) | PROVED. **Defect:** every periodic word is shift-fixed, so integrality is NOT a fixed-point condition (`cycles_stepanov.md` §2) |
| **Roots** | x is a root of a polynomial | A cycle of word v is the statement that β − 3 divides P_v(β) in ℤ[2^{1/k}], with β = 2^{L/k}. The cofactor is the orbit (Prop 17) | PROVED + VERIFIED (44 cycles) |
| **Multiplicity** | (x^q)' = 0 gives high order for free | none found: repeating a cycle gives one factor of β − 3 (Obs 18) | PROVED (negative) |
| **Residues** | point counts mod p | Terras: parity word of length L ↔ residue mod 2^L. Syracuse: predecessor words ↔ residues mod 3^k (Lemma 19a) | LEAN (Terras); LEAN (19a: `Fibre.lean`) |
| **Symmetries** | Galois, twists | rotation (Frobenius); negation (3x+1 ↔ 3x−1 on −ℤ); the odometer y ↦ 4y+2 is a single 3^n-cycle; the coset of ⟨2,3⟩ in F_p^* is a rotation invariant | LEAN (odometer); PROVED (rest) |
| **Zeta / "zeros"** | Z(T) rational, zeros on \|T\| = q^{−1/2} | f(t) = (1.5^t + 0.5^t)/2. Its saddle points t₀ + 2πim/log 3 all lie on one vertical line with \|f\| = ρ, and they produce the periodic factor Φ({n log₃2}) | PROVED (`descent_primes.md` §4) |
| **Amplitudes** | Frobenius eigenvalues | Fourier coefficients of the Syracuse law mod 3^n (Tao); the λ-weights of KL; the tilt κ = fraction of odd steps | SOURCED / PROVED |
| **Point count N(x)** | #C(F_q) ≈ q | **N_{L,k}(x) = number of depth-L predecessors of x with k odd steps** (§2). This is the one Weil-shaped count | PROVED + VERIFIED |

## 2. Theorem 19 (the Weil-shaped count). PROVED + VERIFIED

**Definition.** For a word v of length L with k odd letters at positions j_0 < … < j_{k−1}, put
Φ(v) = 2^{−L}·c_v mod 3^k, where c_v = Σ_i 3^{k−1−i} 2^{j_i}. Then
N_{L,k}(x) := #{v : Φ(v) ≡ x mod 3^k}.

**Lemma 19a (LEAN: `experiments/lean/Fibre.lean`, `Fibre.fibre` + `Fibre.word_unique`, standard axioms).** Let x > 0. A positive integer y has parity word v and T^L(y) = x iff x ≡ Φ(v) mod 3^k. Then
y = (2^L x − c_v)/3^k, and positivity of y is automatic.
- *Proof.* The affine map y ↦ (3^k y + c_v)/2^L sends an integer to an integer only on the one class mod 2^L whose
  parity word is v (Terras). So integrality of y is exactly the congruence.
- T maps negative integers to negative integers. So a solution y ≤ −1 would give x < 0. ∎
- VERIFIED: the DP agrees with brute force on (8,3), (10,5), (12,4); all predecessors of x = 7 at (10,4) check.

**Theorem 19 (exponent ladder).** Fix κ ∈ (0, 1/2]. Suppose

> **(UNIF_ε(κ))** min over x ≢ 0 (mod 3) of N_{L,k}(x) ≥ 2^{−εL} · C(L,k)/(2·3^{k−1}), for all large L, with k = ⌊κL⌋.

Then π_x(X) ≥ X^{γ(κ) − O(ε)} for every x ≢ 0 (mod 3), where

    γ(κ) = (H(κ) − κ·log₂3) / (1 − κ·log₂3),   H = binary entropy.

- *Proof.* Lemma 19a gives N_{L,k}(x) distinct predecessors y ≤ X_L := 2^L x/3^k. Consecutive X_L differ by a
  bounded factor. Take logarithms. ∎
- Values: γ(1/4) = 0.687, γ(1/3) = 0.827, γ(0.342) ≈ 0.84 (the published KL exponent), γ(0.4) = 0.921,
  γ(0.45) = 0.975, **γ(1/2) = 1**, since H(1/2) = 1.
- At κ = 1/2 the expected count is 2^{0.21L} per fibre: exponentially large. A square-root error term would be far
  more than enough. **This is the Weil shape** (criteria (a) and (b) of §0 hold).
- Relation to known work (SOURCED from memory): this fibre count is Wirsching's formulation of predecessor counting,
  and KL's difference inequalities bound the same quantity. The exponent ladder γ(κ) and the decomposition below are
  as stated here; whether they are in the literature is UNKNOWN.

## 3. Hardy–Littlewood shape of the count. VERIFIED (Exp 37, 38; seconds)

The data say

    N_{L,k}(x) ≈ mean · σ_κ(x) · (1 + E),

where σ_κ is the density of Tao's Syracuse law with gap parameter κ. That is the law of 2^{−b₀}(1 + 3·2^{−b₁}(1 + …))
with gaps P(b) = κ(1−κ)^{b−1}.

**The local profile is stable in L.** At κ = 1/3, the values of N/mean by x mod 27 agree to 3 digits at L = 24, 27, 30.
Examples: 0.338 / 0.340 / 0.342 on the class 25 mod 27.

**The residual shrinks as resolution increases.** Within classes, the relative standard deviation is 0.21 (mod 9),
0.12 (mod 27) and 0.07 (mod 81).

**It is Tao's law (VERIFIED approximately).**
- At mod 9 the profile matches σ_κ within 0.037.
- At full resolution, N/(mean·σ_κ) lies in [0.52, 1.15], with relative standard deviation 0.072 (L = 30, k = 10).

**The error term E is systematic, not arithmetic noise.**
- rms E falls like about 1/L: 0.130 → 0.072 at κ = 1/3, and 0.054 → 0.030 at κ = 1/4.
- Square-root noise would be 1/√mean, which falls exponentially (0.23 → 0.036).
- So E is dominated by the difference between the fixed-k slice and the iid model (an "equivalence of ensembles"
  correction), and no arithmetic obstruction is visible (INFERENCE).
- max|E| stays below 0.49 at κ = 1/3 and below 0.17 at κ = 1/4.

**The fibres are all non-empty.** At κ = 1/3 there are no empty fibres up to L = 30, and min/mean is stable at
0.27 → 0.254. At κ = 0.4 and 1/2 the mean is too small at these sizes for a meaningful test.

**The local density decays slowly.** min σ_κ at resolution 3^r, r = 4 … 12:

| κ | min σ at r = 4 | min σ at r = 12 | local slope (r^s) |
|---|---|---|---|
| 1/4 | 0.517 | 0.491 | −0.05 |
| 1/3 | 0.345 | 0.288 | −0.16 |
| 0.4 | 0.227 | 0.153 | −0.36 |
| 0.45 | 0.154 | 0.080 | −0.60 |
| 1/2 | 0.097 | 0.035 | −0.92 |

The decay is polynomial in r, never exponential. That is affordable, because the mean grows exponentially in L.

## 4. Where the difficulty really sits (INFERENCE; the main conclusion)

The count splits into the two classical pieces of the circle method.

1. **Error term E (minor arcs).** This is Stepanov/Weil territory. The data show it tame: systematic, O(1/L), with
   no arithmetic obstruction. Proving |E| ≤ 1/2 uniformly is a genuine Weil-type theorem for an
   exponential–polynomial map mod 3^k. It is the right place to *aim* Stepanov-type tooling.
2. **Local density σ_κ (singular series).** In the circle method this factor is a finite product of easy local
   densities. Here there is only one place, ℤ₃, and the local factor is itself an infinite self-similar measure.
   Its positivity at every scale **is** (MIN) of `kl_limit_theory.md`. Stepanov's method gives no lower bounds there.

**So pointing Stepanov at Collatz counts attacks the easy half.** The hard half is the singular series, which is a
statement about a self-similar 3-adic measure.

**Cycles fail criterion (b) outright.** Their expected count is 2^{−0.05L} < 1, while a square-root error is
2^{0.475L}. They need rigidity (Baker), not equidistribution (`cycles_stepanov.md`).

**What would count as a success of this program.**
- (i) A proof of |E| ≤ 1 − δ uniformly for some κ. With (ii) this gives exponent γ(κ).
- (ii) inf σ_κ > 0 for that κ. The data say this is plausible for κ ≤ 1/4 (min nearly flat).
- κ = 1/4 gives only 0.687, below KL's 0.84. To beat KL one needs κ > 0.342, where σ_κ already decays (slope −0.2
  at κ = 0.35).

**Speculation, not developed.** The perfectoid tilt relates ℤ_2-adic and F_2((t))-adic perfectoid fields. Lagarias's
conjugacy Q is a measure-preserving homeomorphism ℤ_2 → F_2[[t]] that turns 3x+1 into the "x+1" map. Whether Q has
any tilting-compatible structure is untested. I would not invest in it without a concrete first lemma.

## 5. Next steps (cheap first)

1. **Small-κ local density.** Try to prove inf σ_{1/4} > 0 by a two-step (sibling) contraction.
   - A one-step bound fails by O(κ), as in Lemma 16 / the Hölder failure.
   - A two-step average might close at small κ, where the data show min σ nearly flat.
2. **Error term.** Compute E against the exact fixed-k slice law, not the iid law, to see whether any residual
   beyond square-root noise survives.

**Observation 20 (why step 1 needs a real idea). PROVED.**
- σ_r(x) = 3^s Σ_{admissible s-step gap sequences from x} P(gaps)·σ_{r−s}(target).
- The operator preserves the mean, since it sends the uniform density to a function of average 1. So
  min_x 3^s·P_adm(x) ≤ 1, with equality only if P_adm is constant in x, which it is not: for s = 1 the worst x keeps
  only the gap classes 4 and 6 mod 6.
- Hence no min-contraction over any fixed number of steps proves inf σ_κ > 0.
- A proof must use that the low points of σ feed from high points. That is the lower-tail twin of Prop 8, and
  exactly the role of a non-constant KL certificate.

## 6. Harnack test and the exponent frontier (2026-12-15, after the user's review). VERIFIED + INFERENCE

**The user's review** (pasted) checked Lemma 19a and the γ table independently, and proposed three things:
1. KL's 0.84 corresponds to slice κ ≈ 0.342.
2. (MIN) is a Harnack inequality (thin points fed by thick ones, iterated across scales).
3. A test: is min_r/min_{r−1} ≈ 1 − a(κ)/r?

**On 1 (correction, PROVED).** The match is automatic, and the dominant slice is elsewhere.
- γ is a monotone bijection from (0, 1/2] onto (0, 1], so every exponent equals γ(κ) at some κ.
- **Theorem 19 with loss.** If min fibre ≥ mean·2^{−fL} at slice κ, then the exponent is
  γ_f(κ) = (H(κ) − κ·log₂3 − f)/(1 − κ·log₂3). Same proof.
- A λ = 2^γ weighting is dominated by the slice κ* = 1/(1 + 3^{1−γ}), which is 0.456 at γ = 0.84. There an
  exponential loss f = 0.039 bits per letter is affordable. That is the same allowance as log g(λ) in Theorem 13.

**On 3 (Exp 39, e39_harnack_ratio.py; r ≤ 13, 10 s).**
- No fixed loss per scale is visible. r·(1 − ρ_r) stays bounded but noisy, with dips at r = 8 and r = 12.
- Fitted decay slows when the fit starts later:
  - κ = 1/2: power a = 0.87 on r = 4..13, 0.76 on r = 7..13; exponential rate 0.109 → 0.078 per scale.
  - κ = 0.342: a = 0.165 → 0.123.
- Consistent with a shrinking loss per scale. It cannot distinguish a/r from slower forms at r ≤ 13.

**Exponent frontier (Exp 40, e40_exponent_prediction.py).** Assume the worst case consistent with the data: min σ_κ
keeps decaying exponentially at its fitted r = 7..13 rate. Then Theorem 19 with loss gives at most
**γ = 0.884, at κ ≈ 0.42.**
- This sits between the computed KL frontier λ₁₄ (0.872, Exp 11) and msharpe248's k = 17 (0.895, SOURCED).
- INFERENCE: the slice framework models what finite-level KL computations achieve. Everything beyond about 0.88 is
  the question of whether the loss per scale tends to 0.
- Caveats: σ_κ is the iid-gap law, not the exact slice law (they differ by a bounded factor, |E| < 0.5); r ≤ 13.

**On 2 (INFERENCE).** The Harnack framing fits Observation 20, but the standard ultrametric theory does not apply
directly. Heat kernels on ultrametric spaces (Bendikov–Grigor'yan–Pittet; from memory) treat *isotropic* jump
processes, whose rates depend only on distance. Here the backward maps x ↦ (2^b x − 1)/3 are affine similarities that
scramble digits multiplicatively. The Harnack mechanism must come from arithmetic: 2 is a primitive root mod 3^r, so
×4 is an odometer (`Odometer.lean`).
