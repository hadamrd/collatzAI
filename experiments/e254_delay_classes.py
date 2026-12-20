"""Gap W_D' (outline 5d): split charged weight f_r(B) into delay classes j = v(Delta'') - 1 in {0, 1, >=2}.
Y''_w = sum_i 3^i A_i^2 g^-A_i ; mod 27 needs i = 0,1,2:
    a^2 g^-a (mod 27) + 3 (A1^2 g^-A1 mod 9) + 9 (A2^2 g^-A2 mod 3),  A1 = a+u1 (mod 18 suffices), A2 = a+u1+u2 (mod 6).
u-state label = (u1 mod 18, (u1+u2) mod 6): 108 labels.  Same-first-letter term groups labels by Y'' value (see e252 fix).
Prints per shell the means of f^(0), f^(1), f^(>=2) and the global per-level ratios, to test
  Lemma G_1 (global): E_shell f_{m+1}^(1) <= rho0 E_shell f_m^(1) once m >= 4,
and the decay of the delayed classes.  Letters <= A (diagnostic truncation).
Self-check: f^(0)+f^(1)+f^(>=2) = f and f^(>=1) agrees with e252 (printed for r <= 5).
Usage: python e254_delay_classes.py RMAX A theta
"""
import sys
import numpy as np


def coset_classes(r, g0, A, th):
    P = 3 ** r; MODB = 3 ** (2 * r)
    g1 = g0 * (1 + 3 ** (r - 1))
    e = np.zeros(A + 1, dtype=np.int64); c = np.zeros(A + 1, dtype=np.int64)
    gi0 = pow(g0, -1, MODB); gi1 = pow(g1, -1, MODB)
    for x in range(1, A + 1):
        a0 = pow(gi0, x, MODB); a1 = pow(gi1, x, MODB)
        diff = (a1 - a0) % MODB
        e[x] = a0 % P; c[x] = (diff // 3 ** (r - 1)) % P
    pw = np.array([(1 - th) * th ** (x - 1) for x in range(1, A + 1)])
    NL = 108
    law = np.ones(1); p = 0; nlab = 1
    for k in range(1, r):
        q = 3 ** (p + 1); S = law.shape[0] // nlab
        idx = np.arange(S * nlab, dtype=np.int64)
        sidx = idx // nlab; old = idx % nlab
        o1 = old // 6 if nlab == NL else np.zeros_like(old)
        pp = 3 ** p if p > 0 else 1
        y = sidx % pp; D = sidx // pp; base = 1 + 3 * y
        newS = q * q
        new = np.zeros(newS * NL)
        for x in range(1, A + 1):
            Y2 = (e[x] * base) % q
            D2 = (c[x] * base + 3 * e[x] * D) % q
            lab = (x % 18) * 6 + ((x + o1) % 6)
            tgt = (Y2 + q * D2) * NL + lab
            new += np.bincount(tgt, weights=pw[x - 1] * law, minlength=newS * NL)
        law = new; p += 1; nlab = NL
    q = 3 ** (p + 1); S = law.shape[0] // nlab
    idx = np.arange(S * nlab, dtype=np.int64)
    sidx = idx // nlab; labv = idx % nlab
    u1 = labv // 6; s12 = labv % 6
    pp = 3 ** p; y = sidx % pp; D = sidx // pp; base = 1 + 3 * y
    nS = q * q
    gi27 = pow(g0 % 27, -1, 27); gi9 = gi27 % 9
    m = np.zeros(nS); m9 = np.zeros(nS * 9); m27 = np.zeros(nS * 27)
    law2 = law.reshape(S, nlab)
    same = same9 = same27 = 0.0
    lawS = law2.sum(axis=1)
    labs = np.arange(NL); L1 = labs // 6; L12 = labs % 6
    for a in range(1, A + 1):
        A1 = a + L1; A2 = a + L12
        t0 = (a * a * pow(gi27, a, 27)) % 27
        t1 = ((A1 * A1) % 9 * np.array([pow(gi9, int(v), 9) for v in A1])) % 9
        t2 = ((A2 * A2) % 3 * np.where(A2 % 2 == 0, 1, 2)) % 3
        ypp_lab = (t0 + 3 * t1 + 9 * t2) % 27
        Y2 = (e[a] * base) % q
        D2 = (c[a] * base + 3 * e[a] * D) % q
        cls = Y2 + q * D2
        wgt = pw[a - 1] * law
        m += np.bincount(cls, weights=wgt, minlength=nS)
        yp = ypp_lab[labv]
        m9 += np.bincount(cls * 9 + yp % 9, weights=wgt, minlength=nS * 9)
        m27 += np.bincount(cls * 27 + yp, weights=wgt, minlength=nS * 27)
        same += pw[a - 1] ** 2 * float(np.dot(lawS, lawS))
        for mod, acc in ((9, 0), (27, 1)):
            vals = ypp_lab % mod
            tot = 0.0
            for v in np.unique(vals):
                col = law2[:, vals == v].sum(axis=1)
                tot += float(np.dot(col, col))
            if acc == 0:
                same9 += pw[a - 1] ** 2 * tot
            else:
                same27 += pw[a - 1] ** 2 * tot
    f = P * (float(np.dot(m, m)) - same)
    f1 = P * (float(np.dot(m9, m9)) - same9)      # class >= 1
    f2 = P * (float(np.dot(m27, m27)) - same27)   # class >= 2
    return f, f - f1, f1 - f2, f2


def v3(n):
    k = 0
    while n % 3 == 0:
        n //= 3; k += 1
    return k


def brute(r, g0, A, th):
    import itertools
    M = 3 ** (3 * r); g1 = g0 * (1 + 3 ** (r - 1))
    h0 = pow(g0, -1, M); h1 = pow(g1, -1, M)
    p = lambda x: (1 - th) * th ** (x - 1)
    cls = {}
    for w in itertools.product(range(1, A + 1), repeat=r):
        S = 0; Y0 = Y1 = Ypp = 0; wt = 1.0
        for i, x in enumerate(w):
            S += x; wt *= p(x)
            Y0 += 3 ** i * pow(h0, S, M); Y1 += 3 ** i * pow(h1, S, M); Ypp += 3 ** i * S * S * pow(h0, S, M)
        D = ((Y1 - Y0) % M) // 3 ** (r - 1)
        cls.setdefault((Y0 % 3 ** r, D % 3 ** r), []).append((w[0], Ypp % 27, wt))
    f = f1 = f2 = 0.0
    for L in cls.values():
        for (a, ya, wa) in L:
            for (b, yb, wb) in L:
                if a != b:
                    f += wa * wb
                    if ya % 9 == yb % 9: f1 += wa * wb
                    if ya == yb: f2 += wa * wb
    P = 3 ** r
    return P * f, P * (f - f1), P * (f1 - f2), P * f2


def main():
    if sys.argv[1] == '--brute':
        A = int(sys.argv[2]); th = float(sys.argv[3]); worst = 0.0; r = 4
        for g0 in [g for g in range(27) if g % 3 == 2]:
            x = coset_classes(r, g0, A, th); y = brute(r, g0, A, th)
            worst = max(worst, max(abs(u - v) / max(abs(v), 1e-12) for u, v in zip(x, y) if abs(v) > 1e-15))
            print(r, g0, ['%.6e' % u for u in x], ['%.6e' % v for v in y])
        print('max relative mismatch', worst); return
    RMAX = int(sys.argv[1]); A = int(sys.argv[2]); th = float(sys.argv[3])
    rho0 = (1 + th * th) / (1 + th) ** 2
    prev = {}
    for r in range(4, RMAX + 1):
        acc = {}
        for g0 in range(3 ** (r - 1)):
            if g0 % 3 != 2:
                continue
            f, c0, c1, c2 = coset_classes(r, g0, A, th)
            assert c0 >= -1e-12 and c1 >= -1e-12 and c2 >= -1e-12, (r, g0, c0, c1, c2)
            s = min(v3(g0 + 1), r - 1)
            a = acc.setdefault(s, [0, 0.0, 0.0, 0.0, 0.0])
            a[0] += 1; a[1] += f; a[2] += c0; a[3] += c1; a[4] += c2
        for s in sorted(acc):
            n, f, c0, c1, c2 = acc[s]
            mf, m0, m1, m2 = f / n, c0 / n, c1 / n, c2 / n
            line = f"r={r} s={s} n={n}: E f={mf:.4e}  E f0={m0:.4e}  E f1={m1:.4e}  E f>=2={m2:.4e}"
            if s in prev and s < r - 1:
                pf, p0, p1, p2 = prev[s]
                line += f"  ratios f0 {m0 / p0:.3f} f1 {m1 / p1 if p1 else 0:.3f} f>=2 {m2 / p2 if p2 else 0:.3f} (rho0={rho0:.3f})"
            print(line, flush=True)
            prev[s] = (mf, m0, m1, m2)


main()
