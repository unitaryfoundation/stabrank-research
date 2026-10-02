import numpy as np, itertools, sys
np.set_printoptions(linewidth=200)
SC='/private/tmp/claude-501/-Users-farrokhlabib-Documents-github-analytic-rank/a0fdd138-3c5a-4081-8338-86f29236c486/scratchpad/'
S2=np.load(SC+'stab2.npy'); S3=np.load(SC+'stab3.npy'); S1=np.load(SC+'stab1.npy')
w=np.exp(1j*np.pi/4); T=np.array([1,w])/np.sqrt(2)
def kron(*a):
    out=np.array([1+0j])
    for x in a: out=np.kron(out,x)
    return out
T2=kron(T,T); T3=kron(T,T,T)
def canon(v):
    v=v/np.linalg.norm(v); nz=np.flatnonzero(np.abs(v)>1e-7)[0]; v=v/(v[nz]/abs(v[nz])); return tuple(np.round(v,5))
D2={canon(s):i for i,s in enumerate(S2)}; D3={canon(s):i for i,s in enumerate(S3)}; D1={canon(s):i for i,s in enumerate(S1)}
def is_stab(v,D):
    if np.linalg.norm(v)<1e-9: return None
    return D.get(canon(v))
# ---------- decompositions ----------
def decomps2():
    out=set()
    for a in range(len(S2)):
        for b in range(a+1,len(S2)):
            A=np.stack([S2[a],S2[b]],1)
            c,res,rk,_=np.linalg.lstsq(A,T2,rcond=None)
            if rk==2 and np.linalg.norm(A@c-T2)<1e-8: out.add((a,b))
    return sorted(out)
def decomps3():
    """T3 in span(a,b,c) iff c in span(a,b,T3) (when T3 not in span(a,b))."""
    out=set(); N=len(S3); Sc=S3.conj()
    for a in range(N):
        u1=S3[a]
        # u2_b: orthonormalised b against u1
        U2=S3-np.outer(S3@u1.conj(),u1)
        n2=np.linalg.norm(U2,axis=1); ok=n2>1e-7; U2[ok]/=n2[ok][:,None]
        # u3_b: T3 orthonormalised against u1,u2_b
        t=T3-(u1.conj()@T3)*u1
        U3=t[None,:]-(U2.conj()@t)[:,None]*U2
        n3=np.linalg.norm(U3,axis=1); ok3=n3>1e-7; U3[ok3]/=n3[ok3][:,None]
        ov1=np.abs(Sc@u1)**2                    # (N,)
        ov2=np.abs(U2@Sc.T)**2                  # (Nb,Nc)
        ov3=np.abs(U3@Sc.T)**2
        resid=1-ov1[None,:]-ov2-ov3             # (Nb,Nc)
        indep=(1-ov1[None,:]-ov2)>1e-6      # c not in span(a,b)
        bb,cc=np.nonzero((resid<1e-7)&indep&ok[:,None]&ok3[:,None])
        for b,c in zip(bb,cc):
            if a<b<c: out.add((a,b,c))
    return sorted(out)
# ---------- Pauli data ----------
I=np.eye(2); X=np.array([[0,1],[1,0]]); Y=np.array([[0,-1j],[1j,0]]); Z=np.diag([1,-1])
P1=[I,X,Y,Z]; names='IXYZ'
def paulis(n):
    out=[]
    for t in itertools.product(range(4),repeat=n):
        M=np.array([[1]])
        for k in t: M=np.kron(M,P1[k])
        out.append((''.join(names[k] for k in t),M))
    return out
def lagr(S,P):
    """dict: state index -> {pauli name: sign}"""
    L=[dict() for _ in S]
    for nm,M in P:
        if set(nm)=={'I'}: continue
        R=(M@S.T).T
        for i in range(len(S)):
            if np.linalg.norm(R[i]-S[i])<1e-7: L[i][nm]=+1
            elif np.linalg.norm(R[i]+S[i])<1e-7: L[i][nm]=-1
    return L
# ---------- non-Pauli maps J_V^dagger on qubit pair (i,j) ----------
def pairs_V():
    """orthogonal pairs (B0,B1) of 2-qubit stabilizer states with T2 in span; returns list of (b0,b1,t) with t=(<B0|TT>,<B1|TT>) 1-qubit image of TT"""
    out=[]
    for a in range(len(S2)):
        for b in range(len(S2)):
            if a==b: continue
            if abs(S2[a].conj()@S2[b])>1e-9: continue
            A=np.stack([S2[a],S2[b]],1); c=A.conj().T@T2
            if np.linalg.norm(A@c-T2)<1e-8: out.append((a,b,c))
    return out
def contract(v,n,qubits,B):
    """(<B|_{qubits} (x) I) v  -> vector on n-len(qubits) qubits"""
    t=v.reshape([2]*n)
    Bt=B.conj().reshape([2]*len(qubits))
    t=np.tensordot(Bt,t,axes=(list(range(len(qubits))),qubits))
    return t.reshape(-1)
def analyze(n,S,D_small,decs,L,Pn):
    N=len(decs); print(f"n={n}: {N} optimal decompositions of rank {len(decs[0])}")
    Vs=pairs_V(); print(f"  {len(Vs)} stabilizer-spanned 2-planes V containing T(x)T")
    # which V have image t proportional to T (up to phase)?
    Vs_T=[v for v in Vs if np.linalg.norm(np.abs(v[2])-np.abs(T)*np.sqrt(2))<1e-6 and is_stab(v[2],D1) is None]
    print(f"  of which {sum(1 for v in Vs if is_stab(v[2],D1) is None)} have non-stabilizer image of T(x)T")
    best_pauli=[]; best_J=[]; best_con=[]
    detail=[]
    for dec in decs:
        # Pauli projectors: kills per (Q,eps)
        kp=0
        for nm,_ in Pn:
            if set(nm)=={'I'}: continue
            for eps in (1,-1):
                k=sum(1 for j in dec if L[j].get(nm)==-eps)
                kp=max(kp,k)
        best_pauli.append(kp)
        # contractions with 2-qubit stabilizer B on pair: kills iff contraction zero, need <B|TT> != 0
        kc=0
        for q in itertools.combinations(range(n),2):
            for b in range(len(S2)):
                if abs(S2[b].conj()@T2)<1e-9: continue
                k=sum(1 for j in dec if np.linalg.norm(contract(S[j],n,q,S2[b]))<1e-8)
                kc=max(kc,k)
        best_con.append(kc)
        # J_V^dagger maps
        bestgain=-99; bestinfo=None
        for q in itertools.combinations(range(n),2):
            for (b0,b1,t) in Vs:
                if is_stab(t,D1) is not None: continue   # image of target must stay non-stabilizer
                kills=0;r1=0;r2=0
                for j in dec:
                    a=contract(S[j],n,q,S2[b0]); bb=contract(S[j],n,q,S2[b1])
                    na,nb=np.linalg.norm(a),np.linalg.norm(bb)
                    if na<1e-8 and nb<1e-8: kills+=1
                    elif na<1e-8 or nb<1e-8: r1+=1
                    else:
                        img=np.concatenate([a,bb])  # |0>a+|1>b on n-1 qubits
                        if is_stab(img,D_small) is not None: r1+=1
                        else: r2+=1
                gain=kills-r2
                if gain>bestgain: bestgain=gain; bestinfo=(q,b0,b1,kills,r1,r2)
        best_J.append(bestgain); detail.append(bestinfo)
    print("  Pauli projector: max kills per decomposition, histogram:",np.bincount(best_pauli))
    print("  2-qubit stabilizer contraction: max kills, histogram:",np.bincount(best_con))
    print("  J_V^dagger: best (kills - doublings) per decomposition, histogram over values:",{v:best_J.count(v) for v in sorted(set(best_J))})
    ex=[(d,i) for d,i in zip(decs,detail)][:3]
    for d,i in ex: print("   e.g.",d,"pair",i[0],"kills/r1/r2 =",i[3:],)
    return best_pauli,best_con,best_J,detail
P2=paulis(2); P3=paulis(3)
L2=lagr(S2,P2); L3=lagr(S3,P3)
d2=decomps2(); analyze(2,S2,D1,d2,L2,P2)
for a,b in d2[:6]:
    print("   terms:",np.round(S2[a]*2,3),"|",np.round(S2[b]*2,3),"  Lagrangians:",L2[a],L2[b])
d3=decomps3()
bad=0
for (a,b,c) in d3:
    A=np.stack([S3[a],S3[b],S3[c]],1); x,_,rk,_=np.linalg.lstsq(A,T3,rcond=None)
    if rk<3 or np.linalg.norm(A@x-T3)>1e-8: bad+=1
print("n=3 decompositions found:",len(d3),"failing verification:",bad)
r=analyze(3,S3,D2,d3,L3,P3)
np.save(SC+'d3.npy',np.array(d3))
# local structure of terms in n=3 decompositions: how many single-qubit / 2-qubit Paulis in each term's Lagrangian
import collections
loc=collections.Counter()
for dec in d3:
    for j in dec:
        w1=sum(1 for nm in L3[j] if sum(c!='I' for c in nm)==1)
        w2=sum(1 for nm in L3[j] if sum(c!='I' for c in nm)==2)
        loc[(w1,w2)]+=1
print("  n=3 terms: (#weight-1 stabilizers, #weight-2 stabilizers) -> count:",dict(loc))
