"""Exp 58: residue-form EXACT covering certificates, emitted as Lean tables for experiments/lean/CoverCert.lean.

Independent of the Zech code (e55-e57): plain residues r mod 3^(m+1), letters a = 1..12, no discrete logs.
  child_a(r) = (2^a r - 1)/3  (valid iff 2^a r = 1 mod 3; live iff child != 0 mod 3); child state = child mod 3^m.
  F(V)(s) = max_{d=0,1,2} min_{a valid, live} [ a + V(child_a(s + d 3^m) mod 3^m) ]      (s a unit mod 3^m)
Relative value iteration on integers is eventually periodic -> exact chain V_0..V_{p-1}:
  F(V_j) = V_{j+1} (j < p-1),  F(V_{p-1}) = V_0 + c,   so v_m = c/p.
Then the EXACT Lean predicate `Good` is re-checked in pure Python ints (no numpy), and Lean tables are emitted.
Usage: python e58_lean_cert.py m1 [m2 ...]      -> writes certs/cover_m{m}.npz (exact chain), re-checks Good
       python e58_lean_cert.py --emit m1 [m2 ...] -> regenerates the instance part of lean/CoverCert.lean
"""
import sys, hashlib
import numpy as np

A = 12
INF = 1 << 20


def build(m):
    M = 3 ** m; N = 3 * M
    r = np.arange(N, dtype=np.int64)
    child = np.full((A, N), -1, dtype=np.int64)
    for a in range(1, A + 1):
        t = (1 << a) * r
        ch = (t - 1) // 3
        ok = (r % 3 != 0) & (t % 3 == 1) & (ch % 3 != 0)
        child[a - 1] = np.where(ok, ch % M, -1)
    return child


def F(V, child, m):
    M = 3 ** m
    best = np.full(3 * M, INF, dtype=np.int64)
    for a in range(1, A + 1):
        c = child[a - 1]
        np.minimum(best, np.where(c >= 0, a + V[np.maximum(c, 0)], INF), out=best)
    W = best.reshape(3, M).max(axis=0)          # r = d*M + s  -> row d, column s
    units = np.arange(M) % 3 != 0
    assert (W[units] < INF).all()               # every lift of a unit has a live letter <= 12 (ladder)
    return np.where(units, W, 0)


def exact_chain(m, maxit=5000):
    child = build(m); M = 3 ** m; units = np.arange(M) % 3 != 0
    V = np.zeros(M, dtype=np.int64); cum = 0; seen = {}
    for it in range(maxit):
        key = hashlib.sha1(V.tobytes()).digest()
        if key in seen:
            it0, cum0 = seen[key]; p, c = it - it0, cum - cum0
            chain = [V.copy()]
            for _ in range(p): chain.append(F(chain[-1], child, m))
            assert (chain[p][units] == (V + c)[units]).all()        # F^p V = V + c exactly
            return p, c, chain[:p]
        seen[key] = (it, cum)
        W = F(V, child, m); mn = int(W[units].min()); cum += mn
        V = np.where(units, W - mn, 0)
    raise RuntimeError("no period")


def good_pure_python(m, p, c, chain):
    """the EXACT predicate `Good` of CoverCert.lean, in plain Python ints (independent of F above)."""
    M = 3 ** m; Vs = [[int(v) for v in Vj] for Vj in chain]
    for j in range(p):
        nxt = Vs[(j + 1) % p]; extra = c if j + 1 == p else 0
        for r in range(3 * M):
            if r % 3 == 0: continue
            found = False
            for a in range(1, A + 1):
                t = 2 ** a * r
                if t % 3 == 1 and ((t - 1) // 3) % 3 != 0 and a + Vs[j][((t - 1) // 3) % M] <= nxt[r % M] + extra:
                    found = True; break
            if not found: return False, (j, r)
    return True, None


if __name__ == "__main__" and not (len(sys.argv) > 1 and sys.argv[1] == "--emit"):
    for m in map(int, sys.argv[1:]):
        p, c, chain = exact_chain(m)
        ok, bad = good_pure_python(m, p, c, chain)
        vmax = int(max(int(Vj.max()) for Vj in chain))
        print(f"m={m}: exact v_m = {c}/{p} = {c/p:.5f}; Good(pure python) = {ok} {bad or ''}; max V={vmax}", flush=True)
        np.savez_compressed(f"certs/cover_m{m}.npz", p=p, c=c, chain=np.array(chain))


# ---------------------------------------------------------------- Lean emitter ----------------------------------------
MARK = "-- BEGIN GENERATED INSTANCES"

def lean_instance(m):
    z = np.load(f"certs/cover_m{m}.npz"); p, c, chain = int(z["p"]), int(z["c"]), z["chain"]
    vmax = int(chain.max()); w = max(1, vmax.bit_length()); M = 3 ** m; N = 3 * M
    B = 243 if N >= 243 else N; rows = N // B; C = min(27, rows); S = rows // C
    B2 = 243 if M >= 243 else M; rows2 = M // B2; C2 = min(27, rows2); S2 = rows2 // C2
    assert B * C * S == N and B2 * C2 * S2 == M
    out = [f"\n/-! ## memory m = {m}: exact certificate v_{m} = {c}/{p} (e58, residue form); max table entry {vmax}.",
           f"Kernel work: {p} x 3^{m+1} (phase, residue) pairs in {p*S} slices of {B*C} residues. -/",
           f"namespace Cover{m}"]
    # tables in 243-entry chunks (small kernel intermediates), chunk q selected by a balanced if-tree
    CH = 243 if M >= 243 else M; Q = M // CH
    def tree(j, lo, hi):
        if hi - lo == 1:
            T = 0
            for t in range(CH - 1, -1, -1): T = (T << w) | int(chain[j][CH * lo + t])
            return f"0x{T:x}"
        mid = (lo + hi) // 2
        return f"(if q < {mid} then {tree(j, lo, mid)} else {tree(j, mid, hi)})"
    for j in range(p):
        out.append(f"def K{j} (q : Nat) : Nat :=\n  {tree(j, 0, Q)}")
    out.append("def tab (j q : Nat) : Nat :=\n  match j with")
    for j in range(p - 1): out.append(f"  | {j} => K{j} q")
    out.append(f"  | _ => K{p - 1} q")
    out.append(f"/-- `V j s` = entry `s` of table `j`: chunk `s / {CH}`, slot `s % {CH}` ({w} bits per entry) -/\n"
               f"def V (j s : Nat) : Nat := (tab j (s / {CH}) >>> ({w} * (s % {CH}))) % 2 ^ {w}\n")
    def slices(kind, Cx, Sx, args):
        for j in range(p):
            for t in range(Sx):
                out.append(f"theorem {kind}_{j}_{t} : {args(j, f'({Cx} * {t})')} = true := by decide +kernel")
            out.append(f"theorem {kind}_ph{j} : ∀ s, s < {Sx} → {args(j, f'({Cx} * s)')} = true")
            for t in range(Sx): out.append(f"  | {t}, _ => {kind}_{j}_{t}")
            out.append(f"  | _ + {Sx}, h => absurd h (by omega)")
        out.append(f"theorem {kind}_all : ∀ j, j < {p} → ∀ s, s < {Sx} → {args('j', f'({Cx} * s)')} = true")
        for j in range(p): out.append(f"  | {j}, _ => {kind}_ph{j}")
        out.append(f"  | _ + {p}, h => absurd h (by omega)\n")
    slices("c", C, S, lambda j, h0: f"checkRows {m} {p} {c} V {B} {j} {h0} {C}")
    slices("v", C2, S2, lambda j, h0: f"vRows {vmax} V {B2} {j} {h0} {C2}")
    out.append(f"""/-- **every x with 3 ∤ x has, for EVERY n, an n-odd-step backward Syracuse path of total halving count
    ≤ {vmax} + {c}·⌊n/{p}⌋**  (rate {c}/{p} = {c/p:.5f}) -/
theorem main (n x : Nat) (hx : x % 3 ≠ 0) : Reach n x ({vmax} + {c} * (n / {p})) :=
  main_of_rows {m} {p} {c} {vmax} {B} {C} {S} {B2} {C2} {S2} V (by decide) (by decide) (by decide) (by decide)
    (by decide) (by decide) (by decide) (by decide) c_all v_all n x hx

/-- integer form: an n-th Syracuse ancestor y > 0 with 3^n·y ≤ 2^({vmax} + {c}⌊n/{p}⌋)·x -/
theorem main_anc (n x : Nat) (hx : x % 3 ≠ 0) :
    ∃ y, 0 < y ∧ 3 ^ n * y ≤ 2 ^ ({vmax} + {c} * (n / {p})) * x :=
  Reach.anc (by omega) (main n x hx)

end Cover{m}""")
    return "\n".join(out)


def emit(ms, path="lean/CoverCert.lean"):
    src = open(path, encoding="utf-8").read()
    head = src[:src.index(MARK)] + MARK + " (e58_lean_cert.py --emit; do not edit below by hand)\n"
    body = "\n".join(lean_instance(m) for m in ms)
    tail = "\n\nend CoverCert\n\n#print axioms CoverCert.cover\n#print axioms CoverCert.Good.lift\n" + \
           "".join(f"#print axioms CoverCert.Cover{m}.main\n#print axioms CoverCert.Cover{m}.main_anc\n" for m in ms)
    open(path, "w", encoding="utf-8").write(head + body + tail)
    print("emitted", ms, "->", path)


if __name__ == "__main__" and len(sys.argv) > 1 and sys.argv[1] == "--emit":
    emit([int(a) for a in sys.argv[2:]])
