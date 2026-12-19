"""Track Delta: 3-adic roots of collision polynomials P_{w,w'}(g) = Y_w(g) - Y_{w'}(g) (orders, director).

Y_w(g) = sum_{j<k} 3^j h^{S_j}, h = g^{-1}, S_j = a_1+..+a_{j+1}.  Horner: Y_{(a,t)} = h^a (1 + 3 Y_t).
A common prefix u factors out: P_{uv,uv'} = 3^|u| h^{|u|-sum} P_{v,v'}, so the root set of any pair is the root set of a
PRIMITIVE pair (a_1 != a'_1).  Everything below uses primitive pairs, d = |a_1 - a'_1|.  Weight p(w) = prod (1-t) t^(a-1)
(letters <= L, not renormalized).  "Root mod 3^M" = residue h mod 3^M with P(h) = 0 mod 3^M (one per simple root).

Modes (run each through run_capped.ps1):
  t1     M k L     : per-pair root counts on each half, exhaustive over units mod 3^M (checks BetT1: one root per
                     same-parity pair on the minus half, none for odd d; plus half root = h = 1 when 3 does not divide d).
  roots  M k L     : all units h mod 3^M, all primitive pairs of length 1..k: root mass per residue, histogram by
                     v3(1-h), v3(1+h), weighted (theta = 1/2, 0.6) and unweighted, normalized by Haar share.
  dist   k L NR    : D_k(g,m) = sum_{primitive pairs} p p' [v3(P(g)) >= m], m = 1..19 (int64, mod 3^19), for
                     g in {2,5,11,14,7,4,10} and NR random units; decomposition by d; exclusion of truncations of exact
                     eventually-periodic coincidences (EP-exact pairs) at each integer g; max_pairs v3(P(g)).
  twovar           : lead's addition, phi_a(y) = g^-a (t y + 1): (i) exact overlaps at (g,t) = (2,3) of eventually periodic
                     words and the factors of numer(Y_u - Y_u') through (2,3); (ii) sympy factorization of finite pairs.
"""
import sys, time
import numpy as np
from fractions import Fraction

THETAS = (0.5, 0.6, 0.3)


def v3int(x):
    x = int(x)
    if x == 0:
        return 99
    v = 0
    while x % 3 == 0:
        x //= 3; v += 1
    return v


def word_data(L, k):
    """first letter, letter sum, for words of length k in a-major index order (index = sum (a_i-1) L^(k-i))."""
    first = np.repeat(np.arange(1, L + 1), L ** (k - 1)).astype(np.int64)
    S = np.arange(1, L + 1, dtype=np.int64)
    for _ in range(k - 1):
        S = (np.arange(1, L + 1)[:, None] + S[None, :]).ravel()
    return first, S


def weight_matrix(L, k, S):
    cols = [np.ones(len(S))] + [(1 - t) ** k * t ** (S - k).astype(float) for t in THETAS]
    return np.stack(cols, axis=1)          # columns: count, theta=.5, .6, .3


def Y_levels(h, L, kmax, mod):
    """h: int64 array (G,). Returns list Y[k-1] of shape (G, L^k), values mod `mod` (needs mod^2 < 2^63)."""
    G = len(h)
    hp = np.empty((G, L), dtype=np.int64)
    hp[:, 0] = h % mod
    for a in range(1, L):
        hp[:, a] = (hp[:, a - 1] * hp[:, 0]) % mod
    Y = hp.copy(); out = [Y]
    for _ in range(2, kmax + 1):
        base = (1 + 3 * Y) % mod
        Y = ((hp[:, :, None] * base[:, None, :]) % mod).reshape(G, -1)
        out.append(Y)
    return out


def prim_collision_rows(Y, first, Wts, mod):
    """Per row: sum over unordered primitive pairs with equal Y of the weight products (one column per weight)."""
    G, n = Y.shape
    K = Y * 8 + first[None, :]
    order = np.argsort(K, axis=1)
    Ks = np.take_along_axis(K, order, 1) + (np.arange(G, dtype=np.int64) * (mod * 8))[:, None]
    Kf = Ks.ravel()
    wf = Wts[order.ravel()]
    starts = np.flatnonzero(np.r_[True, Kf[1:] != Kf[:-1]])
    s = np.add.reduceat(wf, starts, axis=0)
    Ya = Kf[starts] >> 3
    st2 = np.flatnonzero(np.r_[True, Ya[1:] != Ya[:-1]])
    tot = np.add.reduceat(s, st2, axis=0); sq = np.add.reduceat(s * s, st2, axis=0)
    Wc = (tot * tot - sq) / 2
    keep = Wc[:, 0] > 0
    rows = (Ya[st2] // mod)[keep]
    out = np.zeros((G, Wts.shape[1]))
    np.add.at(out, rows, Wc[keep])
    return out


# ---------------------------------------------------------------- mode t1
def mode_t1(M, k, L):
    mod = 3 ** M
    h = np.array([x for x in range(mod) if x % 3], dtype=np.int64)
    minus = (h % 3 == 2)
    first, S = word_data(L, k)
    Y = Y_levels(h, L, k, mod)[k - 1]                 # (U, n)
    n = len(first)
    bad = 0; tested = 0; d3plus = {}
    I, J = np.nonzero(first[:, None] < first[None, :])
    for c0 in range(0, len(I), 400):
        i = I[c0:c0 + 400]; j = J[c0:c0 + 400]
        Z = (Y[:, i] == Y[:, j])                     # (U, chunk)
        nm = Z[minus].sum(0); npl = Z[~minus].sum(0)
        at1 = Z[h == 1].sum(0)
        for q in range(len(i)):
            a, b = first[i[q]], first[j[q]]; d = b - a
            tested += 1
            exp_minus = 1 if d % 2 == 0 and d % 3 else (0 if d % 2 else None)
            if exp_minus is not None and nm[q] != exp_minus:
                bad += 1
            if d % 3:
                if npl[q] != 1 or at1[q] != 1:
                    bad += 1
            else:
                d3plus[int(npl[q])] = d3plus.get(int(npl[q]), 0) + 1
    print(f"t1 M={M} k={k} L={L}: {tested} primitive pairs, T1 violations = {bad}")
    print(f"  pairs with 3|d: plus-half root-count distribution mod 3^{M}: {dict(sorted(d3plus.items()))}")


# ---------------------------------------------------------------- mode roots
def mode_roots(M, k, L, G=96):
    mod = 3 ** M
    U = np.array([x for x in range(mod) if x % 3], dtype=np.int64)
    data = [word_data(L, kk) for kk in range(1, k + 1)]
    Wts = [weight_matrix(L, kk, data[kk - 1][1]) for kk in range(1, k + 1)]
    mass = np.zeros((k, len(U), 4))
    t0 = time.time()
    for c0 in range(0, len(U), G):
        hs = U[c0:c0 + G]
        Ys = Y_levels(hs, L, k, mod)
        for kk in range(1, k + 1):
            mass[kk - 1, c0:c0 + G] = prim_collision_rows(Ys[kk - 1], data[kk - 1][0], Wts[kk - 1], mod)
    print(f"roots M={M} k<={k} L={L}: {len(U)} units, {time.time() - t0:.0f}s")
    vm = np.array([min(v3int(x - 1), M) for x in U]); vp = np.array([min(v3int(x + 1), M) for x in U])
    minus = U % 3 == 2
    for kk in range(1, k + 1):
        first, S = data[kk - 1]; W = Wts[kk - 1]
        F = first
        # totals over pair classes (for normalization and T1 count check)
        def pairsum(mask_fn):
            tot = np.zeros(4)
            for a in range(1, L + 1):
                for b in range(a + 1, L + 1):
                    if mask_fn(b - a):
                        tot += W[F == a].sum(0) * W[F == b].sum(0)
            return tot
        Weven = pairsum(lambda d: d % 2 == 0); Wall = pairsum(lambda d: True)
        mm = mass[kk - 1]
        print(f"\n k={kk}: primitive pairs {Wall[0]:.0f} (even d {Weven[0]:.0f}); "
              f"minus-half root count {mm[minus, 0].sum():.0f} [T1 predicts = even-d pairs];"
              f" plus-half {mm[~minus, 0].sum():.0f}, of which at h=1: {mm[U == 1, 0].sum():.0f}")
        for half, vv, msk, lab in (("minus", vp, minus, "v3(g+1)"), ("plus", vm, ~minus, "v3(g-1)")):
            tot = mm[msk].sum(0)
            print(f"  {half} half, share of root mass by {lab}=s, ratio to Haar share [cnt | t=.5 | t=.6]:")
            rows = []
            for s in range(1, M + 1):
                sel = msk & (vv == s)
                haar = sel.sum() / msk.sum()
                sh = mm[sel].sum(0) / np.where(tot > 0, tot, 1)
                rows.append(f"    s={s:2d}{'+' if s == M else ' '} haar={haar:.2e} "
                            + " ".join(f"{sh[c]:.3e}({sh[c] / haar:6.2f})" for c in (0, 1, 2)))
            print("\n".join(rows))
        # non-torsion, minus half: exclude the exact residue -1 (and +1 on the plus half)
        tor = (U == 1) | (U == mod - 1)
        print(f"  torsion residues h=+-1 carry: cnt {mm[tor, 0].sum():.0f}/{mm[:, 0].sum():.0f}, "
              f"w.5 {mm[tor, 1].sum() / mm[:, 1].sum():.3f}, w.6 {mm[tor, 2].sum() / mm[:, 2].sum():.3f} of all root mass")


# ---------------------------------------------------------------- mode dist
MOD19 = 3 ** 19


def ep_exact_pairs(g, L, k, plen=4, qlen=2):
    """Exact equalities Y_u(g) = Y_u'(g) (rationals) between eventually periodic infinite words u = p q^inf with
    different first letters; returns the set of length-k truncation index pairs (i<j)."""
    hF = Fraction(1, g)
    def fin(word):            # finite Y and its multiplier A = 3^r h^sum
        y = Fraction(0); A = Fraction(1)
        for a in reversed(word):
            y = hF ** a * (1 + 3 * y)
        for a in word:
            A *= 3 * hF ** a
        return y, A
    import itertools
    pre = [()]
    for r in range(1, plen + 1):
        pre += list(itertools.product(range(1, L + 1), repeat=r))
    per = []
    for r in range(1, qlen + 1):
        per += list(itertools.product(range(1, L + 1), repeat=r))
    perfix = {}
    for q in per:
        B, A = fin(q)
        perfix[q] = B / (1 - A)
    finpre = {p: fin(p) for p in pre}
    groups = {}
    for p in pre:
        yp, Ap = finpre[p]
        for q in per:
            word = p + q
            y = yp + Ap * perfix[q]       # phi_p(y*) = Y_p + 3^|p| h^sum(p) y*
            trunc = tuple((p + q * (k + 1))[:k])
            groups.setdefault(y, set()).add(trunc)
    out = set()
    for y, ws in groups.items():
        ws = list(ws)
        for x in range(len(ws)):
            for z in range(x + 1, len(ws)):
                u, w = ws[x], ws[z]
                if u[0] != w[0]:
                    iu = sum((a - 1) * L ** (k - 1 - t) for t, a in enumerate(u))
                    iw = sum((a - 1) * L ** (k - 1 - t) for t, a in enumerate(w))
                    out.add((min(iu, iw), max(iu, iw)))
    return out


def D_profile(Y, first, W, L, mmax=19):
    """Y: (n,) values mod 3^19 for one g. Returns D[m, col] total, Dd[m, d, col] by first-letter difference, maxv."""
    n = len(Y)
    D = np.zeros((mmax + 1, W.shape[1])); Dd = np.zeros((mmax + 1, L, W.shape[1])); maxv = 0
    li = first - 1
    for m in range(1, mmax + 1):
        Ym = Y % (3 ** m)
        _, inv = np.unique(Ym, return_inverse=True)
        ng = inv.max() + 1
        idx = inv * L + li
        S = np.stack([np.bincount(idx, weights=W[:, c], minlength=ng * L).reshape(ng, L)
                      for c in range(W.shape[1])], axis=2)    # (ng, L, ncol)
        anyp = False
        for a in range(L):
            for b in range(a + 1, L):
                x = (S[:, a, :] * S[:, b, :]).sum(0)
                Dd[m, b - a] += x; D[m] += x
                if x[0] > 0:
                    anyp = True
        if anyp:
            maxv = m
    return D, Dd, maxv


def mode_dist(k, L, NR, seed=228):
    first, S = word_data(L, k)
    W = weight_matrix(L, k, S)
    Wd = np.zeros((L, 4))
    for a in range(1, L + 1):
        for b in range(a + 1, L + 1):
            Wd[b - a] += W[first == a].sum(0) * W[first == b].sum(0)
    Weven = Wd[2::2].sum(0)
    rng = np.random.default_rng(seed)
    rnd = []
    while len(rnd) < NR:
        x = int(rng.integers(1, MOD19))
        if x % 3 and x not in (1, MOD19 - 1):
            rnd.append(x)
    special = [2, 5, 11, 14, 7, 4, 10]
    gs = special + rnd
    res = {}
    t0 = time.time()
    for g in gs:
        h = np.array([pow(g, -1, MOD19)], dtype=np.int64)
        Y = Y_levels(h, L, k, MOD19)[k - 1][0]
        res[g] = (D_profile(Y, first, W, L), Y)
    print(f"dist k={k} L={L}: {len(gs)} generators, {time.time() - t0:.0f}s; primitive weight W_all(t=.5,.6,.3) = "
          f"{Wd.sum(0)[1]:.4f} {Wd.sum(0)[2]:.4f} {Wd.sum(0)[3]:.4f}; even-d share {Weven[1] / Wd.sum(0)[1]:.3f}")
    ms = [2, 3, 4, 5, 6, 8, 10, 12]
    ms = [m for m in ms if m <= 19]
    for half, sel in (("minus", lambda g: g % 3 == 2), ("plus", lambda g: g % 3 == 1)):
        R = [g for g in rnd if sel(g)]
        for col, lab in ((1, "t=.5"), (2, "t=.6"), (3, "t=.3")):
            print(f"\n [{half} half, {lab}] ratio D_k(g,m)/Haar,  Haar = W_even 3^(1-m) on minus half (T1, exact);"
                  f" plus half: Haar = mean over {len(R)} random plus-half units")
            print("   g      " + " ".join(f"m={m:<6d}" for m in ms) + "  maxv(cnt)")
            if half == "minus":
                haar = np.array([Weven[col] * 3.0 ** (1 - m) for m in range(20)])
            else:
                haar = np.array([np.mean([res[g][0][0][m, col] for g in R]) for m in range(20)])
            rr = np.array([[res[g][0][0][m, col] / haar[m] for m in ms] for g in R])
            for g in [x for x in special if sel(x)]:
                D = res[g][0][0]
                pct = [(rr[:, i] < D[m, col] / haar[m]).mean() for i, m in enumerate(ms)]
                print(f"   {g:<6d} " + " ".join(f"{D[m, col] / haar[m]:<8.3f}" for m in ms) + f"  {res[g][0][2]}")
                print(f"   pctile " + " ".join(f"{p:<8.2f}" for p in pct))
            print(f"   rnd med " + " ".join(f"{x:<8.3f}" for x in np.median(rr, 0)))
            print(f"   rnd mean" + " ".join(f"{x:<8.3f}" for x in rr.mean(0)))
            print(f"   rnd max " + " ".join(f"{x:<8.3f}" for x in rr.max(0)) +
                  f"  maxv range {min(res[g][0][2] for g in R)}..{max(res[g][0][2] for g in R)}")
    # decomposition by d and EP-exact exclusion, for the special generators
    print("\n decomposition of D_k(g,m) by d = |a1-a1'| (share of t=.5 mass), and EP-exact exclusion:")
    for g in special:
        (D, Dd, mv), Y = res[g]
        ep = ep_exact_pairs(g, L, k)
        Dex = np.zeros_like(D)
        if ep:
            I = np.array([p[0] for p in ep]); J = np.array([p[1] for p in ep])
            vv = np.array([v3int(int(Y[i]) - int(Y[j])) for i, j in zip(I, J)])
            pw = W[I] * W[J]
            for m in range(1, 20):
                Dex[m] = pw[vv >= m].sum(0)
        line = []
        for m in (3, 5, 8, 12):
            sh = Dd[m, :, 1] / max(D[m, 1], 1e-300)
            line.append(f"m={m}: d2 {sh[2]:.2f} d4 {sh[4]:.2f} d1 {sh[1]:.2f} d3 {sh[3]:.2f}; EP share "
                        f"t.5 {Dex[m, 1] / max(D[m, 1], 1e-300):.3f} t.6 {Dex[m, 2] / max(D[m, 2], 1e-300):.3f}"
                        f" t.3 {Dex[m, 3] / max(D[m, 3], 1e-300):.3f}")
        print(f"  g={g}: {len(ep)} EP-exact truncation pairs; D(g,19) cnt={D[19, 0]:.0f}")
        for x in line:
            print("     " + x)
        if g % 3 == 2:     # the clean level: m = k (exact level-k collision mass of the letter-truncated measure)
            R = [x for x in rnd if x % 3 == 2]
            for col, lab in ((1, "t=.5"), (2, "t=.6"), (3, "t=.3")):
                hk = Weven[col] * 3.0 ** (1 - k)
                rr = np.array([res[x][0][0][k, col] / hk for x in R])
                r0 = D[k, col] / hk; r1 = (D[k, col] - Dex[k, col]) / hk
                print(f"     SUMMARY m=k={k} {lab}: ratio {r0:.3f} (pctile {(rr < r0).mean():.2f}), EP share "
                      f"{Dex[k, col] / D[k, col]:.3f}, excl.EP {r1:.3f} (pctile {(rr < r1).mean():.2f}); "
                      f"rnd median {np.median(rr):.3f}, p90 {np.quantile(rr, .9):.3f}, max {rr.max():.3f}")
        # ratio after exclusion, minus half only
        if g % 3 == 2:
            for col, lab in ((1, "t=.5"), (2, "t=.6"), (3, "t=.3")):
                haar = [Weven[col] * 3.0 ** (1 - m) for m in range(20)]
                print(f"     {lab} ratio excl. EP: " + " ".join(f"m={m}:{(D[m, col] - Dex[m, col]) / haar[m]:.3f}"
                                                         for m in (3, 5, 8, 12)))


# ---------------------------------------------------------------- mode twovar (lead's addition: "3" -> variable t)
def mode_twovar(L_ep=4, plen=3, qlen=2, L_fin=3, kmax=4):
    """phi_a(y) = g^-a (t y + 1);  Y_w(g,t) = sum_j t^j g^-S_j;  Collatz point (g,t) = (2,3).
    (i) exact overlaps at (2,3) between eventually periodic infinite words p q^inf (different first letters):
        factor numer(Y_u - Y_u') over Q and list the factors through (2,3).
    (ii) finite primitive pairs, length <= kmax, letters <= L_fin: factor g^N P(g,t) over Q."""
    import itertools
    import sympy as sp
    g, t = sp.symbols('g t')
    G0, T0 = Fraction(2), Fraction(3)
    def fin_sym(word):
        y = sp.Integer(0)
        for a in reversed(word):
            y = g ** (-a) * (t * y + 1)
        A = sp.Integer(1)
        for a in word:
            A *= t * g ** (-a)
        return y, A
    def fin_num(word):
        y = Fraction(0); A = Fraction(1)
        for a in reversed(word):
            y = (T0 * y + 1) / G0 ** a
        for a in word:
            A *= T0 / G0 ** a
        return y, A
    pre = [()] + [p for r in range(1, plen + 1) for p in itertools.product(range(1, L_ep + 1), repeat=r)]
    per = [q for r in range(1, qlen + 1) for q in itertools.product(range(1, L_ep + 1), repeat=r)]
    words = {}
    for p in pre:
        for q in per:
            key = tuple((p + q * 12)[:12])
            if key not in words or len(p) + len(q) < len(words[key][0]) + len(words[key][1]):
                words[key] = (p, q)
    groups = {}
    for key, (p, q) in words.items():
        yp, Ap = fin_num(p); B, A = fin_num(q)
        groups.setdefault(yp + Ap * B / (1 - A), []).append(key)
    pairs = [(u, w) for ws in groups.values() for i, u in enumerate(ws) for w in ws[i + 1:] if u[0] != w[0]]
    print(f"twovar (i): {len(words)} EP words (prefix<={plen}, period<={qlen}, letters<={L_ep}); "
          f"{len(pairs)} exact overlap pairs at (2,3) with different first letters")
    fac_count = {}
    examples = {}
    def symY(key):
        p, q = words[key]
        yp, Ap = fin_sym(p); B, A = fin_sym(q)
        return yp + Ap * B / (1 - A)
    for u, w in pairs:
        num = sp.numer(sp.together(symY(u) - symY(w)))
        _, fl = sp.factor_list(sp.expand(num))
        through = []
        for f, e in fl:
            if f.subs({g: 2, t: 3}) == 0:
                through.append(sp.factor(f))
        for f in set(through):
            s = str(f); fac_count[s] = fac_count.get(s, 0) + 1
            examples.setdefault(s, (words[u], words[w]))
        if not through:
            fac_count['(none)'] = fac_count.get('(none)', 0) + 1
    for s, c in sorted(fac_count.items(), key=lambda x: -x[1]):
        print(f"   factor through (2,3): {s:30s} in {c} pairs; e.g. (prefix,period) {examples.get(s)}")
    # intersection check of the found curves at (2,3): gradients
    for s in fac_count:
        if s.startswith('('):
            continue
        f = sp.sympify(s)
        gr = (sp.diff(f, g).subs({g: 2, t: 3}), sp.diff(f, t).subs({g: 2, t: 3}))
        print(f"   curve {s}: gradient at (2,3) = {gr}")
    # (ii) finite pairs
    from collections import Counter
    cnt = Counter(); through = Counter(); npairs = 0; t0 = time.time()
    for k in range(1, kmax + 1):
        W = list(itertools.product(range(1, L_fin + 1), repeat=k))
        for u in W:
            for w in W:
                if u[0] >= w[0]:
                    continue
                npairs += 1
                Su = np.cumsum(u); Sw = np.cumsum(w); N = int(max(Su[-1], Sw[-1]))
                P = sum(t ** j * (g ** (N - int(Su[j])) - g ** (N - int(Sw[j]))) for j in range(k))
                _, fl = sp.factor_list(sp.expand(P))
                for f, e in fl:
                    fs = str(f)
                    cnt[fs] += 1
                    if f.subs({g: 2, t: 3}) == 0:
                        through[fs] += 1
    print(f"twovar (ii): {npairs} finite primitive pairs (k<={kmax}, letters<={L_fin}), {time.time() - t0:.0f}s")
    print(f"   distinct irreducible factors: {len(cnt)}; most frequent: {cnt.most_common(8)}")
    print(f"   factors vanishing at (2,3): {dict(through) if through else 'none'}")
    deg = Counter()
    for fs in cnt:
        f = sp.Poly(sp.sympify(fs), g, t)
        deg[f.total_degree()] += 1
    print(f"   total-degree distribution of distinct factors: {dict(sorted(deg.items()))}")
    # nearest real zero to g = 2 on the line t = 3, per distinct factor with t-dependence
    near = []
    for fs in cnt:
        f = sp.sympify(fs)
        pg = sp.Poly(f.subs(t, 3), g)
        if pg.degree() < 1:
            continue
        rts = [complex(r) for r in pg.nroots()]
        dmin = min(abs(r.real - 2) for r in rts if abs(r.imag) < 1e-9) if any(abs(r.imag) < 1e-9 for r in rts) else 9
        near.append((dmin, fs, cnt[fs]))
    near.sort()
    print("   factors with a real zero closest to g=2 on t=3: " + "; ".join(f"{fs} (|g-2|={d:.3g}, x{c})" for d, fs, c in near[:6]))


def mode_tvgrid(L_ep=4, plen=3, qlen=2):
    """Count exact overlaps (different first letters, EP words) at integer points (g0,t0) other than (2,3)."""
    import itertools
    pre = [()] + [p for r in range(1, plen + 1) for p in itertools.product(range(1, L_ep + 1), repeat=r)]
    per = [q for r in range(1, qlen + 1) for q in itertools.product(range(1, L_ep + 1), repeat=r)]
    for G0, T0 in [(2, 3), (4, 3), (5, 3), (7, 3), (-2, 3), (2, 5), (3, 5), (4, 5), (6, 5), (3, 2), (2, 1), (3, 4), (5, 4)]:
        G0f, T0f = Fraction(G0), Fraction(T0)
        def fin(word):
            y = Fraction(0); A = Fraction(1)
            for a in reversed(word):
                y = (T0f * y + 1) / G0f ** a
            for a in word:
                A *= T0f / G0f ** a
            return y, A
        words = {}
        for p in pre:
            for q in per:
                words.setdefault(tuple((p + q * 12)[:12]), (p, q))
        groups = {}; skip = 0
        for key, (p, q) in words.items():
            yp, Ap = fin(p); B, A = fin(q)
            if A == 1:
                skip += 1; continue
            groups.setdefault(yp + Ap * B / (1 - A), []).append(key)
        n = sum(1 for ws in groups.values() for i, u in enumerate(ws) for w in ws[i + 1:] if u[0] != w[0])
        print(f"  (g,t)=({G0},{T0}): exact EP overlaps with different first letters = {n}  (skipped {skip} words, fixed point undefined)")


if __name__ == "__main__":
    mode = sys.argv[1]
    a = [int(x) for x in sys.argv[2:]]
    {"t1": mode_t1, "roots": mode_roots, "dist": mode_dist, "twovar": mode_twovar, "tvgrid": mode_tvgrid}[mode](*a)
