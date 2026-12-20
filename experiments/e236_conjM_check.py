"""e236: CONJ M test. Is the depth-r coset of g = -1 the maximiser of f_r(B) over all depth-r cosets of the minus half?
Reads an e224 dump (exact truncated fT per coset). Prints, per (theta, r): f at -1, max over the others, argmax, ratio."""
import json, sys
d = json.load(open(sys.argv[1])); thetas = sys.argv[2:]
bad = 0
for ti, t in enumerate(thetas):
    for r in range(3, 1 + max(int(k.split(',')[0]) for k in d)):
        M = 3 ** (r - 1); m1 = M - 1
        vals = {int(k.split(',')[1]): v[ti] for k, v in d.items() if int(k.split(',')[0]) == r}
        if m1 not in vals: continue
        others = {g: f for g, f in vals.items() if g != m1}
        g_arg = max(others, key=others.get)
        ok = vals[m1] >= others[g_arg]
        bad += not ok
        print(f"theta={t:>5} r={r}: f(-1)={vals[m1]:.6f}  max_other={others[g_arg]:.6f} at g0={g_arg} "
              f"ratio={others[g_arg]/vals[m1]:.3f} {'OK' if ok else 'VIOLATION'}")
print("violations:", bad)
