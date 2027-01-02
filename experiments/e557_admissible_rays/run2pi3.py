"""2pi/3 ray: tripled family A (N, 1^m, 2)|(1^m, N+1, 1), N odd, directly (no splice)."""
import sys, mpmath as mp
from generic import check
for (N, m) in [(5, 3), (7, 3), (9, 4), (11, 5), (13, 6), (15, 7), (17, 8), (21, 10), (25, 12), (31, 15), (41, 20)]:
    u = (N,) + (1,) * m + (2,); v = (1,) * m + (N + 1, 1)
    o = check(u, v, +1, directF=(N + m < 25))
    print(f"N={N} m={m}: |U|={len(u)} T(3U)={3*sum(u)} deg h={o['deg']} ({o['note']}) class8={o['st8']} adm={o['adm']} "
          f"{ {k: o[k] for k in ('xh','cc','v_al1','shell','directF','x_tree_2mod3') if k in o} } "
          f"|s|-rho3 in [{mp.nstr(o['gap'][0],6)}, {mp.nstr(o['gap'][1],6)}]", flush=True)
