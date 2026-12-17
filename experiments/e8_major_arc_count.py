"""Exp 8: do the major arcs alone reproduce N0 (= 1 at trivial shapes L=2k, 0 elsewhere)?
N_major(Q) = (1/D) * sum_{t in {0} u {+-q^{-1} : q = 2^a 3^i <= Q}} S(t), compared with N0 and C/D."""
import sys, os, math, itertools, json
import numpy as np
sys.stdout.reconfigure(encoding='utf-8')
HERE = os.path.dirname(os.path.abspath(__file__))
LOG23 = math.log2(3)

def residues(L, k, D):
    p3 = [pow(3, k-1-i, D) for i in range(k)]; p2 = [pow(2, a, D) for a in range(L)]
    out = np.empty(math.comb(L-1, k-1), dtype=np.int64)
    for idx, rest in enumerate(itertools.combinations(range(1, L), k-1)):
        c = p3[0]
        for i, a in enumerate(rest, 1): c += p3[i] * p2[a]
        out[idx] = c % D
    return out

rows = []
print(f"{'L':>3} {'k':>3} {'D':>9} {'N0':>3} {'C/D':>8} | N_major(Q) for Q = 10, 100, 1e3, 1e4, 1e6, all-orbit")
for L in range(8, 23):
    ks = sorted({k for k in (int(L/LOG23), int(L/LOG23) - 1, L // 2 if L % 2 == 0 else None) if k and 3**k < 2**L})
    for k in ks:
        D = 2**L - 3**k
        if D > 3_000_000 or math.comb(L-1, k-1) > 3_000_000: continue
        r = residues(L, k, D); C = len(r)
        h = np.bincount(r, minlength=D).astype(float)
        S = np.conj(np.fft.fft(h))
        qs = sorted({2**a * 3**i for a in range(0, 3*L) for i in range(0, 2*k) if 2**a*3**i < 10**12 and math.gcd(2**a*3**i, D) == 1})
        out = []
        for Q in (10, 100, 1e3, 1e4, 1e6, 1e12):
            ts = {0}
            for q in qs:
                if q <= Q:
                    t = pow(q, -1, D); ts.add(t); ts.add((-t) % D)
            out.append(float(sum(S[t].real for t in ts) / D))
        rows.append(dict(L=L, k=k, D=D, N0=int(h[0]), CD=C/D, Nmaj=out))
        print(f"{L:>3} {k:>3} {D:>9} {int(h[0]):>3} {C/D:>8.3f} | " + "  ".join(f"{x:8.3f}" for x in out), flush=True)
json.dump(rows, open(os.path.join(HERE, 'data', 'e8_results.json'), 'w'), indent=1)
