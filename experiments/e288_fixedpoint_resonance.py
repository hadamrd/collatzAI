"""e288: what singles out g = 2?  Two pre-registered fixed-point hypotheses, tested on layer tables.

Dominant letter a has branch map z -> 1 + 3 g^{-a} z on z = 1+3Y; its fixed point is z*_a = g^a/(g^a - 3).
  H*  : g = 2 is special because z*_1 is an integer point (Y*_1 = 1/(g-3) = -1, the -1 <-> -2 cycle).
        Test generators g = 3 + 1/m (Y*_1 = m): 11/4, 16/5, 25/8 (31/10 is = 1 mod 3, excluded).
  H*2 : g = 2 is special because z*_1 and z*_2 differ by a power of the twist:  (z*_1/z*_2)^2 = g^{2m}.
        With r = g(g-3)/(g^2-3) this is r^2 = g^{2m}; over Q only g = 2 (m = 1).  3-adic algebraic solutions in
        the class g = 2 mod 3 (Hensel):  A: g^2+g-3 = 0 (m = 2),  B: g^3-2g^2-3 = 0 (m = -1); both shell 1.
Prediction under either hypothesis: persistent positive excess lambda_k/Mbar_k - 1 like g = 2 (+8.8e-4 at k = 17,
z = +17).  Null: typical (|excess| <~ 3e-4 by k = 12, z = O(1)).
Inputs: data/e288_fixedpoint_tables.txt, data/e288_resonant_tables.txt (e283 'single', K = 18, theta = .5, .51),
data/e283_g2_K18.txt and the shell-1 samples data/e283_sample_t{theta}_k{k}.npy.
Also checks the defining relations of A and B mod 3^19 (controls: g = 2 satisfies m = 1, A/B fail m = 1).
Usage: python e288_fixedpoint_resonance.py
"""
import re, numpy as np

def parse(path):
    out = {}; cur = None; name = None
    for line in open(path):
        if line.startswith('## '): name = line[3:].strip(); continue
        m = re.match(r'# g=(\d+) theta=([\d.]+)', line)
        if m:
            g, t = int(m.group(1)), float(m.group(2)); cur = {}
            out[(name if name else str(g), t)] = (g, cur); continue
        p = line.split()
        if cur is not None and len(p) == 7 and p[0].isdigit():
            cur[int(p[0])] = (float(p[3]), float(p[4]))
    return out

M = 3**19
def rel(g):
    r = g*(g-3)*pow((g*g-3) % M, -1, M) % M
    return [m for m in range(-3, 4) if r*r % M == pow(g, 2*m, M)]

T = {}
for f in ('data/e288_fixedpoint_tables.txt', 'data/e288_resonant_tables.txt', 'data/e288_prereg_tables.txt'): T.update(parse(f))
T.update({k: v for k, v in parse('data/e283_g2_K18.txt').items() if k[0] == '2'})
S = {(t, k): np.load(f'data/e283_sample_t{t}_k{k}.npy') for t in (0.5, 0.51) for k in range(2, 18)}
for t in (0.5, 0.51):
    print(f"\n=== theta = {t}:  excess x1e4 at k = 10,13,15,17 | z-score at k = 13,15,17 | percentile k = 17 | twist relations m")
    for name in ['2', '11/4', '16/5', '25/8', 'A_m2', 'B_m-1'] + sorted(n for n, _ in T if n[0] in 'CD'):
        if (name, t) not in T: continue
        g, tab = T[(name, t)]
        e = {k: tab[k][0]/tab[k][1] - 1 for k in tab}
        z = {k: (tab[k][0] - S[(t, k)].mean())/S[(t, k)].std() for k in range(2, 18)}
        pct = 100*np.mean(S[(t, 17)] <= tab[17][0])
        print(f"{name:7s} " + ' '.join(f"{1e4*e[k]:+7.2f}" for k in (10, 13, 15, 17)) + " | "
              + ' '.join(f"{z[k]:+6.1f}" for k in (13, 15, 17)) + f" | {pct:5.1f}% | m in {rel(g)}  (n_samples k17 = {len(S[(t,17)])})")
