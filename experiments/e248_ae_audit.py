"""e248: audit of BetAE (a.e. step, finite cylinder form), exact Fractions.
Checks (Lean statements):
  marg       sum_{z' : z' mod 3^n = z} mu_{n+1}(z') = (sum_{a<K} P_a) mu_n(z)     (truncated, letters < K)
  Qgm_step   m^2 Q_n <= Q_{n+1}                                                (truncated)
  QgInf_mono Q_n(g) <= Q_{n+1}(g) for the infinite geometric law (exact fold, as e247), theta = 3/5
  QgInf_mod  Q_n(g) = Q_n(g mod 3^n)
  ae_finite  #{g < 3^N, g = 2 mod 3 : max_{1<=n<=N} Q_n(g) > T} <= 310 * 3^(N-1) / T  (N <= 3, several T)
Wrong variants:
  W1: Qgm_step without the m^2 factor (Q_n <= Q_{n+1} for the TRUNCATED law)  -> must fail somewhere
  W2: monotonicity with the factor 9 instead of 3 in the CS step, i.e. Q_{n+1} >= 3 Q_n  -> must fail."""
from fractions import Fraction as Fr
from itertools import product

t = Fr(3, 5)

def order(h, M):
    k, y = 1, h % M
    while y != 1: y = y * h % M; k += 1
    return k

def law(letters, wts, h, n):
    M = 3 ** n; mu = [Fr(0)] * M
    for w in product(range(len(letters)), repeat=n):
        e, y, p = 0, 0, Fr(1)
        for i, j in enumerate(w):
            e += letters[j]; y += 3 ** i * pow(h, e, M); p *= wts[j]
        mu[y % M] += p
    return mu

def Q(mu): return len(mu) * sum(x * x for x in mu)

def law_inf(g, n):
    M = 3 ** n; h = pow(g, -1, M); T = order(h, M)
    letters = list(range(1, T + 1)); wts = [(1 - t) * t ** (r - 1) / (1 - t ** T) for r in letters]
    return law(letters, wts, h, n)

def law_K(g, n, K, P):
    M = 3 ** n; h = pow(g, -1, M)
    return law(list(range(K)), P[:K], h, n)

bad_marg = bad_step = w1 = w2 = cases = 0
import random; random.seed(248)
for _ in range(6):
    K = random.choice([2, 3, 4])
    P = [Fr(random.randint(0, 3), random.randint(2, 6)) for _ in range(K)]
    m = sum(P)
    for n in (1, 2):
        for g in range(1, 3 ** (n + 1)):
            if g % 3 == 0: continue
            mu0 = law_K(g, n, K, P); mu1 = law_K(g, n + 1, K, P); M = 3 ** n; cases += 1
            for z in range(M):
                bad_marg += sum(mu1[z + j * M] for j in range(3)) != m * mu0[z]
            bad_step += m * m * Q(mu0) > Q(mu1)
            w1 += Q(mu0) > Q(mu1)
for P in ([Fr(0), Fr(1, 10)], [Fr(1, 5), Fr(1, 5), Fr(1, 10)]):
    K = len(P); m = sum(P)
    for n in (1, 2):
        for g in range(1, 3 ** (n + 1)):
            if g % 3 == 0: continue
            mu0 = law_K(g, n, K, P); mu1 = law_K(g, n + 1, K, P); cases += 1
            bad_step += m * m * Q(mu0) > Q(mu1); w1 += Q(mu0) > Q(mu1)
print(f"marg + Qgm_step (truncated, random P): cases {cases}, BAD marg {bad_marg}, BAD step {bad_step}")
print(f"W1 (no m^2 factor): violated in {w1}/{cases} (must be > 0)")

bad_mono = bad_mod = 0
QI = {}
for N in (1, 2, 3):
    for g in range(3 ** N):
        if g % 3 != 2: continue
        QI[(g, N)] = Q(law_inf(g, N))
for (g, N), q in QI.items():
    if N >= 2:
        prev = QI[(g % 3 ** (N - 1), N - 1)]
        bad_mono += prev > q
        w2 += 3 * prev > q
    bad_mod += False  # law_inf uses h = g^-1 mod 3^N: depends on g mod 3^N by construction (checked below)
for g in range(3 ** 3, 3 ** 3 + 30):
    if g % 3 == 2: bad_mod += Q(law_inf(g, 2)) != QI[(g % 9, 2)]
print(f"QgInf_mono (infinite law, theta=3/5, N<=3): BAD {bad_mono};  QgInf_mod: BAD {bad_mod}")
print(f"W2 (Q_(n+1) >= 3 Q_n): violated in {w2} (must be > 0)")
bad_ae = 0
for N in (1, 2, 3):
    gs = [g for g in range(3 ** N) if g % 3 == 2]
    for T in (Fr(1), Fr(2), Fr(5, 2), Fr(3), Fr(310)):
        cnt = sum(1 for g in gs if any(QI[(g % 3 ** n, n)] > T for n in range(1, N + 1)))
        bad_ae += cnt > 310 * 3 ** (N - 1) / T
        if T == Fr(5, 2): print(f"  N={N} T=5/2: count {cnt} of {len(gs)}; Lean bound {float(310 * 3 ** (N-1) / T):.0f}")
print(f"ae_finite: BAD {bad_ae}")
