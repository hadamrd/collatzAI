"""Item 208: direct measurement of the missing lemma ML (doubling_route.md par. 4, 7).

Law convention as in e41: Syrac_n = 2^{-a}(1 + 3 Syrac'_{n-1}), letters Geom(q) on {1,2,..}.
f_k = 3^k nu_k (density on Z/3^k, zero off units).

Push_k(h): start from the measure h(y)/3^k on ALL residues y mod 3^k, apply k outer
steps y -> 2^{-a}(1+3y), and read the density 3^{2k} * (measure) at level 2k.
Markov property:  Push_k(f_k) = f_{2k},  Push_k(1)(x) = f_k(x mod 3^k).
ML weight:        W_eps(x) = Push_k(1[f_k >= eps])(x) / f_k(x mod 3^k).
R_k = min_x Push_k(f_k)(x) / f_k(x mod 3^k)   (cross-check against e193).

Usage: python e195_ml_weight.py q kmax "eps1,eps2"
Memory: level 2k arrays of size 2*3^(2k-1); k <= 7 keeps this under ~0.5 GB.
"""
import sys
import numpy as np
from e41_syracuse_atoms import pow_table, atoms


def letter_kernel(P, q):
    a = np.arange(1, P + 1, dtype=np.float64)
    w = np.zeros(P)
    w[(-np.arange(1, P + 1)) % P] = (1 - q) * np.power(q, a - 1) / (1 - q ** P)
    return np.fft.rfft(w)


def push(hs, k, q, steps=None):
    """hs: list of arrays of length 3^k (measures on Z/3^k). Push `steps` (default k)
    outer steps. Returns (list of level-(k+steps) measures indexed by dlog, pw table)."""
    steps = k if steps is None else steps
    mus = [np.asarray(h, dtype=np.float64) for h in hs]
    first = True
    pw_prev = None
    for n in range(k + 1, k + steps + 1):
        M = 3 ** n
        P = 2 * 3 ** (n - 1)
        pw = pow_table(M, P)
        dlog = np.full(M, -1, dtype=np.int64)
        dlog[pw] = np.arange(P)
        if first:
            X = (1 + 3 * np.arange(3 ** k, dtype=np.int64)) % M
            first = False
        else:
            X = (1 + 3 * pw_prev) % M
        idx = dlog[X]
        del dlog, X
        W = letter_kernel(P, q)
        new = []
        for mu in mus:
            nu = np.bincount(idx, weights=mu, minlength=P)
            new.append(np.fft.irfft(np.fft.rfft(nu) * W, n=P))
        mus = new
        del idx, W
        pw_prev = pw
    return mus, pw_prev


def main():
    q = float(sys.argv[1])
    kmax = int(sys.argv[2])
    epss = [float(e) for e in sys.argv[3].split(",")]
    # f_k for k <= kmax, and f_{2k} for validation of Push_k(f_k)
    laws = {}
    for n, mu, pw in atoms(kmax, q):
        full = np.zeros(3 ** n)
        full[pw] = mu
        laws[n] = full  # measure on Z/3^n
    print(f"q={q}  eps={epss}")
    print(" k   R_k        minW(eps)...            W@Rargmin(eps)...   thinfrac(eps)...  |Push1-fk|")
    for k in range(1, kmax + 1):
        nuk = laws[k]
        fk = 3 ** k * nuk
        hs = [nuk, np.full(3 ** k, 3.0 ** -k)]
        for e in epss:
            hs.append((fk >= e).astype(np.float64) * 3.0 ** -k)
        mus, pw2 = push(hs, k, q)
        S = 3.0 ** (2 * k)
        xbar = pw2 % (3 ** k)
        fkx = fk[xbar]
        f2k = S * mus[0]
        p1 = S * mus[1]
        err1 = float(np.max(np.abs(p1 - fkx)))
        ratio = f2k / fkx
        iR = int(np.argmin(ratio))
        Rk = float(ratio[iR])
        mins, atR, thin = [], [], []
        units = fk[np.arange(3 ** k) % 3 != 0]
        for j, e in enumerate(epss):
            Wv = S * mus[2 + j] / fkx
            mins.append(float(Wv.min()))
            atR.append(float(Wv[iR]))
            thin.append(float(np.mean(units < e)))
        print(f"{k:2d}  {Rk:.5f}  " + " ".join(f"{v:.5f}" for v in mins) + "   "
              + " ".join(f"{v:.5f}" for v in atR) + "   "
              + " ".join(f"{v:.4f}" for v in thin) + f"   {err1:.1e}", flush=True)
        del mus, pw2, xbar, fkx, f2k, p1, ratio


if __name__ == "__main__":
    main()
