import numpy as np, itertools, collections
exec(open('nonpauli.py').read().split('P2=paulis(2)')[0])   # reuse definitions
P3=paulis(3); L3=lagr(S3,P3); P2=paulis(2); L2=lagr(S2,P2)
d3=[tuple(int(x) for x in t) for t in np.load(SC+'d3.npy')]
def show(v,n):
    out=[]
    for k in range(2**n):
        if abs(v[k])>1e-9:
            z=v[k]/np.abs(v).max(); out.append(f"{z.real:+.2f}{z.imag:+.2f}i|{format(k,'0%db'%n)}>")
    return ' '.join(out)
print("The two stabilizer-spanned planes containing T(x)T:")
for b0,b1,t in pairs_V(): print("  B0 =",show(S2[b0],2)," B1 =",show(S2[b1],2)," image of TT =",np.round(t,3))
print("\nOne optimal decomposition of T^3 (coefficients c_j, then terms and their weight<=2 stabilizers):")
a,b,c=d3[0]; A=np.stack([S3[a],S3[b],S3[c]],1); x=np.linalg.lstsq(A,T3,rcond=None)[0]
for j,cj in zip((a,b,c),x):
    print(f"  c={cj:.3f}  term: {show(S3[j],3)}")
    print("        stabilizers:",{k:v for k,v in L3[j].items() if sum(ch!='I' for ch in k)<=2})
# which Pauli / which contraction kills, for the first decomposition
print("  Pauli kills:",[(nm,eps,[j for j in (a,b,c) if L3[j].get(nm)==-eps]) for nm,_ in P3 for eps in (1,-1) if any(L3[j].get(nm)==-eps for j in (a,b,c))])
# ---- broader non-Pauli family: contraction with phi = B0 + lam*B1 on a pair of qubits, lam chosen adversarially
def best_phi(dec,n,S):
    best=None
    for q in itertools.combinations(range(n),2):
        for b0 in range(len(S2)):
            for b1 in range(b0+1,len(S2)):
                U=[contract(S[j],n,q,S2[b0]) for j in dec]; V=[contract(S[j],n,q,S2[b1]) for j in dec]
                t0=S2[b0].conj()@T2; t1=S2[b1].conj()@T2
                # kill condition: U_j + conj(lam) V_j = 0
                always=[j for j in range(len(dec)) if np.linalg.norm(U[j])<1e-8 and np.linalg.norm(V[j])<1e-8]
                need={}   # required conj(lam) per term
                for j in range(len(dec)):
                    nu,nv=np.linalg.norm(U[j]),np.linalg.norm(V[j])
                    if nu<1e-8 or nv<1e-8: continue
                    # parallel?
                    k=np.argmax(np.abs(V[j])); ratio=-U[j][k]/V[j][k]
                    if np.linalg.norm(U[j]+ratio*V[j])<1e-7: need.setdefault(np.round(ratio,6),[]).append(j)
                cands=[(0j,[])]+[(r,js) for r,js in need.items()]
                for lamc,js in cands:
                    if abs(t0+lamc*t1)<1e-4: continue        # target must survive
                    kills=len(always)+len(js)
                    # ranks of survivors' images U_j + lamc V_j : stabilizer? (checked on n-2 qubits via dict)
                    r1=r2=0
                    for j in range(len(dec)):
                        if j in always or j in js: continue
                        img=U[j]+lamc*V[j]
                        if np.linalg.norm(img)<1e-4: kills+=1; continue
                        Dm={1:D1,2:D2}[n-2]
                        if is_stab(img,Dm) is not None: r1+=1
                        else: r2+=1
                    gain=kills-r2
                    if best is None or gain>best[0]: best=(gain,kills,r1,r2,q,b0,b1,lamc)
    return best
hist=collections.Counter(); ex=None
for dec in d3:
    b=best_phi(dec,3,S3); hist[(b[1],b[2],b[3])]+=1; ex=b
print("\nContraction with phi=B0+lam*B1 (lam adversarial), T^3, best (kills,rank1,rank2) per decomposition:",dict(hist))
print("  example best map:",ex)
