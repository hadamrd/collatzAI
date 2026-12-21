"""e295: orders 18 item 5 -- pre-registered third-point test of the overlap-locus condition (data/e295_preregistration.txt,
commit ef44279, written before any computation).

Input: data/e295_tables.txt = e283 'single' tables, theta = 0.51, K = 18, one generator per run (K = 18 OOM rule), for
E1, D2 (certified controls), R1b, D4, R5 (prediction targets), W (weak root), B (half-spin point), two random shell-1
units (seed 295); g = 2 from data/e283_g2_K18.txt; shell-1 samples data/e283_sample_t0.51_k{k}.npy.
Also re-checks each generator's defining relation mod 3^19 (wrong variant: the relation at g = 2 must fail).
Evaluates P1-P4 exactly as pre-registered.
Usage: python e295_third_point.py gen   -> prints the generator list (name residue)
       python e295_third_point.py       -> analysis
"""
import sys, re, numpy as np, random
from scipy.stats import spearmanr
M = 3**19
random.seed(295); rnd = []
while len(rnd) < 2:
    g = random.randrange(2, M, 3)
    if g % 9 != 8: rnd.append(g)
G = {'E1': 424491824, 'D2': 2433713, 'R1b': 495407720, 'D4': 243646589, 'R5': 112142561, 'W': 841738505,
     'B': 71316464, 'rand1': rnd[0], 'rand2': rnd[1]}
TC = {'E1': 0.519891, 'D2': 0.506343, 'R1b': 0.506557, 'D4': 0.505060, 'R5': 0.504510, 'W': 0.500006}
PAIRS = {'E1': ((1,2,2),(3,1,1)), 'D2': ((1,3,2),(3,2,1)), 'R1b': ((1,2,1,2),(3,1,1,1)), 'D4': ((1,4,1),(3,1,2)),
         'R5': ((1,1,4),(3,2,1)), 'W': ((1,4,2,4),(5,3,2,1))}
def cen(w, g):
    h = pow(g, -1, M); S = 0; c = 0
    for i, a in enumerate(w): S += a; c += 3**i * pow(h, S, M)
    return c % M
if len(sys.argv) > 1 and sys.argv[1] == 'gen':
    for k, g in G.items(): print(k, g)
    sys.exit()
print("defining relations mod 3^19 (c_u - c_v at g; must be 0) and wrong variant at g = 2 (must be nonzero):")
for k, (u, v) in PAIRS.items():
    print(f"  {k:4s} {(cen(u, G[k]) - cen(v, G[k])) % M:>12d}   at g=2: {(cen(u, 2) - cen(v, 2)) % M}")
print(f"  B: B^3-2B^2-3 mod 3^19 = {(G['B']**3 - 2*G['B']**2 - 3) % M}")

def parse(path):
    out = {}; cur = None
    for line in open(path):
        m = re.match(r'# g=(\d+) theta=([\d.]+)', line)
        if m: cur = {}; out[(int(m.group(1)), float(m.group(2)))] = cur; continue
        p = line.split()
        if cur is not None and len(p) == 7 and p[0].isdigit(): cur[int(p[0])] = (float(p[3]), float(p[4]))
    return out
T = parse('data/e295_tables.txt'); T.update(parse('data/e283_g2_K18.txt'))
th = 0.51; G2 = dict(G); G2['g=2'] = 2
samp = {k: np.load(f'data/e283_sample_t{th}_k{k}.npy') for k in range(14, 18)}
res = {}
print(f"\ntheta = {th}:  gm lambda_14..17, excess e_k = lambda/Mbar - 1 (k = 14..17), z(lambda_17) vs {len(samp[17])} samples")
for k, g in G2.items():
    t = T[(g, th)]
    lam = np.array([t[j][0] for j in range(14, 18)]); Mb = np.array([t[j][1] for j in range(14, 18)])
    gm = float(np.exp(np.log(lam).mean())); e = lam/Mb - 1
    z = (lam[-1] - samp[17].mean())/samp[17].std()
    res[k] = (gm, e, z)
    print(f"  {k:6s} gm={gm:.5f}  e=" + " ".join(f"{x:+.2e}" for x in e) + f"  z17={z:+8.1f}")
P = lambda b: "PASS" if b else "FAIL"
p1a = sum(res[k][0] > 1 for k in ('R1b', 'D4', 'R5')); p1b = all(res[k][2] > 5 for k in ('R1b', 'D4', 'R5'))
print(f"\nP1 third point: #(gm>1) among R1b,D4,R5 = {p1a} (need >=2), all z17>5: {p1b}  -> {P(p1a >= 2 and p1b)}")
p2 = res['B'][0] < 1 and all(res['B'][2] < res[k][2] for k in ('R1b', 'D4', 'R5'))
print(f"P2 B not exceptional: gm(B)={res['B'][0]:.5f}, z17(B)={res['B'][2]:+.1f}  -> {P(p2)}")
print(f"P3 weak root excess > 0 at k=14..17: {P(all(res['W'][1] > 0))}")
names = list(TC); rho = spearmanr([TC[k] for k in names], [res[k][1][-1] for k in names]).correlation
print(f"P4 Spearman(theta_c, e_17) over {names} = {rho:.3f} (need >= 0.6) -> {P(rho >= 0.6)}")
ok = all(res[k][0] < 1 and abs(res[k][2]) < 4 for k in ('rand1', 'rand2'))
print(f"controls subcritical with |z17|<4: {ok}  -> test {'valid' if ok else 'VOID'}")
