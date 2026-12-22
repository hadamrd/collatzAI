"""e338: are the top LE2 classes balls around overlap roots? (l2_geometry 7.8h follow-up)
For window (w, k), shell-1 classes m0 mod 3^{k-w}: ratio V_{w,k}/V_{w-1,k-1} (e333).  For each of the top classes,
report the number of low base-3 digits m0 shares with each overlap root's m (E1, D2, R1b, S2, L5, D4, R5; m from
the discrete log of -g, e336/overlap_locus).  Then the class max after excising all classes that agree with some
root on all k-w digits (i.e. the root's own class).
Usage: python e338_root_excision.py file.npz
"""
import sys, math
import numpy as np

ROOTS = {'E1': 39441494, 'D2': 13806346, 'R1b': 33180539, 'S2': 28960194, 'L5': 18351455, 'D4': 6592769, 'R5': 25333693}
d = np.load(sys.argv[1]); K = int(d['K']); base = d['base']; F1 = d['F1']
MK = 3 ** K; dl = -np.ones(MK, np.int64); p = 1
for j in range(3 ** (K - 1)):
    dl[p] = j; p = p * 4 % MK
m = dl[(-base) % MK]


def V(w, k):
    M0 = 3 ** (k - w); key = m % M0; cnt = np.bincount(key, minlength=M0)
    return np.bincount(key, weights=F1[:, k] ** 2, minlength=M0) / np.maximum(cnt, 1)


def agree(a, b, n):
    j = 0
    while j < n and (a // 3 ** j) % 3 == (b // 3 ** j) % 3:
        j += 1
    return j


for (w, k) in [(6, 12), (6, 11), (7, 12), (8, 12), (5, 12), (4, 12)]:
    M0 = 3 ** (k - w); ids = np.arange(M0); s1 = ids % 3 != 0
    r = V(w, k) / V(w - 1, k - 1)
    rr = np.where(s1, r, -1)
    top = np.argsort(-rr)[:6]
    print(f"\n w={w} k={k} #cls={s1.sum()} max {rr.max():.3f}  median {np.median(r[s1]):.3f}")
    for c in top:
        ag = {n: agree(c, mm, k - w) for n, mm in ROOTS.items()}
        best = max(ag, key=ag.get)
        print(f"   class {c:6d} ratio {r[c]:.3f}  closest root {best} ({ag[best]}/{k-w} digits)")
    keep = s1.copy()
    for mm in ROOTS.values():
        keep[mm % M0] = False
    print(f"   after excising the 7 root classes: max {r[keep].max():.3f}   (excised {s1.sum()-keep.sum()})")
