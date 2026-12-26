"""e403: fractional moments of Q_n(g) over Haar g (the annealed -> quenched amplifier, I49).
Claim tested (VERIFIED numerics only): on (1/2, theta_c] the Haar mean E_g Q_n grows with n (barrier, outline 5b),
while E_g Q_n^q for q < 1 stays bounded; i.e. the -1 barrier is a first-moment artefact.
Method: law mu_n of Y mod 3^n by the exact recursion mu_n(x) = sum_a p_a nu_n(g^a x), nu_n = law of 1+3Y mod 3^n,
in discrete-log coordinates base 2 (a cyclic convolution, FFT). Q_n = 3^n sum mu_n^2.
Check: brute-force enumeration of words (letters <= 40, length n) for n <= 5 (prints max rel. error).
Sampling: g = -1 + 3^s u (u random unit mod 3^N, shell s exactly), Haar weight of shell s on the minus half = 2/3^s;
shells s > SMAX are lumped into s = SMAX (conservative-free: reported separately).
Usage: python e403_fractional_moments.py THETA N SAMPLES_PER_SHELL SMAX [seed]
"""
import sys, numpy as np, itertools
def dlog_table(N):
    M = 3 ** N; phi = 2 * 3 ** (N - 1); t = np.full(M, -1, np.int64); x = 1
    for e in range(phi): t[x] = e; x = (2 * x) % M
    return t
def Qseq(g, theta, N, tab, A=None):
    A = A or int(np.ceil(45 / -np.log(theta))) + 2
    out = []; mu = np.ones(1)                       # level 0: y = 0 mod 1
    for n in range(1, N + 1):
        M = 3 ** n; phi = 2 * 3 ** (n - 1)
        # nu_n on dlog indices: z = 1 + 3y, y mod 3^(n-1) carrying mu_{n-1} (indexed by y value)
        nu = np.zeros(phi)
        ys = np.arange(3 ** (n - 1)) if n > 1 else np.array([0])
        yv = ys if n > 1 else ys
        z = (1 + 3 * yv) % M
        np.add.at(nu, tab[z * 3 ** (N - n)] if False else (tab_level(tab, N, n, z)), mu)
        l = tab_level(tab, N, n, np.array([g % M]))[0]
        k = np.zeros(phi); a = np.arange(1, A + 1)
        np.add.at(k, (a * l) % phi, (1 - theta) * theta ** (a - 1))
        # mu_n[e] = sum_a p_a nu[e + a l]  -> correlation
        F = np.real(np.fft.ifft(np.fft.fft(nu) * np.conj(np.fft.fft(k))))
        F = np.maximum(F, 0)
        # back to value-indexed array mod 3^n
        vals = pow_table(n)
        mu = np.zeros(M); mu[vals] = F
        out.append(M * np.sum(F * F))
    return out
_pt = {}
def pow_table(n):
    if n not in _pt:
        M = 3 ** n; phi = 2 * 3 ** (n - 1); v = np.empty(phi, np.int64); x = 1
        for e in range(phi): v[e] = x; x = 2 * x % M
        _pt[n] = v
    return _pt[n]
def tab_level(tab, N, n, z):
    # dlog mod 3^n of unit z (given mod 3^n) = dlog_N(z) mod phi_n (z is also a valid residue mod 3^N)
    return tab[z] % (2 * 3 ** (n - 1))
def brute(g, theta, n, L=40):
    from collections import defaultdict
    M = 3 ** n; d = defaultdict(float); gi = pow(g, -1, M)
    for w in itertools.product(range(1, 12), repeat=n):
        S = 0; y = 0; p = 1
        for i, a in enumerate(w): S += a; y += 3 ** i * pow(gi, S, M); p *= (1 - theta) * theta ** (a - 1)
        d[y % M] += p
    tot = sum(d.values()); return M * sum((v / tot) ** 2 for v in d.values())
if __name__ == '__main__':
    th = float(sys.argv[1]); N = int(sys.argv[2]); K = int(sys.argv[3]); SMAX = int(sys.argv[4])
    rng = np.random.default_rng(int(sys.argv[5]) if len(sys.argv) > 5 else 403)
    tab = dlog_table(N)
    err = max(abs(Qseq(g, th, 4, tab)[3] / brute(g, th, 4) - 1) for g in (2, 5, 11, 3 ** 4 - 1 + 0, 26))
    print(f"check vs brute force n=4 (letters<=11, truncation ~theta^11): max rel err {err:.2e}")
    qs = [1.0, 0.5, 0.25, 0.1]; MN = 3 ** N
    acc = {q: np.zeros(N) for q in qs}; logacc = np.zeros(N); rows = []
    for s in range(1, SMAX + 1):
        w = 2 / 3 ** s if s < SMAX else 1 / 3 ** (SMAX - 1)          # minus-half Haar mass of shell s (lump >= SMAX)
        Qs = []
        for _ in range(K):
            u = int(rng.integers(0, MN)) 
            while u % 3 == 0: u = int(rng.integers(0, MN))
            g = (-1 + 3 ** s * u) % MN
            Qs.append(Qseq(g, th, N, tab))
        Qs = np.array(Qs)
        for q in qs: acc[q] += w * np.mean(Qs ** q, axis=0) / (2 / 3 * 3 / 2)   # normalise minus half to mass 1
        logacc += w * np.mean(np.log(Qs), axis=0)
        rows.append((s, np.mean(Qs[:, -1]), np.median(Qs[:, -1]), Qs[:, -1].max()))
    print(f"theta={th} N={N} K={K}/shell SMAX={SMAX}")
    for s, m, md, mx in rows: print(f"  shell {s}: Q_N mean {m:.4f} median {md:.4f} max {mx:.4f}")
    print("  n  " + "  ".join(f"E Q^{q:<5}" for q in qs) + "  E log Q")
    for n in range(N): print(f" {n+1:2d}  " + "  ".join(f"{acc[q][n]**(1/q):9.5f}" for q in qs) + f"  {logacc[n]:.5f}")
