"""e350: brute-force check of the three claims behind the coarse Theorem A_r (e349), on explicit full words.

h-coordinates: Y_w(h) = sum_{i<m} 3^i h^{S_i}, Y'_w(h) = sum_i 3^i S_i h^{S_i - 1}, words of length m >= r with letters >= 1,
coset B = {h = h0 mod 3^(r-1)}, h0 = 2 mod 3, Delta = Y_w - Y_w'.  Claims, for every pair of words with distinct first
letters of the same parity:
 (DQ) for h, h' in B: Delta(h) - Delta(h') = (h - h') U with U = Y'_w(h0) - Y'_w'(h0) mod 3^(r-1)   [integer identity]
 (i)  if k = v3(Y'_w(h0) - Y'_w'(h0) mod 3^(r-1)) < r-1, the roots of Delta mod 3^m in B number <= 3^k;
 (ii) if not (i) and Delta(h0) != 0 mod 3^r: no root mod 3^m in B for m >= r.
WRONG variants: (i') bound 3^(k-1) must be violated somewhere; (DQ') U mod 3^r must fail somewhere.
Usage: python e350_coarse_cases_check.py      (about a minute)
"""
import random
random.seed(7)


def Y(w, h, M):
    s = 0; t = 0
    for i, x in enumerate(w):
        s += x; t += 3 ** i * pow(h, s, M)
    return t % M


def Yd(w, h, M):
    s = 0; t = 0
    for i, x in enumerate(w):
        s += x; t += 3 ** i * s * pow(h, s - 1, M)
    return t % M


def v3(x, cap):
    k = 0
    while k < cap and x % 3 == 0: x //= 3; k += 1
    return k


fails = {'DQ': 0, 'i': 0, 'ii': 0}; wrong = {'i': 0, 'DQ': 0}; cnt = {'i': 0, 'ii': 0, 'charged': 0, 'DQ': 0}
for trial in range(2500):
    r = random.choice([2, 3, 4]); m = r + random.choice([0, 1, 2])
    h0 = random.randrange(3 ** (r - 1)); h0 = h0 - h0 % 3 + 2
    while True:
        a = random.randint(1, 30); b = random.randint(1, 30)
        if a != b and (a - b) % 2 == 0: break
    rnd = lambda: [random.choice([1, 1, 2, 2, 3, 4, 5, 7, 12, 20]) for _ in range(m - 1)]
    w = [a] + rnd(); wp = [b] + rnd()
    if random.random() < 0.5:   # bias towards charged / near-charged pairs: shared tail
        wp = [b] + w[1:]
    M = 3 ** m; Mr = 3 ** (r - 1)
    # (DQ) exact integer check on random pairs in B (lifted to integers, big modulus to emulate Z)
    BIG = 3 ** (m + 8)
    for _ in range(3):
        h = h0 + Mr * random.randrange(3 ** 6); hp = h0 + Mr * random.randrange(3 ** 6)
        if h == hp: continue
        num = (Y(w, h, BIG) - Y(wp, h, BIG)) - (Y(w, hp, BIG) - Y(wp, hp, BIG))
        dd = h - hp; vd = v3(abs(dd), 100)
        # U = num / (h - hp) in Z_3: check divisibility and congruence mod 3^(r-1)
        if num % 3 ** vd: fails['DQ'] += 1; continue
        U = (num // 3 ** vd) * pow(dd // 3 ** vd, -1, 3 ** (m + 8 - vd)) % 3 ** (m + 8 - vd)
        Uc = (Yd(w, h0, BIG) - Yd(wp, h0, BIG))
        fails['DQ'] += (U - Uc) % Mr != 0; cnt['DQ'] += 1
        wrong['DQ'] += (U - Uc) % 3 ** r != 0
    Q = (Yd(w, h0, Mr) - Yd(wp, h0, Mr)) % Mr; k = v3(Q, r - 1)
    roots = sum(1 for t in range(3 ** (m - r + 1)) if (Y(w, h0 + Mr * t, M) - Y(wp, h0 + Mr * t, M)) % M == 0)
    if k < r - 1:
        cnt['i'] += 1; fails['i'] += roots > 3 ** k; wrong['i'] += roots > 3 ** (k - 1) if k >= 1 else roots > 1 / 3
    elif (Y(w, h0, 3 ** r) - Y(wp, h0, 3 ** r)) % 3 ** r:
        cnt['ii'] += 1; fails['ii'] += roots > 0
    else:
        cnt['charged'] += 1
print("cases:", cnt)
print("FAILURES (must be 0):", fails)
print("wrong variants (must be > 0): bound 3^(k-1) violated", wrong['i'], "; U mod 3^r violated", wrong['DQ'])
print("TOTAL FAIL", sum(fails.values()) + (wrong['i'] == 0) + (wrong['DQ'] == 0))
