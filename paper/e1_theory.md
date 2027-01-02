# The E1 gap: arithmetic of the pair chain at g = E1

Theory note (2027-01-01). Target: θ_c(E1). Numerically it is ≈ 0.564 (e336). It is certified ≥ 0.534, with closed-excursion certificates saturating near 0.546, and LEAN ≤ 0.511 (`BetOverlapFam`). See `overlap_locus.md` §1b, §2 and the e336 table.

Prior-art grep: the pair walk with carries is `wall.md` §1–§7 (the "frozen carry" of wall.md l.349–436). The finite-type / neighbor-type method for self-similar measures with overlaps is Feng, Lau–Ngai and Ngai–Wang (SOURCED via QUEUE.md item 52; PDFs not verified). Hare–Vávra (p-adic, finite type) is in lq_3adic.md l.850. The splitting of 3 and the conjugate 3/E1 are already recorded in overlap_locus.md §1b and §12 (CORRECTION, fresh review: the first version said nothing was found).

## 1. The field of E1

E1 is the root ≡ 2 mod 3 of g² + g + 3 in ℤ₃, i.e. E1 = (−1+√−11)/2 (PROVED, standard).
- K = ℚ(√−11). The polynomial has discriminant −11 ≡ 1 mod 4, squarefree, so O_K = ℤ[E1].
- N(E1) = 3. Since −11 ≡ 1 mod 3 is a square mod 3, the prime 3 splits: 3 = 𝔭 𝔭̄.
- Our embedding K → ℚ₃ is the one at 𝔭, where E1 is a unit (E1 ≡ 2). At 𝔭̄, v(E1) = 1, so (E1) = 𝔭̄. The conjugate Ē1 = 3/E1 is a unit at 𝔭̄ and has v_𝔭 = 1.
- At the complex place, |E1|_∞ = √3.
- 1/E1 = Ē1/3 ∈ O_K[1/3]. So every finite prefix sum Σ_{i<l} 3^i g^{−S_i} lies in O_K[1/3] (Y itself, an infinite 3-adic series, is not in K). Only three places see anything: 𝔭, 𝔭̄ and ∞.

## 2. The pair chain and its three sizes

For two words with partial sums S_i, S′_i, put δ_i = S_i − S′_i and Δ_l = Σ_{i<l} 3^i (g^{−S_i} − g^{−S′_i}). The normalized carry is F_l = Δ_l g^{S′_{l−1}} / 3^l ∈ K.

**Lemma 2.1 (recursion and survival; PROVED).**
- F_{l+1} = (g^{b} F_l + g^{−δ_l} − 1)/3, where b is the l-th letter of the second word.
- Y_u ≡ Y_v mod 3^n ⇔ F_l ∈ O_𝔭 for every l ≤ n (prefix reductions).
- Q_n(g) = Σ over surviving pair paths of length n of Π 3p(a)p(b).
(These are the same as the −1 formalism of tangent_span_theory.md with g^b in place of g^{−b}; wall.md has it for general g.)

**Lemma 2.2 (one-step weight depends on F mod 3 only; PROVED, elementary; restatement of bet2prime_outline Lemma G(i) and §2a).** The state is (δ_{l−1}, F_l): the gap *before* the step, together with the current carry, both functions of the first l letters. The chain on these states is time-homogeneous. (CORRECTION, fresh review: with δ read as the post-step gap δ_l of Lemma 2.1, the table is wrong.) The lemma holds for every g ≡ 2 mod 3, not only E1. Write o = 1/(1+θ) and e = θ/(1+θ) for P(letter odd) and P(letter even). Since g ≡ −1 mod 3, the survival condition for one step depends only on F̄ = F mod 3 and on the parity of δ. The total weight w(F̄, δ mod 2) of the surviving steps is:

| F̄ \ δ | even | odd |
|---|---|---|
| 0 | 3(o²+e²) = 3ρ | 6oe |
| 1 | 3oe | 3o² |
| 2 | 3oe | 3e² |

- Both columns average to exactly 1 over F̄, for every θ.
- At θ = ½ the entries are 5/3, 2/3, 2/3 (δ even) and 4/3, 4/3, 1/3 (δ odd).
- Check: at g = −1, F stays ≡ 0 forever with δ even, which recovers Q_n(−1) = (3ρ)ⁿ (course Thm 4.2).

**Reading.** Q_n is the expectation of a product of the per-step weights w(F̄_l, δ_{l−1} mod 2) under the weighted path measure (a Feynman–Kac functional of the carry-residue process). If the residues were equidistributed under that measure, the rate would be 1: the neutral, "box-equidistributed" case. Growth means the residues sit too often in the heavy states: (0, even) = 3ρ, but also (0, odd) = 6oe and (1, odd) = 3o², which are both 4/3 at ½ (CORRECTION: the first version named only (0, even)). This is a heuristic, not a mechanism: at g = −1 the open part has rate 3ρ > 1. This is where "equidistribution of boxes" lives: **L² boundedness is an equidistribution statement for the digits of the carry.**

**Lemma 2.3 (three-place bounds at E1; PROVED).** For a surviving carry F_l (normalized with the 𝔭̄-absolute value |3|_{𝔭̄} = 1/3):
- (𝔭) |F_l|_𝔭 ≤ 1 (survival).
- (𝔭̄) |F_l|_{𝔭̄} ≤ 3^{1 + max_{i<l} δ_i^+}. The i-th term has 𝔭̄-size 3^{(l−i) − (S′_{l−1} − S′_i) + δ_i^+}, and S′_{l−1} − S′_i ≥ l − 1 − i.
- (∞) |F_l|_∞ ≤ (1/3) Σ_{i<l} 3^{Σ_{m>i}(b_m/2 − 1)} (1 + 3^{−δ_i/2}). (The first version omitted the factor 1/3; still valid, but loose.) Each letter b of the second word multiplies the archimedean size by 3^{b/2 − 1}.
- At every other prime, F_l is integral.

So the pair chain at E1 lives on O_K[1/3]. It is expanding at 𝔭 (the factor 1/3, offset by the survival constraint), bounded at 𝔭̄ in terms of the gap, and at ∞ it drifts by b/2 − 1 per letter. Under the *unconditioned* letter law, b/2 − 1 has mean zero exactly when the mean letter is 2, i.e. θ = ½. Surviving paths tilt the letter law, which weakens this remark. At ∞ the chain is neutral exactly at the L² threshold. Whether this is a coincidence or an explanation is open (SPECULATION).

**Lemma 2.4 (finiteness; PROVED).** For D, R ≥ 0, the set V_{D,R} of states (δ, F) with |δ| ≤ D, F ∈ O_K[1/3], |F|_𝔭 ≤ 1, |F|_{𝔭̄} ≤ 3^{1+D} and |F|_∞ ≤ R is finite. It has at most (2D+1)·(1 + π·3^{1+D}R² / (√11/2) + O(3^{(1+D)/2}R)) elements.
*Proof.* E1^{1+D}·F ∈ O_K: it is integral at 𝔭 and 𝔭̄ by the bounds and at every other prime by construction. Its archimedean size is ≤ 3^{(1+D)/2}R. Now count lattice points of O_K (covolume √11/2) in a disc. ∎

## 3. Lower bounds by finite Perron roots

Let M(θ) be the weighted transition matrix of the pair chain on all surviving states. For a finite set V of states containing the diagonal 0 = (δ = 0, F = 0), let M_V be its restriction to V.

**Proposition 3.1 (PROVED).** Let λ = limsup Q_n^{1/n}. Then Q_n(E1) ≥ Σ_{s∈V} (M_V^n)_{0s} ≥ (M_V^n)_{00}. So λ(E1, θ) ≥ ρ_0(M_V(θ)), the Perron root of the class of 0 (aperiodic, since A > 0 gives a self-loop). In fact λ ≥ the largest Perron root among the classes of M_V reachable from 0. Put θ_V = sup{θ : ρ_0(M_V(θ)) > 1}. Then θ_c(E1) ≥ θ_V, and V ↦ θ_V is monotone. (CORRECTION: the first version defined θ_V as a root of ρ_0 = 1, which may be ambiguous, since ρ_0 is not shown to be monotone in θ.)
*Proof.* Paths that start and end at 0 and stay in V are surviving paths, and all weights are nonnegative; then apply Perron–Frobenius. ∎

**Proposition 3.2 (PROVED, textbook renewal identity).** Σ_n Q_n x^n = (1 + Op(x)) / (1 − A x − G(x)). Here G is the generating function of the closed excursions (first return to 0) and Op that of the open ones (leave 0 and survive without returning). At E1, G = O(x³): a length-2 return would force g^{a₁−b₁} = 1. Moreover Σ_n (M^n)_{00} x^n = 1/(1 − Ax − G(x)) exactly.

Consequences:
- **CORRECTION (fresh review).** The first version said the certificates of overlap_locus §2 are truncations of G. They are not. e291's F_L is the total weight of length-L block coincidences, i.e. z_L = (M^L)_{00}, a single coefficient of 1/(1 − Ax − G).
  - **Free improvement (PROVED by the reviewer):** if A + Σ_{k≤L} g_k < 1, then z_n < 1 for every n ≤ L, by induction. So the renewal certificate A + Σ_{k≤L} g_k(θ) > 1 is at least as strong as F_L > 1 and uses the same enumeration.
  - **Why 0.546 is plausibly an artefact (INFERENCE).** Renewal asymptotics give z_L ~ ρ_0^L/μ, with μ the mean excursion length (μ ≥ A + 3(1 − A) ≈ 1.3, since G = O(x³)). So the z_L = 1 threshold converges like 1/L, and the geometric extrapolation that produced 0.546 (l2_geometry l.858) is invalid. With the e336 slope, the L = 4..7 data give log μ ≈ 0.35–0.42, roughly constant, consistent with θ_c ≈ 0.564. This reading assumes ρ_0 ≈ λ near the threshold, i.e. CONJ E1-a, so it is not independent evidence for E1-a.
  - A finite V sums every cycle inside V, so θ_V is a further improvement on both certificates.
- λ(E1) = max(growth of (M^n)_{00}, growth of the open part). By Lemma 2.2 the open part has rate exactly 1 per step *if* its carry residues equidistribute. So **CONJ E1-a: λ(E1, θ) = max(1, 1/R(θ)), where R is the convergence radius of 1/(1 − Ax − G(x)).** Under CONJ E1-a, the threshold where λ crosses 1 is determined by the closed part alone, and θ_c(E1) = lim θ_{V_{D,R}} as D, R → ∞. Caveats (fresh review): (a) E1-a concerns rates; the open part could still grow subexponentially, which matters for the boundedness threshold that Lemma D needs. (b) Given the e336 numerics, E1-a and the 0.546-artefact reading imply each other. (c) At g = −1 the open part has rate 3ρ > 1, so "open part neutral" is a heuristic.

## 4. What closing the gap would take

- **From below (exceptional up to θ):** compute θ_V for V = V_{D,R} with exact rational arithmetic in O_K. This is a finite eigenvalue problem, and certified bounds are possible (interval Perron roots). Lemma 2.4 makes the state space explicit. This is a computation, not yet done; numerics are paused by request. Prediction: θ_{V_{D,R}} increases toward ≈ 0.564.
- **From above (bounded beyond θ):** one needs the open part to be at most neutral. That is an equidistribution statement for the carry digits along paths that escape to large |F|_∞ or |δ|. It is the E1 analogue of the LE / CONJ E′ family in wall.md and l2_geometry §7.8. No proof. This half is as hard as the main line: **the E1 gap is a finite problem from below and an equidistribution problem from above.**
- The archimedean drift b/2 − 1 of Lemma 2.3 suggests a mechanism for the upper half. For θ > ½, surviving paths that leave V tend to drift to large |F|_∞, where the carry is "archimedean-generic". A proof would need that large |F|_∞ forces near-uniform F mod 3 (SPECULATION).

## 6. Bernoulli-convolution proofs, read at E1 (2027-01-01, later)

The question: which of the classical proofs for Bernoulli convolutions ν_λ = law of Σ ±λⁿ transfer to the pair chain at E1? Most of the ports were already tried in the repo; this table collects them before the new material in §6.1–§6.4.

| BC proof | mechanism | here | where |
|---|---|---|---|
| Erdős (Pisot ⇒ singular) | exact algebraic coincidences | E1 exceptional on (½, 0.511] | LEAN `BetOverlapFam` |
| Solomyak, Peres–Solomyak transversality | parameter-averaged energy | Theorem A, limit θ* = 0.504 | bet2prime_outline |
| Peres–Solomyak λ ↦ λ^k trick | ν_λ = ∗ of rescaled ν_{λ^k} | GAP: the rotations g^{−S} make μ a mixture, not a convolution | ac_tao_route l.118, gc_attack_D l.158 |
| Hochman, Shmerkin | entropy / L^q inverse theorems | stalls at two named gaps | hochman_3adic, lq_3adic, LOG R7 |
| Varjú, Kittle–Kogler | entropy ≫ log² of the splitting rate | KILLED (splitting rate infinite) | LOG 2026-12-22 R7(b) |
| Feng, Lalley (finite type at Pisot λ) | finite neighbour sets, matrix products | lower side only: §3 (states not finite) | §3 here |
| Garsia (Mahler measure 2 ⇒ bounded density) | product formula separates distinct sums | empty at E1: exactly critical, §6.2 | new |
| Pisot β-expansions, Rauzy fractals | the other places of the number field carry the geometry | E1 as a numeration base, the complex shadow, §6.1 and §6.3 | new |

**Indexing (CORRECTION, fresh review of §6).** §2 writes S_i for a_1+…+a_{i+1} (0-indexed), while §6.1 and §6.3 wrote S_{i+1} for the same sum. Throughout §6 read **T_l = a_1+…+a_l**. Then Δ_l = Σ_{i<l} 3^i(g^{−T_{i+1}} − g^{−T′_{i+1}}), F_l = Δ_l g^{T′_l}/3^l, Y_n = Σ_{i<n} 3^i g^{−T_{i+1}}, and 'S′_{l−1}' in the §6 formulas means T′_l. With the other reading, 6.3(iii) is off by a factor 3^{b_l/2}.

### 6.1 E1 as a numeration base (PROVED, elementary)

Put β = Ē1 = 3/E1 = −1 − E1. It has the same minimal polynomial x² + x + 3.
- In our embedding K → ℚ₃, v₃(β) = 1, so β is a uniformizer of ℤ₃ and β^nℤ₃ = 3^nℤ₃. Collision mod 3^n is collision mod β^n.
- 3^i = β^i E1^i, so the prefix sums are
  **Y_n(E1) = Σ_{i<n} β^i · E1^{−(S_{i+1} − i)}**, where S_{i+1} − i ≥ 1.
- Hence Y_n and Δ_n lie in O_K[1/E1], whose only denominators are at 𝔭̄. This sharpens §1, where the ring was O_K[1/3] (trivially, since (E1) = 𝔭̄). A carry F_l carries 3^{−l}, so it lies in O_K[1/E1] only when it survives.
- SOURCED (from memory, not re-verified): for x² + Ax + B the pair (β, {0, …, B−1}) is a canonical number system iff B ≥ 2 and −1 ≤ A ≤ B (Kátai–Kovács; Gilbert). Here A = 1, B = 3, so every element of ℤ[β] is a finite base-β expansion with digits 0, 1, 2.
- *Reading.* At E1, the collision question compares two expansions in the complex base β. The "digits" E1^{−(S−i)} are not in {0, 1, 2}. Each is a unit at 𝔭, and at ∞ it has size 3^{−(S−i)/2}.

**Sharpening of Lemma 2.3 (PROVED; visible change, the old bound stays valid).** The 𝔭̄ bound holds with the current pre-step gap instead of the running maximum: |F_l|_𝔭̄ ≤ 3^{1 + δ_{l−1}^+}.
*Proof.* Term i of F_l has 𝔭̄-size 3^{(l−i) + max(S_i, S′_i) − S′_{l−1}}. Here S_i = a_1 + … + a_{i+1}, and S_i − i is nondecreasing in i because letters are ≥ 1. So the S-branch is ≤ (S_{l−1} − (l−1)) + l − S′_{l−1} = 1 + δ_{l−1}, and the S′-branch is ≤ 1. ∎
So V_{D,R} of Lemma 2.4 constrains exactly the state variable δ, with no path memory. The bound is attained: the reviewer's exact 𝔭̄-adic check (3854 random pairs, l ≤ 10) found minimum slack 0.

### 6.2 Garsia's separation lemma at E1 is exactly critical (inequality PROVED, a restatement of 'nonzero elements of O_K have norm ≥ 1'; 'empty' is INFERENCE)

Garsia's argument: nonzero algebraic differences cannot be small at every place at once. Here, if Δ_n ≠ 0 and Δ_n ≡ 0 mod 3^n, the product formula in O_K[1/E1] together with the sharpened 𝔭̄ bound gives

  1 ≤ |Δ_n|_𝔭 |Δ_n|_𝔭̄ |Δ_n|²_∞ ≤ 3^{−n} · 3^{S*_{n−1} − n + 1} · |Δ_n|²_∞, with S* = max(S, S′),

that is, **|Δ_n|_∞ ≥ 3^{(2n − 1 − S*_{n−1})/2}**. In carry form: every nonzero surviving carry has |F_n|_∞ ≥ 3^{−(1 + δ_{n−1}^+)/2}. This is the statement that nonzero elements of O_K have norm ≥ 1.

Why it is empty:
- The right side 3^{(2n−1−S*)/2} is, up to √3, the ∞-size of the single last term 3^{n−1}g^{−S*_{n−1}}. The product formula is an equality on one term, so separation can never beat the size of the leading term.
- For θ > ½ we have S* ≈ n/(1−θ) > 2n, and the bound only excludes shadows that agree to within 3^{−cn}.
- For θ < ½ the shadows are unbounded (§6.3). The bound still excludes nonzero Δ far below their typical size, which is a real but useless exclusion (CORRECTION: the first version said 'nothing').
- Both readings use the free letter law (S* ≈ n/(1−θ)); survival tilts the letters.
- The more basic reason, missed in the first version: separation bounds count distinct values, but at E1 distinct words collide *exactly*, and Q_n(E1) is unbounded on (½, θ_c(E1)) anyway (LEAN on (½, 0.511]). Whether a counting version (distinct Δ values times multiplicity) helps beyond θ_c is open.

In Garsia's real theorem the gain comes from Mahler measure 2 equalling the number of maps. Here the Mahler measure of x² + x + 3 is 3, equal to the 3-adic contraction, and the letters are infinitely many. So there is no room.

### 6.3 The complex shadow (PROVED)

Under the complex embedding E1 ↦ (−1 + i√11)/2, where |E1| = √3, the same formal series defines

  **Z = Σ_{i≥0} 3^i E1^{−S_{i+1}} ∈ ℂ**, with terms of size 3^{i − S_{i+1}/2}.

**Theorem 6.3.** ((i) and (ii) are restatements of standard perpetuity results: the convergence criterion E log|A| < 0 (Vervaat 1979, Goldie–Maller 2000), and purity, i.e. the law is continuous unless degenerate (Grincevičius 1974, Alsmeyer–Iksanov–Rösler). Citations from the reviewer's memory, not re-verified. The multiplier is A = 3E1^{−a}, with E log|A| = (1 − E a/2) log 3.)
- (i) Z converges absolutely a.s. iff θ > ½. For θ ≤ ½ it diverges a.s.
- (ii) For θ > ½ the law ν_∞ of Z has no atoms.
- (iii) For a pair of words with partial shadows Z^{(l)} = Σ_{i<l} 3^i E1^{−S_{i+1}}, the carry satisfies exactly
  |F_l|_∞ = 3^{S′_{l−1}/2 − l} · |Z_u^{(l)} − Z_v^{(l)}|.
- (iv) Hence, for θ > ½ and independent words u, v, almost surely Z_u ≠ Z_v, and then |F_l|_∞ → ∞ exponentially, at rate (1/(2(1−θ)) − 1)·log 3 per step. Returns to the state 0 happen only at times l with Z_u^{(l)} = Z_v^{(l)} (exact equality in K).

*Proof.*
- (i) S_{i+1}/(i+1) → E a = 1/(1−θ) a.s., so the log-size of the terms is (1 − E a/2)·i·log 3 + o(i). That is summable iff E a > 2 ⟺ θ > ½. At θ = ½, S_{i+1} − 2(i+1) is a mean-zero random walk with finite variance, hence recurrent. So S_{i+1} − 2i ≤ 2 infinitely often, the term is then ≥ 3^{−1}, and the terms do not tend to 0. For θ < ½ the terms grow.
- (ii) Z = f_{a₁}(Z′) with f_a(x) = E1^{−a}(1 + 3x) and Z′ an independent copy, so ν_∞ = Σ_a p(a)(f_a)_*ν_∞. Suppose ν_∞ has atoms. Let m be the largest atom mass and M the (finite) set of atoms of mass m. For z ∈ M, m = Σ_a p(a) ν_∞{f_a^{−1}z}, so f_a^{−1}z ∈ M for every a. Each f_a is injective and M is finite, so each f_a permutes M. An affine map that permutes a finite set fixes its barycenter c. Then f_1(c) = f_2(c) = c gives (1 + 3c)(E1^{−1} − E1^{−2}) = 0, so c = −1/3, and then f_1(c) = 0 ≠ c. This is a contradiction. ∎
- (iii) F_l = Δ_l g^{S′_{l−1}}/3^l, with Δ_l = Z_u^{(l)} − Z_v^{(l)} at ∞ and |g|_∞ = √3. ∎
- (iv) By (ii), P(Z_u = Z_v) = ∫ ν_∞{z} dν_∞(z) = 0. Δ_l → Z_u − Z_v ≠ 0 and S′_{l−1}/2 − l grows linearly with slope 1/(2(1−θ)) − 1 > 0. F_l = 0 iff Δ_l = 0 in K, iff the partial shadows agree (the complex embedding is injective on K). ∎ The last clause is a tautology; the content of (iv) is 'finitely many returns, a.s. under the product measure'.

**What (iv) does not give.** It holds under the product measure of two free words. Q_n weights paths by survival, an event of probability Q_n/3^n → 0. So (iv) says nothing yet about the survival-weighted open part, which is the object of CONJ E1-a.

**Breaking the ∞-neutrality remark of §2 (CORRECTION of a SPECULATION).** §2 observed that the ∞-drift is neutral exactly at θ = ½, the L² threshold. Theorem 6.3(i) makes this precise: the shadow threshold is E a = 2. But the L² diagonal threshold is A = 3Σp(a)² = 1. These are different conditions on the letter law. Examples separating them in both directions: letters uniform on {2, 3} have a convergent shadow but 3Σp² = 3/2; p = (0.4+ε, 0.3, 0.2, 0.1−ε) has E a = 2 − 3ε < 2 but 3Σp² ≈ 0.9 < 1. (The first version used uniform on {1, 3}, where both fail together; that example only showed the two sets differ.) Note 3Σp² = 1 is only the diagonal necessary condition for general laws. The decisive argument works inside the geometric family: the ∞-place belongs to E1, yet E1's own L² threshold is ≈ 0.564 (numerical; ≥ 0.534 certified), while the shadow threshold is exactly ½. So the coincidence is **not** an explanation of the L² threshold. The SPECULATION is withdrawn as an explanation; it stays as a fact about the geometric family.

### 6.4 What the Pisot/Rauzy picture suggests (INFERENCE / CONJ)

- **Two-place IFS.** The maps f_a(x) = E1^{−a}(1 + 3x) act diagonally on ℚ₃ × ℂ = K_𝔭 × K_∞. At 𝔭 they contract by 1/3. At ∞ they scale by 3^{1 − a/2}: expanding for a = 1, isometric for a = 2, contracting for a ≥ 3. For θ > ½ there is a joint law ω of (Y, Z), and μ_{E1} is its 𝔭-projection. This is the analogue of viewing a Pisot Bernoulli convolution through its Rauzy/cut-and-project geometry (INFERENCE: analogy only).
- **Open part = carries escaping at ∞.** By Theorem 6.3(iii)–(iv), away from exact merges the carry is a point of the lattice E1^{−(1+D)}O_K ⊂ ℂ, and *under the product measure* its size grows exponentially (not shown along survival-weighted paths). Survival at each step is a condition on F mod 𝔭, i.e. on the coset of the index-3 sublattice 𝔭·E1^{−(1+D)}O_K. The natural form of the upper half of the E1 gap is then:
  **CONJ E1-b (lattice-residue equidistribution).** Let P_{l,n} (n ≥ l) be the law of the pair state at time l under the horizon-n survival weights, normalized by Q_n. For θ > ½: uniformly in n ≥ l, the P_{l,n}-law of F_l mod 𝔭, conditioned on {|F_l|_∞ ≥ R} and on δ_{l−1} mod 2, is within ε(R) → 0 of uniform on F₃, whenever that event has P_{l,n}-mass ≥ η (ε may depend on η). (Sharpened after review: the first version left the measure unspecified. The horizon-n and horizon-l measures differ by future-survival tilting, which is large where Q_n grows exponentially.)
  - It is not trivial: F_l mod 𝔭 = (−1)^b·d + c(F̄_{l−1}, a, b, δ) mod 3, where d is the next 3-adic digit of F_{l−1}. So E1-b is equidistribution of the next carry digit under the weighted path measure, an LE / E′-type statement.
  - By Lemma 2.2 (columns average to 1) this would make the escaping part at most neutral per step. An actual implication E1-b ⇒ E1-a needs a Feynman–Kac version (products of weights along paths, not one-step marginals). That is not shown. E1-b also says nothing about states with |F|_∞ < R and large |δ|, which by Lemma 2.4 are finite only for bounded D.
  - E1-b is the E1 form of the LE / CONJ E′ family (l2_geometry §7.8, wall.md l.349–436). Its new feature is that the "frozen carry" of wall.md is here an explicit lattice point, and the target is a digit statement for the complex base β.
- **Where a proof could come from (SPECULATION).** In canonical number systems the digit process of lattice points is well understood. The first ≈ log_{√3}|F| base-β digits of a lattice point F of large norm are determined by F's position in ℂ modulo β^k O_K (the numeration tiles). The pair chain is a *randomized* CNS division, F ↦ (E1^b F + c)/3, so E1-b asks whether the random rotations E1^b spread F across the β-tiles. This is the point where a Rauzy-fractal or tiling argument might enter.

## 7. The toy case: letters in {1, 2} (2027-01-01, later)

Notation as in §6: T_l = a_1+…+a_l, δ_l = T_l − T′_l, F_l = Δ_l g^{T′_l}/3^l, and F_{l+1} = (g^b F_l + g^{−δ_{l+1}} − 1)/3, with b = b_{l+1}.

### 7.1 The toy is supercritical (PROVED, trivial; self-break of the proposal)

For any letter law supported on {1, 2}, A = 3(p₁² + p₂²) ≥ 3/2. Hence Q_n(g) ≥ A^n ≥ (3/2)^n at every g, and dim₂ μ ≤ log₃ 2 < 1.
- So the toy sits deep in the regime where the diagonal alone blows up, unlike θ > ½ in the geometric family (A < 1).
- The η-floor in CONJ E1-b may then be vacuous: the horizon-n measure can put exponentially small mass on {|F_l|_∞ ≥ R}.
- The only meaningful toy question is the *open part* in isolation: the weight of surviving paths that never return to state 0.
- At ∞ the toy is non-expanding in F (ratio 3^{b/2−1} ∈ {3^{−1/2}, 1}). But |F| still grows through the additive term when δ < 0, and through the isometric b = 2 steps, which rotate by the non-torsion factor E1²/3 = (−5 − √−11)/6.

**CORRECTION (of my own suggestion in chat).** The {1, 2} toy was proposed as "the simplest lattice picture". It is a poor model of θ > ½. What follows uses it only to see how the residues are generated, and §7.2–7.3 hold for all letter laws.

### 7.2 Digit propagation (PROVED, elementary, any letter law)

**Lemma 7.1.** Fix the letters of step l+1 and δ_l. The map φ(F) = (g^b F + g^{−δ_{l+1}} − 1)/3 is a 3-adic similarity of ratio 3. It maps the surviving coset {F : g^b F + g^{−δ_{l+1}} − 1 ≡ 0 mod 3} onto ℤ₃, and F + 3^{j+1}ℤ₃ onto φ(F) + 3^jℤ₃. So digit j of F_{l+1} is a function of digits 0..j+1 of F_l, and, with digits 0..j of F_l fixed, a *bijective* function of digit j+1.
*Proof.* g^b is a unit, so F ↦ g^bF + c is an isometry of ℤ₃, and division by 3 shifts digits by one place. ∎

**Corollary 7.2 (closed form of the residue).**
  F_l = Σ_{m=1}^{l} 3^{m−1−l} · g^{T′_l − T′_m} · (g^{−δ_m} − 1)
(PROVED: expand Δ_l). So F_l mod 3 is a carry-sum, over the past steps m, of the 3-adic digit at depth l − m + 1 of the numbers g^{e}(g^{−d} − 1), with e = T′_l − T′_m ≥ l − m and d = δ_m.

**Reading.** F_0 = 0, and the residue chain has no randomness of its own: every residue is a deep digit of an explicit algebraic number evaluated at the visited (e, d). E1-b asks that, under the survival weights, these deep digits equidistribute. Lemma 7.1 says no information is lost on the way: the randomness of the late residues is exactly the randomness of the deep digits of the early terms.

**CORRECTION (fresh review of §7, 2027-01-01).** The linearization bullet and the verdict of §7.3 FAIL; they are kept below, struck in the status table, for the record.
- *Pointwise LE at E1 is false on (½, θ_c(E1)).* Σ_k|λ_k − M̄_k| < ∞ would bound Q_n(E1) for every θ > ½, contradicting `BetOverlapFam` (LEAN on (½, 0.511]). Above θ_c(E1), λ_k(E1) plausibly tends to the renewal rate 1/R(θ), not to A₂.
- *Category mismatch.* E1-b is an open-part statement (it conditions on |F|_∞ ≥ R and excludes exact returns). LE includes the closed part, where E1's exceptionality actually lives (pure algebraic coincidence, CONJ E1-a). So "E1-b = LE at E1" is not type-correct.
- *Resonance misattributed.* ℓ(E1) is a unit, so {ξℓ/N} is a permutation of {ξ/N}. The phases carry no Diophantine content on their own; it is all in where κ̂ puts its mass (l2_geometry §2). Runs of digit 1 in ℓ give phases near ½ (harmless); small-denominator phases come from periodic runs, not constant runs.
- *Linearization is wrong as stated.* For d odd, E1^e(E1^{−d} − 1) = −(−1)^e(exp(eL) + exp((e−d)L)), a sum. Over archimedean windows W ≪ 3^J the linear term does not govern digit J: every term L^k/k! with k ≲ 2J reaches digit J. In the reviewer's exact test, digit J of (−E1)^e and of 1 + eL agree at chance rate (≈ 1/3) from J = 2 on. Linearization holds only for 3-adically small increments e = e₀ + 3^m t. The step "runs in ℓ ⇒ L/3^{J+1} near-rational" is a non sequitur (L = ℓ·log4/2, and the unit log4/3 scrambles digits). The correct bridge is the log-4 Fourier form: digit J of 4^x is Σ_ξ c_ξ e(ξx/3^J), with weights over all ξ.
- *What survives.* E1-b is an LE/E′-type equidistribution statement for the open part (already said in §6.4). The §6.4 archimedean route is not ruled out: F is a lattice point of E1^{−(1+D)}O_K, and survival is a coset of an index-3 sublattice. For any law smooth at lattice scale, coset equidistribution is automatic. The open question is archimedean smoothing of the survival-weighted law, possibly helped by the irrational rotation E1²/3 and the continuity of ν_∞, and it does not pass through the digits of ℓ. "θ_c(E1) will not be proved from above" stays an opinion (SPECULATION), not an inference.
- *Restatements.* Lemma 7.1 is the digit-shift fact of §6.4. Cor 7.2 is a checked expansion (reviewer: 200 exact random cases). The run bound is the Erdős–Rényi longest-run law (needs dyadic blocking). log(−E1) is transcendental by Mahler's p-adic Hermite–Lindemann theorem (reviewer, from memory).

### 7.3 Linearization (identities PROVED; bullet 3 and the verdict FAIL, see the CORRECTION above)

- −E1 ≡ 1 mod 3 (E1 ≡ 2 mod 9), so L := log(−E1) ∈ 3ℤ₃ with v₃(L) = 1, and E1^m = (−1)^m exp(mL) for all m ∈ ℤ. (PROVED: exp and log are inverse on 3ℤ₃ ↔ 1 + 3ℤ₃ for p = 3.)
- The Poisson-identity phase is ℓ(E1) = log₄(E1²) = 2L/log 4, a 3-adic unit (v(L) = v(log 4) = 1). This is consistent with E1 lying in shell 1. (PROVED: discrete log base 4 on 1 + 3ℤ₃ is log(·)/log 4.)
- So digit J of E1^{e}(E1^{−d} − 1), as e and d vary over windows of size W ≪ 3^J, is digit J of (±)(exp(eL) − exp((e−d)L)): a polynomial phase in (e, d) whose linear part is a rotation by L/3^{J+1} read as a real number. The higher Taylor terms have valuation ≥ 2 + 2v(·) and enter at digits ≥ 2. (INFERENCE: carries and the weighting are not controlled.)

**Verdict (INFERENCE; a restatement).** The toy does not simplify E1-b. It shows what E1-b is: equidistribution, under survival weights, of the digit phases built from ℓ(E1), the same phases ξℓ/N through which the Poisson identity expresses Q_n (l2_geometry §2: "where the difficulty sits"). So the upper half of the E1 gap is LE evaluated at the single point E1.
- At −1, ℓ = 0 and every phase is resonant (the barrier).
- At E1, resonance would come from long runs of constant digits in ℓ(E1), which make the rotation numbers L/3^{J+1} (mod 1) nearly rational with small denominator.
- For Haar-a.e. g, the longest constant-digit run in the first J digits of ℓ(g) is ≤ (1+ε)log₃ J eventually (PROVED, Borel–Cantelli). That is the heuristic reason the a.e. statement (Lemma D / LE) is believable.
- At the specific point E1 one would need a digit-Diophantine property of the transcendental-looking 3-adic number log(−E1). That is a normality-type problem, and no current tool reaches it (SPECULATION).

**Consequence for the E1 gap.** The lower half (finite Perron roots, §3) is a finite computation. The upper half is a pointwise LE at a specific 3-adic number, at least as hard as the main line. So θ_c(E1) = 0.564 is unlikely to be *proved* from above by any method in this note. The realistic E1 targets are lower bounds (§3) and the open-part rate as a numerical quantity.

## 8. The archimedean smoothing question (2027-01-01, later)

Notation: T_n = a_1+…+a_n; Z^{(n)} = Σ_{i<n} 3^i E1^{−T_{i+1}}, the partial shadow (an element of K, read in ℂ via σ: E1 ↦ (−1+i√11)/2); Δ_n = Z_u^{(n)} − Z_v^{(n)}. For t, t′ put k = max(t, t′) − n + 1 and Λ = Λ_{t,t′} = E1^{−k}O_K. Duals are taken for the trace form, (cΛ)^* = c^{−1}Λ^*, and tr(xy) = 2Re(σ(x)σ(y)).

### 8.1 Archimedean Plancherel identity (PROVED)

**Proposition 8.1.** For every θ and n,

  Q_n(E1) = Σ_{t,t′} P(T_n = t) P(T′_n = t′) Σ_{w ∈ β^{−n}Λ^*/Λ^*} φ_{n,t}(w) · conj(φ_{n,t′}(w)),

where φ_{n,t}(w) = E[ e(2Re(σ(w)σ(Z^{(n)}))) | T_n = t ] is the archimedean characteristic function of the partial shadow, and Λ = Λ_{t,t′}.

*Proof.*
- Given T_n = t, every term 3^iE1^{−T_{i+1}} = β^iE1^{−(T_{i+1}−i)} lies in E1^{−(t−n+1)}O_K ⊂ Λ, because T_{i+1} − i ≤ T_n − (n−1).
- For x ∈ Λ: x ≡ 0 mod 3^n in ℤ₃ ⟺ x ∈ 𝔭^n ⟺ E1^k x ∈ 𝔭^n = β^nO_K ⟺ x ∈ β^nΛ, since E1 is a 𝔭-unit.
- Character orthogonality on Λ/β^nΛ (order 3^n, dual group (β^nΛ)^*/Λ^* = β^{−n}Λ^*/Λ^*) gives 3^n·1{x ∈ β^nΛ} = Σ_w e(tr(xw)).
- Finally, e(tr((x_u − x_v)w)) factors, and u, v are independent given (t, t′). The summand is Λ^*-periodic, because tr(Z^{(n)}λ) ∈ ℤ for λ ∈ Λ^*. ∎

This is a reformulation of Q_n, not a bound: it is the 𝔭-adic Plancherel formula, written with archimedean plane waves, which is possible because E1 is algebraic.

### 8.2 The naive smoothing statement is empty (PROVED)

- **Scales.** Λ has spacing ≍ 3^{−k/2}. The collision lattice β^nΛ has spacing ≍ 3^{(n−k)/2} = 3^{(2n − max(t,t′) − 1)/2}. The tail of the shadow, Z − Z^{(n)} = 3^nE1^{−T_n}Z′ (Z′ an independent copy), has size 3^{n − t/2}|Z′|. For t = max(t, t′) the two scales agree up to a factor √3.
- **Consequence.** Every point of ℂ lies within the covering radius of β^nΛ, which is of the same order as the tail. So no statement about the law of the *full* shadows Z_u − Z_v at the scale of the tail, or coarser, can detect a depth-n collision.
- The collision is the exact membership of a lattice point, Δ_n ∈ β^nΛ. The "smoothing" that matters is that of the discrete prefix law on Λ, across the 3^{n/2}-fold window of scales between the spacing of Λ and that of β^nΛ. By Prop 8.1 that is the original problem.
- So "archimedean smoothing of the survival-weighted law" (§6.4, the previous review) is not a new route as stated. It is the same question in another coordinate. (CORRECTION of the hope expressed after the §7 review.)

### 8.3 Archimedean height versus 𝔭-adic level (PROVED, elementary)

Call the level of a frequency w ∈ β^{−n}Λ^*/Λ^* the least k with w ∈ β^{−k}Λ^*. (These are the layers: Σ over level-k frequencies of the diagonal terms is the layer energy Q_k − Q_{k−1}.) Call the height of w the least |σ(w′)| over w′ ∈ w + Λ^*.
- **Lemma 8.2.** If w ∉ Λ^* has height < λ₁(β^{−k}Λ^*) ≍ 3^{(k_Λ − k)/2}, then its level is > k. Here k_Λ = k of §8 and λ₁ is the first minimum.
  *Proof.* Otherwise the minimal representative would be a nonzero vector of β^{−k}Λ^* shorter than λ₁. ∎
- So **low archimedean height forces deep 𝔭-adic level**. The converse fails badly: of the 2·3^{n−1} level-n classes, all but O(H²·3^{−(k_Λ−n)}) have height > H, since heights of minimal representatives fill a fundamental domain of Λ^*, of diameter ≍ 3^{k_Λ/2}. Level and height are nearly independent filtrations (the finite-level shadow of strong approximation).
- Reading: an archimedean argument can control only the low-height part of each layer, a vanishing fraction of the frequencies, unless it is combined with something that sees the 𝔭-adic level directly.

### 8.4 The ratio identity and the one genuinely new sub-question

- **Identity (PROVED).** By self-similarity at ∞, φ_{n,t}(w) · ν̂_∞(3^nE1^{−t}w) = ψ_t(w), where ψ_t(w) = E[e(2Re(wZ)) | T_n = t] and ν̂_∞(ζ) = E e(2Re(ζZ)). At frequencies of height ≲ R·3^{t/2−n}, the argument of ν̂_∞ is ≲ R.
- **Warning.** On its own this is circular: ψ_t contains φ_{n,t}. It becomes useful only with independent information on ν_∞.
- **Question R (open).** Is the shadow law ν_∞ Rajchman (ν̂_∞(ζ) → 0 as |ζ| → ∞), and with what rate?
  - This is the Bernoulli-convolution question (Erdős, Salem; Brémont, Varjú–Yu, Li–Sahlsten: SOURCED from memory, not verified) for a complex perpetuity with rotations E1^{−a}.
  - The base β = 3/E1 is an algebraic integer whose conjugates all have modulus √3 > 1: the complex analogue of an integer base, where Cantor-type non-decay is the default danger.
  - **The Cantor-type construction fails (INFERENCE).** To make the phases tr(ζ x_i) integral for i < m one needs ζ ∈ E1^{N}𝔇^{−1} with N ≳ (E a − 1)m, since the 𝔭̄-denominators of the terms grow. Then |ζ| ≳ 3^{(E a − 1)m/2}. The terms become negligible at ∞ only for i ≳ m(E a − 1)/(E a − 2). That leaves ≈ m/(E a − 2) terms with uncontrolled phases. The 𝔭̄-valuation and the ∞-size of the terms grow at different rates (E a − 1 versus E a/2 − 1 per index), and that breaks the integer-base resonance.
  - Whether ν_∞ has power decay is open. Even a positive answer would control only the low-height part (§8.3).

**CORRECTIONS (fresh review of §8, 2027-01-01).** Prop 8.1 was verified exactly: letters {1,2,3}, n ≤ 4, including non-normalized weights, agreement ≤ 5e−15. It is sharp in k: k one smaller fails (error 0.20), and replacing β by E1 fails (0.46). It is the product formula for additive characters, so the (t, t′) split is bookkeeping only. Lemma 8.2 was checked numerically with zero violations, and λ₁(β^{−m}Λ^*) = 3^{(k_Λ−m)/2}/√11. The ratio identity holds. Corrections:
1. **Question R has no established link to Q_n.** The ratio identity *divides* by ν̂_∞, so Fourier decay points the wrong way. At low height the argument of ν̂_∞ is bounded, and only zero-freeness of ν̂_∞ on a bounded disc would matter, together with an independent bound on ψ_t. At typical collision frequencies the argument is ≍ 3^{(n+1)/2}, and decay makes the identity worse. The sentence "even a positive answer would control only the low-height part" is wrong: it would control nothing through this identity. R is downgraded to a natural question about ν_∞.
2. **§8.2 stated sharply.** The real threshold is the Λ spacing, not the tail scale. Translating a law by v ∈ Λ∖β^nΛ with |v| ≍ 3^{−k/2} changes it by O(|v|/r) at any scale r ≫ 3^{−k/2}, but can change the collision mass completely. The covering-radius sentence was a tautology. "No statement can detect" is INFERENCE. In the sequential (E1-b) form the needed smoothness is one lattice step of the survival-conditioned law. Both forms are restatements.
3. **§8.3.** "Strong approximation" should read "coset equidistribution (weak approximation)". Heights are not intrinsic: a 3-adic frequency gets a different archimedean representative in each (t, t′) block and for each admissible k. The "vanishing fraction" reading is a methodological INFERENCE; the lemma does not show it.
4. **§8.4.** The Pisot mechanism is absent altogether, not just the Cantor construction. K has one complex place, so there is no contracting conjugate. For ζ ∈ K every phase tr(ζx_i) is an exact 3-power-denominator rational, whose value mod 1 is a 𝔭̄-adic fractional part. What remains unexcluded is concentration mod 1 of a sum of ≈ m/(E a − 2) random 3-adic phases. The known characterizations of non-Rajchman self-similar measures (Brémont on ℝ, Rapaport on ℝ^d; reviewer's memory, unverified) assume finite contracting IFS. Here the IFS is countable and non-contracting, and the log-moduli form a lattice. Verdict: plausibly Rajchman, not covered off the shelf (INFERENCE). The "base β" framing is loose: the linear parts are 3E1^{−a} = β·E1^{1−a}.

### 8.5 Verdict

- Exact: the archimedean picture at E1 is the 𝔭-adic Plancherel formula in other coordinates (Prop 8.1), with no new inequality.
- The naive smoothing statement is empty, because the scales coincide (§8.2). The height/level lemma (§8.3) shows the archimedean side can see only a vanishing fraction of each layer.
- ~~One honest new sub-question remains: Question R.~~ CORRECTION: R is a natural question about ν_∞, but nothing links it to Q_n (see correction 1).
- The upper half of the E1 gap is not opened by this route. Labels: 8.1–8.3 and the ratio identity PROVED; the Cantor-construction failure INFERENCE; Question R open.

## 9. The certified lower bound, and a path-sum duality (2027-01-01, later)

### 9.1 Certified exceptional range (PROVED, computer-assisted; e496)

The renewal certificate of §3, computed exactly in ℤ[E1]. Letters are words, T is the total, E = T − L the excess, and W(u) = E1^T·Y_L(u).
- c_{L,E} = #ordered pairs of words with equal (L, E) and W(u) = W(v): exact merges in K, the diagonal included.
- f = 1 − 1/Z in the (L, E)-graded algebra counts the first-return pairs.
- S(θ) = A(θ) + Σ_{L≥2} f_{L,E}(3(1−θ)²)^L θ^{2E} > 1 implies Q_n(E1) → ∞.

| window (L ≤, E ≤) | 7, 6 | 12, 10 | 15, 12 | 17, 14 |
|---|---|---|---|---|
| Q_n(E1) → ∞ certified on | [½, 0.5519] | [½, 0.5599] | [½, 0.5613] | [½, 0.5621] |

- Previous best: 0.5344 (block certificate F_7, overlap_locus §2). LEAN: 0.511.
- **Update 2027-01-01 (LEAN):** the window-(7, 6) renewal certificate is now a Lean theorem, `BetRenewE1Inf.E1_exceptional_renew`: Q_n(E1) → ∞ on (½, 11/20]. The LEAN range is 0.55; computer-assisted 0.5621.
- Numerical θ_c(E1) ≈ 0.564 (e336). The certified values approach it from below, consistent with CONJ E1-a (the closed part alone sets θ_c).
- Fresh hostile audit: HOLDS WITH CAVEATS (hygiene only). Its brute force was independent of the recursion, done exactly in ℚ(√−11) and cross-checked mod 3^60. It reproduced every first-return count for L ≤ 10, E ≤ 9 and all three thresholds up to (15, 12). f ≥ 0 is now asserted.
- Not LEAN. The Lean route would be the BetOverlapFam method with the e496 table as a kernel certificate.

### 9.2 The merge condition as a lattice-path identity (PROVED, any unit g ≠ 1)

Encode a word of length L and total T by its renewal string s ∈ {0,1}^T (s_p = 1 iff p is a partial sum, so s_T = 1). Let (N_p, Z_p) be the numbers of ones and zeros among s_1, …, s_{p−1}. Put x = 3/g, y = 1/g, and P_p = x^{N_p}y^{Z_p}.

**Lemma 9.1.** W(u)/g^{T−1} = Σ_{p : s_p = 1} P_p, and

  Σ_{p : s_p = 1} P_p = ((1 − y)·Π(u) + x^L y^E − 1) / (x − y),  where Π(u) = Σ_{p=1}^{T} P_p.

So for words with the same (L, E): **W(u) = W(v) ⟺ Π(u) = Π(v)**. Here Π(u) is the sum of the monomial x^N y^Z over the T vertices of the monotone lattice path from (0, 0) to (L−1, E) traced by s_1 … s_{T−1}.
*Proof.* (CORRECTION: the first version of this sentence was garbled.) Term i of W is 3^i g^{T−T_{i+1}}. Divided by g^{T−1} it is 3^i g^{1−p} with p = T_{i+1}. The ones among s_1..s_{p−1} are at T_1..T_i, so N_p = i and Z_p = p−1−i, and 3^i g^{1−p} = x^{N_p} y^{Z_p} = P_p. Next, P_{p+1} equals xP_p if s_p = 1 and yP_p if s_p = 0, so (x − y)P_p·[s_p = 1] = P_{p+1} − yP_p. Sum over p = 1..T, using P_1 = 1 and P_{T+1} = x^L y^E. Finally x − y = 2/g ≠ 0 and 1 − y ≠ 0. ∎

So an exact merge at g is *two lattice paths with the same weighted vertex sum at (x, y) = (3/g, 1/g)*. Exactly, W(u) − W(v) = g^{T−1}(g−1)/2·(Π(u) − Π(v)). (CORRECTION, review: the first version said 'up to a monomial'. The factor is (g−1)g^{T−1}/2, so (g−1) always divides the collision difference.) Only g ∉ {0, 1} is used. Π is W/g^{T−1} reorganized; the useful step is adding the zero-vertices, because Π, not the ones-only sum, is the reflection-symmetric quantity.

**CORRECTION (fresh review of §9.2–9.3).** The identity behind the theorem is *formal*: for every word, Π_{u*}(t) = (3/t)^E t^{1−L} Π_u(3/t) in ℚ[t, 1/t] (checked symbolically on 300 random words). So the real statement is the self-duality
  **c_{L,E}(g) = c_{E+1,L−1}(3/g) for every g ∉ {0, 1, 3},**
and the symmetric form c_{L,E}(g) = c_{E+1,L−1}(g) holds whenever the merge sets at g and 3/g agree.
- That happens when 3/g is a ℚ-conjugate of g (3-reciprocal minimal polynomial, any even degree). "Quadratic of norm 3" is sufficient, not necessary.
- It holds trivially at g = 2, 5, where W is injective on each grade.
- It **fails at g = −1**: c_{2,2} = 5 but c_{3,1} = 3. It also fails at the cubic overlap roots t³ + t² ± 3 (e.g. c_{3,3} = 12 vs c_{4,2} = 10).
- "Galois conjugation acting on words" FAILS as a reading: the word involution is independent of g. It implements t ↦ 3/t on vertex sums, and Galois is only used to identify merges at 3/g with merges at g. Also 3/E1 ≡ 0 mod 3 is not an admissible parameter.
- The word map is the MacMahon/Stanley conjugate composition (e.g. (1,3) ↦ (1,1,2)).
- The novelty INFERENCE is withdrawn: this is elementary, was not found in the repo notes, and the literature was not searched.
- Extra checks by the reviewer:
  - at E1: 60/60 random words for the identity; symmetric counts for all T ≤ 15 (66 grades with non-diagonal merges); a pair-level check for T ≤ 11 (1108 off-diagonal merge pairs, 0 failures);
  - the symmetric form also holds at t² − 2t + 3 and t² + 3;
  - counts obtained through the duality inherit the paper-proof label, not the "computed" one.

### 9.3 Duality at quadratic points of norm 3 (PROVED; VERIFIED exhaustively for T ≤ 14)

**Theorem 9.2.** Suppose K = ℚ(g) has an automorphism σ with σ(g) = 3/g, i.e. g is a root of x² + bx + 3 with b ∈ ℤ and irreducible. For E1, b = 1. Let u* be the word whose path is the reflection of u's path (reverse the steps and swap ones and zeros, i.e. complement the break set and reverse it, then append the final 1). Then

  Π(u*) = x^E y^{L−1} · σ(Π(u)).

Hence u*, v* merge iff u, v merge, and **c_{L,E} = c_{E+1, L−1}**.
*Proof.* Reflection sends the vertex (N, Z) of the path to (L−1, E) to the vertex (E − Z, L−1 − N) of the path to (E, L−1). Also σ(x) = 3/σ(g) = g = 1/y and σ(y) = 1/σ(g) = g/3 = 1/x. So Σ x^{E−Z} y^{L−1−N} = x^E y^{L−1} Σ σ(x)^N σ(y)^Z. The word u* has E ones before its final 1, so it has L* = E + 1 letters and excess T − L* = L − 1. ∎
- The first-return counts f are *not* symmetric (audit: f_{5,3} = 2, f_{4,4} = 6). Reflection turns prefix merges into suffix merges, which the first-return structure does not see.
- The duality is the Galois conjugation E1 ↔ β = 3/E1 of §6.1, acting on words. The two 3-adic roots of x² + x + 3 are exchanged, and at the combinatorial level this is conjugation of compositions plus reversal.
- Use: c is known on the down-closed region {L ≤ 17, E ≤ 14} ∪ {L ≤ 15, E ≤ 16} from the L ≤ 17 run alone. That is a cheap way to enlarge the window.
- Prior art: not found in the repo notes (grep "lattice path", "conjugate composition"). Conjugation of compositions is classical; its use for exact merges at norm-3 points appears to be new here (INFERENCE).

## 10. The norm-3 family g² + bg + 3, and a small-conjugate no-merge lemma (2027-01-02)

Question (tangent pairs course, Homework III.4): at the roots ≡ 2 mod 3 of g² + bg + 3, b ≡ 1 mod 3, how does the exceptional threshold depend on b? Prior-art grep (overlap_locus, e1_theory, ideas, l2_geometry, wall: "real root", "conjugate", "Mahler", "norm 3"): x² − 2x + 3 is in the e302 collision class with certified θ_c^(4) ≥ 0.5017 (overlap_locus §, table of C); no no-merge criterion found.

Setting. The polynomial is reducible only for b = 4 ((x+1)(x+3), the relevant root is −1). Otherwise it is irreducible; the roots are complex for b ∈ {1, −2} (|g|_∞ = √3) and real for every other b ≡ 1 mod 3 (b = 7, −5, 10, −8, …). An exact merge of u, v means equal L, equal T and W(u) = W(v) in ℤ[g] (equivalently at any embedding, the polynomial being irreducible), as in e496.

### 10.1 Lemma (small conjugate ⇒ no exact merges) (PROVED, paper, elementary)

**Lemma 10.1.** Let g ≠ 0 be algebraic (g ∈ ℤ₃ is not needed) and let s ∈ ℂ be a conjugate of g (the image under some embedding of ℚ(g)). If |s| < 3/5, or 0 < s < 3/4, then no two distinct words with equal length and equal total merge exactly at g.

*Proof.* Evaluate at s: W(u)(s) = Σ_{i<L} 3^i s^{T − T_{i+1}}. Index the terms from the end, k = L − 1 − i: the k = 0 term is 3^{L−1} (exponent T − T_L = 0), and the exponents n_k = T − T_{L−k} are strictly increasing, with n_1 = a_L and n_k ≥ a_L + (k − 1). So W(u)(s) = 3^{L−1}[1 + Σ_{k≥1} 3^{−k} s^{n_k}].
Let u ≠ v with equal L, T and W(u) = W(v). The k = 0 terms cancel. If a_L = b_L, then W(u) − 3^{L−1} = s^{a_L}·W(u′)(s) with u′ = u minus its last letter (T′ = T − a_L), and s ≠ 0, so u′, v′ merge (equal L − 1, equal T′); induct on L (L = 1 with equal T means u = v). So assume a_L < b_L. Divide by 3^{L−2}: 0 = s^{a_L} + R_u − R_v with |R_u| ≤ Σ_{k≥2} 3^{−(k−1)}|s|^{a_L+k−1} and |R_v| ≤ Σ_{k≥1} 3^{−(k−1)}|s|^{a_L+k} (v's exponents are ≥ b_L + k − 1 ≥ a_L + k).
(Both bounds below use |s| ≤ 1; the case a_L > b_L is the same with u, v swapped.) (i) General s: |R_u| + |R_v| ≤ |s|^{a_L}·(|s|/3 + |s|)/(1 − |s|/3) = |s|^{a_L}·4|s|/(3 − |s|) < |s|^{a_L} iff |s| < 3/5. Contradiction.
(ii) 0 < s: R_u ≥ 0 and R_v ≤ s^{a_L+1}/(1 − s/3) < s^{a_L} iff s < 3/4. Contradiction. ∎
**CORRECTION (review 2027-01-02):** the first version said "g ∈ ℤ₃ algebraic"; g = 0 is a counterexample (every W equals 3^{L−1}), so g ≠ 0 is needed. Equivalently, the lemma says: every nonzero root of every D = W_u − W_v (u ≠ v, equal L and T) has modulus ≥ 3/5 and is not in (0, 3/4). The reviewer checked all roots of all 1,826,175 such D with T ≤ 13 (no Hensel filter): min nonzero modulus 0.7501, min positive real root 0.7784.
- *Twisted coincidences* (equal L, unequal totals; Y_L(u) = Y_L(v) but g^{−T} ≠ g^{−T′}, which is not a renewal but adds to Q_n) are excluded by the same inequalities under the same hypotheses (reviewer's paper argument, with 1 + G_v = s^d(1 + G_u), d ≥ 1; DRAFT, not re-checked by me; numerically 0 such coincidences at b = −5, 7). At E1 and b = −2 they are common (1036 and 187 for L ≤ 6, T ≤ 12).

**Corollary 10.2.** At every real norm-3 point (b ≡ 1 mod 3, b² > 12, b ≠ 4) there are no exact merges: c_{L,E} is diagonal and the first-return series is F = A only. *Proof.* The conjugate 3/g of smaller modulus is s = (−b ± √(b² − 12))/2 with |s| = (|b| − √(b² − 12))/2, decreasing in |b|: b = −5 gives s = 0.697 ∈ (0, 3/4) (case ii; b < 0 ⇒ both roots positive); b = 7 gives s = −0.459, |s| < 3/5 (case i); all larger |b| are smaller. ∎

So on the norm-3 family the renewal method has content only at b = 1 (E1) and b = −2. Whether Q_n is bounded at the real points for some θ is open (they may still carry near-merges; no claim).

### 10.2 The two complex points (VERIFIED, e501; exact counts)

e501 generalizes e496 to any b (W in the basis (1, g), hashed mod two primes, cross-checked against the exact int64 path: equal in every run). Controls: b = 1 reproduces e496 (window (17, 14): pointwise renewal threshold 0.562259; e496's interval certificate is [½, 0.5621]); wrong variant (base 2): no merges at b = 1 or −2; the mirror c_{L,E} = c_{E+1,L−1} (Theorem 9.2) has 0 mismatches at every b tested.

| b | point | shortest merge L | pointwise renewal threshold, windows (8,6) / (12,10) / (15,12) / (17,14) |
|---|---|---|---|
| 1 | E1 | 3 | 0.55269 / — / — / 0.56225 |
| −2 | root of x² − 2x + 3 | 4 | 0.51017 / 0.51307 / 0.51396 / (memory cap) |
| 7, −5, 10, −8, 13, −11 | real | none (Cor 10.2; e501 agrees: f = 0 for L ≥ 2 in window (8,6)) | — |

- First merge family at b = −2 (exact, sympy): (1 + j, 3, 1, c + 1) | (3 + j, 2, 1, c), with difference x^c (x − 1)(x² − 2x + 3)(x² + 3x + 3). (Compare E1's (1 + j, 2, c + 1) | (3 + j, 1, c) with x^c (x − 1)(x² + x + 3).) It gives f_{4,E} = 2, 4, 6, 8, … as E1's family gives f_{3,E}.
- Values are truncated pointwise bisection points (S > 1 there, exact Fractions), not interval certificates. **CORRECTION:** the first table rounded them up (0.5527, 0.5102, 0.5131, 0.5140, 0.5623). The mirror control has content only at b = 1, −2 (it is trivial when c is diagonal).
- So θ_c(g_{−2}) ≥ 0.51396 pointwise (S > 1; an interval certificate as in e496 is routine but not run. **CORRECTION / update 2027-01-02 (d):** now run: `CERT=1 python e501_norm3_family.py 15 12 -2`, f ≥ 0 asserted, S > 1 on [½, 0.51395] in 141 exact-rational intervals, min margin 1.45e−5. So Q_n(g_{−2}) → ∞ on (½, 0.51395]: computer-assisted, exact rationals, fresh review HOLDS WITH CAVEATS (independent brute-force recount in ℚ(g) of every c_{L,E}, f_{L,E} on windows (8,6), (11,9), (15,5): 0 mismatches; direct Q_n ≥ z_n at n ≤ 12; wrong variants fail). Not LEAN at that range: BetRenewE1 hard-codes x² + x + 3, a port is mechanical. **Update (same day): LEAN on (½, 0.5119]**, `BetRenewM2Inf.M2_exceptional_renew`, via the relation-parametrized chain BetRenewQuad / BetRenewQuadInf (window (10, 8)); statement audit HOLDS. Note: Props 3.1–3.2 hold verbatim for any 3-adic unit g that is a root of the polynomial used to detect merges (the reviewer's generic form); irreducibility matters only for completeness of the merge list. Growth near the endpoint is extremely slow: z_n still decreases at n = 12 for θ = 0.5139.), up from the order-4 value 0.5017. INFERENCE: θ_c depends on b through the shortest merge (L = 3 vs 4), as the span heuristic of the course would predict; two data points only.

### 10.3 Sharpness test (VERIFIED, e502)

All 8533 equal-(L, T) pairs with T ≤ 9, D = W_u − W_v factored over ℤ: 448 distinct irreducible factors have a Hensel root ≡ 2 mod 3. The smallest conjugate modulus among them is 0.770 (x⁶ + x⁵ + x⁴ + 4x³ + 3x² + 12x + 9, from (5,2,1,1) | (1,3,2,3)); the smallest positive real conjugate is 0.854. Both above the lemma's 3/5 and 3/4, so the lemma is not contradicted. Control x² + x + 3 present. At T ≤ 11 the floors drop to 0.7508 (min modulus) and 0.812 (min positive real): still above 3/5 and 3/4, but drifting down slowly.
**CORRECTION (review):** the floors are truncation artefacts and "probably not sharp" was half wrong.
- **Bound (ii) is sharp.** The family (N, 1^{L−2}, 2) | (1^{L−2}, N+1, 1) has positive real conjugates decreasing to 3/4, on Hensel-admissible factors. Exact: u = (23, 1⁸, 2), v = (1⁸, 24, 1) gives an irreducible degree-30 factor with a Hensel root ≡ 2 mod 3 that changes sign on [3/4, 0.7503] (reviewer; re-checked by me with sympy).
- **Bound (i) cannot exceed 3/4.** The family (3, 2^m, 1, 1) | (1, 1, 2^m, 3) has negative real conjugates tending to −3/4 (infinite-word limit −3s(s − 1)(4s + 3)). Exact: m = 5 gives a degree-12 Hensel-admissible factor that changes sign on [−0.7501, −3/4] (re-checked).
- e502's Hensel filter tests less than the lemma states (the lemma is about all roots).

**CONJ 10.3 (sharp no-merge radius).** |s| < 3/4 alone excludes exact merges at g; 3/4 would then be sharp on both sides of the real line. Known: 3/5 in general (Lemma 10.1(i)), 3/4 on the positive axis (10.1(ii)).

### 10.4 The real axis: radius exactly 3/4 (PROVED, paper, 2027-01-02)

**Proposition 10.4.** If g ≠ 0 has a real conjugate s with |s| ≤ 3/4, then no two distinct words with equal length and total merge exactly at g. The constant is sharp on both sides: roots of the difference polynomials accumulate at ±3/4 from outside (§10.3 families).

*Proof.* As in Lemma 10.1, strip common last letters and assume a_L < b_L; divide by 3^{L−2} s^{a_L}. The v side is s^d(1 + G_v) with d = b_L − a_L ≥ 1, so a merge means
  1 + G_u = s^d (1 + G_v),  G = Σ_{k≥1} 3^{−k} s^{r_k}, r strictly increasing, r_k ≥ k (finite sums).
Range of 1 + G for real s ∈ (−1, 1). A term is negative iff s < 0 and r_k is odd. The j-th negative term (in order) has index ≥ j and a distinct odd exponent ≥ 2j − 1, so its size is ≤ 3^{−j}|s|^{2j−1}; likewise the j-th positive term is ≤ 3^{−j}|s|^{2j} when s < 0 (exponents distinct, even, ≥ 2j) and ≤ 3^{−j}s^j when s > 0. Hence
  s < 0: 1 + s/(3 − s²) < 1 + G < 3/(3 − s²);  s > 0: 1 ≤ 1 + G < 3/(3 − s),
and 1 + G > 0 in both cases.
- s > 0: need 1 < s^d·3/(3 − s) ≤ 3s/(3 − s), i.e. s > 3/4. (This is 10.1(ii).)
- s < 0, d odd: the right side is negative, the left side positive. Impossible.
- s < 0, d even: s^d ≤ s², so need 1 + s/(3 − s²) < s²·3/(3 − s²), i.e. 3 − s² + s < 3s², i.e. (4s + 3)(s − 1) > 0, i.e. s < −3/4. ∎
(Strict inequalities hold because the sums are finite. Brute-force check of the two extremes over all r-sets with ≤ 7 terms, exponents ≤ 14, at s = −0.3, −0.6, −0.74, −0.75, −0.76: matches the closed forms; min − s²·max changes sign exactly at −3/4.)

Fresh review 2027-01-02: **HOLDS** (wording fixes folded in: |s| ≤ 3/4 is covered, the s > 0 case is strict, "sharp" made precise). Independent evidence from the reviewer: all 8,476,229 equal-(L, T) pairs at T = 15 (a₁ ≠ b₁, a_L ≠ b_L; all roots by companion eigenvalues) have no root of modulus ≤ 3/4; the smallest modulus is always the negative-family root, 0.751014, 0.750142, 0.750035, 0.750026 at T = 10, 13, 14, 15, and no non-real root comes closer. The same parity argument excludes twisted coincidences (unequal totals, d = T − T′) for real |s| < 3/4 (DRAFT; numerically min root modulus 0.750189 over 227,239 twisted pairs, T ≤ 11). The proof does not use equal numbers of terms beyond the reduction.

(Written before §10.5–10.6:) CONJ 10.3 then stood open for non-real s with 3/5 ≤ |s| < 3/4. There the disk bound 1 ± ρ (ρ = |s|/(3 − |s|)) is not sharp, and a convex-hull separation of Ω(s) = {1 + G} from s^d Ω(s) looks like the natural computer-assisted route.

### 10.5 Complex conjugates up to |s| ≤ 0.7499 (computer-assisted, floats; e503; review HOLDS WITH CAVEATS)

Reduction as in 10.4: a merge means 1 + G_u = s^d(1 + G_v), d ≥ 1, G ∈ Ω₀(s) = {Σ_{k≥1} 3^{−k}s^{r_k}: r strictly increasing, r_k ≥ k}, |G| ≤ ρ = |s|/(3 − |s|).
- d ≥ 3: impossible for |s| ≤ 3/4, since (1 − ρ) > |s|³(1 + ρ) there (at 3/4: 2/3 > 0.5625).
- d = 1, 2: either the disks D(1, ρ) and D(s^d, |s|^d ρ) are disjoint, or a direction w separates: max_{Ω} Re(w z) < min_{s^dΩ} Re(w z). The support functions are computed exactly by a DP over (k, r_k) with k ≤ 40, r ≤ 80 (stopping allowed), plus explicit tail bounds (terms with k > 40: Σ(|s|/3)^k; terms with r > 80: |s|^{81}/2).
- Cells: polar cells in |s| ∈ [0.6, 0.7499], 0 ≤ arg s ≤ π (conjugation symmetry), refined adaptively. A cell counts as covered if the margin at its centre exceeds δ·P(R), where δ is the cell's half-diagonal and P(R) = max_d [S + dR^{d−1}(1 + ρ) + R^d S], with S = Σ_k 3^{−k} max_{r≥k} rR^{r−1}, is a Lipschitz bound for both certificates (|s^r − c^r| ≤ rδR^{r−1}).
- Result: [0.6, 0.745] 1876 cells, [0.745, 0.749] 3196, [0.749, 0.7499] 16516; **0 uncovered**. Worst slack 3.3e−7, always next to the positive real axis (where the true margin (3 − 4|s|)/(3 − |s|) tends to 0). **CORRECTION (review 2027-01-02):** the worst slack sits next to the *negative* axis, at the d = 2 corner −3/4: the referee's independent rerun found 2.95e−7 at |s| = 0.74986, arg s = 3.1413. Cell counts depend on the grid (NR, NT), which I did not record; the referee's reruns (0 uncovered everywhere): [0.6, 0.745] at NR NT = 30 60: 1876 cells; [0.745, 0.749] at 40 60: 5936 cells, slack 7.6e−6; [0.749, 0.7499] split into θ ∈ [0, 0.2] (10 20: 1020 cells, slack 2.0e−6), [0.2, 2.94] (4 30: 160 cells), [2.94, π] (10 20: 484 cells, slack 2.95e−7). Wrong variant: [0.7499, 0.7502] leaves uncovered cells at 0.75005 near θ = 0 and π.
- Controls: on the real axis the DP margins equal the closed forms of Prop 10.4 (0.08696 at s = 0.7 for d = 1; 0.02838 at s = −0.74 for d = 2). Just past ±3/4 they drop to 0 (−7e−11 at 0.751, d = 1; −7e−11 at −0.751, d = 2), as the §10.3 families require. A first version took the disk margin whenever it was positive; cells on the disk boundary then failed (margin → 0) although the DP margin there is ≈ 0.27. The fix takes the larger of the two valid margins.
- Caveats: float64 throughout (no directed rounding; slack ≥ 3.3e−7 against rounding errors near 1e−13, so INFERENCE that interval arithmetic would pass); the tail term is evaluated at the cell centre's modulus rather than the outer radius (difference < 1e−12). **CORRECTION (review):** this is not a gap: the certificate needs sup over Ω(c), which carries tail(|c|), and the perturbation term covers the rest. Two fixes: (i) the k > 40 part of S used (R/3)^{40}·10, the true constant is about 25 (error ~1e−23; fixed in e503); (ii) the Lipschitz constant of the *disk* margin, dR^{d−1} + ρ′(R)(1 + R^d) + ρ dR^{d−1}, is ≤ P(R) because S ≥ 3/(3 − R)² = ρ′(R) (the referee checked this on [0.6, 0.75], d = 1, 2). Independent checks by the referee: brute force over subsets of {1..14} never beats the DP (60 cases); a forward DP with K = 70, R = 160 agrees to 7e−18; root search over ~2M polynomials (1 + G_u) − s^d(1 + G_v), G ⊂ {1..10}: smallest nonzero root modulus 0.750000, real; smallest non-real root 0.896 (so non-real roots stay far from 3/4; only the real axis approaches it).

**Status of CONJ 10.3:** PROVED on the real axis (Prop 10.4); computer-assisted for every conjugate with |s| ≤ 0.7499 (Lemma 10.1 below 3/5, e503 above). Open only for non-real s with 0.7499 < |s| < 3/4, where a finite cover cannot reach the corner s → 3/4; closing it needs an analytic argument near s = 3/4 (e.g. perturbing Prop 10.4's d = 1 positive-axis bound to a small sector).

### 10.6 The two corners, and the full radius 3/4 (2027-01-02; review HOLDS WITH CAVEATS)

**Lemma 10.6 (corners, PROVED, paper + a finite numerical inequality check).** Let 0 < R = |s| ≤ 3/4.
(A) If s = Re^{iθ} with 0 < |θ| ≤ π/34, no merge.
(B) If s = −Re^{iψ} with 0 < |ψ| ≤ π/30, no merge.
*Proof.* Same reduction 1 + G_u = s^d(1 + G_v); d ≥ 3 is excluded as in §10.5 (this needs only R ≤ 3/4). Let r* be the least integer with r*·(angle) > π/2, i.e. r* = ⌊π/(2|θ|)⌋ + 1 in (A) (r* ≥ 18) and likewise with ψ in (B) (r* ≥ 16).
(A), d = 1. A term 3^{−k}Re(s^{r_k}) = 3^{−k}R^{r_k}cos(r_kθ) can be negative only if r_k ≥ r*; these have distinct exponents ≥ r*, so Re(1 + G_u) ≥ 1 − R^{r*}/2. And Re(s(1 + G_v)) ≤ R cos θ + Σ_k 3^{−k}R^{k+1} = R cos θ + R²/(3 − R). Since R + R²/(3 − R) = 3R/(3 − R) ≤ 1 for R ≤ 3/4, the gap is ≥ R[(1 − cos θ) − R^{r*−1}/2] ≥ R[(1 − cos θ) − (3/4)^{r*−1}/2] > 0.
(A), d = 2. Re(s²(1 + G_v)) ≤ R²(1 + ρ) = 3R²/(3 − R) ≤ 3/4 < 1 − (3/4)^{18}/2 ≤ Re(1 + G_u).
(B), d = 1. |1 − s| ≥ 1 + R cos ψ > 1.7 > ρ(1 + R) (disks). **CORRECTION (review):** "> 1.7" is false for R below about 0.704; read |1 − s| ≥ 1 > 7/12 ≥ ρ(1 + R), valid for every R ≤ 3/4.
(B), d = 2. Here Re(3^{−k}s^r) = 3^{−k}R^r(−1)^r cos(rψ). Negative contributions to Re(1 + G_u): odd r (at most Σ_j 3^{−j}R^{2j−1} = R/(3 − R²), as in Prop 10.4) and even r ≥ r* (at most R^{r*}/2). Positive contributions to Re(s²(1 + G_v)) beyond R²cos 2ψ: even r (at most R⁴/(3 − R²)) and odd r with r + 2 ≥ r* (at most R^{r*}/2). So the gap is ≥ g(R) + R²(1 − cos 2ψ) − R^{r*}, with g(R) = (3 − 4R)(1 + R)/(3 − R²) ≥ 0, and it is > 0 once (1 − cos 2ψ) > R^{r*−2}, which holds if (1 − cos 2ψ) > (3/4)^{r*−2}.
Finite check. On each interval where r* is constant, the angle is > π/(2r*), so it suffices that 1 − cos(π/(2r*)) > (3/4)^{r*−1}/2 for every r* ≥ 18 (A) and 1 − cos(π/r*) > (3/4)^{r*−2} for every r* ≥ 16 (B). Checked numerically for r* ≤ 5000; beyond that the left sides are ≥ π²/(10 r*²) and the right sides are < 10^{−600}. **CORRECTION (review):** this alone does not cover r* beyond ~10^{300}; add that r²(3/4)^r is decreasing for r ≥ 7, so LHS·r*² ≥ π²/10 beats RHS·r*² for every r* > 5000. (Referee's mpmath check, 60 digits, r* ≤ 20000: tightest at r* = 18 for (A), ratio 1.0125, fails at 17; tightest at r* = 16 for (B), ratio 1.078, fails at 15: π/34 and π/30 are exactly this method's limits.) ∎

**Theorem 10.7 (no-merge radius 3/4; computer-assisted).** If g ≠ 0 is algebraic and has a conjugate s with |s| < 3/4, then no two distinct words with equal length and equal total merge exactly at g. The radius is sharp (the §10.3 families have conjugates → +3/4 and → −3/4).
*Proof.* |s| < 3/5: Lemma 10.1. 3/5 ≤ |s| ≤ 0.7499: e503 cover (§10.5). 0.7499 ≤ |s| < 3/4: Lemma 10.6 for |arg s| ≤ π/34 or |arg s − π| ≤ π/30 (and the real axis by Prop 10.4); the remaining angles 0.0923 ≤ arg s ≤ 3.0369 (symmetric under conjugation) by an e503 cover of |s| ∈ [0.7499, 0.75] (800 cells, 0 uncovered, worst slack 0.032). ∎
Label: computer-assisted (float64 with explicit Lipschitz and tail budgets; no directed rounding), so CONJ 10.3 → **Theorem 10.7 (computer-assisted, floats)**; not LEAN. **Update 2027-01-02: both reviews (§10.5, §10.6) HOLD WITH CAVEATS** (folded in above); the referee reran the final band (800 cells, 0 uncovered, slack 3.17e−2), checked the seams overlap (π/34 = 0.092400 > 0.0923, π − π/30 = 3.036873 < 3.0369), and ran an independent DP and a near-merge search (no near-merge in the corners at |s| = 0.75: nearest pairs ≥ 1.3e−2 apart, while just past ±3/4 the search finds pairs within 1e−7). Remaining caveat: float64 without directed rounding.

## 5. Status

| statement | label |
|---|---|
| §1 arithmetic; Lemmas 2.1–2.4; Props 3.1–3.2 (corrected forms) | PROVED (paper), elementary; fresh review 2027-01-01 HOLDS WITH CAVEATS (folded in) |
| Lemmas 2.1–2.2, Props 3.1–3.2 | restatements (outline Lemma G(i), the e290 block bound, textbook renewal); new and elementary: the S-integer packaging of Lemmas 2.3–2.4 |
| renewal certificate ≥ block certificate | PROVED (reviewer) |
| "0.546 is a truncation artefact"; CONJ E1-a | INFERENCE / CONJ |
| ∞-neutrality at θ = ½ as an explanation | WITHDRAWN (§6.3: thresholds E a = 2 and 3Σp² = 1 differ for general letter laws) |
| §6.1 base β, sharpened Lemma 2.3 (tight); §6.2 inequality and its tightness on S-units; Theorem 6.3 (with T-indexing) | PROVED (paper); fresh review 2027-01-01 HOLDS WITH CAVEATS (folded in). 6.3(i)–(ii) restate standard perpetuity results; 6.2 restates the norm bound in O_K |
| 'Garsia is empty at E1' | INFERENCE |
| CNS property of (β, {0,1,2}) | SOURCED from memory (Kátai–Kovács), not re-verified |
| two-place IFS reading; CONJ E1-b; tiling route | INFERENCE / CONJ / SPECULATION |
| §7.1 toy supercritical; Lemma 7.1, Cor 7.2; §7.3 identities (L, ℓ = 2L/log 4); Borel–Cantelli run bound | PROVED (paper), elementary; review pending |
| §7.3 verdict: E1-b = pointwise LE at E1, phases of ℓ(E1); normality-type hardness | **FAILS** (fresh review): pointwise LE is false at E1, the statement is type-mismatched, and the linearization is wrong. What survives: E1-b is LE/E′-type for the open part; the archimedean lattice-smoothing route (§6.4) is open |
| §7.1, Lemma 7.1, Cor 7.2, §7.3 identities | PROVED, elementary restatements (reviewer exact checks) |
| §8: Prop 8.1 (archimedean Plancherel), §8.2 scale coincidence, Lemma 8.2 (height ⇒ level), ratio identity | PROVED (paper); review pending. Prop 8.1 is a reformulation |
| §9.1 Q_n(E1) → ∞ on [½, 0.5621] (e496) | PROVED (computer-assisted, exact), fresh audit HOLDS; not LEAN. **Update 2027-01-02:** improved to (½, 0.56294] by the irreducible-pair certificate X + Y + B₀^W > 1 (drafts_mirror_renewal.md, e537; review HOLDS WITH CAVEATS) |
| §9.2 path-sum form (exact factor (g−1)g^{T−1}/2); §9.3 formal self-duality c_{L,E}(g) = c_{E+1,L−1}(3/g), symmetric at 3-reciprocal g (E1) | PROVED (paper), fresh review HOLDS WITH CAVEATS (folded in); symmetric form false at −1 and at the cubic roots; novelty claim withdrawn |
| §8.4 failure of the Cantor-type (indeed any Pisot-type) non-decay construction; Question R | INFERENCE / open; R has no established link to Q_n (review) |
| §10 Lemma 10.1 (with g ≠ 0), Cor 10.2 (no exact merges at real norm-3 points) | PROVED (paper), elementary; fresh review 2027-01-02 HOLDS WITH CAVEATS (folded in); (ii) sharp; CONJ 10.3 |
| §10.2 b = −2 pointwise renewal threshold ≥ 0.51396 | VERIFIED (e501) |
| §10.2 b = −2: Q_n → ∞ on (½, 0.51395] | PROVED (computer-assisted, exact rationals, e501 CERT; review HOLDS WITH CAVEATS); LEAN on (½, 0.5119] (BetRenewM2Inf, audit HOLDS) | **Update 2027-01-02:** (½, 0.51458] via the irreducible-pair certificate (drafts_mirror_renewal.md).
| §10.4 Prop 10.4: real conjugate with |s| ≤ 3/4 ⇒ no merges (sharp) | PROVED (paper); fresh review HOLDS |
| §10.5 no merges for any conjugate with |s| ≤ 0.7499 | computer-assisted (floats, e503); review HOLDS WITH CAVEATS (floats; interval arithmetic would pass: INFERENCE) |
| §10.6 Lemma 10.6 (corners); Theorem 10.7 (radius 3/4, sharp) | PROVED (paper) + computer-assisted (floats); reviews HOLD WITH CAVEATS (2027-01-02). **Upgraded (same day): rigorous computer-assisted** via e535 (proven float64 error budget + exact-rational tests; paper/drafts_e503_rigorous.md; review HOLDS WITH CAVEATS, fixes folded in and covers rerun) |
| §8 reviewed 2027-01-01 | 8.1, the scale facts, Lemma 8.2 and the ratio identity HOLD (exact checks); the §8.2 'blindness' reading and the §8.3 'vanishing fraction' reading are INFERENCE; the R framing FAILS |
