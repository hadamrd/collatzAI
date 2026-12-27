"""e420: does lingering of the difference walk at a resonant value renew E_H?  (wall.md 7.2)
Pairs: first letters (a, b) with Z = a - b in {6 (resonant, v3=1, even), 4 (even, v3=0), 3 (odd)}, then t letter ties (equal
random letters), then independent random tails.  Reports mean and median E_H over random ties/tails for t = 0..8.
An A2-type renewal at nonzero z would show E_H growing ~3x per tie letter; harmless lingering shows E_H flat in t.
Usage: python e420_resonant_linger.py THETA NREP
"""
import sys, random, statistics
th, NREP = sys.argv[1], int(sys.argv[2])
sys.argv = ['x', th, '1', '0', '10']
exec(compile(open(__file__.replace('e420_resonant_linger.py', 'e414_fixed_word_envelope.py')).read().split('cases = [')[0], 'e414', 'exec'))
random.seed(7)
for a, b in ((7, 1), (5, 1), (4, 1)):
    print(f"first letters ({a},{b}), Z0 = {a-b}")
    for t in range(0, 9):
        vals = []
        for _ in range(NREP):
            ties = word()[:t]; tw, tw2 = word(), word()
            while tw2[0] == tw[0]: tw2 = word()
            w = [a] + ties + tw; wp = [b] + ties + tw2
            vals.append(envelope(acc(w[:40]), acc(wp[:40]))[0])
        print(f"   t={t}: mean E_H = {statistics.mean(vals):9.2f}  median = {statistics.median(vals):6.1f}  max = {max(vals):.0f}")
