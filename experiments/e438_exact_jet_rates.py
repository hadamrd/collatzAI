"""e438: exact jet L2 masses (wall.md 7.23).  X_A = (sum_{k<K} 3^k C(S_k, j) c^(S_k - j))_{j in A} mod 3^K for one walk,
S_k = a_1 + ... + a_{k+1}.  R_A(K) = 3^K P(X = X') = 3^K sum_x p(x)^2 (Parseval: = sum_xi |phi_xi|^2), and the untied version
(a_1 != b_1): 3^K (sum p^2 - sum_a P(a)^2 sum p_a^2) / (1 - sum P(a)^2).  Backward DP on the tail law g_m(s), s mod 2*3^m
(C(S,j) c^(S-j) mod 3^m is a polynomial-times-exponential with period 2*3^m in S).  Letters truncated at AMAX (mass theta^AMAX).
Control: must match e437 Monte Carlo (theta=1/2, c=2).  Usage: python e438_exact_jet_rates.py THETA C COMPS KMAX [AMAX]
"""
import sys
import numpy as np
th = float(sys.argv[1]); c = int(sys.argv[2]); comps = [int(x) for x in sys.argv[3].split(',')]; KMAX = int(sys.argv[4])
AMAX = int(sys.argv[5]) if len(sys.argv) > 5 else 60; nc = len(comps)
P = {a: (1 - th) * th ** (a - 1) for a in range(1, AMAX + 1)}
def binom_poly(S, j, M):
    num = 1
    for t in range(j): num *= (S - t)
    from math import factorial
    return (num // factorial(j)) % M
def T(S, m):   # vector of C(S,j) c^(S-j) mod 3^m, S an integer >= 1 (polynomial form; c invertible)
    M = 3 ** m
    return [binom_poly(S, j, M) * pow(c, S - j, M) % M if S >= j else (binom_poly(S, j, M) * pow(pow(c, j - S, M), -1, M)) % M for j in comps]
def shifted(arr, sh):
    for ax, s in enumerate(sh): arr = np.roll(arr, s, axis=ax)
    return arr
g_prev = {0: np.ones((1,) * nc)}; Pprev = 1   # g_0: delta, period 1
Sab = sum(v * v for v in P.values())
for K in range(1, KMAX + 1):
    M = 3 ** K
    E = {}
    def emb(r):
        if r not in E:
            e = np.zeros((M,) * nc); e[(slice(None, None, 3),) * nc] = g_prev[r]; E[r] = e
        return E[r]
    # final law from s = 0 at level K
    p = np.zeros((M,) * nc); pa_sq = 0.0
    for a, w in P.items():
        la = shifted(emb(a % Pprev), T(a, K)); p += w * la; pa_sq += w * w * np.sum(la * la)
    Rall = M * np.sum(p * p); Runt = M * (np.sum(p * p) - pa_sq) / (1 - Sab)
    print(f"theta={th} c={c} A={comps} K={K}: R_all={Rall:.5f}  R_untied={Runt:.6g}", flush=True)
    if K == KMAX: break
    # build g_K(s) for s mod 2*3^K
    Pn = 2 * 3 ** K; g_new = {}
    for s in range(Pn):
        acc = np.zeros((M,) * nc)
        for a, w in P.items():
            acc += w * shifted(emb((s + a) % Pprev), T(s + a + Pn * 4, K))   # +Pn*4 keeps S >= j, same residue class
        g_new[s] = acc
    g_prev = g_new; Pprev = Pn
