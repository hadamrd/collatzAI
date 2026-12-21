"""e298: orders 19 item G -- is {g : sup Q_n(g) < inf} invariant under g -> g^-1, g^5, 4g (Haar-preserving on 2 + 3Z_3)?

Uses the exhaustive shell-1 table data/e293_S_t{theta}_K12.npy (S[:, j-2] = sum_{k=2}^{j} log lambda_k, Q_K depends on
g mod 3^K).  Late statistic T(g) = sum_{k=7}^{11} log lambda_k (the clean growth statistic of overlap_locus.md §3).
Probes: (a) corr(T(g), T(phi g)) over all shell-1 residues with phi(g) in shell 1 (control: corr(T(g), T(sigma g)) for a
random permutation sigma = 0); (b) the late-bad set {T >= 0} vs its image; (c) decisive: phi(E1), phi(D2), phi(R1b)
(certified unbounded at theta = 0.51 for E1, D2, R1b) -- must be late-bad if B is phi-invariant.
Usage: python e298_invariance.py [THETA]
"""
import sys, numpy as np
th = sys.argv[1] if len(sys.argv) > 1 else '0.51'
K = 12; MK = 3**K
gs = np.array([g for g in range(2, MK, 3) if g % 9 != 8], dtype=np.int64)
S = np.load(f'data/e293_S_t{th}_K{K}.npy'); T = S[:, 9] - S[:, 4]
idx = {int(g): i for i, g in enumerate(gs)}
maps = {'g^-1': lambda g: pow(int(g), -1, MK), 'g^5': lambda g: pow(int(g), 5, MK), '4g': lambda g: 4*int(g) % MK,
        'g^7': lambda g: pow(int(g), 7, MK), '-g/(1+... ) ctrl: g+3^6': lambda g: (int(g) + 3**6) % MK}
rng = np.random.default_rng(0); perm = rng.permutation(len(gs))
print(f"theta={th}: {len(gs)} shell-1 residues mod 3^{K}; late-bad {int((T >= 0).sum())}")
print(f"  control random permutation: corr {np.corrcoef(T, T[perm])[0,1]:+.4f}")
for name, f in maps.items():
    im = np.array([idx.get(f(g), -1) for g in gs]); ok = im >= 0
    c = np.corrcoef(T[ok], T[im[ok]])[0, 1]
    bad = (T >= 0) & ok; both = int((T[im[bad]] >= 0).sum())
    print(f"  {name:22s}: shell-1 kept {ok.mean():.3f}  corr(T, T o phi) {c:+.4f}   late-bad mapped to late-bad: {both}/{int(bad.sum())}")
pts = {'E1': 424491824, 'D2': 2433713, 'R1b': 495407720}
print("\ndecisive: T at the certified-unbounded points and their images (late-bad iff T >= 0; typical T ~ -0.135)")
for p, r in pts.items():
    row = [f"{p}: T={T[idx[r % MK]]:+.3f}"]
    for name, f in list(maps.items())[:4]:
        j = idx.get(f(r % MK), None)
        row.append(f"{name}: {'off-shell' if j is None else f'{T[j]:+.3f}'}")
    print("  " + "   ".join(row))
