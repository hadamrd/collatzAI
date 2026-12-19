"""e169 (items 143, 145): exact predecessor decomposition of a refined pair-state spectrum.
Target psi_T(Y) = mT Y + aT. Branches (b, b'): Y = 2^{-b}(3W+1), Y' = 2^{-b'}(3W'+1) give W' = psi_P(W) + 3^{w-1} 2^{b'} delta with
  psi_P(W) = 2^{b'-b} mT W + (2^{b'-b} mT + 2^{b'} aT - 1)/3      (valid iff the constant is a 3-adic integer)
and EXACTLY  G^T_w(2^{-b}(3W+1), delta) = sum_{valid (b,b')} p_b p_b' G^{P(b,b')}_{w-1}(W, 2^{b'} delta).
Reports, adding predecessors in order of weight: |pred - true|/|true| (full) and the non-constant norm ratio / cos at class level.
usage: law.bin N theta L w mT aT BMAX"""
import sys, numpy as np
path, N, th, L, w, mT, aT, BMAX = sys.argv[1], int(sys.argv[2]), float(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5]), int(sys.argv[6]), int(sys.argv[7]), int(sys.argv[8])
mu = np.fromfile(path, dtype=np.float32); mu = mu/np.float32(np.sum(mu, dtype=np.float64))
lv = {N: mu}
for k in range(N-1, 0, -1): lv[k] = lv[k+1].reshape(3, -1).sum(axis=0)
B = 3**L; U0 = [u for u in range(B) if u % 3 == 1]; nU = len(U0)
pa = lambda a: (1-th)*th**(a-1)
vk = np.array([L if k == 0 else next(e for e in range(L) if k % 3**(e+1)) for k in range(B)])
def Nproj(V):
    out = V.copy()
    for e in range(L+1):
        S = vk == e; out[:, S] -= out[:, S].mean(axis=1, keepdims=True)
    return out
def Gstate(ww, mult, add):
    m = ww + L; M = 3**m; P = 3**ww; mm = lv[m].astype(np.float64); z = np.arange(M, dtype=np.int64)
    ps = ((mult % M)*z + (add % M)) % M; G = np.zeros((P, B))
    for d in range(B): G[:, d] = (mm*mm[(ps + P*d) % M]).reshape(B, P).sum(axis=0)
    return G
def spec(G, ww):
    P = 3**ww; F = np.fft.ifft(G, axis=1)*B; u0 = (1 + 3*np.arange(P)) % B
    return np.array([F[u0 == u].sum(axis=0) for u in U0])
K3 = 3**40
preds = []
for b in range(1, BMAX+1):
    for b2 in range(1, BMAX+1):
        a2 = pow(2, b2 - b, K3) if b2 >= b else pow(pow(2, b - b2, K3), -1, K3)
        mP = a2*mT % K3; num = (a2*mT + pow(2, b2, K3)*aT - 1) % K3
        if num % 3: continue
        preds.append((pa(b)*pa(b2), b, b2, mP, num//3))
preds.sort(reverse=True)
GT = Gstate(w, mT, aT); sT = Nproj(spec(GT, w)); P = 3**w
W = np.arange(3**(w-1)); d = np.arange(B); acc = np.zeros_like(GT)
print(f"theta={th} L={L} w={w} target {mT}Y+{aT}: |N true|/|true| = {np.linalg.norm(sT)/np.linalg.norm(spec(GT, w)):.4f}")
for wt, b, b2, mP, aP in preds:
    GP = Gstate(w-1, mP, aP); f = (pow(2, -b, 3*P)*(3*W + 1)) % P
    acc[f] += wt*GP[:, (pow(2, b2, B)*d) % B]
    sA = Nproj(spec(acc, w))
    cs = float(np.vdot(sA.ravel(), sT.ravel()).real/(np.linalg.norm(sA)*np.linalg.norm(sT)))
    small = lambda x: x if x < 1e6 else x % 3**12
    print(f"  + (b,b')=({b},{b2}) weight {wt:.4g} state {small(mP) if mP < 1e6 else '...'}W+{aP if aP < 1e6 else '(3-adic)'}:"
          f" full rel. err {np.abs(acc - GT).sum()/np.abs(GT).sum():.2e}; non-const |pred|/|true| {np.linalg.norm(sA)/np.linalg.norm(sT):.4f} cos {cs:+.4f}", flush=True)
