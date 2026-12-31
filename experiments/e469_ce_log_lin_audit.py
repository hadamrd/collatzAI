"""e469: statement audit for BetCELog (Lemma CE step 2). Claim: in Z/3^n with n <= 2h+2, 4^(3^h j) = 1 + 3^(h+1) u j,
u = (4^(3^h) - 1)/3^(h+1) (u = 1 mod 3); and with v u = 1 mod 3^(n-h-1): 4^(3^h v y) = 1 + 3^(h+1) y for all y.
Wrong variants must fail: n = 2h+3; v without the inverse condition (v = 1 when u != 1 mod 3^(n-h-1)).
Usage: python e469_ce_log_lin_audit.py"""
def check(n, h):
    N = 3 ** n; u = (4 ** (3 ** h) - 1) // 3 ** (h + 1); assert u % 3 == 1
    lin = all(pow(4, 3 ** h * j, N) == (1 + 3 ** (h + 1) * u * j) % N for j in range(3 ** min(n, 7)))
    M = 3 ** max(n - h - 1, 0); v = pow(u, -1, M) if M > 1 else 1
    dl = all(pow(4, 3 ** h * v * y, N) == (1 + 3 ** (h + 1) * y) % N for y in range(3 ** min(n, 7)))
    dl_wrong = all(pow(4, 3 ** h * y, N) == (1 + 3 ** (h + 1) * y) % N for y in range(3 ** min(n, 7)))
    return lin, dl, dl_wrong, u % M == 1
for h in range(0, 5):
    for n in (2 * h + 1, 2 * h + 2, 2 * h + 3):
        lin, dl, wr, triv = check(n, h)
        print(f"h={h} n={n} ({'ok range' if n <= 2*h+2 else 'WRONG n'}): lin={lin} dlog={dl} | v=1 variant={wr} (u=1 mod M: {triv})")
