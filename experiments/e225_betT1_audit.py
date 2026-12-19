"""Audit of experiments/lean/BetT1.lean on exact integers (no floats).

Lean statements tested, with arbitrary exponent sequences E, F (the Lean lemmas do not assume partial sums):
  T1_card_le_one: E0 = F0 mod 2, 3 does not divide E0-F0  =>  #{0 <= h < 3^k : h%3==2, 3^k | D(h)} <= 1
  Z_parity:       E0 != F0 mod 2  =>  3 does not divide D(h) for h%3==2
  D_sub_D / T1_factor: D(h)-D(h') = (h-h') U with 3 not dividing U   (U computed from the Lean definition Uq)
Wrong variants that must fail:
  W1: drop "3 does not divide E0-F0"  -> some count >= 2
  W2: "no root at all" (count == 0)   -> must be contradicted by some count == 1
Positive side check (not a Lean statement): on the plus half h%3==1, U = a-b mod 3, so T1 also holds there
  (count <= 1 whenever 3 does not divide a-b, with no parity condition); reported as plus_bad (must be 0).
"""
import random

def Y(E, n, h): return sum(3 ** i * h ** E[i] for i in range(n))
def D(E, F, n, h): return Y(E, n, h) - Y(F, n, h)
def Sg(A, h, hp): return sum(h ** j * hp ** (A - 1 - j) for j in range(A))
def Uq(E, F, n, h, hp): return sum(3 ** i * (Sg(E[i], h, hp) - Sg(F[i], h, hp)) for i in range(n))

rng = random.Random(2026)
bad = 0; w1 = 0; w2 = 0; plus_bad = 0; tested = 0; maxc = 0
for trial in range(1500):
    n = rng.randint(1, 5); k = rng.randint(1, 6)
    a = rng.randint(1, 20); b = rng.randint(1, 20)
    E = [a] + [rng.randint(0, 25) for _ in range(n - 1)]
    F = [b] + [rng.randint(0, 25) for _ in range(n - 1)]
    M = 3 ** k
    def count(res):
        return sum(1 for h in range(M) if h % 3 == res and D(E, F, n, h) % M == 0)
    if a % 2 == b % 2 and (a - b) % 3 != 0:
        c = count(2); tested += 1; maxc = max(maxc, c)
        if c > 1: bad += 1
        h, hp = rng.choice(range(2, 200, 3)), rng.choice(range(2, 200, 3))
        U = Uq(E, F, n, h, hp)
        if D(E, F, n, h) - D(E, F, n, hp) != (h - hp) * U or U % 3 == 0: bad += 1
        if c == 1: w2 += 1
        if count(1) >= 2: plus_bad += 1
    elif a % 2 == b % 2 and a != b:
        if count(2) >= 2: w1 += 1
    elif a % 2 != b % 2:
        for h in range(2, 60, 3):
            if D(E, F, n, h) % 3 == 0: bad += 1
# plus half without any parity condition (Lean T1_card_le_one_plus)
pb2 = 0; pt = 0
for trial in range(800):
    n = rng.randint(1, 5); k = rng.randint(1, 6); M = 3 ** k
    a = rng.randint(1, 20); b = rng.randint(1, 20)
    if (a - b) % 3 == 0: continue
    E = [a] + [rng.randint(0, 25) for _ in range(n - 1)]; F = [b] + [rng.randint(0, 25) for _ in range(n - 1)]
    pt += 1
    if sum(1 for h in range(M) if h % 3 == 1 and D(E, F, n, h) % M == 0) > 1: pb2 += 1
print(f"plus half, no parity condition: pairs={pt} BAD={pb2}")
print(f"T1 pairs tested={tested} max count={maxc} BAD={bad}  W1 violated {w1}x  W2 violated {w2}x (both must be > 0)  plus-half side check bad={plus_bad}")
