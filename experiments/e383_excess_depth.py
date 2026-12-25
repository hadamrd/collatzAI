"""e383: Excess jet-collision depth of charged equal-sum prefix pairs, maximized over shell-1 lenses.

For a pair (u, u') of length k (first letters a != b, a = b mod 6, equal total sums), the relation left for the
tails is the identity to depth e(h0) = min(v3 D(h0) - k, v3 D'(h0) - (k-1)), where D is the collision polynomial
(e382). An exact double root would make e unbounded (e382: none found for k <= 4, letters <= 9).
We compute E(u,u') = max over h0 in shell 1 (h0 = 2, 5 mod 9) of e(h0), by a digit tree on h0 mod 3^N.
D(h0) mod 3^N and D'(h0) mod 3^(N-1) depend only on h0 mod 3^N, and both exact orders are certified
inside the tree.
Also printed: the weighted mass sum_{pairs} P(u)P(u') 3^(E) per length k (the quantity a depth-budget
argument must control).
Usage: python e383_excess_depth.py KMAX LMAX"""
import sys, itertools
from collections import defaultdict, Counter

def poly(u, v):
    S = list(itertools.accumulate(u)); T = list(itertools.accumulate(v)); c = defaultdict(int)
    for i in range(len(u)): c[S[i]] += 3 ** i; c[T[i]] -= 3 ** i
    return [(e, a) for e, a in c.items() if a]

def ev(c, h, M):  return sum(a * pow(h, e, M) for e, a in c) % M
def evd(c, h, M): return sum(a * e * pow(h, e - 1, M) for e, a in c if e) % M

def maxdepth(c, k, cap=40):
    """max over h0 in shell 1 of min(v3 D - k, v3 D' - (k-1)), capped."""
    best = -1; frontier = [(2, 2), (5, 2)]          # (h mod 3^N, N), shell-1 classes mod 9
    while frontier:
        h, N = frontier.pop()
        M = 3 ** N; d = ev(c, h, M); dd = evd(c, h, M)
        # e >= t is certified at precision N if D = 0 mod 3^(k+t) and D' = 0 mod 3^(k-1+t), with k + t <= N
        t = 0
        while k + t + 1 <= N and d % 3 ** (k + t + 1) == 0 and dd % 3 ** (k + t) == 0: t += 1
        if k + t < N or t >= cap:                   # depth decided at this precision (or cap reached)
            best = max(best, t if (d % 3 ** k == 0 and dd % 3 ** (k - 1) == 0) else -1); continue
        frontier += [(h + j * M, N + 1) for j in range(3)]
    return best

def main():
    KM, LM = int(sys.argv[1]), int(sys.argv[2])
    P = lambda w: 0.5 ** sum(w)
    for k in range(2, KM + 1):
        bysum = defaultdict(list)
        for w in itertools.product(range(1, LM + 1), repeat=k): bysum[sum(w)].append(w)
        hist = Counter(); mass = defaultdict(float); top = []
        for ws in bysum.values():
            for u in ws:
                for v in ws:
                    if u[0] - v[0] < 6 or (u[0] - v[0]) % 6: continue
                    E = maxdepth(poly(u, v), k); hist[E] += 1; mass[E] += 2 * P(u) * P(v)
                    top.append((E, u, v))
        top.sort(reverse=True)
        print(f"k={k}: pairs={sum(hist.values())}  E histogram {dict(sorted(hist.items()))}")
        print(f"   weighted mass by E: { {e: f'{m:.2e}' for e, m in sorted(mass.items())} }   max E pairs: {top[:3]}", flush=True)
if __name__ == "__main__": main()
