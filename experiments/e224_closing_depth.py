"""Certified closing depths for Theorem A_r on the minus half (orders (9) items 2 and 4).

Signature of an r-block w on the depth-r coset B = {g = g0 mod 3^(r-1)} (log-free form of e222):
    sig_B(w) = (Y_w(g0) mod 3^r,  D_w mod 3^r),   D_w = (Y_w(g1) - Y_w(g0)) / 3^(r-1),  g1 = g0 (1 + 3^(r-1)).
This is equivalent to e222's (l_w(z0) mod 3^r, quotient mod 3^r), because log is an isometry on 1 + 3Z_3:
ratio_w = Y_w(g1)/Y_w(g0) = 1 + 3^(r-1) D_w / Y_w(g0), so equality of ratios mod 3^(2r-1) is equality of D/Y mod 3^r.
(The first coordinate fixes Y mod 3^r, so D/Y mod 3^r is equivalent to D mod 3^r.)

Exact recursion on letters (Y_{x u} = g^-x (1 + 3 Y_u)); precision p for a k-block is p = k:
    Y' = e_x (1 + 3y)              mod 3^p,   e_x = g0^-x
    D' = c_x (1 + 3y) + 3 e_x D    mod 3^p,   c_x = (g1^-x - g0^-x)/3^(r-1)
(the dropped term c_x 3^r D vanishes mod 3^p for p <= r).  For fixed first letter a, the map from u-state to w-class
is injective, so the same-first-letter part of sum_c m_c^2 is exactly sum_a p_a^2 sum_s law_u(s)^2.

f_r(B) = 3^r [ sum_c m_c^2 - sum_a p_a^2 sum_s law_u(s)^2 ].  Coset B closes iff A2 + f_r(B) < 1.
Rigorous truncation (letters <= A, exact weights p_a = (1-t) t^(a-1), not renormalized):
    E = 1 - (1 - t^A)^r  (mass of r-blocks with a letter > A);  MT = max truncated class mass
    f <= fT + 3^r E (2 MT + E)        (upper; certifies closing)
    f >= fT - 3^r E (2 MaT + E)       (lower; certifies non-closing), MaT = max_a p_a * max_s law_u(s).
Float64 rounding is far below the margins reported (sums of <= 1e7 nonnegative terms).
Usage: python e224_closing_depth.py RMAX A theta1 theta2 ...
"""
import sys
import numpy as np

def coset_f(r, g0, A, thetas):
    P = 3 ** r
    MODB = 3 ** (2 * r)
    g1 = g0 * (1 + 3 ** (r - 1))
    e = np.zeros(A + 1, dtype=np.int64); c = np.zeros(A + 1, dtype=np.int64)
    gi0 = pow(g0, -1, MODB); gi1 = pow(g1, -1, MODB)
    for x in range(1, A + 1):
        a0 = pow(gi0, x, MODB); a1 = pow(gi1, x, MODB)
        diff = (a1 - a0) % MODB
        assert diff % 3 ** (r - 1) == 0
        e[x] = a0 % P; c[x] = (diff // 3 ** (r - 1)) % P
    nt = len(thetas)
    pw = np.array([[(1 - t) * t ** (x - 1) for x in range(1, A + 1)] for t in thetas])  # nt x A
    # law over states at precision p: index = y + 3^p * D
    law = np.ones((nt, 1)); p = 0
    def step(law, p):
        q = 3 ** (p + 1); S = law.shape[1]
        idx = np.arange(S, dtype=np.int64); pp = 3 ** p if p > 0 else 1
        y = idx % pp; D = idx // pp
        base = 1 + 3 * y
        allidx = []
        for x in range(1, A + 1):
            Y2 = (e[x] * base) % q
            D2 = (c[x] * base + 3 * e[x] * D) % q
            allidx.append(Y2 + q * D2)
        allidx = np.concatenate(allidx)
        return allidx, q * q
    for k in range(1, r):          # build u-law: blocks of length r-1, precision r-1
        allidx, nS = step(law, p)
        new = np.zeros((nt, nS))
        for t in range(nt):
            w = (pw[t][:, None] * law[t][None, :]).ravel()
            new[t] = np.bincount(allidx, weights=w, minlength=nS)
        law = new; p += 1
    allidx, nS = step(law, p)       # first letter a: w-classes at precision r
    out = []
    for t in range(nt):
        w = (pw[t][:, None] * law[t][None, :]).ravel()
        m = np.bincount(allidx, weights=w, minlength=nS)
        same = float(np.sum(pw[t] ** 2) * np.sum(law[t] ** 2))
        fT = P * (float(np.dot(m, m)) - same)
        th = thetas[t]
        E = 1 - (1 - th ** A) ** r
        MT = float(m.max()); MaT = float(pw[t].max() * law[t].max())
        out.append((fT, fT + P * E * (2 * MT + E), max(0.0, fT - P * E * (2 * MaT + E))))
    return out

def main():
    RMAX = int(sys.argv[1]); A = int(sys.argv[2]); thetas = [float(x) for x in sys.argv[3:] if not x.startswith('--')]
    A2 = [3 * (1 - t) / (1 + t) for t in thetas]
    res = {}   # (r, g0 mod 3^(r-1)) -> list over thetas
    for r in range(2, RMAX + 1):
        reps = [2] if r == 2 else [g for g in range(3 ** (r - 1)) if g % 3 == 2]
        for g0 in reps:
            res[(r, g0)] = coset_f(r, g0, A, thetas)
        for ti, t in enumerate(thetas):
            vals = [res[(r, g0)][ti] for g0 in reps]
            mean = sum(v[0] for v in vals) / len(vals)
            cl = sum(1 for v in vals if A2[ti] + v[1] < 1) / len(vals)
            print(f"r={r} theta={t}: mean fT={mean:.6f} max fU={max(v[1] for v in vals):.6f}  certified-closing share={cl:.4f}", flush=True)
    # closing depth of each depth-RMAX coset vs s = v3(g0 + 1)
    import json
    dump = 'data/e224_dump_r%d_' % RMAX + '_'.join(str(t) for t in thetas) + '.json'  # always written
    json.dump({f"{r},{g0}": [v[0] for v in vals] for (r, g0), vals in res.items()}, open(dump, 'w'))
    M = 3 ** (RMAX - 1)
    leaves = [g for g in range(M) if g % 3 == 2]
    for ti, t in enumerate(thetas):
        table = {}
        for g in leaves:
            s = 0; x = g + 1
            while x % 3 == 0 and s < RMAX - 1: x //= 3; s += 1
            cd = None; status = 'open'
            for r in range(2, RMAX + 1):
                key = (r, 2 if r == 2 else g % 3 ** (r - 1))
                fT, fU, fL = res[key][ti]
                if A2[ti] + fU < 1: cd = r; break
            if cd is None:
                fT, fU, fL = res[(RMAX, g)][ti]
                status = 'certified-fail' if A2[ti] + fL >= 1 else 'undecided'
            table.setdefault(s, []).append(cd if cd else status)
        print(f"\ntheta={t} (1-A2={1-A2[ti]:.5f}): closing depth of depth-{RMAX} cosets by s = v3(g+1) (s={RMAX-1} means >= {RMAX-1})")
        for s in sorted(table):
            row = table[s]; hist = {}
            for v in row: hist[v] = hist.get(v, 0) + 1
            print(f"  s={s}: n={len(row)}  {dict(sorted(hist.items(), key=lambda kv: str(kv[0])))}")

main()
