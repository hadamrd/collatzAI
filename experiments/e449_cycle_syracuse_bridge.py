"""e449: the bridge between the cycle lens (D | c_v, e448) and the 3-adic Syracuse lens (Tao), I77.
For a word v of shape (L, k) (first step odd), c_v = sum 3^(k-1-i) 2^(j_i), D = 2^L - 3^k, d = sign(D).  D is a 3-adic unit,
so the would-be cycle element n = d c_v / D has the 3-adic residue m_v = c_v |D|^(-1) mod 3^k, which is the Syracuse
variable of the word (reversed) up to the unit 2^(-L).
Claim (PROVED, elementary): v gives an integer cycle iff m_v (as an integer in [0, 3^k)) equals the rational c_v/|D|.
  (If D | c_v then n = c_v/|D| is an integer < 3^k, so n = m_v.  Conversely m_v = c_v/|D| forces c_v/|D| to be an integer.)
Checks: (i) the claim over all words, L <= 22, against D | c_v directly (wrong variant: m_v computed with D^(-1) instead of
|D|^(-1) must fail for the d = -1 cycles); (ii) small-ball statistics: u_v = m_v/3^k.  #{v : u_v < t} against W t for
t = 1/W^a: equidistribution of the Syracuse residue at scales down to 1/W, and the real target r_v = c_v/(|D| 3^k).
Usage: python e449_cycle_syracuse_bridge.py LMAX
"""
import sys, math, itertools
import numpy as np
LMAX = int(sys.argv[1])
tot_words = viol = wrong_fail = 0; cyc = []
print(" L  k  side    W        log2W   log2(3^k)  small-ball #{u<t}/(W t) for t = W^-a, a = 0.5, 0.8, 1.0, 1.2      max r_v*W")
for L in range(2, LMAX + 1):
    for k in range(1, L + 1):
        D = 2 ** L - 3 ** k
        if D == 0 or abs(D) == 1 and L > 3: continue
        Dm = abs(D); M = 3 ** k; inv = pow(Dm % M, -1, M) if math.gcd(Dm, 3) == 1 else None
        if inv is None: continue
        W = math.comb(L - 1, k - 1)
        if W > 4e6: continue
        us = []; rs = []
        for rest in itertools.combinations(range(1, L), k - 1):
            c = 0
            for j in (0,) + rest: c = 3 * c + 2 ** j
            m = c * inv % M; tot_words += 1
            is_cyc = (c % Dm == 0); bridge = (m * Dm == c)
            if is_cyc != bridge: viol += 1
            if is_cyc:
                cyc.append((L, k, '+1' if D > 0 else '-1', c // Dm))
                if D < 0 and (c * pow(D % M, -1, M) % M) * Dm != c: wrong_fail += 1
            us.append(m / M); rs.append(c / Dm / M)
        if W >= 2000 and abs(L - k * math.log2(3)) < 1.6:
            u = np.array(us); r = np.array(rs)
            sb = []
            for a in (0.5, 0.8, 1.0, 1.2):
                t = W ** (-a); sb.append((u < t).sum() / (W * t))
            print(f"{L:2d} {k:2d}  {'+1' if D > 0 else '-1'}  {W:9d}  {math.log2(W):6.1f}  {k * math.log2(3):8.1f}    " + '  '.join(f'{x:6.3f}' for x in sb) + f"        {r.max() * W:.2e}", flush=True)
print(f"\nwords checked: {tot_words}; bridge violations: {viol}; cycle words found: {len(cyc)}")
print(" cycles (L, k, side, n):", sorted(set(cyc))[:20])
print(f" wrong variant (D^-1 instead of |D|^-1) fails on {wrong_fail} of {sum(1 for c in cyc if c[2] == '-1')} d=-1 cycle words (must be all)")
