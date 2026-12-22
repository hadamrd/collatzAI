"""e359: statement audit for lean/BetJet.lean (parity law at the barrier h = -1; paper/half_ae_lq.md §7 claim 1).

Exact integers, BetT1 conventions: Dh(E,F,n,h) = sum_{i<n} 3^i (h^{E i} - h^{F i}).
(1) Dh_sub_Dh_neg_one: (h+1) | Dh(h) - Dh(-1)                       random E, F, n, h.
(2) parity_law_neg_one: N <= n: 3^N | Dh(-1)  <=>  E i = F i mod 2 for i < N.
(3) parity_val_exact: agree below J, differ at J < n  =>  v3(Dh(-1)) = J exactly.
(4) parity_law_shell: N <= n, N <= s, 3^s | h+1: 3^N | Dh(h) <=> first N parities agree.
WRONG variants (each must fail somewhere): (4') hypothesis N <= s+1 instead of N <= s;
(3') v3(Dh(-1)) = J+1 (1-based J); (2') parity of letters replaced by "E i = F i mod 3".
Usage: python e359_jet_parity_audit.py      (seconds)
"""
import random
def v3(x):
    if x == 0: return 10**9
    v = 0
    while x % 3 == 0: x //= 3; v += 1
    return v
def Dh(E, F, n, h): return sum(3**i * (h**E[i] - h**F[i]) for i in range(n))
random.seed(359)
fail = [0]*5; wrong = [0]*3; cnt = 0
for _ in range(4000):
    n = random.randint(1, 7)
    E = [random.randint(0, 12) for _ in range(n)]; F = [random.randint(0, 12) for _ in range(n)]
    if random.random() < 0.6:   # force long parity agreement
        k = random.randint(0, n)
        for i in range(k): F[i] = E[i] + 2*random.randint(-3, 3) if E[i] >= 6 else E[i] + 2*random.randint(0, 3)
    h = random.randint(-500, 500)
    d1, dm = Dh(E, F, n, h), Dh(E, F, n, -1)
    if (d1 - dm) % (h + 1 if h != -1 else 1) != 0: fail[1] += 1
    for N in range(n + 1):
        lhs = dm % 3**N == 0; rhs = all(E[i] % 2 == F[i] % 2 for i in range(N))
        if lhs != rhs: fail[2] += 1
        if lhs != all(E[i] % 3 == F[i] % 3 for i in range(N)): wrong[2] += 1
    J = next((i for i in range(n) if E[i] % 2 != F[i] % 2), None)
    if J is not None:
        if v3(dm) != J: fail[3] += 1
        if v3(dm) != J + 1: wrong[1] += 1
    s = random.randint(0, 6); u = random.randint(-200, 200); hs = -1 + 3**s * u
    ds = Dh(E, F, n, hs)
    for N in range(min(n, s) + 1):
        if (ds % 3**N == 0) != all(E[i] % 2 == F[i] % 2 for i in range(N)): fail[4] += 1
    N = s + 1
    if N <= n and (ds % 3**N == 0) != all(E[i] % 2 == F[i] % 2 for i in range(N)): wrong[0] += 1
    cnt += 1
print(f"cases {cnt}; failures (1)-(4): {fail[1:]} (must be 0); wrong variants (4'),(3'),(2') hits: {wrong} (each must be > 0)")
