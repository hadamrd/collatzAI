"""e408b: tail of the shell sup-norm collision valuation phi(s) = min_{g in shell s} v3 D(g) for random pairs of words
(distinct first letters), I52 master condition E_pairs[3^phi(s)] < infinity.
phi estimated as min over NPT random shell points (upper bound on the true min), words of length L, cap C <= L.
Prints P(phi >= j) * 3^j (flat ~ diverging energy, decaying ~ finite) and the exact-tie heuristic A2^j.
Usage: python e408b_sup_energy.py THETA NSAMP [L=26] [seed]
"""
import sys, random
th = float(sys.argv[1]); NS = int(sys.argv[2]); L = int(sys.argv[3]) if len(sys.argv) > 3 else 26
random.seed(int(sys.argv[4]) if len(sys.argv) > 4 else 9); C = L - 2; MOD = 3 ** (C + 1); NPT = 6; SH = (1, 2, 3)
A2 = 3 * (1 - th) / (1 + th)
def geo():
    a = 1
    while random.random() < th: a += 1
    return a
def v3(x):
    x %= MOD
    if x == 0: return C
    k = 0
    while x % 3 == 0: x //= 3; k += 1
    return min(k, C)
pts = {s: [pow((-1 + 3 ** s * random.choice([u for u in range(1, 3 ** 6) if u % 3])) % MOD, -1, MOD) for _ in range(NPT)] for s in SH}
hist = {s: [0] * (C + 1) for s in SH}; n = 0
for _ in range(NS):
    w = [geo() for _ in range(L)]; wp = [geo() for _ in range(L)]
    if w[0] == wp[0]: continue
    n += 1
    if (w[0] - wp[0]) % 2: 
        for s in SH: hist[s][0] += 1
        continue
    S = [0] * L; Sp = [0] * L; a = b = 0
    for i in range(L): a += w[i]; b += wp[i]; S[i] = a; Sp[i] = b
    for s in SH:
        v = min(v3(sum(3 ** i * (pow(h, S[i], MOD) - pow(h, Sp[i], MOD)) for i in range(L))) for h in pts[s])
        hist[s][v] += 1
print(f"theta={th} A2={A2:.5f} pairs(distinct first)={n} L={L}")
print(" j  " + "  ".join(f"3^j P(phi(s={s})>=j)" for s in SH) + "   A2^j")
for j in range(0, C + 1):
    tails = [sum(hist[s][j:]) / n for s in SH]
    if max(tails) == 0: break
    print(f"{j:2d}  " + "  ".join(f"{3**j*t:18.4f}" for t in tails) + f"   {A2**j:.4f}")
