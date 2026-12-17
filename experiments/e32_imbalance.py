"""Exp 32: the (EQ) imbalance along thin roots.

For a root y and each level n, the three lifts of (y mod 3^n) have densities d_n(lift).  Relative imbalance
   eta_n = 1 - min_lift d_n / mean_lift d_n      (what an adversary choosing the next digit can gain)
   loss_n = 1 - d_n(actual lift of y) / mean_lift d_n   (what this root actually loses)
(MIN) with delta = 0 needs the average of loss_n to tend to 0; a positive infimum needs sum loss_n < infinity.
Controls: the same statistic along random roots.  Uses the exact single-root evaluator of Exp 30.  Seconds."""
import sys, math, random
import numpy as np
sys.stdout.reconfigure(encoding='utf-8'); sys.path.insert(0, '.')
from e30_thin_search import Zroot, g


NDEPTH = 30; NR = 8
random.seed(7)
RS = [random.randrange(3 ** 31) for _ in range(NR)]


def ball(prefix, j, lam):
    """Density of the ball {y = prefix mod 3^j}: tree size at depth NDEPTH, averaged over NR random completions.
    (Z_n itself resolves only about 0.8 n digits, so the three lifts must be compared at a much larger depth.)"""
    gg = g(lam)
    return sum(Zroot(prefix + 3 ** j * r, NDEPTH, lam) for r in RS) / NR / gg ** NDEPTH


def profile(y, lam, nmax):
    out = []
    for n in range(2, nmax + 1):
        base = y % 3 ** n
        vals = [ball(base + t * 3 ** n, n + 1, lam) for t in range(3)]
        mean = sum(vals) / 3; act = vals[(y // 3 ** n) % 3]
        out.append((n, 1 - min(vals) / mean, 1 - act / mean, act))
    return out


def report(name, y, lam, nmax):
    pr = profile(y, lam, nmax)
    print(f"\n{name}: lambda={lam}  root={y}")
    print("   n    eta_n   loss_n    d_n     | block sums of loss_n and of eta_n")
    for n, eta, loss, d in pr:
        print(f"  {n:>2}  {eta:+.4f}  {loss:+.4f}  {d:.4f}")
    for lo, hi in ((2, 6), (7, 11), (12, 16), (17, nmax)):
        blk = [r for r in pr if lo <= r[0] <= hi]
        print(f"   levels {lo:>2}-{hi:>2}: sum loss = {sum(r[2] for r in blk):+.3f}   mean eta = {np.mean([r[1] for r in blk]):.4f}   mean |loss| = {np.mean([abs(r[2]) for r in blk]):.4f}")
    return pr


NM = 20
report("thin root (beam 500)", 420588999164, 2.0, NM)
report("thin root (beam 60)", 576233249924, 1.9, NM)
random.seed(1)
print("\ncontrol: 6 random class-2 roots, lambda=2: mean eta_n and mean |loss_n| by block")
acc = {}
for _ in range(6):
    y = 9 * random.randrange(3 ** 29) + 2
    for n, eta, loss, d in profile(y, 2.0, NM):
        acc.setdefault(n, []).append((eta, abs(loss)))
for lo, hi in ((2, 6), (7, 11), (12, 16), (17, NM)):
    e = [v[0] for n in range(lo, hi + 1) for v in acc[n]]; l = [v[1] for n in range(lo, hi + 1) for v in acc[n]]
    print(f"   levels {lo:>2}-{hi:>2}: mean eta = {np.mean(e):.4f}   mean |loss| = {np.mean(l):.4f}")
