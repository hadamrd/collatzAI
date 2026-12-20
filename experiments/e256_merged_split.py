"""Lemma D, bulk shell: how much of the charged weight f_r(B) comes from pairs whose walks have re-merged
(total letter sums equal, A_{r-1} = B_{r-1}: the 'tied' family of 5d) versus untied pairs?
f_merged(B) = 3^r [ sum over classes (sig, total sum S) of mass^2 - same-first-letter part ].
For fixed first letter a, (u-state, S_u) -> (sig, S) is injective, so same = sum_a p_a^2 sum_{(s,S_u)} law^2.
Recursion as e224/e252 (letters <= A).  Cross-check: f equals e224's fT (printed for r <= 5 vs the e224 dump).
Usage: python e256_merged_split.py RMAX A theta
"""
import sys, json
import numpy as np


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
    keys = []; wts = []; keys0 = []
    for a in range(1, A + 1):
        Y2 = (e[a] * base) % q; D2 = (c[a] * base + 3 * e[a] * D) % q
        cls = Y2 + q * D2
        keys0.append(cls); keys.append(cls * (SM + A) + sv + a); wts.append(pw[a - 1] * lw)
    W = np.concatenate(wts)
    m = np.bincount(np.concatenate(keys0), weights=W, minlength=q * q)
    uk, inv = np.unique(np.concatenate(keys), return_inverse=True)
    mm = np.bincount(inv, weights=W)
    s2 = float(np.sum(pw ** 2))
    f = P * (float(np.dot(m, m)) - s2 * float(np.dot(lawS, lawS)))
    fm = P * (float(np.dot(mm, mm)) - s2 * float(np.dot(lw, lw)))
    return f, fm


def v3(n):
    k = 0
    while n % 3 == 0:
        n //= 3; k += 1
    return k


def main():
    RMAX = int(sys.argv[1]); A = int(sys.argv[2]); th = float(sys.argv[3])
    try:
        ref = json.load(open('data/e224_dump_r7_0.5_0.6.json'))
    except Exception:
        ref = None
    ti = {0.5: 0, 0.6: 1}.get(th)
    for r in range(3, RMAX + 1):
        acc = {}; worst = 0.0
        for g0 in range(3 ** (r - 1)):
            if g0 % 3 != 2:
                continue
            f, fm = coset_merged(r, g0, A, th)
            if ref is not None and ti is not None:
                fr = ref[f"{r},{g0}"][ti]; worst = max(worst, abs(f - fr) / fr)
            s = min(v3(g0 + 1), r - 1)
            a = acc.setdefault(s, [0, 0.0, 0.0]); a[0] += 1; a[1] += f; a[2] += fm
        for s in sorted(acc):
            n, f, fm = acc[s]
            print(f"r={r} s={s} n={n}: E f={f / n:.4e}  E f_merged={fm / n:.4e}  merged share={fm / f:.3f}", flush=True)
        if ref is not None and ti is not None:
            print(f"  r={r}: max rel. diff of f vs e224 dump (letters 30 there) = {worst:.2e}", flush=True)


main()
