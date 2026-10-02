# General (symmetry-free) machinery: 3-dim stabilizer-spanned subspaces containing a 4-qubit vector, via projection to 3 qubits.
import numpy as np, itertools, time, pickle, collections
import os as _os
SC=_os.environ.get('RANK_DATA_DIR','/private/tmp/claude-501/-Users-farrokhlabib-Documents-github-analytic-rank/a0fdd138-3c5a-4081-8338-86f29236c486/scratchpad').rstrip('/')+'/'
S4=np.load(SC+'stab4.npy'); S3=np.load(SC+'stab3.npy'); S2=np.load(SC+'stab2.npy')
N4,N3=len(S4),len(S3)
w=np.exp(1j*np.pi/4); T=np.array([1,w])/np.sqrt(2)
def kron(*a):
    o=np.array([[1.+0j]]) if a and a[0].ndim==2 else np.array([1.+0j])
    for x in a: o=np.kron(o,x)
    return o
def canon(v):
    v=v/np.linalg.norm(v); nz=np.flatnonzero(np.abs(v)>1e-7)[0]; v=v/(v[nz]/abs(v[nz])); v=np.round(v,5); v=(v.real+0.0)+1j*(v.imag+0.0); return v.tobytes()
D4={canon(s):i for i,s in enumerate(S4)}; D3={canon(s):i for i,s in enumerate(S3)}; D2={canon(s):i for i,s in enumerate(S2)}
I=np.eye(2); X=np.array([[0,1],[1,0]]); Y=np.array([[0,-1j],[1j,0]]); Z=np.diag([1.,-1.]); H=np.array([[1,1],[1,-1]])/np.sqrt(2); S=np.diag([1,1j])
P1={'I':I,'X':X,'Y':Y,'Z':Z}
def pstr_mat(nm):
    M=np.array([[1.+0j]])
    for c in nm: M=np.kron(M,P1[c])
    return M
def local(U,i,n):
    ops=[I]*n; ops[i]=U; return kron(*ops)
def cnot(c,t,n):
    d=2**n; M=np.zeros((d,d))
    for x in range(d):
        bits=[(x>>(n-1-k))&1 for k in range(n)]
        if bits[c]: bits[t]^=1
        y=sum(b<<(n-1-k) for k,b in enumerate(bits)); M[y,x]=1
    return M
def swap(a,b,n):
    d=2**n; M=np.zeros((d,d))
    for x in range(d):
        bits=[(x>>(n-1-k))&1 for k in range(n)]; bits[a],bits[b]=bits[b],bits[a]
        y=sum(bb<<(n-1-k) for k,bb in enumerate(bits)); M[y,x]=1
    return M
# single-qubit Cliffords V with V P V^dag = Z
VtoZ={'Z':I,'X':H}
for cand in [H@S.conj().T, H@S, S@H, S.conj().T@H]:
    if np.allclose(cand@Y@cand.conj().T,Z): VtoZ['Y']=cand; break
def clifford_to_Zlast(nm):
    """Clifford U (matrix) with U Q U^dag = sigma * Z_{n-1}; returns U, sigma"""
    n=len(nm); U=np.eye(2**n,dtype=complex)
    supp=[i for i,c in enumerate(nm) if c!='I']
    for i in supp: U=local(VtoZ[nm[i]],i,n)@U
    for a,b in zip(supp[:-1],supp[1:]): U=cnot(a,b,n)@U
    if supp[-1]!=n-1: U=swap(supp[-1],n-1,n)@U
    Zl=local(Z,n-1,n); M=U@pstr_mat(nm)@U.conj().T
    if np.allclose(M,Zl): return U,1
    assert np.allclose(M,-Zl); return U,-1
def slices(psi,n,U,eps,sigma):
    """psi n-qubit; returns (A,B,beta): A = beta-slice of U psi (the eps-eigenspace of Q), B = other slice"""
    v=(U@psi).reshape(2**(n-1),2); beta=0 if eps*sigma==1 else 1
    return v[:,beta].copy(), v[:,1-beta].copy(), beta
def unslice(a,b,n,U,beta):
    v=np.zeros((2**(n-1),2),dtype=complex); v[:,beta]=a; v[:,1-beta]=b; return U.conj().T@v.reshape(-1)
# Lagrangian bases: basis(L_t) = {P t} for Paulis P (orthonormal, 2^n states)
_pauli_cache={}
def paulis(n):
    if n not in _pauli_cache: _pauli_cache[n]=[pstr_mat(''.join(t)) for t in itertools.product('IXYZ',repeat=n)]
    return _pauli_cache[n]
def lag_basis(t,n,D):
    seen={}; out=[]
    for P in paulis(n):
        v=P@t; k=canon(v)
        if k not in seen: seen[k]=1; out.append(v/np.linalg.norm(v))
    assert len(out)==2**n
    return out
def spanning_pairs_general(A,S,chunk=256):
    """all pairs (a,b) of rows of S (independent) with A in span; coefficients both nonzero"""
    out=set(); Nn=len(S); Sc=S.conj(); An=A/np.linalg.norm(A)
    for st in range(0,Nn,chunk):
        a=S[st:st+chunk]                          # (c,16)
        u2=An[None,:]-(a.conj()@An)[:,None]*a; nn=np.linalg.norm(u2,axis=1); ok=nn>1e-9; u2[ok]/=nn[ok][:,None]
        ov=np.abs(a@Sc.T)**2+np.abs(u2@Sc.T)**2   # (c,Nn)
        aa,bb=np.nonzero((ov>1-1e-7)&ok[:,None])
        for i,b in zip(aa,bb):
            ai=st+i
            if ai<b and abs(S[ai].conj()@S[b])<1-1e-7:
                d=np.linalg.lstsq(np.stack([S[ai],S[b]],1),A,rcond=None)[0]
                if np.all(np.abs(d)>1e-7): out.add((ai,b))
    return sorted(out)
def rank2_members(R,S):
    """pairs (a,b) of rows of S with R in span(a,b), a,b independent"""
    return spanning_pairs_general(R,S)
def W3_containing(A,verbose=False):
    """all 3-dim subspaces of C^16 spanned by 4-qubit stabilizer states and containing A. returns dict key->rayset(frozenset of S4 indices)."""
    n=4; Ws={}
    An=A/np.linalg.norm(A)
    if canon(An) in D4: return {'rank1':frozenset([D4[canon(An)]])}
    names=[''.join(t) for t in itertools.product('IXYZ',repeat=n)][1:]
    def rec(vecs):
        Qb,_=np.linalg.qr(np.stack(vecs,1))
        if abs(np.linalg.norm(Qb.conj().T@An)-1)>1e-7: return
        P=np.round(Qb@Qb.conj().T,5); key=((P.real+0.0)+1j*(P.imag+0.0)).tobytes()
        if key in Ws: return
        proj=np.linalg.norm(S4@Qb.conj(),axis=1)**2; Ws[key]=frozenset(np.flatnonzero(proj>1-1e-7).tolist())
    LB3={}   # cache of lag bases for 3-qubit states
    def lb(t):
        k=canon(t)
        if k not in LB3: LB3[k]=lag_basis(t,3,D3)
        return LB3[k]
    for nm in names:
        U,sigma=clifford_to_Zlast(nm)
        for eps in (1,-1):
            Ap,Bp,beta=slices(A,4,U,eps,sigma)
            if np.linalg.norm(Ap)<1e-9: continue
            Apn=Ap/np.linalg.norm(Ap)
            # k'=2: A' proportional to a stabilizer ray t
            k1=canon(Apn)
            if k1 in D3:
                t=S3[D3[k1]]; d=(t.conj()@Ap)
                for lam in (0,1,1j,-1,-1j):
                    us=[None] if lam==0 else lb(t)
                    for u in us:
                        fpart=np.zeros(8,dtype=complex) if lam==0 else lam*u
                        # mixed ray m = (t (x)|beta> + lam u (x)|beta'>)/sqrt2 -> coefficient d*sqrt2 ; residual R' = B' - d*lam*u
                        R=Bp-d*fpart
                        if np.linalg.norm(R)<1e-8: continue
                        for a,b in rank2_members(R,S3):
                            m=unslice(t,fpart,4,U,beta); rec([m,unslice(np.zeros(8),S3[a],4,U,beta),unslice(np.zeros(8),S3[b],4,U,beta)])
            # k'=1: W_A' 2-dim, spanned by pair of 3-qubit rays
            for (ia,ib) in spanning_pairs_general(Ap,S3):
                ta,tb=S3[ia],S3[ib]; d=np.linalg.lstsq(np.stack([ta,tb],1),Ap,rcond=None)[0]
                opts=[]
                for t in (ta,tb):
                    o=[np.zeros(8,dtype=complex)]
                    for lam in (1,1j,-1,-1j):
                        for u in lb(t): o.append(lam*u)
                    opts.append(o)
                for fa in opts[0]:
                    base=Bp-d[0]*fa
                    for fb in opts[1]:
                        R=base-d[1]*fb
                        if np.linalg.norm(R)<1e-8: continue
                        s1=D3.get(canon(R))
                        if s1 is not None:
                            rec([unslice(ta,fa,4,U,beta),unslice(tb,fb,4,U,beta),unslice(np.zeros(8),S3[s1],4,U,beta)])
    return Ws
if __name__=='__main__':
    # validation on the n=4 class targets: compare with rank_eps from t4_step1
    reps,results,sgn=pickle.load(open(SC+'t4_step1.pkl','rb'))
    T4=kron(T,T,T,T)
    for (nm,eps),osz in reps:
        t0=time.time(); A=0.5*(T4+eps*pstr_mat(nm)@T4)
        r=results[(nm,eps)][0]
        p2=spanning_pairs_general(A,S4)
        Ws=W3_containing(A)
        print(f"Q={nm} eps={eps:+d}: rank_eps(step1)={r}; general: rank<=2 pairs {len(p2)}, 3-dim W's {len(Ws)}  ({time.time()-t0:.0f}s)",flush=True)
