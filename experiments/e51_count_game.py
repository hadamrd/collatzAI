"""Exp 51: counting (sum-min) version of the covering game = Theorem 21 with a non-constant potential V on units mod 3^m.
  (F_lam V)(s) = min_{lifts y of s mod 3^(m+1)} sum_{a<=A, child unit} lam^(alpha-a) V(child_a(y) mod 3^m).
If V > 0 and F_lam V >= V then pi_a(X) >= (minV/maxV) (X/(K a))^(log2 lam)  (phi(y) = V(y) y^-beta is superharmonic;
cut-set argument of Thm 21 / CutSet.lean).  F is monotone, concave, 1-homogeneous: spectral radius rho(lam) by power
iteration; lam* solves rho = 1; exponent gamma_m = log2 lam*.  Capping letters at A only lowers F (still sound).
Usage: python e51_count_game.py m [A]"""
import sys
import numpy as np
AL = np.log2(3)

def build(m, A):
    M, M1 = 3 ** m, 3 ** (m + 1)
    units = np.array([s for s in range(M) if s % 3], dtype=np.int64)
    idx = -np.ones(M, dtype=np.int64); idx[units] = np.arange(len(units))
    nxt, let = [], []
    for d in range(3):
        y = units + d * M
        cols_n, cols_a = [], []
        for a in range(1, A + 1):
            z = (pow(2, a, M1) * y) % M1
            ch = ((z - 1) // 3) % M
            ok = (z % 3 == 1) & (ch % 3 != 0)
            cols_n.append(np.where(ok, idx[ch], -1)); cols_a.append(np.where(ok, a, 0))
        nxt.append(np.stack(cols_n, 1)); let.append(np.stack(cols_a, 1))
    return nxt, let

def F(V, lam, nxt, let):
    out = None
    for d in range(3):
        w = np.where(nxt[d] >= 0, lam ** (AL - let[d]) * V[np.maximum(nxt[d], 0)], 0.0).sum(1)
        out = w if out is None else np.minimum(out, w)
    return out

def rho(lam, nxt, let, V=None, it=300):
    V = np.ones(len(nxt[0])) if V is None else V
    for _ in range(it):
        W = F(V, lam, nxt, let); r = W.max(); V = W / r
    W = F(V, lam, nxt, let)
    return (W / V).min(), (W / V).max(), V            # Collatz-Wielandt bounds: rho in [min, max]

if __name__ == "__main__":
    m = int(sys.argv[1]); A = int(sys.argv[2]) if len(sys.argv) > 2 else 24
    nxt, let = build(m, A)
    lo, hi, V = 1.5, 2.0, None
    for _ in range(18):
        mid = (lo + hi) / 2
        rmin, rmax, V = rho(mid, nxt, let, V)
        if rmin >= 1: lo = mid            # certificate F V >= V holds (lower CW bound >= 1)
        else: hi = mid
    rmin, rmax, V = rho(lo, nxt, let, V, 600)
    print(f"m={m} A={A}: lam*={lo:.5f}  certified F V >= {rmin:.6f} V  =>  exponent log2(lam) = {np.log2(lo):.4f}"
          f"   (minV/maxV = {V.min()/V.max():.3g})", flush=True)
