"""e361: the nearby fiber of the family at g = -1 is constant in the shell (exact specialization law).

Claim (PROVED paper, from the parity law of half_ae_lq.md section 7 / BetJet): for g = -1 + 3^s u (u any 3-adic integer)
and 1 <= j <= s,
    Q_{s+j}(g) = (3 pi)^s * R_j(u),      pi = sum_{a = a' mod 2} p_a p_a'   ( = (1+th^2)/(1+th)^2 ),
    R_j(u) = 3^j P[ T = u Z  mod 3^j ],
where T = A - A' is the difference of two independent copies of A = Y_{-1} = sum_i 3^i eps_i (eps_i = (-1)^{S_{i+1}}),
and Z = sum_{i<j} 3^i eps_i (S_{i+1} - S'_{i+1}) for j letter pairs drawn i.i.d. conditioned on a = a' mod 2.
So R_j does not depend on s: after the twist (3 pi)^s the germ at -1 is a constant object (the nearby fiber).
Reason: Y_g = A + tB mod 3^{2s} (e355); A = A' mod 3^s iff the first s parities agree (parity law), which costs pi^s
and leaves a fresh tail pair (giving T, symmetric) and the first j matched pairs (giving Z), independent.
Check: Q_{s+j}(g) computed directly from the definition (e355's Q_direct) against (3 pi)^s R_j(u), all u mod 3^j,
s = j, j+1, j+2. R_j is built independently from law(A mod 3^j) and law(Z mod 3^j).
Wrong variants (must fail): (a) s = j - 1 (outside the window N <= 2s); (b) Z from unconditioned letter pairs.
Averaged form (PROVED paper, valuation count over units u): with r_b = 3^b P((A,B) = (A',B') mod 3^b), the energy
ratio of nu = law(A, B) (e357),  E_{u unit} R_j(u) = (3/2)(1 - pi) sum_{b<j} (r_b - r_{b+1}/(3 pi)) + r_j.
So the shell average is finite in the limit iff the 3-adic Kaufman energy sum_b r_b of nu is finite. Checked too.
Usage: python e361_nearby_fiber.py THETA JMAX [L]
"""
import sys
import numpy as np

th = float(sys.argv[1]); JMAX = int(sys.argv[2]); L = int(sys.argv[3]) if len(sys.argv) > 3 else 30
pw = np.array([(1 - th) * th ** (a - 1) for a in range(1, L + 1)]); pw /= pw.sum()
par = np.array([a % 2 for a in range(1, L + 1)])
pi = sum(pw[x] * pw[y] for x in range(L) for y in range(L) if par[x] == par[y])


def Q_direct(g, N):
    M = 3 ** N; gi = pow(g % M, -1, M); lw = np.zeros(M); lw[0] = 1.0; y = np.arange(M)
    for _ in range(N):
        new = np.zeros(M)
        for a in range(1, L + 1):
            new += np.bincount((pow(gi, a, M) * (1 + 3 * y)) % M, weights=pw[a - 1] * lw, minlength=M)
        lw = new
    return M * float(np.dot(lw, lw))


def law_A(j):            # A = sum_{i<j} 3^i eps_i mod 3^j; eps_i = (-1)^{S_{i+1}}: digits built from the top down
    M = 3 ** j; lw = np.zeros(M); lw[0] = 1.0; y = np.arange(M)
    for _ in range(j):   # A = (-1)^a (1 + 3 A_tail)
        new = np.zeros(M)
        for a in range(1, L + 1):
            new += np.bincount(((-1) ** a * (1 + 3 * y)) % M, weights=pw[a - 1] * lw, minlength=M)
        lw = new
    return lw


def law_Z(j, conditioned=True):  # forward DP over i = 0..j-1, state (eps_i, Delta_{i+1} mod 3^j, Z mod 3^j)
    M = 3 ** j
    W = {}
    for x in range(L):
        for y in range(L):
            if conditioned and par[x] != par[y]: continue
            key = ((x - y) % M, par[x], par[y])
            W[key] = W.get(key, 0.0) + pw[x] * pw[y] / (pi if conditioned else 1.0)
    st = {(0, 0, 0, 0): 1.0}   # (S parity, S' parity, Delta, Z)
    for i in range(j):
        new = {}
        for (p, pp, D, Zv), w in st.items():
            for (d, qa, qb), v in W.items():
                p2, pp2, D2 = p ^ qa, pp ^ qb, (D + d) % M
                e, e2 = (-1) ** p2, (-1) ** pp2
                # Z increment 3^i (eps_i S_{i+1} - eps'_i S'_{i+1}); with eps = eps' this is 3^i eps Delta.
                # Unconditioned variant keeps eps = eps (the formula used for Z), so it differs only by the letter law.
                Z2 = (Zv + 3 ** i * e * D2) % M
                k = (p2, pp2, D2, Z2); new[k] = new.get(k, 0.0) + w * v
        st = new
    z = np.zeros(M)
    for (p, pp, D, Zv), w in st.items(): z[Zv] += w
    return z


def R(j, conditioned=True):
    M = 3 ** j; a = law_A(j); x = np.arange(M)
    tau = np.array([float(np.dot(a, a[(x - t) % M])) for t in range(M)])   # law of T = A - A'
    z = law_Z(j, conditioned)
    return np.array([M * sum(z[v] * tau[(u * v) % M] for v in range(M)) for u in range(M)])


print(f"theta={th}, letters<={L}, 3*pi={3 * pi:.6f}")
worst = 0.0; wa = []; wb = []
for j in range(1, JMAX + 1):
    Rj = R(j); Rb = R(j, conditioned=False)
    for s in range(max(1, j - 1), j + 3):
        if s + j > 10: continue
        errs = []; errb = []
        for u in range(3 ** j):
            q = Q_direct(-1 + 3 ** s * u, s + j); pred = (3 * pi) ** s * Rj[u]
            errs.append(abs(q - pred) / q); errb.append(abs(q - (3 * pi) ** s * Rb[u]) / q)
        e = max(errs)
        if s >= j: worst = max(worst, e); wb.append(max(errb))
        else: wa.append(e)
        tag = "in window" if s >= j else "OUTSIDE (wrong variant a)"
        print(f"  j={j} s={s} N={s + j}: max rel err {e:.2e}  [{tag}]   R_j mean over units "
              f"{np.mean([Rj[u] for u in range(3 ** j) if u % 3]):.5f}", flush=True)
def r_energy(n):            # r_n of nu = law(A, B), letters as above (same recursion as e357)
    M = 3 ** n; lw = np.zeros(M * M); lw[0] = 1.0; idx = np.arange(M * M); Ap = idx % M; Bp = idx // M
    for _ in range(n):
        new = np.zeros_like(lw)
        for a in range(1, L + 1):
            sg = -1 if a % 2 else 1
            new += np.bincount((sg * (1 + 3 * Ap)) % M + M * ((sg * (a * (1 + 3 * Ap) + 3 * Bp)) % M),
                               weights=pw[a - 1] * lw, minlength=M * M)
        lw = new
    return M * float(np.dot(lw, lw))


rr = [1.0] + [r_energy(n) for n in range(1, JMAX + 2)]
erravg = 0.0
for j in range(1, JMAX + 1):
    Rj = R(j); mean = np.mean([Rj[u] for u in range(3 ** j) if u % 3])
    pred = 1.5 * (1 - pi) * sum(rr[b] - rr[b + 1] / (3 * pi) for b in range(j)) + rr[j]
    erravg = max(erravg, abs(mean - pred) / mean)
    print(f"  averaged identity j={j}: E_u R_j = {mean:.10f}, energy formula {pred:.10f}, r_j = {rr[j]:.6f}")
print(f"averaged identity max rel err {erravg:.2e}")
print(f"worst in-window error {worst:.2e}; wrong variant (a) min error {min(wa) if wa else float('nan'):.2e}; "
      f"wrong variant (b) min error {min(wb):.2e}")
