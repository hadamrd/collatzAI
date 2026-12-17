#!/usr/bin/env bash
# remote_second_kernel.sh FILE.lean DECL [DECL ...]
# Independent re-check of chosen theorems on the retrobot server (ssh kamator-prod), every step in a cgroup:
#   1. lean -o FILE.olean                (Lean's C++ kernel, as usual)
#   2. leanexport MODULE -- DECL...      (lean4export 3.1.0: the DECLs and everything they depend on)
#   3. nanoda_bin                        (independent Rust kernel; Nat/String extensions on)
# Only propext, Classical.choice, Quot.sound are permitted (NOT Lean.trustCompiler: native_decide would fail);
# any other axiom (sorryAx, trustCompiler, ...) is a HARD error.
# nanoda pretty-prints the checked statements back (independent read-back of what was proved).
# Env: TO=seconds per step (default 3600); KEEP_EXPORT=1 keeps work/MOD.export (for tamper tests).
set -euo pipefail
F="$1"; shift; B=$(basename "$F"); MOD="${B%.lean}"; DECLS="$*"
scp -q -o BatchMode=yes "$F" "kamator-prod:lean-remote/work/$B" 2>&1 | grep -v "Permanently added" || true
ssh -o BatchMode=yes -o ServerAliveInterval=60 -o ServerAliveCountMax=10 kamator-prod "MOD='$MOD' B='$B' DECLS='$DECLS' TO='${TO:-3600}' KEEP='${KEEP_EXPORT:-0}' bash -s" <<'REMOTE' 2>&1 | grep -v "Permanently added" | tee "$F.nanoda.log"
set -u
T="$HOME/lean-remote/toolchain/lean-4.35.0-linux"; W="$HOME/lean-remote/work"; cd "$W"
LP="$W:$T/lib/lean"
# cap NAME MEM cmd...   (own systemd scope = own cgroup; over MEM only this job is OOM-killed)
# PATH: sudo resets it to secure_path, and leanexport runs `lean --print-prefix` to find the sysroot.
cap() {
  local name="$1" mem="$2"; shift 2
  sudo systemd-run --scope --quiet --collect --unit="sk-$name-$(date +%s)-$$" \
    -p MemoryMax="$mem" -p MemorySwapMax=0 -p CPUQuota=100% -p IOWeight=10 --nice=19 \
    --uid="$(id -u)" --gid="$(id -g)" --setenv=HOME="$HOME" --setenv=LEAN_PATH="$LP" \
    --setenv=PATH="$T/bin:/usr/local/bin:/usr/bin:/bin" \
    /usr/bin/time -f "[cap:$name] exit=%x wall=%es maxRSS=%MkB" timeout "$TO" "$@"
}
echo "== 1. compile $B -> $MOD.olean"
cap compile 2500M "$T/bin/lean" -o "$W/$MOD.olean" "$W/$B" > "$W/$MOD.compile.log" 2>&1 || { tail -5 "$W/$MOD.compile.log"; exit 1; }
grep -E "axioms|\[cap" "$W/$MOD.compile.log"
echo "== 2. export $DECLS"
cap export 2500M sh -c "\"$T/bin/leanexport\" $MOD -- $DECLS > \"$W/$MOD.export\"" || exit 1
ls -la "$W/$MOD.export" | awk '{print "export bytes:", $5}'
PP=$(printf '"%s",' $DECLS); PP="[${PP%,}]"
cat > "$W/$MOD.nanoda.json" <<EOF
{ "export_file_path": "$W/$MOD.export", "use_stdin": false,
  "permitted_axioms": ["propext", "Classical.choice", "Quot.sound"],
  "unpermitted_axiom_hard_error": true, "nat_extension": true, "string_extension": true,
  "pp_declars": $PP, "pp_to_stdout": true,
  "pp_options": {"proofs": false, "indent": 2, "width": 110},
  "print_success_message": true }
EOF
echo "== 3. nanoda"
cap nanoda 2500M "$T/bin/nanoda_bin" "$W/$MOD.nanoda.json"; rc=$?
echo "== nanoda exit $rc"
[ "$KEEP" = 1 ] || rm -f "$W/$MOD.export"
exit $rc
REMOTE
