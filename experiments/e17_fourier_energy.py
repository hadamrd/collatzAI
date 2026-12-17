"""Exp 17: per-level Fourier energy of the stationary measure of the lambda=2 dual chain.

nu on y = 2 mod 3; write y = 2 + 3x and work with rho = law of x on Z_3, on residues mod 3^N.  Chain on x:
  x -> (x-2)/4 [1/4],  3x/4 [1/4],  (3x+1)/2 [1/2].
E_n = sum over characters of exact order 3^n of |rho^(xi)|^2  (Parseval: ||density||_2^2 = sum_n E_n).
Paper bounds (LOG 2026-11-30): 0.6 E_{n-1} <= E_n <= (5/3) E_{n-1}.  Measure the true ratio and the lift
oscillation  osc_n = ||d_n - lift(d_{n-1})||_2 / ||d_n||_2.  Cost: one N=12 stationary vector + one FFT (< 2 s).
"""
import sys
import numpy as np

N = int(sys.argv[1]) if len(sys.argv) > 1 else 12
M = 3 ** N
x = np.arange(M, dtype=np.int64)
i4, i2 = pow(4, -1, M), pow(2, -1, M)
g1, g2, g3 = ((x - 2) * i4) % M, (3 * x * i4) % M, ((3 * x + 1) * i2) % M
rho = np.full(M, 1.0 / M)
for it in range(500):
    new = np.zeros(M)
    np.add.at(new, g1, 0.25 * rho); np.add.at(new, g2, 0.25 * rho); np.add.at(new, g3, 0.5 * rho)
    if np.abs(new - rho).sum() < 1e-15:
        rho = new; break
    rho = new
F = np.fft.fft(rho)
k = np.arange(M)
v = np.zeros(M, dtype=int); kk = k.copy(); kk[0] = 0
for j in range(1, N + 1):
    v[(k % 3 ** j) == 0] = j
v[0] = N
E = [float((np.abs(F[v == N - n]) ** 2).sum()) for n in range(N + 1)]
print(f"N={N}, iters {it}, sum rho = {rho.sum():.12f}, density min {rho.min()*M:.4f} max {rho.max()*M:.2f}")
print(" n   E_n            E_n/E_{n-1}")
for n in range(N + 1):
    print(f"{n:2d}  {E[n]:.6e}   {E[n]/E[n-1] if n and E[n-1] > 0 else float('nan'):.4f}")
print("sum_{n>=1} E_n (= ||d||_2^2 - 1, truncated):", round(sum(E[1:]), 4))
