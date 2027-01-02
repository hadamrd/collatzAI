# Homework IV.1 (a), (b) at E1: the gap is unbounded on merges (ladder); the slopes 1/3, 3 are NOT extreme; a quadratic row/column bound for B₀

DRAFT (lab worker, 2027-01-02), not yet reviewed. Scripts in `experiments/e552_merge_slopes/` (run from that folder). **Nothing here bears on the Collatz conjecture.**
Setting: course Lectures IV.1–IV.5, drafts_merge_graph.md (I102). g = E1, the root ≡ 2 mod 3 of x² + x + 3, so
ḡ = 3/g = −1 − g, x = 3/g = ḡ, y = 1/g = ḡ/3, and 1 + y + xy = 0. Step machine on pairs of equal-length paths (p, p′):
d′ = d + e − e′, G′ = λ_e G + κ_{d′} with λ_R = g/3, λ_U = g, κ_d := 1 − 3^{−d}. H := 3^{d⁺}G, c_d := 3^{d⁺} − 3^{d⁻}
(so H′ = g·3^{sh}H + c_{d′} with sh = d′⁺ − d⁺ − e ∈ {0, −1}). Atom = element of B₀ = walk (0,0) → (0,0) of length ≥ 2
with no intermediate visit of (0,0). Content (a, b) = (#R, #U) of p; slope := b/a.

Prior-art grep (paper/*.md: "ladder", "null word", "row a = 2", "unbounded on merges", "column"): none. The draft
drafts_merge_graph lists "a proof that d is unbounded on merges" as open (§7) and states CONJ "extreme slopes 1/3, 3"
(§5). Course Fact IV.1.4 and the f_{3,E} formula rest on "row a = 2 VERIFIED (E ≤ 14)".

## 0. Results

| # | statement | label |
|---|---|---|
| T1 | **Ladder.** For every k ≥ 1 the pair A_k = (RU·UU·RR)^k (UR·UU·RR)^{k−1} UR is an atom with max gap k, content (3k−1, 3k−1). More generally every walk on the nodes (d, 0), d ≠ 0, with the block UU·RR after each step, is an atom. So **d is unbounded on merges** and (d, 0) ∈ I_d for every d. | PROVED (paper); VERIFIED exactly (k ≤ 30, 300 random generalized members) |
| T1′ | The ladder sub-family has generating function 2x²y²M, M = 1 + xy(x+y)M + x³y³M². Alone it gives X + Y + B₀ > 1 up to θ ≈ 0.54544. | PROVED (paper) (it is a sub-family); threshold VERIFIED (float) |
| R | **The conjectured extreme slopes 1/3, 3 are false.** Explicit pumpable atom families E·C^k·X with slopes b/a → 1/4, 1/5, 1/6, 1/8 (cycles at gaps −9, 14, −83, 73), and by the mirror → 4, 5, 6, 8. | PROVED, computer-assisted (explicit finite words, exact arithmetic; uniform in k by cycle closure) |
| S | The slope-1/3 family of the referee, re-derived with explicit entry/exit (4-step cycle RR·RR·RU·UR at gap −3, checked by hand). | PROVED (hand-checkable) |
| T2 | **Potential bound.** Every atom satisfies a ≤ (b + r − 2)(2D + 1) + r − 1 ≤ 4b² − b − 3, where r = #RU = #UR and D = max\|gap\| ≤ r. By the mirror, b ≤ 4a² − a − 3. Hence every row and every column of B₀ is a finite polynomial, and atoms with max gap D have slope in [1/(4D+3), 4D+3]. | PROVED (paper); hypotheses and every inequality VERIFIED on all 342 atoms with T ≤ 15 |
| T3 | Rows a = 2, 3, 4 of B₀ are exactly 2y², 2y³ + 2y⁴, 2y³ + 2y⁴ + 4y⁵ + 2y⁶ (columns likewise, by the mirror). So Fact IV.1.4 and f_{3,E} = 2(E − 1) are now PROVED. | PROVED, computer-assisted (exhaustive to the T2 bound, exact integers) |
| C1 | The support of B₀ has extreme slopes 0 and ∞ (steep cycles exist at suitable large gaps for infinitely many R-fractions, and they are interior). | CONJ (evidence below) |

## 1. Part (a): the ladder (PROVED (paper))

**Lemma 1.1 (nodes (d, 0)).** Let d ≠ 0 and let s be any step pair with d′ = d + e − e′ ≠ 0. From the state (d, 0), the
word s·UU·RR leads to (d′, 0). If d′ = 0, the single step s leads from (d, 0) to (0, 0).

*Proof.* From (d, 0) the step s gives G = λ_e·0 + κ_{d′} = κ_{d′} at gap d′. Then UU keeps the gap and gives
g·κ + κ = κ(g + 1), and RR gives (g/3)·κ(g + 1) + κ = κ(g² + g + 3)/3 = 0. If d′ = 0, κ_0 = 0, so s alone gives (0, 0). ∎

**Theorem 1 (ladder).** Let s₁, …, s_{m+1} be step pairs whose partial gap sums D_j = Σ_{i≤j}(e_i − e′_i) satisfy
D_j ≠ 0 for 1 ≤ j ≤ m and D_{m+1} = 0. Then the pair read as s₁·N·s₂·N ⋯ s_m·N·s_{m+1}, N = UU·RR, is an atom of
B₀. In particular A_k = (RU·N)^k (UR·N)^{k−1} UR is an atom with max gap k and content (3k − 1, 3k − 1).

*Proof.* By Lemma 1.1 and induction, after s₁N ⋯ s_jN the state is (D_j, 0), and s_{m+1} then gives (0, 0); so the pair
is merged (course Lecture IV.5: merged ⇔ the walk ends at (0, 0)). Inside each block the gap is D_j ≠ 0, so (0, 0) is not
visited before the end: the pair is irreducible. It is not RR or UU (length ≥ 2). For A_k: the gap climbs 1, …, k and
descends, p = (RUR)^k(UUR)^{k−1}U has 2k + (k − 1) R-steps and k + 2(k − 1) + 1 U-steps. ∎

- A₁ is the smallest atom (1,2,2)|(3,1,1). A₂ is the word pair (1,2,1,2,3,2) | (3,3,1,2,1,1) (L = 6, T = 11).
- **Corollary.** (d, 0) is reachable and co-reachable for every d ∈ ℤ, so I_d ≠ ∅ for all d (the non-emptiness part of
  CONJ A of drafts_merge_graph; CONJ A itself, I_d = A_d, stays open for |d| ≥ 2).
- Only g² + g + 3 = 0 is used, never x = 3y: these are "hook" merges, true on the whole curve 1 + y + xy = 0.
- Wrong variants (VERIFIED, must fail and do): N replaced by RR·UU gives no merge (k = 1..8); the ladder at the
  b = −2 point (root of x² − 2x + 3) gives no merge (k = 1..8).

**Ladder generating function (T1′).** Weight a step by the p-letter (RU, RR ↦ x; UR, UU ↦ y) and N by xy. The atoms of
Theorem 1 are first-passage walks of a gap walk with up weight x·xy, down weight y·xy, loops (x + y)·xy, first block
x²y (or xy² on the negative side) and last step y (or x). So B_lad = 2x²y²M with M = 1 + xy(x+y)M + x³y³M² (PROVED (paper):
distinct step sequences give distinct pairs). VERIFIED: series = brute-force walk count to total degree 24; B_lad ≤ B₀
coefficientwise on the course table rows 2–5 (it gives b_{2,2} = 2, b_{3,4} = b_{4,3} = 2, b_{4,6} = 2, b_{5,5} = 6 of 14, …).
The root of X + Y + B_lad(X, Y) = 1 on X = 3(1−θ)², Y = θ² is θ ≈ 0.54544 (VERIFIED, float). This is a closed-form,
uniformly proved infinite sub-family of B₀ (INFERENCE: relevant to Homework IV.4(d), whose obstacle is that the block family
is infinite; combined with a finite window it might be Lean-portable. Not attempted).

**Null words (VERIFIED, side remark).** Call W null if Π(W) = 0. Then (R W U, U W R) is an atom (Π difference = (x − y)Π(W)).
A DFS with exact pruning finds that the only null word with no proper null prefix, up to length 22, is UR; all null words
up to that length are UR(sUR)^j. CONJ: this holds for all lengths. Not used above.

## 2. Part (b), upper side: the slopes 1/3 and 3 are not extreme (REFUTATION, computer-assisted)

**The mechanism (PROVED (paper) for the algebra; INFERENCE for "why the boxes missed it").** A cycle word C at base gap
d₀ with p-content (r, u) and all gaps of one sign (negative here; two families sit at positive gaps +14, +73, the analogous statement holds; review) acts by G ↦ μG + ν, μ = (g/3)^r g^u. Its fixed point is
G* = ν/(1 − μ) = ḡ^r ν / (ḡ^r − g^u), and M := ḡ^r − g^u is prime to 3. ν is affine in 3^{|d₀|}, so "G* ∈ lattice" is a
congruence on 3^{|d₀|} modulo M: it holds on an arithmetic progression of d₀ (period ord(3) mod N(M)) or never.
Examples: C = RR·RR·RU·UR: M = 4 − ḡ, N(M) = 23, ord₂₃(3) = 11, and the admissible base gaps are −3 + 11ℤ (VERIFIED on
[−2500, 2500]). C = RR³·RU·UR: N(M) = 115 = 5·23, lcm(4, 11) = 44, gaps −9 + 44ℤ. The steep cycles therefore sit at large
|d|, where the constants 1 − 3^{|d|} are large: outside the boxes |d| ≤ 4 of drafts_merge_graph §5, and outside its
INFERENCE "the extremes are attained near the origin".

**Search (VERIFIED, exact).** One-U cycles (RR)^{m₁} X (RR)^{m₂} Y, {X, Y} = {RU, UR}, R-fraction (S+1)/(S+2), S = m₁ + m₂,
|d₀| ≤ 700: admissible (lattice + both residue conditions at every cycle state) for S = 2, 3, 4, 5, 7; none for S = 6, 8, 9
(period may exceed the range). The shape (RR)^m RU UR: admissible for m = 2, 3, 5 within |d₀| ≤ 2500, none for m = 1, 4, 6–9.
Admissible is only necessary; interior-ness needs witnesses:

**Theorem R (computer-assisted, exact).** For each row below there are explicit step-pair words E (from (0,0) to the cycle
state s₀) and X (from s₀ to (0,0)), stored in `witnesses.json`, such that for every k ≥ 0 the pair E·C^k·X is an atom of
B₀ at E1, of content (a₀ + rk, b₀ + uk):

| cycle C | base gap | (r, u) | \|E\|, \|X\| | k = 0 content | slope limit |
|---|---|---|---|---|---|
| RR RR RU UR | −3 | (3, 1) | 24, 7 | (15, 16) | 1/3 |
| RR RR RR RU UR | −9 | (4, 1) | 76, 34 | (55, 55) | **1/4** |
| RR RR RU RR RR UR | 14 | (5, 1) | 122, 61 | (91, 92) | **1/5** |
| RR RR RR RR RR RU UR | −83 | (6, 1) | 575, 339 | (457, 457) | **1/6** |
| RR⁵ RU RR² UR | 73 | (8, 1) | 648, 297 | (472, 473) | **1/8** |

*Proof.* The states along E, C, X were computed in exact integer arithmetic (H ∈ ℤ[g]); C returns s₀ to s₀ exactly, so the
walk E·C^k·X passes through the same finite set of states for every k, and none of them except the two ends is (0, 0);
it ends at (0, 0). By Lecture IV.5 the pair is merged and irreducible. ∎
- Independent re-check (`check_all.py`): merges tested at the word level, W(u) = W(v) with W(u) = Σ 3^i g^{T−S_{i+1}},
  in ℚ(√−11) with basis {1, √−11} (no reduction mod t² + t + 3, no step machine), k = 0, 1, 2, 3, 7, 20; irreducibility
  from prefix vertex sums; also merged at the conjugate Ē1 (consistency). All pass.
- Wrong variants (must fail; all fail, 0 merges): the cycle with its first off-diagonal pair swapped with the preceding RR;
  the cycle with one RR removed; the same words at the b = −2 point 1 + √−2.
- Mirror: τ maps B₀ onto B₀ and content (a, b) to (b, a) (Theorem IV.3.5, PROVED (paper)); `check_families.py` checks
  the mirrored slope-1/3 family directly. So slopes → 4, 5, 6, 8 also occur.
- **CORRECTION to drafts_merge_graph §5 (proposed, not applied):** "CONJ: 1/3 and 3 are the exact extreme slopes of the
  support of B₀ (the infinite graph)" and "far-out cycles only approach 1/2, so the extremes are attained near the origin"
  are refuted. The box statements (R-fraction in [1/4, 3/4] on boxes with |d| ≤ 4) remain as VERIFIED on those boxes.
  The course Homework IV.1 text "(conjectured 1/3 and 3)" should be updated.

**CONJ C1.** inf slope = 0 and sup slope = ∞. Evidence: R-fractions 3/4, 4/5, 5/6, 6/7, 8/9 realized; all 5 admissible
steep cycles tested were connected to (0,0) in both directions by a best-first search within a few thousand states
(consistent with CONJ A, I_d = A_d). A proof would need (i) admissible gaps for infinitely many R-fractions (a discrete-log
condition 3^{|d|} ∈ −A/B·⟨3⟩ mod M; INFERENCE: holds for a positive proportion of shapes) and (ii) interior-ness, which is
CONJ A territory.

## 3. Part (b), lower side: a rigorous quadratic bound (Theorem 2)

**Potential.** For a state put δ := (3 − g)H − 3c_d ∈ ℤ[1/3][g]. Then δ = 0 exactly at the RR fixed point, and one step gives

  δ′ = ν δ + g ε,  ν = g·3^{sh},  ε = 3^{sh+1}c_d − c_{d′}.          (PROVED, one line from H′ = g3^{sh}H + c_{d′})

| step | ν | \|ν\| | ε |
|---|---|---|---|
| RR | g/3 | 3^{−1/2} | 0 (so δ′ = δ/ḡ exactly) |
| UU at d | g | 3^{1/2} | 2c_d, with 1 + \|c_d\| = 3^{\|d\|} |
| RU at d ≥ 0; UR at d ≤ 0 | g | 3^{1/2} | ∓2 |
| RU at d ≤ −1; UR at d ≥ 1 | g/3 | 3^{−1/2} | ∓2·3^{\|d\|−1} |

**Lemma 3.1.** On every interior state of an atom (1 ≤ j ≤ n − 1), δ is a nonzero element of 2ℤ[g].
*Proof.* H ∈ ℤ[g]: |H|_𝔭 ≤ 1 from the co-reach expression G_j = −Σ_{i>j}(m_i/m_j)κ_{d_i} (|x|_𝔭 = 1/3, |y|_𝔭 = 1,
d_i ≤ d_j + Δr), |H|_𝔭̄ ≤ 1 from the reach expression, and ℤ[1/3][g] ∩ O_𝔭 ∩ O_𝔭̄ = ℤ[g] (= O_K, disc −11)
(drafts_merge_graph Lemmas 2.1–2.2, rechecked). Parity: λ_e are 2-adic units and κ_d ∈ 2ℤ_(2), so G, H ∈ 2ℤ_(2)[g]; c_d is
even. So δ ∈ 2ℤ[g]. Nonzero: at d = 0, δ = (3 − g)H = 0 iff the state is (0, 0). At d ≠ 0, δ = 0 means H = H* = 3c_d/(3 − g).
Reduce mod 𝔭̄ = (g): 3/(3 − g) = ḡ/(ḡ − 1) ≡ −1 and c_d/2 ≡ 1 (d > 0) or ≡ −1 (d < 0), so H*/2 ≡ −1 (d > 0) or +1 (d < 0).
But on reached states H/2 mod 𝔭̄ lies in {0, 1} for d > 0 and in {0, −1} for d < 0 (residue lemma, drafts_merge_graph 2.3;
rechecked: with η := H/2 mod 𝔭̄, entering d = 1 from gap 0 gives η = 1 and entering d = −1 gives η = −1; inside a
sign region the rule is η′ = 1 − η (p′ steps R) or η′ = 1 (p′ steps U) for d > 0, and η′ = −1 − η (p steps R) or
η′ = −1 (p steps U) for d < 0; both sets are invariant). ∎

**Theorem 2.** Let an atom have p-content (a, b), r = #RU = #UR steps, D = max_j |d_j|. Then
  a ≤ (b + r − 2)(2D + 1) + r − 1 ≤ 4b² − b − 3,  and symmetrically  b ≤ (a + r − 2)(2D + 1) + r − 1 ≤ 4a² − a − 3.
*Proof.* Φ_j := log₃ N(δ_j) for the interior states. Φ₁ = log₃ 12 (first state (1, H = 2) or (−1, −2), δ = ∓2g) and
Φ_{n−1} = log₃ 36 (last state (±1, 0), δ = ∓6), so Σ_{j=1}^{n−2}(Φ_{j+1} − Φ_j) = 1. Each RR step contributes exactly −1
(δ′ = δ/ḡ). For a non-RR step, |δ′| ≤ |ν||δ| + √3|ε| and |δ| ≥ 2 (Lemma 3.1), so the gain is at most
2 log₃(|ν| + √3|ε|/2): UU: 1 + 2|d|; RU (d ≥ 0), UR (d ≤ 0): log₃ 12; RU (d ≤ −1), UR (d ≥ 1): 2log₃(1 + 3^{|d|}) − 1
≤ 2|d| − 0.47. All are ≤ 1 + 2D (D ≥ 1). The first and last steps are off-diagonal and not counted. With ρ = #RR and
#(non-RR) = b + r (ν_UU = b − r, since #U(p) = ν_UU + ν_UR = b and ν_RU = ν_UR because the gap returns to 0):
1 ≤ −ρ + (b + r − 2)(1 + 2D). And a = ρ + r, |d_j| ≤ r ≤ b. The symmetric bound is the same theorem for the mirrored
atom (τ preserves r and reverses the gap sequence, d^τ_{n−j} = d_j, and maps content (a, b) to (b, a)). ∎

- **Corollaries.** (i) Every row and column of B₀ is a polynomial (finite). (ii) An atom with max gap D has
  b ≥ a/(4D + 3) + 1 and a ≥ b/(4D + 3) + 1: bounded gap forces slopes in [1/(4D+3), 4D+3]. This is consistent with
  Theorem R: slope 1/8 needs gap 73 there. No uniform slope bound is claimed; C1 says there is none.
- VERIFIED (`check_bound.py`): all 342 atoms with T ≤ 15 (the course's count), every interior δ nonzero and in 2ℤ[g],
  every RR step divides N(δ) by exactly 3, every non-RR gain within its bound, and the inequality holds (max a/bound
  0.667). Wrong variant (must fail): the "far-out" gain 1 per non-RR step, a ≤ b + 2r − 3, is violated by 24 of the
  342 atoms. Observed max gains on an interior box (D = 3): UU at d = ±2 4.61 (bound 5), UU at d = 0 exactly 1 (bound 1,
  tight).
- Why the potential is not sharp (INFERENCE): the UU and large-|d| steps can gain 2|d| at once (small δ, large constant);
  Theorem R shows the gains are really used by steep cycles at large |d|.

**Theorem 3 (computer-assisted, exact; `rows.py`, `rows2.py`).** Rows 2, 3, 4 of B₀ at E1 are exactly
2y², 2y³ + 2y⁴ and 2y³ + 2y⁴ + 4y⁵ + 2y⁶.
*Proof.* By Theorem 2 (mirror form) an atom with a = 2, 3, 4 has b ≤ 11, 30, 57. For every such b all paths of content
(a, b) were enumerated (all C(a+b, a) of them), V(p) = Σ_i 3^{N_i} g^{n−i} reduced exactly in ℤ[g], equal-V classes
formed (Lemma IV.1.2), and every ordered pair tested for a proper prefix merge (gap 0 and equal prefix value). ∎
- Columns 2, 3, 4 follow by the mirror. **Fact IV.1.4 (row 2 = the smallest pair and its swap) and f_{3,E} = 2(E − 1)
  are upgraded from VERIFIED to PROVED (computer-assisted, finite).**
- Row 4 took 195 s (b ≤ 57, up to 5.2·10⁵ paths per content). Row 5 (b ≤ 92) was not attempted.

## 4. Self-attack (what I tried to break)

- *Is Theorem R a box artefact?* No box is involved: the witnesses are explicit words, and the final check recomputes W
  at the word level in a different arithmetic (basis {1, √−11}). Pumping is uniform in k because the cycle closes exactly.
  The k = 0, 1, 2, 3, 7, 20 members were checked directly.
- *Is "irreducible" the course's notion?* Yes: no proper nonempty prefix pair with equal content and equal vertex sum
  (Def. IV.1.3), tested directly on the paths, independent of the state machine.
- *Is slope b/a the grading of the conjecture?* Yes, drafts_merge_graph §5 uses #U/#R = b/a of p, and B₀ is graded
  x^{#R} y^{#U} of the first path.
- *Theorem 2 gaps.* The proof needs δ ≠ 0 on interior states. This uses the residue lemma (only the 𝔭̄ half, reach side),
  which I rederived. It also needs |δ| ≥ 2, from δ ∈ 2ℤ[g] and the norm form p² − pq + 3q² ≥ 1 on nonzero ℤ².
  The first and last step exclusions are exact: B₀ elements start and end off-diagonal.
- *Theorem 1 novelty.* Elementary. The ladder nodes (d, 0) are admissible in the sense of drafts_merge_graph's N1
  (H = 0), consistent with CONJ A there. The mechanism is the identity g² + g + 3 = 0 applied once per block.
- *Not claimed:* CONJ A for |d| ≥ 2; exact extreme slopes; anything about θ_c, Lemma D or Collatz.

## 5. Reproduce (system python on this machine; run from experiments/e552_merge_slopes through ../run_capped.sh)

```
R="./run_capped.sh --mem=3 --rss=3 --cores=1 --timeout=1500 python3"
$R/check_all.py                 # ladder + the five steep families + wrong variants, independent arithmetic (2 s)
$R/check_families.py            # ladder, generalized ladder, slope-1/3 family + mirror, wrong variants (2 s)
$R/check_bound.py 14            # Theorem 2 on all 342 atoms with T <= 15 (4 s)
$R/rows.py 3 ; $R/rows2.py 4    # Theorem 3 (4 s; 195 s)
$R/ladder_gf.py                 # ladder series vs brute force, vs B0 table, threshold 0.54544
$R/steep.py 9 2500 ; $R/steep2.py 2 9 700        # admissible gaps of steep cycles
$R/bestfirst.py 3 -9 2 3000000  # witness search (appends to witnesses.json); likewise "2 -3", "5 -83",
                                # "RR.RR.RU.RR.RR.UR 14", "RR.RR.RR.RR.RR.RU.RR.RR.UR 73"
$R/nullwords.py 22              # null words
```
Helper modules: sm.py (integer step machine), cyc.py (ℚ(g) arithmetic). Exploration scripts: search1.py, maxcyc.py,
potential.py, bandcyc.py, rrcyc.py (the scan that first found the gap −9 cycles), connect.py.

## Review (fresh referee, 2027-01-02): every main claim HOLDS

T1 ladder HOLDS (identity re-derived; A₂ checked at the word level in ℚ(√−11); A_k, k ≤ 30, and all 128 generalized
ladder words with a + b ≤ 16 are atoms; wrong variant RR·UU gives 0). Fix: state Lemma 1.1 for all d including d = 0
(Theorem 1 uses it for s₁). T1′ HOLDS (threshold 0.545443089 at 50 digits; weaker than 0.56361, no new consequence).
R HOLDS (all five families checked at the word level, mod 2⁶¹−1 too, k up to 50; cycle closure re-verified with an
independent (d, G) machine; irreducible pairs are free-monoid basis elements). Explicit finite counterexamples, exact:
(499, 166) (gap −9 family, k = 111, slope 0.3327 < 1/3) and (3672, 873) (gap 73 family, k = 400, slope 0.238 < 1/4).
T2 HOLDS (rests on drafts_merge_graph Lemmas 2.1–2.3 and Theorem IV.3.5; algebra, nonvanishing of δ, gain bounds,
telescoping and the mirror step re-derived; checked on the steep families up to |d| = 83). T3 HOLDS, computer-assisted
(rows 2–4 reproduced by an independent enumerator). Side question: e538's shells ≤ 25 are complete (exhaustive check,
0 atoms outside the cone); the first cone violation is at N = 27, content (18, 9), which corrects course Fact IV.5.1
("only at a + b ≥ 30"); the weak cone a ≤ 2b still holds there (tight). Labels justified; C1 correctly CONJ; novelty: none
prior in the repo; the ladder is elementary.
