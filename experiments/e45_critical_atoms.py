"""Exp 45: where is min_x S_lam(n,x) attained, relative to the sparse critical-length set of Prop 25?

Lmin_n(x) = shortest total length L(w) of a word w with Syrac_n(w) = x  (min-plus version of the e41 recursion,
in discrete-log coordinates: Lmin_n[t] = min_{a>=1} a + g[t+a], g = Lmin_{n-1} pushed through r -> 1+3r).
E_n(eta) = {x : alpha n < Lmin_n(x) <= eta n}  (critical-length atoms; atoms with Lmin <= alpha n have S >= 1).
S_lam(n,x) = G(lam)^n 3^n nu_{1/lam,n}(x)  (Prop 22).
"""
import numpy as np
from e41_syracuse_atoms import atoms, pow_table

AL = np.log2(3)

def lmin_levels(nmax):
    g_prev, pw_prev = None, None
    for n in range(1, nmax + 1):
        M, P = 3 ** n, 2 * 3 ** (n - 1)
        pw = pow_table(M, P)
        dlog = np.full(M, -1, dtype=np.int64); dlog[pw] = np.arange(P)
        g = np.full(P, np.inf)
        if n == 1:
            g[dlog[1]] = 0.0
        else:
            idx = dlog[(1 + 3 * pw_prev) % M]
            np.minimum.at(g, idx, g_prev)
        h = np.concatenate([g, g]) + np.arange(2 * P)          # h[s] = g[s mod P] + s
        suf = np.minimum.accumulate(h[::-1])[::-1]             # suf[s] = min_{s' >= s} h[s']
        m = suf[1:P + 1] - np.arange(P)                         # min_{a>=1} a + g[t+a]
        g_prev, pw_prev = m, pw
        yield n, m

if __name__ == "__main__":
    nmax, eta = 13, 1.6
    Lm = dict(lmin_levels(nmax))
    for lam in (1.9, 1.95):
        q = 1 / lam; G = lam ** AL / (3 * (lam - 1))
        print(f"lam={lam}")
        for n, mu, pw in atoms(nmax, q):
            if n < 6: continue
            S = G ** n * 3 ** n * mu
            L = Lm[n]
            crit = (L > AL * n) & (L <= eta * n)
            short = L <= AL * n
            i = int(np.argmin(S))
            print(f" n={n:2d} minS={S.min():.4f} [argmin Lmin/n={L[i]/n:.2f}] "
                  f"|E|/P={crit.mean():.4f} minS_on_E={S[crit].min() if crit.any() else np.nan:.4f} "
                  f"minS_short={S[short].min():.3f} minS_rest={S[~crit & ~short].min():.4f}", flush=True)
