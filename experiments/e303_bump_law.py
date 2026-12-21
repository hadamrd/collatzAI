"""e303: orders 20, item B -- bump law near the exceptional points E1, D2.

g_m = (z mod 3^m) + d 3^m (+ random higher digits), d a random digit != z's digit m, so v3(g_m - z) = m exactly; m = 4..14,
3 random perturbations per m; theta in {0.505, 0.51}; Q_n for n <= K = 17 (e283 Q_batch, batches of 2: GPU memory).
Per g: excess profile x_k = log(lambda_k / Mbar_k), k = 1..K-1.
  detachment n*(m) = first k >= 3 with |lambda_k(g_m) - lambda_k(z)| > 0.1 (lambda_k(z) - Mbar_k), and staying so;
  plateau P(m) = sum_k x_k(g_m) over k <= K-1 (accumulated excess = log of the Q-bump over the model), and
  the 'lead' P(m) itself vs m (bump law: P(m) ~ slope * m ?).
Fits n* = a + c m and P = b + s m (least squares) per (z, theta).  Kill: no detachment, or n* not linear in m.
Usage: python e303_bump_law.py
"""
import numpy as np, random
from importlib.machinery import SourceFileLoader
E = SourceFileLoader('e283', 'e283_g2_layers.py').load_module()
K = 17; MT = 3**(K+1); M19 = 3**19
Z = {'E1': 424491824, 'D2': 2433713}
random.seed(303)
pw, dl = E.tables(K)
def prof(gs, th):
    out = []
    for i in range(0, len(gs), 2):
        out.append(E.lams(E.Q_batch(gs[i:i+2], th, K, pw, dl)))
    return np.concatenate(out)            # [:, k-1] = lambda_k, k = 1..K-1
for th in (0.505, 0.51):
    Mb = E.model(th); Mv = np.array([Mb(k) for k in range(1, K)])
    for name, z in Z.items():
        z %= M19
        gs, meta = [z], [None]
        for m in range(4, 15):
            dz = (z // 3**m) % 3
            for rep in range(3):
                d = random.choice([x for x in range(3) if x != dz])
                hi = random.randrange(0, 3**(19 - m - 1))
                g = (z % 3**m) + d*3**m + hi*3**(m+1)
                assert g % 3**m == z % 3**m and (g - z) % 3**(m+1) != 0
                gs.append(g); meta.append(m)
        L = prof(gs, th); lz = L[0]; ez = lz - Mv
        rows = []
        for i in range(1, len(gs)):
            dev = np.abs(L[i] - lz) > 0.1*np.abs(ez)
            ks = [k for k in range(3, K) if dev[k-1:].all()]
            nstar = ks[0] if ks else None
            P = float(np.log(L[i]/Mv).sum())
            rows.append((meta[i], nstar, P))
        print(f"\n{name} theta={th}: lambda_inf(z) ~ {lz[-1]:.5f} vs Mbar {Mv[-1]:.5f}; P(z) = {np.log(lz/Mv).sum():+.4f}")
        ms = sorted(set(r[0] for r in rows))
        nst, Ps = [], []
        for m in ms:
            rr = [r for r in rows if r[0] == m]
            ns = [r[1] for r in rr if r[1] is not None]
            nmean = np.mean(ns) if ns else float('nan'); pmean = np.mean([r[2] for r in rr])
            print(f"  m={m:2d}: n* = {[r[1] for r in rr]}  mean {nmean:5.2f}   plateau P = {pmean:+.4f}")
            if ns: nst.append((m, nmean))
            Ps.append((m, pmean))
        if len(nst) >= 3:
            a = np.polyfit([x for x, _ in nst], [y for _, y in nst], 1)
            print(f"  fit n* = {a[1]:+.2f} + {a[0]:.3f} m   (residual max {max(abs(y - np.polyval(a, x)) for x, y in nst):.2f})")
        b = np.polyfit([x for x, _ in Ps], [y for _, y in Ps], 1)
        print(f"  fit plateau P = {b[1]:+.4f} + {b[0]:.4f} m ; per-level excess of z at late k: {np.log(lz[-1]/Mv[-1]):.4f}")
