"""e466: the fixed-total (microcanonical) Syracuse atom at a small residue R, at large depth n, by integer enumeration
(counting_rung.md section "MF(mu)", ideas I89).
Fact (Lemma 20 + positivity): words w of shape (n, s) (n letters, total s) with Syrac_n(w) = R mod 3^n are in bijection
with odd y, Syr^n(y) = R with s halvings in total, and every such y satisfies y <= 2^s R / 3^n. So the shape count
#(n,s,R) is exact whenever 2^s R/3^n <= Y, by enumerating all odd y <= Y.
Normalized microcanonical atom: A(n,s,R) = #(n,s,R) * 2*3^(n-1) / C(s-1, n-1)   (fair share over the 2*3^(n-1) units).
El Jaouhari Thm B (LEAN, replayed): A >= c_delta for |s - 2n| <= delta sqrt n. Open: mu = s/n in (mu_c, 2), mu_c = 1.6418.
Check: A along rays s = mu n for mu in {1.75, 1.85, 2.0}, n as large as Y allows. Wrong variant: mu = 1.6 < mu_c must
collapse (fair share < 1 word per residue: A is mostly 0 or huge).
Usage: python e466_microcanonical_floor_small_R.py R1,R2,... log2Y   (all R recorded in one pass)
"""
import sys, math
import numpy as np
RS = [int(t) for t in sys.argv[1].split(",")]; LY = int(sys.argv[2]); Y = 2 ** LY
hists = {R: {} for R in RS}
CH = 1 << 22
for lo in range(1, Y + 1, 2 * CH):
    y = np.arange(lo, min(lo + 2 * CH, Y + 1), 2, dtype=np.int64)
    cur = y.copy(); n = np.zeros_like(y); s = np.zeros_like(y); alive = np.ones(y.size, bool)
    for _ in range(3000):
        if not alive.any(): break
        c = cur[alive]; v = 3 * c + 1
        tz = np.zeros_like(v)
        w = v.copy()
        while True:
            m = (w & 1) == 0
            if not m.any(): break
            w[m] >>= 1; tz[m] += 1
        idx = np.nonzero(alive)[0]
        cur[idx] = w; n[idx] += 1; s[idx] += tz
        for R in RS:
            hitR = idx[w == R]; h = hists[R]
            for a, b in zip(n[hitR], s[hitR]): h[(int(a), int(b))] = h.get((int(a), int(b)), 0) + 1
        alive[idx[w == 1]] = False
import json
json.dump({str(R): {f"{a},{b}": c for (a, b), c in hists[R].items()} for R in RS}, open(f"data/e466_hist_Y{LY}.json", "w"))
def A(nn, ss, R):
    if 2 ** ss * R > Y * 3 ** nn: return None
    return hists[R].get((nn, ss), 0) * 2 * 3 ** (nn - 1) / math.comb(ss - 1, nn - 1)
for R, mu in [(R, mu) for R in RS for mu in (1.6, 1.68, 1.72, 1.75, 1.85, 2.0)]:
    row = []
    for nn in range(10, 400, 5):
        ss = round(mu * nn); a = A(nn, ss, R)
        if a is None: break
        fair = math.comb(ss - 1, nn - 1) / (2 * 3 ** (nn - 1))
        row.append(f"n={nn}:{a:.2f}(fair {fair:.3g})")
    print(f"R={R} mu={mu}: " + "  ".join(row[-10:]))
