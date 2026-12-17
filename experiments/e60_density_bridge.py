"""Exp 60: can a DENSITY-side potential certify the covering rate? (bridge: MIN / tilted densities -> covering)

State space: units s mod 3^m (memory-m covering game of e58). Tilted transfer operator (adversary AVERAGED):
    (L_b Z)(s) = (1/3) sum_{d=0,1,2} sum_{a <= 12 live at r = s + d 3^m} e^{-b a} Z(child_a(r) mod 3^m)
Perron eigenvector Z_b > 0, eigenvalue rho(b). Candidate certificate V_b = -(1/b) log Z_b (soft-min potential).
Certified one-step rate c1(V) = max_s [F(V)(s) - V(s)], F = the exact max-min operator of e58 (real-valued V).
Any V gives c1(V) >= v_m. Reference: the best one-step V found by Krasnoselskii-Mann iteration on F - v_m.
If min_b c1(V_b) is close to v_m, densities control covering (route: MIN-type regularity => covering bound).
Numbers are exact float computations (VERIFIED up to float error); interpretation is INFERENCE.
Usage: python e60_density_bridge.py m...
"""
import sys
import numpy as np
import e58_lean_cert as E


def Ff(V, child, M):
    best = np.full(3 * M, np.inf)
    for a in range(1, E.A + 1):
        c = child[a - 1]
        np.minimum(best, np.where(c >= 0, a + V[np.maximum(c, 0)], np.inf), out=best)
    return best.reshape(3, M).max(axis=0)


def perron(child, M, b, units, iters=1500, tol=1e-11):
    w = np.exp(-b * np.arange(1, E.A + 1))
    Z = np.where(units, 1.0, 0.0)
    rho = 0.0
    for k in range(iters):
        acc = np.zeros(3 * M)
        for a in range(E.A):
            c = child[a]
            acc += np.where(c >= 0, w[a] * Z[np.maximum(c, 0)], 0.0)
        LZ = acc.reshape(3, M).mean(axis=0)
        rho = LZ[units].max() / Z[units].max()
        Zn = LZ / LZ[units].max()
        done = np.abs(Zn - Z)[units].max() < tol
        Z = Zn
        if done:
            break
    return Z, rho, k


for m in map(int, sys.argv[1:]):
    M = 3 ** m
    child = E.build(m)
    units = np.arange(M) % 3 != 0
    z = np.load(f"certs/cover_m{m}.npz")
    p, c = int(z["p"]), int(z["c"])
    v = c / p
    V = z["chain"][0].astype(float)
    for _ in range(1500):
        V = 0.5 * (V + Ff(V, child, M) - v)
        V = np.where(units, V - V[units].min(), 0.0)
    c_km = (Ff(V, child, M) - V)[units].max()
    print(f"\nm={m}: exact v_m = {c}/{p} = {v:.4f}; best one-step potential found (KM): c1 = {c_km:.4f}", flush=True)
    best = (np.inf, None)
    for b in (0.2, 0.35, 0.5, 0.7, 1.0, 1.4, 2.0, 3.0, 5.0, 8.0):
        Z, rho, k = perron(child, M, b, units)
        Vb = np.where(units, -np.log(np.where(units, Z, 1.0)) / b, 0.0)
        c1 = (Ff(Vb, child, M) - Vb)[units].max()
        spread = (Vb[units].max() - Vb[units].min())
        best = min(best, (c1, b))
        print(f"  beta={b:4.2f}: -log(rho)/beta = {-np.log(rho) / b:.4f}   certified c1(V_beta) = {c1:.4f}   "
              f"spread of V_beta = {spread:.2f}   (iters {k})", flush=True)
    print(f"  best soft-min certificate: c1 = {best[0]:.4f} at beta = {best[1]}  vs  v_m = {v:.4f}")
