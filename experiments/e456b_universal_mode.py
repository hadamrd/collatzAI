"""e456b: is the slow mode a q-independent function on small rationals?  And why the exact double eigenvalues?
(duality.md section 10)
(1) For primes q1 < q2, compute the top nontrivial eigenspace (dimension 2: the eigenvalue is exactly double) of
    S_q = (A + A^T)/2; restrict to residues that are reductions of rationals a/b with height <= Hc (the same rational set
    for both q, injective since 2 Hc^2 < q1).  Measure the principal angle between the two restricted 2-dim subspaces
    (cosine 1 = identical functions on Q).  Control: q2 eigenspace vs random 2-dim subspace.
(2) Look for the symmetry behind the double eigenvalue: test Mobius involutions sigma(x) = c/x, -1-x, -x, 1/(cx) ... for
    sigma S sigma = S.
Usage: python e456b_universal_mode.py q1 q2 Hc
"""
import sys, math, numpy as np
from math import gcd
q1, q2, Hc = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
rats = sorted({(a // gcd(a, b), b // gcd(a, b)) for b in range(1, Hc + 1) for a in range(-Hc, Hc + 1) if gcd(a, b) == 1})
def S_of(q):
    h = pow(2, -1, q); x = np.arange(q); A = np.zeros((q, q)); A[x, x * h % q] += 0.5; A[x, (3 * x + 1) * h % q] += 0.5
    return (A + A.T) / 2
def topspace(q, k=2):
    w, V = np.linalg.eigh(S_of(q)); return w[-1 - k:-1], V[:, -1 - k:-1]
def restrict(V, q):
    idx = [a * pow(b, -1, q) % q for a, b in rats]; assert len(set(idx)) == len(idx); M = V[idx]; Qm, _ = np.linalg.qr(M); return Qm
w1, V1 = topspace(q1); w2, V2 = topspace(q2)
print(f"q1={q1}: top nontrivial eigenvalues {np.round(w1, 6)};  q2={q2}: {np.round(w2, 6)};  {len(rats)} rationals with height <= {Hc}")
U1, U2 = restrict(V1, q1), restrict(V2, q2)
cos = np.linalg.svd(U1.T @ U2, compute_uv=False)
rng = np.random.default_rng(0); Ur, _ = np.linalg.qr(rng.standard_normal(U2.shape)); cr = np.linalg.svd(Ur.T @ U2, compute_uv=False)
print(f"(1) principal cosines between the restricted top eigenspaces: {np.round(cos, 3)}   (random control {np.round(cr, 3)})")
# share of the eigenspace's mass on the height ball
for q, V in ((q1, V1), (q2, V2)):
    idx = [a * pow(b, -1, q) % q for a, b in rats]; print(f"    q={q}: mass of top eigenspace on the {len(rats)} small rationals: {(V[idx] ** 2).sum() / 2:.3f} (uniform {len(rats) / q:.3f})")
# (2) symmetry search on q1
S = S_of(q1); x = np.arange(q1)
cands = {}
for c in range(1, q1):
    cands[f"x->{c}/x"] = None
def test(sig):
    return np.abs(S[np.ix_(sig, sig)] - S).max()
best = []
inv = np.array([pow(int(t), -1, q1) if t else 0 for t in x])
for c in range(1, q1):
    sig = (c * inv) % q1; sig[0] = 0
    e = test(sig)
    if e < 1e-12: best.append(f"c/x, c={c}")
for name, sig in [("-x", (-x) % q1), ("-1-x", (-1 - x) % q1), ("-1/3-x", (-pow(3, -1, q1) - x) % q1)]:
    if test(sig) < 1e-12: best.append(name)
print("(2) exact symmetries found among tested involutions:", best[:6] if best else "none")
