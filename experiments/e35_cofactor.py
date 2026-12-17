"""Exp 35: the cofactor identity (Prop 17) on every cycle of 3x+d found by brute force, d in {1, 5, 7, 11, 13, 17}.

Map T(x) = (3x+d)/2 (x odd), x/2 (x even).  Cycle through odd x_0 = n, length L, k odd steps at positions j_0 < ... < j_{k-1}.
Prop 17:  P(X) := sum_i 2^(j_i) X^(k-1-i)  satisfies  d*P(X) + n X^k - n 2^L = (X - 3) * Q(X),
          Q(X) = sum_i 2^(j_i) x_(j_i) X^(k-1-i),   x_(j_i) = the orbit element at the i-th odd step.
In Z[alpha], alpha^k = 2, beta = alpha^L (so beta^k = 2^L):  d*P(beta) = (beta - 3) Q(beta).
Checked as an identity of integer polynomials (exact)."""
import sys
sys.stdout.reconfigure(encoding='utf-8')

def T(x, d): return (3 * x + d) // 2 if x % 2 else x // 2

def polymul_lin(Q):          # (X - 3) * Q, coefficient lists low degree first
    out = [0] * (len(Q) + 1)
    for m, c in enumerate(Q):
        out[m + 1] += c; out[m] -= 3 * c
    return out

seen = set(); n_ok = n_tot = 0
for d in (1, 5, 7, 11, 13, 17):
    for start in list(range(-200, 0)) + list(range(1, 400)):
        x = start; orbit = []
        for _ in range(300):
            orbit.append(x); x = T(x, d)
        tail = orbit[100:]
        x0 = min((y for y in tail if y % 2), key=abs, default=None)
        if x0 is None: continue
        cyc = [x0]; y = T(x0, d)
        while y != x0: cyc.append(y); y = T(y, d)
        key = (d, x0)
        if key in seen: continue
        seen.add(key)
        L = len(cyc); js = [j for j, y in enumerate(cyc) if y % 2]; k = len(js)
        R = [0] * (k + 1)                              # d*P + n X^k - n 2^L
        for i, j in enumerate(js): R[k - 1 - i] += d * 2 ** j
        R[k] += x0; R[0] -= x0 * 2 ** L
        Q = [0] * k
        for i, j in enumerate(js): Q[k - 1 - i] = 2 ** j * cyc[j]
        ok = polymul_lin(Q) == R
        n_tot += 1; n_ok += ok
        print(f"d={d:>2} cycle min-odd {x0:>5}  L={L:>3} k={k:>3}  D=2^L-3^k={2 ** L - 3 ** k}  identity {ok}")
print(f"\nProp 17 holds on {n_ok}/{n_tot} cycles")
