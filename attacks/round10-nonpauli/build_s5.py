"""All 5-qubit stabilizer states (2,423,520) as dense vectors, via the three types over the 4-qubit states."""
import sys, os, time, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rank4lib import SC, S4, D4, lag_basis, canon
t0=time.time(); N=len(S4); out=np.zeros((N*66,32),dtype=complex); k=0
for i,t in enumerate(S4):
    out[k,0::2]=t; k+=1            # t (x) |0>
    out[k,1::2]=t; k+=1            # t (x) |1>
    for lam in (1,1j,-1,-1j):
        for u in lag_basis(t,4,D4):
            out[k,0::2]=t/np.sqrt(2); out[k,1::2]=lam*u/np.sqrt(2); k+=1
    if i%5000==0: print(i,flush=True)
assert k==N*66
# canonical phase like the other dictionaries
for r in range(len(out)):
    v=out[r]; nz=np.flatnonzero(np.abs(v)>1e-9)[0]; out[r]=v/(v[nz]/abs(v[nz]))
np.save(SC+'stab5.npy',out); print(f"S5: {out.shape} in {time.time()-t0:.0f}s",flush=True)
