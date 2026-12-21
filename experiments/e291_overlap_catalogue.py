"""e291: catalogue of overlap points (director's orders 18, item 2).

An overlap pair is (u, v): distinct letter words of equal length L and equal total A with c_u(g) = c_v(g), where
c_w(g) = sum_{i<L} 3^i g^{-A_{i+1}(w)}.  Then u and v are the same affine map y -> c + 3^L g^{-A} y, and by the
positivity block bound (e290) Q_{n+L} >= F_L(theta) Q_n.  Collision polynomial: D_{u,v}(x) = x^A (c_u - c_v)(x).
Only primitive pairs are kept (first letters differ, last letters differ); others reduce to shorter pairs.
Roots: all 3-adic roots g = 2 mod 3 of D_{u,v}, found by lifting residue sets mod 3^k to k = 60.  Roots with
v_3(g+1) >= 8 are the barrier family (every pair with matching parities vanishes at -1) and are dropped; residue sets
that do not settle to isolated roots (repeated roots) are reported as degenerate.
For each distinct root: the certified critical weight theta_c^(L) = sup{theta : F_L(theta) > 1}, F_L computed with
all exact (A, c)-classes of length-L words, A <= Amax, keys mod 3^60 (VERIFIED level; D2 was checked exactly in
e290).  theta_c >= theta_c^(L) (lower bound; it increases with L).  Since F_L(1/2) = 1 + (collision gain) > 1 for every
root with a collision, every overlap root has theta_c > 1/2.
Usage: python e291_overlap_catalogue.py LMAX AMAX_LETTER L_CERT AMAX_CERT
       (orders: LMAX = 4 or 5, letters <= 6; certificate length L_CERT = 4, AMAX_CERT = 24)
"""
import sys, itertools, collections, math

K = 60; M = 3**K

def polyD(u, v):
    A = sum(u); assert A == sum(v)
    coef = collections.defaultdict(int)
    for w, s in ((u, 1), (v, -1)):
        S = 0
        for i, a in enumerate(w):
            S += a; coef[A - S] += s * 3**i
    deg = max(coef); return [coef.get(d, 0) for d in range(deg + 1)]  # low -> high

def ev(c, x, m):
    r = 0
    for a in reversed(c): r = (r*x + a) % m
    return r

def roots(c, cap=300):
    R = [r for r in (2,) if ev(c, r, 3) == 0]
    for j in range(2, K + 1):
        m = 3**j; R = [r + t*3**(j-1) for r in R for t in range(3) if ev(c, r + t*3**(j-1), m) == 0]
        if len(R) > cap: return None
        if not R: return []
    return R

def v3(x):
    if x == 0: return 99
    k = 0
    while x % 3 == 0: x //= 3; k += 1
    return k

def certify(g, L, Amax):
    gi = pow(g, -1, M); pw = [pow(gi, A, M) for A in range(Amax + 1)]
    st = {(0, 0): 1}
    for i in range(L):
        new = collections.defaultdict(int); t3 = 3**i
        for (A, c), n in st.items():
            for a in range(1, Amax - A - (L - 1 - i) + 1):
                new[(A + a, (c + t3*pw[A + a]) % M)] += n
        st = new
    NA = collections.defaultdict(int)
    for (A, c), n in st.items(): NA[A] += n*n
    nwords = sum(math.comb(A - 1, L - 1) for A in range(L, Amax + 1))
    ncls = len(st)
    F = lambda th: 3**L * (1-th)**(2*L) * sum(N * th**(2*(A-L)) for A, N in NA.items())
    if F(0.5) <= 1: return 0.5, F(0.5), nwords - ncls
    lo, hi = 0.5, 0.999
    for _ in range(50):
        mid = (lo + hi)/2; lo, hi = (mid, hi) if F(mid) > 1 else (lo, mid)
    return lo, F(0.5), nwords - ncls

if __name__ == '__main__':
    LMAX, AL, LC, AC = map(int, sys.argv[1:5])
    found = {}; degenerate = 0; npairs = 0
    for L in range(2, LMAX + 1):
        words = collections.defaultdict(list)
        for w in itertools.product(range(1, AL + 1), repeat=L): words[sum(w)].append(w)
        for A, ws in words.items():
            for u, v in itertools.combinations(ws, 2):
                if u[0] == v[0] or u[-1] == v[-1]: continue
                npairs += 1
                R = roots(polyD(u, v))
                if R is None: degenerate += 1; continue
                for r in R:
                    if v3(r + 1) >= 8: continue
                    key = r % 3**30
                    if key not in found: found[key] = (r, L, u, v)
        print(f"# L <= {L}: primitive pairs {npairs}, distinct non-barrier roots {len(found)}, degenerate {degenerate}", flush=True)
    rows = []
    for key, (r, L, u, v) in found.items():
        th, F5, merged = certify(r, LC, AC)
        rows.append((th, r, L, u, v, F5, merged, v3(r + 1), v3(r - 2)))
    rows.sort(reverse=True)
    print(f"# certified theta_c^({LC}) (Amax {AC}); columns: theta_c  g mod 3^19  shell  v3(g-2)  F_L(1/2)  merged-words  first pair")
    for th, r, L, u, v, F5, merged, sh, d2 in rows:
        print(f"{th:.5f}  {r % 3**19:>10d}  s={sh}  v(g-2)={d2:2d}  F(1/2)={F5:.5f}  merged={merged:5d}  {u} ~ {v}")
    with open('data/e291_roots.txt', 'w') as f:
        for th, r, L, u, v, F5, merged, sh, d2 in rows: f.write(f"{r} {th:.6f} {L} {u} {v}\n")
