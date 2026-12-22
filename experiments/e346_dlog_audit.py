"""e346: statement audit for lean/BetDlog.lean.
(1) order_four: ord(4 mod 3^{n+1}) = 3^n for n = 0..11 (exact).  WRONG variant: 10 = 1 + 9 has order 3^{n-1} < 3^n
    (it is not a generator of 1 + 3Z mod 3^{n+1}), so "ord(10) = 3^n" must fail for n >= 1.
(2) four_pow_three_pow: 4^{3^m} = 1 + 3^{m+1} u with u = 1 mod 3, m <= 8 (exact).
(3) exists_iota / C_plancherel_dlog hypotheses for the discrete log are checked exactly by e344 (390 checks).
Usage: python e346_dlog_audit.py
"""
def order(a, M):
    x, k = a % M, 1
    while x != 1:
        x = x * a % M; k += 1
    return k
fails = 0
for n in range(0, 12):
    M = 3 ** (n + 1); o4 = order(4, M); o10 = order(10, M)
    ok = o4 == 3 ** n; wrong = (o10 == 3 ** n)
    fails += (not ok) + (wrong and n >= 1)
    print(f" n={n:2d}  ord(4)={o4:7d} = 3^n {ok}   ord(10)={o10:7d}  (wrong variant holds: {wrong})")
for m in range(0, 9):
    v = 4 ** (3 ** m) - 1; ok = v % 3 ** (m + 1) == 0 and (v // 3 ** (m + 1)) % 3 == 1
    fails += not ok
print(" four_pow_three_pow m<=8:", "ok" if fails == 0 else "FAIL")
print("FAILURES", fails)
