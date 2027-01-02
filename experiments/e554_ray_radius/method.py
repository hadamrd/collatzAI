"""Exact linear-functional certificate for (*) 1 + G_u = s^d (1 + G_v) at s = R e^{i pi p/q}.
For a functional L_w(z) = Re(conj(w) z), e(r) = L_w(e^{i r phi}) has period N = 2q.
 inf_{Omega} L_w >= e(0) - V[f-],  f-(r) = max(0, -e(r))
 sup_{s^d Omega} L_w <= R^d (e(d) + V[f+_d]),  f+_d(r) = max(0, e(d + r))
V[f] = sup over finite strictly increasing r_1 < r_2 < ... (r_1 >= 1) of sum_k 3^-k R^{r_k} f(r_k).
V is bounded by an exact Bellman supersolution U (U(t) >= 0, U(t) >= (R^r f(r) + U(r))/3 for t < r <= t + N,
U(t + N) = R^N U(t)); U is the value of an explicit policy, so U = V."""
import math
from fractions import Fraction as Fr

def solve_policy_float(Rf, ff, N, iters=80):
    V = [0.0] * N
    for _ in range(iters):
        W = []
        for t in range(N):
            best = (0.0, None)
            for r in range(t + 1, t + N + 1):
                vr = V[r] if r < N else Rf ** N * V[r - N]
                val = (Rf ** r * ff[r % N] + vr) / 3
                if val > best[0] + 1e-15: best = (val, r)
            W.append(best)
        V = [b[0] for b in W]; pol = [b[1] for b in W]
    return pol

def gauss(Kf, M, b):
    n = len(b); M = [row[:] + [bb] for row, bb in zip(M, b)]
    for c in range(n):
        p = next(r for r in range(c, n) if any(x != 0 for x in M[r][c]))
        M[c], M[p] = M[p], M[c]
        iv = Kf.inv(M[c][c]); M[c] = [Kf.mul(iv, x) for x in M[c]]
        for r in range(n):
            if r != c and any(x != 0 for x in M[r][c]):
                f = M[r][c]; M[r] = [Kf.sub(x, Kf.mul(f, y)) for x, y in zip(M[r], M[c])]
    return [M[i][n] for i in range(n)]

def Vexact(Kf, R, f, N, pol=None):
    """f: list of N nonneg elements of Kf; R element of Kf. Returns U(0) and the verified supersolution U."""
    Rp = [Kf.pow(R, k) for k in range(2 * N + 1)]
    if pol is None:
        pol = solve_policy_float(Kf.fl(R), [Kf.fl(x) for x in f], N)
    zero, one = Kf.c(0), Kf.c(1)
    M = [[zero] * N for _ in range(N)]; b = [zero] * N
    for t in range(N):
        M[t][t] = one
        r = pol[t]
        if r is None: continue
        b[t] = Kf.scal(Fr(1, 3), Kf.mul(Rp[r], f[r % N]))
        j, fac = (r, one) if r < N else (r - N, Rp[N])
        M[t][j] = Kf.sub(M[t][j], Kf.scal(Fr(1, 3), fac))
    U = gauss(Kf, M, b)
    for t in range(N):
        assert Kf.sign(U[t]) >= 0
        for r in range(t + 1, t + N + 1):
            Ur = U[r] if r < N else Kf.mul(Rp[N], U[r - N])
            cand = Kf.scal(Fr(1, 3), Kf.add(Kf.mul(Rp[r], f[r % N]), Ur))
            assert Kf.sign(Kf.sub(U[t], cand)) >= 0, ("not a supersolution", t, r)
    return U[0], pol

def certify(Kf, R, e_of, N, d, name=""):
    """e_of(r) -> element of Kf: e(r) = L_w(e^{i r phi}) for the functional used for this d (period N).
    Returns (gap, details): gap = inf L - R^d max(0, B) where B = e(d) + V[f+_d]. Need gap >= 0 (strict merge exclusion
    then follows from finiteness)."""
    zero = Kf.c(0)
    e = [e_of(r) for r in range(N)]
    neg = lambda x: Kf.scal(-1, x) if Kf.sign(x) < 0 else zero
    pos = lambda x: x if Kf.sign(x) > 0 else zero
    fm = [neg(x) for x in e]
    fp = [pos(e[(d + r) % N]) for r in range(N)]
    Vm, pm = Vexact(Kf, R, fm, N)
    Vp, pp = Vexact(Kf, R, fp, N)
    lo = Kf.sub(e[0], Vm)
    B = Kf.add(e[d % N], Vp)
    Bp = B if Kf.sign(B) > 0 else zero
    gap = Kf.sub(lo, Kf.mul(Kf.pow(R, d), Bp))
    return gap, dict(inf=lo, B=B, Vm=Vm, Vp=Vp, pol_m=pm, pol_p=pp)
