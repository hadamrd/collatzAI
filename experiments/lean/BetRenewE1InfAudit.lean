import BetRenewE1Inf

/-!
# Statement audit for `BetRenewE1Inf.E1_exceptional_renew`

* Tightness of the certificate (wrong variant must fail): at `θ = 553/1000`, just above the pointwise threshold
  0.55204 of the window-(7, 6) table (e497), the same lower-weight sum is `< 1`, so the table cannot certify
  there; the range `(1/2, 11/20]` is not an artefact of a vacuous inequality.
* The certified sum really is close to 1 at the top cell (`cert7` holds, and the value is below `1.003`).
* The diagonal part alone is `< 1` at `θ = 51/100` (only the merges push the sum above 1).
-/

open BetRenewTab

namespace BetRenewE1InfAudit

theorem fails_above : (blocks.map (wq (553 / 1000) (553 / 1000))).sum < 1 := by decide +kernel

theorem top_cell_tight : (blocks.map (wq (439 / 800) (11 / 20))).sum < 1003 / 1000 := by decide +kernel

theorem diag_alone_fails : (diagB.map (wq (51 / 100) (51 / 100))).sum < 1 := by decide +kernel

end BetRenewE1InfAudit
