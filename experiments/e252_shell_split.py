"""Lemma D frontier (bulk shell): split the charged weight f_r(B) by v(Delta'') (second z-derivative of the pair difference).

Mechanism under test (INFERENCE, ideas I27):
  going from depth r-1 to depth r, the new coset digit d shifts z0 by 3^(r-2) d (unit), which moves the derivative
  digit r-1 of Delta' by d * Delta''/3 (mod 3).  If v(Delta''(z0)) = 1 (the minimum: W_D forces v >= 1) the coset
  average randomizes that digit (factor 1/3).  If v(Delta'') >= 2 ("bad"), only the letters can kill the pair.
Here Y_w = sum_i 3^i g^(-A_i) and Y''_w := sum_i 3^i A_i^2 g^(-A_i) (d^2/dz^2 with g = -e^z).
Mod 9 only i = 0, 1 matter:  Y''_w = a^2 g^-a + 3 (a+u1)^2 g^-(a+u1)  (mod 9).
f_bad(B) = 3^r [ sum over classes (sig, Y'' mod 9) of mass^2  -  same-first-letter part ],  f_good = f - f_bad.
Truncated letters <= A (fT only; no rigorous tail here: this is a diagnostic).
Reproduces e224 fT (check printed for r <= 4 against the e224 dump at theta = 0.5).
Usage: python e252_shell_split.py RMAX A theta
"""
import sys, json
import numpy as np


def coset_split(r, g0, A, th):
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
    pw = np.array([(1 - th) * th ** (x - 1) for x in range(1, A + 1)])
    # u-law over states (y, D) at precision p, with label = first letter of u mod 6 (6 labels)
    law = np.ones(1); p = 0; lab = np.zeros(1, dtype=np.int64)  # state index = base_index*6 + label
    nlab = 1
    for k in range(1, r):
        q = 3 ** (p + 1); S = law.shape[0] // nlab
        idx = np.arange(S, dtype=np.int64); pp = 3 ** p if p > 0 else 1
        y = idx % pp; D = idx // pp; base = 1 + 3 * y
        # collapse old labels (only the newest first letter matters)
        lawS = law.reshape(S, nlab).sum(axis=1)
        newS = q * q
        new = np.zeros(newS * 6)
        for x in range(1, A + 1):
            Y2 = (e[x] * base) % q
            D2 = (c[x] * base + 3 * e[x] * D) % q
            tgt = (Y2 + q * D2) * 6 + (x % 6)
            new += np.bincount(tgt, weights=pw[x - 1] * lawS, minlength=newS * 6)
        law = new; p += 1; nlab = 6
    # final step: first letter a
    q = 3 ** (p + 1); S = law.shape[0] // nlab
    idx = np.arange(S * nlab, dtype=np.int64)
    sidx = idx // nlab; labv = idx % nlab
    pp = 3 ** p if p > 0 else 1
    y = sidx % pp; D = sidx // pp; base = 1 + 3 * y
    nS = q * q
    m = np.zeros(nS); mb = np.zeros(nS * 9)
    g9 = g0 % 9; gi9 = pow(g9, -1, 9)
    for a in range(1, A + 1):
        Y2 = (e[a] * base) % q
        D2 = (c[a] * base + 3 * e[a] * D) % q
        cls = Y2 + q * D2
        wgt = pw[a - 1] * law
        m += np.bincount(cls, weights=wgt, minlength=nS)
        if r >= 2:
            A1 = a + labv  # (a + u1) mod 6 suffices for the 3*(.) term mod 9
            t0 = (a * a * pow(gi9, a, 9)) % 9
            t1 = (3 * ((A1 * A1) % 3) * np.where(A1 % 2 == 0, 1, 2)) % 9   # g^-A1 = (-1)^A1 mod 3
            Ypp = (t0 + t1) % 9
            mb += np.bincount(cls * 9 + Ypp, weights=wgt, minlength=nS * 9)
    lawS = law.reshape(S, nlab).sum(axis=1)
    same = float(np.sum(pw ** 2) * np.sum(lawS ** 2))
    same_b = float(np.sum(pw ** 2) * np.sum(law ** 2))   # (a, u-state, label) -> class is injective
    f = P * (float(np.dot(m, m)) - same)
    fb = P * (float(np.dot(mb, mb)) - same_b)
    return f, fb


def v3(n):
    k = 0
    while n % 3 == 0:
        n //= 3; k += 1
    return k


def main():
    RMAX = int(sys.argv[1]); A = int(sys.argv[2]); th = float(sys.argv[3])
    ref = None
    try:
        ref = json.load(open('data/e224_dump_r7_0.5_0.6.json'))
    except Exception:
        pass
    for r in range(3, RMAX + 1):
        reps = [g for g in range(3 ** (r - 1)) if g % 3 == 2]
        rows = {}
        bad_ref = 0
        for g0 in reps:
            f, fb = coset_split(r, g0, A, th)
            s = min(v3(g0 + 1), r - 1)
            rows.setdefault(s, []).append((f, fb, g0))
            if ref is not None and th == 0.5 and A >= 20 and r <= 5:
                fr = ref.get(f"{r},{g0}")
                if fr is not None and abs(fr[0] - f) > 1e-3 * max(fr[0], 1e-9) + 1e-9:
                    bad_ref += 1
        for s in sorted(rows):
            L = rows[s]
            mf = sum(x[0] for x in L) / len(L); mb = sum(x[1] for x in L) / len(L)
            mx = max(L)
            print(f"r={r} s={s} n={len(L)}: mean f={mf:.4e} mean f_bad={mb:.4e} (bad share {mb / mf if mf else 0:.3f})"
                  f"  max f={mx[0]:.4e} at g0={mx[2]} (its bad share {mx[1] / mx[0] if mx[0] else 0:.3f})", flush=True)
        if ref is not None and th == 0.5 and A >= 20 and r <= 5:
            print(f"  e224 cross-check r={r}: mismatches = {bad_ref}", flush=True)


main()
