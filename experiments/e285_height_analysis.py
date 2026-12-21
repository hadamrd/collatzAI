"""e285: director's orders (17) items 1 and 3: height test and neighbours of 2.

Input: data/e285_height_tables.txt (e283 'single' tables, K = 18, theta = 1/2 and 0.51) for g = 2^m (m = 5, 7, 11, 13;
l = m), g = 2^-1, 2^-5 in Z_3 (l = -1, -5), and neighbours 2 + j 3^k (k = 2..8, j = 1, 2); g = 2 from
data/e283_g2_K18.txt; shell-1 samples data/e283_sample_t{theta}_k{k}.npy (e283 'sample').
Per g: excess e_k = lambda_k/Mbar_k - 1 (k = 10..17), log-fit decay rate k = 13..17, percentile and z-score of
lambda_k among sampled shell-1 generators.  Neighbours: turn-off level = first k >= 3 from which lambda_k(g) stays
away from lambda_k(2) by more than the sample spread (|diff| > 0.5 sd) -- reported with the percentile trace.
Usage: python e285_height_analysis.py
"""
import re, numpy as np

def parse(path, names=None):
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

T = parse('data/e285_height_tables.txt')
T.update({(k[0] if k[0] != '2' else '2', k[1]): v for k, v in parse('data/e283_g2_K18.txt').items() if k[0] == '2'})
samples = {(t, k): np.load(f'data/e283_sample_t{t}_k{k}.npy') for t in (0.5, 0.51) for k in range(2, 18)}

def row(name, t):
    g, tab = T[(name, t)]
    e = {k: tab[k][0]/tab[k][1] - 1 for k in tab}
    ks = np.arange(13, 18); ee = np.array([e[k] for k in ks])
    rate = np.exp(np.polyfit(ks, np.log(np.abs(ee)), 1)[0]) if (np.sign(ee) == np.sign(ee[-1])).all() else float('nan')
    pct = {k: 100*np.mean(samples[(t, k)] <= tab[k][0]) for k in range(2, 18)}
    z = {k: (tab[k][0] - samples[(t, k)].mean())/samples[(t, k)].std() for k in range(2, 18)}
    return g, tab, e, rate, pct, z

for t in (0.5, 0.51):
    print(f"\n=== theta = {t}: height test (excess x1e4 at k = 10, 13, 15, 17; decay rate k = 13..17; percentile / z at k = 13, 15, 17)")
    for name in ['2', '2^5', '2^7', '2^11', '2^13', 'l=-1', 'l=-5']:
        if (name, t) not in T: continue
        g, tab, e, rate, pct, z = row(name, t)
        print(f"{name:6s} " + " ".join(f"{1e4*e[k]:+7.3f}" for k in (10, 13, 15, 17)) + f" | rate {rate:.3f} | "
              + " ".join(f"{pct[k]:5.1f}%/{z[k]:+5.1f}" for k in (13, 15, 17)))
    print(f"--- theta = {t}: neighbours 2 + j 3^k: percentile trace k = 4..17, turn-off level")
    _, tab2, *_ = row('2', t)
    for kk in range(2, 9):
        for j in (1, 2):
            name = f'2+{j}*3^{kk}'
            if (name, t) not in T: continue
            g, tab, e, rate, pct, z = row(name, t)
            sd = {k: samples[(t, k)].std() for k in range(2, 18)}
            far = [k for k in range(3, 18) if abs(tab[k][0] - tab2[k][0]) > 0.5*sd[k]]
            off = next((k for k in range(3, 18) if all(kk2 in far for kk2 in range(k, 18))), None)
            print(f"{name:10s} off={off} | pct " + " ".join(f"{pct[k]:3.0f}" for k in range(4, 18)))
