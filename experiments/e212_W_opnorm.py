"""e212 (route W): worst-case m-step growth of the level energies E_k = |W^_k|^2 under the exact linear
level-raising operator T_k (multiplicative Fourier picture).

W-space at level k: functions h on Z/3^k, s = log_4 W, W mod 3^(k+1); Euclidean coords x = sqrt(3^k) h,
so |x|^2 = sum over characters of |h^|^2.  "level exactly k" = zero averages on cosets s + 3^(k-1)Z.
  T_k x = sqrt(3) * Push( Smooth( Even(x) ) ) :
    Even   : x on Z/3^k  -> x~ on Z/(2*3^k), x~[2s] = x[s]          (log_2 W = 2 log_4 W)
    Smooth : f[i] = sum_r P(a = r mod 2*3^k) x~[i+r]                 (Y = 2^{-a} W)
    Push   : f on units mod 3^(k+1) (y = 2^i) -> W' = 1+3y mod 3^(k+2), s' = log_4 W' in Z/3^(k+1)
Exact facts checked here: |T_k x|^2 = <x, G_k x> with G_k = Fourier multiplier g(t) = A2*Poisson_{theta^2}(t),
T_k maps level k to level k+1, and T_k(level-k part of the true law of W) = level-(k+1) part.
Lambda_{k,m} := sup_x |T_{k+m} ... T_k x|^2 / |T_k x|^2  (= sup E_{k+m+1}/E_{k+1} over all level-k states)
             = top singular value^2 of T_{k+m}...T_k G_k^{-1/2}.
usage: python e212_W_opnorm.py theta kmax mmax [nocheck kmin]
"""
import sys
import numpy as np
from scipy.sparse.linalg import LinearOperator, eigsh

_cache = {}
KMAXTOT = 12


def tables(k, theta):
    key = (k, theta)
    if key in _cache:
        return _cache[key]
    M = 2 * 3 ** k
    mod1 = 3 ** (k + 1); mod2 = 3 ** (k + 2)
    pow2 = np.empty(M, dtype=np.int64); x = 1
    for i in range(M):
        pow2[i] = x; x = (x * 2) % mod1
    L2 = 3 ** (k + 1)
    pow4 = np.empty(L2, dtype=np.int64); x = 1
    for s in range(L2):
        pow4[s] = x; x = (x * 4) % mod2
    dl4 = np.full(mod2, -1, dtype=np.int64); dl4[pow4] = np.arange(L2)
    sp = dl4[1 + 3 * pow2]
    assert (sp >= 0).all() and len(np.unique(sp)) == M
    r = np.arange(M)
    c = (1 - theta) * theta ** (np.where(r == 0, M, r) - 1) / (1 - theta ** M)
    cf = np.fft.fft(c)
    _cache[key] = (M, sp, cf)
    return _cache[key]


def gsym(k, theta):
    A2 = 3 * (1 - theta) / (1 + theta)
    t = np.arange(3 ** k) / 3 ** k
    return A2 * (1 - theta ** 4) / (1 - 2 * theta ** 2 * np.cos(2 * np.pi * t) + theta ** 4)


def proj(x, k):
    if k == 0:
        return x * 0
    y = x.reshape(3, 3 ** (k - 1))
    return (y - y.mean(axis=0, keepdims=True)).reshape(-1)


def T(x, k, theta):
    M, sp, cf = tables(k, theta)
    xt = np.zeros(M); xt[0::2] = x
    f = np.real(np.fft.ifft(np.conj(cf) * np.fft.fft(xt)))      # f[i] = sum_r c[r] xt[i+r]
    out = np.zeros(3 ** (k + 1)); out[sp] = f
    return np.sqrt(3) * out


def Tadj(y, k, theta):
    M, sp, cf = tables(k, theta)
    f = y[sp]
    xt = np.real(np.fft.ifft(cf * np.fft.fft(f)))               # adjoint: sum_r c[r] f[j-r]
    return np.sqrt(3) * xt[0::2]


def Gpow(x, k, theta, p):
    g = gsym(k, theta)
    return np.real(np.fft.ifft(g ** p * np.fft.fft(x)))


def Lambda(k, m, theta, tol=1e-9):
    n = 3 ** k

    def mv(u):
        u = np.asarray(u).reshape(-1)
        x = proj(Gpow(proj(u, k), k, theta, -0.5), k)
        for j in range(k, k + m + 1):
            x = proj(T(x, j, theta), j + 1)
        y = x
        for j in range(k + m, k - 1, -1):
            y = proj(Tadj(proj(y, j + 1), j, theta), j)
        return proj(Gpow(y, k, theta, -0.5), k)

    op = LinearOperator((n, n), matvec=mv, dtype=float)
    vals, vecs = eigsh(op, k=1, which='LA', tol=tol, maxiter=5000)
    return float(vals[0]), vecs[:, 0]


def checks(theta, K=6):
    import importlib.util, os
    spec = importlib.util.spec_from_file_location("law", os.path.join(os.path.dirname(__file__), "e212_W_law.py"))
    law = importlib.util.module_from_spec(spec); spec.loader.exec_module(law)
    o = law.run(theta, K + 2, verbose=False)
    # rebuild the true law of s = log_4 W at top level and its level components
    # recompute rho at level K+2 directly
    N = K + 2
    lam = None
    rng = np.random.default_rng(1)
    for k in range(1, K + 1):
        x = proj(rng.standard_normal(3 ** k), k)
        Tx = T(x, k, theta)
        lhs = float(Tx @ Tx); rhs = float(x @ Gpow(x, k, theta, 1.0))
        lev = float(np.linalg.norm(proj(Tx, k + 1)) / np.linalg.norm(Tx))
        y = rng.standard_normal(3 ** (k + 1))
        adj = abs(float(Tx @ y) - float(x @ Tadj(y, k, theta))) / (abs(float(Tx @ y)) + 1e-300)
        print(f"  k={k}: |Tx|^2={lhs:.10f}  <x,Gx>={rhs:.10f}  level-(k+1) share={lev:.12f}  adjoint err={adj:.1e}")
    return o


def true_chain(theta, K):
    """E_k obtained by iterating T on the level-1 part of the true W law; compare to Q_k - Q_{k-1}."""
    import importlib.util, os
    spec = importlib.util.spec_from_file_location("law", os.path.join(os.path.dirname(__file__), "e212_W_law.py"))
    law = importlib.util.module_from_spec(spec); spec.loader.exec_module(law)
    o = law.run(theta, K + 1, verbose=False)
    Q = o["Q"]
    # level-1 part of the law of W mod 9: s mod 3, P(s=1)=pe (W=4), P(s=2)=po (W=7)
    pe = theta / (1 + theta); po = 1 / (1 + theta)
    h = np.array([0.0, pe, po]); x = np.sqrt(3) * proj(h, 1)
    print("  k   E_k (T-iterate)    Q_k - Q_{k-1}")
    for k in range(1, K + 1):
        print(f"  {k:2d}  {float(x @ x):.10e}   {Q[k] - Q[k-1]:.10e}")
        x = proj(T(x, k, theta), k + 1)


def main():
    theta = float(sys.argv[1]); kmax = int(sys.argv[2]); mmax = int(sys.argv[3])
    A2 = 3 * (1 - theta) / (1 + theta)
    print(f"theta={theta}  A2={A2:.6f}")
    if len(sys.argv) <= 4 or sys.argv[4] != 'nocheck':
        checks(theta, K=5)
        true_chain(theta, 7)
    kmin = int(sys.argv[5]) if len(sys.argv) > 5 else 1
    print("\nLambda_{k,m} = sup E_{k+m+1}/E_{k+1}   (and per-step root Lambda^(1/m))")
    for k in range(kmin, kmax + 1):
        row = []
        for m in range(1, mmax + 1):
            if k + m + 1 > KMAXTOT:
                break
            lam, _ = Lambda(k, m, theta)
            row.append(f"m={m}: {lam:.6f} ({lam ** (1 / m):.4f})")
        print(f" k={k}: " + "   ".join(row), flush=True)


if __name__ == "__main__":
    main()
