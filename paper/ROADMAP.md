# Roadmap: the counting side of Collatz via the Krasikov–Lagarias system

**Status labels**
- **LEAN**: machine-checked; standard axioms only, no sorry.
- **PROVED**: complete paper proof, in `kl_limit_theory.md`.
- **VERIFIED**: numerical, with controls.
- **COND**: proved given a named hypothesis.
- **CONJ**: conjecture.
- **DEAD**: refuted or abandoned.

Nothing here is a proof of the Collatz conjecture.

## 0. The goal and why this route

- **G (the target, open).** π_a(x) ≥ x^{1−ε} for every ε > 0. That is, almost all numbers up to x, in the polynomial
  sense, have orbits reaching a.
- **Known (SOURCED, Krasikov–Lagarias 2003, Thm 2.2).** If the system L_k(λ) is feasible, then π_a(x) ≥ x^{log₂ λ}.
  The best published exponent is 0.84.
- **Reduction.** G ⇐ **KL-conj: λ_k → 2** (λ_k is the largest feasible λ at level k).

## 1. Dependency tree

```
G  ⇐  KL-conj (λ_k → 2)  ⇐  (MIN): no 3-adic root has an exponentially thin backward tree      [Thm 13, PROVED]
                              i.e. the minimum of the level-n stationary density decays slower than g(λ)^{-n}
                              ⇑ [current work]

side branch (upper tail of the density; NOT needed for KL-conj):
      L²-THEOREM (d_λ ∈ L² for λ < λ_sym)  ⇐  Thm 9 (COND)  ⇐  (H) reflection decorrelation  (parked)
      at θ = ½ (the critical point): sup s_k < ∞  ⇐  H_Ψ,trunc  [reduction PROVED, LEAN psi_bound; VERIFIED m ≤ 17]
                                    (items 151–174: sigma_status.md; near-T₁ structure partly PROVED in CrossSep.lean)
                                    (items 176–185: both neighbourhood rates — near-T₁ depth and identity envelope — decay per 3-adic digit at 1 − θ² [INFERENCE, pre-registered at 0.6, 0.7]; decoupled identity envelope sum ≈ 0.96 < 3/2 at ½ [INFERENCE])
```
**Note (2026-12-19).** The sup s_k / s_k → σ work (items 56–185) is on this **upper-tail side branch**. It is not on the (MIN) path to G. It was pursued as the overnight queue's line; it does not advance KL-conj.

**Reorientation (2026-11-30).** Theorem 13 removes the min over lifts from the KL system. KL-conj is governed by the
*lower* tail of the stationary density only. The −1 spike, L² and (H) concern the upper tail: they are a side branch.
CONJ A (too strong, probably false) and CONJ B (awkward) are both replaced by (MIN).

**Stepanov program (2026-12-15).** `stepanov_program.md`: dictionary of Collatz analogues, and Theorem 19. The predecessor
count is a Weil-shaped point count N ≈ mean·σ_κ·(1+E). Stepanov-type tools address E, which looks tame. The hard factor
σ_κ (the "singular series") is (MIN) again. This confirms (MIN) as the bottleneck from an independent direction.

**Syracuse form + literature (2026-12-15, overnight).** `syracuse_tilt.md`. (MIN) restated: δ_q = 0 (subexponential
least atoms of the Geom(q) Syracuse law) for q ∈ (1/2,1) suffices for G (Thm 21, Cor 21′). Exp 41: least atoms decay
polynomially at every λ tested (exponent 0.18 at λ = 1.6 up to 0.70 at λ = 2). Literature (SOURCED, unrefereed):
El Jaouhari (Zenodo, Oct/Nov 2026) claims, with a Lean development, a *uniform* floor at q = 1/2 (CONJ A analogue) and a
linear predecessor count; rstation.ai paper 14 claims λ_k → 2 conditionally on it. Our data force ℓ ≤ 0.0469 there.
Auditing that Lean repo is the highest-value verification task (needs user go-ahead).

**Separate branch: cycles.** `cycles_stepanov.md` treats cycles as divisibility of one algebraic integer by β − 3 in
ℤ[2^{1/k}] (Prop 17). There it is shown that the Stepanov/RH template, applied honestly, lands on Baker's method, and
that running a cycle m times gives no tower (Obs 18). WOUNDED; it does not interact with (MIN).

## 2. Established results (in logical order)

| # | Statement | Status | Where |
|---|---|---|---|
| T1 | Terras: same t-step parity vector ⇔ congruent mod 2^t; spacing lemma | LEAN | `experiments/lean/Terras.lean` |
| L1 | Index bijections behind KL's system | PROVED | `kl_limit_theory.md` Lemma 1 |
| P2 | Mass identity: feasibility ⇒ g(λ) ≥ 1, with g(2) = 1 | PROVED | Prop 2 |
| **T3** | **λ_k < 2 for every k**: no single finite KL level reaches exponent 1 (exponents arbitrarily close to 1 would need λ_k → 2, a limit statement) | **LEAN** | `KLTwo.lean`; translation validated (Exp 11) |
| P4 | KL system = stationarity of a 3-adic Markov chain Q, with the average over lifts replaced by the min | PROVED | Prop 4 |
| **P5** | **−1 singularity**: d_n(−1) ≥ (3/2)^{n−1}, derived from stationarity | **LEAN** | `KLSingularity.lean`; Exp 15 |
| O | The isometric move is an odometer (single 3^n-cycle) | LEAN | `Odometer.lean` |
| P6 | Energy recursion: E_n/E_{n−1} = 3(p₂²+p₃²)/(1+p₁²−2p₁κ_n), exact | PROVED, VERIFIED to 1e-9 | Prop 6; Exp 17–18 |
| — | λ = 2 is the exact L²-critical point (p₁² + 3p₂² + 3p₃² = 1) | PROVED (algebra), VERIFIED | Prop 6 |
| T7 | Block-collision identity ‖f_n‖² = r‖f_{n−1}‖² + O_{n−1}; L² ⇐ sup O < ∞ | PROVED, VERIFIED to 1e-14 | Thm 7; Exp 23 |
| P8 | Haar-mass conservation ⇒ no majorant/LP certificate for L²; must use cancellation | PROVED (core) + INFERENCE | Prop 8 |
| P9 | 3-fold symmetry ⇒ κ_n ≤ (K_sym S₀ + c_N)/(S₀ − c_D), with K_sym = p/(1−p+p²) | PROVED; core LEAN | Prop 9; `KSym.lean`; Exp 24 |
| **T9** | **d_λ ∈ L² for λ < λ_sym = 1.9392, given (H)** | **COND** | Thm 9 |
| L10 | Exact recursion for reflection-type correlations | PROVED, VERIFIED to 6 digits | Lemma 10; Exp 25 |
| L11 | No structural (T-orbit) feed into C(2y+1); exponentially small at finite level | PROVED | Lemma 11 |
| O12 | 2y+1 correlation is the −1 spike; rate 3p₃²/r < 1 | PROVED (rate), VERIFIED (localisation) | Obs 12 |
| — | KL system = game against a digit-choosing adversary; λ_k = min over policies of a linear threshold | VERIFIED (Perron root 1 to 1e-9) | Exp 27 |
| **T13** | **KL without the min**: {ρ_min > 1} ⊆ ⋃_k{L_k(λ) feasible} ⊆ {ρ_min ≥ 1}, ρ_min = growth rate of the thinnest 3-adic backward tree | **PROVED; abstract core LEAN** | Thm 13; `MinTree.lean`; Exp 28 |
| L14–16 | Reverse Hölder on every ball; negative-moment form of (MIN); exact sibling relations | PROVED; VERIFIED | Lemmas 14–16; Exp 29 |
| L19a | Predecessors with word v ↔ one residue class mod 3^k; positivity automatic; words unique | **LEAN** | `Fibre.lean`; `stepanov_program.md` |
| **T21** | **Syracuse-form tree argument**: (H) at one level ⇒ π_a(X) ≥ (X/Ka)^{log₂λ}; hence G ⇐ δ_q < log G(1/q) ∀q∈(1/2,1) | **PROVED; cut-set core LEAN** | `syracuse_tilt.md`; `CutSet.lean`; Exp 42 |
| P22–23 | λ-weighted predecessor sums = G(λ)^n·(Geom(1/λ) Syracuse law), exact; tilt form; least atoms supermultiplicative | PROVED | `syracuse_tilt.md` §2 |
| O24 | Thin atoms of Tao's law are long-word atoms (β ≈ 2.77 > α); atoms with β < α are heavy | VERIFIED (n = 12) | Exp 41; §5 |
| P25 | S_λ(n,x) ≥ min(1, 3^nν_{1/2}(x)) for λ ≤ 2; exponential tilt gain off a 3^{(1−θ)n}-sparse set of critical-length atoms | PROVED (counting) | `syracuse_tilt.md` §5 |
| P28′ | max Lmin_n ≤ (163/76)n + C (m=12 game certificate); integer form: n-odd-step predecessor ≤ C·x·1.474^n | PROVED, computer-assisted (abstract iteration lemma LEAN; operator check Python e52; reduction on paper) | `syracuse_tilt.md` §9; e49 |
| O29 / CONJ M | Lmin = Lagarias–Weiss BRW (γ = 41.6776 ⇔ η* = 1.64179); doubly-exponential upper tail ⇒ max Lmin = η*n + O(log n)? | VERIFIED identity / SPECULATION | `syracuse_tilt.md` §9; e48 |
| P28‴ / L30 / O31 | block-game certificate 175/82 = 2.1341; child ladder c→4c+1 (LEAN `Ladder.lean`); covering = tropical iteration of 3-adic Zech log (only dlog₂ k is chaotic) | PROVED computer-assisted / LEAN / VERIFIED+INFERENCE | `syracuse_tilt.md` §10; e50 |
| P28⁗ | max Lmin_n ≤ (90/43)n + C = 2.0930n (m=15, Zech-form game); fitted v_m ≈ η* + 1.745/√m | PROVED computer-assisted / SPECULATION (fit) | `syracuse_tilt.md` §14; e55 |
| P28⁵ | max Lmin_n ≤ (27/13)n + C = 2.0769n (m=16, exact eigen-chain F^13 V = V + 27); exact v_m table m = 2..16 | PROVED computer-assisted (soundness LEAN via `cover`; finite check Python e56) / VERIFIED (values) | `syracuse_tilt.md` §16; `covering_note.md` |
| **T32** | **Kernel-checked covering** (rate itself known and beaten: Applegate–Lagarias 2003 give 29/14): ∀ x (3∤x) ∀ n, a backward Syracuse chain of cost ≤ 21 + 11⌊n/5⌋, i.e. an n-th ancestor y ≤ 2²¹·x·1.532ⁿ; generic soundness `cover`; `Good.lift` (v_{m+1} ≤ v_m); also 12/5 (m=6), 9/4 (m=8) | **LEAN** (end to end, `decide +kernel`, standard axioms; wrong-certificate control rejected); re-checked by an independent second kernel (nanoda): m = 6, 8, 10 all PASS | `covering_note.md`; `syracuse_tilt.md` §20; `CoverCert.lean`; e58 |
| — | A linear toy model with the same self-similarity has an exponentially thin point, so (MIN) needs the ×2/+1 arithmetic | VERIFIED | Exp 31 |

## 2b. Parallel line (2026-12-05): parity bits as Boolean polynomials (`parity_polynomials.md`)

| # | Statement | Status | Where |
|---|---|---|---|
| A | k-th parity bit has GF(2) degree exactly k (w_k odd for k ≥ 2) | **LEAN** | `ParityDegree.lean` `w_odd` |
| B | Exact frequency recursion Ẑ_K(θ) = Ẑ_{K−1}(θ) + Σ_b C_b Ẑ_{K−1}((θ+b2^{K−1})/3) | PROVED, VERIFIED 1e-14 | Exp 34 |
| — | 3-adic correlations √-small; archimedean peaks at (3^j±1)/2 of size ≈1/K (K ≤ 22) | VERIFIED | Exps 33b, 36, 37 |
| C | Σ_{r<2^K}(−1)^{T^K r} > 0 and ≍ 2^{K/2}; exact recursion LEAN (`β_succ`); mechanism: window effect at ⌈δ⌉ ≡ 2 mod 6; size ⇐ Tao-type 3-adic decay | CONJ (K ≤ 27) | Exps 38–40 |
| — | Peak decay rate: 1/K or e^{−cK}? (controls how far beyond log₂N parities can be shown balanced) | OPEN | |

## 3. Open nodes

| Node | Statement | Evidence | Status |
|---|---|---|---|
| T33 | Sibling ladder: c_{a+2} = m²c_a + (m²−1)/3; for m = 2, c ↦ 4c+1 is a full cycle mod every 3^n; v₃(m²−1) ≥ 2 ⇒ empty fibres (Exp 67) | **LEAN** (`LadderCycle.lean`) + VERIFIED | LOG 2026-12-17 |
| T34 | Finite archimedean traps: toys (m = ±1) have finite rational closures whose finite-matrix rates equal their exact exponential thinness (0.4940, 0.5845, 0.3524); Collatz has NO finite closed set of unit rationals (Exp 68/69) | **LEAN** (`NoTrap.lean`) + VERIFIED | LOG 2026-12-17 (cont. 2) |
| T35 | L² criticality: tilted family w_a = θ^a has S_n ≥ A S_{n−1}, A = 3(1−θ)/(1+θ); A = 1 exactly at θ = 1/2 (Collatz), S_n grows linearly there (slope ≈ 0.31), exponentially for θ < 1/2, bounded for θ > 1/2 (Exp 71) | **LEAN** (`DiagL2.lean`, modulo bijectivity checked numerically) + VERIFIED | LOG 2026-12-17 (cont. 3) |
| T36 | Phase-diagram edges on Tao's law itself: Σ_x p_n(x)^q ≥ (Σ_a P(a)^q)^n for integer q (thin side of Conjecture R), branch bijectivity mod 3^n, Σ4^{−a} = 1/3; Rényi→Shannon thin edge (min/mean ≤ A_s^{N/s}, s < 1) | **LEAN** (`PhaseEdgesQ/Series/Renyi.lean`; `syr` definition validated against Tao's mod-9 table) | `phase_diagram.md` Stage 1 |
| T37 | Conjecture R (L^q ⇔ H_q > log p) for q > 1, p = 3, 5, 7 | VERIFIED numerics, NOT REFUTED (INFERENCE) | `phase_diagram.md` Stage 2 |
| T38 | θ = 1/2: S_n − S_{n−1} = 3Σ_{d≥1}4^{−d}Γ_{n−1}(d) (general θ: S_n = A₂[S_{n−1} + 3Σθ^{2d}Γ]); dichotomy: S_n → ∞ unconditionally, and linear growth if μ is not singular (no least-atom hypothesis) | PROVED (paper) + identity VERIFIED (3 values of θ) + algebraic core **LEAN** (`LadderL2.lean`) | `phase_diagram.md` 1c; LOG 2026-12-18 (night, cont.) |
| T39 | Half ladder on Tao's law: p_n(2x) ≤ 2 p_n(x) (i.e. (×2)_*μ ≥ ½μ), finite-alphabet form with L+1 | **LEAN** (`syr_half_ladder`, `syr_mono_L` in PhaseEdgesQ.lean) + VERIFIED (e81; control fails) | LOG 2026-12-18 (night, cont.) |
| U (I22) | Arithmetic tree ≥ as uniform as the independent LW tree at the extremes (U ⇒ M and MIN) | Exp 62b exact (min-cost tail 2–3 orders lighter), Exp 63 Chernoff (min mass 4–8× heavier) | SPECULATION, new |
| **(MIN)** | min over 3-adic roots of the level-n density decays slower than g(λ)^{−n} (e.g. subexponentially), for every λ < 2. Syracuse form: δ_q < log G(1/q) for q ∈ (1/2,1) | min d_n decays slower than 1/n for n ≤ 12 at λ = 2; Exp 41: g_n(q) ~ n^{−c}, c = 0.18–0.70, n ≤ 13/14 | CONJ, **current work**; implies KL-conj (Thm 13) and G (Thm 21). Uniform q = 1/2 floor claimed by El Jaouhari (unverified) |
| (H) | Cross-branch correlations under the reflection maps ψ_m = σ₂h^mσ₃⁻¹ (dominant: 2y+1) stay below η₀(λ) | measured 10–60× below the tolerance, and decaying | CONJ, parked (side branch: only needed for L²) |
| CONJ B | The truncated stationary density is KL-feasible for every λ < 2 at large k | KL vector ≈ d_k (log-corr 0.996); the deviation sits near −1 | CONJ, superseded by (MIN) |
| KL-conj | λ_k → 2 | Fit 2 − λ_k ≈ 3.08/(k+3.97), k ≤ 14 | CONJ (KL 2003) |

## 4. Dead ends (do not revisit without a new idea)

| Idea | Why dead | Where |
|---|---|---|
| ~~CONJ A: density bounded below~~ | NOT dead: moved back to UNDECIDED on 2026-12-01 (deep search shows very slow decay) | LOG 2026-12-01 |
| d ∈ L^p for p < 2.7 at λ = 2 | Wrong: E_n flat, so d ∉ L² | Retracted in Prop 5 |
| Operator-norm contraction of the level map | Norms grow with n; maximizers are delocalized, true details sparse | Exp 21–22 |
| Residue κ − p₁ localized at −1 | It follows the energy cloud instead | Exp 20 |
| Sup-norm or LP closure of the correlation transfer | Blocked by Prop 8 | Prop 8 |
| Cycle-side Fourier/major-arc route | Equivalent to Tao 2011; no new leverage | `ideas.md` I2, I3 |

## 5. Current work plan for (MIN)

**What must be shown.** For every λ < 2 there is n with min over m ≡ 2 (mod 3), m mod 3^{n+1}, of (L_λ^n 1)(m) ≥ 1.
Equivalently the minimum density loses less than a factor g(λ) ≈ 1 + 0.156(2−λ) per level.

**Known facts.**
- Any single n is a finite computation, and it is KL at finite level in disguise. A proof must work across all scales.
- The thinnest roots are all ≡ 5 mod 9, are not small rationals, and lose less and less per level (Exp 28b).
- Sibling protection: children A and 2A+1 are never both in the dead class 5 mod 9 (PROVED, elementary).

**Progress (2026-12-01).**
- Lemma 14 (reverse Hölder on every ball), Lemma 15 (negative-moment form), Lemma 16 (sibling relations): PROVED.
- Control: a linear toy model with the same self-similarity FAILS (MIN) (Exp 31). So the proof must use ×2 against +1.
- Break attempt (plan step 4): deep beam search to n = 31 found no exponentially thin root (Exp 30).
- CONJ A (positive infimum) is UNDECIDED again; the earlier "probably false" is withdrawn.
- Failed: soft two-scale argument; Hölder recursion for negative moments; fixed-depth relation arguments.
- **Sharpened target (EQ):** in every fibre F_g(a) ≡ x₀ mod 3^g, the next digits of Tao's offset map are
  equidistributed on average over g. This is the quenched form of Tao's annealed Fourier decay.

**Next.**
- Measure (EQ) directly: imbalance η_g along the thinnest roots found by Exp 30 (is Σ η_g convergent?).
- Read Tao 2019 §5–7 for what transfers from annealed to quenched; check the Applegate–Lagarias tree papers.

**Original plan.**
1. Describe the thin roots: find the recursion satisfied by the minimiser (which descendants must themselves be thin).
2. Turn sibling protection into a multi-scale inequality: a root that is thin at level n forces some descendant to be
   *thick*, and thick descendants feed back with weight bounded below.
3. Aim first for a weak quantitative statement: min d_n ≥ n^{−A} at λ = 2, or δ(λ) ≤ c·(2−λ) with c < 0.156.
4. Break attempts: search for 3-adic roots built digit by digit (greedy adversary) with a definite loss per level.

**Progress: the doubling route (items 203–207, 2026-12-19; `doubling_route.md`).**
- m_{2k} ≥ R_k·m_k with R_k = min_x f_{2k}(x)/f_k(x mod 3^k). A uniform R_k ≥ c gives a polynomial floor (LEAN `Doubling.lean`). R_k ≥ k^{−A} is still enough for δ_q = 0.
- Exact operator form (S1): R_k = min_{x̄,t} (P_{x̄}f_k)(t), a quenched average of f_k over the affine images of t under the backward words compatible with x̄ (PROVED; VERIFIED to 8e−7).
- Data (VERIFIED, k ≤ 8): R_k flattens at ≈ 0.26 (q = 0.55) and is flat at ≈ 0.44 (0.6); it rises to 0.86 (0.7); at ½ it decays like k^{−0.45}. So the data favour DI(q): R_k ≥ c(q) > 0, with c(q) ↓ as q ↓ ½.
- Reduced to the missing lemma ML(q) ("no conspiracy" of affine images into the thin set). The L²→L^∞ step is where the obvious argument fails.
- **Items 208–212.**
  - Shift-Harnack / Corollary U (PROVED; LEAN `ShiftHarnack.lean`): compatible words never put more than 1/(1+q²+q⁴) of their weight on non-units.
  - R_k is attained at the heavy spike −1 / −1/2 (VERIFIED). Hence the reduction (PROVED): m_{2k} ≥ min(R♭_k(θ), θ·u(q))·m_k, where R♭ is the doubling ratio over thin parents f_k(x̄) ≤ θ.
  - **Current open target: DI♭(q), R♭_k(θ) ≥ c(q) for q ∈ (½, 1).** It is VERIFIED flat (≈ 0.64) at q = 0.6 for k ≤ 8.
  - Meta-lemma (PROVED): any proof must use a number of outer letters proportional to the inner window.

**Side-branch status (item 195, 2026-12-19).**
- The s_k/σ side branch (items 56–194) has reached **diminishing returns**.
- Its best output is an INFERENCE, not a proof: for geometric weights, the identity-envelope and near-T₁ amplitudes decay per 3-adic digit at 1 − θ². That was pre-registered and held at 0.6 and 0.7. The decoupled envelope sum is ≈ 0.96 < 3/2 at ½.
- Items 187–194 mostly falsified candidate mechanisms:
  - the loop share, which breaks for p₂-dominant weights;
  - the unwinding (only ≈ 72% loop);
  - walk mixing;
  - the max of the translation shells, which is stationary at u → ±1/4.
- A proof of its GAP (i), a uniform-in-c bound E(d) ≤ C(1 − θ² + ε)^d, would need a cancellation estimate on the overlap between the walk weights and the shell profile. Nothing in hand points to one.
- Even if proved, it would give sup s_k < ∞ at θ = ½ (upper tail only), and **it would not advance (MIN), KL-conj or G**.

**Open (MIN)-path items, in this file and in LOG:**
- (a) Exp 32's (EQ) imbalance η_g is unresolved beyond level 12. It needs an evaluator with depth > 40; it is compatible with η ≈ 1.3/n.
- (b) Step 3 of the plan above: a weak quantitative floor, min d_n ≥ n^{−A} at λ = 2. Exp 41 measures exponents 0.18–0.70 but nothing is proved.
- (c) Steps 1–2: the recursion of the minimiser, and the multi-scale sibling-protection inequality.
- (d) The El Jaouhari audit is done: leanchecker passed 390/390 and a replication report was drafted, not sent. Using its q = ½ floor claim on the (MIN) side is blocked on the user's go-ahead for any contact.
- The queue was redirected to (MIN) on 2026-12-19 (the user asked for autonomous driving): see the doubling route above.

## 5b. Parked: work plan for (H) (side branch, L² only)

**Progress (2026-11-30).**
- Steps 1–3 are DONE:
  - Lemma 10: exact recursion, VERIFIED to 6 digits (Exp 25);
  - Lemma 11: no structural feed, PROVED;
  - Obs 12: spike mechanism, rate 3p₃²/r < 1 PROVED, localisation at −1 VERIFIED.
- Step 4 is OPEN. The absolute-weight closure fails (≈ 1.13 at λ = 1.8, the Prop 8 phenomenon again), so the non-local
  R/O correlations must be shown to cancel.
- The general "local energy at the fixed point" picture is REFUTED (Exp 26: Spearman ≈ 0).
- (H) now splits into two parts:
  - **(H-spike)**, ψ = 2y+1: a local problem at −1. Rate proved; localisation verified. **Next target.**
  - **(H-generic)**, the other ψ_m: small, unstructured correlations (≈ 10⁻³). Needs an equidistribution/mixing theorem
    for ν under affine maps. This is the hard core.
- Some form of (H) is unavoidable: without cross-branch information W(λ) > 1 for all λ.

**Original plan:**

1. **Exact recursion.** Write the correlation C_n(ψ) of an R-type map (multiplier ≡ 2 mod 3) in terms of level-(n−1)
   correlations:
   - same-branch terms → R-type maps (weights 3p₂², 3p₃²);
   - cross-branch terms → O-type maps (multiplier ≡ 1), which include the structural T-orbit maps.
2. **Verify** the recursion numerically. Decompose C_n(2y+1) into its sources.
3. **Identify** whether structural (T-orbit) correlations ever feed the R-family. If they do, that is the floor on (H);
   if they don't, R-correlations should contract.
4. **Bound** the R-family with a weighted sup norm (weights adapted to each map), aiming at η_n ≤ η₀.
