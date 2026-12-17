"""Exp 33b: where do the large additive-character correlations of f_k sit?"""
import os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from e33_parity_anf import f_table

for k in (12, 16, 20, 22):
    tt = f_table(k); N = 1 << k
    Z = np.fft.fft(1 - 2 * tt.astype(np.float64)) / N   # (1/N) sum (-1)^f e(-t r/N)
    A = np.abs(Z); A[0] = 0
    labels = {}
    for j in range(2 * k):
        for name, val in (("(3^j-1)/2", (3**j - 1) // 2), ("(3^j+1)/2", (3**j + 1) // 2), ("3^j", 3**j)):
            labels.setdefault(val % N, f"+{name},j={j}"); labels.setdefault((-val) % N, f"-{name},j={j}")
    print(f"k={k}  random level ~ {np.sqrt(np.log(N)/N):.4f}")
    for t in np.argsort(A)[::-1][:10]:
        print(f"   t={t:>8}  |Z|={A[t]:.4f}  k|Z|={k*A[t]:.3f}  arg={np.angle(Z[t])/np.pi:+.3f}pi  {labels.get(int(t), '?')}")
