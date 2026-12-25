"""e400: depth-free bound for the m-digit block certificate of the "Top-digit averaging" draft (external Claude Doc).

Claim (PROVED (paper), LOG 2026-12-25 e400).  Pi_g = G_k...G_{k-m+1} acts by m-letter words w:
  (Pi_g v)(xi) = sum_w p_w e(xi X_w(g)) v(3^m xi g^{-S(w)}),  X_w(g) = sum_{i<m} 3^i g^{-(a_1+..+a_{i+1})}.
For k >= 2m, averaging over the 3^m lifts g of r (mod 3^(k-m)) and over the m top digits of xi keeps exactly the pairs
with X_w(r) = X_w'(r) and X_w'(r) = X_w''(r) (derivatives) mod 3^m.  Triangle inequality per class gives
  Lambda_m(k,r) <= R_m(r) := 3^m sum_c P((X, dX/dg) mod 3^m = c)^2,   depending only on r mod 3^m, not on k.
Also R_m = A2 R_{m-1} + f'_m, f'_m = the same collision sum over pairs with a_1 != a_1' (the fine charge of Theorem A_r, e224; e349 uses the weaker modulus 3^(m-1)).
Checks: largest eigenvalue Lambda_m (direct sparse products) against R_m, all shell-1 residues for small sizes and the
overlap roots E1 (g^2+g+3), D2 (g^3+g^2+3); true averaged energies; the recursion; R_1 = M6.
Wrong variants (must fail): Lambda_m <= M6 A2^(m-1) (c_m <= 1); classes refined by S(w) mod 2*3^(m-1) as well.
Certificate at larger m: gcc -O3 -march=native -o e400c e400_block_classes.c -lm; ./e400c 0.503 7
Usage: python e400_block_bound.py [theta ...]
"""
import sys
import numpy as np, scipy.sparse as sp

def consts(t):
    A2 = 3*(1-t)/(1+t); return A2, A2*(1+t**6)/(1-t**6)

def units(k): return np.array([u for u in range(3**k) if u % 3])

def G(g, k, t, J=70):
    N, n = 3**k, 3**(k-1); U = units(k); idx = -np.ones(n, int); idx[units(k-1)] = np.arange(2*3**(k-2))
    gi = pow(g, -1, N); q = 1; R = []; C = []; V = []
    for j in range(1, J+1):
        q = q*gi % N; s = U*q % N
        R.append(np.arange(len(U))); C.append(idx[s % n]); V.append((1-t)*t**(j-1)*np.exp(2j*np.pi*s/N))
    return sp.csr_matrix((np.concatenate(V), (np.concatenate(R), np.concatenate(C))), (len(U), 2*3**(k-2)))

def Lam(r, k, m, t):
    """largest eigenvalue of the averaged Gram matrix; ratio of the true averaged energy to delta_{k-m}"""
    H = 0; r %= 3**(k-m); v = None
    if True:
        om = np.exp(2j*np.pi/3); po, pe = 1/(1+t), t/(1+t)          # Y mod 3 = 2 (a odd), 1 (a even)
        v = np.array([po*om**2+pe*om, po*om**4+pe*om**2])
        for i in range(2, k-m+1): v = G(r, i, t) @ v
    for s in range(3**m):
        P = np.eye(2*3**(k-m-1), dtype=complex)
        for i in range(k-m+1, k+1): P = G(r+s*3**(k-m), i, t) @ P
        H = H + P.conj().T @ P
    H = H/3**m
    return np.linalg.eigvalsh(H)[-1], (v.conj()@H@v).real/(v.conj()@v).real

def Rm(r, m, t, A=70, split=False):
    """R_m by forward word enumeration on (S mod period, X, X') -- independent of the C code's backward recursion"""
    M = 3**m; per = 2*3**m; gi = pow(r, -1, M); pw = [pow(gi, s, M) for s in range(per)]
    st = {(0, 0, 0, 0): 1.0}                                   # (S mod per, X, X', first letter)
    f = {}
    for a in range(1, A+1): f[a % per] = f.get(a % per, 0) + (1-t)*t**(a-1)
    first = {a: (1-t)*t**(a-1) for a in range(1, A+1)}
    for i in range(m):
        new = {}
        for (S, X, D, a1), p in st.items():
            for a, w in (first if i == 0 else f).items():          # first letter unfolded: needed for the recursion
                T = (S+a) % per; k = (T, (X+3**i*pw[T]) % M, (D-3**i*T*pw[T]*gi) % M, a if i == 0 else a1)
                new[k] = new.get(k, 0) + p*w
        st = new
    c, cf, cs = {}, {}, {}
    for (S, X, D, a1), p in st.items():
        c[X, D] = c.get((X, D), 0)+p; cf[X, D, a1] = cf.get((X, D, a1), 0)+p
        cs[X, D, S % (2*3**(m-1))] = cs.get((X, D, S % (2*3**(m-1))), 0)+p
    R = M*sum(p*p for p in c.values())
    return R, R-M*sum(p*p for p in cf.values()), M*sum(p*p for p in cs.values())

def root(poly, n):
    M = 3**n; g = 2
    for _ in range(3*n):
        f = sum(c*pow(g, i, M) for i, c in enumerate(poly)); d = sum(i*c*pow(g, i-1, M) for i, c in enumerate(poly) if i)
        g = (g-f*pow(d, -1, M)) % M
    return g

if __name__ == "__main__":
    E1, D2 = root([3, 1, 1], 12), root([3, 0, 1, 1], 12)
    for t in [float(x) for x in sys.argv[1:]] or [0.5, 0.503]:
        A2, M6 = consts(t); bad = 0; badav = 0; w1 = 0; w2 = 0; n = 0
        print(f"theta={t} R_1-M6 = {Rm(2,1,t)[0]-M6:.1e}")
        for m in (2, 3):
            for r in range(2, 3**m, 3):
                if r % 9 == 8: continue
                a, b = Rm(r, m, t), Rm(r, m-1, t); assert abs(a[0]-A2*b[0]-a[1]) < 1e-12
        print(" recursion R_m = A2 R_{m-1} + f'_m: ok (m=2,3)")
        jobs = [(m, k, r) for m, k in ((1, 2), (1, 5), (2, 4), (2, 6), (3, 6)) for r in range(2, 3**(k-m), 3) if r % 9 != 8]
        jobs += [(m, k, r) for m, k in ((2, 8), (3, 8)) for r in (2, 5, 11, E1, D2)]
        last = {}
        for m, k, r in jobs:
            if k-m == 1 and m > 1: continue
            L, av = Lam(r, k, m, t); R, _, RS = Rm(r, m, t); n += 1
            bad += L > R+1e-10; badav += av > L+1e-10; w1 += L > M6*A2**(m-1)+1e-10; w2 += L > RS+1e-10
            x = last.setdefault((m, k), [9, 0, 9]); c = M6*A2**(m-1); x[0] = min(x[0], L/c); x[1] = max(x[1], L/c); x[2] = min(x[2], R/c)
            if k == 8: print(f"  m={m} k={k} r={'E1' if r==E1 else 'D2' if r==D2 else r}: Lambda={L:.6f} c={L/c:.5f} R={R:.6f} true avg ratio={av:.6f}")
        for key, x in last.items(): print(f"  (m,k)={key}: c_m in [{x[0]:.5f},{x[1]:.5f}], min R/c0={x[2]:.5f}")
        print(f" {n} cases: Lambda>R {bad}, avg>Lambda {badav}; wrong variants violated: c<=1 {w1}, S-split {w2}")
