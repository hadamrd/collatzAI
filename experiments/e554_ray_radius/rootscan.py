"""Brute-force root scan: all D = W_u - W_v, u != v, equal length L >= 2, equal total T <= TB, different last letters.
W_u(x) = sum_{i<L} 3^i x^{T - S_{i+1}}.  For each target direction phi (and its conjugate, via |arg|) report the least
root modulus with ||arg z| - phi| <= delta, for delta in DELTAS, and the overall least non-real modulus.
Usage: python3 rootscan.py [TB]"""
import sys, math, cmath
import numpy as np
TB = int(sys.argv[1]) if len(sys.argv) > 1 else 12
DIRS = {'0': 0.0, 'pi/6': math.pi/6, 'pi/4': math.pi/4, 'pi/3': math.pi/3, 'pi/2': math.pi/2,
        '2pi/3': 2*math.pi/3, '3pi/4': 3*math.pi/4, '5pi/6': 5*math.pi/6, 'pi': math.pi}
DELTAS = (1e-6, 0.01, 0.05)
best = {(k, dl): (9.0, None) for k in DIRS for dl in DELTAS}
nonreal = (9.0, None, None)
def comps(T):
    for m in range(1 << (T - 1)):
        w, c = [], 1
        for i in range(T - 1):
            if m >> i & 1: w.append(c); c = 1
            else: c += 1
        w.append(c); yield tuple(w)
npairs = 0
for T in range(2, TB + 1):
    byL = {}
    for w in comps(T): byL.setdefault(len(w), []).append(w)
    for L, ws in byL.items():
        if L < 2: continue
        for i in range(len(ws)):
            for j in range(i + 1, len(ws)):
                x, y = ws[i], ws[j]
                if x[-1] == y[-1]: continue
                c = np.zeros(T)
                S = 0
                for k, a in enumerate(x): S += a; c[T - S] += 3**k
                S = 0
                for k, a in enumerate(y): S += a; c[T - S] -= 3**k
                p = np.trim_zeros(c[::-1], 'f')     # highest degree first
                npairs += 1
                for z in np.roots(p):
                    az = abs(z)
                    if az < 1e-9: continue
                    ar = abs(cmath.phase(z))
                    if abs(z.imag) > 1e-9 and az < nonreal[0]: nonreal = (az, ar, (x, y))
                    for k, ph in DIRS.items():
                        e = abs(ar - ph)
                        for dl in DELTAS:
                            if e <= dl and az < best[(k, dl)][0]: best[(k, dl)] = (az, (x, y, round(ar, 5)))
print(f"T <= {TB}: {npairs} pairs (different last letters)")
q = {'0': 1, 'pi/6': 6, 'pi/4': 4, 'pi/3': 3, 'pi/2': 2, '2pi/3': 3, '3pi/4': 4, '5pi/6': 6, 'pi': 1}
for k in DIRS:
    row = "  ".join(f"d<={dl:g}: {best[(k, dl)][0]:.5f}" for dl in DELTAS)
    print(f"{k:6s} scaling bound {0.75**(1/q[k]):.5f} | {row} | argmin(0.05): {best[(k, 0.05)][1]}")
print(f"least non-real root modulus {nonreal[0]:.5f} at |arg| {nonreal[1]:.4f}, pair {nonreal[2]}")
