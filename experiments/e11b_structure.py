"""Exp 11b: structure of the optimal KL vectors c^(k) (from e11).  Is c^(k) a refinement of c^(k-1)?"""
import sys, os, math
import numpy as np
sys.stdout.reconfigure(encoding='utf-8')
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'data')
cs = {k: np.load(os.path.join(D, f'e11_c_k{k}.npy')) for k in range(3, 14) if os.path.exists(os.path.join(D, f'e11_c_k{k}.npy'))}
for k in sorted(cs):
    c = cs[k] / cs[k].min(); n = len(c); m = 3 * np.arange(n) + 2
    lc = np.log2(c)
    by9 = {r: float(lc[m % 9 == r].mean()) for r in (2, 5, 8)}
    line = f"k={k:>2} mean log2 c={lc.mean():.3f} sd={lc.std():.3f}  by m mod 9: " + " ".join(f"{r}:{v:.3f}" for r, v in by9.items())
    if k - 1 in cs:
        p = cs[k - 1] / cs[k - 1].min()
        parent = p[np.arange(n) % len(p)]            # class m mod 3^(k-1) has index i mod 3^(k-2)
        lr = lc - np.log2(parent)
        corr = np.corrcoef(lc, np.log2(parent))[0, 1]
        # top-digit dependence: digit j = floor(m / 3^(k-1))
        top = (m // 3 ** (k - 1))
        tops = [float(lr[top == j].mean()) for j in range(3)]
        line += f" | corr(log c_k, log c_(k-1) parent)={corr:.4f}  log-ratio mean {lr.mean():.3f} sd {lr.std():.3f} by top digit {[round(t,3) for t in tops]}"
    print(line)
