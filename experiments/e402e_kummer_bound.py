"""e402e: Kummer cluster bound. For a pair of words with collision function D(h) on the lens, N = Weierstrass degree of
D(-1+3t) (roots with |h+1| <= 1/3). Claim (PROVED (paper), wall.md 4b):
    N <= K(kappa) := max{k >= 1 : k - floor(log3 k) <= kappa + 1},
    mu = min( J, min_{i<J, D_i != 0} (i + v3(D_i)) ),  kappa = v3(T_1) - mu  (kappa = inf -> no bound),
D_i = S'_i - S_i, J = parity-tie length, T_1 = sum_i 3^i [(-1)^S_i S_i - (-1)^S'_i S'_i] (order-1 Taylor coefficient at -1).
Proof idea: s = -h, G(1+y) = sum_i 3^i eps_i (1+y)^{S_i}(1 - (1+y)^{D_i}) on the tie; Kummer v3 C(D,l) >= v3 D - v3 l gives
v3(b_k) >= mu - floor(log3 k); and m <= v3(b_1) + 1 = v3(T_1) + 1.
General form (covers T_1 = 0): N <= max{k : k - floor(log3 k) <= E}, E = m - mu, m = min_k v3(b_k) + k.
Wrong variants (must fail): N <= kappa + 1 and N <= E (no log term).
Checks: random pairs (e402b ranges), all closed excursions E = 3 (letters <= 22), the e402d constructions.
Usage: python e402e_kummer_bound.py [seed=1]
"""
import sys, random, itertools
from math import log
sys.path.insert(0, __import__('os').path.dirname(__file__))
from e402b_cluster_search import Nu
from e402_frobenius_cluster import v3

def K(kappa):
    k = 1
    while (k + 1) - int(round(log(k + 1, 3), 12) // 1) <= kappa + 1: k += 1
    return k

def flog3(k):
    e = 0
    while 3 ** (e + 1) <= k: e += 1
    return e

def Kx(kappa):
    k = 1
    while (k + 1) - flog3(k + 1) <= kappa + 1: k += 1
    return k

def check(w, wp):
    L = min(len(w), len(wp)); S = list(itertools.accumulate(w)); Sp = list(itertools.accumulate(wp))
    J = next((i for i in range(L) if (S[i] - Sp[i]) % 2), L)
    if len(w) != len(wp): J = min(J, L)
    lead = [i + v3(Sp[i] - S[i]) for i in range(J) if Sp[i] != S[i]]
    mu = min(lead + [J]) if J < max(len(w), len(wp)) or True else None
    if J >= len(w) == len(wp): mu = min(lead) if lead else None
    m, N, c = Nu(S, Sp)
    T1 = sum(3 ** i * ((-1) ** S[i] * S[i] - (-1) ** Sp[i] * Sp[i]) for i in range(len(S)))
    if mu is None: return N, None, None, None
    kappa = v3(T1) - mu if T1 else None
    return N, kappa, mu, m - mu

random.seed(int(sys.argv[1]) if len(sys.argv) > 1 else 1)
pairs = []
for _ in range(20000):                                    # random tied / untied pairs
    L = random.randint(2, 9); w = [random.randint(1, 30) for _ in range(L)]
    wp = [random.randint(1, 30) for _ in range(L)]
    if random.random() < 0.7: wp = [wp[0] + ((w[0] - wp[0]) % 2)] + [x + ((y - x) % 2) for x, y in zip(w[1:], wp[1:])]
    if w[0] != wp[0]: pairs.append((w, wp))
for _ in range(20000):                                    # e402d constructions (high-valuation D_i)
    E = random.randint(3, 6); mu = random.randint(2, 4)
    D = [2 * 3 ** max(mu - i, 0) * random.choice([1, -1, 2, -2, 4, -4]) * random.choice([1, 1, 3]) for i in range(E - 1)] + [0]
    w = [random.randint(1, 15) for _ in range(E)]; wp = [w[i] + D[i] - (D[i - 1] if i else 0) for i in range(E)]
    if min(wp) >= 1 and w[0] != wp[0]: pairs.append((w, wp))
g = {}
for w in itertools.product(range(1, 15), repeat=3): g.setdefault((tuple(x % 2 for x in w), sum(w)), []).append(w)
for G_ in g.values():
    for i in range(len(G_)):
        for k in range(i + 1, len(G_)):
            if G_[i][0] != G_[k][0]: pairs.append((list(G_[i]), list(G_[k])))
viol = wrong = n = 0; byk = {}; noT1 = 0; byE = {}; violE = wrongE = 0
for w, wp in pairs:
    N, kappa, mu, Ex = check(w, wp)
    if mu is None: noT1 += 1; continue
    byE.setdefault(Ex, {}); byE[Ex][N] = byE[Ex].get(N, 0) + 1
    violE += N > Kx(Ex - 1) if Ex >= 1 else N > 0; wrongE += N > max(Ex, 0)
    if kappa is None: continue
    n += 1; byk.setdefault(kappa, {}); byk[kappa][N] = byk[kappa].get(N, 0) + 1
    viol += N > Kx(kappa); wrong += N > kappa + 1
print(f"{n} pairs with T1 != 0 ({noT1} with T1 = 0 or no tie, skipped)")
for kp in sorted(byk): print(f"  kappa={kp}: K={Kx(kp)}  N counts {dict(sorted(byk[kp].items()))}")
print(f"violations of N <= K(kappa): {viol};  wrong variant N <= kappa+1 violated: {wrong} (must be > 0)")
print("general form, E = m - mu (Newton minimum over the Kummer floor):")
for e in sorted(byE): print(f"  E={e}: bound max{{k: k - floor(log3 k) <= E}} = {Kx(e - 1) if e >= 1 else 0}  N counts {dict(sorted(byE[e].items()))}")
print(f"violations of the general bound: {violE};  wrong variant N <= E violated: {wrongE} (must be > 0)")
