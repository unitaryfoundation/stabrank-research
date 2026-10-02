"""Independent exact verification of a claimed stabilizer decomposition of T^n.
 1. every term is rescaled to entries in {0, 1, i, -1, -i} exactly (rejecting anything else);
 2. every term is stabilized (up to a phase) by exactly 2^n Paulis X^x Z^z  -- integer arithmetic on Z_4 phases;
 3. sum_j c_j v_j = T^n is solved exactly over Q(w), w = e^{i pi/4}, as a rational linear system (4 coordinates per
    number, basis 1, w, w^2, w^3), and checked on all 2^n rows.
usage: verify_exact.py hits.npy [index]"""
import sys, numpy as np, sympy as sp
def phases(v):
    nz=np.abs(v)>1e-9; a0=v[np.argmax(nz)]; u=v/a0; out=np.full(len(v),-1)
    for idx in np.nonzero(nz)[0]:
        e=int(np.round(np.angle(u[idx])/(np.pi/2)))&3
        assert abs(u[idx]-1j**e)<1e-7, "entry is not a fourth root of unity times a constant"
        out[idx]=e
    return out
def count_stabilizers(a,n):
    D=2**n; idx=np.arange(D); supp=a>=0; cnt=0
    pc=np.array([bin(i).count('1') for i in range(D)])
    for x in range(D):
        sh=idx^x
        if not np.array_equal(supp[sh],supp): continue
        ys=idx[supp]
        for z in range(D):
            diff=(a[ys^x]+2*(pc[z&(ys^x)]&1)-a[ys])&3
            if np.all(diff==diff[0]): cnt+=1
    return cnt
def exact_solve(A_ph,n):
    D=2**n; r=len(A_ph); pc=[bin(i).count('1') for i in range(D)]
    # unknown c_j = sum_b c_{j,b} w^b ; term entry i^e = w^{2e}; w^4 = -1
    M=sp.zeros(4*D,4*r); rhs=sp.zeros(4*D,1)
    for y in range(D):
        rhs[4*y+(pc[y]%4),0]+= (-1)**(pc[y]//4)          # w^{wt(y)}, up to the global 2^{-n/2}
        for j in range(r):
            e=A_ph[j][y]
            if e<0: continue
            for b in range(4):
                t=b+2*e; M[4*y+(t%4),4*j+b]+=(-1)**(t//4)
    sol=sp.linsolve((M,rhs))
    return sol,M,rhs
if __name__=='__main__':
    H=np.load(sys.argv[1]); i=int(sys.argv[2]) if len(sys.argv)>2 else 0
    terms=H[i]; r,D=terms.shape; n=int(np.log2(D)); print(f"{len(H)} decompositions in file; checking #{i}: {r} terms on {n} qubits")
    ph=[phases(t) for t in terms]
    for j,a in enumerate(ph):
        c=count_stabilizers(a,n); print(f"  term {j}: support {int((a>=0).sum())}, stabilizing Paulis {c} (need {2**n})"); assert c==2**n
    sol,M,rhs=exact_solve(ph,n)
    assert sol!=sp.EmptySet, "NO exact solution"
    s=list(sol)[0]; free=[v for v in s.free_symbols] if hasattr(s,'free_symbols') else []
    vec=sp.Matrix([sp.nsimplify(x) for x in s]) if not free else None
    print("  exact rational solution exists;", "unique" if not free else f"{len(free)} free parameters")
    if vec is not None:
        assert M*vec==rhs; print("  M c = T^n verified exactly on all", 4*D, "rational equations")
        w=sp.exp(sp.I*sp.pi/4)
        for j in range(r): print(f"   c_{j} = ", sp.nsimplify(sum(vec[4*j+b]*w**b for b in range(4))/1))
    print("VERIFIED: exact rank-%d stabilizer decomposition of T^%d"%(r,n))
