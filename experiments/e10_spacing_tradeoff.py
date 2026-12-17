"""Exp 10 (I11, heuristic): size vs entropy trade-off for words below the Sturmian line.
State d >= 0 (A_i = floor(i alpha) - d_i).  Exogenous Sturmian gap s in {1,2}, P(s=2) = alpha - 1.
Action: next gap g in 1..d+s, new d' = d + s - g.  Reward per odd step: E_f[2^{-f-d}] = 2^{-d}/(2 ln 2).
Entropy-regularised average-reward MDP (soft value iteration, temperature tau in bits) traces the Pareto curve
   R(H) = max long-run mean reward  s.t. entropy H bits per odd step  (H/alpha bits per Terras step).
At the frontier the spacing squeeze needs ~log2(0.6 k) = 36.3 bits in windows of t ~ 74 Terras steps,
i.e. h >= 0.49 bits/Terras step (typical-set heuristic).  X_eff/k = R(h = 0.49).
Sanity: tau -> 0 gives the Sturmian word (R = 0.7213, H = 0); tau large -> unconstrained words."""
import sys, math, json, os
import numpy as np
sys.stdout.reconfigure(encoding='utf-8')
HERE = os.path.dirname(os.path.abspath(__file__))
ALPHA = math.log2(3); P2 = ALPHA - 1; DMAX = 60
r = 2.0 ** (-np.arange(DMAX + 1)) / (2 * math.log(2))

def solve(tau, iters=20000):
    V = np.zeros(DMAX + 1)
    for _ in range(iters):
        Q = np.zeros(DMAX + 1)
        for d in range(DMAX + 1):
            acc = 0.0
            for s, ps in ((1, 1 - P2), (2, P2)):
                nd = [d + s - g for g in range(1, d + s + 1) if d + s - g <= DMAX]
                vals = V[nd] / tau
                m = vals.max()
                acc += ps * tau * (m + math.log2(np.exp2(vals - m).sum()))
            Q[d] = r[d] + acc
        Vn = Q - Q[0]
        if np.abs(Vn - V).max() < 1e-12: V = Vn; break
        V = Vn
    # policy, stationary distribution, reward, entropy, mean gap
    T = np.zeros((DMAX + 1, DMAX + 1)); H = np.zeros(DMAX + 1); G = np.zeros(DMAX + 1)
    for d in range(DMAX + 1):
        for s, ps in ((1, 1 - P2), (2, P2)):
            gs = [g for g in range(1, d + s + 1) if d + s - g <= DMAX]
            nd = np.array([d + s - g for g in gs])
            w = np.exp2((V[nd] - V[nd].max()) / tau); p = w / w.sum()
            T[d, nd] += ps * p
            H[d] += ps * -(p * np.log2(np.where(p > 0, p, 1))).sum()
            G[d] += ps * (p * np.array(gs)).sum()
    ev, evec = np.linalg.eig(T.T); pi = np.real(evec[:, np.argmin(np.abs(ev - 1))]); pi /= pi.sum()
    return float(pi @ r), float(pi @ H), float(pi @ G), float(pi @ np.arange(DMAX + 1))

rows = []
print(f"{'tau':>8} {'R=X/k':>8} {'H bits/odd':>11} {'h bits/Terras':>13} {'mean gap':>9} {'mean d':>7}")
for tau in [0.002, 0.005, 0.01, 0.02, 0.03, 0.05, 0.07, 0.1, 0.15, 0.2, 0.3, 0.5, 1.0, 3.0]:
    R, H, G, md = solve(tau)
    rows.append(dict(tau=tau, R=R, H=H, h=H / G, gap=G, mean_d=md))
    print(f"{tau:>8} {R:>8.4f} {H:>11.4f} {H / G:>13.4f} {G:>9.4f} {md:>7.2f}", flush=True)
hs = np.array([x['h'] for x in rows]); Rs = np.array([x['R'] for x in rows])
o = np.argsort(hs)
for need in (0.30, 0.40, 0.49, 0.60):
    print(f"h >= {need:.2f} bits/Terras step  =>  X/k <= {np.interp(need, hs[o], Rs[o]):.4f}  (Sturmian 0.7213)")
json.dump(rows, open(os.path.join(HERE, 'data', 'e10_results.json'), 'w'), indent=1)
