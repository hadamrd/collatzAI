"""e397: exact equal-run law for the -1 chain (sharpens e395; I42 P1).

Setting: D != 0 fixed (equal letter pairs only).  Forward maps on k (e389): odd  k -> -k/3 (needs 3 | k), weight kappa0;
even k -> (k + 2D)/3 (needs k = D mod 3), weight kappa_e = kappa0 theta^2.  E_t(k, D) = total weight of admissible
t-step words.
Theorem (PROVED, short).  Let c = v3(D), j = min(t, c).  Then E_t(k, D) = 0 or
        E_t(k, D) = kappa0^t (1 + theta^2)^j theta^(2 e)   for one integer 0 <= e <= t - j,
so  E_t <= (1 + theta^2)^(v3 D) kappa0^t = (A2/kappa0)^(v3 D) kappa0^t   (kappa0 (1 + theta^2) = A2),
with equality at the odd lock k = 0 for every t >= c.
Proof.  Put z = k/D.  Backwards, the steps are the 3-adic maps g_o(z) = -3z, g_e(z) = 3z - 2, and a word w (first step
outermost) is admissible from k iff z in g_w(D^-1 Z_3) = g_w(3^-c Z_3) (all intermediate k are 3-adic integers iff
the last one is).  For i >= 1, g_o(3^-i Z_3) = g_e(3^-i Z_3) = 3^(1-i) Z_3, so the last j letters are free (2^j words,
total weight (kappa0 (1 + theta^2))^j) and leave the set 3^(j-c) Z_3.  The remaining first t - j letters act on a set
inside Z_3 only when j = c, and g_o(Z_3) = 3 Z_3, g_e(Z_3) = 1 + 3 Z_3 are DISJOINT, so at most one prefix v works
(if t < c, the prefix is empty and the condition is 3^t | k).  Its weight is kappa0^(t-j) theta^(2 #even(v)).
Hence the formula (the second-to-last claim uses #even(v) >= 0; the lock k = 0 takes v = odd^(t-c)).
Check: exact Fractions, theta in {1/2, 3/5}, all reachable (k, D) (D even, 3k - D = 0 mod 8) with |k| <= 400,
0 < |D| <= 2*3^6, t <= 10: E_t equals one of the allowed values; equality at the lock.
Wrong variant (must fail): the bound with (1 + theta^2)^(c-1).
Review 2026-12-25 (fresh agent, HOLDS WITH CAVEATS): proof steps confirmed (distinct prefixes have disjoint images:
look at the first differing letter, maps injective); the theorem needs no sector restriction (this script tests only
the reachable sector and membership in the allowed set; the reviewer's brute force over all words, all k in
[-120, 120], D in [-81, 81] plus +-243, -486, 729, theta in {1/3, 1/2, 2/7, 9/10}, t <= 8, matched the exact
predicted e in 1,431,540 cases).  The wrong variant only shows sharpness at the locks.
Consequence (INFERENCE, CORRECTION per review: a lossy reduction, not an equivalence): in the untied -1 chain, a stretch of equal letters at fixed D costs at most a factor (A2/kappa0)^(v3 D) over
kappa0^t (1.25^(v3 D) at theta = 1/2); this is exactly the near-tied effect (D = 0 mod 3^c behaves as tied, rate A2,
for c steps).  Chaining run bounds across letter changes forgets k (the admissibility filter on d != 0 steps and the pre-tied jumps),
so a D-walk valuation bound is sufficient-type only and may be lossy.
Usage: python e397_equal_run_exact.py [tmax=10]
"""
import sys
from fractions import Fraction as F
from functools import lru_cache

TMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 10


def v3(x):
    v = 0
    while x % 3 == 0:
        x //= 3; v += 1
    return v


def check(th):
    k0 = 3 * (1 - th) ** 2 / (1 - th ** 4); ke = k0 * th ** 2
    A2 = 3 * (1 - th) / (1 + th)
    assert k0 * (1 + th ** 2) == A2

    @lru_cache(maxsize=None)
    def E(k, D, t):
        if t == 0:
            return F(1)
        s = F(0)
        if k % 3 == 0:
            s += k0 * E(-k // 3, D, t - 1)
        if (k - D) % 3 == 0:
            s += ke * E((k + 2 * D) // 3, D, t - 1)
        return s

    bad = 0; n = 0; lock_ok = True; wrong_viol = 0; maxratio = F(0)
    for D in range(-2 * 3 ** 6, 2 * 3 ** 6 + 1, 2):
        if D == 0:
            continue
        c = v3(D)
        for k in range(-400, 401):
            if (3 * k - D) % 8:
                continue
            for t in range(TMAX + 1):
                e = E(k, D, t); n += 1
                if e == 0:
                    continue
                j = min(t, c)
                allowed = {k0 ** t * (1 + th ** 2) ** j * th ** (2 * ee) for ee in range(t - j + 1)}
                if e not in allowed:
                    bad += 1
                r = e / ((1 + th ** 2) ** c * k0 ** t)
                maxratio = max(maxratio, r)
                if e > (1 + th ** 2) ** max(c - 1, 0) * k0 ** t:
                    wrong_viol += 1
                if k == 0 and t >= c and e != k0 ** t * (1 + th ** 2) ** c:
                    lock_ok = False
        E.cache_clear()
    print(f"theta={th}: {n} (k,D,t) cases; formula violations {bad} (must be 0); max E_t/((1+th^2)^c k0^t) = "
          f"{float(maxratio):.6f} (must be <= 1, = 1 at locks); lock equality {lock_ok}; "
          f"wrong variant (1+th^2)^(c-1) violated in {wrong_viol} cases (must be > 0)")
    return bad == 0 and maxratio <= 1 and lock_ok and wrong_viol > 0


ok = all([check(F(1, 2)), check(F(3, 5))])
print("=> PASS" if ok else "=> FAIL")
