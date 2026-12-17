"""Exp 57: covering game for the map (p x + 1)/2^a, p in {3, 5} (2 is a primitive root mod p^m), in Zech form.
d = p - 1 (ladder step: 2^d = 1 mod p).  x = 2^e mod p^m, P_m = d p^(m-1).  Child of lift 2^e' with letter a:
(2^s - 1)/p, s = a + e' = d t;  c(t) = ((2^d)^t - 1)/p mod p^m;  dead iff p | c(t) iff t = 0 mod p.
  h = V o Z,  G(u) = min_{i=1..R} d*i + h(u+i),  F(V)(d*u0 + b) = max_{r<p} G(u0 + r p^(m-1)) - b.
Exact eigenvalue by periodicity of integer relative VI (as e56).  Letters capped at d*R (only weakens => sound).
Usage: python e57_zech_game_p.py p m [R]"""
import sys, hashlib
import numpy as np
INF = 1 << 20

def pow_table(base, M, n):
    out = np.empty(n, dtype=np.int64); out[0] = 1; B = 1
    while B < n:
        k = min(B, n - B); out[B:B + k] = (out[:k] * pow(base, B, M)) % M; B += k
    return out

def zech(p, m):
    d, M, M1 = p - 1, p ** m, p ** (m + 1)
    pw = pow_table(2, M, d * p ** (m - 1))
    dlog = np.full(M, -1, dtype=np.int32); dlog[pw] = np.arange(len(pw), dtype=np.int32); del pw
    c = (pow_table(2 ** d, M1, M) - 1) // p
    return dlog[c % M]                                   # -1 exactly where p | c

def F(V, Z, p, m, R):
    d, M = p - 1, p ** m
    h = np.where(Z >= 0, V[np.maximum(Z, 0)], INF).astype(np.int32)
    hx = np.concatenate([h, h[:R]])
    G = hx[1:M + 1] + d
    for i in range(2, R + 1):
        np.minimum(G, hx[i:M + i] + d * i, out=G)
    Gm = G.reshape(p, M // p).max(axis=0)
    e = np.arange(d * M // p)
    return Gm[e // d] - (e % d).astype(np.int32)

def exact_value(p, m, R, maxit=4000):
    Z = zech(p, m); assert ((Z < 0) == (np.arange(p ** m) % p == 0)).all()
    V = np.zeros((p - 1) * p ** (m - 1), dtype=np.int32); cum = 0; seen = {}
    for it in range(maxit):
        key = hashlib.sha1(V.tobytes()).digest()
        if key in seen:
            it0, cum0 = seen[key]; per, c = it - it0, cum - cum0
            W = V.copy()
            for _ in range(per): W = F(W, Z, p, m, R)
            assert (W == V + c).all() and W.max() < INF // 2
            return c, per, V
        seen[key] = (it, cum)
        W = F(V, Z, p, m, R); mn = int(W.min()); cum += mn; V = W - mn
    raise RuntimeError("no period")

if __name__ == "__main__":
    from fractions import Fraction
    p, m = int(sys.argv[1]), int(sys.argv[2]); R = int(sys.argv[3]) if len(sys.argv) > 3 else 8
    c, per, V = exact_value(p, m, R)
    fr = Fraction(c, per)
    eta = {3: 1.6417941207724804, 5: 2.3621343278035046}[p]; b = {3: 1.7436506762570681, 5: 3.0469444170243589}[p]
    print(f"p={p} m={m} R={R}: v_m = {fr} = {float(fr):.5f} ; (v-eta*)sqrt(m) = {(float(fr)-eta)*np.sqrt(m):.4f} ; "
          f"closed-form pred {eta + b/np.sqrt(m):.5f}", flush=True)
