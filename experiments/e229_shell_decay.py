"""Per-shell decay of the Cauchy-Schwarz loss f_r (orders (10) main line, Lemma D').
Reads the per-coset dump of e224 (E224_DUMP=file) and tabulates mean / max of f_r over depth-r cosets B,
grouped by s = v3(g0 + 1) (g0 = coset rep mod 3^(r-1); s = r-1 means the coset contains -1).
Usage: python e229_shell_decay.py dump.json theta_index"""
import json, sys
d = json.load(open(sys.argv[1])); ti = int(sys.argv[2])
rows = {}
for key, vals in d.items():
    r, g0 = map(int, key.split(','))
    s = 0; x = g0 + 1
    while x % 3 == 0 and s < r - 1: x //= 3; s += 1
    if r == 2: s = 1
    rows.setdefault((r, s), []).append(vals[ti])
R = max(r for r, _ in rows)
print("mean f_r by shell s (rows) and depth r (cols); '*' marks the coset containing -1 (s = r-1)")
for s in range(1, R):
    line = []
    for r in range(2, R + 1):
        v = rows.get((r, s))
        line.append(f"{sum(v)/len(v):.6f}{'*' if s == r-1 else ' '}" if v else "    -    ")
    print(f"s={s}: " + "  ".join(line))
