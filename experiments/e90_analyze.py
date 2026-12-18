"""e90 analysis: parse experiments/data/e90_*.txt (output of c/e90_lq.c) and tabulate
L^q increments d_n against the prediction g(q) = max(0, (q-1) log p + log sum_a p_a^q).

For each (family, q) prints: g, d at the last 3 levels, Aitken limit of d, n*d (constant => log
growth, i.e. d ~ C/n), and the local decay exponent beta_n = -log(d_n/d_{n-1})/log(n/(n-1))
(beta -> 1: C/n; beta > 1 growing: faster than 1/n, consistent with bounded L^q density).
For the {0,1,3} overlap control the exact q=2,3 rates come from transfer matrices.
"""
import glob, math, os, re, sys
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))


def parse(path):
    head, rows, qs = {}, {}, []
    for line in open(path, encoding="utf-8-sig"):
        if line.startswith("# geom") or line.startswith("# ifs"):
            head["kind"] = line.split()[1]
            for kv in line.split()[2:]:
                if "=" in kv:
                    k, v = kv.split("=")
                    head[k] = v
        m = re.match(r"n=\s*(\d+)", line)
        if m:
            n = int(m.group(1))
            for qq, d in re.findall(r"q=([\d.]+) D=[-\d.e]+ d=([-\d.e]+)", line):
                rows.setdefault(float(qq), {})[n] = float(d)
    return head, rows


def g_pred(p, th, q):
    return max(0.0, (q - 1) * math.log(p) + math.log((1 - th) ** q / (1 - th ** q)))


def aitken(x):
    a, b, c = x[-3:]
    den = c - 2 * b + a
    return c if abs(den) < 1e-15 else c - (c - b) ** 2 / den


def transfer_rate(digits, p, q):
    """exact lim (1/n) log(p^{n(q-1)} sum_y mu_n(y)^q) for integer q, digit IFS y -> p y + d."""
    cmax = max(digits) // (p - 1) + 1
    states = range(cmax + 1)
    M = {}
    for e in range(p):
        A = np.zeros((cmax + 1, cmax + 1))
        for c in states:
            for d in digits:
                s = d + c
                if s % p == e and s // p <= cmax:
                    A[c, s // p] += 1.0 / len(digits)
        M[e] = A
    T = sum(_kpow(M[e], q) for e in range(p))
    rho = max(abs(np.linalg.eigvals(T)))
    return (q - 1) * math.log(p) + math.log(rho)


def _kpow(A, q):
    R = A
    for _ in range(q - 1):
        R = np.kron(R, A)
    return R


def main():
    files = sorted(glob.glob(os.path.join(HERE, "data", "e90_*.txt")))
    for f in files:
        head, rows = parse(f)
        name = os.path.basename(f)[4:-4]
        p = int(head.get("p", 3))
        print(f"\n== {name}  {head}")
        print(f"{'q':>7} {'g_pred':>9} {'d[-3]':>9} {'d[-2]':>9} {'d[-1]':>9} {'Aitken':>9} {'n*d':>8} {'beta':>6}")
        for q in sorted(rows):
            ds = rows[q]
            ns = sorted(ds)
            if len(ns) < 4:
                continue
            x = [ds[n] for n in ns]
            N = ns[-1]
            if head["kind"] == "geom":
                g = g_pred(p, float(head["theta"]), q)
            else:
                digs = [int(t) for t in head["digits"].split(",")]
                g = transfer_rate(digs, p, int(q)) if abs(q - round(q)) < 1e-9 else float("nan")
            beta = (-math.log(x[-1] / x[-2]) / math.log(N / (N - 1))) if x[-1] > 0 and x[-2] > 0 else float("nan")
            print(f"{q:7.4f} {g:9.5f} {x[-3]:9.5f} {x[-2]:9.5f} {x[-1]:9.5f} {aitken(x):9.5f} {N*x[-1]:8.4f} {beta:6.3f}")


if __name__ == "__main__":
    main()
