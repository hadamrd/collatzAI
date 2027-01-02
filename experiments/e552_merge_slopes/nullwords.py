"""Null words at E1: Pi(N) = 0 (vertex sum at x = 3/g, y = 1/g).  Forward normalized partial vertex sum
P_j = Pi(N_{<=j}) / m(N_{<=j}) evolves by P' = P/m_s + 1 = h_s(P):  h_R(w) = (g/3) w + 1, h_U(w) = g w + 1, P_0 = 1.
N null iff P_k = 0.  Along a null walk P_j in Z[g] (3-integral at both primes), so an R step needs g*w in 3Z[g].
Enumerate null words up to length LMAX (DFS, archimedean pruning), report contents, R-fraction extremes."""
import sys, math
from collections import Counter
LMAX = int(sys.argv[1])


def mulg(p, q): return (-3 * q, p - q)


def hR(w):
    x, y = mulg(*w)
    if x % 3 or y % 3: return None
    return (x // 3 + 1, y // 3)


def hU(w):
    x, y = mulg(*w)
    return (x + 1, y)


def nrm(w): p, q = w; return p * p - p * q + 3 * q * q


B = [0.0] * (LMAX + 2)
for l in range(1, LMAX + 2): B[l] = B[l - 1] + 3 ** (l / 2)
res = Counter(); ex = {}
sys.setrecursionlimit(10000)


def dfs(w, word):
    k = len(word)
    if w == (0, 0) and k > 0:
        r = word.count('R'); u = k - r
        res[(r, u)] += 1
        ex.setdefault((r, u), word)
        # continuing after 0: P = 0 -> h(0) = 1, same as start; a null word followed by more is N.N'
        return
    if k == LMAX: return
    left = LMAX - k
    if nrm(w) > B[left] ** 2 + 1: return
    t = hR(w)
    if t is not None: dfs(t, word + 'R')
    dfs(hU(w), word + 'U')


dfs((1, 0), '')
tot = sum(res.values())
print("null words (primitive: no proper null prefix) up to length", LMAX, ":", tot)
for (r, u), c in sorted(res.items(), key=lambda t: (t[0][0] + t[0][1], t[0])):
    print(f"  content (r={r}, u={u}) len {r+u}: {c}   R-frac {r/(r+u):.3f}  e.g. {ex[(r, u)]}")
fr = [r / (r + u) for (r, u) in res]
print("R-fraction range:", min(fr), max(fr))
