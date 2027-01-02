"""e541: the critical line theta = 1/2 (course Chapter I, open problem 7): is Q_n(g) linear in n, with which slope?

Objects.  Q_n(g) = 3^n sum_x P(Y_g = x mod 3^n)^2, Y_g = sum_i 3^i g^{-S_{i+1}}, letters P(a) = (1-th) th^(a-1),
g = 2 mod 3; delta_n = Q_n - Q_{n-1}; shell s = v3(g+1).  A2 = 3(1-th)/(1+th) = 1 at th = 1/2.

Claims checked.
 (M) Random-phase model (l2_geometry s.3, s.8.4): delta_{k+1} = Mbar^(s)_k delta_k, Mbar^(s)_k = W(1) for k < s and
     Mbar_{k-s+1} for k >= s, Mbar_j = (3 m_j - m_{j-1})/2, m_j = A2 (1+r^(3^j))/(1-r^(3^j)), r = th^2, delta_1 = W(1)-1,
     W(1) = 3(1+th^2)/(1+th)^2.  PROVED (paper, algebra, checked here in exact rationals):
        Mbar_j = A2 (1 - y^2)/(1 + y + y^2),  y = r^(3^(j-1));
        prod_{j=1}^{n-1} Mbar_j = A2^(n-1) (1 - r) prod_{j=1}^{n-1} (1 - r^(2 3^(j-1))) / (1 - r^(3^(n-1)))   (telescoping).
     At th = 1/2 the shell-1 model slope is  c_1 = lim delta_n = (1/2) prod_{j>=0} (1 - 16^(-3^j)) = 0.46863...,
     the shell-s slope is c_s = (5/3)^(s-1) c_1, and the Haar mean over g = 2 mod 3 has model slope (3/2) c_1.
     Lag form (PROVED, paper): delta_n = U_n - (1-A2) Q_(n-1), U_n = A2 sum_(c!=0) r^|c| E R(c), with
     E R(c) = 1 + sum_(k<=v3(c)) delta_k - delta_(v3(c)+1)/2 (Ramanujan sums); checked exactly (model_lags).
 (C) Conditional a.e. linear growth and the mean identity E_s d_n = model + sum_k c_k prod Mbar: paper only
     (paper/drafts_critical_line.md s.3-4); 'analyze' prints c_k, the Cauchy-Schwarz bound and top-residue shares.
 (E) Exact data (float64 log-coordinate Fourier recursion, as e267/e283, rfft + root tables): exhaustive over all
     g = 2 mod 3 mod 3^K, per-shell means E_s Q_k and the distribution of delta_k(g) across g (exact per residue:
     delta_k depends on g mod 3^k only); random samples of g at depth K = 15-16.
Checks / controls (mode 'check').
   - the closed forms of (M) against the defining recursion, exactly (Fractions), th in {1/2, 3/5, 1/3};
   - exact rational Q_n(g) for every g mod 3^n, n <= 5 (Fraction fold of the letter law, periods T = 2 3^(n-1)),
     against the float recursion (must agree to 1e-12) and, per shell, the model: it must be EXACT for n <= s+2
     (l2_geometry s.8.3: c_k = 0 for k <= s+1) and may differ afterwards;
   - WRONG variant 1: model with Mbar_j replaced by m_j (all 3^j-th roots, not primitive) must fail the exact check;
   - WRONG variant 2: the float recursion with the conjugate multiplier must fail against the exact Q;
   - control g = -1 (g = 3^K - 1): delta_n = (2/3)(5/3)^(n-1) exactly (barrier);
   - control th = 0.6: shell means of delta_n decay geometrically (ratio -> A2 = 0.75).
Usage (system python; heavy runs via run_capped.sh):
   python e541_critical_line.py check
   python e541_critical_line.py model [theta]
   python e541_critical_line.py exhaust THETA K [--out file.npz]
   python e541_critical_line.py sample THETA K NS SEED [shell] [--out file.npz]
   python e541_critical_line.py analyze file.npz                # c_k, Cauchy-Schwarz bound, top shares
   python e541_critical_line.py single THETA K g [g ...]      # g may be 'E1', 'D2', 'm1' (= -1)
"""
import sys, time
import numpy as np
import warnings; warnings.filterwarnings("ignore", category=RuntimeWarning)
from fractions import Fraction as F


# ------------------------------------------------------------------ model (exact) ---------------------------------
def model_exact(th, s, n):
    """Model delta_1..delta_n for shell s, exact Fractions, by the defining recursion (3 m_j - m_{j-1})/2."""
    th = F(th); r = th*th; A2 = 3*(1-th)/(1+th); W1 = 3*(1+r)/(1+th)**2
    m = lambda j: A2*(1+r**(3**j))/(1-r**(3**j))
    Mb = lambda j: (3*m(j) - m(j-1))/2
    d = [None, W1 - 1]
    for k in range(1, n):
        d.append(d[-1]*(W1 if k < s else Mb(k-s+1)))
    return d


def model_closed(th, s, n):
    """Same, from the closed form (M)."""
    th = F(th); r = th*th; A2 = 3*(1-th)/(1+th); W1 = 3*(1+r)/(1+th)**2
    d = [None]
    for k in range(1, n+1):
        if k <= s:
            d.append((W1-1)*W1**(k-1)); continue
        J = k - s                                   # number of Mbar factors, j = 1..J
        P = A2**J*(1-r)/(1 - r**(3**J))
        for j in range(1, J+1):
            P *= 1 - r**(2*3**(j-1))
        d.append((W1-1)*W1**(s-1)*P)
    return d


def model_wrong(th, s, n):
    th = F(th); r = th*th; A2 = 3*(1-th)/(1+th); W1 = 3*(1+r)/(1+th)**2
    m = lambda j: A2*(1+r**(3**j))/(1-r**(3**j))
    d = [None, W1 - 1]
    for k in range(1, n):
        d.append(d[-1]*(W1 if k < s else m(k-s+1)))
    return d


def model_float(th, s, n):
    r = th*th; A2 = 3*(1-th)/(1+th); W1 = 3*(1+r)/(1+th)**2
    def Mb(j):
        y = r**(3**(j-1)) if 3**(j-1) < 2000 else 0.0
        return A2*(1-y*y)/(1+y+y*y)
    d = [np.nan, W1-1]
    for k in range(1, n):
        d.append(d[-1]*(W1 if k < s else Mb(k-s+1)))
    return np.array(d)


def c1_half(dps=40):
    import mpmath as mp
    mp.mp.dps = dps
    P = mp.mpf(1)
    for j in range(8):
        P *= 1 - mp.mpf(16)**(-(3**j))
    return P/2


# ------------------------------------------------------------------ exact Q (Fractions) ----------------------------
def exact_Q(g, th, nmax):
    th = F(th); Q = [F(1)]; L = {0: F(1)}
    for n in range(1, nmax+1):
        M = 3**n; T = 2*3**(n-1); ginv = pow(g, -1, M)
        w = [(1-th)*th**(c-1)/(1-th**T) for c in range(1, T+1)]
        new = {}
        gp = ginv
        for c in range(T):
            for y, p in L.items():
                x = gp*(1+3*y) % M
                new[x] = new.get(x, 0) + w[c]*p
            gp = gp*ginv % M
        L = new
        Q.append(M*sum(v*v for v in L.values()))
    return Q


# ------------------------------------------------------------------ float recursion ----------------------------
def v3(x):
    if x == 0: return 99
    v = 0
    while x % 3 == 0: x //= 3; v += 1
    return v


def tables(K):
    """dl: log_4 on 1 + 3Z mod 3^K (values mod 3^(K-1)); idx[k]: log_4(1 + 3(+-4^j)) mod 3^k, j < 3^(k-1)."""
    MT = 3**K
    pw = np.array([1], dtype=np.int64); step = 4
    while len(pw) < 3**(K-1):
        pw = np.concatenate([pw, (pw*step) % MT]); step = (step*step) % MT
    pw = pw[:3**(K-1)]
    dl = np.full(MT, -1, dtype=np.int32); dl[pw] = np.arange(3**(K-1), dtype=np.int32)
    idx = {}
    for k in range(1, K):
        N = 3**(k-1); Mk = 3**k
        p4 = pw[:N] % Mk
        xs = np.concatenate([p4, (Mk - p4) % Mk])
        idx[k] = (dl[1 + 3*xs].astype(np.int64) % Mk)
        assert len(np.unique(idx[k])) == 2*N
    return dl, idx


def m_of(gs, K, dl):
    """g = -4^m: m mod 3^(K-1)."""
    MT = 3**K
    return dl[(-np.asarray(gs, dtype=np.int64)) % MT].astype(np.int64)


def Q_batch(ms, th, K, idx, wrong=False):
    """ms: int64 array of m (g = -4^m).  Returns Q[B, K+1] (float64; exact up to rounding)."""
    B = len(ms); Q = np.zeros((B, K+1)); Q[:, 0] = 1.0
    Khat = np.ones((B, 1), dtype=complex)
    for k in range(1, K+1):
        N = 3**(k-1); H = N//2 + 1
        root = np.exp(2j*np.pi*np.arange(N)/N)
        e = ((ms[:, None] % N)*np.arange(H)[None, :]) % N
        z = root[e]; del e
        if wrong: z = np.conj(z)
        z2 = z*z; den = 1 - th*th*z2
        nu_p = np.fft.irfft(Khat*((1-th)*th*z2/den), n=N, axis=1)   # even letters: sign +
        nu_m = np.fft.irfft(Khat*((1-th)*z/den), n=N, axis=1)       # odd letters: sign -
        del z, z2, den, Khat
        Q[:, k] = 3**k*((nu_p**2).sum(1) + (nu_m**2).sum(1))
        if k == K: break
        kap = np.zeros((B, 3**k))
        kap[:, idx[k]] = np.concatenate([nu_p, nu_m], axis=1)
        del nu_p, nu_m
        Khat = np.fft.rfft(kap, axis=1); del kap
    return Q


def hensel_root(coef, r0, K):
    """root of sum coef[i] x^i in Z_3 mod 3^K, lifting r0 (simple root mod 3)."""
    f = lambda x, M: sum(c*pow(x, i, M) for i, c in enumerate(coef)) % M
    fp = lambda x, M: sum(i*c*pow(x, i-1, M) for i, c in enumerate(coef) if i) % M
    x = r0
    for e in range(2, K+1):
        M = 3**e
        x = (x - f(x, M)*pow(fp(x, M), -1, M)) % M
    assert f(x, 3**K) == 0
    return x


def parse_g(tok, K):
    if tok == 'E1': return hensel_root([3, 1, 1], 2, K)        # x^2 + x + 3, root = 2 mod 3 (g-side, course II top)
    if tok == 'D2': return hensel_root([3, 0, 1, 1], 2, K)     # x^3 + x^2 + 3
    if tok == 'm1': return 3**K - 1
    return int(tok) % 3**K


# ------------------------------------------------------------------ modes -------------------------------------------
def q(a, ps):
    return " ".join(f"{v:.4f}" for v in np.quantile(a, ps))


def model_lags(th, n):
    """Shell-1 model delta_n rebuilt from the lag expansion of W (exact Fractions):
    delta_n = U_n - (1-A2) Q_(n-1),  U_n = A2 * sum_{c != 0} r^|c| E_l R_{n-1}(c l),  R = lag autocorrelation of kappa_{n-1} (mass 1 at xi = 0,
    delta_k on the primitive order-3^k frequencies); the mean of e(c u/3^k) over primitive u is 1 (k <= v3(c)),
    -1/2 (k = v3(c)+1), 0 (k > v3(c)+1) (Ramanujan sums).  Returns (delta_n, list of per-lag-class terms)."""
    th = F(th); r = th*th; A2 = 3*(1-th)/(1+th)
    d = model_exact(th, 1, n)
    f = lambda m: r**m/(1-r**m)
    terms = []
    for v in range(0, n-1):
        w = 2*(f(3**v) - f(3**(v+1)))
        terms.append(A2*w*(1 + sum(d[1:v+1]) - d[v+1]/2))
    terms.append(A2*2*f(3**(n-1))*(1 + sum(d[1:n])))       # lags with 3^(n-1) | c: R = Q_(n-1)
    U = sum(terms)                                          # untied mass U_n (Prop 3.2)
    return U + (A2-1)*(1 + sum(d[1:n])), terms, d[n]         # delta_n = U_n - (1 - A2) Q_(n-1)


def check():
    ok = True
    # (1) closed forms exact
    for th in (F(1, 2), F(3, 5), F(1, 3)):
        for s in (1, 2, 3):
            a, b = model_exact(th, s, 7), model_closed(th, s, 7)
            same = all(a[k] == b[k] for k in range(1, 8)); ok &= same
            print(f"[model] th={th} s={s}: recursion == closed form (exact, n<=7): {same}")
    # (1b) lag expansion of the model (Ramanujan sums) reproduces the recursion exactly
    for th in (F(1, 2), F(3, 5)):
        same = all(model_lags(th, n)[0] == model_lags(th, n)[2] for n in range(2, 7)); ok &= same
        print(f"[model] th={th}: lag/Ramanujan expansion == recursion (exact, n = 2..6): {same}")
    # (2) exact Q for all g mod 3^n vs float recursion, and per-shell means vs the model
    th = F(1, 2); nmax = 5
    dl, idx = tables(nmax)
    gs = [g for g in range(2, 3**nmax, 3)]
    Qx = {g: exact_Q(g, th, nmax) for g in gs}
    Qf = Q_batch(m_of(gs, nmax, dl), 0.5, nmax, idx)
    Qw = Q_batch(m_of(gs, nmax, dl), 0.5, nmax, idx, wrong=True)
    err = max(abs(float(Qx[g][k]) - Qf[i, k]) for i, g in enumerate(gs) for k in range(nmax+1))
    errw = max(abs(float(Qx[g][k]) - Qw[i, k]) for i, g in enumerate(gs) for k in range(nmax+1))
    print(f"[float vs exact] all {len(gs)} g mod 3^{nmax}, th=1/2: max|dQ| = {err:.2e} (need < 1e-12);"
          f"  WRONG conj multiplier: {errw:.2e} (must be large)")
    ok &= err < 1e-12 and errw > 1e-3
    print(f"[exact] Q_2 = {sorted(set(Qx[g][2] for g in gs))}, Q_3 values (shell 1) = "
          f"{sorted(set(Qx[g][3] for g in gs if v3(g+1) == 1))}")
    for s in (1, 2, 3):
        for n in range(1, nmax+1):
            # Q_n depends on g mod 3^n only, so the shell mean over g mod 3^nmax is the Haar shell mean
            sel = [g for g in gs if min(v3(g+1), nmax) == s] if s < nmax else []
            if not sel: continue
            ES = sum(Qx[g][n] for g in sel)/len(sel)
            dm = model_exact(th, s, n); dw = model_wrong(th, s, n)
            EM = 1 + sum(dm[1:n+1]); EW = 1 + sum(dw[1:n+1])
            tag = "EXACT" if ES == EM else f"gap {float(ES-EM):+.3e}"
            need = n <= s+2
            if need: ok &= (ES == EM)
            wrongfail = "fails" if EW != ES else ("agrees (no Mbar factor used yet)" if n <= s else "AGREES(!)")
            print(f"[shell {s}] n={n}: E_s Q_n = {float(ES):.10f}  model {float(EM):.10f}  {tag}"
                  f"{'  (must be exact)' if need else ''}   wrong variant {wrongfail}")
            if n >= s+1: ok &= (EW != ES)   # the wrong variant only differs once an Mbar factor is used
    # (3) g = -1 control at depth 12 and E1 exceptional control
    K = 12; dl, idx = tables(K)
    gs = [3**K - 1, parse_g('E1', K), 2]
    Q = Q_batch(m_of(gs, K, dl), 0.5, K, idx); d = np.diff(Q, axis=1)
    pred = (2/3)*(5/3)**np.arange(K)
    e = np.max(np.abs(d[0]/pred - 1)); ok &= e < 1e-12
    print(f"[g=-1] delta_n/((2/3)(5/3)^(n-1)) - 1: max {e:.1e} (n <= {K})")
    print(f"[E1]  delta ratios n=8..12: {' '.join(f'{x:.4f}' for x in d[1][7:]/d[1][6:-1])}  (exponential, ~1.128)")
    print(f"[g=2] delta_n n=8..12: {' '.join(f'{x:.6f}' for x in d[2][7:])}")
    print("CHECK", "PASSED" if ok else "FAILED")


def model_mode(th):
    print(f"th = {th}")
    if th == 0.5:
        c1 = c1_half()
        print(f"c_1 = (1/2) prod_(j>=0) (1 - 16^(-3^j)) = {c1}")
        print(f"      first factors: (1/2)(15/16)(4095/4096)... ; (3/2) c_1 = {1.5*c1}")
        tot, terms, dn = model_lags(F(1, 2), 7)
        r = 0.25
        print("lag classes v = v3(c) of the untied first-letter gap a1' - a1 = 2c (n = 7, exact then rounded):")
        print(f"  Haar baseline sum_(c!=0) A2 r^|c| = W(1) - A2 = {float(F(5,3)-1):.9f}")
        for v, t in enumerate(terms[:4]):
            print(f"  v = {v}: contribution {float(t):.9f}")
        print(f"  total {float(tot):.12f} = model delta_7 {float(dn):.12f}")
        for s in range(1, 6):
            print(f"  shell {s}: c_s = (5/3)^{s-1} c_1 = {float(c1)*(5/3)**(s-1):.10f}")
    for s in (1, 2, 3):
        d = model_float(th, s, 20)
        print(f"  shell {s} model delta_n, n=1..12:", " ".join(f"{x:.6f}" for x in d[1:13]))


def shell_of(gs, K):
    return np.array([min(v3(int(g)+1), K) for g in gs])


def exhaust(th, K, out=None):
    t0 = time.time(); dl, idx = tables(K)
    gs = np.arange(2, 3**K, 3, dtype=np.int64)
    ms = m_of(gs, K, dl)
    Bsz = max(1, int(6e6 // 3**(K-1)))
    Q = np.zeros((len(gs), K+1))
    for b0 in range(0, len(gs), Bsz):
        Q[b0:b0+Bsz] = Q_batch(ms[b0:b0+Bsz], th, K, idx)
        if (b0 // Bsz) % 200 == 0:
            print(f"  {b0}/{len(gs)}  {time.time()-t0:.0f}s", flush=True)
    sh = shell_of(gs, K)
    d = np.diff(Q, axis=1)          # d[:, k-1] = delta_k
    print(f"theta={th} K={K} #g={len(gs)} (all g = 2 mod 3 mod 3^{K})  wall={time.time()-t0:.0f}s")
    W1 = 3*(1+th*th)/(1+th)**2
    # global Haar mean and the model's global mean (shell weights (2/3)3^-(s-1); the class s >= K tracks -1 to level K)
    print(" k  E Q_k (all)   E delta_k   model E delta_k   gap")
    for k in range(1, K+1):
        md = 0.0
        for s in range(1, K+1):
            w = (2/3)*3.0**(-(s-1)) if s < K else 3.0**(-(K-1))
            md += w*model_float(th, s, k)[k]
        print(f"{k:2d}  {Q[:, k].mean():.6f}    {d[:, k-1].mean():.6f}    {md:.6f}        {d[:, k-1].mean()-md:+.2e}")
    for s in range(1, min(K-1, 5)+1):
        sel = sh == s; ds = d[sel]; md = model_float(th, s, K)
        print(f"--- shell {s}: {sel.sum()} residues (Haar-exact shell means for every k <= {K})")
        print(" k  E_s Q_k      E_s delta_k  model      gap       ratio E d_k/E d_(k-1)  c_(k-1)/E d_(k-1)   sd(delta_k)  min      max      quantiles 1/10/50/90/99 %")
        for k in range(1, K+1):
            E = ds[:, k-1].mean(); rat = E/ds[:, k-2].mean() if k >= 2 else np.nan
            ck = (E - (md[k]/md[k-1])*ds[:, k-2].mean())/ds[:, k-2].mean() if k >= 2 else np.nan
            print(f"{k:2d}  {Q[sel, k].mean():.6f}  {E:.6f}    {md[k]:.6f}  {E-md[k]:+.2e}  {rat:.6f}               {ck:+.3e}          "
                  f"{ds[:, k-1].std():.4f}      {ds[:, k-1].min():.4f}   {ds[:, k-1].max():.4f}   {q(ds[:, k-1], [.01, .1, .5, .9, .99])}")
        # does delta_k(g) settle per g?  Cauchy differences and persistence of the rank
        for k in range(max(3, K-4), K+1):
            dd = np.abs(ds[:, k-1] - ds[:, k-2])
            cr = np.corrcoef(ds[:, k-1], ds[:, k-5])[0, 1] if k >= 6 else np.nan
            print(f"    k={k}: E|delta_k - delta_(k-1)| = {dd.mean():.3e}, median {np.median(dd):.3e}, 99% {np.quantile(dd, .99):.3e};"
                  f"  corr(delta_k, delta_(k-4)) = {cr:+.4f}")
    if out:
        np.savez_compressed(out, theta=th, K=K, gs=gs, Q=Q)
        print("saved", out)


def analyze(path):
    """Post-processing of an exhaust npz: per shell, the mean-recursion defect c_k = E d_(k+1) - Mbar E d_k, the
    Cauchy-Schwarz bound ||delta_k||_2 ||lambda_k - Mbar_k||_2 >= |c_k|, and the share of E delta_k carried by the top
    1 % / 0.1 % residues (uniform-integrability diagnostic: escaping mass would show as rising shares)."""
    D = np.load(path); th = float(D['theta']); K = int(D['K']); gs = D['gs']; Q = D['Q']
    d = np.diff(Q, axis=1); sh = shell_of(gs, K)
    for s in range(1, 4):
        sel = sh == s; x = d[sel]; md = model_float(th, s, K)
        print(f"--- theta={th} shell {s} ({sel.sum()} residues mod 3^{K})")
        print(" k  E d_k      c_k=E d_(k+1)-Mb E d_k   |c_k|/E d_k   CS bound ||d_k||2 ||lam_k-Mb||2   share top1%  top0.1%   E d_k^2")
        for k in range(1, K+1):
            xs = np.sort(x[:, k-1])[::-1]; n1 = max(1, len(xs)//100); n01 = max(1, len(xs)//1000)
            sh1 = xs[:n1].sum()/xs.sum(); sh01 = xs[:n01].sum()/xs.sum()
            if k < K:
                Mb = md[k+1]/md[k]
                ck = x[:, k].mean() - Mb*x[:, k-1].mean()
                lam = x[:, k]/x[:, k-1]
                cs = np.sqrt((x[:, k-1]**2).mean())*np.sqrt(((lam-Mb)**2).mean())
                print(f"{k:2d}  {x[:, k-1].mean():.6f}  {ck:+.3e}                  {abs(ck)/x[:, k-1].mean():.2e}      {cs:.3e}                       {sh1:.4f}      {sh01:.4f}    {(x[:, k-1]**2).mean():.5f}")
            else:
                print(f"{k:2d}  {x[:, k-1].mean():.6f}                                                                          {sh1:.4f}      {sh01:.4f}    {(x[:, k-1]**2).mean():.5f}")


def sample(th, K, NS, seed, shell=None, out=None):
    rng = np.random.default_rng(seed); t0 = time.time(); dl, idx = tables(K)
    gs = []
    while len(gs) < NS:
        g = int(rng.integers(0, 3**(K-1)))*3 + 2
        s = min(v3(g+1), K)
        if shell is None or s == shell: gs.append(g)
    gs = np.array(gs, dtype=np.int64); ms = m_of(gs, K, dl)
    Bsz = max(1, int(2e6 // 3**(K-1)))
    Q = np.zeros((NS, K+1))
    for b0 in range(0, NS, Bsz):
        Q[b0:b0+Bsz] = Q_batch(ms[b0:b0+Bsz], th, K, idx)
        print(f"  {min(b0+Bsz, NS)}/{NS}  {time.time()-t0:.0f}s", flush=True)
    d = np.diff(Q, axis=1); sh = shell_of(gs, K)
    print(f"theta={th} K={K} NS={NS} seed={seed} shell={'any' if shell is None else shell}  wall={time.time()-t0:.0f}s")
    for s in sorted(set(sh.tolist())):
        sel = sh == s
        if sel.sum() < 5: continue
        md = model_float(th, s, K)
        print(f"--- shell {s}: {sel.sum()} samples;  model slope {md[K]:.6f}")
        print(" k   mean delta_k  s.e.      sd        min      max      quantiles 5/25/50/75/95 %")
        for k in range(2, K+1):
            x = d[sel, k-1]
            print(f"{k:2d}  {x.mean():.6f}    {x.std()/np.sqrt(len(x)):.1e}  {x.std():.5f}   {x.min():.4f}   {x.max():.4f}   {q(x, [.05, .25, .5, .75, .95])}")
        x = d[sel]
        for k in (K-6, K-4, K-2, K-1):
            dd = np.abs(x[:, K-1] - x[:, k-1])
            print(f"    |delta_{K} - delta_{k}|: mean {dd.mean():.2e}  max {dd.max():.2e};  corr(delta_{K}, delta_{k}) = {np.corrcoef(x[:, K-1], x[:, k-1])[0, 1]:+.5f}")
        lam = x[:, 1:]/x[:, :-1]
        print("    E|lambda_k - 1| (k = 2..K-1):", " ".join(f"{np.abs(lam[:, k-1]-1).mean():.2e}" for k in range(2, K)))
    if out:
        np.savez_compressed(out, theta=th, K=K, gs=gs, Q=Q)
        print("saved", out)


def single(th, K, toks):
    dl, idx = tables(K)
    gs = [parse_g(t, K) for t in toks]
    Q = Q_batch(m_of(gs, K, dl), th, K, idx); d = np.diff(Q, axis=1)
    for t, g, row, dr in zip(toks, gs, Q, d):
        print(f"# {t}: g = {g} mod 3^{K}, shell {min(v3(g+1), K)}, th={th}")
        print("   " + " ".join(f"d{k}={dr[k-1]:.6f}" for k in range(1, K+1)))
        print("   ratios " + " ".join(f"{dr[k]/dr[k-1]:.5f}" for k in range(1, K)))


if __name__ == '__main__':
    a = [x for x in sys.argv[1:] if not x.startswith('--')]
    out = sys.argv[sys.argv.index('--out')+1] if '--out' in sys.argv else None
    if out in a: a.remove(out)
    mode = a[0]
    if mode == 'check': check()
    elif mode == 'model': model_mode(float(a[1]) if len(a) > 1 else 0.5)
    elif mode == 'exhaust': exhaust(float(a[1]), int(a[2]), out)
    elif mode == 'sample':
        sample(float(a[1]), int(a[2]), int(a[3]), int(a[4]), int(a[5]) if len(a) > 5 else None, out)
    elif mode == 'analyze': analyze(a[1])
    elif mode == 'single': single(float(a[1]), int(a[2]), a[3:])
