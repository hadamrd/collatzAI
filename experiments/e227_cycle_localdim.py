"""e227 (Track X): local dimensions of mu_theta on Z_3 at cycle points vs non-cycle points.
mu = law of Y = sum_i 3^i 2^{-(a_1+..+a_{i+1})}, P(a) = (1-th) th^{a-1};  phi_a(y) = 2^{-a}(3y+1).
Exact level-n law nu_n on Z/3^n by the growing-level recursion
    nu_n(x) = sum_a p_a nu_{n-1}(u)  over  x = 2^{-a}(1+3u) mod 3^n,  u mod 3^{n-1}
(Y mod 3^n depends on Y' mod 3^{n-1} only; same recursion as e226 with h = 2^{-1}).  Letters a <= A.
Reports, per level n: nu_n at test points, increments D_n = log_3(nu_n/nu_{n+1}), argmax of nu_n,
and the L^q sums.  usage: e227_cycle_localdim.py theta N [A]"""
import sys, itertools, random
from fractions import Fraction as Fr
import numpy as np

th = float(sys.argv[1]); N = int(sys.argv[2]); A = int(sys.argv[3]) if len(sys.argv) > 3 else 80
L3 = np.log(3.0)
p = [(1 - th) * th ** (a - 1) for a in range(1, A + 1)]

# ---------- cycle points: fixed points of phi_w, w = (w1..wk), phi_w = phi_w1 o ... o phi_wk ----------
def affine(w):                      # phi_w(y) = m*y + c as Fractions
    m, c = Fr(1), Fr(0)
    for a in reversed(w):           # apply w_k first
        m, c = Fr(3, 2 ** a) * m, Fr(3, 2 ** a) * c + Fr(1, 2 ** a)
    return m, c
def fixpt(w):
    m, c = affine(w); x = c / (1 - m)
    assert m * x + c == x           # exact check phi_w(x) = x
    return x
def primitive(w):
    k = len(w); return all(w != w[d:] + w[:d] for d in range(1, k) if k % d == 0)
def Pw(w): return float(np.prod([(1 - th) * th ** (a - 1) for a in w]))
def pred(w): return -np.log(Pw(w)) / (len(w) * L3)

cyc = {}                            # point -> (word, predicted)
words = [w for k in (1, 2, 3) for w in itertools.product(range(1, 5), repeat=k) if primitive(w)]
words += [(1, 2), (2, 1)]           # -5 cycle (already in), -17 cycle below
w17 = (4, 1, 1, 2, 1, 1, 1)         # T-orbit -17 -> -25 -> -37 -> -55 -> -41 -> -61 -> -91 -> -17, valuations reversed
words += [w17[d:] + w17[:d] for d in range(7)]
for w in words:
    x = fixpt(w)
    if x in cyc and cyc[x][0] != w:
        # different primitive words with the same fixed point would be a surprise: record it
        print("SAME FIXED POINT", x, cyc[x][0], w)
    cyc.setdefault(x, (w, pred(w)))
assert Fr(-1) in cyc and Fr(1) in cyc and Fr(1, 5) in cyc and Fr(-5) in cyc and Fr(-7) in cyc and Fr(-17) in cyc
# distinctness of primitive fixed points up to length 6, letters <= 4 (rotation classes give distinct points)
seen = {}
for k in range(1, 7):
    for w in itertools.product(range(1, 5), repeat=k):
        if primitive(w):
            x = fixpt(w)
            assert x not in seen, (x, seen.get(x), w)
            seen[x] = w
print(f"# {len(seen)} primitive words (len<=6, letters<=4): all fixed points distinct (exact Fractions)")

# ---------- non-cycle test points ----------
def phi(a, x): return (3 * x + 1) / Fr(2 ** a)
noncyc = {"2/7": Fr(2, 7), "1/2": Fr(1, 2), "1/4": Fr(1, 4), "2": Fr(2), "7": Fr(7), "5": Fr(5), "1/7": Fr(1, 7),
          "-1/2=phi2(-1)": phi(2, Fr(-1)), "-1/4=phi3(-1)": phi(3, Fr(-1)), "-1/8=phi4(-1)": phi(4, Fr(-1)),
          "1/8=phi1phi3(-1)": phi(1, phi(3, Fr(-1))), "-7/4=phi3(-5)": phi(3, Fr(-5)),
          "-5/2=phi3(-7)": phi(3, Fr(-7))}
for nm, x in noncyc.items():
    assert x not in seen, nm
M = 3 ** N
def res(x): return (x.numerator * pow(x.denominator, -1, M)) % M
# deterministic non-periodic coding: letter 1 except letter 2 at square positions (upper dim <= alpha_1, PROVED)
letters = [2 if int(round(np.sqrt(i))) ** 2 == i else 1 for i in range(1, N + 1)]
y = 0
for a in reversed(letters): y = (pow(2, -a, M) * (1 + 3 * y)) % M
special = {"sq-coding": y}
rng = random.Random(227)
rand = []
while len(rand) < 50:
    r = rng.randrange(M)
    if r % 3: rand.append(r)

pts = [(f"cyc {x}", res(x), cyc[x][1], cyc[x][0]) for x in cyc]
pts += [(f"non {nm}", res(x), None, None) for nm, x in noncyc.items()]
pts += [(f"spc {nm}", r, None, None) for nm, r in special.items()]
pts += [(f"rnd {i}", r, None, None) for i, r in enumerate(rand)]
res_arr = np.array([r for _, r, _, _ in pts], dtype=np.int64)

qs = [1.5, 2, 3, 4, 6, 8, 12, 20, 40]
law = np.array([1.0]); vals = np.zeros((N + 1, len(pts))); lq = np.zeros((N + 1, len(qs)))
amax = []
for n in range(1, N + 1):
    Mn = 3 ** n; idx = np.arange(3 ** (n - 1), dtype=np.int64); new = np.zeros(Mn)
    base = (1 + 3 * idx) % Mn
    for a in range(1, A + 1):
        new += np.bincount((pow(2, -a, Mn) * base) % Mn, weights=p[a - 1] * law, minlength=Mn)
    law = new
    vals[n] = law[res_arr % Mn]
    lq[n] = [np.sum(law ** q) for q in qs]
    j = int(np.argmax(law)); amax.append((n, j, j == (Mn - 1), law[j], float(law.sum())))
print(f"# theta={th} N={N} A={A}  total mass at N = {law.sum():.15f}")
print("# argmax of nu_n: (n, argmax residue, == -1 mod 3^n?, max mass)")
for n, j, ism1, mx, tot in amax: print(f"  n={n:2d} argmax={j} is_-1={ism1} max={mx:.4e}")
# second-highest local maximum outside the -1 ball of radius 3^-6 at level N
far = law.copy(); r1 = (M - 1) % (3 ** 6); far[np.arange(M) % (3 ** 6) == r1] = 0
j2 = int(np.argmax(far)); nm2 = [t[0] for t in pts if t[1] == j2]
print(f"# max outside B(-1,3^-6) at n=N: residue {j2} {nm2}, mass {far[j2]:.4e}, 3^N*mass={far[j2]*M:.3f}")
c1 = [i for i, t in enumerate(pts) if t[0] == "cyc -1"][0]; c2 = [i for i, t in enumerate(pts) if t[0].startswith("non -1/2")][0]
print(f"# halving identity nu_n(-1/2) = theta nu_n(-1): max_n |ratio - theta| = {np.max(np.abs(vals[1:, c2] / vals[1:, c1] - th)):.2e}")

def obs(col, L):                     # period-correct window: log_3(nu_{N-L}/nu_N)/L = mean of the last L increments
    v = vals[:, col]
    return np.log(v[N - L] / v[N]) / (L * L3), np.log(v[N - 1] / v[N]) / L3, np.log(v[N]) / (-N * L3)
rows = []
for c, (nm, r, pr, w) in enumerate(pts):
    m, last, sN = obs(c, 7 if (w and len(w) == 7) else 6); rows.append((nm, w, pr, m, last, sN, vals[N, c] * M))
rnd = np.array([r[3] for r in rows if r[0].startswith("rnd")])
print(f"# random units (50): mean D = {rnd.mean():.4f}, min {rnd.min():.4f}, max {rnd.max():.4f}, sd {rnd.std():.4f}")
print("# point | word | predicted alpha_w | window slope (L=7 for |w|=7 else 6) | last D | s_N | 3^N nu_N")
for nm, w, pr, m, last, sN, dens in rows:
    if nm.startswith("rnd"): continue
    ws = "".join(map(str, w)) if w else "-"
    prs = f"{pr:.4f}" if pr is not None else "  -   "
    print(f"  {nm:24s} {ws:8s} {prs}  {m:.4f}  {last:.4f}  {sN:.4f}  {dens:.4e}")
print("# per-level increments D_n at main points")
for nm in ("cyc -1", "cyc 1", "cyc 1/5", "cyc -5", "cyc -7", "cyc -17", "cyc 1/13",
           "non -1/2=phi2(-1)", "non 1/2", "non 2/7", "spc sq-coding", "rnd 0"):
    c = [i for i, t in enumerate(pts) if t[0] == nm][0]; v = vals[:, c]
    print(f"  {nm:20s}", " ".join(f"{np.log(v[n]/v[n+1])/L3:.3f}" for n in range(4, N)))
print("# L^q: q | tau_n = log sum nu_n^q/(-n log3) at n=N | increment tau at n=N | min(q-1, T(q)) | T(q)/q | alpha_1")
T = lambda q: -np.log((1 - th) ** q / (1 - th ** q)) / L3
for k, q in enumerate(qs):
    tN = np.log(lq[N, k]) / (-N * L3); inc = np.log(lq[N - 1, k] / lq[N, k]) / L3
    print(f"  q={q:5.1f} tau_N={tN:.4f} inc={inc:.4f} min(q-1,T)={min(q-1, T(q)):.4f} "
          f"inc/q={inc/q:.4f} T/q={T(q)/q:.4f} alpha_1={-np.log(1-th)/L3:.4f}")
