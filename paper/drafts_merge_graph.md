# The state graph of merged path pairs at E1 is infinite (draft, e540; 2027-01-02)

Answers I102 and the task "is the set of states reachable from (0,0) and co-reachable to (0,0) finite?".
Context: drafts_mirror_renewal.md (B = {RR, UU} ∪ B₀, K = 1/(1 − x − y − B₀), Prop 4.1, Cor 4.2),
drafts_E1a_B0.md (CORRECTION block and review: (δ, F) state graph, false support cone, (20,10) pair, slope-1/3
family), e1_theory §2 (carry F, three-place bounds, Lemma 2.4 finiteness *given* an archimedean bound), §6.1–6.4
(two-place picture, CONJ E1-b), §9.2 (merges as lattice-path identities). Script: `experiments/e540_merge_state_graph.py`.
Prior-art grep (paper/*.md: "co-reachable", "interior state", "state graph", "transfer matrix", "finite type",
"neighbour set"): e1_theory §6 table says "Feng, Lalley (finite type at Pisot λ) … lower side only: §3 (states not
finite)", an assertion about the *open* pair chain, with no proof that the merge (reachable ∩ co-reachable) graph is
infinite; the referee scripts for I102 explore bounded boxes only. No characterization of the co-reachable states
found. Not reviewed yet. **Nothing here bears on the Collatz conjecture.**

## 0. Summary

- **The right state (§1).** Read the two paths *time-synchronously* (one path step of each at a time, not one letter
  of each). The state is (d, G) with d = #R(p) − #R(p′) and G = D/m(p) ∈ ℤ[1/3][g] = O_K[1/3]; one step is
  d′ = d + e − e′, G′ = λ_e G + 1 − 3^{−d′}, λ_R = g/3, λ_U = g. First returns to (0,0) are exactly B₀ ∪ {RR, UU}
  (every prefix merge, concatenation or glue, is a visit of (0,0)). PROVED (paper), elementary.
- **Local constraints, and nothing archimedean (§2).** On any walk (0,0) → (0,0), H := 3^{d⁺}G lies in 2ℤ[g]
  (𝔭 from co-reachability, 𝔭̄ from reachability, 2 from parity), and for d ≠ 0 a residue condition holds:
  H/2 ≢ −sgn(d) mod 𝔭 and mod 𝔭̄. PROVED (paper). The mirror gives Co = Φ(Reach) with
  Φ(d, G) = (d, 1 − 3^{−d} − σ(G)) (PROVED (paper); VERIFIED on 3000 witnesses, 0 failures; without σ it fails).
- **Theorem 3.1 (computer-assisted, exact arithmetic).** At E1 and at b = −2, for d ∈ {−1, 0, 1}, *every* state
  allowed by the local constraints is reachable and co-reachable: I_d = A_d. In particular I_0 = 2ℤ[g].
  So the answer to the key question is **no: the interior state set is infinite, and unbounded at the complex place
  already at d = 0.** B₀ is the first-return series of an infinite graph; there is no finite transfer matrix and no
  exact θ_B from this route. (Not claimed: that B₀ is irrational.)
- **CONJ A.** I_d = A_d for every d ∈ ℤ (so d is unbounded too). VERIFIED on boxes for |d| ≤ 2 (100 % of the [**CORRECTION (review):** the d = −2 row of §3's table is 2/5, box-limited; the referee's best-first search found reach and co-reach witnesses for 20/20 random admissible states at d = ±2 on E1]
  admissible points with |G|² ≤ 32, 0 non-admissible states ever reached); non-empty for |d| ≤ 6.
- **Control g = −1 (VERIFIED).** The opposite geometry: I_0 = {0} and I_d is a finite Cantor set of 2^{|d|} states
  (H ∈ ±2·{Σ_{k<|d|} ε_k 3^k, ε_k ∈ {0,1}}), independent of the archimedean box. The graph is infinite only along
  the d-line: a one-parameter family, matching the square-root (critical) singularity of K(−1).
- **Finite boxes still give rigorous lower bounds (§4).** Restricting the walks to a finite box gives a finite
  transfer matrix and a coefficientwise lower bound B₀^{box} ≤ B₀, summed over *all* lengths. With the swap-symmetric
  box (|d| ≤ 4, |G| ≤ 64, 1.5·10⁶ states) the root of X + Y + B₀^{box} = 1 is **θ = 0.563631**, above the window
  certificate 0.56294 (e537) and above e538's point estimate 0.56343.
  - Interval certificate (directed-rounding floats on the exactly built graph): **Q_n(E1) → ∞ on (½, 0.56361]**
    (PROVED, computer-assisted; review pending; was 0.56294).
  - b = −2: box value 0.516234 (D = 4, sym R² = 1024), certified **Q_n(g_{−2}) → ∞ on (½, 0.51621]** (was 0.51458).
    This lies *above* e538's direct estimates at b = −2 (0.5145–0.5153; raw λ₁₅ crossing 0.51417). Since
    θ_c ≥ θ_B rigorously, those direct finite-depth extrapolations are biased low by ≥ 10⁻³ there. **CORRECTION (review):** by about 0.9·10⁻³ (0.51621 − 0.5153), not ≥ 10⁻³.
  - The box values still rise with the box (INFERENCE: θ_B ≈ 0.5638–0.5642). This **contradicts** the e538 reading
  "θ_B ≈ 0.5634, geometric end of the bracket", and moves θ_B to the upper half of [0.5633, 0.5643], next to the
  direct θ_c(E1) ≈ 0.563–0.565.
- **Tables (VERIFIED).** The exact first-return DP on this graph (no box; lattice and residue pruning only)
  reproduces the e538 tables coefficient by coefficient: E1 B₀ and c_{L,E} on all 255 grades of (a ≤ 16, b ≤ 14),
  b = −2 on all 224 grades of (a ≤ 15, b ≤ 13), 0 mismatches. Wrong variant: cutting the state set to |d| ≤ 2,
  |G|² ≤ 12 loses 11.4·10⁶ of the 11.5·10⁶ E1 walks (87 grades differ, the first at (5, 5)).
- **Pure loops are forbidden (PROVED (paper)).** The RR fixed point (in the lattice iff 4 | d) always violates the
  𝔭̄ residue condition, and the UU fixed point the 𝔭 one. This is why "no pure (1,1) loops" was found (I102).
- **Extreme cycle means (VERIFIED on boxes; CONJ for the infinite graph).** Interior cycles have R-fraction in
  exactly [1/4, 3/4], i.e. support slopes b/a ∈ [1/3, 3] (the referee's slope-1/3 cycle and its mirror are extreme).
  **CORRECTION (2027-01-02, drafts_merge_slopes, reviewed):** false for the infinite graph. Pumpable interior cycles at gaps −9, 14, −83, 73 give slopes → 1/4, 1/5, 1/6, 1/8 (and mirrors → 4 … 8); explicit atoms (499, 166) and (3672, 873). The box facts on |d| ≤ 4 stand.

## 1. The time-synchronous state

Notation as in drafts_mirror_renewal §1: a word u ↔ path p(u) ∈ {R, U}^{T−1}, vertex monomials
m(q) = ξ^{#R(q)} η^{#U(q)} with ξ = 3/g, η = 1/g, and for equal content W(u) = W(v) ⟺ Π(p) = Π(p′)
(e1_theory Lemma 9.1). For two paths of the same length j put

  d_j = #R(p_{≤j}) − #R(p′_{≤j}),  D_j = Σ_{i≤j} (m(p_{≤i}) − m(p′_{≤i})),  G_j = D_j / m(p_{≤j}).

Since ξ/η = 3, m(p′_{≤j})/m(p_{≤j}) = 3^{−d_j}, and one more step (e, e′) (e = 1 iff p steps R) gives

  **d′ = d + e − e′,  G′ = λ_e G + 1 − 3^{−d′},  λ_1 = 1/ξ = g/3,  λ_0 = 1/η = g.** (PROVED, one line.)

- G ∈ ℤ[1/3][g]: λ_0 ∈ ℤ[g], λ_1 = g/3 and 1 − 3^{−d} ∈ ℤ[1/3].
- The prefix pair of length j is merged iff (d_j, G_j) = (0, 0). So merged path pairs = walks (0,0) → (0,0),
  their B-factorization = the cut at every intermediate visit of (0,0), and B₀ = first-return walks other than the
  one-step loops RR, UU. Content grading: x per R-step of p, y per U-step of p (on closed walks one may use the
  symmetric weights RR = x, UU = y, RU = UR = √(xy)).
- Relation to the draft's (δ, F) (e1_theory Lemma 2.1, drafts_E1a_B0 review). (δ, F) is read *letter-synchronously*
  (after l letters of both words). It sees only the concatenation merges (RR cuts); the glue merges (UU cuts) need
  the extra transition rule of the referee's cone3.py. Both normalize the same difference D, so the two graphs have the
  same reach/co-reach structure, but only (d, G) has B₀ as its first-return set. All statements below are for (d, G).

## 2. Local constraints and the mirror (PROVED (paper))

Places of K = ℚ(√−11) that see G: 𝔭 (our 3-adic embedding, g ≡ 2), 𝔭̄ (g ≡ 0, (g) = 𝔭̄), ∞ (|g| = √3), and 2.
|g/3|: 𝔭 3, 𝔭̄ 1, ∞ 3^{−1/2};  |g|: 𝔭 1, 𝔭̄ 1/3, ∞ 3^{1/2}. (Forward R-steps expand at 𝔭, U-steps contract at 𝔭̄, and at
∞ R contracts while U expands: no place is contracting for both letters.)

**Lemma 2.1 (co-reachable ⇒ 𝔭-bound).** If (d, G) at time j lies on a walk that reaches (0,0) at time n, then
|G|_𝔭 ≤ 3^{d⁺}.
*Proof.* G = −Σ_{i=j+1}^{n} (m(p_{≤i})/m(p_{≤j}))(1 − 3^{−d_i}), and m(p_{≤i})/m(p_{≤j}) = ξ^{Δr}η^{Δu} (Δ over (j, i]).
At 𝔭, |ξ| = 1/3 and |η| = 1, so the term has size ≤ 3^{−Δr}·3^{d_i⁺}, and d_i ≤ d + Δr. ∎

**Lemma 2.2 (reachable ⇒ 𝔭̄-bound).** If (d, G) is reached from (0,0), then |G|_𝔭̄ ≤ 3^{d⁺}.
*Proof.* G = Σ_{i≤j} (g/3)^{Δr} g^{Δu} (1 − 3^{−d_i}) (Δ over (i, j]). At 𝔭̄ the term is ≤ 3^{−Δu + d_i⁺}, and
d_i = d + Δu − Δu′ ≤ d + Δu. ∎

**Parity.** λ_0, λ_1 are 2-adic units and 1 − 3^{−d} ∈ 2ℤ_{(2)}, so G ∈ 2·ℤ_{(2)}[g] along every walk from 0.
Together: **on every walk (0,0) → (0,0), H := 3^{d⁺}G ∈ 2ℤ[g]** (ℤ[1/3][g] ∩ O_𝔭 ∩ O_𝔭̄ = ℤ[g]).

**Lemma 2.3 (residue lemma).** If (d, G) is reached from (0,0) and d ≠ 0, then H/2 mod 𝔭̄ ∈ {0, 1} for d > 0 and
∈ {0, −1} for d < 0.
*Proof (d > 0).* In 3^d G/2 = Σ_{i≤j} 3^d (g/3)^{Δr}g^{Δu}(1 − 3^{−d_i})/2, the 𝔭̄-valuation of term i is
d + Δu − d_i⁺ ≥ 0, with equality iff d_i = d + Δu, i.e. iff p′ made only R-steps on (i, j]. So only the last
k + 1 indices i = j − k, …, j count, k the length of the terminal R-run of p′ (the run cannot reach i = 0, since
d_0 = 0 < d). For them the term is ≡ −(g/3)^{j−i}/2 = −β^{−(j−i)}/2 ≡ (−1)^{j−i} mod 𝔭̄ (β = 3/g ≡ −1, 1/2 ≡ −1).
The sum Σ_{n=0}^{k} (−1)^n is 1 or 0. For d < 0 the surviving terms are those with Δu = 0 (p made only R-steps),
each ≡ (−1)^{j−i+1}, sum ∈ {−1, 0}. ∎

**Lemma 2.4 (mirror).** At a 3-reciprocal point (σ(g) = 3/g), (d, G) is co-reachable iff Φ(d, G) :=
(d, 1 − 3^{−d} − σ(G)) is reachable. More precisely, if the prefix pair (A, A′) reaches (d, G_A), then the mirrored
pair (τA, τA′) (τ = reverse ∘ swap) leads from Φ(d, G_A) to (0,0).
*Proof.* Start at (d, G) with p at monomial M, p′ at M·3^{−d}. After (τA, τA′) the accumulated difference is
D_end/M = G − 1 + 3^{−d} + ξ^{u}η^{r}σ(Π_A − Π_{A′}) by Π_{τq} = ξ^{#U(q)}η^{#R(q)}σ(Π_q) (drafts_mirror_renewal
Thm 3.2) and ξ^{u′}η^{r′} = 3^{d}ξ^{u}η^{r}; with Π_A − Π_{A′} = m_A G_A and ξ^uη^rσ(m_A) = 1 this is
G − (1 − 3^{−d} − σ(G_A)), and the end gap is d − d = 0. ∎
Φ is an involution. With Lemma 2.3 it gives the 𝔭-half of the residue condition: **co-reachable, d > 0 ⇒
H/2 ≢ −1 mod 𝔭; d < 0 ⇒ H/2 ≢ +1 mod 𝔭.** (σ swaps 𝔭 and 𝔭̄; H_Φ/2 ≡ 1 − σ(H/2) mod 𝔭̄ for d > 0.)

Write A_d for the set of (d, G) with H ∈ 2ℤ[g] and (d ≠ 0) both residue conditions ("N1"). Then I_d ⊆ A_d, and
Φ(A_d) = A_d. VERIFIED on the boxes of §3: no reached state violates the 𝔭̄ half, no co-reached state the 𝔭 half.

**There is no archimedean constraint.** Neither representation bounds |G|_∞: reachable G is large after U-heavy
stretches of p, co-reachable G is large before R-heavy stretches. e1_theory Lemma 2.4 (finiteness of V_{D,R}) needs an
∞-bound R as a hypothesis; §3 shows no such bound holds on the merge graph.

## 3. The interior set equals the admissible lattice (Theorem 3.1)

**Theorem 3.1 (PROVED, computer-assisted, exact arithmetic; e540 `descent`).** Let g be E1 (b = 1) or the root
≡ 2 mod 3 of x² − 2x + 3 (b = −2), and d ∈ {−1, 0, 1}. Every state of A_d is reachable from (0,0) and
co-reachable to (0,0). Hence I_d = A_d; in particular **I_0 = {(0, G) : G ∈ 2ℤ[g]}**.

*Proof.* By Lemma 2.4 and Φ(A_d) = A_d it suffices that A_d ⊆ Reach. Descent on the integer N(H):
- A *segment* is a path-pair word w from gap d back to gap d with u > r (p-content (r, u)); it acts by
  G ↦ μG + ν with μ = (g/3)^r g^u, |μ|_∞ = 3^{(u−r)/2} > 1. The preimage of H is H′ = (H − 3^{d⁺}ν)/μ, and
  |H′| ≤ (|H| + 3^{d⁺}|ν|)/3^{(u−r)/2} < |H| as soon as |H| > thr(w) := 3^{d⁺}|ν|/(3^{(u−r)/2} − 1).
- H′/2 = ((H/2)β^r − X)/g^u with X = 3^{d⁺}νβ^r/2. So w applies to H (H′ ∈ A_d) iff X ∈ ℤ[g], H/2 ≡ Xβ^{−r}
  mod 𝔭̄^u, and the residues of H′ are admissible. These depend only on (H/2 mod 𝔭, H/2 mod 𝔭̄^{u+1}): each
  segment covers a finite union of (𝔭-class) × (𝔭̄-adic ball).
- Covering (all segments of length ≤ 12, d = ±1; ≤ 10 for d = 0 at E1): the balls of the segments with
  thr ≤ T cover every admissible class, with T = 3 (E1, d = 0; 3400 balls), T = 4 (E1, d = ±1, H-units; 36 763 balls);
  b = −2: T = 1.5 (d = 0), 4.5 (d = 1), 4 (d = −1).
- Base: every admissible H with |H| ≤ T is reachable (BFS witnesses, replayed exactly; 3 resp. 5 points).
- Strong induction on N(H) then gives A_d ⊆ Reach.
- Float use: only in the comparison thr ≤ T. Every admissible H with T < |H| ≤ 4T was checked exactly
  (preimage admissible, smaller norm, replay lands on H): E1 68 + 48 + 48, b = −2 22 + 80 + 56 cases, 0 failures.
  Beyond 4T the inequality has slack. ∎

- Wrong variants: every non-admissible H with |H| ≤ T lies outside I (box check, 4–6 points per d, 0 found).
  With segments of length ≤ 10 only, the d = 1 covering fails (486 classes at depth 11 stay uncovered even at
  T = 20 in H-units); length 12 closes it. At d = 0 the segments of length ≤ 10 with u ≤ 3 (no ball deeper than
  𝔭̄³) leave two 𝔭̄-adic balls uncovered; balls up to depth 10 are needed.
- d = ±2 at length 12 do **not** close (e.g. d = −2: 46 656 of the depth-13 classes uncovered at T = 20, where the
  constants 1 − 3^{2} are large); this needs longer segments or larger T, not attempted.
- **Corollary 3.2.** The set of states that are both reachable and co-reachable is infinite; its G-coordinate is
  unbounded at the complex place (already at d = 0). So B₀ and K are not given by a finite transfer matrix. **CORRECTION (review), sharpened:** what is proved is that distinct interior states are Myhill–Nerode inequivalent, so the merge *language* is not regular and no finite deterministic state graph exists. Whether the commutative series B₀ is rational stays open.
- **Reading (INFERENCE).** At d = 0, ±1 *every* state that passes the 3-adic survival bound (Lemma 2.1) and the two
  residue conditions extends to an exact merge. The closed part (merges) and the open part (surviving non-merged
  pairs) live on the same infinite graph; they differ only by returning to (0,0). CONJ E1-a then says the
  first-return series of this graph does not grow slower than its walks. That is a recurrence (Vere-Jones
  ρ-recurrence) question for an infinite graph that is hyperbolic at ∞ (R contracts, U expands), the same place
  where e1_theory §6.4 puts CONJ E1-b.

**CONJ A (all d).** I_d = A_d for every d ∈ ℤ. Evidence (VERIFIED, box |d| ≤ 4, |G|² ≤ 256, e540 `struct`):

| d | lattice points, |G|² ≤ 32 | admissible | in I(box) |
|---|---|---|---|
| −2 | 13 | 5 | 2 (box-limited: constants 1 − 3² are large) |
| −1 | 13 | 5 | 5 |
| 0 | 13 | 13 | 13 |
| 1 | 137 | 59 | 59 |
| 2 | 1233 | 546 | 546 |

- b = −2: the same pattern (0: 17/17; 1: 71/71; 2: 642/642; −2: 2/7, box-limited).
- The admissible density is 4/9 for d ≠ 0, with the reach and co-reach residue conditions independent (the reached
  set alone has density 2/3).
- |I(box)| grows like the area: 763, 2906, 11 294, 46 447 for |G|² ≤ 4, 16, 64, 256 (|d| ≤ 4).
- Non-empty I_d for every |d| ≤ 6 (box D = 6). "d unbounded on merges" is part of CONJ A; not proved here.

## 4. Consequences for B₀ and θ_B

### 4.1 No exact θ_B from a finite graph; box transfer matrices instead

For a finite box 𝔅 = {|d| ≤ D, |G| ≤ R} (or the swap-symmetric box: |G| ≤ R for d ≥ 0, |3^d G| ≤ R for d < 0,
which is invariant under exchanging the two words) let I(𝔅) be the states reachable and co-reachable inside 𝔅.
B₀^𝔅(x, y) := the sum over first-return walks whose interior stays in I(𝔅) ∖ {0} equals a^T(1 − M_𝔅)^{−1}b, a finite
transfer matrix (or +∞ if ρ(M_𝔅) ≥ 1). PROVED (paper): B₀^𝔅 ≤ B₀ coefficientwise, B₀^𝔅 ↑ B₀ as 𝔅 ↑, and
X + Y + B₀^𝔅 > 1 at θ implies Q_n(E1) → ∞ at θ. (Cor 4.2 of the mirror note works for any subfamily of B₀ pieces,
not only for full content windows; a finite truncation of the subfamily already exceeds 1.)
So θ(𝔅) := root of X + Y + B₀^𝔅(X, Y) = 1 is a lower bound for θ_B that counts walks of *every* length inside 𝔅.
This is the transfer-operator route that survives the infinite graph: truncate in state space, not in length.

### 4.2 Numbers (VERIFIED, floats; Neumann iteration to 1e−15; e540 `transfer`)

E1, plain box |G|² ≤ R² at every d:

| D \ R² | 64 | 256 | 1024 | 4096 | 16384 | 65536 | 262144 |
|---|---|---|---|---|---|---|---|
| 1 | | | | 0.558218 | | 0.558219 | |
| 2 | | | | 0.559728 | 0.559750 | 0.559753 | 0.559754 |
| 3 | 0.560202 | 0.560832 | 0.561632 | 0.562928 | 0.563026 | 0.563051 | |
| 4 | | 0.561067 | 0.561896 | | | | |

E1, swap-symmetric box (much more efficient):

| D \ R² | 4 | 16 | 64 | 256 | 1024 | 4096 | 16384 |
|---|---|---|---|---|---|---|---|
| 2 | | | 0.559444 | | | | |
| 3 | | 0.560811 | 0.562446 | 0.562847 | 0.562991 | 0.563041 | 0.563057 |
| 4 | 0.560219 | 0.561074 | 0.562853 | 0.563346 | 0.563549 | **0.563631** (1.52·10⁶ states) | |
| 5 | 0.560257 | 0.561154 | 0.562990 | 0.563526 | (memory) | | |
| 6 | | 0.561167 | 0.563020 | | | | |

- At fixed D the R-limit is reached geometrically: D = 2 → 0.559754, D = 3 → 0.56306, D = 4 → ≈ 0.56368
  (increments 2.0e−4, 8.2e−5: ratio 0.41).
- The D-increments do not shrink fast: +1.5e−3 (1→2), +3.3e−3 (2→3), ≈ +6e−4 (3→4), and D = 5 is ahead of D = 4 by
  1.8e−4 at R² = 256. INFERENCE: θ_B ≈ 0.5638–0.5642.
- Comparison.
  - Window certificate (17, 14), e537: 0.56294. The D = 3 boxes pass it from R² ≈ 4096 on.
  - e538 shell extrapolation: 0.56343 (geometric), 0.56353 (trend), 0.56425 (power law); bracket [0.5633, 0.5643].
    The box lower bound 0.563631 already **refutes the geometric point estimate** and the low half of the bracket. **CORRECTION (review):** 0.563631 is a float value, not certified; the certified 0.56361 refutes only [0.5633, 0.56361], about 30 % of the bracket.
    The power-law end is compatible.
  - Direct θ_c(E1): raw λ₁₇ crossing 0.56300; extrapolations 0.5634–0.5640; Aitken range 0.563–0.565.
    So θ_B is close to the direct value, within the direct's own uncertainty. Consistent with CONJ E1-a
    (INFERENCE, not a test: both sides are still moving).
- Why the shell truncation underestimated (INFERENCE): the box sums contain long walks that stay at moderate d and G,
  of any length, which a content window cuts off. The shell ratios of e538 §4 measured only short merges.

### 4.3 Certificate status

The box value at θ < θ(𝔅) can be certified with the same cell argument as e537 CERT (X decreasing, Y increasing, all
coefficients ≥ 0), using a downward-rounded Neumann iteration. Each iterate is scaled by (1 − 10⁻¹²), which dominates
the rounding of a nonnegative sparse mat-vec with at most 5 terms per row, and the weights are rounded down by 10⁻¹⁵.
e540 `transfer` with CERT=1 implements this.
- The dot products a·z have at most 2 nonzero terms, and the mat-vec rows at most 4 entries plus b, so the relative
  rounding error is ≤ 6u ≈ 7·10⁻¹⁶ per step.
- The truncated Neumann sum (900 iterates) is a lower bound whether or not it has converged.
- Run on (D = 4, sym, R² = 4096; 1 521 652 interior states, 2 429 534 edges; 346 s):
  **X + Y + B₀^𝔅 > 1 on [½, 0.56361], 16 cells, min margin 9.7·10⁻⁶.**
- Hence **Q_n(E1) → ∞ on (½, 0.56361]** and θ_B ≥ 0.56361.
  - Label: PROVED (computer-assisted, directed-rounding floats on an exactly built graph), review pending, not LEAN.
  - It improves e537's (½, 0.56294].
  - It rests on Cor 4.2 of the mirror note applied to a sub-family of B₀ (a finite sub-family suffices, because the
    certified sum exceeds 1 by 9.7·10⁻⁶).
- Consistency check: on (D = 3, sym, R² = 16) at θ = 0.56, the transfer value 0.10711185 equals the box-restricted
  first-return DP summed to length 120 (0.1071118482); the DP to length 40 already gives 0.1071118478.
- Control of the certificate code: on (D = 3, sym, R² = 64) it certifies [½, 0.56242], matching the float root
  0.562446.

## 5. Support slopes and cycle means

- **Pure loops (PROVED (paper)).** RR at gap d has the fixed point G* = (1 − 3^{−d})/(1 − g/3). It lies in the lattice
  iff 5 | 3^d − 1 (the prime over 5 dividing 3 − g; N(3 − g) = 15), i.e. iff 4 | d. At 𝔭̄,
  3^d G*/2 ≡ (3^d − 1)·β/(2(β − 1)) ≡ −1 mod 𝔭̄ for d > 0, the forbidden residue of Lemma 2.3 (and +1 for d < 0).
  So no state on a merge is RR-fixed, and by the mirror none is UU-fixed. This explains I102's "no pure (1,1) loops".
- **Long RR runs are allowed.** From (d, G* + β^m w) with 3^d w/2 ≢ 0 mod 𝔭̄, RR^m gives (d, G* + w), and every
  intermediate state passes both residue tests. Under CONJ A these runs lie in I. They sit far out at ∞
  (|G| ≈ 3^{m/2}|w|), and returning to the start needs a U-excess ≈ m. So far-out cycles have R-fraction → 1/2
  (INFERENCE), and the extreme slopes come from cycles at bounded height, where the additive constants 1 − 3^{−d} matter.
- **Numbers (VERIFIED, e540 `cycles`).** On the swap-symmetric boxes (D, R²) = (2, 256), (3, 64), (3, 256),
  (4, 64) (up to 22 554 interior states), the R-fraction of p over cycles of I ∖ {(0,0)} lies in **[1/4, 3/4]**:
  - max-plus value iteration (K = 4000) gives 0.2500 and 0.7500 from D = 3 on (D = 2: 0.3330, 0.6670);
  - an exact integer Bellman–Ford test (weights 4e − 3 and 1 − 4e) shows that no cycle leaves [1/4, 3/4] in these
    boxes;
  - 3/4 is attained by the referee's cycle (letters (1,1)³(2,1)(1,2)(2,2), content 6 R : 2 U), and 1/4 by its
    mirror.
  So the support slopes of B₀ (#U/#R = b/a) are **1/3 and 3** on every box tested. CONJ: these are the exact
  extreme slopes of the support of B₀ (the infinite graph). Far-out cycles only approach 1/2 (above), so the
  extremes are attained near the origin.
  **CORRECTION (2027-01-02, drafts_merge_slopes, reviewed):** the CONJ and the 'near the origin' INFERENCE are refuted: the steeper cycles sit at gaps far outside |d| ≤ 4 (admissible gaps lie on arithmetic progressions such as −3 + 11ℤ, −9 + 44ℤ). New CONJ C1 there: extreme slopes 0 and ∞. Rigorous bound (PROVED (paper)): a ≤ 4b² − b − 3 and its mirror.
  - With (0,0) included, the trivial loops RR, UU give 0 and 1.
  - The guessed cone a + 1 ≤ 2b (slope ≥ 1/2) is false, as the review found; the observed cone is a ≤ 3b + O(1),
    b ≤ 3a + O(1).

## 6. Controls

- **g = −1 (VERIFIED).** The DP on the (d, G) graph matches brute-force W(−1) merges: 71 grades with T ≤ 13,
  0 mismatches; c_{2,2} = 5, c_{3,1} = 3. The interior set is box-independent (|G| ≤ 20, 80, 320 give the same
  13 resp. 29 states for |d| ≤ 2, 3).
  - I_0 = {0}, and I_d = ±{2·Σ_{k<|d|} ε_k 3^k, ε_k ∈ {0, 1}} (as H), so |I_d| = 2^{|d|} (VERIFIED |d| ≤ 5).
  - So at −1 the graph is finite in every d-slab and infinite only along d: the one-parameter family of the task,
    and a 1-dimensional walk in d, which is consistent with the local-limit square-root singularity of
    K(−1) (drafts_E1a_B0 §4.1).
  - E1 is different in kind: infinite at fixed d, through the complex place.
  - Slab truncations on the slice x = y (root of 2x + B₀^𝔅(x, x) = 1, exact value 1/3): 0.356502, 0.342076,
    0.336064, 0.335161, 0.334641, 0.334314 for |d| ≤ 2, 4, 8, 10, 12, 14. The error decays like D^{−1.8…−1.9}
    (≈ 1/D², the principal-eigenvalue correction of a critical 1-dimensional walk cut at ±D). Compare e538's shell
    truncation at N = 24: 0.34522. The slow, power-law convergence is the signature of criticality. At E1, by
    contrast, the R-direction converges geometrically at fixed D (§4.2).
- **b = −2 (VERIFIED / PROVED as stated).** Same structure as E1:
  - Lemmas 2.1–2.4 hold verbatim (β ≡ −1 mod 𝔭̄, since b ≡ 1 mod 3);
  - Theorem 3.1 holds for d ∈ {−1, 0, 1};
  - the tables are reproduced exactly (224 grades).

  Swap-symmetric box thresholds:

  | (D, R²) | (2, 64) | (3, 256) | (3, 1024) | (4, 256) | (4, 1024) | (5, 256) |
  |---|---|---|---|---|---|---|
  | θ(𝔅) | 0.512930 | 0.514556 | 0.514998 | 0.515563 | 0.516234 | 0.515824 |

  - CERT on (4, 1024) (566 060 states): X + Y + B₀^𝔅 > 1 on [½, 0.51621], 13 cells, min margin 2.7·10⁻⁵.
  - Compared with e537 (½, 0.51458], e538 shells 0.5162–0.5213 and e538 direct 0.5145–0.5153: the direct estimate
    is refuted from below; the shell geometric value 0.51623 is already reached (**CORRECTION (review):** by the float root 0.516234 only; the certified 0.51621 is below it) and the box values are still rising.

## 7. Open, and what would change the picture

- CONJ A for |d| ≥ 2 (longer segment lists; the descent machinery is in e540).
- A *proof* that d is unbounded on merges (equivalently, I_d ≠ ∅ for all d).
- Larger boxes. The pure-python BFS caps us near 1.5·10⁶ states at 4 GB; a numpy BFS would allow D = 5, R² ≥ 1024,
  and the certificate would follow the box.
- Why e538's direct λ_k extrapolations are low at b = −2 (by ≥ 10⁻³): the open part converges slowly (cf. the
  e538 review's "neutral open part").
- The recurrence reading of E1-a (§3): is the renewal root inside the domain of B₀ (ρ_int(θ_B) < 1 on the infinite
  interior graph)? The box spectral radii at θ = 0.562 rise with the box (0.844 → 0.897 at D = 3), so this is not
  settled by the boxes.
- Not claimed: anything about boundedness of Q_n at E1, Lemma D, or the upper side of the E1 gap.

## 8. Reproduce

```
cd experiments; R="./run_capped.sh --mem=3.5 --rss=4 --cores=1 --timeout=3000"
$R python e540_merge_state_graph.py struct 1 4 256           # N1, mirror, CONJ A fractions (4 s)
$R python e540_merge_state_graph.py descent 1 0 10           # Theorem 3.1, E1, d = 0 (8 s)
$R python e540_merge_state_graph.py descent 1 1,-1 12        # d = +-1 (2 x 110 s); b = -2: descent -2 0,1,-1 12
$R python e540_merge_state_graph.py tables 1 16 14           # vs e538 tables (105 s); tables -2 15 13 (131 s)
SYMBOX=1 $R python e540_merge_state_graph.py transfer 1 4 4096 0.5636   # box threshold (~1 min); CERT=1 certificate
$R python e540_merge_state_graph.py control 16               # g = -1
$R python e540_merge_state_graph.py cycles 1 3 256           # cycle means on a box
```


---

**Review (2027-01-02, fresh referee; independent code in scratch).** (1) Certified ranges: HOLDS WITH CAVEATS. Step rule rederived; first returns = B = {RR, UU} ∪ B₀ checked against B₀ built straight from W in ℤ[g] (0 mismatches, T ≤ 14, both points); box walks are a genuine sub-family of B₀ with correct weights; Cor 4.2 applies to any subset S ⊆ B₀ (to be written out); rounding sound (add a subnormal-underflow line and the IEEE round-to-nearest reliance). Reruns: b = −2 (4, 1024) sym reproduces [½, 0.51621] exactly (margin 2.749e−5); E1 (4, 1024) sym gives [½, 0.56352]; E1 (4, 4096) not rerun by the referee (memory cap). Independent exact fixed-point bound at b = −2 (4, 256), θ = 0.5155: X + Y + B₀^box ≥ 1.000124. The b = −2 bound vs e538: the bias is on e538's side (slow convergence, interior spectral radius 0.92–0.94). (2) Theorem 3.1: HOLDS WITH CAVEATS (rigorous; reruns reproduce; transcription slips: E1 d = 1 cutoff 4.5 with 68 exact checks; e540 docstring describes an old proof). (3) Pure RR/UU loops and Φ: HOLDS (the "4 | d" lattice condition is E1-specific, 2 | d at b = −2; the link to the letter-synchronous (δ, F) picture is asserted, not proved). Not LEAN.
