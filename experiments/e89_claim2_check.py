"""e89: numeric sanity checks for Claim 2' (paper/hochman_3adic.md, Step 2').

(I)  Alignment inequality on Z/3^N, X ~ tau, Y ~ nu independent, Z = X+Y:
       H(Z,[k0,N)) - H(X,[k0,N)) >= (1/m) * sum_{k=k0}^{N-m} E_{a,b} f(p_{k,a}, q_{k,b})
     where f(p,q) = H(p*q) - H(p) on Z/3^m and p_{k,a}, q_{k,b} are conditional window laws.
(B1) Equality case on Z/3^m: H(p*q) = H(p) iff exists i: p is 3^i Z/3^m-invariant and
     supp q lies in one coset of 3^i Z/3^m.  Checked on random structured / perturbed pairs.

Small sizes only (N <= 6, m <= 3); runs in seconds.
"""
import numpy as np

rng = np.random.default_rng(89)


def H(p):
    p = p[p > 1e-300]
    return float(-(p * np.log(p)).sum())


def conv(p, q):  # cyclic convolution on Z/n
    n = len(p)
    r = np.zeros(n)
    for v in np.nonzero(q)[0]:
        r += q[v] * np.roll(p, v)
    return r


def cond_window(law, k, m):
    """dict a -> (P(prefix=a), window law on Z/3^m) for law on Z/3^N; digits [k,k+m)."""
    N3 = len(law)
    out = {}
    for x in range(N3):
        if law[x] == 0:
            continue
        a = x % 3**k
        w = (x // 3**k) % 3**m
        pa, wl = out.get(a, (0.0, np.zeros(3**m)))
        wl = wl.copy()
        wl[w] += law[x]
        out[a] = (pa + law[x], wl)
    return {a: (pa, wl / pa) for a, (pa, wl) in out.items()}


def Hrange(law, lo, hi):
    def red(e):
        r = np.zeros(3**e)
        np.add.at(r, np.arange(len(law)) % 3**e, law)
        return r
    return H(red(hi)) - H(red(lo))


def check_alignment(trials=200, N=6, m=2, k0=1):
    worst = np.inf
    for _ in range(trials):
        n = 3**N
        # sparse random laws so that structure varies
        tau = rng.random(n) ** rng.uniform(1, 8) * (rng.random(n) < rng.uniform(0.05, 1))
        nu = rng.random(n) ** rng.uniform(1, 8) * (rng.random(n) < rng.uniform(0.02, 0.5))
        if tau.sum() == 0 or nu.sum() == 0:
            continue
        tau /= tau.sum(); nu /= nu.sum()
        Z = conv(tau, nu)
        lhs = Hrange(Z, k0, N) - Hrange(tau, k0, N)
        rhs = 0.0
        for k in range(k0, N - m + 1):
            P = cond_window(tau, k, m); Q = cond_window(nu, k, m)
            for a, (pa, pw) in P.items():
                for b, (qb, qw) in Q.items():
                    rhs += pa * qb * (H(conv(pw, qw)) - H(pw))
        rhs /= m
        worst = min(worst, lhs - rhs)
    return worst


def structured_pair(m):
    i = rng.integers(0, m + 1)
    n = 3**m
    base = rng.random(3**i) ** 3  # law of digits < i
    p = np.zeros(n)
    for x in range(n):
        p[x] = base[x % 3**i] / 3 ** (m - i)  # uniform on digits >= i
    p /= p.sum()
    c = rng.integers(0, 3**i) if i > 0 else 0
    q = np.zeros(n)
    coset = [x for x in range(n) if x % 3**i == c]
    q[coset] = rng.random(len(coset)) ** 3 * (rng.random(len(coset)) < 0.7)
    if q.sum() == 0:
        q[coset[0]] = 1
    q /= q.sum()
    return p, q


def is_structured(p, q, m, tol=1e-12):
    n = 3**m
    for i in range(m + 1):
        K = 3**i
        sq = np.nonzero(q > tol)[0]
        if len({int(v) % K for v in sq}) != 1:
            continue
        ok = all(np.allclose(p, np.roll(p, K * t), atol=1e-12) for t in range(1, 3 ** (m - i)))
        if ok:
            return True
    return False


def check_equality(trials=2000, m=3):
    bad = 0
    for _ in range(trials):
        if rng.random() < 0.5:
            p, q = structured_pair(m)
        else:
            p = rng.random(3**m) ** rng.uniform(1, 6); p /= p.sum()
            q = (rng.random(3**m) < 0.15) * rng.random(3**m)
            if q.sum() == 0:
                q[0] = 1
            q /= q.sum()
        f = H(conv(p, q)) - H(p)
        eq = f < 1e-10
        if eq != is_structured(p, q, m):
            bad += 1
    return bad


if __name__ == "__main__":
    w = check_alignment()
    print(f"(I)  min over trials of LHS - RHS = {w:.3e}  (must be >= -1e-12)")
    b = check_equality()
    print(f"(B1) mismatches between f==0 and structure: {b} / 2000")
