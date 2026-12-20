"""e233: statement audit for BetT1Count.T1_card_eq_one (night loop N4).

Claim (LEAN): k >= 1, E0 = F0 (mod 2), 3 does not divide E0 - F0  =>
  #{0 <= x < 3^k : x = 2 mod 3, 3^k | Dh(E,F,n+1,x)} = 1.
Wrong variants (must fail): (W1) drop 3 not| E0-F0; (W2) drop parity; (W3) k = 0.
"""
import random

random.seed(233)


def D(E, F, x):
    return sum(3 ** i * (x ** E[i] - x ** F[i]) for i in range(len(E)))


def count(E, F, k):
    M = 3 ** k
    return sum(1 for x in range(M) if x % 3 == 2 and D(E, F, x) % M == 0)


def sample(cond):
    while True:
        m = random.randint(1, 4)
        E = [random.randint(0, 8) for _ in range(m)]
        F = [random.randint(0, 8) for _ in range(m)]
        if cond(E, F):
            return E, F


ok = lambda E, F: E[0] % 2 == F[0] % 2 and (E[0] - F[0]) % 3 != 0
bad = tested = 0
for _ in range(400):
    E, F = sample(ok)
    for k in range(1, 6):
        tested += 1
        bad += count(E, F, k) != 1
print(f"claim: tested={tested} BAD={bad}")

w1 = sum(count(*sample(lambda E, F: E[0] % 2 == F[0] % 2 and (E[0] - F[0]) % 3 == 0 and E != F), 4) != 1
         for _ in range(200))
w2 = sum(count(*sample(lambda E, F: E[0] % 2 != F[0] % 2), 3) != 1 for _ in range(200))
E, F = sample(ok)
w3 = count(E, F, 0) != 1
print(f"W1 (3 | E0-F0) violations={w1}/200; W2 (parity differs) violations={w2}/200; W3 (k=0) violated={w3}")
