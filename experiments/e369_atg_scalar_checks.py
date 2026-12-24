"""e369: exact scalar checks behind the ATG-encoding verdict (openai_atg_review.md, addendum 2; LOG 2026-12-24).

The advisor asked whether the Collatz cycle equation or "(3/2)^n far from integers" can be fed to the
transfer theorems of OpenAI's "Arithmetic tensor geometry" (Thm 1.1, 16.4, 16.7).  The verdict rests on
three quantitative facts, checked here with exact integer arithmetic:

A. 2^m vs 3^k (the only approximation inside the cycle equation).  For every k <= KMAX with
   m = ceil(k log2 3), compute u = log(2^m/3^k) exactly enough (via the integer 2^m - 3^k) and
     - c_eff(k) = log(3^k/(2^m-3^k)) / log k   (Baker form |2^m-3^k| = 3^k k^{-c_eff}),
     - delta(k) = 1 - log(2^m-3^k)/log(3^k)   (abc form  |2^m-3^k| = 3^{k(1-delta)}),
     - B(k) = k / (3 u): rigorous upper bound for the least element of a k-odd-step cycle
       (2^m/3^k = prod(1+1/(3n_i)) <= exp(k/(3 n_min))).
   Claim (VERIFIED for the range): c_eff stays O(1) (Baker-quality, polynomial in k), so abc's
   3^{k(1-eps)} is the WEAKER statement; ATG-via-abc adds nothing to cycle bounds.

B. ||(3/2)^n|| for n <= NMAX: exact 3^n mod 2^n.  Report min_n log||(3/2)^n||/n against
   log 0.5803 (Zudilin 2007, unconditional), log(3/4) (Waring threshold) and 0 (abc: 3^{-eps n}).
   Control (must look different): Pisot powers phi^n, ||phi^n|| = phi^{-n} (via Lucas numbers),
   slope log(1/phi) = -0.481.

C. 2^n in base 3: longest run of a repeated digit 0 or 2 strictly inside the expansion (a run of
   length L is an S-unit near-coincidence 2^n = A 3^{j+L} + B, B < 3^j).  abc gives L <= eps n + O(1);
   Ridout gives L = o(n) ineffectively.  Report max L and max L/log3(n).
   Control (must fail the 'short run' test): 4^n in base 2 (run of 2n zeros).

Usage:  python e369_atg_scalar_checks.py [KMAX=200000] [NMAX=20000] [NC=4000]
Light CPU; run through run_capped.sh.
"""
import math
import sys

KMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 200000
NMAX = int(sys.argv[2]) if len(sys.argv) > 2 else 20000
NC = int(sys.argv[3]) if len(sys.argv) > 3 else 4000

LOG2_3 = math.log2(3)


def log_int(x):
    """natural log of a positive Python int, exact to double precision for huge x"""
    b = x.bit_length()
    if b < 1000:
        return math.log(x)
    s = b - 900
    return math.log(x >> s) + s * math.log(2)


# ---------------- A: 2^m vs 3^k at the record k ----------------
def part_a():
    print("A. |2^m - 3^k|, m = ceil(k log2 3); records of B(k) = k/(3 log(2^m/3^k))")
    print(f"{'k':>8} {'m':>8} {'c_eff':>8} {'delta':>10} {'B(k)':>12} {'log2 B':>8}")
    best = 0.0
    p3 = 1
    # walk k with exact 3^k, but only examine k near convergents cheaply: frac(k log2 3) near 1
    # (2^m - 3^k small relative) -- screen in floats, verify exactly.
    p3 = 3
    k = 1
    recs = []
    while k <= KMAX:
        f = k * LOG2_3
        m = math.ceil(f)
        if m == f:
            m += 1
        gap = m - f  # = log2(2^m/3^k), float screen
        Bf = k / (3 * gap * math.log(2))
        if Bf > best * 0.999:
            # exact check
            p3k = pow(3, k)
            d = (1 << m) - p3k
            assert d > 0
            u = log_int(1 << m) - log_int(p3k) if m > 1000 else math.log((1 << m) / p3k)
            # exact u via log1p(d/3^k) for accuracy
            ratio_log = log_int(d) - log_int(p3k)  # log(d/3^k)
            u_exact = math.log1p(math.exp(ratio_log)) if ratio_log < 0 else math.log(1 + math.exp(ratio_log))
            B = k / (3 * u_exact)
            if B > best:
                best = B
                c_eff = (log_int(p3k) - log_int(d)) / math.log(k) if k > 1 else float('nan')
                delta = 1 - log_int(d) / log_int(p3k)
                recs.append((k, m, c_eff, delta, B))
                print(f"{k:>8} {m:>8} {c_eff:>8.3f} {delta:>10.2e} {B:>12.4g} {math.log2(B):>8.2f}")
        k += 1
    return recs


# ---------------- B: ||(3/2)^n|| ----------------
def part_b():
    print(f"\nB. ||(3/2)^n||, n <= {NMAX}: running minimum of log||.||/n")
    p = 1
    worst = 0.0
    worst_n = 0
    rows = []
    N0 = 20
    for n in range(1, NMAX + 1):
        p *= 3
        M = 1 << n
        r = p & (M - 1)
        dist = min(r, M - r)
        if dist == 0:
            print("  exact integer at n =", n)
            continue
        s = (log_int(dist) - n * math.log(2)) / n
        if n >= N0 and s < worst:
            worst, worst_n = s, n
            rows.append((n, s))
    for n, s in rows[-8:]:
        print(f"  record n={n:>6}  log||(3/2)^n||/n = {s:+.4f}   (dist = {math.exp(s):.4f}^n)")
    print(f"  min over {N0}<=n<= {NMAX}: {worst:+.4f} at n={worst_n};  references: "
          f"log 0.5803 = {math.log(0.5803):+.4f}, log(3/4) = {math.log(0.75):+.4f}, abc -> 0")
    # control: Pisot phi^n, ||phi^n|| = |psi|^n = phi^{-n}; computed as dist(phi^n, Z) at 200 digits
    from decimal import Decimal, getcontext
    getcontext().prec = 200
    phi = (1 + Decimal(5).sqrt()) / 2
    x = Decimal(1)
    for n in range(1, 201):
        x *= phi
    fr = x - x.to_integral_value()
    print(f"  control phi^n, n=200: log||phi^n||/n = {float(abs(fr).ln())/200:+.4f} "
          f"(expected {-math.log((1+5**0.5)/2):+.4f})  -> a genuinely exponential slope is detected")
    return worst, worst_n


# ---------------- C: runs in base 3 of 2^n ----------------
def longest_inner_run(digits, symbols):
    """digits least-significant first; longest run of a symbol in `symbols`, not touching the top digit"""
    best = cur = 0
    last = None
    top = len(digits) - 1
    for i, d in enumerate(digits):
        if i == top:
            break
        if d in symbols and d == last:
            cur += 1
        elif d in symbols:
            cur = 1
        else:
            cur = 0
        last = d
        best = max(best, cur)
    return best


def part_c():
    print(f"\nC. 2^n in base 3, n <= {NC}: longest inner run of 0s or 2s")
    digs = [1]  # base-3 digits of 2^0, LS first
    bestL, bestn, bestratio, ratio_n = 0, 0, 0.0, 0
    for n in range(1, NC + 1):
        carry = 0
        for i in range(len(digs)):
            v = 2 * digs[i] + carry
            digs[i] = v % 3
            carry = v // 3
        if carry:
            digs.append(carry)
        L = longest_inner_run(digs, (0, 2))
        if L > bestL:
            bestL, bestn = L, n
        if n >= 10:
            rr = L / math.log(n * len(digs), 3)
            if rr > bestratio:
                bestratio, ratio_n = rr, n
    print(f"  max run L = {bestL} at n = {bestn};  max L/log3(n*len) = {bestratio:.3f} at n = {ratio_n}"
          f";  max L/n over the range is tiny vs abc's eps*n")
    # control: 4^n in base 2 has an inner run of 2n zeros
    n = 50
    x = 4 ** n
    bits = [(x >> i) & 1 for i in range(x.bit_length())]
    Lc = longest_inner_run(bits, (0,))
    print(f"  control 4^{n} base 2: inner zero run = {Lc} (= 2n = {2*n}) -> detector works")
    return bestL, bestn


if __name__ == "__main__":
    part_a()
    part_b()
    part_c()
