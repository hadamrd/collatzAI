# The "prime number theorem for Collatz trajectories": check and correction

**Origin.** A note the user pasted on 2026-12-15, "A prime number theorem for Collatz trajectories".
- Claim: S(n) ≈ B·ρ^n/n^{3/2}, with ρ = min_t (1.5^t + 0.5^t)/2 = 0.965907 and B ≈ 10.4 fitted.
- The note reads the wobble in B as an error term, and its source as "the analogue of locating zeros".

**Branch.** This is the forward "almost all" side. It does not touch (MIN), which is a backward statement about every
root. Labels as in `ROADMAP.md`.

## 1. What reproduces (VERIFIED, Exp 36, exact integer counts, n ≤ 1200, a few seconds)

- All seven tabulated values of S(n) and B(n) reproduce to the printed digits.
- ρ = 0.965906553, with minimiser t = 0.488077.

## 2. What is known (SOURCED from memory, not re-checked)

**S(n) is a stopping-time density.** By the Terras bijection (T1, Lean), S(n) is exactly the density of integers whose
stopping time exceeds n.

**The exponential rate is old.**
- ρ = 2^{H(θ)−1}, with θ = log₃2 and H the binary entropy. Numerically this agrees to 9 digits (VERIFIED); it is
  Chernoff duality.
- Hence S(n) = 2^{−ηn + o(n)} with η = 1 − H(θ) = 0.050044. This is the rate in Lagarias's 1985 survey, attributed to
  Terras and Everett.

**The n^{−3/2} factor is classical fluctuation theory** for random walks with negative drift (Iglehart 1974, Doney).

## 3. Correction: B is not a constant. PROVED (structure) + VERIFIED

**The walk is lattice.**
- After n steps the log-product is a·log 3 − n·log 2.
- So the walk lives on a shifted lattice of span log 3, with shift set by {n·θ}. In Feller's terms the step law is
  lattice (support in −log 2 + log 3·ℤ), not non-lattice.
- The tilted survival probability weights endpoints within O(1) of the boundary. The lattice offset therefore enters
  at leading order.

**Prediction (INFERENCE from lattice fluctuation theory):**

    S(n) ~ Φ({n·log₃2}) · ρ^n · n^{−3/2},  with Φ periodic and not constant.

So B(n) has no limit.

**VERIFIED.** The profile of B(n)/(block mean) against {nθ} in 10 bins:

| {nθ} bin | 0.0 | 0.1 | 0.2 | 0.3 | 0.4 | 0.5 | 0.6 | 0.7 | 0.8 | 0.9 |
|---|---|---|---|---|---|---|---|---|---|---|
| n = 300–700 | 0.961 | 0.977 | 0.984 | 0.991 | 1.009 | 1.015 | 1.005 | 1.011 | 1.021 | 1.024 |
| n = 800–1200 | 0.962 | 0.978 | 0.986 | 0.992 | 1.008 | 1.016 | 1.005 | 1.009 | 1.021 | 1.023 |

- The two ranges agree to 0.0023. The peak-to-peak amplitude is 0.061, and it does not shrink.
- The shape is a rising sawtooth with a jump at {nθ} = 0. The dip in bin 0.6–0.7 sits near {nθ} = θ = 0.631, where a
  second discontinuity would be expected (INFERENCE).
- corr(B(n), {nθ}) = +0.805 on n = 600–1200.

**The mean level is not converged either.** Block means of B rise steadily: 9.57, 10.04, 10.28, 10.39, 10.51 over
n = 200–1199. Regression with periodic terms gives B∞ = 10.8 to 11.2, depending on the correction model (n^{−1}
versus n^{−1/2}). The value 10.4 is an underestimate.

## 4. The "zeros" exist and are located exactly (PROVED, elementary)

f(t) = (1.5^t + 0.5^t)/2 = 0.5^t(3^t + 1)/2. Two sets of points matter.

**Zeros of f.** At t = iπ(2m+1)/log 3. These sit on the imaginary axis and play no role in the asymptotics.

**Saddle points that matter.** At t_m = t₀ + 2πi·m/log 3 (m ∈ ℤ):
- f(t_m) = e^{−2πi·m·log2/log3}·ρ, so |f(t_m)| = ρ at every m.
- Each saddle point contributes ρ^n·n^{−3/2}·c_m·e^{−2πi·m·nθ}.
- Their sum is the Fourier series of Φ({nθ}).

So the "explicit formula" the note asks for is the Fourier expansion of Φ, over saddle points that all lie on one
vertical line Re t = t₀. In that sense "RH" holds trivially for this f.

The jump in Φ makes c_m decay like 1/m (INFERENCE, consistent with the sawtooth).

**What this does to the note's reading.** The wobble is not an error term, and it is not tied to the continued fraction
of log₂3. It is a deterministic leading-order factor. The continued fraction only governs how evenly {nθ} visits the
circle.

## 5. Prime counts (VERIFIED, exact)

**Exact formula.** π(n) = 2^n·(S(n−1) − S(n)) = 2·N(n−1) − N(n), where N(n) is the number of surviving words.

**Which lengths carry primes (PROVED, one line).** π(n) > 0 iff the interval [(n−1)θ, nθ) contains an integer:
- the word must survive n − 1 steps;
- it must then drop on an even letter, with a = ⌈(n−1)θ⌉ < nθ.

So the lengths carrying primes form a Beatty sequence. π(n) = 0 for 442 of the lengths n ≤ 1200 (about 1 − θ =
36.9%). The note's "averaged over nearby lengths" hides this exact sparsity.

**The constant.**
- The note's constant (1−ρ)·B drops a factor 1/ρ. The correct leading form is ((1−ρ)/ρ)·B(n)·(2ρ)^n·n^{−3/2},
  averaged.
- Exact averaged ratios: 0.370, 0.386, 0.405, 0.412 at n ≈ 300, 600, 1000, 1190. They are still rising, like B.

## 6. Relevance to this project (INFERENCE)

This is the forward, almost-all side: Terras's theorem with sharp asymptotics. It cannot exclude a single exceptional
integer, as the note itself says, and it says nothing about the backward-tree minimum (MIN).

The one transferable lesson: in every 2-versus-3 counting problem, the "fluctuations" seen at finite n are
deterministic functions of {n·log₃2} at leading order. Fitting a constant hides them. This is worth checking in the
KL gap law 2 − λ_k ≈ 3.08/(k + 3.97) (Exp 11), whose residuals have never been tested against {k·log₃2}.
