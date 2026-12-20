"""Lemma C jet hierarchy (outline 5d): weight of pairs whose derivatives Delta^(n)(z0), n >= 3, are all degenerate.
Level 1 (mod 9): uses letters (a, u) vs (b, v) and g mod 27; Delta^(n) mod 9 = sum_{i<2} 3^i (A_i^n g^-A_i - B_i^n g^-B_i), period 6 in n.
Level 2 (mod 27): among level-1-degenerate tuples, add third letters (w, x); Delta^(n) mod 27 = sum_{i<3} ..., period 18 in n.
'Degenerate at level t' = v(Delta^(n)) >= t+1 for every n >= 3 (all residues of n mod the period; n in 3..3+period).
theta = 1/2, shell 1 (g + 1 not 0 mod 9), first letters a = b (mod 6), a != b.  Floats (weights 2^-x are exact binary).
Usage: python e259_jet_hierarchy.py
"""
gs = [g for g in range(81) if g % 3 == 2 and (g + 1) % 9]
p = lambda x: 2.0 ** (-x)

def jet(g, As, Bs, n, m):
    gi = pow(g, -1, 81); s = 0
    for i, (A, B) in enumerate(zip(As, Bs)):
        s += 3 ** i * (pow(A, n, m) * pow(gi, A, m) - pow(B, n, m) * pow(gi, B, m))
    return s % m

tot = 0.0; lev1 = []; w1 = 0.0
for a in range(1, 40):
    for b in range(1, 40):
        if a == b or (a - b) % 6: continue
        for u in range(1, 13):
            for v in range(1, 13):
                w = p(a) * p(b) * p(u) * p(v) / len(gs)
                for g in gs:
                    tot += w
                    if all(jet(g, (a, a + u), (b, b + v), n, 9) == 0 for n in range(3, 9)):
                        lev1.append((a, u, b, v, g, w)); w1 += w
print(f"level 1 (mod 9) degenerate share = {w1 / tot:.5f}  ({len(lev1)} tuples)")
w2 = 0.0; w2tot = 0.0
for (a, u, b, v, g, w) in lev1:
    for x in range(1, 13):
        for y in range(1, 13):
            ww = w * p(x) * p(y); w2tot += ww
            As = (a, a + u, a + u + x); Bs = (b, b + v, b + v + y)
            if all(jet(g, As, Bs, n, 27) == 0 for n in range(3, 21)):
                w2 += ww
print(f"level 2 (mod 27) degenerate share among level-1 = {w2 / w2tot:.5f};  overall = {w2 / tot:.6f}")
