"""e555: the 'three shadows' of words at E1 (I107 picture, for looking, not a claim).
For every composition u of T: W(u) = sum_i 3^i g^{T - S_{i+1}} computed exactly in Z[g], g^2 = -g - 3.
 Left: complex shadow z(u) = W(u)/g^T in C (g = (-1 + i sqrt11)/2, |g| = sqrt3).
 Right: tree x tree shadow: x = W(u) at the Z_3 root g = 2 mod 3 (the p-adic place, g a unit), y = W(u) at the other
 Z_3 root g' = 0 mod 3 (the pbar place); each 3-adic number a is drawn at sum_j d_j 3^{-j-1} (digits of a mod 3^K).
Words with equal (L, T) and equal W (exact merges) coincide in BOTH panels; they are drawn large and red.
Colour: length L. Usage: python e555_three_shadows.py T out.png
"""
import sys, cmath, math
from PIL import Image, ImageDraw
T = int(sys.argv[1]); out = sys.argv[2]
K = 12; M = 3**K
# Z_3 roots of x^2 + x + 3 mod 3^K by Hensel
def root(r0):
    r = r0
    for _ in range(40): r = (r - (r*r + r + 3) * pow(2*r + 1, -1, M)) % M
    assert (r*r + r + 3) % M == 0; return r
gp = root(2); gq = (-1 - gp) % M
assert gq % 3 == 0
gc = complex(-0.5, math.sqrt(11) / 2)
def mul(a, b):  # (a0 + a1 g)(b0 + b1 g), g^2 = -g - 3
    return (a[0]*b[0] - 3*a[1]*b[1], a[0]*b[1] + a[1]*b[0] - a[1]*b[1])
pw = [(1, 0)]
for _ in range(T + 1): pw.append(mul(pw[-1], (0, 1)))
def comps(T):
    for msk in range(1 << (T - 1)):
        w, c = [], 1
        for i in range(T - 1):
            if msk >> i & 1: w.append(c); c = 1
            else: c += 1
        w.append(c); yield tuple(w)
pts = []; cls = {}
for u in comps(T):
    S = 0; W = (0, 0); z = 0
    for i, a in enumerate(u):
        S += a; e = T - S; W = (W[0] + 3**i * pw[e][0], W[1] + 3**i * pw[e][1]); z += 3**i * gc**(-S)
    key = (len(u), W); cls.setdefault(key, []).append(u)
    xp = (W[0] + W[1] * gp) % M; xq = (W[0] + W[1] * gq) % M
    def pos(a):
        s = 0.0
        for j in range(K): s += (a % 3) * 3.0**(-j - 1); a //= 3
        return s
    pts.append((u, len(u), z, pos(xp), pos(xq), key))
merged = {k for k, v in cls.items() if len(v) > 1}
nm = sum(len(cls[k]) for k in merged)
Wd, H, pad = 1500, 760, 40
img = Image.new("RGB", (Wd, H), (255, 255, 255)); dr = ImageDraw.Draw(img)
def col(L):
    t = (L - 1) / max(1, T - 1)
    return (int(40 + 60 * t), int(90 + 110 * (1 - abs(2 * t - 1))), int(200 - 150 * t))
zs = [p[2] for p in pts]; R = max(max(abs(z.real), abs(z.imag)) for z in zs) * 1.05
box1 = (pad, 60, pad + 680, 60 + 680); box2 = (Wd - pad - 680, 60, Wd - pad, 740)
def P1(z): return (box1[0] + (z.real / R + 1) / 2 * 680, box1[1] + (1 - (z.imag / R + 1) / 2) * 680)
def P2(x, y): return (box2[0] + x * 680, box2[1] + (1 - y) * 680)
for b in (box1, box2): dr.rectangle(b, outline=(180, 180, 180))
for (u, L, z, x, y, key) in pts:
    if key in merged: continue
    for (a, b) in (P1(z), P2(x, y)): dr.point((a, b), fill=col(L))
for (u, L, z, x, y, key) in pts:
    if key not in merged: continue
    for (a, b) in (P1(z), P2(x, y)): dr.ellipse((a - 3, b - 3, a + 3, b + 3), fill=(220, 30, 30))
dr.text((box1[0], 20), f"complex shadow W(u)/g^T, E1, all {len(pts)} words of total T = {T}", fill=(0, 0, 0))
dr.text((box2[0], 20), "tree x tree shadow: x = value at g = 2 mod 3, y = value at g' = 0 mod 3 (3-adic digits)", fill=(0, 0, 0))
dr.text((box1[0], 745), f"red: {nm} words in {len(merged)} exact-merge classes (they coincide in both panels); colour = length L", fill=(0, 0, 0))
img.save(out)
print(f"T = {T}: {len(pts)} words, {len(merged)} merge classes, {nm} words in them; saved {out}")
