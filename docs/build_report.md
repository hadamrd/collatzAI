# Build report: grh-compact on this machine

**Status: IN PROGRESS. The build has not finished, so the axioms and the theorem type are NOT yet confirmed by
me.** Everything below about the axioms is the README's claim (SOURCED) until §4 is filled in.

## 1. Environment
- Windows 11, 12 cores, 32 GB RAM, **2 GB pagefile** (commit limit ≈ 35.6 GB).
- elan 4.4.0 (installer `elan-init.ps1` read before running). Toolchain `leanprover/lean4:v4.35.0`, pinned by
  `lean-toolchain`.
- Mathlib `56a005855ea1…`, pinned in `lake-manifest.json`. `lakefile.toml` is declarative: no build scripts,
  only Mathlib and its standard dependencies.

## 2. Timeline
| Step | Result |
|---|---|
| Toolchain download plus `lake exe cache get` | OK: 9031 Mathlib files downloaded and decompressed (~21 min, slow network) |
| `lake build`, default parallelism (12 processes) | **Failed in 36 s**, then repeatedly: `failed to read file '…olean.private'` on *different* files each run, including toolchain files that exist on disk |
| Diagnosis | 3 concurrent `lean.exe` already drive free commit down to ≈ 0.4 GB. INFERENCE: each process maps all imported Mathlib oleans copy-on-write, which Windows charges against commit, so ~10 processes exceed the 35.6 GB limit and the file maps fail. Not a defect of the proof |
| Workaround | `LEAN_NUM_THREADS=2 lake build` in a retry loop (completed modules are cached). Zero read failures since; ≈ 1.5 modules/min |
| Expected completion | many hours (~550 modules remained at 07:14) |

**Faster fix (needs your decision; admin plus reboot):** raise the pagefile to ~64 GB (System → Advanced →
Performance → Virtual memory). Lake can then run at full parallelism. The README's own figure is 1–2 h on 12
cores with 24 GB.

## 3. How to finish Phase 2 once the build ends
```
cd sources/grh-lean/repo/grh-compact
lake env lean scripts/PrintAxioms.lean                  # expect [propext, Classical.choice, Quot.sound] x5
lake env lean ../../../../scripts/DepGraph.lean > ../../../../docs/_deps.txt   # kernel dependency graph + axioms + #check
```
`scripts/DepGraph.lean` also runs `#check (riemannHypothesis : RiemannHypothesis)` and `#print RiemannHypothesis`.
Together these confirm that the type is Mathlib's definition itself.

## 4. Results
- `#print axioms riemannHypothesis`: *pending*
- Statement check: by reading (VERIFIED (read)), `Main.lean` line 4 is
  `theorem riemannHypothesis : RiemannHypothesis := New.zeta_zeros_on_line New.grh`, where `RiemannHypothesis`
  is Mathlib's constant (no local redefinition: `Statements.lean` defines only the four other propositions).
  Kernel confirmation is pending.

## 5. Same Mathlib, independently exercised
The Collatz file `experiments/lean/BasinDeficit.lean` compiles against this exact Mathlib (`lake env lean`),
showing the toolchain and cache are sound.

## 6. Kernel-level dependency graph
Pending the build. The static version is in `proof_map.md` §6.
