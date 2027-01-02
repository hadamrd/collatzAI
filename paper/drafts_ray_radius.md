# The no-merge radius at the roots-of-unity directions π/3, 2π/3, π/4, 3π/4, π/6, 5π/6 (DRAFT, lab worker, 2027-01-02, not yet reviewed)

This extends Prop A of `paper/drafts_imaginary_radius.md` (the imaginary axis, radius √3/2) to the directions φ = πp/q
with q ∈ {3, 4, 6}. All scripts are in `experiments/e554_ray_radius/` (run from that folder):
- `check.py`: the main exact check, with wrong variants, near-merges and the root scan;
- `method.py`, `qfield.py`, `trig.py`: the exact machinery;
- `bnb_exact.py` with `run_bnb_exact.sh` → `bnb_exact.log`: the exact branch and bound;
- `explore*.py`, `bnb*.py`, `rootscan.py`, `nearmerge.py`: float exploration.

Prior-art grep: drafts_imaginary_radius.md (Prop A, Prop B, Cor C) and e1_theory §10. Neither treats any
roots-of-unity direction other than π/2. This note does not bear on the Collatz conjecture.

**Summary.** Here r(φ) is the no-merge radius on the ray arg s = φ (draft Cor C) and r̲(φ) = lim inf_{ψ→φ} r(ψ) is
its robust version. The letter-scaling bound is r(φ) ≤ (3/4)^{1/q} (Cor C).

| φ | method radius, Re only | method radius, best functional | proved lower bound on r(φ) | (3/4)^{1/q} | near-merge found at | verdict on Cor C |
|---|---|---|---|---|---|---|
| π/2 | 0.866025 | 0.866025 | √3/2 (draft Prop A) | 0.866025 | (scaled roots) | sharp (known) |
| **π/3** | **0.908560** | 0.908560 | **(3/4)^{1/3} (Prop A₃)** | 0.908560 | (scaled roots) | **sharp, PROVED** |
| 2π/3 | 0.85855 | 0.86291 | 0.862 (C), **0.905 (D)** | 0.908560 | none closer than the scaled family | CONJ sharp |
| π/4 | 0.87278 | 0.92621 | 0.926 (C), **0.9302 (D)** | 0.930605 | **0.9303000, 3.2e−8 rad off the ray** | **not robustly sharp** |
| 3π/4 | 0.89566 | 0.92603 | 0.9255 (C), **0.9305 (D)** | 0.930605 | none (float B&B closes at 0.9306) | CONJ sharp |
| π/6 | 0.82524 | 0.91380 | 0.9135 (C), **0.917 (D)** | 0.953184 | **0.9190000, 1.3e−8 rad off** | **not robustly sharp** |
| 5π/6 | 0.89613 | 0.90222 | 0.902 (C), **0.9025 (D)** | 0.953184 | **0.9030000, 8.4e−9 rad off** | **not robustly sharp** |

Labels for the table:
- Columns 2–3 are VERIFIED: floats, bisection to 1e−7 and an angle grid with local refinement.
- Column 4 is PROVED: on paper for π/3; for Prop C, paper lemmas plus an exact finite certificate; for Prop D, a
  computer-assisted exact certificate. None of it has been reviewed yet.
- Column 6 is VERIFIED: explicit word pairs, roots located with mpmath at 60 digits.
- "Not robustly sharp" means that r̲(φ) < (3/4)^{1/q} is an INFERENCE (§5). The value of r(φ) on the exact ray stays
  open in those three directions.

The headline:
- **All six new directions give a proved r(φ) > 3/4, in fact ≥ 0.9025 > √3/2.**
- Only at π/3 does a linear functional reach the scaling bound (PROVED at 2π/3 by Lemma O; VERIFIED on an angle grid at π/4, 3π/4, π/6, 5π/6; review).
- At 2π/3 no linear functional can reach it (Lemma O, PROVED), but a finite case split gets within 0.0036.

---

## 0. Setting and the linear-functional method

As in the draft (§0, from e1_theory Lemma 10.1), a merge at g ≠ 0 with a conjugate s gives

  (★) 1 + G_u = s^d (1 + G_v),  d ≥ 1,  G = Σ_{k≥1} 3^{−k} s^{r_k},  1 ≤ r_1 < r_2 < … (finite sums).

Conjugates come in complex-conjugate pairs, so 0 < φ < π suffices. Fix φ = πp/q and N = 2q. For w ∈ ℂ∖{0} let
L_w(z) = Re(w̄z) and e(r) = L_w(e^{irφ}), which has period N. For f: ℤ/N → [0, ∞) and 0 < R < 1 let

  V_R[f] = sup { Σ_k 3^{−k} R^{r_k} f(r_k) : 1 ≤ r_1 < r_2 < …, finite }.

**Lemma 1 (functional bounds, PROVED).** Let s = Re^{iφ}. For all finite G_u, G_v,
L_w(1 + G_u) > e(0) − V_R[e⁻] and L_w(s^d(1 + G_v)) < R^d(e(d) + V_R[e⁺_d]), where e⁻ = max(0, −e) and
e⁺_d(r) = max(0, e(d + r)). So (★) is impossible if, for some w = w_d,

  gap_d(R) := e(0) − V_R[e⁻] − R^d · max(0, e(d) + V_R[e⁺_d]) ≥ 0.                                    (1)

*Proof.* L_w(3^{−k}s^r) = 3^{−k}R^r e(r) ≥ −3^{−k}R^r e⁻(r), and the original sequence is one of the competitors in
V. For strictness: Σ_{r mod N} e(r) = L_w(Σ_r e^{irφ}) = 0, and e is not identically 0 for φ ∉ {0, π}. So e⁻ and
e⁺_d both have positive entries, and appending a far term in such a class strictly increases a finite sum while
keeping it ≤ V. ∎

**Lemma 2 (reduction to d ≤ N; monotone in R; PROVED).** V_R[f] is nondecreasing in R, and gap_d depends on d only
through d mod N and the factor R^d. So if (1) holds at R₀ for d = 1, …, N (one w per class), then it holds for every
d ≥ 1 and every R ≤ R₀, with the same w's. *Proof.* Every term of V increases with R, and R^d ≤ R₀^{d₀} when d ≡ d₀
and d ≥ d₀. ∎

**Lemma 3 (exact value of V, PROVED).** Suppose U: ℤ_{≥0} → [0, ∞) satisfies U(t + N) = R^N U(t) and
U(t) ≥ (R^r f(r) + U(r))/3 for 0 ≤ t < N and t < r ≤ t + N. Then V_R[f] ≤ U(0). If U is the value of an explicit
policy (for each t, either stop or name the next exponent), then V_R[f] = U(0).
*Proof.* For r > t + N, (R^r f(r) + U(r))/3 = R^N(R^{r−N}f(r−N) + U(r−N))/3 ≤ R^N U(t) ≤ U(t), by induction on r − t.
A sequence with r_1 > t has value (R^{r_1}f(r_1) + value of its tail)/3 ≤ U(t), by induction on its length. ∎
The scripts find the policy in floats, then solve for U **exactly** and check every inequality exactly. The fields are
ℚ(√2), ℚ(√3) or ℚ((3/4)^{1/3}); signs come from rational enclosures, and any failed check raises an error.

**Lemma 4 (single-class supersolution, PROVED).** Let f ≤ 1 on ℤ/N with f = 1 on one class c₀, and let
c₀′ ∈ {1, …, N} be its representative. For r ∉ c₀ let δ(r) ∈ {1, …, N − 1} be the forward distance from r to c₀. If
f(r) ≤ 2R^{δ(r)}/(3 − R^N) for all r ∉ c₀, then V_R[f] = R^{c₀′}/(3 − R^N).
*Proof.* Take U(t) = R^{n(t)}/(3 − R^N), where n(t) is the least element of c₀ above t.
- r = n(t): equality.
- t < r < n(t): here U(r) = U(t), so the inequality is f(r)R^r/3 ≤ (2/3)U(t), which is the hypothesis.
- r > n(t): U(r) ≤ R^{n+N}/(3 − R^N) and f(r)R^r ≤ R^{n+1}; and R^{n+1} + R^{n+N}/(3 − R^N) ≤ 3R^n/(3 − R^N) is
  equivalent to (R − 1)(3 − R^N) ≤ 0.

The policy "take only class c₀" attains U(0). ∎ With a single class present this is the draft's class bound S_c,
which is then exact.

---

## 1. Prop A₃: the direction π/3 (radius (3/4)^{1/3}, sharp)

**Prop A₃ (PROVED, paper; exact check in check.py Part 1).** Let g ≠ 0 be algebraic with a conjugate s = Re^{±iπ/3},
where 0 < R ≤ ρ₃ := (3/4)^{1/3} = 0.908560. Then no two distinct words with equal length and equal total merge exactly
at g. The constant is sharp.

*Proof.* Take w = 1, so e(r) = cos(rπ/3) = (1, ½, −½, −1, −½, ½) for r ≡ 0, …, 5 (mod 6). By Lemma 2 it is enough
to check R = ρ := ρ₃, where ρ³ = 3/4, ρ⁶ = 9/16 and 3 − ρ⁶ = 39/16.

Each of the seven functions e⁻ and e⁺_d (d mod 6) equals 1 on one class c₀, ½ on c₀ ± 1 and 0 elsewhere (e⁻ has
c₀ = 3; e⁺_d has c₀ ≡ −d). In Lemma 4 the two neighbours have δ = 1 and δ = 5, so the hypothesis is
½ ≤ 2ρ⁵/(3 − ρ⁶). This is ρ⁵ ≥ 39/64, i.e. 3⁵·64³ ≥ 39³·4⁵, i.e. 63,700,992 ≥ 60,742,656. Hence

  V[e⁻] = ρ³/(3 − ρ⁶) = 4/13,  V[e⁺_d] = (16/39)ρ^c with c ∈ {1, …, 6}, c ≡ −d,

which for d ≡ 0, 1, 2, 3, 4, 5 is 3/13, 4ρ²/13, 4ρ/13, 4/13, 16ρ²/39, 16ρ/39. So Re(1 + G_u) > 9/13. Let
d₀ ∈ {1, …, 6} be the representative of d:
- d₀ = 1: ρ(½ + 4ρ²/13) = ρ/2 + 3/13 ≤ 9/13 ⇔ ρ ≤ 12/13. ✓
- d₀ = 2, 3, 4: e(d) + V equals −½ + 4ρ/13, −9/13 and −½ + 16ρ²/39 respectively, all < 0. ✓
- d₀ = 5: ρ⁵(½ + 16ρ/39) = ρ⁵/2 + 3/13 ≤ 9/13 ⇔ ρ⁵ ≤ 12/13. ✓
- d₀ = 6: ρ⁶(1 + 3/13) = **9/13 exactly**. The gap is 0, and (1) still excludes a merge because the inequalities of
  Lemma 1 are strict. ∎

*Sharpness (PROVED, exact sign change).* Apply letter scaling with m = 3 (draft §2) to the negative family.
u = (3, 2⁵, 1, 1) and v = (1, 1, 2⁵, 3) give D_{u,v}(−0.7501)·D_{u,v}(−3/4) < 0 in exact Fractions, and
D_{3u,3v}(y e^{iπ/3}) = D_{u,v}(−y³). So D_{3u,3v} has a root on the ray π/3 with modulus in
(ρ₃, 0.7501^{1/3}] = (0.908560, 0.908600]. Along the family the roots tend to ρ₃ from above (conditional on the family-B limit of e1_theory §10.3, PROVED (paper); sharpness is for algebraic g, admissibility not examined; review). The
draft's caveat applies: this is sharp for algebraic g; admissibility (a root ≡ 2 mod 3 in ℤ₃) is not examined.

*Wrong variants (check.py; they must fail, and they do):*
- at R = 0.9087 the d = 6 gap is −9.9e−4 (exact);
- with the draft's per-class sums in place of V (no DP), the d = 6 gap at ρ₃ is −0.485.

Control: the same code reproduces Prop A at π/2, with gaps 6/13, 9/13, 6/13 and 0.

*Why π/3 is the last sharp case for w = 1 (the numbers below are PROVED; the reading is INFERENCE).* For φ = π/m the
scaled extremal uses single classes (m on the u side, 2m on the v side), and Lemma 4 needs
cos(π/m) ≤ (32/39)(3/4)^{2−1/m}:
- m = 2: 0 ≤ …, trivially;
- m = 3: 0.5 ≤ 0.5080, with 1.6 % room;
- m = 4: 0.7071 ≤ 0.4960 is false (and m = 6: 0.8660 ≤ 0.4842 is false).

So for m ≥ 4 the Re-extremal is not single-class. VERIFIED: with w = 1 the method gives only 0.8728 at π/4, and the
best rotated w gives 0.92621 < 0.930605 (a 2880-angle grid, not a proof).

---

## 2. Lemma O: at 2π/3 no linear functional reaches (3/4)^{1/3}

**Lemma O (PROVED, paper).** Let s = ρ₃e^{2πi/3} and Ω = {1 + G : G finite}. Then inf_Ω L_w < sup_{s³Ω} L_w for every
w ≠ 0. Hence the best linear-functional radius at 2π/3 is strictly below ρ₃.

*Proof.* e(r) = Re(w̄ω^r) with ω = e^{2πi/3} has period 3, and e(0) + e(1) + e(2) = 0 with not all terms zero. Here
s³ = 3/4, and the points s³(1 + Σ_{j≤n} 3^{−j}s^{3j}) ∈ s³Ω are real and increase to (3/4)·3/(3 − 3/4) = 1.
- If e(0) > 0: some r₀ ∈ {1, 2} has e(r₀) < 0, so inf_Ω L_w ≤ L_w(1 + s^{r₀}/3) < e(0) = lim L_w(s³(1 + …)) ≤
  sup_{s³Ω} L_w.
- If e(0) < 0: inf_Ω L_w ≤ L_w(1) = e(0) < (3/4)e(0) = L_w(s³) ≤ sup_{s³Ω} L_w.
- If e(0) = 0: some r₀ ∈ {1, 2} has e(r₀) < 0, so inf_Ω L_w < 0 = L_w(s³).

The reverse orientation is the same statement for −w. The best margin max_{|w|=1}[inf_Ω L_w − sup_{s³Ω} L_w] is
continuous in R (V is continuous on (0, 1)), so it stays negative on a neighbourhood of ρ₃. ∎

If G must be non-empty, replace 1 by 1 + 3^{−1}s^r with r → ∞; nothing changes. VERIFIED: the best functional gives
0.86291 (d = 3 binds), and Re alone gives 0.85855.

---

## 3. Prop C: exact linear certificates in the other directions

**Prop C (PROVED: Lemmas 1–3 plus a finite exact computation; check.py Part 2).** In each row, one rational functional
w_d = a + bi per class d mod 2q (listed as `CERTS` in check.py) makes (1) hold at R = R₀ for d = 1, …, 2q. By Lemma 2
it then holds for all d and all 0 < R ≤ R₀. So there are no merges at g when g has a conjugate Re^{±iφ} with R ≤ R₀.

| φ | R₀ | binding d | tightest exact gap at R₀ | same w at R₀ + 0.0015 |
|---|---|---|---|---|
| 2π/3 | 0.862 | 3 | 3.6e−3 | fails (d = 3) |
| π/4 | 0.926 | 8 | 1.6e−3 | fails (d = 8) |
| 3π/4 | 0.9255 | 8 | 4.1e−3 | fails (d = 8) |
| π/6 | 0.9135 | 1 | 1.0e−3 | fails (d = 1) |
| 5π/6 | 0.902 | 5 | 8.7e−4 | fails (d = 5) |

- All arithmetic is exact: R₀, a and b are rational, cos(rπ/q) and sin(rπ/q) lie in ℚ(√2) or ℚ(√3), and V is
  computed from verified supersolutions. Floats are used only to choose w.
- The last column is the wrong variant: it shows the certificate is not vacuous. That no w works slightly above the
  column-3 radius is VERIFIED only (2880-angle grid, check.py Part 3).
- The binding d is usually the letter-scaled one where s^d > 0: d = 2q for φ = π(2j+1)/q, and d = q for 2π/3.
  The exceptions are π/6 (d = 1) and 5π/6 (d = 5, with s⁵ = R⁵e^{iπ/6}). There the obstruction is a "small rotation"
  overlap, not the scaled family. INFERENCE: this is why those two directions stay far below (3/4)^{1/6} (§5).

---

## 4. Prop D: beyond linear functionals (exact branch and bound)

Lemma O rules out a single functional at 2π/3, but a finite case split does better.
- *Branching.* Branch on whether each exponent t = 1, 2, … belongs to G_u, to G_v, to both or to neither.
- *Node set.* At a node, exponents ≤ t are decided and k_u, k_v terms have been used. The possible values of
  Δ = (1 + G_u) − s^d(1 + G_v) then form the set Δ_t + 3^{−k_u}s^tΩ₀ − 3^{−k_v}s^{t+d}Ω₀, with Ω₀ = {G}.
- *Closing a node.* A node is closed when one rational functional w satisfies

    sup_{R∈[R₁,R₂]} L_w(Δ_t) + 3^{−k_u}R₂^t V_{R_T}[(e(t + ·))⁺] + 3^{−k_v}R₂^{t+d} V_{R_T}[(−e(t + d + ·))⁺] < 0.

  The Δ_t part is bounded term by term (R₁^r or R₂^r according to sign), and V is taken at the top radius R_T ≥ R₂
  (it is monotone) through verified supersolutions. Everything is exact (`bnb_exact.py`).
- *Conclusion.* A closed node contains no zero of Δ, so a fully closed tree excludes (★) for that d on the whole cell
  [R₁, R₂].
- *Large d.* min Re(1 + G_u) ≥ 1 − V[(−cos)⁺] > R^d·3/(3 − R) for d ≥ D; this is exact and monotone in R, and uses
  r_k ≥ k.

The soundness of the pruning rule is elementary (PROVED); the outcome is a computer-assisted exact certificate.

**Prop D (computer-assisted, exact; not reviewed; log in `bnb_exact.log`).** There are no merges at g when g has a
conjugate Re^{±iφ} with R in the range below. Prop C covers R ≤ R₀; Prop D's cells cover the rest.

| φ | range | cells | depth | which d branch |
|---|---|---|---|---|
| 2π/3 | R ≤ 0.905 | 43 cells on [0.862, 0.905] | ≤ 40 | only d = 3 (up to 99,733 nodes in one cell, near the 10⁵ cap); d ≤ 6 checked, d ≥ 7 by modulus |
| π/4 | R ≤ 0.9302 | 21 cells on [0.926, 0.9302] | 60 | only d = 8 |
| 3π/4 | R ≤ 0.9305 | 10 cells on [0.9255, 0.9305] | 30 | only d = 8 |
| π/6 | R ≤ 0.917 | 14 cells on [0.9135, 0.917] | 40 | only d = 1 |
| 5π/6 | R ≤ 0.9025 | 5 cells on [0.902, 0.9025] | 40 | only d = 5 |

*Wrong variants (they must fail, and they do):* the cells [0.9086, 0.9087] at 2π/3 and [0.9306, 0.9307] at π/4 each
contain a true root on the ray (the m = 3 and m = 4 scalings of the §10.3 families). The branch and bound does not close
them (node cap 10⁵ at 2π/3; depth 60 reached at π/4).

---

## 5. How close to the truth: near-merges below the scaling bound (π/4, π/6, 5π/6)

**Explicit near-merges (VERIFIED, mpmath 60 digits, check.py Part 5).** Each pair has equal L and T and different
last letters. D_{u,v} has the root stated:

| ray | u | v | L, T | root modulus | angle from the ray |
|---|---|---|---|---|---|
| π/4 | (80,1,1,2,1,3,2,1,5,1,8,1,4,1) | (1,1,70,3,2,1,1,7,6,1,1,1,7,9) | 14, 111 | 0.9302999911 < (3/4)^{1/4} = 0.9306049 | 3.2e−8 |
| π/6 | (6,2,4,3,1,1,1,8,1,4,1) | (1,2,1,2,4,2,8,1,1,8,2) | 11, 32 | 0.9189999908 < 0.953184 | 1.3e−8 |
| π/6 | (1,1,1,71,1,5,9,1,8,1,4,1) | (72,1,4,1,3,3,1,7,1,1,8,2) | 12, 104 | 0.9199998877 | 6.1e−8 |
| 5π/6 | (1,1,71,1,8,3,2,2,5,2,5,1,1) | (68,2,1,3,1,3,5,2,3,5,2,2,6) | 13, 103 | 0.9030000040 < 0.953184 | 8.4e−9 |
| 5π/6 | (4,2,1,4,1,1,6,1,1,1,4,2,5,1,1) | (1,2,1,1,4,1,1,2,1,4,2,5,2,2,6) | 15, 35 | 0.9049999993 | 2.1e−10 |

- These pairs come from surviving leaves of the float branch and bound at the stated R. The exponent sets are turned
  into words with equal L and T; where the counts differed, the shorter side is padded with far exponents (≥ 100).
- The π/4 family is **not** the letter-scaled one. Its exponents are u ⊃ {4, 5, 13, 14}, v ⊃ {7, 8, 9, 10}, where
  pairs of consecutive exponents come from letters 1. The scaled extremal is u = {4, 12, 20, …}, v = {8, 16, …}.
- Float branch and bound on the rays:
  - π/4, d = 8: at R = 0.9302 the tree closes (121 nodes, depth 30). At R = 0.9303 it does not: the best |Δ| is
    7.2e−6 at depth 24 and 2.6e−7 at depth 30.
  - 5π/6, d = 5: at R = 0.903 there are surviving leaves with |Δ| = 4.3e−8 at depth 30.
  - π/6, d = 1: at R = 0.919 the best surviving |Δ| is 5.2e−8; at R = 0.917 the tree closes (41 nodes).
- Control: at 2π/3, d = 3, R = 0.907 the best |Δ| stays at 6.9e−3 from depth 20 to 26. That is exactly the distance
  1 − R³·3/(3 − R³) of the scaled family, with no non-scaled near-merge. At 3π/4, d = 8, R = 0.9306 (5e−6 below the
  bound) the tree closes (145 nodes, depth 80).
- **INFERENCE (robust radius).** On the ray, the closures Ω̄ and s^dΩ̄ seem to meet at some R in (0.9302, 0.9303] at π/4,
  in (0.917, 0.919] at π/6, and in (0.9025, 0.903] at 5π/6. By Hurwitz applied to truncations of the two infinite series,
  roots of difference polynomials would then accumulate at that point of the ray, which would give
  r̲(π/4) ≤ 0.9303 < (3/4)^{1/4}, r̲(π/6) ≤ 0.919 and r̲(5π/6) ≤ 0.903.
  - Lower side: the certificates have strict margins at R < R₀, so they persist on a neighbourhood of the ray. So
    r̲(φ) ≥ the Prop D value (easy, constants not computed).
  - Together: r̲(π/4) ∈ [0.9302, 0.9303], r̲(π/6) ∈ [0.917, 0.919], r̲(5π/6) ∈ [0.9025, 0.903].
  - Reading: at π/4, π/6 and 5π/6, Cor C's bound is not the robust radius. At 5π/6 even the plain linear-functional
    bound 0.9022 is within 1e−3 of it.
- **Open.** r(φ) on the exact rays π/4, π/6 and 5π/6. A root exactly on the ray needs an arithmetic coincidence; the
  only ones we know are the scaled roots, at modulus > (3/4)^{1/q}. We have no tool for the exact-ray question.
- **CONJ.** r(2π/3) = r̲(2π/3) = (3/4)^{1/3} and r(3π/4) = r̲(3π/4) = (3/4)^{1/4}, i.e. Cor C is sharp there. The
  evidence is the two controls above and Prop D reaching within 0.0036 and 1.1e−4 of the bounds.

---

## 6. Brute-force root scan (VERIFIED, check.py Part 6)

The scan covers all D = W_u − W_v with u ≠ v, equal length L ≥ 2, equal total T ≤ 12 and different last letters:
307,586 pairs, roots by numpy. The table gives the least root modulus with |arg z| within δ of φ (conjugates folded):

| φ | proved lower bound | (3/4)^{1/q} | δ ≤ 1e−6 (on the ray) | δ ≤ 0.01 | δ ≤ 0.05 |
|---|---|---|---|---|---|
| π/6 | 0.917 | 0.95318 | 1.20094 | 0.92359 | 0.92359 |
| π/4 | 0.9302 | 0.93060 | 1.00000 | 0.93645 | 0.92727 |
| π/3 | 0.90856 | 0.90856 | 1.00000 | 0.93847 | 0.91707 |
| π/2 | 0.86603 | 0.86603 | 0.88037 | 0.87337 | 0.87337 |
| 2π/3 | 0.905 | 0.90856 | 1.00000 | 0.93186 | 0.86763 |
| 3π/4 | 0.9305 | 0.93060 | 1.00000 | 0.96044 | 0.89900 |
| 5π/6 | 0.9025 | 0.95318 | 1.18183 | 0.90328 | 0.89871 |

- The value 1.00000 comes from roots of unity (factors like x^k − 1).
- No root on any ray lies below the proved bound, which is consistent.
- The δ = 0.05 minima below the bounds (for example 0.86763 at arg 2.1417, near 2π/3) are off the rays. The ray
  bounds do not extend to a fixed sector without a Prop-B-type perturbation argument, which was not run.
- The least non-real modulus overall is 0.86700 at |arg| = 2.1523 (T ≤ 12). The draft reports 0.863 near arg 2.15 at
  T ≤ 15.
- The near-merges of §5 need T ≥ 32, far beyond this scan.

---

## 7. Attempts to break the claims

- *Prop A₃.* It relies on Lemma 4's hypothesis at ρ₃, which holds with only 1.6 % room (ρ⁵ = 0.6191 against
  39/64 = 0.6094). This is checked in integers. The DP value was also compared with a brute force over all subsets of
  {1..16} in floats: 0.307346 ≤ 4/13 = 0.307692 and 0.229386 ≤ 3/13 = 0.230769.
- *What the method uses.* Only "finite, strictly increasing, r₁ ≥ 1", not equal term counts, so it proves slightly
  more than needed. The near-merges of §5 do respect equal L and T, so they are genuine difference polynomials.
- *Wrong variants.* Every Prop C certificate fails at R₀ + 0.0015 with the same functionals, and Prop D fails on
  cells that contain true roots.
- *Strictness.* At the sharp radius (π/3, d = 6, gap exactly 0), strictness comes from finiteness (Lemma 1), as in
  the draft.
- *A claim this note corrects in the draft.* The draft (§2) says "Elsewhere it [Cor C] is only an upper bound" and
  gives 0.863 near arg 2.15. That is consistent with this note. But the natural guess that Cor C is sharp at every
  roots-of-unity ray is **false in the robust sense** (INFERENCE: it needs the closures to meet, and the lower side of the robust interval is an unwritten perturbation sketch, DRAFT; review) at π/4, π/6 and 5π/6 (§5). The π/4 case is the surprising one:
  it misses by only 3e−4, through a non-scaled family.
- *Weak points for a reviewer:*
  - (i) the exact trigonometric values in `trig.py` (tested against floats for q = 2, 3, 4, 6);
  - (ii) the interval rule in `bnb_exact.py` (term-wise R₁/R₂ choice; tails at R_T ≥ R₂);
  - (iii) the modulus bound for d ≥ D, which uses r_k ≥ k;
  - (iv) all results are for exact rays; sector versions are not claimed;
  - (v) the Hurwitz step in §5 is INFERENCE because the intersection of closures is not proved. Only individual roots
    within ~1e−8 of the rays are exhibited.

## 8. Labels

| claim | label |
|---|---|
| Lemmas 1–4, Lemma O | PROVED (paper) |
| Prop A₃ (π/3, radius (3/4)^{1/3}, sharp) | PROVED (paper; every inequality can be checked by hand; the exact check passes); not reviewed |
| Prop C (exact linear certificates at 2π/3, π/4, 3π/4, π/6, 5π/6) | computer-assisted, exact arithmetic; reviewed HOLDS |
| Prop D (branch and bound up to 0.905, 0.9302, 0.9305, 0.917, 0.9025) | computer-assisted, exact arithmetic; not reviewed |
| method radii (Re only; best functional) | VERIFIED (floats) |
| near-merge roots (π/4 at 0.9303, π/6 at 0.919, 5π/6 at 0.903) | VERIFIED (mpmath) |
| r̲ < (3/4)^{1/q} at π/4, π/6, 5π/6 (closures meet) | INFERENCE |
| Cor C sharp at 2π/3 and 3π/4 | CONJ |
| r(φ) on the exact rays π/4, π/6, 5π/6 | open |

## Review (fresh referee, 2027-01-02): no claim FAILS

Lemmas 1–4 HOLD (Lemma 2 valid for every d, including d > 2q; supersolution check is exact; qfield's sign test agrees
with an independent squares-based field on 6000 random and near-cancelling elements; trig.py checked for q ∈ {1,2,3,4,6}).
Prop A₃ HOLDS (hand proof redone: V[e⁻] = 4/13; single-class condition 63,700,992 ≥ 60,742,656; d = 6 gap exactly 0 is
allowed because both inequalities of Lemma 1 are strict); sharpness HOLDS WITH CAVEATS (m = 5 root σ = −0.7500264904 →
modulus 0.9085710 on the ray; conditional on family B; algebraic g only). Prop A₃ is the m = 3 analogue of Prop A's
d ≡ 0 case. Lemma O HOLDS (add: compactness of the unit circle and joint continuity in (w, R) give "best margin < 0").
Prop C HOLDS (all five rows recomputed independently; tightest gaps 3.6e−3, 1.6e−3, 4.1e−3, 1.0e−3, 8.7e−4).
Prop D HOLDS WITH CAVEATS: pruning rule sound, node cap and depth return FAIL (never silent), cells closed and consecutive;
an independent branch and bound CLOSES the cells it ran and the wrong variants do not close; the top 2π/3 cell
[0.904, 0.905] (99,733 of 10⁵ nodes) was not independently rerun, so the headline "r(φ) ≥ 0.9025 > √3/2 on every ray"
is computer-assisted and rests on that cell at 2π/3 (Prop C alone gives 0.862 < √3/2 there). Near-merges HOLD (120
digits, residuals < 1e−114). The robust-radius statements are INFERENCE throughout.
