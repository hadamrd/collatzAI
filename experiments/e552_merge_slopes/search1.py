import sys
from sm import *
D = int(sys.argv[1]); R2 = int(sys.argv[2])
df, pf = bfs(D, R2, True); db, pb = bfs(D, R2, False)
print(len(df), len(db))
for k in range(-D, D + 1):
    best = None
    for s in df:
        if s[0] == k and s in db and s != Z:
            L = df[s] + db[s]
            if best is None or L < best[0]: best = (L, s)
    if best is None: print(k, None); continue
    L, s = best
    w = trace(pf, s)[::-1] + trace(pb, s)
    tr = run(w)
    P, Pp = paths(w)
    print(k, L, tr[-1] == Z, P, Pp, [t[0] for t in tr])
