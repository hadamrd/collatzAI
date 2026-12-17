"""Experiment 5: Collatz cycles as point counting mod D, via Fourier analysis.

For L steps with k odd steps (3^k < 2^L), a cycle through an odd n0 with parity vector v
(odd positions 0 = A_0 < A_1 < ... < A_{k-1} < L) satisfies n0 * D = c_v with
    D = 2^L - 3^k,   c_v = sum_i 3^(k-1-i) 2^(A_i).
So  #cycles(L,k) <= N0 := #{v : c_v = 0 mod D} = (1/D) sum_t S(t),
    S(t) = sum_v e(t c_v / D).
The t = 0 term is C/D with C = binom(L-1, k-1).  For admissible (L,k) we have C << D,
so "no cycles" <=> the t != 0 terms cancel the main term exactly.

We measure, for the most dangerous pairs (k maximal with 3^k < 2^L, i.e. D smallest):
  N0 and which v solve it, C/D, max_{t!=0} |S(t)|/sqrt(C)  (Weil-type normalisation),
  the collision ratio  sum_t |S|^2 / (D C)  (= 1 iff the c_v are distinct mod D),
  and the triangle-inequality bound sum_{t!=0} |S(t)| / D  that a pure size bound would give.
"""
import sys, os, math, itertools, json
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))


def residues(L, k, D):
    """c_v mod D for all v with A_0 = 0 (cycle starts at an odd element)."""
    p3 = [pow(3, k - 1 - i, D) for i in range(k)]
    p2 = [pow(2, a, D) for a in range(L)]
    out = np.empty(math.comb(L - 1, k - 1), dtype=np.int64)
    for idx, rest in enumerate(itertools.combinations(range(1, L), k - 1)):
        c = p3[0]                      # A_0 = 0
        for i, a in enumerate(rest, 1):
            c += p3[i] * p2[a]
        out[idx] = c % D
    return out


def analyse(L, k):
    D = 2 ** L - 3 ** k
    r = residues(L, k, D)
    C = len(r)
    hist = np.bincount(r, minlength=D).astype(np.float64)
    S = np.fft.fft(hist)              # S(t) up to conjugation: sum_v e(-t c_v / D)
    absS = np.abs(S[1:])
    N0 = int(hist[0])
    sols = []
    if N0:
        for rest in itertools.combinations(range(1, L), k - 1):
            A = (0,) + rest
            c = sum(3 ** (k - 1 - i) * 2 ** a for i, a in enumerate(A))
            if c % D == 0:
                sols.append((c // D, A))
    imax = int(np.argmax(absS)) + 1
    return dict(L=L, k=k, D=D, C=C, N0=N0, solutions=[(n, list(A)) for n, A in sols][:5],
                expected=C / D,
                max_ratio=float(absS.max() / math.sqrt(C)), argmax_t=imax, gcd_t_D=math.gcd(imax, D),
                mean_ratio=float(absS.mean() / math.sqrt(C)),
                collisions=float((np.abs(S) ** 2).sum() / (D * C)),
                triangle=float(absS.sum() / D),
                random_cancel=float(math.sqrt((absS ** 2).sum()) / D))


def main():
    Lmax = int(sys.argv[1]) if len(sys.argv) > 1 else 24
    rows = []
    print(f"{'L':>3} {'k':>3} {'D':>10} {'C':>9} {'N0':>3} {'C/D':>9} {'max|S|/sqrtC':>12} {'mean|S|/sqrtC':>13} "
          f"{'collis':>7} {'sum|S|/D':>9} {'sqrt(sum|S|^2)/D':>16}  solutions(n0)")
    for L in range(3, Lmax + 1):
        k = int(math.floor(L / math.log2(3)))
        while 3 ** k >= 2 ** L:
            k -= 1
        for kk in (k, k - 1):
            if kk < 1 or math.comb(L - 1, kk - 1) > 6_000_000 or 2 ** L - 3 ** kk > 60_000_000:
                continue
            a = analyse(L, kk)
            rows.append(a)
            print(f"{L:>3} {kk:>3} {a['D']:>10} {a['C']:>9} {a['N0']:>3} {a['expected']:>9.2e} {a['max_ratio']:>12.2f} "
                  f"{a['mean_ratio']:>13.3f} {a['collisions']:>7.3f} {a['triangle']:>9.2e} {a['random_cancel']:>16.2e}  "
                  f"{[s[0] for s in a['solutions']]}")
    json.dump(rows, open(os.path.join(HERE, 'data', 'e5_results.json'), 'w'), indent=1)


if __name__ == '__main__':
    main()
