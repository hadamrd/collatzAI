"""Exp 12: Wirsching's condition (*1) (On positive predecessor density in 3n+1 dynamics, 2003, Theorem 1),
tested exactly.

e_l(k, a) = #backward paths into a with l inverse-T1 steps (n -> (2n-1)/3, needs n = 2 mod 3) and k doublings
(n -> 2n), depends only on a mod 3^l.  Recursion (last T1-step first):
    e_0(k, a) = 1,
    e_l(k, a) = sum_{j>=0, 2^j a = 2 (mod 3)} e_{l-1}(k - j, (2^{j+1} a - 1)/3  mod 3^{l-1}).
(*1): exists beta, mu > 0:  liminf_l  min_{a in Z3*} e_l(k_l, a) / ebar_l(k_l) >= mu  for |k_l - l| <= beta sqrt(l).
Sufficient for uniform positive predecessor density (Thm 1).  We compute R_l(k) := min_a e_l(k,a)/ebar_l(k).
Sanity: ebar_l(k) should equal the Haar average formula (1.4); we check it against the brute mean.
"""
import sys, os, math, json, time
import numpy as np

sys.stdout.reconfigure(encoding='utf-8')
HERE = os.path.dirname(os.path.abspath(__file__))


def run(Lmax, extra=4):
    K = Lmax + extra * int(math.isqrt(Lmax)) + 2
    E = np.ones((K + 1, 1), dtype=np.float64)          # l = 0: e_0(k, a) = 1, residues mod 3^0
    rows = []
    for l in range(1, Lmax + 1):
        N, Np = 3 ** l, 3 ** (l - 1)
        a = np.arange(N, dtype=np.int64)
        new = np.zeros((K + 1, N), dtype=np.float64)
        p2 = np.ones(N, dtype=np.int64)                  # 2^j a mod 3N  (need (2^{j+1}a - 1)/3 mod 3^{l-1})
        cur = a % (3 * N)
        for j in range(K + 1):
            ok = (cur % 3) == 2
            tgt = (((2 * cur - 1) // 3) % Np)
            if ok.any():
                idx = np.nonzero(ok)[0]
                # new[k, idx] += E[k - j, tgt[idx]] for k >= j
                new[j:, idx] += E[:K + 1 - j, tgt[idx] if Np > 1 else np.zeros(len(idx), dtype=np.int64)]
            cur = (2 * cur) % (3 * N)
        E = new
        units = a % 3 != 0
        ebar = E[:, units].mean(axis=1)
        Emin = E[:, units].min(axis=1)
        out = {}
        for dk in (-2, -1, 0, 1, 2):
            k = l + dk * max(1, int(round(math.sqrt(l))))
            if 0 <= k <= K and ebar[k] > 0:
                out[dk] = (k, float(Emin[k] / ebar[k]))
        amin = int(np.nonzero(units)[0][np.argmin(E[l, units])])
        binom = math.comb(2 * l, l)
        rows.append(dict(l=l, R=out, argmin_a=amin, ebar_l=float(ebar[l]), binom=binom))
        print(f"l={l:>2}  ebar_l(l)={ebar[l]:.4e} (C(2l,l)={binom:.4e}, ratio {ebar[l] / binom:.4f})  "
              f"R_l at k = l + d*sqrt(l): " + "  ".join(f"d={d:+d}:{v[1]:.4f}" for d, v in sorted(out.items())) +
              f"   worst a mod 3^l = {amin}", flush=True)
    return rows


if __name__ == '__main__':
    L = int(sys.argv[1]) if len(sys.argv) > 1 else 12
    rows = run(L)
    json.dump(rows, open(os.path.join(HERE, 'data', 'e12_results.json'), 'w'), indent=1)
