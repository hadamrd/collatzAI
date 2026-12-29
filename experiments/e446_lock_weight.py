"""e446: loop weight of the offset-6 lock (conditional_theorem.md section 7, decisive test; wall.md 7.29).
Pairs: b1 = a1 + 6, then b_i = a_i for i = 2..t+1 (difference walk frozen at Z = -6 for t letters), then independent
letters.  For each lock length t, measure the deepest degree->=2 node depth d of the D'-tree (e427's deepest()) and the
deep weight W_t = E[3^(d+1) 1{d >= 0}] (subtree weight ~ 3^sigma, wall 6).
Claim tested: per lock letter W grows by a factor g.  Lock letters cost (sum p^2) each, so the lock channel converges iff
(sum p^2) * g < 1; at theta = 1/2 that is g < 3 (g = 3 exactly = an A2-renewal with margin 1 - A2).
Control: t = 0 must reproduce e427c's P(d >= 0 | b1 = a1 + 6) order of magnitude.
PAT=real (env): the observed survivor shape Z = (-6, -5, -6, frozen for t letters) (wall 7.29: 18 of 37 survivors).
PAT=freeze (default) freezes from letter 2: 0 deep events in 1e5 per t >= 1 at theta = 1/2 -- the wrong shape.
Wrong variant: offset Z = -7 (odd, not a mod-6 resonance): W must not grow with t.
Usage: python e446_lock_weight.py THETA S NPER TMAX [OFFSET] [seed]
"""
import sys, random
th, s, NPER, TMAX = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
OFF = int(sys.argv[5]) if len(sys.argv) > 5 else 6; seed = int(sys.argv[6]) if len(sys.argv) > 6 else 5
import os; PAT = os.environ.get('PAT', 'freeze')
src = open(__file__.replace('e446_lock_weight.py', 'e427_dprime_repulsion.py')).read().split('import os')[0]
src = src.replace("__file__.replace('e427_dprime_repulsion.py', 'e414_fixed_word_envelope.py')", repr(__file__.replace('e446_lock_weight.py', 'e414_fixed_word_envelope.py')))
sys.argv = ['x', th, str(s), '0']; exec(compile(src.replace('random.seed(seed)', 'random.seed(%d)' % seed), 'e427', 'exec'))
print(f"theta={th} s={s} offset={OFF} N/t={NPER}")
prev = None
for t in range(TMAX + 1):
    hist = {}; W = 0.0; n = 0
    while n < NPER:
        w, wp = word(), word()
        wp[0] = w[0] + OFF
        if PAT == 'real':           # the observed survivor shape Z = (-6, -5, -6, then frozen): b2 = a2 - 1, b3 = a3 + 1
            if w[1] < 2: continue
            wp[1] = w[1] - 1; wp[2] = w[2] + 1
            for i in range(3, 3 + t): wp[i] = w[i]
        else:
            for i in range(1, t + 1): wp[i] = w[i]
        n += 1; d = deepest(acc(w), acc(wp), True); hist[d] = hist.get(d, 0) + 1
        if d >= 0: W += 3 ** (d + 1)
    W /= NPER; P0 = sum(v for k, v in hist.items() if k >= 0) / NPER
    g = (W / prev) if prev else float('nan'); prev = W if W > 0 else prev
    print(f" t={t:2d}: P(d>=0)={P0:.4f}  W_t={W:.4f}  growth W_t/W_(t-1)={g:.3f}  hist={dict(sorted(hist.items()))}", flush=True)
