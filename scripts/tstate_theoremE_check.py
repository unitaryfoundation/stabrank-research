import numpy as np, itertools
w=np.exp(1j*np.pi/4)
def T(n): return np.array([w**bin(x).count('1') for x in range(2**n)])
def apply_weyl(psi,a,b,n):
    out=np.zeros(2**n,complex); ab=bin(a&b).count('1')
    for x in range(2**n):
        out[x]=(1j)**ab*(-1)**(bin(b&(x^a)).count('1'))*psi[x^a]
    return out
# lambda = |00> - i|11>  on qubits p,q ; <lambda| = <00| + i<11|
def contract(psi,n,p,q):
    # returns (<lambda|_{pq} tensor I) psi  as vector on n-2 qubits
    rest=[r for r in range(n) if r not in (p,q)]
    out=np.zeros(2**(n-2),complex)
    for x in range(2**n):
        bp=(x>>(n-1-p))&1; bq=(x>>(n-1-q))&1
        if bp!=bq: continue
        c = 1 if bp==0 else 1j     # conj of coeff: <00| coeff 1, <11| coeff conj(-i)=+i
        y=0
        for r in rest: y=(y<<1)|((x>>(n-1-r))&1)
        out[y]+=c*psi[x]
    return out
def is_prodCliff_T(v,m):
    # v proportional to  prod_r (|0> + nu_r |1>) with nu_r in {+-w, +-conj(w)} ?
    if np.linalg.norm(v)<1e-9: return False,None
    v=v/v[0] if abs(v[0])>1e-9 else None
    if v is None: return False,None
    nus=[v[1<<(m-1-r)] for r in range(m)]
    allowed=[w,-w,np.conj(w),-np.conj(w)]
    if not all(min(abs(nu-A) for A in allowed)<1e-8 for nu in nus): return False,nus
    ref=np.ones(2**m,complex)
    for x in range(2**m):
        val=1
        for r in range(m):
            if (x>>(m-1-r))&1: val*=nus[r]
        ref[x]=val
    return np.abs(ref-v).max()<1e-7, nus
bad=0; tested=0; nopair=0
for n in (3,4,5):
    psiT=T(n)
    for a in range(1,2**n):
        for b in range(2**n):
            for eps in (1,-1):
                proj=0.5*(psiT+eps*apply_weyl(psiT,a,b,n))
                found=False
                for p,q in itertools.combinations(range(n),2):
                    v=contract(proj,n,p,q)
                    ok,_=is_prodCliff_T(v,n-2)
                    if ok: found=True; break
                tested+=1
                if not found: bad+=1; print("NO GOOD PAIR",n,a,b,eps)
print("tested",tested,"failures",bad)
