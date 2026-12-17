"""Experiment 7: (a) does the size condition n0 >= M kill most orderings?  (b) anatomy of the resonances.

(a) n0 = c_v / D.  With delta = L - k log2 3 > 0 and W_i = A_i - i log2 3:
        log2 n0 = log2( sum_i 2^{W_i} ) - log2 3 - log2(2^delta - 1)            (exact identity)
    so n0 is governed by the walk W (a bridge-like walk, step mean ~ 0 when k/L ~ 1/log2 3).
    We compute the distribution of log2 n0 exactly for small L and by Monte Carlo for large L, and
    the fraction with n0 >= 2^M, both for all v and for v whose n0 is the cycle MINIMUM (rotation check).
(b) For each t = 2^a 3^i mod D (a in [-L, L), i in [-k, k)) compute |S(t)|/sqrt(C).  Report where the
    big values sit, and for the largest ones the empirical distribution of the phases t c_v / D mod 1.
"""
import sys, os, math, itertools, json
import numpy as np

sys.stdout.reconfigure(encoding='utf-8')
HERE = os.path.dirname(os.path.abspath(__file__))
LOG23 = math.log2(3)


def kmax(L):
    k = int(L / LOG23)
    while 3 ** k >= 2 ** L:
        k -= 1
    return k


def log2_n0_from_A(A, L, k):
    W = A - np.arange(k) * LOG23
    m = W.max()
    lx = m + np.log2(np.exp2(W - m).sum())
    delta = L - k * LOG23
    return lx - LOG23 - math.log2(2 ** delta - 1)


def rotations_min_ok(A, L, k):
    """is the element at odd position 0 the minimum of the (rational) cycle?  Elements at odd positions:
    log2 n_j - log2 n_0 computed exactly via log-sum of rotated walks."""
    base = log2_n0_from_A(A, L, k)
    for j in range(1, k):
        Ar = np.concatenate([A[j:] - A[j], A[:j] + L - A[j]])
        if log2_n0_from_A(Ar, L, k) < base - 1e-12:
            return False
    return True


def part_a():
    print("== (a) size window ==")
    rows = []
    # exact small L, check identity against integers
    for L in (12, 16, 20):
        k = kmax(L)
        D = 2 ** L - 3 ** k
        vals, mins = [], []
        for rest in itertools.combinations(range(1, L), k - 1):
            A = np.array((0,) + rest)
            c = sum(3 ** (k - 1 - i) * 2 ** int(a) for i, a in enumerate(A))
            l = log2_n0_from_A(A, L, k)
            assert abs(l - math.log2(c / D)) < 1e-9
            vals.append(l)
        vals = np.array(vals)
        print(f"L={L} k={k} delta={L - k * LOG23:.4f}: log2 n0 quantiles 50/90/99/max = "
              f"{np.percentile(vals, 50):.2f} {np.percentile(vals, 90):.2f} {np.percentile(vals, 99):.2f} {vals.max():.2f}")
    # Monte Carlo large L, both k = kmax(L) (generic delta) and convergent shapes
    rng = np.random.default_rng(1)
    shapes = [(L, kmax(L)) for L in (1000, 10_000, 100_000, 1_000_000)]
    shapes += [(485, 306), (1539, 971), (24727, 15601), (31867, 20106), (190537, 120215)]  # convergents of log2 3
    for L, k in shapes:
        if 3 ** min(k, 0) and k * LOG23 >= L:
            continue
        delta = L - k * LOG23
        nS = 2000 if L <= 100_000 else 300
        ls, lmin = [], []
        for _ in range(nS):
            A = np.sort(np.concatenate([[0], rng.choice(np.arange(1, L), k - 1, replace=False)]))
            ls.append(log2_n0_from_A(A, L, k))
            # minimum element: rotate so the start is the walk's argmin-of-n (cheap: use the max of W after
            # re-centering).  log2 n_j - log2 n_0 ~ -(W_j) to first order; take the j minimising exact log2 n_j.
        ls = np.array(ls)
        row = dict(L=L, k=k, delta=delta, q50=float(np.median(ls)), q99=float(np.percentile(ls, 99)),
                   frac_ge_68=float((ls >= 68).mean()), sqrtk=math.sqrt(k))
        rows.append(row)
        print(f"L={L:>8} k={k:>7} delta={delta:.2e}  log2 n0: median {row['q50']:.1f}  q99 {row['q99']:.1f}  "
              f"P(n0>=2^68)={row['frac_ge_68']:.3f}   sqrt(k)={row['sqrtk']:.0f}", flush=True)
    # minimum-element version (exact rotations, moderate L)
    print("-- if n0 is the cycle MINIMUM (all rotations >= n0) --")
    for L, k in [(1000, kmax(1000)), (485, 306), (1539, 971), (4000, kmax(4000))]:
        delta = L - k * LOG23
        cap = math.log2(k) - LOG23 - math.log2(2 ** delta - 1)
        got = []
        for _ in range(300):
            A = np.sort(np.concatenate([[0], rng.choice(np.arange(1, L), k - 1, replace=False)]))
            W = A - np.arange(k) * LOG23
            j = int(np.argmax(W - 0))      # first-order: n_j ~ n_0 2^{-W_j}, min element at argmax W
            Ar = np.concatenate([A[j:] - A[j], A[:j] + L - A[j]])
            got.append(log2_n0_from_A(Ar, L, k))
        got = np.array(got)
        print(f"L={L:>5} k={k:>4} delta={delta:.3e}: log2 n_min median {np.median(got):.2f} max {got.max():.2f};"
              f" cap log2(k/(3(2^delta-1))) = {cap:.2f}")
        rows.append(dict(L=L, k=k, delta=delta, min_median=float(np.median(got)), min_max=float(got.max()), cap=cap))
    return rows


def residues(L, k, D):
    p3 = [pow(3, k - 1 - i, D) for i in range(k)]
    p2 = [pow(2, a, D) for a in range(L)]
    out = np.empty(math.comb(L - 1, k - 1), dtype=np.int64)
    for idx, rest in enumerate(itertools.combinations(range(1, L), k - 1)):
        c = p3[0]
        for i, a in enumerate(rest, 1):
            c += p3[i] * p2[a]
        out[idx] = c % D
    return out


def part_b(L):
    k = kmax(L)
    D = 2 ** L - 3 ** k
    r = residues(L, k, D)
    C = len(r)
    h = np.bincount(r, minlength=D).astype(np.float64)
    Sc = np.conj(np.fft.fft(h))        # Sc[t] = sum_v e(t c_v / D)
    inv2, inv3 = pow(2, -1, D), pow(3, -1, D)
    grid = np.zeros((2 * L, 2 * k))
    for ai, a in enumerate(range(-L, L)):
        for ii, i in enumerate(range(-k, k)):
            t = (pow(2, a, D) if a >= 0 else pow(inv2, -a, D)) * (pow(3, i, D) if i >= 0 else pow(inv3, -i, D)) % D
            grid[ai, ii] = abs(Sc[t]) / math.sqrt(C)
    rnd = np.abs(Sc[np.random.default_rng(0).integers(1, D, 5000)]) / math.sqrt(C)
    print(f"== (b) L={L} k={k} D={D} C={C}: |S|/sqrtC on 2^a3^i grid: max {grid.max():.1f}, "
          f"median {np.median(grid):.2f}; random t median {np.median(rnd):.2f}, max {rnd.max():.2f}")
    order = np.dstack(np.unravel_index(np.argsort(-grid, axis=None), grid.shape))[0]
    tops = []
    for ai, ii in order[:12]:
        a, i = int(ai) - L, int(ii) - k
        t = (pow(2, a, D) if a >= 0 else pow(inv2, -a, D)) * (pow(3, i, D) if i >= 0 else pow(inv3, -i, D)) % D
        ph = (r.astype(object) * t % D).astype(np.float64) / D
        hist, _ = np.histogram(ph, bins=12, range=(0, 1))
        tops.append(dict(a=int(a), i=int(i), ratio=float(grid[ai, ii]), phase_hist=hist.tolist()))
        print(f"  a={a:>4} i={i:>4}  |S|/sqrtC={grid[ai, ii]:7.1f}  phase histogram (12 bins) {hist.tolist()}")
    # pattern: is |S| a function of a*k + i*L (the 'formal exponent' in Z^2/(L,-k))?
    m_of = {}
    for ai, a in enumerate(range(-L, L)):
        for ii, i in enumerate(range(-k, k)):
            m_of.setdefault(a * k + i * L, []).append(grid[ai, ii])
    spread = max((max(v) - min(v)) for v in m_of.values() if len(v) > 1) if any(len(v) > 1 for v in m_of.values()) else 0
    print(f"  max spread of |S| within a class a*k+i*L: {spread:.3g} (0 => |S| depends only on that exponent)")
    np.save(os.path.join(HERE, 'data', f'e7_grid_L{L}.npy'), grid)
    return dict(L=L, k=k, D=D, C=C, grid_max=float(grid.max()), tops=tops)


if __name__ == '__main__':
    pa = part_a() if 'b' not in sys.argv[1:] else None
    out = dict(a=pa, b=[part_b(L) for L in (16, 19, 22)])
    json.dump(out, open(os.path.join(HERE, 'data', 'e7_results.json'), 'w'), indent=1)
