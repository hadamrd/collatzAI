"""e544: the two-variable collision geometry behind the R5 / shell-2 transposition (I103; drafts_two_variable.md).

Setting.  Put t in place of the 3 in W(u) = sum_{i<L} t^i x^{T - S_{i+1}} and work in the 2-torus with coordinates
X = t/x, Y = 1/x (Chapter IV: weight X per R step, Y per U step; the physical parameter g is the line t = 3,
i.e. the subtorus l = {X = 3Y}).  The Klein group V = {id, swap, rev, tau} acts on paths (swap R<->U = "path
complement", rev = word reversal, tau = rev o swap = mirror) and on the torus by
    swap: (X, Y) -> (Y, X),   rev: (X, Y) -> (1/X, 1/Y),   tau: (X, Y) -> (1/Y, 1/X)
    [in (x, t): swap (x, t) -> (x/t, 1/t);  rev (x, t) -> (1/x, 1/t);  tau (x, t) -> (t/x, t)],
with Pi_{sigma p} = monomial * Pi_p o sigma.  Only tau preserves l; swap and rev send l to l' = {Y = 3X} (t = 1/3).
For an irreducible curve C = V(A) in the torus, M(C) = {pairs with A | Pi_u - Pi_v}; M(sigma C) = sigma M(C) exactly,
and M(P) contains M(C) for P on C.  A point P is "C-saturated to T0" if M(P) = M(C) for totals <= T0.
R5 and shell-2 lie on C1 = V(1 + X + Y + XY + XY^2) and swap(C1) = V(1 + X + Y + XY + X^2 Y): the cell diagram
of the smallest R5 merge (1,1,4)|(3,2,1) and its transpose.  If both are saturated the tables transpose.

Checks (printed; every identity is exact, integers only).
  sym:    Pi symmetries (swap, rev, tau) and the two-variable Lemma IV.1.2
          W_u - W_v = x^{T-1} (x-1)/(t-1) (Pi_u - Pi_v)(t/x, 1/x) on random pairs (sympy, exact).
  r5:     point tables at R5, shell-2, R5^rev = x^3+x^2+4x+3, R5^tau = x^3+3x^2+12x+9; curve tables on C1, swap C1,
          rev C1 (Kronecker substitution t = 2^B with a proven coefficient bound, so curve tests are exact);
          class-by-class: which map sends R5 merge classes onto which point's classes (T <= TC).
  orbits: enumerate cell polynomials of path pairs with T <= 7, irreducible factors C, physical points l n C,
          saturation of each point to T0, and the predicted partners (equal / transposed tables).
  pairs:  e543-style exact tables T <= TB for selected predicted pairs plus wrong variants that must fail.
Results (2027-01-02, system python, run_capped --mem=3 --rss=3 --cores=1).
  sym: 0 failures for swap/rev/tau on Pi, Lemma IV.1.2 in two variables, D_rev = t^{L-2} x^T D(1/x,1/t),
    (x-t) D_swap = t^{T-1}(1-x) D(x/t,1/t); wrong variants fail (300/300, 217/217 nonzero cases).
  r5 20 13: 1,364,124 merges at each of R5, shell-2, x^3+x^2+4x+3, x^3+3x^2+12x+9; point table = curve table at all
    four (saturated, T <= 20); shell-2 = transpose R5 and x^3+x^2+4x+3 = R5 (NEW) with 0 violations; classes T <= 13:
    swap/rev/tau map the 1475 R5 classes onto shell-2 / x^3+x^2+4x+3 / x^3+3x^2+12x+9 classes, swap -> x^3+x^2+4x+3
    matches 0 (CORRECTION to the Chapter IV referee's identification).
  scan 2 -1,0,1 12: no non-trivial quadratic pair.  scan 3 0,1 12: 12 + 12 non-trivial matches = 3 Klein orbits,
    every match saturated on both sides, every non-match unsaturated on one side.
  ADM=1 scan 3 -1,0,1 12 (19,683 lifts, both points admissible): the only nonempty pair is R5 <-> shell-2 (swap, match,
    saturated); 763 admissible swap pairs and all 24 admissible rev pairs have no merges at T <= 12.
  sat 19: orbit 1+X^2+X^2Y (x^3+9x+9, x^3+x+3, x^3+x^2+9, x^3+3x^2+3) saturated to 19; orbit 1+X+X^2Y breaks at 13/14;
    E1 at 11, x^2+3x+3 at 7 (torsion coset Phi_6(XY)), D4 at 14, x^4+3x^3+9x^2+27 at 18.
  pairs 18: predicted pairs hold exactly while both sides are saturated and break (in the direction of Theorem 4)
    when one is not; wrong lifts / nearby polynomials / wrong relation fail (91-100 bad grades).
Usage: python e544_two_variable_symmetry.py sym | r5 TB TC | orbits T0 [Tmax] | pairs TB | extra f A TB | [ADM=1] scan d digits T0 | sat TB F1 F2 ...
"""
import sys, random, itertools
from collections import defaultdict
import sympy as sp

X, Y, x, t = sp.symbols('X Y x t')


# ------------------------------------------------------------------ words, paths, vertex sums
def comp_to_path(u):
    s = []
    for a in u: s += [0] * (a - 1) + [1]
    return tuple(s[:-1])                       # 1 = R, 0 = U


def path_to_comp(p):
    u, run = [], 0
    for b in tuple(p) + (1,):
        run += 1
        if b: u.append(run); run = 0
    return tuple(u)


def swap(p): return tuple(1 - b for b in p)
def rev(p): return tuple(reversed(p))
def tau(p): return rev(swap(p))


MAPS = {'swap': swap, 'rev': rev, 'tau': tau}


def Pi(p):
    N = Z = 0; out = X ** 0
    for b in p:
        if b: N += 1
        else: Z += 1
        out += X ** N * Y ** Z
    return sp.expand(out)


def W2(u):
    T = sum(u); S = 0; out = 0
    for i, a in enumerate(u):
        S += a; out += t ** i * x ** (T - S)
    return sp.expand(out)


def sym_check(n=300, seed=1):
    rnd = random.Random(seed); bad = defaultdict(int)
    for _ in range(n):
        T = rnd.randint(2, 12)
        p = tuple(rnd.randint(0, 1) for _ in range(T - 1))
        a, b = sum(p), len(p) - sum(p)
        P = Pi(p)
        if sp.expand(Pi(swap(p)) - P.subs({X: Y, Y: X}, simultaneous=True)) != 0: bad['swap'] += 1
        if sp.expand(Pi(rev(p)) - sp.expand(X ** a * Y ** b * P.subs({X: 1 / X, Y: 1 / Y}, simultaneous=True))) != 0:
            bad['rev'] += 1
        if sp.expand(Pi(tau(p)) - sp.expand(X ** b * Y ** a * P.subs({X: 1 / Y, Y: 1 / X}, simultaneous=True))) != 0:
            bad['tau'] += 1
        # wrong variant: rev acting as (X, Y) -> (1/Y, 1/X) must fail in general
        if sp.expand(Pi(rev(p)) - sp.expand(X ** a * Y ** b * P.subs({X: 1 / Y, Y: 1 / X}, simultaneous=True))) != 0:
            bad['wrong_rev_as_tau'] += 1
        q = list(p); rnd.shuffle(q); q = tuple(q)               # same content
        u, v = path_to_comp(p), path_to_comp(q)
        lhs = W2(u) - W2(v)
        rhs = x ** (T - 1) * (x - 1) / (t - 1) * (P - Pi(q)).subs({X: t / x, Y: 1 / x}, simultaneous=True)
        if sp.simplify(lhs - rhs) != 0: bad['lemma_IV12_2var'] += 1
        # D-level forms: word reversal and path complement (swap) act on D(x, t) = W_u - W_v by monomial maps
        L = len(u)
        ur, vr = path_to_comp(rev(p)), path_to_comp(rev(q))
        us, vs = path_to_comp(swap(p)), path_to_comp(swap(q))
        if sp.simplify(W2(ur) - W2(vr) - t ** (L - 2) * x ** T * lhs.subs({x: 1 / x, t: 1 / t}, simultaneous=True)) != 0:
            bad['D_rev'] += 1
        if sp.simplify((W2(us) - W2(vs)) * (x - t) - t ** (T - 1) * (1 - x) * lhs.subs({x: x / t, t: 1 / t},
                                                                                         simultaneous=True)) != 0:
            bad['D_swap'] += 1
        if sp.simplify(W2(ur) - W2(vr) - t ** (L - 1) * x ** T * lhs.subs({x: 1 / x, t: 1 / t}, simultaneous=True)) != 0:
            bad['wrong_D_rev_exponent_L-1'] += 1
    print('sym: %d random paths; failures %s (wrong_* must be > 0)' % (n, dict(bad)), flush=True)


# ------------------------------------------------------------------ cell polynomial <-> (x, t) polynomial <-> point
def cell_poly(p, q):
    return sp.factor_terms(sp.cancel((Pi(p) - Pi(q)) / (X - Y)))


def A_to_F(A):
    """F(x, t) = x^d A(t/x, 1/x), d = total degree of A; primitive, positive leading coefficient in x."""
    A = sp.Poly(sp.expand(A), X, Y); d = A.total_degree()
    F = sp.Poly(sp.expand(x ** d * A.as_expr().subs({X: t / x, Y: 1 / x}, simultaneous=True)), x, t)
    F = sp.Poly(sp.primitive(F.as_expr())[1], x, t)
    if F.LC() < 0: F = -F
    return F


def sigma_A(A, name):
    A = sp.Poly(sp.expand(A), X, Y); a, b = A.degree(X), A.degree(Y)
    e = A.as_expr()
    if name == 'swap': r = e.subs({X: Y, Y: X}, simultaneous=True)
    elif name == 'rev': r = X ** a * Y ** b * e.subs({X: 1 / X, Y: 1 / Y}, simultaneous=True)
    elif name == 'tau': r = X ** b * Y ** a * e.subs({X: 1 / Y, Y: 1 / X}, simultaneous=True)
    else: r = e
    r = sp.expand(r)
    # strip monomial content
    P = sp.Poly(r, X, Y); mons = P.monoms()
    mx, my = min(m[0] for m in mons), min(m[1] for m in mons)
    return sp.expand(r / (X ** mx * Y ** my))


def F_to_coeffs(F):
    """F monic-up-to-constant in x: returns (lc(t) coefficients, [m_0(t),...,m_{d-1}(t)]) as lists of ints (t-poly)."""
    F = sp.Poly(F, x, t) if not isinstance(F, sp.Poly) else F
    d = F.degree(x)
    cs = []
    for k in range(d + 1):
        ck = sp.Poly(F.as_expr().coeff(x, k), t)
        cs.append([int(c) for c in reversed(ck.all_coeffs())] if not ck.is_zero else [0])
    return cs[d], cs[:d]


def ev(cl, t0):
    return sum(c * t0 ** i for i, c in enumerate(cl))


def l1(cl): return sum(abs(c) for c in cl)


def pmul(p, q):
    out = [0] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        if a:
            for j, b in enumerate(q): out[i + j] += a * b
    return out


# ------------------------------------------------------------------ exact graded merge tables
def tables(lc, ms, t0, TB, keep_classes=0):
    """Graded off-diagonal merge tables c[T][(L,E)] = sum over classes of c(c-1), for the ring
    Z[h]/(f~), h = lc*g, f~ monic: lc^(d-1) f(h/lc).  lc, ms are integers (t already specialised to t0).
    Words of total T are built from total T-1 by 'new letter 1' (bit 1) or 'last letter + 1' (bit 0).
    V(u) = lc^T W(u).  keep_classes > 0: also return the classes (as word lists) for T <= keep_classes."""
    d = len(ms)
    mt = [ms[i] * lc ** (d - 1 - i) for i in range(d)]        # monic in h

    def mulh(v):
        top = v[-1]
        return tuple(([0] + list(v[:-1]))[i] - top * mt[i] for i in range(d))

    def addc(v, c): return (v[0] + c,) + v[1:]
    zero = (0,) * d
    states = {(1, addc(zero, lc)): 1}                           # T = 1: u = (1), V = lc * 1
    words = {(1, addc(zero, lc)): [(1,)]} if keep_classes else None
    out, cls_out = {}, {}
    T = 1
    while True:
        row = defaultdict(int)
        for (Lw, V), c in states.items():
            if c > 1: row[(Lw, T - Lw)] += c * (c - 1)
        out[T] = dict(row)
        if keep_classes and T <= keep_classes:
            cls_out[T] = [sorted(ws) for ws in words.values() if len(ws) > 1]
        if T == TB: break
        nxt = defaultdict(int); nw = defaultdict(list) if (keep_classes and T + 1 <= keep_classes) else None
        aT, aT1 = lc ** T, lc ** (T + 1)
        for (Lw, V), c in states.items():
            k1 = (Lw + 1, addc(mulh(V), aT1 * t0 ** Lw))
            k0 = (Lw, addc(mulh(addc(V, -aT * t0 ** (Lw - 1))), aT1 * t0 ** (Lw - 1)))
            nxt[k1] += c; nxt[k0] += c
            if nw is not None:
                for w in words[(Lw, V)]:
                    nw[k1].append(w + (1,)); nw[k0].append(w[:-1] + (w[-1] + 1,))
        states = nxt
        if nw is not None: words = nw
        T += 1
    return (out, cls_out) if keep_classes else out


def point_tables(f, TB, **kw):
    """f: monic-or-not integer polynomial in x (sympy expr)."""
    P = sp.Poly(f, x); cs = [int(c) for c in reversed(P.all_coeffs())]
    return tables(cs[-1], cs[:-1], 3, TB, **kw)


def curve_tables(F, TB, **kw):
    """Exact curve-generic tables: Kronecker substitution t = N = 2^B, B from the bound
    ||V_u - V_v|| <= 2 T max(||lc||_1, c~)^T with c~ = 1 + max ||m~_i||_1 (l1 norms of t-polynomials)."""
    lcp, msp = F_to_coeffs(F)
    d = len(msp)
    lcpow = [[1]]
    for _ in range(d): lcpow.append(pmul(lcpow[-1], lcp))
    mtp = [pmul(msp[i], lcpow[d - 1 - i]) for i in range(d)]
    ct = 1 + max(l1(m) for m in mtp)
    bound = 2 * TB * max(l1(lcp), ct) ** TB
    # t^L enters with L <= T: the value of a t-polynomial of degree D with coefficients |c| < N/2 at N determines it
    N = 1 << (bound.bit_length() + 2)
    return tables(ev(lcp, N), [ev(m, N) for m in msp], N, TB, **kw)


def transpose(tab):
    return {T: {(E + 1, L - 1): c for (L, E), c in row.items()} for T, row in tab.items()}


def cmp(ta, tb, TB):
    """number of grades (over T <= TB) where the tables differ, and first differences."""
    bad = []
    for T in range(1, TB + 1):
        a, b = ta.get(T, {}), tb.get(T, {})
        for g in set(a) | set(b):
            if a.get(g, 0) != b.get(g, 0): bad.append((T, g, a.get(g, 0), b.get(g, 0)))
    return bad


def tot(tab, TB): return sum(sum(tab[T].values()) for T in range(1, TB + 1))


def f_of(A):
    """physical polynomial of the curve V(A): g^{deg} A(3/g, 1/g) as a primitive integer polynomial in x."""
    F = A_to_F(A)
    f = sp.Poly(F.as_expr().subs(t, 3), x)
    return sp.Poly(sp.primitive(f.as_expr())[1], x)


# ------------------------------------------------------------------ R5 / shell-2
A1 = 1 + X + Y + X * Y + X * Y ** 2
R5, SH2, R5REV, R5TAU = (x**3 + 4*x**2 + 3*x + 3, x**3 + 4*x**2 + 3*x + 9, x**3 + x**2 + 4*x + 3,
                         x**3 + 3*x**2 + 12*x + 9)


def r5(TB, TC):
    print('cell polynomial of (1,1,4)|(3,2,1):', cell_poly(comp_to_path((3, 2, 1)), comp_to_path((1, 1, 4))))
    for nm in ('id', 'swap', 'rev', 'tau'):
        Ai = sigma_A(A1, nm)
        print('  %-4s A = %-28s F(x,t) = %-34s f = F(x,3) = %s' % (nm, Ai, A_to_F(Ai).as_expr(), f_of(Ai).as_expr()))
    for f in (R5, SH2):
        print('  ', f, 'irreducible:', sp.Poly(f, x).is_irreducible, 'disc', sp.discriminant(f, x),
              'roots mod 3:', [r for r in range(3) if sp.Poly(f, x).eval(r) % 3 == 0],
              'f\'(2) mod 3 =', sp.diff(f, x).subs(x, 2) % 3)
    pt = {n: point_tables(f, TB) for n, f in (('R5', R5), ('SH2', SH2), ('R5rev', R5REV), ('R5tau', R5TAU))}
    cv = {n: curve_tables(A_to_F(sigma_A(A1, n)), TB) for n in ('id', 'swap', 'rev', 'tau')}
    print('T <= %d: merges R5 %d, shell-2 %d, R5rev %d, R5tau %d' % (TB, tot(pt['R5'], TB), tot(pt['SH2'], TB),
                                                                    tot(pt['R5rev'], TB), tot(pt['R5tau'], TB)))
    print('  [theorem] curve: swapC = transpose(C):', len(cmp(cv['swap'], transpose(cv['id']), TB)),
          ' revC = C:', len(cmp(cv['rev'], cv['id'], TB)), ' tauC = transpose(C):',
          len(cmp(cv['tau'], transpose(cv['id']), TB)), '(all must be 0)')
    print('  [saturation] R5 = C1:', len(cmp(pt['R5'], cv['id'], TB)), ' shell-2 = swapC1:',
          len(cmp(pt['SH2'], cv['swap'], TB)), ' R5rev = revC1:', len(cmp(pt['R5rev'], cv['rev'], TB)),
          ' R5tau = tauC1:', len(cmp(pt['R5tau'], cv['tau'], TB)))
    print('  [prediction] shell-2 = transpose R5:', len(cmp(pt['SH2'], transpose(pt['R5']), TB)),
          ' R5rev = R5 (equal, NEW):', len(cmp(pt['R5rev'], pt['R5'], TB)))
    print('  [wrong] R5 = transpose R5 (must fail):', len(cmp(pt['R5'], transpose(pt['R5']), TB)),
          ' shell-2 = R5 (must fail):', len(cmp(pt['SH2'], pt['R5'], TB)))
    # class-by-class, T <= TC
    _, c1 = point_tables(R5, TC, keep_classes=TC)
    cls = {}
    for n, f in (('SH2', SH2), ('R5rev', R5REV), ('R5tau', R5TAU)):
        _, cls[n] = point_tables(f, TC, keep_classes=TC)
    for mname, target in (('swap', 'SH2'), ('rev', 'R5rev'), ('tau', 'R5tau'), ('swap', 'R5rev'), ('rev', 'SH2')):
        m = MAPS[mname]; ok = 0; bad = 0
        for T in range(1, TC + 1):
            tgt = {tuple(c) for c in cls[target][T]}
            img = {tuple(sorted(path_to_comp(m(comp_to_path(w))) for w in c)) for c in c1[T]}
            ok += len(img & tgt); bad += len(img - tgt) + len(tgt - img)
        print('  classes T <= %d: %-4s(R5 classes) vs %-5s classes: %d matched, %d unmatched' % (TC, mname, target, ok, bad))


# ------------------------------------------------------------------ orbit enumeration / saturation survey
def curves_upto(Tmax):
    """irreducible non-monomial factors of cell polynomials of path pairs (distinct first and last steps), T <= Tmax."""
    seen = {}
    for n in range(2, Tmax):                      # path length n = T - 1
        for p in itertools.product((0, 1), repeat=n):
            for q in itertools.product((0, 1), repeat=n):
                if p >= q or sum(p) != sum(q) or p[0] == q[0] or p[-1] == q[-1]: continue
                A = sp.expand(cell_poly(p, q))
                if A == 0: continue
                for fac, _ in sp.factor_list(A, X, Y)[1]:
                    P = sp.Poly(fac, X, Y)
                    if len(P.monoms()) < 2: continue
                    key = sp.expand(sp.primitive(fac)[1])
                    if sp.Poly(key, X, Y).LC() < 0: key = -key
                    seen.setdefault(key, (path_to_comp(p), path_to_comp(q)))
    return seen


def canon(A):
    A = sp.expand(sp.primitive(sp.expand(A))[1])
    return -A if sp.Poly(A, X, Y).LC() < 0 else A


def orbits(T0, Tmax=7):
    cur = curves_upto(Tmax)
    print('curves from pairs with T <= %d: %d' % (Tmax, len(cur)), flush=True)
    done = set(); rows = []
    for A, ex in sorted(cur.items(), key=lambda kv: (sp.Poly(kv[0], X, Y).total_degree(), str(kv[0]))):
        if A in done: continue
        orb = {nm: canon(sigma_A(A, nm)) for nm in ('id', 'swap', 'rev', 'tau')}
        done |= set(orb.values())
        info = {}
        for nm, Ai in orb.items():
            F = A_to_F(Ai)
            cvt = curve_tables(F, T0)
            f = sp.Poly(F.as_expr().subs(t, 3), x)
            pts = []
            for h, _ in sp.factor_list(f.as_expr())[1]:
                hp = sp.Poly(h, x)
                if hp.degree() < 1: continue
                if hp.degree() == 1 and hp.eval(0) == 0: continue      # g = 0 is not a point of the torus
                ptt = point_tables(h, T0)
                pts.append((str(h), hp.degree(), len(cmp(ptt, cvt, T0)), tot(ptt, T0), tot(cvt, T0)))
            info[nm] = (str(Ai), str(F.as_expr()), pts)
        rows.append((ex, info))
        print('orbit of', A, ' (example pair %s|%s)' % ex)
        for nm in ('id', 'swap', 'rev', 'tau'):
            Ai, F, pts = info[nm]
            print('   %-4s A=%-30s F=%-36s points:' % (nm, Ai, F),
                  '; '.join('%s [deg %d, sat-diff %d, merges pt %d / curve %d]' % p for p in pts), flush=True)
    return rows


# ------------------------------------------------------------------ predicted pairs with wrong variants
def pairs(TB):
    tests = [
        # (label, f, g, relation) ; relation 'T' = tables of g are the transpose of f's, 'E' = equal
        ('R5 -> shell-2 (swap, e543)', R5, SH2, 'T'),
        ('R5 -> x^3+x^2+4x+3 (rev, NEW)', R5, R5REV, 'E'),
    ]
    extra = [l.split('|') for l in PRED]
    for lab, fs, gs, rel in extra:
        tests.append((lab, sp.sympify(fs, locals={'x': x}), sp.sympify(gs, locals={'x': x}), rel))
    for lab, f, g, rel in tests:
        ta, tb = point_tables(f, TB), point_tables(g, TB)
        ref = transpose(ta) if rel == 'T' else ta
        bad = cmp(tb, ref, TB)
        print('%-58s %-26s %-26s %s: merges %d / %d, violations %d, grades with partner < prediction %d %s' %
              (lab, f, g, rel, tot(ta, TB), tot(tb, TB), len(bad), geq(tb, ref, TB), bad[:2]), flush=True)


PRED = [            # from the orbit survey (orbits 12 7); format 'label|f|g|T or E'; the last ones are WRONG variants
    'cubic orbit X^2Y+X+1: id -> rev (E)|x**3+3*x**2+9|x**3+3*x+9|E',
    'cubic orbit X^2Y+X+1: id -> swap (T)|x**3+3*x**2+9|x**3+x**2+3|T',
    'cubic orbit X^2Y+X+1: swap -> tau (E; overlap root t^3+t^2+3)|x**3+x**2+3|x**3+3*x+3|E',
    'cubic orbit X^2Y+X^2+1: id -> rev (E)|x**3+9*x+9|x**3+x**2+9|E',
    'cubic orbit X^2Y+X^2+1: id -> swap (T)|x**3+9*x+9|x**3+x+3|T',
    'quartic orbit X^2Y^2+X+1: id -> rev (E)|x**4+3*x**3+9|x**4+3*x+9|E',
    'quartic orbit X^2Y^2+X+1: id -> swap (T)|x**4+3*x**3+9|x**4+x**3+9|T',
    'quartic orbit X^2Y^2+X^2Y+X*Y+1: id -> rev (E)|x**4+3*x**2+9*x+9|x**4+x**3+3*x**2+9|E',
    'quartic orbit X^3Y+X^2+X+1: id -> swap (T)|x**4+3*x**3+9*x**2+27|x**4+x**3+x**2+3|T',
    'UNSATURATED: D4 -> rev partner (predicted only >=)|x**3+x**2-3|x**3-3*x-3|E',
    'UNSATURATED: E1 -> swap partner x^2+3x+3 (only >=)|x**2+x+3|x**2+3*x+3|T',
    'WRONG lift (the literal hint x^3+4x^2+tx+t): R5 -> x^3+12x^2+3x+9|x**3+4*x**2+3*x+3|x**3+12*x**2+3*x+9|T',
    'WRONG lift (t-free digits): R5 -> x^3+12x^2+27x+81|x**3+4*x**2+3*x+3|x**3+12*x**2+27*x+81|T',
    'WRONG nearby: R5 -> shell-2 + 1|x**3+4*x**2+3*x+3|x**3+4*x**2+3*x+10|T',
    'WRONG nearby: R5 -> x^3+4x^2+3x+6|x**3+4*x**2+3*x+3|x**3+4*x**2+3*x+6|T',
    'WRONG relation: R5 -> x^3+x^2+4x+3 transposed|x**3+4*x**2+3*x+3|x**3+x**2+4*x+3|T',
    'WRONG relation: x^3+3x^2+9 -> x^3+3x+9 transposed|x**3+3*x**2+9|x**3+3*x+9|T',
    'WRONG nearby: x^3+3x^2+9 -> x^3+3x+6|x**3+3*x**2+9|x**3+3*x+6|E',
]


def geq(ta, tb, TB):
    """gradewise ta >= tb ?  returns number of grades with ta < tb."""
    return sum(1 for T in range(1, TB + 1) for g in set(ta.get(T, {})) | set(tb.get(T, {}))
               if ta.get(T, {}).get(g, 0) < tb.get(T, {}).get(g, 0))


def extra(fs, As, TB, nshow=6):
    """merged pairs at the point f that are NOT merged on the curve V(A): factor their cell polynomials and report the
    factors vanishing at the point (the other curves through P)."""
    f = sp.sympify(fs, locals={'x': x}); A = sp.sympify(As, locals={'X': X, 'Y': Y})
    _, cp = point_tables(f, TB, keep_classes=TB)
    _, cc = curve_tables(A_to_F(A), TB, keep_classes=TB)
    g = sp.Symbol('g')
    found = defaultdict(list)
    for T in range(1, TB + 1):
        curve_pairs = {(a, b) for c in cc[T] for a in c for b in c if a < b}
        for c in cp[T]:
            for a in c:
                for b in c:
                    if a < b and (a, b) not in curve_pairs:
                        H = cell_poly(comp_to_path(a), comp_to_path(b))
                        for fac, _ in sp.factor_list(H, X, Y)[1]:
                            if len(sp.Poly(fac, X, Y).monoms()) < 2: continue
                            r = sp.rem(sp.Poly(sp.expand(fs_sub(fac)), g), sp.Poly(f.subs(x, g), g))
                            if r.is_zero: found[canon(fac)].append((T, a, b))
    print('point', f, 'curve', A, ': extra merges (not on the curve) by the other factor through P:')
    for fac, lst in sorted(found.items(), key=lambda kv: kv[1][0][0]):
        print('   %-40s f-slice %-30s count %d, first %s' % (fac, f_of(fac).as_expr(), len(lst), lst[:2]))


def fs_sub(fac):
    """g^k * fac(3/g, 1/g) as a polynomial in g."""
    g = sp.Symbol('g'); P = sp.Poly(fac, X, Y); k = P.total_degree()
    return sp.expand(g ** k * fac.subs({X: 3 / g, Y: 1 / g}, simultaneous=True))


# ------------------------------------------------------------------ scan over digit lifts F(x, t) (total degree <= d)
def F_sigma(F, name):
    """swap: t^d F(x/t, 1/t) (digit reversal of every coefficient); rev: x^d t^e F(1/x, 1/t) (needs c_0 a monomial)."""
    F = sp.Poly(F, x, t); d = F.degree(x); e = F.as_expr()
    if name == 'swap':
        r = sp.expand(t ** d * e.subs({x: x / t, t: 1 / t}, simultaneous=True))
    elif name == 'rev':
        r = sp.expand(x ** d * e.subs({x: 1 / x, t: 1 / t}, simultaneous=True))
        P = sp.Poly(sp.together(r).as_numer_denom()[0], x, t); r = P.as_expr()
        P = sp.Poly(r, x, t); mt = min(m[1] for m in P.monoms()); r = sp.expand(r / t ** mt)
    R = sp.Poly(r, x, t)
    if R.degree(x) != d or sp.Poly(R.as_expr().coeff(x, d), t).degree() != 0: return None       # not monic
    lc = int(R.as_expr().coeff(x, d))
    return sp.expand(R.as_expr() / lc) if abs(lc) == 1 else None


import os
ADM = os.environ.get('ADM') == '1'


def adm(f):
    """f has a simple root = 2 mod 3 (hence exactly one root in Z_3 congruent to 2, by Hensel)."""
    return sp.expand(f).subs(x, 2) % 3 == 0 and sp.diff(f, x).subs(x, 2) % 3 != 0


def scan(d, digits, T0):
    digits = [int(c) for c in digits.split(',')]
    slots = [(k, i) for k in range(d) for i in range(d - k + 1)]          # coefficient of t^i x^k, i + k <= d
    res = defaultdict(int); hits = []
    seen = set()
    for vals in itertools.product(digits, repeat=len(slots)):
        F = x ** d + sum(v * t ** i * x ** k for (k, i), v in zip(slots, vals))
        if sp.expand(F.subs(x, 0)) == 0: continue                          # x | F
        f = sp.expand(F.subs(t, 3))
        if not sp.Poly(f, x).is_irreducible: res['f reducible'] += 1; continue
        for nm in ('swap', 'rev'):
            G = F_sigma(F, nm)
            if G is None: res[nm + ': partner not monic'] += 1; continue
            gpt = sp.expand(G.subs(t, 3))
            if not sp.Poly(gpt, x).is_irreducible: res[nm + ': partner reducible'] += 1; continue
            key = (nm, str(f), str(gpt))
            if key in seen: continue
            if ADM and not (adm(f) and adm(gpt)): res[nm + ': not both admissible'] += 1; continue
            seen.add(key)
            ta, tb = point_tables(f, T0), point_tables(gpt, T0)
            if tot(ta, T0) == 0 and tot(tb, T0) == 0: res[nm + ': both empty'] += 1; continue
            ref = transpose(ta) if nm == 'swap' else ta
            ok = not cmp(tb, ref, T0)
            trivial = (nm == 'rev' and sp.Poly(f, x) == sp.Poly(gpt, x)) or \
                      (nm == 'swap' and sp.Poly(gpt, x) == sp.Poly(sp.expand(x ** d * f.subs(x, 3 / x) / f.subs(x, 0)), x))
            if ok:
                cf, cg = curve_tables(F, T0), curve_tables(G, T0)
                sat = (not cmp(ta, cf, T0), not cmp(tb, cg, T0))
                res[nm + ': MATCH' + (' (trivial: partner = 3/s image or same point)' if trivial else '')
                    + ' sat=%s' % (sat,)] += 1
                if not trivial: hits.append((nm, str(F), str(f), str(gpt), tot(ta, T0), sat))
            else:
                cf = curve_tables(F, T0); cg = curve_tables(G, T0)
                sat = (not cmp(ta, cf, T0), not cmp(tb, cg, T0))
                res[nm + ': no match, sat=%s, curve merges %s' % (sat, 'nonzero' if tot(cf, T0) else 'zero')] += 1
    print('scan d=%d digits %s T0=%d' % (d, digits, T0))
    for k, v in sorted(res.items()): print('   %-90s %d' % (k, v))
    for h in hits: print('   hit', h)


def sat(TB, Fs):
    """saturation of the point F(x,3) by the curve F(x,t) = 0, per T: first T with extra (non-curve) merges."""
    for Fstr in Fs:
        F = sp.sympify(Fstr, locals={'x': x, 't': t}); f = sp.expand(F.subs(t, 3))
        ta, tc = point_tables(f, TB), curve_tables(F, TB)
        first = next((T for T in range(1, TB + 1) if cmp({T: ta[T]}, {T: tc[T]}, T)), None)
        print('   F = %-34s f = %-28s merges point %d / curve %d (T <= %d); first non-saturated T: %s'
              % (F, f, tot(ta, TB), tot(tc, TB), TB, first), flush=True)


if __name__ == '__main__':
    mode = sys.argv[1]
    if mode == 'sym': sym_check()
    elif mode == 'r5': r5(int(sys.argv[2]), int(sys.argv[3]))
    elif mode == 'orbits': orbits(int(sys.argv[2]), int(sys.argv[3]) if len(sys.argv) > 3 else 7)
    elif mode == 'pairs': pairs(int(sys.argv[2]))
    elif mode == 'sat': sat(int(sys.argv[2]), sys.argv[3:])
    elif mode == 'scan': scan(int(sys.argv[2]), sys.argv[3], int(sys.argv[4]))
    elif mode == 'extra': extra(sys.argv[2], sys.argv[3], int(sys.argv[4]))
