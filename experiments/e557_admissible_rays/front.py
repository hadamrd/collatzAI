"""Search front pairs (u1, v1): equal L, T, first letters differ; the part of D1 = W_u1 - W_v1 outside y, y-1 has a
Hensel-certified Z_3 root = 8 mod 9 (complete residue tree on class 8 mod 9). Report also c = v3(D1'(alpha)).
Also counts pairs with root in class 2 or 5 mod 9 only (wrong-class controls)."""
import sympy as sp
from lib import *
def comps(T):
    for msk in range(1 << (T - 1)):
        w, c = [], 1
        for i in range(T - 1):
            if msk >> i & 1: w.append(c); c = 1
            else: c += 1
        w.append(c); yield tuple(w)
found = []; wrong = []
if __name__ != "__main__": raise SystemExit
for T in range(3, 11):
    byL = {}
    for u in comps(T): byL.setdefault(len(u), []).append(u)
    for L in sorted(byL):
        ws = byL[L]
        for i in range(len(ws)):
            for j in range(i + 1, len(ws)):
                u, v = ws[i], ws[j]
                if u[0] == v[0]: continue
                cs = Dcoeffs(u, v)
                if not cs: continue
                h, a, jj = strip_trivial(cs)
                if len(h) < 2: continue
                st8, c8, _ = classify(h, 8, 9)
                if c8:
                    al = newton_root(h, c8[0][0], 60)
                    c = v3(pev(deriv(cs), al))   # v3 of D1'(alpha) (full D1)
                    found.append((T, L, u, v, c, st8))
                else:
                    st2, c2, _ = classify(h, 2, 9); st5, c5, _ = classify(h, 5, 9)
                    if (c2 or c5) and st8 == 'done': wrong.append((T, L, u, v, bool(c2), bool(c5)))
    if len(found) >= 12: break
for f in found[:20]: print("FOUND", f)
print("n found", len(found), "n wrong-class (root 2 or 5 mod 9 only, class 8 rigorously empty)", len(wrong))
for w in wrong[:5]: print("WRONG", w)
