"""Exp 29: the lower tail of the stationary density under Haar, and the minimum.

Heuristic under test (branching-process, 'Boettcher case'): every node keeps at least one live dominant child
(siblings A and 2A+1 are never both in the dead class), so being thin at ratio a forces a whole subtree of
~a^-kappa descendants to be thin.  Prediction:  G(a) := Haar{d < a} ~ exp(-c a^-kappa)  and  min d_n ~ n^(-1/kappa).
The alternative ('Schroeder case', as in a linear digit model) is G(a) ~ a^s, which gives exponentially thin roots.

Also checks Lemma 14a (reverse Hoelder on every ball with the global constant).
Low compute: n <= 14 (1.6M states at n = 13, 4.8M at n = 14)."""
import sys, math
import numpy as np
sys.stdout.reconfigure(encoding='utf-8')
A = math.log2(3)


def g(lam): return lam ** -2 + (lam ** (A - 2) + lam ** (A - 1)) / 3


def step(Z, n, lam):
    N = 3 ** (n + 1); Np = 3 ** n
    m = 3 * np.arange(N // 3, dtype=np.int64) + 2
    out = lam ** -2 * Z[((4 * m) % Np - 2) // 3]
    s2 = m % 9 == 2; s8 = m % 9 == 8
    out[s2] += lam ** (A - 2) * Z[(((4 * m[s2] - 2) // 3) % Np - 2) // 3]
    out[s8] += lam ** (A - 1) * Z[(((2 * m[s8] - 1) // 3) % Np - 2) // 3]
    return out / g(lam)                      # normalised: mean 1 at every level


def main():
    NMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 13
    for lam in (2.0, 1.9, 1.8, 1.6):
        d = np.ones(1); mins = {}; keep = {}
        for n in range(1, NMAX + 1):
            d = step(d, n, lam); mins[n] = d.min()
            if n in (9, 11, NMAX): keep[n] = d.copy()
        print(f"\n=== lambda = {lam}  g = {g(lam):.5f} ===")
        print(" min d_n:", "  ".join(f"{n}:{mins[n]:.4f}" for n in range(4, NMAX + 1)))
        # local power-law exponent of the minimum between n and 2n-ish
        ns = [n for n in range(6, NMAX + 1)]
        sl = np.polyfit(np.log(ns), np.log([mins[n] for n in ns]), 1)[0]
        sl2 = np.polyfit(ns, np.log([mins[n] for n in ns]), 1)[0]
        print(f" fit n=6..{NMAX}:  power law  min ~ n^{sl:.3f}    (exponential fit rate {sl2:.4f}/level, log g = {math.log(g(lam)):.4f})")
        # lower tail at the finest level
        d = keep[NMAX]; tot = d.size
        print(f" lower tail at n={NMAX}:  a, G(a), ln(1/G),  local slopes: s = dlnG/dlna (Schroeder: const),  kappa = -dln(ln 1/G)/dlna (Boettcher: const)")
        qs = [1.05, 1.1, 1.2, 1.35, 1.5, 1.75, 2.0, 2.5, 3.0, 4.0, 6.0]
        prev = None
        for q in qs:
            a = q * d.min(); G = np.count_nonzero(d < a) / tot
            line = f"   a={a:.4f} (={q:>4}*min)  G={G:.3e}  ln(1/G)={-math.log(G):6.2f}"
            if prev:
                a0, G0 = prev
                s = (math.log(G) - math.log(G0)) / (math.log(a) - math.log(a0))
                k = -(math.log(-math.log(G)) - math.log(-math.log(G0))) / (math.log(a) - math.log(a0))
                line += f"   s={s:6.2f}  kappa={k:5.2f}"
            print(line); prev = (a, G)
        # same tail at coarser levels: does ln(1/G(a)) at fixed a stabilise (a genuine limit law)?
        for a in (0.15, 0.25, 0.4):
            print(f"   G({a}) at n=9,11,{NMAX}: " + "  ".join(f"{np.count_nonzero(keep[n] < a) / keep[n].size:.5f}" for n in (9, 11, NMAX)))
        # Lemma 14a: reverse Hoelder on every ball.  Ball = class mod 3^(i+1); compare with ||d_(n-i)||^2
        n = 11; d = keep[n]; full = {}
        dd = np.ones(1)
        for k in range(1, n + 1):
            dd = step(dd, k, lam); full[k] = float((dd ** 2).mean())
        out = []
        for i in (2, 4, 6):
            blocks = d.reshape(3 ** (n - i), 3 ** i)          # index = (y-2)/3 ; low digits = column
            ratio = (blocks ** 2).mean(0) / blocks.mean(0) ** 2
            out.append(f"i={i}: max ball ratio {ratio.max():.3f} vs ||d_{n - i}||^2 = {full[n - i]:.3f}")
        print(" Lemma 14a (n=11):  " + " | ".join(out))


if __name__ == '__main__':
    main()
