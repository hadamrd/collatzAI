"""e440: a string rewriting system (SRS) that simulates the Syracuse map T(n) = n/2 (n even), (3n+1)/2 (n odd)
(ideas I74; a pointwise, non-averaging door: Collatz <=> termination of an SRS, attackable by SAT-found interpretations,
in the spirit of Yolcu-Aaronson-Heule 2021, whose exact system is NOT reproduced here).
Alphabet: binary digits 0,1; end markers L, R; multiplier heads A, B, C carrying a carry c = 0, 1, 2.
n is written L <binary of n, msb first> R.
  even step:   0R -> R
  odd step:    x1R -> x C R  (x in {0,1}; n = 2m+1 with m >= 1, T(n) = 3m + 2, so multiply m by 3 with carry-in 2)
  multiply:    d H_c -> H_c' b,   3d + c = b + 2c'   (H_0 = A, H_1 = B, H_2 = C)
  left end:    L A -> L,  L B -> L1,  L C -> L10
L1R is irreducible (n = 1 stops).  The system is not deterministic (0R -> R can fire while a head is running); the
simulation finishes a running multiplication first.  Under a random strategy every
run still ends at L1R (checked n <= 1000 below; termination under ALL strategies is the SRS statement).  Check: from L bin(n) R the unique rewrite sequence reaches L1R, and the number of
even/odd macro steps equals the Syracuse stopping time; the strings between macro steps are exactly L bin(T^k n) R.
Wrong variant that must fail: carry-in 1 at the odd step (computes 3m+1 instead of 3m+2).
Usage: python e440_srs_collatz.py NMAX
"""
import sys
H = {0: 'A', 1: 'B', 2: 'C'}; HI = {v: k for k, v in H.items()}
def rules(cin=2):
    r = [('0R', 'R')] + [(x + '1R', x + H[cin] + 'R') for x in '01']
    for d in (0, 1):
        for c in (0, 1, 2):
            t = 3 * d + c; r.append((str(d) + H[c], H[t // 2] + str(t % 2)))
    r += [('LA', 'L'), ('LB', 'L1'), ('LC', 'L10')]
    return r
def run(n, R, cap=10 ** 6):
    s = 'L' + bin(n)[2:] + 'R'; macro = []; steps = 0
    while steps < cap:
        hits = [(s.find(a), a, b) for a, b in R if a in s]
        if not hits: return s, macro, steps
        hits.sort(key=lambda h: (not any(x in h[1] for x in 'ABC'), h[0]))   # strategy: finish a running multiplication first
        i, a, b = hits[0]; s = s[:i] + b + s[i + len(a):]; steps += 1
        if not any(h in s for h in 'ABC'): macro.append(int(s[1:-1], 2))
    return None, macro, steps
def syr(n):
    out = []
    while n != 1: n = n // 2 if n % 2 == 0 else (3 * n + 1) // 2; out.append(n)
    return out
NMAX = int(sys.argv[1]); bad = 0; maxsteps = 0
for n in range(1, NMAX + 1):
    s, macro, st = run(n, rules())
    ok = s == 'L1R' and macro == syr(n); bad += not ok; maxsteps = max(maxsteps, st)
print(f"n <= {NMAX}: SRS reproduces every Syracuse trajectory: {bad == 0} (mismatches {bad}); max rewrite steps {maxsteps}")
wrong = sum(run(n, rules(cin=1))[1] != syr(n) for n in range(3, 200))
print(f"wrong variant (carry-in 1): {wrong} of 197 trajectories differ (must be > 0)")
import random
random.seed(1); R0 = rules(); badr = 0
for n in range(1, 1001):
    t = 'L' + bin(n)[2:] + 'R'; st = 0
    while st < 10 ** 6:
        hits = [(i, a, b) for a, b in R0 for i in range(len(t)) if t.startswith(a, i)]
        if not hits: break
        i, a, b = random.choice(hits); t = t[:i] + b + t[i + len(a):]; st += 1
    badr += t != 'L1R'
print(f"random strategy, n <= 1000: all runs end at L1R: {badr == 0}")
