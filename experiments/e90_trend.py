"""e90 trends: per-level n*d_n and local exponent beta_n for chosen (file, q); and a
least-squares fit d_n = g + b/n + c/n^2 on the last levels (limit estimate for q > q*)."""
import math, os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from e90_analyze import parse, g_pred
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data")
def load(name):
    return parse(os.path.join(D, f"e90_{name}.txt"))
print("== decay tests (g_pred = 0): n*d_n / beta_n for n = 9..N")
for name, q in [("p3_t042",1.05),("p3_t042",1.1),("p3_t042",1.178),("p3_t050",1.5),("p3_t050",1.8),("p3_t050",2.0),("p3_t055",2.0),("p3_t055",3.088),("p5_t070",2.0)]:
    h, rows = load(name); ds = rows[q]; ns = sorted(ds)
    s = " ".join(f"{n*ds[n]:.4f}/{-math.log(ds[n]/ds[n-1])/math.log(n/(n-1)):.2f}" for n in ns if n >= 9)
    print(f"{name} q={q}: {s}")
print("\n== limit fits d_n = g + b/n + c/n^2 on n = 10..N (q > q*)")
for name in ["p3_t020","p3_t030","p3_t042","p3_t045","p3_t050","p3_t055","p5_t050","p5_t060","p5_t065","p5_t070"]:
    h, rows = load(name); p = int(h["p"]); th = float(h["theta"])
    out = []
    for q in sorted(rows):
        g = g_pred(p, th, q)
        if g <= 1e-3: continue
        ns = [n for n in sorted(rows[q]) if n >= 10 - (5 if p == 5 else 0)]
        A = np.array([[1, 1/n, 1/n**2] for n in ns]); y = np.array([rows[q][n] for n in ns])
        coef = np.linalg.lstsq(A, y, rcond=None)[0]
        out.append(f"q={q:g}: fit {coef[0]:.4f} vs g {g:.4f}")
    print(name, " | ".join(out))
