"""e151 (item 118): angular profile of conductor shells (theta = 1/2 primarily).
nu on Z/3^m in the log coordinate u = 4^i; P_k = |nuhat_k|^2 (normalized so K_m(T_j) = sum_k P_k cos(2 pi k j / 3^m)).
Shell c: k = 3^(m-c) k', 3 not| k'; angle phi = 2 pi k'/3^c (folded to [0, pi]); mass_c = Q_c - Q_{c-1}; level-independent.
Checks: rho_c := 2 sum_{shell c} P h(phi), h(phi) = (4 cos phi - 1)/(17 - 8 cos phi) = Re sum_j 4^-j e^{ij phi},
equals R_{c+1} - R_c, where R_n = 2 sum_j 4^-j K_{n-1}(T_j) (the overlap formula; at theta=1/2, R_n = Q_n - Q_{n-1}).
Prints the angular density f_c (12 bins on [0, pi], uniform = 1) and its first cosine moments <cos(j phi)> for j = 1, 2, 4, 9.
usage: law.bin N theta m"""
import sys, numpy as np
path, N, th, m = sys.argv[1], int(sys.argv[2]), float(sys.argv[3]), int(sys.argv[4])
A2 = 3*(1-th)/(1+th)
mu = np.fromfile(path, dtype=np.float32); mu = mu/np.float32(np.sum(mu, dtype=np.float64))
lv = {N: mu}
for k in range(N-1, 0, -1): lv[k] = lv[k+1].reshape(3, -1).sum(axis=0)
Q = {0: 1.0}
for k in range(1, m+1): v = lv[k].astype(np.float64); Q[k] = len(v)*np.dot(v, v)
M = 3**m; mod = 3*M
p4 = np.empty(M, dtype=np.int64); p4[0] = 1; f = 1
while f < M:
    n = min(f, M-f); p4[f:f+n] = (p4[:n]*pow(4, f, mod)) % mod; f += n
nu = lv[m].astype(np.float64)[(p4 - 1)//3 % M]; del p4
P = np.abs(np.fft.fft(nu))**2                       # sum_k P_k = M * sum nu^2 * M / M ... normalize below
P *= Q[m]/P.sum()                                   # so that sum_k P_k = Q_m = K_m(T_0)
ct, t2 = 6*(1-th)/(1+th), th*th                     # item 120: overlap weights w_j = ct * theta^(2j)
h = lambda ph: ct*np.real(t2*np.exp(1j*ph)/(1 - t2*np.exp(1j*ph)))   # = sum_j w_j cos(j phi); theta=1/2: (4cos-1)/(17-8cos)
R = {n: Q[n] - A2*Q[n-1] for n in range(1, m+1)}
print(f"theta={th} m={m}: shell 0 mass {P[0]:.5f} (=Q_0=1), rho_0 = P_0*sum_j w_j = {P[0]*ct*t2/(1-t2):.5f} vs R_1 = {R[1]:.5f}")
B = 12
DCS = []
for c in range(1, m+1):
    kp = np.arange(1, 3**c); kp = kp[kp % 3 != 0]
    idx = kp*3**(m-c); w = P[idx]; ph = 2*np.pi*kp/3**c
    phf = np.where(ph > np.pi, 2*np.pi - ph, ph)
    mass = w.sum(); rho = np.sum(w*h(ph))
    dR = (R[c+1] - R[c]) if c+1 in R else float('nan')
    hist = np.histogram(phf, bins=B, range=(0, np.pi), weights=w)[0]/mass*B
    mom = ' '.join(f"<cos{j}>={np.sum(w*np.cos(j*ph))/mass:+.4f}" for j in (1, 2, 4, 9))
    # shell discrepancy: D_c = max over j with v3(j) <= c-2 of <cos(2 pi k' j/3^c)>  (autocorrelation of the shell measure)
    Dc = float('nan')
    if c >= 2:
        wf = np.zeros(3**c); wf[kp] = w
        cj = np.fft.fft(wf).real                                 # cj[j] = sum_k' w_k' cos(2 pi k' j / 3^c)
        jj = np.arange(3**c); vj = np.zeros(3**c, dtype=int); x = jj.copy()
        for _ in range(c+1):
            msk = (x % 3 == 0) & (x != 0); vj[msk] += 1; x[msk] //= 3
        vj[0] = c; sel = vj <= c-2
        if sel.any(): Dc = float(np.max(cj[sel]))/mass; Dj = int(jj[sel][np.argmax(cj[sel])])
        DCS.append((c, Dc, mass))
    print(f"  D_c = {Dc:+.4f}" + (f" at j={Dj}" if c >= 2 and Dc == Dc else ''))
    print(f"c={c:2d} mass {mass:.4f} (Q_c-Q_c-1 {Q[c]-Q[c-1]:.4f})  rho_c {rho:+.6f} vs R_c+1 - R_c {dR:+.6f}  {mom}\n"
          f"      f_c on [0,pi] (12 bins, uniform=1): " + ' '.join(f"{x:.2f}" for x in hist), flush=True)
tot = sum(mass*max(D, 0) for c, D, mass in DCS if c >= 2)
print(f"sum_c mass_c D_c^+ (c=2..{m}) = {tot:.4f};  tail trend D_c: " + ' '.join(f"{D:.4f}" for c, D, _ in DCS[-6:]))
