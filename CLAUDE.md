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
- **Before any Lean target:** grep El Jaouhari's Lean repo (`sources/eljaouhari_audit/repo` on the old PC, `sources/eljaouhari_repo/repo` on the Linux box; `*.lean`, skip `conditioned-residue-laws`) and Pratiher (arXiv:1608.03600). Log the result: "prior-art grep: none / found X".
- One Lean lemma per session, taken from `paper/workstream0.md`.

## 3. Compute and safety rules

**Current machine (since 2026-12-21): a shared Linux compute box** (192 cores visible, container cgroup capped at
32 GB RAM, no swap; GPU = one **B200 MIG 1g.23gb slice**, ~20 GB usable; CuPy `cupy-cuda13x` in the venv
`~/venvs/collatz`). The box is shared (baseline load ≈ 15): stay polite.
- **Every heavy command goes through `experiments/run_capped.sh`** (timeout + nice 10 + taskset core pinning + prlimit
  address-space cap; no systemd user bus here, so no cgroup scope):

  ```bash
  cd experiments
  ./run_capped.sh --mem=4 --cores=16 --timeout=1800 python eNNN_script.py args      # CPU job
  ./run_capped.sh --mem=0 --cores=8  --timeout=1800 python eNNN_gpu.py args         # GPU job (CUDA needs --mem=0)
  ```

  - Python CPU: up to `--cores=32 --mem=8`. GPU jobs: `--mem=0` (the 32 GB container cap still applies), keep
    host-side arrays well under 16 GB.
  - Lean: `--mem=0 --nodata --rss=16 --cores=16`. Address-space and RLIMIT_DATA caps both kill Lean's thread creation; `--nodata` keeps the RSS watchdog, and `lean_replay.sh` already uses it.
    Mathlib is prebuilt in `.lake`; a small module builds in seconds.
  - Self-test: `./run_capped.sh --mem=0.5 selftest` must print MemoryError.
- **Memory: the pod has `memory.oom.group=1`.** One process pushing the container past 32 GB kills the WHOLE workspace (two restarts on 2026-12-21, both OOM kills of our python jobs). The cgroup tree is read-only, so we cannot make our own cgroup. Two kernel caps are in place instead:
  - `run_capped.sh` always applies RLIMIT_DATA (`--rss=GB`, default 12; CUDA-compatible) plus a process-group RSS watchdog.
  - The venv's `sitecustomize.py` caps every venv python at `COLLATZ_DATA_GB` (default 12).
  - Never raise these above 20. Never run heavy python outside the venv. Brief subagents to run scripts with the venv python only.
  - K = 18 GPU tables need about 11 GB host memory: use `--rss=16`.
- **One heavy job at a time.** Long jobs go in the background (`run_in_background`); wait for the completion notification, don't poll.
- **Python:** the venv `python`; use `-I` only when reading downloaded or untrusted data.
- The old Windows PC rules (`run_capped.ps1`, PowerShell, `lean_replay.ps1`) apply only when working on that PC.
  On the old PC: never kill forge-loop/retrobot processes (they are the user's).
- **Never kill processes you didn't start.**
- **Production server:**
  - **Never use the user's production server (ssh alias `kamator-prod`) for this project** unless the user explicitly asks in the current conversation.
  - Never read or print its private key.
  - Never touch its services (manager-api, gateway, Postgres, Redis).
  - The dedicated compute box now exists (above); sizing notes in `paper/handoff_compute_box.md`.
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
| `experiments/eNNN_*.py` | numbered experiments (latest ≈ e346); each docstring states claim, check and usage |
| `experiments/run_capped.sh` | capped runner on the Linux box (mandatory); `run_capped.ps1` on the old PC |
| `experiments/lean/` | Lake project `CollatzLean` (Mathlib pinned by git rev in `lakefile.toml`; toolchain `leanprover/lean4:v4.35.0`) |
| `experiments/lean_replay.sh` (`.ps1` on the old PC) | standard-of-truth replay: compile → axioms → sorry scan → leanchecker |
| `experiments/leanchecker_batches.ps1` | replay every module of the built project |
| `sources/` | untrusted downloads (git-ignored), incl. `eljaouhari_audit/repo` |
| `docs/` | generated proof map/summary of Lean modules |

**Lean commands (Linux box):**

```bash
cd experiments/lean && ../run_capped.sh --mem=0 --nodata --rss=16 --cores=16 --timeout=3000 lake build <Module>
cd .. && ./lean_replay.sh lean/File.lean Ns.thm1,Ns.thm2      # compile, axioms, sorry scan, leanchecker
```

(On the old Windows PC: `lean_replay.ps1` / PowerShell as before.)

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
- Haar packaging and L² density: LEAN (2026-12-31). The law of Y_x is a measure on ℤ₃ (`BetLawMeas`); sup E_n < ∞ ⇒ L² density for any finite μ (`BetL2Z3.memLp_two_of_E_bdd`). Haar-a.e. L² density of Y_x on x ≡ 2 mod 3 at θ = 3/5 and θ = 101/200 (`BetHaar35.ae_L2_35`, `ae_L2_101`, generic `ae_L2_gen`), and on x ≡ 5 mod 9 at θ = 251/500 (`BetL2Z3.ae_L2_502`).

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
- **Exceptional set:** a measure-zero supercritical branch tree (INFERENCE); the old "dimension ≈ 0.82 at θ = 0.51" is withdrawn (l2_geometry §7.5, overlap_locus §3/§6); B = {Q unbounded} is G_δ.
- **Elementary mean bound** (PROVED paper): per-shell boundedness for θ > 0.51365.

**In flight / next (updated 2026-12-22; orders 28 worked through).**
- **LE₂ main line, l2_geometry §7.8c–o.**
  - Fixed-window LE₂-W is dead. The (P)+(LS)+(T) split is dead.
  - (P) is VERIFIED to k = 14 (class max 0.347 → ⅓) but unproved, with no small closed recursion.
  - Pointwise concentration of π_k/π_{k−1} is trivial (§7.8l review). X_k = π_k|P_k| converges per g to a low-digit function (§7.8l, e341).
  - The half-window LE₂-H (w = ⌈k/2⌉+2) has max ≤ 0.41 (k ≤ 13, θ ∈ {0.5, 0.51, 0.6}); it implies LE₂.
    - Given (P), its open content is the phase-factor bound (§7.8m review: a restatement of the 7.8e KILL).
    - The 3-adic arrangement lowers the max compared with a random arrangement (§7.8n).
- **Persistent branches = overlap roots** (E1, D2, R1b; overlap_locus.md).
  - Regrowth (§7.8o + review): mostly a restatement of 7.8h. The root-class prediction is withdrawn (stable root-ball excess; E1's class 0.38–0.39). The k = 13 LE₂-H max is a generic class, not E1's.
  - Numerical θ_c(E1) ≈ 0.564; computer-assisted ≥ 0.5621 (e496 renewal); **Lean ≥ 0.55** (`BetRenewE1Inf.E1_exceptional_renew`, 2027-01-01; was 0.511 via `BetOverlapFam`).
- **Lean.**
  - Done 2026-12-22: `BetOverlapFam`, `BetPlancherel`, `BetDlog` and `BetPoisson` (the full Poisson identity, `QgInf_poisson`). With `C_plancherel_dlog`, the per-lag Plancherel step is unconditional.
  - Done 2026-12-22 (coarse Theorem A_r, I36, plan `paper/bet2prime_Ar_lean_plan.md` R1–R7 all LEAN): `BetArPoly`, `BetArBlock`, `BetArAvg.thmAr_finite`, `BetArTrunc`, `BetArCertK` (kernel tables, ~11 min build), `BetArCert.thmAr_502`, `BetArInf.thmAr_502_inf` / `ae_502`: at θ = 251/500 < θ*, the coset average of Q_m on g ≡ 5 mod 9 is bounded (constant 3^6/δ ≈ 4.2e5). Only a third of the minus half; Haar-a.e. packaging not in Lean.
  - `decide +kernel` certificates: split checks into chunks (memory grows within one declaration); keep the kernel file Mathlib-free, assembly elsewhere.
  - Done 2026-12-22: `BetLayerFourier` (layer Parseval: Σ_{3∤k}|κ̂_{n+1}|² = Q_{n+1} − Q_n, coordinate-generic) and `BetLayerPoisson` (`layer_poisson`, `layer_quotient`: λ_{n+1} = W_θ-average over 3∤k).
  - **Next lemma:** Lemma CE (finite Fourier-slice identity, l2_geometry §7.8e).
  - Lean builds need `run_capped.sh --mem=0 --nodata --rss=16`.
- **Before framing a programme-level consequence, grep §7.8e/f/h.** Three 2026-12-22 readings were restatements or overreach (7.8l, 7.8m, 7.8o).
- **θ = 0.501, whole minus half closes at depth 9** (e348, 27 cosets, margin 5.4e−5; fresh agent HOLDS WITH CAVEATS). Given Theorem A_r, a.e. L² density at θ = 0.501: PROVED (paper), computer-assisted and now rigorous (e384: exact rationals at depth ≤ 7, proven float64 error bounds at depth 8–9, worst margin 5.41e−5; fresh review HOLDS WITH CAVEATS; e385 audits DQ_r case (iii) at r = 6..9), single θ, not LEAN. The depth-9 limit is θ ≈ 0.50098; θ_c = 0.500242 is the hard limit of finite-depth coset certificates (−1 renewal, outline §5b). Barrier side PROVED (computer-assisted, 2026-12-25): on (½, 0.50024], φ_r → ∞ (e393) and A₂ + φ_r ≥ 1 at every depth (e394). Closing side PROVED too (computer-assisted, e398 robust residue certificate, reviewed): φ_r → 0 for θ ∈ [0.50025, 0.9]. So the −1 threshold is two-sided in (0.50024, 0.50025). The a.e. consequence on the minus half still needs CONJ M.
- **Dead (2026-12-22):** I37/I38 blow-up and shell-monotonicity framing. It restates §5b; CONJ Ms is false at 0.5002 (e366 exact window chain); ν's energy is infinite on (½, θ_c]. Before any claim about −1, shells or cosets, **grep outline §5b** (e229, e234–e238).
- Z-track (Collatz zeta, collatz_zeta.md): Z1 PROVED (paper), Z2 edge ≈ 0, Z3 parked.
- Other Lean candidates: Lemma CE (finite Fourier-slice identity, l2_geometry §7.8e); the Z1 identity.

## 6. Writing conventions

- Notes in plain, precise English. State the label next to each claim, and give numbers with their n, θ and which g were checked.
- Experiments: `experiments/eNNN_short_name.py`. The docstring gives the claim, the check, any wrong variant and the usage. Print errors against exact or independent computations.
- Keep `LOG.md` entries short: what was done, the numbers, the label, the next step. Put details in the topical note.
