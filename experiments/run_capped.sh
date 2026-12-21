#!/usr/bin/env bash
# run_capped.sh -- Linux capped runner for the compute box (replaces run_capped.ps1 there).
#   --mem=GB      address-space cap per process (prlimit --as); 0 = no cap (needed for CUDA/CuPy jobs,
#                 which reserve huge virtual ranges -- the container's own 32 GB cgroup still applies)
#   --cores=N     pin to N cores (taskset), chosen from the least-loaded end of the CPU list
#   --timeout=S   wall-clock kill (whole process group, SIGTERM then SIGKILL after 30 s)
#   nice 10 always (the box is shared).
# Usage: ./run_capped.sh --mem=4 --cores=16 --timeout=1800 python e267_x.py args
# Self-test: ./run_capped.sh --mem=0.5 selftest   (must print MemoryError)
set -euo pipefail
MEM=4; CORES=8; TO=1800
while [[ $# -gt 0 && "$1" == --* ]]; do
  case "$1" in
    --mem=*) MEM="${1#--mem=}";;
    --cores=*) CORES="${1#--cores=}";;
    --timeout=*) TO="${1#--timeout=}";;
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
PRE=()
if [[ "$MEM" != 0 ]]; then
  BYTES=$(python3 -c "print(int(float('$MEM')*(1<<30)))")
  PRE=(prlimit --as="$BYTES")
fi
echo "[run_capped] mem=${MEM}G cores=$CORES ($CPUS) timeout=${TO}s nice=10 :: $*" >&2
T0=$(date +%s)
set +e
timeout -k 30 "$TO" "${PRE[@]}" nice -n 10 taskset -c "$CPUS" "$@"
RC=$?
set -e
echo "[run_capped] exit=$RC wall=$(( $(date +%s)-T0 ))s" >&2
exit $RC
