# One abstract picture of the programme (2026-12-22)

Purpose: say in one language what all the pieces are about. This is a dictionary, not a result: the 2026-12-21 deep dive
already warned that "sheaf" can be a pure restatement. §5 lists what the language does and does not buy.
Nothing here bears on the truth of the Collatz conjecture.

## 1. The object: one measure that varies over a space
- Base space G = {g ∈ ℤ₃ : g ≡ 2 mod 3}, a tree of cosets. Over each g sits the measure μ_g, the unique solution of
  Y = g^{−a}(1 + 3Y′).
- Resolution n: we only see Y mod 3^n. Q_n(g) is the normalized number of pairs of histories that level n cannot tell apart.
- So there are two directions: where we stand (g) and how finely we look (n). A tile is a coset of g together with a layer of n.

## 2. The threshold is an information balance
- One step uses one 3-adic digit (log 3) and brings in one random letter, of collision entropy log((1+θ)/(1−θ)).
- The two balance exactly at θ = ½. This is A₂ = 3(1−θ)/(1+θ) < 1 ⟺ θ > ½ (known).
- Above ½ there is enough randomness to fill the space. The remaining question is whether arithmetic coincidences waste it.

## 3. "True" depends on the topos
Take the sentence S(g): "there is M with Q_n(g) ≤ M for all n".
- **Sheaves on the space G.** The truth value of S is the largest open set on which Q is locally uniformly bounded
  (Kripke–Joyal). It misses g = −1 (barrier, PROVED) and, for ½ < θ ≤ 0.511, the overlap root E1 (LEAN).
  If the unbounded set is dense, the truth value is empty.
- **Sheaves on the Haar measure algebra of G.** Null sets vanish and there is one generic parameter **g**. The truth value of S
  is the class of {g : sup_n Q_n(g) < ∞}. So **Lemma D ⟺ S(g) is true for the generic g** (PROVED, a standard unwinding).
- Reading: Lemma D is one sentence about one random point. Methods that need uniformity in g work in the first topos,
  where the sentence is false. Averaging methods (Theorem A, A_r) work in the second.

## 4. Local to global
- Each shell s = v₃(g+1) is compact. If every point of it lies in a coset that closes, finitely many cosets suffice.
- The shells accumulate at −1, where g² = 1: the letters collapse to their parity, so histories merge. The cover of all of
  G∖{−1} is therefore infinite, and that is the global difficulty for this method.
- Blow-up: replace the point −1 by its directions. The nearby measures are, to first order (levels N ≤ 2s), projections of one
  measure ν (e355). This is the germ of the family at −1.
- CONJ M (I38) says that going deeper towards −1 never makes the closing statistic worse. Then finitely many shells control
  the germ, and the infinite cover becomes a finite check.

## 5. What the language buys
- It buys a sorting rule: ask of each method which topos it lives in, and drop the uniform ones.
- It isolates two inputs, both open: CONJ M near −1, and a certificate for the base shells.
- It does not bound any collision sum. Near-tied pairs (W_D) are the content, and no change of language removes them.
- Test of usefulness: M is proved or refuted from ν. If M fails, this picture gives no route.
