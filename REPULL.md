# Re-pulling the working environment

The repository holds everything needed to rebuild the working environment. On 2026-12-25 the shared GPU compute box was decommissioned, and the non-mandatory local material below was deleted from it. This file says where each piece comes from again.

## 1. The repository

```bash
git clone https://github.com/hadamrd/collatzAI.git
```

## 2. Python environment (was `~/venvs/collatz`, Python 3.12)

```bash
python3.12 -m venv ~/venvs/collatz
~/venvs/collatz/bin/pip install -r experiments/env/requirements.txt   # numpy, scipy, sympy, mpmath, numba, cupy-cuda13x
cp experiments/env/sitecustomize.py ~/venvs/collatz/lib/python3.12/site-packages/   # memory guard (RLIMIT_DATA cap)
```

- `cupy-cuda13x` is only needed for the GPU experiments. Drop it on a machine without CUDA 13.
- The memory guard matters on any machine with a hard memory cap: see CLAUDE.md §3.

## 3. Lean toolchain and Mathlib (were `~/.elan`, `experiments/lean/.lake`, `~/.cache/mathlib`)

```bash
curl https://raw.githubusercontent.com/leanprover/elan/master/elan-init.sh -sSf | sh   # read the script first
cd experiments/lean            # lean-toolchain pins leanprover/lean4:v4.35.0
lake exe cache get             # prebuilt Mathlib at the rev pinned in lakefile.toml (56a00585…)
lake build                     # all modules in `roots`; BetArCertK alone takes ~11 min
```

- Then run `experiments/lean_replay.sh` for the standard-of-truth replay. On a capped machine use `run_capped.sh --mem=0 --nodata --rss=16`.

## 4. Third-party sources (were `sources/`, git-ignored, untrusted)

Put each source in its own empty directory under `sources/`, and read any build script before running it.

| local path | origin | pinned commit / record |
|---|---|---|
| `sources/eljaouhari_audit/repo` | https://github.com/neljaouh/uniform-syracuse-atoms-lean | `e4a195f` |
| `sources/eljaouhari_zenodo_23377671/tex` | https://zenodo.org/records/23377671 | record 23377671 |
| `sources/openai_math/repo` | https://github.com/openai/math | `25d68c07` |
| `sources/grh-lean/repo` | https://github.com/lsernau/grh-lean | `72fead1` (**never import or build**, CLAUDE.md §3) |
| `sources/akiyama_pis_tile/p.pdf` | S. Akiyama, "Self affine tiling and Pisot numeration system" (author's preprint `Pis_tile.pdf`; the URL was not recorded) | — |

Other literature (Tao arXiv:1909.03562, Pratiher arXiv:1608.03600, and the references in `paper/bet2prime_prior_art.md`) is cited in the notes and was read online.

## 5. Regenerable numeric data (git-ignored, deleted)

These files were deleted:
- `experiments/data/*.npz` and `*.npy` (e267, e283, e293, e305, e324 tables and samples, about 1.4 GB);
- the run logs `experiments/data/*.log` (e267, e305, e324, e348, e365).

Their summaries are committed next to them as `.txt` outputs. Rerun the matching `experiments/eNNN_*.py` (usage in each docstring) to regenerate the raw arrays.
