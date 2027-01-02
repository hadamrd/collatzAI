"""Independent final check for draft.md (Homework IV.1 (a), (b)).  Exact arithmetic in Q(sqrt(-11)) in the basis
{1, s}, s^2 = -11, g = (-1 + s)/2 (root of x^2 + x + 3; this code does NOT use the reduction mod t^2 + t + 3 of
check_families.py, nor the step machine).  Elements of Z[g] are stored as (A, B) meaning (A + B s)/2, A = B mod 2.

Merges are tested at the WORD level: words u, v of equal length L and total T merge iff
  W(u) = sum_{i<L} 3^i g^{T - S_{i+1}}  is equal for both (Lecture IV.1; Horner evaluation).
Irreducibility (path level, Def. IV.1.3): no proper prefix pair of the two paths with equal content and equal
vertex sum; vertex sums V_j = sum_{i<=j} 3^{N_i} g^{j-i} (Lemma IV.1.2, times g^j).

Checks.
 (1) ladder A_k, k = 1..15, 25: irreducible merge, max gap k.
 (2) steep families E . C^k . X from witnesses.json (found by bestfirst.py), k = 0, 1, 2, 3, 7, 20: irreducible
     merges; content (a0 + r k, b0 + u k) with (r, u) the p-content of the cycle, so b/a -> u/r.
     Consistency: the same pairs also merge at the Galois conjugate (-1 - s)/2 (integer polynomial identity).
 WRONG VARIANTS (must FAIL): (w1) cycle with its first off-diagonal pair swapped with the RR before it; (w2) cycle with one RR removed;
     (w3) the ladder with the null block reversed; (w4) the word pairs evaluated at g = 1 + sqrt(-2)
     (root of x^2 - 2x + 3; computed in Q(sqrt(-2)) the same way).
Usage: python3 check_all.py
"""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
SM = {'RR': ('R', 'R'), 'UU': ('U', 'U'), 'RU': ('R', 'U'), 'UR': ('U', 'R')}


class Ring:
    """Z[g] for g = (c0 + s)/2... generic: g = (ga + gb s)/den, s^2 = D; elements (A, B) = (A + B s)/den."""
    def __init__(self, D, ga, gb, den):
        self.D, self.ga, self.gb, self.den = D, ga, gb, den

    def mulg(self, x):
        A, B = x; D, a, b, n = self.D, self.ga, self.gb, self.den
        # ((A + B s)/n) * ((a + b s)/n) = (A a + B b D + (A b + B a) s)/n^2 -> keep denominator n
        A2, B2 = A * a + B * b * D, A * b + B * a
        assert A2 % n == 0 and B2 % n == 0
        return (A2 // n, B2 // n)

    def addint(self, x, c): return (x[0] + self.den * c, x[1])


E1 = Ring(-11, -1, 1, 2)
E1bar = Ring(-11, -1, -1, 2)
M2 = Ring(-2, 1, 1, 1)        # 1 + sqrt(-2): root of x^2 - 2x + 3


def W(word, R):
    T = sum(word); S = [0]
    for a in word: S.append(S[-1] + a)
    # W = sum_i 3^i g^{T - S_{i+1}}: Horner over exponents T - S_{i+1}, i = L-1 .. 0 (increasing exponent)
    coeff = {}
    for i in range(len(word)): coeff[T - S[i + 1]] = coeff.get(T - S[i + 1], 0) + 3 ** i
    val = (0, 0)
    for e in range(T, -1, -1):
        val = R.mulg(val)
        if e in coeff: val = R.addint(val, coeff[e])
    return val


def word_of_path(p):
    s = ''.join('1' if c == 'R' else '0' for c in p) + '1'
    w = []; last = 0
    for i, ch in enumerate(s, 1):
        if ch == '1': w.append(i - last); last = i
    return w


def prefix_vals(p, R):
    val = (R.den, 0); N = 0; out = [val]
    for c in p:
        N += c == 'R'
        val = R.addint(R.mulg(val), 3 ** N); out.append(val)
    return out


def analyse(steps, R=E1):
    p = ''.join(SM[t][0] for t in steps); q = ''.join(SM[t][1] for t in steps)
    u, v = word_of_path(p), word_of_path(q)
    merged = len(u) == len(v) and sum(u) == sum(v) and W(u, R) == W(v, R)
    Pp, Pq = prefix_vals(p, R), prefix_vals(q, R)
    irr = True; d = 0; md = 0
    for j in range(1, len(p)):
        d += (p[j - 1] == 'R') - (q[j - 1] == 'R'); md = max(md, abs(d))
        if d == 0 and Pp[j] == Pq[j]: irr = False
    endv = Pp[-1] == Pq[-1] and p.count('R') == q.count('R')
    assert endv == merged or R is M2, "path and word criteria disagree"   # Lemma IV.1.2 consistency
    return merged, irr, md, (p.count('R'), p.count('U'))


def ladder(k): return (['RU', 'UU', 'RR'] * k + ['UR', 'UU', 'RR'] * (k - 1) + ['UR'])


if __name__ == '__main__':
    ok = True
    print("(1) ladder")
    for k in list(range(1, 16)) + [25]:
        m, irr, md, c = analyse(ladder(k)); ok1 = m and irr and md == k and c == (3 * k - 1, 3 * k - 1)
        ok &= ok1
    print("   k = 1..15, 25: all irreducible merges with max gap k:", ok)
    w3 = sum(analyse([t for t in ' '.join(ladder(k)).replace('UU RR', 'RR UU').split()])[0] for k in range(1, 9))
    print("   (w3) null block reversed: merges", w3, "(must be 0)")
    W_ = json.load(open(os.path.join(HERE, 'witnesses.json')))
    print("(2) steep families E.C^k.X")
    for key, w in W_.items():
        C = w['cycle']; r = sum(SM[t][0] == 'R' for t in C); uu = len(C) - r
        rows = []; fam_ok = True; base = None
        for k in (0, 1, 2, 3, 7, 20):
            steps = w['reach'] + C * k + w['coreach']
            m, irr, md, c = analyse(steps)
            mb = analyse(steps, E1bar)[0]
            if base is None: base = c
            fam_ok &= m and irr and mb and c == (base[0] + r * k, base[1] + uu * k)
            rows.append(f"k={k}: ({c[0]},{c[1]}) b/a={c[1]/c[0]:.3f}")
        ok &= fam_ok
        # wrong variants
        j = next(j for j in range(1, len(C)) if C[j] != 'RR' and C[j - 1] == 'RR')
        Cw1 = list(C); Cw1[j - 1], Cw1[j] = Cw1[j], Cw1[j - 1]
        Cw2 = list(C); Cw2.remove('RR')
        f1 = sum(analyse(w['reach'] + Cw1 * k + w['coreach'])[0] for k in (1, 2, 3))
        f2 = sum(analyse(w['reach'] + Cw2 * k + w['coreach'])[0] for k in (1, 2, 3))
        f4 = sum(analyse(w['reach'] + C * k + w['coreach'], M2)[0] for k in (0, 1))
        print(f"   {key}: cycle p-content ({r},{uu}) -> slope {uu}/{r};  all members OK (E1 and conj): {fam_ok};"
              f"  wrong variants merged: w1 {f1}, w2 {f2}, w4 {f4} (must be 0)")
        print("      ", '; '.join(rows))
    print("ALL POSITIVE CHECKS PASS:", ok)
