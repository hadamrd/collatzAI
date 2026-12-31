"""e468: statement audit for BetCEJet (Lemma CE step 1, l2_geometry 7.8e).
Claim: for a word w = (a_1..a_k), off(c, w) = c^{a_1}(1 + 3 off(c, w')), dZ(c, w) = c^{a_1}(a_1(1 + 3 off(c,w')) + 3 dZ(c,w')).
In Z/3^m with g a unit, c = g^{-1}, g' = g(1 + 3^h t), 2h >= m:  off(g'^{-1}, w) = off(c, w) - 3^h t dZ(c, w)  (mod 3^m).
Check exactly (Python ints) on random words; wrong variants must fail: (i) 2h = m-1, (ii) dZ without the a-term,
(iii) sign +.  Also check that off(c,w) reproduces the Syracuse offset sum_i 3^i c^{a_1+..+a_{i+1}} (reading order).
Usage: python e468_ce_offset_jet_audit.py
"""
import random
random.seed(468)
def off(c, w, N):
    if not w: return 0
    return pow(c, w[0], N) * (1 + 3 * off(c, w[1:], N)) % N
def dZ(c, w, N, aterm=True):
    if not w: return 0
    return pow(c, w[0], N) * ((w[0] if aterm else 0) * (1 + 3 * off(c, w[1:], N)) + 3 * dZ(c, w[1:], N, aterm)) % N
def trial(m, h, sign=-1, aterm=True, T=300):
    N = 3 ** m; bad = 0
    for _ in range(T):
        g = random.choice([x for x in range(2, 200) if x % 3])
        t = random.randrange(N); w = [random.randint(1, 9) for _ in range(random.randint(1, 12))]
        c = pow(g, -1, N); c2 = pow(g * (1 + 3 ** h * t), -1, N)
        bad += (off(c2, w, N) - (off(c, w, N) + sign * 3 ** h * t * dZ(c, w, N, aterm))) % N != 0
    return bad
for m in range(2, 10):
    h = (m + 1) // 2
    print(f"m={m} h={h}: fails {trial(m, h)}/300 | wrong 2h=m-1 (h={(m-1)//2 if m%2 else m//2 - 1}): "
          f"{trial(m, (m - 1) // 2 if m % 2 else m // 2 - 1) if m > 2 else 'n/a'} | no a-term: {trial(m, h, aterm=False)} | sign+: {trial(m, h, sign=1)}")
N = 3 ** 7; c = pow(5, -1, N); w = [2, 1, 3, 1, 4]
S = 0; acc = 0
for i, a in enumerate(w): acc += a; S += 3 ** i * pow(c, acc, N)
print("offset = Syracuse sum:", off(c, w, N) == S % N)

# BetCESerg.serg_jet: closed forms serg = sum 3^i c^{S_i}, zerg = sum 3^i S_i c^{S_i}; wrong variant uses a_i for S_i.
def serg(g, a, N): c = pow(g, -1, N); return sum(3 ** i * pow(c, sum(a[:i + 1]), N) for i in range(len(a))) % N
def zerg(g, a, N, wrong=False):
    c = pow(g, -1, N); return sum(3 ** i * (a[i] if wrong else sum(a[:i + 1])) * pow(c, sum(a[:i + 1]), N) for i in range(len(a))) % N
for m in range(2, 10):
    h = (m + 1) // 2; N = 3 ** m; bad = badw = 0
    for _ in range(300):
        g = random.choice([x for x in range(2, 300) if x % 3]); t = random.randrange(200)
        a = [random.randint(0, 9) for _ in range(m)]
        lhs = serg(g * (1 + 3 ** h * t), a, N)
        bad += lhs != (serg(g, a, N) - 3 ** h * t * zerg(g, a, N)) % N
        badw += lhs != (serg(g, a, N) - 3 ** h * t * zerg(g, a, N, True)) % N
    print(f"serg_jet m={m} h={h}: fails {bad}/300 | wrong (a_i for S_i): {badw}/300")
