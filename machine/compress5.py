"""Build the guaranteed 12-term decomposition of F_5 from the verified
6-term F_4 witness tensored with the 2-term F_1 decomposition, verify
it, then try to compress: repeatedly drop a term and re-fit the rest
allowing full re-optimisation over the dictionary."""
import numpy as np
from itertools import product
n=5
P=list(product([0,1],repeat=n)); Z=np.array(P,dtype=np.int8)
E5=[(a,b) for a in range(n) for b in range(a+1,n)]
E4=[(0,1),(0,2),(0,3),(1,2),(1,3),(2,3)]
def tid5(d,l,c):  # d,l 5 bits; c 10 bits over E5
    return d | (l<<5) | (c<<10)
def vec5(t):
    d=t&31;l=(t>>5)&31;c=(t>>10)&1023
    de=np.zeros(32,dtype=np.int64); ex=np.zeros(32,dtype=np.int64)
    for v in range(n):
        de+=((d>>v)&1)*Z[:,v]; ex+=((l>>v)&1)*Z[:,v]
    for e,(a,b) in enumerate(E5):
        ex+=((c>>e)&1)*(Z[:,a]*Z[:,b])
    return (1j)**(de&3)*(-1.0)**(ex&1)
# the verified 6-term F_4 witness
S4=[8,253,5436,5484,9816,9981]
r2=np.sqrt(2)
c4=np.array([ (1+r2)/4*(1+1j),
              (1-r2)/4 + 1j*(r2-1)/4,
              -1j*r2/4, -1j*r2/4,
              (1-1j)/4, (1+1j)/4 ])
# omega_8^{z4} = a + b i^{z4}
b1=(np.exp(1j*np.pi/4)-1)/(1j-1); a1=1-b1
# lift each F_4 term to n=5 (coordinates 0..3 keep, new coord 4)
def lift(t4, dj):
    d4=t4&15; l4=(t4>>4)&15; c4b=(t4>>8)&63
    d5=d4 | (dj<<4); l5=l4
    c5=0
    for e,(x,y) in enumerate(E4):
        c5 |= ((c4b>>e)&1) << E5.index((x,y))
    return tid5(d5,l5,c5)
S12=[lift(t,0) for t in S4]+[lift(t,1) for t in S4]
coef=np.concatenate([a1*c4, b1*c4])
F=np.exp(1j*np.pi*Z.sum(axis=1)/4)
A=np.stack([vec5(t) for t in S12],axis=1)
print("12-term construction residual:", np.linalg.norm(A@coef-F))
print("all coefficients nonzero:", bool(np.all(np.abs(coef)>1e-12)))
# compression attempt: drop each term, refit remaining 11 exactly?
best=None
for drop in range(12):
    keep=[S12[j] for j in range(12) if j!=drop]
    Ak=np.stack([vec5(t) for t in keep],axis=1)
    ck,*_=np.linalg.lstsq(Ak,F,rcond=None)
    r=np.linalg.norm(Ak@ck-F)
    if best is None or r<best[0]: best=(r,drop)
print(f"best 11-term residual by simple deletion: {best[0]:.6f} (dropping index {best[1]})")
