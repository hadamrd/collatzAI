# Collatz Dirichlet series (orders 23, side track)

T(n) = n/2 or (3n+1)/2; for r ∈ [1, 2^k], m_r = number of odd steps in the first k; β_r = T^k(r)/3^{m_r}.

## 1. Z1: the identity Z_k(0) = −½ (4/3)^k (PROVED paper; VERIFIED exact, e318; not LEAN)
- **Shift law.** T^k(r + 2^k t) = T^k(r) + 3^{m_r} t. This is standard (Terras/Everett parity-vector periodicity). VERIFIED for 5000 random cases with k ≤ 20.
- Hence, for Re s > 1, Z_k(s) := Σ_{n≥1} T^k(n)^{−s} = Σ_r 3^{−m_r s} ζ(s, β_r) (Hurwitz). This gives the meromorphic continuation. The only pole is at s = 1, with residue Σ_r 3^{−m_r} = (1 + 1/3)^k = (4/3)^k, because r ↦ parity vector is a bijection onto {0,1}^k.
- **Value at 0.** ζ(0, b) = ½ − b, so Z_k(0) = 2^{k−1} − S_k with S_k = Σ_r β_r.
- **Recursion** (our proof, via the last step):
  - Write r = x + 2^k ε, with x ∈ [1, 2^k] and ε ∈ {0, 1}.
  - Then y = T^k(r) = T^k(x) + 3^{m_x} ε, so y/3^{m_x} = β_x + ε. Exactly one ε makes y odd.
  - If y is even, β_{k+1} = (β_x + ε)/2. If y is odd, β_{k+1} = (β_x + ε)/2 + 1/(2·3^{m_x+1}).
  - Summing: S_{k+1} = S_k + 2^{k−1} + (1/6)(4/3)^k, with S_0 = 1.
  - So S_k = 2^{k−1} + ½(4/3)^k and **Z_k(0) = −½(4/3)^k**.
- This is equivalent to the director's form S_{k+1} = (4/3)S_k + 2^k/3, given the closed form.
- Checks (e318): exact Fractions for k ≤ 14 (identity, residue, recursion). The wrong variant ζ(0, b) = −b fails for every k ≥ 1.
- **Reading.** The normalised value Z_k(0)/Res_k = −½ for every k. This is the Hurwitz "½ − mean" law, inherited class by class. It is an elementary identity, not a deep one.
- **Lean.** Deferred: this session already used its one Lean lemma. It is a good small target (finite sums plus a closed-form Hurwitz value, which may be absent from Mathlib; the finite-sum core S_k is pure ℚ).

## 2. Z1 prior art (searched 2026-12-21)
- Applegate–Lagarias, *Density bounds for the 3x+1 problem I, II* (Math. Comp. 64 (1995)): tree search and Krasikov inequalities for counting predecessors. They contain no Dirichlet series.
- Krasikov–Lagarias (x^{0.84} predecessor bound) is a secondary report only, not re-read.
- An unreviewed preprint (preprints.org 202511.1440, versions 1–6) applies a "Dirichlet transform" of the backward transfer operator, with a "zeta-type pole at s = 1". It claims a spectral-gap proof of Collatz. We treat it as unreliable, and it does not state our identity.
- **Not found:** Σ T^k(n)^{−s} as a Hurwitz combination, or the value at 0, in the sources searched. Lagarias's annotated bibliography has not been grepped yet (next).
- **Link to θ** (for the record): weighting branches by 3^{−s} gives P(even) = θ(s) = 1/(1 + 3^{−s}). So s = 0 ↔ θ = ½ (Tao's point) and s = 1 ↔ θ = ¾. b(s) = (1 + 3^{−s})2^{s−1} has b(0) = 1. This is ordinary thermodynamic formalism (pressure), with no further content.

## 3. Z2: strip edge of D(s) (e327, k ≤ 16; VERIFIED numerics, INFERENCE reading; 2026-12-21)
- **Exact tables.** N_k(m) = #T^{−k}(m) = N_{k−1}(2m) + [m ≡ 2 (3)]·N_{k−1}((2m−1)/3), periodic mod 3^k. With ν_k = N_k/(4/3)^k:
  - D_k(s) = 3^{−ks}Σ_r ν_k(r)ζ(s, r/3^k);
  - Δ_k(s) = D_k − D_{k−1} = 3^{−ks}Σ_r [ν_k(r) − ν_{k−1}(r)]ζ(s, r/3^k).
- **Checks.**
  - The Euler–Maclaurin Hurwitz matches mpmath to ≤ 2e−15.
  - The Hurwitz form matches brute-force Σ_{n≤2e6} T^k(n)^{−s} at s = 2 and 1.5, k = 3, 5, 7 (differences = the n > 2e6 tail).
  - Z_k(0)/(4/3)^k = −0.500000 for all k ≤ 16, as in §1.
- **Increments \\|Δ_k(s)\\|** (k = 12…16):
  - s = 0.5: 7.1e−3, 2.2e−2, 8.2e−3, 7.7e−3, 3.1e−3 (decaying, from 0.18 at k = 4);
  - s = 0.2: 1.0e−2, 1.8e−2, 4.3e−3, 5.8e−3, 1.5e−2 (erratic, no clear decay);
  - s = −0.1: 9.9e−3, 1.8e−2, 4.3e−2, 5.8e−2, 6.2e−2 (no decay);
  - s = 0: exactly 0 (the §1 identity, a first-moment cancellation);
  - s = −0.25: 0.057, 0.044, 0.43, 0.59, 0.49 (growing);
  - s = −0.5: 3.0, 1.2, 10.5, 16.4, 11.2 (growing).
- **Fluctuations of ν.** ‖ν_k − ν_{k−1}‖₂ = 3.2e−2, 2.5e−2, 2.1e−2, 1.8e−2, 1.5e−2 (k = 12…16), ratio ≈ 0.84 per level; the L¹ norm behaves the same. So δ ≈ 0.17–0.18, and the director's prediction gives σ₀ = −δ/log 3 ≈ −0.16.
- **Reading (INFERENCE).**
  - Up to k = 16 the increments do not converge anywhere in [−0.3, 0.2] except at s = 0, where they vanish identically. They do converge at s = 0.5.
  - So the numerical edge lies in roughly (0, 0.5), not ≈ −0.25. The data are too erratic to pin it (the increments oscillate by factors of 3–10 between levels).
  - The prediction σ₀ = −0.16 is **not supported** by these data. It is not killed either: a smoother estimator is needed, e.g. Δ_k(s)/s near 0 to remove the first-moment zero, or a windowed RMS over k.
  - Note on scale: the main term of Z_k(s) grows like b(s)^k with b(s) = (1+3^{−s})2^{s−1} < 4/3 for s < 1. Normalising by (4/3)^k (the s = 1 residue) is natural only near s = 1. The growth of the increments for s < 0 comes from the fine-scale fluctuation term multiplied by 3^{k\\|s\\|}.
- Next for Z2: a windowed RMS of Δ_k(s)/s, and k = 17–18 (memory permitting, 3^18 floats ≈ 3 GB per array). Z3 (two-variable) only after Z2 is pinned.
- **Smoother estimator, k ≤ 17 (e327 chunked; data/e327_k17.txt).** Windowed RMS over three consecutive k of \|Δ_k(s)\|/\|s\| (dividing by \|s\| removes the forced zero at s = 0). Last 8 windows (k ≈ 8…17):
  - s = +0.20: 0.21 → 0.049;
  - s = +0.10: 0.26 → 0.11;
  - s = +0.05: 0.30 → 0.17 (slow decay);
  - s = −0.05: 0.40 → 0.37 (flat);
  - s = −0.10: 0.46 → 0.56 (rising);
  - s = −0.20: 0.64 → 1.3;
  - s = −0.30: 0.90 → 3.4.
  - **CORRECTION to the reading above.** The edge is not "in (0, 0.5)": it sits at **σ₀ ≈ 0**, between −0.05 and +0.1 (INFERENCE, k ≤ 17).
  - This is inconsistent with the predicted −0.16, and with the director's "converges for s ≳ −0.25 (k ≤ 14)". Our increments at −0.2 and −0.1 grow over k = 12…17.
  - If it holds, the Dirichlet strip of D(s) closes at s = 0 ↔ θ = ½, the Collatz point. The killed "pressure kink at 0" would then need re-examination.
  - Caveats:
    - this is a decay rate read off ~8 noisy levels;
    - at s = 0 there is an exact first-moment cancellation, so behaviour near 0 is delicate;
    - the director's scratch computation used a different estimator (values, not increments).
  - **Needs a fresh review before any use.**

## 4. Z3 step 1: two-variable series Z_k(s,w) = Σ n^{−w}T^k(n)^{−s} normalized by b(s)^k (e328, k ≤ 22; 2026-12-21)
Setup. Write z = s + w and b(s) = (1+3^{−s})2^{s−1}.

**Exact structure (PROVED, elementary; VERIFIED).**
- On n = r + 2^k j, T^k(n) = t_r + 3^{b_r}j. Hence Z_k(s,w) = Σ_r 2^{−kw}3^{−b_r s}Σ_j (j+α_r)^{−w}(j+β_r)^{−s}, with α = r/2^k, β = t_r/3^b, 0 ≤ β − α < ½.
- This continues Z_k meromorphically in z with one simple pole at z = 1. Its **residue there is exactly b(s)^k**, since Σ_r 2^{−k}(2^k/3^{b_r})^s = b(s)^k. So b(s)^k is the right normalization *of the pole*.
- Checks:
  - the Hurwitz form agrees with brute-force partial sums to ≤ 8e−13 (z = 3, 3.5; k = 3, 5);
  - the wrong variant (dropping the (β−α)^m corrections) fails at 1e−7…1e−9;
  - control s = 0 gives R ≡ 0 (7e−15).

Measured R_k(s,z) := Z_k/b(s)^k − ζ(z), which is analytic at z = 1 (the finite part on the pole line).
- **s ∈ (−1, 0): the normalized series diverges for every z > 1 (PROVED, trivial).** All terms are positive, and the n = 1 term is T^k(1)^{−s} ≥ 1, while b(s) < 1 on (−1,0). So Z_k/b^k ≥ b(s)^{−k} → ∞. The cause is the trivial 1–2 cycle. Data: at s = −0.1, −0.3, −0.5, R_k(z = 1) grows 0.34 → 0.99, 0.67 → 2.5, 0.44 → 3.0 over k = 14…22, with a k-parity oscillation from T^k(1) ∈ {1,2}.
- **s > 0, z > 1: Z_k/b^k → 0, i.e. R_k → −ζ(z) (VERIFIED trend; the mechanism is INFERENCE).**
  - k = 22, z = 2 (−ζ(2) = −1.645): R = −1.636 (s = 1), −1.601 (0.75), −1.447 (0.5), −1.103 (0.3), −0.441 (0.1).
  - Each fixed-n term tends to 0, since (n/T^kn)^s ≤ n^s and b > 1. The pole's mass escapes to n ≍ 2^k.
  - Heuristic: small residues have *typical* parity vectors, whose normalized weight is e^{−kD(s)} with **D(s) = log cosh(s·ln3/2)** ≈ s²(ln 3)²/8. Hence the convergence rate is ≈ D(s): 0.0015, 0.014, 0.037, 0.083, 0.144 at s = 0.1, 0.3, 0.5, 0.75, 1. This is consistent with the order of the curves, but the rate is not fitted. D(1) = log(2/√3) is the Collatz drift, by the identity cosh(ln3/2) = 2/√3.
- **On the pole line z = 1, s > 0: the finite part diverges linearly.** dR/dk at k = 22 is −0.06, −0.19, −0.28, −0.36, −0.42 for s = 0.1, 0.3, 0.5, 0.75, 1. The naive heuristic slope is −log 2 = −0.69, which is wrong. The slope looks like a large-deviation (pressure-type) function of s; not analysed.
- **z < 1: diverges** for every s ≠ 0 (e.g. s = 1, z = 0.5: ×1.26 per level).

**Verdict on the prediction (orders 23).**
- Under the b(s)^k normalization there is **no positive-width strip around the pole line for any s ≠ 0**:
  - s < 0 diverges on both sides (trivially, via the cycle);
  - s > 0 converges only on z > 1, and only to the trivial limit 0 (b^k is the pole's scale, not the regular part's);
  - the line z = 1 itself diverges.
- So "positive width for s ≠ 0" is **not confirmed**, and the kill ("width positive and smooth through 0") is **not met** either.
- What does close at s = 0 is the *rate* D(s) ∝ s² at which the bulk normalization takes over (INFERENCE). It closes because the trivial cycle and typical trajectories have odd-step frequency ½ = the b(s)-tilted frequency only at s = 0.
- Reading (INFERENCE): the two-variable series is governed by the 1–2 cycle and by large deviations of parity vectors. Its k-limit at the pole scale carries no information beyond D(s). A meaningful "strip" would need a w-dependent normalization (the growth rate of Z_k off the line, a pressure), which is the next thing to compute if Z3 continues.
- Status: to be reviewed.

**Review of §4 (fresh agent, 2026-12-21; independent mpmath continuation agrees with R() to ≤ 5e−15 at 9 of 10 (k,s,z) points, including z = 1 and 0.75, and to 1.4e−10 at the tenth, z = 0.25).**
- Shift identity: CORRECT (exact check, k ≤ 14). The bound sharpens to 0 ≤ β − α ≤ 1/6, since β − α = Σ_i 3^{−i}2^{k_i−k}.
- **CORRECTION (pole).** "One simple pole" holds only for Re z > 0. The m ≥ 1 terms put poles at z = 1 − m; at z = 0 the residue is −sΣ_r wt_r ε_r ≠ 0.
- **CORRECTION (scope of the s < 0 claim).** Positivity proves divergence only for z > 1. The finite part on z = 1 and the continuation at z < 1 for s < 0 are numerics only (e.g. s = −0.5, z = 0.5 is not monotone in k). "Diverges on both sides (trivially)" is withdrawn.
- **Partial proof for s > 0 (PROVED, reviewer; elementary).** Since β ≥ α, Z_k/b^k ≤ (Σ_{r ≤ 2^k} r^{−w})/b^k + 2^{k(1−z)}ζ(z) → 0 for z > z₀(s) = 2 − log₂(1+3^{−s}) (z₀ = 1.077, 1.343, 1.585 at s = 0.1, 0.5, 1). Only 1 < z ≤ z₀(s) is open.
- **CORRECTION (rate; the D(s) heuristic is WRONG).**
  - For z > 1 + s, 2^{−s} ≤ Z_k ≤ ζ(w), so Z_k/b^k decays at exactly **log b(s) ≈ 0.144·s**: linear at s = 0, not quadratic.
  - Measured rates at z = 2 (k = 22): 0.0158, 0.0559, 0.107, 0.265 for s = 0.1, 0.3, 0.5, 1, against log b = 0.0159, 0.0567, 0.109, 0.288.
  - The heuristic missed that small n sit in the 1–2 cycle, where T^k(n) = O(1).
  - The sentences "what does close at s = 0 is the rate D(s) ∝ s²" and "rate ≈ D(s)" are withdrawn.
- **CORRECTION (verdict depends on the normalization).**
  - Under b(s)^k: no positive-width strip (fair).
  - With no normalization, Z_k(s,w) tends (period 2 in k) to the cycle series L(s,w) = Σ_n n^{−w}c_n, with c_n ∈ {1, 2^{−s}} set by the parity of n's stopping time. It converges for w > 1, i.e. z > 1 + s, at distance |s| from the pole line: a strip that is positive for s ≠ 0, closes at s = 0, and has a kink there.
  - **This limit is CONDITIONAL on every n reaching the 1–2 cycle (i.e. on the Collatz conjecture itself; known only for finite ranges).** A divergent orbit or another cycle would change it. It is also *trivial* given that assumption: it comes from the change of variables w = z − s plus the cycle. So it carries no information about Collatz and must not be read as evidence for anything.
  - Numerics (trend only, k ≤ 22): s = 0.5, z = 2 climbs toward L (2.13 → 2.19 vs L = 2.32, even k). The reviewer's scratch scripts are c1–c4.py.
- **Net (Z3 step 1).** The director's "strip closes at s = 0" is reproduced only in this conditional, trivial form, and is not met under the b(s)^k normalization. Recommend parking Z3 unless the director has a different normalization in mind.
