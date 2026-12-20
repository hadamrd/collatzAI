"""(e257) Lemma D, bulk shell, near-tied nesting: share of f_r with D = B - A = 0 mod M, M in 2,6,18,54,162, exact.\nBuilt from e256 (same recursion, cross-checked there).\nOriginal e256 doc: how much of the charged weight f_r(B) comes from pairs whose walks have re-merged
(total letter sums equal, A_{r-1} = B_{r-1}: the 'tied' family of 5d) versus untied pairs?
f_merged(B) = 3^r [ sum over classes (sig, total sum S) of mass^2 - same-first-letter part ].
For fixed first letter a, (u-state, S_u) -> (sig, S) is injective, so same = sum_a p_a^2 sum_{(s,S_u)} law^2.
Recursion as e224/e252 (letters <= A).  Cross-check: f equals e224's fT (printed for r <= 5 vs the e224 dump).
Usage: python e256_merged_split.py RMAX A theta
"""
import sys, json
import numpy as np
MODS = [2, 6, 18, 54, 162, 0]


def coset_merged(r, g0, A, th):
    P = 3 ** r; MODB = 3 ** (2 * r)
    g1 = g0 * (1 + 3 ** (r - 1))
    e = np.zeros(A + 1, dtype=np.int64); c = np.zeros(A + 1, dtype=np.int64)
    gi0 = pow(g0, -1, MODB); gi1 = pow(g1, -1, MODB)
    for x in range(1, A + 1):
        a0 = pow(gi0, x, MODB); a1 = pow(gi1, x, MODB)
        e[x] = a0 % P; c[x] = (((a1 - a0) % MODB) // 3 ** (r - 1)) % P
    pw = np.array([(1 - th) * th ** (x - 1) for x in range(1, A + 1)])
    SM = (r - 1) * A + 1                      # u-sums 0..(r-1)A
    law = np.zeros(SM); law[0] = 1.0          # state index = base*SM + sum
    p = 0
    for k in range(1, r):
        q = 3 ** (p + 1); S = law.shape[0] // SM
        idx = np.arange(S * SM, dtype=np.int64); sidx = idx // SM; sv = idx % SM
        nz = law > 0; idx = idx[nz]; sidx = sidx[nz]; sv = sv[nz]; lw = law[nz]
        pp = 3 ** p if p > 0 else 1
        y = sidx % pp; D = sidx // pp; base = 1 + 3 * y
        new = np.zeros(q * q * SM)
        for x in range(1, A + 1):
            Y2 = (e[x] * base) % q; D2 = (c[x] * base + 3 * e[x] * D) % q
            ns = sv + x
            keep = ns < SM
            tgt = ((Y2 + q * D2) * SM + ns)[keep]
            new += np.bincount(tgt, weights=(pw[x - 1] * lw)[keep], minlength=q * q * SM)
        law = new; p += 1
    q = 3 ** (p + 1); S = law.shape[0] // SM
    idx = np.arange(S * SM, dtype=np.int64); nz = law > 0
    idx = idx[nz]; lw = law[nz]; sidx = idx // SM; sv = idx % SM
    pp = 3 ** p; y = sidx % pp; D = sidx // pp; base = 1 + 3 * y
    lawS = np.bincount(sidx, weights=lw, minlength=S)
    keys0 = []; wts = []; Ss = []
    for a in range(1, A + 1):
        Y2 = (e[a] * base) % q; D2 = (c[a] * base + 3 * e[a] * D) % q
        keys0.append(Y2 + q * D2); wts.append(pw[a - 1] * lw); Ss.append(sv + a)
    K0 = np.concatenate(keys0); W = np.concatenate(wts); SS = np.concatenate(Ss)
    m = np.bincount(K0, weights=W, minlength=q * q)
    s2 = float(np.sum(pw ** 2))
    f = P * (float(np.dot(m, m)) - s2 * float(np.dot(lawS, lawS)))
    out = [f]
    for M in MODS:
        Mk = M if M > 0 else (SM + A)      # M = 0 means exact equality of total sums (tied)
        uk, inv = np.unique(K0 * Mk + SS % Mk, return_inverse=True)
        mm = np.bincount(inv, weights=W)
        uk2, inv2 = np.unique(sidx * Mk + sv % Mk, return_inverse=True)
        ll = np.bincount(inv2, weights=lw)
        out.append(P * (float(np.dot(mm, mm)) - s2 * float(np.dot(ll, ll))))
    return out


def v3(n):
    k = 0
    while n % 3 == 0:
        n //= 3; k += 1
    return k


def main():
    RMAX = int(sys.argv[1]); A = int(sys.argv[2]); th = float(sys.argv[3])
    for r in range(3, RMAX + 1):
        acc = {}
        for g0 in range(3 ** (r - 1)):
            if g0 % 3 != 2:
                continue
            s = min(v3(g0 + 1), r - 1)
            o = coset_merged(r, g0, A, th)
            a = acc.setdefault(s, [0] + [0.0] * len(o)); a[0] += 1
            for i, v in enumerate(o): a[i + 1] += v
        for s in sorted(acc):
            n = acc[s][0]; vals = [v / n for v in acc[s][1:]]
            shares = " ".join(f"{('D=0' if M == 0 else 'D%' + str(M))}:{v / vals[0]:.3f}" for M, v in zip(MODS, vals[1:]))
            print(f"r={r} s={s} n={n}: E f={vals[0]:.4e}  shares[D=0 mod M] {shares}", flush=True)


main()
