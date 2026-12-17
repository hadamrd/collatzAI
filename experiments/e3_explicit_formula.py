"""Experiment 3: is there a Collatz "explicit formula" -- a quantity where ONE bad orbit
forces a detectable signal?

Candidate: the exceptional counting function E(x) = #{n <= x : orbit of n does not reach 1}
and, more finely, the basin counting functions pi_C(x) = #{n <= x : orbit of n enters C}.
Krasikov-Lagarias (2003) prove pi_a(x) >= x^0.84 (x large) for every a not divisible by 3,
so a nontrivial cycle or divergent orbit of 3x+1 would force E(x) >= x^0.84: a power-size
signal from a single orbit, the analogue of one off-line zero producing x^beta in G(x).

Tests (generalized maps q x + d, where extra cycles exist):
  (a) every planted cycle's basin: growth exponent and density at x = 2^24;
  (b) amplitude law: basin density as a function of the cycle's minimum (does a cycle
      with huge minimum have a tiny-amplitude but linear-growth signal?);
  (c) 3x+1 trees pi_a(x): density ~ c/a ?  compare with the proven exponent 0.84;
  (d) blindness of average/parity statistics: the distribution of parity vectors of
      uniform n mod 2^L is exactly uniform for EVERY odd d (Terras's bijection), so all
      stopping-time densities are identical for 3x+1 and 3x-1; we also compare the
      Syracuse iterates mod 3^r (Tao's statistic) for 3x+1 and 3x-1;
  (e) sign: T_{3,1}(-n) = -T_{3,-1}(n): 3x+1 on all of Z is conjugate to 3x-1, which has
      nontrivial cycles, so a sign-blind argument cannot prove Collatz.
"""
import os, math, glob, json, random
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, 'data')


def load_basins(path):
    rows = []
    for line in open(path):
        if line.startswith('#'):
            continue
        parts = line.split()
        if parts[0] == 'cycle':
            rows.append(dict(kind='cycle', min=int(parts[1]), len=int(parts[2]), counts=[int(c) for c in parts[3:]]))
        elif parts[0] == 'escape':
            rows.append(dict(kind='escape', min=None, len=0, counts=[int(c) for c in parts[2:]]))
    return rows


def growth_exponent(counts, i0, i1):
    """Slope of log2 count vs log2 x between x = 2^(8+i0) and 2^(8+i1)."""
    a, b = counts[i0], counts[i1]
    if a <= 0 or b <= 0:
        return float('nan')
    return math.log2(b / a) / (i1 - i0)


def syracuse_mod_stats(d, samples, steps, r, bits, seed=1):
    rng = random.Random(seed)
    mod = 3 ** r
    cnt = Counter()
    drift = 0.0
    for _ in range(samples):
        n = rng.getrandbits(bits) | 1
        n0 = n
        for _ in range(steps):
            n = 3 * n + d
            n >>= (n & -n).bit_length() - 1
        cnt[n % mod] += 1
        drift += math.log(n / n0)
    return cnt, drift / (samples * steps)


def tv(c1, c2, total):
    keys = set(c1) | set(c2)
    return 0.5 * sum(abs(c1.get(k, 0) - c2.get(k, 0)) for k in keys) / total


def parity_vector_uniformity(d, L):
    """Check Terras's bijection for 3x+d: n mod 2^L -> first L parities is a bijection."""
    seen = set()
    for n in range(2 ** L):
        x, v = n, 0
        for j in range(L):
            b = x & 1
            v |= b << j
            x = (3 * x + d) // 2 if b else x // 2
        seen.add(v)
    return len(seen) == 2 ** L


def main():
    res = {}
    print("(a) basins of every cycle, 3x+d and 5x+1, n <= 2^24")
    table = []
    for path in sorted(glob.glob(os.path.join(DATA, 'basins_*.txt'))):
        label = os.path.basename(path)[7:-4].replace('x', 'x+').replace('+-', '-')
        rows = load_basins(path)
        for r in rows:
            c = r['counts']
            if not c or c[-1] == 0:
                continue
            ex = growth_exponent(c, 8, 16)      # 2^16 .. 2^24
            dens = c[-1] / 2 ** 24
            table.append(dict(map=label, kind=r['kind'], min=r['min'], len=r['len'], count=c[-1], density=dens, exponent=ex))
    for t in sorted(table, key=lambda t: (t['map'], -t['count'])):
        print(f"  {t['map']:6s} {t['kind']:6s} min={str(t['min']):>6s} len={t['len']:3d} basin(2^24)={t['count']:>9d} "
              f"density={t['density']:.4f} growth exponent 2^16..2^24 = {t['exponent']:.3f}")
    res['basins'] = table

    print("\n(b) amplitude law over cycles of 3x+d maps (d>0): density vs cycle minimum")
    pts = [(t['min'], t['density']) for t in table if t['kind'] == 'cycle' and t['map'].startswith('3x+') and t['min'] > 0]
    xs = [math.log(m) for m, _ in pts]; ys = [math.log(dd) for _, dd in pts]
    n = len(xs); mx = sum(xs) / n; my = sum(ys) / n
    slope = sum((a - mx) * (b - my) for a, b in zip(xs, ys)) / sum((a - mx) ** 2 for a in xs)
    print(f"  {n} cycles; least-squares log(density) ~ {slope:.3f} log(min) + const")
    res['amplitude_slope_cycles'] = slope

    print("\n(c) 3x+1 trees pi_a(x), x <= 2^26")
    trees = []
    for line in open(os.path.join(DATA, 'trees_3x1.txt')):
        if line.startswith('tree'):
            p = line.split(); a = int(p[1]); c = [int(v) for v in p[2:]]
            ex = growth_exponent(c, 10, 18)
            dens = c[-1] / 2 ** 26
            trees.append(dict(a=a, count=c[-1], density=dens, a_times_density=a * dens, exponent=ex, counts=c))
            print(f"  a={a:>6d} pi_a(2^26)={c[-1]:>9d} density={dens:.3e} a*density={a*dens:6.2f} growth exponent 2^18..2^26 = {ex:.3f}")
    res['trees'] = trees

    print("\n(d) blindness of parity / 3-adic statistics")
    for d in (1, -1, 5):
        print(f"  Terras bijection n mod 2^14 -> parity vector, 3x{d:+d}: {parity_vector_uniformity(d, 14)}")
    S, steps, r, bits = 60000, 25, 3, 200
    c1, dr1 = syracuse_mod_stats(1, S, steps, r, bits)
    c2, dr2 = syracuse_mod_stats(-1, S, steps, r, bits)
    units = [u for u in range(3 ** r) if u % 3]
    unif = Counter({u: S / len(units) for u in units})
    c2m = Counter({(-u) % 3 ** r: v for u, v in c2.items()})      # mirror u -> -u
    c1b, _ = syracuse_mod_stats(1, S, steps, r, bits, seed=2)       # independent 3x+1 sample: noise floor
    print(f"  Syracuse^{steps}(N) mod 27, N uniform odd < 2^{bits}, {S} samples:")
    print(f"    TV(3x+1, 3x-1)            = {tv(c1, c2, S):.4f}   (differ: 3x-1 is the mirror image)")
    print(f"    TV(3x+1, mirror of 3x-1)  = {tv(c1, c2m, S):.4f}   (cycle-blind once the sign symmetry is applied)")
    print(f"    TV(3x+1 seed1, 3x+1 seed2)= {tv(c1, c1b, S):.4f}   (sampling noise floor)")
    print(f"    TV(3x+1, uniform on units)= {tv(c1, unif, S):.4f}   (coarse residues are not uniform; Tao's decay is at fine scales)")
    print(f"    mean log-drift per Syracuse step: 3x+1 {dr1:.4f}, 3x-1 {dr2:.4f}; prediction log(3/4) = {math.log(0.75):.4f}")
    res['blindness'] = dict(tv_maps=tv(c1, c2, S), tv_mirror=tv(c1, c2m, S), tv_noise=tv(c1, c1b, S),
                            tv_unif_1=tv(c1, unif, S), drift=(dr1, dr2))

    print("\n(e) sign conjugacy T_{3,1}(-n) = -T_{3,-1}(n):",
          all(((3 * (-n) + 1) // 2 if (-n) % 2 else (-n) // 2) == -((3 * n - 1) // 2 if n % 2 else n // 2) for n in range(-10 ** 5, 10 ** 5)))
    json.dump(res, open(os.path.join(DATA, 'e3_results.json'), 'w'), indent=1, default=str)

    try:
        import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
    except ImportError:
        return
    fig, axes = plt.subplots(1, 3, figsize=(17, 5))
    ax = axes[0]
    xs = [2 ** (8 + i) for i in range(17)]
    for path, lab in ((os.path.join(DATA, 'basins_3x-1.txt'), '3x-1'), (os.path.join(DATA, 'basins_3x5.txt'), '3x+5')):
        for r in load_basins(path):
            if r['kind'] == 'cycle' and r['counts'][-1] > 0:
                ax.loglog(xs[:len(r['counts'])], r['counts'], label=f"{lab} cycle min {r['min']}")
    ax.loglog(xs, xs, 'k:', label='x'); ax.loglog(xs, [x ** 0.84 for x in xs], 'k--', label='x^0.84 (KL lower bound)')
    ax.set_title('Planted cycles: every basin grows linearly'); ax.set_xlabel('x'); ax.set_ylabel('basin count'); ax.legend(fontsize=6)
    ax = axes[1]
    cyc = [t for t in table if t['kind'] == 'cycle' and t['min'] and t['min'] > 0]
    ax.loglog([t['min'] for t in cyc], [t['density'] for t in cyc], 'o', ms=4, label='cycle basins, 3x+d and 5x+1')
    ax.loglog([t['a'] for t in trees], [t['density'] for t in trees], 's', ms=4, label='3x+1 trees pi_a / x')
    aa = [1, 10 ** 4]; ax.loglog(aa, [10 / a for a in aa], 'k--', lw=1, label='10/a')
    ax.set_xlabel('cycle minimum  /  tree root a'); ax.set_ylabel('density at the largest x')
    ax.set_title('Signal amplitude ~ 1/(size of the bad orbit)'); ax.legend(fontsize=7)
    ax = axes[2]
    for t in trees:
        c = t['counts']; ax.loglog([2 ** (8 + i) for i in range(len(c))], c, lw=1, label=f"a={t['a']}")
    ax.loglog(xs + [2 ** 26], [x ** 0.84 for x in xs + [2 ** 26]], 'k--', label='x^0.84')
    ax.set_title('3x+1 trees: linear growth, far above x^0.84'); ax.set_xlabel('x'); ax.legend(fontsize=6, ncol=2)
    fig.tight_layout(); fig.savefig(os.path.join(HERE, 'plots', 'e3_explicit_formula.png'), dpi=130)
    print('wrote plots/e3_explicit_formula.png')


if __name__ == '__main__':
    main()
