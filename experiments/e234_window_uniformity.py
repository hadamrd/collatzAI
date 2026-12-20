"""e234: within shell s = v3(g0+1), how much does f_r(B) vary across depth-r cosets? (window r <= 2s vs beyond)
Reads data/e224_dump_r7_0.5_0.6.json (exact truncated fT per coset)."""
import json, sys
d = json.load(open(sys.argv[1]))
thetas = sys.argv[2:]
for ti, t in enumerate(thetas):
    print(f"theta={t}")
    for r in range(3, 8):
        groups = {}
        for k, v in d.items():
            rr, g0 = map(int, k.split(','))
            if rr != r: continue
            s = 0; x = g0 + 1
            while x % 3 == 0 and s < r - 1: x //= 3; s += 1
            groups.setdefault(s, []).append(v[ti])
        row = []
        for s in sorted(groups):
            vals = groups[s]
            tag = 'W' if r <= 2 * s else ' '
            row.append(f"s={s}{tag} n={len(vals)} min={min(vals):.5f} max={max(vals):.5f} mean={sum(vals)/len(vals):.5f}")
        print(f"  r={r}: " + " | ".join(row))
