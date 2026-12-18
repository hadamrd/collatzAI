"""Exp 82: relaxed adversary game for Tao's least atom (beta = 1 conjecture), theta = 1/2.
Types = units r mod 3^k.  Operator (min over the 3 lifts s = r + j 3^k mod 3^(k+1)):
    (T W)(r) = min_j  sum_{c=1}^{2*3^k} w_c * W( (2^c s - 1)/3 mod 3^k )   [only c with 2^c s = 1 mod 3; W(nonunit)=0]
    w_c = 3 * 2^-c / (1 - 2^(-2*3^k))   (all letters a = c mod 2*3^k lumped: 2^a mod 3^(k+1) has period 2*3^k)
Rigorous fact: D_n(x) >= W_n(x mod 3^k) for n >= k, where W_k = D_k and W_{n+1} = T W_n.
So min D_n >= C rho_k^n and Tao's beta <= 1 + log(1/rho_k)/log 3.  Prints rho_k (power iteration on the
concave monotone homogeneous map T) and a sub-eigenvector check  min_r (T v)(r)/v(r)  (= certified rho lower bound).
Usage: python e82_relaxed_game.py KMAX [ITERS]"""
import sys
import math
import numpy as np

KMAX = int(sys.argv[1]); ITERS = int(sys.argv[2]) if len(sys.argv) > 2 else 400
for k in range(1, KMAX + 1):
    m = 3 ** k; M = 3 * m; per = 2 * m
    units = np.array([r for r in range(m) if r % 3]); idx = -np.ones(m, dtype=np.int64); idx[units] = np.arange(len(units))
    c = np.arange(1, per + 1); w = 3.0 * 2.0 ** (-c.astype(float)) / (1 - 2.0 ** (-per))
    pw = np.array([pow(2, int(ci), M) for ci in c], dtype=np.int64)
    # child index table: for each unit r, lift j, letter class c -> child unit index or -1 (nonunit / invalid)
    tabs = []
    for j in range(3):
        s = (units + j * m)[:, None]                      # (U,1)
        t = (pw[None, :] * s - 1) % M                      # (U,per)
        valid = t % 3 == 0
        child = np.where(valid, (t // 3) % m, 0)
        ci = np.where(valid, idx[child], -1)               # -1 if invalid or nonunit child
        tabs.append(ci)
    def T(W):
        Wx = np.append(W, 0.0)                              # index -1 -> 0
        return np.min(np.stack([(w[None, :] * Wx[tb]).sum(axis=1) for tb in tabs]), axis=0)
    W = np.ones(len(units)); rho = None
    for it in range(ITERS):
        TW = T(W); rho = TW.sum() / W.sum(); W = TW / TW.max()
    TW = T(W); cert = float(np.min(TW / W))
    beta = 1 + math.log(1 / cert) / math.log(3)
    print(f"k={k} types={len(units)} rho(power)={rho:.6f} certified rho>={cert:.6f} -> beta<={beta:.4f}  "
          f"min/max of eigvec={W.min():.3e}", flush=True)
