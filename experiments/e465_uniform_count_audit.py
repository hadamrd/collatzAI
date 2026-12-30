"""e465: statement audit for El Jaouhari's PaperUniformCountMainStatement (Zenodo 24143728 Thm C).
Lean defs: collatz m = m/2 (even), (3m+1)/2 (odd); positiveTimedPredecessorCount a X T = #{1<=m<=X : exists j <= T, collatz^j m = a}.
Clause 1: exists absolute c>0, for all a>0, 3 does not divide a, X >= a: c X/a <= timed count at clock (2/log(4/3)) log(X/a).
Clause 2 (sharpness): for b < 2/log(4/3), timed count of a=1 at clock b log X is o(X).
Check: exact first-hitting times of a for all m <= X (numpy). Report the ratio count*a/X at the critical clock, and the
fraction for b = 0.8, 0.9 times critical (must decay with X); wrong variant b = 1.1 times critical (must NOT decay).
Note: c is existential, so clause 1 cannot be falsified numerically; only its constant can be bounded.
Usage: python e465_uniform_count_audit.py XMAX
"""
import sys, math
import numpy as np
XMAX = int(sys.argv[1]); crit = 2 / math.log(4 / 3)
def hit_times(a, X, maxsteps=3000):
    m = np.arange(1, X + 1, dtype=np.int64); t = np.full(X, -1, dtype=np.int64)
    idx = np.arange(X); cur = m.copy(); step = 0
    while idx.size and step <= maxsteps:
        done = cur == a; t[idx[done]] = step; idx, cur = idx[~done], cur[~done]
        cur = np.where(cur % 2 == 0, cur // 2, (3 * cur + 1) // 2); step += 1
    return t
for a in (1, 5, 7):
    t = hit_times(a, XMAX)
    for X in (10 ** 4, 10 ** 5, 10 ** 6, XMAX):
        if X > XMAX: continue
        tt = t[:X]; reached = tt >= 0
        row = [f"a={a} X={X:>8d} untimed*a/X={reached.sum()*a/X:.3f}"]
        for f in (0.8, 0.9, 1.0, 1.1):
            T = f * crit * math.log(X / a); row.append(f"clock {f:.1f}xcrit: {((tt >= 0) & (tt <= T)).sum()*a/X:.4f}")
        print("  ".join(row))
