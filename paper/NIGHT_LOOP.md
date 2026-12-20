# Night loop 2026-12-20/21 (user asleep; set up at the user's request)

Hourly cron tick, **max 8 ticks**, then the loop deletes itself. Each tick increments the counter below.

**Scope:** the main line (Lemma D′) only, plus closing Track Δ. Fixed task list; **no new tasks may be added**.

Rules:
- Caps: Python `run_capped --cpu=15 --mem=1.5`; Lean `--cpu=15 --mem=4`; one heavy job at a time. If the machine load is > 70% from processes that are not ours, start nothing heavy that tick. Never touch other processes.
- Commit and push after each finished unit, with the attribution line.
- Labels on every claim. Lean only for a step that already has a written argument; grep prior art first.
- No emails, posts or outward actions. No server use.
- Stop early: delete the cron when all tasks are done, at a kill criterion, or at a scope flag.

Tasks, in order (mark [x] when done):
- [x] N1. (done 2026-12-20, outline §5b "Per-shell decay") Per-shell decay table. When `experiments/data/e224_dump_r7_0.5_0.6.json` exists, run `e229_shell_decay.py` for θ index 0 and 1. Record the result in bet2prime_outline.md §5b, including a fit of f_r(B) ≈ c·Λ^s·λ^{r−s} for cosets in shell s. Is λ < 1 uniform in s?
- [x] N2. (attempted 2026-12-20 tick 1: outline §5b "Shell lemma attempt"; Steps 1–3, 5 DRAFT/PROVED; gap W_D = v(M₂) ≥ 1 pairs) Shell lemma on paper (DRAFT, in §5b). For g in shell s, expand the collision function Δ = M₀ + 3^s ζ M₁ + O(3^{2s}), with M₀ the degenerate system at −1. Try to bound the charged weight at depth r > s through the degenerate system (torsion lemma) times a decay in r − s. Record honestly where it fails.
- [x] N3. (done 2026-12-20, BetTorsion.lean LEAN, e232) Lean, torsion lemma core (it has a proof). If h ≡ −1 mod 3^n, then Yh E n h ≡ Σ 3^i(−1)^{E i} mod 3^n, and ε ↦ Σ_{i<n} 3^i ε_i is injective mod 3^n on {±1}^n. New file BetTorsion.lean, then the audit: Python Fractions, a wrong variant, a fresh-agent statement audit.
- [x] N4. (done 2026-12-20, BetT1Count.lean LEAN, e233) Lean, T1 exact count = 1 (audit narrowing (a)): injective ⇒ bijective on the 3^{k−1} classes, so the root exists.
- [x] N5. (done 2026-12-20 01:xx, in LOG.md) Track Δ close-out. When the agent's follow-up (crossing table and the 15 curves) arrives, record it and close Track Δ.
- [x] N6. (superseded by D5) Morning summary: 10 lines in LOG.md, and a final message.

Tick counter: 1 / 8

## Day continuation (2026-12-20; the user asked: "keep yourself busy, don't wait for ticks")
Work continuously in-session. Cron ticks are only a fallback if the session goes idle. Fixed list, no additions; same caps and rules.
- [x] D1. (applied 2026-12-20) Apply the fresh-agent audit verdict on the barrier lemma (outline §5b); fix or downgrade the labels.
- [x] D2. (done, outline §5b "Long-depth confirmation") Record the e235 r = 300 run (does φ_r turn up at θ = ½ and 0.5001, as the renewal predicts?).
- [x] D3. (done, LOG 2026-12-20) Per-shell closing below θ_c: e224 depth 7 at θ = 0.5002 (one heavy job). Closing depth by shell; confirm that the bulk closes while the −1 coset cannot.
- [x] D4. (written 2026-12-20; referee: correct, fixes applied) Write the DQ_r classification (Theorem A_r) as a full paper proof. It is still DRAFT, and every conditional result depends on it.
- [x] D5. (done) Summary: 10 lines in LOG.md, a final message, then delete the cron.
