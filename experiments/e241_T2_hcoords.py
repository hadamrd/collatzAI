"""e241: A6 (T2 in h = g^-1 coordinates), paper derivation checked exactly (orders 13 item 1).

Pair of words with first letters a != b, a = b mod 2, 3 | d = a - b (so 6 | d), second letters u1, v1.
Claims (h ranges over residues = 2 mod 3, i.e. h = -1 mod 3):
  Z2 : u1 != v1 mod 2  =>  D(h) != 0 mod 9 for every h.
  T2 : u1 = v1 mod 2 and sigma != 0 mod 3, sigma = (-1)^(a-1) [ d/3 + (-1)^u1 (u1 - v1) ],
       =>  (D(h) - D(h'))/(h - h') has valuation exactly 1 for h != h' (mod 3^k), and #roots of D mod 3^k <= 3.
  T3 : sigma = 0 mod 3  (charged at depth 2).
Global check: 9 * weight{T3 2-block pairs} must equal f_2 = 9 w3^- = 0.010084 at theta = 1/2 (e222/e224 value).
Wrong variant (must fail): sigma with + d/3 replaced by - d/3 (sign error) should break the T3 weight / root counts.
"""
import random
random.seed(241)

def D(E, F, h, M):
    return sum(pow(3, i) * (pow(h, E[i], M) - pow(h, F[i], M)) for i in range(len(E))) % M

def partial(w):
    s, out = 0, []
    for x in w: s += x; out.append(s)
    return out

def sigma(a, b, u1, v1, sgn=1):
    return ((-1) ** (a - 1) * (sgn * (a - b) // 3 + (-1) ** u1 * (u1 - v1))) % 3

def v3(x):
    if x == 0: return 99
    k = 0
    while x % 3 == 0: x //= 3; k += 1
    return k

K = 5; M = 3 ** K
hs = [h for h in range(M) if h % 3 == 2]
bad = {'Z2': 0, 'T2root': 0, 'T2U': 0}
tested = {'Z2': 0, 'T2': 0, 'T3': 0}
for _ in range(1500):
    a = random.randint(1, 20); b = a + 6 * random.choice([-3, -2, -1, 1, 2, 3])
    if b < 1: continue
    u = [random.randint(1, 8) for _ in range(K)]; v = [random.randint(1, 8) for _ in range(K)]
    E = partial([a] + u[:K - 1]); F = partial([b] + v[:K - 1])
    roots = [h for h in hs if D(E, F, h, M) == 0]
    if (u[0] - v[0]) % 2:
        tested['Z2'] += 1
        bad['Z2'] += any(D(E, F, h, 9) == 0 for h in range(2, 9, 3))
    elif sigma(a, b, u[0], v[0]) != 0:
        tested['T2'] += 1
        bad['T2root'] += len(roots) > 3
        h, h2 = random.sample(hs, 2)
        U = (D(E, F, h, 3 ** 12) - D(E, F, h2, 3 ** 12))
        if v3(h - h2) < 6: bad['T2U'] += v3(U) - v3(h - h2) != 1
    else:
        tested['T3'] += 1
print("tested", tested, "BAD", bad)

def T3_weight(theta, A=60, sgn=1):
    p = [(1 - theta) * theta ** (x - 1) for x in range(1, A + 1)]
    w = 0.0
    for a in range(1, A + 1):
        for b in range(1, A + 1):
            if a == b or (a - b) % 6: continue
            for u1 in range(1, A + 1):
                for v1 in range(u1 % 2 or 2, A + 1, 2) if False else range(1, A + 1):
                    if (u1 - v1) % 2: continue
                    if sigma(a, b, u1, v1, sgn) == 0:
                        w += p[a - 1] * p[b - 1] * p[u1 - 1] * p[v1 - 1]
    return 9 * w

print(f"9*w(T3) at theta=1/2: {T3_weight(0.5):.6f}  (target f_2 = 0.010084)")
print(f"9*w(T3) at theta=0.6: {T3_weight(0.6):.6f}  (target e224 r=2: 0.028342)")
print(f"wrong variant (-d/3) at 1/2: {T3_weight(0.5, sgn=-1):.6f}")

# Pairwise wrong variants (the weight is a<->b symmetric, so test the classification pair by pair).
def classify_bad(sig):
    random.seed(7); nbad = n = 0
    for _ in range(1500):
        a = random.randint(1, 20); b = a + 6 * random.choice([-3, -2, -1, 1, 2, 3])
        if b < 1: continue
        u = [random.randint(1, 8) for _ in range(K)]; v = [random.randint(1, 8) for _ in range(K)]
        if (u[0] - v[0]) % 2: continue
        E = partial([a] + u[:K - 1]); F = partial([b] + v[:K - 1])
        h, h2 = random.sample(hs, 2)
        if v3(h - h2) >= 6: continue
        U = D(E, F, h, 3 ** 12) - D(E, F, h2, 3 ** 12)
        predicted_T2 = sig(a, b, u[0], v[0]) != 0
        actual_T2 = v3(U) - v3(h - h2) == 1
        n += 1; nbad += predicted_T2 != actual_T2
    return n, nbad
print("correct sigma: (tested, mismatches) =", classify_bad(lambda a, b, u1, v1: sigma(a, b, u1, v1)))
print("W1 (-d/3):     (tested, mismatches) =", classify_bad(lambda a, b, u1, v1: sigma(a, b, u1, v1, -1)))
print("W2 (no (-1)^u1): (tested, mismatches) =", classify_bad(lambda a, b, u1, v1: ((a - b) // 3 + (u1 - v1)) % 3))
