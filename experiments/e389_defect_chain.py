"""e389: defect coordinates for the -1 pair chain, its sectors, and the depth lemmas (I42 piece P1).

The -1 chain (outline 5b, e235/e237): state = (normalized carry c, difference D) before the digit test; test 3 | c + D;
c1 = (c + D)/3; a letter pair (x, y) of equal parity, d = y - x, moves to (s_x c1, D + d), s_x = +1 (x even), -1 (x odd).
Weight 3 * p_x p_y per digit; tied = (0, 0).

(A) Defect coordinates (PROVED, algebra; checked here).  Put n = 4c + D.  Then test <=> 3 | n, and
      odd pair:  n' = -n/3 + d,      even pair:  n' = n/3 + 2D + d,      D' = D + d.
    In passing-state coordinates k = n/3:  odd pair passes next iff d = k (mod 3), k' = (d - k)/3;
                                            even pair passes next iff d = -(k + 2D) (mod 3), k' = (k + 2D + d)/3.
    Locks: odd-lock k = 0 (c = -D/4) is fixed by equal odd pairs; even-lock k = D (c = D/2) is fixed by equal even pairs.
(B) Sectors (PROVED): n = 4c + D forces n = D (mod 4), i.e. 3k = D (mod 4), and this set is invariant under both
    branches (odd: -k = 3k mod 4; even: k + D = 4k = 0 mod 4).  D is a sum of even differences, so the real chain lives on
    V = {D even, 3k = D mod 4}.  Box states outside V (e.g. (k, D) = (0, +-1)) carry a faster spurious mode
    (0.854 at theta = 1/2 on a box without the constraint), so any bound must be stated on V.
    CORRECTION (fresh review 2026-12-25): c' = +-(c + D)/3 has the parity of c (D even), and the start has c = 0, so the
    reachable chain lives on {c even} = {3k - D = 0 mod 8}.  Exact rates at theta = 1/2 (review, R up to 2000):
    0.821918 on the reachable c-even sector, 0.826425 on the c-odd sector.  The box values printed in (B) below were
    not converged (300 power iterations).
(C) Depth m(k, D) := min(v3(k), v3(k - D)) (finite for untied states; v3(D) >= m).
    Decrement lemma (PROVED, ultrametric argument; checked here exhaustively on a box):
      an equal odd pair passes iff v3(k) >= 1 and gives m' <= m; m' <= m - 1 if v3(k) = m;
      an equal even pair passes iff v3(k - D) >= 1 and gives m' <= m; m' <= m - 1 if v3(k - D) = m.
    So equal letters never deepen a state; long free runs come only from the locks (rates kappa0 and
    kappa_e = 3 sum_{x even} p_x^2) or from depth already present.
    Depth lemma (PROVED): m >= j with (k, D) != (0, 0) forces max(|k|, |D|) >= 3^j.
    Pre-tied warning (checked): a state with v3(k + D) = t, depth 0, reaches depth >= t - 1 in one step with the single
    letter difference d = k (weight 3 w(k), not small for |k| = 2).  So no potential depending on m alone can certify
    the untied rate; the potential must see v3(k + D) (the one-step pre-image of the tied set k = -D, d = k).
Checks printed: (A) mass sequence equals e237/e388's chain (relative diff), (B) sector rates on a box,
(C) the decrement lemma on all states of a box (count of violations must be 0; wrong variant "even pair always
decrements" must have violations), and a pre-tied example.
Usage: python e389_defect_chain.py [theta=0.5]
"""
import sys
import numpy as np

TH = float(sys.argv[1]) if len(sys.argv) > 1 else 0.5
L = 40
p = [(1 - TH) * TH ** (x - 1) for x in range(1, L + 1)]
wo, we = {}, {}
for x in range(1, L + 1):
    for y in range(1, L + 1):
        if (x - y) % 2:
            continue
        t = wo if x % 2 else we
        t[y - x] = t.get(y - x, 0.0) + p[x - 1] * p[y - 1]
wo = {d: w for d, w in wo.items() if w > 1e-18}
we = {d: w for d, w in we.items() if w > 1e-18}


def v3(x):
    if x == 0:
        return 10 ** 6
    v = 0
    while x % 3 == 0:
        x //= 3; v += 1
    return v


def chain_cD(J, DM):
    """original (c, D) chain, dict-sparse, start = one step out of tied with x != y"""
    W = {}
    for dct in (wo, we):
        for d, w in dct.items():
            if d:
                W[(0, d)] = W.get((0, d), 0.0) + w
    out = []
    for _ in range(J):
        N = {}
        for (c, D), w in W.items():
            if (c + D) % 3:
                continue
            c1 = (c + D) // 3
            for dct, s in ((wo, -1), (we, 1)):
                for d, ww in dct.items():
                    st = (s * c1, D + d)
                    if abs(st[1]) <= DM and st != (0, 0):
                        N[st] = N.get(st, 0.0) + 3 * w * ww
        W = N
        out.append(sum(W.values()))
    return out


def chain_nD(J, DM):
    W = {}
    for dct in (wo, we):
        for d, w in dct.items():
            if d:
                W[(d, d)] = W.get((d, d), 0.0) + w      # n = 4*0 + D
    out = []
    for _ in range(J):
        N = {}
        for (n, D), w in W.items():
            if n % 3:
                continue
            for dct, odd in ((wo, True), (we, False)):
                for d, ww in dct.items():
                    n2 = -n // 3 + d if odd else n // 3 + 2 * D + d
                    st = (n2, D + d)
                    if abs(st[1]) <= DM and st != (0, 0):
                        N[st] = N.get(st, 0.0) + 3 * w * ww
        W = N
        out.append(sum(W.values()))
    return out


def box_rate(KM, DM, sector):
    ks = np.arange(-KM, KM + 1); Ds = np.arange(-DM, DM + 1)
    K, D = np.meshgrid(ks, Ds, indexing='ij')
    if sector == 'V':
        W = ((D % 2 == 0) & ((3 * K - D) % 4 == 0)).astype(float)
    else:
        W = np.ones(K.shape)
    W[KM, DM] = 0
    lam = 0
    for _ in range(300):
        N = np.zeros_like(W)
        for dct, odd in ((wo, True), (we, False)):
            for d, w in dct.items():
                if odd:
                    ok = (d - K) % 3 == 0; k2 = (d - K) // 3
                else:
                    ok = (K + 2 * D + d) % 3 == 0; k2 = (K + 2 * D + d) // 3
                D2 = D + d
                v = ok & (np.abs(k2) <= KM) & (np.abs(D2) <= DM) & (W != 0)
                np.add.at(N, (k2[v] + KM, D2[v] + DM), 3 * w * W[v])
        N[KM, DM] = 0
        lam = N.sum() / W.sum(); W = N / N.sum()
    return lam


def main():
    print(f"e389  theta={TH}")
    a = chain_cD(30, 200); b = chain_nD(30, 200)
    rel = max(abs(x - y) / x for x, y in zip(a, b))
    print(f"(A) (c,D) chain vs (n,D) defect chain, 30 digits: max rel diff {rel:.2e} (must be ~1e-15); "
          f"ratio at j=30: {a[-1]/a[-2]:.6f}")
    print(f"(B) box 60x60 rates: real sector V {box_rate(60, 60, 'V'):.6f}; all box states, no constraint "
          f"(spurious) {box_rate(60, 60, 'all'):.6f}; box 120x120 on V {box_rate(120, 120, 'V'):.6f}")
    # (C) decrement lemma
    viol = 0; wrong = 0; tested = 0
    R = 300
    for k in range(-R, R + 1, 2):
        for D in range(-R, R + 1, 2):
            if k == 0 and D == 0:
                continue
            m = min(v3(k), v3(k - D))
            # odd equal pair
            if v3(k) >= 1:
                k2 = -k // 3; m2 = min(v3(k2), v3(k2 - D)); tested += 1
                if (k2, D) != (0, 0):
                    if m2 > m or (v3(k) == m and m2 > m - 1):
                        viol += 1
            if v3(k - D) >= 1:
                k2 = (k + 2 * D) // 3; m2 = min(v3(k2), v3(k2 - D)); tested += 1
                if (k2, D) != (0, 0):
                    if m2 > m or (v3(k - D) == m and m2 > m - 1):
                        viol += 1
                    if not (m2 <= m - 1):
                        wrong += 1
    print(f"(C) decrement lemma on k, D even, |k|,|D| <= {R}: {tested} equal-pair transitions, violations {viol} "
          f"(must be 0); wrong variant 'even equal pair always decrements': {wrong} counterexamples (must be > 0)")
    # depth lemma
    bad = 0
    for k in range(-R, R + 1, 2):
        for D in range(-R, R + 1, 2):
            if (k, D) == (0, 0):
                continue
            m = min(v3(k), v3(k - D))
            if 3 ** m > max(abs(k), abs(D)):
                bad += 1
    print(f"    depth lemma (m >= j => max(|k|,|D|) >= 3^j) on the same box: violations {bad} (must be 0)")
    # pre-tied example
    k = 2; D = -2 + 8 * 3 ** 7          # reachable: 3k - D = 0 mod 8 (c even)
    m = min(v3(k), v3(k - D)); k2 = (k - k) // 3; D2 = D + k
    print(f"    pre-tied example: (k, D) = ({k}, {D}) has depth {m}, v3(k+D) = {v3(k + D)}; the odd pair with d = k "
          f"(weight 3w(2) = {3 * wo.get(2, 0):.4f}) lands at (k', D') = ({k2}, {D2}), depth {min(v3(k2), v3(k2 - D2))}")


if __name__ == '__main__':
    main()
