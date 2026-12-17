# The proof template, abstracted

Labels as in `proof_map.md`. The scheme is INFERENCE, distilled from the code (VERIFIED (read) declarations
cited) and from Rubinstein / Eto / Zhang (SOURCED).

## The scheme in six slots

**Slot 1. Target → a one-sided bound, via positivity.**
Find a statistic S(x) with **nonnegative coefficients** whose transform has a singularity wherever the
conjecture fails. The singularity must not be cancellable by the other singularities. By Landau, an
**upper bound** S(x) ≤ x^{β} then controls *every* bad object, however rare.
- *Zeta:* the explicit formula is **exact**: each zero ρ contributes −x^ρ/(ρ(ρ−1)) to the smoothed sum. One
  off-line zero is a wave of size x^β, and nonnegativity of Λ(n)(1 − χ_d(n)) lets an upper bound alone see it
  (`isPolar_primeError`, `entireL_ne_zero_of_primeError_le`).
- *What made it work:* the Euler product (log-derivative = prime sum with Λ ≥ 0); meromorphic continuation and
  the functional equation (poles exactly at zeros; zeros come in pairs ρ, 1 − ρ, so "no zeros right of 1/2" is
  all of RH); twisting by χ_d to make the residue sign-definite and avoid cancellation.

**Slot 2. An integral object attached to the problem.**
A nonzero algebraic integer, or a family of them (a lattice map), whose construction "sees" the primes being
counted.
- *Zeta:* jets of theta functions of Hermitian lattices over a CM field E, composed along a chain of m theta
  lifts, packaged as Gram determinants / covolumes (`𝔷`, `exists_family_covolumeSq_le`).
- *What made it work:* theta series are simultaneously **integral** (lattice sums, algebraic after removing a
  period) and **Gaussian** (sizes computable as Gaussian integrals). CM fields supply both a Frobenius action
  on places and supersingular reduction at inert primes.

**Slot 3. Divisibility: forced local gains at many primes.**
The object is divisible by p^{e(p)} with e(p) a *smooth* function of p (no floor-function rounding).
- *Zeta:* height-two formal groups at inert primes give e(p) ≈ Σ_{h odd}(a/p^h − w)⁺, exactly the ramp weight of
  the statistic of slot 1 (`Data.localAsk`, `Data.gain`). **The local gain is the statistic, prime by prime.**
- *What made it work:* a function-field-like mechanism (Frobenius ≡ p-th power ⇒ derivatives vanish mod p) that
  exists over ℤ only at supersingular/inert places; the Frobenius permutation of places (cells of the table).

**Slot 4. Size control: an independent global upper bound.**
The archimedean size of the object is computed **independently of the primes**, to within o(linear term).
- *Zeta:* Stirling (log a!) plus the Chowla–Selberg period plus the Siegel mass formula plus Weyl dimensions
  (`Data.heightPerRow_le`). The same constants (γ, L′/L(1, χ_d), the root discriminant) appear in the
  prime-sum main term, so the leading and linear terms cancel exactly (`star_inequality`, "h_main cancels").
- *What made it work:* the Kronecker limit / Chowla–Selberg formula ties the archimedean period to
  L′/L(1, χ_d), the same constant as in the prime number theorem for the progression. This is a coincidence of
  constants between the two sides of the squeeze.
- Product formula as the bridge: `HeightLe.nonneg`. Non-archimedean gains plus archimedean size ≥ 0.

**Slot 5. Amplification: a parameter where gains grow faster than costs.**
- *Zeta:* m theta lifts. The gain is collected m times, the fixed cost (level prime, end lattices) is paid once,
  and the per-step cost grows ∝ m: errors x/m + m. Plus large ranks r ≈ x⁵ (rank-averaging, slot 6 of
  Rubinstein), a field tower of degree ≈ x^{11}, and an exponentially large weight b.
- *Toy model (Zhang, SOURCED):* Weil II from the a-priori bound "weights ≤ n(w+1)+3" for Hⁿ of E^{⊠n}: the
  fixed loss +3 is divided by n (tensor-power trick). That is the same slot: **one fixed cost, n-fold gain**.
- *What made it work:* multiplicativity: composing lifts multiplies matrices, so valuations add (`gain = m·…`)
  and volumes multiply (`volume_iota_eq_prod_liftVolume`), while the defect stays controlled per step by Galois
  cohomology (Tate–Shafarevich bounds).

**Slot 6. Optimization → exponent.**
Choose the amplification parameter to balance the once-paid cost against the per-step cost.
- *Zeta:* x/m + m ⇒ m = √x ⇒ error x^{1/2+ε} ⇒ Re ρ ≤ 1/2. A per-step cost m² would give 2/3.

## What the template needs, stated abstractly

1. **(Exactness / sensitivity)** A positive linear statistic in which *one* bad object creates a power-size
   signal (slot 1).
2. **(Coincidence of local and global)** The statistic must equal, prime by prime, the divisibility of an
   integral object (slot 3 = slot 1's weights).
3. **(Independent size)** The archimedean size of that object must be computable from a different formula
   whose main terms coincide with the statistic's expected value (slot 4).
4. **(Multiplicative amplification)** A way to iterate the object so that divisibility adds and size
   multiplies, with sub-linear defect per iteration (slot 5).

Condition 3 is the rarest. Chebyshev already had 1 and 2 (n! and Legendre); what he lacked was 3 at
the required precision. The RH proof's main new content is achieving 3 (Gaussian / theta sizes with periods
matching L′/L) together with 4.
