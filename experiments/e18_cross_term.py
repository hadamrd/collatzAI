"""Exp 18: the cross term in the energy recursion (Prop 6, paper/kl_limit_theory.md).

Chain on x in Z_3 (mod M = 3^N): x -> (x-2)/4 [p1], 3x/4 [p2], (3x+1)/2 [p3].  F[k] = rho^(k/M) = sum rho(x) e(-kx/M).
Claimed recursion:  F[k] = p1 e(k*inv2/M) F[k*inv4] + B[k],   B[k] = p2 F[3k*inv4] + p3 e(-k*inv2/M) F[3k*inv2].
 (1) check the recursion residual (validates derivation + conventions); control: flip the sign of the p1 phase.
 (2) exact energy formula E_n (1-p1^2) = ||B||^2 + 2 sum_{m>=1} p1^m Re c(m),  c(m) = <T^m B, B> on order-n chars;
     report c(m)/||B||^2 for m = 1..9 and the reconstructed vs measured E_n.
"""
import sys, math
import numpy as np

ALPHA = math.log2(3)
lam = float(sys.argv[1]) if len(sys.argv) > 1 else 2.0
N = 11; M = 3 ** N
g = lam ** -2 + (lam ** (ALPHA - 2) + lam ** (ALPHA - 1)) / 3
p1, p2, p3 = lam ** -2 / g, lam ** (ALPHA - 2) / (3 * g), lam ** (ALPHA - 1) / (3 * g)
x = np.arange(M, dtype=np.int64)
i4, i2 = pow(4, -1, M), pow(2, -1, M)
g1, g2, g3 = ((x - 2) * i4) % M, (3 * x * i4) % M, ((3 * x + 1) * i2) % M
rho = np.full(M, 1.0 / M)
for it in range(3000):
    new = np.zeros(M)
    np.add.at(new, g1, p1 * rho); np.add.at(new, g2, p2 * rho); np.add.at(new, g3, p3 * rho)
    if np.abs(new - rho).sum() < 1e-15:
        rho = new; break
    rho = new
F = np.fft.fft(rho)
k = x
e = lambda t: np.exp(2j * np.pi * t)
ph = e(((k * i2) % M) / M)                       # e(xi/2), xi = k/M
B = p2 * F[(3 * k * i4) % M] + p3 * np.conj(ph) * F[(3 * k * i2) % M]
res = np.abs(F - (p1 * ph * F[(k * i4) % M] + B)).max()
res_bad = np.abs(F - (p1 * np.conj(ph) * F[(k * i4) % M] + B)).max()
print(f"lam={lam} p=({p1:.4f},{p2:.4f},{p3:.4f})  recursion residual {res:.2e}   control (wrong phase) {res_bad:.2e}")

v = np.zeros(M, dtype=int)
for j in range(1, N + 1):
    v[(k % 3 ** j) == 0] = j
for n in (8, 10, 11):
    S = (v == N - n)
    Bn2 = float((np.abs(B[S]) ** 2).sum())
    En = float((np.abs(F[S]) ** 2).sum())
    En1 = float((np.abs(F[v == N - n + 1]) ** 2).sum())
    # T^m B (k) = prod_{i<m} e(k*inv4^i * inv2 / M) * B(k*inv4^m)
    TB = B.copy(); cs = []
    for m in range(1, 40):
        TB = ph * TB[(k * i4) % M]               # (T u)(k) = e(k/2M) u(k*inv4)
        cs.append(complex(np.vdot(B[S], TB[S])))  # <B, T^m B>; real part symmetric
    cross = 2 * sum(p1 ** (m + 1) * c.real for m, c in enumerate(cs))
    recon = (Bn2 + cross) / (1 - p1 ** 2)
    print(f" n={n}: ||B||^2/E_(n-1) = {Bn2/En1:.6f} (theory 3(p2^2+p3^2) = {3*(p2**2+p3**2):.6f})   "
          f"E_n measured {En:.6f}  reconstructed {recon:.6f}   cross/||B||^2 = {cross/Bn2:+.5f}")
    print("      Re c(m)/||B||^2, m=1..9:", [round(c.real / Bn2, 4) for c in cs[:9]])
