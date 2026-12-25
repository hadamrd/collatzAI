"""e401: CONJ M against its runner-up family at deep r and large theta (book ch.12 P3).
CONJ M: phi_r = f_r(B_r(-1)) is the max of the charge f_r over the depth-r cosets of the minus half. The runner-up was
always shell s = r-2 (e236: r <= 7, letters <= 40; ratio 1.000 at theta = 0.9, i.e. no margin). Here phi_r (e235 chain)
is compared with f_r on g0 = -1 + 3^(r-2) u, u = 1, 2 (e366 window chain, j = 2), for r up to RMAX. Both chains only
drop mass under truncation; rerun with larger L, DM to check convergence.
Usage: python e401_conjM_runnerup.py THETA RMIN RMAX L DM
"""
import sys
import numpy as np
from e366_window_chain import f_win
_src = open(__file__.replace("e401_conjM_runnerup.py", "e235_phi_minus1.py")).read().rsplit("\nmain()", 1)[0]
_ns = {}; exec(_src, _ns); run235 = _ns["run"]
th, R0, R1, L, DM = float(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5])
phi = {r: (v, lost) for r, v, lost in run235(R1, L, DM, th)}
for r in range(R0, R1 + 1):
    s = r - 2
    fs = [f_win(th, s, 2, -1 + 3 ** s * u, L=L, Dm=DM) for u in (1, 2)]
    print(f"theta={th} r={r}: phi={phi[r][0]:.6e} (lost<={phi[r][1]:.1e})  runner-up f(s=r-2, u=1,2)={fs[0]:.6e},{fs[1]:.6e}"
          f"  ratio={max(fs)/phi[r][0]:.5f} {'VIOLATION' if max(fs) > phi[r][0] else 'ok'}", flush=True)
