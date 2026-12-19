# Bet 2′ prior-art search: a.e.-parameter L² / absolute continuity for p-adic self-similar measures (2026-12-19)

Read-only literature search for Theorem A of `bet2prime_outline.md`: for Haar-a.e. g ≡ 2 (mod 3), μ_{θ,g} has an L² density for θ > θ*₋ ≈ 0.50397.
- μ_{θ,g} is the law of Σ_{i≥0} 3^i g^{−(a_1+…+a_{i+1})} on Z₃.
- The a_i are iid with p_a = (1−θ)θ^{a−1}.
- The IFS is φ_a(y) = g^{−a}(3y+1).

Labels:
- **SOURCED**: page or abstract opened this session, with URL and quote or close paraphrase.
- **SNIPPET**: seen only in a search-engine summary. The page was not opened, so treat it as unverified.
- **from memory, unverified**: not opened this session.

Tools used: a web search engine (standard and extended modes), plus WebFetch of arXiv abstract pages and ar5iv HTML. Full PDFs could not be read: arXiv PDFs came back as binary, so I read abstracts and ar5iv text only. MathSciNet and zbMATH were not searched.

## Verdict (short)

- **No p-adic or non-archimedean analogue was found** of Solomyak 1995, Peres–Solomyak 1996/1998 or Shmerkin–Solomyak 2016. That means none of the following turned up:
  - a.e.-parameter absolute continuity or L² density for a parametrized family of self-similar measures on Z_p, Q_p or F_q((t));
  - a "p-adic transversality" method.
- Nothing in the searches covers the family μ_{θ,g} with g Haar-random in Z₃^×.
- The only density result for this family is at the **single point** g = 2, θ = ½ (Tao's law), by El Jaouhari (item 6). It says f ∈ L^q exactly for q < 2, so **not** L². This is consistent with θ = ½ being the L² threshold (A₂(½) = 1). It is not an a.e.-g statement.
- So "for Haar-a.e. g ≡ 2 mod 3, μ_{θ,g} ∈ L² for θ > ½ (or > 0.504)" **appears not to be in the literature found**. Caveats:
  - the search is limited (no full-text search of Hare–Vávra, no MathSciNet);
  - the L² collision-probability criterion and the transversality idea are standard real-line tools (Solomyak, Peres–Solomyak). Theorem A is a transplant of that method, and a referee may judge parts of it routine.
  - The p-adic-specific content (exact ball-valued collision sets, LTE locking, the g ≡ 1 wall) was not found anywhere.

## Items

### 1. Hare, Vávra, *Self-similar sets and self-similar measures in the p-adics*, arXiv:2307.07375 (v2, 17 Jul 2023)
- **SOURCED** (abstract page). Journal: SNIPPET says J. Fractal Geom. (2024); the arXiv page shows no journal ref.
- **Abstract, as read:**
  - p-adic self-similar sets are p-adic path set fractals; the converse fails in general;
  - a unique essential class exists for both sets and measures;
  - decimation is maximal under mild assumptions;
  - "many results involving local dimension are similar to those of their real counterparts, with fewer complications."
- **SNIPPET:**
  - the maps are F_i(x) = (−1)^{b_i} p^{k_i} x + d_i with d_i ∈ Z_p ∩ Q;
  - Haar on Z_p is the self-similar measure of F_i(x) = px + i with equal weights;
  - interior point ⇔ dimension 1 ⇔ positive Haar measure, for self-similar *sets*.
- **The abstract does not mention** absolute continuity of measures, parametrized families, transversality or a.e. parameters. The full text was not read.
- **Closeness:** same ambient space and the same notion (self-similar measure on Z_p). But the maps have rational translations and finitely many maps, and there is no parameter.
- **Makes Theorem A known or easy? No**, as far as the abstract shows. It is the natural general framework to cite.

### 2. P. Varjú, *Recent progress on Bernoulli convolutions*, arXiv:1608.04210 (ECM proceedings)
- **SOURCED** (ar5iv HTML).
- **Thm 2.6 (Solomyak), as quoted:** "The Bernoulli convolution ν_λ is absolutely continuous and has density in L² for almost every λ∈(1/2,1)."
- "Solomyak's original proof has been simplified in [49]" (Peres–Solomyak). "Shmerkin and Solomyak [56], [57] extended these ideas to more general self-similar measures."
- **There is no mention of p-adic, non-archimedean or local-field analogues.** The only other field is C: complex Bernoulli convolutions, and GL_d(C) in the growth conjecture.
- **Closeness:** this is the real template for Theorem A.
- **Makes Theorem A known? No.** It confirms the survey lists no non-archimedean analogue.

### 3. Shmerkin, Solomyak, *Absolute continuity of self-similar measures, their projections and convolutions*, Trans. AMS 368 (2016) 5125–5151, arXiv:1406.0204
- **SOURCED** (abstract page).
- "the set of parameters for which the measure fails to be absolutely continuous is very small": codimension ≥ 1 in many parametrized families. It also gives regularity of the density off that set.
- **The setting is real/Euclidean only.**
- **Closeness:** method template only.
- **Makes Theorem A known? No.**

### 4. Kittle, Kogler, *On L^p density of self-similar measures and Bernoulli convolutions*, arXiv:2611.17277 (12 Nov 2026)
- **SOURCED** (abstract page): "We prove that an absolutely continuous self-similar measure has an L^p density for some p>1". It also gives explicit Bernoulli convolutions with continuous density.
- **The setting is real** (math.DS / CA / PR). There is no p-adic mention.
- **Closeness:** relevant as a real analogue of "a.c. ⇒ some L^p". The 3-adic data point (item 6: g = 2, θ = ½ is in L^q for q < 2, not L²) fits that pattern.
- **Makes Theorem A known? No.**

### 5. T. Tao, *Almost all orbits of the Collatz map attain almost bounded values*, arXiv:1909.03562 (Forum Math. Pi 2022)
- **SOURCED** (ar5iv HTML; only the first 100k of 195k characters were read).
- **Remark 1.13:**
  - Syrac(Z/3ⁿZ) are projections of a single Syrac(Z₃), built from iid Geom(2) variables ("this series converges in Z₃");
  - its law is "the unique stationary measure" of a Markov process on Z₃;
  - "we will not explicitly adopt the 3-adic perspective in this paper."
- **Remark 1.18:** Prop 1.17 could be phrased via decay of the characteristic function of Syrac(Z₃) on the Pontryagin dual.
- **The part read says nothing about** absolute continuity or a density, other multipliers g, or other geometric parameters.
- **Closeness:** this is our family at g = 2, θ = ½.
- **Makes Theorem A known? No.** Tao is a single-parameter result, and Fourier/mixing rather than density.

### 6. N. El Jaouhari, *Uniform Syracuse atoms and exact density regularity with quantitative Collatz predecessor counts*, Zenodo, doi:10.5281/zenodo.23377671 (14 Oct 2026, v1)
- **SOURCED** (Zenodo record page).
  - "The limiting 3-adic law has a Haar density f with optimal lower bound": ess inf f = 2ℓ/3.
  - "We prove that f∈L^q(H) exactly for 1≤q<2, although f is essentially unbounded on every unit cylinder."
  - It comes with a Lean 4 development of 47 named statements.
- The record does not spell out the parameters. Per `eljaouhari_replication_report.md` and the project LOG, this is Tao's law (g = 2, Geom(2), i.e. θ = ½).
- **Closeness:** same family and the same question (density / L^q). But it covers **one parameter point**, exactly at the L² threshold, and the answer there is "not L²".
- **Makes Theorem A known? No.** It is complementary: it does not cover θ > ½ or a.e. g. It is the item to cite as the nearest prior art, and to contrast with: the point g = 2 is excluded from any a.e. statement anyway.

### 7. S. Pratiher, *Residue Automata Modulo 3^k, Syracuse Random Variables, and Terminal-Branch Bias in Collatz Trajectories*, arXiv:1608.03600 (v9, 17 Dec 2026)
- **SOURCED** (abstract page):
  - a Markov chain on residues mod 3^k whose stationary law is Tao's Syracuse variable;
  - an atom at −1 tied to the fixed point −1; "does not contain any proof for the problem."
- **SNIPPET (unverified; not on the abstract page):** the summary claimed the paper "lists as open whether the density of the Syracuse measure on Z₃ [is] square integrable", with densities unbounded and a spike at −1.
- **Closeness:** g = 2, θ = ½ only. It is a working paper.
- **Makes Theorem A known? No.**

### 8. Siegel, O'Dwyer, *Almost-Boundedness of Collatz-Type Maps on Number Rings via Archimedean Methods*, arXiv:2609.33018 (26 Sep 2026)
- **SOURCED** (abstract page).
- It generalizes Tao to "p-Hydras" on O_K under a dimension constraint (p−1)²ρ_H^d < 1, explicitly avoiding 3-adic Fourier decay. There are no Haar densities and no a.e. parameter.
- **Makes Theorem A known? No.** It is a different question (orbits, not stationary-law densities).

### 9. Petojević, Tamura, *Coalescence of orbits, natural density of invariant sets and primes for Collatz-type maps*, arXiv:2611.39424 (29 Nov 2026)
- **SOURCED** (abstract page). It covers coalescence bounds and natural densities. It does not cover Haar densities on Z₃ or general g.
- **Not relevant.**

### 10. Lindenstrauss, Varjú
- *Random walks in the group of Euclidean isometries and self-similar measures*, Duke 165 (2016), arXiv:1405.4426. **SNIPPET:** a.c. self-similar measures in R^d from a spectral gap on SO(d).
- *Spectral gap in the group of affine transformations over prime fields*, arXiv:1409.3564. **SNIPPET:** F_p, not Q_p.
- **No p-adic self-similar result was found.**
- **Makes Theorem A known? No.**

### 11. Random walks on affine groups of local fields
- **SNIPPET:** Cartwright, Kaimanovich, Woess, Ann. Inst. Fourier (1994); Brofferio, *Renewal theory on the oriented tree*, arXiv:math/0303306.
- These study random walks on Aff(Q_p) acting on the tree and boundary: stationary measures and the spread-out condition, for a fixed law.
- **They have no parameter family and no a.e.-multiplier density result.**
- Note: our μ_{θ,g} is the stationary measure of a random affine map on Z₃. These are the right papers for the general Aff(Q_p) framework.
- **Makes Theorem A known? No**, as far as the snippets show.

### 12. Real a.e.-parameter literature (method templates)
- **SNIPPET:** Peres, Solomyak, *Absolute continuity of Bernoulli convolutions, a simple proof*, Math. Res. Lett. 3 (1996), doi:10.4310/MRL.1996.v3.n2.a8. It uses differentiation of measures instead of Fourier methods, and notes "may extend to more general random power series." The DOI redirected; the page was not opened.
- **SNIPPET:** Saglietti, Shmerkin, Solomyak, arXiv:1709.05092. Non-homogeneous self-similar measures on R are a.c. for a.e. parameter in the super-critical region.
- **SNIPPET:** a transversality survey (MDPI Math. Comput. Appl. 28(3):65, 2023); Pollicott–Simon origin of transversality. Real only.
- **from memory, unverified:**
  - Solomyak, Ann. Math. 142 (1995);
  - Peres, Solomyak, *Self-similar measures and intersections of Cantor sets*, Trans. AMS 350 (1998). Biased Bernoulli convolutions: L² density for a.e. λ > Σp_i² in a range. This is the direct analogue of our threshold A₂(θ) = 3Σp_a² < 1 ⇔ θ > ½.
  - Shmerkin–Solomyak, complex Bernoulli convolutions.
- **Makes Theorem A known? No.** These are the methods Theorem A transplants.

### 13. Searches that returned nothing relevant
- "p-adic Bernoulli convolution" / "non-archimedean Bernoulli convolution": these only hit Bernoulli-*number* convolution identities.
- Bernoulli convolutions over F_q((t)): nothing.
- "transversality" + p-adic / ultrametric IFS: real-line results only.
- "p-adic Erdős problem" (Pisot analogue): real results only.
- Random p-adic power series Σ X_n p^n with Fourier decay: limit theorems and Salem-set papers only, no parameter families.
- Kittle–Kogler + p-adic: only real-line papers (Lie-group random walks, arXiv:2501.05395; contracting-on-average, arXiv:2501.17795).
- Bourgain-type sum-product / Fourier-decay results on Z_p applied to self-similar measures: none found in these searches. Not pursued further.

## What would make Theorem A "already known or easy"
- A p-adic transversality lemma for a family g ↦ Σ 3^i g^{−S_i}, or for general analytic families over Z_p, with a Haar-average collision bound. **None was found.**
- A general theorem that p-adic self-similar measures with similarity dimension above 1 are a.c. for a.e. parameter. **None was found.** Hare–Vávra's abstract stops at local dimensions and essential classes.
- **Possible "easy" objection, not from the literature:**
  - In Z_p, collision sets are exact balls, so a referee may see the T1/T2 computation as routine once posed.
  - The non-routine parts are the 0.004 loss, the CS step, and the proven failure on the g ≡ 1 half (barrier B+, wall W+). Those have no analogue in the sources found.

## Suggested follow-ups (not done)
- Read the Hare–Vávra full text (PDF text extraction), and check its citations for p-adic a.c. results.
- zbMATH search: "self-similar measure" AND ("p-adic" OR "non-Archimedean") AND "absolutely continuous".
- Look for a Kittle–Kogler-type "a.c. ⇒ L^p" statement over Z_p.
