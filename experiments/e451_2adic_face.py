"""e451: the 2-adic face of the mean-letter barrier (duality.md section 3).
By Terras's bijection, residues n mod 2^L correspond to parity words of length L (an isometry of Z_2).  A class is
non-descending to depth L if 3^{#odd among the first t steps} > 2^t for every t <= L (the stopping-time sieve; the
accelerated map T(x) = x/2, (3x+1)/2).  Claim: #non-descending classes mod 2^L grows like 2^{c L} with
c -> H2(1/log2 3) = 0.94996 (ballot-type boundary corrections only), the same entropy deficit as the cycle side
(duality 2: mu H2(1/mu) at mu = log2 3).  Check: exact DP on (t, #odd) counts vs the formula; wrong variant: threshold
2^t > 3^{#odd} replaced by the typical drift (frequency 1/2) must give c = 1 - o(1) only for... (see output).
Also: the 3n-1 analogue has the same counts (the condition does not see d), and the negative integers -1, -5, -17
lie in the limit set (their parity words are non-descending forever) while no positive integer < 10^6 survives to L = 60.
Usage: python e451_2adic_face.py LMAX
"""
import sys, math
LMAX = int(sys.argv[1]); a = math.log2(3)
def H2(p): return -p * math.log2(p) - (1 - p) * math.log2(1 - p)
# DP over number of odd steps j after t steps, keeping only paths with j*log2(3) > t at every t>=1
cnt = {0: 1}
print(" L   log2(#nondesc)/L   (target 0.94996)")
for t in range(1, LMAX + 1):
    new = {}
    for j, c in cnt.items():
        for jj in (j, j + 1):
            if jj * a > t: new[jj] = new.get(jj, 0) + c
    cnt = new
    if t in (10, 20, 40, 80, 160, 320, 640, LMAX):
        tot = sum(cnt.values()); print(f"{t:4d}   {math.log2(tot) / t:.5f}   (2^L total classes; fraction {tot / 2 ** t:.3e})")
print(f"H2(1/log2 3) = {H2(1 / a):.5f};  mu_c-side check: log2(3)*H2(1/log2 3)/log2(3) = same")
def T(x, d=1): return x // 2 if x % 2 == 0 else (3 * x + d) // 2
def survives(n, L, d=1):
    j = 0; x = n
    for t in range(1, L + 1):
        j += x % 2; x = T(x, d)
        if j * a <= t: return False
    return True
print("negative integers non-descending to L=200:", [n for n in (-1, -5, -17, -7, -3) if survives(n, 200)])
print("positive n < 10^6 non-descending to L=60:", sum(1 for n in range(1, 10 ** 6) if survives(n, 60)))
print("3n-1 map, positive n < 10^6 non-descending to L=200:", [n for n in range(1, 2000) if survives(n, 200, -1)][:8])
