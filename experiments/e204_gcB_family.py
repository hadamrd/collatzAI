"""e204 (GC attack B), part 2: single-character path DP for the Syracuse law at large j.

chi_j(xi) = E prod_{i=0}^{j-1} e(P(i, A_{i+1})),  P(i, A) = (xi 2^{-A} mod 3^{j-i}) / 3^{j-i},
A_{i+1} = a_1 + ... + a_{i+1}, letters iid Geom(theta) on {1,2,...}.  Forward DP over the partial sum A
(geometric convolution by a 1-pole filter), exact big-integer phases, float64 amplitudes.
A is truncated at Amax (mass beyond it reported as 'lost'; it bounds the error).

Family scanned ('giant triangle', the exhaustive argmax for j <= 13, see e204_gcB_fourier.py):
    xi = s * 2^r,  r = floor(j log2 3 - log2 s) - D,  D in [Dmin, Dmax],  s in S (units, small).
usage: python e204_gcB_family.py theta j1,j2,... [Dmin Dmax] [s1,s2,...]
       python e204_gcB_family.py --validate theta j     (compare with the exhaustive recursion)
"""
import sys, math, random
import numpy as np
from scipy.signal import lfilter

LOG23 = math.log2(3)


def chi_path(theta, j, xi, Amax=None):
    rho = 1 / (1 - theta); var = theta / (1 - theta) ** 2
    if Amax is None:
        Amax = int(rho * j + 14 * math.sqrt(var * j) + 60)
    w = np.zeros(Amax + 1, dtype=np.complex128); w[0] = 1.0
    b = [0.0, 1 - theta]; a = [1.0, -theta]
    lost = 0.0
    for i in range(j):
        m = j - i; M = 3 ** m
        inv2 = pow(2, -1, M)
        x = xi % M
        ph = np.empty(Amax + 1)
        ph[0] = 0.0
        for A in range(1, Amax + 1):
            x = (x * inv2) % M
            ph[A] = x / M
        g = lfilter(b, a, w)          # g(A) = sum_{a>=1} (1-theta) theta^{a-1} w(A-a), truncated at Amax
        lost += float(np.abs(w).sum() - np.abs(g).sum()) if i == j - 1 else 0.0
        w = g * np.exp(2j * np.pi * ph)
    # bound on truncated mass: P(A_j > Amax) <= sum |w| deficit; report P(A_j <= Amax) via real walk
    mass = np.zeros(Amax + 1); mass[0] = 1.0
    for i in range(j):
        mass = lfilter(b, a, mass)
    return complex(w.sum()), 1.0 - float(mass.sum())


def family_max(theta, j, Ds, S):
    best = (0.0, None)
    for s in S:
        r0 = int(math.floor(j * LOG23 - math.log2(s)))
        for D in Ds:
            r = r0 - D
            xi = (s * pow(2, r, 3 ** j)) % 3 ** j
            c, lost = chi_path(theta, j, xi)
            if abs(c) > best[0]:
                best = (abs(c), (s, D, lost))
    return best


if __name__ == "__main__":
    if sys.argv[1] == "--validate":
        theta = float(sys.argv[2]); j = int(sys.argv[3])
        sys.path.insert(0, __file__.rsplit("\\", 1)[0] if "\\" in __file__ else ".")
        from e204_gcB_fourier import chi_all
        for jj, ch in chi_all(theta, j):
            pass
        M = 3 ** j
        rng = random.Random(1)
        for _ in range(6):
            xi = rng.randrange(1, M)
            if xi % 3 == 0:
                continue
            c, lost = chi_path(theta, j, xi)
            print(f"xi={xi}: path {abs(c):.6e}  recursion {abs(complex(ch[xi])):.6e}  diff {abs(c - complex(ch[xi])):.1e} lost={lost:.1e}")
        mag = np.abs(ch); mag[np.arange(M) % 3 == 0] = 0
        xs = int(np.argmax(mag)); c, _ = chi_path(theta, j, xs)
        print(f"argmax xi={xs}: path {abs(c):.6e} recursion {mag[xs]:.6e}")
        sys.exit()
    theta = float(sys.argv[1]); js = [int(t) for t in sys.argv[2].split(",")]
    Dmin, Dmax = (int(sys.argv[3]), int(sys.argv[4])) if len(sys.argv) > 4 else (-4, 14)
    S = [int(t) for t in sys.argv[5].split(",")] if len(sys.argv) > 5 else [1]
    rho = 1 / (1 - theta)
    print(f"theta={theta} rho={rho:.4f} lambda=log2(3)/rho={LOG23/rho:.4f}  D in [{Dmin},{Dmax}]  s in {S}")
    print("   j   family max |chi|   (s, D)    -log/j    -log/log j   lost-mass   random-xi median |chi| (8 samples)")
    rng = random.Random(7)
    for j in js:
        best, arg = family_max(theta, j, range(Dmin, Dmax + 1), S)
        rnd = []
        for _ in range(8):
            xi = rng.randrange(1, 3 ** j)
            while xi % 3 == 0:
                xi = rng.randrange(1, 3 ** j)
            rnd.append(abs(chi_path(theta, j, xi)[0]))
        print(f"{j:4d}   {best:.6e}   ({arg[0]},{arg[1]:+d})   {-math.log(best)/j:.4f}   {-math.log(best)/math.log(j):.3f}"
              f"     {arg[2]:.1e}     {float(np.median(rnd)):.3e}", flush=True)
