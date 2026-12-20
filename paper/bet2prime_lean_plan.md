# Lean plan for Theorem A (Bet 2′, orders (8) item 2, 2026-12-19)

Status (2026-12-19, orders (9) item 5): **A2–A5 are LEAN** in `experiments/lean/BetT1.lean`.

Status (2026-12-20, orders (13) item 1: Theorem A is Workstream 0's top item): **A0 + A1 are LEAN** in `BetDefs.lean`.
- Theorems: `syrg` (Tao's law with multiplier g), `syrg_two` (= E-chain `syr` at g = 2), `branch_sum_g`, `Q_expansion_g` (Q_{n+1}(g) = 3ΣP²·Q_n(g) + X_n(g)), `Xg_nonneg`, `syrg_mass`.
- Standard axioms; leanchecker passed; peak 3.4 GB.
- Audit: e240 Fractions, law = direct word sum for g ∈ {2, 5, 8, 11, 4, 7} and n ≤ 3 (BAD = 0); X ≥ 0. Wrong variants fail: g = 3 loses mass; a wrong validity filter changes the law. Lean non-vacuity: g = 3 with P 0 = 0 gives a zero level-1 law.
- Next: A0′, the word-sum form syrg g n x = Σ_w P(w)·[Y_w(g) ≡ x] (port of ETao.syr_eq_lawK). Then X_n as a pair sum, then the g-average.

Status (2026-12-20, item 1 continued): **A0′ LEAN** in `BetWords.lean` (`syrg_eq_lawKg`: for x < 3^n, syrg g K P n x is the word sum Σ_w P(w)·[serg g n w = x], where serg = Σ 3^i (g⁻¹)^{a_0+…+a_i} in ZMod 3^n and g is coprime to 3). Standard axioms; leanchecker passed. A fresh-agent statement audit of BetDefs/BetWords is pending.

**A6 derived on paper; VERIFIED (e241).** In h = g⁻¹ coordinates, h ≡ −1 (mod 3), Y_w = Σ 3^i h^{A_i}:
- Setup: first letters a ≠ b with a ≡ b (mod 2) and 3 ∣ d = a − b, so 6 ∣ d. Second letters u₁, v₁.
- **Z2:** if u₁ ≢ v₁ (mod 2), then D(h) ≢ 0 (mod 9) for every h. e241: 539 pairs, BAD = 0.
- Otherwise U(h, h′) = (D(h) − D(h′))/(h − h′) ≡ 3σ (mod 9), with σ ≡ (−1)^{a−1}[d/3 + (−1)^{u₁}(u₁ − v₁)] (mod 3). σ does not depend on h.
- **T2:** if σ ≢ 0, then v₃(U) = 1 exactly and D has ≤ 3 roots mod 3^k. e241: 362 pairs; v(U) = 1 had BAD = 0 and root count ≤ 3 had BAD = 0.
- **T3:** if σ ≡ 0, the pair is charged. Check: 9·w(T3) = 0.010084 at θ = ½ and 0.028342 at θ = 0.6, which matches f₂ from e222/e224 to every printed digit.
- Wrong variants, tested pair by pair (the global weight is a↔b symmetric, so the −d/3 sign error leaves it unchanged): correct σ gives 0/520 mismatches in the T2 classification; W1 (−d/3) gives 230/520; W2 (drop (−1)^{u₁}) gives 117/520.
- Lean plan for A6: a generic lemma "U ≡ 3·unit (mod 9) ⇒ any two roots agree mod 3^{k−1} ⇒ ≤ 3 roots", the analogue of `BetT1.root_unique_of_factor`; then the mod-9 expansion of S_A in h-coordinates.

Status (2026-12-20): **θ = 63/125 = 0.504 LEAN** (`BetA10c`), 2.7·10⁻⁵ above θ\* = 0.503973.
- `thmA_of_num` (generic): a certificate 3σ + 9σ(H₋ + H₊) ≤ 1 − 9/C with C ≥ 27 gives avgQ ≤ C for every K.
- `thmA_of_num_inf` and `ae_of_num`: the same conclusion for the untruncated law and for the finite a.e. form.
- `rho_num_504` (norm_num, C = 150000), giving `thmA_504`, `thmA_504_inf` and `ae_504`.
- e251:
  - ρ_b(0.504) = 0.99993214. The truncated ρ_K approaches it from below (0.99993208 at K = 24); BAD 0.
  - W1 (θ = 0.5039): ρ_b = 1.000185 > 1, so no certificate exists for any C.
  - W2 (C = 100000) fails, as it should.
- Standard axioms; leanchecker passed (BetA10c).
- Fresh-agent statement audit: **FAITHFUL**. The certificate is not vacuous: it fails for θ ≤ θ\* and holds exactly on (θ\*, 1). The smallest admissible C at 0.504 is about 132635. θ\* is this method's threshold, not a limit of Theorem A itself.

Status (2026-12-20): **A10′ LEAN: Theorem A at θ = 101/200 = 0.505, within 0.0011 of θ\*** (`BetA10b`, `BetA10bInf`).
- `T3b_imp`: T3b(a,u,b,v) ⇒ a ≡ b (6) and clsN(t mod 3, u mod 6, v mod 6), where a − b = 6t and the condition is u ≡ v (2), u − v ≡ (−1)^u t (3).
  - Proved by omega after case-splitting the parities.
  - e249 also checks the converse for a ≠ b: 0 failures over a, b < 40 and u, v < 30. So the residue form is exact.
- `class_le`: the class sums mod 6 are ≤ G_α = P(rep α)/(1−θ⁶).
- `C_le`: the second-letter sum is ≤ Cinf(r), a sum of 36 products of G's.
- `per3_le`: a period-3 geometric bound.
- `row_gt`, `row_lt`: pairs at distance 6(k+1) carry the weight Cinf(±(k+1) mod 3).
- `w3_le` with `pairs_le'`: w₃ ≤ ΣP²·(H₋ + H₊).
- `rho_num` (norm_num): 3σ + 9σ(H₋ + H₊) ≤ 1 − 9/3500 at θ = 101/200, where σ = (1−θ)/(1+θ).
- **`thmA_101_200`**: avgQ ≤ 3500 for every K and n ≥ 1. **`thmA_101_200_inf`**: the same bound for the untruncated law.
- `ae_general` (any θ, B), and **`ae_101_200`**: #{g mod 3^N : max_{n≤N} Q_n > T} ≤ 3500·3^(N−1)/T.
- Standard axioms; leanchecker passed (BetA10b, BetA10bInf). Fresh-agent statement audit: FAITHFUL (proved at the point θ = 0.505 only; the bound being exact is numerical).
- e249:
  - T3b_imp BAD 0; converse BAD 0; C_le BAD 0; w₃ bound BAD 0.
  - The ratio of the truncated w₃ to the Lean bound is 0.717, 0.995, 0.9998 and 1.0000 at K = 8, 14, 20, 26. So the bound is the exact infinite w₃.
  - ρ bound = 0.997406.
  - W1 (θ = ½) gives 1.010084 ≥ 1, as it must.
  - W3 (drop the parity condition) makes the converse fail 34,200 times.
  - A planned W2 (swap Cinf(1) and Cinf(2)) turned out to be vacuous: Cinf(1) = Cinf(2) exactly, so H₋ = H₊.
- Soundness note: thmA_101_200 does not depend on Cinf being exact. The chain w₃ ≤ ΣP²(H₋ + H₊) is proved for whatever Cinf is, and exactness only affects how far down in θ the bound reaches.

Status (2026-12-20): **gap (b) closed, and the a.e. step in finite cylinder form, LEAN at θ = 3/5** (`BetKinf`, `BetAE`).
- `BetKinf`: definitions and results for the untruncated law.
  - `lawInf g P n x = ∑' w : Fin n → ℕ, (∏ P(w i))·[serg = x]` is the law with infinitely many letters.
  - `syrg_eq_box`: the K-truncated law is the partial sum over the box [0,K)^n.
  - `summable_term`: the series is summable when ΣP ≤ 1.
  - `tendsto_syrg`, `tendsto_Qgm`, `tendsto_avgQ`: truncations converge.
  - **`thmA_three_fifths_inf`**: avgQinf(Pgeo 3/5) n ≤ 310 for all n ≥ 1.
  - `lawInf_mass`: total mass 1, so the limit law is not degenerate.
- `BetAE` (the a.e. step, separate file, as orders (13) require):
  - `marg`: the fibre sums of the level-(n+1) law give (ΣP)·(the level-n law).
  - `fib_card`: the fibres of ZMod 3^(n+1) → ZMod 3^n have at most 3 elements.
  - `Qgm_step`: (ΣP)²Q_n ≤ Q_{n+1}.
  - `QgInf_mono`: Q_n(g) is monotone in n for the infinite geometric law.
  - `QgInf_mod`: Q_n(g) depends only on g mod 3^n.
  - **`ae_finite`**: #{g < 3^N, g ≡ 2 (3) : ∃ n ∈ [1,N], Q_n(g) > T} ≤ 310·3^(N−1)/T.
- Standard axioms for all of the above; leanchecker passed (BetKinf, BetAE). Fresh-agent statement audit: FAITHFUL (claims 1–4).
- Audits, exact Fractions:
  - e247 computes the infinite law independently by folding letters mod ord(g⁻¹). Mass BAD 0; monotone truncations BAD 0; avgQinf = 1.594, 2.083, 2.466 for n = 1, 2, 3. W1 (wrong fold period) differs 12/12.
  - e248: marg and Qgm_step BAD 0/192; QgInf_mono and QgInf_mod BAD 0; ae_finite BAD 0. W1 (no m² factor) is violated 48/192; W2 (Q_{n+1} ≥ 3Q_n) is violated 12 times.
- Still on paper only: N → ∞ and T → ∞ (giving sup_n Q_n(g) < ∞ for Haar-a.e. g), and sup Q_n < ∞ ⇒ L² density.

Status (2026-12-20): **A10 LEAN: an unconditional instance at θ = 3/5** (`BetA10`).
- `BetA10.thmA_three_fifths (K n) (hn : 1 ≤ n) : avgQ (Pgeo (3/5)) K n ≤ 310`.
  Here `Pgeo θ a = (1−θ)θ^(a−1)` for a ≥ 1 and `Pgeo θ 0 = 0`. The bound holds for every truncation K, and 310 does not depend on K.
- Chain of lemmas:
  - `mass_le` (ΣP ≤ 1);
  - `S2_le` (ΣP² ≤ (1−θ)/(1+θ));
  - `w3_le_pairs` (T3b forces 2 ∣ a−b and 3 ∣ a−b, so w₃ ≤ Σ_{a≠b, a≡b (6)} P_aP_b);
  - `pairs_le` (≤ 2r·ΣP², r = θ⁶/(1−θ⁶), via the geometric tail along a + 6ℕ);
  - `QH_le`/`S_le` (x₁ ≤ 9, x₂ ≤ 27).
  At θ = 3/5 this gives ρ ≤ (1/4)(3 + 18·729/14896) = 0.9702 < 1, hence 9/(1−ρ) ≤ 302.3.
- Standard axioms; leanchecker passed. Peak memory 3.65 GB.
- e246, exact Fractions, K = 1..15: BAD 0. At K = 15 the true ρ is 0.778. avgQ caps hold for K ≤ 4, n ≤ 3.
  - W1 (pairs mod 12 in place of mod 6) is violated 8/15.
  - W2: the crude bound fails at θ = 0.55, 0.8 and 0.5, as it should. It is < 1 exactly for θ ∈ [0.567, 0.764].
- **Honest scope.** The crude pair bound loses the true w₃ by a factor of about 8. It cannot reach θ ∈ (0.504, 0.567).
- Fresh-agent statement audit (BetBridge, BetThmAg, BetA10): **FAITHFUL** on all four claims (Qgm, avgQ, thmA_g, thmA_three_fifths). Nothing vacuous: avgQ at K = 12 rises 1.58 → 3.05 over n = 1..6, so 310 is a real constraint, since the trivial bound 3^n passes it at n = 6. Caveats now in the README: minus half only, finite average only, no renormalisation, loose constant.
- **Gap (b) at θ = 3/5.** It now reduces to a monotone limit: μ_n grows with K pointwise, all terms are ≥ 0, and the bound does not depend on K. This step is not yet in Lean.

Status (2026-12-20): **gap (a) closed: Theorem A (finite averaged form) LEAN for the g-law** (`BetBridge`, `BetThmAg`).
- `BetBridge.sq_sum_law`: Σ_x(law)² = pair sum.
- `BetBridge.Qgm_eq_QH`: Qgm g = QH h whenever h·g ≡ 1 (mod 3^n).
- `BetBridge.inv_props`: inversion is an involution on the residues ≡ 2 (mod 3).
- `BetBridge.sum_Qgm_eq`: Σ_{g≡2} Qgm g = S n.
- `BetThmAg.thmA_g`: avg_g Q_n(g) ≤ max(avg Q₁, avg Q₂, 9/(1−ρ)) when ρ < 1.
- Standard axioms; leanchecker passed (BetBridge, BetThmAg). One run hit a transient toolchain olean read failure; it passed on retry.
- e245: averaged and pointwise bridge, 30 cases, BAD 0. Wrong variant (plus half) differs 21/30.
- Peak memory 3.59 GB.
- Remaining: (b) K → ∞, (c) A10 (ρ < 1 at a concrete rational θ, by norm_num), and the a.e. step (parked).

Status (2026-12-20): **Theorem A, finite averaged form, LEAN in h-coordinates** (`BetCS`, `BetAvg2`, `BetThmA`).
- `BetThmA.S_rec`: for P ≥ 0 with Σ_{a<K} P_a ≤ 1 and n ≥ 1,
  S(n+2) ≤ 9ΣP²·S(n+1) + 81w₃·S(n) + 3^{n+3},
  where S(n) = Σ_{x<3^n, x≡2 (3)} QH_n(x).
  Equivalently x_{n+2} ≤ 3ΣP²·x_{n+1} + 9w₃·x_n + 9, with x_n = S(n)/3^{n−1} the minus-half average.
- `BetThmA.thmA_finite`: ρ = 3ΣP² + 9w₃ < 1 ⇒ x_n ≤ max(x₁, x₂, 9/(1−ρ)) for all n ≥ 1.
- Ingredients:
  - `QH_succ` (A1 in h-coordinates);
  - `SH_fibre` (finer-modulus averages);
  - `count_nonT3` (Z, T1, Z2, T2 ⇒ ≤ 3 roots);
  - `T3_block_le` (affine Cauchy–Schwarz);
  - `rec_bounded` (A9).
- Standard axioms. leanchecker: see the LOG entry (each module run separately; running two modules in one process hit the 4 GB cap).
- e244, exact Fractions:
  - S_rec: 24 cases, BAD 0.
  - W1 (drop the constant) is violated 10/24.
  - W2 (no T3 charge, 1 root per pair) is not violated at n ≤ 4, because the constant is loose there. Recorded as a weak wrong variant.
- **The Lean definitions reproduce θ*:** 9w₃(½) = 0.010084, and ρ(θ) = 1 at θ = 0.503973 (letters < 40, float).
- Fresh-agent statement audit: recursion and bound FAITHFUL; T3b ≡ the paper's σ ≡ 0 (28,561 tuples, 0 mismatches). **Narrower than the headline** in three ways:
  - (a) No Lean bridge yet from QH (h-coordinate pair sum) to Qgm (the g-law from syrg/lawKg). Needed: pair sum = 3^nΣlaw², serg = cast of Yh, g↔h reindexing, mod-3^n dependence. The agent checked the equality numerically for n ≤ 3.
  - (b) Finite letter sets only (K-truncation); the step K → ∞ is not formalized.
  - (c) ρ(θ) < 1 at a concrete θ is not in Lean (A10).
- The a.e. step A11 is parked, as planned.
- **Next (in order):** bridge (a) in `BetBridge.lean`; then A10 at θ = 3/5 by norm_num (K-truncated ρ); then K → ∞.

Status (2026-12-20): **A8 part 1 LEAN** in `BetAvg.lean` (h-coordinates).
- Definitions: `QH P K n h` = 3^n Σ_{w,w′} wt·wt′·[3^n ∣ D_{w,w′}(h)], with words `Fin n → Fin K` and `Ew` the partial sums; `XH` is the part with distinct first letters.
- Theorems:
  - `Yh_cons`: Y_{a·w} = h^a + 3h^a·Y_w.
  - `col_diag`: same first letter ⇒ collision at level n+1 ⟺ the tails collide at level n (h ≡ 2 mod 3).
  - `QH_succ`: QH(n+1) = 3ΣP_a²·QH(n) + XH(n), pointwise on the minus half.
- Standard axioms; leanchecker passed. e242: exact Fractions check, 120 cases, BAD = 0. Wrong variant h ≡ 0 (mod 3): the identity fails 28/33.
- BetT2 statement audit (fresh agent): **FAITHFUL**. 0 failures in 1239 Z2, 800 T2-count and 3941 factor checks; Lean σ ≡ −σ_paper.
- Remaining plan:
  - **BetCS**: the T3 pointwise bound, Σ_{τ,τ′} wt·wt′·col_{n+2}(auτ, bvτ′) ≤ QH_n(h)/3^n, via the law μ_n and 2μ(y)μ(φy) ≤ μ(y)² + μ(φy)².
  - **BetAvg2**:
    - QH_n(h) depends only on h mod 3^n;
    - the fibre lemma Σ_{H_M} f = 3^{M−m}Σ_{H_m} f;
    - the averaged XH bound: Z, Z2 → 0; T1, T2 → ≤ 3 roots; T3 → BetCS.
  - **BetThmA**: x_{n+2} ≤ 3ΣP²·x_{n+1} + 9w₃·x_n + 9 ⇒ bounded when 3ΣP² + 9w₃ < 1.

Status (2026-12-20): **A6 LEAN** in `BetT2.lean`.
- Theorems: `pow_mod9`, `Sg_mod9` (S_A ≡ −(−1)^A(A − 3(s+t)N_A) mod 9), `sum3_mod9`, `Z2`, `Uq_mod9_T2` (U ≡ −3σ mod 9 with σ = (−1)^{E0}m + (−1)^{E1}(E1 − F1), where E0 − F0 = 3m), `T2_factor` (D(h) − D(h′) = (h − h′)·3V with 3 ∤ V), `root_close_of_factor`, and `T2_card_le_three` (≤ 3 roots mod 3^{k+1} on the minus half).
- Standard axioms; leanchecker passed; peak 3.6 GB.
- `BetT2Audit.lean` (decide):
  - E = (1,2,3), F = (7,8,9) has exactly 3 roots mod 27, so the bound is sharp.
  - Wrong variant: the T3 pair E = (1,2,3), F = (7,10,11) has σ ≡ 0 and 9 roots mod 27, so the σ hypothesis is needed.
  - Z2 instance.
- e241 cross-check: Lean σ ≡ −σ_paper (mod 3). Fresh-agent statement audit launched.

Statement audit of BetDefs/BetWords (fresh agent, 2026-12-20): **FAITHFUL**, with 0 mismatches in an independent Fractions transcription (g ∈ {2, 5, 4, 7, 1}, n ≤ 3, K ≤ 4). Notes for A8/A9:
- (i) No lemma yet that syrg g depends only on g mod 3^n; A8 needs it.
- (ii) The plan averages over h = g⁻¹, while Lean is in g. A reindexing lemma is needed (it is a bijection on units ≡ 2 mod 3).
- (iii) ΣP = 1 enters only at Theorem A. For a truncated geometric law the mass is 1 − θ^{L−1}, which only lowers Q.
- (iv) Xg includes pairs a ≠ b with g^a ≡ g^b (mod 3^{n+1}), which needs 2·3^n ∣ b − a. These pairs exist only when L − 1 ≥ 2·3^n, so the T1/T2 counts must bound them.

Status (2026-12-20, night N3/N4): **A4 sharpened to = 1 (k ≥ 1), LEAN** in `BetT1Count.lean` (`T1_card_eq_one`). **Torsion lemma core LEAN** in `BetTorsion.lean` (`torsion_collide`: near −1, collision mod 3^n ⟺ parities agree below n).
- Theorems: `pow_sub_pow_eq`, `Sg_mod3`, `D_sub_D`, `Uq_mod3`, `T1_factor`, `T1_root_unique`, `T1_card_le_one`, `Z_parity`.
- Standard axioms only; leanchecker replay passed; peak 3.5 GB.
- Audit so far: e225 exact Python (471 T1 pairs, BAD = 0, every pair has exactly one root; wrong variants W1 and W2 fail), plus kernel `decide` instances in BetT1Audit.lean (d = 4: one root at level 4; wrong variant d = 6: three roots at level 3).
- Fresh-agent statement audit (2026-12-19): **faithful for Theorem A's use**. Its Python check found 0 mismatches between counting g and counting h on 300 pairs. Narrower than the paper in three listed ways:
  - (a) a bound ≤ 1, not = 1: existence of the root is not formalized, so the exact equalities E R^{T1} = 3P(T1⁻) are not covered. Fix: injective ⇒ bijective on the 3^{k−1} classes.
  - (b) the plus half is not covered;
  - (c) only the odd-d case of Z is covered; the 6 ∣ d, u₁ ≢ v₁ case belongs with T2.
  - The g ↔ h = g⁻¹ bijection on residues ≡ 2 (mod 3) is trivial but not in Lean.
  - Next small items: (a) and (b).
- Side fact (e225): T1 also holds on the plus half h ≡ 1, with no parity condition, since U ≡ a − b (mod 3).

## Prior-art grep (standing rule, 2026-12-19)

- **El Jaouhari's repo** (`sources/eljaouhari_audit/repo`, 392 .lean files, `conditioned-residue-laws` skipped). Grepped for transvers*, isometr*, Haar, averag*, ae_, generic, multiplier, θ/theta, geometric/biased weights, and `(g : ZMod|PadicInt)`.
  - **None.** The "isometry" hits are an L¹ lift isometry for Tao's law (Section6/UniformLift).
  - The `(g : …)` hits are test functions, not multipliers.
  - Every law there is Tao's (multiplier 2, θ = ½). Nothing averages over the multiplier, and no other weights appear.
- **Pratiher** (arXiv:1608.03600, per our notes): c_n for Tao's law only. **None.**
- **Literature** (`paper/bet2prime_prior_art.md`): no p-adic transversality or a.e.-parameter result was found.

## Design choices

1. **Finite level throughout.** Y_w(g) mod 3^n depends only on g mod 3^n. So the average E_g Q_n over units g ≡ 2 (mod 3) in ZMod(3^n) is a finite average, the same style as the E-chain.
2. **g-coordinates, no p-adic log.** Put h = g⁻¹ (h ≡ −1 mod 3 on the minus half) and Y_w = Σ_{i<n} 3^i h^{A_i}, where A_i = a + u₁ + … + u_i.
   - The key identity is h^A − h′^A = (h − h′)·S_A(h, h′), with S_A ≡ A(−1)^{A−1} (mod 3).
   - This replaces the exp/log difference quotients (DQ) by polynomial congruences.
   - T1 then needs only mod 3. T2 needs mod 9: the next term of S_A plus the i = 1 term.
3. **Generic weights.** Letters run over 1..L with arbitrary weights P (Σ P = 1, P ≥ 0), as in ETao/EGen.
   - Theorem A then holds for any P with ρ(P) := 3ΣP² + 9w₃(P) < 1, where w₃(P) is the T3 weight.
   - Geometric weights become a corollary with no fold issue, since the letters are genuine.
4. **The measure-theoretic a.e. step is a separate file**, or is parked. The headline Lean target is the finite averaged bound.

## Lemma chain

| # | name (file) | statement (finite) | difficulty |
|---|---|---|---|
| A0 | `Yg`, `lawg`, `Qg` (BetDefs) | Law of Y_w(h) mod 3^n over words in (Fin L)^n with weights ∏P. Q_n(h) = 3^n Σ_x law². | defs; reuse ETao's `ser`/`lawK` with 2⁻¹ replaced by a general unit h |
| A1 | `Qg_step` (BetExp) | Q_{n+1}(h) = 3ΣP²·Q_n(h) + R_{n+1}(h), where R is the sum over first-letter pairs a ≠ b of 3^{n+1}·#collisions·weights | port E4g/EQexp to multiplier h; check whether EQexp used anything specific to 2 |
| A2 | `geom_sub` (BetT1) | h^A − h′^A = (h − h′)·S_A, and S_A ≡ A·(−1)^{A−1} (mod 3) when h ≡ h′ ≡ −1 (mod 3) | easy (Finset geometric sum) |
| A3 | `T1_isometry` (BetT1) | If a ≡ b (mod 2) and 3 ∤ (b − a), then for h ≡ h′ ≡ −1 (mod 3): D(h) − D(h′) = (h − h′)·unit in ZMod(3^n) | medium |
| A4 | `T1_count` (BetT1) | Under A3: #{h ∈ ZMod(3^n), h ≡ 2 (mod 3), D(h) = 0} ≤ 1 | easy from A3 (injectivity) |
| A5 | `Z_parity` (BetT1) | a ≢ b (mod 2) ⇒ D(h) ≢ 0 (mod 3) | easy |
| A6 | `T2_*` (BetT2) | 3 ∣ d with σ ≢ 0 (mod 3): D(h) − D(h′) = 3(h − h′)·unit, so #zeros ≤ 3; Z-type 6 ∣ d with u₁ ≢ v₁ (mod 2) gives no zeros | medium–hard (mod-9 bookkeeping; σ in g-coordinates must be rederived and checked against e220 classes) |
| A7 | `block_CS` (BetCS) | 3^m⟨ν_w, ν_{w′}⟩ ≤ 9·Q_{m−2}(h) for 2-blocks | medium; reuse ball_cauchy_schwarz (E6g) |
| A8 | `avg_recursion` (BetThmA) | x_m ≤ A₂x_{m−1} + 9w₃x_{m−2} + c, where x_m = average of Q_m over h ≡ 2 (mod 3) in ZMod(3^m) | medium. Needs E_{h mod 3^m} Q_{m−1}(h) = x_{m−1}: an average over a finer modulus of a coarser function |
| A9 | `thmA_finite` (BetThmA) | ρ < 1 ⇒ ∀m, x_m ≤ B | easy (two-term linear recurrence) |
| A10 | `thmA_geom` (BetThmA) | geometric weights truncated at L: explicit ρ(θ, L), and the bound for θ ≥ 0.6 by norm_num at fixed rationals | optional; norm_num on rationals |
| A11 | (parked) a.e. step | Haar on Z₃ˣ, Q_n(g) monotone in n, Fatou ⇒ L² density for a.e. g | heavy Mathlib measure theory; separate later decision |

## Audit plan (Standard of truth, per lemma)

- **Exact Python check.** Fractions values of x_m for small L and n, and a brute-force count of T1 zeros (one per pair) and T2 zeros (≤ 3), as in e220/e223.
- **Wrong variants that must fail:**
  - T1 with 3 ∣ d: the count can be 3;
  - CS with factor 3 in place of 9;
  - the recursion without the 9w₃ term at θ = 0.6.
- **Fresh-agent check** that the Lean statement is not weaker than claimed. Points it must check:
  - the averages range over h ≡ 2 (mod 3);
  - Q is the 3^n-normalized collision energy;
  - the weights are arbitrary but sum to 1.

## Risks

- A6 (T2 in g-coordinates) is the only real unknown. It must be rederived on paper first and checked numerically against the e220 type split before any Lean.
- Memory: EQexp peaked at 3.44 GB. Keep the A1 file small and split proofs into separate files, staying under the 4 GB cap.
- A8 (the average over a finer modulus) is the step most likely to need a new counting lemma: the fibres of ZMod(3^m) → ZMod(3^{m−1}) restricted to h ≡ 2 (mod 3).

## Order

Do A0 → A2 → A3 → A4 → A5 first (BetT1). It is a self-contained, Lean-able transversality lemma and the most novel piece. Then A1, A7, A8, A9, then A6. Start with A2/A3 next session.
