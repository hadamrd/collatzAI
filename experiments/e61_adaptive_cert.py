"""Exp 61: covering certificates on an ADAPTIVE partition of the 3-adic units (potential + variable depth).

Unifies two certificate types:
  * ours (e56/e58): a potential V on ALL residues mod 3^m (uniform depth, credit carried between steps);
  * Applegate-Lagarias 2003 (Def 3.2): a prefix code of residue classes (variable depth) but no potential
    (each block must pay for itself, their eq. (11)).
Here: V lives on the leaves of a ternary prefix code P (cells = x mod 3^d, d varying). One step from leaf w (depth d):
  adversary reveals digit d (lift, max), player picks a live letter a <= 12 (min), child y = (2^a x - 1)/3 is then
  known mod 3^d. If P's cell containing y has depth <= d it is determined; otherwise the adversary picks the worst
  leaf below the known prefix (max). F^p V = V + c on all leaves  =>  covering rate <= c/p (same soundness argument
  as Lean `cover`: the player's information is a subset of the truth; INFERENCE until formalized for adaptive P).
Exact values by integer relative value iteration + period detection (as e56/e58).
Refinement: split every leaf on a max-mean cycle of the optimal policy graph.

Usage: python e61_adaptive_cert.py validate            # uniform depth m = 2..8 must reproduce v_m
       python e61_adaptive_cert.py grow START MAXLEAVES # adaptive refinement from uniform depth START
"""
import sys, hashlib
from fractions import Fraction
import numpy as np

A = 12
INF = 1 << 40


class Partition:
    def __init__(self, leaves):
        self.leaves = sorted(leaves)                     # list of (d, r), r mod 3^d, r % 3 != 0
        self.build()

    def build(self):
        L = self.leaves; lid = {w: i for i, w in enumerate(L)}
        internal = set()
        for d, r in L:
            for j in range(1, d):
                internal.add((j, r % 3 ** j))
        assert not (internal & set(lid)), "not a prefix code"
        internal = sorted(internal, key=lambda w: -w[0])  # deepest first
        nid = dict(lid); base = len(L)
        for i, w in enumerate(internal):
            nid[w] = base + i
        self.nid = nid; self.L = len(L); self.internal = internal
        self.ichild = np.array([[nid[(d + 1, r + t * 3 ** d)] for t in range(3)] for d, r in internal],
                               dtype=np.int64).reshape(-1, 3)
        self.ilevels = {}
        for i, (d, r) in enumerate(internal):
            self.ilevels.setdefault(d, []).append(i)
        # transition table: tgt[leaf, t, a-1] = node index or -1
        tgt = np.full((self.L, 3, A), -1, dtype=np.int64)
        for i, (d, r) in enumerate(L):
            M = 3 ** d
            for t in range(3):
                R = r + t * M                            # x mod 3^(d+1)
                for a in range(1, A + 1):
                    u = (1 << a) * R
                    if u % 3 != 1:
                        continue
                    y = (u - 1) // 3                     # known mod 3^d
                    if y % 3 == 0:
                        continue                         # dead child
                    for j in range(1, d + 1):
                        w = (j, y % 3 ** j)
                        if w in lid:
                            tgt[i, t, a - 1] = lid[w]; break
                    else:
                        tgt[i, t, a - 1] = nid[(d, y % M)]   # internal node: adversary picks the leaf below
        self.tgt = tgt
        self.cost = np.arange(1, A + 1, dtype=np.int64)

    def node_values(self, V):
        U = np.empty(self.L + len(self.internal), dtype=np.int64)
        U[:self.L] = V
        for d in sorted(self.ilevels, reverse=True):
            idx = np.array(self.ilevels[d])
            U[self.L + idx] = U[self.ichild[idx]].max(axis=1)
        return U

    def F(self, V):
        U = self.node_values(V)
        vals = np.where(self.tgt >= 0, self.cost[None, None, :] + U[np.maximum(self.tgt, 0)], INF)
        W = vals.min(axis=2).max(axis=1)
        assert (W < INF).all()
        return W

    def exact(self, maxit=20000):
        V = np.zeros(self.L, dtype=np.int64); cum = 0; seen = {}; self.shifts = []
        for it in range(maxit):
            key = hashlib.sha1(V.tobytes()).digest()
            if key in seen:
                it0, cum0 = seen[key]; p, c = it - it0, cum - cum0
                W = V.copy(); chain = [V.copy()]
                for _ in range(p):
                    W = self.F(W)
                    chain.append(W)
                assert (W == V + c).all()                # exact: F^p V = V + c
                self.chain_shifts = self.shifts[it0:it]           # F(chain[k]) = chain[k+1] + shift_k
                return Fraction(c, p), chain[:p], p
            seen[key] = (it, cum)
            W = self.F(V); mn = int(W.min()); cum += mn; V = W - mn; self.shifts.append(mn)
        raise RuntimeError("no period")

    def policy_next(self, V):
        """Optimal-policy successor leaf and step cost for every leaf (adversary resolves internal targets)."""
        U = self.node_values(V)
        vals = np.where(self.tgt >= 0, self.cost[None, None, :] + U[np.maximum(self.tgt, 0)], INF)
        amin = vals.argmin(axis=2)                       # (L,3)
        best = vals.min(axis=2)
        tstar = best.argmax(axis=1)
        nxt = np.empty(self.L, dtype=np.int64); cst = np.empty(self.L, dtype=np.int64)
        for i in range(self.L):
            a = amin[i, tstar[i]]; node = self.tgt[i, tstar[i], a]
            while node >= self.L:                        # descend to the worst leaf
                ch = self.ichild[node - self.L]
                node = ch[np.argmax(U[ch])]
            nxt[i] = node; cst[i] = a + 1
        return nxt, cst

    def critical_leaves(self, chain):
        cycles = []
        for V in chain:
            cycles += self.policy_cycles(V)
        top = max(mu for mu, _ in cycles)
        crit = {x for mu, cyc in cycles if mu == top for x in cyc}
        esc = set()                                      # escape targets: leaves the player could move to
        for i in crit:
            for node in self.tgt[i].ravel():
                if 0 <= node < self.L:
                    esc.add(int(node))
        return crit | esc, top

    def policy_cycles(self, V):
        nxt, cst = self.policy_next(V)
        color = np.zeros(self.L, dtype=np.int8); out = []
        for s in range(self.L):
            path = []; x = s
            while color[x] == 0:
                color[x] = 1; path.append(x); x = nxt[x]
            if color[x] == 1:                            # new cycle found
                cyc = path[path.index(x):]
                out.append((Fraction(int(cst[cyc].sum()), len(cyc)), cyc))
            for y in path:
                color[y] = 2
        return out


def uniform(m):
    return [(m, r) for r in range(3 ** m) if r % 3]


def refine(leaves, crit_idx):
    out = []
    for i, (d, r) in enumerate(leaves):
        if i in crit_idx:
            out += [(d + 1, r + t * 3 ** d) for t in range(3)]
        else:
            out.append((d, r))
    return out


def compress(m, log):
    """Top-down coarsening of the exact uniform-m certificate, checked as a sub-solution chain:
    F'(V'_k) <= V'_{k+1} + s_k for all k (cyclically)  =>  F'^p V'_0 <= V'_0 + c  =>  rate <= c/p (same rate)."""
    U = Partition(uniform(m)); val, chain, p = U.exact(); sh = U.chain_shifts
    M = 3 ** m
    full = [np.zeros(M, dtype=np.int64) for _ in range(p)]
    for k in range(p):
        for i, (d, r) in enumerate(U.leaves):
            full[k][r] = chain[k][i]
    log(f"uniform m={m}: {U.L} leaves, rate {val}, period {p}, sum shifts {sum(sh)}")

    def vals(P):
        out = []
        for k in range(p):
            v = np.empty(P.L, dtype=np.int64)
            for i, (d, r) in enumerate(P.leaves):
                v[i] = full[k][r::3 ** d].max() if d < m else full[k][r]
            out.append(v)
        return out

    def violators(P):
        Vs = vals(P); bad = set()
        for k in range(p):
            lhs = P.F(Vs[k]); rhs = Vs[(k + 1) % p] + sh[k]
            bad |= set(np.nonzero(lhs > rhs)[0].tolist())
        return bad

    leaves = list(U.leaves); frozen = set()
    for rnd in range(4 * m):
        # propose: merge every sibling triple of leaves at the same depth whose parent is not frozen
        by_parent = {}
        for d, r in leaves:
            if d > 2:
                by_parent.setdefault((d - 1, r % 3 ** (d - 1)), []).append((d, r))
        cand = {par for par, ch in by_parent.items() if len(ch) == 3 and par not in frozen}
        if not cand:
            break
        while cand:
            trial = [w for w in leaves if not (w[0] > 2 and (w[0] - 1, w[1] % 3 ** (w[0] - 1)) in cand)] + sorted(cand)
            P = Partition(trial); bad = violators(P)
            if not bad:
                leaves = trial; break
            # unmerge merged cells that violate or that violators look into
            drop = set()
            for i in bad:
                w = P.leaves[i]
                if w in cand:
                    drop.add(w)
                for node in P.tgt[i].ravel():
                    if 0 <= node < P.L and P.leaves[node] in cand:
                        drop.add(P.leaves[node])
            if not drop:
                drop = set(list(cand)[: max(1, len(cand) // 2)])
            cand -= drop; frozen |= drop
        depths = [d for d, _ in leaves]
        log(f"round {rnd}: leaves {len(leaves)} (uniform {U.L}), depth {min(depths)}..{max(depths)}, rate <= {val}")
    return leaves, val


if __name__ == "__main__":
    mode = sys.argv[1]
    if mode == "validate":
        known = {2: Fraction(3), 3: Fraction(8, 3), 4: Fraction(5, 2), 5: Fraction(5, 2), 6: Fraction(12, 5),
                 7: Fraction(44, 19), 8: Fraction(9, 4)}
        for m, v in known.items():
            P = Partition(uniform(m)); val, _, p = P.exact()
            print(f"uniform m={m}: {val} (expected {v}) {'OK' if val == v else 'MISMATCH'}", flush=True)
    elif mode == "compress":
        m = int(sys.argv[2])
        logf = open(sys.argv[3], "w", buffering=1)
        compress(m, lambda t: logf.write(t + "\n"))
    elif mode == "grow":
        start, maxleaves = int(sys.argv[2]), int(sys.argv[3])
        log = open(sys.argv[4], "w", buffering=1) if len(sys.argv) > 4 else sys.stdout
        print = lambda *a, **k: log.write(" ".join(map(str, a)) + "\n")
        leaves = uniform(start); best = None
        while len(leaves) <= maxleaves:
            P = Partition(leaves); val, chain, p = P.exact()
            depths = [d for d, _ in leaves]
            print(f"leaves={P.L:7d}  rate={val} = {float(val):.5f}  depth {min(depths)}..{max(depths)}  period {p}",
                  flush=True)
            crit, top = P.critical_leaves(chain)
            print(f"           refining {len(crit)} leaves on policy cycles of mean {top}", flush=True)
            leaves = refine(leaves, crit)
