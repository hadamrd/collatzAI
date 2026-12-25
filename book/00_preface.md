# 0. Preface

This book collects, in one readable place, a research programme on the probability law behind Tao's almost-all Collatz theorem. It records the theorems, the certified computations, the conjectures, and the many ideas that failed, with the reason each one failed.

**It does not prove the Collatz conjecture, and nothing in it claims to.**

## What the programme is about

Tao (2022) showed that almost all Collatz orbits attain almost bounded values. A key ingredient is the *Syracuse random variable*, a 3-adic random series, and the decay of its Fourier coefficients. We embed that variable in a two-parameter family Y_g (Chapter 1). The family has a 3-adic base g in place of 2 and a letter parameter θ in place of ½.

The guiding question: **for which (g, θ) does the law of Y_g have a square-integrable density?** The answer at Tao's point (g, θ) = (2, ½) is *no* (LEAN). The conjectured answer for almost every g is *yes exactly when θ > ½*. Proving that sharp threshold is the wall the book describes.

## Why the question is interesting even though it does not reach Collatz

- θ = ½ is a genuine critical line. At θ = ½ several quantities balance exactly, on the 3-adic side, on the real side and on the joint space (Chapters 1, 9). They are not independent: the real and joint ones are all forced by P(a) = 2^{−a}, and the 3-adic A₂ = 1 is a different function crossing 1 at the same point (adelic.md §4, CORRECTION 3).
- Every obstruction we met is a precise piece of number theory: exact and near coincidences between 3-adic sums of powers of g (Chapters 6, 7, 10).
- The almost-everywhere statement is a 3-adic analogue of Solomyak's theorem on Bernoulli convolutions. As far as our literature search goes, no non-archimedean version of that theory exists (Chapter 4).

## How to read it

- Chapters 1 and 10 give the object and the big picture. Read them first.
- Chapters 4 to 7 are the main line: the averaged theorem, the geometry, the exceptional point −1, and the open lemma.
- Chapter 3 lists everything machine-checked. Chapter 11 lists what died.
- Every claim carries a label (see the [README](README.md)) and a pointer to the note, experiment or Lean module where it is established. The labels are copied, never upgraded.

## How the work was done

The research was carried out by AI research sessions working in this repository under a standing protocol (`CLAUDE.md`). A director guided it without steering the mathematics. External notes contributed some ideas, and they are credited where used.

The protocol has three rules that shape every chapter:

1. **A result exists only as a Lean theorem** (standard axioms, no `sorry`, kernel replay). Paper proofs and computer-assisted proofs are labelled as such.
2. **Every claim is attacked before it is believed.** A fresh agent that has not seen the author's conclusion tries to break it. Several "closures" were refuted this way (Chapter 11).
3. **Corrections are visible.** When something was wrong, the notes say so with a CORRECTION line, and the history is never silently edited.
