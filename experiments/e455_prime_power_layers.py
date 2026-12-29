"""e455: the Collatz pair on Z/p^m, p >= 5: layer structure and spectrum (duality.md section 9, I83).
P0 f(x) = f(x/2), P1 f(x) = f((3x+1)/2) on functions on Z/q, q = p^m, h = 2^{-1} mod q.  On characters e_xi(x) = e(xi x/q):
   P0 e_xi = e_{h xi},   P1 e_xi = e(h xi / q) e_{3h xi}            (PROVED, one line)
so l2(Z/p^m) = (+)_{j<=m} (layer j: xi with v_p(xi) = m - j), each layer invariant, layer j = the primitive part mod p^j,
and layer m is a *twisted (magnetic) Cayley graph* on the unit group (Z/p^m)^* with generators h, 3h and phase e(h xi/q).
Checks: (i) the Fourier form against the permutation matrices (spectra equal); (ii) nesting: spec mod p^m = union of
primitive spectra of layers 1..m; (iii) the spectral radius rho_m of the averaged primitive operator (P0+P1)/2 as m grows,
i.e. does the walk mix at a uniform rate on all p-adic layers; (iv) wrong variant: phase removed -> radius 1 (no mixing);
(v) index of <2,3> in the units (number of blocks).
Usage: python e455_prime_power_layers.py
"""
import numpy as np
from sympy import n_order, totient
def prim_matrix(p, m, z=1.0, twist=True):
    q = p ** m; h = pow(2, -1, q); U = [x for x in range(q) if x % p]; idx = {u: i for i, u in enumerate(U)}
    B = np.zeros((len(U), len(U)), complex)
    for u in U:
        B[idx[h * u % q], idx[u]] += 0.5
        B[idx[3 * h * u % q], idx[u]] += 0.5 * z * (np.exp(2j * np.pi * h * u / q) if twist else 1.0)
    return B
def perm_matrix(q, z=1.0):
    h = pow(2, -1, q); x = np.arange(q); A = np.zeros((q, q), complex)
    A[x, x * h % q] += 0.5; A[x, (3 * x + 1) * h % q] += 0.5 * z; return A
def srt(e): return np.sort_complex(np.round(e, 8))
# (i)+(ii) on p=5, m=1..3 and p=7, m=1..2
if __name__ == "__main__":
  pass
for p, M in ([(5, 3), (7, 2)] if __name__ == "__main__" else []):
    full = np.linalg.eigvals(perm_matrix(p ** M))
    union = np.concatenate([[1.0]] + [np.linalg.eigvals(prim_matrix(p, j)) for j in range(1, M + 1)])
    a, b = np.sort(abs(full)), np.sort(abs(union))
    print(f"(i,ii) p={p} m={M}: |spec(full)| vs |union of primitive layers|: max diff {np.abs(a - b).max():.2e} (sizes {len(a)}, {len(b)})")
print("\n(iii) spectral radius of the averaged walk on the primitive layer mod p^m; (iv) untwisted radius; (v) blocks")
for p, mmax in [] if __name__ != "__main__" else [(5, 5), (7, 4), (11, 3), (13, 3), (17, 2), (19, 2), (23, 2), (29, 2), (31, 2), (37, 2), (41, 2), (43, 2)]:
    row = []
    for m in range(1, mmax + 1):
        if (p ** m) > 3200: break
        B = prim_matrix(p, m); ev = np.linalg.eigvals(B); rho = abs(ev).max()
        rho0 = abs(np.linalg.eigvals(prim_matrix(p, m, twist=False))).max() if p ** m < 1500 else float('nan')
        q = p ** m; H = None
        # order of the subgroup <2,3> in (Z/q)^*: compute by closure
        g = {1}; frontier = [1]
        while frontier:
            nf = []
            for x in frontier:
                for y in (2 * x % q, 3 * x % q):
                    if y not in g: g.add(y); nf.append(y)
            frontier = nf
        blocks = int(totient(q)) // len(g)
        row.append(f"m={m}: rho={rho:.4f} (untwisted {rho0:.3f}, blocks {blocks}, rms {np.sqrt((abs(ev) ** 2).mean()):.3f})")
    print(f"p={p:2d}: " + ";  ".join(row), flush=True)
