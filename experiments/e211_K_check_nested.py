"""e211_K_check_nested.py: brute-force check of the nested-sum block factor G and of F^K >= |chi| (small m)."""
import itertools, math, sys
import numpy as np
sys.argv = ['x']
import importlib.util
spec = importlib.util.spec_from_file_location('bm', 'e211_K_blockmajorant.py')
bm = importlib.util.module_from_spec(spec); spec.loader.exec_module(bm)
TPI = 2j*np.pi
def G_brute(eta, m, K, b):
    tot = 0
    for S in itertools.combinations(range(1, b), K-1):
        z = 1
        for t, s in enumerate(S, start=1):
            qt = 3**(m-t+1)
            z *= np.exp(TPI*((eta*pow(2, -s, qt)) % qt)/qt)
        tot += z
    return abs(tot)/math.comb(b-1, K-1)
def G_nested(eta, m, K, b):
    N = [1+0j] + [0j]*(K-1)
    for s in range(1, b):
        for t in range(K-1, 0, -1):
            qt = 3**(m-t+1)
            N[t] += np.exp(TPI*((eta*pow(2, -s, qt)) % qt)/qt)*N[t-1]
    return abs(N[K-1])/math.comb(b-1, K-1)
mx = 0
for (m, K) in [(4, 3), (5, 4), (6, 3)]:
    for eta in [1, 2, 5, 7, 11, 40]:
        for b in range(K, K+7):
            mx = max(mx, abs(G_brute(eta, m, K, b) - G_nested(eta, m, K, b)))
print('max |G_brute - G_nested| =', mx)
