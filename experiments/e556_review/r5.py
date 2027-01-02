"""mod-p factor degree patterns of h_m for small p (looking for a uniform-in-m argument)."""
import sympy as sp
y = sp.symbols('y')
def Wc(u):
    T = sum(u); S = 0; d = {}
    for i, a in enumerate(u):
        S += a; d[T - S] = d.get(T - S, 0) + 3**i
    return d
def h_of(m, k):
    u2 = (3,) + (2,) * m + (1, 1); v2 = (1, 1) + (2,) * m + (3,)
    a, b = Wc((4, 1, 2) + (1,) * k + u2), Wc((1, 5, 1) + (1,) * k + v2); n = max(list(a) + list(b))
    cs = [a.get(e, 0) - b.get(e, 0) for e in range(n, -1, -1)][:-1]
    out = []; acc = 0
    for c in cs: acc += c; out.append(acc)   # synthetic division by (y-1)
    assert out[-1] == 0; return out[:-1]
for p in (2, 5, 7):
    row = []
    for m in range(2, 41):
        h = h_of(m, 12)
        Hp = sp.Poly(h, y, modulus=p)
        sqf = sp.degree(sp.gcd(Hp, Hp.diff()), y) == 0
        degs = sorted(sp.degree(f, y) * e for f, e in Hp.factor_list()[1])
        row.append((m, len(h) - 1, sqf, degs))
    print("p =", p)
    for r in row: print("  ", r)
