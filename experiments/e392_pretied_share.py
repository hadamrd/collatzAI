"""e392: how much of the real untied -1 chain sits on pre-tied states (the e390 obstruction), over time.

Chain: e389 passing coordinates (k, D) on V, started from the real start (one step out of tied with x != y).
For each digit j, report the share of untied mass on states with v3(k + D) >= u (k + D != 0), u = 1..7, and
3^u times that share.  Claim checked (CONJ "pre-tied equidistribution"): share(u) <= C 3^-u uniformly in j, i.e.
3^u share(u) stays bounded.  Also the share on exact pre-tied states k + D = 0 (the gateway to tied).
Control: the same shares for the "uniform" reference (all valid box states with equal mass) must be ~ 3^-u.
Box |k|, |D| <= B (mass leaving the box is reported).
Usage: python e392_pretied_share.py [theta=0.501] [B=1000] [J=60]
"""
import sys
import numpy as np

TH = float(sys.argv[1]) if len(sys.argv) > 1 else 0.501
B = int(sys.argv[2]) if len(sys.argv) > 2 else 1000
J = int(sys.argv[3]) if len(sys.argv) > 3 else 60
L = 40
p = [(1 - TH) * TH ** (x - 1) for x in range(1, L + 1)]
wo, we = {}, {}
for x in range(1, L + 1):
    for y in range(1, L + 1):
        if (x - y) % 2:
            continue
        t = wo if x % 2 else we
        t[y - x] = t.get(y - x, 0.0) + p[x - 1] * p[y - 1]
wo = {d: w for d, w in wo.items() if w > 1e-13}
we = {d: w for d, w in we.items() if w > 1e-13}


def v3a(x, cap=20):
    x = np.abs(x).astype(np.int64); v = np.zeros(x.shape, np.int64); y = x.copy(); live = x != 0
    for _ in range(cap):
        s = live & (y % 3 == 0); v += s; y = np.where(s, y // 3, y); live = s
    v[x == 0] = 99
    return v


ks = np.arange(-B, B + 1)
K, D = np.meshgrid(ks, ks, indexing='ij')
U = v3a(K + D)
V = (D % 2 == 0) & ((3 * K - D) % 4 == 0)
W = np.zeros(K.shape)
# real start: first letters a != b same parity, then the first digit test etc.  In passing coordinates the start
# (c, D) = (0, b - a) has n = D; it passes iff 3 | D, giving k = D/3.
for dct in (wo, we):
    for d, w in dct.items():
        if d and d % 3 == 0 and abs(d) <= B and abs(d // 3) <= B:
            W[d // 3 + B, d + B] += 3 * w
uni = V & ~((K == 0) & (D == 0))
print(f"e392 theta={TH} box {B} J={J}")
print("uniform reference: 3^u * share(u):", [round(3 ** u * float((uni & (U >= u) & (U < 99)).sum()) / uni.sum(), 3) for u in range(1, 8)])
lost = 0.0
for j in range(1, J + 1):
    N = np.zeros_like(W)
    nz = W != 0
    for dct, odd in ((wo, True), (we, False)):
        for d, w in dct.items():
            if odd:
                ok = ((d - K) % 3 == 0) & nz; k2 = (d - K) // 3
            else:
                ok = ((K + 2 * D + d) % 3 == 0) & nz; k2 = (K + 2 * D + d) // 3
            D2 = D + d
            inb = ok & (np.abs(k2) <= B) & (np.abs(D2) <= B)
            lost += float((3 * w * W[ok & ~inb]).sum())
            np.add.at(N, (k2[inb] + B, D2[inb] + B), 3 * w * W[inb])
    N[B, B] = 0.0
    tot = N.sum()
    if j in (1, 2, 3, 5, 10, 20, 30, 40, 50, 60) or j == J:
        sh = [3 ** u * float(N[(U >= u) & (U < 99)].sum()) / tot for u in range(1, 8)]
        ex = float(N[U == 99].sum()) / tot
        print(f"j={j:3d} mass={tot:.3e} ratio={tot / W.sum():.5f} exact pre-tied share={ex:.4f}  3^u*share(u), u=1..7: "
              f"{[round(s, 3) for s in sh]}  lost(box)={lost:.1e}", flush=True)
    W = N
