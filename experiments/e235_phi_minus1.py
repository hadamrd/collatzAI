"""e235: phi_r := f_r(B_r(-1)), the charged functional of the depth-r coset of g = -1, via an exact pair chain.

At g0 = -1 (exact representative of the coset; g1 = g0 (1 + 3^(r-1))):
  Y_w mod 3^r = sum_{i<r} 3^i eps_i,  eps_i = (-1)^{A_i}        (torsion lemma; injective: BetTorsion.signed_inj)
  D_w mod 3^r = -sum_{i<r} 3^i eps_i A_i + 3^(r-1) eps_0 T(A_0),  T(a) = a(a+1)/2
So a pair (u, v) with first letters a != b is charged iff eps_u = eps_v on r digits (letters of equal parity at every
position) and sum_{i<r} 3^i eps_i D_i = -3^(r-1) eps_0 (T(a) - T(b)) mod 3^r, with D_i = B_i - A_i.
Digit-by-digit with normalised carry ct_i = eps_i c_i:
  digit i < r-1 : 3 | ct + D,   then  ct' = (-1)^x (ct + D)/3,  D' = D + (y - x),  sgn' = sgn (-1)^x
  digit r-1     : ct + D + sgn*tau = 0 mod 3,  sgn = eps_{r-1} eps_0,  tau = T(a) - T(b) mod 3.
phi_r = 3^r * (weight of surviving paths).  Letters <= L (exact weights, not renormalised); |D| <= DM (mass dropped
beyond is reported as 'lost', an upper bound on the truncation error after multiplying by 3^r).
Usage: python e235_phi_minus1.py RMAX L DM theta1 theta2 ...
"""
import sys
import numpy as np


def run(RMAX, L, DM, th):
    p = np.array([(1 - th) * th ** (x - 1) for x in range(1, L + 1)])
    CM = DM // 2 + 1
    nC, nD = 2 * CM + 1, 2 * DM + 1
    # w[sigma][delta]: sum over x, y <= L, x = y mod 2, y - x = delta, (-1)^x = sigma of p_x p_y
    deltas = range(-(L - 1), L)
    w = {1: {}, -1: {}}
    for x in range(1, L + 1):
        for y in range(1, L + 1):
            if (x - y) % 2: continue
            s = 1 if x % 2 == 0 else -1
            w[s][y - x] = w[s].get(y - x, 0.0) + p[x - 1] * p[y - 1]
    # state W[sgn(0:+,1:-), tau(0..2), ct+CM, D+DM]
    W = np.zeros((2, 3, nC, nD))
    T = lambda a: a * (a + 1) // 2
    for a in range(1, L + 1):
        for b in range(1, L + 1):
            if a == b or (a - b) % 2: continue
            W[0, (T(a) - T(b)) % 3, CM, (b - a) + DM] += p[a - 1] * p[b - 1]
    Dv = np.arange(nD) - DM
    out = []
    lost = 0.0
    for r in range(1, RMAX + 1):
        # final-digit test at digit r-1 (needs r >= 2 to match e224's definition)
        if r >= 2:
            tot = 0.0
            for si, sg in ((0, 1), (1, -1)):
                for tau in range(3):
                    ct = (np.arange(nC) - CM)[:, None]
                    ok = ((ct + Dv[None, :] + sg * tau) % 3 == 0)
                    tot += float(W[si, tau][ok].sum())
            out.append((r, 3 ** r * tot, 3 ** r * lost))
        if r == RMAX: break
        # digit r-1 < RMAX-1 : require 3 | ct + D, aggregate by q = (ct + D)/3
        Wq = np.zeros((2, 3, nC, nD))
        qi = np.arange(nC) - CM
        for Di in range(nD):
            D = Di - DM
            ct = 3 * qi - D
            valid = (ct >= -CM) & (ct <= CM)
            Wq[:, :, valid, Di] = W[:, :, ct[valid] + CM, Di]
        N = np.zeros_like(W)
        for sg, wd in w.items():
            sflip = 0 if sg == 1 else 1
            qsrc = Wq if sg == 1 else Wq[:, :, ::-1, :]   # ct' = sg * q
            if sflip: qsrc = qsrc[::-1]                    # sgn' = sgn * sg
            for d, wt in wd.items():
                if d >= 0:
                    N[:, :, :, d:] += wt * qsrc[:, :, :, :nD - d]
                    lost += wt * float(qsrc[:, :, :, nD - d:].sum())
                else:
                    N[:, :, :, :nD + d] += wt * qsrc[:, :, :, -d:]
                    lost += wt * float(qsrc[:, :, :, :-d].sum())
        W = N
    return out


def main():
    RMAX, L, DM = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
    for th in [float(t) for t in sys.argv[4:]]:
        A2 = 3 * (1 - th) / (1 + th)
        res = run(RMAX, L, DM, th)
        print(f"theta={th}  1-A2={1 - A2:.6f}", flush=True)
        prev = None
        for r, phi, lost in res:
            ratio = f"{phi / prev:.4f}" if prev else "  -   "
            close = "CLOSES" if A2 + phi + lost < 1 else ""
            if r % int(__import__("os").environ.get("E235_EVERY", "1")) == 0 or r < 4: print(f"  r={r:2d} phi={phi:.6e} ratio={ratio} lost<={lost:.1e} {close}", flush=True)
            prev = phi


main()
