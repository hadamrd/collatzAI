"""e504_split_audit.py -- statement audit for TangentSplit.splitting (Lean, Lemma II.6.1).

Claim (LEAN, TangentSplit.splitting): p >= 2, r <= t, m >= 0, d : N -> Z with
  sum_{i<=t} p^i d_i = 0,  (inf) |d_i| <= (p-1) p^m for i <= r,  (p) p^m | d_i for r < i <= t
  ==>  G_r = sum_{i<=r} p^i d_i = 0.

Checks (exact arithmetic with fractions.Fraction / int):
  A. exhaustive: for small (p, m, r, t) enumerate every prefix (d_0..d_r) in the (inf) box and every
     suffix (d_{r+1}..d_t) in p^m * [-K, K]; via value dictionaries, every zero-total configuration
     must have G_r = 0.  Also counts zero-total configurations with a nonzero suffix ENTRY (non-vacuity;
     the suffix VALUE is forced to be 0 by the lemma).
  B. random: random d with the hypotheses (prefix random in the box; if p^(r+1+m) | G the suffix is
     built to close the sum), check G = 0; and check the two halves |G| <= p^m (p^(r+1) - 1) and
     p^(r+1+m) | G separately.
  C. wrong variant that MUST fail: (inf) with p^(m+1) instead of (p-1) p^m.  Search finds
     counterexamples; the Lean one is p=2, m=0, r=0, t=1, d=(2,-1).
  D. wrong variant that MUST fail: (p) dropped.  Lean one: p=3, m=1, r=0, t=1, d=(3,-1).

Usage: ./run_capped.sh --mem=2 --cores=1 --timeout=600 python e504_split_audit.py
"""
from fractions import Fraction as F
from itertools import product
from collections import Counter
import random


def value_counter(p, idx, choices):
    """Counter of sum_{i in idx} p^i d_i over d_i in choices (exact)."""
    c = Counter({F(0): 1})
    for i in idx:
        nc = Counter()
        w = F(p) ** i
        for v, k in c.items():
            for x in choices:
                nc[v + w * x] += k
        c = nc
    return c


def exhaustive(p, m, r, t, bound, K, require_pad=True):
    """Return (#zero-total configs, #with G != 0, #zero-total configs with a nonzero suffix entry)."""
    pre = value_counter(p, range(r + 1), range(-bound, bound + 1))
    if require_pad:
        suf_choices = [p ** m * j for j in range(-K, K + 1)]
    else:
        suf_choices = list(range(-K, K + 1))
    suf = value_counter(p, range(r + 1, t + 1), suf_choices)
    zero = bad = nontriv = 0
    for g, kg in pre.items():
        ks = suf.get(-g, 0)
        if ks:
            zero += kg * ks
            if g != 0:
                bad += kg * ks
    # zero-total configurations whose suffix has some NONZERO entry (suffix value is then 0):
    nontriv = pre.get(F(0), 0) * (suf.get(F(0), 0) - 1)
    return zero, bad, nontriv


def main():
    print("A. exhaustive check of the true statement")
    tot_bad = 0
    tot_nontriv = 0
    for p in (2, 3, 5):
        for m in (0, 1, 2):
            for r in (0, 1, 2):
                if (2 * (p - 1) * p ** m + 1) ** (r + 1) > 3_000_000:
                    continue
                for t in (r + 1, r + 2):
                    z, b, n = exhaustive(p, m, r, t, (p - 1) * p ** m, K=4)
                    tot_bad += b
                    tot_nontriv += n
                    print(f"  p={p} m={m} r={r} t={t}: zero-total configs={z}, G!=0: {b}, zero-total with nonzero suffix entry: {n}")
    print(f"  TOTAL violations = {tot_bad} (must be 0); zero-total configs with nonzero suffix entry = {tot_nontriv} (must be > 0)")
    assert tot_bad == 0 and tot_nontriv > 0

    print("B. random check (with the two halves)")
    rng = random.Random(504)
    closed = 0
    for _ in range(200000):
        p = rng.choice([2, 3, 4, 5, 6, 7, 10])       # p >= 2, not nec. prime
        m = rng.randrange(0, 4)
        r = rng.randrange(0, 5)
        t = r + rng.randrange(0, 4)
        B = (p - 1) * p ** m
        pre = [rng.randint(-B, B) for _ in range(r + 1)]
        # bias: sometimes take a prefix that is a valid carry-free pattern to hit the closable case
        if rng.random() < 0.5 and r >= 1:
            pre[0] = 0
        G = sum(F(p) ** i * pre[i] for i in range(r + 1))
        assert abs(G) <= F(p) ** m * (F(p) ** (r + 1) - 1)          # half 2 (sharp form)
        assert abs(G) < F(p) ** (r + 1 + m)                          # half 2 (strict)
        M = p ** (r + 1 + m)
        if G.denominator == 1 and int(G) % M == 0 and t > r:
            # close the sum with a suffix: d_{r+1} = -G / p^(r+1) + p * u, d_{r+2} = -u, ...
            u = rng.randint(-5, 5) * p ** m
            suf = [F(-G) / F(p) ** (r + 1)] + [F(0)] * (t - r - 1)
            if t - r >= 2:
                suf[0] += p * u
                suf[1] -= u
            d = pre + suf
            assert sum(F(p) ** i * d[i] for i in range(t + 1)) == 0
            assert all(x.denominator == 1 and int(x) % p ** m == 0 for x in suf)   # (p) holds
            # half 1: p^(r+1+m) | G from the suffix form
            Gs = -sum(F(p) ** i * d[i] for i in range(r + 1, t + 1))
            assert Gs == G and Gs.denominator == 1 and int(Gs) % M == 0
            assert G == 0, (p, m, r, t, d)
            closed += 1
    print(f"  200000 random draws, {closed} closable instances, all G_r = 0")

    print("C. wrong variant (inf) with p^(m+1): must FAIL")
    found = []
    for p in (2, 3):
        for m in (0, 1):
            for r in (0, 1):
                t = r + 1
                z, b, n = exhaustive(p, m, r, t, p ** (m + 1), K=4)
                if b:
                    found.append((p, m, r, t, b))
    print(f"  counterexample families (p,m,r,t,#bad): {found}")
    d = [2, -1]
    p, m, r, t = 2, 0, 0, 1
    assert sum(F(p) ** i * d[i] for i in range(t + 1)) == 0 and abs(d[0]) <= p ** (m + 1)
    assert d[0] != 0
    print(f"  explicit: p=2 m=0 r=0 t=1 d=(2,-1): total 0, |d_0|=2<=p^(m+1)=2, G_0=2 != 0  -> variant FAILS")
    assert found

    print("D. wrong variant with (p) dropped: must FAIL")
    d = [3, -1]
    p, m = 3, 1
    assert d[0] + 3 * d[1] == 0 and abs(d[0]) <= (p - 1) * p ** m and d[1] % p ** m != 0
    z, b, n = exhaustive(3, 1, 0, 1, 6, K=6, require_pad=False)
    print(f"  explicit: p=3 m=1 d=(3,-1): G_0=3 != 0; exhaustive p=3 m=1 r=0 t=1 bad configs={b}")
    assert b > 0
    print("ALL AUDIT CHECKS PASSED")


if __name__ == "__main__":
    main()
