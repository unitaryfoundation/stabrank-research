import numpy as np, itertools
n = 4
M = [np.eye(2,dtype=complex), np.array([[0,1],[1,0]],dtype=complex),
     np.array([[0,-1j],[1j,0]],dtype=complex), np.array([[1,0],[0,-1]],dtype=complex)]
P = []
for lets in itertools.product(range(4), repeat=n):
    A = np.array([[1]],dtype=complex)
    for l in lets: A = np.kron(A, M[l])
    P.append((lets, A))
print("R23 Thm 44 hypothesis: no two rays of V share a Lagrangian.")
print("Lagrangian(s) = { q : |<s,W_q s>| = 1 }.\n")
for r in (9,10,11):
    d = np.load(f"attacks/round7/data/r27_ids_n4_r{r}.npz", allow_pickle=True)
    A = d['A']; S = A/np.linalg.norm(A,axis=1,keepdims=True)
    lags = []
    for i in range(r):
        v = S[i]
        L = frozenset(lets for lets,Q in P if abs(abs(np.vdot(v, Q@v)) - 1) < 1e-9)
        lags.append(L)
    sizes = {len(L) for L in lags}
    distinct = len(set(lags))
    # also: pairwise shared-Lagrangian collisions
    coll = sum(1 for i in range(r) for j in range(i+1,r) if lags[i]==lags[j])
    print(f"  r={r:2d}: |Lagrangian| = {sizes} (expect {{{2**n}}}), distinct Lagrangians = {distinct}/{r}, collisions = {coll}")
