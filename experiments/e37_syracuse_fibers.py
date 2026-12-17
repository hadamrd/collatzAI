"""Exp 37: point counts of the 'Syracuse variety'.  Every fibre of a fixed slice (L, k).

For a parity word v of length L with k odd letters at positions j_0 < ... < j_{k-1}, let
    Phi(v) = 2^(-L) * c_v  mod 3^k,   c_v = sum_i 3^(k-1-i) 2^(j_i).
Lemma 19a: y is a positive integer with parity word v and T^L(y) = x  <=>  x = Phi(v) mod 3^k  (x > 0 given);
           then y = (2^L x - c_v)/3^k, and positivity is automatic (T preserves the sign of nonzero integers).
So N_{L,k}(x) := #{v : Phi(v) = x mod 3^k} counts the depth-L predecessors of x with k odd steps.
Weil-type statement (UNIF_eps): min over x (x != 0 mod 3) of N_{L,k}(x) >= mean * 2^(-eps L).
Exact DP over i (odd letters placed) with state (position of last odd letter, partial value mod 3^(i+1)).
Bounded: k <= 10 (3^11 = 177,147 classes), L <= 32; arrays at most 32 x 177,147 int64 (45 MB)."""
import sys, math
import numpy as np
sys.stdout.reconfigure(encoding='utf-8')


def fibres(L, k):
    """N_{L,k}(x) for x mod 3^k, via W_i = 3 W_{i-1} + 2^(j_i - L) mod 3^(i+1)."""
    M = 3
    cnt = np.zeros((L, M), dtype=np.int64)            # i = 0: one odd letter at position j
    for j in range(L):
        cnt[j, pow(2, j - L, M) if j - L >= 0 else pow(pow(2, -1, M), L - j, M)] += 1
    for i in range(1, k):
        M2 = M * 3
        new = np.zeros((L, M2), dtype=np.int64)
        acc = np.zeros(M, dtype=np.int64)
        for jp in range(L):
            if jp >= 1:
                acc += cnt[jp - 1]
            if acc.any():
                emb = np.zeros(M2, dtype=np.int64); emb[0::3][:M] = acc   # w -> 3w in Z/3^(i+2)... see note
                emb = np.zeros(M2, dtype=np.int64)
                emb[(3 * np.arange(M)) % M2] = acc
                s = pow(pow(2, -1, M2), L - jp, M2)
                new[jp] = np.roll(emb, s)
        cnt, M = new, M2
    return cnt.sum(0)


def brute(L, k):
    from itertools import combinations
    M = 3 ** k; out = np.zeros(M, dtype=np.int64); inv = pow(2, -L, M)
    for js in combinations(range(L), k):
        c = sum(3 ** (k - 1 - i) * 2 ** j for i, j in enumerate(js))
        out[(c * inv) % M] += 1
    return out


def T(y): return (3 * y + 1) // 2 if y % 2 else y // 2


# validation 1: DP against brute force
for L, k in ((8, 3), (10, 5), (12, 4)):
    print(f"DP vs brute force (L={L}, k={k}): equal = {np.array_equal(fibres(L, k), brute(L, k))}")
# validation 2: Lemma 19a on actual predecessors (x = 7, L = 10, k = 4)
from itertools import combinations
x, L, k = 7, 10, 4; ok = True; n_pred = 0
for js in combinations(range(L), k):
    c = sum(3 ** (k - 1 - i) * 2 ** j for i, j in enumerate(js))
    if (2 ** L * x - c) % 3 ** k == 0:
        y = (2 ** L * x - c) // 3 ** k; n_pred += 1
        par = []; z = y
        for _ in range(L): par.append(z % 2); z = T(z)
        ok &= (y > 0) and (z == x) and (tuple(i for i, p in enumerate(par) if p) == js)
print(f"Lemma 19a check, x=7, L=10, k=4: {n_pred} predecessors, all positive with the right parity word and T^L(y)=x: {ok}")

LOG3 = math.log2(3)
gam = lambda kap: (-(kap * math.log2(kap) + (1 - kap) * math.log2(1 - kap)) - kap * LOG3) / (1 - kap * LOG3)
print("\n  slice      L   k   mean N     min N   min/mean  max/mean   #empty fibres   (gamma(k/L) = exponent it would give)")
for kap in (1 / 3, 0.4, 0.5):
    for k in range(4, 11):
        L = round(k / kap)
        if L > 32: continue
        N = fibres(L, k)
        live = N[np.arange(3 ** k) % 3 != 0]
        mean = live.mean()
        print(f"  k/L={k / L:.3f}  {L:>3} {k:>3}  {mean:10.2f} {live.min():>8}   {live.min() / mean:.4f}    {live.max() / mean:7.2f}   "
              f"{int((live == 0).sum()):>8}         gamma={gam(k / L):.3f}", flush=True)
