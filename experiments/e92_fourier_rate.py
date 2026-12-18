"""e92: exponential rate of finest-scale Fourier decay of mu_theta mod 3^n, for the R4 criterion.
M_n = max_{3 !| xi} |E e(xi X / 3^n)| from the exact law (c/e90_lq.c, E90_DUMP), FFT in numpy.
c_n := -log(M_n / M_{n-1}) (nats per digit).  Criterion (R-a) for Tao's sec.6 closing step with
exponential tail decay:  2 c (1 - (1-theta) log2 3) > (1 - h2(theta)) log 3,  h2 = binary entropy (bits).
Usage: python e92_fourier_rate.py NMAX theta... ; law files written to data/tmp (deleted after)."""
import math, os, subprocess, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
EXE = os.path.join(HERE, "bin", "e90_lq.exe")
tmp = os.path.join(HERE, "data", "e92_tmp.bin")
NMAX = int(sys.argv[1])
def h2(t): return -(t*math.log2(t) + (1-t)*math.log2(1-t))
for th in map(float, sys.argv[2:]):
    Ms = []
    for n in range(4, NMAX + 1):
        subprocess.run([EXE, "geom", "3", str(th), str(n), "2"], env={**os.environ, "E90_DUMP": tmp},
                       check=True, stdout=subprocess.DEVNULL)
        law = np.fromfile(tmp, dtype=np.float32).astype(np.float64)
        F = np.abs(np.fft.fft(law / law.sum()))
        xi = np.arange(3 ** n)
        Ms.append((n, float(F[xi % 3 != 0].max())))
    os.remove(tmp)
    cs = [-math.log(Ms[i][1] / Ms[i-1][1]) for i in range(1, len(Ms))]
    denom = 2 * (1 - (1 - th) * math.log2(3))
    creq = (1 - h2(th)) * math.log(3) / denom if denom > 0 else float("inf")
    print(f"theta={th:.3f} M_n: " + " ".join(f"{m:.2e}" for _, m in Ms))
    print(f"   c_n: " + " ".join(f"{c:.3f}" for c in cs) + f" | c_req={creq:.4f} -> {'OK' if cs[-1] > creq else 'FAIL'} (last c)")
