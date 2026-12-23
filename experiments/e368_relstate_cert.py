"""e368: design probe for a pointwise L^2 certificate at a fixed g: the relation-state operator, truncated (R9/R10).

Relation states psi(x) = alpha x + beta (alpha a 3-adic unit), K_m(psi) = 3^m P(Y = psi(Y') mod 3^m), Y, Y' iid ~ mu_g.
Exact recursion (lq_3adic 11.5): with phi_a(x) = g^{-a}(1 + 3x),
    K_m(psi) = sum_{b,b'} 3 p_b p_b' [adm] K_{m-1}(psi'),  alpha' = alpha g^(b-b'),  beta' = (alpha' + g^b beta - 1)/3,
    adm iff alpha' + g^b beta = 1 mod 3.   K_0 = 1,  K_m(id) = Q_m(g).
Truncated upper operator T_J: states = (alpha, beta) mod 3^J; beta' is then known mod 3^(J-1) only, so take the max over
its 3 lifts; letters <= L, tail pairs bounded by 3 (1 - S_L^2) max h.  By positivity and induction from h = 1,
    (T_J^m 1)(class of psi) >= K_m(psi) for every psi in the class;  in particular (T_J^m 1)(id) >= Q_m(g).
Certificate idea: if the iterates T_J^m 1 stay bounded (converge to a sub-invariant h, T_J h <= h), then
sup_m Q_m(g) <= h(id): L^2 density of mu_g at that theta (pointwise, this g).
Check: (T_J^m 1)(id) >= Q_m(g) exact (e283 recursion) for m <= 14 (validity); controls that must diverge: theta = 1/2
(LEAN unbounded at g = 2), and E1 / D2 at theta below their certified theta_c.
Wrong variant (must fail the validity check): --scale 0.97 (pair weights x 0.97).  NOTE: --lift0 (one lift instead of
the max) is NOT a valid control: it still passes validity at m <= 14 (and also grows, ratio 1.0006 at J = 5, theta = 0.6).
Result (2026-12-23): at theta = 0.6, g = 2 the max-h growth ratio is 1.0176, 1.0074, 1.0033, 1.0017 for J = 4..7: > 1 for
every J (no positive sub-invariant h on the truncation); controls theta = 1/2: 1.071 (J = 5), E1 at 0.505: 1.1289.
Usage: python e368_relstate_cert.py G THETA J L ITERS [--lift0] [--scale S]
"""
import sys, time
import numpy as np
try:
    import cupy as xp
except ImportError:
    xp = np


def run(g, th, J, L, iters, lift0=False, verbose=True, scale=1.0):
    M = 3 ** J; M1 = 3 ** (J - 1)
    # g must generate the units mod 3^J (true for g = 2 and for g = 2 mod 3, g^2 != 1 mod 9); alpha = g^e
    phi = 2 * 3 ** (J - 1)
    powg = np.array([pow(g, e, M) for e in range(phi)], dtype=np.int64)
    assert len(set(powg.tolist())) == phi, "g is not a primitive root mod 3^J"
    p = np.array([(1 - th) * th ** (a - 1) for a in range(1, L + 1)])
    S = p.sum(); tail = 3 * (1 - S * S)
    N = phi * M
    e = xp.arange(N, dtype=xp.int64) // M; beta = xp.arange(N, dtype=xp.int64) % M
    pg = xp.asarray(powg)
    pairs = []
    for b in range(1, L + 1):
        gb = int(powg[b % phi])
        gbb = (gb * beta) % M
        for b2 in range(1, L + 1):
            w = 3 * p[b - 1] * p[b2 - 1] * scale
            if w < 1e-18: continue
            e2 = (e + (b - b2)) % phi
            t = (pg[e2] + gbb - 1) % M
            adm = (t % 3 == 0)
            idx = xp.flatnonzero(adm)
            base = e2[idx] * M + (t[idx] // 3)
            pairs.append((w, idx, base))
    h = xp.ones(N); out = []
    id_ = 0
    for m in range(1, iters + 1):
        new = xp.zeros(N)
        for w, idx, base in pairs:
            if lift0:
                v = h[base]
            else:
                v = xp.maximum(xp.maximum(h[base], h[base + M1]), h[base + 2 * M1])
            new[idx] += w * v
        new += tail * float(h.max())
        h = new
        out.append((float(h[id_]), float(h.max())))
        if verbose and (m <= 3 or m % 25 == 0):
            print(f"  m={m}: h(id) = {out[-1][0]:.6f}  max h = {out[-1][1]:.6f}", flush=True)
    return out


def exactQ(g, th, K):
    sys.argv, a = [sys.argv[0]], sys.argv
    import e283_g2_layers as E
    sys.argv = a
    pw, dl = E.tables(K)
    return E.Q_batch([g], th, K, pw, dl)[0]


if __name__ == "__main__":
    g, th, J, L, iters = int(sys.argv[1]), float(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5])
    lift0 = '--lift0' in sys.argv
    scale = float(sys.argv[sys.argv.index('--scale') + 1]) if '--scale' in sys.argv else 1.0
    t0 = time.time()
    out = run(g, th, J, L, iters, lift0, scale=scale)
    A2 = 3 * (1 - th) / (1 + th)
    K = min(14, iters)
    Q = exactQ(g, th, K)
    viol = [(m, out[m - 1][0], Q[m]) for m in range(1, K + 1) if out[m - 1][0] < Q[m] * (1 - 1e-12)]
    print(f"g={g} theta={th} J={J} L={L}{' LIFT0' if lift0 else ''}{f' SCALE {scale} (wrong variant)' if scale != 1 else ''}: A2={A2:.6f}, "
          f"validity h_m(id) >= Q_m for m <= {K}: {'OK' if not viol else 'VIOLATED ' + str(viol[:3])}")
    print(f"  Q_{K} exact = {Q[K]:.6f};  h(id) at m = {K}: {out[K - 1][0]:.6f}")
    r = [out[m][1] / out[m - 1][1] for m in range(len(out) - 5, len(out))]
    print(f"  final h(id) = {out[-1][0]:.6f}, max h = {out[-1][1]:.6f}, max-h growth ratios (last 5): "
          + " ".join(f"{x:.6f}" for x in r) + f"   [{time.time() - t0:.0f}s]")
