import mpmath as mp
from generic import check
for (N, m) in [(51, 25), (61, 30), (81, 40)]:
    u = (N,) + (1,) * m + (2,); v = (1,) * m + (N + 1, 1)
    o = check(u, v, +1)
    print(f"N={N} m={m}: |U|={len(u)} T(3U)={3*sum(u)} deg h={o['deg']} ({o['note']}) adm={o['adm']} "
          f"{ {k: o[k] for k in ('xh','cc','v_al1','shell') if k in o} } |s|-rho3={mp.nstr(o['gap'][1],6)}", flush=True)
