# The Syracuse book

A readable account of this repository's research on the 3-adic Syracuse random variable: what was built, what is proved, what failed, and where the wall is.

**Nothing in this book proves the Collatz conjecture.** The book studies a probabilistic object behind Tao's almost-all theorem, and a one-parameter family of measures around it.

The research notes (`paper/`), experiments (`experiments/`) and Lean proofs (`experiments/lean/`) remain the sources of truth. Each chapter tells one part of the story and points back to them. When a chapter and a source disagree, the source wins, and the chapter should be corrected.

## Chapters

| # | Chapter | What it covers |
|---|---|---|
| 0 | [Preface](00_preface.md) | What this is, how to read it, the labels |
| 1 | [The object](01_object.md) | The family Y_g, the collision energy Q_n, the rate A₂, Collatz with a coin |
| 2 | [How the programme unfolded](02_history.md) | The bets, the phases, the turns, in order |
| 3 | [What is in Lean](03_lean.md) | Every machine-checked result, with its module |
| 4 | [Theorem A and the coset method](04_theorem_A.md) | The averaged theorem, transversality, coset certificates, θ = 0.501 |
| 5 | [The geometry of L²](05_l2_geometry.md) | Poisson identity, layers, the layer operator, layer equidistribution |
| 6 | [The −1 coset](06_minus_one.md) | Exact resonance, the renewal, θ_c on both sides, the structure of the pair chain |
| 7 | [Near-tied pairs and Lemma D](07_lemma_D.md) | The open lemma, the gap W_D, overlap roots |
| 8 | [Dimensions, tilts and other tracks](08_other_tracks.md) | L^q spectra, KL limits, tilts, Hochman-type arguments |
| 9 | [The real place and the solenoid](09_real_place.md) | g = 2 on ℝ × Q₃, the dilation identity, the spectral equation, the pressure surface |
| 10 | [What the wall says about number theory](10_number_theory.md) | The abstracted obstruction |
| 11 | [Dead ends and corrections](11_dead_ends.md) | Refuted ideas and why they failed |
| 12 | [Open problems](12_open_problems.md) | Conjectures, proof targets, tests |

## Appendices (generated)

Run `~/venvs/collatz/bin/python book/tools/build_indexes.py` to regenerate.

| Appendix | Contents |
|---|---|
| [A. Experiments](appendix_A_experiments.md) | Every `experiments/eNNN_*.py` with the first line of its docstring |
| [B. Lean modules](appendix_B_lean.md) | Every Lean file with its leading doc comment |
| [C. Ideas](appendix_C_ideas.md) | The idea ledger I1…I44 by heading |
| [D. Notes](appendix_D_notes.md) | Every note in `paper/` with its title |

## Labels

| Label | Meaning |
|---|---|
| **LEAN** | Lean theorem, standard axioms only, no `sorry`, leanchecker replay passed |
| **PROVED (paper)** | Written proof, reviewed, not in Lean |
| **PROVED (computer-assisted)** | Proof whose finite part is a certified computation (exact rationals, or float64 with proven error bounds) |
| **DRAFT** | Proof written, not yet reviewed to standard |
| **VERIFIED** | Numerics with controls and a wrong variant that fails |
| **SOURCED** | From the literature, cited |
| **CONJ / INFERENCE / SPECULATION** | Open, in decreasing order of evidence |

Labels are copied from the sources. A chapter never upgrades one.
