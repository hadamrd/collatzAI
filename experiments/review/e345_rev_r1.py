import sys, numpy as np
fn = sys.argv[1]
d = np.load(fn); K = int(d['K']); base = d['base']; F1 = d['F1']
print(fn, 'K', K, 'F1', F1.shape, 'base max', base.max(), 'theta', float(d['theta']))
MK = 3 ** K; dl = -np.ones(MK, np.int64); p = 1
for j in range(3 ** (K - 1)):
    dl[p] = j; p = p * 4 % MK
m = dl[(-base) % MK]; assert (m >= 0).all()
print('unique m', len(np.unique(m)), 'of', len(m))
# dependency: is F1[:,c] constant on classes m mod 3^j ?
for c in range(1, F1.shape[1]):
    out = []
    for j in (c - 1, c, c + 1):
        if j < 0 or j > K - 1: continue
        M = 3 ** j; key = m % M
        mx = np.full(M, -np.inf); mn = np.full(M, np.inf)
        np.maximum.at(mx, key, F1[:, c]); np.minimum.at(mn, key, F1[:, c])
        out.append(f"j={j}: spread {np.max(mx - mn):.2e}")
    print(' col', c, ' '.join(out))
