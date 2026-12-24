"""e385: brute-force audit of Lemma DQ_r case (iii) (charged pairs) at r = 6..9 on the theta = 0.501 leaf cosets.

Context.  Theorem A_r (bet2prime_outline 5b, PROVED paper) rests on Lemma DQ_r.  Its earlier brute-force audit (e223 and the
2026-12-22 extension) covered r <= 6 and never tested case (iii) at r >= 6.  The theta = 0.501 closure (e348, e384) uses
leaves up to r = 9.  This script tests, on the actual leaves B = {g = g0 mod 3^(r-1)}:

Claim (iii), for r-blocks w = (a, ...), w' = (b, ...) with a != b and equal e224 signature
    sig(w) = (Y_w(g0) mod 3^r, D_w mod 3^r),   D_w = (Y_w(g1) - Y_w(g0))/3^(r-1),  g1 = g0 (1 + 3^(r-1))
("charged"), and ANY tails tau, tau' (full words w tau, w' tau'):
    (C1) v3(Y_{w tau}(g) - Y_{w' tau'}(g)) >= r for every g in B   (collision at level r everywhere on B), and
    (C2) min(v3(Y_{w tau}(g) - Y_{w' tau'}(g)), 2r-1) is the same for every g in B   (Psi constant mod 3^(2r-1) on B).
Wrong variant that must FAIL (non-vacuity): "near-miss" pairs, with equal first coordinate Y mod 3^r but different D
(case (i) of DQ_r: Psi is a similarity on B) must violate (C2) for most pairs.
(A near-miss pair with v3(D - D') = k violates (C2) when v(Psi(z0)) >= r - 1 + k; that always holds for k <= 1, so
 >= 8/9 of near-miss pairs must violate.)
Blocks are deduplicated before pairing.

Method: exact integers mod 3^(2r).  As g runs over B mod 3^M (M = 2r), h = g^-1 runs over {h = g0^-1 mod 3^(r-1)}, and
Y_word(g) = sum_i 3^i h^(S_i) mod 3^M only needs h.  All 3^(M-r+1) = 3^(r+1) residues are tested per pair.
Blocks are sampled from the geometric(theta) law (letters capped at LCAP); tails have length M (enough mod 3^M).
Usage: python e385_dqr_charged_audit.py [NSAMP=200000] [NPAIR=40] [seed=1]
"""
import sys
import json
import numpy as np
from fractions import Fraction as Fr

NSAMP = int(sys.argv[1]) if len(sys.argv) > 1 else 200000
NPAIR = int(sys.argv[2]) if len(sys.argv) > 2 else 40
SEED = int(sys.argv[3]) if len(sys.argv) > 3 else 1
TH = 0.501
LCAP = 12
rng = np.random.default_rng(SEED)


def sample_letters(n, k):
    x = rng.geometric(1 - TH, size=(n, k))
    return np.minimum(x, LCAP)


def ypow(h, S, MOD):
    """h^S mod MOD for int64 array h (values < MOD <= 3^18) and python int S >= 0"""
    out = np.ones_like(h); base = h.copy(); e = S
    while e:
        if e & 1:
            out = (out * base) % MOD
        base = (base * base) % MOD
        e >>= 1
    return out


def Y_vec(word, h, MOD):
    """Y_word = sum_i 3^i h^(S_i) mod MOD, vectorized over h"""
    s = np.zeros_like(h); S = 0; p3 = 1
    for x in word:
        S += int(x)
        if p3 >= MOD:
            break
        s = (s + p3 * ypow(h, S, MOD)) % MOD
        p3 *= 3
    return s


def v3_arr(x, cap):
    v = np.zeros(x.shape, dtype=np.int64); y = x.copy(); live = np.ones(x.shape, bool)
    for _ in range(cap):
        z = live & (y % 3 == 0)
        v += z; y = np.where(z, y // 3, y); live = z
    v[x == 0] = cap
    return np.minimum(v, cap)


def audit_leaf(r, g0):
    M2 = 3 ** (2 * r); R = 3 ** r
    g1 = g0 * (1 + 3 ** (r - 1))
    h0 = pow(g0, -1, M2); h1 = pow(g1, -1, M2)
    # sample blocks, signatures (vectorized over samples: powers via table)
    B = np.unique(sample_letters(NSAMP, r), axis=0)
    n = len(B)
    Smax = int(B.sum(axis=1).max())
    pw0 = [pow(h0, s, M2) for s in range(Smax + 1)]; pw1 = [pow(h1, s, M2) for s in range(Smax + 1)]
    pw0 = np.array(pw0, dtype=object); pw1 = np.array(pw1, dtype=object)
    S = np.cumsum(B, axis=1)
    Y0 = np.zeros(n, dtype=object); Y1 = np.zeros(n, dtype=object)
    for i in range(r):
        Y0 = (Y0 + 3 ** i * pw0[S[:, i]]) % M2
        Y1 = (Y1 + 3 ** i * pw1[S[:, i]]) % M2
    dif = (Y1 - Y0) % M2
    assert all(int(d) % 3 ** (r - 1) == 0 for d in dif[:1000])
    sigY = [int(y) % R for y in Y0]; sigD = [(int(d) // 3 ** (r - 1)) % R for d in dif]
    keys = {}
    for idx in range(n):
        keys.setdefault((sigY[idx], sigD[idx]), []).append(idx)
    byY = {}
    for (y, d), lst in keys.items():
        byY.setdefault(y, []).append((d, lst[0]))
    charged = []; seen = set()
    for lst in keys.values():
        if len(lst) < 2:
            continue
        for i in lst:
            for j in lst:
                if B[i, 0] < B[j, 0]:
                    key = (tuple(B[i]), tuple(B[j]))
                    if key not in seen:
                        seen.add(key); charged.append((i, j))
    near = []
    for y, lst in byY.items():
        for (d1, i) in lst:
            for (d2, j) in lst:
                if d1 != d2 and B[i, 0] != B[j, 0] and (B[i, 0] - B[j, 0]) % 2 == 0:
                    near.append((i, j))
                    if len(near) > 20 * NPAIR:
                        break
    rng.shuffle(charged); rng.shuffle(near)
    M = 2 * r; MOD = 3 ** M
    hB = (pow(g0, -1, MOD) + 3 ** (r - 1) * np.arange(3 ** (M - r + 1), dtype=np.int64)) % MOD
    # sanity: these are exactly the inverses of the g in B mod 3^M
    c1 = c2 = 0; bad = []; ntest = 0
    for (i, j) in charged[:NPAIR]:
        t1 = sample_letters(1, M)[0]; t2 = sample_letters(1, M)[0]
        w1 = list(B[i]) + list(t1); w2 = list(B[j]) + list(t2)
        v = v3_arr((Y_vec(w1, hB, MOD) - Y_vec(w2, hB, MOD)) % MOD, 2 * r - 1)
        ntest += 1
        ok1 = bool((v >= r).all()); ok2 = bool((v == v[0]).all())
        c1 += ok1; c2 += ok2
        if not (ok1 and ok2):
            bad.append((tuple(B[i]), tuple(B[j]), int(v.min()), int(v.max())))
    nn = 0; nviol = 0
    for (i, j) in near[:NPAIR]:
        t1 = sample_letters(1, M)[0]; t2 = sample_letters(1, M)[0]
        w1 = list(B[i]) + list(t1); w2 = list(B[j]) + list(t2)
        v = v3_arr((Y_vec(w1, hB, MOD) - Y_vec(w2, hB, MOD)) % MOD, 2 * r - 1)
        nn += 1; nviol += not bool((v == v[0]).all())
    return dict(r=r, g0=g0, ncharged_found=len(charged), tested=ntest, C1=c1, C2=c2, bad=bad[:3],
                near_found=len(near), near_tested=nn, near_violate_C2=nviol)


def main():
    dump = json.load(open('data/e348_th0.501_r9_A30.json'))
    t = Fr(501, 1000); A2 = float(3 * (1 - t) / (1 + t))
    leaves = sorted([k for k, v in dump.items() if A2 + v[1] < 1 and int(k.split(',')[0]) >= 6],
                    key=lambda k: (int(k.split(',')[0]), int(k.split(',')[1])))
    allok = True
    for k in leaves:
        r, g0 = map(int, k.split(','))
        res = audit_leaf(r, g0)
        ok = res['tested'] > 0 and res['C1'] == res['tested'] and res['C2'] == res['tested']
        allok &= ok
        print(f"{k:>8}: charged pairs found {res['ncharged_found']:>6}, tested {res['tested']:>3}: (C1) {res['C1']}, "
              f"(C2) {res['C2']}  {'OK' if ok else 'FAIL ' + str(res['bad'])} | wrong variant (near-miss, Y-equal D-differ): "
              f"{res['near_violate_C2']}/{res['near_tested']} violate C2 (must be >= ~8/9: forced when v(D-D') <= 1)", flush=True)
    print("DQ_r case (iii) audit on the theta=0.501 leaves r>=6:", "PASS" if allok else "FAIL")


if __name__ == '__main__':
    main()
