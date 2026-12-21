"""e294: separation exponent of g = 2 from the overlap locus (director's orders 18, item 4).

For word length L (letters <= 6, primitive pairs: same length, same total, first and last letters differ):
  sep_L(g) = max over pairs of v_3(c_u(g) - c_v(g))   (how deep two distinct maps' centres agree at g), and
  root_L(g) = max over catalogue roots r from pairs of length <= L of v_3(g - r)  (e291 roots, mod 3^60).
Compared for g = 2, 8 random shell-1 units, neighbours D2 + 3^k (k = 4, 8, 12), and D2 itself (exact overlap: 60 = cap).
Exponential separation (Hochman-type) means sep_L(g) <= c L.  Random g: sep_L ~ log_3(#pairs_L) + O(1).
Usage: python e294_separation.py
"""
import itertools, collections, random, math
K = 40; M = 3**K
def v3(x):
    if x % M == 0: return K
    k = 0
    while x % 3 == 0: x //= 3; k += 1
    return k
D2 = 2433713
random.seed(5)
rand = []
while len(rand) < 8:
    g = random.randrange(2, M, 3)
    if g % 9 != 8: rand.append(g)
G = {'2': 2, 'D2': None, 'D2+3^4': D2 + 81, 'D2+3^8': D2 + 3**8, 'D2+3^12': D2 + 3**12}
roots = [(int(l.split()[0]), int(l.split()[2])) for l in open('data/e291_roots.txt')]
for r, L in roots:
    if r % 3**19 == D2: G['D2'] = r % M; break
for i, g in enumerate(rand): G[f'rand{i}'] = g
print("sep_L(g): max_pairs v3(c_u - c_v) (cap 40)")
hdr = "L  #pairs  " + "  ".join(f"{k:>8s}" for k in G)
print(hdr)
for L in range(2, 6):
    words = collections.defaultdict(list)
    for w in itertools.product(range(1, 7), repeat=L): words[sum(w)].append(w)
    pairs = [(u, v) for ws in words.values() for u, v in itertools.combinations(ws, 2) if u[0] != v[0] and u[-1] != v[-1]]
    out = []
    for k, g in G.items():
        h = pow(g, -1, M); hp = [pow(h, A, M) for A in range(6*L + 1)]
        def c(w):
            S = 0; t = 0
            for i, a in enumerate(w): S += a; t += pow(3, i)*hp[S]
            return t
        cache = {}
        best = 0
        for u, v in pairs:
            cu = cache.get(u) or cache.setdefault(u, c(u)); cv = cache.get(v) or cache.setdefault(v, c(v))
            best = max(best, v3(cu - cv))
        out.append(best)
    print(f"{L}  {len(pairs):7d}  " + "  ".join(f"{b:8d}" for b in out), flush=True)
print("\nroot_L(g): max v3(g - r) over catalogue roots from pairs of length <= L (cap 40)")
print(hdr.replace("#pairs", "#roots"))
for L in range(3, 6):
    R = [r for r, l in roots if l <= L]
    print(f"{L}  {len(R):7d}  " + "  ".join(f"{max(v3(g - r) for r in R):8d}" for g in G.values()), flush=True)
