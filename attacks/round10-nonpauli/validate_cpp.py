import sys, os, time, pickle, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rank4lib import SC, T, kron, pstr_mat
from cpp_levels import build
t0=time.time(); L=build(); print(f"levels built in {time.time()-t0:.1f}s",flush=True)
T3=kron(T,T,T); t0=time.time(); W=L.subspaces(3,T3,3); print(f"T3: {len(W)} 3-dim subspaces, ray counts {sorted(set(len(w) for w in W))}  ({time.time()-t0:.2f}s) [python: 16]",flush=True)
reps,results,_=pickle.load(open(SC+'t4_step1.pkl','rb')); T4=kron(T,T,T,T)
py_w3={'IIIX+1':16,'IIIX-1':16,'IIIZ+1':16,'IIXX+1':0,'IIXX-1':1126,'IIXZ+1':0,'IIZZ+1':1126,'IXXX+1':2,'IXXX-1':2,'IXXZ+1':0,'IXZZ+1':0,'IZZZ+1':0,'XXXX+1':4,'XXXX-1':1106,'XXXZ+1':2,'XXZZ+1':4,'XZZZ+1':16,'ZZZZ+1':25405}
py_p2={'IIXX-1':1,'IIZZ+1':1,'XXXX-1':1,'ZZZZ+1':15}
for (nm,eps),_ in reps:
    A=0.5*(T4+eps*pstr_mat(nm)@T4); key=f"{nm}{eps:+d}"
    t0=time.time(); p=L.spanning_pairs(4,A); W=L.subspaces(4,A,3); dt=time.time()-t0
    ok=(len(p)==py_p2.get(key,0)) and (len(W)==py_w3[key])
    print(f"n=4 {key}: pairs {len(p)} (py {py_p2.get(key,0)}), 3-dim {len(W)} (py {py_w3[key]})  {'OK' if ok else 'MISMATCH'}  ({dt:.1f}s)",flush=True)
out5=pickle.load(open(SC+'t5_step1.pkl','rb'))
py_w4={'IIXZZ+1':1,'IIXXX+1':7,'IIXXX-1':7,'IIIIX+1':225,'IIIIX-1':225,'IIIIZ+1':225,'IIIXX+1':0,'IIIXZ+1':0,'IXZZZ+1':0,'IXXXX+1':0,'XXXZZ+1':7,'IIZZZ+1':49,'IIXXZ+1':0,'IXXXZ+1':0}
for key,cnt in py_w4.items():
    nm,eps=key[:-2],int(key[-2:]); v=out5[(nm,eps)]
    t0=time.time(); W=L.subspaces(4,v['A'],4); dt=time.time()-t0
    print(f"n=5 {key}: 4-dim {len(W)} (py {cnt}) rays {sorted(set(len(w) for w in W))}  {'OK' if len(W)==cnt else 'MISMATCH'}  ({dt:.1f}s)",flush=True)
