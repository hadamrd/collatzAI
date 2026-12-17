"""Exp 73 (Stage 2): test Conjecture R on Tao-type laws for the pair (2, p).
Law: p_n(x) = sum_a P(a) p_(n-1)((2^a x - 1)/p) over a with 2^a x = 1 (mod p)   [Tao Lemma 1.12 for p = 3],
P(a) = (1-theta) theta^(a-1).  Support = residues with positive mass.  D = density normalized to mean 1 on support.
M_q(N) = mean over support of D^q (q < 0 included: probes thin points).  g_q(N) = log M_q(N) - log M_q(N-1).
Predictions:
  LEAN (diag_domination_q, integer q >= 2; same proof for real q >= 1): g_q >= log A_q, A_q = p^(q-1) sum_a P(a)^q,
       so M_q blows up exponentially whenever H_q(P) < log p.
  Conjecture R (strong form): lim g_q = max(0, log A_q); threshold theta_q solves H_q(P) = log p.
Extrapolation g_inf from g(N) = g_inf + b/N on the last K levels (two windows -> finite-size spread).
Usage: python e73_lq_grid.py p NMAX theta_lo theta_hi theta_step OUT.npz [q ...]   (analysis: e73b_lq_analyze.py)"""
import sys
import numpy as np

p = int(sys.argv[1]); NMAX = int(sys.argv[2])
TH = np.round(np.arange(float(sys.argv[3]), float(sys.argv[4]) + 1e-9, float(sys.argv[5])), 4)
OUT = sys.argv[6]
QS = [float(v) for v in sys.argv[7:]] or [-2.0, -1.0, -0.5, 1.2, 1.5, 2.0, 2.5, 3.0, 4.0]
AMAX = 80


def law_moments(theta):
    P = np.array([(1 - theta) * theta ** (a - 1) for a in range(1, AMAX + 1)])
    d = None; out = {q: [] for q in QS}
    for n in range(1, NMAX + 1):
        M = p ** n; y = np.arange(M, dtype=np.int64); new = np.zeros(M)
        for a in range(1, AMAX + 1):
            t = (pow(2, a, p * M) * y - 1) % (p * M)
            ok = t % p == 0
            if n == 1:
                new[ok] += P[a - 1]
            else:
                new[ok] += P[a - 1] * d[(t[ok] // p) % (M // p)]
        supp = new > 1e-300
        D = new[supp] / new[supp].mean()
        for q in QS:
            out[q].append(float(np.mean(D ** q)))
        d = new
    return out


def renyi(theta, q):
    a = np.arange(1, 400); P = (1 - theta) * theta ** (a - 1)
    return float(-(P * np.log(P)).sum()) if abs(q - 1) < 1e-12 else float(np.log((P ** q).sum()) / (1 - q))


def ginf(g, lo, hi):
    ns = np.arange(lo, hi + 1); y = np.array([g[n - 1] for n in ns])
    A = np.vstack([np.ones(len(ns)), 1.0 / ns]).T
    return float(np.linalg.lstsq(A, y, rcond=None)[0][0])


print(f"pair (2,{p}), NMAX={NMAX}, AMAX={AMAX}, {len(TH)} thetas", flush=True)
LM = np.zeros((len(TH), len(QS), NMAX))
for i, th in enumerate(TH):
    mom = law_moments(th)
    for j, q in enumerate(QS):
        LM[i, j] = np.log(mom[q])
    np.savez(OUT, p=p, thetas=TH, qs=np.array(QS), logM=LM, done=i + 1)
    print(f"theta={th:.3f} done", flush=True)
