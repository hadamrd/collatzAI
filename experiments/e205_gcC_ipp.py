"""e205 (attack C): the L^p prefix lower bound IP^(p)_m for the class head, p in (1,2].
F_p(n,k,l) := 3^{n(p-1)} sum_x (c(x)/N)^p  >=  IP^(p)_m := 3^{m(p-1)} sum_{|v|=m} (N_v/N)^p   (superadditivity + Jensen),
N_v = C(l-t-1, k-m-1) for a prefix of total t (there are C(t-1, m-1) of them).  p = 2 is attack A's Lemma 1.1.
Prediction (paper/gc_attack_C.md sec 3): growth rate ~ log A_p(theta_rho), A_p = 3^{p-1} sum q_a^p, theta_rho = 1 - 1/rho,
which is < 0 for 1 < p < q*(theta_rho): the obstruction that kills GC(rho) at p = 2, rho < 2 disappears.
usage: python e205_gcC_ipp.py"""
import math


def lC(a, b):
    if b < 0 or b > a:
        return -math.inf
    return math.lgamma(a + 1) - math.lgamma(b + 1) - math.lgamma(a - b + 1)


def lse(xs):
    xs = [x for x in xs if x > -math.inf]
    if not xs:
        return -math.inf
    M = max(xs)
    return M + math.log(sum(math.exp(x - M) for x in xs))


def logIP(k, l, m, p):
    lN = lC(l - 1, k - 1)
    terms = []
    for t in range(m, l - (k - m) + 1):
        terms.append(lC(t - 1, m - 1) + p * (lC(l - t - 1, k - m - 1) - lN))
    return m * (p - 1) * math.log(3) + lse(terms)


def logA(theta, p):
    # A_p = 3^{p-1} sum_a ((1-theta) theta^{a-1})^p = 3^{p-1} (1-theta)^p / (1 - theta^p)
    return (p - 1) * math.log(3) + p * math.log(1 - theta) - math.log(1 - theta ** p)


if __name__ == "__main__":
    ps = [1.05, 1.1, 1.2, 1.3, 1.5, 1.75, 2.0]
    for (n, l) in [(120, 212), (200, 345), (300, 510), (300, 495), (300, 540)]:
        k = n; rho = l / k; th = 1 - 1 / rho
        lN3 = lC(l - 1, k - 1) - n * math.log(3)
        print(f"n=k={n} l={l} rho={rho:.3f} theta_rho={th:.4f}  log(N/3^n)/log n = {lN3 / math.log(n):.3f}")
        for p in ps:
            best = max(((logIP(k, l, m, p), m) for m in range(1, k)), key=lambda z: z[0])
            print(f"   p={p:4.2f}: max_m log IP = {best[0]:9.3f} at m={best[1]:3d}"
                  f"   (= {best[0] / math.log(n):7.3f} log n)   log A_p(theta_rho) = {logA(th, p):+.4f}")
