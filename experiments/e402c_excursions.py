"""e402c: exhaustive test of CONJ N <= 3 on closed excursions (wall.md 4).
Tied stretches contribute nothing to D, so a pair's collision function is fixed by its excursions. A closed excursion is a
pair of words of equal length E, equal letter parities at every position, equal totals, first letters distinct.
We take all of them with letters <= LMAX and compute N (power-moment coordinate of e402b, cross-checked in e402b).
Usage: python e402c_excursions.py E LMAX
"""
import sys, itertools
from collections import defaultdict
sys.path.insert(0, __import__('os').path.dirname(__file__))
from e402b_cluster_search import Nu
E_, LM = int(sys.argv[1]), int(sys.argv[2])
groups = defaultdict(list)
for w in itertools.product(range(1, LM + 1), repeat=E_):
    groups[(tuple(x % 2 for x in w), sum(w))].append(w)
hist = defaultdict(int); worst = None; npairs = 0
for g in groups.values():
    for i in range(len(g)):
        for k in range(i + 1, len(g)):
            w, wp = g[i], g[k]
            if w[0] == wp[0]: continue
            S = list(itertools.accumulate(w)); Sp = list(itertools.accumulate(wp))
            m, N, c = Nu(S, Sp); hist[N] += 1; npairs += 1
            gap = min(c[4:]) - min(c[:4])
            if worst is None or gap < worst[0]: worst = (gap, w, wp, m, N)
print(f"E={E_} letters<={LM}: {npairs} closed excursions, N histogram {dict(sorted(hist.items()))}; closest to N>=4: {worst}")
