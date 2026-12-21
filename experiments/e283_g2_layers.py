"""e283: the Collatz generator g = 2 against the layer model (director's orders 2026-12-21 (16), items 1, 2, 4).

Q_k(g) for a batch of g by the e267 log-coordinate Fourier recursion (exact up to float64), returning Q only.
lambda_k(g) = delta_{k+1}/delta_k with delta_k = Q_k - Q_{k-1} (product law; LEAN BetLayerProduct gives the resolvent form
of delta_{k+1}, delta_{k+2}).  Model Mbar_k = mp(k) (shell 1, e263/e267).  Q_k needs g mod 3^k, lambda_k needs g mod 3^{k+1}.
Check mode (--check): Q_k against the independent fold e260.level_laws for several g, K <= 7 (must agree to 1e-12),
and the shell-1 exhaustive mean of lambda_k vs Mbar_k (the random-phase model; 0.15 % match expected, e263).
Usage:
  python e283_g2_layers.py check
  python e283_g2_layers.py single THETA K g [g ...]          # Q_k, delta_k, lambda_k, Mbar_k for listed g
  python e283_g2_layers.py sample THETA k NS [seed]          # lambda_k over NS random shell-1 g mod 3^{k+1}
"""
import sys, time, numpy as np
try:
    import cupy as xp
except ImportError:
    xp = np

def tables(K):
    MT = 3**(K+1)
    pw = np.array([1], dtype=np.int64); step = 4
    while len(pw) < 3**K:
        pw = np.concatenate([pw, (pw*step) % MT]); step = (step*step) % MT
    pw = pw[:3**K]
    dl = np.full(MT, -1, dtype=np.int32); dl[pw] = np.arange(3**K, dtype=np.int32)
    return pw, dl

def Q_batch(gs, th, K, pw, dl):
    """gs: g values (python ints, g = 2 mod 3), any size; uses g mod 3^(K+1). Returns Q[B, K+1]."""
    MT = 3**(K+1)
    gs = np.array([g % MT for g in gs], dtype=np.int64)
    m = xp.asarray(dl[(-gs) % MT].astype(np.int64))        # g = -4^m
    B = len(gs); Q = np.zeros((B, K+1)); Q[:, 0] = 1.0
    Khat = xp.ones((B, 1), dtype=complex)
    for k in range(1, K+1):
        N = 3**(k-1); Mk = 3**k
        xi = xp.arange(N, dtype=xp.int64)
        z = xp.exp(2j*np.pi*(((m[:, None] % N)*xi[None, :]) % N)/N)
        den = 1 - th*th*z*z
        nu_p = xp.fft.ifft(Khat*((1-th)*th*z*z/den), axis=1).real
        nu_m = xp.fft.ifft(Khat*((1-th)*z/den), axis=1).real
        del z, den, Khat
        q = Mk*((nu_p**2).sum(1) + (nu_m**2).sum(1))
        Q[:, k] = xp.asnumpy(q) if xp is not np else q
        if k == K: break
        p4 = pw[:N] % Mk
        xs = np.concatenate([p4, (Mk - p4) % Mk])
        idx = xp.asarray((dl[1 + 3*xs] % Mk).astype(np.int64))
        kap = xp.zeros((B, Mk))
        kap[:, idx] = xp.concatenate([nu_p, nu_m], axis=1)
        del nu_p, nu_m
        Khat = xp.fft.fft(kap, axis=1); del kap
    return Q

def model(th):
    A2 = 3*(1-th)/(1+th); r = th*th
    ma = lambda k: A2*(1+r**(3**k))/(1-r**(3**k))
    return lambda k: ma(0) if k == 0 else (3*ma(k)-ma(k-1))/2

def lams(Q):
    d = np.diff(Q, axis=1)              # d[:, k-1] = delta_k
    return d[:, 1:]/d[:, :-1]           # [:, k-1] = lambda_k = delta_{k+1}/delta_k, k = 1..K-1

if __name__ == '__main__':
    mode = sys.argv[1]
    if mode == 'check':
        from importlib.machinery import SourceFileLoader
        import contextlib, io
        with contextlib.redirect_stdout(io.StringIO()):
            e260 = SourceFileLoader('e260', 'e260_poisson_identity.py').load_module()
        K = 7; pw, dl = tables(K); worst = 0.0
        for th in (0.5, 0.6):
            gs = [2, 5, 11, 17, 26, 8, 2 + 3**5]
            Q = Q_batch(gs, th, K, pw, dl)
            for i, g in enumerate(gs):
                L = e260.level_laws(g, th, K)
                Qb = np.array([3**n*np.sum(np.asarray(L[n])**2) for n in range(K+1)])
                worst = max(worst, np.max(np.abs(Q[i]-Qb)/Qb))
        print(f"Q vs e260 fold: max rel err {worst:.2e} (must be < 1e-12)")
        for th in (0.5, 0.6):
            K = 8; pw, dl = tables(K); Mb = model(th)
            gs = [g for g in range(2, 3**(K+1), 3) if g % 9 != 8]
            Q = Q_batch(gs, th, K, pw, dl); L = lams(Q)
            print(f"theta={th}: shell-1 exhaustive mean lambda_k / Mbar_k:",
                  " ".join(f"k{k}:{L[:, k-1].mean()/Mb(k):.4f}" for k in range(1, K)))
    elif mode == 'single':
        th, K = float(sys.argv[2]), int(sys.argv[3]); gs = [int(x) for x in sys.argv[4:]]
        t0 = time.time(); pw, dl = tables(K); Q = Q_batch(gs, th, K, pw, dl); L = lams(Q); Mb = model(th)
        for i, g in enumerate(gs):
            print(f"# g={g} theta={th} K={K} ({time.time()-t0:.0f}s)")
            print(" k        Q_k          delta_k     lambda_k     Mbar_k    ratio   cum log(l/M)")
            cum = 0.0
            for k in range(1, K+1):
                d = Q[i, k] - Q[i, k-1]
                if k <= K-1:
                    l = L[i, k-1]; cum += np.log(l/Mb(k))
                    print(f"{k:2d} {Q[i,k]:14.9f} {d:12.9f} {l:11.8f} {Mb(k):11.8f} {l/Mb(k):8.5f} {cum:+.6f}")
                else:
                    print(f"{k:2d} {Q[i,k]:14.9f} {d:12.9f}")
    elif mode == 'sample':
        th, k, NS = float(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
        seed = int(sys.argv[5]) if len(sys.argv) > 5 else 0
        rng = np.random.default_rng(seed); K = k+1; pw, dl = tables(K)
        M = 3**(k+1); out = []
        bs = max(1, min(NS, int(3e7 // 3**k)))
        while len(out) < NS:
            gs = []
            while len(gs) < bs:
                g = int(rng.integers(0, M//3))*3 + 2
                if g % 9 != 8: gs.append(g)
            out.extend(lams(Q_batch(gs, th, K, pw, dl))[:, k-1].tolist())
        out = np.array(out[:NS])
        np.save(f"data/e283_sample_t{th}_k{k}.npy", out)
        print(f"theta={th} k={k} NS={NS}: mean {out.mean():.8f}  Mbar {model(th)(k):.8f}  "
              f"quantiles 5/50/95 %: {np.quantile(out, [0.05, 0.5, 0.95])}")
