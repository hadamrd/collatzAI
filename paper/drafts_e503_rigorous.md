# Rigorous float64 version of the e503 cover (Theorem 10.7 of e1_theory §10.5–10.6) — e535

Draft, 2027-01-02. Code: `experiments/e535_noMerge_rigorous.py` (e503 unchanged). Route A of the task: a proven a-priori
floating-point error bound for every quantity in a cell's acceptance test, with everything that is cheap done in exact
rationals instead. Status: DRAFT (derivation below, not yet reviewed by a fresh agent).

## 1. What is certified

Reduction (e1_theory §10.4): a merge at s gives 1 + G_u = s^d(1 + G_v), d ≥ 1, with G in
Ω₀(s) = {Σ_{k≥1} 3^{−k} s^{r_k} : r strictly increasing, r_k ≥ k, finite}, |G| ≤ ρ(|s|), ρ(R) = R/(3 − R).
- d ≥ 3: (1 − ρ(R)) > R³(1 + ρ(R)); the left side decreases and the right side increases in R, so the exact rational
  check at R = RB = 751/1000 (the largest outer radius any run uses) covers every cell. (At 3/4: 2/3 > 9/16.)
- d = 1, 2, per polar cell C = [a0, a1] × [t0, t1] (float endpoints; subdivision at float midpoints, so the children
  partition the parent exactly as real sets). Put R = a1 (≥ |s| on C), c = the float centre (see §3; |c| ≤ a1 checked
  in exact rationals, so the segment [c, s] stays in the disk of radius R), δ ≥ sup_{s∈C}|s − c| (proven, §3).
  The cell is accepted for d if either
  - **(disk, exact rationals)** |1 − c^d| > dδR^{d−1} + ρ(R)(1 + R^d), checked as |1 − c^d|² > X² in `fractions`.
    Valid on C: |1 − s^d| ≥ |1 − c^d| − dδR^{d−1} and ρ(|s|)(1 + |s|^d) ≤ ρ(R)(1 + R^d); so the disks
    D(1, ρ(|s|)) and D(s^d, |s|^d ρ(|s|)) are disjoint at every s in C.
  - **(direction, float DP + proven error)** for some float complex w with |w| ≤ W := 1 + 2^{−48} (checked exactly),
      Fr(m_f) − E_d − W·tail(R)·(1 + R^d) − W·δ·P_d(R) > 0   (evaluated in `fractions`),
    where m_f is the float64 value of −[Re w + DP(w) + Re v + DP(v)], v = fl(−w·c^d), and E_d is the bound of §2 on
    |m_f − m(c, w)|, m(c, w) := −[Re w + DP*(w) + Re(−wc^d) + DP*(−wc^d)] computed exactly (DP* = exact truncated DP
    at the point c).
  Validity at s ∈ C. H1(s) := sup_{G∈Ω₀(s)} Re(w(1 + G)), H2(s) := sup_{G∈Ω₀(s)} Re(−w s^d(1 + G)). A merge forces
  H1(s) + H2(s) ≥ 0. Split an admissible sequence into its prefix with k ≤ 40 and r_k ≤ 80 (a prefix, since r is
  increasing; it is admissible, so its sum is ≤ DP*) and the rest: the j-th remaining term with k > 40 is
  ≤ (|s|/3)^{40+j}, the j-th with k ≤ 40 < 80 < r has k ≥ j and r ≥ 80 + j; hence the rest is ≤ |multiplier|·tail(|c|),
  tail(R) = (R/3)^{41}/(1 − R/3) + R^{81}/(3 − R) (sharper than e503's R^{81}/2; increasing in R).
  Perturbation c → s (same w): |G_s − G_c| ≤ Σ 3^{−k}|s^{r_k} − c^{r_k}| ≤ δ Σ_k 3^{−k} M_k = δS(R),
  M_k = sup_{r≥k} rR^{r−1}; and |(−ws^d)(1 + G_s) − (−wc^d)(1 + G_c)| ≤ |w|δ[dR^{d−1}(1 + ρ(R)) + R^d S(R)]. So
  H1(s) + H2(s) ≤ −m(c, w) + |w| tail(|c|)(1 + |c|^d) + |w| δ P_d(R), P_d(R) = S + dR^{d−1}(1 + ρ) + R^d S,
  and m(c, w) ≥ m_f − E_d. The acceptance inequality makes the right side negative.
- S(R) in closed form (exact rational; no truncation constant): rR^{r−1} is nonincreasing for r ≥ R/(1 − R), so with
  K0 = max(3, ⌈R/(1 − R)⌉), M_k = kR^{k−1} for k ≥ K0 and M_k = max_{k≤r≤K0+1} rR^{r−1} for k < K0;
  S = 3/(3 − R)² + Σ_{k≤K0} 3^{−k}(M_k − kR^{k−1}). (S(0.75) = 0.842593; brute-force check in `--selftest`.)
  P_d here is per d (e503 used max over d; both valid).

## 2. The floating-point error bound E_d

Model: IEEE-754 binary64, round to nearest, u = 2^{−53}, fl(a ∘ b) = (a ∘ b)(1 + ε), |ε| ≤ u, for +, −, ×;
γ_n = nu/(1 − nu). No underflow: every term is ≥ 3^{−40}·0.6^{80} ≈ 1e−37 in modulus or exactly 0, far above 2^{−1022}.
Every float op in the DP is a single numpy ufunc or Python float op (x86-64 SSE2; no x87, no fusion across ufunc calls).
Inputs are exact: c and w are float complex numbers and are *the* points at which the exact certificate is stated
(the distance from the ideal polar centre goes into δ, §3; |w| enters only through W). max is exact.

1. **Powers.** p_0 = 1, p_r = fl(p_{r−1}·c) (Python complex multiply). For a complex product, with or without FMA,
   each component has error ≤ γ_2(|ac| + |bd|) resp. γ_2(|ad| + |bc|), so |fl(xy) − xy| ≤ √2γ_2|x||y| =: μ|x||y|
   (√2 replaced by 14143/10000). Induction: |p_r − c^r| ≤ ε_r|c|^r with ε_r = (1 + μ)^{r−1} − 1 ≤ ε_80 ≈ 2.5e−14.
2. **Terms.** t̃_{k,r} = fl(f_k · fl(fl(v_re p_re) − fl(v_im p_im))), f_k = fl(3^{−k}) (correctly rounded from the exact
   rational). The inner real part has error ≤ γ_2(|v_re p_re| + |v_im p_im|) ≤ γ_2|v||p_r|, and the two outer
   roundings give a factor (1 + θ), |θ| ≤ γ_2. So |t̃_{k,r} − 3^{−k}Re(v c^r)| ≤ β·3^{−k}|v||c|^r with
   β = ε_80 + γ_2(1 + ε_80)(2 + γ_2).
3. **DP.** The float DP computes cur_k[r] = fl(t̃_{k,r} + nxt_{k+1}[r+1]), nxt_k[r] = max(0, max_{r'≥r} cur_k[r']).
   Rounding is monotone, so fl(t + max_P A_P) = max_P fl(t + A_P): the float DP value F equals the maximum over
   admissible paths (m ≤ 40 terms, r ≤ 80, stopping allowed; stopping adds an exact 0) of the recursive float sum
   fl(t̃_1 + fl(t̃_2 + … + t̃_m)). The exact DP value X is the maximum of the exact path sums. Hence
   |F − X| ≤ max_path |float path sum − exact path sum| ≤ Σ|t̃_i − t_i| + γ_{m−1}Σ|t̃_i|
   ≤ |v|ρ_B[β + γ_39(1 + β)] =: |v|·e_DP, using Σ_k 3^{−k}|c|^{r_k} ≤ Σ_k(|c|/3)^k ≤ ρ_B := ρ(RB) (Higham, recursive
   summation, Lemma 3.1/§4.2).
4. **Second multiplier.** sd = c (d = 1, exact) or fl(c·c) (d = 2, error ≤ μ|c|²), v = −fl(w·sd) with explicit real
   ops: |v| ≤ V := W·RB^d(1 + ε_sd)(1 + μ), |v − (−wc^d)| ≤ e_v := W·RB^d[ε_sd + μ(1 + ε_sd)] (ε_sd = 0 or μ).
   Then |Re v − Re(−wc^d)| ≤ e_v and |DP*(v) − DP*(−wc^d)| ≤ e_v·ρ_B (each path sum is linear in the multiplier).
5. **Final sums.** m_f = −fl(fl(Re w + F_1) + fl(Re v + F_2)): error ≤ γ_3·(|Re w| + |F_1| + |Re v| + |F_2|)
   ≤ γ_3(W + V)(1 + ρ_B + e_DP).

Total: E_d = W·e_DP + V·e_DP + e_v·ρ_B + e_v + γ_3(W + V)(1 + ρ_B + e_DP), evaluated in exact rationals:
**E_1 = 1.839e−14, E_2 = 1.662e−14** (uniform over every cell of every run, |c| ≤ RB = 0.751).
Dominant part: the power recursion ε_80 ≈ 80·√2·2u. Compare the worst float slack of the §10.5 review, 2.95e−7:
E_total/slack ≈ 6e−8.

**Implementation check (`--selftest`).** At 5 centres (|c|, arg) = (0.7498, 3.1412), (0.7, 1.0), (0.62, 0.3),
(0.7499, 0.05), (0.745, 2.0), d = 1, 2, 4 directions each, m(c, w) is recomputed with an exact-`fractions` DP (exact
powers of the float c). Observed |m_f − m| ≤ 0.0106·E_d in all 40 cases, nonzero in all 40 (so the bound is exercised,
not vacuous, and about 100× loose). Closed-form S(R) agrees with a brute-force sum at R = 0.6, 0.7, 0.745, 0.75.

## 3. The cell radius δ (proven)

rc = fl((a0 + a1)/2), tc = fl((t0 + t1)/2) are reals in the cell. For s = re^{it} in C,
|re^{it} − rc·e^{i tc}|² = (r − rc)² + 2r·rc(1 − cos(t − tc)) ≤ h_r² + a1²h_t², h_r = max(a1 − rc, rc − a0),
h_t = max(t1 − tc, tc − t0) (exact rationals; square root rounded up by `nextafter` until its square is ≥ the
rational). The float centre c = (fl(rc·cos tc), fl(rc·sin tc)) (libm, not trusted) differs from rc·e^{i tc} by at most
|Δx| + |Δy|, bounded with `mpmath.iv` (120-bit outward-rounded intervals for rc·cos tc, rc·sin tc; the endpoints are
read exactly from the raw `_mpi_` tuples, never re-rounded). δ = sum of the two.
Self-caught bug (first run, discarded): converting the endpoints with `mpmath.mpf(x).man_exp` dropped the sign and
rounded to 53 bits, giving δ ≈ 1.2 for arg near π (cells then failed; the error was conservative, not unsound, but the
code was wrong). Fixed; `--selftest` now also checks sup |s − c| ≤ δ by 170-bit sampling (corners + 200 random points on
5 cells, including arg near π and the pi+ endpoint): max ratio 0.999966.
Angular endpoints: TH1 = π is passed as the next float above π (fl(π) < π would leave a sliver); float 0.6 < 3/5;
the radial seams 0.745, 0.749, 0.7499 and the angular seams 0.2, 2.94 are the same floats on both sides.

## 4. Runs (system python 3.13, numpy, mpmath 1.3.0; `./run_capped.sh --mem=2 --rss=3 --cores=1 --timeout=7000`)

All runs 2027-01-02, from `experiments/`, prefix `./run_capped.sh --mem=2 --rss=3 --cores=1 --timeout=7000`, then
`python e535_noMerge_rigorous.py RMIN RMAX NR NT TH0 TH1` (`pi+` = next float above π). Subdivision depth ≤ 8 as in e503.
"Cells" counts every cell tested (parents included), "leaves" the accepted ones. Slack = the rigorous left side
(disk: |1 − c^d| − X; direction: the Fraction inequality of §1, i.e. after subtracting E_d, the tail and δP_d),
minimum over d and over cells. e503 comparison = the §10.5 referee's float reruns.

| cover | args | NR NT | cells / leaves | uncovered | worst rigorous slack (at |s|, arg) | e503 (referee) | wall |
|---|---|---|---|---|---|---|---|
| \|s\| ∈ [0.6, 0.745] | [0, π⁺] | 30 60 | 1836 / 1827 | **0** | 8.32e−4 (0.74379, 3.1285) | 1876 cells, 0 unc. | 4 s |
| [0.745, 0.749] | [0, π⁺] | 40 60 | 5356 / 4617 | **0** | 7.64e−6 (0.74859, 3.13832) | 5936 cells, slack 7.6e−6 | 27 s |
| [0.749, 0.7499] | [0, 0.2] | 10 20 | 840 / 680 | **0** | 5.46e−7 (0.749856, 1.6e−4) | 1020 cells, slack 2.0e−6 | 8 s |
| [0.749, 0.7499] | [0.2, 2.94] | 4 30 | 120 / 120 | **0** | 3.29e−4 (0.74934, 2.8943) | 160 cells | 2 s |
| [0.749, 0.7499] | [2.94, π⁺] | 10 20 | 484 / 413 | **0** | **2.9509e−7** (0.7498634, 3.1412777) | 484 cells, slack 2.95e−7 | 4 s |
| Thm 10.7 band [0.7499, 0.75] | [0.0923, 3.0369] | 4 200 | 800 / 800 | **0** | 5.74e−4 (0.7499875, 2.9412) | 800 cells, slack 3.17e−2 (grid not recorded) | 4 s |
| same band, second grid | [0.0923, 3.0369] | 20 40 | 800 / 800 | **0** | 3.68e−2 (0.7499975, 0.2763) | — | 4 s |

- Proven FP error E_total = E_1 = 1.839e−14 (E_2 = 1.662e−14) against the global worst slack 2.9509e−7 (the −3/4
  corner, same cell as the referee's 2.95e−7): E_total/slack = 6.2e−8. The slack reported is already net of E_d.
- Cell counts differ from e503 because the disk test is now exact with its own (sharper) Lipschitz term dδR^{d−1} and
  is tried first; the small band slack at grid 4 200 is a disk slack (e503 reported the larger of disk and DP).
- **Wrong variant (must fail):** `... python e535_noMerge_rigorous.py 0.7499 0.7502 10 20 0 pi+`: 20600 cells,
  **5120 uncovered**, all within 6.2e−4 of the real axis (args [0, 0.000614] and [3.140979, π]); 3412 of them have
  a0 ≥ 3/4 (1706 near arg 0, 1706 near π), top cells r = [0.75019988, 0.7502]; 0 uncovered inside the band
  0.0923 ≤ arg ≤ 3.0369. The 1708 uncovered cells with a0 < 3/4 sit in the Lemma 10.6 corners (the cover cannot reach
  s → ±3/4, as §10.5 says; Lemma 10.6 handles them). This is what the §10.3 families require (real conjugates → ±3/4
  from outside); non-real s past 3/4 in the band are not obstructed at this radius (consistent with the referee's
  root search: smallest non-real root modulus 0.896).
- `--selftest` (20 s): float-vs-exact DP margins within 0.0106·E_d (40/40 nonzero), closed-form S(R) = brute force,
  sampled sup|s − c| ≤ δ (ratio ≤ 0.999966).

## 5. Status and what remains

- With e535, the e503 covers of §10.5 and the Theorem 10.7 band are **rigorous computer-assisted** (float64 with a
  proven a-priori error bound; exact rationals for the disk test, δ, S, P, tail, d ≥ 3 and the final inequality;
  outward-rounded mpmath.iv only for the ~1e−17 centre correction in δ). Label proposal: Theorem 10.7 PROVED (paper) +
  rigorous computer-assisted cover (e535), DRAFT until a fresh-agent review of this note; not LEAN.
- Trusted components: IEEE-754 binary64 round-to-nearest for single numpy ufunc / CPython float and complex ops on
  x86-64 (the complex-product bound holds with or without FMA); CPython's correctly rounded int/int division (3^{−k});
  mpmath.iv's outward rounding for cos/sin. libm cos/sin/exp/phase/sqrt are *not* trusted: they only pick the centre,
  the directions and a starting guess, and every use is covered by an exact check.
- Unchanged: the reduction (§10.4), Lemma 10.1, Prop 10.4 and Lemma 10.6 are paper proofs; the seams (0.0923 < π/34,
  3.0369 > π − π/30, float 0.6 < 3/5, shared float endpoints) are as checked by the §10.6 referee and in §3 here.
- Review targets for a fresh agent: (i) the F = max over paths identity (monotone rounding); (ii) the tail split
  (prefix with k ≤ 40 and r ≤ 80 is admissible; the two remainder classes); (iii) the S(R) closed form for R ≤ RB
  (K0 = ⌈R/(1 − R)⌉ = 4 just above 3/4, used only in the wrong variant); (iv) that the same float w is used at every
  s in the cell (yes: w is fixed per cell and per d).

---

## Review (2027-01-02, fresh referee): HOLDS WITH CAVEATS, corrections folded in

The referee rechecked every step: the complex-product error, powers with p₁ exact, β, the monotone-rounding DP argument (max, accumulate, floor at 0 and the −inf padding are all exact), Higham's γ_{m−1}, the v and final-sum bounds (γ₂ would suffice), δ, the π⁺ endpoint, the exact disk test, tail(R), S(R), P_d, d ≥ 3 and the tiling seams. They recomputed E_d independently and got the same rationals. They reran the selftest and three covers, and sampled true margins with an independent DP (K = 70, R = 220); every one exceeded its certified bound.

- **CORRECTION (underflow):** the sentence "no underflow: every term is ≥ 3^{−40}·0.6^{80} in modulus" was false as a justification, because it bounds moduli only; real parts and products can be arbitrarily small. Fixed: E_d now carries an additive budget 2^{−1000} for fl(xy) = xy(1 + ε) + η, |η| ≤ 2^{−1075} (< 10^5 multiplications per margin, each η propagated with factors ≤ 1.02). The referee also instrumented the corner cover: the smallest nonzero product anywhere was 6.1e−35, so no underflow occurred.
- **Caveat B:** for disk-accepted cells the printed "rigorous slack" is a float √q − X. Acceptance itself is the exact test q > X², so soundness is unaffected.
- **Caveat C (fixed):** the soundness checks were Python `assert`s, which `python -O` would skip. They are now explicit `raise SystemExit` checks.
- **Rerun after the fixes (2027-01-02):** selftest unchanged (max observed / bound 1.057e−2, 40/40 nonzero). All six covers give 0 uncovered, with the same worst slacks (8.32e−4, 7.64e−6, 5.46e−7, 3.29e−4, **2.9509e−7**, band 5.74e−4 / 3.68e−2). The wrong variant [0.7499, 0.7502] still leaves 5120 uncovered cells, none inside the band.

**Label:** Theorem 10.7 is PROVED (paper reduction + Lemma 10.6) with a **rigorous computer-assisted cover (e535)**. It is not LEAN. Trusted base: IEEE binary64 round-to-nearest (numpy ufuncs, CPython float and complex), correctly rounded int/int division, and mpmath 1.3.0 iv outward rounding.
