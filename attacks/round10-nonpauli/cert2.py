import numpy as np, itertools
exec(open('nonpauli.py').read().split('P2=paulis(2)')[0])
S4=np.load(SC+'stab4.npy'); T4=kron(T,T,T,T); D4={canon(s):i for i,s in enumerate(S4)}
oT4=np.abs(S4.conj()@T4)>1e-9
B0=S2[13]; B1=S2[16]   # the unique n=2 decomposition terms (indices from earlier run)
def perm_state(v,perm):  # reorder qubits of a 4-qubit state
    return v.reshape([2]*4).transpose(perm).reshape(-1)
worst=[]
for perm in [(0,1,2,3),(0,2,1,3),(0,3,1,2)]:
    terms=[perm_state(kron(x,y),perm) for x in (B0,B1) for y in (B0,B1)]
    idx=[D4[canon(t)] for t in terms]
    for drop in range(4):
        tri=[t for k,t in enumerate(terms) if k!=drop]
        A=np.stack(tri,1); ov=np.abs(S4.conj()@A)
        cand=(ov<1e-9).all(axis=1)&oT4
        worst.append(int(cand.sum()))
print("product-decomposition triples of T^4: number of stabilizer certificates for each of the 12 triples:",worst)
