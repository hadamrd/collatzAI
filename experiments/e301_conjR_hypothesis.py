"""e301: orders 20 -- how restrictive is the CONJ-R hypothesis?
Hyp_C(g): for every pair (u, v) of distinct words, equal length k, equal total A: |g - rho_{u,v}|_3 >= C^-1 3^-k 2^-A,
i.e. v3(g - rho) <= k + A log_3 2 + log_3 C for each root rho in 2+3Z_3.  By the sep = root theorem (letters <= 6) this is
v3(c_u(g) - c_v(g)) <= k + A log_3 2 + log_3 C.  H (LEAN) gives Hyp_1(2).
Test: fraction of random shell-1 units satisfying Hyp_C restricted to pairs of length <= LMAX, letters <= 6, for C = 1, 3, 9;
and the worst violation margin  max_pairs [v3 - (k + A log_3 2)].  g = 2 as control (must satisfy, margin < 0).
Usage: python e301_conjR_hypothesis.py LMAX NRAND
"""
import sys, itertools, math, random, collections
LMAX, NR = int(sys.argv[1]), int(sys.argv[2])
K = 40; M = 3**K; l2 = math.log(2, 3)
def v3(x):
    x %= M
    if x == 0: return K
    k = 0
    while x % 3 == 0: x //= 3; k += 1
    return k
pairs = []
for L in range(2, LMAX+1):
    ws = collections.defaultdict(list)
    for w in itertools.product(range(1, 7), repeat=L): ws[sum(w)].append(w)
    for A, lst in ws.items():
        for u, v in itertools.combinations(lst, 2):
            if u[0] != v[0] and u[-1] != v[-1] and (u[0]-v[0]) % 2 == 0: pairs.append((u, v, L, A))
print(f"{len(pairs)} primitive pairs with a root in the class (L <= {LMAX})")
random.seed(7); gs = [2]
while len(gs) < NR + 1:
    g = random.randrange(2, M, 3)
    if g % 9 != 8: gs.append(g)
def margin(g):
    h = pow(g, -1, M); hp = [pow(h, a, M) for a in range(6*LMAX+1)]
    cache = {}
    def c(w):
        if w not in cache:
            S = 0; t = 0
            for i, a in enumerate(w): S += a; t += 3**i*hp[S]
            cache[w] = t
        return cache[w]
    return max(v3(c(u) - c(v)) - (L + A*l2) for u, v, L, A in pairs)
ms = [margin(g) for g in gs]
print(f"g = 2: worst margin {ms[0]:+.3f} (Hyp_1 holds iff < 0)")
r = ms[1:]
for C in (1, 3, 9, 27):
    print(f"random units: fraction satisfying Hyp_C, C = {C:2d}: {sum(m < math.log(C, 3) for m in r)/len(r):.3f}")
print("random margins: min %.2f median %.2f max %.2f" % (min(r), sorted(r)[len(r)//2], max(r)))
