"""e353: statement audit for BetArCert (R6 certificate, coarse Theorem A_4 at theta = 251/500, h = 2, 11, 20 mod 27).

Claims under audit (Lean: BetArCertK + BetArCert):
  (1) TOTN h0 (phi/cand bucket formula) equals the charged pair sum
        S(h0) = sum_{a != b} sum_{v,v'} [3^3 | Ydh3(a.v) - Ydh3(b.v'), 3^4 | Yh4(a.v) - Yh4(b.v')] pt(a.v) pt(b.v')
      over letters 0..20 (nat_total). Checked here by an INDEPENDENT grouping: no phi, no cand, no state table;
      key = (Yh4 mod 81, Ydh3 mod 27) from exact integers, S = sum_key [(sum_a W)^2 - sum_a W^2].
  (2) Small brute force (letters 0..8, all 9^8 pairs, must be nonzero) of the definition vs the bucket formula.
  (3) Rounding: P_a <= pt_a / 10^15 for a <= 20 (exact fractions), and the gap is < 1e-15.
  (4) Margin: delta = 4/751 - 81 (Tbd/10^120 + 8 t^20) > 0, and 3 sum P^2 <= 747/751 with K large.
Wrong variants (must FAIL the margin):
  (W1) the other six cosets h0 = 5, 8, 14, 17, 23, 26 mod 27 (g = 2 or 8 mod 9);
  (W2) dropping the derivative condition (charge = Yh4 mod 81 only);
  (W3) theta = 1/2 + 1/1000 with the same depth.
Usage: python e353_cert_audit.py [path to tables.json]
"""
import sys, json
from fractions import Fraction as Fr
from itertools import product
from collections import defaultdict

A = 20; SC = 10 ** 15


def ptab(tn, td):
    return [0] + [-(-(td - tn) * tn ** (a - 1) * SC // td ** a) for a in range(1, A + 1)]


def Ew(w):
    s = 0; o = []
    for x in w: s += x; o.append(s)
    return o


def key(h0, w, deriv=True):
    E = Ew(w)
    Y4 = sum(3 ** i * h0 ** E[i] for i in range(4))                     # BetT1.Yh, exact integer
    D3 = sum(3 ** i * E[i] * h0 ** (E[i] - 1 if E[i] >= 1 else 0) for i in range(3))   # BetArPoly.Ydh, Nat sub
    return (Y4 % 81, D3 % 27) if deriv else (Y4 % 81,)


def pair_sum(h0, pt, letters, deriv=True):
    W = defaultdict(lambda: defaultdict(int))
    for w in product(letters, repeat=4):
        wt = pt[w[0]] * pt[w[1]] * pt[w[2]] * pt[w[3]]
        if wt: W[key(h0, w, deriv)][w[0]] += wt
    S = 0
    for k, row in W.items():
        tot = sum(row.values()); S += tot * tot - sum(x * x for x in row.values())
    return S


def bucket_TOT(h0, pt, letters):  # the Lean TOTN formula (phi, cand, L), as in e352
    def st(v):
        E = Ew(v)
        return (sum(3 ** i * pow(h0, E[i], 27) for i in range(3)) % 27
                + 27 * (sum(3 ** i * E[i] * pow(h0, max(E[i] - 1, 0), 9) for i in range(2)) % 9))

    def phi(a, s):
        Y, D = s % 27, s // 27
        return ((pow(h0, a, 81) * (1 + 3 * Y)) % 81,
                (a * pow(h0, max(a - 1, 0), 27) * (1 + 3 * Y) + 3 * pow(h0, a, 27) * D) % 27)

    def cand(b, p):
        Y = (p[0] * (pow(h0, 54 - b % 54, 81)) % 81 + 80) % 81 // 3 % 27
        r = (p[1] + 729 - b * (pow(h0, max(b - 1, 0), 27)) * (1 + 3 * Y) % 27) % 27
        return Y + 27 * (r // 3 * (pow(h0, 6 - b % 6, 9)) % 9)
    L = [0] * 243
    for v in product(letters, repeat=3): L[st(v)] += pt[v[0]] * pt[v[1]] * pt[v[2]]
    T = 0
    for a in letters:
        for b in letters:
            if a == b: continue
            for s in range(243):
                c = cand(b, phi(a, s))
                if phi(b, c) == phi(a, s): T += pt[a] * pt[b] * L[s] * L[c]
    return T


if __name__ == '__main__':
    t = Fr(251, 500); pt = ptab(251, 500); fails = 0
    tabs = json.load(open(sys.argv[1])) if len(sys.argv) > 1 else None
    if tabs: assert tabs['pt'] == pt, "pt table differs from the Lean literal source"
    print("(3) rounding:", end=" ")
    gaps = [Fr(pt[a], SC) - (1 - t) * t ** (a - 1) for a in range(1, A + 1)]
    ok3 = all(0 <= g < Fr(1, SC) for g in gaps); fails += not ok3
    print("OK" if ok3 else "FAIL", f"max gap {float(max(gaps)):.2e}")
    print("(2) small brute force (letters 0..8, all 9^8 pairs grouped by first block):")
    sp = ptab(251, 500)[:9]
    for h0 in (2, 11, 20, 5):
        brute = 0; ws = list(product(range(9), repeat=4)); ks = {w: key(h0, w) for w in ws}
        for w in ws:
            for w2 in ws:
                if w[0] != w2[0] and ks[w] == ks[w2]:
                    brute += sp[w[0]] * sp[w[1]] * sp[w[2]] * sp[w[3]] * sp[w2[0]] * sp[w2[1]] * sp[w2[2]] * sp[w2[3]]
        bt = bucket_TOT(h0, sp + [0] * 30, range(9)); fails += brute != bt or brute == 0
        print(f"   h0={h0}: brute {brute}  bucket {bt}  {'OK' if brute == bt else 'MISMATCH'}")
    print("(1) independent grouping vs bucket formula, letters 0..20:")
    Smax = 0
    for h0 in (2, 11, 20):
        S = pair_sum(h0, pt, range(A + 1))
        T = tabs['TOT'][str(h0)] if tabs else bucket_TOT(h0, pt, range(A + 1))
        fails += S != T; Smax = max(Smax, S)
        print(f"   h0={h0}: S = {S}\n          TOT = {T}  {'EQUAL' if S == T else 'MISMATCH'}")
    d = Fr(4, 751) - 81 * (Fr(Smax, SC ** 8) + 8 * t ** A)
    print(f"(4) delta = {float(d):.6e} ({'> 0 OK' if d > 0 else 'FAIL'}); 81*S/SC^8 = {float(81 * Fr(Smax, SC ** 8)):.6f}, "
          f"81*8t^20 = {float(81 * 8 * t ** A):.2e}, 1-A2 = 4/751 = {4 / 751:.6f}")
    fails += not d > 0
    if tabs and Smax != int(open(__file__.replace('e353_cert_audit.py', 'lean/BetArCertK.lean')).read()
                            .split('def Tbd : Nat := ')[1].split()[0]):
        print("   Tbd literal differs from max TOT: FAIL"); fails += 1
    print("Wrong variants (each must FAIL the margin):")
    for h0 in (5, 8, 14, 17, 23, 26):
        S = pair_sum(h0, pt, range(A + 1)); F = 81 * (Fr(S, SC ** 8) + 8 * t ** A)
        bad = F < Fr(4, 751); fails += bad
        print(f"   (W1) h0={h0}: F = {float(F):.6f} vs {4 / 751:.6f}: {'PASSES (bad)' if bad else 'fails (good)'}")
    S = pair_sum(2, pt, range(A + 1), deriv=False); F = 81 * (Fr(S, SC ** 8) + 8 * t ** A)
    bad = F < Fr(4, 751); fails += bad
    print(f"   (W2) no derivative, h0=2: F = {float(F):.6f}: {'PASSES (bad)' if bad else 'fails (good)'}")
    t3 = Fr(1001, 2000); p3 = ptab(1001, 2000); S = pair_sum(2, p3, range(A + 1)); F = 81 * (Fr(S, SC ** 8) + 8 * t3 ** A)
    m3 = 1 - 3 * (1 - t3) / (1 + t3); bad = F < m3; fails += bad
    print(f"   (W3) theta=0.5005, h0=2: F = {float(F):.6f} vs 1-A2 = {float(m3):.6f}: {'PASSES (bad)' if bad else 'fails (good)'}")
    print("TOTAL FAILURES:", fails)
