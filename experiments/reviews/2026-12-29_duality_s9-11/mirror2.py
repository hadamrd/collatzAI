import numpy as np, sys
from mirror import S_of, chi_exists, G_of
for q in [int(t) for t in sys.argv[1].split(",")]:
    S=S_of(q)
    # project out constants: eigen on nonzero frequencies
    w=np.sort(np.linalg.eigvalsh(S))[:-1]
    full=np.abs(w+w[::-1]).max()
    # trace of odd powers on nonconstant part
    tr3=(w**3).sum(); tr5=(w**5).sum()
    print(q, f"fullspec mirror err {full:.1e} tr3 {tr3:.2e} tr5 {tr5:.2e} chi {chi_exists(q)} split {w[-1]-w[-2]:.1e}",flush=True)
