"""Exp 33: the k-th Collatz parity bit as a Boolean polynomial in the bits of n.

T(n) = n/2 (n even), (3n+1)/2 (n odd).  p_k(n) = T^k(n) mod 2.
Terras: p_k(n) = x_k XOR f_k(x_0..x_{k-1}),  f_k(r) = T^k(r) mod 2 for r = n mod 2^k.
We study f_k : F_2^k -> F_2:
  * ANF (GF(2) polynomial): degree, number of monomials, degree profile
  * Walsh spectrum (XOR characters):   max_{a} |W(a)| / 2^k
  * additive characters of Z/2^k:      max_{t != 0} |sum (-1)^f e(t r/2^k)| / 2^k
Bounded: k <= KMAX (2^KMAX int64 arrays).
"""
import sys
import numpy as np



def f_table(k):
    r = np.arange(1 << k, dtype=np.int64)
    for _ in range(k):
        odd = r & 1
        r = np.where(odd == 1, (3 * r + 1) >> 1, r >> 1)
    return (r & 1).astype(np.uint8)


def anf(tt, k):
    a = tt.copy()
    for i in range(k):
        a = a.reshape(-1, 2, 1 << i)
        a[:, 1, :] ^= a[:, 0, :]
        a = a.reshape(-1)
    return a


def walsh(tt, k):
    w = (1 - 2 * tt.astype(np.int64))
    for i in range(k):
        w = w.reshape(-1, 2, 1 << i)
        s = w[:, 0, :] + w[:, 1, :]
        d = w[:, 0, :] - w[:, 1, :]
        w = np.stack([s, d], axis=1).reshape(-1)
    return w


def main():
    KMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 20

    popc = np.vectorize(lambda m: bin(int(m)).count("1"))

    print(f"{'k':>3} {'deg':>4} {'#mon':>8} {'mon/2^k':>8} {'Wmax':>8} {'argmaxW':>10} {'Zmax':>8} {'argmaxZ':>8}")
    for k in range(1, KMAX + 1):
        tt = f_table(k)
        A = anf(tt, k)
        mons = np.nonzero(A)[0]
        deg = int(popc(mons).max()) if len(mons) else -1
        W = walsh(tt, k)
        Wn = np.abs(W) / (1 << k)
        aW = int(np.argmax(Wn))
        Z = np.abs(np.fft.fft(1 - 2 * tt.astype(np.float64))) / (1 << k)
        Z[0] = 0
        aZ = int(np.argmax(Z))
        print(f"{k:>3} {deg:>4} {len(mons):>8} {len(mons)/(1<<k):>8.4f} {Wn.max():>8.4f} {aW:>10b} {Z.max():>8.4f} {aZ:>8}")
        if k in (4, 5, 6):
            terms = sorted(mons, key=lambda m: (popc(m), m))
            print("    ANF f_%d =" % k, " + ".join("1" if m == 0 else "".join(f"x{i}" for i in range(k) if m >> i & 1) for m in terms))


if __name__ == "__main__":
    main()
