#!/usr/bin/env bash
# remote_lean.sh FILE.lean [MEM=2500M] [TIMEOUT_SEC=3600]
# Compile a core-Lean file on the retrobot server (ssh alias kamator-prod) instead of this PC.
# Server side: ~/lean-remote/run-capped.sh runs Lean 4.35.0 in its own cgroup (systemd scope):
# hard memory cap, no swap, 1 core, nice 19, timeout. Over the cap -> only that job is OOM-killed.
# Full log is copied back next to FILE as FILE.remote.log.
set -euo pipefail
F="$1"; MEM="${2:-2500M}"; TO="${3:-3600}"
B=$(basename "$F")
scp -q -o BatchMode=yes "$F" "kamator-prod:lean-remote/work/$B" 2>&1 | grep -v "Permanently added" || true
ssh -o BatchMode=yes kamator-prod "cd ~/lean-remote/work && ~/lean-remote/run-capped.sh '$B' '$MEM' '$TO'" 2>&1 \
  | grep -v "Permanently added" | tee "$F.remote.log"
