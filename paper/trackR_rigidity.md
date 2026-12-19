# Track R: is there a Rudolph/Host/Lindenstrauss-type rigidity theorem for μ_θ? (2026-12-20, one page)

Labels: LEAN, PROVED (written and checked here, elementary), SOURCED (page opened), SNIPPET (search summary only), MEMORY (from memory, not opened), INFERENCE, SPECULATION. Nothing here concerns Collatz itself.
Read first: hochman_3adic.md, adelic_view.md §5–6, phase_diagram.md Stage 3, lq_3adic.md §11–11.5, gc_attack_B/C.md, and the theorem statements in RotationInvariance/Halving/Ladder/LadderCycle.lean. The only prior mention of this question is one sentence each in adelic_view §6 and ideas.md I19.3, both labelled SPECULATION.

## 1. What μ_θ satisfies besides stationarity: identities of the IFS, not invariances
- **Halving / two-map form.** The identity is φ_{a+1} = h∘φ_a with h(y) = y/2 (core: LEAN `phi_succ_halving`). It gives μ = (1−θ)(φ₁)_*μ + θ·h_*μ (PROVED, one line). This is the **same stationarity**, presented with one contraction φ₁ and one isometry h. It is not an invariance.
- **Syracuse identity / ladder.** φ_a = φ_{a+2}∘τ with τ(y) = 4y+1. Read backwards it is the integer ladder (LEAN `Ladder.ladder`), and τ cycles mod 3^n (LEAN `LadderCycle`). It is an **identity between maps**. In the free semigroup it is not a word relation: finite words are injective (LEAN `offset_inj`; lq §11.5 Lemma B).
  - The coincidences it produces, e.g. (a+2,1,1^∞) ~ (a,2,1^∞), are single infinite words of probability 0.
  - τ_*μ ≠ μ, because τ sends the class 2 mod 3 into 3Z₃ while μ(3Z₃) = 0 (LEAN `unit_support`) (PROVED).
- **Units.** `Hn_unit_mul` (LEAN) says the entropy *functional* H_n is unit-invariant for **every** ν. That is a property of the metric, not of μ_θ.
  - Conjugating gives u_*μ_θ = the stationary law of y ↦ 2^{−a}(3y+u), the "3y+u" law (PROVED).
- **No isometric symmetry (PROVED, new here as far as the notes go).** μ_θ is not invariant under any map y ↦ uy (u ≠ 1) or y ↦ y+t (t ≠ 0), for θ < 2/3. Proof:
  1. μ mod 3 = (0, θ/(1+θ), 1/(1+θ)). This rules out u = −1 for all θ < 1, and every t with v₃(t) = 0.
  2. Otherwise the closure of ⟨u⟩ or ⟨t⟩ contains an open subgroup, 1+3^kZ₃ or 3^kZ₃. Since supp μ ⊂ Z₃^×, μ would then have a density constant on classes mod 3^k, hence bounded.
  3. But μ(−1+3^nZ₃) ≥ P(a₁ = … = a_n = 1) = (1−θ)^n, because φ₁ fixes −1. This is ≫ 3^{−n} when θ < 2/3.
  - Open case: θ ≥ 2/3.
- **Verdict on step 2: no invariance beyond stationarity.** The only "extra" structure consists of identities among the maps. That is overlap/relation data, which is exactly what Hochman/Varjú-type arguments consume.

## 2. Why the ×2×3 picture degenerates on Z₃
- ×2 is an **isometry** of Z₃. Since 2 is a primitive root mod 9, it topologically generates Z₃^×, so y ↦ 2y is a uniquely ergodic rotation on each sphere 3^jZ₃^× (PROVED, standard).
  - Hence ×2-invariance *alone* already forces "Haar on spheres". Rudolph's positive-entropy hypothesis has no role on Z₃.
  - Every unit has an equidistributed ×2-orbit, so a "Host-type" statement on Z₃ is empty (PROVED).
- ×3 contracts Z₃. Its only invariant probability measure is δ₀ (PROVED).
- So in the 3-adic factor the 2–3 structure is "rotation + contraction", i.e. self-similar with rotations, as adelic_view §1 already says. Genuine higher rank needs several places at once (INFERENCE).

## 3. The group, the solenoid, and the boundary
- **The group.** ⟨φ₁, h⟩ contains [y↦3y+1, y↦2y] = (y ↦ y−1), so it equals Γ = Z[1/6] ⋊ {2^m3^n} (PROVED by computation). Γ is a solvable S-arithmetic group, S = {∞, 2, 3} (INFERENCE, standard).
- **On the solenoid Σ₆ = (ℝ×ℚ₂×ℚ₃)/Z[1/6]** translations by Z[1/6] act trivially, so Γ acts through Z² = ⟨×2, ×3⟩ by commuting automorphisms.
  - Stationary measures there are invariant: Choquet–Deny for abelian actions (SNIPPET).
  - Positive-entropy invariant measures are rigid: Einsiedler–Lindenstrauss, "Rigidity properties for commuting automorphisms on tori and solenoids", ETDS 2021, arXiv 2101.11120, abstract: "Assuming positive entropy we prove a measure rigidity theorem for higher rank actions on tori and solenoids" (SOURCED, abstract only; ERA-AMS 2003 announcement SNIPPET). Base case: Rudolph 1990, ergodic, ×2 and ×3 invariant, h > 0 ⇒ Lebesgue (SNIPPET); Johnson extended it to multiplicatively independent p, q (SNIPPET).
- **μ_θ does not reach Σ₆.**
  - The slice embedding ι: Z₃ → Σ₆ is not equivariant: ι∘φ_a = M_a∘ι + ι(2^{−a}), with ι(2^{−a}) ≠ 0 in Σ₆ (PROVED).
  - An equivariant lift would need a ℚ₂-coordinate. At the 2-adic place every step expands (|3·2^{−a}|₂ = 2^a), so no such coordinate converges and an expanding-in-mean affine walk has no stationary probability on ℚ₂ (INFERENCE; standard random-difference-equation fact, MEMORY).
  - So **no ×2,×3-invariant lift exists by this route** (INFERENCE).
  - The natural extension (Bernoulli shift ⋉ δ_{Y(ω)}) is invariant, with entropy H(θ), but under the **shift**, which is not an algebraic action (PROVED).
- **The correct home is the Poisson boundary.** Brofferio, "The Poisson boundary of random rational affinities" (AIF 56 (2006), arXiv math/0403198): with a finite first moment, the Poisson boundary of a walk on Aff(ℚ) is the product of the fields that "contract in mean" (SOURCED, abstract).
  - For our walk: ℚ₃ always contracts; ℝ contracts iff θ > θ_dyn; ℚ₂ never does. So the boundary is ℝ×ℚ₃ (θ > θ_dyn) and μ_θ is the ℚ₃-marginal of its harmonic measure (INFERENCE, applying the abstract).
  - The semigroup is free (LEAN offset_inj + Lemma B), so the Avez entropy equals H(θ) (PROVED). By Kaimanovich–Vershik (MEMORY) this is the Furstenberg entropy of ℝ×ℚ₃.
  - Hence for θ > θ₁ the excess H − log 3 must sit in the real coordinate. This is the boundary reading of "dim μ_θ = 1" (hochman_3adic, PROVED paper), and it says nothing about ≪ Haar (INFERENCE).
- **Stationary-measure rigidity needs non-solvable groups.**
  - Benoist–Quint (Annals 2011; S-adic case in part III, Annals 2013): Zariski-dense subsemigroup of a simple or semisimple group ⇒ stationary measures on G/Λ are homogeneous (SNIPPET).
  - Bourgain–Furman–Lindenstrauss–Mozes on T^d: proximal, strongly irreducible ⊂ SL_d(Z) (SNIPPET/MEMORY).
  - Brown–Rodriguez Hertz, arXiv 2611.41798: the invariance principle and exact dimensionality for *non-affine* contracting IFS (SOURCED, abstract), so it explicitly excludes our affine case.
  - Hochman–Shmerkin (Invent. 2015) "complet[e] Host's theorem to multiplicatively independent integers" (SOURCED, abstract). Host 1995: ×p-invariant, positive entropy ⇒ a.e. q-normal (MEMORY).
  - On the affine side, Aoun–Guivarc'h give only Hölder regularity (adelic_view §5). We found no "entropy ⇒ Haar" theorem for solvable/affine walks (INFERENCE from the searches).

## 4. Decision
- **Hypotheses that fail.**
  - (a) Rudolph / Host / Einsiedler–Lindenstrauss need **invariance** under two commuting maps on one compact group. μ_θ has no non-trivial isometric invariance for θ < 2/3 (§1), and on Z₃ the relevant maps are rotation + contraction (§2).
  - (b) Stiffness (stationary ⇒ invariant) fails because the φ_a do not commute: free semigroup, non-trivial translations. Only their linear parts commute.
  - (c) Benoist–Quint and BFLM need semisimple or Zariski-dense groups, and Γ is solvable.
  - (d) The only rigidity setting Γ reaches is Σ₆, and μ_θ admits no equivariant lift to it.
- **What survives** is the Poisson-boundary reading (Brofferio). It recovers dimension facts we already have (INFERENCE). The a.c. question is a Varjú / Kittle–Kogler-type question, which the repo already pursues; it is not a rigidity question (INFERENCE).

**Verdict:** closest theorem: Einsiedler–Lindenstrauss positive-entropy rigidity for ×2,×3 on the S-adic solenoid Σ₆ (Rudolph's theorem lifted); failing hypothesis: μ_θ is only stationary, for a non-commuting solvable affine walk, with no invariance beyond stationarity and no equivariant lift to Σ₆; recommendation: **stop** (keep only the Brofferio boundary remark as a one-line pointer).
