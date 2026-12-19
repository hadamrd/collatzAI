"""Bet 2' gap attack (orders (8) 1c): depth-r refinement of Theorem A on the minus half g = -e^z, z in 3Z_3.

For r-blocks w = (a, u_1..u_{r-1}) put l_w(z) = log((-1)^a Y_w(g)) = -a z + log W_u(z),  W_u = 1 + 3 Y_u
(tail-independent mod the precisions used; see bet2prime_outline DQ).  On a coset B = {z = z0 mod 3^(r-1)}
(i.e. g = g0 mod 3^(r-1)), a pair (w, w') with a != b, a = b mod 2 is CHARGED (needs Cauchy-Schwarz) iff
   aligned: l_w(z0) = l_w'(z0) mod 3^r        and
   flat:    (l_w(z1)-l_w(z0))/3^(r-1) = (l_w'(z1)-l_w'(z0))/3^(r-1) mod 3^r,   z1 = z0 + log(1+3^(r-1))-ish.
Charged weight w_{r+1}(B) = sum over signature classes of (mass^2 - same-first-letter mass^2).
Depth-r recursion (per coset): x_m <= A2 x_{m-1} + 3^r w_{r+1}(B) x_{m-r} + c_B,  so  rho_r = A2 + 3^r max_B w_{r+1}(B).
r = 2 must reproduce the outline's 9 w3^- (0.0101 at theta = 1/2).
Usage: python e222_thmA_depth.py RMAX AMAX theta1 theta2 ...
"""
import sys
from collections import defaultdict
import numpy as np

def vp3(k):
    v = 0
    while k % 3 == 0:
        k //= 3; v += 1
    return v

def log1p_3adic(x, N):
    """log(1+x) mod 3^N for x in 3Z (integer), exact 3-adic series."""
    M = 3 ** N
    s = 0; xp = 1
    k = 1
    while True:
        xp = xp * x % (3 ** (N + 40))
        # x^k/k : valuation >= k - v(k)
        if k - vp3(k) - 2 > N:   # crude stop: x in 3Z => v(x^k) >= k
            break
        vk = vp3(k); kp = k // 3 ** vk
        num = xp // (3 ** vk)
        term = num * pow(kp, -1, M) % M
        s = (s + (term if k % 2 == 1 else -term)) % M
        k += 1
    return s % M

def signatures(r, A):
    """For each coset rep g0 (g = g0 mod 3^(r-1), g = 2 mod 3): list of (key, a, ublock-index)."""
    import itertools
    N = 2 * r + 4
    MOD = 3 ** (N + 40)
    M = 3 ** N
    reps = [g for g in range(3 ** (r - 1)) if g % 3 == 2] if r >= 3 else [2]
    ublocks = list(itertools.product(range(1, A + 1), repeat=r - 1))
    R = 3 ** r; Q = 3 ** (r - 1)
    out = []
    for g0 in reps:
        vals = []
        for g in (g0, g0 * (1 + 3 ** (r - 1))):
            gi = pow(g, -1, MOD)
            z = log1p_3adic((-g) % MOD - 1, N)
            LW = []
            for u in ublocks:
                Y = 0; T = 0
                for i, x in enumerate(u):
                    T += x
                    Y = (Y + 3 ** i * pow(gi, T, MOD)) % MOD
                LW.append(log1p_3adic(3 * Y % MOD, N))
            vals.append((z, LW))
        (z0, L0), (z1, L1) = vals
        dz = (z1 - z0) % M
        sig = []
        for j in range(len(ublocks)):
            d0 = (L1[j] - L0[j]) % M
            for a in range(1, A + 1):
                s0 = (-a * z0 + L0[j]) % R
                dd = (-a * dz + d0) % M
                assert dd % Q == 0, "Lipschitz failure"
                sig.append(((a % 2, s0, (dd // Q) % R), a, j))
        out.append((g0, sig))
    return ublocks, out

def run(r, A, thetas):
    ublocks, cos = signatures(r, A)
    res = {}
    for th in thetas:
        p = np.array([(1 - th) * th ** (a - 1) for a in range(1, A + 1)])
        pu = [float(np.prod([p[x - 1] for x in u])) for u in ublocks] if r > 1 else [1.0]
        A2 = 3 * (1 - th) / (1 + th)
        worst = 0.0; per = []
        for g0, sig in cos:
            mass = defaultdict(float); massa = defaultdict(float)
            for key, a, j in sig:
                wgt = p[a - 1] * pu[j]
                mass[key] += wgt; massa[(key, a)] += wgt
            tot = sum(v * v for v in mass.values()) - sum(v * v for v in massa.values())
            per.append(tot); worst = max(worst, tot)
        res[th] = (A2, 3 ** r * worst, A2 + 3 ** r * worst, [3 ** r * t for t in per])
    return res

if __name__ == "__main__":
    RMIN, RMAX = map(int, sys.argv[1].split('-')) if '-' in sys.argv[1] else (2, int(sys.argv[1])); AMAX = int(sys.argv[2])
    thetas = [float(t) for t in sys.argv[3:]] or [0.5, 0.505, 0.52, 0.55, 0.6, 0.7]
    for r in range(RMIN, RMAX + 1):
        res = run(r, AMAX, thetas)
        for th, (A2, cs, rho, per) in res.items():
            print(f"r={r} A={AMAX} theta={th}: A2={A2:.6f}  3^r*w_(r+1)={cs:.6f}  rho_r={rho:.6f}  mean={sum(per)/len(per):.6f}  frac(rho<1)={sum(1 for x in per if A2+x<1)/len(per):.4f}  per-coset={[round(float(x),6) for x in per][:27]}", flush=True)
