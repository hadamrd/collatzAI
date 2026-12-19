"""e204 (GC attack B), part 3: (a) does any small multiplier s beat s = 1 in the giant-triangle family;
(b) local perturbation search around the family argmax (xi + u 3^t); (c) local decay rate vs the
large-deviation prediction I(theta) = KL(Geom(theta_dyn) || Geom(theta)), theta_dyn = 1 - 1/log2(3).
usage: python e204_gcB_family2.py theta j1,j2,... [--s] [--perturb J]"""
import sys, math, random
from e204_gcB_family import chi_path, LOG23

def I_rate(theta):
    td = 1 - 1 / LOG23
    return math.log((1 - td) / (1 - theta)) + (LOG23 - 1) * math.log(td / theta)

def fam(theta, j, D, s=1):
    r = int(math.floor(j * LOG23 - math.log2(s))) - D
    xi = (s * pow(2, r, 3 ** j)) % 3 ** j
    return xi, abs(chi_path(theta, j, xi)[0])

theta = float(sys.argv[1]); js = [int(t) for t in sys.argv[2].split(",")]
print(f"theta={theta}  predicted rate I = {I_rate(theta):.5f}")
prev = None
for j in js:
    best = max((fam(theta, j, D)[1], D) for D in range(0, 16))
    line = f"j={j:4d} s=1: max {best[0]:.6e} at D={best[1]}"
    if prev:
        line += f"  local rate {-math.log(best[0]/prev[1])/(j-prev[0]):.5f}"
    prev = (j, best[0])
    if "--s" in sys.argv:
        for s in (5, 7, 11, 13, 17, 19, 23, 25, 29, 31, 35, 37, 41):
            bs = max((fam(theta, j, D, s)[1], D) for D in range(-2, 14))
            line += f" | s={s}:{bs[0]:.2e}"
    print(line, flush=True)
if "--perturb" in sys.argv:
    J = int(sys.argv[sys.argv.index("--perturb") + 1])
    b0 = max((fam(theta, J, D)[1], fam(theta, J, D)[0], D) for D in range(0, 16))   # (value, xi, D)
    v0 = b0[0]; xi0 = b0[1]
    print(f"perturb at j={J}: base |chi|={v0:.6e} (D={b0[2]})")
    rng = random.Random(3); bestv = v0; bestx = xi0
    for t in range(0, J):
        for u in (1, -1, 2, -2):
            x = (xi0 + u * 3 ** t) % 3 ** J
            if x % 3 == 0: continue
            v = abs(chi_path(theta, J, x)[0])
            if v > bestv: bestv, bestx = v, x
    print(f"  best single-digit perturbation: {bestv:.6e}  ({'IMPROVES' if bestv > v0*(1+1e-9) else 'no improvement'})")
    # random restarts of greedy hill-climb from random xi
    for trial in range(3):
        x = rng.randrange(1, 3 ** J)
        while x % 3 == 0: x = rng.randrange(1, 3 ** J)
        v = abs(chi_path(theta, J, x)[0])
        for sweep in range(2):
            for t in range(J):
                for u in (1, 2):
                    y = (x + u * 3 ** t) % 3 ** J
                    if y % 3 == 0: continue
                    w = abs(chi_path(theta, J, y)[0])
                    if w > v: x, v = y, w
        print(f"  hill-climb {trial}: {v:.6e}  (family {v0:.6e})", flush=True)
