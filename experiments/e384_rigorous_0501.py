"""e384: rigorous re-verification of the theta = 0.501 full closure of the minus half (e348; LOG 2026-12-22).

Claim checked.  At theta = 501/1000 (exact rational), every leaf coset B of the e348 closing tree satisfies
    A2 + fU(B) < 1,     A2 = 3(1-theta)/(1+theta) = 1497/1501,
where fU = fT + 3^r E (2 MT + E) is e224's rigorous upper bound for the coset statistic f_r(B)
(letters <= A = 30 exactly, tail mass E = 1 - (1 - theta^A)^r, MT = max truncated class mass; e224 docstring),
and the leaves partition the minus half {g = 2 mod 3} (Haar masses summing to 1).
e348 established this in float64 with an informal "rounding is negligible" remark.  This script replaces that by:
  * depth r <= 7 (22 leaves): EXACT integer arithmetic (weights (1-t) t^(x-1) with t = 501/1000, common denominator
    1000^A per letter), fT, MT, E, fU and the margin 1 - A2 - fU as exact Fractions.  Independent CPU code path.
  * depth r = 8, 9 (5 leaves; 3^16 and 3^18 states, too large for exact integers): float64 on GPU with a proven
    a-priori error bound (Higham, recursive summation: n nonnegative terms in ANY order have relative error
    <= gamma_n = n u/(1 - n u), u = 2^-53; one rounding per product; weights rounded once from exact values).
    Entrywise relative error of the level-p law: rho_{p+1} = (1+rho_p)(1+u)^2(1+gamma_{N_p}) - 1, N_p = A*3^(2p)
    (crude bound on the number of terms into one class).  The final certificate is evaluated in Fractions from
    the float values with every quantity pushed in the unfavourable direction.
  * the float path is also run at r <= 7 and compared with the exact values: the observed error must be <= the
    proven bound (validates the bound's implementation), and with the e348 dump (data/e348_th0.501_r9_A30.json).
Wrong variants that must fail (non-vacuity): the certifier must REJECT the open (non-leaf) cosets 4,2, 5,26, 5,80
(A2 + fU >= 1 exactly), and must reject leaf 5,71 at theta = 5005/10000 (outside the claim).
Usage: python e384_rigorous_0501.py [--skip-float]
"""
import sys
import json
from fractions import Fraction as Fr
import numpy as np

NUM, DEN = 501, 1000
A = 30
U = Fr(1, 2 ** 53)


def gamma(n):
    return n * U / (1 - n * U)


def coeffs(r, g0):
    P = 3 ** r; MODB = 3 ** (2 * r); g1 = g0 * (1 + 3 ** (r - 1))
    gi0 = pow(g0, -1, MODB); gi1 = pow(g1, -1, MODB)
    e = []; c = []
    for x in range(1, A + 1):
        a0 = pow(gi0, x, MODB); a1 = pow(gi1, x, MODB); d = (a1 - a0) % MODB
        assert d % 3 ** (r - 1) == 0
        e.append(a0 % P); c.append((d // 3 ** (r - 1)) % P)
    return e, c


def targets(p, x, e, c):
    q = 3 ** (p + 1); pp = 3 ** p
    idx = np.arange(pp * pp, dtype=np.int64); y = idx % pp; D = idx // pp; base = 1 + 3 * y
    return (e[x] * base) % q + q * ((c[x] * base + 3 * e[x] * D) % q)


def coset_exact(r, g0, num=NUM, den=DEN):
    """exact fT, MT, E, fU (Fractions) for coset (r, g0) at theta = num/den"""
    e, c = coeffs(r, g0)
    W = [(den - num) * num ** (x - 1) * den ** (A - x) for x in range(1, A + 1)]  # pw_x = W[x]/den^A
    law = np.array([1], dtype=object); p = 0  # law_p = law / den^(A p)

    def step(law, p):
        q = 3 ** (p + 1)
        new = np.zeros(q * q, dtype=object)
        new[:] = 0
        for x in range(A):
            np.add.at(new, targets(p, x, e, c), law * W[x])
        return new
    for _ in range(1, r):
        law = step(law, p); p += 1
    m = step(law, p)
    S = den ** (A * r)
    sumW2 = sum(w * w for w in W)
    dotm = int(np.dot(m, m)); dotl = int(np.dot(law, law))
    P = 3 ** r
    fT = Fr(P * (dotm - sumW2 * dotl), S * S)
    MT = Fr(int(max(m)), S)
    t = Fr(num, den)
    E = 1 - (1 - t ** A) ** r
    fU = fT + P * E * (2 * MT + E)
    return fT, MT, E, fU


def coset_float_rig(r, g0):
    """float64 GPU computation + proven upper bound fU_rig (Fraction); also returns float fT"""
    import cupy as cp
    import cupyx
    e, c = coeffs(r, g0)
    t = Fr(NUM, DEN)
    pw_exact = [(1 - t) * t ** (x - 1) for x in range(1, A + 1)]
    pw = [float(v) for v in pw_exact]  # one rounding each
    law = cp.ones(1); p = 0; rho = Fr(0)

    def step(law, p):
        q = 3 ** (p + 1)
        new = cp.zeros(q * q)
        for x in range(A):
            tgt = cp.asarray(targets(p, x, e, c))
            cupyx.scatter_add(new, tgt, pw[x] * law)
        return new
    for _ in range(1, r):
        N = A * 3 ** (2 * p)
        law = step(law, p); p += 1
        rho = (1 + rho) * (1 + U) ** 2 * (1 + gamma(N)) - 1
    rho_l = rho
    N = A * 3 ** (2 * p)
    m = step(law, p)
    rho_m = (1 + rho) * (1 + U) ** 2 * (1 + gamma(N)) - 1
    dm = Fr(float(cp.dot(m, m))); dl = Fr(float(cp.dot(law, law))); mx = Fr(float(m.max()))
    gm = gamma(m.size + 1); gl = gamma(law.size + 1)
    P = 3 ** r
    sum_m2_up = dm / ((1 - gm) * (1 - rho_m) ** 2)
    sum_l2_lo = dl / ((1 + gl) * (1 + rho_l) ** 2)
    sumpw2 = sum(v * v for v in pw_exact)
    fT_up = P * (sum_m2_up - sumpw2 * sum_l2_lo)
    MT_up = mx / (1 - rho_m)
    E = 1 - (1 - t ** A) ** r
    fU_rig = fT_up + P * E * (2 * MT_up + E)
    fT_float = P * (float(dm) - float(sumpw2) * float(dl))
    return fU_rig, fT_float, fT_up, float(rho_m)


def main():
    skip_float = '--skip-float' in sys.argv
    t = Fr(NUM, DEN); A2 = 3 * (1 - t) / (1 + t)
    dump = json.load(open('data/e348_th0.501_r9_A30.json'))
    leaves = [k for k, v in dump.items() if float(A2) + v[1] < 1]
    leaves.sort(key=lambda k: (int(k.split(',')[0]), int(k.split(',')[1])))
    # partition: leaves' Haar masses (1/3^(r-2) each in the minus half) sum to 1, and are disjoint
    mass = sum(Fr(1, 3 ** (int(k.split(',')[0]) - 2)) for k in leaves)
    disjoint = True
    for a in leaves:
        ra, ga = map(int, a.split(','))
        for b in leaves:
            rb, gb = map(int, b.split(','))
            if a != b and ra <= rb and (gb - ga) % 3 ** (ra - 1) == 0:
                disjoint = False
    print(f"leaves: {len(leaves)}; Haar mass sum = {mass}; pairwise disjoint: {disjoint}; "
          f"all g0 = 2 mod 3: {all(int(k.split(',')[1]) % 3 == 2 for k in leaves)}")
    print(f"A2 = {A2} = {float(A2):.10f};  1 - A2 = {float(1 - A2):.6e}")
    worst = None; ok = True
    for k in leaves:
        r, g0 = map(int, k.split(','))
        if r <= 7:
            fT, MT, E, fU = coset_exact(r, g0)
            marg = 1 - A2 - fU
            line = f"{k:>8} EXACT   margin = {float(marg):.6e}  fT = {float(fT):.12f}  (dump fT diff {abs(float(fT) - dump[k][0]):.1e})"
            if not skip_float:
                fU_rig, fT_fl, fT_up, rho = coset_float_rig(r, g0)
                err = abs(fT_fl - float(fT)); bound = float(fT_up - fT)
                line += f"  float err {err:.1e} <= proven slack {bound:.1e}: {err <= bound}"
                ok &= err <= bound
        else:
            fU_rig, fT_fl, fT_up, rho = coset_float_rig(r, g0)
            marg = 1 - A2 - fU_rig
            line = (f"{k:>8} FLOAT+B margin = {float(marg):.6e}  fT = {fT_fl:.12f}  (dump fT diff "
                    f"{abs(fT_fl - dump[k][0]):.1e})  proven slack {float(fT_up) - fT_fl:.1e}, rho = {rho:.1e}")
        print(line, flush=True)
        ok &= marg > 0
        worst = marg if worst is None or marg < worst else worst
    print(f"ALL LEAVES CERTIFIED: {ok and mass == 1 and disjoint};  worst rigorous margin = {float(worst):.6e}")
    print("Wrong variants (must be rejected):")
    for k in ['4,2', '5,26', '5,80']:
        r, g0 = map(int, k.split(','))
        fU = coset_exact(r, g0)[3]
        print(f"  open coset {k}: A2 + fU = {float(A2 + fU):.6f}  rejected: {A2 + fU >= 1}")
    t2 = Fr(5005, 10000); A2b = 3 * (1 - t2) / (1 + t2)
    fU = coset_exact(5, 71, 5005, 10000)[3]
    print(f"  leaf 5,71 at theta = 0.5005: A2 + fU = {float(A2b + fU):.6f}  rejected: {A2b + fU >= 1}")


if __name__ == '__main__':
    main()
