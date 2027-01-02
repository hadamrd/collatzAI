"""e507_cheb_audit.py -- statement audit for TangentCheb (Lean, Theorem C = course Theorem II.3.1).

Claim (LEAN, TangentCheb.thmC3_max): k >= 1, x_i, y_i in [1, N] (i <= t), eps_i = +-1,
  sum_{i<=t} 3^i eps_i (P(x_i) - P(y_i)) = 0 for every real P with deg P <= k,
  max(x_t, y_t) = N, |x_t - y_t| = delta > 0   ==>   N > 1 + 2 delta / (1 - cos(pi/(2k))).
(General base: TangentCheb.thmC, real q >= 2, cos(arccos(1 - 2/(q-1))/k).)
Coin lemma (TangentCheb.coin_le): q > 1, |e_i| <= 2 (i < t), sum q^i e_i = 0 ==> q^t |e_t| <= 2(q^t-1)/(q-1).

Checks:
  A. exact (fractions): the three minimal pairs (spans 8, 21, 63; k = 1, 2, 3) satisfy (T_0..T_k) in the
     binomial basis AND the power basis; T_{k+1} equals the course values -18, 524, 206712; eps_i =
     (-1)^{x_i} = (-1)^{y_i}; delta = 2; all points in [1, N].  Then the Lean bound holds: N > bound.
  B. proof replay (floats): the stretched Chebyshev P = T_k(-1 + 2(x-A)/(N-A)), A = N - 2 delta/(1-c),
     is killed by nu (|nu(P)| ~ 1e-12), has P(N) = 1, P(N - delta) = 0; on these instances A > 1,
     so the proof's contradiction hypothesis A <= 1 is indeed false.
  C. wrong variants:
     (i)  degree k+1 in the conclusion (Lean: TangentChebAudit.wrong_degree at k = 1): MUST fail on
          some instance; here it fails at k = 1 and k = 2 (not at k = 3: 53.3 < 63).
     (ii) cos(pi/(4k)): fails at k = 1, 2, 3.
     (iii) cos(pi/k) (suggested in the brief): this is a WEAKER claim, implied by Theorem C; it holds
          on every instance, so it is NOT a valid wrong variant (reported, not counted).
     (iv) the degree-(k+1) stretched Chebyshev polynomial is NOT killed by nu (hypothesis of degree <= k
          is genuinely restrictive): |nu(P_{k+1})| > 0.
  D. coin lemma: random instances (exact) satisfy the bound; the bound is attained by
     e = (2, ..., 2, -2(3^t - 1)/(2 * 3^t)); with |e_i| <= 3 the base-3 claim |e_t| < 1 fails at e = (3, -1)
     (Lean: TangentChebAudit.wrong_coin).

Usage: ./run_capped.sh --mem=1 --cores=1 --timeout=300 python e507_cheb_audit.py
"""
from fractions import Fraction as F
from math import comb, cos, pi
import random

PAIRS = {  # k: (word x, word y, first nonzero T_{k+1} from the course)
    1: ((1, 5), (7, 1), -18),
    2: ((1, 11, 7), (7, 13, 1), 524),
    3: ((1, 15, 2, 13, 21, 9), (19, 3, 32, 1, 7, 1), 206712),
}
OK = True


def check(cond, msg):
    global OK
    print(("  ok   " if cond else "  FAIL ") + msg)
    OK = OK and cond


def psums(w):
    s, out = 0, []
    for a in w:
        s += a
        out.append(s)
    return out


def cheb(k, u):
    a, b = 1.0, u
    if k == 0:
        return 1.0
    for _ in range(k - 1):
        a, b = b, 2 * u * b - a
    return b


def nu(x, y, eps, f):
    return sum(3 ** i * eps[i] * (f(x[i]) - f(y[i])) for i in range(len(x)))


def bound(k, delta, c):
    return 1 + 2 * delta / (1 - c)


print("A. exact checks on the minimal pairs")
inst = {}
for k, (wx, wy, tk1) in PAIRS.items():
    x, y = psums(wx), psums(wy)
    t = len(x) - 1
    eps = [(-1) ** xi for xi in x]
    check(all((-1) ** x[i] == (-1) ** y[i] for i in range(t + 1)), f"k={k}: parity coupling eps_i = (-1)^x_i = (-1)^y_i")
    Tbin = [sum(3 ** i * ((-1) ** x[i] * comb(x[i], j) - (-1) ** y[i] * comb(y[i], j)) for i in range(t + 1)) for j in range(k + 2)]
    check(all(v == 0 for v in Tbin[:k + 1]) and Tbin[k + 1] == tk1, f"k={k}: T_0..T_k = 0 (binomial basis), T_{k+1} = {Tbin[k+1]} (course {tk1})")
    Tpow = [nu(x, y, eps, lambda z, j=j: F(z) ** j) for j in range(k + 2)]
    check(all(v == 0 for v in Tpow[:k + 1]) and Tpow[k + 1] != 0, f"k={k}: power moments 0..k vanish, moment k+1 = {Tpow[k+1]}")
    N = max(x[t], y[t])
    delta = abs(x[t] - y[t])
    check(all(1 <= z <= N for z in x + y), f"k={k}: all points in [1, N], N = {N}, delta = {delta}, t = {t}")
    b = bound(k, delta, cos(pi / (2 * k)))
    check(N > b, f"k={k}: Lean bound 1 + 2 delta/(1 - cos(pi/2k)) = {b:.4f} < N = {N}")
    inst[k] = (x, y, eps, t, N, delta)

print("B. proof replay: stretched Chebyshev")
for k, (x, y, eps, t, N, delta) in inst.items():
    c = cos(pi / (2 * k))
    L = 2 * delta / (1 - c)
    A = N - L
    P = lambda z, k=k, A=A, L=L: cheb(k, -1 + 2 * (z - A) / L)
    v = nu(x, y, eps, P)
    check(abs(v) < 1e-9 * 3 ** t, f"k={k}: nu(P) = {v:.2e} (killed), A = {A:.4f} > 1")
    check(abs(P(N) - 1) < 1e-12 and abs(P(N - delta)) < 1e-12, f"k={k}: P(N) = {P(N):.3f}, P(N - delta) = {P(N-delta):.1e}")
    check(A > 1, f"k={k}: contradiction hypothesis A <= 1 false on this instance")

print("C. wrong variants")
fails_i = []
for k, (x, y, eps, t, N, delta) in inst.items():
    b = bound(k, delta, cos(pi / (2 * (k + 1))))
    fails_i.append(N <= b)
    print(f"  (i)  k={k}: 1 + 2delta/(1 - cos(pi/(2(k+1)))) = {b:.3f} vs N = {N}: {'FAILS' if N <= b else 'holds'}")
check(any(fails_i), "(i) degree-(k+1) variant fails on some instance (k = 1 is the Lean one)")
fails_ii = []
for k, (x, y, eps, t, N, delta) in inst.items():
    b = bound(k, delta, cos(pi / (4 * k)))
    fails_ii.append(N <= b)
    print(f"  (ii) k={k}: cos(pi/4k) variant {b:.3f} vs N = {N}: {'FAILS' if N <= b else 'holds'}")
check(all(fails_ii), "(ii) cos(pi/(4k)) variant fails on all three instances")
for k, (x, y, eps, t, N, delta) in inst.items():
    b = bound(k, delta, cos(pi / k))
    print(f"  (iii) k={k}: cos(pi/k) variant {b:.3f} vs N = {N}: {'FAILS' if N <= b else 'holds'} (weaker claim, not a test)")
for k, (x, y, eps, t, N, delta) in inst.items():
    P = lambda z, k=k, N=N: cheb(k + 1, -1 + 2 * (z - 1) / (N - 1))
    v = nu(x, y, eps, P)
    check(abs(v) > 1e-3, f"(iv) k={k}: degree-(k+1) stretched Chebyshev on [1,N] is not killed: nu = {v:.4f}")

print("D. coin lemma")
rng = random.Random(507)
worst = F(0)
for trial in range(20000):
    q = rng.choice([F(3), F(2), F(4), F(5, 2), F(7)])
    t = rng.randint(0, 6)
    e = [F(rng.randint(-200, 200), 100) for _ in range(t)]
    et = -sum(q ** i * e[i] for i in range(t)) / q ** t
    lhs, rhs = q ** t * abs(et), 2 * (q ** t - 1) / (q - 1)
    if lhs > rhs:
        check(False, f"coin violated q={q} t={t}")
        break
    if rhs > 0:
        worst = max(worst, lhs / rhs)
check(worst <= 1, f"20000 random exact instances satisfy q^t|e_t| <= 2(q^t-1)/(q-1) (max ratio {float(worst):.4f})")
for t in range(1, 6):
    e = [F(2)] * t
    et = -sum(3 ** i * e[i] for i in range(t)) / F(3) ** t
    check(abs(et) == F(2 * (3 ** t - 1), 2 * 3 ** t), f"t={t}: equality case |e_t| = {abs(et)} = 2(3^t-1)/(2*3^t) < 1")
e = [F(3), F(-1)]
check(sum(3 ** i * e[i] for i in range(2)) == 0 and abs(e[1]) == 1, "wrong coin (|e_i| <= 3): e = (3,-1) sums to 0 with |e_1| = 1, not < 1")

print("ALL OK" if OK else "SOME CHECK FAILED")
