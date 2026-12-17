"""Exp 81: validates Lean `syr_half_ladder` (PhaseEdgesQ.lean) by literal transcription of `syr`:
syr L P (n+1) (2x mod 3^(n+1)) <= 2 * syr (L+1) P (n+1) x, P a = 0 if a = 0 else 2^-a.
Also reports the slack ratio min over x of [2 syr(L+1)(x) - syr L(2x)] / syr L(2x) (0 = tight), and a control
where the hypothesis P a <= 2 P(a+1) fails (P a = 3^-a for a >= 1 ... gives P a = 3 P(a+1) > 2 P(a+1))."""
from functools import lru_cache
def make(L, P):
    @lru_cache(maxsize=None)
    def syr(n, x):
        if n == 0: return 1.0 if x == 0 else 0.0
        M = 3 ** n
        return sum(P(a) * syr(n - 1, (2 ** a * x % M) // 3) for a in range(L) if 2 ** a * x % M % 3 == 1)
    return syr
for name, P in [("Tao 2^-a", lambda a: 0.0 if a == 0 else 2.0 ** -a), ("control 3^-a", lambda a: 0.0 if a == 0 else 3.0 ** -a)]:
    L = 30; s1, s2 = make(L, P), make(L + 1, P)
    viol = 0; tot = 0; worst = 1e9
    for n in range(0, 6):
        M = 3 ** (n + 1)
        for x in range(M):
            lhs, rhs = s1(n + 1, 2 * x % M), 2 * s2(n + 1, x); tot += 1
            if lhs > rhs + 1e-15: viol += 1
            if lhs > 0: worst = min(worst, (rhs - lhs) / lhs)
    print(f"{name}: {viol}/{tot} violations, min relative slack {worst:.3e}")
