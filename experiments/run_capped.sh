#!/usr/bin/env bash
# run_capped.sh -- Linux capped runner for the compute box (replaces run_capped.ps1 there).
#   --mem=GB      address-space cap per process (prlimit --as); 0 = no cap (needed for CUDA/CuPy jobs,
#                 which reserve huge virtual ranges -- the container's own 32 GB cgroup still applies)
#   --cores=N     pin to N cores (taskset), chosen from the least-loaded end of the CPU list
#   --timeout=S   wall-clock kill (whole process group, SIGTERM then SIGKILL after 30 s)
#   --nodata      Lean only: skip RLIMIT_DATA (Lean reserves large private mappings; pthread_create fails
#                 under it). The process-group RSS watchdog stays on; use with --mem=0 --rss<=16.
#   --rss=GB      per-process RLIMIT_DATA hard cap (kernel: allocation fails with MemoryError) AND a resident-memory
#                 watchdog on the whole job (process-group sum), default 12; watchdog polls every 2 s, SIGKILL when exceeded. Needed because --mem=0 GPU jobs have no other host-memory cap, and the pod has
#                 memory.oom.group set: one process over the 32 GB cgroup kills the WHOLE container (workspace restart).
#                 (2026-12-21: two container restarts were OOM kills of our python jobs, the second a 31.7 GB e293 K=14.)
#   nice 10 always (the box is shared).
# Usage: ./run_capped.sh --mem=4 --cores=16 --timeout=1800 python e267_x.py args
# Self-test: ./run_capped.sh --mem=0.5 selftest   (must print MemoryError)
set -euo pipefail
MEM=4; CORES=8; TO=1800; RSS=12; NODATA=0
while [[ $# -gt 0 && "$1" == --* ]]; do
  case "$1" in
    --mem=*) MEM="${1#--mem=}";;
    --cores=*) CORES="${1#--cores=}";;
    --timeout=*) TO="${1#--timeout=}";;
    --rss=*) RSS="${1#--rss=}";;
    --nodata) NODATA=1;;
    --) shift; break;;
    *) echo "unknown option $1" >&2; exit 2;;
  esac; shift
done
[[ $# -ge 1 ]] || { echo "usage: run_capped.sh [--mem=GB] [--cores=N] [--timeout=S] cmd args..." >&2; exit 2; }
if [[ "$1" == selftest ]]; then
  set -- python -c "b=[]
import sys
try:
    while True: b.append(bytearray(64<<20))
except MemoryError: print('MemoryError after', len(b)*64, 'MB (cap works)'); sys.exit(0)"
fi
# allowed CPU ids (the container mask need not be contiguous): take the last CORES of them
ALLOWED=$(awk '/Cpus_allowed_list/{print $2}' /proc/self/status | tr ',' '\n' | \
  awk -F- '{ if (NF==1) print $1; else for (i=$1;i<=$2;i++) print i }')
NCPU=$(echo "$ALLOWED" | wc -l); [[ "$CORES" -gt "$NCPU" ]] && CORES=$NCPU
CPUS=$(echo "$ALLOWED" | tail -n "$CORES" | paste -sd, -)
# hard kernel caps: RLIMIT_DATA always (CUDA-compatible: its reservations are PROT_NONE), RLIMIT_AS when --mem != 0.
# The venv's sitecustomize.py applies COLLATZ_DATA_GB (default 12) to every python; keep the two in step.
DBYTES=$(python3 -c "print(int(float('$RSS')*(1<<30)))")
export COLLATZ_DATA_GB="$RSS"
PRE=(prlimit --data="$DBYTES")
if [[ "$MEM" != 0 ]]; then
  BYTES=$(python3 -c "print(int(float('$MEM')*(1<<30)))")
  PRE=(prlimit --data="$DBYTES" --as="$BYTES")
fi
if [[ "$NODATA" == 1 ]]; then
  [[ "$MEM" != 0 ]] && { echo "[run_capped] --nodata needs --mem=0" >&2; exit 2; }
  PRE=(env)
fi
echo "[run_capped] mem=${MEM}G rss<=${RSS}G cores=$CORES ($CPUS) timeout=${TO}s nice=10 :: $*" >&2
T0=$(date +%s)
RSSKB=$(python3 -c "print(int(float('$RSS')*(1<<20)))")
set +e
# timeout puts the job in its own process group (pgid = its pid): the watchdog sums RSS over that group
timeout -k 30 "$TO" "${PRE[@]}" nice -n 10 taskset -c "$CPUS" "$@" &
JOB=$!
KILLED=0
while kill -0 "$JOB" 2>/dev/null; do
  USED=$(ps -eo pgid=,rss= | awk -v g="$JOB" '$1==g {s+=$2} END {print s+0}')
  if [[ "$USED" -gt "$RSSKB" ]]; then
    echo "[run_capped] RSS watchdog: ${USED} kB > ${RSSKB} kB, killing job" >&2
    kill -KILL -- "-$JOB" 2>/dev/null; KILLED=1; break
  fi
  sleep 2
done
wait "$JOB"; RC=$?
[[ "$KILLED" == 1 ]] && RC=137
set -e
echo "[run_capped] exit=$RC wall=$(( $(date +%s)-T0 ))s" >&2
exit $RC
