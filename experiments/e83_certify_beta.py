"""Exp 83: EXACT integer certificate for Tao's least-atom exponent beta via the relaxed game (Exp 82).
Certified statement (with the PROVED lemma D_n(x) = 3 sum_a 2^-a D_(n-1)(pre_a x), pre_a x mod 3^k a function
of x mod 3^(k+1), all terms >= 0):
  there are integers v(r) > 0 (r unit mod 3^k) and P, Q > 0 with, for every unit r and every lift j in {0,1,2},
      Q * S(r, j) >= P * 2^A * v(r),   S(r, j) = sum_{a=1}^{A} 3 * 2^(A-a) * v(child_k(r + j 3^k, a))
  (child nonunit / invalid letter -> term 0).  Then T v >= (P/Q) v, so W_n >= (P/Q)^(n-k) c v and
  min D_n >= C (P/Q)^n, i.e.  beta <= 1 + log(Q/P)/log 3.
Overflow safety: A = 36, v < 2^20  =>  each S < 36 * 3 * 2^35 * 2^20 < 2^63 (int64 exact).
The final inequality check is done in Python integers (object arrays), no floating point.
Usage: python e83_certify_beta.py KMIN KMAX [ITERS]"""
import sys
import math
import numpy as np

A = 36; BITS = 20
K0, K1 = int(sys.argv[1]), int(sys.argv[2]); ITERS = int(sys.argv[3]) if len(sys.argv) > 3 else 300

def tables(k):
    m = 3 ** k; M = 3 * m
    units = np.array([r for r in range(m) if r % 3], dtype=np.int64)
    idx = -np.ones(m, dtype=np.int64); idx[units] = np.arange(len(units))
    pw = np.array([pow(2, a, M) for a in range(1, A + 1)], dtype=np.int64)
    tabs = []
    for j in range(3):
        tb = np.empty((len(units), A), dtype=np.int64)
        for i0 in range(0, len(units), 1 << 15):
            s = (units[i0:i0 + (1 << 15)] + j * m)[:, None]
            t = (pw[None, :] * s - 1) % M
            valid = t % 3 == 0
            tb[i0:i0 + len(s)] = np.where(valid, idx[np.where(valid, (t // 3) % m, 0)], -1)
        tabs.append(tb)
    return units, tabs

wf = np.array([3.0 * 2.0 ** -a for a in range(1, A + 1)])
wi = np.array([3 * 2 ** (A - a) for a in range(1, A + 1)], dtype=np.int64)
for k in range(K0, K1 + 1):
    units, tabs = tables(k)
    W = np.ones(len(units))
    for _ in range(ITERS):
        Wx = np.append(W, 0.0)
        TW = np.min(np.stack([(wf[None, :] * Wx[tb]).sum(1) for tb in tabs]), 0); W = TW / TW.max()
    v = np.maximum(1, np.floor(W * (2 ** BITS - 1))).astype(np.int64)
    assert v.max() < 2 ** BITS
    vx = np.append(v, 0)
    S = np.min(np.stack([(wi[None, :] * vx[tb]).sum(1) for tb in tabs]), 0)   # exact int64, min over lifts
    den = (2 ** A) * v                                                          # < 2^56, exact
    i = int(np.argmin(S / den))                                                 # candidate minimizer
    P, Q = int(S[i]), int(den[i])
    # exact verification in Python integers: Q*S >= P*den for every unit
    ok = bool(np.all(S.astype(object) * Q >= den.astype(object) * P))
    rho = P / Q
    print(f"k={k:2d} types={len(units)} EXACT rho=P/Q={rho:.6f} verified={ok} => beta <= "
          f"{1 + math.log(Q / P) / math.log(3):.5f}", flush=True)
    del tabs
