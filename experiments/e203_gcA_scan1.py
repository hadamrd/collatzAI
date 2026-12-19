"""e203 driver: scan F, E_OD (off-diagonal excess over random model), identical-prefix profile; k = n."""
import sys
from e203_gcA_od import scan
which = sys.argv[1]
if which == "ungated":
    scan([1.9, 2.0, 2.2, 2.5, 3.0], range(6, 13))
elif which == "gated":
    scan([1.8, 1.9, 2.0], range(6, 13), G=-1)   # G = n
elif which == "kfrac":
    scan([2.2, 2.5, 3.0], range(6, 13), kfrac=0.75)
