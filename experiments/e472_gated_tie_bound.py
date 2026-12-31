"""e472: shared-prefix tie lower bound for the fixed-total (gated) collision energy.
Prop (PROVED paper, elementary): for words of n letters, total s, uniform, modulus 3^m (m >= n letters' offsets; here m = n),
  Qfix(n,s) = 2*3^(n-1) sum_r p(r)^2  >=  LB_j := 3^j * sum_t C(t-1,j-1) * [C(s-t-1,n-j-1)/C(s-1,n-1)]^2   for every 1 <= j < n.
(p = sum over prefixes of length j of w(prefix) * pushforward of the rest's law by an injective affine map; drop cross terms;
 rest's collision >= 1/#units.)  Consequence: for mu = s/n < 2, max_j LB_j grows exponentially (slope ln A2(q) at j=0,
 q = 1-1/mu, A2 = 3(1-q)/(1+q) > 1); for mu > 2 it does not.
Check 1: LB <= Qfix(e471) at n <= 11.  Check 2: (1/n) log max_j LB_j for n up to 2000; control mu >= 2 gives no growth.
Usage: python e472_gated_tie_bound.py"""
from math import comb, log, lgamma, exp
def lC(a, b): return lgamma(a + 1) - lgamma(b + 1) - lgamma(a - b + 1) if 0 <= b <= a else float("-inf")
def logLB(n, s, j):
    best = []; base = lC(s - 1, n - 1)
    for t in range(j, s - (n - j) + 1):
        v = lC(t - 1, j - 1) + 2 * (lC(s - t - 1, n - j - 1) - base)
        if v > float("-inf"): best.append(v)
    M = max(best); return j * log(3) + M + log(sum(exp(b - M) for b in best))
QFIX = {(8, 14): 3.604, (8, 16): 1.903, (11, 19): 5.048, (11, 22): 2.082, (10, 15): 21.372, (11, 20): 3.384}
for (n, s), q in QFIX.items():
    lb = max(exp(logLB(n, s, j)) for j in range(1, n))
    print(f"n={n} s={s}: Qfix={q:.3f}  LB={lb:.3f}  ok={lb <= q + 1e-9}")
for mu in (1.65, 1.75, 1.85, 1.95, 2.0, 2.1):
    q = 1 - 1 / mu; A2 = 3 * (1 - q) / (1 + q); row = []
    for n in (100, 400, 1000, 2000):
        s = round(mu * n); js = range(1, n, max(1, n // 400))
        row.append(f"n={n}:{max(logLB(n, s, j) for j in js) / n:+.4f}")
    print(f"mu={mu}: ln A2(q)={log(A2):+.4f} | (1/n) ln max_j LB: " + " ".join(row))
