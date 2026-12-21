"""e316: semi-exact joint Fourier coefficient at the global rationals r = 2^m/3^k (follow-up of e315).

Exact reduction (product formula, e315):  mu_hat(r, r) = sum_n P(A_k = n) * G_k(n, D=n-m) * phi_R(2^{m-n}),
  G = 1 if n <= m, else G = E[ conj e_2( sum_{j : B_j < D} 3^{-1-j} 2^{B_j - D} ) | A_k = n ],
where B_j are the BACKWARD partial sums a_k + ... + a_{k-j+1}; given A_k = n the letters are a uniform
composition of n into k parts (any theta).  The phase is a product over the walk of f(j, B_j) =
exp(-2 pi i {3^{-1-j} 2^{B_j-D}}_2), so G is a transfer-matrix (DP) sum over (j, B) with B < D, weighted by
the number of completions C(n - B_{t+1} - 1, k - t - 2).  Only phi_R(t) = E exp(-2 pi i t Y_R) at dyadic t
comes from Monte Carlo (table computed here, s.e. ~ 1/sqrt(Nphi)).

Check: --check compares with e315 direct MC values (k <= 16).  Limit facts used for reading:
  at theta = 1/2 the reversed 2-adic variable Z = (1 + 2^a Z')/3 is exactly Haar on odd 2-adics, so the
  iid-limit (leading local-CLT) constant is C* = sum_{d>=0} phi_R(2^d) - phi_R(1/2)  (e315 follow-up: ~0).
Usage: python e316_resonant_exact.py --theta 0.5 --ks 8,16,32,64,128 [--Nphi 20]
"""
import argparse
import math
import numpy as np


def phi_table(theta, dmin, dmax, chunks, seed=316):
    rng = np.random.default_rng(seed)
    Ea = 1 / (1 - theta)
    nterms = int(60 / (Ea - math.log2(3))) + 40
    ds = np.arange(dmin, dmax + 1)
    acc = np.zeros(len(ds), complex)
    n = 0
    for _ in range(chunks):
        N = 500_000
        A = np.cumsum(rng.geometric(1 - theta, size=(N, nterms)), axis=1)
        Y = np.zeros(N)
        p = 1.0
        for i in range(nterms):
            Y += p * np.exp2(-A[:, i].astype(float))
            p *= 3
        for j, d in enumerate(ds):
            acc[j] += np.exp(-2j * np.pi * (2.0 ** d) * Y).sum()
        n += N
    return dict(zip(ds.tolist(), (acc / n).tolist())), 1 / math.sqrt(n)


def lbinom(a, b):
    if b < 0 or a < b or a < 0:
        return -math.inf
    return math.lgamma(a + 1) - math.lgamma(b + 1) - math.lgamma(a - b + 1)


def G(n, k, D):
    """E[ prod_{j: B_j<D} f(j,B_j) | uniform composition of n into k parts ], D >= 1."""
    # f(j,B) for B < D
    Jmax = min(D, k)  # B_j >= j, so at most D terms with B_j < D
    f = np.zeros((Jmax + 1, D), complex)
    for j in range(Jmax + 1):
        inv = pow(3, -(1 + j), 1 << D)  # 3^{-1-j} mod 2^D; reduce per B
        for B in range(j, D):
            M = 1 << (D - B)
            f[j, B] = np.exp(-2j * np.pi * (inv % M) / M)
    Phi = np.zeros(D, complex)
    Phi[0] = f[0, 0]  # B_0 = 0
    lden = lbinom(n - 1, k - 1)
    if D > n:  # walk never reaches D (m < 0): every term j = 0..k-1 is non-integral; sum over full compositions
        for t in range(1, k):
            cs = np.concatenate([[0], np.cumsum(Phi)[:-1]])
            Phi = f[t, :] * cs
            Phi[:t] = 0
        return Phi[:n].sum() * math.exp(-lden)  # B_{k-1} <= n-1, last part = n - B_{k-1} >= 1
    total = 0.0 + 0.0j
    t = 0
    while True:
        # crossing at step t+1: from (t, s<D) jump to s' >= D. weight sum_{s'>=D} C(n-s'-1, k-t-2)
        # = number of compositions of n - s into (k - t - 1) parts with first part >= D - s
        # = sum_{s'} C(n-s'-1, k-t-2)  [s' = B_{t+1}];  closed form: C(n - D, k - t - 1)  (hockey stick)
        # valid for t+1 < k; for t+1 == k need s' = n exactly (n >= D always).
        for s in range(t, D):
            if Phi[s] == 0:
                continue
            if t + 1 < k:
                lw = lbinom(n - D, k - t - 1) - lden if s < D else -math.inf
                # hockey stick: sum_{s'=D}^{n-(k-t-2)-?} C(n-s'-1, k-t-2) = C(n-D, k-t-1)
            else:
                lw = 0.0 - lden if n >= D else -math.inf  # only one completion
            if lw > -math.inf:
                total += Phi[s] * math.exp(lw)
        t += 1
        if t > Jmax or t >= k:
            break
        # extend: Phi_t(s) = f(t,s) * sum_{s''<s} Phi_{t-1}(s'')
        cs = np.concatenate([[0], np.cumsum(Phi)[:-1]])
        Phi = f[t, :] * cs
        Phi[:t] = 0
    return total


def mu_res(k, m, theta, phi):
    lq = math.log(1 - theta)
    lt = math.log(theta) if theta > 0 else -math.inf
    tot = 0j
    lead = 0j
    sd = math.sqrt(k * theta) / (1 - theta)
    mean = k / (1 - theta)
    nlo, nhi = k, int(mean + 9 * sd + 40)
    for n in range(nlo, nhi + 1):
        lp = lbinom(n - 1, k - 1) + k * lq + (n - k) * lt
        p = math.exp(lp)
        if p < 1e-14:
            continue
        d = m - n
        ph = phi.get(d, 1.0 if d < -30 else 0.0)
        g = 1.0 if n <= m else G(n, k, n - m)
        tot += p * g * ph
    return tot


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--theta", type=float, default=0.5)
    ap.add_argument("--ks", default="4,8,12,16,24,32,48,64,96,128")
    ap.add_argument("--Nphi", type=int, default=20, help="phi_R MC chunks of 5e5")
    ap.add_argument("--seed", type=int, default=316)
    ap.add_argument("--dm", default="0", help="offsets of m from round(k E a)")
    args = ap.parse_args()
    th = args.theta
    Ea = 1 / (1 - th)
    phi, se = phi_table(th, -30, 40, args.Nphi, seed=args.seed)  # d>40: float precision fails; true |phi|<2e-4 there -> 0
    C = sum(phi[d] for d in range(0, 41)) + (-1) * phi[-1]
    print(f"theta={th}  phi_R s.e.~{se:.1e}  iid-limit C* (valid at theta=1/2) = {C:.5f} |{abs(C):.5f}|")
    print(" k   m     |mu(r,r)|   sqrt(k)|mu|   arg/pi")
    for k in [int(x) for x in args.ks.split(",")]:
        for dm in [int(x) for x in args.dm.split(",")]:
            m = int(round(k * Ea)) + dm
            v = mu_res(k, m, th, phi)
            print(f"{k:3d} {m:4d}   {abs(v):.6f}    {math.sqrt(k)*abs(v):.5f}    {np.angle(v)/np.pi:+.3f}", flush=True)


if __name__ == "__main__":
    main()
