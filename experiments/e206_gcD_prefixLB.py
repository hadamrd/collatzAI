"""e206 (attack D): prefix-diagonal lower bound for F(n,k,l) = 3^n sum_x (c(x)/N)^2.

For j <= min(k, n), O_k mod 3^j depends only on the prefix (a_1..a_j), and F is nondecreasing in n, so
  F(n,k,l) >= F(j,k,l) >= LB_j := 3^j * sum_s N(j,s) * (N(k-j, l-s) / N(k,l))^2,   N(a,b) = C(b-1, a-1).
(sum over prefixes v of P(prefix = v | class)^2; P depends on v only through s = A_j(v)).

Modes:
  python e206_gcD_prefixLB.py lb rho k1 k2 ...      max_j LB_j for l = round(rho k), plus log N - k log 3
  python e206_gcD_prefixLB.py rate rho ...          psi*(rho) = max_{f,sigma} psi(f,sigma), and log A2 = log(3/(2rho-1))
  python e206_gcD_prefixLB.py exact n k l           exact check LB_j <= F(j,k,l) <= F(n,k,l) via e202 class_counts (small)
"""
import sys, math


def lN(a, b):
    """log N(a,b) = log C(b-1, a-1); a >= 1, b >= a. N(0,0) = 1."""
    if a == 0:
        return 0.0 if b == 0 else -math.inf
    if b < a:
        return -math.inf
    return math.lgamma(b) - math.lgamma(a) - math.lgamma(b - a + 1)


def logLB(j, k, l):
    """log of LB_j (natural log)."""
    base = j * math.log(3) - 2 * lN(k, l)
    terms = []
    for s in range(j, l - (k - j) + 1):
        t = lN(j, s) + 2 * lN(k - j, l - s)
        if t > -math.inf:
            terms.append(t)
    m = max(terms)
    return base + m + math.log(sum(math.exp(t - m) for t in terms))


def g(r):
    return r * math.log(r) - (r - 1) * math.log(r - 1) if r > 1 else 0.0


def psi(f, sig, rho):
    rr = (rho - f * sig) / (1 - f)
    if rr <= 1:
        return -math.inf
    return f * math.log(3) + f * g(sig) + 2 * (1 - f) * g(rr) - 2 * g(rho)


def rate(rho):
    best = (-1, None, None)
    for i in range(1, 1000):
        f = i / 1000
        # optimal sigma solves g'(sig) = 2 g'(rr); scan
        for jj in range(1, 400):
            sig = 1 + jj / 100
            v = psi(f, sig, rho)
            if v > best[0]:
                best = (v, f, sig)
    return best


if __name__ == "__main__":
    mode = sys.argv[1]
    if mode == "lb":
        rho = float(sys.argv[2])
        print(f"rho={rho}  log A2 = {math.log(3 / (2 * rho - 1)):.5f}")
        print("     k     l   (logN - k log3)   best j   log LB_max   LB_max")
        for k in map(int, sys.argv[3:]):
            l = round(rho * k)
            best = max((logLB(j, k, l), j) for j in range(1, k + 1))
            print(f"{k:6d} {l:6d}   {lN(k, l) - k * math.log(3):12.2f}   {best[1]:6d}   {best[0]:10.3f}   {math.exp(min(best[0], 700)):.4g}")
    elif mode == "rate":
        for rho in map(float, sys.argv[2:]):
            v, f, sig = rate(rho)
            print(f"rho={rho}: psi*={v:.6f} at f={f}, sigma={sig};  log A2={math.log(3 / (2 * rho - 1)):.5f};  g(rho)-log3={g(rho) - math.log(3):.5f}")
    elif mode == "witness":
        # closed-form bound (PROVED, gc_attack_D.md Prop D2): l = 2k - 2t, j = 3t, prefix sum 4t:
        #   F(n,k,l) >= 3^(3t) N(3t,4t) N(k-3t, 2(k-3t))^2 / N(k,l)^2 >= (3/64) 4^l / ((4t+1)(k-3t) N(k,l)^2)
        # n = k.  Fixed C: hypothesis N >= 3^n n^C ?  conclusion F <= C n^C violated by the closed-form lower bound?
        rho = float(sys.argv[2]); C = float(sys.argv[3])
        print(f"rho={rho}, C={C}: n = k, l = 2k - 2t ~ rho k")
        print("     k     l   log(N/3^n n^C)   log F_closed   log(C n^C)   hyp holds & GC violated?")
        for k in map(int, sys.argv[4:]):
            t = round((2 - rho) * k / 2); l = 2 * k - 2 * t
            hyp = lN(k, l) - k * math.log(3) - C * math.log(k)
            cl = math.log(3 / 64) + l * math.log(4) - math.log((4 * t + 1) * (k - 3 * t)) - 2 * lN(k, l)
            rhs = math.log(C) + C * math.log(k)
            print(f"{k:6d} {l:6d}   {hyp:12.3f}   {cl:12.3f}   {rhs:10.3f}    {'YES' if hyp >= 0 and cl > rhs else 'no'}")
    elif mode == "exact":
        sys.path.insert(0, ".")
        from e202_gc_test import class_counts
        import numpy as np
        n, k, l = map(int, sys.argv[2:5])
        N = math.comb(l - 1, k - 1)
        for j in range(1, n + 1):
            c = class_counts(j, k, l).astype(object)
            F = 3 ** j * sum(int(x) ** 2 for x in c) / N ** 2
            print(f"j={j:2d}  F(j,k,l)={F:10.4f}   LB_j={math.exp(logLB(j, k, l)):10.4f}" if j <= k else "")
