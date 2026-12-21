"""e299: orders 19 item S -- weighted statistics for the g = 2 excess decay rate and sigma(2).

Input data/e283_g2_K18.txt (g = 2, k <= 17, theta in {.5,.501,.505,.51,.55,.6}); excess e_k = lambda_k/Mbar_k - 1.
Raw estimate: ratio r_k = e_{k+1}/e_k (drifts if a second mode is present).
Weighted estimates designed to cancel the leading correction:
 (A) Aitken Delta^2 of the ratio sequence: r*_k = r_k - (r_{k+1}-r_k)^2/(r_{k+2}-2r_{k+1}+r_k);
 (P) two-mode Prony on 4 consecutive excesses: e_{k+2} = p e_{k+1} + q e_k solved on windows (k..k+3),
     modes = roots of x^2 - p x - q (exact if e_k = a r^k + b s^k);
 (T) tail-corrected log prod: sum_{k<=17} log(1+e_k) + e_17 r/(1-r) with r from (P), for the sigma-type limit
     Pi lambda_k/Mbar_k (raw Richardson is not used: the sum is not polynomial in 1/k).
Control: the same estimators on a synthetic e_k = 0.003 (0.85)^k - 0.004 (0.6)^k must return 0.85 and 0.6.
Usage: python e299_weighted_rates.py
"""
import re, numpy as np
def parse(path):
    out = {}; cur = None
    for line in open(path):
        m = re.match(r'# g=(\d+) theta=([\d.]+)', line)
        if m: cur = {}; out[float(m.group(2))] = cur; continue
        p = line.split()
        if cur is not None and len(p) == 7 and p[0].isdigit(): cur[int(p[0])] = (float(p[3]), float(p[4]))
    return out
def est(e, ks):
    r = e[1:]/e[:-1]
    ait = [r[i] - (r[i+1]-r[i])**2/(r[i+2]-2*r[i+1]+r[i]) for i in range(len(r)-2)]
    pr = []
    for i in range(len(e)-3):
        A = np.array([[e[i+1], e[i]], [e[i+2], e[i+1]]]); b = np.array([e[i+2], e[i+3]])
        p, q = np.linalg.solve(A, b); disc = p*p + 4*q
        pr.append(sorted(np.roots([1, -p, -q]), key=lambda z: -abs(z)) if True else None)
    return r, ait, pr
ks = np.arange(8, 18)
syn = 0.003*0.85**ks - 0.004*0.6**ks
r, ait, pr = est(syn, ks)
print("control synthetic (0.85, 0.6): raw ratios", " ".join(f"{x:.3f}" for x in r[-4:]), "| Aitken", " ".join(f"{x:.4f}" for x in ait[-3:]),
      "| Prony", " ".join(f"({abs(a):.4f},{abs(b):.4f})" for a, b in pr[-2:]))
T = parse('data/e283_g2_K18.txt')
for th in sorted(T):
    t = T[th]; e = np.array([t[k][0]/t[k][1] - 1 for k in ks])
    r, ait, pr = est(e, ks)
    print(f"\ntheta={th}: e_k (k=8..17) = " + " ".join(f"{x:+.2e}" for x in e))
    print("   raw ratio e_{k+1}/e_k  : " + " ".join(f"{x:.3f}" for x in r))
    print("   Aitken (A)            : " + " ".join(f"{x:.3f}" for x in ait))
    print("   Prony modes (P)       : " + " ".join(f"({a.real:+.3f}{'' if abs(a.imag)<1e-9 else f'{a.imag:+.2f}i'},{b.real:+.3f}{'' if abs(b.imag)<1e-9 else f'{b.imag:+.2f}i'})" for a, b in pr))
    L = sum(np.log(1+t[k][0]/t[k][1]-1) for k in range(2, 18))
    a = pr[-1][0]
    if abs(a.imag) < 1e-9 and 0 < a.real < 1:
        tail = e[-1]*a.real/(1-a.real)
        print(f"   log prod_(k<=17) lambda/Mbar = {L:+.5f}; tail-corrected (r = {a.real:.3f}) {L+tail:+.5f}  -> prod {np.exp(L+tail):.5f}")
    else:
        print(f"   log prod_(k<=17) = {L:+.5f}; leading Prony mode not a real rate in (0,1): no tail correction")
