"""e555b: merging pairs at E1 drawn as two walks in C (for looking; not a claim).
Walk of a word u: z_k = sum_{i<k} 3^i g^{-S_{i+1}}, g = (-1 + i sqrt11)/2. A merge (equal L, T, W) means the two walks
end at the same point (exactly, in Z[g]). Shows the first 12 merging pairs with no common first or last letter, ordered by T.
Usage: python e555b_merge_walks.py out.png
"""
import sys, math
from PIL import Image, ImageDraw
gc = complex(-0.5, math.sqrt(11)/2)
def mul(a,b): return (a[0]*b[0]-3*a[1]*b[1], a[0]*b[1]+a[1]*b[0]-a[1]*b[1])
pairs=[]
for T in range(4, 14):
    pw=[(1,0)]
    for _ in range(T+1): pw.append(mul(pw[-1],(0,1)))
    cls={}
    for msk in range(1<<(T-1)):
        w=[];c=1
        for i in range(T-1):
            if msk>>i&1: w.append(c); c=1
            else: c+=1
        w.append(c); S=0; W=(0,0)
        for i,a in enumerate(w):
            S+=a; e=T-S; W=(W[0]+3**i*pw[e][0], W[1]+3**i*pw[e][1])
        cls.setdefault((len(w),W),[]).append(tuple(w))
    for v in cls.values():
        for i in range(len(v)):
            for j in range(i+1,len(v)):
                u,x=v[i],v[j]
                if u[0]!=x[0] and u[-1]!=x[-1] and len(pairs)<12: pairs.append((T,u,x))
    if len(pairs)>=12: break
def walk(u):
    z=0; S=0; pts=[0j]
    for i,a in enumerate(u):
        S+=a; z+=3**i*gc**(-S); pts.append(z)
    return pts
cell=360; img=Image.new("RGB",(4*cell,3*cell),(255,255,255)); dr=ImageDraw.Draw(img)
for k,(T,u,x) in enumerate(pairs):
    ox,oy=(k%4)*cell,(k//4)*cell; A=walk(u); B=walk(x)
    assert abs(A[-1]-B[-1])<1e-6*max(1,abs(A[-1]))
    R=max(max(abs(p.real),abs(p.imag)) for p in A+B)*1.1
    P=lambda z:(ox+cell/2+z.real/R*(cell/2-20), oy+cell/2-z.imag/R*(cell/2-20)+10)
    dr.rectangle((ox+4,oy+4,ox+cell-4,oy+cell-4),outline=(200,200,200))
    for pts,c in ((A,(30,90,200)),(B,(230,120,20))):
        dr.line([P(p) for p in pts],fill=c,width=2)
        for p in pts[1:-1]: a,b=P(p); dr.ellipse((a-2,b-2,a+2,b+2),fill=c)
    a,b=P(0j); dr.ellipse((a-4,b-4,a+4,b+4),fill=(0,0,0)); a,b=P(A[-1]); dr.ellipse((a-5,b-5,a+5,b+5),outline=(200,0,0),width=2)
    dr.text((ox+10,oy+8),f"T={T}  {''.join(map(str,u))} | {''.join(map(str,x))}",fill=(0,0,0))
img.save(sys.argv[1]); print(len(pairs),"pairs;", [(T,u,x) for T,u,x in pairs[:4]])
