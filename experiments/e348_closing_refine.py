"""e348: certified closing depths for Theorem A_r, refining only the still-open cosets (GPU port of e224).

Claim checked: which depth-r cosets B = {g = g0 mod 3^(r-1)} of the minus half satisfy A2 + f_r(B) < 1 (certified upper
bound, letters <= A with e224's rigorous tail bound).  A closing coset B gives, given Theorem A_r (PROVED paper,
bet2prime_outline 5b), a.e. g in B has an L^2 density.  Children of a closing coset need no work, so only the children
of non-closing cosets are computed at the next depth.  Reports the Haar share of the minus half that is certified
closed by depth r, the open share Haar(NC_r) (Lemma D' asks for -> 0) and the open cosets by shell s = v3(g0+1).
Same recursion and bound as e224 (see its docstring); one theta per run; float64 on GPU (CuPy).
Control: --check DUMP compares f^T with an e224 dump (same theta, same A) at every coset computed (must agree < 1e-12).
Usage: python e348_closing_refine.py THETA RMAX A [--check data/e224_dump_r7_0.5002.json]
"""
import sys, json, time
import numpy as np
import cupy as cp
import cupyx


def coset_f(r, g0, A, th):
    P = 3 ** r; MODB = 3 ** (2 * r); g1 = g0 * (1 + 3 ** (r - 1))
    gi0 = pow(g0, -1, MODB); gi1 = pow(g1, -1, MODB)
    e = []; c = []
    for x in range(1, A + 1):
        a0 = pow(gi0, x, MODB); a1 = pow(gi1, x, MODB); d = (a1 - a0) % MODB
        assert d % 3 ** (r - 1) == 0
        e.append(a0 % P); c.append((d // 3 ** (r - 1)) % P)
    pw = [(1 - th) * th ** (x - 1) for x in range(1, A + 1)]
    law = cp.ones(1); p = 0

    def step(law, p):
        q = 3 ** (p + 1); pp = 3 ** p
        idx = cp.arange(law.size, dtype=cp.int64); y = idx % pp; D = idx // pp; base = 1 + 3 * y
        new = cp.zeros(q * q)
        for x in range(A):
            tgt = (e[x] * base) % q + q * ((c[x] * base + 3 * e[x] * D) % q)
            cupyx.scatter_add(new, tgt, pw[x] * law)
        return new
    for _ in range(1, r):
        law = step(law, p); p += 1
    m = step(law, p)
    same = sum(w * w for w in pw) * float(cp.dot(law, law))
    fT = P * (float(cp.dot(m, m)) - same)
    E = 1 - (1 - th ** A) ** r
    fU = fT + P * E * (2 * float(m.max()) + E)
    fL = max(0.0, fT - P * E * (2 * max(pw) * float(law.max()) + E))
    return fT, fU, fL


def shell(g, r):
    s = 0; x = g + 1
    while x % 3 == 0 and s < r - 1: x //= 3; s += 1
    return s


def main():
    th = float(sys.argv[1]); RMAX = int(sys.argv[2]); A = int(sys.argv[3])
    chk = json.load(open(sys.argv[sys.argv.index('--check') + 1])) if '--check' in sys.argv else None
    A2 = 3 * (1 - th) / (1 + th)
    print(f"theta={th} A={A} 1-A2={1 - A2:.6e}", flush=True)
    open_ = [2]; closed = 0.0; worst = 0.0; out = {}
    for r in range(2, RMAX + 1):
        t0 = time.time(); nxt = []; fails = 0; bys = {}
        w = 1 / 3 ** (r - 2)            # Haar share of one depth-r coset in the minus half
        for g0 in open_:
            fT, fU, fL = coset_f(r, g0, A, th); out[f"{r},{g0}"] = [fT, fU, fL]
            if chk is not None and f"{r},{g0}" in chk:
                worst = max(worst, abs(chk[f"{r},{g0}"][0] - fT))
            if A2 + fU < 1:
                closed += w
            else:
                fails += A2 + fL >= 1; nxt.append(g0); bys[shell(g0, r)] = bys.get(shell(g0, r), 0) + 1
        print(f"r={r}: computed {len(open_)}, still open {len(nxt)} (certified-fail {fails}); closed share {closed:.6f}; "
              f"Haar(NC_r) = {len(nxt) * w:.6f}; open by shell {dict(sorted(bys.items()))}; "
              f"min f over open = {min((out[f'{r},{g}'][0] for g in nxt), default=float('nan')):.6f}  [{time.time() - t0:.1f}s]",
              flush=True)
        open_ = [g + j * 3 ** (r - 1) for g in nxt for j in range(3)] if r >= 2 else nxt
        if r == 2: open_ = [g for g in range(3 ** 2) if g % 3 == 2] if nxt else []
    if chk is not None:
        print(f"CONTROL vs e224 dump: max |fT diff| = {worst:.2e}  ({'OK' if worst < 1e-12 else 'FAIL'})")
    json.dump(out, open(f"data/e348_th{th}_r{RMAX}_A{A}.json", "w"))


main()
