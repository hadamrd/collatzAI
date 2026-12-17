"""Exp 56: EXACT max-plus eigenvalue v_m of the Zech-form covering operator (e55; letters a <= 12).
Relative value iteration on integers is eventually periodic: if normalized V repeats after p steps with total shift c,
then F^p V = V + c exactly, so v_m = c/p exactly (both an upper certificate and, by monotonicity, the exact growth rate).
Usage: python e56_exact_value.py m [maxit]"""
import sys, hashlib
import numpy as np
from e55_zech_game import zech, F

m = int(sys.argv[1]); maxit = int(sys.argv[2]) if len(sys.argv) > 2 else 3000
Z = zech(m)
V = np.zeros(2 * 3 ** (m - 1), dtype=np.int32); cum = 0; seen = {}
for it in range(maxit):
    key = hashlib.sha1(V.tobytes()).digest()
    if key in seen:
        it0, cum0 = seen[key]; p, c = it - it0, cum - cum0
        W = V.copy()
        for _ in range(p): W = F(W, Z, m)
        assert (W == V + c).all()                  # exact re-check: F^p V = V + c
        q = 1.641794120772480 + 1.7437 / np.sqrt(m)
        print(f"m={m}: exact v_m = {c}/{p} = {c/p:.5f}  (found at it={it}; range V={V.max()}) ; "
              f"(v-eta*)sqrt(m) = {(c/p-1.641794120772480)*np.sqrt(m):.4f} ; closed-form prediction {q:.4f}", flush=True)
        np.save(f"certs/zech_m{m}_eigV.npy", V)
        break
    seen[key] = (it, cum)
    W = F(V, Z, m); mn = int(W.min()); cum += mn; V = W - mn
else:
    print(f"m={m}: no period within {maxit}")
