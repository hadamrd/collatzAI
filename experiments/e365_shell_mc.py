"""e365: stress test of CONJ M (I38) at deep shells by Monte Carlo collision counting.

Claim tested (CONJ M, ideas I38): at fixed offset j = r - s and fixed u (3 not | u), the closing statistic
f_r(B) of the depth-r coset B = {g = g0 mod 3^(r-1)}, g0 = -1 + 3^s u, is nonincreasing in s -> s+2.
Kill test: some u with f_{s+2+j}(u) > f_{s+j}(u) beyond the error bar, or the per-shell ratio reaching 1.

Method. e348's coset_f builds the exact law of (Y mod 3^r, D mod 3^r) on 9^r states (r <= 9 on the GPU). Here:
  f_r = 3^r * Sum_{x != x'} P(x)P(x') P(T_x Z = T_x' Z')   (T_x injective, so the x = x' part is P^2 * Sum law^2)
      = 3^r * P( (Y,D) = (Y',D') mod 3^r  and  a1 != a1' )  for two independent samples,
where a1 is the outermost letter (the last step of the recursion). Sampling uses the same recursion as coset_f
(Y <- e_x (1+3Y), D <- c_x (1+3Y) + 3 e_x D mod 3^r, r steps, geometric letters, no truncation beyond x <= 255).
The estimate is 3^r * (#off-diagonal colliding pairs) / C(N,2), from B independent batches (mean, std error).
Control: --control compares with the exact fT of the e348 dumps (letters <= 40, tail < 1e-12) at r <= 9.
Wrong variant (must fail the control): key = Y only (D dropped); it must disagree with the dump by far.
Usage: python e365_shell_mc.py THETA --control
       python e365_shell_mc.py THETA SMIN SMAX JLIST N B      e.g. 0.5002 2 13 2,3,4 100000000 4
"""
import sys, json, time
import numpy as np
import cupy as cp

XMAX = 255


def tables(r, g0):
    P = 3 ** r; MODB = 3 ** (2 * r); g1 = g0 * (1 + 3 ** (r - 1))
    gi0 = pow(g0, -1, MODB); gi1 = pow(g1, -1, MODB)
    e = [0]; c = [0]
    for x in range(1, XMAX + 1):
        a0 = pow(gi0, x, MODB); a1 = pow(gi1, x, MODB); d = (a1 - a0) % MODB
        assert d % 3 ** (r - 1) == 0
        e.append(a0 % P); c.append((d // 3 ** (r - 1)) % P)
    return cp.asarray(e, dtype=cp.int64), cp.asarray(c, dtype=cp.int64)


def batch(r, e, c, th, N, dropD=False):
    P = 3 ** r
    Y = cp.zeros(N, dtype=cp.int64); D = cp.zeros(N, dtype=cp.int64)
    for _ in range(r):
        x = cp.minimum(cp.random.geometric(1 - th, size=N), XMAX).astype(cp.int64)
        base = 1 + 3 * Y; ex = e[x]
        D = (c[x] * base + 3 * ex * D) % P
        Y = (ex * base) % P
        del base, ex
    a1 = x
    key = Y if dropD else Y + P * D
    del Y, D
    k2 = key * 256 + a1                       # < 9^r * 256, fits int64 for r <= 15
    k2 = cp.sort(k2)
    key_s = k2 // 256

    def pairs(v):
        brk = cp.flatnonzero(v[1:] != v[:-1]) + 1
        b = cp.concatenate([cp.zeros(1, dtype=cp.int64), brk, cp.asarray([v.size], dtype=cp.int64)])
        n = cp.diff(b).astype(cp.float64)
        return float((n * (n - 1) / 2).sum())
    tot = pairs(key_s); same = pairs(k2)
    del k2, key_s, key
    return P * (tot - same) / (N * (N - 1) / 2), tot - same


def f_mc(r, g0, th, N, B, dropD=False):
    e, c = tables(r, g0)
    v = []; cnt = 0
    for _ in range(B):
        fv, k = batch(r, e, c, th, N, dropD); v.append(fv); cnt += k
    v = np.array(v)
    return v.mean(), v.std(ddof=1) / np.sqrt(B) if B > 1 else float('nan'), cnt


def main():
    th = float(sys.argv[1])
    if '--control' in sys.argv:
        d = json.load(open(f"data/e348_th{th}_r9_A40.json"))
        worst = 0.0; worstD = 0.0
        tests = [k for k in d if int(k.split(',')[0]) in (6, 7, 8, 9)]
        rng = np.random.default_rng(1); tests = list(rng.choice(tests, size=min(12, len(tests)), replace=False))
        for k in tests:
            r, g0 = map(int, k.split(',')); ex = d[k][0]
            m, se, cnt = f_mc(r, g0, th, 20_000_000, 16)
            mD, _, _ = f_mc(r, g0, th, 20_000_000, 1, dropD=True)
            z = (m - ex) / se
            worst = max(worst, abs(z)); worstD = max(worstD, abs(mD - ex) / ex)
            print(f"r={r} g0={g0}: exact {ex:.6e}  MC {m:.6e} +- {se:.1e} (z={z:+.2f}, {cnt:.0f} pairs)   "
                  f"wrong(D dropped) {mD:.4e} rel {abs(mD - ex) / ex:.2f}", flush=True)
        print(f"CONTROL: max |z| = {worst:.2f} ({'OK' if worst < 4 else 'FAIL'}); "
              f"wrong variant min rel. error must be large: max {worstD:.2f}")
        return
    SMIN, SMAX = int(sys.argv[2]), int(sys.argv[3]); JL = [int(t) for t in sys.argv[4].split(',')]
    N, B = int(float(sys.argv[5])), int(sys.argv[6])
    out = {}
    for j in JL:
        for s in range(SMIN, SMAX + 1):
            r = s + j
            if r > 15: continue
            mod = 3 ** (r - 1)
            for u in range(1, 3 ** (j - 1)):
                if u % 3 == 0: continue
                g0 = (-1 + 3 ** s * u) % mod
                t0 = time.time(); m, se, cnt = f_mc(r, g0, th, N, B)
                out[f"{s},{j},{u}"] = [m, se, cnt]
                print(f"s={s} j={j} u={u} r={r}: f = {m:.6e} +- {se:.1e}  ({cnt:.0f} pairs, {time.time() - t0:.1f}s)",
                      flush=True)
            json.dump(out, open(f"data/e365_th{th}_s{SMIN}-{SMAX}_j{sys.argv[4].replace(',', '')}.json", "w"))
    A2 = 3 * (1 - th) / (1 + th)
    print(f"\n1 - A2 = {1 - A2:.6e}.  M test: ratio f(s+2)/f(s) per (j,u), z of the increase")
    viol = 0
    for k, (m, se, _) in sorted(out.items(), key=lambda t: tuple(map(int, t[0].split(',')))):
        s, j, u = map(int, k.split(',')); k2 = f"{s + 2},{j},{u}"
        if k2 in out:
            m2, se2, _ = out[k2]; z = (m2 - m) / np.hypot(se, se2)
            viol += z > 3
            print(f"j={j} u={u} s={s}->{s + 2}: ratio {m2 / m:.4f}  z(increase) {z:+.1f}{'  VIOLATION' if z > 3 else ''}")
    print(f"M violations (z > 3): {viol}")
    for j in JL:
        print(f"j={j}: u-mean f by s: " + ", ".join(
            f"{s}:{np.mean([out[k][0] for k in out if k.startswith(f'{s},{j},')]):.4e}"
            for s in range(SMIN, SMAX + 1) if any(k.startswith(f'{s},{j},') for k in out)))


main()
