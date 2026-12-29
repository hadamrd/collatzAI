"""e458: the exact double eigenvalues of S = (A + A^T)/2 mod q (duality.md section 11, I85).
(1) multiplicity pattern of the whole spectrum (how many eigenvalues are paired to 1e-9);
(2) in the Fourier basis, S_hat(xi, eta) = <e_xi, S e_eta>; test candidate symmetries U of S_hat:
    complex conjugation K combined with xi -> -xi (this is just 'S real'), and xi -> c*xi multiplications;
(3) control: the same multiplicity count for a random pair of permutations (no arithmetic).
Usage: python e458_degeneracy.py q
"""
import sys, numpy as np
q = int(sys.argv[1]); h = pow(2, -1, q); x = np.arange(q)
def S_from(p0, p1):
    A = np.zeros((q, q)); A[x, p0] += 0.5; A[x, p1] += 0.5; return (A + A.T) / 2
def paired(w, tol=1e-9):
    w = np.sort(w); d = np.diff(w); return (d < tol).sum()
S = S_from(x * h % q, (3 * x + 1) * h % q); w = np.linalg.eigvalsh(S)
rng = np.random.default_rng(0); wr = np.linalg.eigvalsh(S_from(rng.permutation(q), rng.permutation(q)))
print(f"q={q}: near-equal adjacent eigenvalue pairs (|diff|<1e-9): Collatz {paired(w)} of {q - 1} gaps; random-permutation control {paired(wr)}")
ws = np.sort(w)[::-1][:12]; print("   top 12:", np.round(ws, 7))
# where are the unpaired ones?
d = np.diff(np.sort(w)); single = []
sw = np.sort(w)
for i in range(q):
    left = i > 0 and sw[i] - sw[i - 1] < 1e-9; right = i < q - 1 and sw[i + 1] - sw[i] < 1e-9
    if not (left or right): single.append(sw[i])
print(f"   unpaired eigenvalues: {len(single)}: {np.round(single[:10], 5)} ...")
# (2) multiplicative symmetries in the Fourier basis: S commutes with M_c: f(x) -> f(c x)?  i.e. sigma(x) = c x
best = []
for c in range(2, q):
    sig = c * x % q
    if np.abs(S[np.ix_(sig, sig)] - S).max() < 1e-12: best.append(c)
print("   x -> c x symmetries:", best[:10])
# general: S commutes with permutation sigma iff the graph is invariant. Test sigma(x) = c x + e for all c, e? too many; test e = c*t - t style
# Test the two-point structure: the map x -> -1 - x conjugates (3x+1)/2 to (3y+1)/2 ? and x/2 to (y-1)/2 ...
