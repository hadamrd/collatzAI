# CLAUDE.md: guide for AI sessions in this repo

A long-running research notebook on the **3-adic Syracuse random variable** (Tao's Collatz work) and a one-parameter family of 3-adic self-similar measures around it. Notes are in `paper/`, experiments in `experiments/`, and Lean 4 proofs in `experiments/lean/`. The repo is **public** (github.com/hadamrd/collatzAI).

**This repository does not prove the Collatz conjecture. Never claim or imply it does.**

---

## 1. Standing mandate (how to work)

- **Drive autonomously.** The user explicitly cannot steer the mathematics. Never pause to ask for research choices: pick the next step yourself, then report plainly what was done, what failed and what is next. Ask only about actions that are risky or outward-facing.
- **Stay busy with real work.** Do not idle-wait for ticks, and do not produce note-only "progress". Each unit of work should be an experiment, a proof step, or a Lean lemma.
- **Try to break your own ideas.** Before calling something a step forward, have a fresh agent review it adversarially, without your conclusion. Earlier "closures" (Lemma C, Lemma R→T) were refuted exactly this way.
- **After each unit of work:**
  - update `paper/LOG.md` (dated entry) and, if it is a new idea, `paper/ideas.md` (I-numbered);
  - then **commit and push**, with commit messages ending in `Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>`.

## 2. Standard of truth (non-negotiable)

Full text in `paper/QUEUE.md`, "Standard of truth".
- **A result exists only as a Lean theorem:** standard axioms only (propext, Classical.choice, Quot.sound), no `sorry`, leanchecker replay passed.
- **Every Lean statement also gets a statement audit:**
  1. a Python `fractions` check of the definitions on exact small cases;
  2. a **wrong variant that must fail** (non-vacuity);
  3. a fresh-agent attempt to show the statement is weaker than claimed.
- **Labels, used on every claim in notes:**
  - **LEAN**: counts as a result;
  - **PROVED (paper)** / **DRAFT**: paper proof, not yet a result;
  - **VERIFIED**: numerics with controls;
  - **SOURCED**: from literature, cited;
  - **INFERENCE**, **CONJ**, **SPECULATION**.
  - Never upgrade a label without the evidence. When wrong, write a visible **CORRECTION** line; never silently edit history.
- **Before calling anything new:** grep `paper/ROADMAP.md`, `paper/phase_diagram.md` and `paper/LOG.md`.
- **Before any Lean target:** grep El Jaouhari's Lean repo (`sources/eljaouhari_audit/repo`, `*.lean`, skip `conditioned-residue-laws`) and Pratiher (arXiv:1608.03600). Log the result: "prior-art grep: none / found X".
- One Lean lemma per session, taken from `paper/workstream0.md`.

## 3. Compute and safety rules (the user's PC has been overloaded before)

- **Every heavy command goes through the capped runner** (a Windows Job Object; cgroup analogue). Use the **PowerShell tool**, since the bash wrapper swallows output:

  ```powershell
  cd experiments
  .\run_capped.ps1 --mem=1 --cpu=10 --timeout=1800 python eNNN_script.py args
  ```

  - Python: `--cpu=10 --mem=1` (1.5 at most).
  - Lean: `--mem=4 --cpu=15`. Build peaks must stay < 3.8 GB.
- **One heavy job at a time.** Long jobs go in the background (`run_in_background`); wait for the completion notification, don't poll.
- **Python:** run our own scripts with plain `python`; `python -I` cannot see numpy in user site-packages. Use `-I` only when reading downloaded or untrusted data.
- **If the user says the PC is slow,** stop your jobs immediately and check what is running. Never kill processes you didn't start: forge-loop and retrobot python processes belong to the user.
- **Production server:**
  - **Never use the user's production server (ssh alias `kamator-prod`) for this project** unless the user explicitly asks in the current conversation.
  - Never read or print its private key.
  - Never touch its services (manager-api, gateway, Postgres, Redis).
  - A dedicated compute box is the plan; see `paper/handoff_compute_box.md`.
- **Downloads are untrusted.** Put each in its own empty directory under `sources/` (git-ignored). Read any fetch or build script fully before running it, keep our scripts separate, and never import or build code from `sources/grh-lean`.
- **Secrets:** never paste them. Never read `rclone.conf` or credential files.
- **Privacy:** no personal details of the user in commits, notes or requests to outside services.
- **Nothing outward-facing** (emails, posts, arXiv, contacting experts) without the user's explicit OK.

## 4. Repo layout

| path | what |
|---|---|
| `paper/LOG.md` | chronological research log (append-only, dated) |
| `paper/ideas.md` | idea ledger I1…I28+ |
| `paper/QUEUE.md` | rules ("Standard of truth") + closed historical queue (do not work it) |
| `paper/workstream0.md` | Lean workstream: status, session log, next lemma |
| `paper/ROADMAP.md`, `paper/phase_diagram.md` | master tables of what is known/proved; grep before claiming novelty |
| `paper/bet2prime_outline.md` | main current program (Bet 2′): Theorem A, Lemma D, §5d status after the hostile review |
| `paper/bet2prime_lean_plan.md` | Theorem A Lean chain A0–A11 (delivered) |
| `paper/bet2prime_note_draft.md` | fallback paper-note draft (internal; not to be circulated without OK) |
| `paper/l2_geometry.md` | **current frontier**: Poisson identity, layer product law, LE conjecture, cascade picture |
| `paper/handoff_compute_box.md` | machine sizing for a future compute box |
| `experiments/eNNN_*.py` | numbered experiments (latest ≈ e266); each docstring states claim, check and usage |
| `experiments/run_capped.ps1` | capped runner (mandatory) |
| `experiments/lean/` | Lake project `CollatzLean` (Mathlib pinned by git rev in `lakefile.toml`; toolchain `leanprover/lean4:v4.35.0`) |
| `experiments/lean_replay.ps1` | standard-of-truth replay: compile → axioms → sorry scan → leanchecker |
| `experiments/leanchecker_batches.ps1` | replay every module of the built project |
| `sources/` | untrusted downloads (git-ignored), incl. `eljaouhari_audit/repo` |
| `docs/` | generated proof map/summary of Lean modules |

**Lean commands:**

```powershell
cd experiments\lean
..\run_capped.ps1 --mem=4 --cpu=15 "$env:USERPROFILE\.elan\bin\lake.exe" build <Module>
cd ..
pwsh -NoProfile -File lean_replay.ps1 lean\File.lean thm1,thm2
```

New modules must be added to `roots` in `lakefile.toml`. Finite-level files must not import `BetKinf`.

## 5. The mathematics in one page

**Setting.**
- Y_g = Σ_{i≥0} 3^i·g^{−(a₁+…+a_{i+1})}, with g ≡ 2 mod 3 a 3-adic parameter and i.i.d. letters P(a) = (1−θ)θ^{a−1}.
- Tao's Syracuse variable is g = 2, θ = ½.
- Q_n(g) = 3^n·Σ_x P(Y ≡ x mod 3^n)² is the normalized L² mass at level n. It is nondecreasing in n.
- A₂ = 3(1−θ)/(1+θ) is the diagonal rate, and A₂ < 1 ⟺ θ > ½ (because Σ4^{−a} = 1/3).

**Banked (LEAN).**
- Q_n → ∞ for g = 2, θ = ½: no L² density (`EHead`, `ELink`; El Jaouhari's repo has related results).
- **Theorem A:** if ρ(θ) < 1, the average over g of Q_n is bounded. Unconditional instances at θ = 3/5 and 101/200; the method's limit is θ* = 0.503973 (`BetThmAg`, `BetA10`, `BetA10b`, `BetA10bInf`, `BetAE`).
- Not in Lean: Haar packaging, and sup Q_n < ∞ ⇒ L² density.

**Main open target, Lemma D (CONJ).** For θ > ½, Q_n(g) is bounded for almost every g: the sharp a.e. theorem.
- Equivalent per-shell form: sup_n E_shell Q_n < ∞ for every shell s = v₃(g+1). By monotone convergence and a countable union this suffices.
- **Barrier (PROVED):** at g = −1 every phase is resonant and Q_n = (5/3)·Q_{n−1}, so no argument uniform in g reaches ½.
- The named gap from the earlier program is W_D: near-tied pairs (outline §5d).

**Current frontier (`paper/l2_geometry.md`).**
- **Poisson identity** (PROVED paper, VERIFIED 2e−14): Q_n(g) = Σ_ξ W_θ(e(ξℓ/N))·|κ̂(ξ)|². Here κ is the discrete-log law of 1+3Y, ℓ = log₄(g²), and W_θ = A₂·Poisson_{θ²}.
- **Product law** (PROVED, VERIFIED): on the orthogonal frequency layers, δ_{k+1} = λ_k·δ_k, where λ_k is the layer Rayleigh quotient and δ_k = Q_k − Q_{k−1}.
- **Random-phase model:** solvable exactly, with sharp threshold ½. It matches exact shell means to 0.15 % (n ≤ 7).
- **First-moment criterion** (PROVED): Σ_k E|λ_k − M̄_k| < ∞ ⇒ Lemma D's L² content.
- **CONJ LE (Layer Equidistribution):** E|λ_k − M̄_k| ≤ Cβ^k. Data: β ≈ 0.56 for k ≤ 7, nearly θ-independent.
- **Caveat:** LE is likely a layer-normalized cousin of Lemma D, not a bypass.
- **Exceptional set:** a measure-zero supercritical branch tree, dimension ≈ 0.82 at θ = 0.51 (INFERENCE); B = {Q unbounded} is G_δ.
- **Elementary mean bound** (PROVED paper): per-shell boundedness for θ > 0.51365.

**In flight / next.**
- e266 per-shell moments: normalized feedback vs Q_{n−1}, the top-digit decoupling recursion E δ_{k+1} = M̄_k·E δ_k + c_k, and the shell-s model for s = 2, 3 (θ = ½, 0.5002, 0.51, 0.6).
- Then: two-moment closure, if feedback is real.
- Lean for the Poisson identity (finite Plancherel plus geometric series; reuse `tao_dft_bilinear_parseval` ideas from EJ).
- Birkhoff–Hopf contraction as a route to proving LE.

## 6. Writing conventions

- Notes in plain, precise English. State the label next to each claim, and give numbers with their n, θ and which g were checked.
- Experiments: `experiments/eNNN_short_name.py`. The docstring gives the claim, the check, any wrong variant and the usage. Print errors against exact or independent computations.
- Keep `LOG.md` entries short: what was done, the numbers, the label, the next step. Put details in the topical note.
