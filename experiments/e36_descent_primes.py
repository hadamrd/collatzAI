"""Exp 36: check the pasted 'prime number theorem for Collatz trajectories'.

A parity word survives m steps if 3^a >= 2^m at every prefix (a = odd letters so far); equivalently a >= m*theta,
theta = log_3 2.  S(n) = fraction of length-n words surviving n steps = density of integers with Terras stopping
time > n (Terras bijection, T1 in the roadmap).  pi(n) = # words that survive n-1 steps and drop at step n
= 2^n (S(n-1) - S(n)) exactly.  Exact integer counts, n <= 1200.  A few seconds."""
import sys, math
import numpy as np
sys.stdout.reconfigure(encoding='utf-8')
NMAX = 1200
f = lambda t: (1.5 ** t + 0.5 ** t) / 2
lo, hi = 0.0, 1.0
for _ in range(200):
    m1, m2 = lo + (hi - lo) / 3, hi - (hi - lo) / 3
    if f(m1) < f(m2): hi = m2
    else: lo = m1
t0 = (lo + hi) / 2; rho = f(t0)
theta = math.log(2) / math.log(3)
H = -theta * math.log2(theta) - (1 - theta) * math.log2(1 - theta)
print(f"rho = min f = {rho:.9f} at t = {t0:.6f};   2^(H(theta)-1) = {2 ** (H - 1):.9f};   eta = 1 - H(theta) = {1 - H:.6f}")

cnt = {0: 1}; S = [1.0]; logS = [0.0]; TOT = [1]
for m in range(1, NMAX + 1):
    new = {}
    for a, c in cnt.items():
        for a2 in (a, a + 1):
            if 3 ** a2 >= 2 ** m: new[a2] = new.get(a2, 0) + c
    cnt = new; tot = sum(cnt.values())
    logS.append(math.log(tot) - m * math.log(2)); TOT.append(tot)
logS = np.array(logS); n = np.arange(NMAX + 1)
B = np.exp(logS + 1.5 * np.log(np.maximum(n, 1)) - n * math.log(rho))
print("\n   n    S(n)        B(n) = S n^1.5 / rho^n   (pasted values: 7.66 8.92 9.84 10.36 10.45 10.66 10.26)")
for m in (100, 200, 400, 600, 800, 1000, 1200):
    print(f"  {m:>4}  {math.exp(logS[m]):.3e}   {B[m]:.3f}")
# wobble: B(n) against the fractional part {n theta}, n = 600..1200
sel = n >= 600; frac = (n[sel] * theta) % 1
print(f"\n wobble n=600..1200: B ranges {B[sel].min():.2f}..{B[sel].max():.2f};  corr(B, {{n theta}}) = {np.corrcoef(B[sel], frac)[0, 1]:+.3f}")
for lo_, hi_ in ((0, .25), (.25, .5), (.5, .75), (.75, 1)):
    k = (frac >= lo_) & (frac < hi_)
    print(f"   {{n theta}} in [{lo_:.2f},{hi_:.2f}):  mean B = {B[sel][k].mean():.3f}  (count {k.sum()})")
# block means of B to see the trend separately from the wobble
print(" block means of B:", "  ".join(f"{a}-{a + 199}: {B[a:a + 200].mean():.3f}" for a in (200, 400, 600, 800, 1000)))
# prime counts, exact: pi(n) = 2*TOT[n-1] - TOT[n]
pi = [0] + [2 * TOT[m - 1] - TOT[m] for m in range(1, NMAX + 1)]
print("\n zero prime counts among n = 1..1200:", sum(1 for m in range(1, NMAX + 1) if pi[m] == 0),
      "(a word can only drop at an even step, so some lengths n carry no primes)")
Bl = B[1000:1201].mean()
print(" prime counts / ((2rho)^n n^-1.5), averaged over n-10..n+10; pasted constant (1-rho)B, corrected (1-rho)B/rho, with B = mean B(1000..1200)")
for m in (300, 600, 1000, 1190):
    w = range(m - 10, m + 11)
    r = np.mean([math.exp(math.log(pi[j]) - j * math.log(2 * rho) + 1.5 * math.log(j)) if pi[j] else 0.0 for j in w])
    print(f"  n~{m}: exact {r:.4f}   pasted {(1 - rho) * Bl:.4f}   corrected {(1 - rho) / rho * Bl:.4f}")
# trend: regress B(n) on 1, 1/sqrt(n), 1/n and a periodic function of {n theta}, n = 200..1200
nn = n[200:].astype(float); fr = (nn * theta) % 1
X = np.column_stack([np.ones_like(nn), 1 / np.sqrt(nn), 1 / nn] + [g(2 * math.pi * h * fr) for h in (1, 2, 3) for g in (np.sin, np.cos)])
for cols, name in ((slice(0, 9), "1 + n^-1/2 + n^-1 + Fourier({n theta})"), ([0, 2, 3, 4, 5, 6, 7, 8], "1 + n^-1 + Fourier({n theta})")):
    Xc = X[:, cols]; coef, res, *_ = np.linalg.lstsq(Xc, B[200:], rcond=None)
    rms = np.sqrt(np.mean((Xc @ coef - B[200:]) ** 2))
    print(f" fit B(n) ~ {name}: B_inf = {coef[0]:.3f}, rms residual {rms:.4f}")

# Lattice prediction: S(n) ~ Phi({n theta}) rho^n n^-1.5 with a NON-constant periodic Phi (the endpoint a log3 - n log2
# lives on a shifted lattice of span log 3).  Test: the profile of B(n) / (block mean) in {n theta} is the same
# function in two disjoint ranges, and has a jump at {n theta} = 0.
print("\n profile of B(n)/blockmean vs {n theta}, 10 bins:   n = 300..700   |   n = 800..1200")
edges = np.linspace(0, 1, 11)
prof = []
for a, b in ((300, 700), (800, 1200)):
    idx = np.arange(a, b + 1); fr = (idx * theta) % 1; v = B[idx] / B[idx].mean()
    prof.append([v[(fr >= edges[i]) & (fr < edges[i + 1])].mean() for i in range(10)])
for i in range(10):
    print(f"   [{edges[i]:.1f},{edges[i + 1]:.1f}):  {prof[0][i]:.4f}   |   {prof[1][i]:.4f}")
print(f"   max |difference| between the two profiles: {np.max(np.abs(np.array(prof[0]) - np.array(prof[1]))):.4f};  "
      f"peak-to-peak amplitude: {np.ptp(prof[1]):.4f}")
