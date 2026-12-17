"""Exp 27: the KL system as a game. lambda_k = min over lift-selection policies sigma of the linear threshold
lambda_sigma. Extract the optimal policy sigma* (argmin lift of the saved KL eigenvector c) and look for structure.
Cheap: k <= 12 (59,049 states), a few power iterations."""
import sys, os, math, json
import numpy as np
sys.stdout.reconfigure(encoding='utf-8')
sys.path.insert(0, '.')
from e11_kl_powerit import build, ALPHA
from e13_stationary_density import stationary
HERE = os.path.dirname(os.path.abspath(__file__))
rows = json.load(open('data/e11_kl_2_11.json')) + json.load(open('data/e11_kl_12_16.json'))
LAM = {r['k']: r['lam_cert'] for r in rows}

def digits(v, k):
    return [(v // 3 ** i) % 3 for i in range(k)]

def analyse(k, show=False):
    lam = LAM[k]; S = build(k); c = np.load(f'data/e11_c_k{k}.npy'); n = S['n']
    L = S['lifts']; cl = c[L]                         # 3 x nk1
    sig = cl.argmin(0); srt = np.sort(cl, 0)
    gap = (srt[1] - srt[0]) / srt[0]
    # stationary density at same lambda, same indexing ((y-2)/3)
    d, _ = stationary(k, lam); sd = d[L].argmin(0)
    d2, _ = stationary(k, 2.0); sd2 = d2[L].argmin(0)
    # policy matrix (as maps) and left Perron vector
    tgt4 = S['idx4']; w2, w8 = lam ** (ALPHA - 2), lam ** (ALPHA - 1)
    ch = L[sig, np.arange(L.shape[1])]               # chosen lift index for each aux
    mu = np.ones(n) / n
    for it in range(5000):
        new = np.zeros(n)
        np.add.at(new, tgt4, lam ** -2 * mu)
        np.add.at(new, ch[S['aux2']], w2 * mu[S['sel2']])
        np.add.at(new, ch[S['aux8']], w8 * mu[S['sel8']])
        s = new.sum(); new /= s
        if np.abs(new - mu).sum() < 1e-13: mu = new; break
        mu = new
    PR = 1 / (n * (mu ** 2).sum()); H = -(mu[mu > 0] * np.log(mu[mu > 0])).sum() / math.log(n)
    used = np.zeros(n, bool); used[ch[S['aux2']]] = True; used[ch[S['aux8']]] = True
    # which aux classes are actually targets?
    tg = np.zeros(L.shape[1], bool); tg[S['aux2']] = True; tg[S['aux8']] = True
    print(f"k={k} lam={lam:.6f} perron={s:.9f} | digit freq {np.bincount(sig[tg], minlength=3) / tg.sum()} | "
          f"agree argmin d(lam) {np.mean(sig[tg] == sd[tg]):.3f}  d(2) {np.mean(sig[tg] == sd2[tg]):.3f} | "
          f"median rel gap {np.median(gap[tg]):.3f} | mu: PR {PR:.4f} H/Hmax {H:.4f} | targets {tg.mean():.3f}")
    # digit dependence: mutual information between sigma and single digits of m' (base 3, m' = 3j+2)
    mp = 3 * np.arange(L.shape[1]) + 2
    out = []
    for i in range(1, k - 1):
        dg = (mp // 3 ** i) % 3
        J = np.zeros((3, 3))
        np.add.at(J, (dg[tg], sig[tg]), 1); J /= J.sum()
        px, py = J.sum(1, keepdims=True), J.sum(0, keepdims=True)
        mi = (J[J > 0] * np.log2(J[J > 0] / (px @ py)[J > 0])).sum()
        out.append(f"{mi:.3f}")
    print("   MI(sigma; digit_i of m'), i=1..k-2 (bits):", " ".join(out))
    if show:
        for j in np.nonzero(tg)[0]:
            print("    m'=", "".join(map(str, digits(int(mp[j]), k - 1)[::-1])), " sigma=", sig[j],
                  " c lifts:", np.round(cl[:, j] / cl[:, j].min(), 3))
    return sig, tg, mu

for k in (4,):
    analyse(k, show=True)
for k in range(5, 13):
    analyse(k)
