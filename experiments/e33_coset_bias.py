"""Exp 33: is the coset bias reported in paper/external/stepanov_dictionary.md real arithmetic, or the rotation lumps?

Claim under test (their 'first strong deviation from randomness'): when H = <2,3> has large index m in F_p^*, the
cycle numerators c_v spread unevenly over the m cosets of H: chi2/dof = 20.5 at p = 67033 and 17.9 at p = 11113.
Their own Lemma A says a rotation orbit (L words, gcd(L,k)=1) lies in ONE coset.  So counts are L times orbit counts
and chi2_words = L * chi2_orbits exactly.  If orbits are random, chi2_words/dof should be about L.
Convention: c_v = sum_i 3^(k-1-i) 2^(j_i), j_i = position of the i-th odd step.  Exact enumeration, L <= 26."""
import sys, math
import numpy as np
sys.stdout.reconfigure(encoding='utf-8')

def numerators(L, k, p):
    # layers[m] = array of partial sums over prefixes with m ones
    layers = {0: np.zeros(1, dtype=np.int64)}
    for j in range(L):
        new = {}
        for m, arr in layers.items():
            if L - j - 1 >= k - m: new.setdefault(m, []).append(arr)                 # even step
            if m < k: new.setdefault(m + 1, []).append((arr + pow(3, k - 1 - m, p) * pow(2, j, p)) % p)
        layers = {m: np.concatenate(v) for m, v in new.items()}
    return layers[k]

def order(a, p):
    n = p - 1; o = n
    for q in set(f for f in range(2, 2000) if n % f == 0 and all(f % r for r in range(2, int(f ** .5) + 1))):
        while o % q == 0 and pow(a, o // q, p) == 1: o //= q
    return o

for p in (67033, 11113):
    for L in range(5, 27):
        for k in range(1, L):
            if math.gcd(L, k) != 1 or 2 ** L <= 3 ** k or k < L / 2: continue
            if (2 ** L - 3 ** k) % p: continue
            o2, o3 = order(2, p), order(3, p); h = o2 * o3 // math.gcd(o2, o3)   # |H| = lcm in a cyclic group
            m = (p - 1) // h
            # generator and discrete logs
            g = next(a for a in range(2, p) if order(a, p) == p - 1)
            lg = np.zeros(p, dtype=np.int64); x = 1
            for e in range(p - 1): lg[x] = e; x = x * g % p
            c = numerators(L, k, p); nz = c[c != 0]
            cnt = np.bincount(lg[nz] % m, minlength=m).astype(float)
            E = cnt.sum() / m; chi = ((cnt - E) ** 2 / E).sum() / (m - 1)
            print(f"p={p} L={L} k={k} words={c.size} index m={m} |H|={h}  zeros={c.size - nz.size}  "
                  f"all coset counts divisible by L: {bool(np.all(cnt % L == 0))}")
            print(f"   chi2/dof over words = {chi:.2f}    over rotation orbits = {chi / L:.2f}    (L = {L})")
