"""e501: renewal (first-return) certificates at the norm-3 quadratic points g^2 + b g + 3, b = 1 mod 3.

Claim (VERIFIED, not a proof). For b = 1 mod 3 with x^2 + b x + 3 irreducible over Q (every such b except b = 4,
where it is (x+1)(x+3) and the relevant root is -1), let g_b be its root = 2 mod 3 in Z_3 (Hensel: x(x+b) mod 3,
simple root -b = 2). Since the polynomial is irreducible, Z[g_b] embeds in Z_3 through g_b, so two prefixes merge
exactly at g_b iff W(u) = W(v) in Z[x]/(x^2+bx+3). Same first-return machinery as e496 (b = 1 is E1):
  c_{L,E} = #ordered pairs of words with equal (L, E) and equal W;  f = 1 - 1/Z graded;
  S(theta) = A(theta) + sum_{L>=2} f_{L,E} X^L Y^E,  X = 3(1-theta)^2, Y = theta^2.
S > 1 on an interval implies Q_n(g_b) -> infinity there (renewal, e1_theory Prop 3.1 / BetRenew).
Also reports the mirror check c_{L,E} = c_{E+1,L-1} (Theorem 9.2 of e1_theory: holds at every norm-3 quadratic point)
and the largest and smallest archimedean size of the roots (complex for b in {1, -2}, real otherwise).

Arithmetic. W is stored by its coordinates in the basis (1, g) reduced mod two primes p1, p2 < 2^31 (a hash).
A false merge needs both residues of a nonzero difference to vanish; we also run the exact int64 path when it cannot
overflow and compare (for b = 1 this reproduces e496 exactly).  Wrong variant: base 2 instead of 3 in the recursion.
Usage: python e501_norm3_family.py LMAX EMAX b1,b2,... [wrong]
"""
import sys, time, math
from fractions import Fraction as Fr
import numpy as np

LMAX = int(sys.argv[1]); EMAX = int(sys.argv[2]); BS = [int(t) for t in sys.argv[3].split(",")]
WRONG = len(sys.argv) > 4
BASE = 2 if WRONG else 3
TMAX = LMAX + EMAX
P1, P2 = 2147483647, 2147483629


def counts(b, mode):
    """c_{L,E} at the root of x^2+bx+3. mode 'hash' (mod P1, P2) or 'exact' (int64, overflow-checked)."""
    if mode == "hash":
        mods = [P1, P2]
    else:
        mods = [None]
    pw = []
    for m in mods:
        px, py = [1], [0]
        for _ in range(TMAX + 1):
            x, y = px[-1], py[-1]
            nx, ny = -3 * y, x - b * y          # g (x + y g) = -3y + (x - b y) g
            if m: nx, ny = nx % m, ny % m
            elif max(abs(nx), abs(ny)) > 2**60: return None
            px.append(nx); py.append(ny)
        pw.append((np.array(px, np.int64), np.array(py, np.int64)))
    c = {(0, 0): 1}
    E = np.zeros(1, np.int64); C = np.ones(1, np.int64)
    Xs = [np.zeros(1, np.int64) for _ in mods]; Ys = [np.zeros(1, np.int64) for _ in mods]
    for L in range(1, LMAX + 1):
        T = (L - 1) + E
        pE, pC, pX, pY = [], [], [[] for _ in mods], [[] for _ in mods]
        for a in range(1, EMAX + 2):
            msk = E + (a - 1) <= EMAX
            if not msk.any(): continue
            pE.append(E[msk] + a - 1); pC.append(C[msk])
            for k, m in enumerate(mods):
                nx = pw[k][0][T[msk]] + BASE * Xs[k][msk]; ny = pw[k][1][T[msk]] + BASE * Ys[k][msk]
                if m: nx %= m; ny %= m
                elif max(np.abs(nx).max(), np.abs(ny).max()) > 2**60: return None
                pX[k].append(nx); pY[k].append(ny)
        E = np.concatenate(pE); C = np.concatenate(pC)
        Xs = [np.concatenate(v) for v in pX]; Ys = [np.concatenate(v) for v in pY]
        keys = [E] + Xs + Ys
        o = np.lexsort(tuple(reversed(keys)))
        E, C = E[o], C[o]; Xs = [v[o] for v in Xs]; Ys = [v[o] for v in Ys]
        new = np.ones(len(E), bool)
        diff = E[1:] != E[:-1]
        for v in Xs + Ys: diff |= v[1:] != v[:-1]
        new[1:] = diff
        idx = np.flatnonzero(new)
        C = np.add.reduceat(C, idx); E = E[idx]; Xs = [v[idx] for v in Xs]; Ys = [v[idx] for v in Ys]
        for e in range(EMAX + 1):
            sel = C[E == e]
            c[(L, e)] = int((sel.astype(object) ** 2).sum()) if len(sel) else 0
    return c


def first_returns(c):
    f = {}
    for L in range(1, LMAX + 1):
        for e in range(EMAX + 1):
            v = c.get((L, e), 0)
            for k in range(1, L):
                for e1 in range(e + 1):
                    v -= f[(k, e1)] * c.get((L - k, e - e1), 0)
            f[(L, e)] = v
    return f


def threshold(f):
    def S(th):
        Xv = 3 * (1 - th) ** 2; Yw = th ** 2; A = 3 * (1 - th) / (1 + th)
        return A + sum(v * Xv ** L * Yw ** e for (L, e), v in f.items() if L >= 2 and v)
    lo, hi = Fr(1, 2), Fr(99, 100)
    if S(Fr(1, 2) + Fr(1, 10**6)) <= 1: return None, S
    for _ in range(36):
        mid = (lo + hi) / 2
        if S(mid) > 1: lo = mid
        else: hi = mid
    return float(lo), S


t0 = time.time()
for b in BS:
    assert b % 3 == 1, "need b = 1 mod 3"
    disc = b * b - 12
    if disc >= 0 and math.isqrt(disc) ** 2 == disc:
        print(f"b={b}: reducible (disc {disc}); skipped"); continue
    c = counts(b, "hash")
    ce = counts(b, "exact")
    agree = "exact n/a (overflow)" if ce is None else ("exact == hash" if ce == c else "MISMATCH exact vs hash")
    assert ce is None or ce == c, "hash and exact counts disagree"
    if ce is not None: c = ce
    f = first_returns(c)
    neg = [k for k, v in f.items() if v < 0]
    assert not neg, f"negative f at {neg[:3]}"
    assert all(f[(1, e)] == 1 for e in range(EMAX + 1))
    mir = [(L, e) for (L, e) in c if 1 <= L and 0 <= e and e + 1 <= LMAX and L - 1 <= EMAX
           and c[(L, e)] != c.get((e + 1, L - 1), 0)]
    nfr = sum(v for (L, e), v in f.items() if L >= 2)
    lowL = min([L for (L, e), v in f.items() if L >= 2 and v], default=None)
    th, S = threshold(f)
    r = np.roots([1, b, 3]); sizes = sorted(abs(r))
    kind = "complex" if disc < 0 else "real"
    print(f"b={b:3d} ({kind}, |roots| {sizes[0]:.3f},{sizes[1]:.3f}) first-returns(L>=2)={nfr} shortest L={lowL} "
          f"mirror mismatches={len(mir)} [{agree}] threshold={th} t={time.time()-t0:.0f}s", flush=True)
    rows = [(L, [f[(L, e)] for e in range(EMAX + 1)]) for L in range(2, min(LMAX, 6) + 1)]
    for L, row in rows: print(f"   f_{L},E: {row}")


# ---- optional interval certificate (as in e496): set CERT=1 in the environment ----
import os
if os.environ.get("CERT"):
    def Sint(f, a, b):
        """lower bound of S on [a, b]: X, A decreasing in theta (use b), Y increasing (use a)"""
        Xv = 3 * (1 - b) ** 2; Yw = a ** 2; A = 3 * (1 - b) / (1 + b)
        return A + sum(v * Xv ** L * Yw ** e for (L, e), v in f.items() if L >= 2 and v)
    for b in BS:
        disc = b * b - 12
        if disc >= 0 and math.isqrt(disc) ** 2 == disc: continue
        c = counts(b, "exact") or counts(b, "hash"); f = first_returns(c)
        neg = [(k, v) for k, v in f.items() if v < 0]
        assert not neg, f"negative first returns break the monotone lower bound: {neg[:5]}"
        th, _ = threshold(f)
        if th is None: print(f"b={b}: no certificate"); continue
        tstar = Fr(int(th * 10**5) - 1, 10**5)
        a = Fr(1, 2); n = 0; ok = True; worst = None
        while a < tstar:
            step = Fr(1, 10**4)
            while True:
                bb = min(a + step, tstar); m = Sint(f, a, bb) - 1
                if m > 0: break
                step /= 2
                if step < Fr(1, 10**9): ok = False; break
            if not ok: break
            worst = m if worst is None or m < worst else worst
            a = bb; n += 1
        print(f"b={b}: interval certificate on [1/2, {float(tstar)}]: {'OK' if ok else 'FAILED at ' + str(float(a))}, "
              f"{n} intervals, min margin {float(worst) if worst is not None else None:.3e}", flush=True)
