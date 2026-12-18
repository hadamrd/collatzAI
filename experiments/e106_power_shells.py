"""e106 (queue item 22): shell-energy decay of powers of the density.
d = 3^N mu_N (finest-scale density proxy).  For g in {d, d^2, d^3}: e_k(g) = int (E_k g)^2 - int (E_{k-1} g)^2
(E_k = average over level-k cells).  Prints ratios e_k/e_{k-1}; compare with the observed L^q increment rates
(theta = 0.6: q=2 -> 0.747, q=3 -> 0.781, q=4 -> 0.835).  usage: e106_power_shells.py law.bin N kmax"""
import sys, numpy as np
path, N, kmax = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
mu = np.fromfile(path, dtype=np.float32).astype(np.float64); mu /= mu.sum()
d = mu * 3**N
for p in (1, 2, 3):
    g = d**p
    prev = None; ratios = []; es = []
    for k in range(0, kmax+1):
        Ek = g.reshape(-1, 3**k).mean(axis=0)          # cell averages at level k (index x mod 3^k)
        I = np.mean(Ek**2)                              # int (E_k g)^2 dHaar
        if prev is not None: es.append(I - prev)
        prev = I
    ratios = [es[i]/es[i-1] for i in range(1, len(es))]
    print(f"g=d^{p}: shell ratios k=2..{kmax}:", ' '.join(f"{r:.4f}" for r in ratios))
