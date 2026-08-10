# /// script
# requires-python = ">=3.10"
# dependencies = ["numpy"]
# ///
import itertools, numpy as np
from itertools import combinations

def bits(z,n): return [(z>>v)&1 for v in range(n)]

def sym_dict(n):
    """S_n-invariant elements of D_n: d in {0,all}, lin in {0,all}, quad in {0,e2}."""
    out=[]
    for dall in (0,1):
        for lall in (0,1):
            for e2c in (0,1):
                vec=[]
                for z in range(1<<n):
                    b=bits(z,n); w=sum(b)
                    e2 = (w*(w-1)//2) % 2
                    ph = (1j)**(dall*w) * (-1)**((lall*w + e2c*e2) % 2)
                    vec.append(ph)
                out.append((("d" if dall else "-")+("l" if lall else "-")+("e" if e2c else "-"),
                            np.array(vec,dtype=complex)))
    return out

w8=np.exp(1j*np.pi/4)
for n in range(1,9):
    D=sym_dict(n)
    M=np.array([v for _,v in D]).T          # 2^n x 8
    F=np.array([w8**sum(bits(z,n)) for z in range(1<<n)])
    rank=np.linalg.matrix_rank(M,tol=1e-9)
    # dedupe columns (as functions)
    uniq=[]
    for lbl,v in D:
        if not any(np.allclose(v,u) for _,u in uniq): uniq.append((lbl,v))
    # least number of symmetric terms spanning F
    best=None
    cols=[v for _,v in uniq]
    for k in range(1,len(cols)+1):
        for S in combinations(range(len(cols)),k):
            A=np.array([cols[j] for j in S]).T
            c,res,rk,_=np.linalg.lstsq(A,F,rcond=None)
            if np.linalg.norm(A@c-F)<1e-9 and np.all(np.abs(c)>1e-9):
                best=(k,[uniq[j][0] for j in S]); break
        if best: break
    print(f"n={n}: |sym dict|={len(uniq)} distinct, rank={rank}, "
          f"sym-space dim={n+1}, min sym terms for F_n = {best[0] if best else 'NONE'}"
          + (f"  {best[1]}" if best else ""))
