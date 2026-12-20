"""W_D' (outline 5d): worst-case k-level letter-only pass factor of the pair chain.

Pair chain on a fixed g (coset representative), letters (x, y) per level, partial sums A, B:
  Delta  digit condition:  R  + g^-(A+x) - g^-(B+y)                    = 0 (mod 3),  R  <- (.)/3
  Delta' digit condition:  R' - (A+x) g^-(A+x) + (B+y) g^-(B+y)        = 0 (mod 3),  R' <- (.)/3
(Delta' = d/dz with g = -e^z, so d/dz g^-A = -A g^-A.)  A state at precision t is (R, R' mod 3^t, A, B mod 2*3^t);
one step consumes one digit.  Backward DP:
  V_0 = 1,  V_t(s) = sum_{x,y} p_x p_y [pass] V_{t-1}(next(s)),   factor_k = (3^k * max_s V_k(s))^(1/k),
max over all states s at precision k and over g mod 3^(k+1) in the chosen shell.  This upper-bounds, per level, the
letter-only charged-weight growth of ANY pair (so in particular of the delayed classes), uniformly in the history.
Needed for W_D' (crude form): factor <= rho0*sqrt(3) = 0.962 at theta = 1/2.  k = 1 must reproduce
3 * sum_j q_j^2 = lambda_1 = 1.032 (q_j = class masses mod 6) if the max-target state is reachable.
Letters <= A; the tail mass of letters > A is added as a rigorous worst case (pass assumed): we use weights
p_x for x <= A and a fudge E = 1 - sum p_x per letter, giving V_t <= ... (printed separately as 'tail bound').
Usage: python e255_window_bound.py KMAX A theta [shell] [untied]
  modM (M = 6, 18, 54): forbid only D = 0 (mod M) at every step and at the start.
  untied: restrict to paths with D = B - A != 0 (mod 2*3^t) at every step (tied paths go to the transversality part).
"""
import sys
import numpy as np
NEED = 0


def run(k, A, th, shell, untied=False, modf=None):
    pw = np.array([(1 - th) * th ** (x - 1) for x in range(1, A + 1)])
    best = 0.0; bestg = None
    Mt = [0.0] * (k + 1)
    gs = [g for g in range(3 ** (k + 1)) if g % 3 == 2 and ((g + 1) % 9 != 0 if shell == 1 else True)]
    for g in gs:
        V = None  # V at precision t-1, indexed by (R, R', A mod 2*3^(t-1), B mod 2*3^(t-1))
        for t in range(1, k + 1):
            P = 3 ** t; L = 2 * 3 ** (max(t, NEED) if modf else t)
            gi = pow(g, -1, 3 ** (k + 1))
            gp = np.array([pow(gi, a, P) for a in range(L)], dtype=np.int64)  # g^-a mod 3^t, a mod L
            R = np.arange(P)[:, None, None, None]; Rp = np.arange(P)[None, :, None, None]
            Aa = np.arange(L)[None, None, :, None]; Bb = np.arange(L)[None, None, None, :]
            Vt = np.zeros((P, P, L, L))
            Pm = 3 ** (t - 1); Lm = 2 * 3 ** (max(t - 1, NEED) if modf else t - 1)
            for xi, x in enumerate(range(1, A + 1)):
                Ax = (Aa + x) % L
                for yi, y in enumerate(range(1, A + 1)):
                    By = (Bb + y) % L
                    u = (R + gp[Ax] - gp[By]) % P
                    up = (Rp - Ax * gp[Ax] + By * gp[By]) % P
                    ok = (u % 3 == 0) & (up % 3 == 0)
                    if t == 1:
                        val = 1.0
                    else:
                        nR = (u // 3) % Pm; nRp = (up // 3) % Pm
                        val = V[nR, nRp, Ax % Lm, By % Lm]
                    if modf:
                        ok = ok & ((Ax - By) % modf != 0)
                    elif untied:
                        ok = ok & ((Ax - By) % L != 0)   # forbid D = B - A = 0 (mod 2*3^t) after the step
                    Vt += pw[xi] * pw[yi] * np.where(ok, val, 0.0)
            V = Vt
            Mt[t] = max(Mt[t], float(V.max()))
        if untied or modf:
            Vs = V.copy()
            Lk = Vs.shape[2]
            for a in range(Lk):
                for b in range(Lk):
                    if (a - b) % (modf if modf else Lk) == 0:
                        Vs[:, :, a, b] = 0.0   # start states must avoid the forbidden set too
            V = Vs
        m = float(V.max())
        if m > best:
            best = m; bestg = g
    return best, bestg, Mt


def main():
    KMAX = int(sys.argv[1]); A = int(sys.argv[2]); th = float(sys.argv[3])
    shell = int(sys.argv[4]) if len(sys.argv) > 4 else 0
    untied = len(sys.argv) > 5 and sys.argv[5] == 'untied'
    modf = int(sys.argv[5][3:]) if len(sys.argv) > 5 and sys.argv[5].startswith('mod') else None
    global NEED
    NEED = {6: 1, 18: 2, 54: 3}.get(modf, 0) if modf else 0
    rho0 = (1 + th * th) / (1 + th) ** 2
    q = [sum((1 - th) * th ** (x - 1) for x in range(1, 400) if x % 6 == j) for j in range(6)]
    print(f"theta={th}: lambda1 = 3*sum q^2 = {3 * sum(v * v for v in q):.5f}; needed <= rho0*sqrt3 = {rho0 * 3 ** 0.5:.5f}")
    for k in range(1, KMAX + 1):
        b, g, Mt = run(k, A, th, shell, untied, modf)
        # rigorous tail (letters > A counted as always passing, worst case):
        # V_t^full <= V_t^trunc + err_t,  err_t = err_{t-1} * m2 + (1 - m2) * U_{t-1},  U_t = Mt[t] + err_t
        m1 = 1 - th ** A; m2 = m1 * m1
        err = 0.0; U = 1.0
        for t in range(1, k + 1):
            err = err * m2 + (1 - m2) * U
            U = Mt[t] + err
        print(f"      rigorous (all letters): 3^k max V_k <= {3 ** k * U:.5f}  per-level <= {(3 ** k * U) ** (1 / k):.5f}", flush=True)
        print(f"k={k}: 3^k max V_k = {3 ** k * b:.5f}  per-level factor = {(3 ** k * b) ** (1 / k):.5f}  (worst g = {g})", flush=True)


main()
