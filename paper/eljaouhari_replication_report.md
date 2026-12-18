# Independent build and audit of `uniform-syracuse-atoms-lean` (El Jaouhari, 2026)

**Repository:** github.com/neljaouh/uniform-syracuse-atoms-lean, commit `e4a195f` (2026-11-11).
**Claims checked:** Theorem A (Tao's least-atom exponent β = 1, normalized least atom 3ⁿc_n ↓ ℓ > 0), Theorem B (μ ≪ Haar ≪ μ on 3-adic units, ess inf density = (2/3)ℓ), Theorem C (≥ x^{1−ε} integers |m| ≤ x reach any target a with 3 ∤ a).
**Date:** 2026-12-18. **Result:** all checks below passed.

This report records what was checked and how, so others can repeat it. A machine-checked proof is not a refereed one. This audit checks that the Lean statements say what the paper claims and that the kernel accepts the proofs. It does not referee the mathematics.

## Environment

- Windows 11, Lean `v4.30.0-rc2` (the repo's `lean-toolchain`), Mathlib at the pinned rev `5450b53`, Mathlib cache fetched with `lake exe cache get`.
- Every heavy step ran inside a Windows Job Object with a hard 4 GB memory cap and a 25% CPU cap, one job at a time.
- The repo was cloned into an empty directory and treated as untrusted. Its build scripts were read before running.

## Steps and results

1. **Static scan (before building).**
   - No `sorry`, `admit`, `axiom` or `native_decide` in the project's own sources.
   - The 413 `run_cmd`/`#eval` blocks only inspect the environment, e.g. axiom lists. None performs file, process or network I/O.
2. **Build:** `lake build CheckMainTheorems`.
   - The first two passes failed for **environment** reasons only: parallel Lake workers sharing the 4 GB cap produced "INTERNAL PANIC: out of memory" and mmap "failed to read file …olean". No error came from elaboration or the kernel.
   - Pass 3 completed: "Build completed successfully (3836 jobs)", peak 2863 MB.
   - The repo's checker printed `ENDPOINT_OK` for all 13 endpoints, each depending only on `[propext, Classical.choice, Quot.sound]`, then `MAIN_THEOREMS_OK`. Log excerpt: `experiments/lean/eljaouhari_audit/build_pass3_endpoints.txt`.
3. **Our own axiom and type check** (`experiments/lean/eljaouhari_audit/OurAudit.lean`, compiled inside the built environment, peak 651 MB):
   - `#print axioms` run directly on `main_theorem_A`, `main_theorem_B`, `main_theorem_C` and `main_quantitative_counting`, not through the repo's wrappers: only the three standard axioms.
   - `example : MainTheoremA := main_theorem_A`, and likewise for B and C, typecheck. So the theorems prove exactly the statements we audited.
   - The definitions were printed and read: `collatz`, `Reaches`, `predecessorCount`, `syracuseLaw`, `letterLaw`, `affineStep`, `FloorAt`.
   - A plain-language corollary compiles from `main_theorem_C` alone: for every ε > 0 there is x₀ such that for all x ≥ x₀, x^{1−ε} ≤ #{m ∈ [−x, x] : m reaches 1}.
4. **Statement faithfulness (reading).**
   - `letterLaw` is Geom(½) on a ≥ 1, i.e. P(a) = 2^{−a}.
   - `affineStep n a z = (2^a)⁻¹(3z + 1)` in ℤ/3^{n+1}.
   - `syracuseLaw` is built by `bind` from these, `leastAtom` and `normalizedMinimum` are as stated in the paper, and the main theorem types are closed propositions over these definitions.
5. **Is this Tao's law? (numerical).** We transcribed `syracuseLaw` line by line into exact rational arithmetic, summing the letters over the exact period 2·3ⁿ of 2 mod 3^{n+1}. It agrees:
   - **exactly** with Tao's explicit formula Σ_j 3^j 2^{−(a₁+…+a_{j+1})} mod 3ⁿ for n ≤ 4;
   - to within 4·10⁻¹⁷ with an independent production code for n ≤ 6.
   - `normalizedMinimum` = 1, 2/7, 0.16459, 0.14492, 0.10803, 0.09039 for depth 1–6. It is decreasing, as Theorem A asserts.
   - Exact reference atoms: depth 2 gives {1: 8/63, 2: 16/63, 4: 11/63, 5: 4/63, 7: 2/63, 8: 22/63}. The 2/63 at residue 7 is the least atom.
   - Script: `experiments/e87_law_crosscheck.py`.
6. **The mixing input is proved, not assumed.**
   - `MixingBridge.paper_thm_mixing` is derived from `Erdos1135.Tao.taoProp114FineScaleMixing`, i.e. Tao's Prop 1.14 obtained from Prop 1.17 through §6. This is a theorem inside a ~108k-line formalization of Tao's §6–7 in the repo.
   - Since the main theorem types are closed and the axiom check covers the whole closure, no hypothesis is carried.
7. **Kernel replay:** the toolchain's `leanchecker`, run on all 390 project modules, one module per call. With 4 modules in parallel the 4 GB cap was exceeded, again an environment failure.
   - **390/390 OK, 0 failures**, peak 591 MB, about 5.5 h. Log: `experiments/lean/eljaouhari_audit/leanchecker_390.txt`.
   - `leanchecker` re-checks every declaration of a module through the kernel, starting from its imports. It detects environment manipulation; it is not an independent kernel.

## Not done

- An independent second kernel (nanoda / lean4lean): skipped as low value relative to cost. The remaining risk is a Lean kernel bug.
- A referee-style reading of the proof: 390 modules (119 top-level + 273 in `Erdos1135`, ~108k lines for the latter); the repo's separate `conditioned-residue-laws` subproject (1938 files) is outside the build closure and was not checked. The audit establishes that the stated theorems are kernel-checked, not that the paper's exposition is correct.

## Reproduction

Clone at `e4a195f` → `lake exe cache get` → `lake build CheckMainTheorems`, using one Lake worker if memory is tight. Then compile `OurAudit.lean` with `lake env lean`, and run `lake env leanchecker <Module>` for each module. Our driver is `experiments/leanchecker_batches.ps1`.
