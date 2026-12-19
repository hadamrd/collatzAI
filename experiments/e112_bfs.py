"""e112 (queue item 41): exact BFS over relation states psi: Z = alpha Z' + beta (alpha = 2^k, beta in Z[1/2]).
Successor under letters (b,b'): alpha' = alpha 2^{b-b'}, beta' = 2^b (beta - 2^-b + alpha 2^-b') / 3, admissible iff
the bracket has 3-adic valuation >= 1.  Tests strong connectivity between the b=1 loop (1/2,-1/2) [Z'=2Z+1] and the
b=2 family (1/2, 1/2) [Z'=2Z-1], (1/4, 3/4) [Z'=4Z-3]; checks the diagonal (1,0) is never reached (Lemma B).
Bounded: letters <= LMAX, |k| <= KMAX, height(beta) <= HMAX, at most CAP states.  usage: e112_bfs.py [LMAX KMAX HMAX CAP]"""
import sys
from fractions import Fraction as F
from collections import deque
LMAX, KMAX, HMAX, CAP = (int(a) for a in (sys.argv[1:5] if len(sys.argv) > 4 else (8, 24, 2**24, 200000)))
def v3(fr):
    n = fr.numerator
    if n == 0: return 99
    c = 0
    while n % 3 == 0: n //= 3; c += 1
    return c
def succ(st):
    k, beta = st; alpha = F(2)**k
    for b in range(1, LMAX+1):
        for bp in range(1, LMAX+1):
            br = beta - F(1, 2**b) + alpha*F(1, 2**bp)
            if v3(br) < 1: continue
            k2 = k + b - bp; beta2 = F(2**b)*br/3
            if abs(k2) > KMAX or max(abs(beta2.numerator), beta2.denominator) > HMAX: continue
            yield (k2, beta2)
def bfs(src, targets):
    seen = {src: 0}; dq = deque([src]); hit = {}
    while dq and len(seen) < CAP:
        s = dq.popleft()
        for t in succ(s):
            if t not in seen:
                seen[t] = seen[s] + 1; dq.append(t)
                if t in targets and t not in hit: hit[t] = seen[t]
    return seen, hit
names = {(-1, F(-1, 2)): "loop 2Z+1", (-1, F(1, 2)): "b2 2Z-1", (-2, F(3, 4)): "b2 4Z-3",
         (0, F(0)): "DIAGONAL", (-2, F(-1, 4)): "feed 4Z+1", (-3, F(-7, 8)): "loop 8Z+7"}
for src in [(-1, F(-1, 2)), (-1, F(1, 2)), (-2, F(3, 4)), (-2, F(-1, 4))]:
    seen, hit = bfs(src, set(names))
    print(f"from {names[src]:10s}: {len(seen)} states; reached " +
          ', '.join(f"{names[t]} (depth {d})" for t, d in sorted(hit.items(), key=lambda x: x[1])))
