"""e387: the carry chain of the Collatz step 3n+1 = n + (2n+1), measured along orbits (advisor test, 2026-12-24).

Claim checked (advisor's test): for the Terras map T(n) = n/2 (n even), (3n+1)/2 (n odd), compute the empirical carry
transition matrix of the binary addition n + (2n+1) at each odd step, aggregated over a window of steps, and its second
eigenvalue lam2 = P(c'=1 | c=1) - P(c'=1 | c=0), for T^k(n) at k well past log2 n.  Does lam2 stay at its value for
random input (carries "refresh"), or drift towards 1 (carries freeze)?

Carry bits: C = (a + b) ^ a ^ b with a = n, b = 2n+1; bit j of C is the carry INTO column j.  Transitions are counted on
columns 1 .. L-1, L = bitlength(3n+1).  (The +1 enters as bit 0 of b.)

Controls (each must give its known value):
  (H) Holte: a + b for two INDEPENDENT uniform b-bit numbers: lam2 must be 1/2 (base 2), carry density 1/2.
  (M) model for the Collatz addition with i.i.d. uniform bits of n (column inputs n_j, n_{j-1} correlated): computed on
      fresh random n.  This is the "random input" value the orbit is compared with (it differs from Holte's 1/2).
      Exact value (PROVED, by hand, checked below in Fractions): the carry alone is not Markov; the chain on
      (carry c_j, previous bit n_{j-1}) has stationary law (1/3, 1/6, 1/6, 1/3) on (00, 01, 10, 11), and the carry
      statistics are P(1|1) = 5/6, P(1|0) = 1/6, so lam2 = 2/3, carry density 1/2.
  (F) frozen control: n = 2^m - 1 (all ones).  T^k keeps a block of ones for about m steps; the carry chain is then
      deterministic (P(1|1) = 1).  The test must see this as "frozen".
Orbit: R random starting n with B bits; checkpoints at k = x*B steps, x in XS; at each checkpoint the counts of the next
W odd steps are pooled.  Reported: current bit length, carry density, lam2, and the z-score of lam2 against (M).
Note.  Terras: the parity vector of the first B steps is uniform, so randomness of the *parities* is guaranteed only for
k <= B = log2 n.  After that the orbit is deterministic; a model-like lam2 then measures pseudo-randomness of the digits,
not a mechanism.
Usage: python e387_carry_chain_orbit.py [B=20000] [R=8] [W=400] [seed=1]
"""
import sys
import math
import random

B = int(sys.argv[1]) if len(sys.argv) > 1 else 20000
R = int(sys.argv[2]) if len(sys.argv) > 2 else 8
W = int(sys.argv[3]) if len(sys.argv) > 3 else 400
SEED = int(sys.argv[4]) if len(sys.argv) > 4 else 1
XS = [0, 0.5, 1, 1.5, 2, 3, 4]
rnd = random.Random(SEED)


def counts_add(a, b):
    """carry-transition counts (n00, n01, n10, n11) for a + b, columns 1..L-1"""
    s = a + b
    C = s ^ a ^ b
    L = s.bit_length()
    mask = (1 << (L - 1)) - 1          # pairs (j, j+1) for j = 1 .. L-1 -> positions after shift
    cj = (C >> 1) & mask               # carry into column j (j >= 1), bit index j-1
    cn = (C >> 2) & mask               # carry into column j+1
    n11 = (cj & cn).bit_count()
    n10 = (cj & ~cn & mask).bit_count()
    n01 = (~cj & cn & mask).bit_count()
    n00 = (L - 1) - n11 - n10 - n01
    return [n00, n01, n10, n11]


def lam2(c):
    n00, n01, n10, n11 = c
    p11 = n11 / max(1, n10 + n11); p01 = n01 / max(1, n00 + n01)
    dens = (n10 + n11) / max(1, sum(c))
    return p11 - p01, dens, n10 + n11, n00 + n01


def se_lam2(c):
    n00, n01, n10, n11 = c
    a = n10 + n11; b = n00 + n01
    p11 = n11 / max(1, a); p01 = n01 / max(1, b)
    return math.sqrt(p11 * (1 - p11) / max(1, a) + p01 * (1 - p01) / max(1, b))


def add(c, d):
    return [x + y for x, y in zip(c, d)]


def T(n):
    return n >> 1 if n % 2 == 0 else (3 * n + 1) >> 1


def exact_model():
    """exact stationary law of the (carry, previous bit) chain for n + (2n+1) with iid uniform bits, and its spectrum"""
    from fractions import Fraction as F
    import numpy as np
    st = [(0, 0), (0, 1), (1, 0), (1, 1)]
    P = [[F(0)] * 4 for _ in range(4)]
    for i, (c, p) in enumerate(st):
        for nb in (0, 1):
            c2 = 1 if nb + p + c >= 2 else 0
            P[i][st.index((c2, nb))] += F(1, 2)
    pi = [F(1, 3), F(1, 6), F(1, 6), F(1, 3)]
    assert all(sum(pi[i] * P[i][j] for i in range(4)) == pi[j] for j in range(4)), "stationarity"
    m1 = pi[2] + pi[3]
    p11 = sum(pi[i] * P[i][j] for i in (2, 3) for j in (2, 3)) / m1
    p01 = sum(pi[i] * P[i][j] for i in (0, 1) for j in (2, 3)) / (1 - m1)
    ev = sorted(np.linalg.eigvals(np.array([[float(x) for x in r] for r in P])), key=lambda z: -abs(z))
    return p11, p01, p11 - p01, m1, ev


def main():
    print(f"e387  B={B} bits, R={R} orbits, window W={W} odd steps, seed={SEED}")
    p11, p01, l2x, m1, ev = exact_model()
    print(f"exact model: P(1|1) = {p11}, P(1|0) = {p01}, lam2 = {l2x}, carry density {m1}; "
          f"spectrum of the 4-state (carry, prev bit) chain: {[round(complex(z).real, 6) for z in ev]}")
    # (H) Holte control
    c = [0, 0, 0, 0]
    for _ in range(200):
        c = add(c, counts_add(rnd.getrandbits(B) | (1 << (B - 1)), rnd.getrandbits(B) | (1 << (B - 1))))
    l, d, _, _ = lam2(c)
    print(f"(H) Holte, independent a+b:   lam2 = {l:.5f} +- {se_lam2(c):.5f} (must be 0.5), carry density {d:.5f} (0.5)")
    # (M) model: iid random n, addition n + (2n+1)
    cM = [0, 0, 0, 0]
    for _ in range(400):
        n = rnd.getrandbits(B) | (1 << (B - 1)) | 1
        cM = add(cM, counts_add(n, 2 * n + 1))
    lM, dM, _, _ = lam2(cM); seM = se_lam2(cM)
    print(f"(M) model, iid n, n+(2n+1):   lam2 = {lM:.5f} +- {seM:.5f},  carry density {dM:.5f}")
    # (F) frozen control
    m = B
    n = (1 << m) - 1; cF = [0, 0, 0, 0]; steps = 0
    while steps < W:
        if n & 1:
            cF = add(cF, counts_add(n, 2 * n + 1)); steps += 1
        n = T(n)
    lF, dF, a1, a0 = lam2(cF)
    print(f"(F) frozen n=2^{m}-1, first {W} odd steps: lam2 = {lF:.5f}, P(1|1) = {cF[3]/max(1,a1):.5f}, "
          f"carry density {dF:.5f}  (must look frozen: P(1|1) ~ 1)")
    # orbits
    print(f"\n{'k/B':>5} {'bits/B':>7} {'carry dens':>10} {'lam2':>9} {'+-':>7} {'z vs (M)':>8}")
    for x in XS:
        cK = [0, 0, 0, 0]; bits = []; alive = 0
        for rr in range(R):
            rs = random.Random(SEED * 1000 + rr)
            n = rs.getrandbits(B) | (1 << (B - 1))
            K = int(x * B)
            for _ in range(K):
                n = T(n)
            if n.bit_length() < 64:
                continue
            alive += 1; bits.append(n.bit_length())
            steps = 0
            while steps < W and n > 1:
                if n & 1:
                    cK = add(cK, counts_add(n, 2 * n + 1)); steps += 1
                n = T(n)
        if not alive:
            print(f"{x:5.2f}  all orbits below 64 bits"); continue
        l, d, _, _ = lam2(cK); se = se_lam2(cK)
        z = (l - lM) / math.sqrt(se ** 2 + seM ** 2)
        print(f"{x:5.2f} {sum(bits)/len(bits)/B:7.3f} {d:10.5f} {l:9.5f} {se:7.5f} {z:8.2f}   ({alive}/{R} orbits alive)", flush=True)


if __name__ == '__main__':
    main()
