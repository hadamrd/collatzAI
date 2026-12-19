"""e211_K_blockmajorant.py -- route K (bet1prime_K.md), K-block decoupling majorants.

For a block of K letters with fixed total b, the K-1 interior partial sums of iid Geom(theta) letters are a
uniform (K-1)-subset of {1..b-1}  (P(composition) = (1-th)^K th^(b-K), constant in the composition).
Hence (Lemma K1_K, bet1prime_K.md)
   |chi_m(xi)| <= F^K_m(xi) := sum_b P_K(b) |G_m(xi,b)| F^K_{m-K}(xi 2^-b mod 3^{m-K}),
   G_m(xi,b) = binom(b-1,K-1)^-1 sum_{0<s_1<...<s_{K-1}<b} prod_t e(xi 2^-s_t / 3^{m-t+1}),
with F^K_m = |chi_m| for m < K.  K = 2 is Tao's pair decoupling; K = m gives |chi_m| exactly.
G is computed by nested cumulative sums: N_t(s) = N_t(s-1) + e(phi_t(s)) N_{t-1}(s-1), N_0 = 1.

Modes:
  exh J K1,K2,.. th1 th2 ..   : exhaustive max over primitive xi mod 3^m, m <= J
  fam J1,J2,.. K D th ..      : wedge family xi = 2^r, r = ceil(j log2 3) - d, d = 1..D, up to large j
                                (field Phi(e,m) = (2^e mod 3^m)/3^m; walk windows truncated at mean +- 14 sd;
                                 outside the window F is set to 1 (upper) and 0 (lower); both reported)
"""
import sys
import math
import numpy as np

TPI = 2j * np.pi
import os
WSD = float(os.environ.get('E211_WSD', '14'))  # walk-window half-width in sd units (fam mode)


def PK(K, th, b):
    return math.comb(b - 1, K - 1) * (1 - th) ** K * th ** (b - K)


def bmax_for(K, th, tol=1e-14):
    tail, b = 1.0, K
    while True:
        tail -= PK(K, th, b)
        if tail < tol:
            return b, max(tail, 0.0)
        b += 1


def chi_exh(J, th):
    tol = 1e-15
    Amax = int(np.ceil(np.log(tol) / np.log(th))) + 1
    pa = (1 - th) * th ** np.arange(Amax)
    chi = {0: np.ones(1, dtype=np.complex128)}
    for m in range(1, J + 1):
        q = 3 ** m
        inv2 = pow(2, -1, q)
        w = np.arange(q, dtype=np.int64)
        acc = np.zeros(q, dtype=np.complex128)
        prev = chi[m - 1]
        for a in range(1, Amax + 1):
            w = (w * inv2) % q
            acc += pa[a - 1] * np.exp(TPI * w / q) * prev[w % (3 ** (m - 1))]
        chi[m] = acc
    return chi


def exh(J, Ks, ths):
    for th in ths:
        chi = chi_exh(J, th)
        res = {}
        for K in Ks:
            Bm, tailm = bmax_for(K, th)
            F = {m: np.abs(chi[m]) for m in range(min(K, J + 1))}
            for m in range(K, J + 1):
                q = 3 ** m
                inv2 = pow(2, -1, q)
                eta = np.arange(q, dtype=np.int64)
                w = eta.copy()
                N = [np.ones(q, dtype=np.complex128)] + [np.zeros(q, dtype=np.complex128) for _ in range(K - 1)]
                acc = np.zeros(q)
                qlow = 3 ** (m - K)
                for s in range(1, Bm):
                    # add s to the nested sums; w = eta 2^-s
                    w = (w * inv2) % q
                    for t in range(K - 1, 0, -1):
                        qt = 3 ** (m - t + 1)
                        ph = np.exp(TPI * (w % qt) / qt)
                        N[t] = N[t] + ph * N[t - 1]
                    b = s + 1
                    if b < K:
                        continue
                    wb = (w * inv2) % q
                    G = np.abs(N[K - 1]) / math.comb(b - 1, K - 1)
                    acc += PK(K, th, b) * G * F[m - K][wb % qlow]
                F[m] = acc + tailm
            res[K] = F
        units = lambda m: (np.arange(3 ** m) % 3) != 0
        print(f"theta={th}: max over primitive xi; columns: m, max|chi|, then max F^K for K in {Ks}")
        rows = []
        for m in range(1, J + 1):
            u = units(m)
            row = [np.abs(chi[m][u]).max()] + [res[K][m][u].max() for K in Ks]
            rows.append(row)
            print(f"  {m:2d}  " + "  ".join(f"{x:.3e}" for x in row))
        print("  local rates over the last 4 levels, c = -log(M_m/M_{m-4})/4:")
        for i in range(4, J):
            m = i + 1
            cs = [-math.log(rows[i][c] / rows[i - 4][c]) / 4 for c in range(len(rows[i]))]
            print(f"   m={m:2d}  " + "  ".join(f"{c:.3f}" for c in cs))
        sys.stdout.flush()


def phi_window(m, elo, ehi):
    """Phi(e,m) = (2^e mod 3^m)/3^m for e in [elo, ehi], as float array."""
    q = 3 ** m
    per = 2 * 3 ** (m - 1)
    x = pow(2, elo % per, q)
    out = np.empty(ehi - elo + 1)
    for i in range(ehi - elo + 1):
        out[i] = x / q
        x = (2 * x) % q
    return out


def fam(Js, K, D, th):
    Bm, tailm = bmax_for(K, th)
    mu = K / (1 - th)
    sd = math.sqrt(K * th) / (1 - th)
    # small-level exact |chi| table for the base levels
    chi = chi_exh(K, th)
    print(f"theta={th} K={K} Bmax={Bm}")
    for j in Js:
        L2 = math.log2(3)
        rs = [math.ceil(j * L2) - d for d in range(1, D + 1)]
        rmax, rmin = max(rs), min(rs)
        m0 = j % K
        levels = list(range(m0, j + 1, K))          # m0, m0+K, ..., j
        # number of blocks between level m and the top: k = (j-m)/K ; window for e at level m
        def window(m):
            k = (j - m) // K
            c = (rmin + rmax) / 2 - k * mu
            W = WSD * math.sqrt(max(k, 1)) * sd + (rmax - rmin) / 2 + 2
            lo = int(math.floor(c - W))
            hi = min(int(math.ceil(c + W)), rmax)
            return lo, hi
        Fup, Flo, Wlo = None, None, None
        for m in levels:
            lo, hi = window(m)
            if m == j:
                lo, hi = rmin, rmax
            n = hi - lo + 1
            if m < K:
                if m == 0:
                    vals = np.ones(n)
                else:
                    q = 3 ** m
                    per = 2 * 3 ** (m - 1)
                    vals = np.array([abs(chi[m][pow(2, e % per, q)]) for e in range(lo, hi + 1)])
                Fu, Fl = vals.copy(), vals.copy()
            else:
                # field at levels m-t+1, t = 1..K-1, over e in [lo - Bm, hi]
                ph = {}
                for t in range(1, K):
                    ph[t] = np.exp(TPI * phi_window(m - t + 1, lo - Bm, hi))
                base = lo - Bm
                N = [np.ones(n, dtype=np.complex128)] + [np.zeros(n, dtype=np.complex128) for _ in range(K - 1)]
                accu = np.zeros(n)
                accl = np.zeros(n)
                plo, phi_ = Wlo
                for s in range(1, Bm):
                    b = s + 1
                    for t in range(K - 1, 0, -1):
                        # e - s for e in [lo, hi]  -> index (e - s - base)
                        seg = ph[t][lo - s - base: hi - s - base + 1]
                        N[t] = N[t] + seg * N[t - 1]
                    if b < K:
                        continue
                    G = np.abs(N[K - 1]) / math.comb(b - 1, K - 1)
                    # lookup F_{m-K} at e - b
                    idx = np.arange(lo - b, hi - b + 1)
                    inside = (idx >= plo) & (idx <= phi_)
                    fu = np.ones(n)
                    fl = np.zeros(n)
                    fu[inside] = Fup[idx[inside] - plo]
                    fl[inside] = Flo[idx[inside] - plo]
                    w = PK(K, th, b)
                    accu += w * G * fu
                    accl += w * G * fl
                Fu, Fl = accu + tailm, accl
            Fup, Flo, Wlo = Fu, Fl, (lo, hi)
        best = Fup.argmax()
        print(f"  j={j:4d}  max_d F_up={Fup.max():.4e}  F_lo={Flo[best]:.4e}  at d={rmax - (rmin + best) + 1}"
              f"  rate_up=-log(F_up)/j={-math.log(Fup.max()) / j:.4f}")
        sys.stdout.flush()


if __name__ == "__main__":
    mode = sys.argv[1]
    if mode == "exh":
        J = int(sys.argv[2])
        Ks = [int(k) for k in sys.argv[3].split(",")]
        ths = [float(t) for t in sys.argv[4:]]
        exh(J, Ks, ths)
    else:
        Js = [int(x) for x in sys.argv[2].split(",")]
        K = int(sys.argv[3])
        D = int(sys.argv[4])
        for th in sys.argv[5:]:
            fam(Js, K, D, float(th))
