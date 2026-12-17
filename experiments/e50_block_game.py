"""Exp 50: block (less adaptive) covering game.  State s = x mod 3^m.  The adversary commits x mod 3^(m+j) (3^j lifts)
at once; we answer with a j-letter backward path; the new state is the child mod 3^m.
Soundness: Lmin_n(x) <= cost(path) + Lmin_{n-j}(child), so U_n(s) <= G(U_{n-j})(s) with
  G(V)(s) = max_{t < 3^j} W_j(s + 3^m t),  W_0 = V (inf on non-units),  W_{i+1}(y mod 3^(m+i+1)) = min_{a<=A} a + W_i(child_a(y)).
G is monotone and commutes with constants => TropicalCert.bound applies; rate = c/(k j) if G^k V <= V + c.
Letters capped at a <= A (only removes our moves). Exact int32 arithmetic.  Usage: python e50_block_game.py m j [A]"""
import sys
import numpy as np
BIG = 10 ** 6

def tables(m, j, A):
    tabs = []
    for r in range(m, m + j):                       # maps residues mod 3^(r+1) -> children mod 3^r
        R1 = 3 ** (r + 1)
        y = np.arange(R1, dtype=np.int64)
        ch = np.empty((A, R1), dtype=np.int32); ok = np.empty((A, R1), dtype=bool)
        for a in range(1, A + 1):
            z = (pow(2, a, R1) * y) % R1
            ok[a - 1] = (z % 3 == 1); ch[a - 1] = ((z - 1) // 3) % 3 ** r
        tabs.append((ch, ok))
    return tabs

def G(V, m, j, A, tabs):
    M = 3 ** m
    W = V.copy()
    for (ch, ok) in tabs:
        Wn = np.full(ch.shape[1], BIG, dtype=np.int32)
        for a in range(1, A + 1):
            cand = np.where(ok[a - 1], W[ch[a - 1]] + a, BIG)
            np.minimum(Wn, cand, out=Wn)
        Wn[np.arange(len(Wn)) % 3 == 0] = BIG       # interior nodes must be units
        W = np.minimum(Wn, BIG)
    out = W.reshape(3 ** j, M).max(axis=0)
    out[np.arange(M) % 3 == 0] = BIG
    return out

if __name__ == "__main__":
    m, j = int(sys.argv[1]), int(sys.argv[2]); A = int(sys.argv[3]) if len(sys.argv) > 3 else 12
    tabs = tables(m, j, A); M = 3 ** m; units = np.arange(M) % 3 != 0
    V = np.where(units, 0, BIG).astype(np.int32)
    for _ in range(max(60, 400 // j)):
        Wv = G(V, m, j, A, tabs); V = np.where(units, Wv - Wv[units].min(), BIG).astype(np.int32)
    best, W = None, V.copy()
    for k in range(1, max(20, 120 // j) + 1):
        W = G(W, m, j, A, tabs)
        c = int((W[units] - V[units]).max())
        if best is None or c * best[1] < best[0] * k: best = (c, k)
    c, k = best
    W = V.copy()
    for _ in range(k): W = G(W, m, j, A, tabs)
    assert (W[units] <= V[units] + c).all()
    print(f"m={m} j={j} A={A}: G^{k}(V) <= V + {c}  =>  max Lmin_n <= {c}/{k*j} = {c/(k*j):.4f} n + C ; range(V)={V[units].max()}", flush=True)
