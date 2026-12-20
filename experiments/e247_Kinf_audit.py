"""e247: audit of BetKinf (gap (b): K -> infinity), theta = 3/5.
Independent exact computation of the infinite-letter law: Y = sum_i 3^i g^{-(a_0+..+a_i)} mod 3^n depends on
the letters only mod T = ord(g^{-1} mod 3^n), so the geometric law P_a = (1-t) t^(a-1), a >= 1, folds EXACTLY to
T letters r = 1..T with weight Pf_r = (1-t) t^(r-1) / (1 - t^T).  (No truncation, exact Fractions.)
Checks (Lean statements):
  lawInf_mass            sum_x lawInf = 1
  tendsto_syrg           truncated law (letters < K) increases to lawInf; gap -> 0
  thmA_three_fifths_inf  avgQinf(n) <= 310, n = 1..3
Wrong variant W1: fold with period 3^(n-1) (forgetting the factor 2 in ord) -> law differs (sensitivity check).
Wrong variant W2: renormalising the truncated law (dividing by mass^n) gives the same limit but is NOT monotone
  from below -- it exceeds lawInf at some x (shows the Lean route through monotone truncations is the right one)."""
from fractions import Fraction as Fr
from itertools import product

t = Fr(3, 5)

def order(h, M):
    k, y = 1, h % M
    while y != 1: y = y * h % M; k += 1
    return k

def law(letters, wts, h, n):
    M = 3 ** n; mu = [Fr(0)] * M
    for w in product(range(len(letters)), repeat=n):
        e, y, p = 0, 0, Fr(1)
        for i, j in enumerate(w):
            e += letters[j]; y += 3 ** i * pow(h, e, M); p *= wts[j]
        mu[y % M] += p
    return mu

def law_inf(g, n, T=None):
    M = 3 ** n; h = pow(g, -1, M)
    T = T or order(h, M)
    letters = list(range(1, T + 1)); wts = [(1 - t) * t ** (r - 1) / (1 - t ** T) for r in letters]
    return law(letters, wts, h, n)

def law_K(g, n, K):  # letters 0..K-1, P_0 = 0
    M = 3 ** n; h = pow(g, -1, M)
    letters = list(range(1, K)); wts = [(1 - t) * t ** (a - 1) for a in letters]
    return law(letters, wts, h, n)

bad_mass = bad_mono = bad_cap = 0; w1 = w2 = 0; tested = 0
for n in (1, 2, 3):
    M = 3 ** n; tot = Fr(0)
    for g in range(M):
        if g % 3 != 2: continue
        tested += 1
        mi = law_inf(g, n)
        bad_mass += sum(mi) != 1
        prev = None
        for K in (2, 4, 6, 8):
            mk = law_K(g, n, K)
            bad_mono += any(a > b for a, b in zip(mk, mi))           # truncation below the limit
            if prev: bad_mono += any(a > b for a, b in zip(prev, mk))  # increasing in K
            prev = mk
        gap = max(b - a for a, b in zip(prev, mi))
        if n >= 2:
            wrong = law_inf(g, n, T=3 ** (n - 1))
            w1 += wrong != mi
        m8 = sum(prev)
        w2 += any(a / m8 > b for a, b in zip(prev, mi))
        tot += M * sum(x * x for x in mi)
    avg = tot / 3 ** (n - 1)
    bad_cap += avg > 310
    print(f"n={n}: avgQinf = {float(avg):.6f} (<= 310); max law gap at K=8 for last g: {float(gap):.2e}")
print(f"lawInf_mass: tested {tested}, BAD {bad_mass}")
print(f"monotone truncations below/increasing to lawInf: BAD {bad_mono}")
print(f"avgQinf cap: BAD {bad_cap}")
print(f"W1 (fold period 3^(n-1)): differs in {w1} of the n>=2 cases (must be > 0)")
print(f"W2 (renormalised truncation exceeds the limit somewhere): {w2}/{tested} (expected > 0)")
