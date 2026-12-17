"""nanoda_tamper.py SRC.export W OUT_T1 OUT_T2  --  negative controls for the nanoda second-kernel check.

T1 (statement): theorem CoverCert.ctrl_five_not gets the TYPE of CoverCert.ctrl_five (Reach 2 5 5), keeping its
    proof of ¬Reach 2 5 4, so the TYPE CHECKER must reject. (The other direction is useless: ctrl_five_not's type
    expression comes later in the file, so the parser rejects a forward reference before any type checking.)
T2 (certificate): in the largest Nat literal of the export (a V-table chunk), set the low W bits to all ones.
    One table entry becomes 2^W - 1 > vmax, so some vRows slice evaluates to false and its `decide +kernel`
    proof must be rejected.
The untouched export must pass; both outputs must FAIL. Lean4export format 3.1.0 (NDJSON).
"""
import json
import sys

src, w, out1, out2 = sys.argv[1], int(sys.argv[2]), sys.argv[3], sys.argv[4]
lines = open(src, encoding="utf-8").read().split("\n")

names = {0: ""}
for ln in lines:
    if ln.startswith('{"in":'):
        o = json.loads(ln)
        kind, body = next((k, v) for k, v in o.items() if k != "in")
        part = str(next(v for k, v in body.items() if k != "pre"))
        pre = names[body["pre"]]
        names[o["in"]] = pre + "." + part if pre else part

thm = {}
for i, ln in enumerate(lines):
    if ln.startswith('{"thm":'):
        o = json.loads(ln)
        thm[names[o["thm"]["name"]]] = (i, o)

# T1: swap the statement
_, o5 = thm["CoverCert.ctrl_five"]
i5n, o5n = thm["CoverCert.ctrl_five_not"]
old_t = o5n["thm"]["type"]
assert o5["thm"]["type"] < old_t, "need a backward reference"
o5n["thm"]["type"] = o5["thm"]["type"]
t1 = list(lines)
t1[i5n] = json.dumps(o5n, separators=(",", ":"))
open(out1, "w", encoding="utf-8").write("\n".join(t1))
print(f"T1: CoverCert.ctrl_five_not type expr {old_t} -> {o5n['thm']['type']} (the type of ctrl_five)")

# T2: corrupt one table entry
best = None
for i, ln in enumerate(lines):
    if '"natVal"' in ln:
        o = json.loads(ln)
        if best is None or len(str(o["natVal"])) > len(str(best[1]["natVal"])):
            best = (i, o)
i, o = best
v = o["natVal"]
n = int(v)
n2 = n | ((1 << w) - 1)
assert n2 != n, "entry already all ones; pick another literal"
o["natVal"] = str(n2) if isinstance(v, str) else n2
t2 = list(lines)
t2[i] = json.dumps(o, separators=(",", ":"))
open(out2, "w", encoding="utf-8").write("\n".join(t2))
print(f"T2: literal at line {i + 1} ({n.bit_length()} bits): low entry {n & ((1 << w) - 1)} -> {(1 << w) - 1}")
