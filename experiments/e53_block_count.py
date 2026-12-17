"""Exp 53: block counting game. Potential V on units mod 3^m; adversary commits x mod 3^(m+j); exact sum over j-letter
paths:  W_0 = V (0 on non-units), W_{i+1}(y mod 3^(m+i+1)) = sum_{a<=A, child unit} lam^(alpha-a) W_i(child),
G(V)(s) = min_t W_j(s + 3^m t).  G V >= V  =>  phi(y) = V(y mod 3^m) y^-beta superharmonic on the depth-j block tree
=> pi_a(X) >> X^(log2 lam) (Thm 21 cut-set argument).  j = 1 is e51 (= KL at k = m+1).
Usage: python e53_block_count.py m j [A]"""
import sys
import numpy as np
from e50_block_game import tables
AL = np.log2(3)

def G(V, lam, m, j, A, tabs):
    W = V
    for (ch, ok) in tabs:
        Wn = np.zeros(ch.shape[1])
        for a in range(1, A + 1):
            Wn += np.where(ok[a - 1], lam ** (AL - a) * W[ch[a - 1]], 0.0)
        Wn[np.arange(len(Wn)) % 3 == 0] = 0.0
        W = Wn
    out = W.reshape(3 ** j, 3 ** m).min(axis=0)
    return out

def crit(m, j, A=24, it=200):
    tabs = tables(m, j, A); M = 3 ** m; u = np.arange(M) % 3 != 0
    lo, hi, V = 1.5, 2.0, np.where(u, 1.0, 0.0)
    for _ in range(16):
        mid = (lo + hi) / 2
        for _ in range(it):
            W = G(V, mid, m, j, A, tabs); V = W / W[u].max()
        W = G(V, mid, m, j, A, tabs)
        if (W[u] / V[u]).min() >= 1: lo = mid
        else: hi = mid
    return lo

if __name__ == "__main__":
    m, j = int(sys.argv[1]), int(sys.argv[2]); A = int(sys.argv[3]) if len(sys.argv) > 3 else 24
    lam = crit(m, j, A)
    print(f"m={m} j={j}: lam*={lam:.5f} exponent={np.log2(lam):.4f}", flush=True)
