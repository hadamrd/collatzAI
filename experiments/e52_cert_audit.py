"""Exp 52: independent checks requested by the audit of Prop 28'/28''' (e49/e50).
(1) Step inequality against EXACT Lmin tables (e48):  U_n <= F(U_{n-1})  (e49 operator) and U_n <= G(U_{n-j}) (e50),
    where U_n(s) = max_{x = s mod 3^m} Lmin_n(x).  This tests that the Python operators encode x -> (2^a x - 1)/3.
(2) Re-derive the two certificates with the sentinel-never-selected assert, and archive V (npz) + the claim.
Usage: python e52_cert_audit.py [archive]"""
import sys
import numpy as np
import e48_lmin_distribution as e48, e49_sparse_game as e49, e50_block_game as e50

NMAX = 13
tables = {n: (L, pw) for n, L, pw in e48.lmin_levels(NMAX)}

def U(n, m):
    L, pw = tables[n]; M = 3 ** m
    out = np.full(M, -1, dtype=np.int64)
    np.maximum.at(out, (pw % M).astype(np.int64), L.astype(np.int64))
    return out                                   # -1 on non-units

bad = 0
for m in (3, 4, 5, 6):
    units = np.array([s for s in range(3 ** m) if s % 3])
    nxt, cost = e49.build(m, 12)
    for n in range(m + 1, NMAX + 1):
        Un, Up = U(n, m), U(n - 1, m)
        Fv = e49.F(Up[units].astype(np.int32), nxt, cost)
        assert (Fv < 10 ** 5).all()
        if not (Un[units] <= Fv).all(): bad += 1; print("e49 step FAILS", m, n)
    for j in (2, 3):
        tabs = e50.tables(m, j, 12)
        for n in range(m + j, NMAX + 1):
            Un, Up = U(n, m), U(n - j, m)
            V = np.where(Up >= 0, Up, e50.BIG).astype(np.int32)
            Gv = e50.G(V, m, j, 12, tabs)
            assert (Gv[units] < e50.BIG // 2).all()
            if not (Un[units] <= Gv[units]).all(): bad += 1; print("e50 step FAILS", m, j, n)
    # tightness info: how often equality holds
print(f"step inequalities vs exact Lmin (m=3..6, n<={NMAX}, e49 and e50 j=2,3): failures = {bad}")

def certify_e49(m, A, k, c):
    nxt, cost = e49.build(m, A)
    V = np.zeros(len(nxt[0]), dtype=np.int32)
    for _ in range(400):
        W = e49.F(V, nxt, cost); V = W - W.min()
    W = V.copy()
    for _ in range(k):
        W = e49.F(W, nxt, cost); assert W.max() < 10 ** 5, "sentinel selected"
    assert (W <= V + c).all()
    return V

def certify_e50(m, j, A, k, c):
    tabs = e50.tables(m, j, A); M = 3 ** m; units = np.arange(M) % 3 != 0
    V = np.where(units, 0, e50.BIG).astype(np.int32)
    for _ in range(max(60, 400 // j)):
        Wv = e50.G(V, m, j, A, tabs); V = np.where(units, Wv - Wv[units].min(), e50.BIG).astype(np.int32)
    W = V.copy()
    for _ in range(k):
        W = e50.G(W, m, j, A, tabs); assert W[units].max() < e50.BIG // 2, "sentinel selected"
    assert (W[units] <= V[units] + c).all()
    return V

if len(sys.argv) > 1 and sys.argv[1] == "archive":
    V1 = certify_e49(12, 12, 76, 163)
    V2 = certify_e50(12, 2, 12, 41, 175)
    np.savez_compressed("certs/prop28_certificates.npz", e49_m12_A12_k76_c163=V1, e50_m12_j2_A12_k41_c175=V2)
    print("archived: e49 (m=12,A=12) F^76 V <= V+163 ; e50 (m=12,j=2,A=12) G^41 V <= V+175 ; sentinel never selected")
