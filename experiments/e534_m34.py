"""e534: M_3(4), the least span of a base-3 tangent pair of order 4 (Homework II.2 of paper/tangent_pairs_course.md).

Claim (VERIFIED, exhaustive computation, all lengths): M_3(4) = 149. Up to the free value of one tie level, the
minimal pair is unique:
    x = (1, 16, c, 26, 29, 39, 64, 82, 105, 145, 147),  y = (19, 22, c, 32, 67, 87, 96, 102, 125, 135, 149),
    c in {23, 24, 25}  (level 2 is a tie, x_2 = y_2; its value is free in (22, 26)).
Its order is exactly 4 (T_5 = 7370411238), length 11 (t = 10), delta_0 = -18, delta_t = -2.

Definition (Def. II.1.1; Lean TangentPair.IsTangentPair): x_0<..<x_t, y_0<..<y_t positive integers, x_0 != y_0,
x_t != y_t, T_j = sum_i 3^i((-1)^{x_i}C(x_i,j) - (-1)^{y_i}C(y_i,j)) = 0 for 0 <= j <= k. Span N = max(x_t, y_t).

Search: experiments/c/e534_m34_search.c (bottom-up DFS, exact 3-adic carry pruning, no length cap); pruning
lemmas in paper/drafts_m34.md s2.  This script
  (a) runs the C search and re-verifies every reported pair from the raw definition (exact integers);
  (b) controls with the same code: k = 1, 2, 3 must give 107375 / 590 / 23 pairs of span <= 26 / 36 / 72 (the
      e505 counts), least spans 8, 21, 63, and the unique order-3 minimal pair (1,16,18,31,52,61)|(19,22,54,55,62,63);
  (c) wrong variant (NOT a valid rule): delta_0 == 0 mod 54 must lose the known minimal pairs at k = 3 and k = 4;
  (d) an independent pure-Python DFS (no residue tables: every y of the right parity is tried and the partial
      sums T_j are checked directly mod 3^{L+1}) must reproduce the C node counts exactly on small cases;
  (e) the optional state-Chebyshev pruning (R3, valid but slower) must find the same pairs.

Usage:  python3 e534_m34.py controls          (a few seconds)
        python3 e534_m34.py search 4 150      (exhaustive k = 4, span <= 150, ~1 min on 2 cores)
        python3 e534_m34.py verify            (exact check of the minimal pair only)
Run through ./run_capped.sh (see CLAUDE.md s3).
"""
import os
import subprocess
import sys
from math import comb, cos, pi

HERE = os.path.dirname(os.path.abspath(__file__))
BIN = os.path.join(HERE, 'bin', 'e534')
THREADS = 2

MIN4 = [((1, 16, c, 26, 29, 39, 64, 82, 105, 145, 147), (19, 22, c, 32, 67, 87, 96, 102, 125, 135, 149))
        for c in (23, 24, 25)]
MIN3 = ((1, 16, 18, 31, 52, 61), (19, 22, 54, 55, 62, 63))


def T(X, Y, j):
    return sum(3 ** i * ((-1) ** X[i] * comb(X[i], j) - (-1) ** Y[i] * comb(Y[i], j)) for i in range(len(X)))


def verify(X, Y, k):
    """Raw Definition II.1.1 at base 3. Returns (order, first nonzero T) or raises."""
    assert len(X) == len(Y) and len(X) >= 1
    assert X[0] >= 1 and Y[0] >= 1
    assert all(X[i] < X[i + 1] for i in range(len(X) - 1)) and all(Y[i] < Y[i + 1] for i in range(len(Y) - 1))
    assert X[0] != Y[0] and X[-1] != Y[-1]
    for j in range(k + 1):
        assert T(X, Y, j) == 0, (j, T(X, Y, j))
    o = k
    while T(X, Y, o + 1) == 0:
        o += 1
    N = max(X[-1], Y[-1])
    # consistency with the Lean theorems used as sanity checks (not as pruning): Theorem C and Corollary II.3.2
    assert 1 + 4 / (1 - cos(pi / (2 * k))) < N
    assert abs(X[-1] - Y[-1]) < (N - 1) * (1 - cos(pi / (2 * k))) / 2
    # Theorem F (TangentLucas.thmF): delta_0 == 0 mod lcm(2, 3^s), s = ceil(log_3(k+1))
    s = 0
    while 3 ** s < k + 1:
        s += 1
    L = 2 * 3 ** s if s >= 1 else 2
    assert (X[0] - Y[0]) % L == 0
    return o, T(X, Y, o + 1)


def run_c(k, S, stop=1, wrong=0, cheb=0, maxprint=10 ** 6):
    out = subprocess.run([BIN, str(k), str(S), str(stop), str(wrong), str(THREADS), str(maxprint), str(cheb)],
                         capture_output=True, text=True, check=True).stdout
    pairs, summ = [], None
    for line in out.splitlines():
        if line.startswith('PAIR'):
            f = dict(tok.split('=') for tok in line.split()[1:])
            X = tuple(int(v) for v in f['X'].split(','))
            Y = tuple(int(v) for v in f['Y'].split(','))
            pairs.append((int(f['N']), X, Y))
        elif line.startswith('SUMMARY'):
            summ = dict(tok.split('=') for tok in line.split()[1:])
    return pairs, summ


def py_dfs(k, S):
    """Independent DFS straight from the definition: no residue tables, direct mod 3^{L+1} test on the partial
    sums, y restricted only by parity (Lemma II.1.2). Canonical x_0 = 1 < y_0; closed prefixes are not extended.
    Returns (number of nodes, list of pairs)."""
    c = [[(-1) ** n * comb(n, j) for j in range(k + 1)] for n in range(S + 1)]
    nodes = [0]
    found = []

    def rec(L, px, py, Tp, X, Y):
        m = 3 ** (L + 1)
        xs = [1] if L == 0 else range(px + 1, S + 1)
        for x in xs:
            for y in range(py + 1, S + 1):
                if (x - y) % 2:
                    continue
                if L == 0 and y <= x:
                    continue
                T2 = [Tp[j] + 3 ** L * (c[x][j] - c[y][j]) for j in range(k + 1)]
                if any(v % m for v in T2):
                    continue
                nodes[0] += 1
                if x != y and not any(T2):
                    found.append((max(x, y), X + (x,), Y + (y,)))
                    continue
                rec(L + 1, x, y, T2, X + (x,), Y + (y,))
    rec(0, 0, 0, [0] * (k + 1), (), ())
    return nodes[0], found


def controls():
    ok = True

    def check(name, cond):
        nonlocal ok
        print(('PASS ' if cond else 'FAIL ') + name, flush=True)
        ok = ok and cond

    # (b) known counts and minima, stop=0 (e505 conventions: closed prefixes are extended)
    for k, S, npairs, mn in [(1, 26, 107375, 8), (2, 36, 590, 21), (3, 72, 23, 63)]:
        pairs, sm = run_c(k, S, stop=0, maxprint=0)
        check(f'k={k} S={S}: npairs={sm["npairs"]} (want {npairs}), minspan={sm["minspan"]} (want {mn})',
              int(sm['npairs']) == npairs and int(sm['minspan']) == mn)
    pairs, sm = run_c(3, 72, stop=1)
    mins = [(X, Y) for N, X, Y in pairs if N == 63]
    check(f'k=3: unique minimal pair {MIN3}', mins == [MIN3])
    for N, X, Y in pairs:
        o, _ = verify(X, Y, 3)
        assert N == max(X[-1], Y[-1])
    check(f'k=3: all {len(pairs)} reported pairs (span <= 72, stop=1) verified exactly', True)
    # (c) wrong variant: delta_0 == 0 mod 54 is NOT valid and must lose the minimal pairs
    _, sm = run_c(3, 72, stop=1, wrong=54)
    check(f'wrong variant 54 | delta_0 at k=3, S=72: minspan={sm["minspan"]} (must not be 63)', sm['minspan'] != '63')
    # (d) independent Python DFS: node counts and pairs
    for k, S in [(2, 30), (3, 50), (4, 60), (4, 70)]:
        nn, fp = py_dfs(k, S)
        pairs, sm = run_c(k, S, stop=1)
        check(f'independent py DFS k={k} S={S}: nodes {nn} vs C {sm["nodes"]}; pairs {len(fp)} vs {len(pairs)}',
              nn == int(sm['nodes']) and sorted(fp) == sorted(pairs))
    # minimal order-4 pair from the raw definition
    for X, Y in MIN4:
        o, t5 = verify(X, Y, 4)
        check(f'order-4 pair {X}|{Y}: exact order {o}, T_{o+1} = {t5}, span {max(X[-1], Y[-1])}', o == 4)
    print('ALL CONTROLS PASS' if ok else 'SOME CONTROL FAILED')
    return ok


def search(k, S, cheb=0, wrong=0):
    pairs, sm = run_c(k, S, stop=1, cheb=cheb, wrong=wrong)
    print('SUMMARY', sm)
    spans = sorted(set(N for N, _, _ in pairs))
    for N, X, Y in sorted(pairs):
        o, tn = verify(X, Y, k)
        print(f'  N={N} t={len(X)-1} order={o} T_{o+1}={tn} X={X} Y={Y}')
    print(f'k={k}, all lengths, span <= {S}: {len(pairs)} pairs (closed prefixes not extended), spans {spans}')
    if spans:
        print(f'=> M_3({k}) = {spans[0]} (exhaustive; every reported pair re-verified exactly)')
    else:
        print(f'=> M_3({k}) > {S}')


if __name__ == '__main__':
    cmd = sys.argv[1] if len(sys.argv) > 1 else 'controls'
    if cmd == 'controls':
        sys.exit(0 if controls() else 1)
    elif cmd == 'search':
        k, S = int(sys.argv[2]), int(sys.argv[3])
        cheb = int(sys.argv[4]) if len(sys.argv) > 4 else 0
        wrong = int(sys.argv[5]) if len(sys.argv) > 5 else 0
        search(k, S, cheb, wrong)
    elif cmd == 'verify':
        for X, Y in MIN4:
            print(X, Y, verify(X, Y, 4))
