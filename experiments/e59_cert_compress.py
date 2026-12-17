"""e59_cert_compress.py m...  --  how compressible are the exact covering certificates? (ideas I20)

For the exact eigen-chain tables V_j (j < p) of the memory-m game (certs/cover_m{m}.npz, from e58), on unit
residues s (3 does not divide s):
  1. R2_low(d):  fraction of Var(V) explained by s mod 3^d       (the d LOWEST 3-adic digits of the state)
  2. R2_high(d): fraction explained by s // 3^(m-d)              (the d HIGHEST known digits)
  3. top-digit sensitivity: |V(s) - V(s + t 3^(m-1))|, t = 1, 2  (flip the most significant known digit)
  4. phase structure: V_{j+1} - V_j as a function of s (is a phase step a near-constant shift?)
All numbers are exact statistics of the stored tables (VERIFIED); the interpretation is INFERENCE.
"""
import sys
import numpy as np


def r2(V, key, nkeys):
    cnt = np.bincount(key, minlength=nkeys)
    mean = np.bincount(key, weights=V, minlength=nkeys) / np.maximum(cnt, 1)
    return 1.0 - ((V - mean[key]) ** 2).mean() / V.var()


for m in map(int, sys.argv[1:]):
    z = np.load(f"certs/cover_m{m}.npz")
    p, c, chain = int(z["p"]), int(z["c"]), z["chain"].astype(float)
    M = 3 ** m
    s = np.arange(M)
    unit = s % 3 != 0
    S = s[unit]
    print(f"\n=== m = {m}: v_m = {c}/{p}, tables {chain.shape}, values {int(chain.min())}..{int(chain.max())}")
    low = np.zeros(m + 1)
    high = np.zeros(m + 1)
    for j in range(p):
        V = chain[j][unit]
        for d in range(1, m + 1):
            low[d] += r2(V, S % 3 ** d, 3 ** d) / p
            high[d] += r2(V, S // 3 ** (m - d), 3 ** d) / p
    print("R2 by lowest d digits :", " ".join(f"{low[d]:.3f}" for d in range(1, m + 1)))
    print("R2 by highest d digits:", " ".join(f"{high[d]:.3f}" for d in range(1, m + 1)))
    for t in (1, 2):
        diffs = np.concatenate([np.abs(chain[j][unit] - chain[j][(S + t * 3 ** (m - 1)) % M]) for j in range(p)])
        h = np.bincount(diffs.astype(int))
        print(f"|V(s) - V(s + {t}*3^(m-1))| histogram:", {k: round(v / diffs.size, 4) for k, v in enumerate(h) if v})
    steps = []
    for j in range(p):
        nxt = chain[(j + 1) % p] + (c if j + 1 == p else 0)
        d = (nxt - chain[j])[unit]
        steps.append(d)
        vals, cnts = np.unique(d, return_counts=True)
        top = sorted(zip(cnts, vals), reverse=True)[:4]
        print(f"phase {j}->{(j + 1) % p}: V_next - V_j mean {d.mean():.3f} sd {d.std():.3f}; most common",
              [(int(v), round(n / d.size, 3)) for n, v in top])

# 5. additive local potentials: V_j(s) ~ const + sum_i g_i(digits i..i+w-1 of s), least squares (VERIFIED fit stats)
def window_design(S, m, w):
    digs = np.stack([(S // 3 ** i) % 3 for i in range(m)], axis=1)
    cols = [np.ones(len(S))]
    for i in range(m - w + 1):
        code = np.zeros(len(S), dtype=int)
        for t in range(w):
            code = code * 3 + digs[:, i + t]
        onehot = np.zeros((len(S), 3 ** w))
        onehot[np.arange(len(S)), code] = 1.0
        cols.append(onehot[:, 1:])  # drop one level per block (identifiability)
    return np.column_stack(cols)


print("\n=== additive window potentials: R2 and max|residual| of the least-squares fit, phase 0 table")
for m in map(int, sys.argv[1:]):
    z = np.load(f"certs/cover_m{m}.npz")
    V = z["chain"][0].astype(float)
    S = np.arange(3 ** m)
    S = S[S % 3 != 0]
    V = V[S]
    row = []
    for w in (1, 2, 3, 4):
        if w > m:
            break
        X = window_design(S, m, w)
        coef, *_ = np.linalg.lstsq(X, V, rcond=None)
        res = V - X @ coef
        row.append(f"w={w}: {X.shape[1]} params, R2 {1 - res.var() / V.var():.3f}, max|res| {np.abs(res).max():.2f}, "
                   f"rounded-exact {np.mean(np.round(X @ coef) == V):.3f}")
    print(f"m={m} ({len(S)} states):\n  " + "\n  ".join(row))

# 6. same test in Zech coordinates: s = 2^e mod 3^m, e in Z/(2*3^(m-1)) = Z/2 x Z/3^(m-1) (CRT); features: parity
#    of e plus additive windows over the base-3 digits of (e mod 3^(m-1)).  (I18: covering = tropical iteration of
#    the 3-adic Zech log, so these are the "natural" coordinates.)
print("\n=== additive window potentials in Zech coordinates (phase 0 table)")
for m in map(int, sys.argv[1:]):
    M = 3 ** m
    order = 2 * 3 ** (m - 1)
    e_of = np.zeros(M, dtype=np.int64)
    x = 1
    for e in range(order):
        e_of[x] = e
        x = 2 * x % M
    V = np.load(f"certs/cover_m{m}.npz")["chain"][0].astype(float)
    S = np.arange(M)
    S = S[S % 3 != 0]
    E = e_of[S]
    V = V[S]
    E3 = E % 3 ** (m - 1)
    row = []
    for w in (1, 2, 3, 4):
        if w > m - 1:
            break
        X = np.column_stack([window_design(E3, m - 1, w), (E % 2).astype(float)])
        coef, *_ = np.linalg.lstsq(X, V, rcond=None)
        res = V - X @ coef
        row.append(f"w={w}: {X.shape[1]} params, R2 {1 - res.var() / V.var():.3f}, max|res| {np.abs(res).max():.2f}, "
                   f"rounded-exact {np.mean(np.round(X @ coef) == V):.3f}")
    print(f"m={m}:\n  " + "\n  ".join(row))
