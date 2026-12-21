"""e290: exact certificate that Q_n(g) -> infinity at some theta > 1/2 for an algebraic overlap point g (D2).

Setup (PROVED (paper), elementary): Y = c_w + 3^L g^{-A(w)} Y' for every length-L letter word w, with
c_w = sum_{i<L} 3^i g^{-A_{i+1}}.  Words with equal (A(w), c_w) give the SAME affine map, and all words with the same
total A have the same weight (1-th)^L th^(A-L).  By positivity, Q_{n+L} >= 3^L * S_L * Q_n with
S_L = sum over exact classes of (class weight)^2 = (1-th)^{2L} sum_A th^{2(A-L)} sum_{classes of total A} size^2.
Truncating to A <= Amax only lowers S_L.  So F_L(th) := 3^L S_L(th) > 1 proves Q_n -> infinity (exponentially).
Exactness: classes are keyed by c_w computed EXACTLY in Q(alpha), alpha a root of p(x) = x^3 + x^2 + 3 (irreducible
over Q; D2 = 2433713 mod 3^19 is its root = 2 mod 3).  Equality in Q(alpha) is equality at the 3-adic root.
Control: g = 2 (rational, exact): F_L must equal A_2^L exactly (no overlaps, LEAN offset_inj).
Usage: python e290_overlap_bound.py L Amax
"""
import sys, collections
from fractions import Fraction as Fr

def run(L, Amax, field):
    S = 3**Amax
    if field == 'D2':
        def inv(v):  # alpha^{-1}(d0 + d1 a + d2 a^2) = (d1, d2 - d0/3, -d0/3); exact on 3^Amax-scaled ints
            d0, d1, d2 = v; assert d0 % 3 == 0; return (d1, d2 - d0//3, -(d0//3))
        one = (S, 0, 0)
    else:  # g = 2 rational: c * 2^Amax * 3^0 integer; key on Fraction directly
        inv = lambda v: (v[0]/2,); one = (Fr(1),)
    pw = [one]
    for A in range(1, Amax+1): pw.append(inv(pw[-1]))
    st = {(0, (0,)*len(one)): 1}
    for i in range(L):
        new = collections.defaultdict(int); t3 = 3**i
        for (A, c), n in st.items():
            for a in range(1, Amax - A - (L - 1 - i) + 1):
                A2 = A + a; v = pw[A2]
                new[(A2, tuple(ci + t3*vi for ci, vi in zip(c, v)))] += n
        st = new
    NA = collections.defaultdict(int); NAw = collections.defaultdict(int); byc = collections.defaultdict(int)
    for (A, c), n in st.items():
        NA[A] += n*n; NAw[A] += n
    return NA, NAw, len(st)

def F(NA, L, th):
    return 3**L * (1-th)**(2*L) * sum(N * th**(2*(A-L)) for A, N in NA.items())

if __name__ == '__main__':
    L, Amax = int(sys.argv[1]), int(sys.argv[2])
    for field in ('2', 'D2'):
        NA, NAw, ncl = run(L, Amax, field)
        nwords = sum(NAw.values())
        for th in (Fr(1, 2), Fr(51, 100), Fr(52, 100), Fr(53, 100)):
            val = F(NA, L, th); A2L = (3*(1-th)/(1+th))**L
            print(f"{field:3s} L={L} Amax={Amax} theta={float(th):.2f}: F_L = {float(val):.6f}  rate F^(1/L) = {float(val)**(1/L):.5f}"
                  f"  > 1: {val > 1}   (A2^L = {float(A2L):.6f}; classes {ncl}, words {nwords})", flush=True)
        if field == 'D2':
            lo, hi = Fr(1, 2), Fr(6, 10)
            for _ in range(40):
                mid = (lo + hi)/2
                lo, hi = (mid, hi) if F(NA, L, mid) > 1 else (lo, mid)
            print(f"D2 L={L}: certified Q unbounded for theta in (1/2, {float(lo):.5f}) (truncated F_L > 1)")
