"""e170 (item 147): clean-regime excess by resolution for large levels, via COSET autocorrelations (no 3^c FFT).
For j = 3^v j':  K_c(T_j) = 3^c sum_{i0 mod 3^v} sum_{s mod 3^(c-v)} nu_c(i0 + 3^v s) nu_c(i0 + 3^v (s + j')),
nu_c(i) = mu_c((4^i - 1)/3 mod 3^c), 4^(i0 + 3^v s) = 4^i0 * g^s, g = 4^(3^v) mod 3^(c+1).  Memory: the law + O(3^(c-v)) per coset batch.
Output as e168 (per-d contributions at the worst j, per-d all-j maxima).  usage: law.bin N theta v mlist(comma)"""
import sys, numpy as np
path, N, th, v = sys.argv[1], int(sys.argv[2]), float(sys.argv[3]), int(sys.argv[4]); ms = [int(x) for x in sys.argv[5].split(',')]
mmax = max(ms)
cur = np.fromfile(path, dtype=np.float32); cur = cur/np.float32(np.sum(cur, dtype=np.float64)); lev = N
Kc, Q = {}, {}
while lev > N - 1 or lev >= v:                                    # descend levels; compute what is needed at each
    c = lev
    if c <= mmax and c >= v + 1:
        Lc = c - v; Mc = 3**Lc; mod = 3**(c+1); g = pow(4, 3**v, mod)
        gs = np.empty(Mc, dtype=np.int64); gs[0] = 1; f = 1
        while f < Mc:
            n = min(f, Mc - f); gs[f:f+n] = (gs[:n]*pow(g, f, mod)) % mod; f += n
        acc = np.zeros(Mc); BATCH = max(1, (1 << 21)//Mc); p4 = 1; i0 = 0; nco = 3**v
        while i0 < nco:
            nb = min(BATCH, nco - i0)
            starts = np.array([pow(4, i, mod) for i in range(i0, i0 + nb)], dtype=np.int64)
            u = (starts[:, None]*gs[None, :]) % mod
            x = cur[((u - 1)//3) % 3**c].astype(np.float64)
            F = np.fft.rfft(x, axis=1); acc += np.fft.irfft(np.abs(F)**2, n=Mc, axis=1).sum(axis=0)
            i0 += nb
        Kc[c] = 3**c*acc                                           # Kc[c][j'] = K_c(T_{3^v j'}), j' mod 3^(c-v)
    if c in (v, v + 1) or c <= mmax:
        CHQ = 1 << 22
        Q[c] = float(3**c*sum(float(np.dot(cur[i:i+CHQ].astype(np.float64), cur[i:i+CHQ].astype(np.float64))) for i in range(0, len(cur), CHQ)))
    if lev == v: break
    cur = cur.reshape(3, -1).sum(axis=0); lev -= 1
print(f"theta={th} v={v}: Q_v={Q[v]:.6f} Q_v+1={Q[v+1]:.6f}; check K_(v+1)(T_(3^v)) vs (3Q_v - Q_v+1)/2: {Kc[v+1][1]:.6f} vs {(3*Q[v]-Q[v+1])/2:.6f}")
for m in ms:
    jp = np.arange(1, 3**(m-v)); jp = jp[jp % 3 != 0]
    S = np.array([Kc[c][jp % 3**(c-v)] - (Kc[c-1][jp % 3**(c-1-v)] if c-1 > v else Q[v]) for c in range(v+2, m+1)])
    base = (Q[v] - Q[v+1])/2; exc = base + S.sum(axis=0); iw = int(np.argmax(exc))
    chk = np.abs(exc - (Kc[m][jp % 3**(m-v)] - Q[v])).max()
    print(f" v={v} m={m}: identity check {chk:.1e}; #j={len(jp)}; #violations={int((exc > 0).sum())}; worst excess {exc[iw]:+.5f} at j={3**v*int(jp[iw])}; base {base:+.5f}")
    print("   worst-j by d: " + ' '.join(f"d{d}:{S[d-2, iw]:+.4f}" for d in range(2, m-v+1)))
    print("   all-j max d:  " + ' '.join(f"d{d}:{S[d-2].max():+.4f}" for d in range(2, m-v+1)), flush=True)
