"""e212 (route W): the irreducible pair-state distribution mod 3^l and the exact level-propagation identity.

For words w, w' of length j colliding mod 3^j, psi_{w'w} = phi_{w'}^{-1} phi_w : z -> alpha z + beta with
    alpha = 2^{S'-S},  beta = 2^{S'} (O_j(w) - O_j(w'))/3^j        (3-adic unit / integer).
pi_j(alpha,beta)  := 3^j sum_{collide, psi = (alpha,beta) mod 3^l} p_w p_w'          (mass Q_j)
rho_j             := pi_j - A2 pi_{j-1}   (pairs whose FIRST letters differ; mass R_j)
Identity (PROVED in bet1prime_W.md): with h_l the level-l component of the density of mu (a function on Z/3^l),
    E_{l+m} = A2^m |h_l|^2 + sum_{i=0}^{m-1} A2^i <rho_{m-i}, C_h>,   C_h(alpha,beta) = 3^-l sum_z h(z) h(alpha z+beta),
and the beta-uniform part of rho_j (within cosets of 3^(l-1)) contributes 0.  We print the check of the identity,
x_j := <rho_j, C_h>, and the l^1 beta-discrepancy D_j of rho_j (normalised by R_j).
usage: python e212_W_digit.py theta l J
"""
import sys
import numpy as np


def powtab(mod, N):
    p = np.empty(N, dtype=np.int64); x = 1
    for i in range(N):
        p[i] = x; x = (x * 2) % mod
    return p


def main():
    theta = float(sys.argv[1]); l = int(sys.argv[2]); J = int(sys.argv[3])
    A2 = 3 * (1 - theta) / (1 + theta)
    P = 2 * 3 ** (l - 1)                 # S mod P determines 2^S mod 3^l
    ml = 3 ** l
    # unit group mod 3^l as alpha values; beta in Z/3^l
    pis = []
    # j = 0: pi_0 = delta at (alpha=1, beta=0)
    pi0 = np.zeros((ml, ml)); pi0[1, 0] = 1.0
    pis.append(pi0)
    Jprev = None; pow_prev = None
    for j in range(1, J + 1):
        mod = 3 ** (j + l); N = 2 * 3 ** (j + l - 1)
        pw = powtab(mod, N)
        dl = np.full(mod, -1, dtype=np.int64); dl[pw] = np.arange(N)
        Jz = np.zeros((N, P))
        if j == 1:
            Jz[0, 0] = 1.0                    # 1 + 3*O_0 = 1, S = 0
        else:
            Wv = (1 + 3 * pow_prev) % mod     # O_{j-1} = 2^{i'} mod 3^{j+l-1}
            iw = dl[Wv]
            assert (iw >= 0).all()
            Jz[iw, :] = Jprev
        # convolve with the letter: i -> i - a, s -> s + a
        u = np.arange(N)
        c = (1 - theta) * theta ** (np.where(u == 0, N, u) - 1) / (1 - theta ** N)
        K = np.zeros((N, P))
        np.add.at(K, ((-u) % N, u % P), c)
        Jn = np.real(np.fft.ifft2(np.fft.fft2(Jz) * np.fft.fft2(K)))
        Jn = np.maximum(Jn, 0.0)
        # scatter to (t, r, s) with x = r + 3^j t
        x = pw
        r = x % 3 ** j; t = x // 3 ** j
        A = np.zeros((ml, 3 ** j, P))
        A[t, r, :] = Jn
        F = np.fft.fft(A, axis=0)
        G = np.einsum('krs,kru->ksu', F, np.conj(F))
        Cst = np.real(np.fft.ifft(G, axis=0))      # Cst[delta, s, s'] = sum_r sum_t A[t,r,s] A[t-delta,r,s']
        pij = np.zeros((ml, ml))
        p2 = powtab(ml, P)
        for s in range(P):
            for s2 in range(P):
                alpha = p2[(s2 - s) % P]
                for d in range(ml):
                    beta = (p2[s2] * d) % ml
                    pij[alpha, beta] += 3 ** j * Cst[d, s, s2]
        pis.append(pij)
        Jprev = Jn; pow_prev = pw
    # law of Y to get Q and h_l
    import importlib.util, os
    spec = importlib.util.spec_from_file_location("law", os.path.join(os.path.dirname(os.path.abspath(__file__)), "e212_W_law.py"))
    law = importlib.util.module_from_spec(spec); spec.loader.exec_module(law)
    o = law.run(theta, J + l, verbose=False)
    Q = o["Q"]
    # density of Y mod 3^l and mod 3^(l-1) -> level-l component h on Z/3^l
    lam = law_mod(theta, l)
    dens = ml * lam
    lower = np.zeros(ml)
    if l >= 1:
        m1 = 3 ** (l - 1)
        for z in range(ml):
            lower[z] = np.mean(dens[[(z % m1) + m1 * q for q in range(3)]])
    h = dens - lower
    hn = float(np.sum(h ** 2) / ml)
    Ch = np.zeros((ml, ml))
    for a in range(ml):
        if a % 3 == 0:
            continue
        for b in range(ml):
            Ch[a, b] = np.sum(h * h[(a * np.arange(ml) + b) % ml]) / ml
    print(f"theta={theta} l={l} A2={A2:.6f}  |h_l|^2={hn:.8f} (Q_l-Q_(l-1)={Q[l]-Q[l-1]:.8f})")
    rhos = [None] + [pis[j] - A2 * pis[j - 1] for j in range(1, J + 1)]
    xs = [None] + [float(np.sum(rhos[j] * Ch)) for j in range(1, J + 1)]
    m1 = 3 ** (l - 1)
    print("  j     R_j(mass)     x_j=<rho_j,C_h>    D_j/R_j (beta-discrepancy within 3^(l-1)-cosets)")
    for j in range(1, J + 1):
        rj = rhos[j]
        D = 0.0
        for a in range(ml):
            if a % 3 == 0:
                continue
            for b0 in range(m1):
                idx = [b0 + m1 * q for q in range(3)]
                v = rj[a, idx]
                D += np.abs(v - v.mean()).sum()
        print(f" {j:2d}   {rj.sum():.8f}   {xs[j]:+.4e}        {D / rj.sum():.4e}")
    print("  identity check:  m   E_{l+m} predicted      E_{l+m} true")
    for m in range(1, J + 1):
        pred = A2 ** m * hn + sum(A2 ** i * xs[m - i] for i in range(m))
        print(f"            {m:2d}   {pred:.10e}   {Q[l+m]-Q[l+m-1]:.10e}")


def law_mod(theta, l):
    """P(Y = y mod 3^l) as an array over Z/3^l."""
    import importlib.util, os
    spec = importlib.util.spec_from_file_location("law", os.path.join(os.path.dirname(os.path.abspath(__file__)), "e212_W_law.py"))
    lawm = importlib.util.module_from_spec(spec); spec.loader.exec_module(lawm)
    # rerun the DP to level l, return lam in additive coords
    mod = 3 ** l; M = 2 * 3 ** (l - 1)
    out = np.zeros(mod)
    # small direct DP over levels (cheap for small l)
    lam_prev = None; pow_prev = None
    for n in range(1, l + 1):
        md = 3 ** n; Mn = 2 * 3 ** (n - 1)
        pw = powtab(md, Mn)
        dl = np.full(md, -1, dtype=np.int64); dl[pw] = np.arange(Mn)
        rho = np.zeros(Mn)
        if n == 1:
            rho[0] = 1.0
        else:
            rho[dl[1 + 3 * pow_prev]] = lam_prev
        r = np.arange(Mn)
        c = (1 - theta) * theta ** (np.where(r == 0, Mn, r) - 1) / (1 - theta ** Mn)
        lam = np.real(np.fft.ifft(np.conj(np.fft.fft(c)) * np.fft.fft(rho)))
        lam_prev = lam; pow_prev = pw
    out[pow_prev] = lam_prev
    return out


if __name__ == "__main__":
    main()
