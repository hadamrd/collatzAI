"""Experiment 4: the F_2[x] Collatz analogue -- which properties does its proof use?

Polynomials over F_2 are encoded as integers (bit i = coefficient of x^i).  For a
multiplier m(x) with m(0) = 1:
    T_m(f) = f / x                 if f(0) = 0
           = (m f + 1) / x         if f(0) = 1      (m f + 1 has zero constant term)
m = x + 1 is the Hicks-Mullen-Yucas-Zavislak analogue of 3n+1 (2008: every f reaches 1).

Checks:
  P1 exact size: deg T(f) = deg f + deg m - 1 on odd steps, deg f - 1 on even steps
     (no carries).  For m = x+1 the odd step is an isometry for |.|_inf = 2^deg.
  P2 finiteness: polynomials of degree <= D form a finite set, so a degree-non-increasing
     orbit is eventually periodic.
  P3 rationality: an all-odd periodic orbit corresponds to the x-adic fixed point
     f = -1/(m - x) ... for m = x + 1 this is f = 1 (char 2).
Contrast: m = x^2 + x + 1 (odd step raises the degree by 1, like a multiplier "bigger
than x") has nontrivial cycles (Nichols) / unbounded orbits.
"""
import os, json, sys
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))


def pmul(a, b):
    r = 0
    while b:
        if b & 1:
            r ^= a
        a <<= 1; b >>= 1
    return r


def step(f, m):
    if f & 1:
        g = pmul(m, f) ^ 1
        assert g & 1 == 0
        return g >> 1, 1
    return f >> 1, 0


def deg(f):
    return f.bit_length() - 1


def run_all(m, D, maxsteps=10 ** 5):
    """All f with 1 <= f < 2^(D+1) (deg <= D).  Returns stats and cycles found."""
    worst = {}
    deg_violations = 0
    cycles = set()
    unbounded = 0
    max_run_odd = 0
    for f0 in range(1, 1 << (D + 1)):
        f, seen, steps, run = f0, {}, 0, 0
        while f != 1:
            if f in seen:
                # cycle: canonical = min element
                cyc, g = [f], step(f, m)[0]
                while g != f:
                    cyc.append(g); g = step(g, m)[0]
                cycles.add(min(cyc))
                break
            seen[f] = steps
            g, odd = step(f, m)
            expect = deg(f) + (deg(m) - 1 if odd else -1)
            if deg(g) != expect:
                deg_violations += 1
            run = run + 1 if odd else 0
            max_run_odd = max(max_run_odd, run)
            f = g; steps += 1
            if steps > maxsteps or deg(f) > 2 * D + 40:
                unbounded += 1; break
        d0 = deg(f0)
        if f == 1:
            worst[d0] = max(worst.get(d0, 0), steps)
    return dict(worst_steps_by_degree=worst, deg_formula_violations=deg_violations,
                cycles=sorted(cycles), unbounded_or_capped=unbounded, max_consecutive_odd=max_run_odd)


def main():
    D = int(sys.argv[1]) if len(sys.argv) > 1 else 16
    out = {}
    for name, m in (('x+1', 0b11), ('x^2+x+1', 0b111), ('x^2+1', 0b101), ('x^3+x+1', 0b1011)):
        r = run_all(m, D) if name == "x+1" else run_all(m, min(D, 10), maxsteps=3000)
        out[name] = r
        print(f"m = {name:8s}: degree formula violations = {r['deg_formula_violations']}, "
              f"nontrivial cycles (min elements, as bit masks) = {[bin(c) for c in r['cycles']][:6]}"
              f"{' ...' if len(r['cycles']) > 6 else ''} ({len(r['cycles'])} total), "
              f"capped/unbounded = {r['unbounded_or_capped']}, max run of odd steps = {r['max_consecutive_odd']}")
        if name == 'x+1':
            ws = r['worst_steps_by_degree']
            print("   worst stopping time to reach 1, by degree: " + ', '.join(f"{d}:{ws[d]}" for d in sorted(ws)))
            print("   ratio worst/deg^1.5: " + ', '.join(f"{d}:{ws[d]/d**1.5:.2f}" for d in sorted(ws) if d > 0))
    # P3: all-odd fixed point for m = x+1: f with T(f)=f odd: (x+1) f + 1 = x f  =>  f = 1
    print("P3 check, m=x+1: odd fixed points among deg <= 12:",
          [f for f in range(1, 1 << 13) if f & 1 and step(f, 0b11)[0] == f])
    json.dump({k: {kk: (vv if kk != 'cycles' else [bin(c) for c in vv]) for kk, vv in v.items()} for k, v in out.items()},
              open(os.path.join(HERE, 'data', 'e4_results.json'), 'w'), indent=1)


if __name__ == '__main__':
    main()
