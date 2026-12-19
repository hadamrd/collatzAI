"""e143 (queue items 104/108): exact theta = 1/2 law with INTEGER numerators over an explicit common denominator (no gcds).
Same log-coordinate recursion as e138 (2 is a primitive root mod 3^n, T = 2*3^(n-1)):
  mu_n = N_n / D_n,   D_n = D_{n-1} * 2^T * (2^T - 1).
  closure  G[T-1] = (sum_{a=1..T} 2^-a nu[(T-1+a)%T]) / (1 - 2^-T)   ->  H[T-1] = 2^T * sum_a 2^(T-a) Nnu[(T-1+a)%T]
  backward G[L] = nu[L+1]/2 + G[L+1]/2                                 ->  H[L] = 2^(T-1)(2^T-1) Nnu[L+1] + H[L+1]/2
  (H[L] is divisible by 2^(L+1), so all divisions are exact; asserted.)   mu_n(2^L mod 3^n) = H[L] / D_n.
Certifies the TRUNCATED ladder comparison H_trunc at the top level m = MMAX:  Q_{v3(j)} - K_m(T_j) > 0 for j = 1..JMAX
(exact integer comparison), plus the exact Q_m.   usage: e143_exact_int.py MMAX JMAX [check]
  check: also compare with the Fraction recursion (e138) at every level <= 6."""
import sys, time
MMAX, JMAX = int(sys.argv[1]), int(sys.argv[2]); CHECK = len(sys.argv) > 3
t0 = time.time()
N = [1]; D = 1                                   # level 0: mu_0 = 1
Ns, Ds = {0: N}, {0: D}
for n in range(1, MMAX+1):
    Mn, Mp, T = 3**n, 3**(n-1), 2*3**(n-1)
    pw = [1]*T
    for L in range(1, T): pw[L] = pw[L-1]*2 % Mn
    nu = [0]*T
    for M in range(T):
        u = pw[M]
        if u % 3 == 1: nu[M] = N[((u - 1)//3) % Mp]
    S = 0
    for a in range(1, T+1):
        x = nu[(T-1+a) % T]
        if x: S += x << (T - a)
    H = [0]*T; H[T-1] = S << T
    c = ((1 << T) - 1) << (T - 1)
    for L in range(T-2, -1, -1):
        h1 = H[L+1]
        assert h1 & 1 == 0, (n, L)
        H[L] = c*nu[L+1] + (h1 >> 1)
    del nu
    Dn = D * ((1 << T) - 1) << T
    new = [0]*Mn
    for L in range(T): new[pw[L]] = H[L]
    del H, pw
    assert sum(new) == Dn, f"mass at n={n}"
    if n < MMAX: Ns[n], Ds[n] = new, Dn
    N, D = new, Dn
    print(f"level {n} exact-int ({time.time()-t0:.0f}s, D has {Dn.bit_length()} bits)", flush=True)
Ns[MMAX], Ds[MMAX] = N, D
if CHECK:
    from fractions import Fraction as F
    th = F(1, 2); mu = [F(1)]
    for n in range(1, min(MMAX, 6)+1):
        Mn, Mp, T = 3**n, 3**(n-1), 2*3**(n-1)
        pw = [1]*T
        for L in range(1, T): pw[L] = pw[L-1]*2 % Mn
        nu = [F(0)]*T
        for M in range(T):
            u = pw[M]
            if u % 3 == 1: nu[M] = mu[((u - 1)//3) % Mp]
        acc = F(0); pa = 1 - th
        for a in range(1, T+1):
            if nu[(T-1+a) % T]: acc += pa*nu[(T-1+a) % T]
            pa *= th
        G = [F(0)]*T; G[T-1] = acc/(1 - th**T)
        for L in range(T-2, -1, -1): G[L] = (1-th)*nu[L+1] + th*G[L+1]
        mu = [F(0)]*Mn
        for L in range(T): mu[pw[L]] = G[L]
        ok = all(F(Ns[n][x], Ds[n]) == mu[x] for x in range(Mn))
        print(f"  check level {n}: integer law == Fraction law: {ok}", flush=True)
        assert ok
def Knum(m, A, C):                                # K_m(psi) * D_m^2 / 3^m  as an exact integer
    v = Ns[m]; Mm = 3**m
    return sum(v[x]*v[(A*x + C) % Mm] for x in range(Mm) if v[x])
def v3(j):
    k = 0
    while j % 3 == 0: j //= 3; k += 1
    return k
# Q_v = 3^v * Knum(v,1,0) / D_v^2  (exact, as a pair)
Qp = {v: (3**v * Knum(v, 1, 0), Ds[v]**2) for v in range(0, MMAX+1)}
qm = Qp[MMAX]; print(f"Q_{MMAX} = {qm[0]/qm[1]:.12f} (exact rational; float shown)  ({time.time()-t0:.0f}s)", flush=True)
m = MMAX; Mm = 3**m; Dm2 = Ds[m]**2; worst = None
for j in range(1, JMAX+1):
    v = v3(j)
    if v >= m: continue
    A = pow(4, j, Mm); C = ((pow(4, j, 3*Mm) - 1)//3) % Mm
    kn = Mm*Knum(m, A, C)                         # K = kn / Dm2
    qn, qd = Qp[v]                                # Q_v = qn / qd
    lhs, rhs = qn*Dm2, kn*qd                      # margin > 0  <=>  lhs > rhs
    marg = (lhs - rhs)/(qd*Dm2)
    if worst is None or marg < worst[0]: worst = (marg, j)
    print(f"m={m} j={j:3d} v3={v}: margin Q_v - K_m(T_j) = {marg:+.12f}  exact positive: {lhs > rhs}  ({time.time()-t0:.0f}s)", flush=True)
print(f"EXACT-INT m={m}: worst margin {worst[0]:+.12f} at j={worst[1]} over j<={JMAX}")
