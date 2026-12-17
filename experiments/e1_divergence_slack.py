"""Experiment 1: does the 2-adic squeeze on a divergent orbit leak?

Setting (Terras map T(n) = n/2 or (3n+1)/2).  A parity prefix v of length L determines a
unique residue class n0 = r_L(v) mod 2^L (Terras 1976): the "implied starting value",
taken in [0, 2^L).  If v is the parity sequence of an actual positive integer n0, then
r_L(v) = n0 for every L > log2 n0, so the free-bit count

    slack S_L(v) = L - log2 r_L(v)

grows with slope exactly 1.  For a 2-adic integer that is not a positive integer the
slack does not grow.  A divergent orbit needs an infinite 1-heavy v (all partial
products 3^{k_j}/2^j >= 1, i.e. odd density >= theta = log 2/log 3 ~ 0.6309) with slope-1 slack.

We measure S_L for random, extremal (critical Sturmian, all-ones, periodic) and
adversarial (minimal residue over ALL 1-heavy prefixes, from the C verifier) sequences.

Exact arithmetic: incremental inverse.  Keep r (mod 2^j) and y = T^j(r).  Since
T^j(r + 2^j t) = T^j(r) + 3^{k_j} t and 3^{k_j} is odd, choosing t = (y + v_j) mod 2 forces
the j-th parity to be v_j.
"""
import math, random, sys, json, os
from fractions import Fraction

THETA = math.log(2) / math.log(3)
LOG2_3 = math.log2(3)
HERE = os.path.dirname(os.path.abspath(__file__))


def implied_starts(bits):
    """Yield (L, r_L, k_L) for each prefix length L = 1..len(bits)."""
    r, y, k, p3 = 0, 0, 0, 1     # r mod 2^j, y = T^j(r), k odd steps, p3 = 3^k
    for j, b in enumerate(bits):
        t = (y + b) & 1
        if t:
            r += 1 << j
            y += p3
        assert y & 1 == b
        if b:
            y = (3 * y + 1) >> 1; k += 1; p3 *= 3
        else:
            y >>= 1
        yield j + 1, r, k


def is_heavy_prefix(bits):
    k = 0
    for j, b in enumerate(bits, 1):
        k += b
        if k * LOG2_3 < j:
            return False
    return True


def log2_int(n):
    if n <= 0:
        return float('-inf')
    s = n.bit_length()
    if s <= 53:
        return math.log2(n)
    return s - 53 + math.log2(n >> (s - 53))


def fam_random_repaired(L, p, seed):
    """i.i.d. Bernoulli(p) bits, a 0 replaced by 1 whenever it would break 1-heaviness."""
    rng = random.Random(seed)
    bits, k = [], 0
    for j in range(1, L + 1):
        b = 1 if rng.random() < p else 0
        if b == 0 and k * LOG2_3 < j:
            b = 1
        k += b
        bits.append(b)
    return bits


def fam_sturmian(L):
    """Critical sequence: k_j = ceil(j*theta), the most balanced 1-heavy sequence."""
    return [math.ceil((j + 1) * THETA) - math.ceil(j * THETA) for j in range(L)]


def fam_periodic(L, pat):
    return [pat[j % len(pat)] for j in range(L)]


def two_adic_limit_of_periodic(pat):
    """Exact rational n0 in Z_2 with purely periodic parity sequence pat (Terras map).
    T^P(n) = (3^k n + c)/2^P on the class, so the fixed point is n = c/(2^P - 3^k)."""
    P = len(pat)
    r, y, k = None, None, None
    # c = 2^P T^P(n) - 3^k n for any n in the class; compute it from the minimal residue
    gen = list(implied_starts(pat))
    L, r, k = gen[-1]
    x = r
    for b in pat:
        x = (3 * x + 1) // 2 if x & 1 else x // 2
    c = (x << P) - 3 ** k * r
    return Fraction(c, 2 ** P - 3 ** k)


def adversarial_from_c(path):
    """Records 'C n sigma chi' from the C verifier: smallest n with coefficient stopping
    time chi, i.e. n is the minimal residue with a 1-heavy prefix of length chi-1."""
    out = []
    if not os.path.exists(path):
        return out
    for line in open(path):
        if line.startswith('C '):
            _, n, s, c = line.split()
            out.append((int(n), int(c)))
    return out


def entropy2(p):
    return -(p * math.log2(p) + (1 - p) * math.log2(1 - p))


def main():
    L = int(sys.argv[1]) if len(sys.argv) > 1 else 3000
    res = {'L': L, 'theta': THETA, 'families': {}}

    fams = {}
    for p in (0.65, 0.70, 0.80):
        for s in range(3):
            fams[f'random p={p} seed={s}'] = fam_random_repaired(L, p, s)
    fams['critical Sturmian k_j=ceil(j theta)'] = fam_sturmian(L)
    fams['all ones'] = [1] * L
    for pat in ((1, 1, 0), (1, 1, 1, 0), (1, 1, 0, 1, 0)):
        fams[f'periodic {"".join(map(str, pat))}'] = fam_periodic(L, pat)

    checkpoints = sorted(set([10, 20, 50, 100, 200, 500, 1000, 2000, L]))
    for name, bits in fams.items():
        heavy = is_heavy_prefix(bits)
        series, cp = [], {}
        for Lj, r, k in implied_starts(bits):
            S = Lj - log2_int(r)
            series.append(S)
            if Lj in checkpoints:
                cp[Lj] = dict(slack=round(S, 3), log2_r=round(log2_int(r), 3), density=round(k / Lj, 4),
                              growth_bits=round(k * LOG2_3 - Lj, 2))
        maxS = max(series[L // 2:])
        meanS = sum(series[L // 2:]) / (L - L // 2)
        entry = dict(heavy=heavy, checkpoints=cp, mean_slack_second_half=round(meanS, 3),
                     max_slack_second_half=round(maxS, 3), series_every10=[round(x, 3) for x in series[::10]])
        if name.startswith('periodic') or name == 'all ones':
            pat = (1,) if name == 'all ones' else tuple(int(c) for c in name.split()[1])
            entry['two_adic_limit'] = str(two_adic_limit_of_periodic(pat))
        res['families'][name] = entry
        print(f"{name:40s} heavy={heavy!s:5s} mean S(2nd half)={meanS:7.3f} max={maxS:7.3f} "
              f"S_L={series[-1]:7.3f}" + (f"  limit={entry.get('two_adic_limit')}" if 'two_adic_limit' in entry else ''))

    adv = adversarial_from_c(os.path.join(HERE, 'data', 'stopping_2e34.txt'))
    if adv:
        rows = []
        for n, chi in adv:
            Lh = chi - 1          # longest 1-heavy prefix of n
            rows.append(dict(n=n, heavy_len=Lh, log2n=round(math.log2(n), 3),
                             slack=round(Lh - math.log2(n), 3), ratio=round(Lh / math.log2(n), 3)))
        res['adversarial_records'] = rows
        print("\nadversarial: smallest n with a 1-heavy prefix of length >= L (records)")
        for r in rows[-12:]:
            print(f"  n={r['n']:>12d} L={r['heavy_len']:4d} log2 n={r['log2n']:7.3f} slack={r['slack']:8.3f} L/log2n={r['ratio']:6.3f}")
    h = entropy2(THETA)
    res['entropy_theta'] = h
    res['predicted_adversarial_ratio'] = 1 / (1 - h)
    print(f"\nentropy h(theta) = {h:.5f}; counting heuristic: min n with heavy prefix L ~ 2^((1-h)L),"
          f" i.e. L/log2 n -> {1/(1-h):.2f}")
    json.dump(res, open(os.path.join(HERE, 'data', 'e1_results.json'), 'w'), indent=1)

    try:
        import matplotlib
        matplotlib.use('Agg')
        import matplotlib.pyplot as plt
    except ImportError:
        print("matplotlib missing; skipping plots")
        return
    fig, axes = plt.subplots(1, 2, figsize=(13, 5))
    ax = axes[0]
    xs = list(range(1, L + 1, 10))
    for name, e in res['families'].items():
        ys = e['series_every10']
        style = '-' if name.startswith('random') else '--'
        ax.plot(xs[:len(ys)], ys, style, lw=1, label=name if not name.startswith('random') or 'seed=0' in name else None)
    ax.plot([0, L], [0, L], 'k:', lw=1, label='slope 1 (needed by a positive integer)')
    ax.set_xlabel('prefix length L'); ax.set_ylabel('slack S_L = L - log2 r_L')
    ax.set_title('Slack of the implied start for 1-heavy prefixes')
    ax.set_ylim(-1, 25); ax.legend(fontsize=7)
    ax = axes[1]
    if adv:
        Ls = [r['heavy_len'] for r in res['adversarial_records']]
        lg = [r['log2n'] for r in res['adversarial_records']]
        ax.plot(Ls, lg, 'o-', ms=3, label='min log2 n with a 1-heavy prefix of length L (C data)')
        ax.plot([0, max(Ls)], [0, (1 - h) * max(Ls)], 'r--', label=f'counting heuristic (1-h(theta))L = {1-h:.4f} L')
        ax.set_xlabel('L'); ax.set_ylabel('log2 of the smallest start')
        ax.set_title('Adversarial: slack grows, but the required start grows too')
        ax.legend(fontsize=8)
    fig.tight_layout()
    fig.savefig(os.path.join(HERE, 'plots', 'e1_slack.png'), dpi=130)
    print('wrote plots/e1_slack.png')


if __name__ == '__main__':
    main()
