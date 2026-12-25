"""e381: Charged coefficient f'_r at theta = 1/2 to depth r = 10, by truncating letters instead of folding them.

f'_r = 3^r sum_{Delta != 0, 6 | Delta} w(Delta) C_{r-1}(Phi_Delta)   (half_ae_lq.md §8.2; the mod-6 rule is BetA10b.T3b_imp)
with letters 1..K (K = 64), so w(Delta) = sum_{a-b=Delta} P_a P_b, and nu_{r-1} built from the truncated letters.
- Truncation error: every dropped term carries a letter > K. The total is <= 3^r * 2r * theta^K (< 1e-12 for r <= 10, K = 64).
- Memory is O(3^(2r-3)) floats: 1 GB at r = 10. e349's folded code needed ~50 GB at r = 8.
- Check: agrees with e371 / e380 at r = 5..7, which use exact folded letters (printed as diff).
- R_r = f'_r / (27 W6 3^-r), W6 = sum_{a != b, 6 | a-b} P_a P_b.
Usage:
  python e381_charge_deep.py branch R1 R2 g1 g2 ...    # R_r along 3-adic points g (integers), r = R1..R2
  python e381_charge_deep.py sup R                     # max / mean of R_r over all shell-1 classes mod 3^(r-2)
"""
import sys, time, numpy as np

K = 64; TH = 0.5
P = np.array([(1 - TH) * TH ** (x - 1) for x in range(1, K + 1)])

def joint_law(r, h):
    """nu_{r-1} on (Y mod 3^(r-1), D mod 3^(r-2)), index Y + 3^(r-1) * D. h is h0 mod 3^r."""
    M = 3 ** r; law = np.ones(1)
    for k in range(r - 1):              # level k -> k+1
        q, qd, pk = 3 ** (k + 1), 3 ** k, 3 ** k
        idx = np.arange(law.size, dtype=np.int64); Y = idx % pk; D = idx // pk; base = 1 + 3 * Y
        new = np.zeros(q * qd)
        for x in range(1, K + 1):
            hx = pow(h, x, M) % (q * 3); hx1 = pow(h, x - 1, M) % (q * 3)
            tg = (hx * base) % q + q * ((x * hx1 * base + 3 * hx * D) % qd)
            new += np.bincount(tg, weights=P[x - 1] * law, minlength=q * qd)
        law = new
    return law

def fprime(r, g):
    M = 3 ** r; h = pow(g, -1, M); m1, m2 = 3 ** (r - 1), 3 ** (r - 2)
    nu = joint_law(r, h)
    mu = nu.reshape(m2, m1).sum(0); Qv = m1 * float(mu @ mu)        # value Q_{r-1}(g) (truncated letters)
    ws = {}
    for dl in range(-(K - 1), K):
        if dl and dl % 6 == 0:
            ws[dl] = sum(P[a - 1] * P[a - dl - 1] for a in range(1, K + 1) if 1 <= a - dl <= K)
    tot = 0.0; CH = 1 << 23
    for s0 in range(0, nu.size, CH):                  # chunked to keep memory O(nu)
        idx = np.arange(s0, min(s0 + CH, nu.size), dtype=np.int64); Y = idx % m1; D = idx // m1; A = 1 + 3 * Y
        for dl, w in ws.items():
            hd = pow(h, dl, M); hd1 = pow(h, dl - 1, M)
            Yn = ((hd * A - 1) // 3) % m1                 # hd = 1 mod 9, so exact
            Dn = (hd * D + (dl // 3) * hd1 * A) % m2
            tot += w * float(nu[s0:s0 + idx.size] @ nu[Yn + m1 * Dn])
    W6 = sum(P[a - 1] * P[b - 1] for a in range(1, K + 1) for b in range(1, K + 1) if a != b and (a - b) % 6 == 0)
    f = M * tot
    return f, f / (27 * W6 * 3.0 ** -r), Qv

if __name__ == "__main__":
    mode = sys.argv[1]
    if mode == "branch":
        r1, r2 = int(sys.argv[2]), int(sys.argv[3])
        for g in map(int, sys.argv[4:]):
            for r in range(r1, r2 + 1):
                t = time.time(); f, R, Qv = fprime(r, g)
                print(f"g={g} (mod 3^{r-2} = {g % 3**(r-2)}) r={r}: f'={f:.6e} R={R:.4f}  Q_(r-1)={Qv:.4f}  [{time.time()-t:.0f}s]", flush=True)
    else:
        r = int(sys.argv[2]); Mc = 3 ** (r - 2)
        out = sorted(((fprime(r, g)[1], g) for g in range(Mc) if g % 3 == 2 and (g + 1) % 9), reverse=True)
        Rs = np.array([x[0] for x in out])
        print(f"r={r}: {len(out)} classes  mean R={Rs.mean():.4f}  max R={Rs[0]:.4f} at g={out[0][1]}  min R={Rs[-1]:.4f}", flush=True)
        print("top", [(round(a, 3), g) for a, g in out[:6]], flush=True)
