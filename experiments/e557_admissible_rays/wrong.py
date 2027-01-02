"""Wrong variants (must fail) and controls.
W1 tripled family B alone: carrying factor has NO Z_3 root = 8 mod 9 (complete tree), F_B = h_B(x^3) has NO Z_3 root
   = 2 mod 3 (complete x-level tree), although the naive test F_B(2) = 0 mod 3 passes and h_B has a Hensel root = 5 mod 9.
W2 front pairs whose D1 has a Hensel root only in class 2 or 5 mod 9 (class 8 rigorously empty), spliced with family B.
W3 Capelli cube test on a polynomial whose root IS a cube (y^2 - 8, y^3 - 2*... ): must return None; degree sets on h(x^3) must fail.
W4 the (1,3)|(3,1) splice with m-scaling 2 (doubling) instead of 3: -1 is not a square, so no Z_3 root = 1 mod 3 from alpha'.
"""
import sympy as sp
from lib import *
from splice import cube_cert
from generic import check
print("W1: tripled family B alone")
for m in range(1, 11):
    u2 = (3,) + (2,) * m + (1, 1); v2 = (1, 1) + (2,) * m + (3,)
    o = check(u2, v2, -1)
    h, a, j = strip_trivial(Dcoeffs(u2, v2))
    F = compose_cube(h)
    print(f"  m={m}: deg h={o['deg']} class8={o['st8']} adm={o['adm']} x-tree(2 mod 3)={o.get('x_tree_2mod3')} "
          f"naive F(2) mod 3 = {pev(F, 2) % 3}; h classes with certs: {[r for r in range(9) if classify(h, r, 9)[1]]}")
print("W2: front pairs with root 2 or 5 mod 9 only, spliced with family B (k = 0, 3)")
for (u1, v1) in [((1, 2, 2), (3, 1, 1)), ((1, 1, 4), (3, 2, 1)), ((1, 2, 3), (3, 1, 2)), ((2, 2, 2), (4, 1, 1))]:
    hh, _, _ = strip_trivial(Dcoeffs(u1, v1))
    cl = [r for r in range(9) if classify(hh, r, 9)[1]]
    for k in (0, 3):
        for m in (3, 5, 8):
            u2 = (3,) + (2,) * m + (1, 1); v2 = (1, 1) + (2,) * m + (3,)
            o = check(u1 + (1,) * k + u2, v1 + (1,) * k + v2, -1)
            print(f"  front {u1}|{v1} (D1 root classes mod 9 {cl}) k={k} m={m}: deg={o['deg']} class8={o['st8']} adm={o['adm']} x-tree={o.get('x_tree_2mod3')}")
print("W3: Capelli cube test on cubes")
for hc in ([1, 0, -8], [1, 0, 0, -2], [1, 0, -27 * 4]):   # y^2-8 (root 2sqrt2=(sqrt2)^3), y^3-2?, y^2-108 = (sqrt(108)=6 sqrt3=(sqrt3)^3*2?)
    print("  h =", hc, "cube_cert:", cube_cert(hc, 500), "direct degset h(x^3):", degset_irreducible(compose_cube(hc))[0])
print("W4: doubling instead of tripling, front (1,3)|(3,1), family B, k=0")
for m in (3, 5):
    u2 = (3,) + (2,) * m + (1, 1); v2 = (1, 1) + (2,) * m + (3,)
    P = Dcoeffs((1, 3) + u2, (3, 1) + v2); h, a, j = strip_trivial(P)
    if not degset_irreducible(h)[0]: print("  reducible, skip"); continue
    F2 = []
    for i, c in enumerate(h):
        F2.append(c)
        if i < len(h) - 1: F2.append(0)
    print(f"  m={m}: h class 1 mod 3 tree {classify(h, 1, 3)[:2]}; F=h(x^2) class 2 mod 3 tree {classify(F2, 2, 3)[:2]}")
