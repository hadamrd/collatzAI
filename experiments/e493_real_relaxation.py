"""e493: real relaxation of the minimal span of order-k tangent pairs with weights q^i (I92/I93/I94).

Variables: real letters a_i, b_i >= 1 (i < L), a_0 = 1 (shift + swap normalization), partial sums S, S'.
Constraints: sum_i q^i eps_i (C(S_i, j) - C(S'_i, j)) = 0 for j = 1..k (real binomial polynomials, eps_i = +-1 common
to both words, enumerated), |S_{L-1} - S'_{L-1}| >= 2, b_0 >= 3. Objective: span = max(S_{L-1}, S'_{L-1}).
Question: does the REAL minimal span R_q(k) grow like q^k (exponential cost is an inequality phenomenon) or only
polynomially (integrality is essential)? Exact integer values: M_q(1) = 2q+2, M_q(2) = q^2+3q+3 (q <= 5 exact).
Check: k = 1 must give 2q+2 (hand proof). Multistart SLSQP; reports the best feasible value (an upper bound on R_q(k)
up to solver failure; a local method cannot certify the minimum).
Optional 5th arg FG=1: impose the first-gap lemma b_0 >= 1 + 2 q^{ceil(log_q(k+1))} (valid for prime q).
Usage: python e493_real_relaxation.py K Q LMAX STARTS [FG]
"""
import sys, itertools
import numpy as np
from scipy.optimize import minimize

K, Q, LMAX, STARTS = int(sys.argv[1]), float(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
rng = np.random.default_rng(1)
FG = len(sys.argv) > 5 and sys.argv[5] == '1'
v = 0
while Q ** v < K + 1: v += 1
B0 = 1 + 2 * Q ** v if FG else 3

def binom(x, j):
    r = np.ones_like(x)
    for t in range(j): r = r * (x - t) / (t + 1)
    return r

def solve(L, eps, sgn, x0):
    # x = (b_0, a_1..a_{L-1}, b_1..b_{L-1}, t)
    def unpack(x):
        a = np.concatenate([[1.0], x[1:L]]); b = np.concatenate([[x[0]], x[L:2 * L - 1]])
        return np.cumsum(a), np.cumsum(b), x[-1]
    W = Q ** np.arange(L) * eps
    def eqs(x):
        S, Sp, t = unpack(x)
        scale = max(S[-1], Sp[-1], 1.0)
        return np.array([np.dot(W, binom(S, j) - binom(Sp, j)) / (Q ** (L - 1) * scale ** j) for j in range(1, K + 1)])
    cons = [{'type': 'eq', 'fun': eqs},
            {'type': 'ineq', 'fun': lambda x: sgn * (unpack(x)[0][-1] - unpack(x)[1][-1]) - 2},
            {'type': 'ineq', 'fun': lambda x: x[-1] - unpack(x)[0][-1]},
            {'type': 'ineq', 'fun': lambda x: x[-1] - unpack(x)[1][-1]}]
    bnds = [(B0, None)] + [(1, None)] * (2 * L - 2) + [(0, None)]
    r = minimize(lambda x: x[-1], x0, method='SLSQP', constraints=cons, bounds=bnds, options={'maxiter': 500, 'ftol': 1e-12})
    if not r.success: return None
    if np.max(np.abs(eqs(r.x))) > 1e-9: return None
    if min(c['fun'](r.x) for c in cons[1:]) < -1e-7: return None
    S, Sp, t = unpack(r.x)
    return max(S[-1], Sp[-1]), r.x

best = (np.inf, None, None)
for L in range(max(2, (K + 2) // 2), LMAX + 1):
    for eps in itertools.product([1, -1], repeat=L):
        if eps[0] != 1: continue  # global sign is irrelevant
        for sgn in (1, -1):
            for s in range(STARTS):
                scale = Q ** rng.uniform(0.5, K + 1)
                x0 = np.concatenate([[B0 + scale * rng.random()], 1 + scale * rng.random(2 * L - 2), [scale * (L + 1)]])
                x0[-1] = max(np.cumsum(np.concatenate([[1], x0[1:L]]))[-1], np.cumsum(np.concatenate([[x0[0]], x0[L:2*L-1]]))[-1])
                out = solve(L, np.array(eps, float), sgn, x0)
                if out and out[0] < best[0]: best = (out[0], L, (eps, sgn, np.round(out[1], 3)))
print(f"k={K} q={Q:g}: best real span {best[0]:.4f} at L={best[1]}  (eps, sign, x) = {best[2]}")
