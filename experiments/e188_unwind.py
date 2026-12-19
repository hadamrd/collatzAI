"""e188 (item 190): is the identity envelope the v-fold (b,b)-loop image of unit translations?
Exact recursion S_m(psi) = 3 sum_{b,b'} p_b p_b' S_{m-1}(P_{b,b'} psi) (item 80/170, applied to K_m and K_{m-1}).
For psi = T_j, j = 3^v j', the (b,b) loops keep the multiplier a and send beta -> (a + 2^b beta - 1)/3 (unwinding one digit);
after v loop steps the state at level d = c - v is a translation by a unit (a = 1 mod 3^d).
L = sum over loop-only paths of prod(3 p_b^2) * S_d(endpoint).  Compare with S_c(psi) at the envelope argmax j' (found by FFT).
usage: law.bin N "c:d,c:d,..." BMAX"""
import sys, numpy as np
path, N = sys.argv[1], int(sys.argv[2]); pairs = [tuple(int(x) for x in s.split(':')) for s in sys.argv[3].split(',')]; BMAX = int(sys.argv[4])
mu = np.fromfile(path, dtype=np.float32); mu /= np.float32(np.sum(mu, dtype=np.float64))
lv = {N: mu}; del mu
for k in range(N-1, 0, -1): lv[k] = lv[k+1].reshape(3, -1).sum(axis=0)
CM = max(c for c, _ in pairs)
for k in [k for k in lv if k > CM]: del lv[k]
for k in list(lv): lv[k] = lv[k].astype(np.float64)
lv[0] = np.array([1.0])
# weights from the law itself would need theta; read them from argv-free convention: geometric theta from env, else 1/2
import os
W = os.environ.get('E188_W')            # "p1,p2,..." explicit weights; default geometric 1/2
p = [float(x) for x in W.split(',')] if W else [0.5**b for b in range(1, BMAX+1)]
p = p[:BMAX]
def K(m, a, b):
    if m == 0: return 1.0
    Mm = 3**m; x = np.arange(Mm); v = lv[m]
    return Mm*float(v @ v[(a*x + b) % Mm])
def S(m, a, b): return K(m, a % 3**m, b % 3**m) - K(m-1, a % 3**(m-1), b % 3**(m-1))
def preds(a, beta, m):                   # all admissible (b,b') predecessors of z -> a z + beta at level m (state mod 3^m)
    big = 3**m; out = []
    for b in range(1, BMAX+1):
        for bp in range(1, BMAX+1):
            t = (pow(2, bp, big)*pow(pow(2, b, big), -1, big)) % big
            num = (t*a + pow(2, bp, big)*beta - 1) % big
            if num % 3: continue
            out.append((b, bp, (t*a) % (big//3), (num//3) % (big//3), p[b-1]*p[bp-1]))
    return out
def argmax_jp(c, d):
    M = 3**c; mod = 3*M; p4 = np.empty(M, dtype=np.int64); p4[0] = 1; f = 1
    while f < M:
        n = min(f, M-f); p4[f:f+n] = (p4[:n]*pow(4, f, mod)) % mod; f += n
    P = np.abs(np.fft.fft(lv[c][(p4 - 1)//3 % M]))**2; del p4
    kp = np.arange(1, M); kp = kp[kp % 3 != 0]; s_c = P[kp].sum(); B = 3**d
    G = np.bincount(kp % B, weights=P[kp], minlength=B); ch = np.fft.fft(G).real
    R = np.array([r for r in range(B) if r % 3]); i = int(np.argmax(ch[R])); return int(R[i]), ch[R][i]/s_c, s_c
for c, d in pairs:
    v = c - d; JP = dict(tuple(int(x) for x in t.split(':')) for t in os.environ.get('E188_JP', '').split(',') if t)
    if c in JP:                                                        # memory guard: skip the level-c FFT, j' given (e.g. from e186)
        jp = JP[c]; s_c = 3**c*float(lv[c] @ lv[c]) - 3**(c-1)*float(lv[c-1] @ lv[c-1]); A = float('nan')
    else: jp, A, s_c = argmax_jp(c, d)
    j = 3**v*jp; M = 3**c
    a, beta = pow(4, j, M), ((pow(4, j, 3*M) - 1)//3) % M
    Sc = S(c, a, beta)
    full1 = sum(3*w*S(c-1, aP, bP) for _, _, aP, bP, w in preds(a, beta, c))
    loop1 = sum(3*w*S(c-1, aP, bP) for b, bp, aP, bP, w in preds(a, beta, c) if b == bp)
    states = {(a, beta): 1.0}
    for step in range(v):
        m = c - step; new = {}
        for (aa, bb), wt in states.items():
            for b, bp, aP, bP, w in preds(aa, bb, m):
                if b != bp: continue
                new[(aP, bP)] = new.get((aP, bP), 0.0) + wt*3*w
        states = new
    L = sum(wt*S(d, aa, bb) for (aa, bb), wt in states.items())
    B = 3**d; w = np.zeros(B)
    for (aa, bb), wt in states.items(): w[bb % B] += wt
    U = np.array([u for u in range(B) if u % 3]); wt_ = w.copy(); wt_[U] -= w[U].sum()/len(U)
    F = np.abs(np.fft.fft(wt_))[U].max()/w[U].sum()
    print(f"   walk law on units mod 3^{d}: max nontrivial |Fourier| / mass = F({d}) = {F:.6e}", flush=True)
    units = all(bb % 3 for (_, bb) in states) and all(aa % 3**d == 1 for (aa, _) in states)
    print(f"c={c} d={d} v={v}: j'={jp} A={A:.6e} S_c/s_c={Sc/s_c:.6e}; 1-step recursion {full1/Sc:.6f} (loop share {loop1/Sc:+.4f}); "
          f"#endpoints={len(states)} unit-translations={units}; L/S_c={L/Sc:+.4f}; total loop weight={sum(states.values()):.6f}", flush=True)
