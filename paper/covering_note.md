# Fixed-depth covering of the Syracuse backward tree

**What is proved, how it is checked, and what it does and does not mean.** Status 2026-12-16.
Labels: VERIFIED (computed, exact) · PROVED (proof given) · LEAN (kernel-checked) · INFERENCE · SPECULATION.
**Nothing here is about convergence of Collatz orbits.**

---

## 0. One-screen summary

| # | Statement | Label |
|---|---|---|
| A | every x with 3 ∤ x has, at **every** depth n, a backward Syracuse chain with ≤ **(11/5)·n + 21** halvings | **LEAN** (kernel-checked, end to end; m = 10. Also 12/5 at m = 6 and 9/4 at m = 8). **Re-checked by a second, independent kernel (nanoda)** |
| B | the same with rate **27/13 = 2.0769** | PROVED, computer-assisted. **Not a record:** Applegate–Lagarias 2003 (Thm 3.1(i) + Thm 4.1, ρ = 14/29) give rate **29/14 = 2.0714** by a computer-checked certificate (see §Prior work) |
| C | memory monotonicity: a memory-m certificate is a memory-(m+1) certificate, so v_{m+1} ≤ v_m | **LEAN** |
| D | no rate below **η\* = 1.64179** is possible (counting) | PROVED (standard) |
| E | exact game values v_m for m = 2..16 (table §3) | VERIFIED (exact integers) |
| F | v_m ≈ η\* + 1.743/√m at p = 3 | INFERENCE (fit; not universal: fails at 5x+1) |
| G | true worst-case rate = η\* (CONJ M) | SPECULATION |

Integer form of A: x has an n-th Syracuse ancestor y ≥ 1 with **3ⁿ·y ≤ 2^{21 + 11⌊n/5⌋}·x**, i.e. y ≤ 2²¹·x·1.532ⁿ.
Lean: `CoverCert.Cover10.main : Reach n x (21 + 11 * (n / 5))` and `Cover10.main_anc` (the integer form).
Integer form of B: y ≤ C·x·1.406ⁿ. The counting floor D corresponds to the factor 1.040ⁿ.

**Prior work (SOURCED, read 2026-12-16):** Applegate & Lagarias, *Lower bounds for the total stopping time of 3X+1
iterates*, Math. Comp. 72 (2003), arXiv math/0103054.
- Def 3.2: a "lower bound certificate" = prefix code of residue classes mod 3^{l+1}, each with a path of ones-ratio ≥ ρ.
- Thm 3.1(i): it yields, for every a ≢ 0 (mod 3) not in a cycle, an infinite backward path with infinitely many nodes of
  ones-ratio ≥ ρ. Thm 4.1: ρ = 14/29 exists (depth ≤ 60).
- Translation: their T-map ones-ratio = n/cost, so cost/n ≤ 29/14 = 2.0714 (VERIFIED arithmetic). An every-depth form
  with an additive constant follows from the bounded block depth (INFERENCE).
- So the *rate* in A/B is known and beaten. What is ours: the fixed-memory game formulation and its exact values
  v_m (m = 2..16; AL03's level table is a different, adaptive-length game), the rigorous counting floor η*
  (AL03 §5 gives η* only as a heuristic limit of the method), and the **formal verification** (Lean + nanoda) with an
  explicit constant. Also related: Applegate–Lagarias 1995 I, §2 (max leaf weight mw_k(a), k ≤ 30).

**Scope notes (read before quoting A/B):**
- A and B are **reachability (short-path) bounds**: they guarantee *one* small ancestor at each depth. They say nothing
  about *how many* ancestors there are. A tree with a single small ancestor per depth could still be exponentially thin;
  thinness/thickness is the density question (MIN, `syracuse_tilt.md`), which A/B do **not** address.
- Why two factors: 1.532 = 2^{11/5}/3 comes from the **m = 10** certificate, the largest one kernel-checked in Lean
  (m = 10 already costs 2.1 GB / 47 min). 1.406 = 2^{27/13}/3 comes from the **m = 16** certificate, whose finite check
  is Python only. Smaller memory ⇒ weaker certificate ⇒ larger factor.

---

## 1. Objects

- **Backward step with letter a ≥ 1.** y is a child of x when 2^a·x = 3y + 1.
  - Valid iff 2^a x ≡ 1 (mod 3).
  - Live iff y ≢ 0 (mod 3). Only live children have children of their own.
- **Chain of depth n.** x = x_n ← x_{n−1} ← … ← x_0 with letters a_1..a_n. **Cost** L = Σ a_i.
  - For odd x this is a genuine Syracuse chain: T(x_{i−1}) = x_i with T(y) = (3y+1)/2^{ν₂(3y+1)}.
- **Lmin_n(x)** = the least cost of a depth-n chain from x. It depends only on x mod 3ⁿ.
  - LEAN `Fibre.key`: 2^L x = 3ⁿ y + c_w holds over ℤ, so any representative works.
  - Equivalently: Lmin_n(x) is the shortest total length of an n-letter word w with Syrac_n(w) ≡ x (mod 3ⁿ).
- **Covering rate** = limsup_n max_x Lmin_n(x)/n.
- Lean name: `CoverCert.Reach n x L` ⇔ Lmin_n(x) ≤ L.

---

## 2. The method (four lines)

1. **Game with memory m.** The state is x mod 3^m. The adversary reveals the next 3-adic digit, then we pick a live
   letter a (cost a). The child's state mod 3^m is determined by x mod 3^{m+1}.
2. **Operator.** F(V)(s) = max over the 3 lifts r of s of min over live letters a of [a + V(child_a(r) mod 3^m)].
   It is monotone and commutes with adding constants.
3. **Certificate.** Tables V_0..V_{k−1} with F(V_j) ≤ V_{j+1} for j < k−1 and F(V_{k−1}) ≤ V_0 + c.
   This is the predicate `Good m k c V`, a finite check over k·3^{m+1} (phase, residue) pairs.
4. **Good ⇒ all depths.** By induction on n: Lmin_n(x) ≤ V_{n mod k}(x mod 3^m) + c·⌊n/k⌋.
   This is LEAN `CoverCert.cover`. So the rate is ≤ c/k.

- **Exact values.** Integer relative value iteration is eventually periodic. That gives F^p V = V + c exactly, so
  v_m = c/p is the exact value of the memory-m game (PROVED: F is monotone, commutes with constants, and the state
  space is finite). **No memory-m certificate can beat v_m.**
- **Letters.** Every check uses letters a ≤ 12. Capping only removes our options, so it keeps soundness.
  Empirically the values do not change (Exp 46/47 used letters up to 2·3^m and got the same v₇ = 44/19).

---

## 3. Exact game values (VERIFIED, exact integers)

| m | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| v_m | 3 | 8/3 | 5/2 | 5/2 | 12/5 | 44/19 | 9/4 | 20/9 | **11/5** | 13/6 | 223/104 | 17/8 | 192/91 | 90/43 | **27/13** |
| decimal | 3.000 | 2.667 | 2.500 | 2.500 | 2.400 | 2.316 | 2.250 | 2.222 | 2.200 | 2.167 | 2.144 | 2.125 | 2.110 | 2.093 | 2.077 |
| ancestor factor 2^v/3 | 2.667 | 2.117 | 1.886 | 1.886 | 1.759 | 1.660 | 1.586 | 1.555 | 1.532 | 1.497 | 1.474 | 1.454 | 1.439 | 1.422 | 1.406 |
| (v_m − η\*)√m | 1.921 | 1.775 | 1.716 | 1.919 | 1.857 | 1.783 | 1.720 | 1.741 | 1.765 | 1.741 | 1.740 | 1.742 | 1.751 | 1.748 | 1.741 |

- **Two independent implementations agree.**
  - m = 2..10: residue form e58 (no discrete logs).
  - m = 6..16: Zech/discrete-log form e55/e56.
  - Wherever both exist (m = 6..10), the values are identical.
- The sequence is non-increasing, as Theorem C forces. Note the plateau v₄ = v₅.
- **Bold** = best kernel-checked rate so far (m = 10) and best computer-assisted rate (m = 16).

---

## 4. Who checks what (trust chain)

| Claim | Lean kernel | Python (exact integers) | Paper only |
|---|---|---|---|
| A: rates 12/5, 9/4, **11/5** (m = 6, 8, 10) | **everything**: definition of chains, step inequality, induction over all n, the finite check (`decide +kernel`), integer ancestor bound | generates the tables (not trusted: Lean re-checks them) | — |
| C: v_{m+1} ≤ v_m | `Good.lift` | — | — |
| B: rate 27/13 (m = 16) | soundness `cover` for any m | finite check in Zech coordinates (e56; F^13 V = V + 27) | Zech form ≡ residue form (an identity; validated elementwise for m = 4, 6, 8, and the values agree for m = 6..10) |
| D: floor η\* | — | — | counting: C(L, n) words of n letters and cost ≤ L must cover 2·3^{n−1} unit residues |
| E: exactness of v_m | — | periodic orbit F^p V = V + c re-checked | max-plus argument (§2) |

- **Axioms** (`#print axioms`, run of 2026-12-16).
  - `cover` and `Good.lift` use `propext` and `Quot.sound`.
  - `Cover6/8/10.main` and `main_anc` use the standard three (`Classical.choice` enters through core list lemmas).
  - The finite checks are `decide +kernel` proofs, split into slices of 27 residue blocks (one kernel cache per
    slice). No `native_decide` (so no `Lean.trustCompiler`), no `sorry`, no Mathlib.
- **Cost of the m = 10 check.** 2785 s wall, 1.94 GB peak RSS, run on the server inside a 2.5 GB cgroup cap.
- **Second kernel (nanoda 0.4.19, an independent Rust type checker; `remote_second_kernel.sh`).**
  - m = 6: PASS. 2096 declarations, only the standard three axioms permitted (others are a hard error), and the
    statements are printed back and match.
  - Tamper controls, all rejected for the right reason:
    - an axiom missing from the permitted list;
    - a swapped statement (`def_eq` failure);
    - one corrupted certificate entry (`def_eq` failure after evaluation).
  - **The full file (m = 6 + 8 + 10): PASS.**
    - 2574 declarations, no errors: every certificate slice behind `Cover8.main` and `Cover10.main`, plus `cover`,
      `Good.lift` and the controls.
    - nanoda took 4427 s with a 1.30 GB peak. The Lean compile before it took 2822 s with a 2.10 GB peak. Both ran
      inside the 2.5 GB cgroup cap.
  - So rates down to 11/5 rest on two independent kernels (Lean's C++ kernel and nanoda) plus the standard three
    axioms.
- **Controls.** A wrong certificate (c = 11 instead of 12 at m = 6) is rejected by the kernel at slice
  `checkRows 6 5 11 V 243 4 0 9`, so the check is not vacuous. `ctrl_one`, `ctrl_five` and `ctrl_five_not` pin the
  meaning of `Reach` against brute force.
- **Supersedes.** Earlier, Prop 28 (44/19), Prop 28′ (163/76), Prop 28‴ (175/82) and Prop 28⁗ (90/43) had Lean
  only for the abstract iteration lemma (`TropicalCert.bound`, whose operator hypotheses were *assumed*). Rates down
  to 11/5 now have no gap. 27/13 still relies on Python for the finite check.

---

## 5. Empirics around the theorems

- **Truth at small n (VERIFIED, Exp 48, n ≤ 15).**
  - max Lmin_n = 2n + 4 (n = 6..9) and 2n + 5 (n = 10..15).
  - The mean slope falls 1.80 → 1.75, toward η\* (BRW minimum: η\* + 1.597/n).
  - The upper tail is doubly exponential; max − median = 6 or 7.
- **Small n is misleading (VERIFIED).** Lmin_n(1) = 2n for n ≤ 21, then drops below 2n (−13 at n = 55) through
  record orbits. "2n + O(1)" (CONJ T) was retracted for this reason.
- **CONJ M (SPECULATION).** max Lmin_n = η\* n + O(log n), the Lagarias–Weiss branching rate.
  - Consistent with the doubly exponential tail.
  - Unproved. It is the random-model prediction.
- **Square-root law (INFERENCE at p = 3 only).**
  - (v_m − η\*)√m is flat at ≈ 1.743 for m = 8..16. It predicted v₁₆ to within 0.0005 out of sample.
  - The closed form σ\*√(2/ln 2) was REFUTED by the 5x+1 game, which gives ≈ 3.8 against the predicted 3.05.
  - At p = 5 the anchored √m law is the worst fit.

---

## 6. What it means

- **For Wirsching/Tavares' (⋆3).** (⋆3) ⇒ covering rate ≤ 2 (INFERENCE, one-line check, syracuse_tilt §13).
  - Proved: 2.077. Kernel-checked: 2.2. Needed: < 2. Floor: 1.642.
  - By the √m fit, certificates cross 2 only at m ≈ 24 (3^24 states). **Brute force cannot reach it.** A structural
    proof of v_m → η\* (or just v_m < 2 for some m) is required.
- **For positive-density results (Lau/Mazur 2026, SOURCED, unverified).**
  - Those average over depth.
  - A–B are uniform in x at every fixed depth.
  - The two kinds of result neither imply nor contradict each other (INFERENCE).
- **For the counting problem (Krasikov–Lagarias).**
  - The counting (sum-min) version of this game is exactly the KL linear program (VERIFIED: λ\*(m) = KL λ_{m+1}).
  - The covering game is its tropical (max-min) shadow. A–B do not improve KL's exponent.
- **Novelty: UNKNOWN.**
  - η\* is the Lagarias–Weiss (1992) constant.
  - Depth-specific minimal predecessors may appear in Wirsching (LNM 1681) or the Applegate–Lagarias tree papers;
    these have not been checked.
  - INFERENCE: we know of no previously kernel-checked statement of this type.

---

## 7. Open problems (sharp)

1. **v_m < 2 for some m**, by a structural argument. This is a necessary step for (⋆3).
2. **v_m → η\*.** This would make the covering rate equal η\*, i.e. CONJ M to first order: every residue is covered
   at the Lagarias–Weiss rate.
3. **Explain the √m law at p = 3** (moderate deviations of the letter process at q\* = 0.39091?), and why p = 5
   behaves differently.
4. **Barrier:** prove v_m ≥ η\* + c/√m, i.e. that finite memory provably cannot do better.
5. **Lower-order term of the truth:** max Lmin_n − η\* n = O(log n)?

---

## 8. Reproduce

```bash
cd experiments
python e58_lean_cert.py 6 8 10            # exact chains + pure-python Good check (seconds)
python e58_lean_cert.py --emit 6 8 10    # writes the generated part of lean/CoverCert.lean
bash remote_lean.sh lean/CoverCert.lean 2500M 3600   # on the server, in a cgroup: m=6+8+10 2785 s, 1.94 GB peak
TO=5400 bash remote_second_kernel.sh lean/CoverCert.lean CoverCert.Cover10.main ...   # second kernel (nanoda): 4427 s, 1.30 GB
pwsh -NoProfile -File run_capped.ps1 --mem=2 --cpu=25 --timeout=600 python ...   # any local run: Job Object cap
python e56_exact_value.py 16              # 27/13 (Zech form; ~10 min, ~1 GB)
```

Files: `experiments/lean/CoverCert.lean`, `experiments/e58_lean_cert.py`, `experiments/certs/cover_m{6,8,10}.npz`,
`experiments/certs/zech_m16_eigV.npy`. Theory log: `paper/syracuse_tilt.md` §8–§20.
