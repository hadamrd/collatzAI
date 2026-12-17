"""Exp 40: mechanism for CONJ C (beta_K > 0).  In class S=s>=1, y = T^K(r) is the unique integer in [delta, delta+3^s)
in a residue class mod 3^s coprime to 3.  If that class were uniform, a window [a, a+3^s) has an even-surplus of
+2 / 0 / -2 coprime-to-3 integers according to a = ceil(delta) mod 6 = 2 / {0,1,3,4} / 5.
Test: split beta_K by ceil(delta) mod 6 and compare with the uniform model C(K,s) * (+-2)/(2 3^{s-1})."""
import numpy as np
for K in (16, 20, 22):
    d = np.zeros(1); S = np.zeros(1, dtype=np.int64)
    for _ in range(K):
        d = np.concatenate([d / 2, (3 * d + 1) / 2]); S = np.concatenate([S, S + 1])
    # recover r and y exactly from the parity vector ordering: redo in integers
    # integer c_v: c_{k+1} = 3^p c_k + p 2^k ; with the same concatenation order
    c = np.zeros(1, dtype=object)
    for k in range(K):
        c = np.concatenate([c, 3 * c + 2**k])
    c = np.array([int(x) for x in c], dtype=object)
    Sv = S
    y = np.empty(len(c), dtype=np.int64)
    M = 2**K
    for i in range(len(c)):
        s = int(Sv[i]); cc = int(c[i])
        r = (-cc * pow(3, -s, M)) % M
        y[i] = (3**s * r + cc) // M
    sg = 1 - 2 * (y & 1)
    a = np.ceil(d - 1e-12).astype(np.int64) % 6
    print(f"K={K} beta={sg.sum()}  (classes s>=1 only: {sg[Sv>=1].sum()})")
    for g in range(6):
        m = (a == g) & (Sv >= 1)
        print(f"   ceil(delta) mod 6 = {g}: count={m.sum():>8}  sum={int(sg[m].sum()):>7}")
    model = sum(np.sum((Sv == s) & (a == 2)) * 1 / 3**(s - 1) - np.sum((Sv == s) & (a == 5)) / 3**(s - 1) for s in range(1, K + 1))
    print(f"   uniform-residue model prediction for s>=1: {model:.1f}")
