"""e398: the -1 coset CLOSES for theta in [0.50025, 0.9]: a finite robust residue certificate (I42 P1, closing side).

Chain: the FULL -1 pair chain (e235/e389 defect coordinates (k, D) at passing states, tied state (0, 0) INCLUDED, no
exclusion), with one step = one letter pair (x, y) of equal parity, d = y - x, weight 3 p_x p_y:
    x odd:  passes iff d = k (mod 3),        k' = (d - k)/3,        D' = D + d
    x even: passes iff d = -(k + 2D) (mod 3), k' = (k + 2D + d)/3,   D' = D + d.
E_t(s) = total weight of t admissible steps from the integer state s.  phi_r <= 3 sup_s E_{r-1}(s) (the initial
letter-pair mass is <= 1; the T-twist only removes mass).
Robust operator at resolution N (M = 3^N): for a residue r of (k, D) mod M,
    (T om)(r) = max over the 9 lifts s~ of r mod 3M of  sum_{trans, |d| <= L, letters <= X} 3 wbar(d) om(s~' mod M)
              + tailbar * max(om),
where s~' mod M is determined by s~ mod 3M.  T is monotone and positively homogeneous, and by induction on t,
E_t(s) <= (T^t 1)(s mod M) for every integer state s and every theta in the interval [t0, t0 + h], provided wbar
dominates the true weights there: pbar_x = (1 - t0)(t0 + h)^(x-1) >= p_x(theta).  tailbar bounds the omitted pairs
(|d| > L or a letter > X) in closed form.  If om > 0 and T om <= R om with R < 1, then
    sup_s E_t(s) <= (max om / min om) R^t,  so phi_r -> 0 geometrically and A2 + phi_r < 1 for large r:
the -1 coset closes at a finite depth (with Theorem A_r: its whole ball B_r(-1) is certified at that depth).
Floats: om from power iteration; every computed quantity is a sum of nonnegative products (<= 2000 terms), so the
computed T om has relative error <= 1e-12 (Higham gamma_n); we inflate R by (1 + 1e-11).
Claim (PROVED, computer-assisted, float64 with inflation, given the -1 chain formula (paper); not LEAN): R < 1 on an
adaptive grid covering [0.50025, 0.9].  With e393/e394 (phi_r -> infinity and A2 + phi_r >= 1 at every depth on
(1/2, 0.50024]), the -1 coset's closing threshold on theta <= 0.9 lies in (0.50024, 0.50025); (0.9, 1) not certified.
Fresh review 2026-12-25: HOLDS WITH CAVEATS (operator validity, envelope, tail, transitions, coverage confirmed;
independent exact control sup_s E_t <= T^t 1 for t <= 6 at 0.6, 0.50025, 0.9, 0.5002, tight to >= 0.9998).
Caveats (CORRECTIONS per review):
  * the robust rate (h -> 0) equals the PERRON RATE lambda of the renewal (1 = A2/lambda + sum g_l lambda^-l) to 9
    digits, not A2 + G(1) itself (the two agree to first order); it crosses 1 between 0.500241 and 0.500242;
  * the closing depth exists for each theta but is not uniform: from max om/min om ~ 3e5 the depth bound is ~1.1e6 at
    0.50025, ~1e4 at 0.501 (actual closing depth there: 9), ~37 at 0.6;
  * closing of the -1 coset does NOT give a.e. L^2 density on the minus half: that still needs CONJ M (-1 is the worst
    coset; verified only r <= 7) and Theorem A_r (paper; LEAN only at 251/500 on g = 5 mod 9);
  * it does settle the outline's "untied survival rate < 1" premise on [0.50025, 0.9] (untied <= full <= R), via a
    residue potential for the full chain (not a depth potential; consistent with the e390 obstruction).
Wrong variant (must fail): the same certificate on [0.50020, 0.50021] (below theta_c) gives R > 1 (weak test: forced by
the tied self-loop).  Stronger control (run with argument "control"): the TRUE sup of E_t over all integer states,
computed exactly on residues mod 3^t (E_t depends only on s mod 3^t), never exceeds (T^t 1) for t <= 5.
Usage: python e398_robust_closing.py [N=3] [L=120] [X=600] [theta_max=0.9]   |   python e398_robust_closing.py control
"""
import sys
import numpy as np
import scipy.sparse as sp

CONTROL = len(sys.argv) > 1 and sys.argv[1] == 'control'
if CONTROL:
    sys.argv = sys.argv[:1]
N = int(sys.argv[1]) if len(sys.argv) > 1 else 3
L = int(sys.argv[2]) if len(sys.argv) > 2 else 120
X = int(sys.argv[3]) if len(sys.argv) > 3 else 600
TMAX = float(sys.argv[4]) if len(sys.argv) > 4 else 0.9
M = 3 ** N; M1 = 3 * M
K, D = np.meshgrid(np.arange(M1), np.arange(M1), indexing='ij'); K = K.ravel(); D = D.ravel()
PAR = (K % M) * M + (D % M)
ORDER = np.argsort(PAR, kind='stable'); STARTS = np.searchsorted(PAR[ORDER], np.arange(M * M))


def build(t0, h):
    """robust operator pieces for theta in [t0, t0 + h] (float upper envelope)"""
    a, b = 1 - t0, t0 + h
    p = a * b ** np.arange(X)                    # pbar_x, x = 1..X
    po, pe = p[0::2], p[1::2]                    # odd letters x = 1, 3, ...; even x = 2, 4, ...
    wts = {}
    for par_, arr in ((1, po), (0, pe)):
        n = arr.size
        for j in range(-(L // 2), L // 2 + 1):   # d = 2j
            if j >= 0:
                s = float(np.dot(arr[:n - j], arr[j:]))
            else:
                s = float(np.dot(arr[-j:], arr[:n + j]))
            wts[(par_, 2 * j)] = 3 * s
    # tail: pairs with |d| > L (both letters <= X) plus pairs with a letter > X; closed forms, all >= true values
    Ptot = a / (1 - b)                           # sum_x pbar_x (all x) >= P_odd + P_even
    dmin = 2 * (L // 2 + 1)                      # smallest omitted |d|
    tail_d = 3 * 2 * Ptot * (a * b ** (dmin) / (1 - b))       # sum_x pbar_x sum_{y >= x + dmin} pbar_y <= Ptot * b^dmin * Ptot ... (bounded crudely)
    tail_d = 3 * 2 * Ptot * Ptot * b ** dmin
    tail_x = 3 * 2 * Ptot * (a * b ** X / (1 - b))
    tail = (tail_d + tail_x) * (1 + 1e-9)
    rows, cols, vals = [], [], []
    for (par_, d), w in wts.items():
        if par_ == 1:
            ok = (d - K) % 3 == 0; k2 = ((d - K) // 3) % M
        else:
            ok = (K + 2 * D + d) % 3 == 0; k2 = ((K + 2 * D + d) // 3) % M
        idx = np.nonzero(ok)[0]
        rows.append(idx); cols.append((k2 * M + (D + d) % M)[idx]); vals.append(np.full(idx.size, w * (1 + 1e-12)))
    A = sp.csr_matrix((np.concatenate(vals), (np.concatenate(rows), np.concatenate(cols))), shape=(K.size, M * M))
    return A, tail


def Top(A, tail, om):
    return np.maximum.reduceat((A @ om)[ORDER], STARTS) + tail * om.max()


def certify(t0, h, it=800):
    A, tail = build(t0, h)
    v = np.ones(M * M)
    for _ in range(it):
        tv = Top(A, tail, v); v = tv / tv.max()
    if v.min() <= 0:
        return np.inf, tail
    R = float((Top(A, tail, v) / v).max()) * (1 + 1e-11)
    return R, tail


def main():
    print(f"e398  N={N} (M={M}), |d|<={L}, letters<={X}, range [0.50025, {TMAX}]", flush=True)
    t0 = 0.50025; h = 2e-6; allok = True; n = 0; worst = (0.0, None)
    while t0 < TMAX:
        h = min(h, TMAX - t0)
        R, tail = certify(t0, h)
        if R < 1:
            n += 1
            if 1 - R < 1 - worst[0] or worst[1] is None:
                pass
            if R > worst[0]:
                worst = (R, (t0, t0 + h))
            if n % 10 == 1 or t0 < 0.5003:
                print(f"  [{t0:.7f}, {t0 + h:.7f}]  R = {R:.9f}  tail {tail:.1e}  OK", flush=True)
            t0 = t0 + h
            if 1 - R > 0.5 * 2.67 * (t0 - 0.500242):
                h *= 1.6
        else:
            if h < 1e-8:
                print(f"  [{t0:.7f}, {t0 + h:.7f}]  R = {R:.9f}  FAIL (h too small)"); allok = False; break
            h /= 2
    print(f"  {n} intervals; worst R = {worst[0]:.9f} on {worst[1]}")
    print(f"=> PROVED (given the -1 chain formula): R < 1, hence phi_r -> 0 geometrically, for all theta in [0.50025, {TMAX}]"
          if allok else "=> certificate FAILED")
    R, _ = certify(0.50020, 1e-5)
    print(f"wrong variant [0.50020, 0.50021] (below theta_c): R = {R:.9f} (must be > 1)")


def control(th, tmax=5):
    """true sup over integer states of E_t vs robust (T^t 1), at a single theta (h = 1e-13)"""
    A, tail = build(th, 1e-13)
    tb = [np.ones(M * M)]
    for _ in range(tmax):
        tb.append(Top(A, tail, tb[-1]))
    # weights per (parity, d), same truncation, for the exact residue recursion
    a, b = 1 - th, th
    pp = a * b ** np.arange(X); po, pe = pp[0::2], pp[1::2]
    wl = []
    for par_, arr in ((1, po), (0, pe)):
        n = arr.size
        for j in range(-(L // 2), L // 2 + 1):
            w = float(np.dot(arr[:n - j], arr[j:])) if j >= 0 else float(np.dot(arr[-j:], arr[:n + j]))
            wl.append((par_, 2 * j, 3 * w))
    worst = 0.0
    E = {0: np.ones(1)}                          # E_0 on residues mod 3^0
    for t in range(1, tmax + 1):
        Mt = 3 ** t; Mp = 3 ** (t - 1)
        kk, dd = np.meshgrid(np.arange(Mt), np.arange(Mt), indexing='ij'); kk = kk.ravel(); dd = dd.ravel()
        e = np.zeros(kk.size)
        for par_, d, w in wl:
            if par_ == 1:
                ok = (d - kk) % 3 == 0; k2 = ((d - kk) // 3) % Mp
            else:
                ok = (kk + 2 * dd + d) % 3 == 0; k2 = ((kk + 2 * dd + d) // 3) % Mp
            tgt = k2 * Mp + (dd + d) % Mp
            e[ok] += w * E[t - 1][tgt[ok]]
        E[t] = e
        r = (kk % M) * M + (dd % M) if Mt >= M else None
        if r is None:                            # t < N: compare each lift class of resolution 3^t
            # (T^t 1)(r) for r mod M must dominate E_t(r mod 3^t)
            rr = np.arange(M * M); kr, dr = rr // M, rr % M
            ratio = (e[(kr % Mt) * Mt + (dr % Mt)] / tb[t]).max()
        else:
            ratio = (e / tb[t][r]).max()
        worst = max(worst, ratio)
        print(f"  control theta={th}: t={t}: max E_t / (T^t 1) = {ratio:.6f} (must be <= 1)", flush=True)
    return worst <= 1 + 1e-9


if __name__ == '__main__':
    if CONTROL:
        print(f"e398 control  N={N}, |d|<={L}, letters<={X}")
        ok = all([control(0.6), control(0.50025), control(0.9)])
        print("=> control PASS" if ok else "=> control FAIL")
    else:
        main()
