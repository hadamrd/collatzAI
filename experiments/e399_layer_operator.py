"""e399: the layer operator H_k (external collaborator's merged note, 2026-12-25), checked independently.

Claims (PROVED (paper), short proofs in the note; checked here):
  (T3) delta_k = <v_{k-1}, H_k v_{k-1}>, where v_{k-1} = Fourier coefficients of Y_g on the layer of order 3^(k-1),
       delta_k = sum over xi of exact order 3^k of |nu(xi)|^2, and H_k = 3 (A^* A + B^* B) with
       A_eta(v) = sum_{j even} w_j e(xi0(eta) g^-j) v(eta g^-j),  B_eta likewise over odd j, w_j = (1-th) th^(j-1)
       (iterate nu(xi) = sum_j w_j e(xi g^-j) nu(3 xi g^-j), split xi = xi0(eta) + m/3, g = -1 mod 3).
  (T4) 0 <= H_k <= M I with M = 3(1+th^2)/(1+th)^2 (Cauchy-Schwarz per parity), H_k = M I exactly at g = -1, and
       mean eigenvalue tr(H_k)/dim = A2 = 3(1-th)/(1+th) up to O(th^P), P = order of g mod 3^(k-1).
  So every bound uniform over the history (operator norm) stops at the -1 rate M > 1, while the average is A2:
  the reference value of the layer-equidistribution conjecture (CONJ LE / the note's "spectral balance") is A2.
Also printed (VERIFIED, numerics): lambda_k = <v,Hv>/|v|^2 for g = 2, E1, D2, -1; spectrum edges.
Wrong variants (must fail): H_k <= A2 I (violated: max eigenvalue > A2), and mean eigenvalue = M (violated).
Law of Y mod 3^n from the coin-flip chain x -> x/g (prob th), (3x+1)/g (prob 1-th) (the note's Theorem 1/2).
Usage: python e399_layer_operator.py [kmax=6]
"""
import sys
import numpy as np

KMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 6


def lift(poly, n):
    g = 2; M = 3 ** n
    for _ in range(4 * n):
        f = sum(c * pow(g, len(poly) - 1 - i, M) for i, c in enumerate(poly)) % M
        df = sum(c * (len(poly) - 1 - i) * pow(g, len(poly) - 2 - i, M) for i, c in enumerate(poly[:-1])) % M
        g = (g - f * pow(df, -1, M)) % M
    return g


def law(g, th, n, it=500):
    M = 3 ** n; gi = pow(g, -1, M); x = np.arange(M); a = (x * gi) % M; b = ((3 * x + 1) * gi) % M
    p = np.full(M, 1 / M)
    for _ in range(it):
        q = np.zeros(M); np.add.at(q, a, th * p); np.add.at(q, b, (1 - th) * p); p = q
    return p


def layer(g, th, k, J=500):
    M = 3 ** k; F = np.fft.ifft(law(g % M, th, k)) * M       # nu(u/3^k) = sum_x p(x) e(u x/3^k)
    Mk1 = 3 ** (k - 1); us = [u for u in range(Mk1) if u % 3]; idx = {u: i for i, u in enumerate(us)}
    v = np.array([F[3 * u] for u in us])
    dk = sum(abs(F[u]) ** 2 for u in range(M) if u % 3)
    A = np.zeros((len(us), len(us)), complex); B = np.zeros_like(A)
    for i, u in enumerate(us):
        for j in range(1, J + 1):
            gj = pow(g % M, -j, M)
            (A if j % 2 == 0 else B)[i, idx[(u * gj) % Mk1]] += (1 - th) * th ** (j - 1) * np.exp(2j * np.pi * ((u * gj) % M) / M)
    H = 3 * (A.conj().T @ A + B.conj().T @ B)
    quad = float(np.real(v.conj() @ H @ v)); ev = np.linalg.eigvalsh(H)
    return dk, quad, quad / float(np.real(v.conj() @ v)), ev


ok = True
for th in (0.5, 0.51):
    M_ = 3 * (1 + th ** 2) / (1 + th) ** 2; A2 = 3 * (1 - th) / (1 + th)
    gs = (("2", 2), ("E1", lift([1, 1, 3], 12)), ("D2", lift([1, 1, 0, 3], 12)), ("-1", 3 ** 12 - 1))
    print(f"theta={th}: M={M_:.5f}, A2={A2:.5f}")
    for name, g in gs:
        for k in range(4, KMAX + 1):
            dk, quad, lam, ev = layer(g, th, k)
            t3 = abs(dk - quad) <= 1e-10 * max(1, dk)
            t4 = ev.min() >= -1e-12 and ev.max() <= M_ + 1e-12
            res = (name != "-1") or np.allclose(ev, M_, atol=1e-10)
            mean_ok = (name == "-1") or abs(ev.mean() - A2) <= 2 * th ** (2 * 3 ** (k - 2)) + 1e-9
            wrong_norm = ev.max() > A2 + 1e-6              # wrong variant 1 must be violated
            wrong_mean = (name == "-1") or abs(ev.mean() - M_) > 1e-3   # wrong variant 2 must be violated
            ok &= t3 and t4 and res and mean_ok and wrong_norm and wrong_mean
            print(f"  g={name:2s} k={k}: |delta_k - <v,Hv>| = {abs(dk - quad):.1e}; lambda_k = {lam:.4f}; "
                  f"spec [{ev.min():.4f}, {ev.max():.4f}]; mean {ev.mean():.5f}; "
                  f"T3 {t3} T4 {t4 and res and mean_ok}; wrong variants fail: {wrong_norm and wrong_mean}", flush=True)
print("=> PASS" if ok else "=> FAIL")
