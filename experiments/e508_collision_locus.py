"""e508: the complex collision locus Z_T (roots of all word-pair difference polynomials), its geometry, and a
pre-registered test of whether the position of a merge polynomial's conjugates in Z predicts its threshold theta_c.

Object. For words u, v (tuples of positive integers) of equal length L and equal total T,
  W_u(x) = sum_{i<L} 3^i x^{T - T_{i+1}}   (T_j partial sums),   D = W_u - W_v.
Z_T = set of complex roots (!= 0, != 1) of all such D with total <= T. WLOG a_1 != b_1 and a_L != b_L (a common first
letter factors out 3, a common last letter factors out x^a, so these pairs already give every root).
Normalisation: strip x^{min(a_L, b_L)}, divide by (x - 1) as often as exact, make the leading coefficient +1 (it is
+-1 because a_1 != b_1), dedupe the resulting integer polynomials (64-bit double hash, all T together).
Roots: batched companion-matrix eigenvalues (numpy.linalg.eigvals), per degree.
Each distinct deduped polynomial contributes its roots once; an algebraic point dividing many D's is an atom of weight
= number of distinct D's vanishing there.

Checks built in.
 * Theorem 10.7 of e1_theory (computer-assisted): no root with |s| < 3/4.  Prop 10.4: no real root in [-3/4, 3/4].
 * Duality (e1_theory §9.2 CORRECTION, formal identity): Z_T is invariant under s -> 3/s (PROVED); tested numerically
   by nearest-neighbour matching (subcommand sym).  Wrong variant: s -> 2/s and s -> 4/s must fail.
 * Root accuracy: max |D(s)| / (sum |c_j||s|^j) residual over a sample.

Subcommands (root caches go to SCR = $E508_SCR, default a scratch dir; summaries go to data/e508_*.json):
  roots TMAX            enumerate, dedupe, eigenvalues; saves SCR/roots_T.npy (complex64, new roots of total T)
  figs TMAX             density images (PIL; matplotlib is not installed) -> ../paper/figs/e508_*.png
  sym TMAX              s -> 3/s invariance test (+ wrong variants)
  families              accumulation rates of the two families at +-3/4 (and the dual families at +-4)
  admissible TA         sympy factoring for total <= TA; marks factors with a root = 2 mod 3 in Z_3 (certified by
                        the generalized Hensel lemma v3(f(r)) > 2 v3(f'(r)) at a residue mod 3^40)
  admstats TA           admissible vs non-admissible roots: radial fractions, boundaries, two density panels
  stats TMAX [T]        moduli / boundary / atoms / -1 rings / +-3/4 annuli / connectivity / holes for T-2, T-1, T
  probe TMAX            exploratory: local density of Z_T at low-height quadratic points, by 3-adic type
  test TMAX             pre-registered feature test against theta_c (see paper/drafts_collision_locus.md §5)
Run log (2027-01-02): roots 15 (T = 15 polynomial table not saved: MemoryError after roots_15 was written),
figs 15, sym 13, families, stats 15, test 15, probe 14, admissible 12, admstats 12.
Usage: python e508_collision_locus.py roots 15
"""
import sys, os, json, time, math, itertools
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
SCR = os.environ.get("E508_SCR", "/tmp/claude-0/s/775821608553/scratchpad/e508")
FIGS = os.path.join(HERE, "..", "paper", "figs")
DATA = os.path.join(HERE, "data")
os.makedirs(SCR, exist_ok=True)

P1, P2 = 2147483629, 2147483587      # primes < 2^31 for the double hash
R1, R2 = 1234577, 7654319


def compositions(T):
    """All compositions of T as (partial-sum lists)."""
    out = []
    for m in range(1 << (T - 1)):
        ps = [p for p in range(1, T) if (m >> (p - 1)) & 1] + [T]
        out.append(ps)
    return out


def wvec(ps, T, width):
    """coefficient vector (low -> high) of W for partial sums ps."""
    c = np.zeros(width, dtype=np.int64)
    for i, p in enumerate(ps):
        c[T - p] += 3 ** i
    return c


def pairs_T(T, width, chunk=400000):
    """Yield chunks of D rows (int64, width) for all primitive pairs of total T: a1 != b1, aL != bL, and moreover
    min(a1, b1) = 1 and min(aL, bL) = 1 (adding 1 to both first letters leaves D unchanged; adding 1 to both last
    letters multiplies D by x; so these pairs already give every normalised polynomial)."""
    byL = {}
    for ps in compositions(T):
        byL.setdefault(len(ps), []).append(ps)
    for L, lst in byL.items():
        n = len(lst)
        if n < 2:
            continue
        C = np.stack([wvec(ps, T, width) for ps in lst])
        a1 = np.array([ps[0] for ps in lst])
        aL = np.array([ps[-1] - (ps[-2] if L > 1 else 0) for ps in lst])
        for i0 in range(0, n, max(1, chunk // n)):
            iu, iv = np.meshgrid(np.arange(i0, min(n, i0 + max(1, chunk // n))), np.arange(n), indexing="ij")
            iu, iv = iu.ravel(), iv.ravel()
            ok = (iu < iv) & (a1[iu] != a1[iv]) & (aL[iu] != aL[iv]) & (np.minimum(a1[iu], a1[iv]) == 1) \
                & (np.minimum(aL[iu], aL[iv]) == 1)
            iu, iv = iu[ok], iv[ok]
            if len(iu):
                yield C[iu] - C[iv]


def normalise(D):
    """strip low zeros (shift to x^0), divide by (x-1) while exact, sign -> leading +1.
    Returns (rows, degrees). Rows are left-aligned low->high."""
    D = D.copy()
    n, w = D.shape
    nz = D != 0
    low = nz.argmax(axis=1)
    high = w - 1 - nz[:, ::-1].argmax(axis=1)
    # shift rows left by low
    idx = (np.arange(w)[None, :] + low[:, None])
    valid = idx < w
    S = np.where(valid, np.take_along_axis(D, np.minimum(idx, w - 1), axis=1), 0)
    deg = high - low
    # divide by (x - 1) while S(1) == 0: q_j = sum_{i > j} c_i, computed as reversed cumsum
    for _ in range(4):
        z = S.sum(axis=1) == 0
        if not z.any():
            break
        Q = np.cumsum(S[z][:, ::-1], axis=1)[:, ::-1]        # Q[:, j] = sum_{i >= j} c_i
        Q = np.concatenate([Q[:, 1:], np.zeros((Q.shape[0], 1), dtype=np.int64)], axis=1)
        S[z] = Q
        deg[z] -= 1
    lead = S[np.arange(n), deg]
    S = S * np.sign(lead)[:, None]
    return S, deg


def hashes(S):
    w = S.shape[1]
    h1 = np.zeros(S.shape[0], dtype=np.int64); h2 = np.zeros(S.shape[0], dtype=np.int64)
    for j in range(w - 1, -1, -1):
        h1 = (h1 * R1 + S[:, j] % P1) % P1
        h2 = (h2 * R2 + S[:, j] % P2) % P2
    return h1 * P2 + h2


def companion_roots(S, deg):
    """roots of monic integer polys, batched by degree. Returns complex128 array and owner index."""
    out, own = [], []
    for d in np.unique(deg):
        if d < 1:
            continue
        rows = np.nonzero(deg == d)[0]
        for k in range(0, len(rows), 100000):
            r = rows[k:k + 100000]
            c = S[r, :d].astype(np.float64)                  # monic: S[r, d] == 1
            M = np.zeros((len(r), d, d))
            M[:, 0, :] = -c[:, ::-1]                          # first row: -c_{d-1} ... -c_0
            if d > 1:
                M[:, np.arange(1, d), np.arange(d - 1)] = 1.0
            ev = np.linalg.eigvals(M)
            out.append(ev.ravel()); own.append(np.repeat(r, d))
    if not out:
        return np.zeros(0, complex), np.zeros(0, int)
    return np.concatenate(out), np.concatenate(own)


def cmd_roots(TMAX):
    width = TMAX + 1
    seen = np.zeros(0, dtype=np.int64)
    summary = {}
    for T in range(3, TMAX + 1):
        t0 = time.time()
        npairs, nnew, allr, allp = 0, 0, [], []
        res = 0.0
        rng = np.random.default_rng(T)
        for D in pairs_T(T, width):
            npairs += len(D)
            S, deg = normalise(D)
            h = hashes(S)
            hu, first = np.unique(h, return_index=True)
            new = ~np.isin(hu, seen)
            seen = np.union1d(seen, hu[new])
            keep = first[new]
            S, deg = S[keep], deg[keep]
            nnew += len(S)
            rts, own = companion_roots(S, deg)
            if len(rts):
                for q in rng.choice(len(rts), size=min(300, len(rts)), replace=False):
                    c = S[own[q], :deg[own[q]] + 1].astype(float); z = rts[q]
                    pw = z ** np.arange(len(c))
                    res = max(res, abs((c * pw).sum()) / (np.abs(c) * np.abs(pw)).sum())
            allr.append(rts.astype(np.complex64))
            if T <= 12:                      # polynomial tables only needed for the (slow) sympy factoring
                allp.append(np.concatenate([deg[:, None], S], axis=1))
        rts = np.concatenate(allr) if allr else np.zeros(0, np.complex64)
        bad1 = np.abs(rts - 1) < 1e-5
        rts_k = rts[~bad1]
        np.save(os.path.join(SCR, f"roots_{T}.npy"), rts_k)
        if allp:
            np.save(os.path.join(SCR, f"polys_{T}.npy"), np.concatenate(allp).astype(np.int64))
        if len(rts_k) == 0:
            print(T, 'no roots'); continue
        m = np.abs(rts_k)
        reals = rts_k[np.abs(rts_k.imag) < 1e-6].real
        summary[T] = dict(pairs_pruned=int(npairs), distinct_new=int(nnew), roots=int(len(rts_k)),
                          roots_near_1_removed=int(bad1.sum()), min_mod=float(m.min()), max_mod=float(m.max()),
                          min_abs_real=float(np.abs(reals).min()) if len(reals) else None,
                          max_rel_residual=float(res), secs=round(time.time() - t0, 1))
        print(T, summary[T], flush=True)
    with open(os.path.join(DATA, f"e508_roots_summary_T{TMAX}.json"), "w") as f:
        json.dump(summary, f, indent=1)


def load_roots(TMAX, TMIN=3, dtype=np.complex64):
    return np.concatenate([np.load(os.path.join(SCR, f"roots_{T}.npy")) for T in range(TMIN, TMAX + 1)]).astype(dtype)


# ---------------------------------------------------------------- rendering (PIL; matplotlib absent)
RAMP = ["#cce3fd", "#9dc8f7", "#6aabf1", "#338ced", "#2370cd", "#1757ac", "#0e3d7e"]
ORANGE = (244, 114, 48)


def _hex(h):
    return tuple(int(h[i:i + 2], 16) for i in (1, 3, 5))


def colormap(v):
    """v in [0,1] -> RGB via the blue ramp; v<0 -> white (empty pixel)."""
    cols = np.array([_hex(h) for h in RAMP], float)
    t = np.clip(v, 0, 1) * (len(cols) - 1)
    i = np.minimum(t.astype(int), len(cols) - 2)
    f = (t - i)[..., None]
    out = cols[i] * (1 - f) + cols[i + 1] * f
    out[v < 0] = 255
    return out.astype(np.uint8)


def nice_ticks(a, b, n=6):
    span = b - a
    step = 10 ** math.floor(math.log10(span / n))
    for m in (1, 2, 2.5, 5, 10):
        if span / (m * step) <= n:
            step *= m; break
    t0 = math.ceil(a / step) * step
    return [t0 + k * step for k in range(int((b - t0) / step + 1e-9) + 1)]


def hist2d(z, box, nx, ny, chunk=4000000):
    """chunked 2-D histogram; row 0 = top (largest Im)."""
    x0, x1, y0, y1 = box
    H = np.zeros(nx * ny, dtype=np.int64)
    for k in range(0, len(z), chunk):
        c = z[k:k + chunk]
        ix = np.floor((c.real - x0) / (x1 - x0) * nx).astype(np.int64)
        iy = np.floor((y1 - c.imag) / (y1 - y0) * ny).astype(np.int64)
        ok = (ix >= 0) & (ix < nx) & (iy >= 0) & (iy < ny)
        H += np.bincount(iy[ok] * nx + ix[ok], minlength=nx * ny)
    return H.reshape(ny, nx)


def render(z, box, path, title, px=1400, circles=(), overlay=None, overlay_z=None, point_marks=(), gray=False, dilate=0):
    from PIL import Image, ImageDraw
    x0, x1, y0, y1 = box
    nx = px; ny = max(1, int(round(px * (y1 - y0) / (x1 - x0))))
    H = hist2d(z, box, nx, ny)
    for _ in range(dilate):                       # make isolated points visible in sparse zooms
        P = np.pad(H, 1)
        H = np.maximum.reduce([P[1 + dy:1 + dy + ny, 1 + dx:1 + dx + nx] for dy in (-1, 0, 1) for dx in (-1, 0, 1)])
    v = np.where(H > 0, np.log1p(H) / max(np.log1p(H.max()), 1e-9), -1.0)
    rgb = colormap(v)
    if gray:
        g = np.where(H > 0, 200 - 120 * np.clip(v, 0, 1), 255).astype(np.uint8)
        rgb = np.stack([g, g, g], -1)
    if overlay_z is not None:
        H2 = hist2d(overlay_z, box, nx, ny)
        # dilate by one pixel so isolated admissible points are visible
        M = H2 > 0
        M2 = M.copy()
        for dy in (-1, 0, 1):
            for dx in (-1, 0, 1):
                M2 |= np.roll(np.roll(M, dy, 0), dx, 1)
        rgb[M2] = ORANGE
    L, B, Tm, R = 90, 70, 50, 30
    img = Image.new("RGB", (nx + L + R, ny + B + Tm), "white")
    img.paste(Image.fromarray(rgb), (L, Tm))
    d = ImageDraw.Draw(img)

    def P(x, y):
        return (L + (x - x0) / (x1 - x0) * nx, Tm + (y1 - y) / (y1 - y0) * ny)
    for (r, col) in circles:
        pts = [P(r * math.cos(t), r * math.sin(t)) for t in np.linspace(0, 2 * math.pi, 4000)]
        pts = [q for q in pts if L - 1 <= q[0] <= L + nx + 1 and Tm - 1 <= q[1] <= Tm + ny + 1]
        for q in pts:
            d.point(q, fill=col)
    for (zz, lab) in point_marks:
        q = P(zz.real, zz.imag)
        d.ellipse([q[0] - 4, q[1] - 4, q[0] + 4, q[1] + 4], outline=(25, 25, 25))
        d.text((q[0] + 6, q[1] - 14), lab, fill=(25, 25, 25))
    d.rectangle([L - 1, Tm - 1, L + nx, Tm + ny], outline=(102, 102, 102))
    for t in nice_ticks(x0, x1):
        q = P(t, y0); d.line([q, (q[0], q[1] + 6)], fill=(102, 102, 102))
        d.text((q[0] - 14, q[1] + 10), f"{t:g}", fill=(25, 25, 25))
    for t in nice_ticks(y0, y1):
        q = P(x0, t); d.line([(q[0] - 6, q[1]), q], fill=(102, 102, 102))
        d.text((q[0] - 70, q[1] - 6), f"{t:g}", fill=(25, 25, 25))
    d.text((L, 12), title, fill=(25, 25, 25))
    d.text((L + nx - 250, ny + Tm + 45), "Re s (horizontal), Im s (vertical)", fill=(102, 102, 102))
    img.save(path)
    print("wrote", path, "pixel-count sum (after dilation, if any)", int(H.sum()))


def cmd_figs(TMAX):
    os.makedirs(FIGS, exist_ok=True)
    z = load_roots(TMAX)
    circ = [(0.75, ORANGE), (1.0, (102, 102, 102)), (math.sqrt(3), (160, 160, 160)), (4.0, ORANGE)]
    lab = f"Z_{TMAX}: roots of D = W_u - W_v, total <= {TMAX}; log-density, one hue; circles |s| = 3/4, 1, sqrt3, 4"
    E1 = complex(-0.5, 11 ** 0.5 / 2)
    marks = [(E1, "E1"), (complex(1, 2 ** 0.5), "x^2-2x+3")]
    render(z, (-4.3, 4.3, -3.3, 3.3), os.path.join(FIGS, f"e508_Z{TMAX}_full.png"), lab, px=1600, circles=circ,
           point_marks=marks)
    render(z, (-1.9, 1.9, -1.5, 1.5), os.path.join(FIGS, f"e508_Z{TMAX}_inner.png"), lab + " (inner part)", px=1600,
           circles=circ)
    render(z, (0.70, 1.30, -0.30, 0.30), os.path.join(FIGS, f"e508_Z{TMAX}_zoom_p34.png"),
           f"Z_{TMAX} near +3/4 and +1 (real spike; orange arc |s| = 3/4, grey |s| = 1); points dilated 1 px",
           px=1200, circles=circ, dilate=1)
    render(z, (-1.05, -0.70, -0.175, 0.175), os.path.join(FIGS, f"e508_Z{TMAX}_zoom_m34.png"),
           f"Z_{TMAX} near -3/4 (real spike); points dilated 1 px", px=1200, circles=circ, dilate=1)
    render(z, (-1.25, -0.75, -0.25, 0.25), os.path.join(FIGS, f"e508_Z{TMAX}_zoom_m1.png"),
           f"Z_{TMAX} near s = -1 (grey circle |s| = 1)", px=1200, circles=circ)
    render(z, (-4.3, -3.0, -0.65, 0.65), os.path.join(FIGS, f"e508_Z{TMAX}_zoom_m4.png"),
           f"Z_{TMAX} near -4 (outer spike; image of the -3/4 spike under s -> 3/s); points dilated 1 px", px=1200,
           circles=circ, dilate=1)
    render(z, (0.15, 0.60, 0.62, 1.07), os.path.join(FIGS, f"e508_Z{TMAX}_zoom_boundary.png"),
           f"Z_{TMAX}: inner boundary near arg 60-75 deg (cauliflower clusters)", px=1200, circles=circ)
    render(z, (-1.62, -1.38, 0.746, 0.986), os.path.join(FIGS, f"e508_Z{TMAX}_zoom_hole.png"),
           f"Z_{TMAX} around sqrt3 e^(5 pi i/6) = root of x^2+3x+3 (empty disc with halo)", px=1000, circles=circ)


# ---------------------------------------------------------------- numerics helpers
def keyset(z, h):
    re = np.round(z.real / h).astype(np.int64); im = np.round(z.imag / h).astype(np.int64)
    return re * (1 << 31) + im


def match_frac(z, q, h):
    """fraction of query points q within about h (grid neighbours) of some point of z."""
    K = np.unique(keyset(z, h))
    re = np.round(q.real / h).astype(np.int64); im = np.round(q.imag / h).astype(np.int64)
    hit = np.zeros(len(q), bool)
    for dx in (-1, 0, 1):
        for dy in (-1, 0, 1):
            hit |= np.isin((re + dx) * (1 << 31) + (im + dy), K)
    return hit


def cmd_sym(TMAX):
    z = load_roots(TMAX)
    zu = np.unique(np.round(z, 6))
    out = {}
    for name, f in [("3/s", lambda s: 3 / s), ("conj(s)", np.conj), ("3/conj(s)", lambda s: 3 / np.conj(s)),
                    ("WRONG 2/s", lambda s: 2 / s), ("WRONG 4/s", lambda s: 4 / s), ("WRONG -s", lambda s: -s),
                    ("WRONG 1/s", lambda s: 1 / s), ("WRONG 3/s + 1e-3", lambda s: 3 / s + 1e-3)]:
        q = f(zu)
        r = {}
        for h in (1e-5, 1e-4, 1e-3):
            hit = match_frac(zu, q, h)
            r[str(h)] = float(hit.mean())
        # unmatched points at the tightest tolerance: where are they?
        miss = zu[~match_frac(zu, q, 1e-4)]
        r["n_unmatched_1e-4"] = int(len(miss))
        r["unmatched_sample"] = [str(complex(np.round(m, 5))) for m in miss[:6]]
        out[name] = r
        print(name, r, flush=True)
    json.dump(out, open(os.path.join(DATA, f"e508_sym_T{TMAX}.json"), "w"), indent=1)


def cmd_families():
    """Exact family equations (PROVED (paper) by summing the geometric series, e508 docstring / draft §3):
      A(N, m): u=(N,1^m,2), v=(1^m,N+1,1):  D = 3^m x (x-1) F_A / (3 - x) * (-1)^?  with
               F_A(x) = 4x - 3 - x^(N+1) (1 - (x/3)^m) - x^2 (x/3)^m
      B(m):    u=(3,2^m,1,1), v=(1,1,2^m,3):  F_B(x) = 4x + 3 - (x + 4) x^(2m+3) / 3^(m+1)
    Checks: the root of D nearest +-3/4 equals the root of F (to 1e-40), and F's root matches first-order
    predictions delta_A ~ [(3/4)^(N+1)(1 - 4^-m) + (9/16) 4^-m]/4, delta_B = (117/1024)(3/16)^m (1 + O(...))."""
    import mpmath as mp
    mp.mp.dps = 60

    def Wnum(w, s):
        T = sum(w); acc = mp.mpf(0); p = 0
        for i, a in enumerate(w):
            p += a; acc += mp.mpf(3) ** i * s ** (T - p)
        return acc

    def bis(f, lo, hi, it=220):
        lo, hi = mp.mpf(lo), mp.mpf(hi); flo = f(lo)
        for _ in range(it):
            mid = (lo + hi) / 2; fm = f(mid)
            if fm == 0:
                return mid
            if (fm > 0) == (flo > 0):
                lo, flo = mid, fm
            else:
                hi = mid
        return (lo + hi) / 2

    def first_sign_change(f, lo, hi, n=3000):
        xs = [mp.mpf(lo) + (mp.mpf(hi) - mp.mpf(lo)) * k / n for k in range(n + 1)]
        prev = f(xs[0])
        for k in range(1, n + 1):
            cur = f(xs[k])
            if (cur > 0) != (prev > 0):
                return xs[k - 1], xs[k]
            prev = cur
        return None
    res = {"A": [], "B": [], "A_best_per_T": {}}
    q = mp.mpf(3) / 4
    print("Family A: u=(N,1^m,2), v=(1^m,N+1,1). delta = root - 3/4 (root of D just above 3/4)")
    for m in (1, 2, 3, 4, 6, 8, 12, 16):
        for N in range(1, 41):
            u = (N,) + (1,) * m + (2,); v = (1,) * m + (N + 1, 1)
            fD = lambda s: Wnum(u, s) - Wnum(v, s)
            FA = lambda s: 4 * s - 3 - s ** (N + 1) * (1 - (s / 3) ** m) - s ** 2 * (s / 3) ** m
            br = first_sign_change(FA, q + mp.mpf(10) ** -40, 0.99)
            if br is None:
                continue
            r = bis(FA, *br)
            chk = abs(fD(r)) / max(abs(Wnum(u, r)), mp.mpf(1))
            dl = r - q
            pred = ((q ** (N + 1)) * (1 - mp.mpf(4) ** -m) + mp.mpf(9) / 16 * mp.mpf(4) ** -m) / 4
            res["A"].append(dict(N=N, m=m, T=N + m + 2, delta=float(dl), pred1=float(pred),
                                 ratio=float(dl / pred), D_at_root_rel=float(chk)))
    for row in res["A"]:
        T = row["T"]
        if T not in res["A_best_per_T"] or row["delta"] < res["A_best_per_T"][T]["delta"]:
            res["A_best_per_T"][T] = row
    for m in (1, 2, 4, 8, 16):
        print(" m=%d:" % m, " ".join(f"N={r['N']}:{r['delta']:.3e}({r['ratio']:.3f})" for r in res["A"]
                                     if r["m"] == m and r["N"] in (2, 5, 10, 20, 30, 40)))
    print(" max |D(root)|/|W_u(root)| over family A:", max(r["D_at_root_rel"] for r in res["A"]))
    print(" best family-A approach per total T (delta, N, m):")
    for T in sorted(res["A_best_per_T"]):
        r = res["A_best_per_T"][T]
        if T <= 30:
            print(f"   T={T:2d} delta={r['delta']:.4e} N={r['N']} m={r['m']}")
    print("Family B: u=(3,2^m,1,1), v=(1,1,2^m,3). delta = -3/4 - root")
    for m in range(1, 31):
        u = (3,) + (2,) * m + (1, 1); v = (1, 1) + (2,) * m + (3,)
        fD = lambda s: Wnum(u, s) - Wnum(v, s)
        FB = lambda s: 4 * s + 3 - (s + 4) * s ** (2 * m + 3) / mp.mpf(3) ** (m + 1)
        br = first_sign_change(FB, -0.99, -q - mp.mpf(10) ** -40)
        if br is None:
            continue
        # the sign change nearest -3/4 is the last one; scan from the right
        br = None
        xs = [-q - mp.mpf(10) ** -40 - (mp.mpf(0.24)) * k / 3000 for k in range(3001)]
        prev = FB(xs[0])
        for k in range(1, 3001):
            cur = FB(xs[k])
            if (cur > 0) != (prev > 0):
                br = (xs[k], xs[k - 1]); break
            prev = cur
        r = bis(FB, *br)
        chk = abs(fD(r)) / abs(Wnum(u, r))
        dl = -q - r
        pred = mp.mpf(117) / 1024 * (mp.mpf(3) / 16) ** m
        res["B"].append(dict(m=m, T=2 * m + 5, delta=float(dl), pred=float(pred), ratio=float(dl / pred),
                             D_at_root_rel=float(chk)))
        if m <= 12 or m % 5 == 0:
            print(f"   m={m:2d} T={2*m+5:2d} delta={float(dl):.6e} pred={float(pred):.6e} ratio={float(dl/pred):.8f}"
                  f" |D(root)|rel={float(chk):.1e}")
    json.dump(res, open(os.path.join(DATA, "e508_families.json"), "w"), indent=1)


def hensel_admissible(coeffs, depth=40):
    """coeffs high->low ints. True if f has a root = 2 mod 3 in Z_3, certified by the generalized Hensel lemma
    v3(f(r)) > 2 v3(f'(r)) at a surviving residue mod 3^depth; False if the lifting tree dies; None if undecided."""
    M = 3 ** depth
    f = lambda r, m: sum(c * pow(r, k, m) for k, c in zip(range(len(coeffs) - 1, -1, -1), coeffs)) % m
    df = [c * k for k, c in zip(range(len(coeffs) - 1, -1, -1), coeffs)][:-1]
    fp = lambda r: sum(c * r ** k for k, c in zip(range(len(df) - 1, -1, -1), df))
    fv = lambda r: sum(c * r ** k for k, c in zip(range(len(coeffs) - 1, -1, -1), coeffs))

    def v3(n):
        if n == 0:
            return 10 ** 9
        k = 0
        while n % 3 == 0:
            n //= 3; k += 1
        return k
    cur = [2] if f(2, 3) == 0 else []
    for k in range(1, depth):
        m = 3 ** (k + 1)
        nxt = [r + j * 3 ** k for r in cur for j in range(3) if f(r + j * 3 ** k, m) == 0]
        cur = nxt
        if not cur:
            return False
        if len(cur) > 200:
            return None
        for r in cur:
            if v3(fv(r)) > 2 * v3(fp(r)):
                return True
    return None


def cmd_admissible(TA):
    import sympy as sp
    x = sp.symbols("x")
    fac = {}
    for T in range(4, TA + 1):
        P = np.load(os.path.join(SCR, f"polys_{T}.npy"))
        t0 = time.time()
        for row in P:
            d = int(row[0]); c = [int(v) for v in row[1:d + 2]]
            expr = sum(cc * x ** k for k, cc in enumerate(c) if cc)
            for q, e in sp.factor_list(expr)[1]:
                qp = sp.Poly(q, x)
                if qp.degree() < 1:
                    continue
                cs = tuple(int(v) for v in qp.all_coeffs())
                if cs[0] < 0:
                    cs = tuple(-v for v in cs)
                if cs in fac:
                    fac[cs][1] += 1; continue
                if cs in ((1, 0), (1, -1)):
                    fac[cs] = [False, 1, T]; continue
                fac[cs] = [hensel_admissible(list(cs)), 1, T]
        print("T", T, "factors so far", len(fac), "secs", round(time.time() - t0, 1), flush=True)
    adm = [cs for cs, v in fac.items() if v[0] is True]
    und = [cs for cs, v in fac.items() if v[0] is None]
    zs = []
    for cs in adm:
        if len(cs) > 2:
            zs.append(np.roots(np.array(cs, float)))
        else:
            zs.append(np.array([-cs[1] / cs[0]], complex))
    za = np.concatenate(zs) if zs else np.zeros(0, complex)
    zall = np.concatenate([np.roots(np.array(cs, float)) if len(cs) > 2 else np.array([-cs[1] / cs[0] + 0j])
                           for cs in fac if cs not in ((1, 0), (1, -1))])
    np.save(os.path.join(SCR, f"adm_roots_{TA}.npy"), za)
    np.save(os.path.join(SCR, f"fac_roots_{TA}.npy"), zall)
    nonbar = [cs for cs in adm if cs != (1, 1)]
    mods = [float(min(abs(np.roots(np.array(cs, float))))) if len(cs) > 2 else abs(cs[1]) for cs in nonbar]
    top = sorted(fac.items(), key=lambda kv: -kv[1][1])[:20]
    summ = dict(TA=TA, n_factors=len(fac), n_admissible=len(adm), n_undecided=len(und),
                n_adm_roots=int(len(za)), n_all_factor_roots=int(len(zall)),
                adm_min_conj_modulus=min(mods) if mods else None,
                adm_min_modulus_factor=str(nonbar[int(np.argmin(mods))]) if mods else None,
                most_frequent_factors=[(str(cs), v[1], v[0]) for cs, v in top])
    print(summ)
    json.dump(summ, open(os.path.join(DATA, f"e508_admissible_T{TA}.json"), "w"), indent=1)
    circ = [(0.75, ORANGE), (1.0, (102, 102, 102)), (math.sqrt(3), (160, 160, 160)), (4.0, ORANGE)]
    render(zall, (-4.3, 4.3, -3.3, 3.3), os.path.join(FIGS, f"e508_admissible_T{TA}.png"),
           f"Irreducible factors of D, total <= {TA}: all roots (grey), factors with a Z_3 root = 2 mod 3 (orange)",
           px=1600, circles=circ, overlay_z=za, gray=True)


# ---------------------------------------------------------------- geometry statistics
def occupancy(z, h, box=(-4.2, 4.2, -3.2, 3.2)):
    x0, x1, y0, y1 = box
    nx, ny = int(round((x1 - x0) / h)), int(round((y1 - y0) / h))
    H = hist2d(z, box, nx, ny)[::-1]          # row 0 = bottom (smallest Im), matching largest_holes
    return H > 0, (x0, y0, (x1 - x0) / nx)


def components(M):
    """8-connected components of a boolean grid (BFS over occupied pixels, pure python)."""
    from collections import deque
    ny, nx = M.shape
    flat = M.ravel()
    seen = np.zeros(flat.size, bool)
    sizes = []
    occ = np.nonzero(flat)[0]
    nbrs = [(-1, -1), (-1, 0), (-1, 1), (0, -1), (0, 1), (1, -1), (1, 0), (1, 1)]
    for st in occ:
        if seen[st]:
            continue
        seen[st] = True; q = deque([st]); n = 0
        while q:
            c = q.popleft(); n += 1
            y, x = divmod(c, nx)
            for dy, dx in nbrs:
                yy, xx = y + dy, x + dx
                if 0 <= yy < ny and 0 <= xx < nx:
                    k = yy * nx + xx
                    if flat[k] and not seen[k]:
                        seen[k] = True; q.append(k)
        sizes.append(n)
    sizes = np.sort(np.array(sizes))[::-1]
    return len(sizes), sizes


def largest_holes(M, org, rin=1.0, rout=3.0, k=6):
    """approximate largest empty discs (Chebyshev metric on the grid) centred in rin < |s| < rout."""
    x0, y0, h = org
    ny, nx = M.shape
    yy, xx = np.mgrid[0:ny, 0:nx]
    cx = x0 + (xx + 0.5) * h; cy = y0 + (yy + 0.5) * h
    rr = np.hypot(cx, cy)
    D = np.where(M, 0, 10 ** 6).astype(np.int64)
    cur = M.copy(); dist = np.where(M, 0, -1)
    step = 0
    while (dist < 0).any() and step < 400:
        step += 1
        P = np.pad(cur, 1)
        nb = np.zeros_like(cur)
        for dy in (-1, 0, 1):
            for dx in (-1, 0, 1):
                nb |= P[1 + dy:1 + dy + ny, 1 + dx:1 + dx + nx]
        newly = nb & ~cur
        dist[newly] = step
        cur = nb
    ok = (rr > rin) & (rr < rout)
    dd = np.where(ok, dist, -1)
    out = []
    flat = np.argsort(dd.ravel())[::-1]
    for f in flat:
        if len(out) >= k:
            break
        y, x = divmod(int(f), nx)
        c = complex(cx[y, x], cy[y, x])
        if all(abs(c - o[0]) > 0.1 for o in out):
            out.append((c, float(dd[y, x] * h)))
    return [(f"{o[0].real:.3f}{o[0].imag:+.3f}i", round(o[1], 4)) for o in out]


def cmd_stats(TMAX, only=None):
    out = {}
    Ts = [TMAX - 2, TMAX - 1, TMAX] if only is None else [only]
    for T in Ts:
        z = load_roots(T)
        m = np.abs(z)
        r = {}
        r["n_roots"] = int(len(z))
        i0, i1 = int(m.argmin()), int(m.argmax())
        r["min_mod"] = [float(m[i0]), str(complex(z[i0]))]
        r["max_mod"] = [float(m[i1]), str(complex(z[i1]))]
        r["min_mod*max_mod"] = float(m[i0] * m[i1])
        re = z[np.abs(z.imag) < 1e-6].real
        r["min_pos_real"] = float(re[re > 0].min()); r["max_pos_real"] = float(re[re > 0].max())
        r["max_neg_real"] = float(re[re < 0].max()); r["min_neg_real"] = float(re[re < 0].min())
        # inner/outer boundary by sector (upper half plane, 36 sectors of 5 degrees)
        ph = np.angle(z)
        sec = np.clip((np.abs(ph) / np.pi * 36).astype(int), 0, 35)
        rin = np.array([m[sec == k].min() for k in range(36)]); rout = np.array([m[sec == k].max() for k in range(36)])
        r["r_in_by_5deg"] = [round(float(v), 4) for v in rin]
        r["r_out_by_5deg"] = [round(float(v), 4) for v in rout]
        r["r_in*r_out"] = [round(float(a * b), 4) for a, b in zip(rin, rout)]
        # radial profile in log|s|
        lm = np.log(m.astype(np.float64))
        bins = np.linspace(np.log(0.75), np.log(4.0), 121)
        hh, _ = np.histogram(lm, bins=bins)
        dens = hh / hh.sum() / np.diff(bins)
        ctr = np.exp((bins[1:] + bins[:-1]) / 2)
        pk = np.argsort(dens)[::-1][:6]
        r["radial_peaks_|s|"] = [(round(float(ctr[k]), 3), round(float(dens[k]), 3)) for k in sorted(pk)]
        r["radial_symmetry_maxdiff"] = float(np.abs(dens - dens[::-1]).max() / dens.max())
        r["frac_0.95<|s|<1.05"] = float(((m > 0.95) & (m < 1.05)).mean())
        r["frac_1.65<|s|<1.82"] = float(((m > 1.65) & (m < 1.82)).mean())
        r["radial_profile_sample"] = [(round(float(ctr[k]), 3), round(float(dens[k]), 3)) for k in range(0, 120, 8)]
        del ph, sec, lm, m
        # non-real inner boundary (|Im s| > 1e-3) by sector
        nr = z[np.abs(z.imag) > 1e-3]
        mn = np.abs(nr); phn = np.abs(np.angle(nr))
        secn = np.clip((phn / np.pi * 36).astype(int), 0, 35)
        r["r_in_nonreal_by_5deg"] = [round(float(mn[secn == k].min()), 4) for k in range(36)]
        kmin = int(mn.argmin())
        r["r_in_nonreal_min"] = [float(mn[kmin]), str(complex(nr[kmin]))]
        del nr, mn, phn, secn
        # atoms (skipped for very large T: memory)
        if len(z) > 30000000:
            r["top_atoms"] = "skipped (memory)"
        else:
            key = keyset(z, 1e-5)
            uk, inv, cnt = np.unique(key, return_inverse=True, return_counts=True)
            del key
            order = np.argsort(cnt)[::-1][:15]
            rep = np.zeros(len(uk), dtype=np.complex64); rep[inv] = z
            r["top_atoms"] = [(f"{complex(rep[k]).real:.5f}{complex(rep[k]).imag:+.5f}i", int(cnt[k])) for k in order]
            r["frac_roots_in_atoms_weight>=2"] = float(cnt[cnt >= 2].sum() / len(z))
            r["frac_roots_in_atoms_weight>=10"] = float(cnt[cnt >= 10].sum() / len(z))
            r["n_distinct_points"] = int(len(uk))
            del uk, inv, cnt, rep
        # |s + 1| profile near -1 (rings?)
        z1 = z[(np.abs(z.real + 1) < 0.13) & (np.abs(z.imag) < 0.13)]
        dz1 = np.abs(z1 + 1)
        near = dz1[(dz1 < 0.12) & (dz1 > 1e-5)]
        hh, ed = np.histogram(near, bins=60, range=(0, 0.12))
        r["ring_profile_-1"] = [(round(float(ed[k]), 3), int(hh[k])) for k in range(60)]
        del dz1
        # neighbourhoods: -1, +-3/4, generic unit-circle points, excluding the atom at the centre
        nb = {}
        for name, c in [("-1", -1), ("+3/4", 0.75), ("-3/4", -0.75), ("e^{i 2pi/3}", np.exp(2j * np.pi / 3)),
                        ("i", 1j), ("e^{i 0.9 pi}", np.exp(0.9j * np.pi)), ("-3", -3), ("E1", (-1 + 1j * 11 ** 0.5) / 2),
                        ("sqrt3 e^{i pi/2}", 1j * 3 ** 0.5)]:
            zz = z[(np.abs(z.real - np.real(c)) < 0.21) & (np.abs(z.imag - np.imag(c)) < 0.21)]
            dz = np.abs(zz - c)
            nb[name] = {str(rad): int(((dz < rad) & (dz > 1e-5)).sum()) for rad in (0.2, 0.05, 0.01, 0.002)}
            nb[name]["atom"] = int((dz <= 1e-5).sum())
        r["neighbourhood_counts"] = nb
        # scale structure near +3/4 and -3/4: counts in annuli |z - c| in [rho^(j+1), rho^j)
        for name, c in [("+3/4", 0.75), ("-3/4", -0.75)]:
            zc = z[(np.abs(z.real - c) < 0.2) & (np.abs(z.imag) < 0.2)]
            dz = np.abs(zc - c)
            rows = []
            for j in range(2, 40):
                a, b = 0.75 ** (j + 1), 0.75 ** j
                sel = (dz >= a) & (dz < b)
                n = int(sel.sum())
                if n == 0 and b < float(dz.min()):
                    break
                ang = np.angle(zc[sel] - c)
                hist = np.histogram(ang, bins=12, range=(-np.pi, np.pi))[0].tolist()
                rows.append((j, n, hist))
            r[f"annuli_ratio_3/4_at_{name}"] = rows
        out[T] = r
        json.dump(out, open(os.path.join(DATA, f"e508_stats_T{TMAX}" + ("" if only is None else f"_only{only}") + ".json"), "w"), indent=1)
        print("T", T, {k: v for k, v in r.items() if k not in ("neighbourhood_counts", "annuli_ratio_3/4_at_+3/4",
                                                              "annuli_ratio_3/4_at_-3/4", "radial_profile_sample",
                                                              "r_in_by_5deg", "r_out_by_5deg", "r_in*r_out",
                                                              "ring_profile_-1", "r_in_nonreal_by_5deg")}, flush=True)
        print("   r_in nonreal by 5deg:", r["r_in_nonreal_by_5deg"], r["r_in_nonreal_min"])
        print("   r_in by 5deg:", r["r_in_by_5deg"])
        print("   r_in*r_out:", r["r_in*r_out"])
        print("   neighbourhoods:", nb)
        for name in ("+3/4", "-3/4"):
            print("   annuli", name, [(j, n) for j, n, _ in r[f"annuli_ratio_3/4_at_{name}"]])
        # connectivity and holes at several resolutions
        con = {}
        for h in (0.02, 0.01, 0.005):
            M, org = occupancy(z, h)
            ncomp, sizes = components(M)
            con[str(h)] = dict(occupied=int(M.sum()), components=int(ncomp), largest=int(sizes[0]),
                               second=int(sizes[1]) if len(sizes) > 1 else 0, top_sizes=sizes[:8].tolist())
            if h == 0.01:
                r["largest_holes_h0.01"] = largest_holes(M, org)
        r["connectivity"] = con
        json.dump(out, open(os.path.join(DATA, f"e508_stats_T{TMAX}" + ("" if only is None else f"_only{only}") + ".json"), "w"), indent=1)
        print("   connectivity:", con)
        print("   holes:", r.get("largest_holes_h0.01"), flush=True)
        del z
    json.dump(out, open(os.path.join(DATA, f"e508_stats_T{TMAX}.json"), "w"), indent=1)


# ---------------------------------------------------------------- pre-registered feature test
TESTP1 = [("x^2+x+3 (E1)", [1, 1, 3], 0.5199), ("x^3+x^2+3 (D2)", [1, 1, 0, 3], 0.5063),
          ("x^3+x^2-3 (D4)", [1, 1, 0, -3], 0.5051), ("x^3+4x^2+3x+3 (R5)", [1, 4, 3, 3], 0.5045),
          ("x^2-2x+3", [1, -2, 3], 0.5017), ("x^4+x^3+3", [1, 1, 0, 0, 3], 0.5013),
          ("x^4+x^3+4x^2+4x+3", [1, 1, 4, 4, 3], 0.5011), ("x^4+x^3+x^2+x+3", [1, 1, 1, 1, 3], 0.5011),
          ("x^4+x^3-3", [1, 1, 0, 0, -3], 0.5012), ("x^4+x^3+3x^2+3x+3", [1, 1, 3, 3, 3], 0.5011),
          ("x^4-2x^3+3x^2-3x+3", [1, -2, 3, -3, 3], 0.5001), ("x^4+x^3+3x^2+3", [1, 1, 3, 0, 3], 0.5000)]
TESTP2 = [("E1", [1, 1, 3], 0.564), ("D2", [1, 1, 0, 3], 0.542), ("R1b x^3+x^2+3x+9", [1, 1, 3, 9], 0.532),
          ("shell-2 x^3+4x^2+3x+9", [1, 4, 3, 9], 0.530), ("L5 x^4+x^3+3x^2+9x+27", [1, 1, 3, 9, 27], 0.521),
          ("D4", [1, 1, 0, -3], 0.515), ("R5", [1, 4, 3, 3], 0.512), ("x^2-2x+3 (>=)", [1, -2, 3], 0.51396)]


def merge_stats(cs, TM):
    """unordered pairs of distinct words (equal L, equal T <= TM) with W_u = W_v mod f (f monic, hashed mod two
    primes), and the shortest merge length. Returns (pairs_total, pairs_by_T, minL)."""
    d = len(cs) - 1
    res_T, minL = {}, None
    X = {}
    for P in (P1, P2):
        xs = np.zeros((TM + 1, d), dtype=np.int64)
        cur = np.zeros(d, dtype=np.int64); cur[0] = 1
        for k in range(TM + 1):
            xs[k] = cur
            # multiply by x mod f: x^d = -(c1 x^{d-1} + ... + cd)
            top = cur[d - 1]
            nxt = np.zeros(d, dtype=np.int64); nxt[1:] = cur[:-1]
            nxt = (nxt - top * np.array(cs[1:][::-1], dtype=np.int64)) % P
            cur = nxt
        X[P] = xs
    pw3 = {P: np.array([pow(3, i, P) for i in range(TM + 1)], dtype=np.int64) for P in (P1, P2)}
    total = 0
    for T in range(2, TM + 1):
        masks = np.arange(1 << (T - 1), dtype=np.int64)
        cnt = np.zeros(len(masks), dtype=np.int64)
        Wp = {P: np.zeros((len(masks), d), dtype=np.int64) for P in (P1, P2)}
        for p in range(1, T + 1):
            sel = np.ones(len(masks), bool) if p == T else ((masks >> (p - 1)) & 1).astype(bool)
            for P in (P1, P2):
                Wp[P][sel] = (Wp[P][sel] + pw3[P][cnt[sel]][:, None] * X[P][T - p][None, :]) % P
            cnt[sel] += 1
        K = np.concatenate([cnt[:, None], Wp[P1], Wp[P2]], axis=1)
        uk, inv, c = np.unique(K, axis=0, return_inverse=True, return_counts=True)
        n = int((c * (c - 1) // 2).sum())
        res_T[T] = n; total += n
        if n and minL is None:
            minL = int(uk[c >= 2][:, 0].min())
        elif n:
            minL = min(minL, int(uk[c >= 2][:, 0].min()))
    return total, res_T, minL


def spearman(a, b):
    def rk(v):
        v = np.asarray(v, float); o = np.argsort(v, kind="mergesort"); r = np.empty(len(v)); r[o] = np.arange(len(v))
        for x in np.unique(v):
            idx = v == x; r[idx] = r[idx].mean()
        return r
    ra, rb = rk(a), rk(b)
    return float(np.corrcoef(ra, rb)[0, 1]), ra, rb


def perm_p(a, b, n=100000, seed=1):
    rho, ra, rb = spearman(a, b)
    rng = np.random.default_rng(seed)
    P = np.array([rng.permutation(rb) for _ in range(n)])
    ra_c = ra - ra.mean(); P_c = P - P.mean(axis=1, keepdims=True)
    rr = (P_c @ ra_c) / (np.sqrt((P_c ** 2).sum(1)) * np.sqrt((ra_c ** 2).sum()))
    return rho, float((rr >= rho - 1e-12).mean()), float((rr <= rho + 1e-12).mean())


def cmd_test(TMAX, TM=17):
    z = load_roots(TMAX)
    feats = {}
    for setname, S in (("P1", TESTP1), ("P2", TESTP2)):
        for name, cs, th in S:
            key = tuple(cs)
            if key in feats:
                feats[key]["theta"][setname] = th; continue
            conj = np.roots(np.array(cs, float))
            f = dict(name=name, theta={setname: th}, degree=len(cs) - 1,
                     conj=[f"{c.real:.4f}{c.imag:+.4f}i" for c in conj],
                     min_mod=float(np.abs(conj).min()))
            f["dist_to_34_circle"] = float((np.abs(conj) - 0.75).min())
            f["atom_weight"] = []
            for rad in (0.02, 0.05, 0.1):
                f[f"F1_r{rad}_counts"] = []; f[f"F1_r{rad}_counts_excl1e-3"] = []
            for c in conj:
                zz = z[(np.abs(z.real - c.real) < 0.11) & (np.abs(z.imag - c.imag) < 0.11)]
                dz = np.abs(zz - c)
                near5 = np.zeros(len(zz), bool); near3 = np.zeros(len(zz), bool)
                for c2 in conj:                      # exclude the atoms of f itself (all its roots)
                    d2 = np.abs(zz - c2); near5 |= d2 < 1e-5; near3 |= d2 < 1e-3
                f["atom_weight"].append(int((dz < 1e-5).sum()))
                for rad in (0.02, 0.05, 0.1):
                    f[f"F1_r{rad}_counts"].append(int(((dz < rad) & ~near5).sum()))
                    f[f"F1_r{rad}_counts_excl1e-3"].append(int(((dz < rad) & ~near3).sum()))
            for rad in (0.02, 0.05, 0.1):
                f[f"F1_r{rad}"] = float(np.mean(np.log1p(f[f"F1_r{rad}_counts"])))
                f[f"F1_r{rad}_excl1e-3"] = float(np.mean(np.log1p(f[f"F1_r{rad}_counts_excl1e-3"])))
            tot, byT, minL = merge_stats(cs, TM)
            f["merge_pairs_T<=%d" % TM] = tot; f["merge_pairs_by_T"] = byT; f["shortest_merge_L"] = minL
            feats[key] = f
            print(name, {k: v for k, v in f.items() if k not in ("merge_pairs_by_T",)}, flush=True)
    del z
    report = {}
    featnames = ["F1_r0.05", "F1_r0.02", "F1_r0.1", "F1_r0.05_excl1e-3", "min_mod", "dist_to_34_circle",
                 "atom_weight_mean", "merge_pairs_T<=%d" % TM, "shortest_merge_L", "degree"]
    for f in feats.values():
        f["atom_weight_mean"] = float(np.mean(f["atom_weight"]))
    for setname, S in (("P1", TESTP1), ("P2", TESTP2)):
        th = [t for _, _, t in S]
        rows = {}
        for fn in featnames:
            v = [feats[tuple(cs)][fn] for _, cs, _ in S]
            rho, p_up, p_down = perm_p(v, th)
            rows[fn] = dict(rho=round(rho, 3), p_one_sided_positive=p_up, p_one_sided_negative=p_down)
        report[setname] = rows
        print(setname)
        for fn, r in rows.items():
            print(f"   {fn:28s} rho={r['rho']:+.3f}  p(rho>=obs)={r['p_one_sided_positive']:.4f}  "
                  f"p(rho<=obs)={r['p_one_sided_negative']:.4f}")
    pr = report["P1"]["F1_r0.05"]
    verdict = "PASS" if (pr["rho"] > 0 and pr["p_one_sided_positive"] < 0.05) else "FAIL"
    print("PRE-REGISTERED (P1, F1 at r = 0.05):", verdict, pr)
    json.dump(dict(features={str(k): v for k, v in feats.items()}, report=report, verdict=verdict),
              open(os.path.join(DATA, f"e508_test_T{TMAX}.json"), "w"), indent=1, default=str)


# ---------------------------------------------------------------- exploratory probe: holes at algebraic points
def three_adic_type(cs):
    """crude 3-adic type of a monic integer polynomial cs (high->low): 'eisenstein' (all lower coeffs = 0 mod 3,
    constant exactly divisible by 3), 'admissible' (certified Z_3 root = 2 mod 3), 'other'."""
    low = cs[1:]
    if all(c % 3 == 0 for c in low) and cs[-1] % 9 != 0:
        return "eisenstein"
    h = hensel_admissible(list(cs))
    return "admissible" if h else "other"


def cmd_probe(TMAX):
    """For every irreducible monic quadratic x^2 + b x + c with |b| <= 6, 1 <= |c| <= 12 and non-real roots with
    1.15 < |s| < 2.6 (the dense band): count Z_T roots (atom at s removed, 1e-5) within r = 0.01, 0.03 of s."""
    z = load_roots(TMAX)
    rows = []
    for b in range(-6, 7):
        for c in range(-12, 13):
            if c == 0 or b * b - 4 * c >= 0:
                continue
            s_ = complex(-b / 2, math.sqrt(4 * c - b * b) / 2)
            if not (1.15 < abs(s_) < 2.6):
                continue
            box = (np.abs(z.real - s_.real) < 0.031) & (np.abs(z.imag - s_.imag) < 0.031)
            zz = z[box]
            dz = np.abs(zz - s_)
            atom = int((dz < 1e-5).sum())
            n01 = int(((dz < 0.01) & (dz >= 1e-5)).sum()); n03 = int(((dz < 0.03) & (dz >= 1e-5)).sum())
            gap = float(dz[dz >= 1e-5].min()) if (dz >= 1e-5).any() else 0.031
            # background: mean count in 0.03-discs at 8 points on the circle |z - s| = 0.1
            bg = []
            for k in range(8):
                q = s_ + 0.1 * np.exp(2j * np.pi * k / 8)
                bx = (np.abs(z.real - q.real) < 0.031) & (np.abs(z.imag - q.imag) < 0.031)
                bg.append(int((np.abs(z[bx] - q) < 0.03).sum()))
            rows.append(dict(poly=f"x^2{b:+d}x{c:+d}", s=f"{s_.real:.3f}{s_.imag:+.3f}i", mod=round(abs(s_), 3),
                             type=three_adic_type([1, b, c]), atom=atom, n_r001=n01, n_r003=n03,
                             nearest_other=round(gap, 5), bg_r003_mean=float(np.mean(bg)),
                             ratio=float(n03 / max(np.mean(bg), 1e-9))))
    rows.sort(key=lambda r: r["ratio"])
    for r in rows:
        print(r)
    summ = {}
    for t in ("eisenstein", "admissible", "other"):
        rr = [r["ratio"] for r in rows if r["type"] == t]
        at = [r["atom"] for r in rows if r["type"] == t]
        if rr:
            summ[t] = dict(n=len(rr), median_ratio=float(np.median(rr)), min_ratio=float(min(rr)),
                           max_ratio=float(max(rr)), frac_ratio_below_03=float(np.mean(np.array(rr) < 0.3)),
                           frac_atoms_present=float(np.mean(np.array(at) > 0)))
    print(summ)
    json.dump(dict(rows=rows, summary=summ), open(os.path.join(DATA, f"e508_probe_T{TMAX}.json"), "w"), indent=1)


def cmd_admstats(TA):
    """admissible vs all factor roots (total <= TA): radial fraction, inner radius by sector, real ranges; two
    separate density panels (the one-colour overlay saturates)."""
    za = np.load(os.path.join(SCR, f"adm_roots_{TA}.npy")); zall = np.load(os.path.join(SCR, f"fac_roots_{TA}.npy"))
    # non-admissible = all minus admissible (as multisets of distinct-factor roots): rebuild by matching keys
    ka = np.unique(keyset(za, 1e-7)); kall = keyset(zall, 1e-7)
    zn = zall[~np.isin(kall, ka)]
    out = dict(n_adm=int(len(za)), n_nonadm=int(len(zn)))
    bins = np.array([0.75, 0.9, 1.0, 1.2, 1.5, 1.732, 2.0, 2.5, 3.0, 3.34, 4.0])
    ha, _ = np.histogram(np.abs(za), bins); hn, _ = np.histogram(np.abs(zn), bins)
    out["radial_frac_admissible"] = [(f"{bins[k]}-{bins[k+1]}", round(float(ha[k] / max(ha[k] + hn[k], 1)), 3),
                                      int(ha[k] + hn[k])) for k in range(len(bins) - 1)]
    for name, zz in (("adm", za), ("nonadm", zn)):
        nr = zz[np.abs(zz.imag) > 1e-6]
        sec = np.clip((np.abs(np.angle(nr)) / np.pi * 12).astype(int), 0, 11)
        out[f"r_in_nonreal_15deg_{name}"] = [round(float(np.abs(nr[sec == k]).min()), 4) if (sec == k).any() else None
                                             for k in range(12)]
        out[f"r_out_nonreal_15deg_{name}"] = [round(float(np.abs(nr[sec == k]).max()), 4) if (sec == k).any() else None
                                              for k in range(12)]
        re = zz[np.abs(zz.imag) <= 1e-6].real
        out[f"real_{name}"] = dict(pos_min=float(re[re > 0].min()), pos_max=float(re[re > 0].max()),
                                   neg_max=float(re[re < 0].max()), neg_min=float(re[re < 0].min()))
    # inversion: admissible set mapped by s -> 3/s: fraction landing on admissible points
    q = 3 / za
    out["frac_3/s_of_adm_is_adm"] = float(match_frac(za, q, 1e-5).mean())
    out["frac_3/s_of_adm_is_any_factor_root"] = float(match_frac(zall, q, 1e-5).mean())
    print(json.dumps(out, indent=1))
    json.dump(out, open(os.path.join(DATA, f"e508_admstats_T{TA}.json"), "w"), indent=1)
    circ = [(0.75, ORANGE), (1.0, (102, 102, 102)), (math.sqrt(3), (160, 160, 160)), (4.0, ORANGE)]
    render(za, (-4.3, 4.3, -3.3, 3.3), os.path.join(FIGS, f"e508_admissible_T{TA}_adm.png"),
           f"Roots of irreducible factors of D (total <= {TA}) that have a Z_3 root = 2 mod 3 ('admissible'); log-density",
           px=1200, circles=circ)
    render(zn, (-4.3, 4.3, -3.3, 3.3), os.path.join(FIGS, f"e508_admissible_T{TA}_nonadm.png"),
           f"Roots of irreducible factors of D (total <= {TA}) with NO Z_3 root = 2 mod 3; log-density",
           px=1200, circles=circ)


if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd == "roots":
        cmd_roots(int(sys.argv[2]))
    elif cmd == "figs":
        cmd_figs(int(sys.argv[2]))
    elif cmd == "sym":
        cmd_sym(int(sys.argv[2]))
    elif cmd == "families":
        cmd_families()
    elif cmd == "admissible":
        cmd_admissible(int(sys.argv[2]))
    elif cmd == "stats":
        cmd_stats(int(sys.argv[2]), int(sys.argv[3]) if len(sys.argv) > 3 else None)
    elif cmd == "admstats":
        cmd_admstats(int(sys.argv[2]))
    elif cmd == "probe":
        cmd_probe(int(sys.argv[2]))
    elif cmd == "test":
        cmd_test(int(sys.argv[2]))
