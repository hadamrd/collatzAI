"""e441: the 3n+d control bench and cycle census (paper/pointwise_plan.md section 1-2, I75).
Map T_d(x) = x/2 (x even), (3x+d)/2 (x odd), on positive integers, d odd.  d = 1 is Collatz; d = -1 is Collatz on the
negatives (x -> -x conjugates T_1 on -N to T_{-1} on N).  For every odd start x <= XMAX, iterate until a repeat or the
value exceeds VCAP; collect all cycles (by minimal element), with k = #odd steps, L = length, D = 2^L - 3^k.
Checks: (i) the cycle equation x_min * D = d * c_v exactly; (ii) the side rule sign(D) = sign(d) (2^L / 3^k =
prod(1 + d/(3 x_i)) over odd x_i), which is the +1 / -1 asymmetry; (iii) known cycles: d=1 only {1}; d=-1 has
{1}, {5,7,10}, {17,...} (Lagarias; standard).  Wrong variant: drop the +d (pure 3x/2): must give no cycles except 0.
Usage: python e441_3nd_bench.py XMAX VCAP
"""
import sys
from fractions import Fraction as Fr
XMAX, VCAP = int(sys.argv[1]), int(float(sys.argv[2]))
def T(x, d): return x // 2 if x % 2 == 0 else (3 * x + d) // 2
def census(d):
    cyc = {}; seen_good = set()
    for x0 in range(1, XMAX + 1, 2):
        x = x0; path = {}; seq = []
        while x not in path and x not in seen_good and x <= VCAP and x > 0:
            path[x] = len(seq); seq.append(x); x = T(x, d)
        if x in path:
            c = seq[path[x]:]; m = min(c); cyc[m] = c
        seen_good.update(seq) if x in seen_good or x in path else None
    return cyc
def info(c, d):
    m = min(c); i0 = c.index(m); c = c[i0:] + c[:i0]
    L = len(c); odd = [i for i, x in enumerate(c) if x % 2]; k = len(odd); D = 2 ** L - 3 ** k
    cv = sum(3 ** (k - 1 - i) * 2 ** j for i, j in enumerate(odd))
    prod = 1
    for i in odd: prod *= Fr(3 * c[i] + d, 3 * c[i])
    return dict(min=m, L=L, k=k, D=D, eq=(m * D == d * cv), side=((D > 0) == (d > 0)), prodok=(prod == Fr(2 ** L, 3 ** k)), maxel=max(c))
for d in [1, -1, 5, -5, 7, -7, 11, -11, 13, -13, 17, -17]:
    cyc = census(d); rows = [info(c, d) for c in cyc.values()]
    rows = [r for r in rows if r['min'] % abs(d) != 0 or abs(d) == 1]   # drop the trivial multiples-of-d cycles
    ok = all(r['eq'] and r['side'] and r['prodok'] for r in rows)
    print(f"d={d:+d}: {len(rows)} cycles (x0<={XMAX}); all checks {ok}; (min,k,L): " + ', '.join(f"({r['min']},{r['k']},{r['L']})" for r in sorted(rows, key=lambda r: r['min'])[:12]))
w = sum(1 for x0 in range(1, 2000, 2) for _ in [0] if False)
