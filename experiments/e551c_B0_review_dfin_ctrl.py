# Reviewer script (fresh referee of drafts_B0_rationality, 2027-01-02), copied into the repo for reproducibility.
import sys
import os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE); sys.argv = ["x", "none"]
__file__ = os.path.join(HERE, "e551b_B0_review_rank.py")
exec(open(os.path.join(HERE, "e551b_B0_review_rank.py")).read())
sys.path.insert(0, HERE)
from e538_B0_asymptotics import c_minus1, b0_from_c
Bx, knownE1 = loadB(1, True)
R = {}
for s in range(40):
    for i in range(s + 1):
        j = s - i
        R[(i, j)] = 1 if (i, j) == (2, 2) else R.get((i - 1, j - 1), 0) + R.get((i - 2, j - 1), 0) + R.get((i - 1, j - 2), 0)
for r, d in ((1, 2), (1, 3)):
    rows, n = dfin_rows(R, knownE1, r, d); report(f"  synthetic R on E1 window: D-fin order {r} deg {d}", rows, n)
for (LM, EM) in ((17, 14), (23, 20)):
    cm = c_minus1(LM, EM); Bm = b0_from_c({(l - 1, e): v for (l, e), v in cm.items() if l >= 1})
    known = {(p, q) for p in range(LM) for q in range(EM + 1)}
    for r, d in ((1, 4), (1, 6), (1, 8), (2, 4), (2, 6)):
        rows, n = dfin_rows(Bm, known, r, d); report(f"  -1 ({LM},{EM}) D-fin order {r} deg {d}", rows, n)
# -1 restricted to the E1 sparse support pattern? instead: -1 on the E1-size window (box 17x15 only): done above (17,14)
