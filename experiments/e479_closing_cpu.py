"""e479: CPU (numpy) port of e348's certified coset closing (same recursion and rigorous bound fU, see e348/e224
docstrings), to locate the closing depths at theta = 251/500 for the WHOLE minus half (Lean scoping: the 251/500
Lean certificate BetArCert covers only g = 5 mod 9).
Control: at theta = 0.501 the f^T values must match the GPU dump data/e348_th0.501_r9_A30.json (< 1e-12).
Usage: python e479_closing_cpu.py THETA RMAX A [--check DUMP]"""
import sys, json, time
import numpy as np

def coset_f(r, g0, A, th):
    P = 3 ** r; MODB = 3 ** (2 * r); g1 = g0 * (1 + 3 ** (r - 1))
    gi0 = pow(g0, -1, MODB); gi1 = pow(g1, -1, MODB)
    e = []; c = []
    for x in range(1, A + 1):
        a0 = pow(gi0, x, MODB); a1 = pow(gi1, x, MODB); d = (a1 - a0) % MODB
        assert d % 3 ** (r - 1) == 0
        e.append(a0 % P); c.append((d // 3 ** (r - 1)) % P)
    pw = [(1 - th) * th ** (x - 1) for x in range(1, A + 1)]
    law = np.ones(1); p = 0
    def step(law, p):
        q = 3 ** (p + 1); pp = 3 ** p
        idx = np.arange(law.size, dtype=np.int64); y = idx % pp; D = idx // pp; base = 1 + 3 * y
        new = np.zeros(q * q)
        for x in range(A):
            tgt = (e[x] * base) % q + q * ((c[x] * base + 3 * e[x] * D) % q)
            np.add.at(new, tgt, pw[x] * law)
        return new
    for _ in range(1, r):
        law = step(law, p); p += 1
    m = step(law, p)
    same = sum(w * w for w in pw) * float(np.dot(law, law))
    fT = P * (float(np.dot(m, m)) - same)
    E = 1 - (1 - th ** A) ** r
    fU = fT + P * E * (2 * float(m.max()) + E)
    fL = max(0.0, fT - P * E * (2 * max(pw) * float(law.max()) + E))
    return fT, fU, fL

th = float(sys.argv[1]); RMAX = int(sys.argv[2]); A = int(sys.argv[3])
chk = json.load(open(sys.argv[sys.argv.index('--check') + 1])) if '--check' in sys.argv else None
A2 = 3 * (1 - th) / (1 + th)
print(f"theta={th} A={A} 1-A2={1 - A2:.6e}", flush=True)
open_ = [2]; closed = 0.0; worst = 0.0; leaves = []
for r in range(2, RMAX + 1):
    t0 = time.time(); nxt = []; w = 1 / 3 ** (r - 2)
    for g0 in open_:
        fT, fU, fL = coset_f(r, g0, A, th)
        if chk is not None and f"{r},{g0}" in chk: worst = max(worst, abs(chk[f"{r},{g0}"][0] - fT))
        if A2 + fU < 1:
            closed += w; leaves.append((r, g0, 1 - A2 - fU))
        else:
            nxt.append(g0)
    print(f"r={r}: computed {len(open_)}, open {len(nxt)} {nxt}; closed share {closed:.6f} [{time.time()-t0:.1f}s]", flush=True)
    if not nxt: break
    open_ = [g + j * 3 ** (r - 1) for g in nxt for j in range(3)] if r > 2 else [g for g in range(9) if g % 3 == 2]
print("leaves (depth, g0 mod 3^(r-1), margin):", [(r, g, f"{m:.2e}") for r, g, m in leaves])
if chk is not None: print(f"CONTROL vs GPU dump: max |fT diff| = {worst:.2e} ({'OK' if worst < 1e-12 else 'FAIL'})")
