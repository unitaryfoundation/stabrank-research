import sys, os, time, pickle
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rank4lib import SC
from cpp_levels import build
L=build(); out5=pickle.load(open(SC+'t5_step1.pkl','rb'))
py_w4={'IIXZZ+1':1,'IIXXX+1':7,'IIIIX+1':225,'IIIXX+1':0,'IIIXZ+1':0,'IXZZZ+1':0,'IXXXX+1':0,'XXXZZ+1':7,'IIZZZ+1':49,'IIXXZ+1':0,'IXXXZ+1':0}
for key,cnt in py_w4.items():
    nm,eps=key[:-2],int(key[-2:]); v=out5[(nm,eps)]
    t0=time.time(); W=L.subspaces(4,v['A'],4); dt=time.time()-t0
    print(f"n=5 {key}: 4-dim {len(W)} (py {cnt}) rays {sorted(set(len(w) for w in W))}  {'OK' if len(W)==cnt else 'MISMATCH'}  ({dt:.1f}s)",flush=True)
