"""e453: the cycle trace formula for the Collatz permutation pair mod q (duality.md section 5, I81).
For odd q with gcd(q, 3) = 1, P0: x -> x/2 and P1: x -> (3x+1)/2 are permutations of Z/q.  A word v of shape (L, k)
(all L letters, k of them '1') gives T_v(x) = (3^k x + c)/2^L and Tr(P_v) = #{x : D x = c' mod q}.
Claim (PROVED, elementary): for q = |D|, D = 2^L - 3^k,
      N(L, k) := #{words of shape (L,k), cyclic, that are integer cycles of 3n + sign(D)} = (1/|D|) [z^k] Tr((P0 + z P1)^L).
The trivial eigenvalue 1 + z (constant vector) contributes C(L, k)/|D|: the classical heuristic cycle count.
Checks: (i) the identity against a direct cycle count, for shapes with small |D|; (ii) the spectrum of P0 + z P1 mod |D|:
bulk radius vs sqrt(2) (circular law for sums of two random permutations), and the size of the nontrivial part
of the trace compared with |D|.  Wrong variant: q = |D| + 2 must break the identity (counts are no longer cycles).
Usage: python e453_trace_formula.py
"""
import math, itertools
import numpy as np
def perms(q):
    inv2 = pow(2, -1, q); x = np.arange(q)
    return (x * inv2) % q, ((3 * x + 1) * inv2) % q
def direct_count(L, k):
    # all words of length L with k ones whose rational periodic point is an integer (positive for any sign of D)
    D = 2 ** L - 3 ** k; n = 0
    for ones in itertools.combinations(range(L), k):
        c = 0; s = set(ones); e = 0   # T_v(x) = (3^k x + c)/2^L, build by composing steps
        num3, cc = 1, 0               # x -> (num3 * x + cc) / 2^t
        for t in range(L):
            if t in s: num3, cc = 3 * num3, 3 * cc + 2 ** t
        # fixed point x = cc / (2^L - 3^k)
        if cc % D == 0: n += 1
    return n
def trace_coeffs(L, q):
    p0, p1 = perms(q)
    # dynamic programming over walks: count closed walks by number of P1 steps, for every start x (exact integers)
    tot = np.zeros(L + 1, dtype=object)
    # vectorised: state = current position for each start, track count of ones -> use polynomial per start: too big;
    # instead evaluate Tr((P0 + z P1)^L) at L+1 roots of unity via sparse matrix powers on all starts at once
    zs = np.exp(2j * np.pi * np.arange(L + 1) / (L + 1)); vals = []
    for z in zs:
        M = np.eye(q, dtype=complex)   # rows: start basis vectors; apply operator L times: (A f)(x) = f(p0 x) + z f(p1 x)
        for _ in range(L): M = M[:, p0] + z * M[:, p1]
        vals.append(np.trace(M))
    coeff = np.fft.fft(np.array(vals)) / (L + 1)
    return np.real(coeff)
print("(i) trace formula vs direct count")
for L, k in [(3, 2), (5, 3), (8, 5), (11, 7), (13, 8), (6, 4), (7, 4), (10, 6)]:
    D = 2 ** L - 3 ** k
    if abs(D) < 2 or abs(D) > 2500 or math.gcd(abs(D), 6) != 1: continue
    cf = trace_coeffs(L, abs(D)); lhs = cf[k] / abs(D); dc = direct_count(L, k)
    cfw = trace_coeffs(L, abs(D) + 2) if math.gcd(abs(D) + 2, 6) == 1 else trace_coeffs(L, abs(D) + 4)
    print(f"  L={L:2d} k={k} D={D:6d}: trace/|D| = {lhs:9.4f}  direct = {dc}  main C(L,k)/|D| = {math.comb(L, k) / abs(D):8.4f}   wrong-q trace/q = {cfw[k] / (abs(D) + 2):8.4f}")
print("(ii) spectrum of P0 + z P1 mod |D|")
for L, k in [(13, 8), (16, 10)]:
    D = 2 ** L - 3 ** k; q = abs(D); p0, p1 = perms(q)
    for z in (1, 1j, np.exp(2j * np.pi * k / L)):
        A = np.zeros((q, q), dtype=complex); A[np.arange(q), p0] += 1; A[np.arange(q), p1] += z
        ev = np.linalg.eigvals(A); ev = ev[np.argsort(-abs(ev))]
        nt = ev[1:]; r = np.abs(nt)
        print(f"  L={L} k={k} q={q} z={complex(z):.3f}: top |lam| {abs(ev[0]):.3f} (|1+z| = {abs(1 + z):.3f}), next {r[0]:.3f};"
              f" rms radius {np.sqrt((r ** 2).mean()):.3f} (sqrt 2 = 1.414); frac |lam|>1: {(r > 1).mean():.3f};"
              f" |sum lam^L|/q = {abs((nt ** L).sum()) / q:.3f}; sum |lam|^L / q = {(r ** L).sum() / q:.2e}", flush=True)
