"""Steep one-U cycles (RR)^{m1} X (RR)^{m2} Y, {X, Y} = {RU, UR}: R-fraction (m1+m2+1)/(m1+m2+2).
Admissible base gaps in [-DMAX, DMAX].  Usage: steep2.py SMIN SMAX DMAX   (S = m1 + m2)"""
import sys
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from steep import admissible, cycle_states

SMIN, SMAX, DMAX = map(int, sys.argv[1:4])
for S in range(SMIN, SMAX + 1):
    for m1 in range(0, S + 1):
        for X, Y in (('RU', 'UR'), ('UR', 'RU')):
            w = ['RR'] * m1 + [X] + ['RR'] * (S - m1) + [Y]
            hits = []
            for d0 in range(-DMAX, DMAX + 1):
                # gap must stay != 0 on the cycle
                if d0 == 0 or d0 + (1 if X == 'RU' else -1) == 0: continue
                if all(admissible(d, G) for d, G in cycle_states(d0, w)): hits.append(d0)
            if hits:
                print(f"S={S} R-frac {S+1}/{S+2}  RR^{m1} {X} RR^{S-m1} {Y}: {len(hits)} gaps, smallest |d|: "
                      f"{sorted(hits, key=abs)[:4]}", flush=True)
    print(f"S={S} done", flush=True)
