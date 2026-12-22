"""e366: exact window chain for the closing statistic f_r near -1 (from the 2026-12-22 fresh-agent review of I37/I38).

Claim (PROVED by the reviewer's derivation, VERIFIED here): on the coset g = g0 mod 3^(r-1), g0 = -1 + 3^s u, r = s + j,
2 <= j <= s, a pair of words with different first letters is charged iff the parities agree on all r digits and
    sum_{i<r} 3^i eps_i D_i == 3^s v Gamma (mod 3^r),
D_i = S'_i - S_i (difference of running letter sums), Gamma = sum_{i<j} 3^i eps_i (B(S_i) - B(S'_i)) mod 3^j,
B(S) = S(S+1)/2, v = (2t + g0 3^(r-1))/3^s mod 3^j, t = g0 + 1.  So f_{s+j} is e235's -1 pair chain with one
twist at digit s; the state (eps, Gamma, carry, D) is small and the chain runs to s in the hundreds.
f_r = 3^r * weight of charged a != b pairs; letters <= L (exact weights), |D|, |carry| <= Dm (truncation only drops
paths, so the computed f is a lower bound).
Check: --check DUMP compares with the exact e348 values (all cosets of the dump in the window); wrong variant (must
fail): the twist v*Gamma dropped.
Usage: python e366_window_chain.py THETA --check data/e348_th0.5002_r9_A40.json [JMAX=3]   (j = 5 needs > 4 GB)
       python e366_window_chain.py THETA J S1,S2,...  [U]       (u-mean over all u mod 3^(j-1) unless U given)
"""
import sys, json, numpy as np
from scipy.signal import fftconvolve

def f_win(th, s, j, g0, L=40, Dm=60, renorm=False, twist=True):
    r = s + j; P3 = 3 ** j; M2 = 2 * P3
    p = np.array([(1 - th) * th ** (a - 1) for a in range(1, L + 1)])
    if renorm: p /= p.sum()
    t = g0 + 1; tau = 2 * t + g0 * 3 ** (r - 1)
    assert tau % 3 ** s == 0 and (tau // 3 ** s) % 3 != 0, "valuation"
    v = (tau // 3 ** s) % P3
    Cm = Dm; nC = 2 * Cm + 1; nD = 2 * Dm + 1
    Dv = np.arange(nD) - Dm; Cv = np.arange(nC) - Cm
    inv2 = pow(2, -1, P3)
    Bm = np.array([(x * (x + 1) * inv2) % P3 for x in range(M2)])
    # phase 1 state [Smod, Gam, c, D]
    st = np.zeros((M2, P3, nC, nD))
    for a in range(1, L + 1):
        for b in range(1, L + 1):
            if a == b or (a - b) % 2 or abs(b - a) > Dm: continue
            st[a % M2, 0, Cm, b - a + Dm] += p[a - 1] * p[b - 1]
    K = 2 * L
    def check(arr2d_c_D, sg):
        # arr over (c, D): pass digit, map c -> (c + sg*D)/3
        tot = Cv[:, None] + sg * Dv[None, :]
        ok = (tot % 3 == 0); ci = tot // 3 + Cm
        valid = ok & (ci >= 0) & (ci < nC)
        out = np.zeros_like(arr2d_c_D)
        Di = np.broadcast_to(np.arange(nD), tot.shape)
        np.add.at(out, (ci[valid], Di[valid]), arr2d_c_D[valid])
        return out
    for i in range(j):
        # digit i: update Gamma then check
        new = np.zeros_like(st)
        for Sm in range(M2):
            eps = 1 if Sm % 2 == 0 else -1
            Sp = (Sm + Dv) % M2   # S' mod M2 per D index
            dB = (Bm[Sm] - Bm[Sp]) % P3   # per D
            for G in range(P3):
                blk = st[Sm, G]
                if not blk.any(): continue
                c2 = check(blk, eps)
                G2 = (G + 3 ** i * eps * dB) % P3   # per D
                for Gn in np.unique(G2):
                    mask = (G2 == Gn)
                    new[Sm, Gn][:, mask] += c2[:, mask]
        st = new
        if i == j - 1: break
        nxt = np.zeros_like(st)
        for x in range(1, L + 1):
            ker = np.zeros(2 * K + 1)
            for d in range(-K, K + 1, 2):
                y = x + d
                if 1 <= y <= L: ker[d + K] = p[x - 1] * p[y - 1]
            conv = fftconvolve(st, ker[None, None, None, :], mode='full', axes=3)[..., K:K + nD]
            nxt += np.roll(conv, x, axis=0)
        st = np.maximum(nxt, 0)
    # collapse Smod -> eps (index 0: +1 even S, 1: -1)
    S2 = np.zeros((2, P3, nC, nD))
    for Sm in range(M2): S2[Sm % 2] += st[Sm]
    st = S2
    W = np.zeros((2, 2 * K + 1))
    for x in range(1, L + 1):
        for d in range(-K, K + 1, 2):
            y = x + d
            if 1 <= y <= L: W[x % 2, d + K] += p[x - 1] * p[y - 1]
    for i in range(j, r):
        nxt = np.zeros_like(st)
        for e in range(2):
            for par in range(2):
                conv = fftconvolve(st[e], W[par][None, None, :], mode='full', axes=2)[..., K:K + nD]
                nxt[e ^ par] += conv
        st = np.maximum(nxt, 0)
        if i == s and twist:   # subtract v*Gamma from the carry
            new = np.zeros_like(st)
            for G in range(P3):
                vg = (v * G) % P3
                if vg > P3 // 2: vg -= P3
                sh = -vg
                if sh >= 0: new[:, G, sh:, :] += st[:, G, :nC - sh, :]
                else: new[:, G, :nC + sh, :] += st[:, G, -sh:, :]
            st = new
        new = np.zeros_like(st)
        for e in range(2):
            sg = 1 if e == 0 else -1
            for G in range(P3):
                new[e, G] = check(st[e, G], sg)
        st = new
    return 3 ** r * st.sum()


if __name__ == "__main__":
    th = float(sys.argv[1])
    if sys.argv[2] == '--check':
        d = json.load(open(sys.argv[3])); worst = 0; worstW = float("inf"); n = 0; JMAX = int(sys.argv[4]) if len(sys.argv) > 4 else 3
        for key, val in d.items():
            r, g0 = map(int, key.split(','))
            x = g0 + 1; s = 0
            while x % 3 == 0: x //= 3; s += 1
            j = r - s
            if not (2 <= j <= min(s, JMAX)) or s >= r - 1: continue
            f = f_win(th, s, j, g0); fw = f_win(th, s, j, g0, twist=False); n += 1
            rel = abs(f - val[0]) / val[0]; worst = max(worst, rel); worstW = min(worstW, abs(fw - val[0]) / val[0])
            print(f"r={r} g0={g0} s={s} j={j}: window {f:.12e} dump fT {val[0]:.12e} rel {rel:.1e} | no-twist rel {abs(fw - val[0]) / val[0]:.1e}", flush=True)
        print(f"CHECK: {n} cosets, worst rel {worst:.1e} ({'OK' if worst < 1e-9 else 'FAIL'}); wrong variant (no twist) min rel {worstW:.1e} (must be large)")
    else:   # deep shells: python e366_window_chain.py THETA J S1,S2,... [U]
        j = int(sys.argv[2]); ss = [int(t) for t in sys.argv[3].split(',')]; us = [int(sys.argv[4])] if len(sys.argv) > 4 else [u for u in range(1, 3 ** (j - 1)) if u % 3]
        prev = None
        for s in ss:
            vals = [f_win(th, s, j, -1 + 3 ** s * u) for u in us]; m = float(np.mean(vals))
            print(f"theta={th} j={j} s={s}: u-mean f = {m:.6e}" + (f"  per-shell ratio^(1/ds) = {(m / prev[1]) ** (1 / (s - prev[0])):.6f}" if prev else ""), flush=True)
            prev = (s, m)
