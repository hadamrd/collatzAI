"""Exp 44: local (mod p) obstructions to Collatz cycles of shape (L,k), p | D = 2^L - 3^k.

N_p = #{words v, length L, k odd steps, first step odd : c_v = sum_i 3^(k-1-i) 2^(A_i) == 0 mod p}.
Rotation maps c -> (3c+D)/2 or c/2, so N_p is a union of rotation orbits; for gcd(L,k)=1 each orbit has
exactly k odd-first members => k | N_p, and N_p < k for one p | D excludes all cycles of that shape.
Exact DP over (rank, c mod p). Also returns chi^2/dof of the full residue histogram vs uniform.
"""
import sys, math
import numpy as np
from sympy import factorint

def residues(L, k, p):
    cnt = np.zeros((k + 1, p), dtype=np.int64)
    cnt[1, pow(3, k - 1, p) % p] = 1          # position 0 is odd (rank 0)
    for a in range(1, L):
        new = cnt.copy()                        # even step at position a
        for j in range(k):                      # odd step at position a with rank j
            s = pow(3, k - 1 - j, p) * pow(2, a, p) % p
            new[j + 1] += np.roll(cnt[j], s)
        cnt = new
    return cnt[k]

if __name__ == "__main__":
    al = math.log2(3)
    for L in range(14, 30):
        k = math.floor(L / al)
        D = 2 ** L - 3 ** k
        C = math.comb(L - 1, k - 1)
        out = []
        for p in sorted(factorint(D)):
            if p < 5 or p > 2_000_000:
                continue
            h = residues(L, k, p)
            assert h.sum() == C
            Np = int(h[0]); assert Np % k == 0 or math.gcd(L, k) != 1
            e = C / p
            chi = ((h - e) ** 2 / e).sum() / (p - 1)
            out.append(f"p={p}: N_p={Np} (exp {e:.2f}, k={k}) chi2/dof={chi:.2f}" + ("  <-- OBSTRUCTION" if (Np < k and math.gcd(L, k) == 1) else ("  (gcd>1: repeated words included)" if math.gcd(L, k) > 1 else "")))
        print(f"L={L} k={k} D={D} words={C}")
        for o in out: print("   ", o)
        sys.stdout.flush()
