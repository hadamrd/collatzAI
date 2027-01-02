"""Exact checks for the draft /tmp/claude-0/s/775821608553/scratchpad/phd_B/draft.md (Homework IV.1 (a), (b)).

Arithmetic: integer polynomials reduced modulo the minimal polynomial t^2 + b t + 3 (b = 1: E1; b = -2 as a control),
i.e. exact arithmetic in Z[g] inside Q(sqrt(-11)).  No floats, no step machine: merges are tested from the WORD
definition W(u) = sum_{i<L} 3^i g^{T - S_{i+1}} (Lecture IV.1) and, independently, from the path vertex sums
g^n Pi(p) = sum_i 3^{N_i} g^{n-i} (Lemma IV.1.2).  Irreducibility: no proper prefix pair with equal content and equal
vertex sum (Definition IV.1.3).

Families checked.
  (L)  ladder A_k = (RU.UU.RR)^k (UR.UU.RR)^{k-1} UR  (step pairs; max gap k).           claim: irreducible merge, k>=1
  (LG) generalized ladder: s_1 N s_2 N ... s_m N s_{m+1}, N = UU.RR, gap walk nonzero strictly inside. claim: same
  (S)  slope family E.(RR.RR.RU.UR)^m.X (entry/exit found by BFS, recorded below).        claim: irreducible merge, all m
       content (a_m, b_m) = (a_0 + 3m, b_0 + m), so b/a -> 1/3; mirror family -> 3.
Wrong variants (must FAIL).
  (L-w1) N replaced by RR.UU (reversed null block):                 must not merge.
  (L-w2) the ladder at b = -2 (root of t^2 - 2t + 3):               must not merge (the identity is g^2 + g + 3 = 0).
  (S-w)  the cycle permuted to RR.RU.RR.UR:                          must not merge.
Usage: python3 check_families.py
"""
import random

B = 1  # E1


def red(coeffs, b):
    """reduce integer polynomial (list, index = degree) mod t^2 + b t + 3 -> (c0, c1)."""
    c = list(coeffs)
    for k in range(len(c) - 1, 1, -1):
        a = c[k]
        if a:
            c[k] = 0
            c[k - 1] -= b * a
            c[k - 2] -= 3 * a
    while len(c) < 2: c.append(0)
    return (c[0], c[1])


def parse(s):
    m = {'RR': ('R', 'R'), 'UU': ('U', 'U'), 'RU': ('R', 'U'), 'UR': ('U', 'R')}
    st = [m[t] for t in s.split()]
    return ''.join(a for a, _ in st), ''.join(b for _, b in st)


def vsum_diff(p, q, j, b):
    """g^j (Pi(p_{<=j}) - Pi(q_{<=j})) reduced: sum_{i<=j} (3^{N_i} - 3^{N'_i}) t^{j-i}."""
    coeffs = [0] * (j + 1)
    N = Np = 0
    for i in range(j + 1):
        if i > 0:
            N += p[i - 1] == 'R'; Np += q[i - 1] == 'R'
        coeffs[j - i] += 3 ** N - 3 ** Np
    return red(coeffs, b)


def word_of_path(p):
    s = ''.join('1' if c == 'R' else '0' for c in p) + '1'
    w = []; last = 0
    for i, ch in enumerate(s, 1):
        if ch == '1': w.append(i - last); last = i
    return w


def W(word, b):
    """W(u) = sum_{i<L} 3^i g^{T - S_{i+1}} reduced mod t^2 + b t + 3."""
    T = sum(word); S = 0; coeffs = [0] * (T + 1)
    for i, a in enumerate(word):
        S += a
        coeffs[T - S] += 3 ** i
    return red(coeffs, b)


def check_pair(p, q, b=B):
    """returns (merged_by_paths, merged_by_words, irreducible, maxgap, content)."""
    assert len(p) == len(q)
    n = len(p)
    same_content = p.count('R') == q.count('R')
    mp = same_content and vsum_diff(p, q, n, b) == (0, 0)
    u, v = word_of_path(p), word_of_path(q)
    mw = len(u) == len(v) and sum(u) == sum(v) and W(u, b) == W(v, b)
    irr = True; d = 0; md = 0
    for j in range(1, n):
        d += (p[j - 1] == 'R') - (q[j - 1] == 'R'); md = max(md, abs(d))
        if d == 0 and vsum_diff(p, q, j, b) == (0, 0): irr = False
    return mp, mw, irr, md, (p.count('R'), p.count('U'))


def ladder(k):
    return ' '.join(['RU UU RR'] * k + ['UR UU RR'] * (k - 1) + ['UR'])


def gen_ladder(rng, m):
    """random walk s_1..s_{m+1} on gaps, nonzero strictly inside, ends at 0."""
    while True:
        steps = []; d = 0
        first = rng.choice(['RU', 'UR']); steps.append(first); d = 1 if first == 'RU' else -1
        ok = True
        for _ in range(m - 1):
            opts = ['RR', 'UU', 'RU', 'UR']
            s = rng.choice(opts); dn = d + (s == 'RU') - (s == 'UR')
            if dn == 0: s = 'RR'; dn = d
            steps.append(s); d = dn
        # walk back to 0 by the shortest route
        while abs(d) > 1:
            s = 'UR' if d > 0 else 'RU'; steps.append(s); d += -1 if d > 0 else 1
        steps.append('UR' if d > 0 else 'RU')
        return ' '.join(x + ' UU RR' for x in steps[:-1]) + ' ' + steps[-1]


ENTRY = ('UURUURUURURRRU', 'RURRRUURRURURR')   # from maxcyc.py (BFS in the box D = 3, R2 = 16)
EXIT = ('RRRR', 'URUU')
CYC = parse('RR RR RU UR')
CYCW = parse('RR RU RR UR')


def slope_member(m, cyc=CYC):
    return ENTRY[0] + cyc[0] * m + EXIT[0], ENTRY[1] + cyc[1] * m + EXIT[1]


def tau(p):
    return ''.join('U' if c == 'R' else 'R' for c in reversed(p))


if __name__ == '__main__':
    print("(L) ladder A_k at E1: merged(paths), merged(words), irreducible, max gap, content")
    allok = True
    for k in list(range(1, 13)) + [20, 30]:
        p, q = parse(ladder(k))
        r = check_pair(p, q)
        ok = r[0] and r[1] and r[2] and r[3] == k and r[4] == (3 * k - 1, 3 * k - 1)
        allok &= ok
        if k <= 4 or k in (12, 20, 30): print(f"  k={k:2d}: {r}  {'OK' if ok else 'FAIL'}   words {word_of_path(p)[:8]}... | {word_of_path(q)[:8]}...")
    print("  all ladder members k<=12, 20, 30 pass:", allok)
    rng = random.Random(7); cnt = 0; gok = True
    for t in range(300):
        p, q = parse(gen_ladder(rng, rng.randint(1, 25)))
        r = check_pair(p, q); gok &= r[0] and r[1] and r[2]; cnt += 1
    print(f"(LG) generalized ladder, {cnt} random members: all irreducible merges: {gok}")
    # wrong variants
    w1 = 0
    for k in range(1, 9):
        s = ladder(k).replace('UU RR', 'RR UU')
        p, q = parse(s); r = check_pair(p, q); w1 += r[0] or r[1]
    print("(L-w1) null block reversed (RR.UU): merges among k=1..8:", w1, "(must be 0)")
    w2 = 0
    for k in range(1, 9):
        p, q = parse(ladder(k)); r = check_pair(p, q, b=-2); w2 += r[0] or r[1]
    print("(L-w2) ladder at b = -2: merges among k=1..8:", w2, "(must be 0)")
    print("(S) slope family E.C^m.X at E1:")
    sok = True
    for m in list(range(0, 13)) + [25, 40]:
        p, q = slope_member(m); r = check_pair(p, q)
        a, b_ = r[4]
        ok = r[0] and r[1] and r[2]
        sok &= ok and (a, b_) == (slope_member(0) and check_pair(*slope_member(0))[4][0] + 3 * m, check_pair(*slope_member(0))[4][1] + m)
        if m <= 3 or m in (12, 25, 40): print(f"  m={m:2d}: {r}  b/a={b_}/{a}={b_/a:.4f}  {'OK' if ok else 'FAIL'}")
        # mirror member
        pm, qm = tau(p), tau(q); rm = check_pair(pm, qm)
        sok &= rm[0] and rm[1] and rm[2] and rm[4] == (b_, a)
    print("  all slope members (and their mirrors, content (b, a)) pass:", sok)
    sw = 0
    for m in range(1, 9):
        p, q = slope_member(m, CYCW); r = check_pair(p, q); sw += r[0] or r[1]
    print("(S-w) permuted cycle RR.RU.RR.UR: merges among m=1..8:", sw, "(must be 0)")
