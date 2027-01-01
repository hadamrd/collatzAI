"""e498: statement audit (Python side) for Lean BetRenewSerg (E1 renewal port, step R1).

Claim (Lean `serg_cat_eq`): if prefixes u, v of length l have equal totals and equal prefix parts
  pre(u) = sum_{i<l} 3^i h^{u_0+..+u_i}  (mod 3^{l+r}, h = g^{-1}),
then serg_{l+r}(u.t) = serg_{l+r}(v.t') whenever serg_r(t) = serg_r(t').

Checks (exact integer arithmetic mod 3^N):
  1. serg_split identity on random words and g.
  2. At g = the 3-adic root of x^2 + x + 3 mod 3^N (Hensel, g = 2 mod 3), every e497 block pair (u, v)
     satisfies hT and hA, and random colliding tail pairs give colliding words (the intended use).
  3. Wrong variants: (a) drop hA (equal totals, pre differs): collisions fail;
     (b) drop hT (pre equal, totals differ, l >= 2): search for a failure of the conclusion.
Usage: python e498_serg_cat_audit.py
"""
import random
import importlib.util
import sys
random.seed(7)


def serg(g, n, a):
    M = 3 ** n
    h = pow(g, -1, M)
    s, T = 0, 0
    for i in range(n):
        T += a[i]
        s += pow(3, i, M) * pow(h, T, M)
    return s % M


def pre(g, N, l, a):
    M = 3 ** N
    h = pow(g, -1, M)
    s, T = 0, 0
    for i in range(l):
        T += a[i]
        s += 3 ** i * pow(h, T, M)
    return s % M


def root_E1(N):                      # Hensel lift of x^2 + x + 3 = 0, x = 2 mod 3
    x, M = 2, 3
    for k in range(2, N + 1):
        M = 3 ** k
        for c in range(3):
            y = x + c * 3 ** (k - 1)
            if (y * y + y + 3) % M == 0:
                x = y
                break
        else:
            raise SystemExit("Hensel failed")
    return x


# 1. split identity
bad = 0
for _ in range(2000):
    l, r = random.randint(0, 6), random.randint(0, 6)
    g = random.choice([2, 5, 8, 11, 14, 7, 4])
    a = [random.randint(0, 5) for _ in range(l + r)]
    N = l + r
    M = 3 ** N
    h = pow(g, -1, M)
    tail = sum(3 ** i * pow(h, sum(a[l:l + i + 1]), M) for i in range(r)) % M
    lhs = serg(g, N, a)
    rhs = (pre(g, N, l, a) + 3 ** l * pow(h, sum(a[:l]), M) * tail) % M
    bad += lhs != rhs
    if r > 0 and serg(g, r, a[l:]) != tail % 3 ** r:
        bad += 1
print("1. split identity / cast_tail violations:", bad)

# 2. the intended use at E1 with e497's blocks (window 7, 6)
spec = importlib.util.spec_from_file_location("e497", "e497_e1_blocks.py")
sys.argv = ["e497", "7", "6", "0.501"]
import io, contextlib
buf = io.StringIO()
with contextlib.redirect_stdout(buf):
    e497 = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(e497)
blocks = e497.blocks
bad2 = checked = 0
for (u, v) in random.sample(blocks, 120):
    l = len(u)
    for r in range(0, 7):
        N = l + r
        g = root_E1(N)
        assert sum(u) == sum(v)
        if pre(g, N, l, u) != pre(g, N, l, v):
            bad2 += 1
            continue
        for _ in range(15):
            t = [random.randint(1, 4) for _ in range(r)]
            # a colliding tail: either t itself, or a random partner that collides at level r
            t2 = t[:] if random.random() < 0.5 else [random.randint(1, 4) for _ in range(r)]
            if serg(g, r, t) != serg(g, r, t2):
                continue
            checked += 1
            bad2 += serg(g, N, list(u) + t) != serg(g, N, list(v) + t2)
print(f"2. E1 blocks: hA failures or collision failures: {bad2}  (collision cases checked {checked})")

# 3a. drop hA
fail_a = tot = 0
for _ in range(3000):
    l, r = random.randint(2, 5), random.randint(1, 4)
    g = random.choice([2, 5, 8])
    u = [random.randint(1, 4) for _ in range(l)]
    v = u[:]
    random.shuffle(v)
    if u == v or pre(g, l + r, l, u) == pre(g, l + r, l, v):
        continue
    t = [random.randint(1, 4) for _ in range(r)]
    tot += 1
    fail_a += serg(g, l + r, u + t) != serg(g, l + r, v + t)
print(f"3a. drop hA: conclusion fails in {fail_a}/{tot} cases (must be > 0; expected all)")

# 3b. drop hT
fail_b = tot_b = 0
for _ in range(200000):
    l, r = random.randint(2, 4), random.randint(1, 3)
    g = random.choice([2, 5, 8, 11])
    u = [random.randint(1, 9) for _ in range(l)]
    v = [random.randint(1, 9) for _ in range(l)]
    if sum(u) == sum(v) or pre(g, l + r, l, u) != pre(g, l + r, l, v):
        continue
    t = [random.randint(1, 4) for _ in range(r)]
    tot_b += 1
    fail_b += serg(g, l + r, u + t) != serg(g, l + r, v + t)
print(f"3b. drop hT: conclusion fails in {fail_b}/{tot_b} cases with pre equal, totals different")
