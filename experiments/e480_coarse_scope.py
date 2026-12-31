"""e480: Lean scoping for the coarse Theorem A_r at theta = 251/500 beyond g = 5 mod 9.  Uses e349's fprime (the
coarse charge f'_r >= f_r, exact folded infinite letters) and refines only non-closing cosets of g = 2 mod 9 and
g = 8 mod 9 (closing: A2 + f'_r < 1).  Reports the leaves (depth, g0 mod 3^(r-1), margin) = the coset family a
BetArCertK-style kernel certificate would need.  Usage: python e480_coarse_scope.py THETA RMAX"""
import sys, time
src = open('e349_coarse_charge.py').read().rsplit('\nmain()', 1)[0]
ns = {}; exec(compile(src, 'e349_coarse_charge.py', 'exec'), ns); fprime = ns['fprime']
th = float(sys.argv[1]); RMAX = int(sys.argv[2]); A2 = 3 * (1 - th) / (1 + th)
print(f"theta={th} 1-A2={1-A2:.6e}")
for root in (2, 5, 8):
    open_ = [root]; leaves = []
    for r in range(3, RMAX + 1):
        t0 = time.time(); nxt = []
        for g0 in open_:
            fp = fprime(r, pow(g0, -1, 3 ** r), th)
            if A2 + fp < 1: leaves.append((r, g0, round(1 - A2 - fp, 6)))
            else: nxt.append((g0, round(fp, 6)))
        print(f"root {root} mod 9, r={r}: computed {len(open_)}, open {nxt} [{time.time()-t0:.1f}s]", flush=True)
        if not nxt: break
        open_ = [g + j * 3 ** (r - 1) for g, _ in nxt for j in range(3)]
    print(f"root {root} mod 9 leaves: {leaves}")
