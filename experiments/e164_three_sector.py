"""e164 (item 139): three-sector chain 2Z+1 -> T1 -> identity at the pair-sum level G^S_w(y, delta), y mod 3^w, delta mod 3^L:
  G^S_w(y, d) = sum_t mu(y + 3^w t) mu(psi_S(y + 3^w t) + 3^w d),  psi: id, T1 (4z+1), 2Z+1 (2z+1).
(A) G^{T1}_w(4^{-1}(3W+1), d) ⊇ p2 p1 G^{2Z+1}_{w-1}(W, 2d)                     (branches (2,1))
(B) G^{id}_v(2^{-1}(3Y+1), d) ⊇ p1 p3 [G^{T1}_{v-1}(Y, 8d) + G^{T1}_{v-1}(Y, -8d)]   (branches (1,3) and (3,1))
tower: X-part G^(a)(y, d) = theta^{2(a-1)} G^(1)(2^{a-1} y, 2^{a-1} d).
Checks: (B) on the TRUE T1 sector vs the true (1,3)-tower cross terms (identity check); then the model:
  X_pred = tower(B(A(true 2Z+1)))  vs  X_true = W_v - D W_{v-1}  (orbit-non-constant parts, L2 cos and norm ratio),
  and the fraction of the true T1 sector's non-constant part explained by (A).  usage: law.bin N theta L vmin vmax"""
import sys, numpy as np
path, N, th, L, vmin, vmax = sys.argv[1], int(sys.argv[2]), float(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5]), int(sys.argv[6])
mu = np.fromfile(path, dtype=np.float32); mu = mu/np.float32(np.sum(mu, dtype=np.float64))
lv = {N: mu}
for k in range(N-1, 0, -1): lv[k] = lv[k+1].reshape(3, -1).sum(axis=0)
B = 3**L; U0 = [u for u in range(B) if u % 3 == 1]; iu = {u: i for i, u in enumerate(U0)}; nU = len(U0)
pa = lambda a: (1-th)*th**(a-1)
vk = np.array([L if k == 0 else next(e for e in range(L) if k % 3**(e+1)) for k in range(B)])
def Nproj(V):
    out = V.copy()
    for e in range(L+1):
        S = vk == e; out[:, S] -= out[:, S].mean(axis=1, keepdims=True)
    return out
def Gstate(w, mult, add):
    m = w + L; M = 3**m; P = 3**w; mm = lv[m].astype(np.float64); z = np.arange(M, dtype=np.int64)
    ps = (mult*z + add) % M; G = np.zeros((P, B))
    for d in range(B):
        G[:, d] = (mm*mm[(ps + P*d) % M]).reshape(B, P).sum(axis=0)
    return G
def spec(G, w):                                   # class-summed spectrum: S(u0,k) = sum_{y in u0} sum_d G(y,d) e^{+2 pi i k d/B}
    P = 3**w; F = np.fft.ifft(G, axis=1)*B; u0 = (1 + 3*np.arange(P)) % B
    return np.array([F[u0 == u].sum(axis=0) for u in U0])
def mapA(G21, w):                                 # G^{2Z+1}_{w-1} -> contribution to G^{T1}_w
    P1 = 3**(w-1); P = 3**w; W = np.arange(P1); Y = (pow(4, -1, P)*(3*W + 1)) % P
    out = np.zeros((P, B)); d = np.arange(B); out[Y] += pa(2)*pa(1)*G21[:, (2*d) % B]; return out
def mapB(GT1, v):                                 # G^{T1}_{v-1} -> (1,3)+(3,1) contribution to G^{id}_v
    P1 = 3**(v-1); P = 3**v; Y = np.arange(P1); Z = (pow(2, -1, P)*(3*Y + 1)) % P
    out = np.zeros((P, B)); d = np.arange(B)
    out[Z] += pa(1)*pa(3)*(GT1[:, (8*d) % B] + GT1[:, (-8*d) % B]); return out
def tower(G1, v, A=30):
    P = 3**v; y = np.arange(P); d = np.arange(B); out = np.zeros_like(G1)
    for a in range(1, A+1):
        s = pow(2, a-1, 3*P); out += th**(2*(a-1))*G1[(s*y) % P][:, (s*d) % B]
    return out
def cross13_true(v, A=30, off=2):                        # true tower of (a, a+2) cross terms from branch measures, at G level
    m = v + L; M = 3**m; P = 3**v; z = np.arange(M, dtype=np.int64); prev = lv[m-1].astype(np.float64)
    beta = {}
    for a in range(1, A+off+1):
        ok = (pow(2, a, 3)*z) % 3 == 1; ya = ((pow(2, a, 3*M)*z - 1) % (3*M))//3 % 3**(m-1)
        beta[a] = np.where(ok, pa(a)*prev[ya], 0.0)
    G = np.zeros((P, B))
    for d in range(B):
        sh = (z + P*d) % M
        G[:, d] = sum((beta[a]*beta[a+off][sh] + beta[a+off]*beta[a][sh]) for a in range(1, A+1)).reshape(B, P).sum(axis=0)
    return G
# exact D from e158 for X_true
ordr = 2*3**(L-1); wgt = np.array([(1-th)**2*th**(2*(r-1))/(1 - th**(2*ordr)) for r in range(1, ordr+1)]); inv2 = pow(2, -1, B)
D = np.zeros((nU*B, nU*B))
for u in U0:
    y0 = (u - 1)//3
    for e in range(3):
        y = (y0 + 3**(L-1)*e) % B
        for r in range(1, ordr+1):
            if (pow(2, r, 3)*y) % 3 != 1: continue
            uy = (pow(2, r, B)*y) % B; ia = pow(inv2, r, B)
            for k in range(B): D[iu[u]*B + k, iu[uy]*B + (ia*k) % B] += wgt[r-1]
cosn = lambda a, b: float(np.real(np.vdot(a.ravel(), b.ravel()))/(np.linalg.norm(a)*np.linalg.norm(b)))
print(f"theta={th} L={L}")
for v in range(vmin, vmax+1):
    G21 = Gstate(v-2, 2, 1); GT1 = Gstate(v-1, 4, 1)
    GT1_A = mapA(G21, v-1)
    sT, sA = Nproj(spec(GT1, v-1)), Nproj(spec(GT1_A, v-1))
    X13_true = cross13_true(v); X13_fromT1 = tower(mapB(GT1, v), v); X13_model = tower(mapB(GT1_A, v), v)
    idchk = np.abs(X13_fromT1 - X13_true).max()/np.abs(X13_true).max()
    Wv = spec(Gstate(v, 1, 0), v).real; Wp = spec(Gstate(v-1, 1, 0), v-1).real
    Xtrue = Nproj(Wv - (D@Wp.ravel()).reshape(nU, B))
    Xm = Nproj(spec(X13_model, v).real); X13 = Nproj(spec(X13_true, v).real)
    print(f" v={v}: (B) identity check {idchk:.1e}; T1 sector: |N A|/|N T1| {np.linalg.norm(sA)/np.linalg.norm(sT):.3f}, cos {cosn(sA, sT):+.3f};"
          f" X: |N X13|/|N X| {np.linalg.norm(X13)/np.linalg.norm(Xtrue):.3f} cos {cosn(X13, Xtrue):+.3f};"
          f" model |N Xm|/|N X| {np.linalg.norm(Xm)/np.linalg.norm(Xtrue):.3f} cos {cosn(Xm, Xtrue):+.3f}", flush=True)
