"""e249: audit of BetA10b / BetA10bInf (Theorem A at theta = 101/200), exact Fractions.
Transcribes the Lean definitions: clsN, tres, rep, G, Cinf, Hm, Hp and checks:
  T3b_imp   T3b(a,u,b,v) => a = b mod 6 and clsN(tres a b, u%6, v%6)   (all a,b,u,v < 40)
            and the converse (for a != b) -- the bound is then exact, not just an upper bound
  C_le      truncated second-letter sum <= Cinf(r)  (K <= 30)
  w3_le + pairs_le'   w3_K <= S2_K (Hm + Hp)   (K <= 26), and the ratio w3_K / (S2_K (Hm+Hp)) -> 1
  rho_num   3 s + 9 s (Hm + Hp) <= 1 - 9/3500 at theta = 101/200 (s = (1-t)/(1+t))
Wrong variants:
  W1: the bound at theta = 1/2 must be >= 1 (theta* = 0.503973 lies above 1/2)
  (A planned W2 -- swapping Cinf(1) and Cinf(2) in Hm -- is NOT a wrong variant: Cinf(1) = Cinf(2) exactly, checked below.)
  W3: dropping the parity part of clsN makes T3b_imp's converse fail (the condition is not vacuous)."""
from fractions import Fraction as Fr

def T3b(a, u, b, v):
    if a % 2 != b % 2 or (a - b) % 3 or (a + u) % 2 != (b + v) % 2: return False
    return ((-1) ** a * ((a - b) // 3) + (-1) ** (a + u) * ((a + u) - (b + v))) % 3 == 0

def clsN(r, al, be, parity=True):
    if parity and al % 2 != be % 2: return False
    return (al + 2 * be + (2 * r if al % 2 == 0 else r)) % 3 == 0

def tres(a, b): return (a // 6 + 2 * (b // 6)) % 3
def rep(al): return 6 if al == 0 else al
def pgeo(t, a): return Fr(0) if a == 0 else (1 - t) * t ** (a - 1)
def G(t, al): return pgeo(t, rep(al)) / (1 - t ** 6)
def Cinf(t, r): return sum(G(t, a) * G(t, b) for a in range(6) for b in range(6) if clsN(r, a, b))
def Hm(t):
    x = t ** 6; return (x * Cinf(t, 2) + x ** 2 * Cinf(t, 1) + x ** 3 * Cinf(t, 0)) / (1 - x ** 3)
def Hp(t):
    x = t ** 6; return (x * Cinf(t, 1) + x ** 2 * Cinf(t, 2) + x ** 3 * Cinf(t, 0)) / (1 - x ** 3)

bad_imp = bad_conv = w3v = 0
for a in range(40):
    for b in range(40):
        for u in range(30):
            for v in range(30):
                T = T3b(a, u, b, v)
                C = a % 6 == b % 6 and clsN(tres(a, b), u % 6, v % 6)
                if T and not C: bad_imp += 1
                if a != b and C and not T: bad_conv += 1
                Cw = a % 6 == b % 6 and clsN(tres(a, b), u % 6, v % 6, parity=False)
                if a != b and Cw and not T: w3v += 1
print(f"T3b_imp: BAD {bad_imp}; converse (a != b): BAD {bad_conv}  (0 => the residue form is exact)")
print(f"W3 (drop parity in clsN): converse fails {w3v} times (must be > 0)")

t = Fr(101, 200)
bad_c = 0
for K in (5, 12, 30):
    for r in range(3):
        trunc = sum(pgeo(t, u) * pgeo(t, v) for u in range(K) for v in range(K) if clsN(r, u % 6, v % 6))
        bad_c += trunc > Cinf(t, r)
print(f"C_le: BAD {bad_c}")

def w3(t, K):
    P = [pgeo(t, a) for a in range(K)]
    return sum(P[a] * P[u] * P[b] * P[v] for a in range(K) for b in range(K) if a != b
               for u in range(K) for v in range(K) if T3b(a, u, b, v))
H = Hm(t) + Hp(t); bad_w = 0
for K in (8, 14, 20, 26):
    S2 = sum(pgeo(t, a) ** 2 for a in range(K)); W = w3(t, K)
    bad_w += W > S2 * H
    print(f"  K={K}: w3 = {float(W):.6e}, S2 (Hm+Hp) = {float(S2 * H):.6e}, ratio {float(W / (S2 * H)):.4f}")
print(f"w3_le + pairs_le': BAD {bad_w}")
s = (1 - t) / (1 + t)
rb = 3 * s + 9 * s * H
print(f"rho bound at 101/200 = {float(rb):.6f}; <= 1 - 9/3500 = {float(1 - Fr(9, 3500)):.6f}: {rb <= 1 - Fr(9, 3500)}")
th = Fr(1, 2); sh = (1 - th) / (1 + th); rh = 3 * sh + 9 * sh * (Hm(th) + Hp(th))
print(f"W1 (theta=1/2): bound = {float(rh):.6f} (must be >= 1): {rh >= 1}")
x = t ** 6
Hm_w = (x * Cinf(t, 1) + x ** 2 * Cinf(t, 2) + x ** 3 * Cinf(t, 0)) / (1 - x ** 3)
print(f"note: Cinf(1) == Cinf(2) exactly: {Cinf(t, 1) == Cinf(t, 2)} (so Hm = Hp; the planned W2 swap is vacuous)")
