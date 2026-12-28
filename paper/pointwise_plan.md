# Pointwise programme (started 2026-12-28)

Context: the step back of 2026-12-27 (wall.md §7.25, the user's overview doc). Averaging methods cap at "almost all". Any attack on "every n" must pass three filters:

1. **Pointwise somewhere.** It cannot rest on averaging over n or over g alone.
2. **Fails for 3n − 1.** The same machine with d = −1 (Collatz on the negatives) has the cycles {1}, {5, 7, 10} and {17, …}. An argument blind to the sign of d proves something false.
3. **Links size and digits.** The drift lives in the real size of n; the scrambling lives in its 2-adic digits.

Nothing here proves the Collatz conjecture. Labels as in ROADMAP.md.

## 1. Control bench (e441). VERIFIED

T_d(x) = x/2 or (3x + d)/2 on positive integers. Cycle census for odd starts x ≤ 2e5 (values capped at 1e13), cycles whose elements are all multiples of d dropped (they are d·(cycles of T_{±1})):

| d | cycles (min, k, L) |
|---|---|
| +1 | (1,1,2) |
| −1 | (1,1,1), (5,2,3), (17,7,11) |
| +5 | (1,1,3), (19,3,5), (23,3,5), (187,17,27), (347,17,27) |
| −5, −7, −13 | none |
| +7 | (5,2,4) |
| +11 | (1,2,6), (13,8,14) |
| −11 | (19,3,4) |
| +13 | (1,1,4), (131,15,24), seven cycles of shape (5,8) |
| +17 | (1,2,7), (23,18,31) |
| −17 | (65,4,6), (73,4,6) |

- Every cycle satisfies the cycle equation x_min·D = d·c_v (D = 2^L − 3^k) and the product identity 2^L/3^k = Π(1 + d/(3x_i)), checked in exact rationals.
- d = ±1 agree with the standard lists. The census is the bench for the filter: every later experiment or argument runs on d ∈ {±1, ±5, ±7, ±11, ±13, ±17}.

## 2. The ±1 asymmetry on the cycle side is classical (SOURCED, no new content)

- The product identity forces sign(2^L − 3^k) = sign(d). So a 3n + 1 cycle needs L/k *above* log₂3 and a 3n − 1 cycle needs it *below*, both with |2^L/3^k − 1| ≲ k|d|/(3 x_min).
- Small cycles therefore need good rational approximations of log₂3 from the right side. Below there are plenty at small k (3/2, 11/7), which give the −1 cycles 5 and 17. Above, the first ones (2/1 is the trivial cycle, then 8/5, 65/41, 485/306, …) are too weak to fit the divisibility.
- This is Steiner (1977) and Eliahou (1993), and the "convergent shapes" wall already in LOG.md (lines 39, 89–90, 195, 257–261). Item 2 of the plan adds nothing new beyond the bench.

## 3. The size–digit budget reduces to the stopping-time problem (INFERENCE, standard)

- Sieve classes r mod 2^k by their first k parities. A class is undecided if 3^{j_t} ≥ 2^t at every t ≤ k (j_t = odd steps so far). The undecided classes shrink to a 2-adic fractal of measure 0 that contains −1, the negative cycles and many more points.
- The least positive member of an undecided class r is r itself, and r undecided at level k means its stopping time σ(r) exceeds k.
- So the statement "being 2-adically near the bad set costs real size" is exactly min{n : σ(n) > k} ≥ c^k, i.e. σ(n) = O(log n). That implies convergence for every n, so it is Collatz-strength. The near −1 instance (2^k − 1 has size ≥ 2^k) is the trivial part. The undecided classes with small residues (like that of 27) are the whole problem.
- **Verdict:** item 3 is the classical stopping-time conjecture in new words. It is not an attack.

## 4. What is left that is genuinely untried here

- The rewriting door (I74, e440) with the d = −1 control. Any termination order must fail on the 3n − 1 system, which cycles, so orders blind to the sign of d are excluded a priori.
- Sum-product / Bourgain-type cancellation for exponential sequences mod p and mod 3^n. These are the only known pointwise tools for exponentials. Untested here, and no known Collatz use.

## 5. Prior art on the rewriting door: Yolcu, Aaronson, Heule (arXiv:2105.14697, v3 2022). SOURCED

Read by a subagent from the arXiv HTML. Some parts came back summarised, not verbatim; the Conclusions section was not seen.

- **The system.** T is a mixed binary/ternary system on ⊲(f|t|0|1|2)*⊳ with 11 rules: dynamic f⊳→⊳, t⊳→2⊳; auxiliary f0→0f, f1→0t, f2→1f, t0→1t, t1→2f, t2→2t; boundary ⊲0→⊲t, ⊲1→⊲ff, ⊲2→⊲ft. Theorem 3.17: T terminates iff Collatz.
- **Results.**
  - All 11 one-rule-removed subsystems of T are proved terminating, with natural/arctic matrices of dimension ≤ 4 in under 30 s (Table 5).
  - Farkas's variant F is proved with 5-dimensional arctic matrices.
  - For the odd-trajectory system S, two subsystems stay unproved after thousands of CPU hours.
  - The full T is not proved.
- **Obstructions.** For Zantema's unary system Z, Theorem 3.8 shows no natural matrix interpretation of any dimension can remove any rule. They note the argument does not transfer to T.
- **3n − 1.** Not seen discussed in the parts read.
- **Consequence for us.** Our 13-rule e440 system is a clumsier relative of T, so e442 on it is superseded. We work on T directly (e443). The only new ingredient is the d = −1 control.

## 6. The d = −1 control on T (e443). VERIFIED / PROVED (one line) / hypothesis KILLED

**Necessary condition (PROVED, one line).** Let a rule-removal proof of T₊₁ use weakly monotone affine interpretations. Suppose that in every round containing t⊳→2⊳ we have [2⊳] ≥ [1⊳] entrywise. Then [u t⊳ v] ≥ [u 2⊳ v] ≥ [u 1⊳ v], with the first component strict whenever t⊳→2⊳ is strict. So the same rounds prove T₋₁, which loops from 5. Hence some such round has [2⊳] ≱ [1⊳]. The same holds for any subsystem T₊₁∖{r} whose twin T₋₁∖{r} loops. This is a free pruning constraint for SAT searches. It does not make proofs exist.

**Classification of the 11 rules** (D = 3, V ≤ 4, bitvector z3; loop search from canonical n ≤ 80 with random strategies):

| removed rule r | T₋₁∖{r} | YAH natural D for T₊₁∖{r} |
|---|---|---|
| f0→0f | loops (5) | 4 |
| f2→1f | loops (5) | 1 |
| t0→1t | loops (5) | 4 |
| t2→2t | loops (5) | 4 |
| ⊲1→⊲ff | loops (5) | 3 |
| f⊳→⊳ | terminates (proved) | 3 |
| t⊳→2⊳ / t⊳→1⊳ | terminates (proved) | 1 |
| f1→0t | terminates (proved) | 1 |
| t1→2f | terminates (proved) | 5 |
| ⊲0→⊲t | terminates (proved) | 2 |
| ⊲2→⊲ft | unknown (no proof, no loop ≤ 80) | 4 |

- So the 3n − 1 cycles need f⊳→⊳, t⊳→1⊳, f1→0t, t1→2f and ⊲0→⊲t, and survive the loss of any one of the other five.
- Consistency check: our D = 3 proof of T₊₁∖{f2→1f} (sign-sensitive) contains a blocking round, as the condition requires. So do the proofs of the sign-blind subsystems f⊳, f1, ⊲0, where nothing forces it.
- **Hypothesis "sign-sensitive subsystems need larger matrices": KILLED** by YAH's own Table 5 (f2→1f has D = 1; t1→2f, sign-blind, has D = 5).
- **Assessment (INFERENCE).** On T, the d = −1 control yields a classification and a pruning constraint, nothing structural. A real advance on this door would be an obstruction theorem for full T, i.e. YAH Theorem 3.8 transferred from Z to T, which they say does not carry over. Parked.
- D = 4, V ≤ 3 follow-up: T₊₁∖{t0→1t} (sign-sensitive) proved in 9 rounds, every round containing t⊳→2⊳ blocking, as the condition requires. f0→0f, t2→2t, ⊲1→⊲ff, t1→2f and ⊲2→⊲ft timed out at 300 s per round. Our plain rule removal is weaker than YAH's relative stepwise search, so these are solver limits, not evidence. T₋₁∖{⊲2→⊲ft}: still no loop from n ≤ 400.
