# Handoff: what machine would speed up the collatzAI research

**For:** an AI agent with a coding assistant, in a separate workspace, asked to choose, provision and prepare a compute machine for this project.
**Date:** 2026-12-21.
**Repo:** public, github.com/hadamrd/collatzAI. Read `paper/l2_geometry.md` and `experiments/e260`–`e266` for the workloads described below.

## 1. What the project computes

This is pure mathematics: 3-adic self-similar measures related to the Collatz problem. "Results" are Lean 4 proofs and exact-rational certificates. Numerics are evidence, not results. There are three kinds of workload.

| workload | tooling | parallelism | resource profile |
|---|---|---|---|
| **W1. Exhaustive 3-adic enumerations** (the main bottleneck) | Python + numpy (FFT, `np.add.at` scatter) | embarrassingly parallel over the parameter g (independent jobs) | CPU-bound, float64, low memory |
| **W2. Exact-rational certificates** | Python `fractions`, plus some exact integer DP | mostly single-threaded per instance; several instances can run in parallel | CPU + RAM, no GPU benefit |
| **W3. Lean 4 / Mathlib proofs** | `lake build` + `leanchecker` (elan toolchain, ~622 MB) | a few parallel files per build | 3.5–8 GB peak RAM per heavy file, CPU-bound, no GPU benefit |

## 2. How W1 scales (sizing comes from this)

- The level is n (precision 3^n). For each g mod 3^n, the code builds the law of a random variable mod 3^n by a recursion costing about 2·9^{n−1} scatter operations. It then does one FFT of size 3^{n−1}.
- An exhaustive scan over all g ≈ (2/3)·3^n values therefore costs **≈ 27^n**: each extra level is **×27 work**.
- Memory per job is tiny: arrays of size 3^n, under 1 GB up to n = 12 per process. Total RAM is never the W1 limit.

Current state: everything runs on the user's desktop, deliberately capped at 10 % CPU and one job at a time.
- n = 7 exhaustive takes ~9 min under the cap, i.e. ≈ 15 core-minutes.

Rough extrapolation with the current unoptimized code:

| level n | core-hours | wall time on 64 cores |
|---|---|---|
| 8 | ~7 | ~7 min |
| 9 | ~180 | ~3 h |
| 10 | ~5,000 | ~3.5 days |

A 10–50× code speedup is realistic (see §5), which makes n = 10 a ~2–8 h job on 64 cores.

**The scientific target:** a measured decay rate (≈ 0.56 per layer) is known only up to layer k = 7. The research needs k = 9–10 to see whether it holds or stalls. Each layer k needs level n = k+1.

## 3. Recommended machine

**Tier A (recommended, best value): a dedicated CPU server.**
- **CPU:** 64–128 physical cores (AMD EPYC Genoa/Turin class, or equivalent), good float64 throughput.
- **RAM:** 256 GB (512 GB if cheap). This lets ~16 Lean jobs and many W1 workers run at once.
- **Disk:** 1–2 TB NVMe (Mathlib caches, result dumps).
- **OS:** Linux (Ubuntu LTS), with cgroups available.
- **Typical source:** a dedicated bare-metal rental (monthly), or cloud spot/preemptible compute-optimized instances for bursts.

**Tier B (optional): Tier A plus one datacenter GPU with strong FP64** (H100/H200/B200 class; consumer GPUs have weak FP64).
- It helps only W1, and only after porting the law recursion and FFTs to CuPy/JAX. The scatter `np.add.at` becomes a segmented sum, and batching over g is natural.
- Expected gain over Tier A: maybe another 5–20× on W1, nothing on W2/W3.
- **A B200 specifically is overkill.** It is worth using if it is already available for free; it is not worth renting by the hour for this project. One mid-range FP64 GPU is enough.

**Not needed:** multi-GPU, InfiniBand, large GPU memory, or ML frameworks.

## 4. Hard requirements and constraints

- **Must be a separate machine.** It must never be the user's production server, which hosts an unrelated service. Do not reuse its SSH keys.
- No secrets in the repo or in logs. Credentials go through the user's own secret store, never pasted into chat.
- **Downloaded archives are untrusted.** Put each in its own empty directory, read any build script fully before running it, and keep our scripts separate.
- **Still cap every job,** even on a dedicated box: wall-clock timeout plus a memory limit (systemd-run / cgroups). Runaway jobs have hurt the user's machines before.
- Anything outward-facing (publishing, emailing, sharing data) needs the user's explicit OK.

## 5. Suggested setup work for the coder (in order)

1. Provision Tier A. Install Python 3.11+ with numpy/scipy, plus elan for Lean (toolchain per `experiments/lean/lean-toolchain`). Clone the repo.
2. **Parallel driver for W1:** split the g-range across processes (multiprocessing or GNU parallel). Write partial results to disk and merge. Start with `experiments/e263_layer_quotients.py` / `e264_layer_doob.py` at n = 8 and check that the numbers match the n = 7 runs logged in `paper/l2_geometry.md` §6.
3. **Speed up the law recursion** (`level_laws` in `experiments/e260_poisson_identity.py`):
   - replace `np.add.at` with `np.bincount(weights=…)`, or a numba kernel;
   - reuse level n−1 laws across the three lifts of g (already done in e264);
   - exploit the periodicity in the letter index.
   - Validate against the existing outputs to ~1e−13 before using it for new levels.
4. Only then consider a GPU port (Tier B).
5. **Lean:** the build must reproduce the existing banked theorems before new work. Run `leanchecker` on the outputs and record the peak memory per file.

## 6. What extra compute will and will not do

- **Will:** extend the evidence two or three levels deeper; certify sharper exact constants; estimate the dimension of an exceptional set; make Lean iteration fast.
- **Will not:** produce the missing proof. The open step is a theorem (call it "layer equidistribution"), and the machine only tests it harder and faster. Frame the purchase as "evidence + certificates + Lean throughput", not as "compute our way to a proof".
