"""e458d: checks the character criterion (image of 2 in (Z/q)^*/<3> has even order) against the exact-mirror column of e458c (reads experiments/data/e458c_1000_1400.txt). duality.md section 11 / CORRECTION 11."""
from sympy import primitive_root, discrete_log, gcd
import re
rows = [l.split() for l in open('experiments/data/e458c_1000_1400.txt') if l.strip() and l.split()[0].isdigit()]
ok = bad = 0
for r in rows:
    q = int(r[0]); split = float(r[1]); mirr = float(r[2])
    g = primitive_root(q); a = discrete_log(q, 3, g); b = discrete_log(q, 2, g); m = gcd(a, q - 1); ordimg = m // gcd(b, m)
    crit = ordimg % 2 == 0; exact = mirr < 1e-12
    ok += crit == exact; bad += crit != exact
    if crit != exact: print("mismatch", q, mirr, ordimg)
print(f"criterion 'image of 2 in U/<3> has even order' vs exact mirror: {ok} agree, {bad} disagree")
