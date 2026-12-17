"""Exp 55: the covering game (e49, letters a <= 12) in discrete-log / Zech form.  x = 2^e mod 3^m, e in Z/P_m, P_m = 2*3^(m-1).
Child with letter a of the lift x' = 2^e' (mod 3^(m+1)) is (2^s - 1)/3 mod 3^m with s = a + e' even; dead iff 3 | t, s = 2t.
  Z[t] = dlog_m((4^t - 1)/3 mod 3^m)  (t mod 3^m);  h = V o Z (INF on dead t)
  G(u) = min_{i=1..6} 2i + h(u+i)   [lift e' = 2u: costs 2i ; e' = 2u+1: costs 2i-1]
  F(V)(e) = max_{r=0,1,2} G((e//2 + r 3^(m-1)) mod 3^m) - (e mod 2).
Same operator as e49 (A = 12); validated by reproducing 44/19 (m=7) and 163/76 (m=12).  Memory O(3^m) int32.
Usage: python e55_zech_game.py m"""
import sys
import numpy as np
from e48_lmin_distribution import pow_table32
INF = 1 << 20

def zech(m):
    M, M1 = 3 ** m, 3 ** (m + 1)
    pw = pow_table32(M, 2 * 3 ** (m - 1))
    dlog = np.full(M, -1, dtype=np.int32); dlog[pw] = np.arange(len(pw), dtype=np.int32); del pw
    p4 = np.empty(M, dtype=np.int64); p4[0] = 1; B = 1
    while B < M:
        k = min(B, M - B); p4[B:B + k] = (p4[:k] * pow(4, B, M1)) % M1; B += k
    c = (p4 - 1) // 3; del p4
    Z = dlog[c % M]; del c, dlog
    return Z                                         # -1 exactly on dead t (3 | t)

def F(V, Z, m):
    M = 3 ** m
    h = np.where(Z >= 0, V[np.maximum(Z, 0)], INF).astype(np.int32)
    hx = np.concatenate([h, h[:6]]); del h
    G = hx[1:M + 1] + 2
    for i in range(2, 7):
        np.minimum(G, hx[i:M + i] + 2 * i, out=G)
    Gm = G.reshape(3, M // 3).max(axis=0); del G
    e = np.arange(2 * M // 3)
    return Gm[e // 2] - (e % 2).astype(np.int32)

if __name__ == "__main__":
    m = int(sys.argv[1]); Z = zech(m)
    assert ((Z < 0) == (np.arange(3 ** m) % 3 == 0)).all()
    V = np.zeros(2 * 3 ** (m - 1), dtype=np.int32)
    for _ in range(400):
        W = F(V, Z, m); V = W - W.min()
    assert V.max() < 1000
    best, W = None, V.copy()
    for k in range(1, 81):
        W = F(W, Z, m); assert W.max() < INF // 2      # sentinel never selected
        c = int((W - V).max())
        if best is None or c * best[1] < best[0] * k: best = (c, k)
    c, k = best
    print(f"m={m}: F^{k}(V) <= V + {c}  =>  max Lmin_n <= {c}/{k} = {c/k:.4f} n + C ; range(V)={V.max()}", flush=True)
    np.save(f"certs/zech_m{m}_V.npy", V)
