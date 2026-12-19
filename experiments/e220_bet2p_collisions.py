"""e220 -- Bet 2' (almost every generator): parameter-averaged collision counts.

mu_{theta,g} = law of Y_g = sum_{i>=0} 3^i g^{-(a_1+...+a_{i+1})} in Z_3, a_i iid Geom(theta) on {1,2,...},
P(a) = (1-theta) theta^{a-1}.  Q_n(g) = 3^n sum_{x mod 3^n} mu_g(x + 3^n Z_3)^2, which depends only on g mod 3^n.

For every unit g mod 3^N (or a Monte Carlo sample) and every level n <= N we compute Q_n(g) EXACTLY up to float64
rounding, by the push-forward Y = g^{-a}(1 + 3Y') in discrete-log coordinates (2 is a primitive root mod 3^j):
    log nu_j = (push of nu_{j-1} under y -> 1+3y) (*) (law of -a*log g mod L_j),   L_j = 2*3^(j-1),
a cyclic convolution on Z/L_j (FFT).  Letters are folded EXACTLY: g^{-a} mod 3^j depends on a mod L_j, and
P(a = b mod L) = (1-t)t^(b-1)/(1-t^L) (1 <= b < L), (1-t)t^(L-1)/(1-t^L) (b = 0).

Reported (per theta): averages of Q_n over all units g mod 3^n, over the localized sets
    G_K = { g : v_3(g-1) <= K and v_3(g+1) <= K }        (K = 1, 2, 3),
over each class C(+,k) = {v_3(g-1) = k}, C(-,k) = {v_3(g+1) = k}; R_n = Q_n - A2 Q_{n-1} (A2 = 3(1-t)/(1+t)) for
each average; Q_n(2); and the first-letter split of R_n:
    R^{3nd}_n = collision mass of first-letter pairs with 3 does not divide (a-b)   [Lemma T1: E_all = (3/2)(P(3nd)+P(3nd,2|d))]
    R^{3d}_n  = the rest (a != b, 3 | a-b)                                            [unproved part]
computed exactly through the Gram matrix of the 6 classes a mod 6 (valid for n >= 2, L_n divisible by 6).

Usage:  python e220_bet2p_collisions.py exact N            (all units mod 3^N)
        python e220_bet2p_collisions.py mc N S seed         (S random units mod 3^N)
        python e220_bet2p_collisions.py check               (brute-force validation, n <= 4; Lemma T1 pair check)
        python e220_bet2p_collisions.py thresh              (naive closure A2 + 9 w3 on each side; theta*_-)
        python e220_bet2p_collisions.py types N             (exact per-g split of R_m by two-letter block type: tests T1, T2, CS)
"""
import sys
import numpy as np

THETAS = [0.5, 0.55, 0.6, 0.7, 0.8]
KS = [1, 2, 3]


def tables(N):
    T = {}
    for j in range(1, N + 1):
        M = 3 ** j
        L = 2 * 3 ** (j - 1)
        pw = np.empty(L, dtype=np.int64)
        x = 1
        for t in range(L):
            pw[t] = x
            x = (2 * x) % M
        lg = -np.ones(M, dtype=np.int64)
        lg[pw] = np.arange(L)
        T[j] = dict(M=M, L=L, pw=pw, lg=lg)
    for j in range(2, N + 1):
        pwp = T[j - 1]['pw']
        T[j]['push'] = T[j]['lg'][(1 + 3 * pwp) % T[j]['M']]
        assert (T[j]['push'] >= 0).all()
    return T


def fold(theta, L):
    b = np.arange(L, dtype=np.float64)
    w = (1 - theta) * theta ** (b - 1)
    w[0] = (1 - theta) * theta ** (L - 1)
    return w / (1 - theta ** L)


def vval(x, n):
    """3-adic valuation of integer x, capped at n (x taken mod 3^n)."""
    x %= 3 ** n
    if x == 0:
        return n
    v = 0
    while x % 3 == 0:
        x //= 3
        v += 1
    return v


def run_g(g, N, T, FW, split_levels):
    """Return Q[th][j] for j=1..N, and split[th][j] = (R3nd, R3d_plus_diag) for j in split_levels."""
    out_Q = np.zeros((len(THETAS), N + 1))
    out_S = np.zeros((len(THETAS), N + 1, 2))
    prev = [None] * len(THETAS)
    for j in range(1, N + 1):
        L = T[j]['L']
        gam = int(T[j]['lg'][g % T[j]['M']])
        barr = np.arange(L, dtype=np.int64)
        pos = (-(barr * gam)) % L
        r6 = barr % 6
        for ti, th in enumerate(THETAS):
            eta = np.bincount(pos, weights=FW[ti][j], minlength=L)
            if j == 1:
                omega = np.zeros(L)
                omega[0] = 1.0
            else:
                omega = np.bincount(T[j]['push'], weights=prev[ti], minlength=L)
            Om = np.fft.rfft(omega)
            H = np.fft.rfft(eta)
            nu = np.fft.irfft(Om * H, L)
            prev[ti] = nu
            out_Q[ti, j] = 3 ** j * float(np.dot(nu, nu))
            if j in split_levels and L % 6 == 0:
                wk = np.full(Om.shape[0], 2.0)
                wk[0] = 1.0
                wk[-1] = 1.0  # L even -> Nyquist bin present
                A = wk * (Om.real ** 2 + Om.imag ** 2)
                Hr = [np.fft.rfft(np.bincount(pos[r6 == r], weights=FW[ti][j][r6 == r], minlength=L)) for r in range(6)]
                G = np.zeros((6, 6))
                for r in range(6):
                    for s in range(r, 6):
                        val = float(np.sum(A * (Hr[r] * np.conj(Hr[s])).real)) / L * 3 ** j
                        G[r, s] = G[s, r] = val
                same3 = sum(G[r, s] for r in range(6) for s in range(6) if (r - s) % 3 == 0)
                diff3 = sum(G[r, s] for r in range(6) for s in range(6) if (r - s) % 3 != 0)
                out_S[ti, j, 0] = diff3
                out_S[ti, j, 1] = same3
    return out_Q, out_S


def pair_probs(theta, amax=4000):
    a = np.arange(1, amax + 1)
    p = (1 - theta) * theta ** (a - 1)
    q6 = np.array([p[(a % 6) == r].sum() for r in range(6)])
    P3nd = sum(q6[r] * q6[s] for r in range(6) for s in range(6) if (r - s) % 3 != 0)
    P3nd_even = sum(q6[r] * q6[s] for r in range(6) for s in range(6) if (r - s) % 3 != 0 and (r - s) % 2 == 0)
    P3d_off = sum(q6[r] * q6[s] for r in range(6) for s in range(6) if (r - s) % 3 == 0) - float((p ** 2).sum())
    return P3nd, P3nd_even, P3d_off


def classes_of(g, N):
    vm, vp = vval(g - 1, N), vval(g + 1, N)
    return vm, vp


def main(mode, N, gs):
    T = tables(N)
    FW = [{j: fold(th, T[j]['L']) for j in range(1, N + 1)} for th in THETAS]
    split_levels = set(range(2, N + 1))
    nT = len(THETAS)
    keys = ['all'] + ['G%d' % K for K in KS] + ['C+%d' % k for k in range(1, 5)] + ['C-%d' % k for k in range(1, 5)]
    # membership is fixed by the level-N class of g (stable for n > K); for each set we accumulate
    # Q_n, Q_{n-1} and the split at level n over the SAME g's -> R_n = E Q_n - A2 E Q_{n-1} exactly per set.
    S_Q = {k: np.zeros((nT, N + 1)) for k in keys}
    S_QQ = {k: np.zeros((nT, N + 1)) for k in keys}
    S_R = {k: np.zeros((nT, N + 1)) for k in keys}
    S_RR = {k: np.zeros((nT, N + 1)) for k in keys}
    S_sp = {k: np.zeros((nT, N + 1, 2)) for k in keys}
    cnt = {k: 0 for k in keys}
    for gi, g in enumerate(gs):
        Qg, Sg = run_g(g, N, T, FW, split_levels)
        vm, vp = vval(g - 1, N), vval(g + 1, N)
        mem = ['all']
        for K in KS:
            if vm <= K and vp <= K:
                mem.append('G%d' % K)
        for k in range(1, 5):
            if vm == k:
                mem.append('C+%d' % k)
            if vp == k:
                mem.append('C-%d' % k)
        Rg = np.zeros_like(Qg)
        for ti, th in enumerate(THETAS):
            A2 = 3 * (1 - th) / (1 + th)
            Rg[ti, 1] = Qg[ti, 1] - A2
            Rg[ti, 2:] = Qg[ti, 2:] - A2 * Qg[ti, 1:-1]
        for kk in mem:
            S_Q[kk] += Qg
            S_QQ[kk] += Qg ** 2
            S_R[kk] += Rg
            S_RR[kk] += Rg ** 2
            S_sp[kk] += Sg
            cnt[kk] += 1
        if gi % 1000 == 0:
            print('# progress %d/%d' % (gi, len(gs)), file=sys.stderr, flush=True)
    Q2 = run_g(2, N, T, FW, set())[0]
    print('# e220 mode=%s N=%d  #g=%d   (g mod 3^%d; Q_n(g) depends on g mod 3^n; uniform g mod 3^N = uniform g mod 3^n)' % (mode, N, len(gs), N))
    print('# set sizes:', ', '.join('%s:%d' % (k, cnt[k]) for k in keys))
    print('# G_K = {v(g-1)<=K, v(g+1)<=K}; C+k = {v(g-1)=k}, C-k = {v(g+1)=k}; classes read off g mod 3^N.')
    print('# R_n = Q_n - A2*Q_{n-1} (per g, then averaged).  R3nd = first letters with 3 nmid (a-b); R3d = R_n - R3nd.')
    for ti, th in enumerate(THETAS):
        A2 = 3 * (1 - th) / (1 + th)
        P3nd, P3nde, P3d = pair_probs(th)
        T1pred = 1.5 * (P3nd + P3nde)
        print('\n## theta = %.2f   A2 = %.6f   P(3nmid d)=%.6f  P(3nmid d, 2|d)=%.6f  P(3|d,d!=0)=%.6f   T1: E_all R3nd = %.6f (exact, all n>=1)'
              % (th, A2, P3nd, P3nde, P3d, T1pred))
        hdr = '# n   Q_n(2)     E_all Q    E_all R    R3nd_all   R3d_all |  E_G1 Q    E_G1 R   R3nd_G1   R3d_G1 |  E_G2 Q   E_G2 R |  E_G3 Q   E_G3 R'
        if mode == 'mc':
            hdr += ' | se(E_all Q) se(E_G1 R)'
        print(hdr)
        for n in range(1, N + 1):
            def m(k, S):
                return S[k][ti, n] / cnt[k] if cnt[k] else float('nan')
            row = '%3d %10.5f %10.4f %10.5f' % (n, Q2[ti, n], m('all', S_Q), m('all', S_R))
            if n >= 2:
                r3nd = S_sp['all'][ti, n, 0] / cnt['all']
                row += ' %10.6f %10.5f' % (r3nd, m('all', S_R) - r3nd)
            else:
                row += ' %10s %10s' % ('-', '-')
            row += ' | %8.4f %9.5f' % (m('G1', S_Q), m('G1', S_R))
            if n >= 2 and cnt['G1']:
                r3nd = S_sp['G1'][ti, n, 0] / cnt['G1']
                row += ' %9.5f %8.5f' % (r3nd, m('G1', S_R) - r3nd)
            else:
                row += ' %9s %8s' % ('-', '-')
            row += ' | %8.4f %8.5f | %8.4f %8.5f' % (m('G2', S_Q), m('G2', S_R), m('G3', S_Q), m('G3', S_R))
            if mode == 'mc':
                def se(k, S, SS):
                    c = cnt[k]
                    mu = S[k][ti, n] / c
                    return np.sqrt(max(SS[k][ti, n] / c - mu * mu, 0.0) / c)
                row += ' | %9.4f %9.5f' % (se('all', S_Q, S_QQ), se('G1', S_R, S_RR))
            print(row)
        print('# per-class E Q_n (columns n = 1..N):')
        for k in ['C+1', 'C+2', 'C+3', 'C+4', 'C-1', 'C-2', 'C-3', 'C-4']:
            if cnt[k]:
                print('#   %-4s (%5d g) Q: ' % (k, cnt[k]) + ' '.join('%8.3f' % (S_Q[k][ti, n] / cnt[k]) for n in range(1, N + 1)))
                print('#   %-4s          R: ' % k + ' '.join('%8.4f' % (S_R[k][ti, n] / cnt[k]) for n in range(1, N + 1)))
    sys.stdout.flush()


def brute(g, n, theta):
    """Direct recursion over residues (no logs, no FFT), letters folded mod L_n (exact fold)."""
    nu = {0: 1.0}  # level 0: Z/1
    for j in range(1, n + 1):
        M = 3 ** j
        L = 2 * 3 ** (j - 1)
        w = fold(theta, L)
        new = np.zeros(M)
        ginv = pow(g, -1, M)
        for y, py in nu.items():
            base = (1 + 3 * y) % M
            for b in range(L):
                new[(pow(ginv, b, M) * base) % M] += py * w[b]
        nu = {x: new[x] for x in range(M) if new[x] > 0}
    return 3 ** n * sum(v * v for v in nu.values())


def check():
    T = tables(5)
    FW = [{j: fold(th, T[j]['L']) for j in range(1, 6)} for th in THETAS]
    worst = 0.0
    for g in [2, 4, 5, 7, 8, 10, 26, 28, 80, 82, 121, 242]:
        Qg, _ = run_g(g, 5, T, FW, set())
        for ti, th in enumerate(THETAS):
            for n in range(1, 5):
                b = brute(g, n, th)
                worst = max(worst, abs(b - Qg[ti, n]) / b)
    print('# check: max rel err FFT-log vs brute (n<=4, 12 g, 5 theta) = %.2e' % worst)
    Qg, _ = run_g(2, 5, T, FW, set())
    print('# check: Q_1(2), Q_2(2) at theta=1/2 = %.12f %.12f   (Pratiher c1 = 5/3 = %.12f, c2 = 15/7 = %.12f)'
          % (Qg[0, 1], Qg[0, 2], 5 / 3, 15 / 7))
    # Lemma T1 single-pair check: a=1,b=3 (3 nmid 2, even) and a=1,b=2 continuations fixed words, count collisions over g
    rng = np.random.default_rng(1)
    m = 7
    M = 3 ** m
    units = [x for x in range(M) if x % 3]
    for (a, b) in [(1, 3), (1, 2), (2, 7), (1, 4), (1, 7), (2, 5)]:
        tot_plus = tot_minus = 0
        locs = []
        for trial in range(20):
            u = rng.integers(1, 9, size=m - 1)
            v = rng.integers(1, 9, size=m - 1)
            cp = cm = 0
            for g in units:
                def Y(first, w):
                    s = 0
                    S = first
                    gi = pow(g, -1, M)
                    s = pow(gi, S, M)
                    for i, ai in enumerate(w):
                        S += int(ai)
                        s += 3 ** (i + 1) * pow(gi, S, M)
                    return s % M
                if Y(a, u) == Y(b, v):
                    if g % 3 == 1:
                        cp += 1
                        if vval(g - 1, m) < m:
                            locs.append(g)
                    else:
                        cm += 1
            tot_plus += cp
            tot_minus += cm
        print('# T1 pair check m=%d (a,b)=(%d,%d), 20 random suffix pairs: #g collide on g=1 mod 3: %s (T1: %s), on g=2 mod 3: %s (T1: %s); g=1-side hits outside g=1 mod 3^m: %d'
              % (m, a, b, tot_plus, (20 if (b - a) % 3 else '-'), tot_minus,
                 (20 if ((b - a) % 3 and (b - a) % 2 == 0) else (0 if (b - a) % 3 else '-')), len(locs)))


def w3(theta, amax=600):
    """Type-3 weights (pairs not covered by the exact lemmas T1, T2), two-letter blocks (a,u1) vs (b,v1):
    plus side : a != b, 3 | b-a, (b-a)/3 = u1 - v1 (mod 3)
    minus side: a != b, 6 | b-a, u1 = v1 (mod 2), (b-a)/3 = s*(u1 - v1) (mod 3), s = (-1)^u1."""
    a = np.arange(1, amax + 1)
    p = (1 - theta) * theta ** (a - 1)
    q6 = np.array([p[(a % 6) == r].sum() for r in range(6)])  # law of u1 mod 6
    # P_{u1,v1}[u1 - v1 = c mod 3]
    Pc_plus = np.zeros(3)
    Pc_minus = np.zeros(3)
    for r in range(6):
        for s_ in range(6):
            c = (r - s_) % 3
            Pc_plus[c] += q6[r] * q6[s_]
            if (r - s_) % 2 == 0:
                sg = 1 if r % 2 == 0 else -1
                Pc_minus[(sg * (r - s_)) % 3] += q6[r] * q6[s_]
    wp = wm = 0.0
    for i in range(amax):
        for j in range(amax):
            if i == j:
                continue
            d = int(a[j] - a[i])
            if d % 3:
                continue
            pp = p[i] * p[j]
            if pp < 1e-300:
                continue
            wp += pp * Pc_plus[(d // 3) % 3]
            if d % 2 == 0:
                wm += pp * Pc_minus[(d // 3) % 3]
    return wp, wm


def thresh():
    print('# naive T1+T2+Cauchy-Schwarz closure: need A2 + 9*w3 < 1 (plus side: every g = 1 mod 3, g != 1; minus side: averaged)')
    print('# theta     A2        w3plus     A2+9w3plus   w3minus    A2+9w3minus')
    for th in [0.5, 0.55, 0.6, 0.65, 0.7, 0.75, 0.8, 0.85, 0.9, 0.95, 0.98]:
        A2 = 3 * (1 - th) / (1 + th)
        wp, wm = w3(th, amax=400 if th < 0.9 else 1500)
        print('%6.3f %9.6f %10.6f %11.6f %10.6f %11.6f' % (th, A2, wp, A2 + 9 * wp, wm, A2 + 9 * wm))
    # bisection for the minus-side threshold
    lo, hi = 0.5, 0.95
    f = lambda t: 3 * (1 - t) / (1 + t) + 9 * w3(t, 400)[1] - 1
    if f(lo) > 0 > f(hi):
        for _ in range(30):
            mid = (lo + hi) / 2
            if f(mid) > 0:
                lo = mid
            else:
                hi = mid
        print('# minus-side threshold theta*_- = %.6f' % ((lo + hi) / 2))


def block_weights(theta, amax=400):
    """Exact (truncated at amax) weights of the two-letter block types on each side.
    plus : T1 = 3 nmid d ; T2 = 3|d, d!=0, sigma != 0 ; T3 = sigma = 0       (sigma = d/3 - (u1-v1) mod 3)
    minus: Z = d odd, or 6|d & u1 != v1 mod 2 ; T1 = 3 nmid d, d even ; T2 = 6|d, u1=v1 mod 2, sigma != 0 ; T3 = sigma = 0
           (sigma = d/3 - s(u1-v1), s = (-1)^u1)."""
    a = np.arange(1, amax + 1)
    p = (1 - theta) * theta ** (a - 1)
    q6 = np.array([p[(a % 6) == r].sum() for r in range(6)])
    D = a[None, :] - a[:, None]
    PP = p[:, None] * p[None, :]
    off = D != 0
    out = {}
    for side in ['plus', 'minus']:
        w = {'Z': 0.0, 'T1': 0.0, 'T2': 0.0, 'T3': 0.0}
        for c in range(6):
            for c2 in range(6):
                qq = q6[c] * q6[c2]
                for dm in range(18):
                    mask = off & ((D % 18) == dm)
                    wt = float(PP[mask].sum()) * qq
                    w[block_type(side, dm, c, c2)] += wt
        out[side] = w
    return out


def block_type(side, dm, c, c2):
    """dm = (b-a) mod 18, c = u1 mod 6, c2 = v1 mod 6."""
    if side == 'plus':
        if dm % 3:
            return 'T1'
        sig = ((dm // 3) - (c - c2)) % 3
        return 'T2' if sig else 'T3'
    if dm % 2:
        return 'Z'
    if dm % 3:
        return 'T1'
    if (c - c2) % 2:
        return 'Z'
    s = 1 if c % 2 == 0 else -1
    sig = ((dm // 3) - s * (c - c2)) % 3
    return 'T2' if sig else 'T3'


def types(N, gstep=1):
    """Exact per-g split of R_m(g) (m >= 3) by two-letter block type, via a 108x108 Gram matrix
    over classes (a mod 18, u1 mod 6) x (b mod 18, v1 mod 6); diagonal a = b removed exactly."""
    T = tables(N)
    FW = [{j: fold(th, T[j]['L']) for j in range(1, N + 1)} for th in THETAS]
    BW = [block_weights(th) for th in THETAS]
    M = 3 ** N
    gs = [x for x in range(1, M, gstep) if x % 3]
    TY = ['Z', 'T1', 'T2', 'T3']
    acc = {side: np.zeros((len(THETAS), N + 1, 4)) for side in ['plus', 'minus']}
    accQ = {side: np.zeros((len(THETAS), N + 1)) for side in ['plus', 'minus']}
    accR = {side: np.zeros((len(THETAS), N + 1)) for side in ['plus', 'minus']}
    cntS = {'plus': 0, 'minus': 0}
    maxZ = 0.0
    maxPlusT12 = 0.0
    maxCS = {th: 0.0 for th in THETAS}
    maxTot = 0.0
    tmat = {}
    for side in ['plus', 'minus']:
        tm = np.zeros((108, 108), dtype=np.int64)
        for r in range(18):
            for c in range(6):
                for r2 in range(18):
                    for c2 in range(6):
                        tm[r * 6 + c, r2 * 6 + c2] = TY.index(block_type(side, (r2 - r) % 18, c, c2))
        tmat[side] = tm
    for gi, g in enumerate(gs):
        side = 'plus' if g % 3 == 1 else 'minus'
        kk = vval(g - 1, N) if side == 'plus' else vval(g + 1, N)
        cntS[side] += 1
        prev = [None] * len(THETAS)
        hist = np.zeros((len(THETAS), N + 1))
        for j in range(1, N + 1):
            L = T[j]['L']
            gam = int(T[j]['lg'][g % T[j]['M']])
            barr = np.arange(L, dtype=np.int64)
            pos = (-(barr * gam)) % L
            for ti, th in enumerate(THETAS):
                eta = np.bincount(pos, weights=FW[ti][j], minlength=L)
                omega = np.zeros(L) if j == 1 else np.bincount(T[j]['push'], weights=prev[ti], minlength=L)
                if j == 1:
                    omega[0] = 1.0
                nu = np.fft.irfft(np.fft.rfft(omega) * np.fft.rfft(eta), L)
                prev[ti] = nu
                hist[ti, j] = 3 ** j * float(np.dot(nu, nu))
                if j >= 3:
                    store = types._store
                    nu_m2 = store[(ti, j - 2)]
                    Lm1 = T[j - 1]['L']
                    gam1 = int(T[j - 1]['lg'][g % T[j - 1]['M']])
                    b1 = np.arange(Lm1, dtype=np.int64)
                    pos1 = (-(b1 * gam1)) % Lm1
                    om1 = np.bincount(T[j - 1]['push'], weights=nu_m2, minlength=Lm1)
                    Om1 = np.fft.rfft(om1)
                    W1 = FW[ti][j - 1]
                    omc = []
                    for c in range(6):
                        sel = (b1 % 6) == c
                        lam = np.fft.irfft(Om1 * np.fft.rfft(np.bincount(pos1[sel], weights=W1[sel], minlength=Lm1)), Lm1)
                        omc.append(np.fft.rfft(np.bincount(T[j]['push'], weights=lam, minlength=L)))
                    Hr = []
                    for r in range(18):
                        sel = (barr % 18) == r
                        Hr.append(np.fft.rfft(np.bincount(pos[sel], weights=FW[ti][j][sel], minlength=L)))
                    K = omc[0].shape[0]
                    wk = np.full(K, 2.0)
                    wk[0] = 1.0
                    wk[-1] = 1.0
                    sw = np.sqrt(wk)
                    V = np.empty((108, K), dtype=complex)
                    for r in range(18):
                        for c in range(6):
                            V[r * 6 + c] = omc[c] * Hr[r] * sw
                    G = (V @ V.conj().T).real * (3 ** j / L)
                    # diagonal a = b: sum_{a = r mod 18} p_a^2 * 3^j <omega_c, omega_c'>
                    OM = np.array([oc * sw for oc in omc])
                    Gom = (OM @ OM.conj().T).real * (3 ** j / L)
                    pr2 = np.array([float((FW[ti][j][(barr % 18) == r] ** 2).sum()) for r in range(18)])
                    for r in range(18):
                        G[r * 6:(r + 1) * 6, r * 6:(r + 1) * 6] -= pr2[r] * Gom
                    tm = tmat[side]
                    sums = np.array([G[tm == t].sum() for t in range(4)])
                    A2f = 3 * float((FW[ti][j] ** 2).sum())  # folded diagonal weight (true A2 minus fold collisions)
                    Rtrue = hist[ti, j] - 3 * (1 - th) / (1 + th) * hist[ti, j - 1]
                    # consistency: sums.sum() + (A2f - A2) Q_{j-1} == Rtrue  (fold-collision letters a = b mod L counted as a=b)
                    tot_err = abs(sums.sum() + (A2f - 3 * (1 - th) / (1 + th)) * hist[ti, j - 1] - Rtrue)
                    maxTot = max(maxTot, tot_err / max(Rtrue, 1e-12))
                    maxZ = max(maxZ, abs(sums[0]))
                    if side == 'plus' and j >= kk + 2:
                        maxPlusT12 = max(maxPlusT12, abs(sums[1]) + abs(sums[2]))
                    w3s = BW[ti][side]['T3']
                    if w3s > 0:
                        maxCS[th] = max(maxCS[th], sums[3] / (9 * w3s * hist[ti, j - 2]))
                    acc[side][ti, j] += sums
                    accR[side][ti, j] += Rtrue
                accQ[side][ti, j] += hist[ti, j]
                types._store[(ti, j)] = nu
        if gi % 200 == 0:
            print('# progress %d/%d' % (gi, len(gs)), file=sys.stderr, flush=True)
    print('# e220 types: exact two-letter block split of R_m(g), all units g mod 3^%d (step %d), m = 3..%d' % (N, gstep, N))
    print('# consistency: max rel |sum of types + fold-correction - R_m| = %.2e' % maxTot)
    print('# Z-type (provably non-colliding for m>=2) max |R^Z_m(g)| = %.2e' % maxZ)
    print('# plus side, m >= v(g-1)+2: max |R^T1_m(g)| + |R^T2_m(g)| = %.2e   (T1, T2 predict 0)' % maxPlusT12)
    for th in THETAS:
        print('# theta=%.2f  max_g,m R^T3_m(g) / (9 w3 Q_{m-2}(g)) = %.12f   (Cauchy-Schwarz: <= 1)' % (th, maxCS[th]))
    for ti, th in enumerate(THETAS):
        A2 = 3 * (1 - th) / (1 + th)
        bw = BW[ti]
        print('\n## theta=%.2f  A2=%.6f  minus-side weights: Z=%.6f T1=%.6f T2=%.6f T3=%.6f ; plus: T1=%.6f T2=%.6f T3=%.6f'
              % (th, A2, bw['minus']['Z'], bw['minus']['T1'], bw['minus']['T2'], bw['minus']['T3'],
                 bw['plus']['T1'], bw['plus']['T2'], bw['plus']['T3']))
        print('#   predictions (minus half, normalized Haar on g = 2 mod 3): E R^T1 = 3*T1 = %.6f ; E R^T2 = 9*T2 = %.6f ; closure A2+9*w3 = %.6f'
              % (3 * bw['minus']['T1'], 9 * bw['minus']['T2'], A2 + 9 * bw['minus']['T3']))
        print('#  m | minus: E R^Z    E R^T1     E R^T2     E R^T3   9w3*E Q_{m-2}  E R_m   E Q_m | plus: E R^T1  E R^T2  E R^T3  E Q_m')
        for j in range(3, N + 1):
            cm, cp = cntS['minus'], cntS['plus']
            am = acc['minus'][ti, j] / cm
            ap = acc['plus'][ti, j] / cp
            print(' %2d | %9.2e %9.6f %9.6f %9.6f %10.6f %9.5f %8.4f | %9.5f %8.5f %8.5f %8.3f'
                  % (j, am[0], am[1], am[2], am[3], 9 * bw['minus']['T3'] * accQ['minus'][ti, j - 2] / cm,
                     accR['minus'][ti, j] / cm, accQ['minus'][ti, j] / cm, ap[1], ap[2], ap[3], accQ['plus'][ti, j] / cp))
    sys.stdout.flush()


types._store = {}


def kappa27(d, u1, v1, u2, v2, w0):
    """DRAFT Lemma T3+ : on the class-1 coset z = 3*w0 (mod 9) (g = 4 mod 9 <-> w0 = 1, g = 7 mod 9 <-> w0 = 2),
    the difference quotient of Psi is constant mod 27 and equals this value."""
    return (d + 24 * (u1 - v1) - 18 * w0 * (u1 * u1 - v1 * v1) + 18 * (u2 - v2)) % 27


def t3(m=7, npairs=300, seed=3):
    rng = np.random.default_rng(seed)
    Mm = 3 ** m
    bad = 0
    tally = {}
    for trial in range(npairs):
        a = int(rng.integers(1, 13))
        u = [int(x) for x in rng.integers(1, 13, size=m - 1)]
        v = [int(x) for x in rng.integers(1, 13, size=m - 1)]
        if trial % 3 == 0:
            b = int(rng.integers(1, 30))
            if b == a:
                b += 1
        else:  # force sigma = 0 on the plus side: d = 3(u1 - v1) mod 9
            while True:
                d = 3 * (u[0] - v[0]) + 9 * int(rng.integers(-3, 9))
                if d != 0 and a + d >= 1 and abs(d) <= 60:
                    break
            b = a + d
        d = b - a
        for g0, w0 in [(4, 1), (7, 2)]:
            cnt = 0
            for g in range(g0, Mm, 9):
                gi = pow(g, -1, Mm)
                def Y(first, w):
                    S = first
                    s = pow(gi, S, Mm)
                    for i, ai in enumerate(w):
                        S += ai
                        s += 3 ** (i + 1) * pow(gi, S, Mm)
                    return s % Mm
                if Y(a, u) == Y(b, v):
                    cnt += 1
            if d % 3 or ((d // 3) - (u[0] - v[0])) % 3:
                typ = 'T1/T2'
                ok = cnt == 0
            else:
                kq = kappa27(d, u[0], v[0], u[1], v[1], w0)
                assert kq % 9 == 0
                typ = 'T3' if kq else 'T4'
                ok = (cnt in (0, 9)) if typ == 'T3' else True
            if not ok:
                bad += 1
            tally.setdefault(typ, []).append(cnt)
    print('# T3+ check (DRAFT lemma): level m=%d, class-1 cosets g = 4, 7 mod 9 (243 residues each), %d random pairs' % (m, npairs))
    for typ, vals in sorted(tally.items()):
        vals = np.array(vals)
        print('#   type %-5s: %4d (pair,coset) cases; colliding-g counts: %s' %
              (typ, len(vals), dict(zip(*np.unique(vals, return_counts=True)))))
    print('#   predictions: T1/T2 -> 0 ; T3 -> 0 or 9 ; T4 -> unconstrained.  violations: %d' % bad)


def w4(theta, amax=300):
    a = np.arange(1, amax + 1)
    p = (1 - theta) * theta ** (a - 1)
    q9 = np.array([p[(a % 9) == r].sum() for r in range(9)])
    q3 = np.array([p[(a % 3) == r].sum() for r in range(3)])
    D = a[None, :] - a[:, None]
    PP = p[:, None] * p[None, :]
    off = D != 0
    pd = np.array([PP[off & ((D % 27) == r)].sum() for r in range(27)])
    pu2 = np.array([sum(q3[r] * q3[s] for r in range(3) for s in range(3) if (r - s) % 3 == c) for c in range(3)])
    res = {}
    for w0 in (1, 2):
        W4 = W3 = 0.0
        for dm in range(27):
            for r in range(9):
                for s in range(9):
                    for c in range(3):
                        wt = pd[dm] * q9[r] * q9[s] * pu2[c]
                        k = kappa27(dm, r, s, c, 0, w0)
                        if k == 0:
                            W4 += wt
                        elif k % 9 == 0:
                            W3 += wt
        res[w0] = (W3, W4)
    return res


def t3report():
    t3()
    print('# DRAFT depth-3 closure on the class-1 cosets (plus side): need A2 + 27*w4 < 1 on each coset')
    print('# theta     A2      w4(g=4 mod 9)  A2+27w4   w4(g=7 mod 9)  A2+27w4   81*wT3 (const, coset 4 / 7)')
    for th in [0.5, 0.55, 0.6, 0.65, 0.7, 0.75, 0.8, 0.85, 0.9, 0.95]:
        A2 = 3 * (1 - th) / (1 + th)
        r = w4(th, 300 if th < 0.9 else 800)
        print('%6.3f %8.5f %12.6f %9.5f %12.6f %9.5f   %8.4f / %8.4f' % (th, A2, r[1][1], A2 + 27 * r[1][1], r[2][1], A2 + 27 * r[2][1],
                                                                81 * r[1][0], 81 * r[2][0]))


if __name__ == '__main__':
    mode = sys.argv[1] if len(sys.argv) > 1 else 'check'
    if mode == 't3':
        t3report()
    elif mode == 'types':
        types(int(sys.argv[2]), int(sys.argv[3]) if len(sys.argv) > 3 else 1)
    elif mode == 'thresh':
        thresh()
    elif mode == 'check':
        check()
    elif mode == 'exact':
        N = int(sys.argv[2])
        M = 3 ** N
        gs = [x for x in range(M) if x % 3]
        main('exact', N, gs)
    elif mode == 'mc':
        N = int(sys.argv[2])
        S = int(sys.argv[3])
        seed = int(sys.argv[4]) if len(sys.argv) > 4 else 0
        rng = np.random.default_rng(seed)
        M = 3 ** N
        gs = []
        while len(gs) < S:
            x = int(rng.integers(1, M))
            if x % 3:
                gs.append(x)
        main('mc', N, gs)
