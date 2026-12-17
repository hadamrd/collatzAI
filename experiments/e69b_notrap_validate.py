"""Exp 69b: validate the translation of NoTrap.lean.
(1) toy_closure_bounded: random (s=+-1, b, p, q, R) with |p|<=R, |bq|<=2R and 3 | s p - b q  =>  |c| <= R.
(2) no_finite_trap (Collatz, a <= AMAX): BFS the live closure of random unit numerators p with unit denominator q;
    it must exceed any size cap (no finite closed set), while the toy closures (m=+-1, bounded offsets) stay finite.
(3) the proof's witness: for every unit p, q the branch chosen in the proof (a0 + 2K or a0 + 2K + 2) is valid, live,
    and gives |c| > |p|."""
import random

random.seed(69)
bad = 0
for _ in range(20000):
    s = random.choice((1, -1)); R = random.randint(1, 500); q = random.choice([v for v in range(-20, 21) if v % 3])
    p = random.randint(-R, R); bmax = (2 * R) // abs(q); b = random.randint(-bmax, bmax)
    if (s * p - b * q) % 3:
        continue
    c = (s * p - b * q) // 3
    bad += abs(c) > R
print("(1) toy_closure_bounded violations:", bad)


def live_closure(p0, q, cap, AMAX=40):
    seen = {p0}; todo = [p0]
    while todo:
        p = todo.pop()
        for a in range(1, AMAX + 1):
            t = 2 ** a * p - q
            if t % 3 == 0 and (t // 3) % 3 and t // 3 not in seen:
                seen.add(t // 3); todo.append(t // 3)
                if len(seen) > cap:
                    return None
    return seen


fin = 0
for _ in range(300):
    q = random.choice([v for v in range(-30, 31) if v % 3]); p = random.choice([v for v in range(-300, 301) if v % 3])
    fin += live_closure(p, q, 5000) is not None
print("(2) Collatz live closures that stayed finite (<= 5000):", fin, "of 300")

bad = 0
for _ in range(20000):
    q = random.choice([v for v in range(-10 ** 4, 10 ** 4) if v % 3]); p = random.choice([v for v in range(-10 ** 4, 10 ** 4) if v % 3])
    K = 3 * abs(p) + abs(q)
    K = min(K, 400)                                   # keep integers small; 2^K > 3|p|+|q| still holds for K >= 15
    a0 = 1 if (2 * p - q) % 3 == 0 else 2
    a = a0 + 2 * K; c = (2 ** a * p - q) // 3
    assert (2 ** a * p - q) % 3 == 0
    if c % 3 == 0:
        a += 2; c = (2 ** a * p - q) // 3
    bad += not ((2 ** a * p - q) % 3 == 0 and c % 3 != 0 and abs(c) > abs(p))
print("(3) proof-witness failures:", bad)
