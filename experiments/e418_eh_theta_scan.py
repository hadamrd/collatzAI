"""e418: theta scan of the untied D'-tree energy E[E_H] across theta = 1/2 (wall.md 7, CONJ H uniformity).
MC over untied pairs (distinct first letters), shell s = env S (default 1); prints mean, median, max and the weighted tail 3^j P(E_H >= 3^j).
Usage: N=300000 [S=1] python e418_eh_theta_scan.py THETA
"""
import sys, time, math
sys.argv = ['x', sys.argv[1], __import__('os').environ.get('S', '1'), '0', '10']
src = open(__import__('os').path.join(__import__('os').path.dirname(__file__) or '.', 'e414_fixed_word_envelope.py')).read().split('cases = [')[0]
exec(compile(src, 'e414', 'exec'))
N = int(__import__('os').environ.get('N', '3000')); t0 = time.time(); vals = []; n = 0
while n < N:
    w, wp = word(), word()
    if w[0] == wp[0]: continue
    n += 1; vals.append(envelope(acc(w), acc(wp))[0])
vals.sort(); m = sum(vals) / N
print(f"theta={th} s={s}: N={N} mean E_H={m:.3f} median={vals[N//2]:.2f} max={vals[-1]:.1f}  time {time.time()-t0:.0f}s")
for j in range(0, 12):
    pj = sum(v >= 3 ** j for v in vals) / N
    if pj: print(f"  3^{j} P(E_H >= 3^{j}) = {3**j*pj:.3f}")
