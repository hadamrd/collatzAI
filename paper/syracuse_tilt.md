# Syracuse form of the KL reduction: Geom(q) laws, tilting, and where the thin atoms come from

Date: 2026-12-15 (overnight session). Labels: LEAN / PROVED / VERIFIED / SOURCED / INFERENCE / SPECULATION.
Nothing here proves the Collatz conjecture or KL-conj.

**Summary.**
- The λ-weighted predecessor sums that drive the Krasikov–Lagarias (KL) method are *exactly* Tao's Syracuse law, with
  the letter law Geom(1/2) replaced by Geom(q), q = 1/λ, up to an explicit factor G(λ)^n (Prop 22).
- A tree argument (Thm 21) turns any level-n lower bound into π_a(X) ≥ c X^{log₂λ}. So x^{1−ε} follows if, for every
  q ∈ (1/2, 1), the minimum atom of the Geom(q) Syracuse law decays *subexponentially*. A uniform floor is not needed.
- Numerically (Exp 41) every such minimum decays like a small power of n, never exponentially.
- The thinnest atoms of Tao's law are made of *long* words (Obs 24). That is exactly the direction the λ < 2 tilt
  rewards.

## 0. Notation

- α = log₂3. Letters a_i ≥ 1. A word w = (a_1, …, a_n) has length L(w) = Σ a_i.
- Syrac_n(w) = Σ_{j=1}^n 3^{j−1} 2^{−(a_1+…+a_j)} ∈ ℤ/3^n (2 inverted mod 3^n).
- ν_{q,n} is the law of Syrac_n when the a_i are i.i.d. with P(a) = (1−q)q^{a−1}.
  - q = 1/2 is Tao's Syracuse law Syrac(ℤ/3^n).
- g_n(q) = 3^n · min over unit residues x of ν_{q,n}(x): the normalized least atom.
- G(λ) = λ^α / (3(λ−1)). G(2) = 1 and G > 1 on (1, 2). Near λ = 2: log G ≈ (4−2α)(q − 1/2) ≈ 0.2075(2−λ).

## 1. Predecessors as a fibre (Syracuse form of Lemma 19a)

**Lemma 20 (PROVED; integer form LEAN as `Fibre.key`/`Fibre.fibre`).** Let y be odd. Define y_0 = y and
y_i = (2^{a_i} y_{i−1} − 1)/3. All of y_1, …, y_n are integers iff y ≡ Syrac_n(w) mod 3^n. In that case:
- y_n = (2^L y − c_w)/3^n with c_w = 2^L·Syrac_n(w) = Σ_j 3^{j−1} 2^{L−a_1−…−a_j}, a positive integer;
- every y_i is odd, and Syr(y_i) = y_{i−1} with exactly a_i halvings.

*Proof.* y_{i−1} = 2^{−a_i}(1 + 3y_i), so unrolling gives y = Syrac_n(w) + 3^n 2^{−L} y_n. Oddness: 2^a y − 1 is odd. ∎

So the depth-n Syracuse predecessors of y are in bijection with the words w in the fibre of y mod 3^n. They are distinct
(`Fibre.word_unique`, LEAN) and satisfy y_n < 2^L y/3^n.

## 2. The exact dictionary to KL weights

Define S_λ(n, y) = Σ_{w : y ≡ Syrac_n(w)} λ^{αn − L(w)}. This is the λ-weighted count of depth-n predecessors, with
weight ≈ (y/y_n)^{log₂λ}.

**Prop 22 (PROVED, two lines).** For q = 1/λ:
- (a) S_λ(n, y) = G(λ)^n · 3^n ν_{q,n}(y).
- (b) (tilt form) S_λ(n, y) = 3^n ν_{1/2,n}(y) · E_{1/2}[(2q)^{L − αn} | Syrac_n ≡ y].

*Proof.* (a) P_q(w) = ((1−q)/q)^n q^L, and G^n 3^n ((1−q)/q)^n = q^{−αn}. (b) q^{L−αn} = 2^{−L} · 3^n · (2q)^{L−αn},
using 2^{αn} = 3^n. ∎

**Prop 23 (PROVED).** g_{n+m}(q) ≥ g_n(q) · g_m(q).

*Proof.* Syrac_{n+m} = Syrac_n(prefix) + 3^n 2^{−L(prefix)} Syrac′_m, with Syrac′_m independent of the prefix.
Conditioning on the prefix gives 3^{n+m}ν_{n+m}(x) = Σ_u P(u) 3^n 1[x ≡ A_u] · 3^m ν_m(T_u x) ≥ 3^n ν_n(x)·g_m. ∎

(The abstract form is `MinTree.supermul`, LEAN.) Hence δ_q := −lim (1/n) log g_n(q) = inf_n −(1/n) log g_n(q) exists,
and every finite n gives a rigorous upper bound on δ_q.

## 3. Tree argument

**Theorem 21 (PROVED below; cut-set core LEAN in `experiments/lean/CutSet.lean`).** Fix λ ∈ (1, 2), n ≥ 1 and L_max.
Suppose that for every unit residue y mod 3^{n+1}:

  (H)  Σ λ^{αn − L(w)} ≥ 1,

the sum running over words w with L(w) ≤ L_max, y ≡ Syrac_n(w) mod 3^n, and y_n(w) ≢ 0 mod 3.

Then for every odd a with 3 ∤ a that is not on a Syracuse cycle, and every X ≥ K a, where K = max(1, 2^{L_max}/3^n):

  π_a(X) ≥ (X/(K a))^{log₂ λ}.

*Proof.* Let β = log₂λ and φ(y) = y^{−β}. Build the block tree from a: the children of y are the y_n(w) allowed in (H).
- **Superharmonic potential.** By Lemma 20 the children are odd units, y_n < 2^L y/3^n, and
  (y/y_n)^β > (3^n/2^L)^β = λ^{αn−L}. So Σ_children φ(z) ≥ φ(y) · (H-sum) ≥ φ(y). Whether y_n is a unit depends only
  on y mod 3^{n+1}, so (H) applies at every node.
- **Bounded steps.** Every child satisfies z ≤ K y.
- **Distinct nodes.** Two positions holding the same integer would give a forward orbit reaching a twice, so a would be
  periodic. Words at one depth give distinct integers by word uniqueness.
- **Cut set.** Put Y = X/K. Call a node interior if it and all its ancestors are ≤ Y. Interior nodes are distinct
  integers in [1, Y], so the interior tree is finite; it is also finitely branching. Let Γ be the children of interior
  nodes that are > Y.
- **Flow.** Induction from the leaves of the interior tree gives Σ_Γ φ ≥ φ(a). This is the abstract core
  (`CutSet.lean`).
- **Count.** Each z ∈ Γ satisfies Y < z ≤ KY = X. So |Γ| ≥ φ(a)/max_Γ φ ≥ (Y/a)^β. ∎

**From laws to (H).** Summing over the next letter: S_λ(n+1, y) ≤ S′_λ(n, y) · q^{1−α}/(1−q²), where S′ keeps only the
words with unit end-point. Truncation costs an arbitrarily small factor, since finitely many residues are involved.

**Corollary 21′ (PROVED from Thm 21, Props 22–23).**
- If G(λ)^{m} g_m(1/λ)(1−q²)q^{α−1} > 1 for some m, then π_a(X) ≫ X^{log₂λ − ε}.
- In particular, if δ_q < log G(1/q) for every q ∈ (1/2, 1) (for example δ_q = 0, i.e. min atoms decay
  subexponentially), then π_a(X) ≥ X^{1−ε} for every ε > 0 and every a with 3 ∤ a.

**Exp 42 (VERIFIED in floating point; e42_syracuse_certificate.py).** With only the constant test function, levels ≤ 8,
11, 14 certify the exponents 0.612, 0.659, 0.691.
- These are below KL's 0.84, because KL optimizes the test function by LP. Here the point is the asymptotic mechanism,
  not the number.
- INFERENCE: this is the Syracuse-letter analogue of Theorem 13. The KL graph (mod-9 classes, ×4 edges) is a
  re-indexing of the same tree.

## 4. Data: the minimum atoms (Exp 41, e41_syracuse_atoms.py)

The method computes the exact law in discrete-log coordinates, where 2 is a primitive root mod 3^n. Multiplication by
2^{−a} becomes a shift, so one level is one FFT convolution.
- Validated against brute-force enumeration for n ≤ 4: q = 1/2 to 1e-10, q = 1/1.8 to 1e-13.
- Cost: seconds up to n = 14.

3^n·min ν_{q,n} (VERIFIED, float):

| λ = 1/q | n = 7 | 9 | 11 | 12 | 13 | 14 | local exponent (7→13) |
|---|---|---|---|---|---|---|---|
| 1.6 | 0.3267 | 0.3112 | 0.3026 | 0.2982 | 0.2922 | | n^{−0.18} |
| 1.8 | 0.1604 | 0.1464 | 0.1323 | 0.1307 | 0.1255 | | n^{−0.40} |
| 1.9 | 0.1112 | 0.0990 | 0.0853 | 0.0836 | 0.0801 | | n^{−0.53} |
| **2 (Tao)** | 0.0771 | 0.0667 | 0.0545 | 0.0529 | 0.0501 | 0.0469 (n = 15: 0.04411) | n^{−0.70}; log-log slope ≈ 0.79 on both 6–10 and 10–15 |
| 2.2 | 0.0373 | 0.0303 | 0.0220 | 0.0209 | 0.0191 | | n^{−1.08} |

- In every row the successive ratios rise toward 1 (q = 1/2: 0.89 → 0.94). The pattern is polynomial, not
  exponential.
- At q = 1/2 the minimizers start with the 3-adic digits 1,2,2,2, i.e. they lie near −2. Beyond that the minimizers
  wander; there is no single thin 3-adic point.
- At q = 1/2 the maximum grows exactly like (3/2)^n. That is the −1 singularity: the all-ones word has probability
  2^{−n}.

**Consistency with El Jaouhari (SOURCED, unrefereed; see §6).** The claimed theorem 3^n min ν_{1/2,n} ↓ ℓ > 0 is
consistent with these data only if ℓ ≤ 0.04411 (n = 15 value; the sequence is monotone). The per-level log decrement shrinks (0.099 → 0.064 from n = 6–10 to 10–15), so the decay is polynomial, not exponential, and no flattening is visible. The data cannot separate a
small ℓ > 0 from polynomial decay to 0.

## 5. Where the thin atoms come from

**Obs 24 (VERIFIED, n = 12, q = 1/2).** Let β(x) = E_{1/2}[L | Syrac_n ≡ x]/n, the mean letter among words landing on
atom x. It is computed exactly as 2 + (1/2n)·∂_q log ν_q(x) at q = 1/2. Unconditionally the mean is 2.

| atoms | 3^n ν | β(x) |
|---|---|---|
| thinnest | 0.0529 | 2.769 |
| rank 10 | 0.0567 | 2.735 |
| rank 1000 | 0.0743 | 2.644 |
| thinnest 1% | — | 2.533 to 2.77 (mean 2.652) |
| heaviest (−1) | 189.6 | 1.112 |
| all x with β(x) < α | ≥ 8.897 | (0.36% of atoms) |

Mechanism (PROVED for one step; the rest INFERENCE):
- At x ≡ 1 mod 3 only even letters are admissible. If moreover x ≡ 7 mod 9, the dominant letter a = 2 lands on a
  multiple of 3 and dies.
- In general, exactly one class a mod 6 dies at each node, and it can be the heaviest class.
- Thin atoms are therefore atoms whose short continuations are killed. Their mass is carried by long letters (many
  halvings).

**Why this matters.** In the tilt form (Prop 22b), λ < 2 multiplies each word by (2q)^{L−αn} with 2q > 1. Jensen gives

  S_λ(n, x) ≥ 3^n ν_{1/2,n}(x) · (2q)^{(β(x) − α) n}.

The atoms that are thin at q = 1/2 have β ≈ 2.7 > α, so they gain exponentially. The atoms with β < α are heavy. The
critical case λ = 2 (Tao's law) is therefore the *worst* case for (MIN), and every λ < 2 strictly improves it.

Per-letter factor between the two normalizations (PROVED, algebra): ν_q-weight / ν_{1/2}-weight
= F(q, β) = 2^β (1−q) q^{β−1}. F = 1 at q = 1/2, and ∂_q log F = 2β − 4 there.

**Prop 25 (PROVED, counting).** Let λ ∈ (1, 2] and q = 1/λ ≥ 1/2.
- (a) For every n and every unit x: S_λ(n, x) ≥ min(1, 3^n ν_{1/2,n}(x)).
  - Hence min_x S_λ(n, ·) ≥ min(1, g_n(1/2)): a uniform floor at q = 1/2 transfers to a uniform floor (but not to
    growth) for every λ < 2.
  - *Proof.* If some word with L ≤ αn lands on x, that word alone contributes λ^{αn−L} ≥ 1. Otherwise every word
    landing on x has (2q)^{L−αn} ≥ 1 in the tilt form. ∎
- (b) Let η* = 1.64179… solve ηH(1/η) = α (binary entropy in bits), and take α < η < η*. Then every unit atom outside a
  set E_n(η) of size ≤ C(⌊ηn⌋, n) ≤ 3^{(1−θ)n} satisfies
  S_λ(n, x) ≥ 3^n ν_{1/2,n}(x) · (2q)^{(η−α)n}. Here θ = 1 − ηH(1/η)/α > 0 (θ = 0.050 at η = α, 0.037 at η = 1.6).
  - *Proof.* Each word lands on exactly one atom, and #{w : L(w) ≤ ηn} = C(⌊ηn⌋, n). Off that set every landing word
    has L > ηn. ∎
- So (MIN) near λ = 2 can fail only through an exponentially sparse set of "critical-length" atoms: those hit by some
  word with L ∈ (αn, ηn] and by none with L ≤ αn. Controlling the sparse set after one more block of letters needs
  the images T_u x not to concentrate on it. That is a quenched statement, but against a set of density 3^{−θn} rather
  than full equidistribution.
- Tried and failed: pigeonhole over (prefix, critical word) pairs gives no gain without independence.

**INFERENCE (proof route).** A uniform-in-x statement "β(x) ≥ α + ε wherever 3^n ν_{1/2,n}(x) ≤ e^{εn}", together with
any subexponential floor at q = 1/2, would give δ_q < log G(1/q) for q near 1/2. Corollary 21′ would then give the
x^{1−ε} conclusion near the critical point. It is not proved.

## 6. Literature status (SOURCED; all unrefereed; checked 2026-12-15)

- **N. El Jaouhari**, Zenodo 23377671 (14 Oct 2026), "Uniform Syracuse atoms and exact density regularity…".
  - Claims: 3^n min ν_{1/2,n} ≥ c > 0 and decreases to ℓ > 0; ess inf f = 2ℓ/3; f ∈ L^q exactly for q < 2; a timed
    fixed-target count ≥ x^{1−o(1)}.
  - Lean repo `neljaouh/uniform-syracuse-atoms-lean`. `main_theorem_A` is stated with no hypotheses. Its proof
    depends on `thm_mixing` (Tao's Prop 1.14 form: L¹ fine-scale mixing ≤ C_A/m^A), which is proved in an imported
    `Erdos1135` Lean development from Tao's Prop 1.17. We have **not** built or audited it.
  - Our heuristic for the L^q threshold agrees (INFERENCE). The −1 singularity and its preimages under depth-j words
    give ∫f^p ≳ Σ_j (3^{p−1}/(2^p − 1))^j. The ratio is < 1 for p < 2 and equals 1 at p = 2.
- **El Jaouhari**, Zenodo 24143728 (11 Nov 2026). Claims a uniform *linear* count of positive predecessors of every
  target prime to 3 within a sharp log arrival budget (Wirsching's Conjecture 2 conclusion), and a "conditioned-word
  transfer through every minimum in the finite KL hierarchy". 56/60 assertions Lean-checked (author's statement).
  - If correct, this would settle G and more. Extraordinary claim; unverified by us.
- **rstation.ai collatz paper 14** (22 Oct 2026, community site). λ_k → 2 conditional on El Jaouhari's atoms plus Tao's
  mixing, via the "Syracuse dual". This overlaps Thm 21/Cor 21′ in spirit; the exact hypotheses differ.
- **Wirsching** (1997, 1998 LNM 1681, 2003). Reduction of positive predecessor density to uniform lower bounds of
  predecessor counts relative to their ℤ₃* average: conditions (⋆1)–(⋆5). Our fibre formulation (Lemma 19a/20,
  Theorem 19) is in this lineage and is **not new**.
- **Krasikov–Lagarias 2003.** Does not contain Theorem 13's iff / min-over-roots form, nor Prop 22. Novelty of
  Thm 13 / Cor 21′ relative to the 2026 preprints: doubtful (INFERENCE: substantial overlap).

## 7. Status and next steps

- **New here (as far as checked).**
  - The tilt identity (Prop 22b).
  - Obs 24: thin atoms are long-word atoms, and β(x) < α forces heaviness.
  - The q-scan showing polynomial decay at every λ, with an exponent that shrinks as λ decreases.
  - The certificate chain Cor 21′ + Exp 42 as an independent sanity check.
- **Open (the bottleneck, restated).** δ_q = 0 for q ∈ (1/2, 1). The claimed q = 1/2 floor would not imply it
  directly: the naive comparison loses (2(1−q))^n and G·2(1−q) = 2λ^{α−1}/3 < 1 (PROVED). Obs 24 is what should
  bridge the gap.
- **Verification task (needs the user's go-ahead; untrusted code, heavy build).** Build and audit El Jaouhari's Lean
  repository in a sandbox. Check that `Erdos1135`'s Prop 1.17 chain is closed, and that `syracuseLaw` matches ν_{1/2,n}.

## 8. Tropical shadow: shortest words (2026-12-15, Exp 45–46)

Let Lmin_n(x) be the shortest total length of an n-letter word w with Syrac_n(w) = x. It is computed exactly by the
min-plus version of the e41 recursion (suffix-min in discrete-log coordinates) and validated by brute force at n = 4.

**Obs 27 (VERIFIED, n ≤ 14).**
- (a) Atom mass is almost a function of Lmin:
  - corr(log 3^n ν_{1/2}(x), Lmin(x)) = −0.96 / −0.95 / −0.94 / −0.93 at n = 8 / 10 / 12 / 13;
  - slope d log₂(3^n ν)/dLmin ≈ −0.80 → −0.70; residual sd 0.35–0.59 bits.
  - Thinness is a tropical phenomenon: thin atoms are atoms that no short word reaches.
- (b) max_x Lmin_n(x) = 2n + 4 for n = 6..9 and 2n + 5 for n = 10..14. Mean Lmin/n ≈ 1.865 and slowly decreasing.
  A random-covering model would finish at ≈ 1.642n. Poorly covered atoms exist far beyond the random model.
- (c) The S_λ minimizers (λ = 1.9, 1.95) have Lmin/n ≈ 2.3–2.7. Atoms with Lmin ≤ αn have S_λ ≥ 2.4. The critical
  window (αn, 1.6n] of Prop 25 is almost always empty at these n (width < 1), so it is not where the minimum sits.

**Tropical covering conjecture (CONJ T) — DOWNGRADED, see retraction below.** max_x Lmin_n(x) = 2n + O(1). Every unit residue mod 3^n is the Syracuse
value of an n-letter word with at most 2n + C halvings; in forward terms, every class has a depth-n predecessor
chain with mean letter ≤ 2 + o(1).

**Exp 46 (VERIFIED, exact integer costs, averaged value iteration; e46_tropical_game.py).** Mean-payoff game:
- the adversary picks the next 3-adic digit;
- we pick a surviving letter (cost a);
- the state is the residue mod 3^m.

Its value v_m bounds the growth rate of max Lmin from above (adaptive adversary = true problem; our information is
truncated):

| m | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|---|
| v_m | 4 | 3 | 2.667 | 2.5 | 2.5 | 2.4 | 2.32 |

- v_m ≈ 2 + 2/m, decreasing toward 2 but > 2 at each finite m.
- INFERENCE: this is the tropical analogue of T3 (λ_k < 2 for every k) and of the KL gap law 2 − λ_k ≈ 3.1/(k+4).
- A rigorous bound "max Lmin_n ≤ v_m n + C" needs a potential certificate extracted from the game (pending). The
  values above are numerical game values.

**Why it matters (INFERENCE).**
- Obs 27a says the floor problem (MIN) is, to first order, the tropical problem CONJ T plus a correction (the slope
  and the count of near-minimal words).
- CONJ T is a pure combinatorial covering statement about the maps x ↦ (2^a x − 1)/3 mod 3^n, decidable level by
  level. It may be attackable by a potential argument in the adversary's digit game. Note that a ≡ class mod 6 dies
  at each node, one class each time.
- It does not by itself give KL: single words need L ≤ αn, but max Lmin ≈ 2n.

**Prop 28 (PROVED by exact integer certificate; e47_tropical_certificate.py).**
- *Statement.* For all n, every unit residue x mod 3^n is Syrac_n(w) for some n-letter word w with
  L(w) ≤ (44/19) n + C ≈ 2.316 n + C. Equivalently (Lemma 20), every odd x with 3 ∤ x has, at every depth n, a
  Syracuse predecessor y ≤ 2^C (2^{44/19}/3)^n x ≈ 2^C·1.657^n x.
- *Proof.*
  - Let U_n(s) = max over lifts x ≡ s mod 3^m of Lmin_n(x). Then U_n ≤ F(U_{n−1}), with F the m = 7 game operator.
    Restricting letters to a ≤ 2·3^m only weakens the bound.
  - F is monotone and commutes with constants. An integer potential V (range 9) satisfies F^19(V) ≤ V + 44 pointwise
    (checked exactly).
  - Iterating gives U_n ≤ V + 44⌊(n−7)/19⌋ + const. ∎
- Weaker certificates: 5/2 (m = 4, 5) and 12/5 (m = 6).
- Not Lean-formalized: the check is a finite computation over 1458 states × 3 lifts × 2187 letters, which would need
  `native_decide`.
- Gap to the truth: the data give 2n + 5, and the counting lower bound is 1.642n.

**Retraction / downgrade of CONJ T (2026-12-15, same day). VERIFIED.**
- By Lemma 20, Lmin_n(1) = fewest halvings over Syracuse chains reaching 1 after n odd steps (loops 1 → 1 allowed).
  Then 2^L = z·∏(3 + 1/z_i), so L ≈ αn + log₂ z.
- Data: Lmin_n(1) = 2n exactly for n ≤ 21, set by the trivial cycle. Then it falls: L − 2n = −1 at n = 22 (z = 251),
  −5 at 30, −11 at 39 (z = 31, the 27 family), −13 at 55. Forward orbits of z ≤ 2·10⁶, seconds.
- So the "exactly 2n" behaviour seen at n ≤ 14 for x = 1 (and the max plateau 2n + 4/5) can be a small-n effect.
  Records with many odd steps per bit push Lmin/n toward α + (log₂ z)/n.
- Status:
  - CONJ T is **UNDECIDED and doubtful**.
  - What stands: the counting lower bound 1.642n ≤ max Lmin_n, and the certified upper bound ≤ (44/19)n + C
    (Prop 28).
  - The random-covering prediction 1.642 is a live candidate for the true rate.
  - The game values v_m ≈ 2 + 2/m may continue below 2 for larger m.
- Lesson: n ≤ 14 is too short for tropical asymptotics. Integer orbits (records like 27) are a cheap, exact probe of
  long-n behaviour at rational points.

## 9. The covering rate is the Lagarias–Weiss branching constant (2026-12-15)

**Obs 29 (Lean-backed identity + numerics).**
- Representative independence. `Fibre.key` (LEAN) holds for every integer y, x of any sign. So for a residue r mod 3^n,
  Lmin_n(r) = cost of the cheapest n-step backward integer chain x ← (2^a x − 1)/3 from ANY representative x ≡ r.
  Interior nodes must be ≢ 0 mod 3.
- VERIFIED: 694 residues (n ≤ 7) × 3 representatives (x, x ± 3^n) with Dijkstra on ℤ. Zero mismatches.
- Hence Lmin is exactly the second stochastic model of Lagarias–Weiss (1992): a branching random walk imitating
  T⁻¹ mod 3^j. SOURCED (abstract: "branching random walks that imitate T⁻¹ mod 3^j").
- VERIFIED numerically: γ := η*/((η* − α) ln 2) = 41.6776477, where η* = 1.6417941 solves
  η ln η − (η−1) ln(η−1) = ln 3 (our counting threshold from Prop 25).
  - This equals the Lagarias–Weiss constant γ ≈ 41.677647 for record total stopping times σ ≈ γ ln N.
  - SOURCED, but the abstract snippet seen was OCR-garbled; check against the paper.
  - INFERENCE: a record orbit with k odd steps has L ≈ η*k halvings and log₂ z ≈ (η* − α)k, and σ = L.
- **So our "critical length" η* is not new. It is the LW branching constant in other coordinates.** What is ours is the
  uniform-in-residue (max) question and the certificates below.

**Exp 48 (`e48_lmin_distribution.py`, n ≤ 15, exact, < 1 min, ≤ 0.4 GB).**

| n | 9 | 10 | 11 | 12 | 13 | 14 | 15 |
|---|---|---|---|---|---|---|---|
| mean Lmin | 17.13 | 18.93 | 20.71 | 22.48 | 24.25 | 26.00 | 27.75 |
| median | 17 | 19 | 21 | 23 | 24 | 26 | 28 |
| max | 22 | 25 | 27 | 29 | 31 | 33 | 35 |

- Mean slope 1.80 → 1.75. The BRW prediction is η* + (3/2θ)/n with θ = −ln((η*−1)/η*) = 0.9393 and 3/(2θ) = 1.597,
  giving 1.749 at n = 15. Good fit (INFERENCE; the log coefficient is the Hu–Shi/Aïdékon one for the BRW minimum).
- Upper tail is **doubly exponential**. At n = 15 the counts at median + 3..+7 are 598789, 208898, 33602, 1028, 1.
  Successive ratios 2.9, 6.2, 32.7, 1028, with logs 1.06, 1.82, 3.49, 6.94: they roughly double (squaring). Same
  pattern for every n ≥ 10.
- Mechanism (INFERENCE): among letters a0, a0+2, a0+4 (a0 ∈ {1,2}) exactly one child is ≡ 0 mod 3. So every node
  has ≥ 2 children of cost ≤ 6, and a large Lmin needs ≥ 2 independent-ish subtrees to be large at once.
- Consequence: max − median = 6, 6, 6, 7, 7, 7 for n = 10..15, i.e. O(log n). The 2n + 5 plateau is the median slope
  (~1.75) plus rare +1 jumps of max − median.
- Worst residues: always ≡ −2 mod 81 (digits 1222…), not one 3-adic point.

**CONJ M (replaces CONJ T). SPECULATION backed by Exp 48.**
- Claim: max_x Lmin_n(x) = η* n + O(log n), i.e. the worst residue covers at the LW branching rate.
- Predictions:
  - max − 2n turns negative around n ≈ 40–60;
  - the game values v_m should keep decreasing below 2.
- Note: v_m is the value of an *adaptive* relaxation (the adversary's deep digits may depend on our moves), so v_∞ may
  stay above η* even if CONJ M holds.

**Prop 28′ (PROVED, computer-assisted; see audit note §11).**
- Statement: max Lmin_n ≤ (163/76) n + C = 2.1447 n + C.
- Proof: m = 12 game, letters capped at a ≤ 12 (capping only removes our moves, so the bound stays valid),
  F^76(V) ≤ V + 163, re-checked exactly (e49).
- Certificate sequence v_m (m = 6..12): 12/5, 44/19, 9/4, 20/9, 11/5, 13/6 (26/12), 163/76.
- Lean: `TropicalCert.bound` (standard axioms). For any monotone F commuting with constants,
  F^k V ≤ V + c, U_0 ≤ V + C0 and U_{n+1} ≤ F U_n give U_{qk+r} ≤ F^r V + C0 + qc.
  The finite check itself is Python (exact int32 arithmetic).

**Cor 28″ (integer form, PROVED from Prop 28′ + Fibre.key/fibre).**
- Every integer x > 0 with 3 ∤ x has, for every n ≥ 1, a positive odd Syracuse predecessor y with exactly n odd steps
  and y < 2^{L} x / 3^n ≤ C · x · 2^{(163/76 − α) n} ≈ C · x · 1.474^n.
- Trivial greedy gives 16/3 per step. LW heuristic (CONJ M) would give x · 2^{(η*−α)n + O(log n)} = x · 1.040^n · poly(n).
- Novelty: UNKNOWN. Depth-specific minimal predecessors may be in Wirsching (LNM 1681) or Applegate–Lagarias tree
  papers; not checked.

## 10. Block games, the child ladder, and the 3-adic Zech logarithm (2026-12-15, later)

**Exp 50 (`e50_block_game.py`): a less adaptive game.**
- The adversary commits j digits (x mod 3^{m+j}) at once. We answer with a j-letter path. The state returns to mod 3^m.
- Soundness: Lmin_n(x) ≤ cost(path) + Lmin_{n−j}(child). The block operator G is monotone and commutes with
  constants (as the true operator, with dead letters = ∞; the Python sentinel is asserted never selected, e52), so `TropicalCert.bound` applies to each of the j chains U_{m+r0+jt}, r0 < j.
- Sanity check: j = 1 reproduces 44/19 at m = 7.

| (m, j) | (4,8) | (6,6) | (8,3) | (9,3) | (10,2) | (10,3) | (11,2) | (12,2) |
|---|---|---|---|---|---|---|---|---|
| rate | 2.292 | 2.250 | 2.231 | 2.197 | 2.186 | 2.167 | 2.158 | **2.1341** |

- **Prop 28‴ (PROVED, computer-assisted; G^41 V ≤ V + 175 at (m, j) = (12, 2), A = 12; see audit note §11):**
  max Lmin_n ≤ (175/82) n + C = 2.1341 n + C.
- Integer form: n-odd-step predecessor ≤ C · x · 2^{(175/82 − α)n} ≈ C · x · 1.463^n.
- Lesson: memory m matters far more than lookahead j. Adaptivity is not the main slack at these sizes. The certificate
  sequence still decreases about 0.02–0.03 per extra digit and has not reached 2. CONJ M is untested by this route.

**Lemma 30 (child ladder; LEAN `Ladder.lean`, standard axioms).**
- If 2^a x − 1 = 3c, then 2^{a+2} x − 1 = 3(4c + 1).
- τ(c) = 4c + 1 adds 1 mod 3 (`ladder_iter`: τ^i c ≡ c + i). So along a0, a0+2, a0+4, … exactly every third child
  is dead.
- Hence Lmin_n(x) = a0 + min_{i : c+i ≢ 0} (2i + Lmin_{n−1}(τ^i c)).
- A large Lmin needs c AND 4c+1 (or 16c+5) both bad. This is the source of the squaring tail in Exp 48 (INFERENCE).
  A proof would need decorrelation of the bad sets under τ. Not available.

**Obs 31 (3-adic Zech logarithm). VERIFIED numerically + INFERENCE.**
- Write x = 2^e (2 generates the units mod 3^n). Then
  T_n(e) = min_{k > e/2, 3∤k} [(2k − e) + T_{n−1}(Z(k))],  Z(k) := dlog₂((4^k − 1)/3).
  This is a 3-adic analogue of Zech's logarithm log(1 + g^s).
- Factorization: (4^k − 1)/3 = k · u(k) with u(k) ≡ 1 mod 3. Also u(k) mod 3^r is determined by k mod 3^r (r ≤ 8,
  k < 20000, VERIFIED), so u is 1-Lipschitz on ℤ₃.
  - INFERENCE: this follows from u(k) = Σ_j C(k−1, j−1) 3^{j−1}/j.
- Hence Z(k) = dlog₂(k) + ψ(k), with ψ = dlog₂ ∘ u 1-Lipschitz.
- **The only non-smooth ingredient of the whole covering recursion is k ↦ dlog₂ k (discrete log of an exponent).**
- So CONJ M / the doubly-exponential tail reduces to pseudo-randomness of the 3-adic "log of the exponent" map along
  ladders. The natural tools are Jacobi-type sums Σ χ₁(k) χ₂(k+1) mod 3^n (size ~3^{n/2} for primitive characters).
  This is the concrete Weil-type input the program has been asking for. SPECULATION as to sufficiency: the
  recursion needs independence across levels, not only 2-point decorrelation at one level.

## 11. The counting game is Krasikov–Lagarias (2026-12-15, review response)

**External review suggestion:** turn the covering game into a counting game at κ ≈ 0.47 and test whether min counts stay
within 2^{o(L)} of the mean.
- Γ(82/175) = 0.989 is arithmetically right (Theorem 19, VERIFIED by hand).
- Covering alone is the f = H(κ) − κα extreme of "Theorem 19 with loss", i.e. exponent 0.
- To beat 0.84 at κ = 0.469 one needs a per-letter loss f < 0.038 bits.

**Exp 51 (`e51_count_game.py`).** Sum-min operator on units mod 3^m:
  (F_λ V)(s) = min_lifts Σ_{a, child unit} λ^{α−a} V(child).
- Soundness (PROVED on paper, same proof as Theorem 21): φ(y) = V(y)·y^{−β} is superharmonic. The cut-set argument
  (`CutSet.lean`) then gives π_a(X) ≥ (min V/max V)·(X/Ka)^{log₂λ}.
- **Result (VERIFIED): λ*(m) equals the published KL λ_{m+1} to 6 digits for m = 2..8**
  (e.g. m = 8: 1.76153 vs 1.7615320).
- **So the counting version of the game is exactly the Krasikov–Lagarias LP** (and our Exp 11). Its frontier is known:
  - 0.84175 (KL 2003, k = 11);
  - 0.872 (k = 14; Exp 11 = msharpe248);
  - 0.895 one-shot at k = 17 (msharpe248, SOURCED, unvetted).
- What the covering certificate (2.1341) adds is not a route past KL. It is the tropical (λ → ∞-weight) shadow of the
  same LP.
- The open question is unchanged: does the per-scale loss of the KL vector go to 0? (= (MIN), Exp 11b/39/40.)

**On the review's other points (agreed).**
- CONJ M matches the coupon-collector / random model. That is evidence of random-like behaviour, not a proof handle.
- For Jacobi sums, complete sums only give √ size. The information is in sums restricted to the hard sets, which are
  incomplete sums.
- Frame the squaring inequality as a second-moment (variance) bound, not independence. Since the expected count is
  exponentially large here, √ error terms can suffice. This replaces "multi-level independence" in ideas I18.

**Audit of Prop 28′/28‴ (independent fresh pass, 2026-12-15).** No mathematical error found. Label corrected to
**PROVED, computer-assisted**. Who checks what:
- **LEAN:** only the abstract iteration lemma `TropicalCert.bound`.
- **Python (e52):**
  - the operator encodes x ↦ (2^a x − 1)/3 correctly. The step inequalities U_n ≤ F(U_{n−1}) and U_n ≤ G(U_{n−j}),
    j = 2, 3, hold against the exact Lmin tables for m = 3..6, n ≤ 13, with 0 failures;
  - the sentinel (dead letter) is never selected along the certified iterates;
  - V is archived in `experiments/certs/prop28_certificates.npz`.
- **Paper:**
  - the step inequality in general;
  - monotonicity / translation of the true operator;
  - reindexing U′(t) = U_{m+t} (j chains for blocks);
  - C0 finite (every unit residue is reachable).
- The audit noted that the old in-script "re-check" was tautological (same function, same V). The real independent
  evidence is the exact-table step test.
- Optional upgrade: a `native_decide` Lean check of a small-m certificate together with the operator definition.

## 12. Memory beats lookahead for counting too; literature frontier update (2026-12-15)

**Exp 53 (`e53_block_count.py`). VERIFIED (float).** Block counting game: potential V on units mod 3^m, exact
j-letter sums, adversary commits m+j digits. Sound by the Thm 21 argument applied to depth-j blocks.

| (m, j) | (2,6) | (4,4) | (5,3) | (6,2) | (7,1) = KL₈ | (8,1) = KL₉ |
|---|---|---|---|---|---|---|
| exponent | 0.716 | 0.763 | 0.781 | 0.794 | 0.803 | 0.817 |

- At fixed total depth, lookahead is strictly worse than memory. (6, 2) even loses to memory 7.
- Pure memory (the KL LP) is the efficient use of compute. Mixing in exact atoms (the Exp 42 / Cor 21′ route) does not
  help.

**Literature (SOURCED; unrefereed; read via abstract + partial HTML, 2026-12-15).**
- **Tavares, arXiv 2608.27617 (Aug 2026, math.GM)**, "Wirsching's Positive-Predecessor-Density Program: Proofs of
  Conjectures 1 and 3".
  - Claims Conjecture 1 (Thm 4.3).
  - Claims Conjecture 3 only for Wirsching's restricted comparison class; the unrestricted form is claimed false
    (Thm 10.2).
  - Claims (⋆4) with μ = 1/3 (Thm 11.1).
  - Hence the chain reduces to the single condition **(⋆3)**. Conjecture 2 ((⋆4) ⇒ (⋆3)) is "not attacked".
  - Conclusion would be uniform positive predecessor density (π_a(x) ≫ x/a), far beyond any exponent.
- **Mazur 2026 preprint (cited by Tavares; NOT checked by us):** π_a(x) ≥ x^{0.90} from a feasible point of the
  level-18 KL LP, "formalized in Lean" with native computation replayed by exact verifiers.
  - If correct, this supersedes msharpe248's 0.895 (k = 17) and our 0.872 (k = 14).
- **Consequence for us.** Both the exponent race (KL LP) and the density program (Wirsching) are actively pursued
  elsewhere with Lean. The one condition everyone is stuck on is the same as ours:
  - (MIN) for Tao's/our tilted law;
  - El Jaouhari claims the q = 1/2 case;
  - Wirsching's (⋆3);
  - KL's per-scale loss → 0.
  - INFERENCE: these are likely equivalent or close. Pinning down the exact relation between (⋆3) and (MIN) is the
    next literature-theory task.

## 13. Wirsching's (⋆3) in our language, and a direct test (2026-12-15)

**Dictionary (INFERENCE from Tavares' restatement; Wirsching's own displays not yet read).**
- Wirsching's g_ℓ(k, a) = #{Syracuse words of ℓ letters with Σ(a_i − 1) = k landing on a mod 3^ℓ} = our fibre count
  N_{L,ℓ}(a), with L = ℓ + k.
- The window |k − ℓ| ≤ δ√ℓ is the slice κ = 1/2 (L ≈ 2ℓ).
- **(⋆3) = UNIF₀(1/2) of Theorem 19 on a √ℓ-window: no loss at all, uniformly in a.**

**Implications (INFERENCE; each a one-line check).**
- (⋆3) ⇒ (MIN at q = 1/2), i.e. 3^n min ν_{1/2,n} ≥ c > 0: sum over the window, which carries constant CLT mass.
  - The converse fails heuristically. The canonical min atom draws its mass from long words (Obs 24, E[L|x] ≈ 2.77n),
    not from the central slice.
  - This matches Tavares' remark that "the distance between the two is where the difficulty of (⋆3) lives".
- **(⋆3) ⇒ max_x Lmin_n(x) ≤ 2n − δ√n for all large n**, i.e. tropical covering at rate ≤ 2. Our best proven rate is
  2.1341 (Prop 28‴); CONJ M predicts 1.642. So proving the covering rate < 2 is a necessary step toward (⋆3).

**Exp 54 (`e54_star3.py`; exact integer DP, validated against brute force for ℓ ≤ 4).**
- VERIFIED: for every ℓ ≤ 13 and every window slice (δ = 1), some unit a has g_ℓ(k, a) = 0. Equivalently
  max Lmin_n = 2n + 5 > 2n + δ√n (Exp 48, n ≤ 15). **So (⋆3) requires ℓ₀ ≥ 16.**
- Fixed offsets above the window, min_a g/ḡ at L = 2n + c:

| n | c = 4 | 6 | 8 | 10 | 12 |
|---|---|---|---|---|---|
| 5 | 0.227 | 0.356 | 0.408 | 0.585 | 0.623 |
| 8 | 0.087 | 0.188 | 0.285 | 0.391 | 0.438 |
| 10 | 0 | 0.135 | 0.227 | 0.295 | 0.369 |
| 12 | 0 | 0.102 | 0.180 | 0.254 | 0.308 |

- Every column declines, about ×0.87 per level.
- SPECULATION: read naively this is evidence against (⋆3). But n ≤ 12 is pre-asymptotic: CONJ M predicts the central
  slices become non-empty only around n ≈ 40–60, so the CONJ T lesson applies. **Undecided.**
- Sharp formulation of what to watch: the min slice ratio at L = 2n + c as n → ∞ for fixed c. (⋆3) needs it bounded
  below for c ∈ [−δ√n, δ√n]. Current data: decreasing at every fixed c, and 0 for c ≤ 4 at n ≥ 10.

## 14. The game in Zech form; certificate 90/43 = 2.0930; the 1/√m law (2026-12-15)

**Zech form of the covering game (PROVED identity; VERIFIED elementwise against e49 for m = 4, 6, 8 with random V).**
With x = 2^e, Z(t) = dlog_m((4^t − 1)/3) (dead iff 3 | t), h = V∘Z and letters a ≤ 12:

  G(u) = min_{i=1..6} [2i + h(u+i)],   F(V)(2u + b) = max_{r=0,1,2} G(u + r·3^{m−1}) − b.

- Three stages: **Zech gather → 6-rung ladder window-min → max over the top digit**.
- After one step V depends only on u ∈ ℤ/3^{m−1}.
- Cost O(3^m) per step, 12× less memory than e49.
- Reproduces 44/19 (m = 7), 11/5 (m = 10) and 163/76 (m = 12) exactly.

**Prop 28⁗ (PROVED, computer-assisted; same audit status as §11).**
- m = 15: F^43(V) ≤ V + 90, so **max Lmin_n ≤ (90/43) n + C = 2.0930 n + C**.
- Sentinel asserted never selected; V archived in `experiments/certs/zech_m15_V.npy`.
- Also m = 13: 17/8 = 2.125; m = 14: 19/9 = 2.111.
- Integer form: n-odd-step predecessor ≤ C·x·2^{(90/43 − α)n} ≈ C·x·1.422^n.

**The 1/√m law (SPECULATION, fitted).**

| m | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 |
|---|---|---|---|---|---|---|---|---|---|---|
| v_m | 2.400 | 2.316 | 2.250 | 2.222 | 2.200 | 2.167 | 2.145 | 2.125 | 2.111 | 2.093 |
| (v_m − η*)·√m | 1.857 | 1.783 | 1.720 | 1.741 | 1.765 | 1.741 | 1.742 | 1.742 | 1.756 | 1.748 |

- With the limit fixed at η* (no free limit parameter), (v_m − η*)·√m is flat at 1.745 ± 0.012 for m = 8..15.
- Free fits: a + b/√m gives a = 1.661; a + b/m gives a = 1.915. Every model extrapolates **below 2**.
- Reading:
  - the adaptive game looks asymptotically tight (v_∞ = η*, consistent with CONJ M);
  - the adversary's adaptivity is worth about 1.75/√m, the size of a CLT fluctuation over an m-digit window.
- **Consequence for (⋆3):** reaching covering rate < 2 (necessary for (⋆3)) by certificate needs m ≈ 24 (1/√m model)
  to m ≈ 32 (1/m model). That is far beyond brute force. A proof would have to establish the 1/√m law structurally:
  bound the value of the three-stage Zech operator.

## 15. Literature shock: Mazur's positive-density claims (2026-12-15). SOURCED, statement-level read only

Read-only audit of ProofAtlas pages + AxiomMath README. Nothing downloaded or built. The paper PDF could not be decoded.
- **Claim A (Mazur, "Explicit positive density Collatz convergence in logarithmic time", v2/v2.1, Sept 2026).**
  - Lean statement: `positive_density (X) (hX : cutoff ≤ X) : densityConstant · X ≤ countBelow (523/50) X`.
  - Here `countBelow C X = #{0 < n < X : ∃ k ≤ C ln n, step^[k] n = 1}` with the standard map n/2 or 3n+1.
  - Reported axioms: propext, Classical.choice, Quot.sound; no sorry.
  - c ≈ 2^{−2^{2^163}} per AxiomMath's refinement.
  - Main file has 23 lines; the content is in a 386-file `Erdos1135` closure that includes `Tao/` modules. Whether Tao
    2019 is proved there or hidden in a definition was not checked.
  - Build passed once (Lean v4.30.0-rc2, 1523 s). **No independent replay; review gates empty.**
- **Claim B (Mazur, "Positive lower density of Collatz predecessors").**
  - `predecessors_positive_lower_density {a} (0 < a) (¬ 3 ∣ a) : HasPositiveLowerDensity (predecessors a)`.
  - Standard axioms reported.
  - Also counterexample amplification. The density-one ⇒ Collatz reduction is conditional (premise is a hypothesis).
- **Downstream:**
  - AxiomMath/CollatzPositiveDensity refines Claim A.
  - neljaouh/ConjectureA (El Jaouhari) proves Applegate–Lagarias Conjecture A on top of Claim B, vendored.
- **If correct**, Claim B gives π_a(X) ≥ c_a X for every a with 3 ∤ a. That is beyond every exponent bound
  (KL 0.84, "0.90") and it is the goal of Wirsching's density program. Our (MIN) / exponent / (⋆3) motivation would
  then be settled by a different route, presumably Tao-type almost-all machinery plus amplification.
- **Status for us: UNVERIFIED.** It is formalized, but:
  - unreviewed;
  - built on an RC toolchain;
  - the closure is unread;
  - c is tower-small, so this is not a contradiction, just weak.
- Next: a deep audit per protocol.
  1. Read the closure statement graph for hidden assumptions (Prop-valued structures, definitions carrying premises).
  2. Check that `predecessors`/`HasPositiveLowerDensity` mean what they say.
  3. Only then a sandboxed build. This needs the user's OK.
- What stays ours regardless:
  - the covering rate / tropical results (Props 28–28⁗);
  - the Zech-form game;
  - the 1/√m law;
  - (⋆3) ⇒ rate ≤ 2.
  These are about depth-n (fixed odd-step) structure, which positive density does not address.

## 16. Exact eigenvalues and an out-of-sample test of the 1/√m law (2026-12-15)

**Exp 56 (`e56_exact_value.py`).** Integer relative value iteration is eventually periodic. A repeat of normalized V
after p steps with shift c gives F^p V = V + c (re-checked exactly), so v_m = c/p is the **exact** max-plus eigenvalue.
It is also a certificate.

| m | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | **16** |
|---|---|---|---|---|---|---|---|---|---|
| v_m | 9/4 | 20/9 | 11/5 | 26/12 | 223/104 | 17/8 | 192/91 | 90/43 | **27/13 = 2.07692** |
| (v_m − η*)√m | 1.720 | 1.741 | 1.765 | 1.741 | 1.741 | 1.742 | 1.752 | 1.748 | 1.741 |

- **Prop 28⁵ (PROVED, computer-assisted): max Lmin_n ≤ (27/13) n + C = 2.0769 n + C.**
  Integer form: predecessor ≤ C·x·1.406^n (2^{27/13}/3 = 1.4064; an earlier "1.414" was a rounding error).
  V is archived in `certs/zech_m16_eigV.npy`.
- **Out-of-sample test.** Models were fitted on exact m = 8..15, then used to predict m = 16.
  - η* + b/√m: error +0.0005.
  - Free limit + b/√m: +0.0035.
  - η* + b/m^p: +0.0035.
  - a + b/m (limit 1.914): +0.0094.
  - The η*-anchored square-root law wins clearly.
  - **The law v_m = η* + b/√m + o(1/√m), b ≈ 1.743, is now INFERENCE (strong numerical support).**
- **Closed-form candidate (external reviewer):** b = σ*·√(2/ln 2), with σ* = √q/(1−q), q = (η*−1)/η*. That is
  1.02649 × 1.69864 = 1.7437.
  - It predicted v₁₆ = 2.0777 (error +0.0008).
  - It is consistent with the data, but the scatter of (v_m − η*)√m is ±0.01, so constants in [1.735, 1.75] are
    equally consistent.
  - **SPECULATION**: there is no derivation of the √(2/ln 2) factor, and it could be a coincidence.
- **Consequences.**
  - The finite-memory adaptive game is asymptotically tight (v_∞ = η*). This is evidence for CONJ M.
  - The certified covering rate crosses 2 at m ≈ (b/0.358)² ≈ 24.
  - Proof target: the tropical eigenvalue of the Zech operator equals η* + Θ(1/√m). That is a moderate-deviation /
    Berry–Esseen statement for the letter process under the critical geometric law q = 0.39091.

## 17. The 5x+1 test: closed form refuted, √m law not universal (2026-12-15)

**Exp 57 (`e57_zech_game_p.py`).** Zech-form covering game for (px+1)/2^a.
- p = 5: ladder step 4 letters, one rung in five dead, 5 lifts.
- Validated two ways:
  - p = 3 is identical to e55 (Zech table and operator, elementwise);
  - p = 5 step inequality U_n ≤ F(U_{n−1}) against brute-force exact Lmin (m = 2, 3; n ≤ 6): 0 failures.
- The letter cap does not matter (R = 6, 8, 12 give the same v₅).
- Exact eigenvalues for p = 5 (η₅ = 2.36213, the counting floor for units mod 5^n):

| m | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|
| v_m | 29/7 | 75/19 | 123/32 | 138/37 | 171/47 | 694/195 |
| (v_m − η₅)√m | 3.982 | 3.883 | 3.920 | 3.868 | 3.828 | 3.785 |

- **Closed form b = σ*√(2/ln 2) REFUTED in its p-independent form.** For p = 5 it predicts 3.047; the data are
  ≈ 3.8 and drifting down slowly. The p = 3 agreement (1.7437 vs 1.743) is therefore most likely a coincidence.
- **The anchored √m law is not universal at accessible m.**
  - p = 5 out-of-sample predictions of m = 10 from fits on 5..9:
    - η₅ + b/√m: +0.038 (worst);
    - η₅ + b/m^p (p = 0.56): +0.009;
    - a + b/√m: +0.006, but its limit a = 2.18 < η₅ is impossible, since η₅ is a rigorous floor.
  - Reading (INFERENCE): v_m → η_p is plausible for both p. The decay exponent is ≈ 1/2 at p = 3 (m ≤ 16) and looks
    ≥ 1/2 at p = 5 (m ≤ 10), or pre-asymptotic.
  - The p = 3 "1/√m law" is downgraded to an empirical fit at p = 3 (INFERENCE for m ≤ 16 only; no universality claim).
- Lesson (again): a 3-digit coincidence with a natural-looking constant is cheap. The cross-p test killed it within
  one run.

## 18. Audit of the positive-density formalization, steps 1–2 (no build). CLEAN (2026-12-15)

Repos were cloned shallow into `sources/mazur-audit/{axiommath,conjectureA}/repo`. They are read-only; nothing was
executed.
- **AxiomMath/CollatzPosDens**, 1050 .lean files, Lean v4.35.0-rc2.
  - Formalizes Kenny Lau, "Explicit positive lower density for the Collatz Conjecture" (hexagonmath 2610.00249),
    which refines Mazur.
  - Lean files generated by AxiomProver, except the human-written challenge file.
- **neljaouh/ConjectureA**, 464 files, vendors Mazur's `Erdos1135` closure. Grep only.

**Step 1: keyword sweep** (axiom, sorry, admit, opaque, implemented_by, extern, unsafe, native_decide, ofReduceBool,
skipKernelTC, #exit, elab/macro, addDecl).
- All hits are benign:
  - the 4 `sorry` are the challenge statements (the comparator design);
  - one local `macro condR` = `cond` written as `Bool.rec` (kernel speed);
  - the ConjectureA "axiom"/"Kernel." hits are inside docstrings.
- **No native_decide / ofReduceBool anywhere.**

**Step 2: statements and definitions** (`Challenge/Basic.lean`, human-written, read in full).
- `collatz n = if n % 2 = 0 then n/2 else 3n+1`.
- `ReachWithin f t n s := ∃ r ≤ s, f^[r] n = t`.
- c = 1/2^(2^(2^163)).
- `positive_density_collatz_reaches_one (N) : ⌊c N⌋₊ ≤ #{n < N | ReachWithin collatz 1 n ⌊10.46 log n⌋₊}`.
- Generalized: for every t with 3 ∤ t, ⌊c(t) N⌋ odd n < N reach t (c(t) = 1/(t^{25/11} 2^{2^{2^163}})).
  **That is positive lower density of the predecessors of every t with 3 ∤ t.**
- **No hypotheses, no threshold.** The bound is trivially true for N < 1/c and substantive beyond it, so it is not
  vacuous, and it gives liminf ≥ c.
- `Comparator/comparator.json`:
  - the Solution's 4 theorems must match the challenge types exactly;
  - permitted axioms {propext, Quot.sound, Classical.choice};
  - **`enable_nanoda: true`** (independent second kernel).
  - Since the target types use only Mathlib definitions, hidden assumptions inside the generated closure cannot alter
    what is proved.

**Status: statement-level CLEAN; proof UNVERIFIED by us.**
- Remaining step 3: a sandboxed build plus the comparator with nanoda. That is the whole residual trust: the kernel,
  nanoda, Mathlib, and the comparator tool.
- Heavy: 1050 files plus the Mathlib cache. Needs the user's OK.
- **If it passes:** π_t(X) ≥ c_t X for every t with 3 ∤ t is a formally verified theorem. The exponent race
  (KL 0.84 / 0.90) is closed and Wirsching's density goal is reached.
- What remains ours: the fixed-depth structure (covering rate 27/13, the Zech game, the cross-p laws).

## 19. Step-back corrections and structural facts (2026-12-16)

**Correction to Obs 31 (§10).** The decomposition Z(k) = dlog₂ k + ψ(k) stands (VERIFIED). But calling k ↦ dlog₂ k
"the chaotic ingredient" was wrong.
- dlog₂ : ℤ₃^× → ℤ/2 × ℤ₃ is a continuous isomorphism. On 1+3ℤ₃ it equals Log₃(x)/Log₃(−2), the 3-adic logarithm,
  which is analytic.
- Discrete logs mod 3^m are computationally easy (Pohlig–Hellman plus the p-adic log; SOURCED, standard).
- So the backward map is 3-adically analytic and expanding (factor 3). Nothing is pseudo-random 3-adically.
- **The difficulty is the coupling of the analytic 3-adic transitions with the archimedean cost** (letters a = sizes).
- This analyticity is a resource. It is what Korobov-type bounds for short exponential sums Σ e(h·2^x/3^n) exploit
  (INFERENCE: a candidate tool for fixed-depth uniformity).

**MIN as a measure inequality (PROVED, standard measure theory).**
- Let ν_q be the law of Syrac_∞ (letters i.i.d.). Then ν_{q,n} = ν_q mod 3^n, so 3^n ν_{q,n}(x) = ν_q(B)/m(B) for the
  ball B = x + 3^n ℤ₃.
- Hence **MIN(q) ⇔ ν_q ≥ c·m on ℤ₃^× for some c > 0** (Tao's measure dominates a multiple of Haar measure).
- Also: Syrac is a 3-adic **perpetuity** Σ_j (Π_{i<j} A_i) B_j with A_i = 3·2^{−a_i} and B_j = 2^{−a_j}. This is a
  self-similar measure whose "rotation" group ⟨2⟩ is dense in ℤ₃^× (a 3-adic Bernoulli convolution with dense
  rotations).

**Minimum principle (PROVED, sketch).**
- Children are dense: for a valid letter class, {2^a x} is dense in 1+3ℤ₃ (4 generates 1+3ℤ₃ topologically), so the
  children (2^a x − 1)/3 are dense in ℤ₃.
- Statement: let φ ≥ 0 be lower semicontinuous on ℤ₃^×, not ≡ 0, with ν_q ≥ φ·m and
  φ(x) ≥ 3 Σ_a P_q(a) φ(child_a(x)) everywhere. Then φ > 0 everywhere, so φ ≥ min φ > 0, so MIN(q).
- Proof: φ(x₀) = 0 forces φ = 0 on all children of x₀, a dense set. But {φ > ε} is open and non-empty.
  Contradiction. Then lsc on a compact set attains its minimum. ∎
- **So positivity is free. MIN is purely a regularity-from-below statement ("no downward spikes at fine scales").**
- The lower density φ_* = liminf_n f_n satisfies the superharmonic inequality by Fatou, but need not be lsc.

**The extremes are organized by the cycle point −1 (VERIFIED identity, n ≤ 12).**
- child_a(2x) = child_{a+1}(x). So −2 = 2·(−1) inherits all children of −1 except −1's self-loop, at one extra letter
  each:
  f_n(−2) = (1/q)[f_n(−1) − 3P(1) f_{n−1}(−1)]; at q = 1/2, f_n(−2) = 2[f_n(−1) − (3/2) f_{n−1}(−1)].
- The identity holds exactly for n = 2..12 (e41 atoms).
- −1 is the heaviest point (f ≈ (3/2)^n, self-loop). −2 is thin (its letter-2 child −3 is dead) but **not
  thinning**: f_n(−2) ∈ [0.12, 0.17]. Meanwhile min_x f_n falls 0.29 → 0.053.
- So the true minima lie at points that repeat the −2-type defect ("cheap child dead") at several consecutive levels.
  These change with n, matching "wandering minimizers" and the doubly exponential tails.

## 20. Kernel-checked covering bounds: `CoverCert.lean` (Exp 58) (2026-12-16)

Standalone summary with the trust chain: `paper/covering_note.md`.

**Exp 58 (`e58_lean_cert.py`; residue form, independent of the Zech code e55–e57).**
- Exact chains F(V_j) = V_{j+1}, F(V_{k−1}) = V_0 + c (letters ≤ 12) for m = 2..10:
  v_m = 3, 8/3, 5/2, 5/2, 12/5, 44/19, 9/4, 20/9, 11/5.
- VERIFIED: these equal the Zech-form values (m = 6..10) and Exp 46 (m ≤ 7), so two independent implementations
  agree.
- The exact Lean predicate `Good` is re-checked in plain Python ints.

**`CoverCert.lean` (core Lean 4.35, no Mathlib). LEAN.**
- Definitions:
  - `Reach n x L`: a backward chain of n odd steps with Σ a_i ≤ L. For odd x it is a genuine Syracuse chain.
  - `Good m k c V`: the finite certificate condition on residues mod 3^{m+1}.
- `child_spec`: the child (2^a x − 1)/3, mod M and mod 3, is determined by x mod 3M.
- **`cover` (any m ≥ 1, any k).** Good m k c V ⇒ ∀ n, ∀ x with 3 ∤ x: Reach n x (V_{n mod k}(x mod 3^m) + c⌊n/k⌋).
  - This proves the step inequality and the reindexing that `TropicalCert.bound` only assumed.
  - **The §11 audit gap is closed** for every certificate passing `Good`.
- **`Good.lift` (memory monotonicity).** Good m k c V ⇒ Good (m+1) k c (V ∘ mod 3^m). Hence v_{m+1} ≤ v_m. The
  exact table is non-increasing, with a plateau at v₄ = v₅.
- `Reach.anc`: the n-th ancestor y satisfies 3^n y ≤ 2^L x.
- Controls (LEAN):
  - `ctrl_one`: Reach 1 1 2.
  - `ctrl_five`: Reach 2 5 5, via 5 ← 13 ← 17.
  - `ctrl_five_not`: ¬Reach 2 5 4. The definition is not vacuous, and it matches an independent brute force
    (Lmin₂(5) = 5).
- Wrong-certificate control: c = 11 instead of 12 at m = 6. The kernel rejects slice `checkRows 6 5 11 V 243 4 …`,
  i.e. exactly the wrap phase j = 4, where c enters. **The check is not vacuous and c = 12 is tight.**
- **Kernel-checked instances (`decide +kernel`): m = 6 (12/5), m = 8 (9/4), m = 10 (11/5).**
  - **Thm 32 (LEAN).** `Cover10.main : ∀ n x, x % 3 ≠ 0 → Reach n x (21 + 11⌊n/5⌋)`. Integer form (`main_anc`):
    an n-th Syracuse ancestor y ≥ 1 with 3^n y ≤ 2^{21+11⌊n/5⌋} x, so y ≤ 2²¹·x·1.532ⁿ.
  - Cost: 2785 s wall, 1.94 GB peak RSS (server, 2.5 GB cgroup cap).
- Axioms (`#print axioms`):
  - `cover` and `Good.lift`: propext, Quot.sound;
  - `main` and `main_anc`: plus Classical.choice (core list lemmas).
  - No native_decide (so no `Lean.trustCompiler`), no sorry.

**Second kernel (nanoda 0.4.19, independent Rust type checker; `remote_second_kernel.sh`).**
- Pipeline: `lean -o` → `leanexport` (lean4export 3.1.0) → `nanoda_bin`. Only propext, Classical.choice and
  Quot.sound are permitted, and any other axiom is a hard error.
- **m = 6: PASS.** "Checked 2096 declarations with no errors": `ctrl_*`, `Good.lift`, `cover`, `Cover6.main`,
  `main_anc` and every certificate slice they depend on. nanoda's printed statements match the Lean source
  (e.g. `Cover6.main : Reach n x (19 + 12·(n/5))`). Cost: 17 s, 0.16 GB.
- Negative controls (`nanoda_tamper.py`). All three are rejected, each for the right reason:
  - T0: propext removed from the permitted list → "export file declares unpermitted axiom".
  - T1: ctrl_five_not given the type Reach 2 5 5 → type checker `def_eq` failure.
  - T2: one V-table entry set to 31 > vmax = 19 inside a chunk literal → `def_eq` failure after 13 s of evaluation.
  - A first version of T1 swapped the other way and was rejected by the *parser* (forward reference). That tested
    nothing, so it was replaced.
- **m = 6 + 8 + 10 (the full file): PASS.** 2574 declarations, no errors, including every certificate slice behind
  `Cover8.main` and `Cover10.main` (nanoda 4427 s, 1.30 GB; Lean compile 2822 s, 2.10 GB; all inside the 2.5 GB cap).
  **Thm 32 now rests on two independent kernels plus the standard three axioms.**

**Engineering lesson (VERIFIED, cost-relevant).**
- In a single declaration, kernel evaluation memory grows with the work done. A monolithic m = 10 check reached
  21.7 GB on the user's PC and was killed.
- Two fixes:
  - **slices**: 6561-residue declarations; the kernel frees its caches after each one. Measured: m = 8 alone
    peaks at 1.087 GB, m = 6 + 8 at 1.112 GB, so there is no accumulation;
  - **chunked tables**: 243-entry chunks behind a depth-8 if-tree, so there are no 37 KB intermediates.
- Heavy Lean now runs only on the retrobot server inside a cgroup (`remote_lean.sh`: MemoryMax 2.5 GB, no swap,
  one core, nice 19). The cap was validated: an OOM kill stayed confined to the job's scope.

**What it does not do.** Rate 11/5 = 2.2 is above the 2 that (⋆3) needs. By the √m fit, a brute-force certificate
crosses 2 only at m ≈ 24. The open problems are structural (v_m < 2, v_m → η*); see covering_note §7.
