"""e372: Which lens classes carry the largest normalized charge R_r = f'_r / (27 W6 3^-r) at theta = 1/2?
Uses e371's fsplit. f'_r depends only on g mod 3^(r-2) (VERIFIED r = 4..6: equal values on the 3 lifts).
Result (VERIFIED, shell-1 classes, r = 4..7):
- max R = 1.64, 3.23, 3.66, 4.35, on g = 2 mod 9, 2 mod 27, 56 mod 81, 218 mod 243 (the residue branch of the overlap root R1b).
- mean R = 1.22, 1.28, 1.22, 1.19.
Usage: python e372_charge_coset_max.py R   (R = 7: ~8 min, ~1 GB)."""
import sys, numpy as np
exec(open(__file__.replace("e372_charge_coset_max", "e371_charge_mod6")).read().split("\nth = float")[0])
th = 0.5; r = int(sys.argv[1]); M = 3 ** (r - 2)
R1b = 495407720
out = []
for g in [g for g in range(M) if g % 3 == 2 and (g + 1) % 9]:
    fa, f6, W6 = fsplit(r, pow(g, -1, 3 ** r), th); out.append((fa / (27 * W6 * 3.0 ** -r), g))
out.sort(reverse=True)
print(f"r={r} classes mod 3^{r-2}: {len(out)}  mean R={np.mean([x[0] for x in out]):.3f}")
print("top", [(round(a, 3), g) for a, g in out[:5]], " R1b class:", R1b % M)
print("bottom", [(round(a, 3), g) for a, g in out[-3:]])
